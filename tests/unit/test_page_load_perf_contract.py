"""站点首屏加载性能契约守护测试（防 15.5 MB searchindex.js 同步阻塞与第三方外链回流）。

背景（2026-12-19 实测）：
- pydata-sphinx-theme 0.20.0 在 layout.html 的 extrahead 中无条件同步注入
  searchtools.js / language_data.js / searchindex.js；本库 1.4 万页中文索引
  searchindex.js gzip 后达 15.5 MB（占首页流量 95.7%），在 <head> 阻塞全部内容页首屏。
- sphinx_comments 会向全部内容页注入第三方海外脚本 https://hypothes.is/embed.js。

本测试守护：
1. doc/_templates/layout.html 覆写 extrahead 且不调用会回流 searchindex.js 的 super()；
2. 模拟 pydata-sphinx-theme 0.20.0 的上游 layout.html，实测继承后的内容页不包含
   searchindex.js / searchtools.js / language_data.js，同时保留关键 meta 与 mystx 变量；
3. doc/conf.py 中 sphinx_comments 处于禁用状态且 hypothesis=False。
"""

import ast
import re
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_LAYOUT = _ROOT / "doc" / "_templates" / "layout.html"
_CONF = _ROOT / "doc" / "conf.py"


def test_layout_override_exists_and_clean_utf8() -> None:
    assert _LAYOUT.is_file(), "缺少 doc/_templates/layout.html 首屏性能覆写模板"
    raw = _LAYOUT.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "layout.html 不得包含 UTF-8 BOM"
    text = raw.decode("utf-8")
    assert '{% extends "!layout.html" %}' in text
    assert "block extrahead" in text
    # 剔除 Jinja 注释后再断言无 super() 与无 searchindex.js 脚本引用
    stripped = re.sub(r"\{#.*?#\}", "", text, flags=re.S)
    assert "super()" not in stripped, "extrahead 不得调用 super()，否则会回流 PST 0.20.0 的同步 searchindex.js"
    assert "searchindex.js" not in stripped
    assert "searchtools.js" not in stripped
    assert "language_data.js" not in stripped


def test_layout_override_blocks_pst_020_extrahead_searchindex() -> None:
    """用 Jinja2 模拟 pydata-sphinx-theme 0.20.0 的上游 !layout.html，验证覆写生效。"""
    jinja2 = pytest.importorskip("jinja2")

    # 复现 pydata-sphinx-theme v0.20.0 layout.html L33-L49 的同步注入行为
    pst_020_parent = """<!DOCTYPE html>
<html><head>
{%- block extrahead %}
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <meta name="docsearch:language" content="{{ language }}"/>
  <meta name="docsearch:version" content="{{ version }}" />
  {% if pagename != 'search' %}
    <script src="{{ pathto('_static/searchtools.js', 1) }}"></script>
    <script src="{{ pathto('_static/language_data.js', 1) }}"></script>
    <script src="{{ pathto('searchindex.js', 1) }}"></script>
  {% endif %}
{%- endblock extrahead %}
</head><body>ok</body></html>
"""
    env = jinja2.Environment(
        loader=jinja2.DictLoader(
            {
                "!layout.html": pst_020_parent,
                "layout.html": _LAYOUT.read_text(encoding="utf-8"),
            }
        )
    )
    tpl = env.get_template("layout.html")

    # 1) sphinx_book_theme / pydata_sphinx_theme 场景
    rendered = tpl.render(
        pagename="index",
        language="zh_CN",
        version="0.1.0",
        last_updated="2026-12-19, 13:00:00",
        pathto=lambda p, _=1: p,
    )
    assert "searchindex.js" not in rendered
    assert "searchtools.js" not in rendered
    assert "language_data.js" not in rendered
    assert 'name="viewport"' in rendered
    assert 'name="docsearch:language" content="zh_CN"' in rendered
    assert 'name="docbuild:last-update" content="2026-12-19, 13:00:00"' in rendered
    assert "--mystx-content-width" not in rendered

    # 2) mystx 主题场景：保留 --mystx-content-width 变量
    rendered_mystx = tpl.render(
        pagename="index",
        language="zh_CN",
        version="0.1.0",
        last_updated="",
        theme_book_content_width="48rem",
        pathto=lambda p, _=1: p,
    )
    assert "searchindex.js" not in rendered_mystx
    assert "--mystx-content-width: 48rem" in rendered_mystx


def test_conf_py_disables_sphinx_comments_and_hypothesis() -> None:
    """确认 doc/conf.py 不再向页面注入 hypothes.is 外链脚本。"""
    source = _CONF.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(_CONF))

    opt_exts: list[str] = []
    comments_cfg: dict[str, object] = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for tgt in node.targets:
            if isinstance(tgt, ast.Name) and tgt.id == "_optional_extensions":
                opt_exts = ast.literal_eval(node.value)
            elif isinstance(tgt, ast.Name) and tgt.id == "comments_config":
                comments_cfg = ast.literal_eval(node.value)

    assert "sphinx_comments" not in opt_exts, (
        "sphinx_comments 仍启用，会向全部 1.4 万页注入第三方外链 hypothes.is/embed.js"
    )
    assert comments_cfg.get("hypothesis") is False, (
        "comments_config['hypothesis'] 必须为 False"
    )

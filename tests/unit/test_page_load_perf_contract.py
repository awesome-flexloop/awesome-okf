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
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_LAYOUT = _ROOT / "doc" / "_templates" / "layout.html"
_SEARCH_TPL = _ROOT / "doc" / "_templates" / "search.html"
_CONF = _ROOT / "doc" / "conf.py"
_PYPROJECT = _ROOT / "pyproject.toml"
_PAGES_YML = _ROOT / ".github" / "workflows" / "pages.yml"
_TASKS_INIT = _ROOT / "tasks" / "__init__.py"
_TASKS_DOCS = _ROOT / "tasks" / "docs.py"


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


def test_search_template_uses_pagefind_with_relative_paths() -> None:
    """search.html 必须以 pathto 相对路径接入 Pagefind UI，禁止硬编码根路径 /pagefind/。"""
    assert _SEARCH_TPL.is_file(), "缺少 doc/_templates/search.html"
    raw = _SEARCH_TPL.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "search.html 不得包含 UTF-8 BOM"
    text = raw.decode("utf-8")
    assert 'data-pagefind-ignore="all"' in text
    assert "pathto('pagefind/pagefind-ui.css', 1)" in text
    assert "pathto('pagefind/pagefind-ui.js', 1)" in text
    assert '"/pagefind/' not in text and "'/pagefind/" not in text, (
        "禁止硬编码绝对根路径 /pagefind/，否则在 GitHub Pages /awesome-okf/ 子路径下 404"
    )
    assert '<script src="{{ pathto(\'searchindex.js\'' not in text, (
        "search.html 不应静态加载 searchindex.js（仅允许 Pagefind 缺失时动态兜底）"
    )
    assert "document.body.appendChild" not in text, (
        "pydata-sphinx-theme 的 scripts 块位于 <head> 内，执行时 document.body 为 null，禁止调用 document.body.appendChild"
    )
    assert "DOMContentLoaded" in text, (
        "search.html 在 <head> 执行脚本时必须通过 DOMContentLoaded 等待 #pagefind-search 节点就绪"
    )


def test_search_template_subpath_computation_runtime() -> None:
    """在 Node.js 沙箱验证 search.html 中 computePaths 对各类部署子路径的推导结果。"""
    node = shutil.which("node")
    if node is None:
        pytest.skip("本环境未安装 node，跳过 JS 路径推导验证")

    text = _SEARCH_TPL.read_text(encoding="utf-8")
    match = re.search(
        r"(function computePaths\(pathname\)\s*\{.*?return \{[^}]+\};\s*\n\s*\})",
        text,
        re.S,
    )
    assert match is not None, "search.html 缺少 computePaths 函数"
    fn_code = match.group(1)

    cases = [
        ("/awesome-okf/search.html", "/awesome-okf/", "/awesome-okf/pagefind/"),
        ("/awesome-okf/search/", "/awesome-okf/", "/awesome-okf/pagefind/"),
        ("/awesome-okf/search", "/awesome-okf/", "/awesome-okf/pagefind/"),
        ("/search.html", "/", "/pagefind/"),
        ("/", "/", "/pagefind/"),
        ("/zh-cn/latest/search.html", "/zh-cn/latest/", "/zh-cn/latest/pagefind/"),
    ]
    runner = f"""
{fn_code}
const cases = JSON.parse(process.argv[1]);
const out = cases.map(([p]) => computePaths(p));
process.stdout.write(JSON.stringify(out));
"""
    proc = subprocess.run(
        [node, "-e", runner, json.dumps(cases)],
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    results = json.loads(proc.stdout)
    for (pathname, exp_base, exp_bundle), actual in zip(cases, results, strict=True):
        assert actual["baseUrl"] == exp_base, f"{pathname} -> {actual}"
        assert actual["bundlePath"] == exp_bundle, f"{pathname} -> {actual}"


def test_pyproject_and_workflow_wire_pagefind_extended() -> None:
    """验证 pyproject.toml 声明 pagefind[extended]、不含废弃 sphinx-comments，且 pages.yml 接入构建与门禁。"""
    py_text = _PYPROJECT.read_text(encoding="utf-8")
    assert "pagefind[extended]" in py_text, "pyproject.toml 必须声明 pagefind[extended] 以启用中文 WASM 分词"
    assert '"sphinx-comments"' not in py_text, "sphinx_comments 已禁用，pyproject.toml 不应继续安装废弃依赖"

    wf_text = _PAGES_YML.read_text(encoding="utf-8")
    assert "OKF_SEARCH_ENGINE: pagefind" in wf_text
    assert "invoke build-search" in wf_text
    assert "pagefind-entry.json" in wf_text


def test_invoke_namespace_registers_build_search() -> None:
    """防回归（GHA 50459420745 Step 7）：tasks/__init__.py 必须显式注册 docs.build_search。"""
    docs_tree = ast.parse(_TASKS_DOCS.read_text(encoding="utf-8"), filename=str(_TASKS_DOCS))
    fn_names = {n.name for n in ast.walk(docs_tree) if isinstance(n, ast.FunctionDef)}
    assert "build_search" in fn_names, "tasks/docs.py 缺少 build_search 函数"

    init_tree = ast.parse(_TASKS_INIT.read_text(encoding="utf-8"), filename=str(_TASKS_INIT))
    registered: set[str] = set()
    for node in ast.walk(init_tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "add_task"
            and node.args
            and isinstance(node.args[0], ast.Attribute)
            and isinstance(node.args[0].value, ast.Name)
            and node.args[0].value.id == "docs"
        ):
            registered.add(node.args[0].attr)
    assert "build_search" in registered, (
        "tasks/__init__.py 未通过 ns.add_task(docs.build_search) 注册任务，会导致 CI `invoke build-search` 0 秒失败"
    )


def test_search_script_runs_safely_in_head_before_body_exists() -> None:
    """防回归：在 document.body=null、readyState=loading（<head> 内执行）环境下实测挂载 PagefindUI 与 ?q= 检索。"""
    node = shutil.which("node")
    if node is None:
        pytest.skip("本环境未安装 node，跳过 <head> 运行时验证")

    jinja2 = pytest.importorskip("jinja2")
    raw = _SEARCH_TPL.read_text(encoding="utf-8")
    m = re.search(r"<script>\s*(.*?)\s*</script>", raw, re.S)
    assert m is not None, "search.html 缺少内联 <script>"

    tpl = jinja2.Template(m.group(1))
    js_code = tpl.render(
        okf_search_engine="pagefind",
        pathto=lambda p, _=1: p,
    )

    runner = r"""
const vm = require("node:vm");
const code = process.argv[1];
const appendedToHead = [];
const listeners = {};
let mountedOpts = null;
let triggeredQuery = null;

const sandbox = {
  URLSearchParams,
  window: {
    location: { pathname: "/awesome-okf/search.html", search: "?q=%E8%80%81%E5%AD%90" },
    PagefindUI: function (opts) {
      mountedOpts = opts;
      return { triggerSearch(q) { triggeredQuery = q; } };
    },
  },
  document: {
    body: null,
    readyState: "loading",
    head: { appendChild(el) { appendedToHead.push(el); } },
    documentElement: { appendChild(el) { appendedToHead.push(el); } },
    createElement(tag) { return { tag, src: "", onload: null, onerror: null }; },
    addEventListener(ev, fn) { listeners[ev] = fn; },
    getElementById() { return null; },
    querySelector() { return null; },
  },
};

vm.runInNewContext(code, sandbox);
if (appendedToHead.length !== 1 || appendedToHead[0].src !== "pagefind/pagefind-ui.js") {
  throw new Error("Expected pagefind-ui.js appended to head, got: " + JSON.stringify(appendedToHead));
}
// Simulate script loading before DOMContentLoaded
appendedToHead[0].onload();
if (mountedOpts !== null) {
  throw new Error("Should wait for DOMContentLoaded before mounting PagefindUI");
}
// Now fire DOMContentLoaded
sandbox.document.readyState = "interactive";
listeners["DOMContentLoaded"]();
process.stdout.write(JSON.stringify({ mountedOpts, triggeredQuery }));
"""
    proc = subprocess.run(
        [node, "-e", runner, js_code],
        capture_output=True,
        text=True,
        check=True,
        timeout=10,
    )
    out = json.loads(proc.stdout)
    assert out["mountedOpts"]["baseUrl"] == "/awesome-okf/"
    assert out["mountedOpts"]["bundlePath"] == "/awesome-okf/pagefind/"
    assert out["triggeredQuery"] == "老子"


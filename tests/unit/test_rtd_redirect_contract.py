"""RTD 轻量跳转契约守护测试（预防回归 + 防开放重定向）。

验证：
1. `.readthedocs.yml` 采用 `build.commands` 轻量发布，不重新引入全量 Sphinx 构建
   或 pip 安装依赖，且同时发布 `index.html` 与 `404.html`；
2. `doc/_rtd_landing.html` 与 `doc/_rtd_404.html` 均为无 BOM UTF-8，含静态兜底链接
   与 canonical / meta refresh 指向 GitHub Pages 规范站；
3. `doc/conf.py` 不残留 RTD 专用 `alabaster` 切换、`_rtd_skip_exts` 或
   `parallel_write_safe` 猴补丁；
4. 提取 `doc/_rtd_404.html` 与 `doc/_rtd_landing.html` 真实内联 `<script>`，在
   Node.js 沙箱中实测常规深链保留跳转与开放重定向攻击用例。
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2]
_RTD_CFG = _ROOT / ".readthedocs.yml"
_LANDING = _ROOT / "doc" / "_rtd_landing.html"
_NOT_FOUND = _ROOT / "doc" / "_rtd_404.html"
_CONF = _ROOT / "doc" / "conf.py"
_CANONICAL_BASE = "https://awesome-flexloop.github.io/awesome-okf/"


def _extract_inline_script(html_path: Path) -> str:
    text = html_path.read_text(encoding="utf-8")
    match = re.search(r"<script>\s*(.*?)\s*</script>", text, re.S)
    assert match is not None, f"{html_path.name} 缺少内联 <script>"
    return match.group(1)


def test_readthedocs_yml_uses_lightweight_commands_for_index_and_404() -> None:
    raw = _RTD_CFG.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), ".readthedocs.yml 不得包含 UTF-8 BOM"
    text = raw.decode("utf-8")

    # 禁止重新引入触发重型构建的顶层块
    assert re.search(r"^sphinx\s*:", text, re.M) is None, (
        ".readthedocs.yml 不应包含顶层 sphinx: 块（会导致 RTD 触发全量构建超时）"
    )
    assert re.search(r"^python\s*:", text, re.M) is None, (
        ".readthedocs.yml 不应包含顶层 python: 安装块"
    )
    assert "commands:" in text
    assert 'cp doc/_rtd_landing.html "$READTHEDOCS_OUTPUT/html/index.html"' in text
    assert 'cp doc/_rtd_404.html "$READTHEDOCS_OUTPUT/html/404.html"' in text


@pytest.mark.parametrize("path", [_LANDING, _NOT_FOUND], ids=["landing", "404"])
def test_rtd_html_files_valid_utf8_and_fallback(path: Path) -> None:
    assert path.is_file(), f"缺少 {path.relative_to(_ROOT)}"
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"{path.name} 不得包含 UTF-8 BOM"
    text = raw.decode("utf-8")
    assert _CANONICAL_BASE in text
    assert 'http-equiv="refresh"' in text
    assert 'id="target-link"' in text


def test_landing_has_canonical_link() -> None:
    text = _LANDING.read_text(encoding="utf-8")
    assert f'<link rel="canonical" href="{_CANONICAL_BASE}">' in text


def test_conf_py_has_no_stale_rtd_sphinx_hacks() -> None:
    text = _CONF.read_text(encoding="utf-8")
    assert "_rtd_skip_exts" not in text, "doc/conf.py 残留已失效的 _rtd_skip_exts"
    assert 'not os.environ.get("READTHEDOCS")' not in text, (
        "doc/conf.py 残留已失效的 RTD alabaster 主题切换分支"
    )
    assert "parallel_write_safe = True" not in text, (
        "doc/conf.py 残留已失效的 RTD parallel_write_safe 猴补丁"
    )


def test_rtd_commands_emit_expected_output(tmp_path: Path) -> None:
    """模拟 RTD build.commands 产出目录结构，确保源文件路径与输出一致。"""
    out_html = tmp_path / "html"
    out_html.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(_LANDING, out_html / "index.html")
    shutil.copyfile(_NOT_FOUND, out_html / "404.html")
    assert (out_html / "index.html").read_bytes() == _LANDING.read_bytes()
    assert (out_html / "404.html").read_bytes() == _NOT_FOUND.read_bytes()


def test_rtd_redirect_scripts_runtime_behavior() -> None:
    """使用 Node.js 真实执行内联跳转脚本，验证深链保留与防开放重定向。"""
    node = shutil.which("node")
    if node is None:
        pytest.skip("本环境未安装 node，跳过 JS 运行时验证")

    script_404 = _extract_inline_script(_NOT_FOUND)
    script_landing = _extract_inline_script(_LANDING)

    cases_404 = [
        # 正常 RTD 深链：剥离 /<lang>/<version>/ 前缀并保留路径/查询/锚点
        (
            "/zh-cn/latest/bundles/jishu/ai/index.html",
            "",
            "",
            f"{_CANONICAL_BASE}bundles/jishu/ai/index.html",
        ),
        (
            "/en/stable/reports/index.html",
            "?q=okf",
            "#sec-1",
            f"{_CANONICAL_BASE}reports/index.html?q=okf#sec-1",
        ),
        (
            "/zh_CN/latest/bundles/meta/okf-spec/index.html",
            "",
            "#top",
            f"{_CANONICAL_BASE}bundles/meta/okf-spec/index.html#top",
        ),
        # 单版本/无语言前缀路径
        (
            "/bundles/guoxue/laozi/index.html",
            "",
            "",
            f"{_CANONICAL_BASE}bundles/guoxue/laozi/index.html",
        ),
        # 根路径 / index.html / 404.html 归一到首页
        ("/zh-cn/latest/", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/index.html", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/404.html", "", "", _CANONICAL_BASE),
        # 安全对抗：开放重定向 / 协议注入 / 路径穿越（含 URL 编码）均必须锁死在规范站前缀内
        (
            "/zh-cn/latest//evil.com/pwn",
            "",
            "",
            f"{_CANONICAL_BASE}evil.com/pwn",
        ),
        ("/zh-cn/latest/https://evil.com/pwn", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/javascript:alert(1)", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/../../other-repo/secret", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/%2e%2e/%2e%2e/other-repo/", "", "", _CANONICAL_BASE),
        (r"/zh-cn/latest/..\..\other-repo", "", "", _CANONICAL_BASE),
    ]

    cases_landing = [
        ("/zh-cn/latest/", "", "", _CANONICAL_BASE),
        ("/zh-cn/latest/", "?from=rtd", "#intro", f"{_CANONICAL_BASE}?from=rtd#intro"),
    ]

    runner = r"""
const vm = require("node:vm");
const payload = JSON.parse(process.argv[1]);

function runCase(code, pathname, search, hash) {
  let replaced = null;
  const link = { href: "", textContent: "" };
  const sandbox = {
    URL,
    window: {
      location: {
        pathname,
        search,
        hash,
        replace(u) { replaced = u; },
      },
    },
    document: {
      getElementById(id) { return id === "target-link" ? link : null; },
    },
  };
  vm.runInNewContext(code, sandbox);
  return { replaced, linkHref: link.href, linkText: link.textContent };
}

const out = {
  c404: payload.cases_404.map(([p, s, h]) => runCase(payload.script_404, p, s, h)),
  cland: payload.cases_landing.map(([p, s, h]) => runCase(payload.script_landing, p, s, h)),
};
process.stdout.write(JSON.stringify(out));
"""
    payload = json.dumps(
        {
            "script_404": script_404,
            "script_landing": script_landing,
            "cases_404": cases_404,
            "cases_landing": cases_landing,
        }
    )
    proc = subprocess.run(
        [node, "-e", runner, payload],
        capture_output=True,
        text=True,
        check=True,
        timeout=15,
    )
    results = json.loads(proc.stdout)

    for (p, s, h, expected), actual in zip(cases_404, results["c404"], strict=True):
        assert actual["replaced"] == expected, (
            f"404 跳转不符: input=({p!r}, {s!r}, {h!r}) -> got {actual['replaced']!r}, expected {expected!r}"
        )
        assert actual["linkHref"] == expected
        assert actual["linkText"] == expected

    for (p, s, h, expected), actual in zip(cases_landing, results["cland"], strict=True):
        assert actual["replaced"] == expected, (
            f"landing 跳转不符: input=({p!r}, {s!r}, {h!r}) -> got {actual['replaced']!r}, expected {expected!r}"
        )
        assert actual["linkHref"] == expected
        assert actual["linkText"] == expected

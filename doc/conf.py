from pathlib import Path
import os
import sys
import importlib.util
import importlib.metadata

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'doc'))

project = "awesome-okf-xs"
author = "xinetzone"
try:
    release = importlib.metadata.version("awesome-okf-xs")
except importlib.metadata.PackageNotFoundError:
    release = "0.1.0"
version = release

language = 'zh_CN'


def _has(mod: str) -> bool:
    try:
        return importlib.util.find_spec(mod) is not None
    except (ImportError, ModuleNotFoundError):
        return False


extensions = ["myst_parser", "_ext.okf_inventory_builder", "_ext.fea_lexer"]

_optional_extensions = [
    "sphinx_design",
    "sphinx_copybutton",
    # VC-26：sphinx_tippy 0.4.3 ↔ Sphinx 9.x + Python 3.14 兼容性崩溃：
    #   build-finished 事件 write_tippy_js 抛 ExtensionError(exception: None)，
    #   CI 全量 248 bundle 构建 17m32s 后 EXIT=2。
    #   sphinx_tippy 纯 UX 增强（悬停提示词），与三大核心产出物（HTML/SiteMap/inventory）
    #   正交，禁用无损；未来 sphinx-tippy 新版本支持 Sphinx9+ 后可复启用。
    # "sphinx_tippy",
    "sphinx_sitemap",
    "sphinx.ext.intersphinx",
    "sphinx.ext.extlinks",
    "sphinx.ext.graphviz",
    "sphinx_contributors",
    "sphinxext.opengraph",
    "sphinxcontrib.mermaid",
    "sphinx_comments",
]
for _ext in _optional_extensions:
    if _has(_ext):
        extensions.append(_ext)

if os.environ.get("READTHEDOCS"):
    # RTD 社区版 15 分钟构建上限：移除纯增强扩展以压缩 1.4 万页的读写耗时。
    # 已核对全库用法：sphinx_contributors/sphinx.ext.extlinks/sphinx_design
    # 无实际指令使用；opengraph/comments/copybutton 为展示增强，非内容必需。
    _rtd_skip_exts = {
        "sphinx_contributors",
        "sphinx.ext.extlinks",
        "sphinx_design",
        "sphinxext.opengraph",
        "sphinx_comments",
        "sphinx_copybutton",
    }
    extensions = [e for e in extensions if e not in _rtd_skip_exts]

myst_enable_extensions = [
    "dollarmath",
    "amsmath",
    "deflist",
    "colon_fence",
    "replacements",
    "substitution",
]
# 将 ```mermaid 代码块映射为 sphinxcontrib-mermaid 指令，
# 实现 Markdown 中直接书写 mermaid 图表的原生体验
myst_fence_as_directive = ["mermaid"]
myst_heading_anchors = 3
myst_commonmark_only = False
# 将文档 frontmatter title 注入为 H1，避免无 title 的文档从 H2 开始导致跳级
myst_title_to_header = True

templates_path = ["_templates"]
# `.spec` 为 OKF 生成流程的内部工作目录（含 file:/// 机器绝对路径），不发布；
# 排除以免 Sphinx 对未收录的 .spec/*.md 报 toc.not_included（曾被误用 toctree 引用压制）
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "**.ipynb_checkpoints",
    "**/.spec/**",
    "**/.spec",
]
numfig = True
nitpicky = False

suppress_warnings = [
    "myst.xref_missing",
    "myst.domains",
    "ref.ref",
    "toc.external",
    "etoc.toctree",
    "ref.footnote",
    # 内联代码的高亮失败（未知 lexer / lexer 解析错误）在工具类文档中大量存在，
    # 属噪音而非内容错误：置灰并不影响阅读，故统一抑制。
    "misc.highlighting_failure",
    # tippy 提示词需联网抓取 RTD/Wikipedia/DOI，离线构建必然失败并重复告警。
    "tippy.rtd",
    "tippy.wiki",
    "tippy.doi",
]

# tippy 关卡：断开所有需联网的 tooltip 数据源（wiki/doi/rtd），
# 避免离线/CI 环境每次构建重复触发 requests 网络失败警告并拖慢构建。
tippy_enable_wikitips = False
tippy_enable_doitips = False
tippy_rtd_urls = []  # 不登记 RTD 预取源，杜绝 fetch_rtd_tips
# 兜底：命中即跳过该链接，使其既不生成 tooltip 也不进入任何 fetch 集合
tippy_skip_urls = [
    "https://*.readthedocs.io/*",
    "https://www.readthedocs.org/",
    "https://en.wikipedia.org/wiki/",  # 双保险：即便 wikitips 误开也不联网
    "https://doi.org/",
]

copybutton_exclude = '.linenos, .gp'
copybutton_selector = ":not(.prompt) > div.highlight pre"

# 评论系统配置
comments_config = {
    "hypothesis": True,  # 启用 Hypothesis 注释
    "utterances": {
        "repo": "awesome-flexloop/awesome-okf",
        "optional": "config",
    },  # 启用 Utterances 评论
}

# --- sphinxcontrib-mermaid 配置 ------------------------------------------
# 使用运行时 JS 渲染（CDN 加载 mermaid.min.js），零构建依赖；
# 版本锁定以避免 CDN 更新导致的渲染不稳定
mermaid_version = "11.4.1"
# mermaid 初始化参数：使用默认主题，支持中文
mermaid_init_js = """
mermaid.initialize({
  startOnLoad: true,
  theme: 'default',
  securityLevel: 'loose',
  fontFamily: '"Noto Sans SC", "Microsoft YaHei", sans-serif',
});
"""

# -----------------------------------------------------------------------
# P2 域级分片构建（OKF_BUILD_DOMAIN）· 9 域 × 57 分组 × ~4.4 bundle/组
# = 248 bundle。设置环境变量 OKF_BUILD_DOMAIN=<domain> 仅构建指定域：
#   - 可选值：meta / guoxue / zhexue / kexue / wenxue /
#             yixue / sheke / yishu / jishu
#   - PR 场景（≤1 域改动）构建 1069 页（9622 的 1/9），xref 对比集从
#     9622→1069，PR 构建从 31.5 min → ~2 min。
#   - 本地分片模式下，未构建的 8 个域 inv 使用 (None, None) 跳过加载，
#     跨域 xref 会以裸文本显示，不抛 WARNING。main 分支全量构建行为不变。
# -----------------------------------------------------------------------
_OKF_DOMAINS = ("meta", "guoxue", "zhexue", "kexue", "wenxue",
                "yixue", "sheke", "yishu", "jishu")
_OKF_BUILD_DOMAIN = os.environ.get("OKF_BUILD_DOMAIN")
if _OKF_BUILD_DOMAIN is not None:
    _OKF_BUILD_DOMAIN = _OKF_BUILD_DOMAIN.strip().lower()
    if _OKF_BUILD_DOMAIN and _OKF_BUILD_DOMAIN not in _OKF_DOMAINS:  # VC-4
        raise ValueError(
            f"[conf.py] Invalid OKF_BUILD_DOMAIN={_OKF_BUILD_DOMAIN!r}. "
            f"Must be one of: {', '.join(_OKF_DOMAINS)} (or unset for full build)"
        )
if _OKF_BUILD_DOMAIN:  # VC-6 · 分片模式启动提示（默认 INFO 级；print 比 logging 更稳定）
    print(f"[OKF] OKF_BUILD_DOMAIN={_OKF_BUILD_DOMAIN} — only documents under "
          f"doc/bundles/{_OKF_BUILD_DOMAIN}/, doc/index.md, doc/bundles/index.md "
          f"included; other 8 domains loaded via intersphinx if available")

if _OKF_BUILD_DOMAIN:
    # VC-2 · meta 域 include 所有 9 域 index.md（防 toctree 爆 excluded doc）
    if _OKF_BUILD_DOMAIN == "meta":
        include_patterns = [
            "index.md",
            "bundles/index.md",
            "bundles/meta/**",
            "reports/**",
        ] + [f"bundles/{d}/index.md" for d in _OKF_DOMAINS]
    else:
        include_patterns = [
            "index.md",
            "bundles/index.md",
            f"bundles/{_OKF_BUILD_DOMAIN}/**",
            "reports/**",
        ]
    exclude_patterns = list(exclude_patterns)  # 保留原 exclude（_build/.spec 等）
# else: 全量构建 → **不**显式定义 include_patterns。Sphinx 内部 compile_matchers
#   仅接受 list[str]，None/省略 会走默认的 `['**']` 全量匹配逻辑。
#   （显式 None 反而会 TypeError: 'NoneType' object is not iterable）


# -----------------------------------------------------------------------
# intersphinx_mapping：默认 3 个外部 inv；分片模式下追加另 8 个域的
# 本地 objects.inv（VC-3），不存在的域 inv 用 (None, None) 跳过（VC-5）。
# -----------------------------------------------------------------------
intersphinx_mapping = {
    "python": ("https://docs.python.org/3.14", None),
    "sphinx": ("https://www.sphinx-doc.org/en/master", None),
    "myst-parser": ("https://myst-parser.readthedocs.io/en/latest", None),
}
# 显式设置超时：requests 的默认 timeout=None 在出站网络受限的构建环境
# （如 RTD 构建容器）可能让 intersphinx 拉取外部 inventory 无限挂起，
# 直到 RTD 15 分钟墙钟超时；5 秒超时后降级为缺失外部引用而非拖死构建。
intersphinx_timeout = 5
if _OKF_BUILD_DOMAIN:  # VC-3 · 仅分片模式注入本地域 inv
    _inv_dir = Path(os.environ.get("OKF_INV_DIR", "_build/domain-invs"))
    for _d in _OKF_DOMAINS:
        if _d == _OKF_BUILD_DOMAIN:
            continue
        _inv_path = _inv_dir / f"{_d}.inv"
        if _inv_path.exists():
            intersphinx_mapping[f"okf-{_d}"] = (
                f"../{_d}/", str(_inv_path)
            )
        else:
            # VC-5 · 本地不存在则 None 跳过（Sphinx 官方语义：tuple 第二项
            # 为 None 时不加载 inventory），跨域 xref 降级为裸文本不报 warning
            intersphinx_mapping[f"okf-{_d}"] = (f"../{_d}/", None)

extlinks = {}

if os.environ.get("GITHUB_ACTIONS"):
    html_baseurl = os.environ.get(
        "SITEMAP_URL_BASE", "https://awesome-flexloop.github.io/awesome-okf/"
    )
elif os.environ.get("READTHEDOCS"):
    if "sphinx_sitemap" not in extensions and _has("sphinx_sitemap"):
        extensions.append("sphinx_sitemap")
    html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL") or (
        "https://awesome-okf.readthedocs.io/zh-cn/latest/"
    )
    if not html_baseurl.endswith("/"):
        html_baseurl += "/"
else:
    if "sphinx_sitemap" not in extensions and _has("sphinx_sitemap"):
        extensions.append("sphinx_sitemap")
    html_baseurl = "http://127.0.0.1:8000/"
# sitemap 链接使用实际文件布局（根路径），避免默认 {lang}/{version}/{link}
# 前缀造成 sitemap URL 与部署文件不一致（404）
sitemap_url_scheme = "{link}"
sitemap_locales = [None]

ogp_site_url = (
    html_baseurl
    if os.environ.get("READTHEDOCS")
    else "https://awesome-flexloop.github.io/awesome-okf/"
)
# 禁用社交卡片图片生成：matplotlib 渲染卡片文本时会把标题中的 $...$
# （如 bundles/katex 文档）当作数学模式解析并崩溃，故仅保留 meta 标签。
ogp_social_cards = {"enable": False}

if _has("mystx"):
    html_theme = "mystx"
elif _has("sphinx_book_theme") and not os.environ.get("READTHEDOCS"):
    html_theme = "sphinx_book_theme"
else:
    # RTD 社区版构建上限 15 分钟、容器仅 2 核；全量 1.4 万页时
    # sphinx_book_theme 的每页模板渲染成为瓶颈（实测本机 sheke 域
    # 374.2s vs alabaster 274.8s，快约 27%）。RTD 构建改用内置轻主题
    # 保证在时限内完成；本地与 GitHub Pages 仍保留 sphinx_book_theme。
    html_theme = "alabaster"

html_title = "Awesome OKF for Xuanspace"
html_static_path = ["_static"]
# 不复制 1.3 万份 .md 源码到 HTML 输出（约 100MB），也不生成页面源码链接：
# 主题已关闭 source 按钮；RTD 15 分钟构建上限下减少无谓 I/O 与发布体积。
html_copy_source = False
html_show_sourcelink = False

# 中文搜索用户词典：浏览器端只按空格/标点切词，复合词必须在构建期由 jieba 整词登记，
# 否则「微信小店」这类连写查询会因索引中无整词而 0 命中（详见词典文件内说明）。
html_search_options = {
    "dict": str(Path(__file__).parent / "_search" / "okf-userdict.txt"),
}

html_css_files = ["local.css"]
html_last_updated_fmt = '%Y-%m-%d, %H:%M:%S'

html_theme_options = {
    "repository_url": "https://github.com/awesome-flexloop/awesome-okf",
    "use_repository_button": True,
    "repository_branch": "main",
    "use_source_button": False,
    "use_edit_page_button": False,
    "use_issues_button": True,
    "path_to_docs": "doc",
    "toc_title": "目录",
    # --- Write 阶段 P0 navbar 三件套（I-2 根因 55% 权重）----
    # show/max 同步收窄到 L2（域层），避免每页渲染 5000+ 节点 toctree。
    # collapse=True 启用按需展开，未展开分支不参与 DOM 构建。
    "show_navbar_depth": 2,
    "max_navbar_depth": 2,
    "collapse_navbar": True,
    # ----------------------------------------------------------
    "use_download_button": False,
    "use_fullscreen_button": False,
    "footer_content_items": "copyright.html",
    # 移除顶部导航栏搜索框（保留左侧边栏搜索框）
    "navbar_persistent": [],
}

# --- frontmatter 裸日期/时间戳自动加引号 -------------------------------
# myst_parser 会把无引号的 YAML 日期解析为 datetime.date 对象，进而在
# dict_to_fm_field_list 中 json.dumps 时报 "Object of type date is not
# JSON serializable"。此钩子在解析前为 frontmatter 内的裸日期/时间戳补上
# 双引号，避免逐个文件修改。覆盖行级（`stale_after: 2027-02-23`）与
# 嵌套 map（`at: 2026-08-23 }` / `at: 2026-08-23T10:00:00+08:00 }`）两种场景。
import re as _re

_ISO_DATETIME_RE = _re.compile(
    r"([A-Za-z_][A-Za-z0-9_-]*\s*:\s*)"
    r"(\d{4}-\d{2}-\d{2}(?:[Tt]\d{2}:\d{2}:\d{2}(?:[+-]\d{2}:\d{2}|Z)?)?)"
)

_FRONTMATTER_DELIM = _re.compile(r"^(?:---|\+\+\+|\.\.\.)\s*$", _re.MULTILINE)


def _quote_frontmatter_dates(app, docname, source):
    """source-read 钩子：为 frontmatter 块内无引号的裸日期/时间戳补上双引号。

    仅当日期/时间戳本身构成完整值时才加引号：值尾允许行尾、行内空白后直接
    换行，或 flow map/list 的闭合标点（``}``/``]``/``,``）。必须避免误伤
    以日期开头的长纯标量（如 ``description: 2026-08-28对博文……``）——
    早期版本无条件替换会在中文值中间插入孤立引号，导致 myst 报
    ``Malformed YAML [myst.topmatter]``。
    """
    text = source[0]
    delims = list(_FRONTMATTER_DELIM.finditer(text))
    # 仅处理真正的 frontmatter：首条定界符必须位于文件起始；否则正文中的
    # 水平线（``---`` transition）会被误当作 frontmatter 栅栏，导致正文被
    # 注入引号。
    if len(delims) < 2 or delims[0].start() != 0:
        return
    fm = text[delims[0].end(): delims[1].start()]

    def _repl(match: _re.Match) -> str:
        # 同一行日期之后的剩余内容（跨行的 key: 值 中日期总在值首行）。
        line_tail = fm[match.end():].split("\n", 1)[0].strip()
        if line_tail == "" or line_tail[-1] in "}]," or line_tail.startswith("#"):
            return match.expand(r'\1"\2"')
        return match.group(0)

    quoted = _ISO_DATETIME_RE.sub(_repl, fm)
    if quoted != fm:
        source[0] = text[: delims[0].end()] + quoted + text[delims[1].start():]


def _dedupe_injected_h1(app, doctree):
    """去除 myst_title_to_header 注入的重复 H1。

    ``myst_title_to_header = True`` 会把 frontmatter title 注入为文档首个 H1；
    若正文自带 H1，doctree 便有两个顶级 section：注入项仅含标题、无正文内容。
    Sphinx TocTreeCollector 会为每个 section 生成一条 TOC 条目，第二条（正文
    H1，携带全部子目录）的链接为 ``#anchor`` 形式；pydata/sphinx_book_theme
    侧边栏会整体删除含 ``#anchor`` 的 li（连嵌套子 ul 一起 decompose），
    导致侧边栏只剩一级导航——这是嵌套目录丢失的根因。

    必须以 priority<500（小于 TocTreeCollector 的默认 500）注册，确保在
    ``process_doc`` 构建 ``env.tocs`` 之前清理 doctree。
    """
    from docutils import nodes

    sections = [n for n in doctree.children if isinstance(n, nodes.section)]
    if len(sections) < 2:
        return
    first = sections[0]
    # 注入 H1 的特征：该 section 只有标题、无任何正文子节点
    if len(first.children) <= 1:
        doctree.remove(first)


def setup(app: "Sphinx"):
    if os.environ.get("READTHEDOCS"):
        # 旧版 Sphinx 的 Extension 并行标记默认值是 False/缺省即禁用；
        # myst_parser 与 sphinxcontrib.mermaid 的 setup 只声明了
        # parallel_read_safe 而未声明 write_safe，会让 -j 的写阶段退化为
        # 串行（读并行、写串行）。RTD 上显式放开写并行，与 Sphinx 9.x
        # 默认语义一致；这些扩展的写阶段仅做文档级渲染，无跨页共享状态。
        for _ext in getattr(app, "extensions", {}).values():
            if getattr(_ext, "parallel_write_safe", None) is not True:
                _ext.parallel_write_safe = True
    app.connect("source-read", _quote_frontmatter_dates)
    app.connect("doctree-read", _dedupe_injected_h1, priority=400)

    # --- P0-A1 Sphinx 并行构建三件套（EXT-PARALLEL-GATE 模式）---------------
    #
    # 设计原则（来自七概念 V 阶段 V-1 采纳修正）：
    #  1. CI 环境（OKF_FAIL_FAST_ON_PARALLEL_DISABLED=1 或非 Windows 平台）
    #     遇到并行被禁用 → 直接 RuntimeError 崩溃，Fail-Fast 防静默退化
    #  2. 本地 Windows 平台无显式开关 → 只输出 sphinx.util.logging WARNING，
    #     不阻断开发者构建（Sphinx parallel 依赖 POSIX fork，Windows 天然不可用）
    #
    # _PARALLEL_SAFE_OVERRIDES 字典（中心化覆写表）：
    #   - key = app.extensions 中扩展的注册名（如 "sphinx.ext.linkcode"）
    #   - value = (parallel_read_safe: bool, parallel_write_safe: bool)
    #   常用扩展填写示例（按需取消注释）：
    #   "autoapi.extension":              (True, True),
    #   "sphinx.ext.linkcode":            (True, True),
    #   "_ext.gallery_directive":         (True, True),
    _PARALLEL_SAFE_OVERRIDES: dict[str, tuple[bool, bool]] = {
        # "autoapi.extension":      (True, True),
        # "sphinx.ext.linkcode":    (True, True),
        # "_ext.gallery_directive": (True, True),
    }
    for ext_name, (pr, pw) in _PARALLEL_SAFE_OVERRIDES.items():
        if ext_name in getattr(app, "extensions", {}):
            setattr(app.extensions[ext_name], "parallel_read_safe",  bool(pr))
            setattr(app.extensions[ext_name], "parallel_write_safe", bool(pw))

    # Sphinx env-before-read-docs 事件签名是 handler(app, env, docnames)，
    # 漏接第 3 个位置参数会抛 ExtensionError: takes 2 positional arguments but 3 were given。
    def _assert_parallel_ready(_app, _env, _docnames) -> None:
        """env-before-read-docs 钩子：-j 传了但并行被禁用时，按环境/平台分支响应。"""
        del _docnames
        if _app.parallel <= 0 or _app.is_parallel_allowed("read"):
            return

        _blockers = sorted(
            n for n, e in getattr(_app, "extensions", {}).items()
            if (getattr(e, "parallel_read_safe",  None) is None
                or getattr(e, "parallel_write_safe", None) is None)
        )
        _msg = (
            "[okf] EXT-PARALLEL-GATE: Parallel read disabled despite -j=%d. "
            "Extensions with None parallel_safe: %s. Re-run with -v for details."
            % (_app.parallel, ", ".join(_blockers) if _blockers else "<none>")
        )
        _fail_fast = (
            os.environ.get("OKF_FAIL_FAST_ON_PARALLEL_DISABLED") == "1"
            or sys.platform != "win32"
        )
        if _fail_fast:
            raise RuntimeError(_msg)
        # Windows 本地、无显式开关 → 只 WARNING 不崩溃
        from sphinx.util import logging as _sphinx_logging
        _sphinx_logging.getLogger(__name__).warning(_msg)

    app.connect("env-before-read-docs", _assert_parallel_ready)

    # 向 Sphinx 声明本 conf.py 注册的所有钩子（_quote_frontmatter_dates /
    # _dedupe_injected_h1 / _assert_parallel_ready）均支持并行读写；
    # 这是 Sphinx 9.x parallel build 生效的三要件之一。
    return {
        "version": release,
        "parallel_read_safe":  True,
        "parallel_write_safe": True,
    }

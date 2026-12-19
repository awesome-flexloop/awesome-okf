"""RTD Direct Upload 契约守护测试（GHA 构建 → RTD 托管，不再跳转 GitHub Pages）。

验证：
1. `.readthedocs.yml` 仅保留最小版本声明，不含 `sphinx:` / `python:` / `build:`
   等触发 RTD 自建或轻量跳转命令的配置；
2. 旧 RTD 跳转层文件（`doc/_rtd_landing.html`、`doc/_rtd_404.html`）已移除；
3. `.github/workflows/pages.yml` 的 `build-main` 在 Pagefind 构建与体积门禁之后，
   调用固定到 v1 提交的 readthedocs/upload-action 上传 `_build/html`，
   由 `READTHEDOCS_TOKEN` 控制跳过（无凭据不红），且 PR 流水线不上传；
4. 防回归：step 级 `if` 不得直接引用 `secrets` 上下文（GHA 语法非法）。
"""

from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

_ROOT = Path(__file__).resolve().parents[2]
_RTD_CFG = _ROOT / ".readthedocs.yml"
_PAGES_YML = _ROOT / ".github" / "workflows" / "pages.yml"
_LANDING = _ROOT / "doc" / "_rtd_landing.html"
_NOT_FOUND = _ROOT / "doc" / "_rtd_404.html"
_UPLOAD_ACTION_SHA = "80f3c6547919b97858e61ffbe3a4990a25959f9a"
_SIZE_LIMIT_BYTES = "1000000000"


def _load_yaml(path: Path) -> dict:
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"{path.name} 不得包含 UTF-8 BOM"
    data = yaml.safe_load(raw.decode("utf-8"))
    assert isinstance(data, dict)
    return data


def _steps(job: dict) -> list[dict]:
    steps = job.get("steps") or []
    assert steps, "job 缺少 steps"
    return steps


def _step_index(steps: list[dict], predicate) -> int:
    for i, step in enumerate(steps):
        if predicate(step):
            return i
    raise AssertionError("未找到目标步骤")


def test_readthedocs_yml_is_minimal_without_build_or_redirect_commands() -> None:
    data = _load_yaml(_RTD_CFG)
    assert data == {"version": 2}, (
        "RTD 侧采用 Direct Upload（GHA 构建后上传），.readthedocs.yml 只应保留 version: 2，"
        f"实际顶层键：{sorted(data)}"
    )


@pytest.mark.parametrize("path", [_LANDING, _NOT_FOUND], ids=["landing", "404"])
def test_rtd_redirect_pages_removed(path: Path) -> None:
    assert not path.exists(), (
        f"{path.name} 属于旧 RTD 跳转层，Direct Upload 下由全量站点直接承载，不应保留"
    )


def test_build_main_uploads_prebuilt_html_to_rtd_after_build_and_size_gate() -> None:
    data = _load_yaml(_PAGES_YML)
    jobs = data["jobs"]
    assert "build-main" in jobs
    main = jobs["build-main"]
    assert main.get("if") == "github.event_name != 'pull_request'"
    assert main.get("env", {}).get("READTHEDOCS_TOKEN") == "${{ secrets.READTHEDOCS_TOKEN }}"

    steps = _steps(main)
    idx_search = _step_index(
        steps, lambda s: "invoke build-search" in str(s.get("run", ""))
    )
    idx_size_gate = _step_index(
        steps,
        lambda s: "RTD direct upload" in str(s.get("name", ""))
        and _SIZE_LIMIT_BYTES in str(s.get("run", "")),
    )
    idx_upload = _step_index(
        steps, lambda s: str(s.get("uses", "")).startswith("readthedocs/upload-action@")
    )
    assert idx_size_gate > idx_search, "RTD 体积门禁必须位于 Pagefind 构建之后"
    assert idx_upload > idx_size_gate, "RTD 上传必须位于体积门禁之后"

    upload = steps[idx_upload]
    assert upload["uses"] == f"readthedocs/upload-action@{_UPLOAD_ACTION_SHA}"
    assert upload.get("if") == "env.READTHEDOCS_TOKEN != ''"
    with_args = upload.get("with") or {}
    assert with_args.get("token") == "${{ env.READTHEDOCS_TOKEN }}"
    assert with_args.get("project-slug") == "awesome-okf"
    assert with_args.get("html") == "_build/html"

    idx_notice = _step_index(
        steps,
        lambda s: str(s.get("name", "")) == "Notify skipped Read the Docs upload",
    )
    assert steps[idx_notice].get("if") == "env.READTHEDOCS_TOKEN == ''"
    assert "::notice::" in str(steps[idx_notice].get("run", ""))


def test_build_pr_does_not_upload_to_rtd() -> None:
    data = _load_yaml(_PAGES_YML)
    pr_job = data["jobs"]["build-pr"]
    for step in _steps(pr_job):
        assert not str(step.get("uses", "")).startswith("readthedocs/upload-action@")


def test_no_step_level_if_references_secrets_context() -> None:
    data = _load_yaml(_PAGES_YML)
    for job_name, job in data["jobs"].items():
        for step in job.get("steps") or []:
            cond = str(step.get("if", ""))
            assert "secrets." not in cond, (
                f"{job_name} 的步骤 {step.get('name')!r} 在 step 级 if 中直接引用 secrets 上下文，"
                "GitHub Actions 不支持，需先映射到 job 级 env"
            )

import contextlib
import importlib.machinery
import importlib.util
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "jk-coordinate" / "scripts" / "collect"


def load_collect():
    loader = importlib.machinery.SourceFileLoader("jk_collect", str(SCRIPT))
    spec = importlib.util.spec_from_loader("jk_collect", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def summary_of(digest):
    module = load_collect()
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        module.print_summary(digest)
    return out.getvalue()


def forgejo_digest(repos):
    return {
        "instance": "test",
        "window": {"since": "2026-12-14 08:00", "until": "2026-12-15 08:00"},
        "forgejo": {
            "repos": repos,
            "items": [item for repo in repos for item in repo["items"]],
            "item_count": sum(len(repo["items"]) for repo in repos),
        },
    }


def test_summary_derives_repo_from_parent_when_item_lacks_it():
    item = {
        "number": 7, "title": "a pull request", "state": "open", "is_pr": True,
        "updated": "2026-12-14 09:00",
        "url": "https://git.example.net/jeremy/jk-skills/pulls/7",
    }
    digest = forgejo_digest([{"repo": "jeremy/jk-skills", "items": [item],
                              "open_pulls": []}])
    text = summary_of(digest)
    assert "- jeremy/jk-skills #7 [open] PR: a pull request" in text


def test_summary_derives_repo_from_url_without_parent_or_stamp():
    item = {
        "number": 12, "title": "an issue", "state": "open", "is_pr": False,
        "updated": "2026-12-14 09:00",
        "url": "https://git.example.net/jeremy/recipes-site/issues/12",
    }
    digest = forgejo_digest([])
    digest["forgejo"]["items"] = [item]
    digest["forgejo"]["item_count"] = 1
    text = summary_of(digest)
    assert "- jeremy/recipes-site #12 [open] issue: an issue" in text


def test_summary_does_not_raise_on_forgejo_items():
    item = {
        "number": 1, "title": "no repo or url", "state": "closed", "is_pr": False,
        "updated": "2026-12-14 09:00",
    }
    text = summary_of(forgejo_digest([{"repo": "jeremy/docs", "items": [item],
                                      "open_pulls": []}]))
    assert "- jeremy/docs #1 [closed] issue: no repo or url" in text

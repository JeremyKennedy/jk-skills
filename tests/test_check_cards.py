import importlib.machinery
import importlib.util
import re
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "jk-coordinate"


def load_checker():
    loader = importlib.machinery.SourceFileLoader("jk_check_cards", str(SKILL / "scripts" / "check-cards"))
    spec = importlib.util.spec_from_loader("jk_check_cards", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


CHECKER = load_checker()
TEMPLATE = re.search(
    r"````markdown\n(.*?)````", (SKILL / "references" / "triage-cards.md").read_text(encoding="utf-8"), re.S
).group(1)


def problems(reply):
    return "\n".join(CHECKER.check(reply)[0])


def test_the_documented_template_passes():
    assert problems(TEMPLATE) == ""


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        ('"Close it", "primary"', '"I\'ll close it (this session logs it)", "primary"', "first person"),
        ("root = Stack([waiting, rest])", "root = Stack([waiting])", "never used: rest"),
        ("root = Stack([shelf])", "root = Stack([shelf, gone])", "'gone' is not defined"),
        ("Friday and again today", 'Friday "again" today', "unescaped quote"),
        ('Card("Printer return"', 'Card("Three asks passed over 5 or more times"', "two cards are titled"),
        ('"Drop it (skip this release)"', '"Drop it"', "outcome in brackets"),
        ('"Move it (put the date in a note)", "secondary"', '"Move it (put the date in a note)", "primary"', "exactly one primary"),
        ('label: "Waiting since", value: "01-02"', 'label: "Since", value: "01-02"', "KeyValue rows must be"),
        ('Stat("Clean up", 2)', 'Stat("Clean up", 3)', "count says 3, the section has 2"),
        ('Badge("4 days late", "warning")', 'Badge("4 days late", "red")', "unknown tone"),
        ("### Clean up\n", "### Clean up\n\nTwo things look finished.\n", "text outside the block"),
        ("### Tasks slipping", "### Tasks", "unknown heading"),
        ("Planned for 01-02", "Planned for 01-01", "is 5 days before today"),
        ("Triage, Tue Jan 6", "Triage, Tue Feb 30", "does not match its date"),
        ("The clinic asked", "The clinic (ses_d742f272dffe) asked", "shows a session ID"),
        ("The clinic asked", "The clinic `mail` asked", "shows code formatting"),
        ("The clinic asked", "The clinic mail StkrH6OfQF4V asked", "shows a mail ID"),
        ("Form never sent", "Form in /etc/systemd/system never sent", "shows a file path"),
        ('Card("Printer return"', 'Card("Printer return (#42)"', "issue number"),
        ('"Still owed (stays open, quiet for 7 days)"', '"Finish it (this session orders the part)"', 'needs a "Still owed" button'),
        ("Courier picked it up 01-05", "[Courier](https://example.com) picked it up", "holds a link"),
        ('"Close it", "primary"', '"Keep open", "primary"', "not a recommendation"),
        ('Text("**Failed sources:** none.")', 'Details("More", [Text("none")])', "Details is not part of the layout"),
        ("### Triage, Tue Jan 6", "Here is the triage.\n\n### Triage, Tue Jan 6", "text before the first heading"),
    ],
)
def test_a_layout_mistake_is_named(old, new, expected):
    assert TEMPLATE.count(old) >= 1
    assert expected in problems(TEMPLATE.replace(old, new, 1))


def test_ordinary_words_and_links_are_not_plumbing():
    reply = TEMPLATE.replace(
        "The clinic asked",
        "Standard Stripe Station 2-2099000042340 24/7 [draft](openchamber://session/ses_d742f272dffe), the clinic asked",
    )
    assert problems(reply) == ""


def test_late_days_cross_the_new_year():
    reply = TEMPLATE.replace("Planned for 01-02", "Planned for 12-30").replace("4 days late", "7 days late")
    assert problems(reply) == ""


def test_overdue_days_are_checked_on_clean_up_cards():
    head, tail = TEMPLATE.split("### Clean up\n", 1)
    tail = re.sub(r'Badge\("[^"]*", "\w+"\)', 'Badge("9 days overdue", "warning"), Text("Both were planned for 01-02.")', tail, count=1)
    assert "is 4 days before today" in problems(head + "### Clean up\n" + tail)


def test_a_complicated_item_may_take_the_space_it_needs():
    assert problems(TEMPLATE.replace("The clinic asked", "The clinic explained why. " * 40 + "It asked")) == ""

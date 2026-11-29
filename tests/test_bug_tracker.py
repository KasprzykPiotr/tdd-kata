import pytest

from bug_tracker import BugTracker

@pytest.fixture
def tracker():
    return BugTracker()

def test_new_tracker_has_no_open_bugs(tracker):
    assert tracker.open_bugs() == []

def test_reported_bug_is_open():
    assert tracker.report("Login button does nothing")
    assert len(tracker.open_bugs()) == 1

def test_reported_returns_consecutive_ids(tracker):
    assert tracker.report("First bug") == 1
    assert tracker.report("Second bug") == 2

def test_reported_bug_has_given_title_and_severity(tracker):
    bug_id = tracker.report("Crash on checkout", "critical")
    bug = tracker.get_bug(bug_id)
    assert bug.title == "Crash on checkout"
    assert bug.severity == "critical"

def test_default_severity_is_medium(tracker):
    bug_id = tracker.report("Typo on home page")
    assert tracker.get(bug_id).severity == "medium"

def test_unknow_severity_rises_error(tracker):
    with pytest.raises(ValueError, match="Unknown bug severity"):
        tracker.report("Somthing", "blocker")

@pytest.mark.parametrize("title", ["", "  "])
def test_empty_title_rises_error(tracker, title):
    with pytest.raises(ValueError, match="Empty title"):
        tracker.report(title)

def test_getting_unkown_bug_rises_error(tracker):
    with pytest.raises(KeyError):
        tracker.get(99)

def test_closed_bug_is_not_open(tracker):
    bug_id = tracker.report("Wrong total in cart")
    tracker.close(bug_id)
    assert tracker.open_bugs() == []

def test_count_by_severity_counts_only_open_bugs(tracker):
    tracker.report("A", "high")
    second = tracker.report ("B","high")
    tracker.report("C","low")
    tracker.close(second)
    assert tracker.count_by_severity("high") == 1

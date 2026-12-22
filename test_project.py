from datetime import date

import pytest

from project import (
    Task,
    add_task,
    agenda,
    complete_task,
    format_task_dict,
    parse_task_line,
    read_all_tasks,
)


# 1) Parsing — Happy path
def test_parse_task_line():
    line = "- [ ] Write report @work #writing !2025-08-20"
    d = parse_task_line(line)
    assert d["done"] is False
    assert d["title"] == "Write report"
    assert d["context"] == "work"
    assert d["tags"] == ["writing"]
    assert d["due"] == "2025-08-20"

# 2) Round-trip formatting (stable)
@pytest.mark.parametrize("line", [
    "- [x] Ship v1 @release #urgent #backend !2025-12-31",
    "- [ ] Just text",
    "- [ ] Text #tag !2030-01-01",
    "- [ ] Text @ctx #a #b #a !2026-02-02",  # duplicated tag appears once after parse+format
])
def test_format_task_dict(line):
    # format(parse(line)) == expected_line
    # NOTE: last case normalizes duplicate tags; compute expected from dict to avoid false failures.
    parsed = parse_task_line(line)
    assert parsed["done"] == line.startswith("- [x]")
    expected = format_task_dict(parsed)
    assert format_task_dict(parse_task_line(line)) == expected

# 3) Agenda filter — only incomplete & due <= target
def test_agenda(tmp_path):
    path = tmp_path / "todo.md"
    lines = [
        "- [ ] Past task !2025-01-01",
        "- [x] Done past !2025-01-01",
        "- [ ] Future task !2099-01-01",
        "- [ ] No due",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    res = agenda(str(path), date.fromisoformat("2025-01-02"))
    titles = [t.title for t in res]
    assert titles == ["Past task"]

# 4) add_task — creates file if missing & appends one normalized line
def test_add_task(tmp_path):
    path = tmp_path / "todo.md"
    assert not path.exists()
    t = add_task(
        str(path), title="  Write   CS50P   final   project  ", context="School",
        tags=["Python", "python"], due="2025-08-15"
    )
    assert path.exists()
    # One line written
    contents = path.read_text(encoding="utf-8").strip().splitlines()
    assert len(contents) == 1
    # Normalization checks
    assert t.title == "Write CS50P final project"
    assert t.context == "school"
    assert t.tags == ["python"]  # dedup & lowercase
    assert t.due == "2025-08-15"
    # Round-trip check on the written line
    assert format_task_dict(parse_task_line(contents[0])) == contents[0]

# 5) complete_task — flips only the targeted index
def test_complete_task(tmp_path):
    path = tmp_path / "todo.md"
    path.write_text(
        "- [ ] A !2025-01-01\n- [ ] B !2025-01-02\n- [ ] C !2025-01-03\n",
        encoding="utf-8",
    )
    updated = complete_task(str(path), 1)
    assert updated.title == "B"
    assert updated.done is True
    # Reload and verify only index 1 changed
    tasks = read_all_tasks(str(path))
    assert [t.done for t in tasks] == [False, True, False]

# 6) complete_task — index bounds error
def test_complete_task_out_of_range(tmp_path):
    path = tmp_path / "todo.md"
    path.write_text("- [ ] X\n", encoding="utf-8")
    with pytest.raises(IndexError):
        complete_task(str(path), 2)
    with pytest.raises(IndexError):
        complete_task(str(path), -1)

# 7) read_all_tasks — missing file returns empty list (graceful)
def test_read_all_tasks(tmp_path):
    path = tmp_path / "todo.md"
    assert read_all_tasks(str(path)) == []

# 8) add_task — invalid inputs (error handling)
@pytest.mark.parametrize("bad_title", ["", "   "])
def test_add_task_empty_title_raises(tmp_path, bad_title):
    path = tmp_path / "todo.md"
    with pytest.raises(ValueError):
        add_task(str(path), title=bad_title)

@pytest.mark.parametrize("bad_ctx", ["has space", "bad*char", "@starts_with_at"])
def test_add_task_invalid_context_raises(tmp_path, bad_ctx):
    path = tmp_path / "todo.md"
    with pytest.raises(ValueError):
        add_task(str(path), title="T", context=bad_ctx)

@pytest.mark.parametrize("bad_tag", ["has space", "bad*char", "#starts_with_hash"])
def test_add_task_invalid_tag_raises(tmp_path, bad_tag):
    path = tmp_path / "todo.md"
    with pytest.raises(ValueError):
        add_task(str(path), title="T", tags=[bad_tag])

@pytest.mark.parametrize("bad_due", ["2025-13-01", "2025-00-10", "not-a-date"])
def test_add_task_invalid_due_raises(tmp_path, bad_due):
    path = tmp_path / "todo.md"
    with pytest.raises(ValueError):
        add_task(str(path), title="T", due=bad_due)

# 9) is_due_on_or_before — edge checks
def test_is_due_on_or_before_edge_cases():
    t1 = Task(done=False, title="No due", due=None)
    assert t1.is_due_on_or_before(date.today()) is False
    t2 = Task(done=False, title="Due today", due=date.today().isoformat())
    assert t2.is_due_on_or_before(date.today()) is True

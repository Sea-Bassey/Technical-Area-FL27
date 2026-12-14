import os, re

SRC = os.path.join(os.path.dirname(__file__), "..", "src", "ta.cpp")


def test_flat_table_only_before_a_scrolling_table():
    # flat_table() sets a child-window flag for the next window. Only a table that scrolls opens one; before any other
    # table the flag leaks to the next window begun, and a hover tip crashed on it (0.99.64).
    lines = open(SRC, encoding="utf-8").read().split("\n")
    bad = []
    for i, line in enumerate(lines):
        if "flat_table();" not in line or line.lstrip().startswith("//"):
            continue
        after = " ".join(lines[i:i + 3])
        m = re.search(r"BeginTable\(([^;]*)", after[after.index("flat_table();"):])
        if not m or "ScrollY" not in m.group(1):
            bad.append(i + 1)
    assert not bad, "flat_table() before a table that does not scroll, at ta.cpp lines %s" % bad

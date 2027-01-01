import io
from contextlib import redirect_stdout
from unittest.mock import patch

import pytest

from xit2md import main, xit2md_text

input_ = """[ ] Open
[x] Checked
[@] Ongoing
[~] Obsolete
[?] In Question

Named Group
[ ] This #item #has=tags
[ ] This is a longer
    description text
    split over
    multiple lines
[ ] Do this soon -> 2022-01-31
[ ] !! This is important
[ ] ! All #the=things -> 2022-12
[~] ! Obsolete, important,
    multi-line

[ ] Item 1
[ ] Item 2
"""

expected = """[//]: # (unnamed group)
- [ ] Open
- [x] Checked
- [ ] Ongoing
- [x] ~Obsolete~
- [ ] In Question

# Named Group
- [ ] This #item #has=tags
- [ ] This is a longer
      description text
      split over
      multiple lines
- [ ] Do this soon -> 2022-01-31
- [ ] **!! This is important**
- [ ] **! All #the=things -> 2022-12**
- [x] ~**! Obsolete, important,
      multi-line**~

[//]: # (unnamed group)
- [ ] Item 1
- [ ] Item 2
"""


def test_all():
    assert xit2md_text(input_) == expected


def test_heading_level():
    assert "\nNamed Group\n" in xit2md_text(input_, heading_level=0)
    assert "\n### Named Group\n" in xit2md_text(input_, heading_level=3)
    assert "\n###### Named Group\n" in xit2md_text(input_, heading_level=42)


def test_markdown_comments():
    assert xit2md_text(input_, comment_style="md") == expected


def test_html_comments_separate_unnamed_groups():
    text = "[ ] First\n\n[x] Second\n\nNamed\n[ ] Third\n"
    assert xit2md_text(text, heading_level=2, comment_style="html") == (
        "<!-- unnamed group -->\n- [ ] First\n\n"
        "<!-- unnamed group -->\n- [x] Second\n\n"
        "## Named\n- [ ] Third\n"
    )


def test_invalid_comment_style():
    with pytest.raises(ValueError, match="comment_style"):
        xit2md_text("Named\n[ ] Task\n", comment_style="unknown")


def test_cli_html_comments(capsys):
    with patch("sys.argv", ["xit2md", "--comment-style", "html"]):
        with patch("sys.stdin", io.StringIO("[ ] Task\n")):
            assert main() == 0
    assert capsys.readouterr().out == "<!-- unnamed group -->\n- [ ] Task\n"


def test_cli():
    with patch("sys.argv", ["xit2md", "--heading-level", "1"]):
        with patch("sys.stdin", io.StringIO(input_)):
            with io.StringIO() as buf, redirect_stdout(buf):
                assert main() == 0
                assert buf.getvalue() == expected


def test_cli_stdin_is_tty():
    with patch("sys.argv", ["xit2md"]):
        with patch("sys.stdin.isatty", return_value=True):
            with io.StringIO() as buf, redirect_stdout(buf):
                assert main() == 0
                assert (
                    "Convert a checklist in [x]it! format to markdown task lists"
                    in buf.getvalue().strip()
                )

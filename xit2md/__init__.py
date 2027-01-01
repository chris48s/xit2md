import argparse
import sys
from functools import partial

from stage_left import parse_text
from stage_left.types import State

from .__version__ import __version__

_COMMENT_STYLES = {
    # https://www.markdownguide.org/hacks/#comments
    "md": "[//]: # (unnamed group)",
    "html": "<!-- unnamed group -->",
}


def _get_description(item):
    lines = item.description.split("\n")
    description = "\n".join([lines[0]] + [f"      {line}" for line in lines[1:]])
    if item.priority > 0:
        description = f"**{description}**"
    return description


def _get_heading(title, heading_level):
    if heading_level == 0:
        return title
    return f"{'#' * heading_level} " + title


def xit2md_text(text, heading_level=1, comment_style="md"):
    """Convert a [x]it string to a markdown task list
    https://www.markdownguide.org/extended-syntax/#task-lists

    Args:
        text (str): String containing a todo list in [x]it format
        heading_level (int): A number 0 to 6.
            Group titles will be represented using this heading level
            https://www.markdownguide.org/basic-syntax/#headings
            Default: ``1``
        comment_style (str): Use Markdown (``md``) or HTML
            (``html``) comments to separate unnamed groups.
            Default: ``md``

    Returns:
        str: String containing markdown task lists
    """
    if comment_style not in _COMMENT_STYLES:
        raise ValueError("comment_style must be 'md' or 'html'")

    out = []
    parsed = parse_text(text)
    for group in parsed:
        if group.title:
            if heading_level > 6:
                out.append(_get_heading(group.title, 6))
            else:
                out.append(_get_heading(group.title, heading_level))
        else:
            out.append(_COMMENT_STYLES[comment_style])

        for item in group.items:
            if item.state == State.CHECKED:
                out.append("- [x] " + _get_description(item))
            elif item.state == State.OBSOLETE:
                out.append("- [x] ~" + _get_description(item) + "~")
            else:
                out.append("- [ ] " + _get_description(item))
        out.append("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(
        description="Convert a checklist in [x]it! format to markdown task lists",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Input file, if empty stdin is used",
        type=argparse.FileType("r"),
        default=sys.stdin,
    )

    def check_int_range(min_, max_, value):
        ivalue = int(value)
        if ivalue < min_ or ivalue > max_:
            raise argparse.ArgumentTypeError(f"must be in the range {min_}-{max_}")
        return ivalue

    parser.add_argument(
        "--heading-level",
        type=partial(check_int_range, 0, 6),
        required=False,
        default=1,
        help="A number 0 to 6. Group titles will be represented using this heading level (default: 1)",
    )

    parser.add_argument(
        "--comment-style",
        choices=tuple(_COMMENT_STYLES),
        default="md",
        help="Comment style for unnamed groups (default: md)",
    )

    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )

    args = parser.parse_args()

    if args.file.isatty():
        parser.print_help()
        return 0

    sys.stdout.write(
        xit2md_text(
            args.file.read(),
            heading_level=args.heading_level,
            comment_style=args.comment_style,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Command Line

```
usage: xit2md [-h] [--heading-level HEADING_LEVEL] [--comment-style {md,html}]
              [--version]
              [file]

Convert a checklist in [x]it! format to markdown task lists

positional arguments:
  file                  Input file, if empty stdin is used

options:
  -h, --help            show this help message and exit
  --heading-level HEADING_LEVEL
                        A number 0 to 6. Group titles will be represented
                        using this heading level (default: 1)
  --comment-style {md,html}
                        Comment style for unnamed groups (default: md)
  --version             show program's version number and exit
```

# Library

```
xit2md_text(text, heading_level=1, comment_style='md')
    Convert a [x]it string to a markdown task list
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

```

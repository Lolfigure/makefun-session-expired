# This file is an entry for the make.fun bounty
# 'Your Session Has Expired: The One-Line Version That Hurts'.
# The whole program is a session-expired message
# delivered in a single line.
# The line was checked against the bounty's rules.

"""Print the one-line session-expired bounty entry.

The entry keeps its complete message in one constant.
Running this module writes that message to standard output.
"""

LINE = "Your session has expired. The 47 minutes you just spent filling in this form have expired with it, and no, we did not save a draft."


def main():
    """Check the bounty length limit, then print the entry line."""
    assert len(LINE) <= 199
    print(LINE)
    # Save the judge's entry file only when its output directory is available.
    from pathlib import Path

    output_dir = Path('/output')
    if output_dir.is_dir():
        (output_dir / 'entry.txt').write_text(LINE + '\n')


if __name__ == '__main__':
    main()

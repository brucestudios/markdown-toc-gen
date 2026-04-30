import argparse
import re
import sys
from pathlib import Path

def extract_headings(content, levels=None):
    """
    Extract headings from Markdown content.
    Returns a list of tuples (level, text, anchor).
    """
    # Pattern to match Markdown headings (atx style: # Heading)
    pattern = r'^(#{1,6})\s+(.+)$'
    headings = []
    for i, line in enumerate(content.splitlines()):
        match = re.match(pattern, line)
        if match:
            hashes, heading_text = match.groups()
            level = len(hashes)
            if levels is not None and level not in levels:
                continue
            # Generate anchor: lowercase, replace non-alphanumeric with hyphens, remove leading/trailing hyphens
            anchor = re.sub(r'[^\w\s-]', '', heading_text).strip().lower()
            anchor = re.sub(r'[-\s]+', '-', anchor)
            headings.append((level, heading_text.strip(), anchor))
    return headings

def generate_toc(headings, indent_spaces=2):
    """
    Generate a Markdown TOC from the list of headings.
    """
    if not headings:
        return ""
    toc_lines = []
    for level, text, anchor in headings:
        indent = " " * indent_spaces * (level - 1)
        toc_lines.append(f"{indent}- [{text}](#{anchor})")
    return "\n".join(toc_lines)

def main():
    parser = argparse.ArgumentParser(description="Generate a table of contents for a Markdown file.")
    parser.add_argument("file", help="Path to the Markdown file")
    parser.add_argument("-l", "--levels", default="1-6", help="Heading levels to include (e.g., '1-3' or '2,4'). Default: '1-6'")
    parser.add_argument("-i", "--indent", type=int, default=2, help="Indentation per level (number of spaces). Default: 2")
    parser.add_argument("--insert", action="store_true", help="Insert the TOC into the file (at the beginning)")
    parser.add_argument("--no-anchor", action="store_true", help="Do not generate anchor links (just plain text)")
    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")

    args = parser.parse_args()

    # Parse levels
    levels_set = None
    if args.levels:
        parts = args.levels.split(',')
        levels = []
        for part in parts:
            if '-' in part:
                start, end = part.split('-')
                levels.extend(range(int(start), int(end)+1))
            else:
                levels.append(int(part))
        levels_set = set(levels)

    # Read the file
    file_path = Path(args.file)
    if not file_path.is_file():
        print(f"Error: File '{file_path}' not found.", file=sys.stderr)
        sys.exit(1)

    try:
        content = file_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    # Extract headings
    headings = extract_headings(content, levels_set)

    # Generate TOC
    toc = generate_toc(headings, args.indent)

    if args.no_anchor:
        # Remove the anchor links, just plain text with indentation
        lines = toc.splitlines()
        plain_lines = []
        for line in lines:
            # Remove the link part: we have "- [text](#anchor)" -> we want just "text" with indentation
            # But note: we want to keep the indentation and the dash? Actually, without anchor we might just want the text.
            # However, the requirement is to not generate anchor links. We can change the line to just the text with the same indentation.
            # Let's do: for each line, we remove the link markdown and leave the text (with the same indentation and the dash?).
            # Example: "  - [Introduction](#introduction)" -> "  - Introduction"
            # We can do a simple replacement: remove the link pattern but keep the text inside the brackets.
            # We'll use a regex to replace "[text](#anchor)" with "text"
            import re
            plain_line = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', line)
            plain_lines.append(plain_line)
        toc = "\n".join(plain_lines)

    if args.insert:
        # Insert the TOC at the beginning of the file, after a comment if we want? We'll just insert at the very beginning.
        # But note: some files might have a shebang? We are dealing with Markdown, so no shebang.
        new_content = toc + "\n\n" + content
        try:
            file_path.write_text(new_content, encoding="utf-8")
            print(f"TOC inserted into '{file_path}'.")
        except Exception as e:
            print(f"Error writing file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Print the TOC to stdout
        if toc:
            print(toc)
        else:
            print("No headings found.", file=sys.stderr)

if __name__ == "__main__":
    main()
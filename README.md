# Markdown TOC Generator

A Python command-line tool to generate a table of contents for Markdown files.

## Features

- Automatically extracts headings from Markdown files
- Generates a TOC in Markdown format
- Supports customizable indentation (spaces or tabs)
- Option to include or exclude specific heading levels
- Can insert the TOC directly into the Markdown file (optional)

## Installation

```bash
pip install markdown-toc-gen
```

## Usage

### Basic usage

Generate a TOC for a Markdown file and print it to stdout:

```bash
markdown-toc-gen input.md
```

### Specify heading levels

Only include headings from level 2 to 3:

```bash
markdown-toc-gen -l 2-3 input.md
```

### Insert TOC into the file

Insert the generated TOC at the beginning of the file (after a comment marker if desired):

```bash
markdown-toc-gen --insert input.md
```

### Custom indentation

Use 4 spaces for indentation (default is 2 spaces):

```bash
markdown-toc-gen -i 4 input.md
```

## Options

```
usage: markdown-toc-gen [-h] [-l LEVELS] [-i INDENT] [--insert] [--no-anchor] [--version] file

Generate a table of contents for a Markdown file.

positional arguments:
  file                  Path to the Markdown file

optional arguments:
  -h, --help            show this help message and exit
  -l LEVELS, --levels LEVELS
                        Heading levels to include (e.g., '1-3' or '2,4'). Default: '1-6'
  -i INDENT, --indent INDENT
                        Indentation per level (number of spaces). Default: 2
  --insert              Insert the TOC into the file (at the beginning)
  --no-anchor           Do not generate anchor links (just plain text)
  --version             show program's version number and exit
```

## Example

Given a Markdown file `example.md`:

```markdown
# Introduction

This is the introduction.

## Background

Some background information.

### Deep Dive

More details.

## Conclusion

Wrap up.
```

Running:

```bash
markdown-toc-gen example.md
```

Output:

```markdown
- [Introduction](#introduction)
  - [Background](#background)
    - [Deep Dive](#deep-dive)
  - [Conclusion](#conclusion)
```

## License

MIT
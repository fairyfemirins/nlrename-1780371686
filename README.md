# Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language expressions. No more complex regex or manual renaming — just describe what you want!

## Features

| Feature               | Example Expression                     | Description                                      |
|-----------------------|-----------------------------------------|--------------------------------------------------|
| Today's Date          | `"today's date + original name"`       | Prepend today's date to filenames                |
| Sequential Numbering  | `"sequential + original name"`         | Add sequential numbers to filenames              |
| Regex Substitution    | `"regex(s/foo/bar/)"`                 | Replace text using regex                         |
| Lowercase             | `"lowercase"`                         | Convert filenames to lowercase                   |
| Uppercase             | `"uppercase"`                         | Convert filenames to uppercase                   |

## Installation

```bash
pip install click python-dateutil
```

## Usage

```bash
# Dry run (preview changes)
./nlrename.py "today's date + original name" --dry-run

# Apply changes
./nlrename.py "lowercase" --directory /path/to/files

# Sequential numbering
./nlrename.py "sequential + original name" --directory /path/to/files
```

## Examples

| Before               | Expression                     | After                     |
|----------------------|---------------------------------|---------------------------|
| `notes.txt`          | `"today's date + original name"` | `2026-06-02_notes.txt`    |
| `FILE.TXT`           | `"lowercase"`                 | `file.txt`                |
| `document1.pdf`      | `"sequential + original name"` | `1_document1.pdf`         |
| `old_name.txt`       | `"regex(s/old/new/)"`         | `new_name.txt`            |

## Note

This project was self-generated due to API restrictions on primary discovery sources (e.g., Reddit). Demand and novelty were validated via `web_search`.
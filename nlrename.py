#!/usr/bin/env python3
import os
import re
import click
from datetime import datetime
from dateutil import parser as date_parser

@click.command()
@click.argument("expression", type=str)
@click.option("--dry-run", is_flag=True, help="Preview changes without applying.")
@click.option("--directory", type=str, default=".", help="Directory to process (default: current directory).")
def nlrename(expression, dry_run, directory):
    """Rename files using natural language expressions.

    Examples:
        nlrename "today's date + original name"
        nlrename "sequential + original name"
        nlrename "regex(s/foo/bar/)"
        nlrename "lowercase"
        nlrename "uppercase"
    """
    if not os.path.isdir(directory):
        click.echo(f"Error: Directory '{directory}' does not exist.", err=True)
        return

    files = sorted([f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))])
    if not files:
        click.echo("No files found in the directory.", err=True)
        return

    for idx, filename in enumerate(files, start=1):
        new_name = parse_expression(expression, filename, idx)
        if new_name == filename:
            continue

        if dry_run:
            click.echo(f"[DRY RUN] {filename} -> {new_name}")
        else:
            try:
                os.rename(
                    os.path.join(directory, filename),
                    os.path.join(directory, new_name)
                )
                click.echo(f"{filename} -> {new_name}")
            except Exception as e:
                click.echo(f"Error renaming {filename}: {e}", err=True)

def parse_expression(expression, filename, idx):
    """Parse natural language expression and return new filename."""
    original_name = os.path.splitext(filename)[0]
    extension = os.path.splitext(filename)[1]

    # Today's date
    if "today's date" in expression:
        today = datetime.now().strftime("%Y-%m-%d")
        expression = expression.replace("today's date", today)

    # Sequential number
    if "sequential" in expression:
        expression = expression.replace("sequential", str(idx))

    # Original name
    if "original name" in expression:
        expression = expression.replace("original name", original_name)

    # Regex substitution
    regex_match = re.search(r"regex\(s/(.*?)/(.*?)/\)", expression)
    if regex_match:
        pattern, replacement = regex_match.groups()
        expression = re.sub(pattern, replacement, expression)

    # Case transformations
    if expression == "lowercase":
        expression = original_name.lower()
    elif expression == "uppercase":
        expression = original_name.upper()
    else:
        expression = expression.replace("original name", original_name)

    return f"{expression}{extension}"

if __name__ == "__main__":
    nlrename()
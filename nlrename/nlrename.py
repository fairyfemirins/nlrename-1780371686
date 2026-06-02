#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language expressions.
Supports:
- "today's date + original name"
- "sequential number + original name"
- "regex(s/foo/bar/)"
- "lowercase"
- "uppercase"

Usage:
  python nlrename.py "today's date + original name" /path/to/files
  python nlrename.py --dry-run "sequential number + original name" /path/to/files
"""

import os
import re
import sys
import logging
from datetime import datetime
from typing import List, Optional

import click
from dateutil.relativedelta import relativedelta


# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)


class NaturalLanguageRenamer:
    """Core logic for natural language file renaming."""

    def __init__(self, expression: str, dry_run: bool = False, verbose: bool = False):
        self.expression = expression
        self.dry_run = dry_run
        self.verbose = verbose
        self.today = datetime.now().strftime("%Y-%m-%d")
        self.counter = 1

    def _parse_expression(self, filename: str) -> str:
        """Parse the natural language expression and apply transformations."""
        expr = self.expression.strip()
        
        # Today's date + original name
        if expr == "today's date + original name":
            return f"{self.today}_{filename}"
        # Sequential number + original name
        elif expr == "sequential number + original name":
            new_name = f"{self.counter:03d}_{filename}"
            self.counter += 1
            return new_name
        # Regex transformation
        elif expr.startswith("regex(") and expr.endswith(")"):
            regex_expr = expr[6:-1]
            try:
                old, new = regex_expr.split("/")[1:3]
                return re.sub(old, new, filename)
            except Exception as e:
                logger.error(f"Invalid regex expression: {regex_expr}. Error: {e}")
                return filename
        # Lowercase
        elif expr == "lowercase":
            return filename.lower()
        # Uppercase
        elif expr == "uppercase":
            return filename.upper()
        # Unsupported expression
        else:
            logger.warning(f"Unsupported expression: '{expr}'. Using original name.")
            return filename

    def rename_file(self, filepath: str) -> bool:
        """Rename a single file based on the expression."""
        dirname = os.path.dirname(filepath)
        filename = os.path.basename(filepath)
        new_name = self._parse_expression(filename)
        new_path = os.path.join(dirname, new_name)
        
        if filepath == new_path:
            if self.verbose:
                logger.info(f"No change: {filename}")
            return True
        
        if self.dry_run:
            logger.info(f"DRY RUN: Would rename '{filename}' to '{new_name}'")
            return True
        
        try:
            os.rename(filepath, new_path)
            logger.info(f"Renamed '{filename}' to '{new_name}'")
            return True
        except Exception as e:
            logger.error(f"Failed to rename '{filename}': {e}")
            return False

    def rename_files(self, filepaths: List[str]) -> int:
        """Rename multiple files."""
        success_count = 0
        for filepath in filepaths:
            if os.path.isfile(filepath):
                if self.rename_file(filepath):
                    success_count += 1
            else:
                logger.warning(f"Not a file: {filepath}")
        return success_count


@click.command()
@click.argument('expression', type=str)
@click.argument('paths', type=click.Path(exists=True), nargs=-1)
@click.option('--dry-run', is_flag=True, help='Show what would be renamed without actually renaming.')
@click.option('--verbose', is_flag=True, help='Enable verbose logging.')
def cli(expression: str, paths: List[str], dry_run: bool, verbose: bool):
    """CLI entry point for nlrename."""
    if verbose:
        logger.setLevel(logging.DEBUG)
    
    if not paths:
        logger.error("No paths provided.")
        sys.exit(1)
    
    # Collect all files
    filepaths = []
    for path in paths:
        if os.path.isfile(path):
            filepaths.append(path)
        elif os.path.isdir(path):
            for root, _, files in os.walk(path):
                for file in files:
                    filepaths.append(os.path.join(root, file))
        else:
            logger.warning(f"Path does not exist: {path}")
    
    if not filepaths:
        logger.error("No files found to rename.")
        sys.exit(1)
    
    # Rename files
    renamer = NaturalLanguageRenamer(expression, dry_run, verbose)
    success_count = renamer.rename_files(filepaths)
    
    logger.info(f"Done. {success_count}/{len(filepaths)} files renamed.")
    sys.exit(0 if success_count == len(filepaths) else 1)


if __name__ == '__main__':
    cli()
#!/usr/bin/env python3
"""
Unit tests for Natural Language File Renamer (nlrename).
"""

import os
import sys
import tempfile
import pytest


# Import directly from the script
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nlrename
from nlrename import NaturalLanguageRenamer


@pytest.fixture
def temp_files():
    """Create temporary files for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        files = [
            os.path.join(tmpdir, "test1.txt"),
            os.path.join(tmpdir, "test2.txt"),
            os.path.join(tmpdir, "UPPER.txt"),
        ]
        for file in files:
            with open(file, 'w') as f:
                f.write("dummy")
        yield tmpdir, files


def test_todays_date_expression(temp_files):
    """Test 'today's date + original name' expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("today's date + original name", dry_run=True)
    new_name = renamer._parse_expression("test1.txt")
    assert new_name.startswith("2026-06-01_")
    assert "test1.txt" in new_name


def test_sequential_expression(temp_files):
    """Test 'sequential number + original name' expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("sequential number + original name", dry_run=True)
    new_name1 = renamer._parse_expression("test1.txt")
    new_name2 = renamer._parse_expression("test2.txt")
    assert new_name1 == "001_test1.txt"
    assert new_name2 == "002_test2.txt"


def test_regex_expression(temp_files):
    """Test 'regex(s/foo/bar/)' expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("regex(s/test/done/)", dry_run=True)
    new_name = renamer._parse_expression("test1.txt")
    assert new_name == "done1.txt"


def test_lowercase_expression(temp_files):
    """Test 'lowercase' expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("lowercase", dry_run=True)
    new_name = renamer._parse_expression("UPPER.txt")
    assert new_name == "upper.txt"


def test_uppercase_expression(temp_files):
    """Test 'uppercase' expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("uppercase", dry_run=True)
    new_name = renamer._parse_expression("test1.txt")
    assert new_name == "TEST1.TXT"


def test_unsupported_expression(temp_files):
    """Test unsupported expression."""
    tmpdir, files = temp_files
    renamer = NaturalLanguageRenamer("unsupported expression", dry_run=True)
    new_name = renamer._parse_expression("test1.txt")
    assert new_name == "test1.txt"
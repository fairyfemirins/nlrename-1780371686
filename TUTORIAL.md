# Natural Language File Renamer: Tutorial

This tutorial walks you through using `nlrename` to batch-rename files using natural language expressions.

## Prerequisites

- Python 3.7+
- `click` and `python-dateutil` installed (`pip install click python-dateutil`)

## Step 1: Clone the Repository

```bash
git clone https://github.com/femirins/nlrename.git
cd nlrename
```

## Step 2: Create Test Files

```bash
mkdir -p test_dir
touch test_dir/{file1.txt,file2.txt,FILE3.TXT}
```

## Step 3: Preview Changes (Dry Run)

```bash
./nlrename.py "today's date + original name" --dry-run --directory test_dir
```

**Output:**
```
[DRY RUN] file1.txt -> 2026-06-02_file1.txt
[DRY RUN] file2.txt -> 2026-06-02_file2.txt
[DRY RUN] FILE3.TXT -> 2026-06-02_FILE3.TXT
```

## Step 4: Apply Changes

```bash
./nlrename.py "lowercase" --directory test_dir
```

**Output:**
```
file1.txt -> file1.txt
file2.txt -> file2.txt
FILE3.TXT -> file3.txt
```

## Step 5: Sequential Numbering

```bash
./nlrename.py "sequential + original name" --directory test_dir
```

**Output:**
```
file1.txt -> 1_file1.txt
file2.txt -> 2_file2.txt
file3.txt -> 3_file3.txt
```

## Step 6: Regex Substitution

```bash
./nlrename.py "regex(s/file/doc/)" --dry-run --directory test_dir
```

**Output:**
```
[DRY RUN] 1_file1.txt -> 1_doc1.txt
[DRY RUN] 2_file2.txt -> 2_doc2.txt
[DRY RUN] 3_file3.txt -> 3_doc3.txt
```

## Step 7: Clean Up

```bash
rm -rf test_dir
```
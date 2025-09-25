# Misspell a Name

A Python solution for finding dictionary words that differ from given names by exactly one character.

## Overview

This program takes a list of names and finds all valid dictionary words that can be created by changing exactly one letter in each name (single character substitution).

**Example:**
- Input: "John"
- Possible outputs: "Join", "Joon", "Torn", etc. (if they exist in the dictionary)

## How It Works

1. Takes each name from the input list
2. Generates all possible single-character substitutions
3. Checks which substitutions match valid dictionary words
4. Returns the matching words

## Features

- Handles any length of names
- Uses comprehensive dictionary validation
- Efficient single-character substitution algorithm
- Clean, readable output format

## Source

This solution addresses the coding challenge from:
https://github.com/squillero/computer-sciences/tree/master/Python/exams/misspell

## Usage

```python
# Example usage
python misspell_name.py
```

The program will process the provided names and display all valid dictionary words that differ by exactly one character.
---
title: voikkospell(1) - Linux man page
source: "https://linux.die.net/man/1/voikkospell"
---

# voikkospell(1) - Linux man page

## Name

voikkospell - test program for Voikko spell checker

## Synopsis

**voikkospell** [ *options* ]

## Description

**voikkospell** is a test program for spell checking functionality in libvoikko, library of Finnish language tools. It reads words from stdin (one word on a line) and print them to stdout, adding "C: " in front of correct words and "W: " in front of incorrect words.

Common options of different Voikko test programs are listed in COMMON OPTIONS.

## Options

**-m**
: Prints morphological analysis info (A:) for recognized words.

**-t**
: Prints only "C" or "W" instead of typical full output.

**-s**
: Prints suggestions (S:) for incorrectly spelled words.

**-c** *n*
: Set cache size parameter to *n* . -1 disables the cache and 0 is the default. For checking large amounts of unsorted text you may want to set *n* to 5 to get better performance.

**-x** *c*
: Like **voikkospell -s** but output is printed on one line separated by character *c* without "C", "W" or "S" in front of the words. If *c* is not defined words are separated by space and suggestions that have spaces in them are not printed.

**-l**
: Prints a list of available dictionary variants and exits. The first variant is the default to be used when no specific variant has been requested.

**ignore_nonwords=** *n*
**accept_first_uppercase=** *n*
**accept_extra_hyphens=** *n*
**accept_missing_hyphens=** *n*
**ocr_suggestions=** *n*
: Set the value of the specified boolean option. *n* can be either 0 (false) or 1 (true).

## Common Options

**-p** *directory*
: (voikkospell, voikkohyphenate, voikkogc) Look from *directory* before the standard locations when searching for dictionary files.

**-d** *variant*
: (voikkospell, voikkohyphenate, voikkogc) Use dictionary variant *variant* instead of the default dictionary variant.

**ignore_dot=** *n*
: (voikkospell, voikkohyphenate)

**ignore_numbers=** *n*
: (voikkospell, voikkohyphenate)  
  Set the value of the specified boolean option. *n* can be either 0 (false) or 1 (true).

## Author

voikkospell and this manual page were written by Harri Pitk[:a]nen ([hatapitk@iki.fi](mailto:hatapitk@iki.fi)).
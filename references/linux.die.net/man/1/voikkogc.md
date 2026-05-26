---
title: voikkogc(1) - Linux man page
source: "https://linux.die.net/man/1/voikkogc"
---

# voikkogc(1) - Linux man page

## Name

voikkogc - test program for Voikko grammar checker

## Synopsis

**voikkogc** [ *options* ]

## Description

**voikkogc** is a test program for grammar checking functionality in libvoikko, library of Finnish language tools. It reads sentences or paragraphs from stdin (one per line) and print the results to stdout. The results are structures containing information about grammar errors found in the input paragraph.

## Options

**--tokenize**
: Instead of looking for grammar errors, split input into tokens. The tokens are prefixed by type: "W" is a word, "P" is punctuation, "S" is whitespace, "U" is unknown and "E" is a prefix for error messages.

**--split-sentences**
: Instead of looking for grammar errors, split input into sentences. The sentences are prefixed by type: "B" means that end of sentence is a probably correct, "P" means that end of sentence is a possibly correct (but probably this and the next identified sentence should be joined) and "E" means that sentence ends at the end of input.

**accept_titles=** *n*
**accept_unfinished_paragraphs=** *n*
**accept_bulleted_lists=** *n*
: Set the value of the specified boolean option.

**explanation_language=** *langcode*
: Print human readable error explanation in the specified language.

## Bugs

Human readable error explanations are printed in UTF-8 regardless of current locale settings.

## Author

voikkogc and this manual page were written by Harri Pitk[:a]nen ([hatapitk@iki.fi](mailto:hatapitk@iki.fi)).
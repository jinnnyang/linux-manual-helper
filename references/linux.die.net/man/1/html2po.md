---
title: html2po(1) - Linux man page
source: "https://linux.die.net/man/1/html2po"
---

# html2po(1) - Linux man page

## Name

html2po - convert HTML files to Gettext PO localization files

## Synopsis

**html2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-P|--pot] [-u|--untagged] [--keepcomments] [--duplicates *DUPLICATESTYLE* ]

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/html2po](http://translate.sourceforge.net/wiki/toolkit/html2po) for examples and usage instructions

## Options

--version
: show program's version number and exit

-h/--help
: show this help message and exit

--manpage
: output a manpage based on the help

--progress
: show progress as: dots, none, bar, names, verbose

--errorlevel
: show errorlevel as: none, message, exception, traceback

-i/--input
: read from INPUT in htm, html, xhtml formats

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po, pot formats

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

-u/--untagged
: include untagged sections

--keepcomments
: preserve html comments as translation notes in the output

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
---
title: ts2po(1) - Linux man page
source: "https://linux.die.net/man/1/ts2po"
---

# ts2po(1) - Linux man page

## Name

ts2po - convert Qt Linguist (.ts) files to Gettext PO localization files

## Synopsis

**ts2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-P|--pot] [--duplicates *DUPLICATESTYLE* ]

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/ts2po](http://translate.sourceforge.net/wiki/toolkit/ts2po) for examples and usage instructions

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
: read from INPUT in ts format

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po, pot formats

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
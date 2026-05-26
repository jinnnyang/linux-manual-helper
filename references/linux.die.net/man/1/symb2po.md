---
title: symb2po(1) - Linux man page
source: "https://linux.die.net/man/1/symb2po"
---

# symb2po(1) - Linux man page

## Name

symb2po - Convert Symbian localisation files to Gettext PO localization files.

## Synopsis

**symb2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [-P|--pot] [--duplicates *DUPLICATESTYLE* ]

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
: read from INPUT in r01 format

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po, pot formats

-t/--template
: read from TEMPLATE in

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
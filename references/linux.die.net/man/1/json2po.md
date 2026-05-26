---
title: json2po(1) - Linux man page
source: "https://linux.die.net/man/1/json2po"
---

# json2po(1) - Linux man page

## Name

json2po - Convert JSON files to Gettext PO localization files

## Synopsis

**json2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [-P|--pot] [--filter *FILTER* ] [--duplicates *DUPLICATESTYLE* ]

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
: read from INPUT in json format

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po, pot formats

-t/--template
: read from TEMPLATE in json format

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

--filter
: leaves to extract e.g. 'name,desc': (default: extract everything)

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
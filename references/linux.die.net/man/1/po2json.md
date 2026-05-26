---
title: po2json(1) - Linux man page
source: "https://linux.die.net/man/1/po2json"
---

# po2json(1) - Linux man page

## Name

po2json - Convert Gettext PO localization files to JSON files

## Synopsis

**po2json** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [--fuzzy] [--nofuzzy]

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
: read from INPUT in po, pot formats

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in json format

-t/--template
: read from TEMPLATE in json format

--fuzzy
: use translations marked fuzzy

--nofuzzy
: don't use translations marked fuzzy (default)
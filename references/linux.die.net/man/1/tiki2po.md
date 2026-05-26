---
title: tiki2po(1) - Linux man page
source: "https://linux.die.net/man/1/tiki2po"
---

# tiki2po(1) - Linux man page

## Name

tiki2po - Convert TikiWiki's language.php files to GetText PO files.

## Synopsis

**tiki2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [--include-unused]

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
: read from INPUT in php format

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po, pot formats

--include-unused
: Include strings in the unused section
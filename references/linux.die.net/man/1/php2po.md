---
title: php2po(1) - Linux man page
source: "https://linux.die.net/man/1/php2po"
---

# php2po(1) - Linux man page

## Name

php2po - convert PHP localization files to Gettext PO localization files

## Synopsis

**php2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [-P|--pot] [--duplicates *DUPLICATESTYLE* ]

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/php2po](http://translate.sourceforge.net/wiki/toolkit/php2po) for examples and usage instructions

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

-t/--template
: read from TEMPLATE in php format

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
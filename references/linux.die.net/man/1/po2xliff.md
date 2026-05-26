---
title: po2xliff(1) - Linux man page
source: "https://linux.die.net/man/1/po2xliff"
---

# po2xliff(1) - Linux man page

## Name

po2xliff - convert Gettext PO localization files to XLIFF localization files

## Synopsis

**po2xliff** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [-P|--pot]

## Description

see: [http://translate.sourceforge.net/wiki/toolkit/po2xliff](http://translate.sourceforge.net/wiki/toolkit/po2xliff) for examples and usage instructions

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
: write to OUTPUT in xlf format

-t/--template
: read from TEMPLATE in xlf format

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)
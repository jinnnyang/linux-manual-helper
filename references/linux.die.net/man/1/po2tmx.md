---
title: po2tmx(1) - Linux man page
source: "https://linux.die.net/man/1/po2tmx"
---

# po2tmx(1) - Linux man page

## Name

po2tmx - convert Gettext PO localization files to a TMX (Translation Memory eXchange) file

## Synopsis

**po2tmx** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-l|--language *LANG* ] [--source-language *LANG* ]

## Description

see: [http://translate.sourceforge.net/wiki/toolkit/po2tmx](http://translate.sourceforge.net/wiki/toolkit/po2tmx) for examples and usage instructions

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
: write to OUTPUT in tmx format

-l/--language
: set target language code (e.g. af-ZA) [required]

--source-language
: set source language code (default: en)
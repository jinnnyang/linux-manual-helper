---
title: pocompile(1) - Linux man page
source: "https://linux.die.net/man/1/pocompile"
---

# pocompile(1) - Linux man page

## Name

pocompile - Compile XLIFF and Gettext PO localization files into Gettext MO (Machine Object) files

## Synopsis

**pocompile** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [--fuzzy] [--nofuzzy]

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/pocompile](http://translate.sourceforge.net/wiki/toolkit/pocompile) for examples and usage instructions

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
: read from INPUT in xlf, po, pot formats

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in mo format

--fuzzy
: use translations marked fuzzy

--nofuzzy
: don't use translations marked fuzzy (default)
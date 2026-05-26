---
title: po2html(1) - Linux man page
source: "https://linux.die.net/man/1/po2html"
---

# po2html(1) - Linux man page

## Name

po2html - convert Gettext PO localization files to HTML files

## Synopsis

**po2html** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [--fuzzy] [--nofuzzy]

## Description

see: [http://translate.sourceforge.net/wiki/toolkit/po2html](http://translate.sourceforge.net/wiki/toolkit/po2html) for examples and usage instructions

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
: write to OUTPUT in xhtml, htm, html formats

-t/--template
: read from TEMPLATE in xhtml, htm, html formats

--fuzzy
: use translations marked fuzzy

--nofuzzy
: don't use translations marked fuzzy (default)
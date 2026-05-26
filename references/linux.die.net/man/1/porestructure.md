---
title: porestructure(1) - Linux man page
source: "https://linux.die.net/man/1/porestructure"
---

# porestructure(1) - Linux man page

## Name

porestructure - Restructure Gettxt PO files produced by poconflicts into the original directory tree for merging using pomerge

## Synopsis

**porestructure** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT*

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/porestructure](http://translate.sourceforge.net/wiki/toolkit/porestructure) for examples and usage instructions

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
: read from INPUT in po format

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in po format
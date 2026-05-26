---
title: moz2po(1) - Linux man page
source: "https://linux.die.net/man/1/moz2po"
---

# moz2po(1) - Linux man page

## Name

moz2po - convert Mozilla .dtd and .properties files to Gettext PO localization files

## Synopsis

**moz2po** [--version] [-h|--help] [--manpage] [--progress *PROGRESS* ] [--errorlevel *ERRORLEVEL* ] [-i|--input] *INPUT* [-x|--exclude *EXCLUDE* ] [-o|--output] *OUTPUT* [-t|--template *TEMPLATE* ] [-P|--pot] [--duplicates *DUPLICATESTYLE* ]

## Description

See: [http://translate.sourceforge.net/wiki/toolkit/moz2po](http://translate.sourceforge.net/wiki/toolkit/moz2po) for examples and usage instructions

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
: read from INPUT in it, ini, dtd, rdf, *, inc, js, properties, manifest formats

-x/--exclude
: exclude names matching EXCLUDE from input paths

-o/--output
: write to OUTPUT in it.po, it.pot, ini.po, ini.pot, manifest, dtd.po, dtd.pot, rdf, *, js, inc.po, inc.pot, properties.po, properties.pot formats

-t/--template
: read from TEMPLATE in it, manifest, rdf, js, *, dtd, inc, properties, ini formats

-P/--pot
: output PO Templates (.pot) rather than PO files (.po)

--duplicates
: what to do with duplicate strings (identical source text): merge, msgctxt (default: 'msgctxt')
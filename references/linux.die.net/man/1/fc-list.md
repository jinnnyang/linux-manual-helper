---
title: "fc-list(1): available fonts - Linux man page"
source: "https://linux.die.net/man/1/fc-list"
---

# fc-list(1) - Linux man page

## Name

fc-list - list available fonts

## Synopsis

**fc-list** [ **-vVh** ] [ **--verbose** ] [ **[ -f** *format* **] [ --format** *format* **]** ] [ **--version** ] [ **--help** ]

[ *pattern* **[** *element...* **]** ]

## Description

**fc-list** lists fonts and styles available on the system for applications using fontconfig. If any elements are specified, only those are printed. Otherwise family and style are printed, unless verbose output is requested.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-v**

Print verbose output of the whole font pattern for each match, or *element* s if any is provided.

**-f**

Format output according to the format specifier *format* .

**-V**

Show version of the program and exit.

**-h**

Show summary of options.
*pattern*
: If this argument is set, only fonts matching *pattern* are displayed.

*element*
: If set, the *element* property is displayed for matching fonts.

## Examples

**fc-list**

: Lists all font faces.

**fc-list :lang=hi**
: Lists font faces that cover Hindi.

**fc-list : family style file spacing**
: Lists the filename and spacing value for each font face. '':'' is an empty pattern that matches all fonts.

## See Also

**[fc-match](https://linux.die.net/man/1/fc-match)** (1) **[fcfontlist](https://linux.die.net/man/3/fcfontlist)** (3) **[fcpatternformat](https://linux.die.net/man/3/fcpatternformat)** (3) **[fc-cat](https://linux.die.net/man/1/fc-cat)** (1) **[fc-cache](https://linux.die.net/man/1/fc-cache)** (1) **[fc-query](https://linux.die.net/man/1/fc-query)** (1) **[fc-scan](https://linux.die.net/man/1/fc-scan)** (1)

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was written by Keith Packard <[keithp@keithp.com](mailto:keithp@keithp.com)> and Josselin Mouette <[joss@debian.org](mailto:joss@debian.org)>.

## Referenced By

**[fonts-conf](https://linux.die.net/man/5/fonts-conf)** (5), **[frysk-fonts-conf](https://linux.die.net/man/5/frysk-fonts-conf)** (5), **[xfd](https://linux.die.net/man/1/xfd)** (1)
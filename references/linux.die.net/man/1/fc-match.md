---
title: "fc-match(1): match available fonts - Linux man page"
source: "https://linux.die.net/man/1/fc-match"
---

# fc-match(1) - Linux man page

## Name

fc-match - match available fonts

## Synopsis

**fc-match** [ **-asvVh** ] [ **--all** ] [ **--sort** ] [ **--verbose** ] [ **[ -f** *format* **] [ --format** *format* **]** ] [ **--version** ] [ **--help** ]

[ *pattern* **[** *element...* **]** ]

## Description

**fc-match** matches *pattern* (empty pattern by default) using the normal fontconfig matching rules to find the best font available. If **--sort** is given, the sorted list of best matching fonts is displayed. The **--all** option works like **--sort** except that no pruning is done on the list of fonts.

If any elements are specified, only those are printed. Otherwise short file name, family, and style are printed, unless verbose output is requested.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-a**

Displays sorted list of best matching fonts, but do not do any pruning on the list.

**-s**

Displays sorted list of best matching fonts.

**-v**

Print verbose output of the whole font pattern for each match, or *element* s if any is provided.

**-f**

Format output according to the format specifier *format* .

**-V**

Show version of the program and exit.

**-h**

Show summary of options.
*pattern*
: Displays fonts matching *pattern* (uses empty pattern by default).

*element*
: If set, the *element* property is displayed for matching fonts.

## See Also

**[fc-list](https://linux.die.net/man/1/fc-list)** (1) **[fcfontmatch](https://linux.die.net/man/3/fcfontmatch)** (3) **[fcfontsort](https://linux.die.net/man/3/fcfontsort)** (3) **[fcpatternformat](https://linux.die.net/man/3/fcpatternformat)** (3) **[fc-cat](https://linux.die.net/man/1/fc-cat)** (1) **[fc-cache](https://linux.die.net/man/1/fc-cache)** (1) **[fc-query](https://linux.die.net/man/1/fc-query)** (1) **fc-scal** (1)

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was updated by Patrick Lam <[plam@csail.mit.edu](mailto:plam@csail.mit.edu)>.

## Referenced By

**[fc-scan](https://linux.die.net/man/1/fc-scan)** (1), **[fonts-conf](https://linux.die.net/man/5/fonts-conf)** (5), **[frysk-fonts-conf](https://linux.die.net/man/5/frysk-fonts-conf)** (5)
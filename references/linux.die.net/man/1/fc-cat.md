---
title: "fc-cat(1): read font info cache files - Linux man page"
source: "https://linux.die.net/man/1/fc-cat"
---

# fc-cat(1) - Linux man page

## Name

fc-cat - read font information cache files

## Synopsis

**fc-cat** [ **-rvVh** ] [ **--recurse** ] [ **--verbose** ] [ **--version** ] [ **--help** ]

[ **[** *fonts-cache-2-files* **] [** *dirs* **]** *...* ]

## Description

**fc-cat** reads the font information from cache files or related to font directories and emits it in ASCII form.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-r**

Recurse into subdirectories.

**-v**

Be verbose.

**-h**

Show summary of options.

**-V**

Show version of the program and exit.

## See Also

**[fc-cache](https://linux.die.net/man/1/fc-cache)** (1) **[fc-list](https://linux.die.net/man/1/fc-list)** (1) **[fc-match](https://linux.die.net/man/1/fc-match)** (1) **[fc-query](https://linux.die.net/man/1/fc-query)** (1) **[fc-scan](https://linux.die.net/man/1/fc-scan)** (1)

The fontconfig user's guide, in HTML format: */usr/share/doc/fontconfig/fontconfig-user.html* .

## Author

This manual page was written by Patrick Lam <[plam@mit.edu](mailto:plam@mit.edu)>.

## Referenced By

**[fonts-conf](https://linux.die.net/man/5/fonts-conf)** (5)
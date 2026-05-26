---
title: "rpmdev-diff(1): manual page for rpmdev-diff - Linux man page"
source: "https://linux.die.net/man/1/rpmdev-diff"
---

# rpmdev-diff(1) - Linux man page

## Name

rpmdev-diff - manual page for rpmdev-diff version 1.3

## Synopsis

**rpmdev-diff** [ *OPTION* ]... [ *DIFF_OPTIONS* ] *FROM-ARCHIVE TO-ARCHIVE*

## Description

rpmdev-diff diffs contents of two archives.

See **[rpmdev-extract](https://linux.die.net/man/1/rpmdev-extract)** (1) for information about supported archive types.

## Options

**-c** , **--contents**

: Diff contents of files in archives. This is the default.

**-l** , **--list**
: Diff lists of files in archives.

**-L** , **--long-list**
: Diff long lists (akin to find **-ls** ) of files in archives.

**-h** , **--help**
: Print help message and exit.

**-v** , **--version**
: Print version information and exit.

diff-options
: Options passed to **[diff](https://linux.die.net/man/1/diff)** (1). The first repeated argument of the above or the first argument starting with a '-' but not one of the above starts diff-options, the first one not starting with it ends them. Default: **-Nup** (in addition to **-r** which will always be passed) in contents only mode, **-U0** in list only modes.

A combination of **-l** , **-L** , and **-c** may be specified.

## Reporting Bugs

Report bugs to <[https://bugzilla.redhat.com/](https://bugzilla.redhat.com/)>.

## Copyright

Copyright © 2004-2009 Ville Skyttä <[ville.skytta@iki.fi](mailto:ville.skytta@iki.fi)> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
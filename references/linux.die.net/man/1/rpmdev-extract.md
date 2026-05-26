---
title: rpmdev-extract(1) - Linux man page
source: "https://linux.die.net/man/1/rpmdev-extract"
---

# rpmdev-extract(1) - Linux man page

## Name

rpmdev-extract - manual page for rpmdev-extract version 1.7

## Synopsis

**rpmdev-extract** [ *OPTION* ]... *ARCHIVE* ...

## Description

rpmdev-extract extracts various archives in "tar xvf" style.

Depending on availability of external (un)archiver programs, the following archive types are supported: ace, ar/deb, arj, cab/exe, cpio, lha, rar, rpm, tar, zip/jar, zoo.

## Options

**-q**

Suppress output.

**-f**

Force overwriting existing files.

**-C** DIR

Change to directory DIR before extracting.

**-h**

Print help message and exit.

**-v**

Print version information and exit.

## Reporting Bugs

Report bugs to <[http://bugzilla.redhat.com/](http://bugzilla.redhat.com/)>.

## Copyright

Copyright © 2004-2009 Ville Skyttä <ville.skytta at iki.fi> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## Referenced By

**[rpmdev-diff](https://linux.die.net/man/1/rpmdev-diff)** (1)
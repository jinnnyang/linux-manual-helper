---
title: rpmdev-bumpspec(1) - Linux man page
source: "https://linux.die.net/man/1/rpmdev-bumpspec"
---

# rpmdev-bumpspec(1) - Linux man page

## Name

rpmdev-bumpspec - manual page for rpmdev-bumpspec version 1.0.6

## Synopsis

**rpmdev-bumpspec** [ *OPTION* ]... *SPECFILE* ...

## Description

rpmdev-bumpspec bumps release tags in specfiles.

## Options

**-h** , **--help**
: show this help message and exit

**-c** COMMENT, **--comment** = *COMMENT*
: changelog comment (default: "- rebuilt")

**-u** USERSTRING, **--userstring** = *USERSTRING*
: user name+email string (default: output from ***[rpmdev-packager](https://linux.die.net/man/1/rpmdev-packager)** (1)* )

**-r** , **--rightmost**
: bump the rightmost integer or add a .1

**-V** , **--verbose**
: more output

**-v** , **--version**
: output version number and exit

## Copyright

Copyright © 2005-2009 Fedora Project This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
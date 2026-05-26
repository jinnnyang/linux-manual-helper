---
title: desktop2menu(1) - Linux man page
source: "https://linux.die.net/man/1/desktop2menu"
---

# desktop2menu(1) - Linux man page

## Name

desktop2menu - convert .desktop files to .menu files

## Synopsis

**desktop2menu** *OPTIONS PACKAGE SECTION [FILES]*

## Description

desktop2menu converts freedesktop.org desktop files into menu files used by Debian and its derivatives and by Mandriva. It is meant to be called by **packer** although it can be called directly.

## Options

At least one option is required.

**-d**
: Generate a Debian menu files

**-m**
: Generate a Mandriva menu file

**-s**
: Print to stdout instead of writing to a file

**PACKAGE**
: The package that the menu file is part of

**SECTION**
: The section that the menu file should go into

## Author

Written by Daniel Milstein, who may be contacted at dmilstein at the domain users.sourceforge.net.

## See Also

***packer** (1)*
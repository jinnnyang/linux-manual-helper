---
title: gsf-vba-dump(1) - Linux man page
source: "https://linux.die.net/man/1/gsf-vba-dump"
---

# gsf-vba-dump(1) - Linux man page

## Name

gsf-vba-dump - extract Visual Basic for Applications macros

## Synopsis

**gsf-vba-dump** [ *FILE* ]...

## Description

This manual page briefly documents the **gsf-vba-dump** command.

Various Microsoft binary data formats, including Excel (.xls), Word (.doc) and PowerPoint (.ppt) can embed macro code streams. These macro streams are in P-code (intermediate language) compiled from Visual Basic for Applications (VBA).

The **gsf-vba-dump** utility extracts these macro streams.

## Bugs

Macro extraction from Powerpoint (.ppt) files has not been implemented yet.

## License

**gsf-vba-dump** is licensed under the terms of version 2.1 of the GNU Lesser General Public License (LGPL) as published by the Free Software Foundation. For information on this license look at the source code that came with the software or see the GNU project page.

## Authors

**gsf-vba-dump** 's primary author is Jody Goldberg <[jody@gnome.org](mailto:jody@gnome.org)>.

The initial version of this manpage was written by J.H.M. Dassen (Ray) <[jdassen@debian.org](mailto:jdassen@debian.org)>.

## See Also

**[gnumeric](https://linux.die.net/man/1/gnumeric)** (1)

The Gnumeric homepage.

The GNOME project page.

Wikipedia, Visual Basic for Applications.
---
title: dpkg-distaddfile(1) - Linux man page
source: "https://linux.die.net/man/1/dpkg-distaddfile"
---

# dpkg-distaddfile(1) - Linux man page

## Name

dpkg-distaddfile - add entries to debian/files

## Synopsis

**dpkg-distaddfile** [ *options* ] *filename section priority*

## Description

**dpkg-distaddfile** adds an entry for a named file to **debian/files** .

It takes three non-option arguments, the filename and the section and priority for the **.changes** file.

The filename should be specified relative to the directory where **dpkg-genchanges** will expect to find the files, usually **..** , rather than being a pathname relative to the current directory when **dpkg-distaddfile** is run.

## Options

**-f** *fileslistfile*
: Read or write the list of files to be uploaded here, rather than using **debian/files** .

**-h** , **--help**
: Show the usage message and exit.

**--version**
: Show the version and exit.

## Files

**debian/files**
: The list of generated files which are part of the upload being prepared. **dpkg-distaddfile** can be used to add additional files.

## Authors

Copyright © 1995-1996 Ian Jackson  
Copyright © 2000 Wichert Akkerman

This is free software; see the GNU General Public Licence version 2 or later for copying conditions. There is NO WARRANTY.
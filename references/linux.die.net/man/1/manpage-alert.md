---
title: manpage-alert(1) - Linux man page
source: "https://linux.die.net/man/1/manpage-alert"
---

# manpage-alert(1) - Linux man page

## Name

manpage-alert - check for binaries without corresponding manpages

## Synopsis

**manpage-alert** *[path list]*  
**manpage-alert --help|--version**

## Description

**manpage-alert** searches the given list of paths for binaries without corresponding manpages.

If no paths are specified on the command line, the path list */bin /sbin /usr/bin /usr/sbin /usr/games* will be assumed.

## Options

**--help** , **-h** Show a summary of options.

**--version** , **-v**
: Show version and copyright information.

## Author

**manpage-alert** was written by Branden Robinson and modified by Julian Gilbey <[jdg@debian.org](mailto:jdg@debian.org)> and Adam D. Barratt <[debian-bts@adam-barratt.org.uk](mailto:debian-bts@adam-barratt.org.uk)> (who also wrote this manpage) for the devscripts package.

This manpage and the associated program are licensed under the terms of the GPL, version 2 or later.
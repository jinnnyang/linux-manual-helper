---
title: ntfsfix(8) - Linux man page
source: "https://linux.die.net/man/8/ntfsfix"
---

# ntfsfix(8) - Linux man page

## Name

ntfsfix - fix common errors and force Windows to check NTFS

## Synopsis

**ntfsfix** [ *options* ] *device*

## Description

**ntfsfix** is a utility that fixes some common NTFS problems. **ntfsfix** is **NOT** a Linux version of chkdsk. It only repairs some fundamental NTFS inconsistencies, resets the NTFS journal file and schedules an NTFS consistency check for the first boot into Windows.

You may run **ntfsfix** on an NTFS volume if you think it was damaged by Windows or some other way and it cannot be mounted.

## Options

Below is a summary of all the options that **ntfsfix** accepts. Nearly all options have two equivalent names. The short name is preceded by **-** and the long name is preceded by **--** . Any single letter options, that don't take an argument, can be combined into a single command, e.g. **-fv** is equivalent to **-f -v** . Long named options can be abbreviated to any unique prefix of their name.

**-h** , **--help**
: Show a list of options with a brief description of each one.

**-V** , **--version**
: Show the version number, copyright and license

## Bugs

There are no known problems with **ntfsfix** . If you find a bug please send an email describing the problem to the development team:  
[ntfs-3g-devel@lists.sf.net](mailto:ntfs-3g-devel@lists.sf.net)

## Authors

**ntfsfix** was written by Anton Altaparmakov, with contributions from Szabolcs Szakacsits. It was ported to ntfs-3g by Erik Larsson and Jean-Pierre Andre.

## Availability

**ntfsfix** is part of the **ntfs-3g** package and is available from:  
[http://www.tuxera.com/community/](http://www.tuxera.com/community/)

The manual pages are available online at:  
http://man.linux-ntfs.org/

## See Also

**[mkntfs](https://linux.die.net/man/8/mkntfs)** (8), **[ntfsprogs](https://linux.die.net/man/8/ntfsprogs)** (8)
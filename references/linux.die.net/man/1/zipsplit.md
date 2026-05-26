---
title: zipsplit(1) - Linux man page
source: "https://linux.die.net/man/1/zipsplit"
---

# zipsplit(1) - Linux man page

## Name

zipsplit - split a zipfile into smaller zipfiles

## Synopsis

*zipsplit* [ **-t** ] [ **-i** ] [ **-p** ] [ **-s** ] [ **-n size** ] [ **-r room** ] [ **-b path** ] [ **-h** ] [ **-v** ] [ **-L** ] zipfile

## Arguments

zipfile Zipfile to split.

## Options

**-t**

Report how many files it will take, but don't make them.

**-i**

Make index (zipsplit.idx) and count its size against first zip file.
**-n** size
: Make zip files no larger than "size" (default = 36000).

**-r** room
: Leave room for "room" bytes on the first disk (default = 0).

**-b** path
: Use path for the output zip files.

**-p**

Pause between output zip files.

**-s**

Do a sequential split even if it takes more zip files.

**-h**

Show a short help.

**-v**

Show version information.

**-L**

Show software license.

## Description

*zipsplit* reads a zipfile and splits it into smaller zipfiles.

## Examples

To be filled in.

## Bugs

Does not yet support large (> 2 GB) or split archives.

## See Also

**[zip](https://linux.die.net/man/1/zip)** (1), **[unzip](https://linux.die.net/man/1/unzip)** (1)

## Author

Info-ZIP
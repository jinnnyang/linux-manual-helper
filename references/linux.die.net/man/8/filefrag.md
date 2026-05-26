---
title: "filefrag(8): report on file fragmentation - Linux man page"
source: "https://linux.die.net/man/8/filefrag"
---

# filefrag(8) - Linux man page

## Name

filefrag - report on file fragmentation

## Synopsis

**filefrag** [ **-Bbsvx** ] [ *files...* ]

## Description

**filefrag** reports on how badly fragmented a particular file might be. It makes allowances for indirect blocks for ext2 and ext3 filesystems, but can be used on files for any filesystem.

The **filefrag** program initially attempts to get the extent information using FIEMAP ioctl which is more efficient and faster. If FIEMAP is not supported then filefrag will fall back to using FIBMAP.

## Options

**-B**
: Force the use of the older FIBMAP ioctl instead of the FIEMAP ioctl for testing purposes.

**-b**
: Use 1024 byte blocksize for the output.

**-s**
: Sync the file before requesting the mapping.

**-v**
: Be verbose when checking for file fragmentation.

**-x**
: Display mapping of extended attributes.

## Author

**filefrag** was written by Theodore Ts'o <[tytso@mit.edu](mailto:tytso@mit.edu)>.
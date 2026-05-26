---
title: dumpe2fs(8) - Linux man page
source: "https://linux.die.net/man/8/dumpe2fs"
---

# dumpe2fs(8) - Linux man page

## Name

dumpe2fs - dump ext2/ext3/ext4 filesystem information

## Synopsis

**dumpe2fs** [ **-bfhixV** ] [ **-o superblock= *superblock*** *] [ **-o blocksize= *blocksize* ] *device****

## Description

**dumpe2fs** prints the super block and blocks group information for the filesystem present on *device.*

**dumpe2fs** is similar to Berkeley's **dumpfs** program for the BSD Fast File System.

## Options

**-b**
: print the blocks which are reserved as bad in the filesystem.

**-o superblock= *superblock***
: use the block *superblock* when examining the filesystem. This option is not usually needed except by a filesystem wizard who is examining the remains of a very badly corrupted filesystem.

**-o blocksize= *blocksize***
: use blocks of *blocksize* bytes when examining the filesystem. This option is not usually needed except by a filesystem wizard who is examining the remains of a very badly corrupted filesystem.

**-f**
: force dumpe2fs to display a filesystem even though it may have some filesystem feature flags which dumpe2fs may not understand (and which can cause some of dumpe2fs's display to be suspect).

**-h**
: only display the superblock information and not any of the block group descriptor detail information.

**-i**
: display the filesystem data from an image file created by **e2image** , using *device* as the pathname to the image file.

**-x**
: print the detailed group information block numbers in hexadecimal format

**-V**
: print the version number of **dumpe2fs** and exit.

## Bugs

You need to know the physical filesystem structure to understand the output.

## Author

**dumpe2fs** was written by Remy Card <[Remy.Card@linux.org](mailto:Remy.Card@linux.org)>. It is currently being maintained by Theodore Ts'o <[tytso@alum.mit.edu](mailto:tytso@alum.mit.edu)>.

## Availability

**dumpe2fs** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* , ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* , ***[tune2fs](https://linux.die.net/man/8/tune2fs)** (8)*

## Referenced By

**[badblocks](https://linux.die.net/man/8/badblocks)** (8), **[debuge4fs](https://linux.die.net/man/8/debuge4fs)** (8), **[debugfs](https://linux.die.net/man/8/debugfs)** (8), **[e2freefrag](https://linux.die.net/man/8/e2freefrag)** (8), **[e2image](https://linux.die.net/man/8/e2image)** (8), **[e4fsck](https://linux.die.net/man/8/e4fsck)** (8), **[e4image](https://linux.die.net/man/8/e4image)** (8), **[ext2online](https://linux.die.net/man/8/ext2online)** (8), **[mke4fs](https://linux.die.net/man/8/mke4fs)** (8), **[tune4fs](https://linux.die.net/man/8/tune4fs)** (8)
---
title: mklost+found(8) - Linux man page
source: "https://linux.die.net/man/8/mklost+found"
---

# mklost+found(8) - Linux man page

## Name

mklost+found - create a lost+found directory on a mounted Linux second extended file system

## Synopsis

**mklost+found**

## Description

**mklost+found** is used to create a *lost+found* directory in the current working directory on a Linux second extended file system. There is normally a *lost+found* directory in the root directory of each filesystem.

**mklost+found** pre-allocates disk blocks to the *lost+found* directory so that when ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* is being run to recover a filesystem, it does not need to allocate blocks in the filesystem to store a large number of unlinked files. This ensures that **e2fsck** will not have to allocate data blocks in the filesystem during recovery.

## Options

There are none.

## Author

**mklost+found** has been written by Remy Card <[Remy.Card@linux.org](mailto:Remy.Card@linux.org)>. It is currently being maintained by Theodore Ts'o <[tytso@alum.mit.edu](mailto:tytso@alum.mit.edu)>.

## Bugs

There are none :-)

## Availability

**mklost+found** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* , ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)*
---
title: e2label(8) - Linux man page
source: "https://linux.die.net/man/8/e2label"
---

# e2label(8) - Linux man page

## Name

e2label - Change the label on an ext2/ext3/ext4 filesystem

## Synopsis

**e2label** *device* [ *new-label* ]

## Description

**e2label** will display or change the filesystem label on the ext2, ext3, or ext4 filesystem located on *device.*

If the optional argument *new-label* is not present, **e2label** will simply display the current filesystem label.

If the optional argument *new-label* is present, then **e2label** will set the filesystem label to be *new-label* . Ext2 filesystem labels can be at most 16 characters long; if *new-label* is longer than 16 characters, **e2label** will truncate it and print a warning message.

It is also possible to set the filesystem label using the **-L** option of ***[tune2fs](https://linux.die.net/man/8/tune2fs)** (8)* .

## Author

**e2label** was written by Theodore Ts'o ([tytso@mit.edu](mailto:tytso@mit.edu)).

## Availability

**e2label** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* , ***[tune2fs](https://linux.die.net/man/8/tune2fs)** (8)*

## Referenced By

**[fstab](https://linux.die.net/man/5/fstab)** (5), **[mount](https://linux.die.net/man/8/mount)** (8)
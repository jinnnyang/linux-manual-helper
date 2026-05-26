---
title: "lsattr(1): file attribs on EXT2 - Linux man page"
source: "https://linux.die.net/man/1/lsattr"
---

# lsattr(1) - Linux man page

## Name

lsattr - list file attributes on a Linux second extended file system

## Synopsis

**lsattr** [ **-RVadv** ] [ *files...* ]

## Description

**lsattr** lists the file attributes on a second extended file system. See ***[chattr](https://linux.die.net/man/1/chattr)** (1)* for a description of the attributes and what they mean.

## Options

**-R**
: Recursively list attributes of directories and their contents.

**-V**
: Display the program version.

**-a**
: List all files in directories, including files that start with '.'.

**-d**
: List directories like other files, rather than listing their contents.

**-v**
: List the file's version/generation number.

## Author

**lsattr** was written by Remy Card <[Remy.Card@linux.org](mailto:Remy.Card@linux.org)>. It is currently being maintained by Theodore Ts'o <[tytso@alum.mit.edu](mailto:tytso@alum.mit.edu)>.

## Bugs

There are none :-).

## Availability

**lsattr** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[chattr](https://linux.die.net/man/1/chattr)** (1)*
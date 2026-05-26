---
title: "hdel(1): delete both forks of HFS file - Linux man page"
source: "https://linux.die.net/man/1/hdel"
---

# hdel(1) - Linux man page

## Name

hdel - delete both forks of an HFS file

## Synopsis

hdel *hfs-path* [...]

## Description

**hdel** deletes files from the current HFS volume. Both forks (resource and data) of each named file are removed, freeing space for other files.

## See Also

***[hfsutils](https://linux.die.net/man/1/hfsutils)** (1)* , ***[hrmdir](https://linux.die.net/man/1/hrmdir)** (1)*

## Files

$HOME/.hcwd

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>
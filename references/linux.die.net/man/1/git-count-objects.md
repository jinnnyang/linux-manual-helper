---
title: git-count-objects(1) - Linux man page
source: "https://linux.die.net/man/1/git-count-objects"
---

# git-count-objects(1) - Linux man page

## Name

git-count-objects - Count unpacked number of objects and their disk consumption

## Synopsis

*git count-objects* [-v]

## Description

This counts the number of unpacked object files and disk space consumed by them, to help you decide when it is a good time to repack.

## Options

-v, --verbose

: In addition to the number of loose objects and disk space consumed, it reports the number of in-pack objects, number of packs, disk space consumed by those packs, and number of objects that can be removed by running git prune-packed.

## Author

Written by Junio C Hamano < **[gitster@pobox.com](mailto:gitster@pobox.com)** [1] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[gitster@pobox.com](mailto:gitster@pobox.com)
: [mailto:gitster@pobox.com](mailto:gitster@pobox.com)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)
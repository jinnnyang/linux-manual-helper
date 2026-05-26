---
title: git-prune-packed(1) - Linux man page
source: "https://linux.die.net/man/1/git-prune-packed"
---

# git-prune-packed(1) - Linux man page

## Name

git-prune-packed - Remove extra objects that are already in pack files

## Synopsis

*git prune-packed* [-n|--dry-run] [-q|--quiet]

## Description

This program searches the $GIT_OBJECT_DIR for all objects that currently exist in a pack file as well as the independent object directories.

All such extra objects are removed.

A pack is a collection of objects, individually compressed, with delta compression applied, stored in a single file, with an associated index file.

Packs are used to reduce the load on mirror systems, backup engines, disk storage, etc.

## Options

-n, --dry-run

: Don't actually remove any objects, only show those that would have been removed.

-q, --quiet
: Squelch the progress indicator.

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by Ryan Anderson < **[ryan@michonline.com](mailto:ryan@michonline.com)** [2] >

## See Also

**[git-pack-objects](https://linux.die.net/man/1/git-pack-objects)** (1) **[git-repack](https://linux.die.net/man/1/git-repack)** (1)

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[ryan@michonline.com](mailto:ryan@michonline.com)
: [mailto:ryan@michonline.com](mailto:ryan@michonline.com)

## Referenced By

**[git-pack-redundant](https://linux.die.net/man/1/git-pack-redundant)** (1)
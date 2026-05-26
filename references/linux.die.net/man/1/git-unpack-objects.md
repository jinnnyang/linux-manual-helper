---
title: git-unpack-objects(1) - Linux man page
source: "https://linux.die.net/man/1/git-unpack-objects"
---

# git-unpack-objects(1) - Linux man page

## Name

git-unpack-objects - Unpack objects from a packed archive

## Synopsis

*git unpack-objects* [-n] [-q] [-r] [--strict] <pack-file

## Description

Read a packed archive (.pack) from the standard input, expanding the objects contained within and writing them into the repository in "loose" (one object per file) format.

Objects that already exist in the repository will **not** be unpacked from the pack-file. Therefore, nothing will be unpacked if you use this command on a pack-file that exists within the target repository.

See **[git-repack](https://linux.die.net/man/1/git-repack)** (1) for options to generate new packs and replace existing ones.

## Options

-n

: Dry run. Check the pack file without actually unpacking the objects.

-q
: The command usually shows percentage progress. This flag suppresses it.

-r
: When unpacking a corrupt packfile, the command dies at the first corruption. This flag tells it to keep going and make the best effort to recover as many objects as possible.

--strict
: Don't write objects with broken content or links.

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by Junio C Hamano

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)
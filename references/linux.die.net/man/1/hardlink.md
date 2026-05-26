---
title: hardlink(1) - Linux man page
source: "https://linux.die.net/man/1/hardlink"
---

# hardlink(1) - Linux man page

## Name

hardlink - Consolidate duplicate files via hardlinks

## Synopsis

**hardlink** [ **-c** ] [ **-n** ] [ **-v** ] [ **-vv** ] [ **-h** ] directory1 [ directory2 ... ]

## Description

This manual page documents **hardlink** , a program which consolidates duplicate files in one or more directories using hardlinks.

**hardlink** traverses one or more directories searching for duplicate files. When it finds duplicate files, it uses one of them as the master. It then removes all other duplicates and places a hardlink for each one pointing to the master file. This allows for conservation of disk space where multiple directories on a single filesystem contain many duplicate files.

Since hard links can only span a single filesystem, **hardlink** is only useful when all directories specified are on the same filesystem.

## Options

**-c**
: Compare only the contents of the files being considered for consolidation. Disregards permission, ownership and other differences.

**-n**
: Do not perform the consolidation; only print what would be changed.

**-v**
: Print summary after hardlinking.

**-vv**
: Print every hardlinked file and bytes saved. Also print summary after hardlinking.

**-h**
: Show help.

## Author

**hardlink** was written by Jakub Jelinek <[jakub@redhat.com](mailto:jakub@redhat.com)>.

Man page written by Brian Long.

Man page updated by Jindrich Novy <[jnovy@redhat.com](mailto:jnovy@redhat.com)>

## Referenced By

**[febootstrap-minimize](https://linux.die.net/man/8/febootstrap-minimize)** (8)
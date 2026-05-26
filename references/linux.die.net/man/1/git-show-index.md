---
title: "git-show-index(1): packed archive index - Linux man page"
source: "https://linux.die.net/man/1/git-show-index"
---

# git-show-index(1) - Linux man page

## Name

git-show-index - Show packed archive index

## Synopsis

*git show-index* < idx-file

## Description

Reads given idx file for packed git archive created with *git pack-objects* command, and dumps its contents.

The information it outputs is subset of what you can get from *git verify-pack -v* ; this command only shows the packfile offset and SHA1 of each object.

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
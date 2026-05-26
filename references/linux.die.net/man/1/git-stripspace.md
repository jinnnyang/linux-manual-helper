---
title: "git-stripspace(1): Filter out empty lines - Linux man page"
source: "https://linux.die.net/man/1/git-stripspace"
---

# git-stripspace(1) - Linux man page

## Name

git-stripspace - Filter out empty lines

## Synopsis

*git stripspace* [-s | --strip-comments] < <stream>

## Description

Remove multiple empty lines, and empty lines at beginning and end.

## Options

-s, --strip-comments

: In addition to empty lines, also strip lines starting with *#* .

<stream>
: Byte stream to act on.

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)
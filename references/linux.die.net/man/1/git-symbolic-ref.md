---
title: "git-symbolic-ref(1): Read/modify symbolic refs - Linux man page"
source: "https://linux.die.net/man/1/git-symbolic-ref"
---

# git-symbolic-ref(1) - Linux man page

## Name

git-symbolic-ref - Read and modify symbolic refs

## Synopsis

*git symbolic-ref* [-q] [-m <reason>] <name> [<ref>]

## Description

Given one argument, reads which branch head the given symbolic ref refers to and outputs its path, relative to the .git/ directory. Typically you would give HEAD as the <name> argument to see which branch your working tree is on.

Given two arguments, creates or updates a symbolic ref <name> to point at the given branch <ref>.

A symbolic ref is a regular file that stores a string that begins with ref: refs/. For example, your .git/HEAD is a regular file whose contents is ref: refs/heads/master.

## Options

-q, --quiet

: Do not issue an error message if the <name> is not a symbolic ref but a detached HEAD; instead exit with non-zero status silently.

-m
: Update the reflog for <name> with <reason>. This is valid only when creating or updating a symbolic ref.

## Notes

In the past, .git/HEAD was a symbolic link pointing at refs/heads/master. When we wanted to switch to another branch, we did ln -sf refs/heads/newbranch .git/HEAD, and when we wanted to find out which branch we are on, we did readlink .git/HEAD. This was fine, and internally that is what still happens by default, but on platforms that do not have working symlinks, or that do not have the **[readlink](https://linux.die.net/man/1/readlink)** (1) command, this was a bit cumbersome. On some platforms, ln -sf does not even work as advertised (horrors). Therefore symbolic links are now deprecated and symbolic refs are used by default.

*git symbolic-ref* will exit with status 0 if the contents of the symbolic ref were printed correctly, with status 1 if the requested name is not a symbolic ref, or 128 if another error occurs.

## Author

Written by Junio C Hamano < **[gitster@pobox.com](mailto:gitster@pobox.com)** [1] >

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[gitster@pobox.com](mailto:gitster@pobox.com)
: [mailto:gitster@pobox.com](mailto:gitster@pobox.com)

## Referenced By

**[gitglossary](https://linux.die.net/man/7/gitglossary)** (7)
---
title: git-mktree(1) - Linux man page
source: "https://linux.die.net/man/1/git-mktree"
---

# git-mktree(1) - Linux man page

## Name

git-mktree - Build a tree-object from ls-tree formatted text

## Synopsis

*git mktree* [-z] [--missing] [--batch]

## Description

Reads standard input in non-recursive ls-tree output format, and creates a tree object. The order of the tree entries is normalised by mktree so pre-sorting the input is not required. The object name of the tree object built is written to the standard output.

## Options

-z

: Read the NUL-terminated ls-tree -z output instead.

--missing
: Allow missing objects. The default behaviour (without this option) is to verify that each tree entry's sha1 identifies an existing object. This option has no effect on the treatment of gitlink entries (aka "submodules") which are always allowed to be missing.

--batch
: Allow building of more than one tree object before exiting. Each tree is separated by as single blank line. The final new-line is optional. Note - if the *-z* option is used, lines are terminated with NUL.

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
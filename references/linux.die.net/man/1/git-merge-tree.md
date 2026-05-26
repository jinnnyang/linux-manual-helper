---
title: git-merge-tree(1) - Linux man page
source: "https://linux.die.net/man/1/git-merge-tree"
---

# git-merge-tree(1) - Linux man page

## Name

git-merge-tree - Show three-way merge without touching index

## Synopsis

*git merge-tree* <base-tree> <branch1> <branch2>

## Description

Reads three treeish, and output trivial merge results and conflicting stages to the standard output. This is similar to what three-way *git read-tree -m* does, but instead of storing the results in the index, the command outputs the entries to the standard output.

This is meant to be used by higher level scripts to compute merge results outside of the index, and stuff the results back into the index. For this reason, the output from the command omits entries that match the <branch1> tree.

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
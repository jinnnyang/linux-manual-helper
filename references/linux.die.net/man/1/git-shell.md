---
title: git-shell(1) - Linux man page
source: "https://linux.die.net/man/1/git-shell"
---

# git-shell(1) - Linux man page

## Name

git-shell - Restricted login shell for GIT-only SSH access

## Synopsis

*$(git --exec-path)/git-shell* -c <command> <argument>

## Description

This is meant to be used as a login shell for SSH accounts you want to restrict to GIT pull/push access only. It permits execution only of server-side GIT commands implementing the pull/push functionality. The commands can be executed only by the *-c* option; the shell is not interactive.

Currently, only four commands are permitted to be called, *git-receive-pack git-upload-pack* and *git-upload-archive* with a single required argument, or *cvs server* (to invoke *git-cvsserver* ).

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >

## Documentation

Documentation by Petr Baudis and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

## Referenced By

**[git-annex-shell](https://linux.die.net/man/1/git-annex-shell)** (1), **[gitcvs-migration](https://linux.die.net/man/7/gitcvs-migration)** (7)
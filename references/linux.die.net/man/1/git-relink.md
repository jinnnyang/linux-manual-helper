---
title: git-relink(1) - Linux man page
source: "https://linux.die.net/man/1/git-relink"
---

# git-relink(1) - Linux man page

## Name

git-relink - Hardlink common objects in local repositories

## Synopsis

*git relink* [--safe] <dir> [<dir>]\* <master_dir>

## Description

This will scan 1 or more object repositories and look for objects in common with a master repository. Objects not already hardlinked to the master repository will be replaced with a hardlink to the master repository.

## Options

--safe

: Stops if two objects with the same hash exist but have different sizes. Default is to warn and continue.

<dir>
: Directories containing a .git/objects/ subdirectory.

## Author

Written by Ryan Anderson < **[ryan@michonline.com](mailto:ryan@michonline.com)** [1] >

## Documentation

Documentation by Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[ryan@michonline.com](mailto:ryan@michonline.com)
: [mailto:ryan@michonline.com](mailto:ryan@michonline.com)

2.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)
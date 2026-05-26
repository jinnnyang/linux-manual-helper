---
title: resizefs.reiserfs(8) - Linux man page
source: "https://linux.die.net/man/8/resizefs.reiserfs"
---

# resizefs.reiserfs(8) - Linux man page

## Name

resizefs.reiserfs - a reiserfs filesystem resizing program.

## Synopsis

**resizefs.reiserfs** [ options ] device [+|-]size[K|M|G]

## Description

**resizefs.reiserfs** is a reiserfs filesystem shrinking and expanding program.

## Options

**-v, --version**
: dispays current version

**-u, --usage**
: displays program usage

**-j FILE, --journal-device=FILE**
: journal device for separated journal

**-n, --no-journal-available**
: no journal device available now

**-f, --force**
: force resizer to resize partition anyway. It means either to shrink in minimal possible size if requested size lesser than minimal or to expand in maximal size if request size bigger than maximal possible size (device size)

**-q, --quiet**
: non-interactive mode

## Reporting Bugs

Report bugs to <[torque@ukrpost.net](mailto:torque@ukrpost.net)>

## See Also

***[mkfs.reiserfs](https://linux.die.net/man/8/mkfs.reiserfs)** (8)* , ***[tunefs.reiserfs](https://linux.die.net/man/8/tunefs.reiserfs)** (8)* , ***[cpfs.reiserfs](https://linux.die.net/man/8/cpfs.reiserfs)** (8)*

## Author

This manual page was written by Yury Umanets <[torque@ukrpost.net](mailto:torque@ukrpost.net)>

## Referenced By

**[reiserfs](https://linux.die.net/man/8/reiserfs)** (8)
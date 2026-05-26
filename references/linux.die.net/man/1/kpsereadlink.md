---
title: kpsereadlink(1) - Linux man page
source: "https://linux.die.net/man/1/kpsereadlink"
---

# kpsereadlink(1) - Linux man page

## Name

kpsereadlink - print contents of symbolic link

## Synopsis

**kpsereadlink** *file*

## Description

If *file* is a symbolic link, print its contents (what it links to), and exit successfully. Exit with a failure otherwise.

On systems that do not support symbolic links, **kpsereadlink** will always fail.

## Options

**kpsereadlink** accepts the following additional options:

**--help**

Print help message and exit.
**--version**
: Print version information and exit.

## See Also

**[readlink](https://linux.die.net/man/2/readlink)** (2)
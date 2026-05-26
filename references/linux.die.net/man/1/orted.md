---
title: "orted(1): Start Open RTE User-Level Daemon - Linux man page"
source: "https://linux.die.net/man/1/orted"
---

# orted(1) - Linux man page

## Name

orted - Start an Open RTE User-Level Daemon

## Synopsis

**orted [options]**

## Description

**orted** starts an Open RTE daemon for the Open MPI system.

## Note

The **orted** command is *not* intended to be manually invoked by end users. It is part of the Open MPI architecture and is invoked automatically as necessary. This man page is mainly intended for those adventerous end users and system administrators who have noticed an "orted" process and wondered what it is.

As such, the command line options accepted by the **orted** are not listed below because they are considered internal and are therefore subject to change between versions without warning. Running **orted** with the *--help* command line option will show all available options.

## Authors

The Open MPI maintainers -- see [http://www.openmpi.org/](http://www.openmpi.org/) or the file *AUTHORS* .

This manual page was originally contributed by Dirk Eddelbuettel <[edd@debian.org](mailto:edd@debian.org)>, one of the Debian GNU/Linux maintainers for Open MPI, and may be used by others.
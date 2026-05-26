---
title: "gfs_control(8): utility for gfs_controld daemon - Linux man page"
source: "https://linux.die.net/man/8/gfs_control"
---

# gfs_control(8) - Linux man page

## Name

gfs_control - a utility for the gfs_controld daemon

## Synopsis

**gfs_control** [COMMAND] [OPTIONS] [ *name* ]

## Description

**ls**
: Display internal gfs_controld state about mount groups.

**dump**
: Dump gfs_controld debug buffer.

**plocks** *name*
: Dump posix locks from gfs_controld for the mount group. (For compat mode, otherwise see ***[dlm_tool](https://linux.die.net/man/8/dlm_tool)** (8)* .)

## Options

**-n**
: Show all node information in ls.

**-h**
: Print a help message describing available options, then exit.

**-V**
: Print program version information, then exit.

## See Also

***[gfs_controld](https://linux.die.net/man/8/gfs_controld)** (8)* , ***[dlm_tool](https://linux.die.net/man/8/dlm_tool)** (8)*

## Referenced By

**[group_tool](https://linux.die.net/man/8/group_tool)** (8)
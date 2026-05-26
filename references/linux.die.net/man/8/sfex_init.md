---
title: "sfex_init(8): Part of -HA project - Linux man page"
source: "https://linux.die.net/man/8/sfex_init"
---

# sfex_init(8) - Linux man page

## Name

sfex_init - Part of the Linux-HA project

## Synopsis

**sfex_init** [ *-Lh* ] [ *-n numlocks* ] *device*

## *Description*

Initialize Shared Disk File EXclusiveness Control Program (SF-EX) meta-data.

## Options

**-n** numlocks
: The number of storing lock data is specified by integer of one or more. When you want to control two or more resources by one meta-data, you set the value of two or more to numlocks. Default is 1.

**device**
: This is file path which stored meta-data. It is usually expressed in "/dev/...", because it is partition on the shared disk.
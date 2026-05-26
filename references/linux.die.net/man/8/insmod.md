---
title: "insmod(8): insert module into Kernel - Linux man page"
source: "https://linux.die.net/man/8/insmod"
---

# insmod(8) - Linux man page

## Name

insmod - simple program to insert a module into the Linux Kernel

## Synopsis

**insmod** [ *filename* ] [ *module options...* ]

## Description

**insmod** is a trivial program to insert a module into the kernel: if the *filename* is a hyphen, the module is taken from standard input. Most users will want to use **[modprobe](https://linux.die.net/man/8/modprobe)** (8) instead, which is more clever.

Only the most general of error messages are reported: as the work of trying to link the module is now done inside the kernel, the **dmesg** usually gives more information about errors.

## Copyright

This manual page Copyright 2002, Rusty Russell, IBM Corporation.

## See Also

**[modprobe](https://linux.die.net/man/8/modprobe)** (8), **[rmmod](https://linux.die.net/man/8/rmmod)** (8), **[lsmod](https://linux.die.net/man/8/lsmod)** (8)

## Referenced By

**[insmod_selinux](https://linux.die.net/man/8/insmod_selinux)** (8), **[ipvsadm](https://linux.die.net/man/8/ipvsadm)** (8), **[sk98lin](https://linux.die.net/man/4/sk98lin)** (4), **[wavelan](https://linux.die.net/man/4/wavelan)** (4)
---
title: vgscan(8) - Linux man page
source: "https://linux.die.net/man/8/vgscan"
---

# vgscan(8) - Linux man page

## Name

vgscan - scan all disks for volume groups and rebuild caches

## Synopsis

**vgscan** [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--mknodes** ] [ **-P** | **--partial** ] [ **-v** | **--verbose** ]

## Description

vgscan scans all SCSI, (E)IDE disks, multiple devices and a bunch of other disk devices in the system looking for LVM physical volumes and volume groups. Define a filter in ***[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5)* to restrict the scan to avoid a CD ROM, for example.

In LVM2, vgscans take place automatically; but you might still need to run one explicitly after changing hardware.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**--mknodes**
: Also checks the LVM special files in /dev that are needed for active logical volumes and creates any missing ones and removes unused ones.

**--cache**
: Scan devices for LVM physical volumes and volume groups and instruct the lvmetad daemon to update its cached state accordingly.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[vgchange](https://linux.die.net/man/8/vgchange)** (8)*

## Referenced By

**[lvmdiskscan](https://linux.die.net/man/8/lvmdiskscan)** (8), **[vgck](https://linux.die.net/man/8/vgck)** (8), **[vgexport](https://linux.die.net/man/8/vgexport)** (8), **[vgimport](https://linux.die.net/man/8/vgimport)** (8), **[vgmknodes](https://linux.die.net/man/8/vgmknodes)** (8)
---
title: lvmdiskscan(8) - Linux man page
source: "https://linux.die.net/man/8/lvmdiskscan"
---

# lvmdiskscan(8) - Linux man page

## Name

lvmdiskscan - scan for all devices visible to LVM2

## Synopsis

**lvmdiskscan** [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **-l** | **--lvmpartition** ] [ **-v** | **--verbose** ]

## Description

lvmdiskscan scans all SCSI, (E)IDE disks, multiple devices and a bunch of other block devices in the system looking for LVM physical volumes. The size reported is the real device size. Define a filter in ***[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5)* to restrict the scan to avoid a CD ROM, for example.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-l** , **--lvmpartition**
: Only reports Physical Volumes.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[lvm.conf](https://linux.die.net/man/5/lvm.conf)** (5)* , ***[pvscan](https://linux.die.net/man/8/pvscan)** (8)* , ***[vgscan](https://linux.die.net/man/8/vgscan)** (8)*
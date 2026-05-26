---
title: delpart(8) - Linux man page
source: "https://linux.die.net/man/8/delpart"
---

# delpart(8) - Linux man page

## Name

delpart - simple wrapper around the "del partition" ioctl

## Synopsis

**delpart** *device* partition

## Description

**delpart** is a program that asks the Linux kernel to remove a partition.

This command doesn't manipulate with partitions on hard drive.

## Options

*device*
: Specify the disk device.

*partition*
: Specify the partition number.

## See Also

***[addpart](https://linux.die.net/man/8/addpart)** (8)* , ***[fdisk](https://linux.die.net/man/8/fdisk)** (8)* , ***[parted](https://linux.die.net/man/8/parted)** (8)* , ***[partprobe](https://linux.die.net/man/8/partprobe)** (8)* , ***[partx](https://linux.die.net/man/8/partx)** (8)*

## Availability

The delpart command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).
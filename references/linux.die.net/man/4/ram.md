---
title: "ram(4): ram disk device - Linux man page"
source: "https://linux.die.net/man/4/ram"
---

# ram(4) - Linux man page

## Name

ram - ram disk device

## Description

The *ram* device is a block device to access the ram disk in raw mode.

It is typically created by:

> mknod -m 660 /dev/ram b 1 1  
> chown root:disk /dev/ram

## Files

/dev/ram

## See Also

***[chown](https://linux.die.net/man/1/chown)** (1)* , ***[mknod](https://linux.die.net/man/1/mknod)** (1)* , ***[mount](https://linux.die.net/man/8/mount)** (8)*

## Referenced By

**[initrd](https://linux.die.net/man/4/initrd)** (4)
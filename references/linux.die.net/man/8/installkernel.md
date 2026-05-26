---
title: "installkernel(8): script kernel installation - Linux man page"
source: "https://linux.die.net/man/8/installkernel"
---

# installkernel(8) - Linux man page

## Name

installkernel - tool to script kernel installation

## Synopsis

**installkernel** *<kernel-version> <bootimage> <mapfile>*

## Description

**installkernel** installs a new kernel image onto the system from the Linux source tree. It is called by the Linux kernel makefiles when **make install** is invoked there.

The new kernel is installed into {directory}/vmlinuz-{version}. If a symbolic link {directory}/vmlinuz already exists, it is refreshed by making a link from {directory}/vmlinuz to the new kernel, and the previously installed kernel is available as {directory}/vmlinuz.old.

## See Also

*****[grubby](https://linux.die.net/man/8/grubby)** (8) **[new-kernel-pkg](https://linux.die.net/man/8/new-kernel-pkg)** (8)***

## Authors

```
Erik Troan
Jeremy Katz
Peter Jones
```
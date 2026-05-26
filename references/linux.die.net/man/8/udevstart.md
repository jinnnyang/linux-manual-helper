---
title: "udevstart(8): populate initial device directory - Linux man page"
source: "https://linux.die.net/man/8/udevstart"
---

# udevstart(8) - Linux man page

## Name

udevstart - populate initial device directory

## Synopsis

**udevstart**

## Description

**udevstart** walks trough the sysfs device tree and calls **udev** to create the nodes for every valid device found. It can be used to fill a empty device directory with nodes for all devices currently available on the system.

## See Also

***[udev](https://linux.die.net/man/8/udev)** (8)*

## Authors

**udevstart** was developed primarily by Harald Hoyer <[harald@redhat.com](mailto:harald@redhat.com)>, with much help from others.
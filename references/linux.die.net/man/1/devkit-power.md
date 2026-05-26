---
title: "devkit-power(1): DeviceKit-power tool - Linux man page"
source: "https://linux.die.net/man/1/devkit-power"
---

# devkit-power(1) - Linux man page

## Name

devkit-power - DeviceKit-power command line tool

## Synopsis

**devkit-power** [ **--enumerate** ] [ **--monitor** ] [ **--monitor-detail** ] [ **--help** ]

## Description

*devkit-power* is a simple command line client for the **[devicekit-power](https://linux.die.net/man/7/devicekit-power)** (7) daemon. TODO: not fully documented.

## Options

**--monitor**

: Connect to the DeviceKit-power daemon and print a line every time a power source is added, removed or changed.

**--monitor-detail**
: Like **--monitor** but prints the full details of the power source whenever an event happens.

**--help**
: Show help options.

## Author

Written by David Zeuthen [davidz@redhat.com](mailto:davidz@redhat.com) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution or the DeviceKit mailing list, see **[http://lists.freedesktop.org/mailman/listinfo/devkit-devel](http://lists.freedesktop.org/mailman/listinfo/devkit-devel)** on how to subscribe.

## See Also

**[devkit-power-daemon](https://linux.die.net/man/8/devkit-power-daemon)** (8), **[devicekit-power](https://linux.die.net/man/7/devicekit-power)** (7),
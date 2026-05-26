---
title: "devkit-power-daemon(8): DeviceKit-power Daemon - Linux man page"
source: "https://linux.die.net/man/8/devkit-power-daemon"
---

# devkit-power-daemon(8) - Linux man page

## Name

devkit-power-daemon - DeviceKit-power Daemon

## Synopsis

**devkit-power-daemon** [ **--help** ]

## Description

*devkit-power-daemon* provides the *org.freedesktop.DeviceKit.Power* service on the system message bus. Users or administrators should never need to start this daemon as it will be automatically started by **[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1) whenever an application calls into the *org.freedesktop.DeviceKit.Power* service.

## Options

**--help**

: Show help options.

## Author

Written by David Zeuthen [davidz@redhat.com](mailto:davidz@redhat.com) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution or the DeviceKit mailing list, see **[http://lists.freedesktop.org/mailman/listinfo/devkit-devel](http://lists.freedesktop.org/mailman/listinfo/devkit-devel)** on how to subscribe.

## See Also

**[devicekit-power](https://linux.die.net/man/7/devicekit-power)** (7), **[devkit-power](https://linux.die.net/man/1/devkit-power)** (1), **[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1),
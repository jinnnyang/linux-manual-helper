---
title: devicekit-power(7) - Linux man page
source: "https://linux.die.net/man/7/devicekit-power"
---

# devicekit-power(7) - Linux man page

## Name

DeviceKit-power - System-wide Power Management

## Description

DeviceKit-power provides an interface to enumerate power sources on the system and control system-wide power management. Any application can access the *org.freedesktop.DeviceKit.Power* service on the system message bus. Some operations (such as suspending the system) is restricted using PolicyKit.

## Author

Written by David Zeuthen [davidz@redhat.com](mailto:davidz@redhat.com) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution or the DeviceKit mailing list, see **[http://lists.freedesktop.org/mailman/listinfo/devkit-devel](http://lists.freedesktop.org/mailman/listinfo/devkit-devel)** on how to subscribe.

## See Also

**DeviceKit** (7), **PolicyKit** (8), **[devkit-power-daemon](https://linux.die.net/man/8/devkit-power-daemon)** (8), **[devkit-power](https://linux.die.net/man/1/devkit-power)** (1)
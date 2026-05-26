---
title: "polkitd(8): PolicyKit daemon - Linux man page"
source: "https://linux.die.net/man/8/polkitd"
---

# polkitd(8) - Linux man page

## Name

polkitd - PolicyKit daemon

## Synopsis

**polkitd**

## Description

**polkitd** provides the *org.freedesktop.PolicyKit1* D-Bus service on the system message bus. Users or administrators should never need to start this daemon as it will be automatically started by **[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1) whenever an application calls into the service.

## Author

Written by David Zeuthen [davidz@redhat.com](mailto:davidz@redhat.com) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution or the polkit-devel mailing list, see the link **[http://lists.freedesktop.org/mailman/listinfo/polkit-devel](http://lists.freedesktop.org/mailman/listinfo/polkit-devel)** on how to subscribe.

## See Also

**[polkit](https://linux.die.net/man/8/polkit)** (8)
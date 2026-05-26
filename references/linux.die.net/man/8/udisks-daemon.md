---
title: "udisks-daemon(8): udisks Daemon - Linux man page"
source: "https://linux.die.net/man/8/udisks-daemon"
---

# udisks-daemon(8) - Linux man page

## Name

udisks-daemon - udisks Daemon

## Synopsis

**udisks-daemon** [ **--help** ]

## Description

*udisks-daemon* provides the *org.freedesktop.UDisks* service on the system message bus. Users or administrators should never need to start this daemon as it will be automatically started by **[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1) whenever an application calls into the *org.freedesktop.UDisks* service.

See the **[udisks](https://linux.die.net/man/7/udisks)** (7) man page for information on how to customize how *udisks-daemon* works.

## Options

**--help**

: Show help options.

## Author

Written by David Zeuthen [david@fubar.dk](mailto:david@fubar.dk) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution bug tracker or the upstream bug tracker at **[https://bugs.freedesktop.org/enter_bug.cgi?product=udisks](https://bugs.freedesktop.org/enter_bug.cgi?product=udisks)** .

## See Also

**[udisks](https://linux.die.net/man/7/udisks)** (7), **[udisks](https://linux.die.net/man/1/udisks)** (1), **udisks-tcp-bridge** (1), **[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1)
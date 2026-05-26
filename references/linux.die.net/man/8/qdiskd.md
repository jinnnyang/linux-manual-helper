---
title: "qdiskd(8): Cluster Quorum Disk Daemon - Linux man page"
source: "https://linux.die.net/man/8/qdiskd"
---

# qdiskd(8) - Linux man page

## Name

qdiskd - Cluster Quorum Disk Daemon

## Synopsis

**qdiskd [-f] [-d]**

## **Description**

The **qdiskd** daemon talks to CMAN and provides a mechanism for determining node-fitness in a cluster environment. See ***[qdisk](https://linux.die.net/man/5/qdisk)** (5)* for configuration information.

## Options

-f
: Run in the foreground (do not fork / daemonize).

-d
: Enable debug output.

-Q
: Close stdin/out/err immediately before doing validations. This is primarily for use when being called from an init script. Using this option will stop all output, and can not be used with the -d option.

## See Also

***[mkqdisk](https://linux.die.net/man/8/mkqdisk)** (8)* , ***[qdisk](https://linux.die.net/man/5/qdisk)** (5)* , ***[cman](https://linux.die.net/man/5/cman)** (5)*

## Referenced By

**[qdiskd_selinux](https://linux.die.net/man/8/qdiskd_selinux)** (8)
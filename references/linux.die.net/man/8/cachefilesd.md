---
title: cachefilesd(8) - Linux man page
source: "https://linux.die.net/man/8/cachefilesd"
---

# cachefilesd(8) - Linux man page

## Name

cachefilesd - CacheFiles userspace management daemon

## Synopsis

**cachefilesd [-d]* [-s] [-n] [-f <configfile>]**

## Description

The **cachefilesd** daemon manages the cache data store that is used by network filesystems such a AFS and NFS to cache data locally on disk.

The README file should be read before attempting to configure this facility:

/usr/share/doc/cachefilesd-*/README

## Options

**-d**
: Turn on debugging mode (message written to stderr).

**-s**
: Don't use syslog.

**-n**
: Don't daemonise.

**-p <pidfile>**
: Use an alternate PID file to /var/run/cachefilesd.pid.

**-f <configfile>**
: Read the alternate configuration files.

## Files

**/etc/cachefilesd.conf**

## See Also

***[cachefilesd.conf](https://linux.die.net/man/5/cachefilesd.conf)** (5)* , /usr/share/doc/cachefilesd-*/README

## Authors

David Howells <[dhowells@redhat.com](mailto:dhowells@redhat.com)>

## Referenced By

**[cachefilesd_selinux](https://linux.die.net/man/8/cachefilesd_selinux)** (8)
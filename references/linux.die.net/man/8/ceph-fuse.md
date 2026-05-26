---
title: "ceph-fuse(8): FUSE-based client for ceph - Linux man page"
source: "https://linux.die.net/man/8/ceph-fuse"
---

# ceph-fuse(8) - Linux man page

## Name

ceph-fuse - FUSE-based client for ceph

## Synopsis

```
ceph-fuse  [ -m  monaddr : port  ]  mountpoint  [  fuse options  ]
```

## Description

**ceph-fuse** is a FUSE (File system in USErspace) client for Ceph distributed file system. It will mount a ceph file system (specified via the -m option for described by ceph.conf (see below) at the specific mount point.

The file system can be unmounted with:

```
fusermount -u mountpoint
```

or by sending **SIGINT** to the **ceph-fuse** process.

## Options

Any options not recognized by ceph-fuse will be passed on to libfuse.

**-d**

Detach from console and daemonize after startup.
**-c ceph.conf, --conf=ceph.conf**
: Use *ceph.conf* configuration file instead of the default **/etc/ceph/ceph.conf** to determine monitor addresses during startup.

**-m monaddress[:port]**
: Connect to specified monitor (instead of looking through ceph.conf).

**-r root_directory**
: Use root_directory as the mounted root, rather than the full Ceph tree.

## Availability

**ceph-fuse** is part of the Ceph distributed file system. Please refer to the Ceph documentation at [http://ceph.com/docs](http://ceph.com/docs) for more information.

## See Also

**fusermount** (8), **[ceph](https://linux.die.net/man/8/ceph)** (8)

## Copyright

2012, Inktank Storage, Inc.

## Referenced By

**[ceph-syn](https://linux.die.net/man/8/ceph-syn)** (8), **[mount.ceph](https://linux.die.net/man/8/mount.ceph)** (8)
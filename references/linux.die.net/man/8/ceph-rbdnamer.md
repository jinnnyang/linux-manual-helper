---
title: ceph-rbdnamer(8) - Linux man page
source: "https://linux.die.net/man/8/ceph-rbdnamer"
---

# ceph-rbdnamer(8) - Linux man page

## Name

ceph-rbdnamer - udev helper to name RBD devices

## Synopsis

```
ceph-rbdnamer   num
```

## Description

**ceph-rbdnamer** prints the pool and image name for the given RBD devices to stdout. It is used by *udev* (using a rule like the one below) to set up a device symlink.

```
KERNEL=="rbd[0-9]*", PROGRAM="/usr/bin/ceph-rbdnamer %n", SYMLINK+="rbd/%c{1}/%c{2}"
```

## Availability

**ceph-rbdnamer** is part of the Ceph distributed file system. Please refer to the Ceph documentation at [http://ceph.com/docs](http://ceph.com/docs) for more information.

## See Also

**[rbd](https://linux.die.net/man/8/rbd)** (8), **[ceph](https://linux.die.net/man/8/ceph)** (8)

## Copyright

2012, Inktank Storage, Inc.
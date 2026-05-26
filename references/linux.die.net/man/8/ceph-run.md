---
title: "ceph-run(8): restart daemon on core dump - Linux man page"
source: "https://linux.die.net/man/8/ceph-run"
---

# ceph-run(8) - Linux man page

## Name

ceph-run - restart daemon on core dump

## Synopsis

```
ceph-run   command  ...
```

## Description

**ceph-run** is a simple wrapper that will restart a daemon if it exits with a signal indicating it crashed and possibly core dumped (that is, signals 3, 4, 5, 6, 8, or 11).

The command should run the daemon in the foreground. For Ceph daemons, that means the **-f** option.

## Options

None

## Availability

**ceph-run** is part of the Ceph distributed file system. Please refer to the Ceph documentation at [http://ceph.com/docs](http://ceph.com/docs) for more information.

## See Also

**[ceph](https://linux.die.net/man/8/ceph)** (8), **[ceph-mon](https://linux.die.net/man/8/ceph-mon)** (8), **[ceph-mds](https://linux.die.net/man/8/ceph-mds)** (8), **[ceph-osd](https://linux.die.net/man/8/ceph-osd)** (8)

## Copyright

2012, Inktank Storage, Inc.
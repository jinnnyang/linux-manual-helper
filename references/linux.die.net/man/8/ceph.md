---
title: "ceph(8): ceph file system control utility - Linux man page"
source: "https://linux.die.net/man/8/ceph"
---

# ceph(8) - Linux man page

## Name

ceph - ceph file system control utility

## Synopsis

```
ceph  [ -m  monaddr  ] [ -w |  command  ... ]
```

## Description

**ceph** is a control utility for communicating with the monitor cluster of a running Ceph distributed file system.

There are three basic modes of operation.

**Interactive mode**

To start in interactive mode, no arguments are necessary. Control-d or 'quit' will exit.

**Watch mode**

Watch mode shows cluster state changes as they occur. For example:

```
ceph -w
```

**Command line mode**

Finally, to send a single instruction to the monitor cluster (and wait for a response), the command can be specified on the command line.

## Options

**-i infile**

: will specify an input file to be passed along as a payload with the command to the monitor cluster. This is only used for specific monitor commands.

**-o outfile**
: will write any payload returned by the monitor cluster with its reply to outfile. Only specific monitor commands (e.g. osd getmap) return a payload.

**-c ceph.conf, --conf=ceph.conf**
: Use ceph.conf configuration file instead of the default /etc/ceph/ceph.conf to determine monitor addresses during startup.

**-m monaddress[:port]**
: Connect to specified monitor (instead of looking through ceph.conf).

## Examples

To grab a copy of the current OSD map:

```
ceph -m 1.2.3.4:6789 osd getmap -o osdmap
```

To get a dump of placement group (PG) state:

```
ceph pg dump -o pg.txt
```

## Monitor Commands

A more complete summary of commands understood by the monitor cluster can be found in the wiki, at

: [http://ceph.com/docs/master/cluster-ops/control](http://ceph.com/docs/master/cluster-ops/control)

## Availability

**ceph** is part of the Ceph distributed file system. Please refer to the Ceph documentation at [http://ceph.com/docs](http://ceph.com/docs) for more information.

## See Also

**ceph** (8), **[mkcephfs](https://linux.die.net/man/8/mkcephfs)** (8)

## Copyright

2012, Inktank Storage, Inc.

## Referenced By

**[ceph-authtool](https://linux.die.net/man/8/ceph-authtool)** (8), **[ceph-clsinfo](https://linux.die.net/man/8/ceph-clsinfo)** (8), **[ceph-conf](https://linux.die.net/man/8/ceph-conf)** (8), **[ceph-debugpack](https://linux.die.net/man/8/ceph-debugpack)** (8), **[ceph-dencoder](https://linux.die.net/man/8/ceph-dencoder)** (8), **[ceph-fuse](https://linux.die.net/man/8/ceph-fuse)** (8), **[ceph-mds](https://linux.die.net/man/8/ceph-mds)** (8), **[ceph-mon](https://linux.die.net/man/8/ceph-mon)** (8), **[ceph-osd](https://linux.die.net/man/8/ceph-osd)** (8), **[ceph-rbdnamer](https://linux.die.net/man/8/ceph-rbdnamer)** (8), **[ceph-run](https://linux.die.net/man/8/ceph-run)** (8), **[ceph-syn](https://linux.die.net/man/8/ceph-syn)** (8), **[cephfs](https://linux.die.net/man/8/cephfs)** (8), **[crushtool](https://linux.die.net/man/8/crushtool)** (8), **[librados-config](https://linux.die.net/man/8/librados-config)** (8), **[monmaptool](https://linux.die.net/man/8/monmaptool)** (8), **[mount.ceph](https://linux.die.net/man/8/mount.ceph)** (8), **[osdmaptool](https://linux.die.net/man/8/osdmaptool)** (8), **[rados](https://linux.die.net/man/8/rados)** (8), **[radosgw](https://linux.die.net/man/8/radosgw)** (8), **[radosgw-admin](https://linux.die.net/man/8/radosgw-admin)** (8), **[rbd](https://linux.die.net/man/8/rbd)** (8)
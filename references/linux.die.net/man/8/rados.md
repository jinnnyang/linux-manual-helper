---
title: "rados(8): rados object storage utility - Linux man pagetemu"
source: "https://linux.die.net/man/8/rados"
---

# rados(8) - Linux man page

## Name

rados - rados object storage utility

## Synopsis

```
rados  [ -m  monaddr  ] [ mkpool | rmpool  foo  ] [ -p | --pool
 pool  ] [ -s | --snap  snap  ] [ -i  infile  ] [ -o  outfile  ]
 command  ...
```

## Description

**rados** is a utility for interacting with a Ceph object storage cluster (RADOS), part of the Ceph distributed file system.

## Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAa-msiefbc-ANrjDWtnNIk&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/b505fa92-0ebd-45d5-bba0-c82e21d296e7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/b505fa92-0ebd-45d5-bba0-c82e21d296e7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**-p pool, --pool pool**

: Interact with the given pool. Required by most commands.

**-s snap, --snap snap**
: Read from the given pool snapshot. Valid for all pool-specific read operations.

**-i infile**
: will specify an input file to be passed along as a payload with the command to the monitor cluster. This is only used for specific monitor commands.

**-o outfile**
: will write any payload returned by the monitor cluster with its reply to outfile. Only specific monitor commands (e.g. osd getmap) return a payload.

**-c ceph.conf, --conf=ceph.conf**
: Use ceph.conf configuration file instead of the default /etc/ceph/ceph.conf to determine monitor addresses during startup.

**-m monaddress[:port]**
: Connect to specified monitor (instead of looking through ceph.conf).

## Global Commands

**lspools**

: List object pools

**df**

Show utilization statistics, including disk usage (bytes) and object counts, over the entire system and broken down by pool.
**mkpool** *foo*
: Create a pool with name foo.

**rmpool** *foo*
: Delete the pool foo (and all its data)

## Pool Specific Commands

**get** *name outfile*

: Read object name from the cluster and write it to outfile.

**put** *name infile*
: Write object name to the cluster with contents from infile.

**rm** *name*
: Remove object name.

**ls** *outfile*
: List objects in given pool and write to outfile.

**lssnap**

List snapshots for given pool.
**mksnap** *foo*
: Create pool snapshot named *foo* .

**rmsnap** *foo*
: Remove pool snapshot names *foo* .

**bench** *seconds mode* **[ -b** *objsize* **] [ -t** *threads* **]**
: Benchmark for seconds. The mode can be write or read. The default object size is 4 MB, and the default number of simulated threads (parallel writes) is 16.

**listomapkeys** *name*
: List all the keys stored in the object map of object name.

**listomapvals** *name*
: List all key/value pairs stored in the object map of object name. The values are dumped in hexadecimal.

**getomapval** *name key*
: Dump the hexadecimal value of key in the object map of object name.

**setomapval** *name key value*
: Set the value of key in the object map of object name.

**rmomapkey** *name key*
: Remove key from the object map of object name.

**getomapheader** *name*
: Dump the hexadecimal value of the object map header of object name.

**setomapheader** *name value*
: Set the value of the object map header of object name.

## Examples

To view cluster utilization:

```
rados df
```

To get a list object in pool foo sent to stdout:

```
rados -p foo ls -
```

To write an object:

```
rados -p foo put myobject blah.txt
```

To create a snapshot:

```
rados -p foo mksnap mysnap
```

To delete the object:

```
rados -p foo rm myobject
```

To read a previously snapshotted version of an object:

```
rados -p foo -s mysnap get myobject blah.txt.old
```

## Availability

**rados** is part of the Ceph distributed file system. Please refer to the Ceph documentation at [http://ceph.com/docs](http://ceph.com/docs) for more information.

## See Also

**[ceph](https://linux.die.net/man/8/ceph)** (8)

## Copyright

2012, Inktank Storage, Inc.

## Referenced By

**[librados-config](https://linux.die.net/man/8/librados-config)** (8), **[rbd](https://linux.die.net/man/8/rbd)** (8)
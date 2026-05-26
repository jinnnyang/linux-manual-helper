---
title: mountstats(8) - Linux man page
source: "https://linux.die.net/man/8/mountstats"
---

# mountstats(8) - Linux man page

## Name

mountstats - Displays NFS client per-mount statistics

## Synopsis

**mountstats [** *<options>* **]** *<mount_point>* **[** *<mount_point>* **]**

## Description

The **mountstats** command displays NFS client statisitics on each given *<mount_point>*

## Options

**--nfs**
: display only the NFS statistics

**--rpc**
: display only the RPC statistics

**--version**
: display the version of this command

## Files

**/proc/self/mountstats**

## See Also

***iostat** (8)* , ***[nfsiostat](https://linux.die.net/man/8/nfsiostat)** (8)* , *****[nfsstat](https://linux.die.net/man/8/nfsstat)** (8)***

## Author

Chuck Lever <[chuck.lever@oracle.com](mailto:chuck.lever@oracle.com)>
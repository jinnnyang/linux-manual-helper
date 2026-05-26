---
title: "lockd(8): start kernel lockd process - Linux man page"
source: "https://linux.die.net/man/8/lockd"
---

# lockd(8) - Linux man page

## Name

rpc.lockd - start kernel lockd process

## Synopsis

**/usr/sbin/rpc.lockd**

## Description

The **rpc.lockd** program starts the NFS lock manager (NLM) on kernels that don't start it automatically. However, since most kernels *do* start it automatically, **rpc.lockd** . is usually not required. Even so, running it anyway is harmless.

## See Also

***[rpc.statd](https://linux.die.net/man/8/rpc.statd)** (8)* , ***[rpc.nfsd](https://linux.die.net/man/8/rpc.nfsd)** (8)*

## Authors

H.J. Lu <[hjl@valinux.com](mailto:hjl@valinux.com)>
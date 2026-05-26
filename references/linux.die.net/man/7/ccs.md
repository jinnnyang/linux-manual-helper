---
title: "ccs(7): Cluster config System - Linux man page"
source: "https://linux.die.net/man/7/ccs"
---

# ccs(7) - Linux man page

## Name

ccs - Cluster Configuration System

## Description

CCS is the system that manages the /etc/cluster/cluster.conf file on cluster nodes. The primary users of cluster.conf are the cman cluster manager, the fenced fencing daemon and rgmanager which manages H/A services.

libccs is the API used by the programs and daemons above to read cluster.conf information. libccs requests go through the ccsd daemon. ccsd needs to be started before the cman cluster manager is started.

The ccs_test program can be used to test the ccs system and read cluster.conf values.

## See Also

***[ccsd](https://linux.die.net/man/8/ccsd)** (8)* , ***[ccs_tool](https://linux.die.net/man/8/ccs_tool)** (8)* , ***[ccs_test](https://linux.die.net/man/8/ccs_test)** (8)* , ***[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5)* , ***[cman](https://linux.die.net/man/5/cman)** (5)*

## Referenced By

**[gfs2_mount](https://linux.die.net/man/8/gfs2_mount)** (8), **[gfs_mount](https://linux.die.net/man/8/gfs_mount)** (8), **[mount.gfs2](https://linux.die.net/man/8/mount.gfs2)** (8)
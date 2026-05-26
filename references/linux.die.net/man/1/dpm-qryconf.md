---
title: "dpm-qryconf(1): Disk Pool Manager config - Linux man page"
source: "https://linux.die.net/man/1/dpm-qryconf"
---

# dpm-qryconf(1) - Linux man page

## Name

dpm-qryconf - display the Disk Pool Manager configuration

## Synopsis

**dpm-qryconf** [ **--groups** ] [ **--help** ] [ **--proto** ] [ **--si** ]

## Description

**dpm-qryconf** displays the Disk Pool Manager configuration. For each pool, it displays two lines. The first one gives the pool name, the default amount of space reserved for a file, the threshold (in %) at which the garbage collector is started and stopped, the default lifetime, the default pin time, the maximum lifetime, the maximum pin time, the "File System Selection" policy name, the "Garbage Collection" policy name, the "Request Selection" policy name, the group id if the pool is restricted or 0, the space type: **V** (for Volatile), **D** (for Durable), **P** (for Permanent) or **-** (for any type), the "Migration Policy" name and the retention policy: **R** (for Replica), **O** (for Output) or **C** (for Custodial). All time values are either "Inf" (for infinite) or expressed in years, months, days, hours or seconds.

The second one gives the capacity of the disk pool and the amount of free space.

After each pool description, the filesystems belonging to the pool are listed giving the server name, the filesystem name, the capacity, the amount of free space and the status.

## Options

**--groups**
: list group names instead of gids.

**--proto**
: list also the supported access protocols.

**--si**
: use powers of 1000 not 1024 for sizes.

## Example

```
setenv DPM_HOST dpmhost

dpm-qryconf

POOL Volatile DEFSIZE 100.00M GC_START_THRESH 0 GC_STOP_THRESH 0 \
    DEF_LIFETIME 7.0d DEFPINTIME 2.0h \
    MAX_LIFETIME 1.0m MAXPINTIME 12.0h \
    FSS_POLICY maxfreespace GC_POLICY lru RS_POLICY fifo GIDS 0 S_TYPE - \
    MIG_POLICY none RET_POLICY R
                              CAPACITY 3.85G FREE 3.43G ( 89.1%)
  lxb0722.cern.ch /data CAPACITY 3.85G FREE 3.43G ( 89.1%)
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****dpm** (1)*** , *****[dpm-addpool](https://linux.die.net/man/1/dpm-addpool)** (1)*** , *****[dpm-addfs](https://linux.die.net/man/1/dpm-addfs)** (1)***

## Referenced By

**[dpm-drain](https://linux.die.net/man/1/dpm-drain)** (1)
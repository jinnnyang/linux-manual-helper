---
title: ibsrpdm(1) - Linux man page
source: "https://linux.die.net/man/1/ibsrpdm"
---

# ibsrpdm(1) - Linux man page

## Name

ibsrpdm - Discover SRP targets on an InfiniBand Fabric

## Synopsis

**ibsrpdm [ *OPTION* ]**

## Description

List InfiniBand SCSI RDMA Protocol (SRP) targets on an IB fabric.

## Options

**-c**
: Generate output suitable for piping directly to a /sys/class/infiniband_srp/srp-<device>-<port>/add_target file

**-v**
: Print more verbose output

**-d** *DEVICE*
: Use device file *DEVICE* (default /dev/infiniband/umad0)

## See Also

***[srp_daemon](https://linux.die.net/man/1/srp_daemon)** (1)*

## Authors

Roland Dreier
: < *[rolandd@cisco.com](mailto:rolandd@cisco.com)* >
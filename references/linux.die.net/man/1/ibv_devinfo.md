---
title: "ibv_devinfo(1): query RDMA devices - Linux man page"
source: "https://linux.die.net/man/1/ibv_devinfo"
---

# ibv_devinfo(1) - Linux man page

## Name

ibv_devinfo - query RDMA devices

## Synopsis

**ibv_devinfo** [-d device] [-i port] [-l] [-v]

## Description

Print information about RDMA devices available for use from userspace.

## Options

**-d** , **--ib-dev** = *DEVICE*
: 
  use IB device *DEVICE* (default first device found)
  
  **-i** , **--ib-port** = *PORT* query port *PORT* (default all ports)
  
  **-l** , **--list** only list names of RDMA devices
  
  **-v** , **--verbose** print all available
  
  information about RDMA devices

## See Also

***[ibv_devices](https://linux.die.net/man/1/ibv_devices)** (1)*

## Authors

Dotan Barak
: < *[dotanba@gmail.com](mailto:dotanba@gmail.com)* >

Roland Dreier
: < *[rolandd@cisco.com](mailto:rolandd@cisco.com)* >
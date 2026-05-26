---
title: hb_takeover(1) - Linux man page
source: "https://linux.die.net/man/1/hb_takeover"
---

# hb_takeover(1) - Linux man page

## Name

hb_takeover - issues a failover request to the cluster manager

## Synopsis

**hb_takeover** [all|foreign|local|failback]

## Description

**Warning**

This command is deprecated. It is only suitable for legacy Heartbeat clusters without Pacemaker enabled. In Pacemaker-enabled clusters, the **crm** (8) shell supports switching individual nodes into standby mode, and replaces **hb_takeover** .

**/usr/share/heartbeat/hb_takeover** issues a request to the cluster to move resources to the node where it is invoked, from the other node. Issuing **hb_takeover** on the current node is equivalent to performing **hb_standby** on the other node.

## Caveats

**hb_takeover** is only usable in R1-style configurations (i.e., those configured using the haresources file).

## See Also

**[hb_standby](https://linux.die.net/man/1/hb_standby)** (1), **[heartbeat](https://linux.die.net/man/8/heartbeat)** (8), **[cl_status](https://linux.die.net/man/1/cl_status)** (1)

## Authors

**Alan Robertson** <[alanr@unix.sh](mailto:alanr@unix.sh)>

: hb_takeover

**Guochun Shi** <[gshi@ncsa.uiuc.edu](mailto:gshi@ncsa.uiuc.edu)>
: man page

**Florian Haas** <[florian.haas@linbit.com](mailto:florian.haas@linbit.com)>
: man page
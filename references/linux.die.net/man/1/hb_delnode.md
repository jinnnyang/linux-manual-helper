---
title: hb_delnode(1) - Linux man page
source: "https://linux.die.net/man/1/hb_delnode"
---

# hb_delnode(1) - Linux man page

## Name

hb_delnode - sends a message to a Heartbeat cluster to remove one or more nodes

## Synopsis

**hb_delnode** *node* [ *node* ] [ *node* ]

## Description

/usr/share/heartbeat/hb_delnode removes a node, or multiple nodes, from the cluster configuration. If there is any node in the arguments that is currently not a cluster member, the command fails and no nodes are removed.

## Options

The following options are supported:

**--help**

: Issues a brief usage message.

## See Also

**[hb_addnode](https://linux.die.net/man/1/hb_addnode)** (1), **[heartbeat](https://linux.die.net/man/8/heartbeat)** (8), **[cl_status](https://linux.die.net/man/1/cl_status)** (1)

## Authors

**Alan Robertson** <[alanr@unix.sh](mailto:alanr@unix.sh)>

: hb_delnode

**Guochun Shi** <[gshi@ncsa.uiuc.edu](mailto:gshi@ncsa.uiuc.edu)>
: man page

**Florian Haas** <[florian.haas@linbit.com](mailto:florian.haas@linbit.com)>
: man page
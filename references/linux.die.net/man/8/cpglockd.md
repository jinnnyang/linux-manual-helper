---
title: "cpglockd(8): CPG lock server for rgmanager - Linux man page"
source: "https://linux.die.net/man/8/cpglockd"
---

# cpglockd(8) - Linux man page

## Name

cpglockd - CPG lock server for rgmanager

## Description

**cpglockd** utilizes the extended virtual synchrony features of the Corosync Cluster Engine to implement a simplistic, distributed lock server for rgmanager.

## Command Line Options

-F
: Don't wait for the current node to join the fencing domain at startup

-Q
: Don't wait for quorum formation at startup

-f
: Operate in the foreground mode; do not daemonize

-h
: Print command line usage.

## See Also

***[rgmanager](https://linux.die.net/man/8/rgmanager)** (8)* , ***[corosync](https://linux.die.net/man/8/corosync)** (8)*
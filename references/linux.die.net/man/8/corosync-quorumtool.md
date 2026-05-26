---
title: corosync-quorumtool(8) - Linux man page
source: "https://linux.die.net/man/8/corosync-quorumtool"
---

# corosync-quorumtool(8) - Linux man page

## Name

corosync-quorumtool - Set and display quorum settings.

## Synopsis

**corosync-quorumtool [-s] [-l] [-v votes] [-n nodeid] [-e expected] [-h] [-i]**

## Description

Display the current state of quorum in the cluster and set vote quorum options.

## Options

**-s**

show quorum status

**-l**

list nodes
**-v <votes>**
: change the number of votes for a node *

**-n <nodeid>**
: optional nodeid of node for -v

**-e <expected>**
: change expected votes for the cluster *

**-h**

show nodeids in hexadecimal rather than decimal

**-i**

show node IP addresses instead of the resolved name
**-h (if no other argument)**
: show this help text

* Starred items only work if votequorum is the quorum provider for corosync

## See Also

**[corosync_overview](https://linux.die.net/man/8/corosync_overview)** (8), **[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8),

## Author

Angus Salkeld
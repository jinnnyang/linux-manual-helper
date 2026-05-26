---
title: corosync-cfgtool(8) - Linux man page
source: "https://linux.die.net/man/8/corosync-cfgtool"
---

# corosync-cfgtool(8) - Linux man page

## Name

corosync-cfgtool - An administrative tool for corosync.

## Synopsis

**corosync-cfgtool [-s] [-r] [-l] [-u] [-H] [service_name] [-v] [version] [-k] [nodeid] [-a] [nodeid]**

## Description

**corosync-cfgtool** A tool for displaying and configuring active parameters within corosync.

## Options

**-h**
: Print basic usage.

**-s**
: Displays the status of the current rings on this node.

**-r**
: Reset redundant ring state cluster wide after a fault to re-enable redundant ring operation.

**-l**
: Load a service identified by "service_name".

**-u**
: Unload a service identified by "service_name".

**-a**
: Display the IP address(es) of a node.

**-c**
: Set the cryptography mode of cluster communications.

**-k**
: Kill a node identified by node id.

**-H**
: Shutdown corosync cleanly on this node.

## See Also

***[corosync_overview](https://linux.die.net/man/8/corosync_overview)** (8)* ,

## Author

Angus Salkeld
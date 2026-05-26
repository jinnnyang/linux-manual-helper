---
title: hpireset(1) - Linux man page
source: "https://linux.die.net/man/1/hpireset"
---

# hpireset(1) - Linux man page

## Name

hpireset - This sample openhpi application excercises HPI Reset Management APIs.

## Synopsis

hpireset [-r -d -x]

## Description

hpireset searches the Resource Presence Table ( RPT ) for resources with Reset Capability. It sends the requested reset action to all resources with SAHPI_CAPABILITY_RESET .

## Options

```
-r  hard Resets the system
-d  powers Down the system
-c  power Cycles the system
-n  sends NMI to the system
-o  soft-shutdown OS
-s  reboots to Service Partition
-x  show eXtra debug messages
```

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
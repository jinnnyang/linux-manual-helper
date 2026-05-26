---
title: hpitop(1) - Linux man page
source: "https://linux.die.net/man/1/hpitop"
---

# hpitop(1) - Linux man page

## Name

hpitop - A openhpi sample application that displays highlevel topology for a managed openHPI complex.

## Synopsis

hpitop [-r -s -c -w -i -a -x]

## Description

hpitop walks the Resource Present Table ( RPT ) of the managed openHPI complex and displays all the resources and resources' management instruments.

## Options

```
(No Option) Display system topology: rpt & rdr headers
-r     Display only rpts
-s     Display only sensors
-c     Display only controls
-w     Display only watchdogs
-i     Display only inventories
-a     Display only annunciators
-x     Display debug messages
```

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
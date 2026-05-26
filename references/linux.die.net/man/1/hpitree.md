---
title: hpitree(1) - Linux man page
source: "https://linux.die.net/man/1/hpitree"
---

# hpitree(1) - Linux man page

## Name

hpitree - A openhpi sample application that shows in details the resources (rpt's) and resources' manamegement instruments (rdr's) data structures of the managed openHPI complex.

## Synopsis

hpitree [ -a -c -d -i -o -r -s -w -n -x ]

## Description

hpitree walks the Resource Presence Table ( RPT ) of the managed openHPI complex, and displays in details the resources (rpt's) and resources' management instruments (rdr's) data structures.

## Options

```
(No Option) Display all rpts and rdrs
-a     Display all rpts and rdrs
-c     Display only controls
-d     Display rdr records
-i     Display only inventories
-o     Display system overview: rpt & rdr headers
-r     Display only rpts
-s     Display only sensors
-w     Display only watchdog
-n     Select particular resource id to display
       (Used with [-cdirs] options)
-x     Display debug messages
```

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
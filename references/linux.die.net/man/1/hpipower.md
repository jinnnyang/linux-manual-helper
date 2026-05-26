---
title: hpipower(1) - Linux man page
source: "https://linux.die.net/man/1/hpipower"
---

# hpipower(1) - Linux man page

## Name

hpipower - This sample openhpi application excercises HPI Power Management APIs.

## Synopsis

hpipower [ -d -p -r -u -b -x ]

## Description

hpipower searches the Resource Presence Table ( RPT ) for resources with Power Capability. It sends the requested power action to the selected target.

## Options

```
-d  power down target object
-p  power on target object
-r  reset target object
-u  unattended
-b <n>  Specify blade <n> (1...n)
-x  debug messages
```

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
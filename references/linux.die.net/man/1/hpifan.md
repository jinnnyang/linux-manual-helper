---
title: hpifan(1) - Linux man page
source: "https://linux.die.net/man/1/hpifan"
---

# hpifan(1) - Linux man page

## Name

hpifan - An openhpi sample application that shows "Fan Control" management instruments

## Synopsis

hpifan [-h] [-s fan_speed_level]

## Description

hpifan walks the RPT (Resource Present Table) for resouces that have "Fan Control" management instruments ( SAHPI_CTRL_FAN_SPEED ).

## Options

```
-h          help
-s <speed>  set fan speed for ALL fans
```

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
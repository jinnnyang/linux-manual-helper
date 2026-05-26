---
title: capiinfo(8) - Linux man page
source: "https://linux.die.net/man/8/capiinfo"
---

# capiinfo(8) - Linux man page

## Name

capiinfo - Show supported features of all installed CAPI2.0 controllers

## Synopsis

**capiinfo**

## Description

The capiinfo program checks how many controllers are installed and calls CAPI_GET_PROFILE for each of them. Also it sends a FACILITY_REQ capi message to get the information for the facilities supported by each controller. The information is shown on STDOUT.

## See Also

***[capiinit](https://linux.die.net/man/8/capiinit)** (8)*  
[http://www.capi.org/](http://www.capi.org/) (CAPI 2.0 specification)

## Authors

Carsten Paeth ([calle@calle.in-berlin.de](mailto:calle@calle.in-berlin.de))

## Referenced By

**[capiplugin](https://linux.die.net/man/8/capiplugin)** (8)
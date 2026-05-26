---
title: hpiinv(1) - Linux man page
source: "https://linux.die.net/man/1/hpiinv"
---

# hpiinv(1) - Linux man page

## Name

hpiinv - An openhpi sample application that shows resources' inventory records.

## Synopsis

hpiinv [-x] [-a asset_tag]

## Description

hpiinv walks the RPT (Resource Present Table) looking for resources that have Inventory Capability. It displays all inventory records found.

## Options

```
-a  Sets the asset tag
-x  Display debug messages
-z  Display extra debug messages
```

## Environment Variables

For generic OpenHPI, there is *no* additional environment variable required. For some devices; sahalee, mBMC; BMCONLY flag needs to be set for additional device characterization based on rdr.IdString.Data.

## See Also

## Authors

Authors of this man page:

```
Peter D Phan (pdphan@users.sourceforge.net)
```
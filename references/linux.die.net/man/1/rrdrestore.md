---
title: rrdrestore(1) - Linux man page
source: "https://linux.die.net/man/1/rrdrestore"
---

# rrdrestore(1) - Linux man page

## Name

rrdrestore - Restore the contents of an RRD from its XML dump format

## Synopsis

**rrdtool restore** *filename.xml filename.rrd* [ **--range-check** | **-r** ]

## Description

The **restore** function reads the XML representation of an RRD and converts it to the native **RRD** format.

*filename.xml*
: The name of the **XML** file you want to restore.

*filename.rrd*
: The name of the **RRD** to restore.

**--range-check** | **-r**
: Make sure the values in the RRAs do not exceed the limits defined for the various data sources.

**--force-overwrite** | **-f**
: Allows **RRDtool** to overwrite the destination **RRD** .

## Author

Tobias Oetiker <[tobi@oetiker.ch](mailto:tobi@oetiker.ch)>
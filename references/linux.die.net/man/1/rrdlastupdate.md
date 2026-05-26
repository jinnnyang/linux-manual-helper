---
title: rrdlastupdate(1) - Linux man page
source: "https://linux.die.net/man/1/rrdlastupdate"
---

# rrdlastupdate(1) - Linux man page

## Name

rrdlastupdate - Return the most recent update to an RRD

## Synopsis

**rrdtool lastupdate** *filename*

## Description

The **lastupdate** function returns the UNIX timestamp and the value stored for each datum in the most recent update of an RRD .

*filename*
: The name of the **RRD** that contains the data.

## Author

Andy Riebs <[andy.riebs@hp.com](mailto:andy.riebs@hp.com)>
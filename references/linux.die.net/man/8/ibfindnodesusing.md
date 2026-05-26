---
title: ibfindnodesusing(8) - Linux man page
source: "https://linux.die.net/man/8/ibfindnodesusing"
---

# ibfindnodesusing(8) - Linux man page

## Name

ibfindnodesusing.pl - find a list of end nodes which are routed through

the specified switch and port

## Synopsis

**ibfindnodesusing.pl** [-R] <switch_guid|switch_name> <port>

## Description

ibfindnodesusing.pl uses ibroute and detects the current nodes which are routed through both directions of the link specified. The link is specified by one switch port end; the script finds the remote end automatically.

## Options

**-R**
: Recalculate the ibnetdiscover information, ie do not use the cached information. This option is slower but should be used if the diag tools have not been used for some time or if there are other reasons to believe that the fabric has changed.

## Author

Ira Weiny
: < *[weiny2@llnl.gov](mailto:weiny2@llnl.gov)* >
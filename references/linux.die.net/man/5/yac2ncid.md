---
title: "yac2ncid.conf(5): yac2ncid config file - Linux man page"
source: "https://linux.die.net/man/5/yac2ncid.conf"
---

# yac2ncid.conf(5) - Linux man page

## Name

**yac2ncid.conf** - yac2ncid configuration file

## Description

The *yac2ncid.conf* file contains the configuration information for *yac2ncid* .

The *ncid.conf* file understands 3 types of lines:

**blank line**
: skip it

**comment line, beginning with '#'**
: skip it

**Variable=Argument**

See yac2ncid.conf for a complete list of variables to set and what the default values are.

## Examples

Set the NCID server IP address:

> NCIDSERVER=192.168.0.1

Set a telephone line indicator:

> LINE=1212

## See Also

yac2ncid.1, ncidd.8 ncidd.alias.5, ncidd.conf.5
---
title: ypmatch(1) - Linux man page
source: "https://linux.die.net/man/1/ypmatch"
---

# ypmatch(1) - Linux man page

## Name

ypmatch - print the values of one or more keys from a NIS map

## Synopsys

**ypmatch** [ **-kt** ] [ **-d** *domain* ] *key* ... mapname  
**ypmatch -x**

## Description

**ypmatch** prints the values of one or more keys from the NIS database specified by mapname, which may be a map name or a map nickname.

## Options

**-d** *domain*
: Specify a domain other than the default domain as returned by ***[domainname](https://linux.die.net/man/1/domainname)** (1)* .

**-k**
: Display map keys. This option is useful with maps in which the values are null or the key is not part of the value.

**-t**
: This option inhibits map nickname translation.

**-x**
: Display the map nickname translation table.

## Files

**/var/yp/nicknames**
: map nickname translation table.

## See Also

***domainname** (8)* , ***[nicknames](https://linux.die.net/man/5/nicknames)** (5)* , ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , ***[ypcat](https://linux.die.net/man/1/ypcat)** (1)* , ***[yppoll](https://linux.die.net/man/8/yppoll)** (8)* , ***[ypserv](https://linux.die.net/man/8/ypserv)** (8)* , ***yset** (8)* , ***[ypwhich](https://linux.die.net/man/1/ypwhich)** (1)*

## Author

**ypmatch** is part of the **yp-tools** package, which was written by Thorsten Kukuk <[kukuk@suse.de](mailto:kukuk@suse.de)>.

## Referenced By

**[ypset](https://linux.die.net/man/8/ypset)** (8), **[yptest](https://linux.die.net/man/8/yptest)** (8)
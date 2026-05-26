---
title: ypcat(1) - Linux man page
source: "https://linux.die.net/man/1/ypcat"
---

# ypcat(1) - Linux man page

## Name

ypcat - print values of all keys in a NIS database

## Synopsys

**ypcat** [ **-kt** ] [ **-d** *domain* ] [ **-h** *hostname* ] *mapname*  
**ypcat -x**

## Description

**ypcat** prints the values of all keys from the NIS database specified by *mapname,* which may be a map name or a map nickname.

## Options

**-d** *domain*
: Specify a domain other than the default domain as returned by ***[domainname](https://linux.die.net/man/1/domainname)** (1)* .

**-h** *hostname*
: Specify a hostname other than the default one as found by ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* .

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

***domainname** (8)* , ***[nicknames](https://linux.die.net/man/5/nicknames)** (5)* , ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , ***[ypmatch](https://linux.die.net/man/1/ypmatch)** (1)* , ***[yppoll](https://linux.die.net/man/8/yppoll)** (8)* , ***[ypserv](https://linux.die.net/man/8/ypserv)** (8)* , ***[ypset](https://linux.die.net/man/8/ypset)** (8)* , ***[ypwhich](https://linux.die.net/man/1/ypwhich)** (1)*

## Author

**ypcat** is part of the **yp-tools** package, which was written by Thorsten Kukuk <[kukuk@suse.de](mailto:kukuk@suse.de)>.

## Referenced By

**[lbdbq](https://linux.die.net/man/1/lbdbq)** (1), **[pmdashping](https://linux.die.net/man/1/pmdashping)** (1), **[ypchfn](https://linux.die.net/man/1/ypchfn)** (1), **[yppasswdd](https://linux.die.net/man/8/yppasswdd)** (8)
---
title: ypwhich(1) - Linux man page
source: "https://linux.die.net/man/1/ypwhich"
---

# ypwhich(1) - Linux man page

## Name

ypwhich - return name of NIS server or map master

## Synopsys

**ypwhich** [ **-d** *domain* ] [ **-V** n ] [ *hostname* ]  
**ypwhich** [ **-d** *domain* ] [ **-t** ] **-m** [ *mname* ]  
**ypwhich -x**

## Description

**ypwhich** returns the name of the NIS server that supplies the NIS services to a NIS client, or which is the master for a map. If invoked without arguments, it gives the NIS server for the local machine. If *hostname* is specified, that machine is queried to find out which NIS master it is using.

## Options

**-d** *domain*
: Specify a domain other than the default domain.

**-t**
: This option inhibits map nickname translation.

**-m** *mname*
: Find the master NIS server for a map. No *hostname* can be specified with the **-m** option. *mname* can be a mapname or nickname for a map. If *mname* is omitted, **ypwhich** will produce a list of available maps.

**-x**
: Display the map nickname translation table.

**-Vn**
: Version of ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , V2 is default.

## Files

**/var/yp/nicknames**
: map nickname translation table.

## See Also

***domainname** (8)* , ***[nicknames](https://linux.die.net/man/5/nicknames)** (5)* , ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , ***[ypcat](https://linux.die.net/man/1/ypcat)** (1)* , ***[ypmatch](https://linux.die.net/man/1/ypmatch)** (1)* , ***[yppoll](https://linux.die.net/man/8/yppoll)** (8)* , ***[ypserv](https://linux.die.net/man/8/ypserv)** (8)* , ***yset** (8)*

## Author

**ypwhich** is part of the **yp-tools** package, which was written by Thorsten Kukuk <[kukuk@suse.de](mailto:kukuk@suse.de)>.

## Referenced By

**[ypchfn](https://linux.die.net/man/1/ypchfn)** (1), **[ypset](https://linux.die.net/man/8/ypset)** (8), **[yptest](https://linux.die.net/man/8/yptest)** (8)
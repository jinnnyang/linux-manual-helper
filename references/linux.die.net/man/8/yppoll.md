---
title: yppoll(8) - Linux man page
source: "https://linux.die.net/man/8/yppoll"
---

# yppoll(8) - Linux man page

## Name

yppoll - return version and master server of a NIS map

## Synopsys

**yppoll** [ **-h** *host* ] [ **-d** *domain* ] *mapname*

## Description

**yppoll**

## Options

**-h** *host*
: Ask the NIS server process running on *host* for information about *mapname.* If *host* is not specified, the server polled is the default server returned by *****[ypwhich](https://linux.die.net/man/1/ypwhich)** (1)*** **.**

**-d** *domain*
: Specify a domain other than the default domain as returned by ***[domainname](https://linux.die.net/man/1/domainname)** (1)* .

## See Also

***domainname** (8)* , ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , ***ypcat** (8)* , ***[ypmatch](https://linux.die.net/man/1/ypmatch)** (1)* , ***[ypserv](https://linux.die.net/man/8/ypserv)** (8)* , ***yset** (8)* , ***[ypwhich](https://linux.die.net/man/1/ypwhich)** (1)*

## Author

**yppoll** is part of the **yp-tools** package, which was written by Thorsten Kukuk <[kukuk@suse.de](mailto:kukuk@suse.de)>.

## Referenced By

**[ypcat](https://linux.die.net/man/1/ypcat)** (1), **[ypset](https://linux.die.net/man/8/ypset)** (8), **[yptest](https://linux.die.net/man/8/yptest)** (8)
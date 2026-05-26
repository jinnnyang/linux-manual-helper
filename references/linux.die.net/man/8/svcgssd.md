---
title: "svcgssd(8): server-side rpcsec_gss daemon - Linux man page"
source: "https://linux.die.net/man/8/svcgssd"
---

# svcgssd(8) - Linux man page

## Name

rpc.svcgssd - server-side rpcsec_gss daemon

## Synopsis

**rpc.svcgssd [-n] [-v] [-r] [-i] [-f] [-p principal]**

## Description

The rpcsec_gss protocol gives a means of using the gss-api generic security api to provide security for protocols using rpc (in particular, nfs). Before exchanging any rpc requests using rpcsec_gss, the rpc client must first establish a security context with the rpc server. The linux kernel's implementation of rpcsec_gss depends on the userspace daemon **rpc.svcgssd** to handle context establishment on the rpc server. The daemon uses files in the proc filesystem to communicate with the kernel.

## Options

**-f**
: Runs **rpc.svcgssd** in the foreground and sends output to stderr (as opposed to syslogd)

**-v**
: Increases the verbosity of the output (can be specified multiple times).

**-r**
: If the rpcsec_gss library supports setting debug level, increases the verbosity of the output (can be specified multiple times).

**-i**
: If the nfsidmap library supports setting debug level, increases the verbosity of the output (can be specified multiple times).

**-p**
: Use *principal* instead of the default nfs/ *FQDN* @ *REALM* .

**-n**
: Use the system default credentials (host/ *FQDN* @ *REALM* ) rather than the default nfs/ *FQDN* @ *REALM* .

## See Also

*****[rpc.gssd](https://linux.die.net/man/8/rpc.gssd)** (8)*** **,**

## Authors

Dug Song <[dugsong@umich.edu](mailto:dugsong@umich.edu)>  
Andy Adamson <[andros@umich.edu](mailto:andros@umich.edu)>  
Marius Aamodt Eriksen <[marius@umich.edu](mailto:marius@umich.edu)>  
J. Bruce Fields <[bfields@umich.edu](mailto:bfields@umich.edu)>

## Referenced By

**[idmapd.conf](https://linux.die.net/man/5/idmapd.conf)** (5)
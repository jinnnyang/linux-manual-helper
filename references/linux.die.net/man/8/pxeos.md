---
title: pxeos(8) - Linux man page
source: "https://linux.die.net/man/8/pxeos"
---

# pxeos(8) - Linux man page

## Name

pxeos - PXEBoot Operating System description Configuration Utility

## Syntax

pxeos [ *OPTION* ] [ *Operating System Name* ]

## Description

This is a command line tool for configuring Operating System descriptions to be used for PXE boot files.

## Options

**-a, --add**
: add a new Operating System description

**-m, --modify**
: modify an Operating System description

**-d, --delete**
: delete an Operating System description

**-l, --list**
: list all Operating System descriptions

**-h, --help**
: show usage

**-i, --description** *<description>*
: set short description associated with the Operating System.

**-p, --protocolfR *<NFS | HTTP | FTP>***
: specify protocol used to access the Operating System;

**-D, --diskless** *<1|0>*
: specify whether the Operating System is diskless on not

**-s, --server** *<server>*
: specify the server machine containing the Operating System

**-L, --location** *<disklocation>*
: specify the directory on the server machine containing the Operating System

**-A, --anonymous** *<1|0>*
: specify whether to use anonymous ftp to access the Operating System

**-u, --user** *<username>*
: specify ftp user to access the Operating System

**-P, --password** *<password>*
: specify ftp password to access the Operating System

**-K, --kickstart** *<kickstartfile>*
: specify the location of the kickstart file, this should be specified as a kernel parameter.

**Operating System Name**
: specify the name to identify this Operating System

## Files

```
/usr/sbin/pxeos
/tftpboot/linux-install/pxelinux.cfg/pxeos.xml
/usr/share/system-config-netboot/*
```

## Examples

pxeos -l
: List all the currently defined Operating Systems

pxeos -a -D 1 --server frodo --location /diskless/i386/RHEL-AS -p NFS RHEL-AS-Diskless
: Add a diskless Operating System nfs mounted from frodo:/diskless/i386/RHEL-AS

## Limitations

This utility configures PXELinux Operating Systems to be used by pxeboot and system-config-netboot

## See Also

***[system-config-netboot](https://linux.die.net/man/8/system-config-netboot)** (8) **[pxeboot](https://linux.die.net/man/8/pxeboot)** (8)*

## Bugs

## Authors

Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>
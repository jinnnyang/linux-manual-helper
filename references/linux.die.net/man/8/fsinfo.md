---
title: "fsinfo(8): coordinate site-wide filesystem info - Linux man page"
source: "https://linux.die.net/man/8/fsinfo"
---

# fsinfo(8) - Linux man page

## Name

fsinfo - coordinate site-wide filesystem information

## Synopsis

**fsinfo** [ **-v** ] [ **-a** *autodir* ] [ **-b** *bootparams* ] [ **-d** *dumpsets* ] [ **-e** *exports* ] [ **-f** *fstabs* ] [ **-h** *hostname* ] [ **-m** *automounts* ] [ **-I** *dir* ] [ **-D** *string[=string]* ] [ **-U** *string[=string]* ] *config ...*

## Description

The **fsinfo** utility takes a set of system configuration information, and generates a coordinated set of *amd* , *mount* and *mountd* configuration files.

The **fsinfo** command is fully described in the document *Amd - The 4.4BSD Automounter*

## See Also

***[amd](https://linux.die.net/man/8/amd)** (8)* , ***[mount](https://linux.die.net/man/8/mount)** (8)* , ***[mountd](https://linux.die.net/man/8/mountd)** (8)* .

''am-utils'' ***[info](https://linux.die.net/man/1/info)** (1)* entry.

*Linux NFS and Automounter Administration* by Erez Zadok, ISBN 0-7821-2739-8, (Sybex, 2001).

[http://www.am-utils.org](http://www.am-utils.org/)

*Amd - The 4.4 BSD Automounter*

## History

The **fsinfo** command first appeared in 4.4BSD.

## Authors

Jan-Simon Pendry <[jsp@doc.ic.ac.uk](mailto:jsp@doc.ic.ac.uk)>, Department of Computing, Imperial College, London, UK.

Erez Zadok <[ezk@cs.sunysb.edu](mailto:ezk@cs.sunysb.edu)>, Computer Science Department, Stony Brook University, Stony Brook, New York, USA.

Other authors and contributors to am-utils are listed in the **AUTHORS** file distributed with am-utils.
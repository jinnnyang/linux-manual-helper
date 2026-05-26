---
title: ipmidetectd(8) - Linux man page
source: "https://linux.die.net/man/8/ipmidetectd"
---

# ipmidetectd(8) - Linux man page

## Name

ipmidetectd - IPMI node detection monitoring daemon

## Synopsis

**ipmidetectd** [ *OPTION* ...]

## Description

The **ipmidetectd** daemon regularly sends out IPMI pings to determine if nodes have functioning IPMI interfaces or not. It is primarily used to determine those nodes in the cluster that are not functioning properly, allowing IPMI commands to be executed across the cluster faster by skipping those nodes that would automatically timeout.

The **ipmidetectd** daemon must be configured using the **ipmidetectd** configuration file. Until hosts to be pinged are configured, **ipmidetectd** will not function properly.

See the ****[ipmidetectd.conf](https://linux.die.net/man/5/ipmidetectd.conf)** (5)** manpage for additional information.

## Options

**-h, --help**

: Output help

**-v, --version**
: Output version

## Files

/etc/ipmidetectd.conf

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2007-2008 Lawrence Livermore National Security, LLC.  
Copyright © 2007 The Regents of the University of California.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

**[ipmidetectd.conf](https://linux.die.net/man/5/ipmidetectd.conf)** (5)

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)

## Referenced By

**[ipmidetect](https://linux.die.net/man/8/ipmidetect)** (8), **[libipmidetect](https://linux.die.net/man/3/libipmidetect)** (3)
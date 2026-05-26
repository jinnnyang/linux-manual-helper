---
title: dsktune(1) - Linux man page
source: "https://linux.die.net/man/1/dsktune"
---

# dsktune(1) - Linux man page

## Name

dsktune - reports memory, network, and file system tuning settings which can affect the performance of the Directory Server

## Synopsis

**dsktune** [ *-q* ] [ *-c* ] [ *-D* ] [ *-v* ] [ *-i installdir* ]

## Description

Reports memory, network, and file system tuning settings which can affect the performance of the Directory Server

## Options

A summary of options is included below:

**-q**
: dsktune only reports essential settings

**-c**
: dsktune only reports tuning information for client machines

**-D**
: dsktune also reports the commands executed

**-v**
: dsktune only reports its release version date

**-i installdir**
: specify alternate server installation directory

## Author

dsktune was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2001 Sun Microsystems, Inc. Used by permission.  
Copyright © 2008 Red Hat, Inc.  
This manual page was written by Michele Baldessari <[michele@pupazzo.org](mailto:michele@pupazzo.org)>, for the Debian project (but may be used by others).  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.
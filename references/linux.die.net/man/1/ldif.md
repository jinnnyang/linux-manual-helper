---
title: ldif(1) - Linux man page
source: "https://linux.die.net/man/1/ldif"
---

# ldif(1) - Linux man page

## Name

ldif - manipulates an LDIF stream by adding a column with the defined attribute type

## Synopsis

**ldif** [ *-b* ] attrtype

## Description

Manipulates an LDIF stream by adding a column with the defined attribute type

## Options

A summary of options is included below:

**-b**
: Output base64 binary format

## Usage

ldif dn < /tmp/ldif

## Author

ldif was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2001 Sun Microsystems, Inc. Used by permission.  
Copyright © 2008 Red Hat, Inc.  
This manual page was written by Michele Baldessari <[michele@pupazzo.org](mailto:michele@pupazzo.org)>, for the Debian project (but may be used by others).  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.

## Referenced By

**[mmldif](https://linux.die.net/man/1/mmldif)** (1)
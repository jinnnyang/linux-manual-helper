---
title: "dbgen.pl(1): Random LDIF database creator - Linux man page"
source: "https://linux.die.net/man/1/dbgen.pl"
---

# dbgen.pl(1) - Linux man page

## Name

dbgen.pl - Random LDIF database creator

## Synopsis

**dbgen.pl** [ *OPTIONS* ] -o output_file -n number

## Description

Random LDIF database creator. Used to generate large LDIF files for use in testing the Directory Server.

## Options

A summary of options is included below:

**-v**
: Verbose output

**-q**
: Quiet output

**-s suffix**
: LDAP suffix. Default is 'dc=example,dc=com'

**-c CN naming style**
: Naming style for RDN's. Default is UID

**-O organizationalPersons**
: Organizationalpersons objectClass. Default is inetOrgPerson.

**-p piranha style ACI**
: Piranha style aci. Default is barracua

**-r seed**
: Seed number for random number generator

**-g**
: Print extra entries for orgchart

**-x**
: Suppress printing of the preamble

**-y**
: Suppress printing of Organizational Units

**-l**
: Location of directory containing data files, default is /usr/share/dirsrv/data

**-n number**
: Number of entries to be generated

## Author

dbgen.pl was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2001 Sun Microsystems, Inc. Used by permission.  
Copyright © 2008 Red Hat, Inc.  
This manual page was written by Michele Baldessari <[michele@pupazzo.org](mailto:michele@pupazzo.org)>, for the Debian project (but may be used by others).  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.
---
title: migratecred(1) - Linux man page
source: "https://linux.die.net/man/1/migratecred"
---

# migratecred(1) - Linux man page

## Name

migratecred - Migrate credentials from one instance of Directory Server to another

## Synopsis

**migratecred** -o OldInstancePath -n NewInstancePath -c OldCredential [ *-p NewPluginPath* ]

## Description

migratecred migrates credentials from one Directory Server instance to the other.

New plugin path defaults to [ **libdir** /dirsrv/plugins] if not given

**migratecred** is a program that migrates credentials used for replication and chaining. That is the password used by the server to perform the simple BIND operation for server to server communications.

## Options

A summary of options is included below:

**-o OldInstancePath**
: Path to the source instance

**-n NewInstancePath**
: Path to the destination instance

**-c OldCredential**
: Old credential

**-p NewPluginPath**
: New plugin path (of the new instance)

## Author

migratecred was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2001 Sun Microsystems, Inc. Used by permission.  
Copyright © 2008 Red Hat, Inc.  
This manual page was written by Michele Baldessari <[michele@pupazzo.org](mailto:michele@pupazzo.org)>, for the Debian project (but may be used by others).  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.
---
title: remove-ds.pl(8) - Linux man page
source: "https://linux.die.net/man/8/remove-ds.pl"
---

# remove-ds.pl(8) - Linux man page

## Name

remove-ds.pl - Remove an instance of Directory Server

## Synopsis

**remove-ds.pl** [-f] [-d -d ... -d] -i *instance*

## Description

Removes a Directory Server instance from the system. The instance will be shutdown and the files will be removed. The certificate database files will not be removed. The instance configuration directory will have a .removed extension appended to it, which will contain the retained certificate database files.

## Options

A summary of options is included below:

**-f**
: Force removal

**-d**
: Enable debugging: adding more -d will make output more verbose

**-i *instance***
: The full name of the instance to remove (e.g. slapd-example)

## Author

remove-ds.pl was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2009 Red Hat, Inc.  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.
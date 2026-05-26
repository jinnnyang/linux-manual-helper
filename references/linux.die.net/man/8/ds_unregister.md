---
title: ds_unregister(8) - Linux man page
source: "https://linux.die.net/man/8/ds_unregister"
---

# ds_unregister(8) - Linux man page

## Name

ds_unregister - Un-register a directory server instance from the console

## Synopsis

**ds_unregister** -s *server_id* -w *admin_password*

## Description

Un-registers the specified directory server instance from the console.

## Options

A summary of options is included below:

**-s server_id**
: Required - server_id - the directory server identifier - slapd- *server_id*

**-w password**
: Required - password - the password for the console admin user

## Author

ds_unregister was written by the 389 Project.

## Reporting Bugs

Report bugs to [http://bugzilla.redhat.com](http://bugzilla.redhat.com/).

## Copyright

Copyright © 2011 Red Hat, Inc.  
This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.
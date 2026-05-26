---
title: rpmdev-newinit(1) - Linux man page
source: "https://linux.die.net/man/1/rpmdev-newinit"
---

# rpmdev-newinit(1) - Linux man page

## Name

rpmdev-newinit - manual page for rpmdev-newinit version 1.1

## Synopsis

**rpmdev-newinit** [ *option* ]... [ *appname* [ *.init* ]]

## Description

rpmdev-newinit generates new init script from a template

## Options

**-o** FILE

: Output the init script to FILE. "-" means stdout. The default is derived from <appname>, or "newinitscript.init" if appname is not given.

**-h**

Show this usage message and exit.

**-v**

Print version information and exit.
The template used is /etc/rpmdevtools/template.init.

## Reporting Bugs

Report bugs at <[https://bugzilla.redhat.com/](https://bugzilla.redhat.com/)>, component rpmdevtools, or at <[https://fedorahosted.org/rpmdevtools/](https://fedorahosted.org/rpmdevtools/)>.

## Copyright

Copyright © 2009 Ville Skyttä <ville.skytta at iki.fi> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
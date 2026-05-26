---
title: rpmdev-newspec(1) - Linux man page
source: "https://linux.die.net/man/1/rpmdev-newspec"
---

# rpmdev-newspec(1) - Linux man page

## Name

rpmdev-newspec - manual page for rpmdev-newspec version 1.2

## Synopsis

**rpmdev-newspec** [ *option* ]... [ *appname* [ *.spec* ]]

## Description

rpmdev-newspec generates new rpm .spec files from templates.

## Options

**-o** FILE, **--output** FILE

: Output the specfile to FILE. "-" means stdout. The default is derived from <appname>, or "newpackage.spec" if <appname> is not given.

**-t** TYPE, **--type** TYPE
: Force use of the TYPE spec template. The default is guessed from <appname>, falling back to "minimal" if the guesswork does not result in a more specific one or if <appname> is not given.

**-m** , **--macros**
: Emit templates using macros instead of shell style variables.

**-h** , **--help**
: Show this usage message and exit.

**-v** , **--version**
: Print version information and exit.

System wide configuration file is /etc/rpmdevtools/newspec.conf.

## Reporting Bugs

Report bugs at <[https://bugzilla.redhat.com/](https://bugzilla.redhat.com/)>, component rpmdevtools, or at <[https://fedorahosted.org/rpmdevtools/](https://fedorahosted.org/rpmdevtools/)>.

## Copyright

Copyright © Warren Togami <[warren@togami.com](mailto:warren@togami.com)>, Ville Skyttä <ville.skytta at iki.fi> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
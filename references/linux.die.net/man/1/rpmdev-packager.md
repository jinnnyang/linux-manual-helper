---
title: rpmdev-packager(1) - Linux man page
source: "https://linux.die.net/man/1/rpmdev-packager"
---

# rpmdev-packager(1) - Linux man page

## Name

rpmdev-packager - manual page for rpmdev-packager version 1.1

## Synopsis

**rpmdev-packager** [ *option* ]...

## Description

rpmdev-packager guesses rpm packager info from various sources:

$RPM_PACKAGER
: from environment (full name + email address)

%packager
: from rpm configuration (full name + email address)

/etc/passwd
: gecos (full name)

certificates
: ~/.fedora.cert (email address)

$MAILTO
: from environment (email address)

## Options

**-h** , **--help**

: Show help message and exit.

**-v** , **--version**
: Print version information and exit.

## Reporting Bugs

Report bugs at <[https://bugzilla.redhat.com/](https://bugzilla.redhat.com/)>, component rpmdevtools, or at <[https://fedorahosted.org/rpmdevtools/](https://fedorahosted.org/rpmdevtools/)>.

## Copyright

Copyright © 2009 Ville Skyttä <ville.skytta at iki.fi> This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## Referenced By

**[rpmdev-bumpspec](https://linux.die.net/man/1/rpmdev-bumpspec)** (1)
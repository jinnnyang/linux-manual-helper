---
title: update-smart-drivedb(8) - Linux man page
source: "https://linux.die.net/man/8/update-smart-drivedb"
---

# update-smart-drivedb(8) - Linux man page

## Name

smartmontools - smartmontools drive database update script

## Synopsis

**update-smart-drivedb** [ *-v* ] [ *DESTFILE* ]

## Description

smartmontools drive database update script

Updates /usr/share/smartmontools/drivedb.h or DESTFILE from smartmontools SVN repository. Tries to download first from branch RELEASE_5_42_DRIVEDB and then from trunk.

Usage: /usr/sbin/update-smart-drivedb [-v] [DESTFILE]

**-v**
: verbose output
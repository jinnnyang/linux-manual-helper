---
title: dpns-entergrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-entergrpmap"
---

# dpns-entergrpmap(1) - Linux man page

## Name

dpns-entergrpmap - define a new group entry in Virtual Id table

## Synopsis

**dpns-entergrpmap** [ **--gid** *gid* ] **--group** *groupname*

## Description

**dpns-entergrpmap** defines a new group entry in Virtual Id table.

This command requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id. If this parameter is absent, the next available id is allocated.

**--group** *groupname*
: specifies the new group name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpns_entergrpmap](https://linux.die.net/man/3/dpns_entergrpmap)** (3)***
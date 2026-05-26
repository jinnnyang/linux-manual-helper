---
title: lfc-entergrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-entergrpmap"
---

# lfc-entergrpmap(1) - Linux man page

## Name

lfc-entergrpmap - define a new group entry in Virtual Id table

## Synopsis

**lfc-entergrpmap** [ **--gid** *gid* ] **--group** *groupname*

## Description

**lfc-entergrpmap** defines a new group entry in Virtual Id table.

This command requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id. If this parameter is absent, the next available id is allocated.

**--group** *groupname*
: specifies the new group name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[lfc_entergrpmap](https://linux.die.net/man/3/lfc_entergrpmap)** (3)***
---
title: lfc-rmgrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-rmgrpmap"
---

# lfc-rmgrpmap(1) - Linux man page

## Name

lfc-rmgrpmap - suppress group entry corresponding to a given virtual gid or group name

## Synopsis

**lfc-rmgrpmap --gid** *gid* **--group** *groupname*

## Description

**lfc-rmgrpmap** suppresses the group entry corresponding to a given virtual gid or group name. If both are specified, they must point at the same entry.

This command requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id.

**--group** *groupname*
: specifies the new group name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[lfc_rmgrpmap](https://linux.die.net/man/3/lfc_rmgrpmap)** (3)***
---
title: dpns-rmgrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-rmgrpmap"
---

# dpns-rmgrpmap(1) - Linux man page

## Name

dpns-rmgrpmap - suppress group entry corresponding to a given virtual gid or group name

## Synopsis

**dpns-rmgrpmap --gid** *gid* **--group** *groupname*

## Description

**dpns-rmgrpmap** suppresses the group entry corresponding to a given virtual gid or group name. If both are specified, they must point at the same entry.

This command requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id.

**--group** *groupname*
: specifies the new group name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpns_rmgrpmap](https://linux.die.net/man/3/dpns_rmgrpmap)** (3)***
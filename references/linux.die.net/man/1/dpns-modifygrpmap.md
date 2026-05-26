---
title: dpns-modifygrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-modifygrpmap"
---

# dpns-modifygrpmap(1) - Linux man page

## Name

dpns-modifygrpmap - modify group entry corresponding to a given virtual gid

## Synopsis

**dpns-modifygrpmap --gid** *gid* **--group** *newname* [ **--status** *status* ]

## Description

**dpns-modifygrpmap** modifies the group entry corresponding to a given virtual gid.

This command requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id.

**--group** *newname*
: specifies the new group name. It must be at most 255 characters long.

**--status** *status*
: status can be set to 0 or a combination of ARGUS_BAN and LOCAL_BAN. This can be either alphanumeric or the corresponding numeric value.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpns_modifygrpmap](https://linux.die.net/man/3/dpns_modifygrpmap)** (3)***
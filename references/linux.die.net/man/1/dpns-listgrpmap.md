---
title: dpns-listgrpmap(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-listgrpmap"
---

# dpns-listgrpmap(1) - Linux man page

## Name

dpns-listgrpmap - query about a given group or list all existing groups in virtual gid table

## Synopsis

**dpns-listgrpmap** [ **--gid** *gid* ] [ **--group** *groupname* ]

## Description

**dpns-listgrpmap** queries about a given group or lists all existing groups in virtual gid table.

This function requires ADMIN privilege.

## Options

**--gid** *gid*
: specifies the Virtual Group Id.

**--group** *groupname*
: specifies the group name.

## Examples

```
dpns-listgrpmap --gid 2688
    2688 dteam

dpns-listgrpmap --group dteam
    2688 dteam

dpns-listgrpmap
    2688 dteam
    2689 ops
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_getgrpbynam](https://linux.die.net/man/3/dpns_getgrpbynam)** (3)*** , *****[dpns_getgrpbygid](https://linux.die.net/man/3/dpns_getgrpbygid)** (3)***
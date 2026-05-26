---
title: dpns-enterusrmap(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-enterusrmap"
---

# dpns-enterusrmap(1) - Linux man page

## Name

dpns-enterusrmap - define a new user entry in Virtual Id table

## Synopsis

**dpns-enterusrmap** [ **--uid** *uid* ] **--user** *username*

## Description

**dpns-enterusrmap** defines a new user entry in Virtual Id table.

This command requires ADMIN privilege.

## Options

**--uid** *uid*
: specifies the Virtual User Id. If this parameter is absent, the next available id is allocated.

**--user** *username*
: specifies the new user name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpns_enterusrmap](https://linux.die.net/man/3/dpns_enterusrmap)** (3)***
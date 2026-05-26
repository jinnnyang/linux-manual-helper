---
title: lfc-enterusrmap(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-enterusrmap"
---

# lfc-enterusrmap(1) - Linux man page

## Name

lfc-enterusrmap - define a new user entry in Virtual Id table

## Synopsis

**lfc-enterusrmap** [ **--uid** *uid* ] **--user** *username*

## Description

**lfc-enterusrmap** defines a new user entry in Virtual Id table.

This command requires ADMIN privilege.

## Options

**--uid** *uid*
: specifies the Virtual User Id. If this parameter is absent, the next available id is allocated.

**--user** *username*
: specifies the new user name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[lfc_enterusrmap](https://linux.die.net/man/3/lfc_enterusrmap)** (3)***
---
title: lfc-rmusrmap(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-rmusrmap"
---

# lfc-rmusrmap(1) - Linux man page

## Name

lfc-rmusrmap - suppress user entry corresponding to a given virtual uid or user name

## Synopsis

**lfc-rmusrmap --uid** *uid* **--user** *username*

## Description

**lfc-rmusrmap** suppresses the user entry corresponding to a given virtual uid or user name. If both are specified, they must point at the same entry.

This command requires ADMIN privilege.

## Options

**--uid** *uid*
: specifies the Virtual User Id.

**--user** *username*
: specifies the new user name. It must be at most 255 characters long.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[lfc_rmusrmap](https://linux.die.net/man/3/lfc_rmusrmap)** (3)***
---
title: lfc-listusrmap(1) - Linux man page
source: "https://linux.die.net/man/1/lfc-listusrmap"
---

# lfc-listusrmap(1) - Linux man page

## Name

lfc-listusrmap - query about a given user or list all existing users in virtual uid table

## Synopsis

**lfc-listusrmap** [ **--uid** *uid* ] [ **--user** *username* ]

## Description

**lfc-listusrmap** queries about a given user or lists all existing users in virtual uid table.

This function requires ADMIN privilege.

## Options

**--uid** *uid*
: specifies the Virtual User Id.

**--user** *username*
: specifies the user name.

## Examples

```
lfc-listusrmap --uid 5678
    5678 /DC=ch/DC=cern/OU=Organic Units/OU=Users/CN=Jean Dupond

lfc-listusrmap --user "/DC=ch/DC=cern/OU=Organic Units/OU=Users/CN=Jean Dupond"
    5678 /DC=ch/DC=cern/OU=Organic Units/OU=Users/CN=Jean Dupond

lfc-listusrmap
    5678 /DC=ch/DC=cern/OU=Organic Units/OU=Users/CN=Jean Dupond
    6789 /DC=ch/DC=cern/OU=Organic Units/OU=Users/CN=Luc Martin
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_getusrbynam](https://linux.die.net/man/3/lfc_getusrbynam)** (3)*** , *****[lfc_getusrbyuid](https://linux.die.net/man/3/lfc_getusrbyuid)** (3)***
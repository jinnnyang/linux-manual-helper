---
title: partimaged-passwd(8) - Linux man page
source: "https://linux.die.net/man/8/partimaged-passwd"
---

# partimaged-passwd(8) - Linux man page

## Name

partimaged-passwd - Manage partimaged user accounts

## Syntax

partimaged-passwd [-Dhl] *username password*  
partimaged-passwd [-Dhl] *username*

## Description

partimaged can either authenticate against local user accounts (This needs access to /etc/shadow. As this is a potential security risk this method is not recommended) or its own password database in */etc/partimaged/passwd.db* . To simplify the management of the partimaged user database this tool was written. It allows to easily add and remove users or list the users in the database. All users in this database are allowed to access the partimaged server.

## Options

**-D** username
: Delete the specified user from the password file.

**-l**
: List users in password file and exit.

**-h**
: Output help information and exit.

## Files

*/etc/partimaged/passwd.db*

## Authors

Michael Biebl <[biebl@debian.org](mailto:biebl@debian.org)>

## See Also

***[partimaged](https://linux.die.net/man/8/partimaged)** (8)* , ***[partimagedusers](https://linux.die.net/man/5/partimagedusers)** (5)* , ***[partimage](https://linux.die.net/man/1/partimage)** (1)*
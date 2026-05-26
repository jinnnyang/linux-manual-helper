---
title: smbldap-userdel(8) - Linux man page
source: "https://linux.die.net/man/8/smbldap-userdel"
---

# smbldap-userdel(8) - Linux man page

## Name

smbldap-userdel - Delete a user account and related files

## Synopsis

smbldap-userdel [-r] login

## Description

The smbldap-userdel command modifies the system account files, deleting all entries that refer to user defined in "login". The named user must exist.

-r Files in the user's home directory will be removed along with the home directory itself. Files located in other file systems will have to be searched for and deleted manually.

## See Also

**userdel** (1)
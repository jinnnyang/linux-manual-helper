---
title: smbldap-userlist(8) - Linux man page
source: "https://linux.die.net/man/8/smbldap-userlist"
---

# smbldap-userlist(8) - Linux man page

## Name

smbldap-userlist list users or machines with some info

## Synopsis

smbldap-userlist [-a] [-g] [-d] [-e] [-l] [-m] [user template]

## Description

-a Show gecos, password last change, expiration date and account status

-g Show gecos entry

-d Show last modification password date

-e Show the expiration date

-l Show account status (locl/unlock)

-m Only list machines

-u Only list users

-? show the help message

## Example

smbldap-userlist -a

smbldap-userlist -a jtournier

smbldap-userlist -a "*ourn*"
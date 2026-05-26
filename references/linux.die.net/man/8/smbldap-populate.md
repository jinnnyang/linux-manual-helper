---
title: smbldap-populate(8) - Linux man page
source: "https://linux.die.net/man/8/smbldap-populate"
---

# smbldap-populate(8) - Linux man page

## Name

smbldap-populate - Populate your LDAP database

## Synopsis

smbldap-populate [ldif-file]

## Description

The smbldap-populate command helps to populate an LDAP server by adding the necessary entries : base suffix (doesn't abort if already there), organizational units for users, groups and computers, builtin users : Administrator and guest, builtin groups (though posixAccount only, no SambaTNG support).

-a name Your local administrator login name (default: Administrator)

-b name Your local guest login name (default: nobody)

-e file export an ldif file

-i file import an ldif file (Options -a and -b will be ignored)

## Files

/etc/smbldap-tools/smbldap.conf : main configuration /etc/smbldap-tools/smbldap_bind.conf : credentials for binding to the directory

## See Also

**[smb.conf](https://linux.die.net/man/5/smb.conf)** (5)
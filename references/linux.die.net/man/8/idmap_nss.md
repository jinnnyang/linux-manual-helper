---
title: idmap_nss(8) - Linux man page
source: "https://linux.die.net/man/8/idmap_nss"
---

# idmap_nss(8) - Linux man page

## Name

idmap_nss - Samba's idmap_nss Backend for Winbind

## Description

The idmap_nss plugin provides a means to map Unix users and groups to Windows accounts and obsoletes the "winbind trusted domains only" smb.conf option. This provides a simple means of ensuring that the SID for a Unix user named jsmith is reported as the one assigned to DOMAIN\jsmith which is necessary for reporting ACLs on files and printers stored on a Samba member server.

## Examples

This example shows how to use idmap_nss to check the local accounts for its own domain while using allocation to create new mappings for trusted domains

: 
  [global]
  
  idmap config * : backend = tdb
  
  idmap config * : range = 1000000-1999999
  
  idmap config SAMBA : backend = nss
  
  idmap config SAMBA : range = 1000-999999

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.

## Referenced By

**[smb.conf](https://linux.die.net/man/5/smb.conf)** (5)
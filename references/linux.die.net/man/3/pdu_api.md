---
title: "pdu_api(3): pdu_api functions - Linux man page"
source: "https://linux.die.net/man/3/pdu_api"
---

# pdu_api(3) - Linux man page

## Name

snmp_pdu_create, snmp_clone_pdu, snmp_fix_pdu, snmp_free_pdu - pdu_api functions

## Synopsis

**#include <net-snmp/pdu_api.h>**

**netsnmp_pdu *snmp_pdu_create( int** *type* **);**

**netsnmp_pdu *snmp_clone_pdu( netsnmp_pdu*** *pdu* **);**

**netsnmp_pdu *snmp_fix_pdu( netsnmp_pdu*** *pdu* **, int** *idx* **);**

**netsnmp_pdu *snmp_free_pdu( netsnmp_pdu*** *pdu* **);**

## Description

These functions deal with SNMP request structures.

**snmp_pdu_create**

**snmp_clone_pdu**

**snmp_fix_pdu**

**snmp_free_pdu**

## See Also

**[varbind_api](https://linux.die.net/man/3/varbind_api)** (3) **[session_api](https://linux.die.net/man/3/session_api)** (3)
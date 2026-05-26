---
title: "slapd-null(5): Null backend to slapd - Linux man page"
source: "https://linux.die.net/man/5/slapd-null"
---

# slapd-null(5) - Linux man page

## Name

slapd-null - Null backend to slapd

## Synopsis

/etc/openldap/slapd.conf

## Description

The Null backend to **[slapd](https://linux.die.net/man/8/slapd)** (8) is surely the most useful part of **slapd** :  
- Searches return success but no entries.  
- Compares return compareFalse.  
- Updates return success (unless readonly is on) but do nothing.  
- Binds other than as the rootdn fail unless the database option "bind on" is given.  
- The **[slapadd](https://linux.die.net/man/8/slapadd)** (8) and **[slapcat](https://linux.die.net/man/8/slapcat)** (8) tools are equally exciting.  
Inspired by the /dev/null device.

## Configuration

This **slapd.conf** option applies to the NULL backend database. That is, it must follow a "database null" line and come before any subsequent "database" lines. Other database options are described in the **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5) manual page.

**bind <on/off>**
: Allow binds as any DN in this backend's suffix, with any password. The default is "off".

## Example

Here is a possible slapd.conf extract using the Null backend:

: 
  ```
  database null
  suffix   "cn=Nothing"
  bind     on
  ```

## Access Control

The **null** backend does not honor any of the access control semantics described in **[slapd.access](https://linux.die.net/man/5/slapd.access)** (5).

## Files

/etc/openldap/slapd.conf

: default slapd configuration file

## See Also

**[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[slapadd](https://linux.die.net/man/8/slapadd)** (8), **[slapcat](https://linux.die.net/man/8/slapcat)** (8).

## Referenced By

**[slapd.backends](https://linux.die.net/man/5/slapd.backends)** (5), **[slapschema](https://linux.die.net/man/8/slapschema)** (8)
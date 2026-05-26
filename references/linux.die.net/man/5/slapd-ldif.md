---
title: "slapd-ldif(5): LDIF backend to slapd - Linux man page"
source: "https://linux.die.net/man/5/slapd-ldif"
---

# slapd-ldif(5) - Linux man page

## Name

slapd-ldif - LDIF backend to slapd

## Synopsis

/etc/openldap/slapd.conf

## Description

The LDIF backend to **[slapd](https://linux.die.net/man/8/slapd)** (8) is a basic storage backend that stores entries in text files in LDIF format, and exploits the filesystem to create the tree structure of the database. It is intended as a cheap, low performance easy to use backend, and it is exploited by higher-level internal structures to provide a permanent storage.

## Configuration

These **slapd.conf** options apply to the LDIF backend database. That is, they must follow a "database ldif" line and come before any subsequent "backend" or "database" lines. Other database options are described in the **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5) manual page.

**directory <dir>**
: Specify the directory where the database tree starts. The directory must exist and grant appropriate permissions (rwx) to the identity slapd is running with.

## Access Control

The **LDIF** backend does not honor any of the access control semantics described in **[slapd.access](https://linux.die.net/man/5/slapd.access)** (5). Only **read (=r)** access to the **entry** pseudo-attribute and to the other attribute values of the entries returned by the **search** operation is honored, which is performed by the frontend.

## Files

/etc/openldap/slapd.conf

: default slapd configuration file

## See Also

**[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[ldif](https://linux.die.net/man/5/ldif)** (5).

## Author

Eric Stokes

## Referenced By

**[slapd.backends](https://linux.die.net/man/5/slapd.backends)** (5)
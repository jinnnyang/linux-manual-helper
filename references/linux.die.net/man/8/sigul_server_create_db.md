---
title: sigul_server_create_db(8) - Linux man page
source: "https://linux.die.net/man/8/sigul_server_create_db"
---

# sigul_server_create_db(8) - Linux man page

## name

sigul_server_create_db - Create a database used by

a signing server

## Synopsis

**sigul_server_create_db** [ *OPTIONS* ]

## Description

Creates a database used by a signing server.

## Options

**-c** , **--config-file** *PATH*
: Use *PATH* as the per-user configuration file instead of **~/.sigul/server.conf** .

**-v** , **--verbose**
: Be more verbose. Using this option twice enables debugging output.

## Exit Status

**sigul_server_add_admin** returns with exit status 0 on success, non-zero on error.

## Files

**/etc/sigul/server.conf**
: A system-wide configuration file.

**~/.sigul/server.conf**
: A per-user configuration file. Values defined in this file override the system-wide configuration file.

## Authors

Miloslav Trmac <[mitr@redhat.com](mailto:mitr@redhat.com)>

## See Also

***[sigul_server](https://linux.die.net/man/8/sigul_server)** (8)* , ***[sigul_server_add_admin](https://linux.die.net/man/8/sigul_server_add_admin)** (8)*
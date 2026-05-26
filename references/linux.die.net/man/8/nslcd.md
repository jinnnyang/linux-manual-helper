---
title: "nslcd(8): local LDAP name service daemon - Linux man page"
source: "https://linux.die.net/man/8/nslcd"
---

# nslcd(8) - Linux man page

## Name

nslcd - local LDAP name service daemon.

## Synopsis

**nslcd** [ *options* ]

## Description

**nslcd** is a daemon that will do LDAP queries for local processes based on a simple configuration file.

**nslcd** is configured through a configuration file (see **[nslcd.conf](https://linux.die.net/man/5/nslcd.conf)** (5)).

See the included README for information on configuring the LDAP server.

## Options

**nslcd** accepts the following options:

**-c, --check**
: Check if the daemon is running. This causes nslcd to return 0 if the daemon is already running and 1 if it is not.

**-d, --debug**
: Enable debugging mode. **nslcd** will not put itself in the background and sends verbose debugging info to stderr. **nslcd** will handle connections as usual. This option is for debugging purposes only. Specify this option multiple times to also include more detailed logging from the LDAP library.

**--help**

Display short help and exit.
**-V, --version**
: Output version information and exit.

## Files

*/etc/nslcd.conf* - the configuration file (see **[nslcd.conf](https://linux.die.net/man/5/nslcd.conf)** (5))

## See Also

**[nslcd.conf](https://linux.die.net/man/5/nslcd.conf)** (5)

## Author

This manual was written by Arthur de Jong <[arthur@arthurdejong.org](mailto:arthur@arthurdejong.org)>.

## Referenced By

**[nslcd_selinux](https://linux.die.net/man/8/nslcd_selinux)** (8)
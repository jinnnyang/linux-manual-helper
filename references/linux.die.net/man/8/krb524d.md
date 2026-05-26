---
title: "krb524d(8): to Credentials Conversion Daemon - Linux man page"
source: "https://linux.die.net/man/8/krb524d"
---

# krb524d(8) - Linux man page

## Name

krb524d - Version 5 to Version 4 Credentials Conversion Daemon

## Synopsis

**krb524d** [ **-m[aster]** | **-k[eytab]** ] [ **-r** *realm* ] [ **-nofork** ] [ **-p** *portnum* ]

## Description

*krb524d* is the Kerberos Version 5 to Version 4 Credentials Conversion daemon. It works in conjunction with a krb5kdc to allow clients to acquire Kerberos version 4 tickets from Kerberos version 5 tickets without specifying a password.

## Options

**-m[aster]**
: Use the KDC database to convert credentials. This option cannot be combined with **-k[eytab]** .

**-k[eytab]**
: Use the default keytab to convert credentials. This option cannot be combined with **-m[aster]** .

**-r** *realm*
: Convert credentials for *realm* ; by default the realm returned by ***krb5_default_local_realm** (3)* is used.

**-nofork**
: specifies that krb524d not fork on launch. Useful for debugging purposes.

**-p** *portnum*
: specifies the default UDP port number which krb524d should listen on for Kerberos 524 requests. This value is used when no port is specified in the KDC profile and when no port is specified in the Kerberos configuration file. If no value is available, then the value in /etc/services for service "krb524" is used.

## See Also

***[kerberos](https://linux.die.net/man/1/kerberos)** (1)* , ***[krb5kdc](https://linux.die.net/man/8/krb5kdc)** (8)* , ***[kdb5_util](https://linux.die.net/man/8/kdb5_util)** (8)* , ***[kdc.conf](https://linux.die.net/man/5/kdc.conf)** (5)*

## Referenced By

**[krb524init](https://linux.die.net/man/1/krb524init)** (1)
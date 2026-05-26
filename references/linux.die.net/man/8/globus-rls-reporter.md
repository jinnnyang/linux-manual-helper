---
title: globus-rls-reporter(8) - Linux man page
source: "https://linux.die.net/man/8/globus-rls-reporter"
---

# globus-rls-reporter(8) - Linux man page

## Name

globus-rls-reporter - Globus Replica Location Service MDS Reporter

## Synopsis

**globus-rls-reporter** [ *rls-server* ] [ *-c* certfile ] [ *-d* distinguished-name ] [ *-k* keyfile ] [ *-v* ]

## Description

**globus-rls-reporter** retrieves statistics from *rls-server* and reports them in LDAP LDIF format, suitable for parsing by MDS. *rls-server* defaults to rls://localhost if not specified. *Distinguished-name* defaults to "RLS=stats, Mds-Vo-name=local, o=grid".

## Options

**-c certfile**
: X509 certificate file to use for authentication to RLS server. By default it's the host certificate in /etc/grid-security/hostcert.pem.

**-d distinguished-name**
: Distinguished name to use when reporting to MDS. By default it is "RLS=stats, Mds-Vo-name=local, o=grid".

**-k keyfile**
: X509 key file to use for authentication to RLS server. By default it's the host key file in /etc/grid-security/hostkey.pem.

**-v**
: Show version and exit.

## Seel Also

***[globus-rls-server](https://linux.die.net/man/8/globus-rls-server)** (8)* , globus_rls_client man pages
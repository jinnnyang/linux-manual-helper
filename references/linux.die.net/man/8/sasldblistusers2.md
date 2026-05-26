---
title: "sasldblistusers2(8): users in sasldb - Linux man page"
source: "https://linux.die.net/man/8/sasldblistusers2"
---

# sasldblistusers2(8) - Linux man page

## Name

sasldblistusers2 - list users in sasldb

## Synopsis

**sasldblistusers2** [ **-f file** ] [ **-v** ]

## Description

*sasldblistusers2* is used to list the users in the SASL password database (usually /etc/sasldb2). This will NOT list all the users in /etc/passwd, shadow, PAM, etc. only those created by SASL (via *saslpasswd2* ).

## Options

**-f file**
: use **file** for sasldb

**-v**
: Print libsasl2 version number and exit.

## See Also

***[saslpasswd2](https://linux.die.net/man/8/saslpasswd2)** (8)*

rfc2222 - Simple Authentication and Security Layer (SASL)
---
title: rdist(8) - Linux man page
source: "https://linux.die.net/man/8/rdist"
---

# rdist(8) - Linux man page

## Name

rdistd - remote file distribution server program

## Synopsis

**rdistd -S** [ **-D** ]

**rdistd -V**

## Description

*Rdistd* is the server program for the *rdist* command. It is normally run by *rdist* via ***[rsh](https://linux.die.net/man/1/rsh)** (1).*

The **-S** argument must be specified. The option is required so that *rdistd* is not accidentally started since it normally resides somewhere in a normal user's **$PATH.**

## Options

**-D**

Enable debugging messages. Messages are logged via ***[syslog](https://linux.die.net/man/3/syslog)** (3).*

**-V**

Print version information and exit.

## Files

## See Also

**[rdist](https://linux.die.net/man/1/rdist)** (1), **[rsh](https://linux.die.net/man/1/rsh)** (1)

## Bugs
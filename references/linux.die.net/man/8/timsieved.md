---
title: timsieved(8) - Linux man page
source: "https://linux.die.net/man/8/timsieved"
---

# timsieved(8) - Linux man page

*

## Name

timsieved - CMU hack for getting sieve scripts onto the server

## Synopsis

**timsieved** [ **-C** *config-file* ]

## Description

*timsieved* is a server that allows users to remotely manage their sieve scripts kept on the server. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by ***[master](https://linux.die.net/man/8/master)** (8)* with those descriptors attached to a remote client connection.

Cyrus admins that authenticate and authorize as themselves (e.g. don't proxy) manage global scripts.

*Timsieved* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***

## Referenced By

**[cyrus.conf](https://linux.die.net/man/5/cyrus.conf)** (5), **[sivtest](https://linux.die.net/man/1/sivtest)** (1)
---
title: "lmtpd(8): LMTP server process - Linux man page"
source: "https://linux.die.net/man/8/lmtpd"
---

# lmtpd(8) - Linux man page

*

## Name

lmtpd - LMTP server process

## Synopsis

**lmtpd** [ **-C** *config-file* ] [ **-U** *uses* ] [ **-T** *timeout* ] [ **-D** ]  
[  
**-a** ]

## Description

*Lmtpd* is an LMTP server used to deliver mail to the IMAP mailstore. It accepts commands on its standard input and responds on its standard output. It MUST be invoked by ***[master](https://linux.die.net/man/8/master)** (8)* with those descriptors attached to a remote client connection.

*Lmtpd* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-U** *uses*
: The maximum number of times that the process should be used for new connections before shutting down. The default is 250.

**-T** *timeout*
: The number of seconds that the process will wait for a new connection before shutting down. Note that a value of 0 (zero) will disable the timeout. The default is 60.

**-D**
: Run external debugger specified in debug_command.

**-a**
: Preauthorize connections initiated on an internet socket, instead of requiring LMTP AUTH. This should only be used for connections coming from trusted hosts.

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***

## Referenced By

**[cyrus.conf](https://linux.die.net/man/5/cyrus.conf)** (5), **[deliver](https://linux.die.net/man/8/deliver)** (8), **[lmtptest](https://linux.die.net/man/1/lmtptest)** (1), **[notifyd](https://linux.die.net/man/8/notifyd)** (8), **[sync_client](https://linux.die.net/man/8/sync_client)** (8)
---
title: idled(8) - Linux man page
source: "https://linux.die.net/man/8/idled"
---

# idled(8) - Linux man page

*

## Name

idled - provide near real-time updates for IMAP IDLE

## Synopsis

**idled** [ **-C** *config-file* ]

## Description

*Idled* is a long lived datagram daemon which receives notifications of mailbox changes and signals the appropriate *imapd* to report the changes to the client. *Idled* is usually started from *master.*

*Idled* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** . The *idlesocket* option is used to specify the Unix domain socket to listen on for notifications.

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***

## Referenced By

**[cyrus.conf](https://linux.die.net/man/5/cyrus.conf)** (5)
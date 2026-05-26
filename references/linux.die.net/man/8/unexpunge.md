---
title: "unexpunge(8): restore expunged messages - Linux man page"
source: "https://linux.die.net/man/8/unexpunge"
---

# unexpunge(8) - Linux man page

*

## Name

unexpunge - restore expunged (but yet unremoved) messages

## Synopsis

**unexpunge** [ **-C** *config-file* ] **-l** *mailbox*  
**unexpunge** [ **-C** *config-file* ] **-t time-interval** [ **-d** ] [ **-v** ] *mailbox*  
**unexpunge** [ **-C** *config-file* ] **-a** [ **-d** ] [ **-v** ] *mailbox*  
**unexpunge** [ **-C** *config-file* ] **-u** [ **-d** ] [ **-v** ] *mailbox uid* ...

## Description

*Unexpunge* is used to restore expunged messages which have yet to be removed from the Cyrus mailspool. This utility is only useful when the server is configured to use **delayed** expunge.

*Unexpunge* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-l**
: List the expunged messages in the specified mailbox which are available for restoration.

**-t** *time-interval*
: Unexpunge messages which were expunged in the last time-interval seconds. (modifiers: m: minutes, h: hours, d: days, w: weeks).

**-a**
: Restore **all** of the expunged messages in the specified mailbox.

**-u**
: Restore only those messages having the specified UIDs in the specified mailbox.

**-d**
: Unset the *\Deleted* flag on any restored messages.

**-v**
: Enable verbose output/logging.

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)***
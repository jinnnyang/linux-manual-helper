---
title: faxlock(8) - Linux man page
source: "https://linux.die.net/man/8/faxlock"
---

# faxlock(8) - Linux man page

## Name

faxlock - tell a *Hyla FAX* server to switch to LOCKWAIT state

## Synopsis

**/usr/sbin/faxlock** [ **-q** *dir* ] *modem*

## Description

*faxlock* sends a message to a *Hyla FAX faxgetty* (8C) process servicing *modem* telling it to change its state to LOCKWAIT

The specified *modem* can either be the name (typically the last component of the terminal port the modem is attached to), or the full name of the associated FIFO named pipe file, e.g. '' FIFO .ttym2''.

## Options

**-q** *dir*

Use a spooling area other than */var/spool/hylafax* .

## Notes

When faxgetty changes it's state to LOCKWAIT, it will start looking for the UUCP lockfile for the device, and when the device is no longer locked, proceed to re-initialize the modem.

## Files

/var/spool/hylafax default spooling area

/var/spool/hylafax/FIFO

fifo for contacting *faxq*

Consult **hylafax-server** (5F) for a complete discussion of the structure and content of the spooling area.

## See Also

**hylafax-server** (5F), **faxq** (8C), **faxgetty** (8C)
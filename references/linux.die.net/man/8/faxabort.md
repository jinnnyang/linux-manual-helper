---
title: faxabort(8) - Linux man page
source: "https://linux.die.net/man/8/faxabort"
---

# faxabort(8) - Linux man page

## Name

faxabort - tell a *Hyla FAX* server to abort a receive

## Synopsis

**/usr/sbin/faxabort** [ **-q** *dir* ] *modem*

## Description

*faxabort* sends a message to a *Hyla FAX faxgetty* (8C) process servicing *modem* telling it to abort any active receive operation.

The specified *modem* can either be the name (typically the last component of the terminal port the modem is attached to), or the full name of the associated FIFO named pipe file, e.g. '' FIFO .ttym2''.

Note that to abort a send operation the **[faxrm](https://linux.die.net/man/1/faxrm)** (1) command must be used.

## Options

**-q** *dir*

Use a spooling area other than */var/spool/hylafax* .

## Notes

On some systems it is not possible to abort a received facsimile because of problems in the operating system; on such systems the message sent by *faxabort* will be (silently) ignored.

## Files

/var/spool/hylafax default spooling area

/var/spool/hylafax/FIFO

fifo for contacting *faxq*

Consult **hylafax-server** (5F) for a complete discussion of the structure and content of the spooling area.

## See Also

**hylafax-server** (5F), **faxq** (8C), **faxgetty** (8C)
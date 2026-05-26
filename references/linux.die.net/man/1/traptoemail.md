---
title: "traptoemail(1): convert snmp traps into emails - Linux man page"
source: "https://linux.die.net/man/1/traptoemail"
---

# traptoemail(1) - Linux man page

## Name

traptoemail - snmptrapd handler script to convert snmp traps into emails

## Synopsis

**traptoemail** [ *-f FROM* ] [ *-s SMTPSERVER* ] ADDRESSES

## Description

converts snmp traps into email messages.

## Options

**-f FROM**

: sender address, defaults to "root"

**-s SMTPSERVER**
: SMTP server, defaults to "localhost"

**ADDRESSES**
: recipient addresses
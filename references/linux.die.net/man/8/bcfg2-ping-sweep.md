---
title: bcfg2-ping-sweep(8) - Linux man page
source: "https://linux.die.net/man/8/bcfg2-ping-sweep"
---

# bcfg2-ping-sweep(8) - Linux man page

## Name

bcfg2-ping-sweep - Update pingable and pingtime attributes in clients.xml

## Synopsis

**bcfg2-ping-sweep**

## Description

**bcfg2-ping-sweep** traverses the list of clients in Metadata/clients.xml and updates their pingable/pingtime attributes. The pingtime value is set to the last time the client was pinged (not the RTT value).

## Options

**None**

## See Also

*****bcfg** (1)*** **,** *****[bcfg2-server](https://linux.die.net/man/8/bcfg2-server)** (8)***

## Bugs

None currently known
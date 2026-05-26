---
title: snmpgetnext(1) - Linux man page
source: "https://linux.die.net/man/1/snmpgetnext"
---

# snmpgetnext(1) - Linux man page

## Name

snmpgetnext - communicates with a network entity using SNMP GETNEXT requests

## Synopsis

**snmpgetnext** [COMMON OPTIONS] [-Cf] OID [OID]...

## Description

**snmpget** is an SNMP application that uses the SNMP GETNEXT request to query for information on a network entity. One or more object identifiers (OIDs) may be given as arguments on the command line. Each variable name is given in the format specified in ***[variables](https://linux.die.net/man/5/variables)** (5)* . For each one, the variable that is lexicographically "next" in the remote entity's MIB will be returned.

For example:

snmpgetnext -c public zeus interfaces.ifTable.ifEntry.ifType.1

will retrieve the variable interfaces.ifTable.ifEntry.ifType.2:

interfaces.ifTable.ifEntry.ifType.2 = **softwareLoopback** (24)

If the network entity has an error processing the request packet, an error message will be shown, helping to pinpoint in what way the request was malformed.

## Options

**snmpgetnext** takes the common options described in the ***[snmpcmd](https://linux.die.net/man/1/snmpcmd)** (1)* manual page and also the **-Cf** option described in the ***[snmpget](https://linux.die.net/man/1/snmpget)** (1)* manual page.

## See Also

**[snmpcmd](https://linux.die.net/man/1/snmpcmd)** (1), **[snmpget](https://linux.die.net/man/1/snmpget)** (1), **[variables](https://linux.die.net/man/5/variables)** (5).

## Referenced By

**[collectd-snmp](https://linux.die.net/man/5/collectd-snmp)** (5)
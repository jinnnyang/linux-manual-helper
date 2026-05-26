---
title: "foghorn(8): D-Bus to SNMP daemon - Linux man page"
source: "https://linux.die.net/man/8/foghorn"
---

# foghorn(8) - Linux man page

## Name

foghorn - D-Bus to SNMP daemon

## Synopsis

**foghorn [-v|--verbose] [-d|--debug]**

## Description

The *foghorn* daemon listens for specific signals on the D-Bus system message bus and translates those signals into SNMPv2 traps. The *foghorn* daemon runs as an SNMP AgentX subagent, and therefore *snmpd* must be configured as an AgentX master agent. See ***snmpd.conf** (8)* for more information.

Traps currently exist for cluster quorum and membership transitions (from corosync), fencing results (from fenced), and cluster service state changes (from rgmanager).

## Options

*-d, --debug*
: Debugging mode. This causes *foghorn* to stay in the foreground (i.e. not fork) and log all output to *stderr* instead of *syslog* .

*-v, --verbose*
: This increases the logging verbosity of *foghorn* . All messages are logged via *syslog* unless the --debug option is specified.

## Author

The foghorn daemon was written by Ryan O'Hara <[rohara@redhat.com](mailto:rohara@redhat.com)>

## See Also

***[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1)* , ***[corosync](https://linux.die.net/man/8/corosync)** (8)* , ***[rgmanager](https://linux.die.net/man/8/rgmanager)** (8)* , ***[fenced](https://linux.die.net/man/8/fenced)** (8)* , ***[snmpd](https://linux.die.net/man/8/snmpd)** (8)* , ***[snmpd.conf](https://linux.die.net/man/5/snmpd.conf)** (5)*

## Referenced By

**[foghorn_selinux](https://linux.die.net/man/8/foghorn_selinux)** (8)
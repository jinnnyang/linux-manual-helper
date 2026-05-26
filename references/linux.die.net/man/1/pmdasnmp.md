---
title: "pmdasnmp(1): Gateway from SNMP to PCP - Linux man page"
source: "https://linux.die.net/man/1/pmdasnmp"
---

# pmdasnmp(1) - Linux man page

## Name

pmdasnmp - Gateway from SNMP to PCP (PMDA)

## Description

**pmdasnmp** is a Performance Metrics Domain Agent ( PMDA ) which provides a generic gateway from PCP queries from a PCP client to SNMP queries to one or more SNMP agents.

## Installation

If you want access to the SNMP gateway performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/snmp
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/snmp
# ./Remove
```

**pmdasnmp** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Configuration

TODO: define config file format here - map/set/host/... etc

## Files

$PCP_PMDAS_DIR/snmp/snmp.conf

: optional configuration file for **pmdasnmp**

$PCP_PMDAS_DIR/snmp/Install
: installation script for the **pmdasnmp** agent

$PCP_PMDAS_DIR/snmp/Remove
: undo installation script for the **pmdasnmp** agent

$PCP_LOG_DIR/pmcd/snmp.log
: default log file for error and *warn()* messages from **pmdasnmp**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1) and SNMP
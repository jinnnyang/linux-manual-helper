---
title: pmdapdns(1) - Linux man page
source: "https://linux.die.net/man/1/pmdapdns"
---

# pmdapdns(1) - Linux man page

## Name

pmdapdns - PowerDNS performance metrics domain agent (PMDA)

## Description

**pmdapdns** is a Performance Metrics Domain Agent ( PMDA ) which exports metric values from the PowerDNS authorative daemon as well as the recursive resolver.

## Installation

If you want access to the names and values for the PowerDNS performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/pdns
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/pdns
# ./Remove
```

**pmdapdns** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

$PCP_PMDAS_DIR/pdns/Install

: installation script for the **pmdapdns** agent

$PCP_PMDAS_DIR/pdns/Remove
: undo installation script for the **pmdapdns** agent

$PCP_LOG_DIR/pmcd/pdns.log
: default log file for error messages from **pmdapdns**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pdns_control](https://linux.die.net/man/8/pdns_control)** (8), and **[rec_control](https://linux.die.net/man/1/rec_control)** (1).
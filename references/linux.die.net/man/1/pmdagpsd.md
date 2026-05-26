---
title: pmdagpsd(1) - Linux man page
source: "https://linux.die.net/man/1/pmdagpsd"
---

# pmdagpsd(1) - Linux man page

## Name

pmdagpsd - gpsd performance metrics domain agent (PMDA)

## Description

**pmdagpsd** is a Performance Metrics Domain Agent ( PMDA ) which exports values from the gpsd daemon.

## Installation

If you want access to the names and values for gpsd, do the following as root:

```
# cd $PCP_PMDAS_DIR/gpsd
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/gpsd
# ./Remove
```

**pmdagpsd** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

$PCP_PMDAS_DIR/gpsd/Install

: installation script for the **pmdagpsd** agent

$PCP_PMDAS_DIR/gpsd/Remove
: undo installation script for the **pmdagpsd** agent

$PCP_LOG_DIR/pmcd/gpsd.log
: default log file for error messages from **pmdagpsd**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1).
---
title: "pmdazimbra(1): Zimbra Collaboration Suite PMDA - Linux man page"
source: "https://linux.die.net/man/1/pmdazimbra"
---

# pmdazimbra(1) - Linux man page

## Name

pmdazimbra - Zimbra Collaboration Suite (ZCS) PMDA

## Description

**pmdazimbra** is a Performance Metrics Domain Agent ( PMDA ) which exports metric values from several subsystems of the Zimbra Suite. Further details on Zimbra can be found at [http://www.zimbra.com/](http://www.zimbra.com/).

## Installation

If you want access to the names and values for the zimbra performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/zimbra
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/zimbra
# ./Remove
```

**pmdazimbra** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

/opt/zimbra/zmstat/*

: comma-separated value files containing Zimbra performance data

$PCP_PMDAS_DIR/zimbra/Install
: installation script for the **pmdazimbra** agent

$PCP_PMDAS_DIR/zimbra/Remove
: undo installation script for the **pmdazimbra** agent

$PCP_LOG_DIR/pmcd/zimbra.log
: default log file for error messages from **pmdazimbra**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1).
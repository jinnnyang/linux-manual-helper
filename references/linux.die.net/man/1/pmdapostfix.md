---
title: pmdapostfix(1) - Linux man page
source: "https://linux.die.net/man/1/pmdapostfix"
---

# pmdapostfix(1) - Linux man page

## Name

pmdapostfix - Postfix performance metrics domain agent (PMDA)

## Description

**pmdapostfix** is a Performance Metrics Domain Agent ( PMDA ) which exports mail queue sizes as reported by **[qshape](https://linux.die.net/man/1/qshape)** (1), as well as aggregate statistics collected from mail.log.

## Installation

If you want access to the names and values for the Postfix performance metrics, do the following as root:

```
# cd $PCP_PMDAS_DIR/postfix
# ./Install
```

If you want to undo the installation, do the following as root:

```
# cd $PCP_PMDAS_DIR/postfix
# ./Remove
```

**pmdapostfix** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

$PCP_PMDAS_DIR/postfix/Install

: installation script for the **pmdapostfix** agent

$PCP_PMDAS_DIR/postfix/Remove
: undo installation script for the **pmdapostfix** agent

$PCP_LOG_DIR/pmcd/postfix.log
: default log file for error messages from **pmdapostfix**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1) and **[qshape](https://linux.die.net/man/1/qshape)** (1).
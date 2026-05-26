---
title: pmdaelasticsearch(1) - Linux man page
source: "https://linux.die.net/man/1/pmdaelasticsearch"
---

# pmdaelasticsearch(1) - Linux man page

## Name

pmdaelasticsearch - elasticsearch performance metrics domain agent (PMDA)

## Description

**pmdaelasticsearch** is a Performance Metrics Domain Agent ( PMDA ) which exports metric values from elasticsearch.

## Installation

This PMDA requires that elasticsearch is running on the local host and is accepting queries on TCP port 9200

Install the elasticsearch PMDA by using the **Install** script as root:

```
# cd $PCP_PMDAS_DIR/elasticsearch
# ./Install
```

To uninstall, do the following as root:

```
# cd $PCP_PMDAS_DIR/elasticsearch
# ./Remove
```

**pmdaelasticsearch** is launched by **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and should never be executed directly. The Install and Remove scripts notify **[pmcd](https://linux.die.net/man/1/pmcd)** (1) when the agent is installed or removed.

## Files

$PCP_PMDAS_DIR/elasticsearch/es.conf

: 
  optional configuration file for **pmdaelasticsearch**
  
  elasticsearch PMDA for PCP

$PCP_PMDAS_DIR/elasticsearch/Install
: installation script for the **pmdaelasticsearch** agent

$PCP_PMDAS_DIR/elasticsearch/Remove
: undo installation script for the **pmdaelasticsearch** agent

$PCP_LOG_DIR/pmcd/elasticsearch.log
: default log file for error messages from **pmdaelasticsearch**

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1).
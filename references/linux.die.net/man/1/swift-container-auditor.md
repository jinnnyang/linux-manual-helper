---
title: swift-container-auditor(1) - Linux man page
source: "https://linux.die.net/man/1/swift-container-auditor"
---

# swift-container-auditor(1) - Linux man page

## Name

**swift-container-auditor** - Openstack-swift container auditor

## Synopsis

**swift-container-auditor** [CONFIG] [-h|--help] [-v|--verbose] [-o|--once]

## Description

The container auditor crawls the local container system checking the integrity of container objects. If corruption is found (in the case of bit rot, for example), the file is quarantined, and replication will replace the bad file from another replica.

The options are as follows:

: -v
: --verbose
: log to console
: 
  -o
  
  --once
: only run one pass of daemon
: 
  ## Documentation
  
  More in depth documentation in regards to **swift-container-auditor** and also about Openstack-Swift as a whole can be found at **[http://swift.openstack.org/index.html](http://swift.openstack.org/index.html)**

## See Also

****[container-server.conf](https://linux.die.net/man/5/container-server.conf)** (5)**
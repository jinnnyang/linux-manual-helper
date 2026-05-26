---
title: swift-account-auditor(1) - Linux man page
source: "https://linux.die.net/man/1/swift-account-auditor"
---

# swift-account-auditor(1) - Linux man page

## Name

**swift-account-auditor** - Openstack-swift account auditor

## Synopsis

**swift-account-auditor** [CONFIG] [-h|--help] [-v|--verbose] [-o|--once]

## Description

The account auditor crawls the local account system checking the integrity of accounts objects. If corruption is found (in the case of bit rot, for example), the file is quarantined, and replication will replace the bad file from another replica.

The options are as follows:

: -v
: --verbose
: log to console
: 
  -o
  
  --once
: only run one pass of daemon

## Documentation

More in depth documentation in regards to **swift-account-auditor** and also about Openstack-Swift as a whole can be found at **[http://swift.openstack.org/index.html](http://swift.openstack.org/index.html)**

## See Also

****[account-server.conf](https://linux.die.net/man/5/account-server.conf)** (5)**
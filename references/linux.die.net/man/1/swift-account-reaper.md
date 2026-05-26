---
title: swift-account-reaper(1) - Linux man page
source: "https://linux.die.net/man/1/swift-account-reaper"
---

# swift-account-reaper(1) - Linux man page

## Name

**swift-account-reaper** - Openstack-swift account reaper

## Synopsis

**swift-account-reaper** [CONFIG] [-h|--help] [-v|--verbose] [-o|--once]

## Description

Removes data from status=DELETED accounts. These are accounts that have been asked to be removed by the reseller via services remove_storage_account XMLRPC call.

The account is not deleted immediately by the services call, but instead the account is simply marked for deletion by setting the status column in the account_stat table of the account database. This account reaper scans for such accounts and removes the data in the background. The background deletion process will occur on the primary account server for the account.

The options are as follows:

: -v
: --verbose
: log to console
: 
  -o
  
  --once
: only run one pass of daemon

## Documentation

More in depth documentation in regards to **swift-object-auditor** and also about Openstack-Swift as a whole can be found at **[http://swift.openstack.org/index.html](http://swift.openstack.org/index.html)**

## See Also

****[account-server.conf](https://linux.die.net/man/5/account-server.conf)** (5)**
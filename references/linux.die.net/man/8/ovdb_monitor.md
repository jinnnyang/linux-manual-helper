---
title: "ovdb_monitor(8): Database maintenance - Linux man page"
source: "https://linux.die.net/man/8/ovdb_monitor"
---

# ovdb_monitor(8) - Linux man page

## Name

ovdb_monitor - Database maintenance

## Synopsys

Use "ovdb_init" to start ovdb_monitor

## Description

When started (by "ovdb_init"), "ovdb_monitor" forks three processes that perform routine database maintenance tasks. These are: transaction checkpointing, deadlock detection, and transaction log removal. The process ID of the parent is written to *pathrun/ovdb_monitor.pid* . This PID is used by other INN commands to verify that ovdb_monitor is running.

To shut down ovdb_monitor, send a TERM signal to the process ID in *pathrun/ovdb_monitor.pid* . The parent process will shut down the three children and wait for their exit before exiting itself.

## History

Written by Heath Kehoe <[hakehoe@avalon.net](mailto:hakehoe@avalon.net)> for InterNetNews.

## See Also

**[ovdb](https://linux.die.net/man/5/ovdb)** (5), **[ovdb_init](https://linux.die.net/man/8/ovdb_init)** (8)
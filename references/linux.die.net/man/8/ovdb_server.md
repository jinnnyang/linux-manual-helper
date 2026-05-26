---
title: "ovdb_server(8): overview 'helper' server - Linux man page"
source: "https://linux.die.net/man/8/ovdb_server"
---

# ovdb_server(8) - Linux man page

## Name

ovdb_server - overview 'helper' server

## Synopsys

Use "ovdb_init" to start ovdb_server

## Description

If the "readserver" parameter in *ovdb.conf* is true, "ovdb_init" will start "ovdb_server".

"ovdb_server" opens the overview database, and accesses it on behalf of the nnrpd reader processes.

To shut down ovdb_server, send a TERM signal to the process ID in *pathrun/ovdb_server.pid* . The parent process will shut down its children and wait for their exit before exiting itself.

## History

Written by Heath Kehoe <[hakehoe@avalon.net](mailto:hakehoe@avalon.net)> for InterNetNews.

## See Also

**[ovdb](https://linux.die.net/man/5/ovdb)** (5), **[ovdb_init](https://linux.die.net/man/8/ovdb_init)** (8)
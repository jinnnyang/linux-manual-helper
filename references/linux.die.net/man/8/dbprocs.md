---
title: dbprocs(8) - Linux man page
source: "https://linux.die.net/man/8/dbprocs"
---

# dbprocs(8) - Linux man page

## Name

dbprocs - Start or stop ovdb housekeeping processes

## Synopsys

dbprocs start

dbprocs stop

## Description

**dbprocs** is a script that starts or stops housekeeping processes needed by ovdb. These are: **db_checkpoint** and **db_deadlock** , which are assumed to be in $BERKELEY_DB_BINDIR. The **dbprocs** script also periodically removes old log files.

This command is normally called automatically by **[rc.news](https://linux.die.net/man/8/rc.news)** (8).

## History

Written by Heath Kehoe <[hakehoe@avalon.net](mailto:hakehoe@avalon.net)> for InterNetNews.

## See Also

**[ovdb](https://linux.die.net/man/5/ovdb)** (5), **[rc.news](https://linux.die.net/man/8/rc.news)** (8)
---
title: ovdb_recover(8) - Linux man page
source: "https://linux.die.net/man/8/ovdb_recover"
---

# ovdb_recover(8) - Linux man page

## Name

ovdb_recover - Perform recovery on the ovdb database, if needed

## Synopsys

ovdb_recover [-f]

## Description

Attempts to open the ovdb database, and if the database needs recovery, it attempts to perform the recovery. Similar in function to the BerkeleyDB *db_recover* command.

Specify the '-f' option to force a recovery, even if the database appears to not need it. It is not an error to perform a recovery operation on a clean database. However, do not run 'ovdb_recover -f' while the database is in use by any other processes.

Returns exit status of 0 if the database did not need recovery or if recovery succeeded, and returns exit status 1 if recovery failed. In the latter case, the database may be damaged beyond repair, requiring a rebuild with **[makehistory](https://linux.die.net/man/8/makehistory)** (8).

This command is normally called automatically by **[rc.news](https://linux.die.net/man/8/rc.news)** (8).

## History

Written by Heath Kehoe <[hakehoe@avalon.net](mailto:hakehoe@avalon.net)> for InterNetNews.

## See Also

**[ovdb](https://linux.die.net/man/5/ovdb)** (5), **[makehistory](https://linux.die.net/man/8/makehistory)** (8)
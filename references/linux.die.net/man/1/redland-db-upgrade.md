---
title: redland-db-upgrade(1) - Linux man page
source: "https://linux.die.net/man/1/redland-db-upgrade"
---

# redland-db-upgrade(1) - Linux man page

## Name

redland-db-upgrade - upgrade older Redland databases to 0.9.12 format

## Synopsis

**redland-db-upgrade** *old BDB Name new BDB name*

## Description

*redland-db-upgrade* converts Redland databases from the format in 0.9.11 and earlier into the new format. It must be run on each Redland database. For example if database *a* created files *a-sp2o.db* , *a-so2p.db* and *a-po2s.db* it could be converted to a new database *b* with:

: redland-db-upgrade a b

## See Also

**[redland](https://linux.die.net/man/3/redland)** (3),

## Author

Dave Beckett - [http://purl.org/net/dajobe/](http://purl.org/net/dajobe/)
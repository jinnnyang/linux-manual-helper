---
title: dbprobe(1) - Linux man page
source: "https://linux.die.net/man/1/dbprobe"
---

# dbprobe(1) - Linux man page

## Name

dbprobe.pl - database response time and availability information

## Synopsis

dbprobe.pl [ delay ]

## Description

The **dbprobe.pl** utility is used by **[pmdadbping](https://linux.die.net/man/1/pmdadbping)** (1) to measure response time from a database. A given query is executed on the database at the requested interval ( *delay* , which defaults to 60 seconds). This response time measure can be exported via the Performance Co-Pilot framework for live and historical monitoring using **[pmdadbping](https://linux.die.net/man/1/pmdadbping)** (1).

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmdadbping](https://linux.die.net/man/1/pmdadbping)** (1) and *DBI* (3).
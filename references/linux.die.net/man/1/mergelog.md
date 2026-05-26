---
title: "mergelog(1): merge http log files by date - Linux man page"
source: "https://linux.die.net/man/1/mergelog"
---

# mergelog(1) - Linux man page

## Name

mergelog - a fast tool to merge *http* log files by date

## Synopsis

**mergelog** *logfile1 logfile2* ...

## Description

The *mergelog* program is a tool which merges by date *http* log files in 'Common Log Format'. The result is sent to the standard output. It is useful if you want to create a single log file for multiple hosts using round-robin DNS.

## See Also

*zmergelog (1)*

## Author

Bertrand Demiddelaer <[bert@zehc.net](mailto:bert@zehc.net)>
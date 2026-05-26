---
title: zmergelog(1) - Linux man page
source: "https://linux.die.net/man/1/zmergelog"
---

# zmergelog(1) - Linux man page

## Name

zmergelog - a fast tool to merge gzipped *http* log files by date

## Synopsis

**zmergelog** *logfile1 logfile2* ...

## Description

The *zmergelog* program is a tool which merges by date *http* log files in 'Common Log Format'. The result is sent to the standard output. It is useful if you want to create a single log file for multiple hosts using round-robin DNS. It can process plain text or gzipped log files.

## See Also

*mergelog (1)*

## Author

Bertrand Demiddelaer <[bert@zehc.net](mailto:bert@zehc.net)>
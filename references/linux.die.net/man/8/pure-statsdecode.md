---
title: pure-statsdecode(8) - Linux man page
source: "https://linux.die.net/man/8/pure-statsdecode"
---

# pure-statsdecode(8) - Linux man page

## Name

pure-statsdecode - Show human-readable dates from a "stats" logfile

## Syntax

pure-statsdecode *filename*  
pure-statsdecode *-*

## Description

This program decodes Pure-FTPd's "stats" log files and converts timestamps into human-readable dates.

## Options

**-**
: means to read the standard input.

**filename**
: is a log file produced with pure-ftpd -O ftpstats:/path/to/logfile

## Examples

To run this program the standard way type:

pure-statsdecode /var/log/pureftpd.log > /tmp/pureftpd.humanlog

Alternativly you can run it as:

cat /var/log/pureftpd.log | pure-statsdecode - | gzip --best > /tmp/pureftpd.humanlog.gz

## Authors

Frank DENIS <j at pureftpd dot org>

## See Also

*****[ftp](https://linux.die.net/man/1/ftp)** (1)*** , *****[pure-ftpd](https://linux.die.net/man/8/pure-ftpd)** (8) **[pure-ftpwho](https://linux.die.net/man/8/pure-ftpwho)** (8) **[pure-mrtginfo](https://linux.die.net/man/8/pure-mrtginfo)** (8) **[pure-uploadscript](https://linux.die.net/man/8/pure-uploadscript)** (8) **pure-statsdecode** (8) **[pure-pw](https://linux.die.net/man/8/pure-pw)** (8) **[pure-quotacheck](https://linux.die.net/man/8/pure-quotacheck)** (8) **[pure-authd](https://linux.die.net/man/8/pure-authd)** (8)***

**RFC 959** , **RFC 2228** , **RFC 2389** and **RFC 2428** .

## Referenced By

**[pure-pwconvert](https://linux.die.net/man/8/pure-pwconvert)** (8)
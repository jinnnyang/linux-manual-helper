---
title: pure-pwconvert(8) - Linux man page
source: "https://linux.die.net/man/8/pure-pwconvert"
---

# pure-pwconvert(8) - Linux man page

## Name

pure-pwconvert - Generate a virtual users file from system accounts

## Syntax

pure-pwconvert

## Description

This program scans system accounts ( **/etc/passwd** ) and outputs a FTP virtual users list, suitable to the **pure-pw** command.

## Files

*/etc/passwd*  
*/etc/shadow*  
*/etc/master.passwd*

## Authors

Frank Denis <j at pureftpd dot org>

## See Also

*****[ftp](https://linux.die.net/man/1/ftp)** (1)*** , *****[pure-ftpd](https://linux.die.net/man/8/pure-ftpd)** (8) **[pure-ftpwho](https://linux.die.net/man/8/pure-ftpwho)** (8) **[pure-mrtginfo](https://linux.die.net/man/8/pure-mrtginfo)** (8) **[pure-uploadscript](https://linux.die.net/man/8/pure-uploadscript)** (8) **[pure-statsdecode](https://linux.die.net/man/8/pure-statsdecode)** (8) **[pure-pw](https://linux.die.net/man/8/pure-pw)** (8) **[pure-quotacheck](https://linux.die.net/man/8/pure-quotacheck)** (8) **[pure-authd](https://linux.die.net/man/8/pure-authd)** (8)***

**RFC 959** , **RFC 2228** , **RFC 2389** and **RFC 2428** .
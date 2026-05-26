---
title: "pmiestatus(1): info from pmie stats file - Linux man page"
source: "https://linux.die.net/man/1/pmiestatus"
---

# pmiestatus(1) - Linux man page

## Name

**pmiestatus** - display information from pmie stats file

## Synopsis

**pmiestatus** *statsfile* [ *...* ]

## Description

**pmiestatus** displays information used to identify a running **pmie** process. It is mostly used by **pmie_check** and **pmie_daily** when they hunt for instances of **pmie** to check against the control file.

## Files

**$PCP_TMP_DIR/pmie/** ***

: pmie stats files

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[pmie](https://linux.die.net/man/1/pmie)** (1), **[pmie_check](https://linux.die.net/man/1/pmie_check)** (1), **[pmie_daily](https://linux.die.net/man/1/pmie_daily)** (1), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).
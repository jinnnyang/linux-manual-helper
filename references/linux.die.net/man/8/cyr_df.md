---
title: cyr_df(8) - Linux man page
source: "https://linux.die.net/man/8/cyr_df"
---

# cyr_df(8) - Linux man page

*

## Name

cyr_df - report Cyrus spool partition disk space usage

## Synopsis

**cyr_df** [ **-C** *config-file* ] [ **-m** ]

## Description

*Cyr_df* examines the Cyrus spool partitions and reports on their disk space usage. *Cyr_df* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-m**
: Report on metadata partitions rather than message file partitions.

## Files

**/etc/imapd.conf**
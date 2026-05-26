---
title: chk_cyrus(8) - Linux man page
source: "https://linux.die.net/man/8/chk_cyrus"
---

# chk_cyrus(8) - Linux man page

*

## Name

chk_cyrus - perform a consistency check of the cyrus mailstore

## Synopsis

**chk_cyrus** [ **-C** *config-file* ] [ **-P** *partition* ] [ **-M** *mailbox* ]

## Description

*Chk_cyrus* is used to perform a consistency check on the cyrus datastore, and output a list of files/directories that are expected to exist, but do not. Status messagess are output to stderr, the list of files/directories is output to stdout. This list can be passed to a backup program to aid a partial restoral, for instance.

*Chk_cyrus* reads its configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** .

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

**-P** *partition*
: Run the consistency check for only the given partition. May not be specified with -M. **-M** *mailbox* Run the consistency check for only the given mailbox. May not be specified with -P.

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)*** , *****[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8)***
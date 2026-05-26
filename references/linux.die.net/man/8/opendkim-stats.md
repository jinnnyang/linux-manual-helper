---
title: "opendkim-stats(8): output opendkim statistics - Linux man page"
source: "https://linux.die.net/man/8/opendkim-stats"
---

# opendkim-stats(8) - Linux man page

## Name

opendkim-stats - output opendkim statistics

## Synopsis

**opendkim-stats** *file*

## Description

The **opendkim-stats** utility reads from an *opendkim* statistics database and dumps the data therein to standard output. It takes as its only argument the path to this database. The *opendkim* statistics gathering is disabled by default, but can be enabled through a *Statistics* entry in */etc/opendkim.conf.*

See the ***[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5)* man page for details.

## See Also

***[opendkim](https://linux.die.net/man/8/opendkim)** (8), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5)*

## Version

This man page covers the *opendkim-stats* that shipped with version 2.4.2 of *OpenDKIM.*
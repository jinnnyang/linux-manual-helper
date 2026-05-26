---
title: munin-cron(8) - Linux man page
source: "https://linux.die.net/man/8/munin-cron"
---

# munin-cron(8) - Linux man page

## Name

munin-cron - A program to batch other Munin master programs

## Synopsis

munin-cron [--options]

## Options

**--service <service>**

: Limit services to <service>. Multiple --service options may be supplied. [unset]

**--host <host>**
: Limit hosts to <host>. Multiple --host options may be supplied. [unset]

**--config <file>**
: Use <file> as configuration file. [ */etc/munin/munin.conf* ]

## Description

Munin-cron is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.

Munin-cron batches all the above tasks by running their respective programs. All parameters are passed directly to the underlying programs, so only use parameters that are understood by all the other programs.

## Authors

Audun Ytterdal and Jimmy Olsen.

## Copyright

Copyright © 2002-2008 Audun Ytterdal and Jimmy Olsen / Linpro AS .

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE .

This program is released under the GNU General Public License

## Referenced By

**[munin](https://linux.die.net/man/8/munin)** (8)
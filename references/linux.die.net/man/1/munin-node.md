---
title: munin-node(1) - Linux man page
source: "https://linux.die.net/man/1/munin-node"
---

# munin-node(1) - Linux man page

## Name

munin-node - A daemon to gather information in cooperation with the main Munin program

## Synopsis

munin-node [--options]

## Description

munin-node is a daemon for reporting statistics on system performance.

It doesn't produce these itself, but instead relies on a number of plugins which are responsible for gathering the data they require, and describing how this should be graphed. In fact, it does little more than fielding requests from the Munin master, running the appropriate plugins, and returning the output they produce.

## Options

**--config <configfile>**

: Use <file> as configuration file. [/etc/munin/munin-node.conf]

**--[no]paranoia**
: Only run plugins owned by root. Check permissions as well. [--noparanoia]

**--help**
: View this help message.

**--debug**
: View debug messages. This can be very verbose.

**--pidebug**
: Plugin debug. Sets the environment variable MUNIN_DEBUG to 1 so that plugins may enable debugging.

## Files

```
/etc/munin/munin-node.conf
/etc/munin/plugins/*
/etc/munin/plugin-conf.d/*
/var/run/munin/munin-node.pid
/var/log/munin/munin-node.log
```

## Version

This is munin-node v2.0.12

$Id$

## Authors

Audun Ytterdal, Jimmy Olsen, and Tore Anderson.

## Bugs

Please see <[http://munin-monitoring.org/report/1](http://munin-monitoring.org/report/1)>.

## Copyright

Copyright © 2002-2006 Audun Ytterdal, Jimmy Olsen, and Tore Anderson / Linpro AS .

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE .

This program is released under the GNU General Public License

## See Also

For information on configuration options, please refer to the man page for *munin-node.conf* .

Many plugins can report whether or not they can reasonably be used on the node. "munin-node-configure" can use this information to help manage installed plugins.

The network protocol is documented at <[http://munin-monitoring.org/wiki/network-protocol](http://munin-monitoring.org/wiki/network-protocol)>
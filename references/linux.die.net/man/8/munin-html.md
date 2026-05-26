---
title: munin-html(8) - Linux man page
source: "https://linux.die.net/man/8/munin-html"
---

# munin-html(8) - Linux man page

## Name

munin-html - A program to generate html-pages in an Munin installation

## Synopsis

munin-html [options]

## Options

**--service <service>**

: Limit services to those of <service>. Multiple --service options may be supplied. [unset]

**--host <host>**
: Limit hosts to those of <host<gt>. Multiple --host options may be supplied. [unset]

**--config <file>**
: Use <file> as configuration file. [/etc/munin/munin.conf]

**--help**
: View help message.

**--[no]debug**
: If set, view debug messages. [--nodebug]

## Description

Munin-html is a part of the package Munin, which is used in combination with Munin's node. Munin is a group of programs to gather data from Munin's nodes, graph them, create html-pages, and optionally warn Nagios about any off-limit values.

Munin-html creates the html pages.

## Files

```
/etc/munin/munin.conf
/var/lib/munin/datafile
/var/log/munin/munin-html
/var/cache/munin/www/*
/var/run/munin/*
```

## Version

This is munin-html version svn-trunk-r4007

## Authors

Knut Haugen, Audun Ytterdal and Jimmy Olsen.

## Bugs

munin-html does, as of now, not check the syntax of the configuration file.

Please report other bugs in the bug tracker at <[http://munin-monitoring.org/](http://munin-monitoring.org/)>.

## Copyright

Copyright © 2002-2009 Knut Haugen, Audun Ytterdal, and Jimmy Olsen / Linpro AS .

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE .

This program is released under the GNU General Public License

## See Also

For information on configuration options, please refer to the man page for *munin.conf* .

## Referenced By

**[munin](https://linux.die.net/man/8/munin)** (8)
---
title: "munindoc(1): Munin documentation - Linux man page"
source: "https://linux.die.net/man/1/munindoc"
---

# munindoc(1) - Linux man page

## Name

munindoc - Munin documentation

## Description

This program displays Munin documentation, esp. plugin documentation. Note that not all plugins are documented yet.

Most Munin commands (such as munin-run, and munindoc itself) is only documented through the usual Unix man command.

## Plugin Documentation

The plugin documentation should include basic usage information, anything you want to know about configuration, and how to interpret the output.

Additional information typically found is usually the name of the plugin author, licensing and "magic markers" which controls plugin auto configuration (done by munin-node-configure).

If you want to document a plugin you can take a look at [http://munin-monitoring.org/wiki/munindoc](http://munin-monitoring.org/wiki/munindoc) for details on how to do it.

## Author

(C) 2008-2009 Nicolai Langfeldt, Redpill Linpro AS . ...But all the work is handed off to the perldoc command once we have located the Munin documentation files.

## License

GPLv2
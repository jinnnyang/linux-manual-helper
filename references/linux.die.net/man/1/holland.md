---
title: "holland(1): pluggable database backup agent - Linux man page"
source: "https://linux.die.net/man/1/holland"
---

# holland(1) - Linux man page

## Name

holland - pluggable database backup agent

## Synopsis

holland [global-options] command [command-options]

## Description

Holland provides a pluggable framework through which to perform database backups.

This framework primarily targets MySQL, but there are plans to support other database platforms such as PostgreSQL in the future

Holland supports three kinds of plugins currently:

• Backup plugins

• Command plugins

• Library plugins
Backup plugins are used for defined backup jobs in order to perform some task. The currently available backup plugins include:
• mysqldump

• mysqlhotcopy (raw file backups for non-transactional tables)

• mysql-lvm (raw file backups using LVM filesystem snasphots)

• maatkit (mk-parallel-dump)
Command plugins are used to add additional commands to the holland shell. Currently available commands include:
• backup - run one or more backup jobs

• list-plugins - show known plugins

• list-backups - show completed backup jobs

• mk-config - generate a job config for a given backup plugin
Library plugins simply provide support for other plugins. Currently available library plugins include:
• holland.lib.mysql - Core MySQL support

• holland.lib.archive - Standardized access to multiple archive formats

• holland.lib.compression - Standardized access to compression streams

## Options

**--config=** *<file>*

: Read configuration settings from <file>, if it exists.

**--version , -V**
: Show this program's version number and exit.

**--help , -h**
: Show this help message and exit.

## Problems

1.

restore is still a manual process

## See Also

• *Python Eggs <[http://peak.telecommunity.com/DevCenter/PythonEggs](http://peak.telecommunity.com/DevCenter/PythonEggs)>*
: 
  • *pkg_resources <[http://peak.telecommunity.com/DevCenter/PkgResources](http://peak.telecommunity.com/DevCenter/PkgResources)>*
  
  • *Plugins Using Eggs*

*<[http://ianbicking.org/docs/pycon2006/plugins.html](http://ianbicking.org/docs/pycon2006/plugins.html)>*
• **man holland-mysqlhotcopy**

• **man holland-mysqldump**

• **man holland-mysqllvm**

## Author

Andrew Garner <[andrew.garner@rackspace.com](mailto:andrew.garner@rackspace.com)>

## Copyright

Other/Proprietary
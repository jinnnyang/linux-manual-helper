---
title: "arched(8): ARC Hosting Environment Daemon - Linux man page"
source: "https://linux.die.net/man/8/arched"
---

# arched(8) - Linux man page

## Name

arched - ARC Hosting Environment Daemon

## Synopsis

**arched** [ *OPTION* ]...

## Description

arched is the ARC Hosting Environment Daemon and is responsible for...

## Options

**-f** , **--foreground**
: run daemon in foreground

**-c** , **--xml-config**
: full path of XML config file

**-i** , **--ini-config**
: full path of INI config file

**-d** , **--config-dump**
: dump XML config generated from INI one

**-p** , **--pid-file**
: full path of pid file

**-u** , **--user**
: user name to switch after starting

**-g** , **--group**
: group name to switch after starting

**-s** , **--schema**
: full path of XML schema file to be used for validating configuration

**-v** , **--version**
: output version information and exit

**-a** , **--install**
: install windows service (only works on windows)

**-r** , **--uninstall**
: uninstall windows service (only works on windows)

## Reporting Bugs

Report bugs to [http://bugzilla.nordugrid.org/](http://bugzilla.nordugrid.org/)

## Copyright

APACHE LICENSE Version 2.0

## Files

**/etc/arc.conf**

## Author

Aleksandr Konstantinov <[aleks@fys.uio.no](mailto:aleks@fys.uio.no)>
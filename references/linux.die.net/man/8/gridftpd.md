---
title: "gridftpd(8): ARC GridFTP Server - Linux man page"
source: "https://linux.die.net/man/8/gridftpd"
---

# gridftpd(8) - Linux man page

## Name

gridftpd - ARC GridFTP Server

## Synopsis

**gridftpd** [ *OPTION* ]...

## Description

gridftpd is the daemon running the ARC GridFTP server. This server has plugins to allow job submission from Grid clients and to expose a local filesystem as a Grid Storage Element. For more information see "The ARC Computing Element System Administrator Guide" (NORDUGRID-MANUAL-20).

## Options

**-h**
: display help text

**-p** *number*
: port on which to listen

**-c** *path*
: full path to config file

**-n** *number*
: maximum number of connections allowed

**-b** *number*
: default buffer size

**-B** *number*
: maximum buffer size

**-F**
: run daemon in foreground

**-U** *user[:group]*
: user (and group) name to switch to after starting

**-L** *path*
: path to log file

**-P** *path*
: path to pid file

**-d** *number*
: debug level, from 0 (lowest verbosity) to 5 (highest verbosity)

## Reporting Bugs

Report bugs to [http://bugzilla.nordugrid.org/](http://bugzilla.nordugrid.org/)

## Copyright

APACHE LICENSE Version 2.0

## Files

**/etc/arc.conf**

## Author

David Cameron <[d.g.cameron@fys.uio.no](mailto:d.g.cameron@fys.uio.no)>
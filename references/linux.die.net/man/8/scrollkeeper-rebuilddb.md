---
title: scrollkeeper-rebuilddb(8) - Linux man page
source: "https://linux.die.net/man/8/scrollkeeper-rebuilddb"
---

# scrollkeeper-rebuilddb(8) - Linux man page

## Name

scrollkeeper-rebuilddb - rebuild the scrollkeeper document catalog database

## Synopsis

**scrollkeeper-rebuilddb** [-p *path* ] [-v] [-q]

## Description

This rebuilds the ScrollKeeper database from the original OMF metadata files and documents. Under normal situations, this tool is not necessary. It is useful however if the database becomes corrupt, which could be caused by interruption of ScrollKeeper during an update of the database.

Errors and warnings are logged to /var/log/scrollkeeper.log.

## Options

*-p path*

: Use *path* as the ScrollKeeper database directory.

*-v*

Verbose. Show warnings and error messages in addition to logging them to /var/log/scrollkeeper.log.

*-q*

Run in quiet mode, suppressing output of all but the most serious warning and error messages to STDOUT. Note that most output to the log file will be unchanged.

## Files

**/var/lib/scrollkeeper/scrollkeeper_docs  
/var/lib/scrollkeeper/TOC/<docnumber>  
/var/lib/scrollkeeper/<locale>/scrollkeeper_cl.xml  
/var/lib/scrollkeeper/<locale>/scrollkeeper_extended_cl.xml  
/var/log/scrollkeeper.log**

## Author

Laszlo Kovacs <[laszlo.kovacs@sun.com](mailto:laszlo.kovacs@sun.com)>  
Dan Mueth <[d-mueth@uchicago.edu](mailto:d-mueth@uchicago.edu)>

## See Also

**[scrollkeeper-config](https://linux.die.net/man/1/scrollkeeper-config)** (1), **[scrollkeeper-gen-seriesid](https://linux.die.net/man/1/scrollkeeper-gen-seriesid)** (1), **[scrollkeeper.conf](https://linux.die.net/man/5/scrollkeeper.conf)** (5), **[scrollkeeper](https://linux.die.net/man/7/scrollkeeper)** (7), **[scrollkeeper-preinstall](https://linux.die.net/man/8/scrollkeeper-preinstall)** (8), **[scrollkeeper-update](https://linux.die.net/man/8/scrollkeeper-update)** (8)
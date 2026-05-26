---
title: scrollkeeper-config(1) - Linux man page
source: "https://linux.die.net/man/1/scrollkeeper-config"
---

# scrollkeeper-config(1) - Linux man page

## Name

scrollkeeper-config - print ScrollKeeper configuration information

## Synopsis

**scrollkeeper-config** [--help] [--version] [--prefix] [--localstatedir] [--pkglocalstatedir] [--pkgdatadir] [--omfdir]

## Description

This prints out various ScrollKeeper configuration information. It is useful for application building and packaging procedures.

## Options

*--help*
: Show usage (help) information.

*--version*
: Show version number.

*--prefix*
: Outputs the prefix used to install ScrollKeeper.

*--localstatedir*
: Outputs the localstatedir used to install ScrollKeeper.

*--pkglocalstatedir*
: Outputs pkglocalstatedir. This is the directory under localstatedir where ScrollKeeper keeps its database.

*--pkgdatadir*
: Outputs pkgdatadir. This is the directory under datadir where ScrollKeeper keeps its non-variable (ie. non-database) files.

*--omfdir*
: Directory where ScrollKeeper looks for OMF files.

## Author

Laszlo Kovacs <[laszlo.kovacs@sun.com](mailto:laszlo.kovacs@sun.com)>  
Dan Mueth <[d-mueth@uchicago.edu](mailto:d-mueth@uchicago.edu)>

## See Also

***[scrollkeeper-gen-seriesid](https://linux.die.net/man/1/scrollkeeper-gen-seriesid)** (1)* , ***[scrollkeeper.conf](https://linux.die.net/man/5/scrollkeeper.conf)** (5)* , ***[scrollkeeper](https://linux.die.net/man/7/scrollkeeper)** (7)* , ***[scrollkeeper-preinstall](https://linux.die.net/man/8/scrollkeeper-preinstall)** (8)* , ***[scrollkeeper-rebuilddb](https://linux.die.net/man/8/scrollkeeper-rebuilddb)** (8)* , ***[scrollkeeper-update](https://linux.die.net/man/8/scrollkeeper-update)** (8)*
---
title: "vboxd.conf(5): config file for vboxd - Linux man page"
source: "https://linux.die.net/man/5/vboxd.conf"
---

# vboxd.conf(5) - Linux man page

## Name

vboxd.conf - config file for vboxd (the daemon)

## Description

This file is used to configure who may access which voice box folders.

Everything after "#" is ignored, as are empty lines. All arguments must be separated by whitespace (spaces, tabs). Arguments may not contain whitespace.

**Login lines**
: 
  The login lines set who may connect to the vbox daemon. Hosts that are not in this list are not allowed to connect.
  
  **Format : L:HOSTPATTERN:ACCESS**
: **HOSTPATTERN**
: UN*X pattern of a hostname or ip address.
: **ACCESS**
: "Y" means access is granted, "N" means access is denied.

**Access lines**
: 
  The access lines set the password for each user and what rights he or she has.
  
  ```
  Format : A:HOSTPATTERN:MODE:NAME:PASSWORD:SPOOLDIR:INCOMINGDIR
  ```
: **HOSTPATTERN**
: UN*X pattern of a hostname or ip address.
: **MODE**
: Name to use with LOGIN.
: **PASSWORD**
: Password for LOGIN.
: **SPOOLDIR**
: Spool directory for this user. You must give the whole path.
: **INCOMINGDIR**
: Directory with messages for this user. You may give a full path or a path relative to SPOOLDIR.

## Files

**/etc/isdn/vboxd.conf**

: this configuration file

**/usr/doc/isdnutils/examples/vboxd.conf**
: an example

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.
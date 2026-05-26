---
title: glusterd(8) - Linux man page
source: "https://linux.die.net/man/8/glusterd"
---

# glusterd(8) - Linux man page

## Name

Glusterd - Gluster elastic volume management daemon

## Synopsis

**glusterd** *[OPTION...]*

## Description

The glusterd daemon is used for elastic volume management. The daemon must be run on all export servers.

## Options

### Basic options

**-l=<LOGFILE>, --log-file=<LOGFILE>**
: File to use for logging.

**-L=<LOGLEVEL>, --log-level=<LOGLEVEL>**
: Logging severity. Valid options are TRACE, DEBUG, INFO, WARNING, ERROR and CRITICAL (the default is INFO).

**--debug**
: Run the program in debug mode. This option sets **--no-daemon** , **--log-level** to DEBUG and **--log-file** to console.

**-N, --no-daemon**
: Run the program in the foreground.

### Miscellaneous Options:

**-?, --help**
: Display this help.

**--usage**
: Display a short usage message.

**-V, --version**
: Print the program version.

## Files

/etc/glusterd/*

## See Also

```
fusermount (1),  mount.glusterfs (8),  glusterfs (8),  gluster (8)
```

## Copyright

```
Copyright (c) 2006-2011  Gluster, Inc.  <http://www.gluster.com>
```

## Referenced By

**[glusterd_selinux](https://linux.die.net/man/8/glusterd_selinux)** (8)
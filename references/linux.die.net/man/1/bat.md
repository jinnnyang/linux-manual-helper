---
title: "bat(1): Bacula Administration Tool Console - Linux man page"
source: "https://linux.die.net/man/1/bat"
---

# bat(1) - Linux man page

## Name

bat - Bacula Administration Tool Console

## Synopsis

**bat** [options]

## Description

This manual page documents briefly the **bat** command, the Qt4 version of the Bacula Administration Tool console. This is a GUI full featured program similar the bconsole program, but it is graphical oriented and more features.

## Options

bat [-s] [-c config_file] [-d debug_level] [-t]

**-c <config>**
: Specify configuration file. Default is bat.conf.

**-d <nn>**
: Set debug level to *nn* .

**-s**
: No signals. Used in debugging only.

**-t**
: Test config mode: read configuration and exit.

**-?**
: Show version and usage of program.

## See Also

***[bacula-dir](https://linux.die.net/man/8/bacula-dir)** (8)* , ***bls** (1)* , ***bextract** (1)* .

## Author

This manual page was written by Kern Sibbald.
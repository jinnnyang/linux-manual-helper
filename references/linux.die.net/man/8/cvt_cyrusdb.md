---
title: cvt_cyrusdb(8) - Linux man page
source: "https://linux.die.net/man/8/cvt_cyrusdb"
---

# cvt_cyrusdb(8) - Linux man page

*

## Name

cvt_cyrusdb - convert a database file between cyrus database formats

## Synopsis

**cvt_cyrusdb** [ **-C** *config-file* ] <old-file> <old-fileformat> <new-file> <new-file-format>

## Description

*cvt_cyrusdb* is used to convert a cyrusdb file between different database backends. Note that you should not attempt to use the same file for input and output.

Running without any options will list the available database backends.

*cvt_cyrusdb* reads any applicable configuration options out of the ***[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)* file unless specified otherwise by **-C** . note that the file locations are NOT read out of the configuration file, and must be supplied on the command line.

## Options

**-C** *config-file*
: Read configuration options from *config-file* .

## Files

**/etc/imapd.conf**

## See Also

*****[imapd.conf](https://linux.die.net/man/5/imapd.conf)** (5)***
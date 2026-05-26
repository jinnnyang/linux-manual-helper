---
title: unbound-checkconf(8) - Linux man page
source: "https://linux.die.net/man/8/unbound-checkconf"
---

# unbound-checkconf(8) - Linux man page

## Name

unbound-checkconf - Check unbound configuration file for errors.

## Synopsis

**unbound-checkconf** [ **-h** ] [ **-o** *option* ] [ *cfgfile* ]

## Description

**Unbound-checkconf** checks the configuration file for the ***[unbound](https://linux.die.net/man/8/unbound)** (8)* DNS resolver for syntax and other errors. The config file syntax is described in ***[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5)* .

The available options are:

**-h**
: Show the version and commandline option help.

**-o *option***
: If given, after checking the config file the value of this option is printed to stdout. For "" (disabled) options an empty line is printed.

*cfgfile*
: The config file to read with settings for unbound. It is checked. If omitted, the config file at the default location is checked.

## Exit Code

The unbound-checkconf program exits with status code 1 on error, 0 for a correct config file.

## Files

*/etc/unbound/unbound.conf*
: unbound configuration file.

## See Also

***[unbound.conf](https://linux.die.net/man/5/unbound.conf)** (5)* , ***[unbound](https://linux.die.net/man/8/unbound)** (8)* .
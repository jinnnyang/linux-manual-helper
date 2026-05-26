---
title: dt-libval_check_conf(1) - Linux man page
source: "https://linux.die.net/man/1/dt-libval_check_conf"
---

# dt-libval_check_conf(1) - Linux man page

## Name

dt-libval_check_conf - command-line program for checking validity of the validator configuration files.

## Synopsis

```
dt-libval_check_conf [options]
```

## Description

This program checks a given validator configuration file for any syntax errors. If no file is specified as a command line option, the default **dnsval.conf** file is checked.

## Return Values

The program returns 0 on success and -1 on failure.

## Options

-d, --dnsval-conf

: Specifies the location for the dnsval.conf file. If this option is not specified the default dnsval.conf file recognized by the validator library is used instead.

-r, --resolv-conf
: Specifies the location for the resolv.conf file. If this option is not specified the default resolv.conf file recognized by the validator library is used instead.

-i, --root-hints
: Specifies the location for the root.hints file. If this option is not specified the default root.hints file recognized by the validator library is used instead.

-v, --verbose
: Displays detailed messages and warnings associated with the validator configuration file check process.

-h, --help
: Displays a usage help message and exits the program.

## Copyright

Copyright 2005-2012 SPARTA , Inc. All rights reserved. See the COPYING file included with the DNSSEC-Tools package for details.

## Authors

Suresh Krishnaswamy ([suresh@tislabs.com](mailto:suresh@tislabs.com))

## See Also

****[dnsval.conf](https://linux.die.net/man/3/dnsval.conf)** (3)**
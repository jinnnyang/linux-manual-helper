---
title: ipmidetect.conf(5) - Linux man page
source: "https://linux.die.net/man/5/ipmidetect.conf"
---

# ipmidetect.conf(5) - Linux man page

## Name

ipmidetect.conf - specify alternate default values for the ipmidetect library

## Description

Through a configuration file, system administrators may override the default values used in the ****ipmidetect_load_data** (3)** API function.

The configuration file is stored at /etc/ipmidetect.conf.

## Configuration Options

The following are a list of configuration options that can be specified in the configuration file. Each configuration option must be listed on a separate line. Arguments for an option are separated by any amount of whitespace. Multiple arguments are also separated by whitespace. Comments can be marked by using the pound sign ("#") character, and lines can be continued on the next using backslash ("\").

*hostnames host1 host2 host3 ...*
: Specify the hostname of the server to reach. Multiple hostnames can be listed up to a maximum of 8.

*port num*
: Specify the port.

*timeout_len seconds*
: Specify the timeout length in seconds.

## Files

/etc/ipmidetect.conf

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2007-2008 Lawrence Livermore National Security, LLC.  
Copyright © 2007 The Regents of the University of California.

## See Also

**[libipmidetect](https://linux.die.net/man/3/libipmidetect)** (3), **[ipmidetect](https://linux.die.net/man/8/ipmidetect)** (8)

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)
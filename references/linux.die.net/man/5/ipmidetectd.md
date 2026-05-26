---
title: "ipmidetectd.conf(5): ipmidetectd config file - Linux man page"
source: "https://linux.die.net/man/5/ipmidetectd.conf"
---

# ipmidetectd.conf(5) - Linux man page

## Name

ipmidetectd.conf - ipmidetectd configuration file

## Description

The **ipmidetectd** configuration file configures the **ipmidetectd** daemon.

The default configuration file loaded is /etc/ipmidetectd.conf.

The configuration options that can be specified in the configuration file are listed below. Each configuration option must be listed on a separate line. Arguments for an option are separated by any amount of whitespace. Multiple arguments are also separated by whitespace. Comments can be marked by using the pound sign ("#") character, and lines can be continued on the next using backslash ("\").

## Ipmidetectd Configuration Options

*ipmiping_period num*

: Specify the period time in milliseconds that IPMI pings should be regularly sent out. Default is 15000.

*ipmidetectd_server_port port*
: Specify the alternate default port the ipmidetectd server should listen for requests off of. Default is 9225.

*host string*
: Specify a host or IP address the ipmidetectd daemon should send IPMI pings to. Can be specified as many times as necessary. Can accept host ranges as input. See HOSTRANGED SUPPORT ****[ipmidetect](https://linux.die.net/man/8/ipmidetect)** (8)** for information on ranged formats.

## Files

/etc/ipmidetectd.conf

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2007-2008 Lawrence Livermore National Security, LLC.  
Copyright © 2007 The Regents of the University of California.

## See Also

**[ipmidetectd](https://linux.die.net/man/8/ipmidetectd)** (8), **[ipmidetect](https://linux.die.net/man/8/ipmidetect)** (8)

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)
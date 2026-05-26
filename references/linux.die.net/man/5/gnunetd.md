---
title: "gnunetd.conf(5): GNUnet daemon config file - Linux man page"
source: "https://linux.die.net/man/5/gnunetd.conf"
---

# gnunetd.conf(5) - Linux man page

## Name

gnunetd.conf - GNUnet daemon configuration file

## Synopsis

/etc/gnunetd.conf

## Description

GNUnet uses two configuation files, one for user interfaces (gnunet.conf) and one for the server (gnunetd) and associated administrative tools. This man page describes the configuration file for the server.

/etc/gnunetd.conf is the default location for the configuration file used by gnunetd, the GNUnet daemon. It contains the network and resource configuration for the peer. You should use gnunet-setup to create the configuration. Use the -c option to specify alternative locations for the configuration file. Binary distributions are encouraged to install an appropriate configuration file in /etc/gnunetd.conf.

The basic structure of the configuration file is the following. The file is split into sections. Every section begins with [SECTIONNAME] and contains a number of options of the form OPTION=VALUE. Empty lines and lines beginning with a # are treated as comments. Some options are optional, in particular certain sections are not used at all unless the corresponding service module is loaded (e.g. you do not have to configure the SMTP transport unless you decide to use it).

## Files

/etc/gnunetd.conf
: gnunetd configuration file

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunet-setup](https://linux.die.net/man/1/gnunet-setup)** (1)* , ***[gnunet.conf](https://linux.die.net/man/5/gnunet.conf)** (5)* , ***[gnunet-update](https://linux.die.net/man/1/gnunet-update)** (1)*

## Referenced By

**[gnunet-peer-info](https://linux.die.net/man/1/gnunet-peer-info)** (1), **[gnunet-stats](https://linux.die.net/man/1/gnunet-stats)** (1), **[gnunet-transport-check](https://linux.die.net/man/1/gnunet-transport-check)** (1), **[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)
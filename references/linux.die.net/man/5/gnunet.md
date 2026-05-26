---
title: "gnunet.conf(5): GNUnet client config file - Linux man page"
source: "https://linux.die.net/man/5/gnunet.conf"
---

# gnunet.conf(5) - Linux man page

## Name

gnunet.conf - GNUnet client configuration file

## Synopsis

~/.gnunet/gnunet.conf

## Description

GNUnet uses two configuation files, one for user interfaces (gnunet.conf) and one for the server (gnunetd) and associated administrative tools. This man page describes the configuration file for the clients.

~/.gnunet/gnunet.conf is the default location for the configuration file used by the gnunet clients (such as gnunet-gtk, gnunet-insert, gnunet-search, etc.). Use gnunet-setup to create the configuration. The defaults should work fine for most users.

The configuration file is used to allow users to customize GNUnet according to their needs. The user configuration allows the specification of personal options, such as the nickname in the chat.
The basic structure of the configuration file is the following. The file is split into sections. Every section begins with [SECTIONNAME] and contains a number of options of the form OPTION=VALUE. Empty lines and lines beginning with a # are treated as comments. Almost all options are optional and the tools resort to reasonable defaults if they are not present.

## Files

~/.gnunet/gnunet.conf
: GNUnet client (per local user) configuration file

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunet-setup](https://linux.die.net/man/1/gnunet-setup)** (1)* , ***[gnunetd.conf](https://linux.die.net/man/5/gnunetd.conf)** (5)* , ***[gnunet-update](https://linux.die.net/man/1/gnunet-update)** (1)*

## Referenced By

**[gnunet-auto-share](https://linux.die.net/man/1/gnunet-auto-share)** (1), **[gnunet-chat](https://linux.die.net/man/1/gnunet-chat)** (1), **[gnunet-download](https://linux.die.net/man/1/gnunet-download)** (1), **[gnunet-insert](https://linux.die.net/man/1/gnunet-insert)** (1), **[gnunet-search](https://linux.die.net/man/1/gnunet-search)** (1), **[gnunet-stats](https://linux.die.net/man/1/gnunet-stats)** (1), **[gnunet-tbench](https://linux.die.net/man/1/gnunet-tbench)** (1), **[gnunet-testbed](https://linux.die.net/man/1/gnunet-testbed)** (1), **[gnunet-tracekit](https://linux.die.net/man/1/gnunet-tracekit)** (1), **[gnunet-unindex](https://linux.die.net/man/1/gnunet-unindex)** (1), **[gnunet-vpn](https://linux.die.net/man/1/gnunet-vpn)** (1)
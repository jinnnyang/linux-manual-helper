---
title: "gnunet-peer-info(1): other known nodes - Linux man page"
source: "https://linux.die.net/man/1/gnunet-peer-info"
---

# gnunet-peer-info(1) - Linux man page

## Name

gnunet-peer-info - Display information about other known nodes.

## Synopsis

**gnunet-peer-info** [ *options* ]

## Description

**gnunet-peer-info** display the last known IP and GNUnet host address of known nodes.

## Options

-c FILENAME, --config=FILENAME
: Load config file (default: /etc/gnunet.conf)

-h, --help
: Print help page

-H HOSTNAME, --host=HOSTNAME
: Specify host on which gnunetd is running

-n, --numeric
: Disable resolution of IPs to hostnames

-q, --quiet
: Do not print anything but the peer identities

-s, --self
: Print only our own identity (together with "-q", this is the exact line that other peers would have to put in to their friends file in order to consider this peer one of their friends in F2F mode).

-v, --version
: Print the version number

-L LOGLEVEL, --loglelvel=LOGLEVEL
: Set the loglevel

## Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunetd.conf](https://linux.die.net/man/5/gnunetd.conf)** (5)* , ***[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)*

## Referenced By

**[gnunet-update](https://linux.die.net/man/1/gnunet-update)** (1)
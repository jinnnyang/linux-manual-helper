---
title: gnunet-stats(1) - Linux man page
source: "https://linux.die.net/man/1/gnunet-stats"
---

# gnunet-stats(1) - Linux man page

## Name

gnunet-stats - Display statistics about your GNUnet server.

## Synopsis

**gnunet-stats** [ *options* ]

## Description

**gnunet-stats** is used to display detailed information about various aspect of gnunetd's operation. This tool only works if the "stats" module is loaded by gnunetd.

## Options

-c FILENAME, --config=FILENAME
: load config file

-h, --help
: print this page

-H HOSTNAME, --host=HOSTNAME
: on which host is gnunetd running (default: localhost). You can also specify a port using the syntax HOSTNAME:PORT. The default port is 2087.

-L LOGLEVEL, --loglevel=LOGLEVEL
: 
  set
  
  the loglevel

-p, --protocols
: print supported protocol messages

-v, --version
: 
  print
  
  version number

## Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunetd.conf](https://linux.die.net/man/5/gnunetd.conf)** (5)* , ***[gnunet.conf](https://linux.die.net/man/5/gnunet.conf)** (5)* , ***[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)*
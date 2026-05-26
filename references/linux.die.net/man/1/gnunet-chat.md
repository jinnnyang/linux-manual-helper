---
title: "gnunet-chat(1): CLI to chat via GNUnet - Linux man page"
source: "https://linux.die.net/man/1/gnunet-chat"
---

# gnunet-chat(1) - Linux man page

## Name

gnunet-chat - a command line interface to chat via GNUnet

## Synopsis

**gnunet-chat** [ *OPTIONS* ]

## Description

Chat via GNUnet

**-h** , **--help**
: print help page

**-c *FILENAME*** , **--config=FILENAME**
: load config file (defaults: ~/.gnunet/gnunet.conf)

**-v** , **--version**
: print the version number

**-n** *NICKNAME*
: use NICKNAME for the nick

**-L *LOGLEVEL*** , **--loglevel=LOGLEVEL**
: change the loglevel. Possible values for LOGLEVEL are NOTHING, FATAL, ERROR, FAILURE, WARNING, MESSAGE, INFO, DEBUG, CRON and EVERYTHING.

## Notes

gnunet-chat is meant as a demo application for how to implement applications using the GNUnet infrastructure. It is not meant as a serious tool. You need to enable the "chat" in gnunet.conf in order to use gnunet-chat. gnunet-chat is neither efficient nor secure and has serious design flaws.

## Files

~/.gnunet/gnunet.conf
: GNUnet configuration file

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunet.conf](https://linux.die.net/man/5/gnunet.conf)** (5)* , ***[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)*
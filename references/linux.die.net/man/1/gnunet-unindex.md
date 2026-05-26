---
title: gnunet-unindex(1) - Linux man page
source: "https://linux.die.net/man/1/gnunet-unindex"
---

# gnunet-unindex(1) - Linux man page

## Name

gnunet-unindex - a command line interface for deleting indexed files from GNUnet

## Synopsis

**gnunet-unindex** [ *OPTIONS* ] FILENAME

## Description

gnunet-unindex is used for deleting indexed files from GNUnet.

**-c *FILENAME*** , **--config=FILENAME**
: use config file (defaults: ~/.gnunet/gnunet.conf)

**-h** , **--help**
: print help page

**-H *HOSTNAME*** , **--host= *HOSTNAME***
: on which host is gnunetd running (default: localhost). You can also specify a port using the syntax HOSTNAME:PORT. The default port is 2087.

**-L *LOGLEVEL*** , **--loglevel=LOGLEVEL**
: Change the loglevel. Possible values for LOGLEVEL are NOTHING, FATAL, ERROR, WARNING, INFO, STATUS and DEBUG. Note that options in the configuration file take precedence over this option (the argument will be ignored in that case).

**-v** , **--version**
: print the version number

**-V** , **--verbose**
: be verbose

## Notes

You can only unindex files that you indexed and that you still have available locally in full. You should use gnunet-unindex on files that you indexed (not inserted) and that you are going to delete or move locally.

## Files

~/.gnunet/gnunet.conf
: GNUnet configuration file

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***gnunet-gtk** (1)* , ***[gnunet-insert](https://linux.die.net/man/1/gnunet-insert)** (1)* , ***gnunet-gtk** (1)* , ***[gnunet-search](https://linux.die.net/man/1/gnunet-search)** (1)* , ***[gnunet-download](https://linux.die.net/man/1/gnunet-download)** (1)* , ***[gnunet.conf](https://linux.die.net/man/5/gnunet.conf)** (5)* , ***[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)*
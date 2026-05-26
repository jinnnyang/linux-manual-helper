---
title: gnunet-testbed(1) - Linux man page
source: "https://linux.die.net/man/1/gnunet-testbed"
---

# gnunet-testbed(1) - Linux man page

## Name

gnunet-testbed - interactive environment for GNUnet simulations

## Synopsis

**gnunet-testbed** [ *OPTIONS* ]

## Description

gnunet-testbed can be used to control GNUnet peers to perform testing and benchmarking of the system. Note that gnunet-testbed is at this point still a very new tool and not functional. gnunet-testbed is fully scriptable and uses bash as a scripting language. All features of bash are supported, including the execution of arbitrary shell commands. gnunet-testbed extends bash with additional, testbed specific commands.

**-h** , **--help**
: print help page

**-c *FILENAME*** , **--config=FILENAME**
: load config file (defaults: ~/.gnunet/gnunet.conf)

**-v** , **--version**
: print the version number

**-L *LOGLEVEL*** , **--loglevel=LOGLEVEL**
: change the loglevel. Possible values for LOGLEVEL are NOTHING, FATAL, ERROR, FAILURE, WARNING, MESSAGE, INFO, DEBUG, CRON and EVERYTHING.

## Notes

gnunet-testbed is not yet fully implemented. Peers that participate in a testbed must load the testbed module.

## Files

~/.gnunet/gnunet.conf
: GNUnet configuration file

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunet.conf](https://linux.die.net/man/5/gnunet.conf)** (5)* , ***[gnunetd](https://linux.die.net/man/1/gnunetd)** (1)*
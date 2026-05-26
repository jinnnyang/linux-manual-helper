---
title: "gnunetd(1): GNUnet deamon - Linux man page"
source: "https://linux.die.net/man/1/gnunetd"
---

# gnunetd(1) - Linux man page

## Name

gnunetd - The GNUnet deamon

## Synopsis

**gnunetd** [ *OPTIONS* ]

## Description

The GNUnet deamon, required for any GNUnet operations (searches, downloads, etc). gnunetd does not require root rights.

**-c *FILENAME*** , **--config=FILENAME**
: load config file (default: /etc/gnunet.conf)

**-d** , **--debug**
: do not detach from the console (for debugging); log messages are written to stderr in addition to the logfile.

**-h** , **--help**
: print help page

**-l** , **--loud**
: print all log messages (to stderr). Only works together with the -d option. Also disables logging to files.

**-L *LOGLEVEL*** , **--loglevel=LOGLEVEL**
: change the loglevel. Possible values for LOGLEVEL are NOTHING, FATAL, ERROR, WARNING, INFO, STATUS and DEBUG. Note that options in the configuration file take precedence over this option (the argument will be ignored in that case).

**-u *USER*** , **--user=USER**
: run as user USER (and if available as group USER). Note that to use this option, you will probably have to start gnunetd as root. It is typically better to directly start gnunetd as that user instead.

**-v** , **--version**
: print the version number

## Notes

Before you can share, search or download files from GNUnet you must start the GNUnet server, gnunetd. If you start gnunetd as root (which is not required), you can use the -u option such that GNUnet runs as a different user. If a group of the same name exists, GNUnet will also change to that group. If GNUnet cannot change its UID to USER or GID to USER, a warning will be printed and gnunetd will *continue* with the rights of the user that invoked gnunetd.

## Files

/etc/gnunet.conf
: gnunetd configuration file (default location).

/var/lib/GNUnet/.hostkey
: Nodes GNUnet RSA private key. Keep secret.

/var/lib/GNUnet/data/hosts/
: Hostkeys. GNUnet stores contact information and public keys of other nodes here. You may want to make this directory publically available.

/var/lib/GNUnet/data/fs/
: Shared content (and indexing information) is stored in this directory.

/var/lib/GNUnet/data/credit/
: Trust directory. GNUnet stores economic information about other nodes here, in particular how much useful data we have received from which remote node.

## Reporting Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***gnunet-gtk** (1)* , ***[gnunet-insert](https://linux.die.net/man/1/gnunet-insert)** (1)* , ***[gnunet-search](https://linux.die.net/man/1/gnunet-search)** (1)* , ***[gnunet-download](https://linux.die.net/man/1/gnunet-download)** (1)* , ***[gnunetd.conf](https://linux.die.net/man/5/gnunetd.conf)** (5)* , ***gnunetd** (1)*

## Referenced By

**[gnunet-auto-share](https://linux.die.net/man/1/gnunet-auto-share)** (1), **[gnunet-chat](https://linux.die.net/man/1/gnunet-chat)** (1), **[gnunet-directory](https://linux.die.net/man/1/gnunet-directory)** (1), **[gnunet-peer-info](https://linux.die.net/man/1/gnunet-peer-info)** (1), **[gnunet-pseudonym](https://linux.die.net/man/1/gnunet-pseudonym)** (1), **[gnunet-setup](https://linux.die.net/man/1/gnunet-setup)** (1), **[gnunet-stats](https://linux.die.net/man/1/gnunet-stats)** (1), **[gnunet-tbench](https://linux.die.net/man/1/gnunet-tbench)** (1), **[gnunet-testbed](https://linux.die.net/man/1/gnunet-testbed)** (1), **[gnunet-tracekit](https://linux.die.net/man/1/gnunet-tracekit)** (1), **[gnunet-transport-check](https://linux.die.net/man/1/gnunet-transport-check)** (1), **[gnunet-unindex](https://linux.die.net/man/1/gnunet-unindex)** (1), **[gnunet-update](https://linux.die.net/man/1/gnunet-update)** (1), **[gnunet-vpn](https://linux.die.net/man/1/gnunet-vpn)** (1)
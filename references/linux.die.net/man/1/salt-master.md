---
title: "salt-master(1): salt-master Documentation - Linux man page"
source: "https://linux.die.net/man/1/salt-master"
---

# salt-master(1) - Linux man page

## Name

salt-master - salt-master Documentation

The Salt master daemon, used to control the Salt minions

## Synopsis

salt-master [ options ]

## Description

The master daemon controls the Salt minions

## Options

**-h, --help**

: Print a usage message briefly summarizing these command-line options.

**--version**
: Show program's version number and exit

**--versions-report**
: Show program's dependencies version number and exit

**-d, --daemon**
: Run the Salt master as a daemon

**-c CONFIG_DIR, --config-dir=CONFIG_dir**
: The location of the Salt configuration directory, this directory contains the configuration files for Salt master and minions. The default location on most systems is /etc/salt.

**-u USER, --user=USER**
: Specify user to run minion

**--pid-file PIDFILE**
: Specify the location of the pidfile.

**-l LOG_LEVEL, --log-level=LOG_LEVEL**
: Console log level. One of **info** , **none** , **garbage** , **trace** , **warning** , **error** , **debug** . For the logfile settings see the config file. Default: **warning** .

## See Also

***[salt](https://linux.die.net/man/1/salt)** (1) **[salt](https://linux.die.net/man/7/salt)** (7) **[salt-minion](https://linux.die.net/man/1/salt-minion)** (1)*

## Author

Thomas S. Hatch <[thatch45@gmail.com](mailto:thatch45@gmail.com)> and many others, please see the Authors file

## Copyright

2013, Thomas S. Hatch

## Referenced By

**[salt-api](https://linux.die.net/man/1/salt-api)** (1), **[salt-call](https://linux.die.net/man/1/salt-call)** (1), **[salt-cloud](https://linux.die.net/man/1/salt-cloud)** (1), **[salt-cp](https://linux.die.net/man/1/salt-cp)** (1), **[salt-key](https://linux.die.net/man/1/salt-key)** (1), **[salt-run](https://linux.die.net/man/1/salt-run)** (1), **[salt-syndic](https://linux.die.net/man/1/salt-syndic)** (1)
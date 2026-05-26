---
title: "salt-run(1): salt-run Documentation - Linux man page"
source: "https://linux.die.net/man/1/salt-run"
---

# salt-run(1) - Linux man page

## Name

salt-run - salt-run Documentation

Execute a Salt runner

## Synopsis

```
salt-run RUNNER
```

## Description

salt-run is the frontend command for executing **Salt Runners** . Salt runners are simple modules used to execute convenience functions on the master

## Options

**-h, --help**

: Print a usage message briefly summarizing these command-line options

**--version**
: Show program's version number and exit

**--versions-report**
: Show program's dependencies version number and exit

**-c CONFIG_DIR, --config-dir=CONFIG_dir**
: The location of the Salt configuration directory, this directory contains the configuration files for Salt master and minions. The default location on most systems is /etc/salt.

## See Also

***[salt](https://linux.die.net/man/1/salt)** (1) **[salt-master](https://linux.die.net/man/1/salt-master)** (1) **[salt-minion](https://linux.die.net/man/1/salt-minion)** (1)*

## Author

Thomas S. Hatch <[thatch45@gmail.com](mailto:thatch45@gmail.com)> and many others, please see the Authors file

## Copyright

2013, Thomas S. Hatch
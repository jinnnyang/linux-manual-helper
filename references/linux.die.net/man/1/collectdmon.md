---
title: "collectdmon(1): Monitoring daemon for collectd - Linux man page"
source: "https://linux.die.net/man/1/collectdmon"
---

# collectdmon(1) - Linux man page

## Name

collectdmon - Monitoring daemon for collectd

## Synopsis

collectdmon *[options]* [-- *collectd options* ]

## Description

collectdmon is a small "wrapper" daemon which starts and monitors the collectd daemon. If collectd terminates it will automatically be restarted, unless collectdmon was told to shut it down.

## Options

collectdmon supports the following options:

**-c** *<path>*
: Specify the pathname of the collectd binary. You may either specify an absolute path or simply the name of the binary in which case the **PATH** variable will be searched for it. The default is " **collectd** ".

**-P** *<pid-file>*
: Specify the pid file. The default is " */var/run/collectdmon.pid* ".

**-h**

Output usage information and exit.
*collectd options*
: Specify options that are passed on to collectd. If it is not already included, **-f** will be added to these options. See **[collectd](https://linux.die.net/man/1/collectd)** (1).

## Signals

**collectdmon** accepts the following signals:

**SIGINT** , **SIGTERM**
: These signals cause **collectdmon** to terminate **collectd** , wait for its termination and then shut down.

**SIGHUP**
: This signal causes **collectdmon** to terminate **collectd** , wait for its termination and then restart it.

## See Also

**[collectd](https://linux.die.net/man/1/collectd)** (1), **[collectd.conf](https://linux.die.net/man/5/collectd.conf)** (5), <[http://collectd.org/](http://collectd.org/)>

## Author

collectd has been written by Florian Forster <octo at verplant.org> and many contributors (see ' AUTHORS ').

collectdmon has been written by Sebastian Harl <[sh@tokkee.org](mailto:sh@tokkee.org)>.
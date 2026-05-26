---
title: "glance-cache-pruner(1): Glance Cache Pruner - Linux man page"
source: "https://linux.die.net/man/1/glance-cache-pruner"
---

# glance-cache-pruner(1) - Linux man page

## Name

glance-cache-pruner - Glance Cache Pruner

## Glance Cache Pruner

**Author**

*[glance@lists.launchpad.net](mailto:glance@lists.launchpad.net)*

**Date**

2012-01-03
**Copyright**
: OpenStack LLC

**Version**
: 2012.1-dev

**Manual section**
: 1

**Manual group**
: cloud computing

**SYNOPSIS**

: glance-cache-pruner [options]

**DESCRIPTION**

This is meant to be run as a periodic task, perhaps every half-hour.

**OPTIONS**

: **--version**
: show program's version number and exit
: **-h, --help**
: show this help message and exit
: **--config-file=PATH**
: Path to a config file to use. Multiple config files can be specified, with values in later files taking precedence. The default files used are: []
: **-d, --debug**
: Print debugging output
: **--nodebug**
: Do not print debugging output
: **-v, --verbose**
: Print more verbose output
: **--noverbose**
: Do not print more verbose output
: **--log-config=PATH**
: If this option is specified, the logging configuration file specified is used and overrides any other logging options specified. Please see the Python logging module documentation for details on logging configuration files.
: **--log-format=FORMAT**
: A logging.Formatter log message format string which may use any of the available logging.LogRecord attributes. Default: none
: **--log-date-format=DATE_FORMAT**
: Format string for %(asctime)s in log records. Default: none
: **--log-file=PATH**
: (Optional) Name of log file to output to. If not set, logging will go to stdout.
: **--log-dir=LOG_DIR**
: (Optional) The directory to keep log files in (will be prepended to --logfile)
: **--use-syslog**
: Use syslog for logging.
: **--nouse-syslog**
: Do not use syslog for logging.
: **--syslog-log-facility=SYSLOG_LOG_FACILITY**
: syslog facility to receive log lines

**SEE ALSO**

• *OpenStack Glance*

**BUGS**

• Glance is sourced in Launchpad so you can view current bugs at *OpenStack Glance*

## Author

OpenStack

## Copyright

2010-present, OpenStack, LLC.
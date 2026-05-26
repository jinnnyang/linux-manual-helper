---
title: "clulog(8): Log message to cluster/system logs - Linux man page"
source: "https://linux.die.net/man/8/clulog"
---

# clulog(8) - Linux man page

## Name

clulog - Log a message to the cluster and/or system logs

## Synopsis

**clulog -s** *severity* **[-m** *program_name* **] message**

## Description

The **clulog** command sends a message to ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)* .

## Options

-s <severity>
: Log at the specified severity (0-7; 0=ALERT, 7=DEBUG).

-l <priority_filter>
: Apply the specified filter (0-7) for the message. By default, **clulog** uses the rgmanager's assigned log level.

-m <program_name>
: Add the specified program name to the log message

## See Also

***[syslog](https://linux.die.net/man/2/syslog)** (2)* , ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)*
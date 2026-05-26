---
title: "openwsmand(8): WS-Management Server - Linux man page"
source: "https://linux.die.net/man/8/openwsmand"
---

# openwsmand(8) - Linux man page

## Name

openwsmand - WS-Management Server

## Description

### Usage:

openwsmand [Option...]

Help Options

-?, **--help**

Application Options

**-S** , **--ssl**
: Use SSL port

**-d** , **--debug**
: Start daemon in foreground and turn on debugging

**-s** , **--syslog** = *0-6*
: Set the verbosity of syslog output.

**-e** , **--enum-idle-timeout** = *default* 100000
: Enumeration Idle timeout in msecs

**-c** , **--config-file=** <file>
: Alternate configuration file

**-p** , **--pid-file=** <file>
: PID file

**-r** , **--subscription-repository-location=** <uri>
: Subscription Repository Location
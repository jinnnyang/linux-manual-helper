---
title: fence_bullpap(8) - Linux man page
source: "https://linux.die.net/man/8/fence_bullpap"
---

# fence_bullpap(8) - Linux man page

## Name

fence_bullpap - I/O Fencing agent for Bull FAME architecture controlled by a PAP management console.

## Synopsis

fence_bullpap [ *OPTION* ]...

## Description

fence_bullpap is an I/O Fencing agent which can be used with Bull's NovaScale machines controlled by PAP management consoles. This agent calls Bull's support software provided by the NSMasterHW RPM available from Bull.

fence_bullpap accepts options on the command line as well as from stdin. fenced sends the options through stdin when it execs the agent. fence_bullpap can be run by itself with command line options which is useful for testing.

## Options

**-a** *IPaddress*
: IP address or hostname of the PAP management console.

**-h**
: Print out a help message describing available options, then exit.

**-l** *login*
: Login with administrative privileges.

**-d** *domain*
: This is the domain name of the Bull machine to power-cycle.

**-o** *option*
: Action to perform (on, off, reboot, status).

**-p** *password*
: Password for login.

**-q**
: Quiet operation. Only print out error messages.

**-V**
: Print out a version message, then exit.

## Stdin Parameters

*ipaddr = < hostname | ip >*
: IP address or hostname of the PAP management console.

*login= < param >*
: Login with administrative privileges.

*domain = < param >*
: This is the domain name of the Bull machine to power-cycle.

*option = < param >*
: Action to perform (on, off, reboot, status).

*passwd = < param >*
: Password for login.

## See Also

***[fence](https://linux.die.net/man/8/fence)** (8)* , ***[fence_node](https://linux.die.net/man/8/fence_node)** (8)*
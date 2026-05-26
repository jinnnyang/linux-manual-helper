---
title: "userisdnctl(8): Control/setup ISDN parameters - Linux man page"
source: "https://linux.die.net/man/8/userisdnctl"
---

# userisdnctl(8) - Linux man page

## Name

userisdnctl - Control and setup ISDN parameters

## Synopsis

```
userisdnctl interface options
```

## Description

This tool fetches the interface configuration parameters for the ISDN and then calls the apropriate scripts to take the requested action, or report the interface status.

## Options

**interface**

: The interface to be used (will search interface parameters at /etc/sysconfig/ifcfg-INTERFACE)

**dial**

Dial a connection calling the isdndial

**hangup**

Finish an existing connection using the isdnhangup

**status**

Show the status of an existing connection calling the isdnstatus

**report**

Report the interface status by returning 0 if the interface status looks good and 1 otherwise

## See Also

**[isdnctrl](https://linux.die.net/man/4/isdnctrl)** (4), **[isdninfo](https://linux.die.net/man/4/isdninfo)** (4)

## Security

**userisdnctl** needs to be setuid root

## Author

Manpage written by Rodrigo Rubira Branco <[rrbranco@br.ibm.com](mailto:rrbranco@br.ibm.com)>
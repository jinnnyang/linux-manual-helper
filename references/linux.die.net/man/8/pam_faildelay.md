---
title: pam_faildelay(8) - Linux man page
source: "https://linux.die.net/man/8/pam_faildelay"
---

# pam_faildelay(8) - Linux man page

## Name

pam_faildelay - Change the delay on failure per-application

## Synopsis

**pam_faildelay.so** [debug] [delay= *microseconds* ]

## Description

pam_faildelay is a PAM module that can be used to set the delay on failure per-application.

If no **delay** is given, pam_faildelay will use the value of FAIL_DELAY from /etc/login.defs.

## Options

**debug**

: Turns on debugging messages sent to syslog.

**delay=** *N*
: Set the delay on failure to N microseconds.

## Module Types Provided

Only the **auth** module type is provided.

## Return Values

PAM_IGNORE

: Delay was successful adjusted.

PAM_SYSTEM_ERR
: The specified delay was not valid.

## Examples

The following example will set the delay on failure to 10 seconds:

: 
  ```
  auth  optional  pam_faildelay.so  delay=10000000
  ```

## See Also

**[pam_fail_delay](https://linux.die.net/man/3/pam_fail_delay)** (3), **[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_faildelay was written by Darren Tucker <[dtucker@zip.com.au](mailto:dtucker@zip.com.au)>.
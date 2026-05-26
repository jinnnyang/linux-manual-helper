---
title: get_auditfail_action(3) - Linux man page
source: "https://linux.die.net/man/3/get_auditfail_action"
---

# get_auditfail_action(3) - Linux man page

## Name

get_auditfail_action - Get failure_action tunable value

## Synopsis

#include <libaudit.h>

int **get_auditfail_action** (int * *failmode* );

## Description

This function gets the failure_action tunable value stored in **/etc/libaudit.conf** . **get_auditfail_action** should be called after an **audit_open** call returns an error to see what action the admin prefers.

The failure_action value found in **/etc/libaudit.conf** is copied into the *failmode* argument upon function return. This value should then be used by the calling application to determine what action should be taken when the audit subsystem is unavailable.

## Return Value

Upon success, **get_auditfail_action** returns a zero, and the *failmode* argument will hold the failure_action value. The possible values for failure_action are: FAIL_IGNORE (0), FAIL_LOG (1), and FAIL_TERMINATE (2). Upon failure, **get_auditfail_action** returns a return code of one.

## Errors

An error is returned if there is an error reading **/etc/libaudit.conf** or if the failure_action tunable is not found in the file.

## Examples

/* Sample code */ auditfail_t failmode;

if ((fd = audit_open() ) < 0 ) { fprintf (stderr, "Cannot open netlink audit socket");

/* Get the failure_action */ if ((rc = get_auditfail_action(&failmode)) == 0) { if (failmode == FAIL_LOG) fprintf (stderr, "Audit subsystem unavailable"); else if (failmode == FAIL_TERMINATE) exit (1); /* If failmode == FAIL_IGNORE, do nothing */ } }

## See Also

**[audit_open](https://linux.die.net/man/3/audit_open)** (3), **[auditd](https://linux.die.net/man/8/auditd)** (8).

## Author

Lisa M. Smith.

## Referenced By

**[libaudit.conf](https://linux.die.net/man/5/libaudit.conf)** (5)
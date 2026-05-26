---
title: "audit_set_rate_limit(3): Set audit rate limit - Linux man page"
source: "https://linux.die.net/man/3/audit_set_rate_limit"
---

# audit_set_rate_limit(3) - Linux man page

## Name

audit_set_rate_limit - Set audit rate limit

## Synopsis

**#include <libaudit.h>**

int audit_set_rate_limit (int fd, int limit);

## Description

audit_set_rate_limit will set the maximum number of messages that the kernel will send per second. This can be used to throttle the rate if systems become unresponsive. Of course the trade off is that events will be dropped. The default value is 0, meaning no limit.

## Return Value

The return value is <= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.

## See Also

***[audit_open](https://linux.die.net/man/3/audit_open)** (3)* , ***[auditd](https://linux.die.net/man/8/auditd)** (8)* .

## Author

Steve Grubb
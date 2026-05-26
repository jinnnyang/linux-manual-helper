---
title: audit_open(3) - Linux man page
source: "https://linux.die.net/man/3/audit_open"
---

# audit_open(3) - Linux man page

## Name

audit_open - Open a audit netlink socket connection

## Synopsis

**#include <libaudit.h>**

int audit_open (void);

## Description

audit_open creates a NETLINK_AUDIT socket for communication with the kernel part of the Linux Audit Subsystem. The audit system uses the ACK feature of netlink. This means that every message to the kernel will return a netlink status packet even if the operation succeeds.

## Return Value

Returns -1 if an error occurs; otherwise, the return value is a descriptor referencing the socket.

## See Also

***[netlink](https://linux.die.net/man/7/netlink)** (7)* .

## Author

Steve Grubb

## Referenced By

**[audit_get_reply](https://linux.die.net/man/3/audit_get_reply)** (3), **[audit_request_list](https://linux.die.net/man/3/audit_request_list)** (3), **[audit_request_rules_list_data](https://linux.die.net/man/3/audit_request_rules_list_data)** (3), **[audit_request_signal_info](https://linux.die.net/man/3/audit_request_signal_info)** (3), **[audit_request_status](https://linux.die.net/man/3/audit_request_status)** (3), **[audit_set_backlog_limit](https://linux.die.net/man/3/audit_set_backlog_limit)** (3), **[audit_set_failure](https://linux.die.net/man/3/audit_set_failure)** (3), **[audit_set_pid](https://linux.die.net/man/3/audit_set_pid)** (3), **[audit_set_rate_limit](https://linux.die.net/man/3/audit_set_rate_limit)** (3), **[get_auditfail_action](https://linux.die.net/man/3/get_auditfail_action)** (3), **[set_aumessage_mode](https://linux.die.net/man/3/set_aumessage_mode)** (3), **[set_message_mode](https://linux.die.net/man/3/set_message_mode)** (3)
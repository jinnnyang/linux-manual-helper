---
title: "audit_get_reply(3): audit system's reply - Linux man page"
source: "https://linux.die.net/man/3/audit_get_reply"
---

# audit_get_reply(3) - Linux man page

## Name

audit_get_reply - Get the audit system's reply

## Synopsis

**#include <libaudit.h>**

int audit_get_reply(int fd, struct audit_reply *rep, reply_t block, int peek);

## Description

This function gets the next data packet sent on the audit netlink socket. This function is usually called after sending a command to the audit system. fd should be an open file descriptor returned by audit_open. rep should be a data structure to put the reply in. block is of type reply_t which is either: GET_REPLY_BLOCKING and GET_REPLY_NONBLOCKING. peek, if non-zero, gets the data without dequeueing it from the netlink socket.

## Return Value

This function returns -1 on error, 0 if error response received, and positive value on success.

## See Also

***[audit_open](https://linux.die.net/man/3/audit_open)** (3)* .

## Author

Steve Grubb

## Referenced By

**[audit_request_signal_info](https://linux.die.net/man/3/audit_request_signal_info)** (3), **[audit_request_status](https://linux.die.net/man/3/audit_request_status)** (3)
---
title: audit_request_rules_list_data(3) - Linux man page
source: "https://linux.die.net/man/3/audit_request_rules_list_data"
---

# audit_request_rules_list_data(3) - Linux man page

## Name

audit_request_rules_list_data - Request list of current audit rules

## Synopsis

**#include <libaudit.h>**

int audit_request_rules_list_data (int fd);

## Description

audit_request_rules_list_data sends a request to the kernel to list the current audit rules. The rules are sent back one after another after this request is issued.

## Return Value

The return value is <= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.

## See Also

***[audit_add_rule_data](https://linux.die.net/man/3/audit_add_rule_data)** (3)* , ***[audit_delete_rule_data](https://linux.die.net/man/3/audit_delete_rule_data)** (3)* , ***[audit_open](https://linux.die.net/man/3/audit_open)** (3)* , ***[auditctl](https://linux.die.net/man/8/auditctl)** (8)* .

## Author

Steve Grubb
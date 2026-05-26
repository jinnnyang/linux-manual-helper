---
title: "audit_delete_rule_data(3): Delete audit rule - Linux man page"
source: "https://linux.die.net/man/3/audit_delete_rule_data"
---

# audit_delete_rule_data(3) - Linux man page

## Name

audit_delete_rule_data - Delete audit rule

## Synopsis

**#include <libaudit.h>**

int audit_delete_rule_data (int fd, struct audit_rule_data *rule, int flags, int action);

## Description

audit_delete_rule_data is used to delete rules that are currently loaded in the kernel. To delete a rule, you must set up the rules identical to the one being deleted. See audit_add_rule_data for flag and action definitions.

## Return Value

The return value is <= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.

## See Also

***[audit_add_rule_data](https://linux.die.net/man/3/audit_add_rule_data)** (3)* , ***[auditctl](https://linux.die.net/man/8/auditctl)** (8)* .

## Author

Steve Grubb

## Referenced By

**[audit_add_watch](https://linux.die.net/man/3/audit_add_watch)** (3), **[audit_request_rules_list_data](https://linux.die.net/man/3/audit_request_rules_list_data)** (3)
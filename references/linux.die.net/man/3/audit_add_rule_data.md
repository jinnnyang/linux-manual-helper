---
title: "audit_add_rule_data(3): Add new audit rule - Linux man page"
source: "https://linux.die.net/man/3/audit_add_rule_data"
---

# audit_add_rule_data(3) - Linux man page

## Name

audit_add_rule_data - Add new audit rule

## Synopsis

**#include <libaudit.h>**

int audit_add_rule_data (int fd, struct audit_rule_data *rule, int flags, int action);

## Description

audit_add_rule adds an audit rule previously constructed with ***audit_rule_fieldpair_data** (3)* to one of several kernel event filters. The filter is specified by the flags argument. Possible values for flags are:

- AUDIT_FILTER_USER - Apply rule to userspace generated messages.
- AUDIT_FILTER_TASK - Apply rule at task creation (not syscall).
- AUDIT_FILTER_EXIT - Apply rule at syscall exit.
- AUDIT_FILTER_TYPE - Apply rule at audit_log_start.

The rule's action has two possible values:

- AUDIT_NEVER - Do not build context if rule matches.
- AUDIT_ALWAYS - Generate audit record if rule matches.

## Return Value

The return value is <= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.

## See Also

*****audit_rule_fieldpair_data** (3)*** **,** ***[audit_delete_rule_data](https://linux.die.net/man/3/audit_delete_rule_data)** (3)* , ***[auditctl](https://linux.die.net/man/8/auditctl)** (8)* .

## Author

Steve Grubb.

## Referenced By

**[audit_add_watch](https://linux.die.net/man/3/audit_add_watch)** (3), **[audit_request_rules_list_data](https://linux.die.net/man/3/audit_request_rules_list_data)** (3), **[audit_set_enabled](https://linux.die.net/man/3/audit_set_enabled)** (3), **[audit_update_watch_perms](https://linux.die.net/man/3/audit_update_watch_perms)** (3)
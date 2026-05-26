---
title: audit_update_watch_perms(3) - Linux man page
source: "https://linux.die.net/man/3/audit_update_watch_perms"
---

# audit_update_watch_perms(3) - Linux man page

## Name

audit_update_watch_perms - update permissions field of watch command

## Synopsis

**#include <libaudit.h>**

int audit_update_watch_perms(struct audit_rule_data *rule, int perms);

## Description

audit_update_watch_perms adds the permission checks to a watch command that is being built. The perms are a bitwise or'ing of: AUDIT_PERM_EXEC, AUDIT_PERM_WRITE, AUDIT_PERM_READ, AUDIT_PERM_ATTR.

## Return Value

Returns a number < 0 if an error occurs; otherwise, 0 for success.

## See Also

***[audit_add_rule_data](https://linux.die.net/man/3/audit_add_rule_data)** (3)* , ***[audit_add_watch](https://linux.die.net/man/3/audit_add_watch)** (3)* .

## Author

Steve Grubb
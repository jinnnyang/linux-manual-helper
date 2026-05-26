---
title: audit_add_watch(3) - Linux man page
source: "https://linux.die.net/man/3/audit_add_watch"
---

# audit_add_watch(3) - Linux man page

## Name

audit_add_watch - create a rule layout for a watch

## Synopsis

**#include <libaudit.h>**

int audit_add_watch(struct audit_rule_data **rulep, const char *path);

## Description

audit_add_watch will create a watch rule in the pointer to a pointer rulep. All that you need to pass it is the full path to a file and it will initialize the audit_rule_data structure for a watch.

## Return Value

Returns -1 if an error occurs; otherwise, 0 for success.

## See Also

***[audit_add_rule_data](https://linux.die.net/man/3/audit_add_rule_data)** (3)* , ***[audit_delete_rule_data](https://linux.die.net/man/3/audit_delete_rule_data)** (3)* .

## Author

Steve Grubb

## Referenced By

**[audit_update_watch_perms](https://linux.die.net/man/3/audit_update_watch_perms)** (3)
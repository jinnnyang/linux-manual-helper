---
title: audit_log_semanage_message(3) - Linux man page
source: "https://linux.die.net/man/3/audit_log_semanage_message"
---

# audit_log_semanage_message(3) - Linux man page

## Name

audit_log_semanage_message - log a semanage message

## Synopsis

**#include <libaudit.h>**

**int audit_log_semanage_message(int audit_fd, int type, const char *pgname, const char *op, const char *name, unsigned int id, const char *new_seuser, const char *new_role, const char *new_range, const char *old_seuser, const char *old_role, const char *old_range, const char *host, const char *addr, const char *tty, int result)**

## Description

This function will log a message to the audit system using a predefined message format. It should be used for all SE linux user and role manipulation operations. The function parameters are as follows:

```
audit_fd - The fd returned by audit_open
type - type of message: AUDIT_ROLE_ASSIGN/REMOVE for changing any SE Linux user or role attributes.
pgname - program's name
op  -  operation. "adding-user", "adding-role", "deleting-user", "deleting-role"
name - user's account. If not available use NULL.
id  -  uid that the operation is being performed on. This is used only when name is NULL.
new_seuser - the new seuser that the login user is getting
new_role - the new_role that the login user is getting
new_range - the new mls range that the login user is getting
old_seuser - the old seuser that the login usr had
old_role - the old role that the login user had
old_range - the old mls range that the login usr had
host - The hostname if known
addr - The network address of the user
tty  - The tty of the user
result - 1 is "success" and 0 is "failed"
```

## Return Value

It returns the sequence number which is > 0 on success or <= 0 on error.

## Errors

This function returns -1 on failure. Examine errno for more info.

## See Also

**[audit_log_user_message](https://linux.die.net/man/3/audit_log_user_message)** (3), **[audit_log_acct_message](https://linux.die.net/man/3/audit_log_acct_message)** (3), **[audit_log_user_avc_message](https://linux.die.net/man/3/audit_log_user_avc_message)** (3), **[audit_log_user_comm_message](https://linux.die.net/man/3/audit_log_user_comm_message)** (3).

## Author

Steve Grubb

## Referenced By

**[audit_encode_nv_string](https://linux.die.net/man/3/audit_encode_nv_string)** (3), **[audit_log_user_command](https://linux.die.net/man/3/audit_log_user_command)** (3)
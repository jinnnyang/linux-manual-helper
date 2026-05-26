---
title: "set_aumessage_mode(3): Sets message mode - Linux man page"
source: "https://linux.die.net/man/3/set_aumessage_mode"
---

# set_aumessage_mode(3) - Linux man page

## Name

set_message_mode - Sets the message mode

## Synopsis

#include <libaudit.h>

void **set_message_mode** (message_t *mode* );

## Description

**set_message_mode** sets the location where informational messages are sent. If *mode* =0 (default), then informational messages are sent to stderr. If *mode* =1, then informational messages are sent to syslog.

## Example

```
/* Sample code */
set_message_mode(MSG_SYSLOG)
```

## See Also

**[auditd](https://linux.die.net/man/8/auditd)** (8), **[audit_open](https://linux.die.net/man/3/audit_open)** (3).

## Author

Debora Velarde.
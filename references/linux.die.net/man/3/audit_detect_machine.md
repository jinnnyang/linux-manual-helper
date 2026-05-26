---
title: audit_detect_machine(3) - Linux man page
source: "https://linux.die.net/man/3/audit_detect_machine"
---

# audit_detect_machine(3) - Linux man page

## Name

audit_detect_machine - Detects the current machine type

## Synopsis

**#include <libaudit.h>**

int audit_detect_machine (void);

## Description

audit_detect_machine queries uname and converts the kernel machine string to an enum value defined in machine_t. The machine type is needed for any use of the audit_name_to_syscall function.

## Return Value

Returns -1 if an error occurs; otherwise, the return value is the machine's type.

## See Also

***[uname](https://linux.die.net/man/3/uname)** (3)* , ***audit_name_to_syscall** (3)* .

## Author

Steve Grubb
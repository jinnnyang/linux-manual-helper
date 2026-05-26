---
title: selinux_getenforcemode(3) - Linux man page
source: "https://linux.die.net/man/3/selinux_getenforcemode"
---

# selinux_getenforcemode(3) - Linux man page

## Name

selinux_getenforcemode - get the enforcing state of SELinux

## Synopsis

**#include <selinux/selinux.h>**

**int selinux_getenforcemode(int *enforce);**

## Description

**selinux_getenforcemode** Reads the contents of the /etc/selinux/config file to determine how the system was setup to run SELinux.

Sets the value of enforce to 1 if SELinux should be run in enforcing mode. Sets the value of enforce to 0 if SELinux should be run in permissive mode. Sets the value of enforce to -1 if SELinux should be disabled.

## Return Value

On success, zero is returned. On failure, -1 is returned.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*
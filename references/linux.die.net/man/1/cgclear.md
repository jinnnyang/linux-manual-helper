---
title: "cgclear(1): unload cgroup filesystem - Linux man page"
source: "https://linux.die.net/man/1/cgclear"
---

# cgclear(1) - Linux man page

## Name

cgclear - unload the cgroup filesystem

## Synopsis

**cgclear**

## Description

This command moves all the tasks inside various cgroups to the root cgroup, deletes all the cgroups and finally unmounts the cgroup filesystem from the system.

## Environment Variables

**CGROUP_LOGLEVEL**
: controls verbosity of the tool. Allowed values are **DEBUG** , **INFO** , **WARNING** or **ERROR** .

## See Also

***cgconfigparser** (1)*
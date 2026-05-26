---
title: "autrace(8): program similar to strace - Linux man page"
source: "https://linux.die.net/man/8/autrace"
---

# autrace(8) - Linux man page

## Name

autrace - a program similar to strace

## Synopsis

**autrace** *program* [ **-r** ] [ *program-args* ]...

## Description

**autrace** is a program that will add the audit rules to trace a process similar to strace. It will then execute the *program* passing *arguments* to it. The resulting audit information will be in the audit logs if the audit daemon is running or syslog. This command deletes all audit rules prior to executing the target program and after executing it. As a safety precaution, it will not run unless all rules are deleted with **auditctl** prior to use.

## Options

**-r**
: Limit syscalls collected to ones needed for analyzing resource usage. This could help people doing threat modeling. This saves space in logs.

## Examples

The following illustrates a typical session:

```
autrace /bin/ls /tmpausearch --start recent -p 2442 -i
```

and for resource usage mode:

```
autrace -r /bin/lsausearch --start recent -p 2450 --raw | aureport --file --summaryausearch
--start recent -p 2450 --raw | aureport --host --summary
```

## See Also

***[ausearch](https://linux.die.net/man/8/ausearch)** (8)* , ***[auditctl](https://linux.die.net/man/8/auditctl)** (8)* .

## Author

Steve Grubb
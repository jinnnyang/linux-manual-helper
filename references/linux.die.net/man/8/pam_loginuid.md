---
title: pam_loginuid(8) - Linux man page
source: "https://linux.die.net/man/8/pam_loginuid"
---

# pam_loginuid(8) - Linux man page

## Name

pam_loginuid - Record user's login uid to the process attribute

## Synopsis

**pam_loginuid.so** [require_auditd]

## Description

The pam_loginuid module sets the loginuid process attribute for the process that was authenticated. This is necessary for applications to be correctly audited. This PAM module should only be used for entry point applications like: login, sshd, gdm, vsftpd, crond and atd. There are probably other entry point applications besides these. You should not use it for applications like sudo or su as that defeats the purpose by changing the loginuid to the account they just switched to.

## Options

**require_auditd**

: This option, when given, will cause this module to query the audit daemon status and deny logins if it is not running.

## Module Types Provided

Only the **session** module type is provided.

## Return Values

PAM_SESSION_ERR

: An error occurred during session management.

## Examples

```
#%PAM-1.0
auth       required     pam_unix.so
auth       required     pam_nologin.so
account    required     pam_unix.so
password   required     pam_unix.so
session    required     pam_unix.so
session    required     pam_loginuid.so
```

## See Also

**[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8), **[auditctl](https://linux.die.net/man/8/auditctl)** (8), **[auditd](https://linux.die.net/man/8/auditd)** (8)

## Author

pam_loginuid was written by Steve Grubb <[sgrubb@redhat.com](mailto:sgrubb@redhat.com)>

## Referenced By

**[audit_setloginuid](https://linux.die.net/man/3/audit_setloginuid)** (3), **[ausearch](https://linux.die.net/man/8/ausearch)** (8)
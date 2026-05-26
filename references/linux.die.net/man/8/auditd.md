---
title: "auditd(8): Audit daemon - Linux man page"
source: "https://linux.die.net/man/8/auditd"
---

# auditd(8) - Linux man page

## Name

auditd - The Linux Audit daemon

## Synopsis

**auditd** [ **-f** ] [ **-l** ] [ **-n** ] [ **-s disable|enable|nochange** ]

## Description

**auditd** is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk. Viewing the logs is done with the **ausearch** or **aureport** utilities. Configuring the audit rules is done with the **auditctl** utility. During startup, the rules in */etc/audit/audit.rules* are read by **auditctl** . The audit daemon itself has some configuration options that the admin may wish to customize. They are found in the **auditd.conf** file.

## Options

**-f**
: leave the audit daemon in the foreground for debugging. Messages also go to stderr rather than the audit log.

**-l**
: allow the audit daemon to follow symlinks for config files.

**-n**
: no fork. This is useful for running off of inittab

**-s= *ENABLE_STATE***
: specify when starting if auditd should change the current value for the kernel enabled flag. Valid values for ENABLE_STATE are "disable", "enable" or "nochange". The default is to enable (and disable when auditd terminates). The value of the enabled flag may be changed during the lifetime of auditd using 'auditctl -e'.

## Signals

SIGHUP
: causes auditd to reconfigure. This means that auditd re-reads the configuration file. If there are no syntax errors, it will proceed to implement the requested changes. If the reconfigure is successful, a DAEMON_CONFIG event is recorded in the logs. If not successful, error handling is controlled by space_left_action, admin_space_left_action, disk_full_action, and disk_error_action parameters in auditd.conf.

SIGTERM
: caused auditd to discontinue processing audit events, write a shutdown audit event, and exit.

SIGUSR1
: causes auditd to immediately rotate the logs. It will consult the max_log_size_action to see if it should keep the logs or not.

SIGUSR2
: causes auditd to attemp to resume logging. This is usually used after logging has been suspended.

## Files

**/etc/audit/auditd.conf** - configuration file for audit daemon

**/etc/audit/audit.rules** - audit rules

to be loaded at startup

## Notes

A boot param of audit=1 should be added to ensure that all processes that run before the audit daemon starts is marked as auditable by the kernel. Not doing that will make a few processes impossible to properly audit.

The audit daemon can receive audit events from other audit daemons via the audisp-remote audispd plugin. The audit daemon may be linked with tcp_wrappers to control which machines can connect. If this is the case, you can add an entry to hosts.allow and deny.

## See Also

***[auditd.conf](https://linux.die.net/man/5/auditd.conf)** (5)* , ***[audispd](https://linux.die.net/man/8/audispd)** (8)* , ***[ausearch](https://linux.die.net/man/8/ausearch)** (8)* , ***[aureport](https://linux.die.net/man/8/aureport)** (8)* , ***[auditctl](https://linux.die.net/man/8/auditctl)** (8)* , ***[audit.rules](https://linux.die.net/man/7/audit.rules)** (7)* .

## Author

Steve Grubb

## Referenced By

**[audispd-zos-remote](https://linux.die.net/man/8/audispd-zos-remote)** (8), **[audit_request_list](https://linux.die.net/man/3/audit_request_list)** (3), **[audit_request_status](https://linux.die.net/man/3/audit_request_status)** (3), **[audit_set_backlog_limit](https://linux.die.net/man/3/audit_set_backlog_limit)** (3), **[audit_set_enabled](https://linux.die.net/man/3/audit_set_enabled)** (3), **[audit_set_failure](https://linux.die.net/man/3/audit_set_failure)** (3), **[audit_set_pid](https://linux.die.net/man/3/audit_set_pid)** (3), **[audit_set_rate_limit](https://linux.die.net/man/3/audit_set_rate_limit)** (3), **[auditd.conf](https://linux.die.net/man/8/auditd.conf)** (8), **[auditd_selinux](https://linux.die.net/man/8/auditd_selinux)** (8), **[get_auditfail_action](https://linux.die.net/man/3/get_auditfail_action)** (3), **[ip6tables-1.4.7](https://linux.die.net/man/8/ip6tables-1.4.7)** (8), **[iptables-1.4.7](https://linux.die.net/man/8/iptables-1.4.7)** (8), **[pam_loginuid](https://linux.die.net/man/8/pam_loginuid)** (8), **[sedispatch](https://linux.die.net/man/8/sedispatch)** (8), **[set_aumessage_mode](https://linux.die.net/man/3/set_aumessage_mode)** (3), **[set_message_mode](https://linux.die.net/man/3/set_message_mode)** (3), **[zos-remote.conf](https://linux.die.net/man/5/zos-remote.conf)** (5)
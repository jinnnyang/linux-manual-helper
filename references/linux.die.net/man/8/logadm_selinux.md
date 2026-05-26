---
title: logadm_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/logadm_selinux"
---

# logadm_selinux(8) - Linux man page

## Name

logadm_r - **Log administrator role** - Security Enhanced Linux Policy

## Description

SELinux supports Roles Based Access Control (RBAC), some Linux roles are login roles, while other roles need to be transition into.

*Note:* Examples in this man page will use the **staff_u** SELinux user.

Non login roles are usually used for administrative tasks. For example, tasks that require root privileges. Roles control which types a user can run processes with. Roles often have default types assigned to them.

The default type for the logadm_r role is logadm_t.

The **newrole** program to transition directly to this role.

**newrole -r logadm_r -t logadm_t**

**sudo** is the preferred method to do transition from one role to another. You setup sudo to transition to logadm_r by adding a similar line to the /etc/sudoers file.

USERNAME ALL=(ALL) ROLE=logadm_r

TYPE=logadm_t COMMAND

sudo will run COMMAND as staff_u:logadm_r:logadm_t:LEVEL

When using a a non login role, you need to setup SELinux so that your SELinux user can reach logadm_r role.

Execute the following to see all of the assigned SELinux roles:

**semanage user -l**

You need to add logadm_r to the staff_u user. You could setup the staff_u user to be able to use the logadm_r role with a command like:

**$ semanage user -m -R 'staff_r system_r logadm_r' staff_u**

## Managed Files

The SELinux process type logadm_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**auditd_etc_t**

/etc/audit(/.*)?

**auditd_log_t**

/var/log/audit(/.*)?

/var/log/audit.log.*

**auditd_var_run_t**

/var/run/auditd.pid

/var/run/auditd_sock

/var/run/audit_events

**initrc_tmp_t**

**klogd_tmp_t**

**klogd_var_run_t**

/var/run/klogd.pid

**logfile**

all log files

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**syslog_conf_t**

/etc/syslog.conf

/etc/rsyslog.conf

**syslogd_tmp_t**

**syslogd_var_lib_t**

/var/lib/rsyslog(/.*)?

/var/lib/syslog-ng(/.*)?

/var/lib/syslog-ng.persist

**syslogd_var_run_t**

/var/run/syslog-ng.ctl

/var/run/syslog-ng(/.*)?

/var/log/syslog-ng(/.*)?

/var/run/metalog.pid

/var/run/syslogd.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***logadm** (8)* , ***[semanage](https://linux.die.net/man/8/semanage)** (8)* , ***[restorecon](https://linux.die.net/man/8/restorecon)** (8)* , ***[chcon](https://linux.die.net/man/1/chcon)** (1)* , ***sepolicy** (8)*
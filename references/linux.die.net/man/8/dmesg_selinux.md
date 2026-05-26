---
title: dmesg_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dmesg_selinux"
---

# dmesg_selinux(8) - Linux man page

## Name

dmesg_selinux - Security Enhanced Linux Policy for the dmesg processes

## Description

Security-Enhanced Linux secures the dmesg processes via flexible mandatory access control.

The dmesg processes execute with the dmesg_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dmesg_t**

## Entrypoints

The dmesg_t SELinux type can be entered via the "dmesg_exec_t" file type. The default entrypoint paths for the dmesg_t domain are the following:"

/bin/dmesg

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dmesg policy is very flexible allowing users to setup their dmesg processes in as secure a method as possible.

The following process types are defined for dmesg:

**dmesg_t**

Note: **semanage permissive -a dmesg_t**

can be used to make the process type dmesg_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dmesg policy is very flexible allowing users to setup their dmesg processes in as secure a method as possible.

The following file types are defined for dmesg:

**dmesg_exec_t**

- Set files with the dmesg_exec_t type, if you want to transition an executable to the dmesg_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dmesg_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**abrt_var_run_t**

/var/run/abrt(/.*)?

/var/run/abrtd?.lock

/var/run/abrtd?.socket

/var/run/abrt.pid

**initrc_tmp_t**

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

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**var_log_t**

/var/log/.*

/nsr/logs(/.*)?

/var/webmin(/.*)?

/var/log/cron[^/]*

/var/log/secure[^/]*

/opt/zimbra/log(/.*)?

/var/log/maillog[^/]*

/var/log/spooler[^/]*

/var/log/boot.log.*

/var/log/messages[^/]*

/var/spool/rsyslog(/.*)?

/var/spool/bacula/log(/.*)?

/var/tinydns/log/main(/.*)?

/var/axfrdns/log/main(/.*)?

/var/dnscache/log/main(/.*)?

/usr/local/centreon/log(/.*)?

/var/spool/plymouth/boot.log.*

/var/stockmaniac/templates_cache(/.*)?

/var/log

/var/log/dmesg

/var/log/syslog

/var/named/chroot/var/log

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[dmesg](https://linux.die.net/man/8/dmesg)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
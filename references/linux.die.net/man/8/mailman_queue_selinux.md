---
title: mailman_queue_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mailman_queue_selinux"
---

# mailman_queue_selinux(8) - Linux man page

## Name

mailman_queue_selinux - Security Enhanced Linux Policy for the mailman_queue processes

## Description

Security-Enhanced Linux secures the mailman_queue processes via flexible mandatory access control.

The mailman_queue processes execute with the mailman_queue_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mailman_queue_t**

## Entrypoints

The mailman_queue_t SELinux type can be entered via the "mailman_queue_exec_t" file type. The default entrypoint paths for the mailman_queue_t domain are the following:"

/usr/ **lib** (64)?/mailman/bin/qrunner, /usr/lib/mailman/cron/.*

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mailman_queue policy is very flexible allowing users to setup their mailman_queue processes in as secure a method as possible.

The following process types are defined for mailman_queue:

**mailman_queue_t**

Note: **semanage permissive -a mailman_queue_t**

can be used to make the process type mailman_queue_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mailman_queue policy is very flexible allowing users to setup their mailman_queue processes in as secure a method as possible.

The following file types are defined for mailman_queue:

**mailman_queue_exec_t**

- Set files with the mailman_queue_exec_t type, if you want to transition an executable to the mailman_queue_t domain.

**mailman_queue_tmp_t**

- Set files with the mailman_queue_tmp_t type, if you want to store mailman queue temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type mailman_queue_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

**mailman_archive_t**

/var/lib/mailman/archives(/.*)?

**mailman_data_t**

/etc/mailman(/.*)?

/var/lib/mailman(/.*)?

/var/spool/mailman(/.*)?

**mailman_lock_t**

/var/run/mailman(/.*)?

/var/lock/mailman(/.*)?

**mailman_log_t**

/var/log/mailman(/.*)?

**mailman_queue_tmp_t**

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mailman_queue** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[mailman_cgi_selinux](https://linux.die.net/man/8/mailman_cgi_selinux)** (8), **[mailman_mail_selinux](https://linux.die.net/man/8/mailman_mail_selinux)** (8)
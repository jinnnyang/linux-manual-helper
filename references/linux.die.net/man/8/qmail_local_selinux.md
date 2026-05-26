---
title: qmail_local_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/qmail_local_selinux"
---

# qmail_local_selinux(8) - Linux man page

## Name

qmail_local_selinux - Security Enhanced Linux Policy for the qmail_local processes

## Description

Security-Enhanced Linux secures the qmail_local processes via flexible mandatory access control.

The qmail_local processes execute with the qmail_local_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep qmail_local_t**

## Entrypoints

The qmail_local_t SELinux type can be entered via the "qmail_local_exec_t" file type. The default entrypoint paths for the qmail_local_t domain are the following:"

/var/qmail/bin/qmail-local

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux qmail_local policy is very flexible allowing users to setup their qmail_local processes in as secure a method as possible.

The following process types are defined for qmail_local:

**qmail_local_t**

Note: **semanage permissive -a qmail_local_t**

can be used to make the process type qmail_local_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux qmail_local policy is very flexible allowing users to setup their qmail_local processes in as secure a method as possible.

The following file types are defined for qmail_local:

**qmail_local_exec_t**

- Set files with the qmail_local_exec_t type, if you want to transition an executable to the qmail_local_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type qmail_local_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dovecot_spool_t**

/var/spool/dovecot(/.*)?

**initrc_tmp_t**

**mail_home_rw_t**

/root/Maildir(/.*)?

/home/[^/]*/Maildir(/.*)?

**mail_spool_t**

/var/mail(/.*)?

/var/spool/imap(/.*)?

/var/spool/mail(/.*)?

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

**nfs_t**

**qmail_alias_home_t**

/var/qmail/alias(/.*)?

/var/qmail/alias

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_home_t**

/home/[^/]*/.+

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **qmail_local** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[qmail_clean_selinux](https://linux.die.net/man/8/qmail_clean_selinux)** (8), **[qmail_inject_selinux](https://linux.die.net/man/8/qmail_inject_selinux)** (8), **[qmail_lspawn_selinux](https://linux.die.net/man/8/qmail_lspawn_selinux)** (8), **[qmail_queue_selinux](https://linux.die.net/man/8/qmail_queue_selinux)** (8), **[qmail_remote_selinux](https://linux.die.net/man/8/qmail_remote_selinux)** (8), **[qmail_rspawn_selinux](https://linux.die.net/man/8/qmail_rspawn_selinux)** (8), **[qmail_send_selinux](https://linux.die.net/man/8/qmail_send_selinux)** (8), **[qmail_smtpd_selinux](https://linux.die.net/man/8/qmail_smtpd_selinux)** (8), **[qmail_splogger_selinux](https://linux.die.net/man/8/qmail_splogger_selinux)** (8), **[qmail_start_selinux](https://linux.die.net/man/8/qmail_start_selinux)** (8), **[qmail_tcp_env_selinux](https://linux.die.net/man/8/qmail_tcp_env_selinux)** (8)
---
title: postfix_smtp_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/postfix_smtp_selinux"
---

# postfix_smtp_selinux(8) - Linux man page

## Name

postfix_smtp_selinux - Security Enhanced Linux Policy for the postfix_smtp processes

## Description

Security-Enhanced Linux secures the postfix_smtp processes via flexible mandatory access control.

The postfix_smtp processes execute with the postfix_smtp_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep postfix_smtp_t**

## Entrypoints

The postfix_smtp_t SELinux type can be entered via the "postfix_smtp_exec_t" file type. The default entrypoint paths for the postfix_smtp_t domain are the following:"

/usr/libexec/postfix/lmtp, /usr/libexec/postfix/smtp, /usr/libexec/postfix/scache

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux postfix_smtp policy is very flexible allowing users to setup their postfix_smtp processes in as secure a method as possible.

The following process types are defined for postfix_smtp:

**postfix_smtpd_t, postfix_smtp_t**

Note: **semanage permissive -a postfix_smtp_t**

can be used to make the process type postfix_smtp_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux postfix_smtp policy is very flexible allowing users to setup their postfix_smtp processes in as secure a method as possible.

The following file types are defined for postfix_smtp:

**postfix_smtp_exec_t**

- Set files with the postfix_smtp_exec_t type, if you want to transition an executable to the postfix_smtp_t domain.

**postfix_smtp_tmp_t**

- Set files with the postfix_smtp_tmp_t type, if you want to store postfix smtp temporary files in the /tmp directories.

**postfix_smtpd_exec_t**

- Set files with the postfix_smtpd_exec_t type, if you want to transition an executable to the postfix_smtpd_t domain.

**postfix_smtpd_tmp_t**

- Set files with the postfix_smtpd_tmp_t type, if you want to store postfix smtpd temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type postfix_smtp_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**anon_inodefs_t**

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

**postfix_prng_t**

/etc/postfix/prng_exch

**postfix_smtp_tmp_t**

**postfix_spool_t**

/var/spool/postfix.*

**postfix_var_run_t**

/var/spool/postfix/pid/.*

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **postfix_smtp** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[postfix_bounce_selinux](https://linux.die.net/man/8/postfix_bounce_selinux)** (8), **[postfix_cleanup_selinux](https://linux.die.net/man/8/postfix_cleanup_selinux)** (8), **[postfix_local_selinux](https://linux.die.net/man/8/postfix_local_selinux)** (8), **[postfix_map_selinux](https://linux.die.net/man/8/postfix_map_selinux)** (8), **[postfix_master_selinux](https://linux.die.net/man/8/postfix_master_selinux)** (8), **[postfix_pickup_selinux](https://linux.die.net/man/8/postfix_pickup_selinux)** (8), **[postfix_pipe_selinux](https://linux.die.net/man/8/postfix_pipe_selinux)** (8), **[postfix_postdrop_selinux](https://linux.die.net/man/8/postfix_postdrop_selinux)** (8), **[postfix_postqueue_selinux](https://linux.die.net/man/8/postfix_postqueue_selinux)** (8), **[postfix_qmgr_selinux](https://linux.die.net/man/8/postfix_qmgr_selinux)** (8), **[postfix_showq_selinux](https://linux.die.net/man/8/postfix_showq_selinux)** (8), **[postfix_smtpd_selinux](https://linux.die.net/man/8/postfix_smtpd_selinux)** (8), **[postfix_virtual_selinux](https://linux.die.net/man/8/postfix_virtual_selinux)** (8)
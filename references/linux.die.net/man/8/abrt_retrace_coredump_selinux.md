---
title: abrt_retrace_coredump_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/abrt_retrace_coredump_selinux"
---

# abrt_retrace_coredump_selinux(8) - Linux man page

## Name

abrt_retrace_coredump_selinux - Security Enhanced Linux Policy for the abrt_retrace_coredump processes

## Description

Security-Enhanced Linux secures the abrt_retrace_coredump processes via flexible mandatory access control.

The abrt_retrace_coredump processes execute with the abrt_retrace_coredump_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep abrt_retrace_coredump_t**

## Entrypoints

The abrt_retrace_coredump_t SELinux type can be entered via the "abrt_retrace_coredump_exec_t" file type. The default entrypoint paths for the abrt_retrace_coredump_t domain are the following:"

/usr/bin/coredump2packages

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux abrt_retrace_coredump policy is very flexible allowing users to setup their abrt_retrace_coredump processes in as secure a method as possible.

The following process types are defined for abrt_retrace_coredump:

**abrt_retrace_coredump_t**

Note: **semanage permissive -a abrt_retrace_coredump_t**

can be used to make the process type abrt_retrace_coredump_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux abrt_retrace_coredump policy is very flexible allowing users to setup their abrt_retrace_coredump processes in as secure a method as possible.

The following file types are defined for abrt_retrace_coredump:

**abrt_retrace_coredump_exec_t**

- Set files with the abrt_retrace_coredump_exec_t type, if you want to transition an executable to the abrt_retrace_coredump_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type abrt_retrace_coredump_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**rpm_log_t**

/var/log/yum.log.*

**rpm_var_cache_t**

/var/cache/yum(/.*)?

/var/spool/up2date(/.*)?

**rpm_var_run_t**

/var/run/yum.*

/var/run/PackageKit(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **abrt_retrace_coredump** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[abrt_selinux](https://linux.die.net/man/8/abrt_selinux)** (8), **[abrt_selinux](https://linux.die.net/man/8/abrt_selinux)** (8), **[abrt_dump_oops_selinux](https://linux.die.net/man/8/abrt_dump_oops_selinux)** (8), **[abrt_handle_event_selinux](https://linux.die.net/man/8/abrt_handle_event_selinux)** (8), **[abrt_helper_selinux](https://linux.die.net/man/8/abrt_helper_selinux)** (8), **[abrt_retrace_worker_selinux](https://linux.die.net/man/8/abrt_retrace_worker_selinux)** (8)
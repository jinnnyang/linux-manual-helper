---
title: checkpc_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/checkpc_selinux"
---

# checkpc_selinux(8) - Linux man page

## Name

checkpc_selinux - Security Enhanced Linux Policy for the checkpc processes

## Description

Security-Enhanced Linux secures the checkpc processes via flexible mandatory access control.

The checkpc processes execute with the checkpc_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep checkpc_t**

## Entrypoints

The checkpc_t SELinux type can be entered via the "checkpc_exec_t" file type. The default entrypoint paths for the checkpc_t domain are the following:"

/usr/sbin/checkpc

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux checkpc policy is very flexible allowing users to setup their checkpc processes in as secure a method as possible.

The following process types are defined for checkpc:

**checkpc_t**

Note: **semanage permissive -a checkpc_t**

can be used to make the process type checkpc_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux checkpc policy is very flexible allowing users to setup their checkpc processes in as secure a method as possible.

The following file types are defined for checkpc:

**checkpc_exec_t**

- Set files with the checkpc_exec_t type, if you want to transition an executable to the checkpc_t domain.

**checkpc_log_t**

- Set files with the checkpc_log_t type, if you want to treat the data as checkpc log data, usually stored under the /var/log directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type checkpc_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**checkpc_log_t**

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

**print_spool_t**

/var/spool/lpd(/.*)?

/var/spool/cups(/.*)?

/var/spool/cups-pdf(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **checkpc** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: tgtd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/tgtd_selinux"
---

# tgtd_selinux(8) - Linux man page

## Name

tgtd_selinux - Security Enhanced Linux Policy for the tgtd processes

## Description

Security-Enhanced Linux secures the tgtd processes via flexible mandatory access control.

The tgtd processes execute with the tgtd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep tgtd_t**

## Entrypoints

The tgtd_t SELinux type can be entered via the "tgtd_exec_t" file type. The default entrypoint paths for the tgtd_t domain are the following:"

/usr/sbin/tgtd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux tgtd policy is very flexible allowing users to setup their tgtd processes in as secure a method as possible.

The following process types are defined for tgtd:

**tgtd_t**

Note: **semanage permissive -a tgtd_t**

can be used to make the process type tgtd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux tgtd policy is very flexible allowing users to setup their tgtd processes in as secure a method as possible.

The following file types are defined for tgtd:

**tgtd_exec_t**

- Set files with the tgtd_exec_t type, if you want to transition an executable to the tgtd_t domain.

**tgtd_initrc_exec_t**

- Set files with the tgtd_initrc_exec_t type, if you want to transition an executable to the tgtd_initrc_t domain.

**tgtd_tmp_t**

- Set files with the tgtd_tmp_t type, if you want to store tgtd temporary files in the /tmp directories.

**tgtd_tmpfs_t**

- Set files with the tgtd_tmpfs_t type, if you want to store tgtd files on a tmpfs file system.

**tgtd_var_lib_t**

- Set files with the tgtd_var_lib_t type, if you want to store the tgtd files under the /var/lib directory.

**tgtd_var_run_t**

- Set files with the tgtd_var_run_t type, if you want to store the tgtd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type tgtd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**root_t**

/

/initrd

**tgtd_tmpfs_t**

**tgtd_var_lib_t**

/var/lib/tgtd(/.*)?

**tgtd_var_run_t**

/var/run/tgtd.*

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **tgtd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
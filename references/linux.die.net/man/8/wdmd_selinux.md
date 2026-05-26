---
title: wdmd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/wdmd_selinux"
---

# wdmd_selinux(8) - Linux man page

## Name

wdmd_selinux - Security Enhanced Linux Policy for the wdmd processes

## Description

Security-Enhanced Linux secures the wdmd processes via flexible mandatory access control.

The wdmd processes execute with the wdmd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep wdmd_t**

## Entrypoints

The wdmd_t SELinux type can be entered via the "wdmd_exec_t" file type. The default entrypoint paths for the wdmd_t domain are the following:"

/usr/sbin/wdmd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux wdmd policy is very flexible allowing users to setup their wdmd processes in as secure a method as possible.

The following process types are defined for wdmd:

**wdmd_t**

Note: **semanage permissive -a wdmd_t**

can be used to make the process type wdmd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux wdmd policy is very flexible allowing users to setup their wdmd processes in as secure a method as possible.

The following file types are defined for wdmd:

**wdmd_exec_t**

- Set files with the wdmd_exec_t type, if you want to transition an executable to the wdmd_t domain.

**wdmd_initrc_exec_t**

- Set files with the wdmd_initrc_exec_t type, if you want to transition an executable to the wdmd_initrc_t domain.

**wdmd_tmpfs_t**

- Set files with the wdmd_tmpfs_t type, if you want to store wdmd files on a tmpfs file system.

**wdmd_var_run_t**

- Set files with the wdmd_var_run_t type, if you want to store the wdmd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type wdmd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**wdmd_tmpfs_t**

**wdmd_var_run_t**

/var/run/wdmd(/.*)?

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[wdmd](https://linux.die.net/man/8/wdmd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
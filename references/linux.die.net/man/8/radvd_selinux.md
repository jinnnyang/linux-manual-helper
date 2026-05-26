---
title: radvd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/radvd_selinux"
---

# radvd_selinux(8) - Linux man page

## Name

radvd_selinux - Security Enhanced Linux Policy for the radvd processes

## Description

Security-Enhanced Linux secures the radvd processes via flexible mandatory access control.

The radvd processes execute with the radvd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep radvd_t**

## Entrypoints

The radvd_t SELinux type can be entered via the "radvd_exec_t" file type. The default entrypoint paths for the radvd_t domain are the following:"

/usr/sbin/radvd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux radvd policy is very flexible allowing users to setup their radvd processes in as secure a method as possible.

The following process types are defined for radvd:

**radvd_t**

Note: **semanage permissive -a radvd_t**

can be used to make the process type radvd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux radvd policy is very flexible allowing users to setup their radvd processes in as secure a method as possible.

The following file types are defined for radvd:

**radvd_etc_t**

- Set files with the radvd_etc_t type, if you want to store radvd files in the /etc directories.

**radvd_exec_t**

- Set files with the radvd_exec_t type, if you want to transition an executable to the radvd_t domain.

**radvd_initrc_exec_t**

- Set files with the radvd_initrc_exec_t type, if you want to transition an executable to the radvd_initrc_t domain.

**radvd_var_run_t**

- Set files with the radvd_var_run_t type, if you want to store the radvd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type radvd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**radvd_var_run_t**

/var/run/radvd(/.*)?

/var/run/radvd.pid

**root_t**

/

/initrd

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[radvd](https://linux.die.net/man/8/radvd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
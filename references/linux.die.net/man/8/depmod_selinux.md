---
title: depmod_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/depmod_selinux"
---

# depmod_selinux(8) - Linux man page

## Name

depmod_selinux - Security Enhanced Linux Policy for the depmod processes

## Description

Security-Enhanced Linux secures the depmod processes via flexible mandatory access control.

The depmod processes execute with the depmod_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep depmod_t**

## Entrypoints

The depmod_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,depmod_exec_t,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the depmod_t domain are the following:"

/dev/cpu/mtrr, /sbin/depmod.*, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux depmod policy is very flexible allowing users to setup their depmod processes in as secure a method as possible.

The following process types are defined for depmod:

**depmod_t**

Note: **semanage permissive -a depmod_t**

can be used to make the process type depmod_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux depmod policy is very flexible allowing users to setup their depmod processes in as secure a method as possible.

The following file types are defined for depmod:

**depmod_exec_t**

- Set files with the depmod_exec_t type, if you want to transition an executable to the depmod_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type depmod_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[depmod](https://linux.die.net/man/8/depmod)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
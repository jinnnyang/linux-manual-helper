---
title: glance_api_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/glance_api_selinux"
---

# glance_api_selinux(8) - Linux man page

## Name

glance_api_selinux - Security Enhanced Linux Policy for the glance_api processes

## Description

Security-Enhanced Linux secures the glance_api processes via flexible mandatory access control.

The glance_api processes execute with the glance_api_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep glance_api_t**

## Entrypoints

The glance_api_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,glance_api_exec_t,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the glance_api_t domain are the following:"

/dev/cpu/mtrr, /usr/bin/glance-api, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux glance_api policy is very flexible allowing users to setup their glance_api processes in as secure a method as possible.

The following process types are defined for glance_api:

**glance_api_t**

Note: **semanage permissive -a glance_api_t**

can be used to make the process type glance_api_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux glance_api policy is very flexible allowing users to setup their glance_api processes in as secure a method as possible.

The following file types are defined for glance_api:

**glance_api_exec_t**

- Set files with the glance_api_exec_t type, if you want to transition an executable to the glance_api_t domain.

**glance_api_initrc_exec_t**

- Set files with the glance_api_initrc_exec_t type, if you want to transition an executable to the glance_api_initrc_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type glance_api_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **glance_api** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[glance_registry_selinux](https://linux.die.net/man/8/glance_registry_selinux)** (8)
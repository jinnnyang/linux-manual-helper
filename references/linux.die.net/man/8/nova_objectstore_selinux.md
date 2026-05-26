---
title: nova_objectstore_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nova_objectstore_selinux"
---

# nova_objectstore_selinux(8) - Linux man page

## Name

nova_objectstore_selinux - Security Enhanced Linux Policy for the nova_objectstore processes

## Description

Security-Enhanced Linux secures the nova_objectstore processes via flexible mandatory access control.

The nova_objectstore processes execute with the nova_objectstore_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nova_objectstore_t**

## Entrypoints

The nova_objectstore_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,nova_objectstore_exec_t" file types. The default entrypoint paths for the nova_objectstore_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/bin/nova-objectstore

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nova_objectstore policy is very flexible allowing users to setup their nova_objectstore processes in as secure a method as possible.

The following process types are defined for nova_objectstore:

**nova_objectstore_t**

Note: **semanage permissive -a nova_objectstore_t**

can be used to make the process type nova_objectstore_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nova_objectstore policy is very flexible allowing users to setup their nova_objectstore processes in as secure a method as possible.

The following file types are defined for nova_objectstore:

**nova_objectstore_exec_t**

- Set files with the nova_objectstore_exec_t type, if you want to transition an executable to the nova_objectstore_t domain.

**nova_objectstore_initrc_exec_t**

- Set files with the nova_objectstore_initrc_exec_t type, if you want to transition an executable to the nova_objectstore_initrc_t domain.

**nova_objectstore_tmp_t**

- Set files with the nova_objectstore_tmp_t type, if you want to store nova objectstore temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type nova_objectstore_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **nova_objectstore** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[nova_ajax_selinux](https://linux.die.net/man/8/nova_ajax_selinux)** (8), **[nova_api_selinux](https://linux.die.net/man/8/nova_api_selinux)** (8), **[nova_cert_selinux](https://linux.die.net/man/8/nova_cert_selinux)** (8), **[nova_compute_selinux](https://linux.die.net/man/8/nova_compute_selinux)** (8), **[nova_console_selinux](https://linux.die.net/man/8/nova_console_selinux)** (8), **[nova_direct_selinux](https://linux.die.net/man/8/nova_direct_selinux)** (8), **[nova_network_selinux](https://linux.die.net/man/8/nova_network_selinux)** (8), **[nova_scheduler_selinux](https://linux.die.net/man/8/nova_scheduler_selinux)** (8), **[nova_vncproxy_selinux](https://linux.die.net/man/8/nova_vncproxy_selinux)** (8), **[nova_volume_selinux](https://linux.die.net/man/8/nova_volume_selinux)** (8)
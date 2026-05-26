---
title: openvswitch_ovsv_switchd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/openvswitch_ovsv_switchd_selinux"
---

# openvswitch_ovsv_switchd_selinux(8) - Linux man page

## Name

openvswitch_ovsv_switchd_selinux - Security Enhanced Linux Policy for the openvswitch_ovsv_switchd processes

## Description

Security-Enhanced Linux secures the openvswitch_ovsv_switchd processes via flexible mandatory access control.

The openvswitch_ovsv_switchd processes execute with the openvswitch_ovsv_switchd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep openvswitch_ovsv_switchd_t**

## Entrypoints

The openvswitch_ovsv_switchd_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,openvswitch_ovsv_switchd_exec_t,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the openvswitch_ovsv_switchd_t domain are the following:"

/dev/cpu/mtrr, /usr/sbin/ovs-vswitchd, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux openvswitch_ovsv_switchd policy is very flexible allowing users to setup their openvswitch_ovsv_switchd processes in as secure a method as possible.

The following process types are defined for openvswitch_ovsv_switchd:

**openvswitch_ovsv_switchd_t**

Note: **semanage permissive -a openvswitch_ovsv_switchd_t**

can be used to make the process type openvswitch_ovsv_switchd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux openvswitch_ovsv_switchd policy is very flexible allowing users to setup their openvswitch_ovsv_switchd processes in as secure a method as possible.

The following file types are defined for openvswitch_ovsv_switchd:

**openvswitch_ovsv_switchd_exec_t**

- Set files with the openvswitch_ovsv_switchd_exec_t type, if you want to transition an executable to the openvswitch_ovsv_switchd_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type openvswitch_ovsv_switchd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **openvswitch_ovsv_switchd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[openvswitch_ovsdb_server_selinux](https://linux.die.net/man/8/openvswitch_ovsdb_server_selinux)** (8)
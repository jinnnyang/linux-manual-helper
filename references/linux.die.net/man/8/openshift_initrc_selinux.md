---
title: openshift_initrc_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/openshift_initrc_selinux"
---

# openshift_initrc_selinux(8) - Linux man page

## Name

openshift_initrc_selinux - Security Enhanced Linux Policy for the openshift_initrc processes

## Description

Security-Enhanced Linux secures the openshift_initrc processes via flexible mandatory access control.

The openshift_initrc processes execute with the openshift_initrc_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep openshift_initrc_t**

## Entrypoints

The openshift_initrc_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,openshift_initrc_exec_t" file types. The default entrypoint paths for the openshift_initrc_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/s?bin/mcollectived, /usr/s?bin/(oo|rhc)-restorer, /usr/s?bin/(oo|rhc)-admin-ctl-gears, /etc/rc.d/init.d/libra, /etc/rc.d/init.d/mcollective

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux openshift_initrc policy is very flexible allowing users to setup their openshift_initrc processes in as secure a method as possible.

The following process types are defined for openshift_initrc:

**openshift_initrc_t**

Note: **semanage permissive -a openshift_initrc_t**

can be used to make the process type openshift_initrc_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux openshift_initrc policy is very flexible allowing users to setup their openshift_initrc processes in as secure a method as possible.

The following file types are defined for openshift_initrc:

**openshift_initrc_exec_t**

- Set files with the openshift_initrc_exec_t type, if you want to transition an executable to the openshift_initrc_t domain.

**openshift_initrc_tmp_t**

- Set files with the openshift_initrc_tmp_t type, if you want to store openshift initrc temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type openshift_initrc_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **openshift_initrc** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[openshift_cgroup_read_selinux](https://linux.die.net/man/8/openshift_cgroup_read_selinux)** (8)
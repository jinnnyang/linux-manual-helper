---
title: ricci_modcluster_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ricci_modcluster_selinux"
---

# ricci_modcluster_selinux(8) - Linux man page

## Name

ricci_modcluster_selinux - Security Enhanced Linux Policy for the ricci_modcluster processes

## Description

Security-Enhanced Linux secures the ricci_modcluster processes via flexible mandatory access control.

The ricci_modcluster processes execute with the ricci_modcluster_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ricci_modcluster_t**

## Entrypoints

The ricci_modcluster_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,ricci_modcluster_exec_t" file types. The default entrypoint paths for the ricci_modcluster_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/libexec/modcluster

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ricci_modcluster policy is very flexible allowing users to setup their ricci_modcluster processes in as secure a method as possible.

The following process types are defined for ricci_modcluster:

**ricci_modclusterd_t, ricci_modcluster_t**

Note: **semanage permissive -a ricci_modcluster_t**

can be used to make the process type ricci_modcluster_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ricci_modcluster policy is very flexible allowing users to setup their ricci_modcluster processes in as secure a method as possible.

The following file types are defined for ricci_modcluster:

**ricci_modcluster_exec_t**

- Set files with the ricci_modcluster_exec_t type, if you want to transition an executable to the ricci_modcluster_t domain.

**ricci_modcluster_var_lib_t**

- Set files with the ricci_modcluster_var_lib_t type, if you want to store the ricci modcluster files under the /var/lib directory.

**ricci_modcluster_var_log_t**

- Set files with the ricci_modcluster_var_log_t type, if you want to treat the data as ricci modcluster var log data, usually stored under the /var/log directory.

**ricci_modcluster_var_run_t**

- Set files with the ricci_modcluster_var_run_t type, if you want to store the ricci modcluster files under the /run directory.

**ricci_modclusterd_exec_t**

- Set files with the ricci_modclusterd_exec_t type, if you want to transition an executable to the ricci_modclusterd_t domain.

**ricci_modclusterd_tmpfs_t**

- Set files with the ricci_modclusterd_tmpfs_t type, if you want to store ricci modclusterd files on a tmpfs file system.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux ricci_modcluster policy is very flexible allowing users to setup their ricci_modcluster processes in as secure a method as possible.

The following port types are defined for ricci_modcluster:

**ricci_modcluster_port_t**
Default Defined Ports:
: tcp 16851 udp 16851

## Managed Files

The SELinux process type ricci_modcluster_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **ricci_modcluster** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[ricci_selinux](https://linux.die.net/man/8/ricci_selinux)** (8), **[ricci_selinux](https://linux.die.net/man/8/ricci_selinux)** (8), **[ricci_modclusterd_selinux](https://linux.die.net/man/8/ricci_modclusterd_selinux)** (8), **[ricci_modlog_selinux](https://linux.die.net/man/8/ricci_modlog_selinux)** (8), **[ricci_modrpm_selinux](https://linux.die.net/man/8/ricci_modrpm_selinux)** (8), **[ricci_modservice_selinux](https://linux.die.net/man/8/ricci_modservice_selinux)** (8), **[ricci_modstorage_selinux](https://linux.die.net/man/8/ricci_modstorage_selinux)** (8)
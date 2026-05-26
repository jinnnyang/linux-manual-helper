---
title: inetd_child_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/inetd_child_selinux"
---

# inetd_child_selinux(8) - Linux man page

## Name

inetd_child_selinux - Security Enhanced Linux Policy for the inetd_child processes

## Description

Security-Enhanced Linux secures the inetd_child processes via flexible mandatory access control.

The inetd_child processes execute with the inetd_child_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep inetd_child_t**

## Entrypoints

The inetd_child_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,inetd_child_exec_t,filesystem_type,file_type" file types. The default entrypoint paths for the inetd_child_t domain are the following:"

/dev/cpu/mtrr, /usr/sbin/in..*d, /usr/local/lib/pysieved/pysieved.*.py, /usr/sbin/identd, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux inetd_child policy is very flexible allowing users to setup their inetd_child processes in as secure a method as possible.

The following process types are defined for inetd_child:

**inetd_child_t**

Note: **semanage permissive -a inetd_child_t**

can be used to make the process type inetd_child_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux inetd_child policy is very flexible allowing users to setup their inetd_child processes in as secure a method as possible.

The following file types are defined for inetd_child:

**inetd_child_exec_t**

- Set files with the inetd_child_exec_t type, if you want to transition an executable to the inetd_child_t domain.

**inetd_child_tmp_t**

- Set files with the inetd_child_tmp_t type, if you want to store inetd child temporary files in the /tmp directories.

**inetd_child_var_run_t**

- Set files with the inetd_child_var_run_t type, if you want to store the inetd child files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux inetd_child policy is very flexible allowing users to setup their inetd_child processes in as secure a method as possible.

The following port types are defined for inetd_child:

**inetd_child_port_t**
Default Defined Ports:
: tcp 1,7,9,13,19,37,512,543,544,891,892,2105,5666 udp 1,7,9,13,19,37,891,892

## Managed Files

The SELinux process type inetd_child_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **inetd_child** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[inetd_selinux](https://linux.die.net/man/8/inetd_selinux)** (8), **[inetd_selinux](https://linux.die.net/man/8/inetd_selinux)** (8)
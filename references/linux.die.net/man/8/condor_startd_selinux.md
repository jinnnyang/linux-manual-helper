---
title: condor_startd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/condor_startd_selinux"
---

# condor_startd_selinux(8) - Linux man page

## Name

condor_startd_selinux - Security Enhanced Linux Policy for the condor_startd processes

## Description

Security-Enhanced Linux secures the condor_startd processes via flexible mandatory access control.

The condor_startd processes execute with the condor_startd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep condor_startd_t**

## Entrypoints

The condor_startd_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,condor_startd_exec_t" file types. The default entrypoint paths for the condor_startd_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/sbin/condor_startd, /usr/sbin/condor_starter

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux condor_startd policy is very flexible allowing users to setup their condor_startd processes in as secure a method as possible.

The following process types are defined for condor_startd:

**condor_startd_ssh_t, condor_startd_t**

Note: **semanage permissive -a condor_startd_t**

can be used to make the process type condor_startd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux condor_startd policy is very flexible allowing users to setup their condor_startd processes in as secure a method as possible.

The following file types are defined for condor_startd:

**condor_startd_exec_t**

- Set files with the condor_startd_exec_t type, if you want to transition an executable to the condor_startd_t domain.

**condor_startd_tmp_t**

- Set files with the condor_startd_tmp_t type, if you want to store condor startd temporary files in the /tmp directories.

**condor_startd_tmpfs_t**

- Set files with the condor_startd_tmpfs_t type, if you want to store condor startd files on a tmpfs file system.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type condor_startd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **condor_startd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[condor_collector_selinux](https://linux.die.net/man/8/condor_collector_selinux)** (8), **[condor_master_selinux](https://linux.die.net/man/8/condor_master_selinux)** (8), **[condor_negotiator_selinux](https://linux.die.net/man/8/condor_negotiator_selinux)** (8), **[condor_procd_selinux](https://linux.die.net/man/8/condor_procd_selinux)** (8), **[condor_schedd_selinux](https://linux.die.net/man/8/condor_schedd_selinux)** (8)
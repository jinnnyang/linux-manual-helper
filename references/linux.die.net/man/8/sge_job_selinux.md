---
title: sge_job_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/sge_job_selinux"
---

# sge_job_selinux(8) - Linux man page

## Name

sge_job_selinux - Security Enhanced Linux Policy for the sge_job processes

## Description

Security-Enhanced Linux secures the sge_job processes via flexible mandatory access control.

The sge_job processes execute with the sge_job_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep sge_job_t**

## Entrypoints

The sge_job_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sge_job_exec_t,sysctl_type,filesystem_type,file_type,shell_exec_t" file types. The default entrypoint paths for the sge_job_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /bin/d?ash, /bin/zsh.*, /bin/ksh.*, /bin/yash, /bin/mksh, /bin/sash, /bin/tcsh, /bin/bash, /bin/fish, /bin/bash2, /usr/bin/fish, /sbin/nologin, /usr/sbin/sesh, /usr/sbin/smrsh, /usr/bin/scponly, /usr/libexec/sesh, /usr/sbin/scponlyc, /usr/bin/git-shell, /usr/libexec/git-core/git-shell

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux sge_job policy is very flexible allowing users to setup their sge_job processes in as secure a method as possible.

The following process types are defined for sge_job:

**sge_job_ssh_t, sge_job_t**

Note: **semanage permissive -a sge_job_t**

can be used to make the process type sge_job_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux sge_job policy is very flexible allowing users to setup their sge_job processes in as secure a method as possible.

The following file types are defined for sge_job:

**sge_job_exec_t**

- Set files with the sge_job_exec_t type, if you want to transition an executable to the sge_job_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type sge_job_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **sge_job** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[sge_execd_selinux](https://linux.die.net/man/8/sge_execd_selinux)** (8), **[sge_shepherd_selinux](https://linux.die.net/man/8/sge_shepherd_selinux)** (8)
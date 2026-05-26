---
title: svnserve_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/svnserve_selinux"
---

# svnserve_selinux(8) - Linux man page

## Name

svnserve_selinux - Security Enhanced Linux Policy for the svnserve processes

## Description

Security-Enhanced Linux secures the svnserve processes via flexible mandatory access control.

The svnserve processes execute with the svnserve_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep svnserve_t**

## Entrypoints

The svnserve_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,svnserve_exec_t,file_type" file types. The default entrypoint paths for the svnserve_t domain are the following:"

/dev/cpu/mtrr, /usr/bin/svnserve, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux svnserve policy is very flexible allowing users to setup their svnserve processes in as secure a method as possible.

The following process types are defined for svnserve:

**svnserve_t**

Note: **semanage permissive -a svnserve_t**

can be used to make the process type svnserve_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux svnserve policy is very flexible allowing users to setup their svnserve processes in as secure a method as possible.

The following file types are defined for svnserve:

**svnserve_content_t**

- Set files with the svnserve_content_t type, if you want to treat the files as svnserve content.

**svnserve_exec_t**

- Set files with the svnserve_exec_t type, if you want to transition an executable to the svnserve_t domain.

**svnserve_initrc_exec_t**

- Set files with the svnserve_initrc_exec_t type, if you want to transition an executable to the svnserve_initrc_t domain.

**svnserve_var_run_t**

- Set files with the svnserve_var_run_t type, if you want to store the svnserve files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type svnserve_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[svnserve](https://linux.die.net/man/8/svnserve)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: dirsrvadmin_unconfined_script_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dirsrvadmin_unconfined_script_selinux"
---

# dirsrvadmin_unconfined_script_selinux(8) - Linux man page

## Name

dirsrvadmin_unconfined_script_selinux - Security Enhanced Linux Policy for the dirsrvadmin_unconfined_script processes

## Description

Security-Enhanced Linux secures the dirsrvadmin_unconfined_script processes via flexible mandatory access control.

The dirsrvadmin_unconfined_script processes execute with the dirsrvadmin_unconfined_script_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dirsrvadmin_unconfined_script_t**

## Entrypoints

The dirsrvadmin_unconfined_script_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,dirsrvadmin_unconfined_script_exec_t,sysctl_type,filesystem_type,file_type,shell_exec_t" file types. The default entrypoint paths for the dirsrvadmin_unconfined_script_t domain are the following:"

/dev/cpu/mtrr, /usr/ **lib** (64)?/dirsrv/cgi-bin/ds_create, /usr/ **lib** (64)?/dirsrv/cgi-bin/ds_remove, all files on the system, /bin/d?ash, /bin/zsh.*, /bin/ksh.*, /bin/yash, /bin/mksh, /bin/sash, /bin/tcsh, /bin/bash, /bin/fish, /bin/bash2, /usr/bin/fish, /sbin/nologin, /usr/sbin/sesh, /usr/sbin/smrsh, /usr/bin/scponly, /usr/libexec/sesh, /usr/sbin/scponlyc, /usr/bin/git-shell, /usr/libexec/git-core/git-shell

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dirsrvadmin_unconfined_script policy is very flexible allowing users to setup their dirsrvadmin_unconfined_script processes in as secure a method as possible.

The following process types are defined for dirsrvadmin_unconfined_script:

**dirsrvadmin_unconfined_script_t**

Note: **semanage permissive -a dirsrvadmin_unconfined_script_t**

can be used to make the process type dirsrvadmin_unconfined_script_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dirsrvadmin_unconfined_script policy is very flexible allowing users to setup their dirsrvadmin_unconfined_script processes in as secure a method as possible.

The following file types are defined for dirsrvadmin_unconfined_script:

**dirsrvadmin_unconfined_script_exec_t**

- Set files with the dirsrvadmin_unconfined_script_exec_t type, if you want to transition an executable to the dirsrvadmin_unconfined_script_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dirsrvadmin_unconfined_script_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dirsrvadmin_unconfined_script** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[dirsrv_selinux](https://linux.die.net/man/8/dirsrv_selinux)** (8), **[dirsrvadmin_selinux](https://linux.die.net/man/8/dirsrvadmin_selinux)** (8), **[dirsrvadmin_selinux](https://linux.die.net/man/8/dirsrvadmin_selinux)** (8)

## Referenced By

**[dirsrv_snmp_selinux](https://linux.die.net/man/8/dirsrv_snmp_selinux)** (8)
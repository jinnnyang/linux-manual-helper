---
title: crond_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/crond_selinux"
---

# crond_selinux(8) - Linux man page

## Name

crond_selinux - Security Enhanced Linux Policy for the crond processes

## Description

Security-Enhanced Linux secures the crond processes via flexible mandatory access control.

The crond processes execute with the crond_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep crond_t**

## Entrypoints

The crond_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,crond_exec_t,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the crond_t domain are the following:"

/dev/cpu/mtrr, /usr/sbin/ **cron** (d)?, /usr/sbin/atd, /usr/sbin/fcron, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux crond policy is very flexible allowing users to setup their crond processes in as secure a method as possible.

The following process types are defined for crond:

**crond_t, cronjob_t, crontab_t**

Note: **semanage permissive -a crond_t**

can be used to make the process type crond_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. crond policy is extremely flexible and has several booleans that allow you to manipulate the policy and run crond with the tightest access possible.

If you want to enable extra rules in the cron domain to support fcron, you must turn on the fcron_crond boolean.

**setsebool -P fcron_crond 1**

If you want to allow system cron jobs to relabel filesystem for restoring file contexts, you must turn on the cron_can_relabel boolean.

**setsebool -P cron_can_relabel 1**

If you want to enable extra rules in the cron domain to support fcron, you must turn on the fcron_crond boolean.

**setsebool -P fcron_crond 1**

If you want to allow system cron jobs to relabel filesystem for restoring file contexts, you must turn on the cron_can_relabel boolean.

**setsebool -P cron_can_relabel 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux crond policy is very flexible allowing users to setup their crond processes in as secure a method as possible.

The following file types are defined for crond:

**crond_exec_t**

- Set files with the crond_exec_t type, if you want to transition an executable to the crond_t domain.

**crond_initrc_exec_t**

- Set files with the crond_initrc_exec_t type, if you want to transition an executable to the crond_initrc_t domain.

**crond_tmp_t**

- Set files with the crond_tmp_t type, if you want to store crond temporary files in the /tmp directories.

**crond_var_run_t**

- Set files with the crond_var_run_t type, if you want to store the crond files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type crond_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[crond](https://linux.die.net/man/8/crond)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[crontab_selinux](https://linux.die.net/man/8/crontab_selinux)** (8)
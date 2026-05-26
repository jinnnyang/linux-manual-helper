---
title: mongod_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mongod_selinux"
---

# mongod_selinux(8) - Linux man page

## Name

mongod_selinux - Security Enhanced Linux Policy for the mongod processes

## Description

Security-Enhanced Linux secures the mongod processes via flexible mandatory access control.

The mongod processes execute with the mongod_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mongod_t**

## Entrypoints

The mongod_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,mongod_exec_t" file types. The default entrypoint paths for the mongod_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/bin/mongod, /usr/share/aeolus-conductor/dbomatic/dbomatic

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mongod policy is very flexible allowing users to setup their mongod processes in as secure a method as possible.

The following process types are defined for mongod:

**mongod_t**

Note: **semanage permissive -a mongod_t**

can be used to make the process type mongod_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mongod policy is very flexible allowing users to setup their mongod processes in as secure a method as possible.

The following file types are defined for mongod:

**mongod_exec_t**

- Set files with the mongod_exec_t type, if you want to transition an executable to the mongod_t domain.

**mongod_initrc_exec_t**

- Set files with the mongod_initrc_exec_t type, if you want to transition an executable to the mongod_initrc_t domain.

**mongod_log_t**

- Set files with the mongod_log_t type, if you want to treat the data as mongod log data, usually stored under the /var/log directory.

**mongod_tmp_t**

- Set files with the mongod_tmp_t type, if you want to store mongod temporary files in the /tmp directories.

**mongod_var_lib_t**

- Set files with the mongod_var_lib_t type, if you want to store the mongod files under the /var/lib directory.

**mongod_var_run_t**

- Set files with the mongod_var_run_t type, if you want to store the mongod files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux mongod policy is very flexible allowing users to setup their mongod processes in as secure a method as possible.

The following port types are defined for mongod:

**mongod_port_t**
Default Defined Ports:
: tcp 27017

## Managed Files

The SELinux process type mongod_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mongod** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
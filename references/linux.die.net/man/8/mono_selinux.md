---
title: mono_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mono_selinux"
---

# mono_selinux(8) - Linux man page

## Name

mono_selinux - Security Enhanced Linux Policy for the mono processes

## Description

Security-Enhanced Linux secures the mono processes via flexible mandatory access control.

The mono processes execute with the mono_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mono_t**

## Entrypoints

The mono_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,mono_exec_t" file types. The default entrypoint paths for the mono_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/bin/mono.*

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mono policy is very flexible allowing users to setup their mono processes in as secure a method as possible.

The following process types are defined for mono:

**mono_t**

Note: **semanage permissive -a mono_t**

can be used to make the process type mono_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mono policy is very flexible allowing users to setup their mono processes in as secure a method as possible.

The following file types are defined for mono:

**mono_exec_t**

- Set files with the mono_exec_t type, if you want to transition an executable to the mono_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux mono policy is very flexible allowing users to setup their mono processes in as secure a method as possible.

The following port types are defined for mono:

**monopd_port_t**
Default Defined Ports:
: tcp 1234

## Managed Files

The SELinux process type mono_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mono** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: ntop_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ntop_selinux"
---

# ntop_selinux(8) - Linux man page

## Name

ntop_selinux - Security Enhanced Linux Policy for the ntop processes

## Description

Security-Enhanced Linux secures the ntop processes via flexible mandatory access control.

The ntop processes execute with the ntop_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ntop_t**

## Entrypoints

The ntop_t SELinux type can be entered via the "ntop_exec_t" file type. The default entrypoint paths for the ntop_t domain are the following:"

/usr/bin/ntop

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ntop policy is very flexible allowing users to setup their ntop processes in as secure a method as possible.

The following process types are defined for ntop:

**ntop_t**

Note: **semanage permissive -a ntop_t**

can be used to make the process type ntop_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ntop policy is very flexible allowing users to setup their ntop processes in as secure a method as possible.

The following file types are defined for ntop:

**ntop_etc_t**

- Set files with the ntop_etc_t type, if you want to store ntop files in the /etc directories.

**ntop_exec_t**

- Set files with the ntop_exec_t type, if you want to transition an executable to the ntop_t domain.

**ntop_initrc_exec_t**

- Set files with the ntop_initrc_exec_t type, if you want to transition an executable to the ntop_initrc_t domain.

**ntop_tmp_t**

- Set files with the ntop_tmp_t type, if you want to store ntop temporary files in the /tmp directories.

**ntop_var_lib_t**

- Set files with the ntop_var_lib_t type, if you want to store the ntop files under the /var/lib directory.

**ntop_var_run_t**

- Set files with the ntop_var_run_t type, if you want to store the ntop files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux ntop policy is very flexible allowing users to setup their ntop processes in as secure a method as possible.

The following port types are defined for ntop:

**ntop_port_t**
Default Defined Ports:
: tcp 3000,3001 udp 3000,3001

## Managed Files

The SELinux process type ntop_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**ntop_tmp_t**

**ntop_var_lib_t**

/var/lib/ntop(/.*)?

**ntop_var_run_t**

/var/run/ntop.pid

**root_t**

/

/initrd

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[ntop](https://linux.die.net/man/8/ntop)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
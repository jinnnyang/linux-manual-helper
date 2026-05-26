---
title: kismet_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/kismet_selinux"
---

# kismet_selinux(8) - Linux man page

## Name

kismet_selinux - Security Enhanced Linux Policy for the kismet processes

## Description

Security-Enhanced Linux secures the kismet processes via flexible mandatory access control.

The kismet processes execute with the kismet_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep kismet_t**

## Entrypoints

The kismet_t SELinux type can be entered via the "kismet_exec_t" file type. The default entrypoint paths for the kismet_t domain are the following:"

/usr/bin/kismet

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux kismet policy is very flexible allowing users to setup their kismet processes in as secure a method as possible.

The following process types are defined for kismet:

**kismet_t**

Note: **semanage permissive -a kismet_t**

can be used to make the process type kismet_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux kismet policy is very flexible allowing users to setup their kismet processes in as secure a method as possible.

The following file types are defined for kismet:

**kismet_exec_t**

- Set files with the kismet_exec_t type, if you want to transition an executable to the kismet_t domain.

**kismet_home_t**

- Set files with the kismet_home_t type, if you want to store kismet files in the users home directory.

**kismet_log_t**

- Set files with the kismet_log_t type, if you want to treat the data as kismet log data, usually stored under the /var/log directory.

**kismet_tmp_t**

- Set files with the kismet_tmp_t type, if you want to store kismet temporary files in the /tmp directories.

**kismet_tmpfs_t**

- Set files with the kismet_tmpfs_t type, if you want to store kismet files on a tmpfs file system.

**kismet_var_lib_t**

- Set files with the kismet_var_lib_t type, if you want to store the kismet files under the /var/lib directory.

**kismet_var_run_t**

- Set files with the kismet_var_run_t type, if you want to store the kismet files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux kismet policy is very flexible allowing users to setup their kismet processes in as secure a method as possible.

The following port types are defined for kismet:

**kismet_port_t**
Default Defined Ports:
: tcp 2501

## Managed Files

The SELinux process type kismet_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**kismet_home_t**

/home/[^/]*/.kismet(/.*)?

**kismet_log_t**

/var/log/kismet(/.*)?

**kismet_tmp_t**

**kismet_tmpfs_t**

**kismet_var_lib_t**

/var/lib/kismet(/.*)?

**kismet_var_run_t**

/var/run/kismet_server.pid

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **kismet** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
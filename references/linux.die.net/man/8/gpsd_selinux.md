---
title: gpsd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/gpsd_selinux"
---

# gpsd_selinux(8) - Linux man page

## Name

gpsd_selinux - Security Enhanced Linux Policy for the gpsd processes

## Description

Security-Enhanced Linux secures the gpsd processes via flexible mandatory access control.

The gpsd processes execute with the gpsd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep gpsd_t**

## Entrypoints

The gpsd_t SELinux type can be entered via the "gpsd_exec_t" file type. The default entrypoint paths for the gpsd_t domain are the following:"

/usr/sbin/gpsd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux gpsd policy is very flexible allowing users to setup their gpsd processes in as secure a method as possible.

The following process types are defined for gpsd:

**gpsd_t**

Note: **semanage permissive -a gpsd_t**

can be used to make the process type gpsd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux gpsd policy is very flexible allowing users to setup their gpsd processes in as secure a method as possible.

The following file types are defined for gpsd:

**gpsd_exec_t**

- Set files with the gpsd_exec_t type, if you want to transition an executable to the gpsd_t domain.

**gpsd_initrc_exec_t**

- Set files with the gpsd_initrc_exec_t type, if you want to transition an executable to the gpsd_initrc_t domain.

**gpsd_tmpfs_t**

- Set files with the gpsd_tmpfs_t type, if you want to store gpsd files on a tmpfs file system.

**gpsd_var_run_t**

- Set files with the gpsd_var_run_t type, if you want to store the gpsd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux gpsd policy is very flexible allowing users to setup their gpsd processes in as secure a method as possible.

The following port types are defined for gpsd:

**gpsd_port_t**
Default Defined Ports:
: tcp 2947

## Managed Files

The SELinux process type gpsd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**chronyd_tmpfs_t**

**gpsd_tmpfs_t**

**gpsd_var_run_t**

/var/run/gpsd.pid

/var/run/gpsd.sock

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

**ntpd_tmpfs_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **gpsd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
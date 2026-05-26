---
title: nmbd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nmbd_selinux"
---

# nmbd_selinux(8) - Linux man page

## Name

nmbd_selinux - Security Enhanced Linux Policy for the nmbd processes

## Description

Security-Enhanced Linux secures the nmbd processes via flexible mandatory access control.

The nmbd processes execute with the nmbd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nmbd_t**

## Entrypoints

The nmbd_t SELinux type can be entered via the "nmbd_exec_t" file type. The default entrypoint paths for the nmbd_t domain are the following:"

/usr/sbin/nmbd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nmbd policy is very flexible allowing users to setup their nmbd processes in as secure a method as possible.

The following process types are defined for nmbd:

**nmbd_t**

Note: **semanage permissive -a nmbd_t**

can be used to make the process type nmbd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nmbd policy is very flexible allowing users to setup their nmbd processes in as secure a method as possible.

The following file types are defined for nmbd:

**nmbd_exec_t**

- Set files with the nmbd_exec_t type, if you want to transition an executable to the nmbd_t domain.

**nmbd_var_run_t**

- Set files with the nmbd_var_run_t type, if you want to store the nmbd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux nmbd policy is very flexible allowing users to setup their nmbd processes in as secure a method as possible.

The following port types are defined for nmbd:

**nmbd_port_t**
Default Defined Ports:
: udp 137,138

## Managed Files

The SELinux process type nmbd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**ctdbd_var_lib_t**

/etc/ctdb(/.*)?

/var/ctdb(/.*)?

/var/ctdbd(/.*)?

/var/lib/ctdbd(/.*)?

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

**nmbd_var_run_t**

/var/run/nmbd.pid

/var/run/samba/nmbd.pid

/var/run/samba/messages.tdb

/var/run/samba/namelist.debug

/var/run/samba/unexpected.tdb

**root_t**

/

/initrd

**samba_log_t**

/var/log/samba(/.*)?

**samba_var_t**

/var/lib/samba(/.*)?

/var/cache/samba(/.*)?

/var/spool/samba(/.*)?

/var/nmbd/unexpected(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[nmbd](https://linux.die.net/man/8/nmbd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
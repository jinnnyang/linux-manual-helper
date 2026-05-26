---
title: postgrey_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/postgrey_selinux"
---

# postgrey_selinux(8) - Linux man page

## Name

postgrey_selinux - Security Enhanced Linux Policy for the postgrey processes

## Description

Security-Enhanced Linux secures the postgrey processes via flexible mandatory access control.

The postgrey processes execute with the postgrey_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep postgrey_t**

## Entrypoints

The postgrey_t SELinux type can be entered via the "postgrey_exec_t" file type. The default entrypoint paths for the postgrey_t domain are the following:"

/usr/sbin/postgrey

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux postgrey policy is very flexible allowing users to setup their postgrey processes in as secure a method as possible.

The following process types are defined for postgrey:

**postgrey_t**

Note: **semanage permissive -a postgrey_t**

can be used to make the process type postgrey_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux postgrey policy is very flexible allowing users to setup their postgrey processes in as secure a method as possible.

The following file types are defined for postgrey:

**postgrey_etc_t**

- Set files with the postgrey_etc_t type, if you want to store postgrey files in the /etc directories.

**postgrey_exec_t**

- Set files with the postgrey_exec_t type, if you want to transition an executable to the postgrey_t domain.

**postgrey_initrc_exec_t**

- Set files with the postgrey_initrc_exec_t type, if you want to transition an executable to the postgrey_initrc_t domain.

**postgrey_spool_t**

- Set files with the postgrey_spool_t type, if you want to store the postgrey files under the /var/spool directory.

**postgrey_var_lib_t**

- Set files with the postgrey_var_lib_t type, if you want to store the postgrey files under the /var/lib directory.

**postgrey_var_run_t**

- Set files with the postgrey_var_run_t type, if you want to store the postgrey files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux postgrey policy is very flexible allowing users to setup their postgrey processes in as secure a method as possible.

The following port types are defined for postgrey:

**postgrey_port_t**
Default Defined Ports:
: tcp 60000

## Managed Files

The SELinux process type postgrey_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**postfix_spool_type**

**postgrey_spool_t**

/var/spool/postfix/postgrey(/.*)?

**postgrey_var_lib_t**

/var/lib/postgrey(/.*)?

**postgrey_var_run_t**

/var/run/postgrey(/.*)?

/var/run/postgrey.pid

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[postgrey](https://linux.die.net/man/8/postgrey)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
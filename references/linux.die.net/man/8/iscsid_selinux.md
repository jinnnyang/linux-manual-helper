---
title: iscsid_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/iscsid_selinux"
---

# iscsid_selinux(8) - Linux man page

## Name

iscsid_selinux - Security Enhanced Linux Policy for the iscsid processes

## Description

Security-Enhanced Linux secures the iscsid processes via flexible mandatory access control.

The iscsid processes execute with the iscsid_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep iscsid_t**

## Entrypoints

The iscsid_t SELinux type can be entered via the "iscsid_exec_t" file type. The default entrypoint paths for the iscsid_t domain are the following:"

/sbin/iscsid, /sbin/iscsiuio, /sbin/brcm_iscsiuio

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux iscsid policy is very flexible allowing users to setup their iscsid processes in as secure a method as possible.

The following process types are defined for iscsid:

**iscsid_t**

Note: **semanage permissive -a iscsid_t**

can be used to make the process type iscsid_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux iscsid policy is very flexible allowing users to setup their iscsid processes in as secure a method as possible.

The following file types are defined for iscsid:

**iscsid_exec_t**

- Set files with the iscsid_exec_t type, if you want to transition an executable to the iscsid_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux iscsid policy is very flexible allowing users to setup their iscsid processes in as secure a method as possible.

The following port types are defined for iscsid:

**iscsi_port_t**
Default Defined Ports:
: tcp 3260

## Managed Files

The SELinux process type iscsid_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**iscsi_lock_t**

/var/lock/iscsi(/.*)?

**iscsi_log_t**

/var/log/brcm-iscsi.log.*

**iscsi_tmp_t**

**iscsi_var_run_t**

/var/run/iscsid.pid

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

**root_t**

/

/initrd

**sysfs_t**

/sys(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[iscsid](https://linux.die.net/man/8/iscsid)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
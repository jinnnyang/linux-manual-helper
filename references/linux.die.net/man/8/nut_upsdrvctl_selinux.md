---
title: nut_upsdrvctl_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nut_upsdrvctl_selinux"
---

# nut_upsdrvctl_selinux(8) - Linux man page

## Name

nut_upsdrvctl_selinux - Security Enhanced Linux Policy for the nut_upsdrvctl processes

## Description

Security-Enhanced Linux secures the nut_upsdrvctl processes via flexible mandatory access control.

The nut_upsdrvctl processes execute with the nut_upsdrvctl_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nut_upsdrvctl_t**

## Entrypoints

The nut_upsdrvctl_t SELinux type can be entered via the "nut_upsdrvctl_exec_t" file type. The default entrypoint paths for the nut_upsdrvctl_t domain are the following:"

/sbin/upsdrvctl

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nut_upsdrvctl policy is very flexible allowing users to setup their nut_upsdrvctl processes in as secure a method as possible.

The following process types are defined for nut_upsdrvctl:

**nut_upsdrvctl_t**

Note: **semanage permissive -a nut_upsdrvctl_t**

can be used to make the process type nut_upsdrvctl_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nut_upsdrvctl policy is very flexible allowing users to setup their nut_upsdrvctl processes in as secure a method as possible.

The following file types are defined for nut_upsdrvctl:

**nut_upsdrvctl_exec_t**

- Set files with the nut_upsdrvctl_exec_t type, if you want to transition an executable to the nut_upsdrvctl_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type nut_upsdrvctl_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**nut_var_run_t**

/var/run/nut(/.*)?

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **nut_upsdrvctl** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[nut_upsd_selinux](https://linux.die.net/man/8/nut_upsd_selinux)** (8), **[nut_upsd_selinux](https://linux.die.net/man/8/nut_upsd_selinux)** (8), **[nut_upsmon_selinux](https://linux.die.net/man/8/nut_upsmon_selinux)** (8)
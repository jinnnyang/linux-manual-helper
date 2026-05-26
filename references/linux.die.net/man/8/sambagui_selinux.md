---
title: sambagui_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/sambagui_selinux"
---

# sambagui_selinux(8) - Linux man page

## Name

sambagui_selinux - Security Enhanced Linux Policy for the sambagui processes

## Description

Security-Enhanced Linux secures the sambagui processes via flexible mandatory access control.

The sambagui processes execute with the sambagui_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep sambagui_t**

## Entrypoints

The sambagui_t SELinux type can be entered via the "sambagui_exec_t" file type. The default entrypoint paths for the sambagui_t domain are the following:"

/usr/share/system-config-samba/system-config-samba-mechanism.py

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux sambagui policy is very flexible allowing users to setup their sambagui processes in as secure a method as possible.

The following process types are defined for sambagui:

**sambagui_t**

Note: **semanage permissive -a sambagui_t**

can be used to make the process type sambagui_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux sambagui policy is very flexible allowing users to setup their sambagui processes in as secure a method as possible.

The following file types are defined for sambagui:

**sambagui_exec_t**

- Set files with the sambagui_exec_t type, if you want to transition an executable to the sambagui_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type sambagui_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**samba_etc_t**

/etc/samba(/.*)?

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **sambagui** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)

## Referenced By

**[samba_net_selinux](https://linux.die.net/man/8/samba_net_selinux)** (8), **[samba_unconfined_script_selinux](https://linux.die.net/man/8/samba_unconfined_script_selinux)** (8)
---
title: plymouthd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/plymouthd_selinux"
---

# plymouthd_selinux(8) - Linux man page

## Name

plymouthd_selinux - Security Enhanced Linux Policy for the plymouthd processes

## Description

Security-Enhanced Linux secures the plymouthd processes via flexible mandatory access control.

The plymouthd processes execute with the plymouthd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep plymouthd_t**

## Entrypoints

The plymouthd_t SELinux type can be entered via the "plymouthd_exec_t" file type. The default entrypoint paths for the plymouthd_t domain are the following:"

/sbin/plymouthd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux plymouthd policy is very flexible allowing users to setup their plymouthd processes in as secure a method as possible.

The following process types are defined for plymouthd:

**plymouth_t, plymouthd_t**

Note: **semanage permissive -a plymouthd_t**

can be used to make the process type plymouthd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux plymouthd policy is very flexible allowing users to setup their plymouthd processes in as secure a method as possible.

The following file types are defined for plymouthd:

**plymouthd_exec_t**

- Set files with the plymouthd_exec_t type, if you want to transition an executable to the plymouthd_t domain.

**plymouthd_spool_t**

- Set files with the plymouthd_spool_t type, if you want to store the plymouthd files under the /var/spool directory.

**plymouthd_var_lib_t**

- Set files with the plymouthd_var_lib_t type, if you want to store the plymouthd files under the /var/lib directory.

**plymouthd_var_run_t**

- Set files with the plymouthd_var_run_t type, if you want to store the plymouthd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type plymouthd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**fonts_cache_t**

/var/cache/fontconfig(/.*)?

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

**plymouthd_spool_t**

/var/spool/plymouth(/.*)?

**plymouthd_var_lib_t**

/var/lib/plymouth(/.*)?

**plymouthd_var_run_t**

/var/run/plymouth(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **plymouthd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[plymouth_selinux](https://linux.die.net/man/8/plymouth_selinux)** (8), **[plymouth_selinux](https://linux.die.net/man/8/plymouth_selinux)** (8)
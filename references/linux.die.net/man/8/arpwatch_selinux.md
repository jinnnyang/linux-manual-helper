---
title: arpwatch_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/arpwatch_selinux"
---

# arpwatch_selinux(8) - Linux man page

## Name

arpwatch_selinux - Security Enhanced Linux Policy for the arpwatch processes

## Description

Security-Enhanced Linux secures the arpwatch processes via flexible mandatory access control.

The arpwatch processes execute with the arpwatch_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep arpwatch_t**

## Entrypoints

The arpwatch_t SELinux type can be entered via the "arpwatch_exec_t" file type. The default entrypoint paths for the arpwatch_t domain are the following:"

/usr/sbin/arpwatch

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux arpwatch policy is very flexible allowing users to setup their arpwatch processes in as secure a method as possible.

The following process types are defined for arpwatch:

**arpwatch_t**

Note: **semanage permissive -a arpwatch_t**

can be used to make the process type arpwatch_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux arpwatch policy is very flexible allowing users to setup their arpwatch processes in as secure a method as possible.

The following file types are defined for arpwatch:

**arpwatch_data_t**

- Set files with the arpwatch_data_t type, if you want to treat the files as arpwatch content.

**arpwatch_exec_t**

- Set files with the arpwatch_exec_t type, if you want to transition an executable to the arpwatch_t domain.

**arpwatch_initrc_exec_t**

- Set files with the arpwatch_initrc_exec_t type, if you want to transition an executable to the arpwatch_initrc_t domain.

**arpwatch_tmp_t**

- Set files with the arpwatch_tmp_t type, if you want to store arpwatch temporary files in the /tmp directories.

**arpwatch_var_run_t**

- Set files with the arpwatch_var_run_t type, if you want to store the arpwatch files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type arpwatch_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**arpwatch_data_t**

/var/arpwatch(/.*)?

/var/lib/arpwatch(/.*)?

**arpwatch_tmp_t**

**arpwatch_var_run_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[arpwatch](https://linux.die.net/man/8/arpwatch)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
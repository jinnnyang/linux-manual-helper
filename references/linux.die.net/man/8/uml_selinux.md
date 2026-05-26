---
title: uml_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/uml_selinux"
---

# uml_selinux(8) - Linux man page

## Name

uml_selinux - Security Enhanced Linux Policy for the uml processes

## Description

Security-Enhanced Linux secures the uml processes via flexible mandatory access control.

The uml processes execute with the uml_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep uml_t**

## Entrypoints

The uml_t SELinux type can be entered via the "uml_exec_t" file type. The default entrypoint paths for the uml_t domain are the following:"

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux uml policy is very flexible allowing users to setup their uml processes in as secure a method as possible.

The following process types are defined for uml:

**uml_switch_t, uml_t**

Note: **semanage permissive -a uml_t**

can be used to make the process type uml_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux uml policy is very flexible allowing users to setup their uml processes in as secure a method as possible.

The following file types are defined for uml:

**uml_exec_t**

- Set files with the uml_exec_t type, if you want to transition an executable to the uml_t domain.

**uml_ro_t**

- Set files with the uml_ro_t type, if you want to treat the files as uml read/only content.

**uml_rw_t**

- Set files with the uml_rw_t type, if you want to treat the files as uml read/write content.

**uml_switch_exec_t**

- Set files with the uml_switch_exec_t type, if you want to transition an executable to the uml_switch_t domain.

**uml_switch_var_run_t**

- Set files with the uml_switch_var_run_t type, if you want to store the uml switch files under the /run directory.

**uml_tmp_t**

- Set files with the uml_tmp_t type, if you want to store uml temporary files in the /tmp directories.

**uml_tmpfs_t**

- Set files with the uml_tmpfs_t type, if you want to store uml files on a tmpfs file system.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type uml_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**uml_rw_t**

/home/[^/]*/.uml(/.*)?

**uml_tmp_t**

**uml_tmpfs_t**

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **uml** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[uml_switch_selinux](https://linux.die.net/man/8/uml_switch_selinux)** (8)
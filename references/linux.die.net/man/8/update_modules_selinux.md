---
title: update_modules_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/update_modules_selinux"
---

# update_modules_selinux(8) - Linux man page

## Name

update_modules_selinux - Security Enhanced Linux Policy for the update_modules processes

## Description

Security-Enhanced Linux secures the update_modules processes via flexible mandatory access control.

The update_modules processes execute with the update_modules_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep update_modules_t**

## Entrypoints

The update_modules_t SELinux type can be entered via the "update_modules_exec_t" file type. The default entrypoint paths for the update_modules_t domain are the following:"

/sbin/modules-update, /sbin/update-modules, /sbin/generate-modprobe.conf

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux update_modules policy is very flexible allowing users to setup their update_modules processes in as secure a method as possible.

The following process types are defined for update_modules:

**update_modules_t**

Note: **semanage permissive -a update_modules_t**

can be used to make the process type update_modules_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux update_modules policy is very flexible allowing users to setup their update_modules processes in as secure a method as possible.

The following file types are defined for update_modules:

**update_modules_exec_t**

- Set files with the update_modules_exec_t type, if you want to transition an executable to the update_modules_t domain.

**update_modules_tmp_t**

- Set files with the update_modules_tmp_t type, if you want to store update modules temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type update_modules_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**modules_conf_t**

/etc/modprobe.d(/.*)?

/etc/modules.conf.*

/etc/modprobe.conf.*

/lib/modules/modprobe.conf

/lib64/modules/modprobe.conf

**modules_dep_t**

/lib/modules/[^/]+/modules..+

/lib64/modules/[^/]+/modules..+

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**update_modules_tmp_t**

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **update_modules** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
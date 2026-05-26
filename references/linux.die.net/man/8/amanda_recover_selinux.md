---
title: amanda_recover_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/amanda_recover_selinux"
---

# amanda_recover_selinux(8) - Linux man page

## Name

amanda_recover_selinux - Security Enhanced Linux Policy for the amanda_recover processes

## Description

Security-Enhanced Linux secures the amanda_recover processes via flexible mandatory access control.

The amanda_recover processes execute with the amanda_recover_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep amanda_recover_t**

## Entrypoints

The amanda_recover_t SELinux type can be entered via the "amanda_recover_exec_t" file type. The default entrypoint paths for the amanda_recover_t domain are the following:"

/usr/sbin/amrecover

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux amanda_recover policy is very flexible allowing users to setup their amanda_recover processes in as secure a method as possible.

The following process types are defined for amanda_recover:

**amanda_recover_t**

Note: **semanage permissive -a amanda_recover_t**

can be used to make the process type amanda_recover_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux amanda_recover policy is very flexible allowing users to setup their amanda_recover processes in as secure a method as possible.

The following file types are defined for amanda_recover:

**amanda_recover_dir_t**

- Set files with the amanda_recover_dir_t type, if you want to treat the files as amanda recover dir data.

**amanda_recover_exec_t**

- Set files with the amanda_recover_exec_t type, if you want to transition an executable to the amanda_recover_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type amanda_recover_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**amanda_log_t**

/var/log/amanda(/.*)?

/var/lib/amanda/[^/]*/log(/.*)?

**amanda_recover_dir_t**

/root/restore

**amanda_tmp_t**

/tmp/amanda(/.*)?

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

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **amanda_recover** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[amanda_selinux](https://linux.die.net/man/8/amanda_selinux)** (8), **[amanda_selinux](https://linux.die.net/man/8/amanda_selinux)** (8)
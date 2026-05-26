---
title: mysqld_safe_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mysqld_safe_selinux"
---

# mysqld_safe_selinux(8) - Linux man page

## Name

mysqld_safe_selinux - Security Enhanced Linux Policy for the mysqld_safe processes

## Description

Security-Enhanced Linux secures the mysqld_safe processes via flexible mandatory access control.

The mysqld_safe processes execute with the mysqld_safe_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mysqld_safe_t**

## Entrypoints

The mysqld_safe_t SELinux type can be entered via the "mysqld_safe_exec_t" file type. The default entrypoint paths for the mysqld_safe_t domain are the following:"

/usr/bin/mysqld_safe

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mysqld_safe policy is very flexible allowing users to setup their mysqld_safe processes in as secure a method as possible.

The following process types are defined for mysqld_safe:

**mysqld_safe_t**

Note: **semanage permissive -a mysqld_safe_t**

can be used to make the process type mysqld_safe_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mysqld_safe policy is very flexible allowing users to setup their mysqld_safe processes in as secure a method as possible.

The following file types are defined for mysqld_safe:

**mysqld_safe_exec_t**

- Set files with the mysqld_safe_exec_t type, if you want to transition an executable to the mysqld_safe_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type mysqld_safe_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**mysqld_db_t**

/var/lib/mysql(/.*)?

/var/lib/squeezeboxserver(/.*)?

**mysqld_log_t**

/var/log/mysql.*

**mysqld_var_run_t**

/var/run/mysqld(/.*)?

/var/lib/mysql/mysql.sock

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mysqld_safe** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[mysqld_selinux](https://linux.die.net/man/8/mysqld_selinux)** (8), **[mysqld_selinux](https://linux.die.net/man/8/mysqld_selinux)** (8)
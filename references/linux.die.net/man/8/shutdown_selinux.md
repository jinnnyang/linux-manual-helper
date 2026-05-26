---
title: shutdown_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/shutdown_selinux"
---

# shutdown_selinux(8) - Linux man page

## Name

shutdown_selinux - Security Enhanced Linux Policy for the shutdown processes

## Description

Security-Enhanced Linux secures the shutdown processes via flexible mandatory access control.

The shutdown processes execute with the shutdown_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep shutdown_t**

## Entrypoints

The shutdown_t SELinux type can be entered via the "shutdown_exec_t" file type. The default entrypoint paths for the shutdown_t domain are the following:"

/sbin/shutdown

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux shutdown policy is very flexible allowing users to setup their shutdown processes in as secure a method as possible.

The following process types are defined for shutdown:

**shutdown_t**

Note: **semanage permissive -a shutdown_t**

can be used to make the process type shutdown_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux shutdown policy is very flexible allowing users to setup their shutdown processes in as secure a method as possible.

The following file types are defined for shutdown:

**shutdown_etc_t**

- Set files with the shutdown_etc_t type, if you want to store shutdown files in the /etc directories.

**shutdown_exec_t**

- Set files with the shutdown_exec_t type, if you want to transition an executable to the shutdown_t domain.

**shutdown_var_run_t**

- Set files with the shutdown_var_run_t type, if you want to store the shutdown files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type shutdown_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**initrc_var_run_t**

/var/run/utmp

/var/run/random-seed

/var/run/runlevel.dir

/var/run/setmixer_flag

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

**shutdown_etc_t**

/etc/nologin

**shutdown_var_run_t**

/var/run/shutdown.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**wtmp_t**

/var/log/wtmp.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[shutdown](https://linux.die.net/man/8/shutdown)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
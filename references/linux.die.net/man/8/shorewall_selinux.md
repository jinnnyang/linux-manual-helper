---
title: shorewall_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/shorewall_selinux"
---

# shorewall_selinux(8) - Linux man page

## Name

shorewall_selinux - Security Enhanced Linux Policy for the shorewall processes

## Description

Security-Enhanced Linux secures the shorewall processes via flexible mandatory access control.

The shorewall processes execute with the shorewall_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep shorewall_t**

## Entrypoints

The shorewall_t SELinux type can be entered via the "shorewall_var_lib_t,shorewall_exec_t" file types. The default entrypoint paths for the shorewall_t domain are the following:"

/var/lib/shorewall(/.*)?, /var/lib/shorewall6(/.*)?, /var/lib/shorewall-lite(/.*)?, /sbin/shorewall6?, /sbin/shorewall-lite

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux shorewall policy is very flexible allowing users to setup their shorewall processes in as secure a method as possible.

The following process types are defined for shorewall:

**shorewall_t**

Note: **semanage permissive -a shorewall_t**

can be used to make the process type shorewall_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux shorewall policy is very flexible allowing users to setup their shorewall processes in as secure a method as possible.

The following file types are defined for shorewall:

**shorewall_etc_t**

- Set files with the shorewall_etc_t type, if you want to store shorewall files in the /etc directories.

**shorewall_exec_t**

- Set files with the shorewall_exec_t type, if you want to transition an executable to the shorewall_t domain.

**shorewall_initrc_exec_t**

- Set files with the shorewall_initrc_exec_t type, if you want to transition an executable to the shorewall_initrc_t domain.

**shorewall_lock_t**

- Set files with the shorewall_lock_t type, if you want to treat the files as shorewall lock data, stored under the /var/lock directory

**shorewall_log_t**

- Set files with the shorewall_log_t type, if you want to treat the data as shorewall log data, usually stored under the /var/log directory.

**shorewall_tmp_t**

- Set files with the shorewall_tmp_t type, if you want to store shorewall temporary files in the /tmp directories.

**shorewall_var_lib_t**

- Set files with the shorewall_var_lib_t type, if you want to store the shorewall files under the /var/lib directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type shorewall_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**root_t**

/

/initrd

**shorewall_lock_t**

/var/lock/subsys/shorewall

**shorewall_log_t**

/var/log/shorewall.*

**shorewall_tmp_t**

**shorewall_var_lib_t**

/var/lib/shorewall(/.*)?

/var/lib/shorewall6(/.*)?

/var/lib/shorewall-lite(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
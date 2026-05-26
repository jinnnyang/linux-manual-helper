---
title: mrtg_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mrtg_selinux"
---

# mrtg_selinux(8) - Linux man page

## Name

mrtg_selinux - Security Enhanced Linux Policy for the mrtg processes

## Description

Security-Enhanced Linux secures the mrtg processes via flexible mandatory access control.

The mrtg processes execute with the mrtg_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mrtg_t**

## Entrypoints

The mrtg_t SELinux type can be entered via the "mrtg_exec_t" file type. The default entrypoint paths for the mrtg_t domain are the following:"

/usr/bin/mrtg

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mrtg policy is very flexible allowing users to setup their mrtg processes in as secure a method as possible.

The following process types are defined for mrtg:

**mrtg_t**

Note: **semanage permissive -a mrtg_t**

can be used to make the process type mrtg_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mrtg policy is very flexible allowing users to setup their mrtg processes in as secure a method as possible.

The following file types are defined for mrtg:

**mrtg_etc_t**

- Set files with the mrtg_etc_t type, if you want to store mrtg files in the /etc directories.

**mrtg_exec_t**

- Set files with the mrtg_exec_t type, if you want to transition an executable to the mrtg_t domain.

**mrtg_lock_t**

- Set files with the mrtg_lock_t type, if you want to treat the files as mrtg lock data, stored under the /var/lock directory

**mrtg_log_t**

- Set files with the mrtg_log_t type, if you want to treat the data as mrtg log data, usually stored under the /var/log directory.

**mrtg_var_lib_t**

- Set files with the mrtg_var_lib_t type, if you want to store the mrtg files under the /var/lib directory.

**mrtg_var_run_t**

- Set files with the mrtg_var_run_t type, if you want to store the mrtg files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type mrtg_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**httpd_sys_content_t**

/srv/([^/]*/)?www(/.*)?

/var/www(/.*)?

/etc/htdig(/.*)?

/srv/gallery2(/.*)?

/var/lib/trac(/.*)?

/var/lib/htdig(/.*)?

/var/www/icons(/.*)?

/usr/share/htdig(/.*)?

/usr/share/drupal.*

/var/www/svn/conf(/.*)?

/usr/share/icecast(/.*)?

/usr/share/mythweb(/.*)?

/var/lib/cacti/rra(/.*)?

/usr/share/ntop/html(/.*)?

/var/lib/graphite-web(/.*)

/usr/share/mythtv/data(/.*)?

/usr/share/openca/htdocs(/.*)?

/usr/share/selinux-policy[^/]*/html(/.*)?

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

**mrtg_lock_t**

/var/lock/mrtg(/.*)?

/etc/mrtg/mrtg.ok

**mrtg_log_t**

/var/log/mrtg(/.*)?

**mrtg_var_lib_t**

/var/lib/mrtg(/.*)?

**mrtg_var_run_t**

/var/run/mrtg.pid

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mrtg** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
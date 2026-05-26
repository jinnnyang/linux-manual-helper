---
title: denyhosts_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/denyhosts_selinux"
---

# denyhosts_selinux(8) - Linux man page

## Name

denyhosts_selinux - Security Enhanced Linux Policy for the denyhosts processes

## Description

Security-Enhanced Linux secures the denyhosts processes via flexible mandatory access control.

The denyhosts processes execute with the denyhosts_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep denyhosts_t**

## Entrypoints

The denyhosts_t SELinux type can be entered via the "denyhosts_exec_t" file type. The default entrypoint paths for the denyhosts_t domain are the following:"

/usr/bin/denyhosts.py

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux denyhosts policy is very flexible allowing users to setup their denyhosts processes in as secure a method as possible.

The following process types are defined for denyhosts:

**denyhosts_t**

Note: **semanage permissive -a denyhosts_t**

can be used to make the process type denyhosts_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux denyhosts policy is very flexible allowing users to setup their denyhosts processes in as secure a method as possible.

The following file types are defined for denyhosts:

**denyhosts_exec_t**

- Set files with the denyhosts_exec_t type, if you want to transition an executable to the denyhosts_t domain.

**denyhosts_initrc_exec_t**

- Set files with the denyhosts_initrc_exec_t type, if you want to transition an executable to the denyhosts_initrc_t domain.

**denyhosts_var_lib_t**

- Set files with the denyhosts_var_lib_t type, if you want to store the denyhosts files under the /var/lib directory.

**denyhosts_var_lock_t**

- Set files with the denyhosts_var_lock_t type, if you want to treat the files as denyhosts var lock data, stored under the /var/lock directory

**denyhosts_var_log_t**

- Set files with the denyhosts_var_log_t type, if you want to treat the data as denyhosts var log data, usually stored under the /var/log directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type denyhosts_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**denyhosts_var_lib_t**

/var/lib/denyhosts(/.*)?

**denyhosts_var_lock_t**

/var/lock/subsys/denyhosts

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

**net_conf_t**

/etc/ntpd?.conf.*

/etc/yp.conf.*

/etc/denyhosts.*

/etc/hosts.deny.*

/etc/resolv.conf.*

/etc/ntp/step-tickers.*

/etc/sysconfig/networking(/.*)?

/etc/sysconfig/network-scripts(/.*)?

/etc/sysconfig/network-scripts/.*resolv.conf

/etc/hosts

/etc/ethers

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **denyhosts** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
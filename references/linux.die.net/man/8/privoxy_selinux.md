---
title: privoxy_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/privoxy_selinux"
---

# privoxy_selinux(8) - Linux man page

## Name

privoxy_selinux - Security Enhanced Linux Policy for the privoxy processes

## Description

Security-Enhanced Linux secures the privoxy processes via flexible mandatory access control.

The privoxy processes execute with the privoxy_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep privoxy_t**

## Entrypoints

The privoxy_t SELinux type can be entered via the "privoxy_exec_t" file type. The default entrypoint paths for the privoxy_t domain are the following:"

/usr/sbin/privoxy

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux privoxy policy is very flexible allowing users to setup their privoxy processes in as secure a method as possible.

The following process types are defined for privoxy:

**privoxy_t**

Note: **semanage permissive -a privoxy_t**

can be used to make the process type privoxy_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. privoxy policy is extremely flexible and has several booleans that allow you to manipulate the policy and run privoxy with the tightest access possible.

If you want to allow privoxy to connect to all ports, not just HTTP, FTP, and Gopher ports, you must turn on the privoxy_connect_any boolean.

**setsebool -P privoxy_connect_any 1**

If you want to allow privoxy to connect to all ports, not just HTTP, FTP, and Gopher ports, you must turn on the privoxy_connect_any boolean.

**setsebool -P privoxy_connect_any 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux privoxy policy is very flexible allowing users to setup their privoxy processes in as secure a method as possible.

The following file types are defined for privoxy:

**privoxy_etc_rw_t**

- Set files with the privoxy_etc_rw_t type, if you want to treat the files as privoxy etc read/write content.

**privoxy_exec_t**

- Set files with the privoxy_exec_t type, if you want to transition an executable to the privoxy_t domain.

**privoxy_initrc_exec_t**

- Set files with the privoxy_initrc_exec_t type, if you want to transition an executable to the privoxy_initrc_t domain.

**privoxy_log_t**

- Set files with the privoxy_log_t type, if you want to treat the data as privoxy log data, usually stored under the /var/log directory.

**privoxy_var_run_t**

- Set files with the privoxy_var_run_t type, if you want to store the privoxy files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type privoxy_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**privoxy_etc_rw_t**

/etc/privoxy/[^/]*.action

**privoxy_log_t**

/var/log/privoxy(/.*)?

**privoxy_var_run_t**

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

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **privoxy** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
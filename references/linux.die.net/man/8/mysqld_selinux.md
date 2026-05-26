---
title: mysqld_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mysqld_selinux"
---

# mysqld_selinux(8) - Linux man page

## Name

mysqld_selinux - Security Enhanced Linux Policy for the mysqld processes

## Description

Security-Enhanced Linux secures the mysqld processes via flexible mandatory access control.

The mysqld processes execute with the mysqld_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mysqld_t**

## Entrypoints

The mysqld_t SELinux type can be entered via the "mysqld_exec_t" file type. The default entrypoint paths for the mysqld_t domain are the following:"

/usr/sbin/mysqld(-max)?, /usr/libexec/mysqld

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mysqld policy is very flexible allowing users to setup their mysqld processes in as secure a method as possible.

The following process types are defined for mysqld:

**mysqld_safe_t, mysqlmanagerd_t, mysqld_t**

Note: **semanage permissive -a mysqld_t**

can be used to make the process type mysqld_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. mysqld policy is extremely flexible and has several booleans that allow you to manipulate the policy and run mysqld with the tightest access possible.

If you want to allow mysqld to connect to all ports, you must turn on the mysql_connect_any boolean.

**setsebool -P mysql_connect_any 1**

If you want to allow users to connect to mysql, you must turn on the allow_user_mysql_connect boolean.

**setsebool -P allow_user_mysql_connect 1**

If you want to allow mysqld to connect to all ports, you must turn on the mysql_connect_any boolean.

**setsebool -P mysql_connect_any 1**

If you want to allow users to connect to mysql, you must turn on the allow_user_mysql_connect boolean.

**setsebool -P allow_user_mysql_connect 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mysqld policy is very flexible allowing users to setup their mysqld processes in as secure a method as possible.

The following file types are defined for mysqld:

**mysqld_db_t**

- Set files with the mysqld_db_t type, if you want to treat the files as mysqld database content.

**mysqld_etc_t**

- Set files with the mysqld_etc_t type, if you want to store mysqld files in the /etc directories.

**mysqld_exec_t**

- Set files with the mysqld_exec_t type, if you want to transition an executable to the mysqld_t domain.

**mysqld_initrc_exec_t**

- Set files with the mysqld_initrc_exec_t type, if you want to transition an executable to the mysqld_initrc_t domain.

**mysqld_log_t**

- Set files with the mysqld_log_t type, if you want to treat the data as mysqld log data, usually stored under the /var/log directory.

**mysqld_safe_exec_t**

- Set files with the mysqld_safe_exec_t type, if you want to transition an executable to the mysqld_safe_t domain.

**mysqld_tmp_t**

- Set files with the mysqld_tmp_t type, if you want to store mysqld temporary files in the /tmp directories.

**mysqld_var_run_t**

- Set files with the mysqld_var_run_t type, if you want to store the mysqld files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux mysqld policy is very flexible allowing users to setup their mysqld processes in as secure a method as possible.

The following port types are defined for mysqld:

**mysqld_port_t**
Default Defined Ports:
: tcp 1186,3306,63132-63164

**mysqlmanagerd_port_t**
Default Defined Ports:
: tcp 2273

## Managed Files

The SELinux process type mysqld_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**hugetlbfs_t**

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

**mysqld_tmp_t**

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

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[mysqld](https://linux.die.net/man/8/mysqld)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[mysqld_safe_selinux](https://linux.die.net/man/8/mysqld_safe_selinux)** (8), **[mysqlmanagerd_selinux](https://linux.die.net/man/8/mysqlmanagerd_selinux)** (8)
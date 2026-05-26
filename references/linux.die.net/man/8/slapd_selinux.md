---
title: slapd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/slapd_selinux"
---

# slapd_selinux(8) - Linux man page

## Name

slapd_selinux - Security Enhanced Linux Policy for the slapd processes

## Description

Security-Enhanced Linux secures the slapd processes via flexible mandatory access control.

The slapd processes execute with the slapd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep slapd_t**

## Entrypoints

The slapd_t SELinux type can be entered via the "slapd_exec_t" file type. The default entrypoint paths for the slapd_t domain are the following:"

/usr/sbin/slapd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux slapd policy is very flexible allowing users to setup their slapd processes in as secure a method as possible.

The following process types are defined for slapd:

**slapd_t**

Note: **semanage permissive -a slapd_t**

can be used to make the process type slapd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux slapd policy is very flexible allowing users to setup their slapd processes in as secure a method as possible.

The following file types are defined for slapd:

**slapd_cert_t**

- Set files with the slapd_cert_t type, if you want to treat the files as slapd certificate data.

**slapd_db_t**

- Set files with the slapd_db_t type, if you want to treat the files as slapd database content.

**slapd_etc_t**

- Set files with the slapd_etc_t type, if you want to store slapd files in the /etc directories.

**slapd_exec_t**

- Set files with the slapd_exec_t type, if you want to transition an executable to the slapd_t domain.

**slapd_initrc_exec_t**

- Set files with the slapd_initrc_exec_t type, if you want to transition an executable to the slapd_initrc_t domain.

**slapd_keytab_t**

- Set files with the slapd_keytab_t type, if you want to treat the files as kerberos keytab files.

**slapd_lock_t**

- Set files with the slapd_lock_t type, if you want to treat the files as slapd lock data, stored under the /var/lock directory

**slapd_log_t**

- Set files with the slapd_log_t type, if you want to treat the data as slapd log data, usually stored under the /var/log directory.

**slapd_replog_t**

- Set files with the slapd_replog_t type, if you want to treat the files as slapd replog data.

**slapd_tmp_t**

- Set files with the slapd_tmp_t type, if you want to store slapd temporary files in the /tmp directories.

**slapd_tmpfs_t**

- Set files with the slapd_tmpfs_t type, if you want to store slapd files on a tmpfs file system.

**slapd_var_run_t**

- Set files with the slapd_var_run_t type, if you want to store the slapd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type slapd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**auth_cache_t**

/var/cache/coolkey(/.*)?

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

**root_t**

/

/initrd

**slapd_db_t**

/var/lib/ldap(/.*)?

/etc/openldap/slapd.d(/.*)?

**slapd_lock_t**

**slapd_log_t**

**slapd_replog_t**

/var/lib/ldap/replog(/.*)?

**slapd_tmp_t**

**slapd_tmpfs_t**

**slapd_var_run_t**

/var/run/openldap(/.*)?

/var/run/ldapi

/var/run/slapd.pid

/var/run/slapd.args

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
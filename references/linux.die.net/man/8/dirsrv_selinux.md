---
title: dirsrv_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dirsrv_selinux"
---

# dirsrv_selinux(8) - Linux man page

## Name

dirsrv_selinux - Security Enhanced Linux Policy for the dirsrv processes

## Description

Security-Enhanced Linux secures the dirsrv processes via flexible mandatory access control.

The dirsrv processes execute with the dirsrv_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dirsrv_t**

## Entrypoints

The dirsrv_t SELinux type can be entered via the "dirsrv_exec_t" file type. The default entrypoint paths for the dirsrv_t domain are the following:"

/usr/sbin/ns-slapd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dirsrv policy is very flexible allowing users to setup their dirsrv processes in as secure a method as possible.

The following process types are defined for dirsrv:

**dirsrvadmin_unconfined_script_t, dirsrv_snmp_t, dirsrvadmin_t, dirsrv_t**

Note: **semanage permissive -a dirsrv_t**

can be used to make the process type dirsrv_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dirsrv policy is very flexible allowing users to setup their dirsrv processes in as secure a method as possible.

The following file types are defined for dirsrv:

**dirsrv_config_t**

- Set files with the dirsrv_config_t type, if you want to treat the files as dirsrv configuration data, usually stored under the /etc directory.

**dirsrv_exec_t**

- Set files with the dirsrv_exec_t type, if you want to transition an executable to the dirsrv_t domain.

**dirsrv_share_t**

- Set files with the dirsrv_share_t type, if you want to treat the files as dirsrv share data.

**dirsrv_snmp_exec_t**

- Set files with the dirsrv_snmp_exec_t type, if you want to transition an executable to the dirsrv_snmp_t domain.

**dirsrv_snmp_var_log_t**

- Set files with the dirsrv_snmp_var_log_t type, if you want to treat the data as dirsrv snmp var log data, usually stored under the /var/log directory.

**dirsrv_snmp_var_run_t**

- Set files with the dirsrv_snmp_var_run_t type, if you want to store the dirsrv snmp files under the /run directory.

**dirsrv_tmp_t**

- Set files with the dirsrv_tmp_t type, if you want to store dirsrv temporary files in the /tmp directories.

**dirsrv_tmpfs_t**

- Set files with the dirsrv_tmpfs_t type, if you want to store dirsrv files on a tmpfs file system.

**dirsrv_var_lib_t**

- Set files with the dirsrv_var_lib_t type, if you want to store the dirsrv files under the /var/lib directory.

**dirsrv_var_lock_t**

- Set files with the dirsrv_var_lock_t type, if you want to treat the files as dirsrv var lock data, stored under the /var/lock directory

**dirsrv_var_log_t**

- Set files with the dirsrv_var_log_t type, if you want to treat the data as dirsrv var log data, usually stored under the /var/log directory.

**dirsrv_var_run_t**

- Set files with the dirsrv_var_run_t type, if you want to store the dirsrv files under the /run directory.

**dirsrvadmin_config_t**

- Set files with the dirsrvadmin_config_t type, if you want to treat the files as dirsrvadmin configuration data, usually stored under the /etc directory.

**dirsrvadmin_exec_t**

- Set files with the dirsrvadmin_exec_t type, if you want to transition an executable to the dirsrvadmin_t domain.

**dirsrvadmin_tmp_t**

- Set files with the dirsrvadmin_tmp_t type, if you want to store dirsrvadmin temporary files in the /tmp directories.

**dirsrvadmin_unconfined_script_exec_t**

- Set files with the dirsrvadmin_unconfined_script_exec_t type, if you want to transition an executable to the dirsrvadmin_unconfined_script_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dirsrv_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dirsrv_config_t**

/etc/dirsrv(/.*)?

**dirsrv_tmp_t**

**dirsrv_tmpfs_t**

**dirsrv_var_lib_t**

/var/lib/dirsrv(/.*)?

**dirsrv_var_lock_t**

/var/lock/dirsrv(/.*)?

/var/lock/subsys/dirsrv

**dirsrv_var_log_t**

/var/log/dirsrv(/.*)?

**dirsrv_var_run_t**

/var/run/slapd.*

/var/run/dirsrv(/.*)?

**dirsrvadmin_tmp_t**

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

**lastlog_t**

/var/log/lastlog.*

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**root_t**

/

/initrd

**security_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dirsrv** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[dirsrv_snmp_selinux](https://linux.die.net/man/8/dirsrv_snmp_selinux)** (8), **[dirsrvadmin_selinux](https://linux.die.net/man/8/dirsrvadmin_selinux)** (8), **[dirsrvadmin_unconfined_script_selinux](https://linux.die.net/man/8/dirsrvadmin_unconfined_script_selinux)** (8)
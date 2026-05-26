---
title: dirsrv_snmp_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dirsrv_snmp_selinux"
---

# dirsrv_snmp_selinux(8) - Linux man page

## Name

dirsrv_snmp_selinux - Security Enhanced Linux Policy for the dirsrv_snmp processes

## Description

Security-Enhanced Linux secures the dirsrv_snmp processes via flexible mandatory access control.

The dirsrv_snmp processes execute with the dirsrv_snmp_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dirsrv_snmp_t**

## Entrypoints

The dirsrv_snmp_t SELinux type can be entered via the "dirsrv_snmp_exec_t" file type. The default entrypoint paths for the dirsrv_snmp_t domain are the following:"

/usr/sbin/ldap-agent-bin

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dirsrv_snmp policy is very flexible allowing users to setup their dirsrv_snmp processes in as secure a method as possible.

The following process types are defined for dirsrv_snmp:

**dirsrv_snmp_t**

Note: **semanage permissive -a dirsrv_snmp_t**

can be used to make the process type dirsrv_snmp_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dirsrv_snmp policy is very flexible allowing users to setup their dirsrv_snmp processes in as secure a method as possible.

The following file types are defined for dirsrv_snmp:

**dirsrv_snmp_exec_t**

- Set files with the dirsrv_snmp_exec_t type, if you want to transition an executable to the dirsrv_snmp_t domain.

**dirsrv_snmp_var_log_t**

- Set files with the dirsrv_snmp_var_log_t type, if you want to treat the data as dirsrv snmp var log data, usually stored under the /var/log directory.

**dirsrv_snmp_var_run_t**

- Set files with the dirsrv_snmp_var_run_t type, if you want to store the dirsrv snmp files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dirsrv_snmp_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dirsrv_snmp_var_log_t**

/var/log/dirsrv/ldap-agent.log.*

**dirsrv_snmp_var_run_t**

/var/run/ldap-agent.pid

**dirsrv_tmpfs_t**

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

**snmpd_var_lib_t**

/var/agentx(/.*)?

/var/net-snmp(/.*)

/var/lib/snmp(/.*)?

/var/lib/net-snmp(/.*)?

/usr/share/snmp/mibs/.index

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dirsrv_snmp** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[dirsrv_selinux](https://linux.die.net/man/8/dirsrv_selinux)** (8), **[dirsrv_selinux](https://linux.die.net/man/8/dirsrv_selinux)** (8), **[dirsrvadmin_selinux](https://linux.die.net/man/8/dirsrvadmin_selinux)** (8), **[dirsrvadmin_unconfined_script_selinux](https://linux.die.net/man/8/dirsrvadmin_unconfined_script_selinux)** (8)
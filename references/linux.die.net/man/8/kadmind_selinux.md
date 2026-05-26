---
title: kadmind_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/kadmind_selinux"
---

# kadmind_selinux(8) - Linux man page

## Name

kadmind_selinux - Security Enhanced Linux Policy for the kadmind processes

## Description

Security-Enhanced Linux secures the kadmind processes via flexible mandatory access control.

The kadmind processes execute with the kadmind_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep kadmind_t**

## Entrypoints

The kadmind_t SELinux type can be entered via the "kadmind_exec_t" file type. The default entrypoint paths for the kadmind_t domain are the following:"

/usr/(local/)?(kerberos/)?sbin/kadmind, /usr/kerberos/sbin/kadmin.local

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux kadmind policy is very flexible allowing users to setup their kadmind processes in as secure a method as possible.

The following process types are defined for kadmind:

**kadmind_t**

Note: **semanage permissive -a kadmind_t**

can be used to make the process type kadmind_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux kadmind policy is very flexible allowing users to setup their kadmind processes in as secure a method as possible.

The following file types are defined for kadmind:

**kadmind_exec_t**

- Set files with the kadmind_exec_t type, if you want to transition an executable to the kadmind_t domain.

**kadmind_log_t**

- Set files with the kadmind_log_t type, if you want to treat the data as kadmind log data, usually stored under the /var/log directory.

**kadmind_tmp_t**

- Set files with the kadmind_tmp_t type, if you want to store kadmind temporary files in the /tmp directories.

**kadmind_var_run_t**

- Set files with the kadmind_var_run_t type, if you want to store the kadmind files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type kadmind_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**anon_inodefs_t**

**initrc_tmp_t**

**kadmind_log_t**

/var/log/ **kadmin** (d)?.log.*

**kadmind_tmp_t**

**kadmind_var_run_t**

**krb5kdc_conf_t**

/etc/krb5kdc(/.*)?

/var/kerberos/krb5kdc(/.*)?

/usr/local/var/krb5kdc(/.*)?

**krb5kdc_lock_t**

/var/kerberos/krb5kdc/principal.*.ok

/var/kerberos/krb5kdc/from_master.*

**krb5kdc_principal_t**

/etc/krb5kdc/principal.*

/var/kerberos/krb5kdc/principal.*

/usr/local/var/krb5kdc/principal.*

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[kadmind](https://linux.die.net/man/8/kadmind)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
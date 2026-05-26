---
title: swat_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/swat_selinux"
---

# swat_selinux(8) - Linux man page

## Name

swat_selinux - Security Enhanced Linux Policy for the swat processes

## Description

Security-Enhanced Linux secures the swat processes via flexible mandatory access control.

The swat processes execute with the swat_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep swat_t**

## Entrypoints

The swat_t SELinux type can be entered via the "swat_exec_t" file type. The default entrypoint paths for the swat_t domain are the following:"

/usr/sbin/swat

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux swat policy is very flexible allowing users to setup their swat processes in as secure a method as possible.

The following process types are defined for swat:

**swat_t**

Note: **semanage permissive -a swat_t**

can be used to make the process type swat_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux swat policy is very flexible allowing users to setup their swat processes in as secure a method as possible.

The following file types are defined for swat:

**swat_exec_t**

- Set files with the swat_exec_t type, if you want to transition an executable to the swat_t domain.

**swat_tmp_t**

- Set files with the swat_tmp_t type, if you want to store swat temporary files in the /tmp directories.

**swat_var_run_t**

- Set files with the swat_var_run_t type, if you want to store the swat files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux swat policy is very flexible allowing users to setup their swat processes in as secure a method as possible.

The following port types are defined for swat:

**swat_port_t**
Default Defined Ports:
: tcp 901

## Managed Files

The SELinux process type swat_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**samba_etc_t**

/etc/samba(/.*)?

**samba_log_t**

/var/log/samba(/.*)?

**samba_secrets_t**

/etc/samba/smbpasswd

/etc/samba/passdb.tdb

/etc/samba/MACHINE.SID

/etc/samba/secrets.tdb

**samba_var_t**

/var/lib/samba(/.*)?

/var/cache/samba(/.*)?

/var/spool/samba(/.*)?

/var/nmbd/unexpected(/.*)?

**swat_tmp_t**

**swat_var_run_t**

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[swat](https://linux.die.net/man/8/swat)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
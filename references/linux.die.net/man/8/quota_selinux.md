---
title: quota_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/quota_selinux"
---

# quota_selinux(8) - Linux man page

## Name

quota_selinux - Security Enhanced Linux Policy for the quota processes

## Description

Security-Enhanced Linux secures the quota processes via flexible mandatory access control.

The quota processes execute with the quota_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep quota_t**

## Entrypoints

The quota_t SELinux type can be entered via the "quota_exec_t" file type. The default entrypoint paths for the quota_t domain are the following:"

/sbin/quota(check|on), /usr/sbin/convertquota

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux quota policy is very flexible allowing users to setup their quota processes in as secure a method as possible.

The following process types are defined for quota:

**quota_t, quota_nld_t**

Note: **semanage permissive -a quota_t**

can be used to make the process type quota_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux quota policy is very flexible allowing users to setup their quota processes in as secure a method as possible.

The following file types are defined for quota:

**quota_db_t**

- Set files with the quota_db_t type, if you want to treat the files as quota database content.

**quota_exec_t**

- Set files with the quota_exec_t type, if you want to transition an executable to the quota_t domain.

**quota_flag_t**

- Set files with the quota_flag_t type, if you want to treat the files as quota flag data.

**quota_nld_exec_t**

- Set files with the quota_nld_exec_t type, if you want to transition an executable to the quota_nld_t domain.

**quota_nld_var_run_t**

- Set files with the quota_nld_var_run_t type, if you want to store the quota nld files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type quota_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**noxattrfs**

all files on file systems which do not support extended attributes

**quota_db_t**

/a?quota.(user|group)

/var/a?quota.(user|group)

/etc/a?quota.(user|group)

/boot/a?quota.(user|group)

/var/spool/(.*/)?a?quota.(user|group)

/var/lib/openshift/a?quota.(user|group)

/var/lib/stickshift/a?quota.(user|group)

/home/a?quota.(user|group)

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[quota](https://linux.die.net/man/8/quota)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[quota_nld_selinux](https://linux.die.net/man/8/quota_nld_selinux)** (8)
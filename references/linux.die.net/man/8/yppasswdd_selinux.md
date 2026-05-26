---
title: yppasswdd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/yppasswdd_selinux"
---

# yppasswdd_selinux(8) - Linux man page

## Name

yppasswdd_selinux - Security Enhanced Linux Policy for the yppasswdd processes

## Description

Security-Enhanced Linux secures the yppasswdd processes via flexible mandatory access control.

The yppasswdd processes execute with the yppasswdd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep yppasswdd_t**

## Entrypoints

The yppasswdd_t SELinux type can be entered via the "yppasswdd_exec_t" file type. The default entrypoint paths for the yppasswdd_t domain are the following:"

/usr/sbin/rpc.yppasswdd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux yppasswdd policy is very flexible allowing users to setup their yppasswdd processes in as secure a method as possible.

The following process types are defined for yppasswdd:

**yppasswdd_t**

Note: **semanage permissive -a yppasswdd_t**

can be used to make the process type yppasswdd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux yppasswdd policy is very flexible allowing users to setup their yppasswdd processes in as secure a method as possible.

The following file types are defined for yppasswdd:

**yppasswdd_exec_t**

- Set files with the yppasswdd_exec_t type, if you want to transition an executable to the yppasswdd_t domain.

**yppasswdd_var_run_t**

- Set files with the yppasswdd_var_run_t type, if you want to store the yppasswdd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type yppasswdd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**shadow_t**

/etc/shadow.*

/etc/gshadow.*

/var/db/shadow.*

/etc/passwd.adjunct.*

/etc/.pwd.lock

/etc/group.lock

/etc/passwd.lock

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**var_yp_t**

/var/yp(/.*)?

**yppasswdd_var_run_t**

/var/run/yppass.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[yppasswdd](https://linux.die.net/man/8/yppasswdd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: pcscd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/pcscd_selinux"
---

# pcscd_selinux(8) - Linux man page

## Name

pcscd_selinux - Security Enhanced Linux Policy for the pcscd processes

## Description

Security-Enhanced Linux secures the pcscd processes via flexible mandatory access control.

The pcscd processes execute with the pcscd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep pcscd_t**

## Entrypoints

The pcscd_t SELinux type can be entered via the "pcscd_exec_t" file type. The default entrypoint paths for the pcscd_t domain are the following:"

/usr/sbin/pcscd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux pcscd policy is very flexible allowing users to setup their pcscd processes in as secure a method as possible.

The following process types are defined for pcscd:

**pcscd_t**

Note: **semanage permissive -a pcscd_t**

can be used to make the process type pcscd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux pcscd policy is very flexible allowing users to setup their pcscd processes in as secure a method as possible.

The following file types are defined for pcscd:

**pcscd_exec_t**

- Set files with the pcscd_exec_t type, if you want to transition an executable to the pcscd_t domain.

**pcscd_var_run_t**

- Set files with the pcscd_var_run_t type, if you want to store the pcscd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type pcscd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**root_t**

/

/initrd

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**usbfs_t**

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[pcscd](https://linux.die.net/man/8/pcscd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
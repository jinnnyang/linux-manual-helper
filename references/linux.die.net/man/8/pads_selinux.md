---
title: pads_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/pads_selinux"
---

# pads_selinux(8) - Linux man page

## Name

pads_selinux - Security Enhanced Linux Policy for the pads processes

## Description

Security-Enhanced Linux secures the pads processes via flexible mandatory access control.

The pads processes execute with the pads_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep pads_t**

## Entrypoints

The pads_t SELinux type can be entered via the "pads_exec_t" file type. The default entrypoint paths for the pads_t domain are the following:"

/usr/bin/pads

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux pads policy is very flexible allowing users to setup their pads processes in as secure a method as possible.

The following process types are defined for pads:

**pads_t**

Note: **semanage permissive -a pads_t**

can be used to make the process type pads_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux pads policy is very flexible allowing users to setup their pads processes in as secure a method as possible.

The following file types are defined for pads:

**pads_config_t**

- Set files with the pads_config_t type, if you want to treat the files as pads configuration data, usually stored under the /etc directory.

**pads_exec_t**

- Set files with the pads_exec_t type, if you want to transition an executable to the pads_t domain.

**pads_initrc_exec_t**

- Set files with the pads_initrc_exec_t type, if you want to transition an executable to the pads_initrc_t domain.

**pads_var_run_t**

- Set files with the pads_var_run_t type, if you want to store the pads files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type pads_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**pads_config_t**

/etc/pads.conf

/etc/pads-assets.csv

/etc/pads-ether-codes

/etc/pads-signature-list

**pads_var_run_t**

/var/run/pads.pid

**prelude_spool_t**

/var/spool/prelude(/.*)?

/var/spool/prelude-manager(/.*)?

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **pads** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
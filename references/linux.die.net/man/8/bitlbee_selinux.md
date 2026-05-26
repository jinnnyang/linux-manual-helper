---
title: bitlbee_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/bitlbee_selinux"
---

# bitlbee_selinux(8) - Linux man page

## Name

bitlbee_selinux - Security Enhanced Linux Policy for the bitlbee processes

## Description

Security-Enhanced Linux secures the bitlbee processes via flexible mandatory access control.

The bitlbee processes execute with the bitlbee_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep bitlbee_t**

## Entrypoints

The bitlbee_t SELinux type can be entered via the "bitlbee_exec_t" file type. The default entrypoint paths for the bitlbee_t domain are the following:"

/usr/sbin/bitlbee

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux bitlbee policy is very flexible allowing users to setup their bitlbee processes in as secure a method as possible.

The following process types are defined for bitlbee:

**bitlbee_t**

Note: **semanage permissive -a bitlbee_t**

can be used to make the process type bitlbee_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux bitlbee policy is very flexible allowing users to setup their bitlbee processes in as secure a method as possible.

The following file types are defined for bitlbee:

**bitlbee_conf_t**

- Set files with the bitlbee_conf_t type, if you want to treat the files as bitlbee configuration data, usually stored under the /etc directory.

**bitlbee_exec_t**

- Set files with the bitlbee_exec_t type, if you want to transition an executable to the bitlbee_t domain.

**bitlbee_initrc_exec_t**

- Set files with the bitlbee_initrc_exec_t type, if you want to transition an executable to the bitlbee_initrc_t domain.

**bitlbee_tmp_t**

- Set files with the bitlbee_tmp_t type, if you want to store bitlbee temporary files in the /tmp directories.

**bitlbee_var_t**

- Set files with the bitlbee_var_t type, if you want to store the bit files under the /var directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type bitlbee_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**bitlbee_tmp_t**

**bitlbee_var_t**

/var/lib/bitlbee(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[bitlbee](https://linux.die.net/man/8/bitlbee)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
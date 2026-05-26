---
title: soundd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/soundd_selinux"
---

# soundd_selinux(8) - Linux man page

## Name

soundd_selinux - Security Enhanced Linux Policy for the soundd processes

## Description

Security-Enhanced Linux secures the soundd processes via flexible mandatory access control.

The soundd processes execute with the soundd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep soundd_t**

## Entrypoints

The soundd_t SELinux type can be entered via the "soundd_exec_t" file type. The default entrypoint paths for the soundd_t domain are the following:"

/usr/bin/nasd, /usr/sbin/yiff, /usr/bin/gpe-soundserver

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux soundd policy is very flexible allowing users to setup their soundd processes in as secure a method as possible.

The following process types are defined for soundd:

**soundd_t**

Note: **semanage permissive -a soundd_t**

can be used to make the process type soundd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux soundd policy is very flexible allowing users to setup their soundd processes in as secure a method as possible.

The following file types are defined for soundd:

**soundd_etc_t**

- Set files with the soundd_etc_t type, if you want to store soundd files in the /etc directories.

**soundd_exec_t**

- Set files with the soundd_exec_t type, if you want to transition an executable to the soundd_t domain.

**soundd_initrc_exec_t**

- Set files with the soundd_initrc_exec_t type, if you want to transition an executable to the soundd_initrc_t domain.

**soundd_state_t**

- Set files with the soundd_state_t type, if you want to treat the files as soundd state data.

**soundd_tmp_t**

- Set files with the soundd_tmp_t type, if you want to store soundd temporary files in the /tmp directories.

**soundd_tmpfs_t**

- Set files with the soundd_tmpfs_t type, if you want to store soundd files on a tmpfs file system.

**soundd_var_run_t**

- Set files with the soundd_var_run_t type, if you want to store the soundd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux soundd policy is very flexible allowing users to setup their soundd processes in as secure a method as possible.

The following port types are defined for soundd:

**soundd_port_t**
Default Defined Ports:
: tcp 8000,9433,16001

## Managed Files

The SELinux process type soundd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**soundd_state_t**

/var/state/yiff(/.*)?

**soundd_tmp_t**

**soundd_tmpfs_t**

**soundd_var_run_t**

/var/run/nasd(/.*)?

/var/run/yiff-[0-9]+.pid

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **soundd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: sandbox_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/sandbox_selinux"
---

# sandbox_selinux(8) - Linux man page

## Name

sandbox_selinux - Security Enhanced Linux Policy for the sandbox processes

## Description

Security-Enhanced Linux secures the sandbox processes via flexible mandatory access control.

The sandbox processes execute with the sandbox_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep sandbox_t**

## Entrypoints

The sandbox_t SELinux type can be entered via the "file_type" file type. The default entrypoint paths for the sandbox_t domain are the following:"

all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux sandbox policy is very flexible allowing users to setup their sandbox processes in as secure a method as possible.

The following process types are defined for sandbox:

**sandbox_x_client_t, sandbox_net_client_t, sandbox_xserver_t, sandbox_x_t, sandbox_web_client_t, sandbox_min_t, sandbox_net_t, sandbox_web_t, sandbox_min_client_t, sandbox_t**

Note: **semanage permissive -a sandbox_t**

can be used to make the process type sandbox_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux sandbox policy is very flexible allowing users to setup their sandbox processes in as secure a method as possible.

The following file types are defined for sandbox:

**sandbox_devpts_t**

- Set files with the sandbox_devpts_t type, if you want to treat the files as sandbox devpts data.

**sandbox_exec_t**

- Set files with the sandbox_exec_t type, if you want to transition an executable to the sandbox_t domain.

**sandbox_file_t**

- Set files with the sandbox_file_t type, if you want to treat the files as sandbox content.

**sandbox_min_client_tmpfs_t**

- Set files with the sandbox_min_client_tmpfs_t type, if you want to store sandbox min client files on a tmpfs file system.

**sandbox_net_client_tmpfs_t**

- Set files with the sandbox_net_client_tmpfs_t type, if you want to store sandbox net client files on a tmpfs file system.

**sandbox_web_client_tmpfs_t**

- Set files with the sandbox_web_client_tmpfs_t type, if you want to store sandbox web client files on a tmpfs file system.

**sandbox_x_client_tmpfs_t**

- Set files with the sandbox_x_client_tmpfs_t type, if you want to store sandbox x client files on a tmpfs file system.

**sandbox_xserver_tmpfs_t**

- Set files with the sandbox_xserver_tmpfs_t type, if you want to store sandbox xserver files on a tmpfs file system.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type sandbox_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**sandbox_file_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[sandbox](https://linux.die.net/man/8/sandbox)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
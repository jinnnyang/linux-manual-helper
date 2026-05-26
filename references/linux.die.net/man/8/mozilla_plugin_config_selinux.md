---
title: mozilla_plugin_config_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mozilla_plugin_config_selinux"
---

# mozilla_plugin_config_selinux(8) - Linux man page

## Name

mozilla_plugin_config_selinux - Security Enhanced Linux Policy for the mozilla_plugin_config processes

## Description

Security-Enhanced Linux secures the mozilla_plugin_config processes via flexible mandatory access control.

The mozilla_plugin_config processes execute with the mozilla_plugin_config_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mozilla_plugin_config_t**

## Entrypoints

The mozilla_plugin_config_t SELinux type can be entered via the "mozilla_plugin_config_exec_t" file type. The default entrypoint paths for the mozilla_plugin_config_t domain are the following:"

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mozilla_plugin_config policy is very flexible allowing users to setup their mozilla_plugin_config processes in as secure a method as possible.

The following process types are defined for mozilla_plugin_config:

**mozilla_plugin_config_t**

Note: **semanage permissive -a mozilla_plugin_config_t**

can be used to make the process type mozilla_plugin_config_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mozilla_plugin_config policy is very flexible allowing users to setup their mozilla_plugin_config processes in as secure a method as possible.

The following file types are defined for mozilla_plugin_config:

**mozilla_plugin_config_exec_t**

- Set files with the mozilla_plugin_config_exec_t type, if you want to transition an executable to the mozilla_plugin_config_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type mozilla_plugin_config_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**mozilla_home_t**

/home/[^/]*/.java(/.*)?

/home/[^/]*/.galeon(/.*)?

/home/[^/]*/.mozilla(/.*)?

/home/[^/]*/.phoenix(/.*)?

/home/[^/]*/.netscape(/.*)?

/home/[^/]*/.thunderbird(/.*)?

**mozilla_plugin_rw_t**

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_fonts_cache_t**

/home/[^/]*/.fonts/auto(/.*)?

/home/[^/]*/.fontconfig(/.*)?

/home/[^/]*/.fonts.cache-.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mozilla_plugin_config** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[mozilla_selinux](https://linux.die.net/man/8/mozilla_selinux)** (8), **[mozilla_selinux](https://linux.die.net/man/8/mozilla_selinux)** (8), **[mozilla_plugin_selinux](https://linux.die.net/man/8/mozilla_plugin_selinux)** (8), **[mozilla_plugin_selinux](https://linux.die.net/man/8/mozilla_plugin_selinux)** (8)
---
title: munin_system_plugin_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/munin_system_plugin_selinux"
---

# munin_system_plugin_selinux(8) - Linux man page

## Name

munin_system_plugin_selinux - Security Enhanced Linux Policy for the munin_system_plugin processes

## Description

Security-Enhanced Linux secures the munin_system_plugin processes via flexible mandatory access control.

The munin_system_plugin processes execute with the munin_system_plugin_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep munin_system_plugin_t**

## Entrypoints

The munin_system_plugin_t SELinux type can be entered via the "munin_system_plugin_exec_t" file type. The default entrypoint paths for the munin_system_plugin_t domain are the following:"

/usr/share/munin/plugins/cpu.*, /usr/share/munin/plugins/if_.*, /usr/share/munin/plugins/nfs.*, /usr/share/munin/plugins/munin_*, /usr/share/munin/plugins/iostat.*, /usr/share/munin/plugins/yum, /usr/share/munin/plugins/acpi, /usr/share/munin/plugins/load, /usr/share/munin/plugins/swap, /usr/share/munin/plugins/forks, /usr/share/munin/plugins/users, /usr/share/munin/plugins/memory, /usr/share/munin/plugins/uptime, /usr/share/munin/plugins/netstat, /usr/share/munin/plugins/threads, /usr/share/munin/plugins/unbound, /usr/share/munin/plugins/irqstats, /usr/share/munin/plugins/proc_pri, /usr/share/munin/plugins/processes, /usr/share/munin/plugins/interrupts, /usr/share/munin/plugins/open_files

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux munin_system_plugin policy is very flexible allowing users to setup their munin_system_plugin processes in as secure a method as possible.

The following process types are defined for munin_system_plugin:

**munin_system_plugin_t**

Note: **semanage permissive -a munin_system_plugin_t**

can be used to make the process type munin_system_plugin_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux munin_system_plugin policy is very flexible allowing users to setup their munin_system_plugin processes in as secure a method as possible.

The following file types are defined for munin_system_plugin:

**munin_system_plugin_exec_t**

- Set files with the munin_system_plugin_exec_t type, if you want to transition an executable to the munin_system_plugin_t domain.

**munin_system_plugin_tmp_t**

- Set files with the munin_system_plugin_tmp_t type, if you want to store munin system plugin temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type munin_system_plugin_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**munin_plugin_state_t**

/var/lib/munin/plugin-state(/.*)?

**munin_system_plugin_tmp_t**

**munin_var_lib_t**

/var/lib/munin(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **munin_system_plugin** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[munin_selinux](https://linux.die.net/man/8/munin_selinux)** (8), **[munin_selinux](https://linux.die.net/man/8/munin_selinux)** (8), **[munin_disk_plugin_selinux](https://linux.die.net/man/8/munin_disk_plugin_selinux)** (8), **[munin_mail_plugin_selinux](https://linux.die.net/man/8/munin_mail_plugin_selinux)** (8), **[munin_selinux_plugin_selinux](https://linux.die.net/man/8/munin_selinux_plugin_selinux)** (8), **[munin_services_plugin_selinux](https://linux.die.net/man/8/munin_services_plugin_selinux)** (8), **[munin_unconfined_plugin_selinux](https://linux.die.net/man/8/munin_unconfined_plugin_selinux)** (8)
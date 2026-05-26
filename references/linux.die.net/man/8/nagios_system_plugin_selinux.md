---
title: nagios_system_plugin_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nagios_system_plugin_selinux"
---

# nagios_system_plugin_selinux(8) - Linux man page

## Name

nagios_system_plugin_selinux - Security Enhanced Linux Policy for the nagios_system_plugin processes

## Description

Security-Enhanced Linux secures the nagios_system_plugin processes via flexible mandatory access control.

The nagios_system_plugin processes execute with the nagios_system_plugin_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nagios_system_plugin_t**

## Entrypoints

The nagios_system_plugin_t SELinux type can be entered via the "nagios_system_plugin_exec_t" file type. The default entrypoint paths for the nagios_system_plugin_t domain are the following:"

/usr/ **lib** (64)?/nagios/plugins/check_log, /usr/ **lib** (64)?/nagios/plugins/check_load, /usr/ **lib** (64)?/nagios/plugins/check_mrtg, /usr/ **lib** (64)?/nagios/plugins/check_swap, /usr/ **lib** (64)?/nagios/plugins/check_wave, /usr/ **lib** (64)?/nagios/plugins/check_procs, /usr/ **lib** (64)?/nagios/plugins/check_users, /usr/ **lib** (64)?/nagios/plugins/check_flexlm, /usr/ **lib** (64)?/nagios/plugins/check_nagios, /usr/ **lib** (64)?/nagios/plugins/check_nwstat, /usr/ **lib** (64)?/nagios/plugins/check_overcr, /usr/ **lib** (64)?/nagios/plugins/check_sensors, /usr/ **lib** (64)?/nagios/plugins/check_ifstatus, /usr/ **lib** (64)?/nagios/plugins/check_mrtgtraf, /usr/ **lib** (64)?/nagios/plugins/check_ifoperstatus

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nagios_system_plugin policy is very flexible allowing users to setup their nagios_system_plugin processes in as secure a method as possible.

The following process types are defined for nagios_system_plugin:

**nagios_system_plugin_t**

Note: **semanage permissive -a nagios_system_plugin_t**

can be used to make the process type nagios_system_plugin_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nagios_system_plugin policy is very flexible allowing users to setup their nagios_system_plugin processes in as secure a method as possible.

The following file types are defined for nagios_system_plugin:

**nagios_system_plugin_exec_t**

- Set files with the nagios_system_plugin_exec_t type, if you want to transition an executable to the nagios_system_plugin_t domain.

**nagios_system_plugin_tmp_t**

- Set files with the nagios_system_plugin_tmp_t type, if you want to store nagios system plugin temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type nagios_system_plugin_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**nagios_eventhandler_plugin_tmp_t**

**nagios_system_plugin_tmp_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **nagios_system_plugin** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[nagios_selinux](https://linux.die.net/man/8/nagios_selinux)** (8), **[nagios_selinux](https://linux.die.net/man/8/nagios_selinux)** (8), **[nagios_admin_plugin_selinux](https://linux.die.net/man/8/nagios_admin_plugin_selinux)** (8), **[nagios_checkdisk_plugin_selinux](https://linux.die.net/man/8/nagios_checkdisk_plugin_selinux)** (8), **[nagios_eventhandler_plugin_selinux](https://linux.die.net/man/8/nagios_eventhandler_plugin_selinux)** (8), **[nagios_mail_plugin_selinux](https://linux.die.net/man/8/nagios_mail_plugin_selinux)** (8), **[nagios_services_plugin_selinux](https://linux.die.net/man/8/nagios_services_plugin_selinux)** (8), **[nagios_unconfined_plugin_selinux](https://linux.die.net/man/8/nagios_unconfined_plugin_selinux)** (8)
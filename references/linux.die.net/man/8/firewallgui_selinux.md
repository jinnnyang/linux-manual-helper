---
title: firewallgui_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/firewallgui_selinux"
---

# firewallgui_selinux(8) - Linux man page

## Name

firewallgui_selinux - Security Enhanced Linux Policy for the firewallgui processes

## Description

Security-Enhanced Linux secures the firewallgui processes via flexible mandatory access control.

The firewallgui processes execute with the firewallgui_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep firewallgui_t**

## Entrypoints

The firewallgui_t SELinux type can be entered via the "firewallgui_exec_t" file type. The default entrypoint paths for the firewallgui_t domain are the following:"

/usr/share/system-config-firewall/system-config-firewall-mechanism.py

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux firewallgui policy is very flexible allowing users to setup their firewallgui processes in as secure a method as possible.

The following process types are defined for firewallgui:

**firewallgui_t**

Note: **semanage permissive -a firewallgui_t**

can be used to make the process type firewallgui_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux firewallgui policy is very flexible allowing users to setup their firewallgui processes in as secure a method as possible.

The following file types are defined for firewallgui:

**firewallgui_exec_t**

- Set files with the firewallgui_exec_t type, if you want to transition an executable to the firewallgui_t domain.

**firewallgui_tmp_t**

- Set files with the firewallgui_tmp_t type, if you want to store firewallgui temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type firewallgui_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**firewallgui_tmp_t**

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

**system_conf_t**

/etc/sysctl.conf(.old)?

/etc/sysconfig/ip6?tables.*

/etc/sysconfig/ipvsadm.*

/etc/sysconfig/ebtables.*

/etc/sysconfig/system-config-firewall.*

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **firewallgui** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
---
title: munin_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/munin_selinux"
---

# munin_selinux(8) - Linux man page

## Name

munin_selinux - Security Enhanced Linux Policy for the munin processes

## Description

Security-Enhanced Linux secures the munin processes via flexible mandatory access control.

The munin processes execute with the munin_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep munin_t**

## Entrypoints

The munin_t SELinux type can be entered via the "munin_exec_t" file type. The default entrypoint paths for the munin_t domain are the following:"

/usr/bin/munin-.*, /usr/sbin/munin-.*, /usr/share/munin/munin-.*

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux munin policy is very flexible allowing users to setup their munin processes in as secure a method as possible.

The following process types are defined for munin:

**munin_mail_plugin_t, munin_disk_plugin_t, munin_services_plugin_t, munin_selinux_plugin_t, munin_system_plugin_t, munin_unconfined_plugin_t, munin_t**

Note: **semanage permissive -a munin_t**

can be used to make the process type munin_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux munin policy is very flexible allowing users to setup their munin processes in as secure a method as possible.

The following file types are defined for munin:

**munin_disk_plugin_exec_t**

- Set files with the munin_disk_plugin_exec_t type, if you want to transition an executable to the munin_disk_plugin_t domain.

**munin_disk_plugin_tmp_t**

- Set files with the munin_disk_plugin_tmp_t type, if you want to store munin disk plugin temporary files in the /tmp directories.

**munin_etc_t**

- Set files with the munin_etc_t type, if you want to store munin files in the /etc directories.

**munin_exec_t**

- Set files with the munin_exec_t type, if you want to transition an executable to the munin_t domain.

**munin_initrc_exec_t**

- Set files with the munin_initrc_exec_t type, if you want to transition an executable to the munin_initrc_t domain.

**munin_log_t**

- Set files with the munin_log_t type, if you want to treat the data as munin log data, usually stored under the /var/log directory.

**munin_mail_plugin_exec_t**

- Set files with the munin_mail_plugin_exec_t type, if you want to transition an executable to the munin_mail_plugin_t domain.

**munin_mail_plugin_tmp_t**

- Set files with the munin_mail_plugin_tmp_t type, if you want to store munin mail plugin temporary files in the /tmp directories.

**munin_plugin_state_t**

- Set files with the munin_plugin_state_t type, if you want to treat the files as munin plugin state data.

**munin_selinux_plugin_exec_t**

- Set files with the munin_selinux_plugin_exec_t type, if you want to transition an executable to the munin_selinux_plugin_t domain.

**munin_selinux_plugin_tmp_t**

- Set files with the munin_selinux_plugin_tmp_t type, if you want to store munin selinux plugin temporary files in the /tmp directories.

**munin_services_plugin_exec_t**

- Set files with the munin_services_plugin_exec_t type, if you want to transition an executable to the munin_services_plugin_t domain.

**munin_services_plugin_tmp_t**

- Set files with the munin_services_plugin_tmp_t type, if you want to store munin services plugin temporary files in the /tmp directories.

**munin_system_plugin_exec_t**

- Set files with the munin_system_plugin_exec_t type, if you want to transition an executable to the munin_system_plugin_t domain.

**munin_system_plugin_tmp_t**

- Set files with the munin_system_plugin_tmp_t type, if you want to store munin system plugin temporary files in the /tmp directories.

**munin_tmp_t**

- Set files with the munin_tmp_t type, if you want to store munin temporary files in the /tmp directories.

**munin_unconfined_plugin_exec_t**

- Set files with the munin_unconfined_plugin_exec_t type, if you want to transition an executable to the munin_unconfined_plugin_t domain.

**munin_unconfined_plugin_tmp_t**

- Set files with the munin_unconfined_plugin_tmp_t type, if you want to store munin unconfined plugin temporary files in the /tmp directories.

**munin_var_lib_t**

- Set files with the munin_var_lib_t type, if you want to store the munin files under the /var/lib directory.

**munin_var_run_t**

- Set files with the munin_var_run_t type, if you want to store the munin files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux munin policy is very flexible allowing users to setup their munin processes in as secure a method as possible.

The following port types are defined for munin:

**munin_port_t**
Default Defined Ports:
: tcp 4949 udp 4949

## Managed Files

The SELinux process type munin_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**httpd_munin_content_t**

/var/www/html/munin(/.*)?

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

**munin_log_t**

/var/log/munin.*

**munin_plugin_state_t**

/var/lib/munin/plugin-state(/.*)?

**munin_tmp_t**

**munin_var_lib_t**

/var/lib/munin(/.*)?

**munin_var_run_t**

/var/run/munin(/.*)?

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

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[munin](https://linux.die.net/man/8/munin)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[munin_disk_plugin_selinux](https://linux.die.net/man/8/munin_disk_plugin_selinux)** (8), **[munin_mail_plugin_selinux](https://linux.die.net/man/8/munin_mail_plugin_selinux)** (8), **[munin_selinux_plugin_selinux](https://linux.die.net/man/8/munin_selinux_plugin_selinux)** (8), **[munin_services_plugin_selinux](https://linux.die.net/man/8/munin_services_plugin_selinux)** (8), **[munin_system_plugin_selinux](https://linux.die.net/man/8/munin_system_plugin_selinux)** (8), **[munin_unconfined_plugin_selinux](https://linux.die.net/man/8/munin_unconfined_plugin_selinux)** (8)
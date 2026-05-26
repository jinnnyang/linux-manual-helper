---
title: piranha_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/piranha_selinux"
---

# piranha_selinux(8) - Linux man page

## Name

piranha_selinux - Security Enhanced Linux Policy for the piranha processes

## Description

SELinux Linux secures **piranha** (policy for piranha) processes via flexible mandatory access control.

## Booleans

SELinux policy is customizable based on least access required. piranha policy is extremely flexible and has several booleans that allow you to manipulate the policy and run piranha with the tightest access possible.

If you want to allow piranha-lvs domain to connect to the network using TCP, you must turn on the piranha_lvs_can_network_connect boolean.

**setsebool -P piranha_lvs_can_network_connect 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux piranha policy is very flexible allowing users to setup their piranha processes in as secure a method as possible.

The following file types are defined for piranha:

**piranha_etc_rw_t**

- Set files with the piranha_etc_rw_t type, if you want to treat the files as piranha etc read/write content.

Paths:
: /etc/piranha/lvs.cf, /etc/sysconfig/ha/lvs.cf

**piranha_fos_exec_t**

- Set files with the piranha_fos_exec_t type, if you want to transition an executable to the piranha_fos_t domain.

**piranha_fos_var_run_t**

- Set files with the piranha_fos_var_run_t type, if you want to store the piranha fos files under the /run directory.

**piranha_log_t**

- Set files with the piranha_log_t type, if you want to treat the data as piranha log data, usually stored under the /var/log directory.

**piranha_lvs_exec_t**

- Set files with the piranha_lvs_exec_t type, if you want to transition an executable to the piranha_lvs_t domain.

**piranha_lvs_var_run_t**

- Set files with the piranha_lvs_var_run_t type, if you want to store the piranha lvs files under the /run directory.

**piranha_pulse_exec_t**

- Set files with the piranha_pulse_exec_t type, if you want to transition an executable to the piranha_pulse_t domain.

**piranha_pulse_initrc_exec_t**

- Set files with the piranha_pulse_initrc_exec_t type, if you want to transition an executable to the piranha_pulse_initrc_t domain.

**piranha_pulse_var_run_t**

- Set files with the piranha_pulse_var_run_t type, if you want to store the piranha pulse files under the /run directory.

**piranha_web_conf_t**

- Set files with the piranha_web_conf_t type, if you want to treat the files as piranha web configuration data, usually stored under the /etc directory.
Paths:
: /var/lib/luci/etc(/.*)?, /var/lib/luci/cert(/.*)?

**piranha_web_data_t**

- Set files with the piranha_web_data_t type, if you want to treat the files as piranha web content.

**piranha_web_exec_t**

- Set files with the piranha_web_exec_t type, if you want to transition an executable to the piranha_web_t domain.
Paths:
: /usr/sbin/piranha_gui, /usr/bin/paster

**piranha_web_tmp_t**

- Set files with the piranha_web_tmp_t type, if you want to store piranha web temporary files in the /tmp directories.

**piranha_web_tmpfs_t**

- Set files with the piranha_web_tmpfs_t type, if you want to store piranha web files on a tmpfs file system.

**piranha_web_var_run_t**

- Set files with the piranha_web_var_run_t type, if you want to store the piranha web files under the /run directory.
Paths:
: /var/run/luci(/.*)?, /var/run/piranha-httpd.pid

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux piranha policy is very flexible allowing users to setup their piranha processes in as secure a method as possible.

The following port types are defined for piranha:

**piranha_port_t**
Default Defined Ports:
: tcp 8021

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux piranha policy is very flexible allowing users to setup their piranha processes in as secure a method as possible.

The following process types are defined for piranha:

**piranha_pulse_t, piranha_fos_t, piranha_lvs_t, piranha_web_t**

Note: **semanage permissive -a PROCESS_TYPE** can be used to make a process type permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was autogenerated by genman.py.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **piranha** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
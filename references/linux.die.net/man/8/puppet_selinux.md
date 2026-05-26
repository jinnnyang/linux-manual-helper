---
title: puppet_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/puppet_selinux"
---

# puppet_selinux(8) - Linux man page

## Name

puppet_selinux - Security Enhanced Linux Policy for the puppet processes

## Description

Security-Enhanced Linux secures the puppet processes via flexible mandatory access control.

The puppet processes execute with the puppet_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep puppet_t**

## Entrypoints

The puppet_t SELinux type can be entered via the "mtrr_device_t,puppet_exec_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the puppet_t domain are the following:"

/dev/cpu/mtrr, /usr/sbin/puppetd, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux puppet policy is very flexible allowing users to setup their puppet processes in as secure a method as possible.

The following process types are defined for puppet:

**puppet_t, puppetmaster_t**

Note: **semanage permissive -a puppet_t**

can be used to make the process type puppet_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. puppet policy is extremely flexible and has several booleans that allow you to manipulate the policy and run puppet with the tightest access possible.

If you want to allow Puppet master to use connect to mysql and postgresql database, you must turn on the puppetmaster_use_db boolean.

**setsebool -P puppetmaster_use_db 1**

If you want to allow Puppet client to manage all file types, you must turn on the puppet_manage_all_files boolean.

**setsebool -P puppet_manage_all_files 1**

If you want to allow Puppet master to use connect to mysql and postgresql database, you must turn on the puppetmaster_use_db boolean.

**setsebool -P puppetmaster_use_db 1**

If you want to allow Puppet client to manage all file types, you must turn on the puppet_manage_all_files boolean.

**setsebool -P puppet_manage_all_files 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux puppet policy is very flexible allowing users to setup their puppet processes in as secure a method as possible.

The following file types are defined for puppet:

**puppet_etc_t**

- Set files with the puppet_etc_t type, if you want to store puppet files in the /etc directories.

**puppet_exec_t**

- Set files with the puppet_exec_t type, if you want to transition an executable to the puppet_t domain.

**puppet_initrc_exec_t**

- Set files with the puppet_initrc_exec_t type, if you want to transition an executable to the puppet_initrc_t domain.

**puppet_log_t**

- Set files with the puppet_log_t type, if you want to treat the data as puppet log data, usually stored under the /var/log directory.

**puppet_tmp_t**

- Set files with the puppet_tmp_t type, if you want to store puppet temporary files in the /tmp directories.

**puppet_var_lib_t**

- Set files with the puppet_var_lib_t type, if you want to store the puppet files under the /var/lib directory.

**puppet_var_run_t**

- Set files with the puppet_var_run_t type, if you want to store the puppet files under the /run directory.

**puppetmaster_exec_t**

- Set files with the puppetmaster_exec_t type, if you want to transition an executable to the puppetmaster_t domain.

**puppetmaster_initrc_exec_t**

- Set files with the puppetmaster_initrc_exec_t type, if you want to transition an executable to the puppetmaster_initrc_t domain.

**puppetmaster_tmp_t**

- Set files with the puppetmaster_tmp_t type, if you want to store puppetmaster temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux puppet policy is very flexible allowing users to setup their puppet processes in as secure a method as possible.

The following port types are defined for puppet:

**puppet_port_t**
Default Defined Ports:
: tcp 8140

## Managed Files

The SELinux process type puppet_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[puppet](https://linux.die.net/man/8/puppet)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[puppetmaster_selinux](https://linux.die.net/man/8/puppetmaster_selinux)** (8)
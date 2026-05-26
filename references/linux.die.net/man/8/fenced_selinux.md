---
title: fenced_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/fenced_selinux"
---

# fenced_selinux(8) - Linux man page

## Name

fenced_selinux - Security Enhanced Linux Policy for the fenced processes

## Description

Security-Enhanced Linux secures the fenced processes via flexible mandatory access control.

The fenced processes execute with the fenced_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep fenced_t**

## Entrypoints

The fenced_t SELinux type can be entered via the "fenced_exec_t" file type. The default entrypoint paths for the fenced_t domain are the following:"

/usr/sbin/fenced, /usr/sbin/fence_node, /usr/sbin/fence_tool, /usr/sbin/fence_virtd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux fenced policy is very flexible allowing users to setup their fenced processes in as secure a method as possible.

The following process types are defined for fenced:

**fenced_t**

Note: **semanage permissive -a fenced_t**

can be used to make the process type fenced_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. fenced policy is extremely flexible and has several booleans that allow you to manipulate the policy and run fenced with the tightest access possible.

If you want to allow fenced domain to connect to the network using TCP, you must turn on the fenced_can_network_connect boolean.

**setsebool -P fenced_can_network_connect 1**

If you want to allow fenced domain to execute ssh, you must turn on the fenced_can_ssh boolean.

**setsebool -P fenced_can_ssh 1**

If you want to allow fenced domain to connect to the network using TCP, you must turn on the fenced_can_network_connect boolean.

**setsebool -P fenced_can_network_connect 1**

If you want to allow fenced domain to execute ssh, you must turn on the fenced_can_ssh boolean.

**setsebool -P fenced_can_ssh 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux fenced policy is very flexible allowing users to setup their fenced processes in as secure a method as possible.

The following file types are defined for fenced:

**fenced_exec_t**

- Set files with the fenced_exec_t type, if you want to transition an executable to the fenced_t domain.

**fenced_lock_t**

- Set files with the fenced_lock_t type, if you want to treat the files as fenced lock data, stored under the /var/lock directory

**fenced_tmp_t**

- Set files with the fenced_tmp_t type, if you want to store fenced temporary files in the /tmp directories.

**fenced_tmpfs_t**

- Set files with the fenced_tmpfs_t type, if you want to store fenced files on a tmpfs file system.

**fenced_var_log_t**

- Set files with the fenced_var_log_t type, if you want to treat the data as fenced var log data, usually stored under the /var/log directory.

**fenced_var_run_t**

- Set files with the fenced_var_run_t type, if you want to store the fenced files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type fenced_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**cluster_var_lib_t**

/var/lib/cluster(/.*)?

**fenced_lock_t**

/var/lock/fence_manual.lock

**fenced_tmp_t**

**fenced_tmpfs_t**

**fenced_var_log_t**

/var/log/cluster/fenced.log.*

**fenced_var_run_t**

/var/run/cluster/fence_scsi.*

/var/run/fenced.pid

/var/run/cluster/fenced_override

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

**snmpd_var_lib_t**

/var/agentx(/.*)?

/var/net-snmp(/.*)

/var/lib/snmp(/.*)?

/var/lib/net-snmp(/.*)?

/usr/share/snmp/mibs/.index

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[fenced](https://linux.die.net/man/8/fenced)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
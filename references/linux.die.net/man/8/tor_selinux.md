---
title: tor_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/tor_selinux"
---

# tor_selinux(8) - Linux man page

## Name

tor_selinux - Security Enhanced Linux Policy for the tor processes

## Description

Security-Enhanced Linux secures the tor processes via flexible mandatory access control.

The tor processes execute with the tor_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep tor_t**

## Entrypoints

The tor_t SELinux type can be entered via the "tor_exec_t" file type. The default entrypoint paths for the tor_t domain are the following:"

/usr/bin/tor, /usr/sbin/tor

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux tor policy is very flexible allowing users to setup their tor processes in as secure a method as possible.

The following process types are defined for tor:

**tor_t**

Note: **semanage permissive -a tor_t**

can be used to make the process type tor_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. tor policy is extremely flexible and has several booleans that allow you to manipulate the policy and run tor with the tightest access possible.

If you want to allow tor daemon to bind tcp sockets to all unreserved ports, you must turn on the tor_bind_all_unreserved_ports boolean.

**setsebool -P tor_bind_all_unreserved_ports 1**

If you want to allow tor daemon to bind tcp sockets to all unreserved ports, you must turn on the tor_bind_all_unreserved_ports boolean.

**setsebool -P tor_bind_all_unreserved_ports 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux tor policy is very flexible allowing users to setup their tor processes in as secure a method as possible.

The following file types are defined for tor:

**tor_etc_t**

- Set files with the tor_etc_t type, if you want to store tor files in the /etc directories.

**tor_exec_t**

- Set files with the tor_exec_t type, if you want to transition an executable to the tor_t domain.

**tor_initrc_exec_t**

- Set files with the tor_initrc_exec_t type, if you want to transition an executable to the tor_initrc_t domain.

**tor_var_lib_t**

- Set files with the tor_var_lib_t type, if you want to store the tor files under the /var/lib directory.

**tor_var_log_t**

- Set files with the tor_var_log_t type, if you want to treat the data as tor var log data, usually stored under the /var/log directory.

**tor_var_run_t**

- Set files with the tor_var_run_t type, if you want to store the tor files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux tor policy is very flexible allowing users to setup their tor processes in as secure a method as possible.

The following port types are defined for tor:

**tor_port_t**
Default Defined Ports:
: tcp 6969,9001,9030,9051

**tor_socks_port_t**
Default Defined Ports:
: tcp 9050

## Managed Files

The SELinux process type tor_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**tor_var_lib_t**

/var/lib/tor(/.*)?

/var/lib/tor-data(/.*)?

**tor_var_log_t**

/var/log/tor(/.*)?

**tor_var_run_t**

/var/run/tor(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **tor** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
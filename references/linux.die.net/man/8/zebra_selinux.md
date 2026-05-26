---
title: zebra_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/zebra_selinux"
---

# zebra_selinux(8) - Linux man page

## Name

zebra_selinux - Security Enhanced Linux Policy for the zebra processes

## Description

Security-Enhanced Linux secures the zebra processes via flexible mandatory access control.

The zebra processes execute with the zebra_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep zebra_t**

## Entrypoints

The zebra_t SELinux type can be entered via the "zebra_exec_t" file type. The default entrypoint paths for the zebra_t domain are the following:"

/usr/sbin/rip.*, /usr/sbin/ospf.*, /usr/sbin/bgpd, /usr/sbin/zebra

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux zebra policy is very flexible allowing users to setup their zebra processes in as secure a method as possible.

The following process types are defined for zebra:

**zebra_t**

Note: **semanage permissive -a zebra_t**

can be used to make the process type zebra_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. zebra policy is extremely flexible and has several booleans that allow you to manipulate the policy and run zebra with the tightest access possible.

If you want to allow zebra daemon to write it configuration files, you must turn on the allow_zebra_write_config boolean.

**setsebool -P allow_zebra_write_config 1**

If you want to allow zebra daemon to write it configuration files, you must turn on the allow_zebra_write_config boolean.

**setsebool -P allow_zebra_write_config 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux zebra policy is very flexible allowing users to setup their zebra processes in as secure a method as possible.

The following file types are defined for zebra:

**zebra_conf_t**

- Set files with the zebra_conf_t type, if you want to treat the files as zebra configuration data, usually stored under the /etc directory.

**zebra_exec_t**

- Set files with the zebra_exec_t type, if you want to transition an executable to the zebra_t domain.

**zebra_initrc_exec_t**

- Set files with the zebra_initrc_exec_t type, if you want to transition an executable to the zebra_initrc_t domain.

**zebra_log_t**

- Set files with the zebra_log_t type, if you want to treat the data as zebra log data, usually stored under the /var/log directory.

**zebra_tmp_t**

- Set files with the zebra_tmp_t type, if you want to store zebra temporary files in the /tmp directories.

**zebra_var_run_t**

- Set files with the zebra_var_run_t type, if you want to store the zebra files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux zebra policy is very flexible allowing users to setup their zebra processes in as secure a method as possible.

The following port types are defined for zebra:

**zebra_port_t**
Default Defined Ports:
: tcp 2600-2604,2606 udp 2600-2604,2606

## Managed Files

The SELinux process type zebra_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**zebra_conf_t**

/etc/zebra(/.*)?

/etc/quagga(/.*)?

**zebra_log_t**

/var/log/zebra(/.*)?

/var/log/quagga(/.*)?

**zebra_var_run_t**

/var/run/quagga(/.*)?

/var/run/.zebra

/var/run/.zserv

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[zebra](https://linux.die.net/man/8/zebra)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
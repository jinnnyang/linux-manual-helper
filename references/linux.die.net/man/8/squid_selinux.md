---
title: squid_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/squid_selinux"
---

# squid_selinux(8) - Linux man page

## Name

squid_selinux - Security Enhanced Linux Policy for the squid processes

## Description

Security-Enhanced Linux secures the squid processes via flexible mandatory access control.

The squid processes execute with the squid_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep squid_t**

## Entrypoints

The squid_t SELinux type can be entered via the "squid_exec_t" file type. The default entrypoint paths for the squid_t domain are the following:"

/usr/sbin/squid

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux squid policy is very flexible allowing users to setup their squid processes in as secure a method as possible.

The following process types are defined for squid:

**squid_t**

Note: **semanage permissive -a squid_t**

can be used to make the process type squid_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. squid policy is extremely flexible and has several booleans that allow you to manipulate the policy and run squid with the tightest access possible.

If you want to allow squid to connect to all ports, not just HTTP, FTP, and Gopher ports, you must turn on the squid_connect_any boolean.

**setsebool -P squid_connect_any 1**

If you want to allow squid to run as a transparent proxy (TPROXY), you must turn on the squid_use_tproxy boolean.

**setsebool -P squid_use_tproxy 1**

If you want to allow squid to connect to all ports, not just HTTP, FTP, and Gopher ports, you must turn on the squid_connect_any boolean.

**setsebool -P squid_connect_any 1**

If you want to allow squid to run as a transparent proxy (TPROXY), you must turn on the squid_use_tproxy boolean.

**setsebool -P squid_use_tproxy 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux squid policy is very flexible allowing users to setup their squid processes in as secure a method as possible.

The following file types are defined for squid:

**squid_cache_t**

- Set files with the squid_cache_t type, if you want to store the files under the /var/cache directory.

**squid_conf_t**

- Set files with the squid_conf_t type, if you want to treat the files as squid configuration data, usually stored under the /etc directory.

**squid_exec_t**

- Set files with the squid_exec_t type, if you want to transition an executable to the squid_t domain.

**squid_initrc_exec_t**

- Set files with the squid_initrc_exec_t type, if you want to transition an executable to the squid_initrc_t domain.

**squid_log_t**

- Set files with the squid_log_t type, if you want to treat the data as squid log data, usually stored under the /var/log directory.

**squid_var_run_t**

- Set files with the squid_var_run_t type, if you want to store the squid files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux squid policy is very flexible allowing users to setup their squid processes in as secure a method as possible.

The following port types are defined for squid:

**squid_port_t**
Default Defined Ports:
: tcp 3401,4827 udp 3401,4827

## Managed Files

The SELinux process type squid_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**root_t**

/

/initrd

**security_t**

**squid_cache_t**

/var/squidGuard(/.*)?

/var/cache/squid(/.*)?

/var/spool/squid(/.*)?

**squid_log_t**

/var/log/squid(/.*)?

/var/log/squidGuard(/.*)?

**squid_var_run_t**

/var/run/squid.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**tmpfs_t**

/dev/shm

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[squid](https://linux.die.net/man/8/squid)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
---
title: ping_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ping_selinux"
---

# ping_selinux(8) - Linux man page

## Name

ping_selinux - Security Enhanced Linux Policy for the ping processes

## Description

Security-Enhanced Linux secures the ping processes via flexible mandatory access control.

The ping processes execute with the ping_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ping_t**

## Entrypoints

The ping_t SELinux type can be entered via the "ping_exec_t" file type. The default entrypoint paths for the ping_t domain are the following:"

/bin/ping.*, /usr/sbin/fping.*, /usr/sbin/hping2, /usr/sbin/send_arp

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ping policy is very flexible allowing users to setup their ping processes in as secure a method as possible.

The following process types are defined for ping:

**ping_t, pingd_t**

Note: **semanage permissive -a ping_t**

can be used to make the process type ping_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. ping policy is extremely flexible and has several booleans that allow you to manipulate the policy and run ping with the tightest access possible.

If you want to control users use of ping and traceroute, you must turn on the user_ping boolean.

**setsebool -P user_ping 1**

If you want to control users use of ping and traceroute, you must turn on the user_ping boolean.

**setsebool -P user_ping 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ping policy is very flexible allowing users to setup their ping processes in as secure a method as possible.

The following file types are defined for ping:

**ping_exec_t**

- Set files with the ping_exec_t type, if you want to transition an executable to the ping_t domain.

**pingd_etc_t**

- Set files with the pingd_etc_t type, if you want to store pingd files in the /etc directories.

**pingd_exec_t**

- Set files with the pingd_exec_t type, if you want to transition an executable to the pingd_t domain.

**pingd_initrc_exec_t**

- Set files with the pingd_initrc_exec_t type, if you want to transition an executable to the pingd_initrc_t domain.

**pingd_modules_t**

- Set files with the pingd_modules_t type, if you want to treat the files as pingd modules.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux ping policy is very flexible allowing users to setup their ping processes in as secure a method as possible.

The following port types are defined for ping:

**pingd_port_t**
Default Defined Ports:
: tcp 9125

## Managed Files

The SELinux process type ping_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[ping](https://linux.die.net/man/8/ping)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[pingd_selinux](https://linux.die.net/man/8/pingd_selinux)** (8)
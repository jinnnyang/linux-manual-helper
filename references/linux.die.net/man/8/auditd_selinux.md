---
title: auditd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/auditd_selinux"
---

# auditd_selinux(8) - Linux man page

## Name

auditd_selinux - Security Enhanced Linux Policy for the auditd processes

## Description

Security-Enhanced Linux secures the auditd processes via flexible mandatory access control.

The auditd processes execute with the auditd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep auditd_t**

## Entrypoints

The auditd_t SELinux type can be entered via the "auditd_exec_t" file type. The default entrypoint paths for the auditd_t domain are the following:"

/sbin/auditd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux auditd policy is very flexible allowing users to setup their auditd processes in as secure a method as possible.

The following process types are defined for auditd:

**auditd_t, auditctl_t**

Note: **semanage permissive -a auditd_t**

can be used to make the process type auditd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux auditd policy is very flexible allowing users to setup their auditd processes in as secure a method as possible.

The following file types are defined for auditd:

**auditd_etc_t**

- Set files with the auditd_etc_t type, if you want to store auditd files in the /etc directories.

**auditd_exec_t**

- Set files with the auditd_exec_t type, if you want to transition an executable to the auditd_t domain.

**auditd_initrc_exec_t**

- Set files with the auditd_initrc_exec_t type, if you want to transition an executable to the auditd_initrc_t domain.

**auditd_log_t**

- Set files with the auditd_log_t type, if you want to treat the data as auditd log data, usually stored under the /var/log directory.

**auditd_var_run_t**

- Set files with the auditd_var_run_t type, if you want to store the auditd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux auditd policy is very flexible allowing users to setup their auditd processes in as secure a method as possible.

The following port types are defined for auditd:

**audit_port_t**
Default Defined Ports:
: tcp 60

## Managed Files

The SELinux process type auditd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**anon_inodefs_t**

**auditd_log_t**

/var/log/audit(/.*)?

/var/log/audit.log.*

**auditd_var_run_t**

/var/run/auditd.pid

/var/run/auditd_sock

/var/run/audit_events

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

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[auditd](https://linux.die.net/man/8/auditd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[auditctl_selinux](https://linux.die.net/man/8/auditctl_selinux)** (8)
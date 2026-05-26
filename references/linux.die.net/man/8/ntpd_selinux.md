---
title: ntpd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ntpd_selinux"
---

# ntpd_selinux(8) - Linux man page

## Name

ntpd_selinux - Security Enhanced Linux Policy for the ntpd processes

## Description

Security-Enhanced Linux secures the ntpd processes via flexible mandatory access control.

The ntpd processes execute with the ntpd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ntpd_t**

## Entrypoints

The ntpd_t SELinux type can be entered via the "ntpd_exec_t,ntpdate_exec_t" file types. The default entrypoint paths for the ntpd_t domain are the following:"

/etc/cron.(daily|weekly)/ntp-simple, /etc/cron.(daily|weekly)/ntp-server, /usr/sbin/ntpd, /usr/sbin/ntpdate

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ntpd policy is very flexible allowing users to setup their ntpd processes in as secure a method as possible.

The following process types are defined for ntpd:

**ntpd_t**

Note: **semanage permissive -a ntpd_t**

can be used to make the process type ntpd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ntpd policy is very flexible allowing users to setup their ntpd processes in as secure a method as possible.

The following file types are defined for ntpd:

**ntpd_exec_t**

- Set files with the ntpd_exec_t type, if you want to transition an executable to the ntpd_t domain.

**ntpd_initrc_exec_t**

- Set files with the ntpd_initrc_exec_t type, if you want to transition an executable to the ntpd_initrc_t domain.

**ntpd_key_t**

- Set files with the ntpd_key_t type, if you want to treat the files as ntpd key data.

**ntpd_log_t**

- Set files with the ntpd_log_t type, if you want to treat the data as ntpd log data, usually stored under the /var/log directory.

**ntpd_tmp_t**

- Set files with the ntpd_tmp_t type, if you want to store ntpd temporary files in the /tmp directories.

**ntpd_tmpfs_t**

- Set files with the ntpd_tmpfs_t type, if you want to store ntpd files on a tmpfs file system.

**ntpd_var_run_t**

- Set files with the ntpd_var_run_t type, if you want to store the ntpd files under the /run directory.

**ntpdate_exec_t**

- Set files with the ntpdate_exec_t type, if you want to transition an executable to the ntpdate_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux ntpd policy is very flexible allowing users to setup their ntpd processes in as secure a method as possible.

The following port types are defined for ntpd:

**ntp_port_t**
Default Defined Ports:
: udp 123

## Managed Files

The SELinux process type ntpd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**gpsd_tmpfs_t**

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

**ntp_drift_t**

/var/lib/ntp(/.*)?

/etc/ntp/data(/.*)?

**ntpd_log_t**

/var/log/ntp.*

/var/log/xntpd.*

/var/log/ntpstats(/.*)?

**ntpd_tmp_t**

**ntpd_tmpfs_t**

**ntpd_var_run_t**

/var/run/ntpd.pid

**root_t**

/

/initrd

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[ntpd](https://linux.die.net/man/8/ntpd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
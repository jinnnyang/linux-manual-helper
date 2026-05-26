---
title: syslogd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/syslogd_selinux"
---

# syslogd_selinux(8) - Linux man page

## Name

syslogd_selinux - Security Enhanced Linux Policy for the syslogd processes

## Description

Security-Enhanced Linux secures the syslogd processes via flexible mandatory access control.

The syslogd processes execute with the syslogd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep syslogd_t**

## Entrypoints

The syslogd_t SELinux type can be entered via the "syslogd_exec_t" file type. The default entrypoint paths for the syslogd_t domain are the following:"

/sbin/syslogd, /sbin/minilogd, /sbin/rsyslogd, /sbin/syslog-ng, /usr/sbin/metalog, /usr/sbin/syslogd, /usr/sbin/rsyslogd, /usr/sbin/syslog-ng

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux syslogd policy is very flexible allowing users to setup their syslogd processes in as secure a method as possible.

The following process types are defined for syslogd:

**syslogd_t**

Note: **semanage permissive -a syslogd_t**

can be used to make the process type syslogd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. syslogd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run syslogd with the tightest access possible.

If you want to allow syslogd daemon to send mail, you must turn on the logging_syslogd_can_sendmail boolean.

**setsebool -P logging_syslogd_can_sendmail 1**

If you want to allow syslogd daemon to send mail, you must turn on the logging_syslogd_can_sendmail boolean.

**setsebool -P logging_syslogd_can_sendmail 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux syslogd policy is very flexible allowing users to setup their syslogd processes in as secure a method as possible.

The following file types are defined for syslogd:

**syslogd_exec_t**

- Set files with the syslogd_exec_t type, if you want to transition an executable to the syslogd_t domain.

**syslogd_initrc_exec_t**

- Set files with the syslogd_initrc_exec_t type, if you want to transition an executable to the syslogd_initrc_t domain.

**syslogd_keytab_t**

- Set files with the syslogd_keytab_t type, if you want to treat the files as kerberos keytab files.

**syslogd_tmp_t**

- Set files with the syslogd_tmp_t type, if you want to store syslogd temporary files in the /tmp directories.

**syslogd_var_lib_t**

- Set files with the syslogd_var_lib_t type, if you want to store the syslogd files under the /var/lib directory.

**syslogd_var_run_t**

- Set files with the syslogd_var_run_t type, if you want to store the syslogd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux syslogd policy is very flexible allowing users to setup their syslogd processes in as secure a method as possible.

The following port types are defined for syslogd:

**syslogd_port_t**
Default Defined Ports:
: tcp 6514 udp 514,6514

## Managed Files

The SELinux process type syslogd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

**logfile**

all log files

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

**security_t**

**syslogd_tmp_t**

**syslogd_var_lib_t**

/var/lib/rsyslog(/.*)?

/var/lib/syslog-ng(/.*)?

/var/lib/syslog-ng.persist

**syslogd_var_run_t**

/var/run/syslog-ng.ctl

/var/run/syslog-ng(/.*)?

/var/log/syslog-ng(/.*)?

/var/run/metalog.pid

/var/run/syslogd.pid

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[syslogd](https://linux.die.net/man/8/syslogd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
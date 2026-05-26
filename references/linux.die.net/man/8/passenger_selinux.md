---
title: passenger_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/passenger_selinux"
---

# passenger_selinux(8) - Linux man page

## Name

passenger_selinux - Security Enhanced Linux Policy for the passenger processes

## Description

Security-Enhanced Linux secures the passenger processes via flexible mandatory access control.

The passenger processes execute with the passenger_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep passenger_t**

## Entrypoints

The passenger_t SELinux type can be entered via the "passenger_exec_t" file type. The default entrypoint paths for the passenger_t domain are the following:"

/usr/ **lib** (64)?/gems/.*/Passenger.*, /usr/ **lib** (64)?/gems/.*/ApplicationPoolServerExecutable, /usr/lib/gems/.*/Passenger.*, /usr/lib/gems/.*/ApplicationPoolServerExecutable, /usr/share/gems/.*/Passenger.*, /usr/share/gems/.*/ApplicationPoolServerExecutable

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux passenger policy is very flexible allowing users to setup their passenger processes in as secure a method as possible.

The following process types are defined for passenger:

**passenger_t**

Note: **semanage permissive -a passenger_t**

can be used to make the process type passenger_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux passenger policy is very flexible allowing users to setup their passenger processes in as secure a method as possible.

The following file types are defined for passenger:

**passenger_exec_t**

- Set files with the passenger_exec_t type, if you want to transition an executable to the passenger_t domain.

**passenger_log_t**

- Set files with the passenger_log_t type, if you want to treat the data as passenger log data, usually stored under the /var/log directory.

**passenger_tmp_t**

- Set files with the passenger_tmp_t type, if you want to store passenger temporary files in the /tmp directories.

**passenger_var_lib_t**

- Set files with the passenger_var_lib_t type, if you want to store the passenger files under the /var/lib directory.

**passenger_var_run_t**

- Set files with the passenger_var_run_t type, if you want to store the passenger files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type passenger_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**passenger_log_t**

/var/log/passenger.*

**passenger_tmp_t**

**passenger_var_lib_t**

/var/ **lib** (64)?/passenger(/.*)?

/var/lib/passenger(/.*)?

**passenger_var_run_t**

/var/run/passenger(/.*)?

**puppet_var_lib_t**

/var/lib/puppet(/.*)?

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **passenger** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
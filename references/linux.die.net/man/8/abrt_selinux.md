---
title: abrt_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/abrt_selinux"
---

# abrt_selinux(8) - Linux man page

## Name

abrt_selinux - Security Enhanced Linux Policy for the abrt processes

## Description

Security-Enhanced Linux secures the abrt processes via flexible mandatory access control.

The abrt processes execute with the abrt_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep abrt_t**

## Entrypoints

The abrt_t SELinux type can be entered via the "abrt_exec_t" file type. The default entrypoint paths for the abrt_t domain are the following:"

/usr/sbin/abrtd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux abrt policy is very flexible allowing users to setup their abrt processes in as secure a method as possible.

The following process types are defined for abrt:

**abrt_handle_event_t, abrt_helper_t, abrt_retrace_coredump_t, abrt_t, abrt_retrace_worker_t, abrt_dump_oops_t**

Note: **semanage permissive -a abrt_t**

can be used to make the process type abrt_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. abrt policy is extremely flexible and has several booleans that allow you to manipulate the policy and run abrt with the tightest access possible.

If you want to allow ABRT to run in abrt_handle_event_t domain to handle ABRT event scripts, you must turn on the abrt_handle_event boolean.

**setsebool -P abrt_handle_event 1**

If you want to allow ABRT to run in abrt_handle_event_t domain to handle ABRT event scripts, you must turn on the abrt_handle_event boolean.

**setsebool -P abrt_handle_event 1**

If you want to allow ABRT to modify public files used for public file transfer services, you must turn on the abrt_anon_write boolean.

**setsebool -P abrt_anon_write 1**

## Sharing Files

If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean.

Allow abrt servers to read the /var/abrt directory by adding the public_content_t file type to the directory and by restoring the file type.
**semanage fcontext -a -t public_content_t "/var/abrt(/.*)?"  
restorecon -F -R -v /var/abrt**
Allow abrt servers to read and write /var/tmp/incoming by adding the public_content_rw_t type to the directory and by restoring the file type. This also requires the allow_abrtd_anon_write boolean to be set.
**semanage fcontext -a -t public_content_rw_t "/var/abrt/incoming(/.*)?"  
restorecon -F -R -v /var/abrt/incoming**

If you want to allow ABRT to modify public files used for public file transfer services., you must turn on the abrt_anon_write boolean.

**setsebool -P abrt_anon_write 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux abrt policy is very flexible allowing users to setup their abrt processes in as secure a method as possible.

The following file types are defined for abrt:

**abrt_dump_oops_exec_t**

- Set files with the abrt_dump_oops_exec_t type, if you want to transition an executable to the abrt_dump_oops_t domain.

**abrt_etc_t**

- Set files with the abrt_etc_t type, if you want to store abrt files in the /etc directories.

**abrt_exec_t**

- Set files with the abrt_exec_t type, if you want to transition an executable to the abrt_t domain.

**abrt_handle_event_exec_t**

- Set files with the abrt_handle_event_exec_t type, if you want to transition an executable to the abrt_handle_event_t domain.

**abrt_helper_exec_t**

- Set files with the abrt_helper_exec_t type, if you want to transition an executable to the abrt_helper_t domain.

**abrt_initrc_exec_t**

- Set files with the abrt_initrc_exec_t type, if you want to transition an executable to the abrt_initrc_t domain.

**abrt_retrace_cache_t**

- Set files with the abrt_retrace_cache_t type, if you want to store the files under the /var/cache directory.

**abrt_retrace_coredump_exec_t**

- Set files with the abrt_retrace_coredump_exec_t type, if you want to transition an executable to the abrt_retrace_coredump_t domain.

**abrt_retrace_spool_t**

- Set files with the abrt_retrace_spool_t type, if you want to store the abrt retrace files under the /var/spool directory.

**abrt_retrace_worker_exec_t**

- Set files with the abrt_retrace_worker_exec_t type, if you want to transition an executable to the abrt_retrace_worker_t domain.

**abrt_tmp_t**

- Set files with the abrt_tmp_t type, if you want to store abrt temporary files in the /tmp directories.

**abrt_var_cache_t**

- Set files with the abrt_var_cache_t type, if you want to store the files under the /var/cache directory.

**abrt_var_log_t**

- Set files with the abrt_var_log_t type, if you want to treat the data as abrt var log data, usually stored under the /var/log directory.

**abrt_var_run_t**

- Set files with the abrt_var_run_t type, if you want to store the abrt files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type abrt_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**abrt_etc_t**

/etc/abrt(/.*)?

**abrt_tmp_t**

**abrt_var_cache_t**

/var/cache/abrt(/.*)?

/var/spool/abrt(/.*)?

/var/cache/abrt-di(/.*)?

**abrt_var_log_t**

/var/log/abrt-logger.*

**abrt_var_run_t**

/var/run/abrt(/.*)?

/var/run/abrtd?.lock

/var/run/abrtd?.socket

/var/run/abrt.pid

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

**rpm_log_t**

/var/log/yum.log.*

**rpm_var_cache_t**

/var/cache/yum(/.*)?

/var/spool/up2date(/.*)?

**rpm_var_run_t**

/var/run/yum.*

/var/run/PackageKit(/.*)?

**sysfs_t**

/sys(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **abrt** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[abrt_dump_oops_selinux](https://linux.die.net/man/8/abrt_dump_oops_selinux)** (8), **[abrt_handle_event_selinux](https://linux.die.net/man/8/abrt_handle_event_selinux)** (8), **[abrt_helper_selinux](https://linux.die.net/man/8/abrt_helper_selinux)** (8), **[abrt_retrace_coredump_selinux](https://linux.die.net/man/8/abrt_retrace_coredump_selinux)** (8), **[abrt_retrace_worker_selinux](https://linux.die.net/man/8/abrt_retrace_worker_selinux)** (8)
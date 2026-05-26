---
title: spamd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/spamd_selinux"
---

# spamd_selinux(8) - Linux man page

## Name

spamd_selinux - Security Enhanced Linux Policy for the spamd processes

## Description

Security-Enhanced Linux secures the spamd processes via flexible mandatory access control.

The spamd processes execute with the spamd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep spamd_t**

## Entrypoints

The spamd_t SELinux type can be entered via the "spamd_exec_t" file type. The default entrypoint paths for the spamd_t domain are the following:"

/usr/bin/spamd, /usr/sbin/spamd, /usr/bin/pyzord, /usr/bin/mimedefang, /usr/bin/mimedefang-multiplexor

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux spamd policy is very flexible allowing users to setup their spamd processes in as secure a method as possible.

The following process types are defined for spamd:

**spamc_t, spamd_t, spamass_milter_t**

Note: **semanage permissive -a spamd_t**

can be used to make the process type spamd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. spamd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run spamd with the tightest access possible.

If you want to allow user spamassassin clients to use the network, you must turn on the spamassassin_can_network boolean.

**setsebool -P spamassassin_can_network 1**

If you want to allow spamd to read/write user home directories, you must turn on the spamd_enable_home_dirs boolean.

**setsebool -P spamd_enable_home_dirs 1**

If you want to allow http daemon to check spam, you must turn on the httpd_can_check_spam boolean.

**setsebool -P httpd_can_check_spam 1**

If you want to allow user spamassassin clients to use the network, you must turn on the spamassassin_can_network boolean.

**setsebool -P spamassassin_can_network 1**

If you want to allow spamd to read/write user home directories, you must turn on the spamd_enable_home_dirs boolean.

**setsebool -P spamd_enable_home_dirs 1**

If you want to allow http daemon to check spam, you must turn on the httpd_can_check_spam boolean.

**setsebool -P httpd_can_check_spam 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux spamd policy is very flexible allowing users to setup their spamd processes in as secure a method as possible.

The following file types are defined for spamd:

**spamd_compiled_t**

- Set files with the spamd_compiled_t type, if you want to treat the files as spamd compiled data.

**spamd_etc_t**

- Set files with the spamd_etc_t type, if you want to store spamd files in the /etc directories.

**spamd_exec_t**

- Set files with the spamd_exec_t type, if you want to transition an executable to the spamd_t domain.

**spamd_initrc_exec_t**

- Set files with the spamd_initrc_exec_t type, if you want to transition an executable to the spamd_initrc_t domain.

**spamd_log_t**

- Set files with the spamd_log_t type, if you want to treat the data as spamd log data, usually stored under the /var/log directory.

**spamd_spool_t**

- Set files with the spamd_spool_t type, if you want to store the spamd files under the /var/spool directory.

**spamd_tmp_t**

- Set files with the spamd_tmp_t type, if you want to store spamd temporary files in the /tmp directories.

**spamd_var_lib_t**

- Set files with the spamd_var_lib_t type, if you want to store the spamd files under the /var/lib directory.

**spamd_var_run_t**

- Set files with the spamd_var_run_t type, if you want to store the spamd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux spamd policy is very flexible allowing users to setup their spamd processes in as secure a method as possible.

The following port types are defined for spamd:

**spamd_port_t**
Default Defined Ports:
: tcp 783

## Managed Files

The SELinux process type spamd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**amavis_var_lib_t**

/var/amavis(/.*)?

/var/lib/amavis(/.*)?

**exim_spool_t**

/var/spool/exim[0-9]?(/.*)?

**initrc_tmp_t**

**mail_spool_t**

/var/mail(/.*)?

/var/spool/imap(/.*)?

/var/spool/mail(/.*)?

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

**nfs_t**

**root_t**

/

/initrd

**spamass_milter_state_t**

/var/lib/spamass-milter(/.*)?

**spamc_home_t**

/root/.razor(/.*)?

/root/.pyzor(/.*)?

/root/.spamd(/.*)?

/root/.spamassassin(/.*)?

/home/[^/]*/.razor(/.*)?

/home/[^/]*/.pyzor(/.*)?

/home/[^/]*/.spamd(/.*)?

/home/[^/]*/.spamassassin(/.*)?

**spamd_compiled_t**

/var/lib/spamassassin/compiled(/.*)?

**spamd_etc_t**

/etc/razor(/.*)?

/etc/pyzor(/.*)?

**spamd_log_t**

/var/log/spamd.log.*

/var/log/mimedefang.*

/var/log/pyzord.log.*

/var/log/razor-agent.log.*

**spamd_spool_t**

/var/spool/spamd(/.*)?

/var/spool/spamassassin(/.*)?

**spamd_tmp_t**

**spamd_var_lib_t**

/var/lib/razor(/.*)?

/var/lib/pyzord(/.*)?

/var/lib/spamassassin(/.*)?

**spamd_var_run_t**

/var/run/spamassassin(/.*)?

/var/spool/MIMEDefang(/.*)?

/var/spool/MD-Quarantine(/.*)?

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_home_t**

/home/[^/]*/.+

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **spamd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[spamass_milter_selinux](https://linux.die.net/man/8/spamass_milter_selinux)** (8), **[spamc_selinux](https://linux.die.net/man/8/spamc_selinux)** (8)
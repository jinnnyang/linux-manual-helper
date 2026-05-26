---
title: innd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/innd_selinux"
---

# innd_selinux(8) - Linux man page

## Name

innd_selinux - Security Enhanced Linux Policy for the innd processes

## Description

Security-Enhanced Linux secures the innd processes via flexible mandatory access control.

The innd processes execute with the innd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep innd_t**

## Entrypoints

The innd_t SELinux type can be entered via the "innd_exec_t" file type. The default entrypoint paths for the innd_t domain are the following:"

/usr/ **lib** (64)?/news/bin/inews, /usr/ **lib** (64)?/news/bin/inndf, /usr/ **lib** (64)?/news/bin/nnrpd, /usr/ **lib** (64)?/news/bin/rnews, /usr/ **lib** (64)?/news/bin/expire, /usr/ **lib** (64)?/news/bin/fastrm, /usr/ **lib** (64)?/news/bin/shlock, /usr/ **lib** (64)?/news/bin/actsync, /usr/ **lib** (64)?/news/bin/archive, /usr/ **lib** (64)?/news/bin/batcher, /usr/ **lib** (64)?/news/bin/ctlinnd, /usr/ **lib** (64)?/news/bin/getlist, /usr/ **lib** (64)?/news/bin/innfeed, /usr/ **lib** (64)?/news/bin/innxmit, /usr/ **lib** (64)?/news/bin/makedbz, /usr/ **lib** (64)?/news/bin/nntpget, /usr/ **lib** (64)?/news/bin/buffchan, /usr/ **lib** (64)?/news/bin/convdate, /usr/ **lib** (64)?/news/bin/cvtbatch, /usr/ **lib** (64)?/news/bin/filechan, /usr/ **lib** (64)?/news/bin/overchan, /usr/ **lib** (64)?/news/bin/inndstart, /usr/ **lib** (64)?/news/bin/innxbatch, /usr/ **lib** (64)?/news/bin/expireover, /usr/ **lib** (64)?/news/bin/innconfval, /usr/ **lib** (64)?/news/bin/shrinkfile, /usr/ **lib** (64)?/news/bin/grephistory, /usr/ **lib** (64)?/news/bin/makehistory, /usr/ **lib** (64)?/news/bin/newsrequeue, /usr/ **lib** (64)?/news/bin/ovdb_recover, /usr/ **lib** (64)?/news/bin/prunehistory, /usr/ **lib** (64)?/news/bin/startinnfeed, /usr/sbin/innd.*, /usr/bin/suck, /etc/news/boot, /usr/bin/inews, /usr/bin/rnews, /usr/bin/rpost, /usr/sbin/in.nnrpd, /usr/lib/news/bin/sm, /usr/lib/news/bin/innd, /usr/lib64/news/bin/sm, /usr/lib64/news/bin/innd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux innd policy is very flexible allowing users to setup their innd processes in as secure a method as possible.

The following process types are defined for innd:

**innd_t**

Note: **semanage permissive -a innd_t**

can be used to make the process type innd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux innd policy is very flexible allowing users to setup their innd processes in as secure a method as possible.

The following file types are defined for innd:

**innd_etc_t**

- Set files with the innd_etc_t type, if you want to store innd files in the /etc directories.

**innd_exec_t**

- Set files with the innd_exec_t type, if you want to transition an executable to the innd_t domain.

**innd_initrc_exec_t**

- Set files with the innd_initrc_exec_t type, if you want to transition an executable to the innd_initrc_t domain.

**innd_log_t**

- Set files with the innd_log_t type, if you want to treat the data as innd log data, usually stored under the /var/log directory.

**innd_var_lib_t**

- Set files with the innd_var_lib_t type, if you want to store the innd files under the /var/lib directory.

**innd_var_run_t**

- Set files with the innd_var_run_t type, if you want to store the innd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux innd policy is very flexible allowing users to setup their innd processes in as secure a method as possible.

The following port types are defined for innd:

**innd_port_t**
Default Defined Ports:
: tcp 119

## Managed Files

The SELinux process type innd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**innd_log_t**

/var/log/news(/.*)?

**innd_var_lib_t**

/var/lib/news(/.*)?

**innd_var_run_t**

/var/run/innd(/.*)?

/var/run/news(/.*)?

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

**news_spool_t**

/var/spool/news(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[innd](https://linux.die.net/man/8/innd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
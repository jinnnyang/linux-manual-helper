---
title: ncftool_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ncftool_selinux"
---

# ncftool_selinux(8) - Linux man page

## Name

ncftool_selinux - Security Enhanced Linux Policy for the ncftool processes

## Description

Security-Enhanced Linux secures the ncftool processes via flexible mandatory access control.

The ncftool processes execute with the ncftool_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ncftool_t**

## Entrypoints

The ncftool_t SELinux type can be entered via the "ncftool_exec_t" file type. The default entrypoint paths for the ncftool_t domain are the following:"

/usr/bin/ncftool

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ncftool policy is very flexible allowing users to setup their ncftool processes in as secure a method as possible.

The following process types are defined for ncftool:

**ncftool_t**

Note: **semanage permissive -a ncftool_t**

can be used to make the process type ncftool_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. ncftool policy is extremely flexible and has several booleans that allow you to manipulate the policy and run ncftool with the tightest access possible.

If you want to allow ncftool to read user content, you must turn on the ncftool_read_user_content boolean.

**setsebool -P ncftool_read_user_content 1**

If you want to allow ncftool to read user content, you must turn on the ncftool_read_user_content boolean.

**setsebool -P ncftool_read_user_content 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ncftool policy is very flexible allowing users to setup their ncftool processes in as secure a method as possible.

The following file types are defined for ncftool:

**ncftool_exec_t**

- Set files with the ncftool_exec_t type, if you want to transition an executable to the ncftool_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type ncftool_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**net_conf_t**

/etc/ntpd?.conf.*

/etc/yp.conf.*

/etc/denyhosts.*

/etc/hosts.deny.*

/etc/resolv.conf.*

/etc/ntp/step-tickers.*

/etc/sysconfig/networking(/.*)?

/etc/sysconfig/network-scripts(/.*)?

/etc/sysconfig/network-scripts/.*resolv.conf

/etc/hosts

/etc/ethers

**system_conf_t**

/etc/sysctl.conf(.old)?

/etc/sysconfig/ip6?tables.*

/etc/sysconfig/ipvsadm.*

/etc/sysconfig/ebtables.*

/etc/sysconfig/system-config-firewall.*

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **ncftool** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
---
title: openvpn_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/openvpn_selinux"
---

# openvpn_selinux(8) - Linux man page

## Name

openvpn_selinux - Security Enhanced Linux Policy for the openvpn processes

## Description

Security-Enhanced Linux secures the openvpn processes via flexible mandatory access control.

The openvpn processes execute with the openvpn_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep openvpn_t**

## Entrypoints

The openvpn_t SELinux type can be entered via the "openvpn_exec_t" file type. The default entrypoint paths for the openvpn_t domain are the following:"

/usr/sbin/openvpn

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux openvpn policy is very flexible allowing users to setup their openvpn processes in as secure a method as possible.

The following process types are defined for openvpn:

**openvpn_t**

Note: **semanage permissive -a openvpn_t**

can be used to make the process type openvpn_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. openvpn policy is extremely flexible and has several booleans that allow you to manipulate the policy and run openvpn with the tightest access possible.

If you want to allow openvpn to read home directories, you must turn on the openvpn_enable_homedirs boolean.

**setsebool -P openvpn_enable_homedirs 1**

If you want to allow openvpn to read home directories, you must turn on the openvpn_enable_homedirs boolean.

**setsebool -P openvpn_enable_homedirs 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux openvpn policy is very flexible allowing users to setup their openvpn processes in as secure a method as possible.

The following file types are defined for openvpn:

**openvpn_etc_rw_t**

- Set files with the openvpn_etc_rw_t type, if you want to treat the files as openvpn etc read/write content.

**openvpn_etc_t**

- Set files with the openvpn_etc_t type, if you want to store openvpn files in the /etc directories.

**openvpn_exec_t**

- Set files with the openvpn_exec_t type, if you want to transition an executable to the openvpn_t domain.

**openvpn_initrc_exec_t**

- Set files with the openvpn_initrc_exec_t type, if you want to transition an executable to the openvpn_initrc_t domain.

**openvpn_tmp_t**

- Set files with the openvpn_tmp_t type, if you want to store openvpn temporary files in the /tmp directories.

**openvpn_var_log_t**

- Set files with the openvpn_var_log_t type, if you want to treat the data as openvpn var log data, usually stored under the /var/log directory.

**openvpn_var_run_t**

- Set files with the openvpn_var_run_t type, if you want to store the openvpn files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux openvpn policy is very flexible allowing users to setup their openvpn processes in as secure a method as possible.

The following port types are defined for openvpn:

**openvpn_port_t**
Default Defined Ports:
: tcp 1194 udp 1194

## Managed Files

The SELinux process type openvpn_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**lastlog_t**

/var/log/lastlog.*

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

**openvpn_etc_rw_t**

/etc/openvpn/ipp.txt

**openvpn_tmp_t**

**openvpn_var_log_t**

/var/log/openvpn.*

**openvpn_var_run_t**

/var/run/openvpn(/.*)?

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**root_t**

/

/initrd

**security_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[openvpn](https://linux.die.net/man/8/openvpn)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
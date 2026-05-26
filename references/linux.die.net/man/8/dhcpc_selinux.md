---
title: dhcpc_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dhcpc_selinux"
---

# dhcpc_selinux(8) - Linux man page

## Name

dhcpc_selinux - Security Enhanced Linux Policy for the dhcpc processes

## Description

Security-Enhanced Linux secures the dhcpc processes via flexible mandatory access control.

The dhcpc processes execute with the dhcpc_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dhcpc_t**

## Entrypoints

The dhcpc_t SELinux type can be entered via the "dhcpc_exec_t" file type. The default entrypoint paths for the dhcpc_t domain are the following:"

/sbin/dhclient.*, /sbin/pump, /sbin/dhcdbd, /sbin/dhcpcd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dhcpc policy is very flexible allowing users to setup their dhcpc processes in as secure a method as possible.

The following process types are defined for dhcpc:

**dhcpc_t**

Note: **semanage permissive -a dhcpc_t**

can be used to make the process type dhcpc_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. dhcpc policy is extremely flexible and has several booleans that allow you to manipulate the policy and run dhcpc with the tightest access possible.

If you want to allow dhcpc client applications to execute iptables commands, you must turn on the dhcpc_exec_iptables boolean.

**setsebool -P dhcpc_exec_iptables 1**

If you want to allow dhcpc client applications to execute iptables commands, you must turn on the dhcpc_exec_iptables boolean.

**setsebool -P dhcpc_exec_iptables 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dhcpc policy is very flexible allowing users to setup their dhcpc processes in as secure a method as possible.

The following file types are defined for dhcpc:

**dhcpc_exec_t**

- Set files with the dhcpc_exec_t type, if you want to transition an executable to the dhcpc_t domain.

**dhcpc_helper_exec_t**

- Set files with the dhcpc_helper_exec_t type, if you want to transition an executable to the dhcpc_helper_t domain.

**dhcpc_state_t**

- Set files with the dhcpc_state_t type, if you want to treat the files as dhcpc state data.

**dhcpc_tmp_t**

- Set files with the dhcpc_tmp_t type, if you want to store dhcpc temporary files in the /tmp directories.

**dhcpc_var_run_t**

- Set files with the dhcpc_var_run_t type, if you want to store the dhcpc files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux dhcpc policy is very flexible allowing users to setup their dhcpc processes in as secure a method as possible.

The following port types are defined for dhcpc:

**dhcpc_port_t**
Default Defined Ports:
: tcp 68,546 udp 68,546

## Managed Files

The SELinux process type dhcpc_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dhcpc_state_t**

/var/lib/dhcp3?/dhclient.*

/var/lib/dhcpcd(/.*)?

/var/lib/dhclient(/.*)?

/var/lib/wifiroamd(/.*)?

**dhcpc_tmp_t**

**dhcpc_var_run_t**

/var/run/dhclient.*

**initrc_tmp_t**

**initrc_var_run_t**

/var/run/utmp

/var/run/random-seed

/var/run/runlevel.dir

/var/run/setmixer_flag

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

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dhcpc** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)

## Referenced By

**[dhcpd_selinux](https://linux.die.net/man/8/dhcpd_selinux)** (8)
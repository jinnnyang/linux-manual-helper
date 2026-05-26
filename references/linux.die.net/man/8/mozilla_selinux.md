---
title: mozilla_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/mozilla_selinux"
---

# mozilla_selinux(8) - Linux man page

## Name

mozilla_selinux - Security Enhanced Linux Policy for the mozilla processes

## Description

Security-Enhanced Linux secures the mozilla processes via flexible mandatory access control.

The mozilla processes execute with the mozilla_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep mozilla_t**

## Entrypoints

The mozilla_t SELinux type can be entered via the "mozilla_exec_t" file type. The default entrypoint paths for the mozilla_t domain are the following:"

/usr/ **lib** (64)?/galeon/galeon, /usr/ **lib** (64)?/mozilla[^/]*/reg.+, /usr/ **lib** (64)?/netscape/base-4/wrapper, /usr/ **lib** (64)?/mozilla[^/]*/mozilla-.*, /usr/ **lib** (64)?/firefox[^/]*/mozilla-.*, /usr/ **lib** (64)?/[^/]*firefox[^/]*/firefox-bin, /usr/ **lib** (64)?/netscape/.+/communicator/communicator-smotif.real, /usr/lib/[^/]*firefox[^/]*/firefox, /usr/lib64/[^/]*firefox[^/]*/firefox, /usr/bin/mozilla-[0-9].*, /usr/bin/mozilla-bin-[0-9].*, /usr/bin/mozilla, /usr/bin/netscape, /usr/bin/epiphany, /usr/bin/epiphany-bin, /usr/bin/mozilla-snapshot

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux mozilla policy is very flexible allowing users to setup their mozilla processes in as secure a method as possible.

The following process types are defined for mozilla:

**mozilla_t, mozilla_plugin_config_t, mozilla_plugin_t**

Note: **semanage permissive -a mozilla_t**

can be used to make the process type mozilla_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. mozilla policy is extremely flexible and has several booleans that allow you to manipulate the policy and run mozilla with the tightest access possible.

If you want to control mozilla content access, you must turn on the mozilla_read_content boolean.

**setsebool -P mozilla_read_content 1**

If you want to allow unconfined users to transition to the Mozilla plugin domain when running xulrunner plugin-container, you must turn on the unconfined_mozilla_plugin_transition boolean.

**setsebool -P unconfined_mozilla_plugin_transition 1**

If you want to control mozilla content access, you must turn on the mozilla_read_content boolean.

**setsebool -P mozilla_read_content 1**

If you want to allow unconfined users to transition to the Mozilla plugin domain when running xulrunner plugin-container, you must turn on the unconfined_mozilla_plugin_transition boolean.

**setsebool -P unconfined_mozilla_plugin_transition 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux mozilla policy is very flexible allowing users to setup their mozilla processes in as secure a method as possible.

The following file types are defined for mozilla:

**mozilla_conf_t**

- Set files with the mozilla_conf_t type, if you want to treat the files as mozilla configuration data, usually stored under the /etc directory.

**mozilla_exec_t**

- Set files with the mozilla_exec_t type, if you want to transition an executable to the mozilla_t domain.

**mozilla_home_t**

- Set files with the mozilla_home_t type, if you want to store mozilla files in the users home directory.

**mozilla_plugin_config_exec_t**

- Set files with the mozilla_plugin_config_exec_t type, if you want to transition an executable to the mozilla_plugin_config_t domain.

**mozilla_plugin_exec_t**

- Set files with the mozilla_plugin_exec_t type, if you want to transition an executable to the mozilla_plugin_t domain.

**mozilla_plugin_rw_t**

- Set files with the mozilla_plugin_rw_t type, if you want to treat the files as mozilla plugin read/write content.

**mozilla_plugin_tmp_t**

- Set files with the mozilla_plugin_tmp_t type, if you want to store mozilla plugin temporary files in the /tmp directories.

**mozilla_plugin_tmpfs_t**

- Set files with the mozilla_plugin_tmpfs_t type, if you want to store mozilla plugin files on a tmpfs file system.

**mozilla_tmpfs_t**

- Set files with the mozilla_tmpfs_t type, if you want to store mozilla files on a tmpfs file system.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type mozilla_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**gconf_home_t**

/root/.local.*

/root/. **gconf** (d)?(/.*)?

/home/[^/]*/.local.*

/home/[^/]*/. **gconf** (d)?(/.*)?

**gnome_home_type**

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

**mozilla_home_t**

/home/[^/]*/.java(/.*)?

/home/[^/]*/.galeon(/.*)?

/home/[^/]*/.mozilla(/.*)?

/home/[^/]*/.phoenix(/.*)?

/home/[^/]*/.netscape(/.*)?

/home/[^/]*/.thunderbird(/.*)?

**mozilla_tmpfs_t**

**nfs_t**

**nsplugin_home_t**

/home/[^/]*/.adobe(/.*)?

/home/[^/]*/.macromedia(/.*)?

/home/[^/]*/.gcjwebplugin(/.*)?

/home/[^/]*/.icedteaplugin(/.*)?

**nsplugin_rw_t**

/usr/ **lib** (64)?/mozilla/plugins-wrapped(/.*)?

**pulseaudio_home_t**

/home/[^/]*/.pulse(/.*)?

/home/[^/]*/.pulse-cookie

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**tmpfs_t**

/dev/shm

**user_fonts_cache_t**

/home/[^/]*/.fonts/auto(/.*)?

/home/[^/]*/.fontconfig(/.*)?

/home/[^/]*/.fonts.cache-.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **mozilla** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[mozilla_plugin_selinux](https://linux.die.net/man/8/mozilla_plugin_selinux)** (8), **[mozilla_plugin_config_selinux](https://linux.die.net/man/8/mozilla_plugin_config_selinux)** (8)
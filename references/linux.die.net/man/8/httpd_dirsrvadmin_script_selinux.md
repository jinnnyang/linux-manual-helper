---
title: httpd_dirsrvadmin_script_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/httpd_dirsrvadmin_script_selinux"
---

# httpd_dirsrvadmin_script_selinux(8) - Linux man page

## Name

httpd_dirsrvadmin_script_selinux - Security Enhanced Linux Policy for the httpd_dirsrvadmin_script processes

## Description

Security-Enhanced Linux secures the httpd_dirsrvadmin_script processes via flexible mandatory access control.

The httpd_dirsrvadmin_script processes execute with the httpd_dirsrvadmin_script_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep httpd_dirsrvadmin_script_t**

## Entrypoints

The httpd_dirsrvadmin_script_t SELinux type can be entered via the "shell_exec_t,httpd_dirsrvadmin_script_exec_t,httpd_dirsrvadmin_script_exec_t" file types. The default entrypoint paths for the httpd_dirsrvadmin_script_t domain are the following:"

/bin/d?ash, /bin/zsh.*, /bin/ksh.*, /bin/yash, /bin/mksh, /bin/sash, /bin/tcsh, /bin/bash, /bin/fish, /bin/bash2, /usr/bin/fish, /sbin/nologin, /usr/sbin/sesh, /usr/sbin/smrsh, /usr/bin/scponly, /usr/libexec/sesh, /usr/sbin/scponlyc, /usr/bin/git-shell, /usr/libexec/git-core/git-shell, /usr/ **lib** (64)?/dirsrv/cgi-bin(/.*)?, /usr/ **lib** (64)?/dirsrv/dsgw-cgi-bin(/.*)?, /usr/ **lib** (64)?/dirsrv/cgi-bin(/.*)?, /usr/ **lib** (64)?/dirsrv/dsgw-cgi-bin(/.*)?

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux httpd_dirsrvadmin_script policy is very flexible allowing users to setup their httpd_dirsrvadmin_script processes in as secure a method as possible.

The following process types are defined for httpd_dirsrvadmin_script:

**httpd_dirsrvadmin_script_t**

Note: **semanage permissive -a httpd_dirsrvadmin_script_t**

can be used to make the process type httpd_dirsrvadmin_script_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux httpd_dirsrvadmin_script policy is very flexible allowing users to setup their httpd_dirsrvadmin_script processes in as secure a method as possible.

The following file types are defined for httpd_dirsrvadmin_script:

**httpd_dirsrvadmin_script_exec_t**

- Set files with the httpd_dirsrvadmin_script_exec_t type, if you want to transition an executable to the httpd_dirsrvadmin_script_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type httpd_dirsrvadmin_script_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dirsrv_config_t**

/etc/dirsrv(/.*)?

**dirsrv_var_lib_t**

/var/lib/dirsrv(/.*)?

**dirsrv_var_lock_t**

/var/lock/dirsrv(/.*)?

/var/lock/subsys/dirsrv

**dirsrv_var_log_t**

/var/log/dirsrv(/.*)?

**dirsrv_var_run_t**

/var/run/slapd.*

/var/run/dirsrv(/.*)?

**dirsrvadmin_config_t**

/etc/dirsrv/dsgw(/.*)?

/etc/dirsrv/admin-serv(/.*)?

**dirsrvadmin_tmp_t**

**httpd_dirsrvadmin_rw_content_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **httpd_dirsrvadmin_script** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[httpd_selinux](httpd_selinux)** (8), **[httpd_selinux](httpd_selinux)** (8), **[httpd_apcupsd_cgi_script_selinux](httpd_apcupsd_cgi_script_selinux)** (8), **[httpd_awstats_script_selinux](httpd_awstats_script_selinux)** (8), **[httpd_bugzilla_script_selinux](httpd_bugzilla_script_selinux)** (8), **[httpd_cobbler_script_selinux](httpd_cobbler_script_selinux)** (8), **[httpd_cvs_script_selinux](httpd_cvs_script_selinux)** (8), **[httpd_dspam_script_selinux](httpd_dspam_script_selinux)** (8), **[httpd_git_script_selinux](httpd_git_script_selinux)** (8), **[httpd_helper_selinux](httpd_helper_selinux)** (8), **[httpd_mediawiki_script_selinux](httpd_mediawiki_script_selinux)** (8), **[httpd_munin_script_selinux](httpd_munin_script_selinux)** (8), **[httpd_nagios_script_selinux](httpd_nagios_script_selinux)** (8), **[httpd_nutups_cgi_script_selinux](httpd_nutups_cgi_script_selinux)** (8), **[httpd_openshift_script_selinux](httpd_openshift_script_selinux)** (8), **[httpd_php_selinux](httpd_php_selinux)** (8), **[httpd_prewikka_script_selinux](httpd_prewikka_script_selinux)** (8), **[httpd_rotatelogs_selinux](httpd_rotatelogs_selinux)** (8), **[httpd_smokeping_cgi_script_selinux](httpd_smokeping_cgi_script_selinux)** (8), **[httpd_squid_script_selinux](httpd_squid_script_selinux)** (8), **[httpd_suexec_selinux](httpd_suexec_selinux)** (8), **[httpd_sys_script_selinux](httpd_sys_script_selinux)** (8), **[httpd_unconfined_script_selinux](httpd_unconfined_script_selinux)** (8), **[httpd_user_script_selinux](httpd_user_script_selinux)** (8), **[httpd_w3c_validator_script_selinux](httpd_w3c_validator_script_selinux)** (8)
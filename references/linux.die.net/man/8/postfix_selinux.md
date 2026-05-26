---
title: postfix_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/postfix_selinux"
---

# postfix_selinux(8) - Linux man page

## Name

postfix_selinux - Security Enhanced Linux Policy for the postfix processes

## Description

SELinux Linux secures **postfix** (Postfix email server) processes via flexible mandatory access control.

## Booleans

SELinux policy is customizable based on least access required. postfix policy is extremely flexible and has several booleans that allow you to manipulate the policy and run postfix with the tightest access possible.

If you want to allow postfix_local domain full write access to mail_spool directorie, you must turn on the allow_postfix_local_write_mail_spool boolean.

**setsebool -P allow_postfix_local_write_mail_spool 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux postfix policy is very flexible allowing users to setup their postfix processes in as secure a method as possible.

The following file types are defined for postfix:

**postfix_bounce_exec_t**

- Set files with the postfix_bounce_exec_t type, if you want to transition an executable to the postfix_bounce_t domain.

**postfix_bounce_tmp_t**

- Set files with the postfix_bounce_tmp_t type, if you want to store postfix bounce temporary files in the /tmp directories.

**postfix_cleanup_exec_t**

- Set files with the postfix_cleanup_exec_t type, if you want to transition an executable to the postfix_cleanup_t domain.

**postfix_cleanup_tmp_t**

- Set files with the postfix_cleanup_tmp_t type, if you want to store postfix cleanup temporary files in the /tmp directories.

**postfix_data_t**

- Set files with the postfix_data_t type, if you want to treat the files as postfix content.

**postfix_etc_t**

- Set files with the postfix_etc_t type, if you want to store postfix files in the /etc directories.

**postfix_exec_t**

- Set files with the postfix_exec_t type, if you want to transition an executable to the postfix_t domain.

Paths:
: /etc/postfix/postfix-script.*, /usr/libexec/postfix/.*

**postfix_initrc_exec_t**

- Set files with the postfix_initrc_exec_t type, if you want to transition an executable to the postfix_initrc_t domain.

**postfix_keytab_t**

- Set files with the postfix_keytab_t type, if you want to treat the files as kerberos keytab files.

**postfix_local_exec_t**

- Set files with the postfix_local_exec_t type, if you want to transition an executable to the postfix_local_t domain.

**postfix_local_tmp_t**

- Set files with the postfix_local_tmp_t type, if you want to store postfix local temporary files in the /tmp directories.

**postfix_map_exec_t**

- Set files with the postfix_map_exec_t type, if you want to transition an executable to the postfix_map_t domain.

**postfix_map_tmp_t**

- Set files with the postfix_map_tmp_t type, if you want to store postfix map temporary files in the /tmp directories.

**postfix_master_exec_t**

- Set files with the postfix_master_exec_t type, if you want to transition an executable to the postfix_master_t domain.
Paths:
: /usr/sbin/postcat, /usr/sbin/postfix, /usr/libexec/postfix/master, /usr/sbin/postkick, /usr/sbin/postsuper, /usr/sbin/postalias, /usr/sbin/postlock, /usr/sbin/postlog

**postfix_pickup_exec_t**

- Set files with the postfix_pickup_exec_t type, if you want to transition an executable to the postfix_pickup_t domain.

**postfix_pickup_tmp_t**

- Set files with the postfix_pickup_tmp_t type, if you want to store postfix pickup temporary files in the /tmp directories.

**postfix_pipe_exec_t**

- Set files with the postfix_pipe_exec_t type, if you want to transition an executable to the postfix_pipe_t domain.

**postfix_pipe_tmp_t**

- Set files with the postfix_pipe_tmp_t type, if you want to store postfix pipe temporary files in the /tmp directories.

**postfix_postdrop_exec_t**

- Set files with the postfix_postdrop_exec_t type, if you want to transition an executable to the postfix_postdrop_t domain.

**postfix_postqueue_exec_t**

- Set files with the postfix_postqueue_exec_t type, if you want to transition an executable to the postfix_postqueue_t domain.

**postfix_private_t**

- Set files with the postfix_private_t type, if you want to treat the files as postfix private data.

**postfix_prng_t**

- Set files with the postfix_prng_t type, if you want to treat the files as postfix prng data.

**postfix_public_t**

- Set files with the postfix_public_t type, if you want to treat the files as postfix public data.

**postfix_qmgr_exec_t**

- Set files with the postfix_qmgr_exec_t type, if you want to transition an executable to the postfix_qmgr_t domain.

**postfix_qmgr_tmp_t**

- Set files with the postfix_qmgr_tmp_t type, if you want to store postfix qmgr temporary files in the /tmp directories.

**postfix_showq_exec_t**

- Set files with the postfix_showq_exec_t type, if you want to transition an executable to the postfix_showq_t domain.

**postfix_smtp_exec_t**

- Set files with the postfix_smtp_exec_t type, if you want to transition an executable to the postfix_smtp_t domain.
Paths:
: /usr/libexec/postfix/smtp, /usr/libexec/postfix/scache, /usr/libexec/postfix/lmtp

**postfix_smtp_tmp_t**

- Set files with the postfix_smtp_tmp_t type, if you want to store postfix smtp temporary files in the /tmp directories.

**postfix_smtpd_exec_t**

- Set files with the postfix_smtpd_exec_t type, if you want to transition an executable to the postfix_smtpd_t domain.

**postfix_smtpd_tmp_t**

- Set files with the postfix_smtpd_tmp_t type, if you want to store postfix smtpd temporary files in the /tmp directories.

**postfix_spool_bounce_t**

- Set files with the postfix_spool_bounce_t type, if you want to treat the files as postfix spool bounce data.

**postfix_spool_flush_t**

- Set files with the postfix_spool_flush_t type, if you want to treat the files as postfix spool flush data.

**postfix_spool_maildrop_t**

- Set files with the postfix_spool_maildrop_t type, if you want to treat the files as postfix spool maildrop data.
Paths:
: /var/spool/postfix/defer(/.*)?, /var/spool/postfix/deferred(/.*)?, /var/spool/postfix/maildrop(/.*)?

**postfix_spool_t**

- Set files with the postfix_spool_t type, if you want to store the postfix files under the /var/spool directory.

**postfix_var_run_t**

- Set files with the postfix_var_run_t type, if you want to store the postfix files under the /run directory.

**postfix_virtual_exec_t**

- Set files with the postfix_virtual_exec_t type, if you want to transition an executable to the postfix_virtual_t domain.

**postfix_virtual_tmp_t**

- Set files with the postfix_virtual_tmp_t type, if you want to store postfix virtual temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux postfix policy is very flexible allowing users to setup their postfix processes in as secure a method as possible.

The following port types are defined for postfix:

**postfix_policyd_port_t**
Default Defined Ports:
: tcp 8021

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux postfix policy is very flexible allowing users to setup their postfix processes in as secure a method as possible.

The following process types are defined for postfix:

**postfix_bounce_t, postfix_cleanup_t, postfix_showq_t, postfix_virtual_t, postfix_postdrop_t, postfix_postqueue_t, postfix_pipe_t, postfix_master_t, postfix_pickup_t, postfix_local_t, postfix_smtpd_t, postfix_qmgr_t, postfix_smtp_t, postfix_map_t**

Note: **semanage permissive -a PROCESS_TYPE** can be used to make a process type permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was autogenerated by genman.py.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **postfix** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
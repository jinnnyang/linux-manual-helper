---
title: "pam_sss(8): PAM module for SSSD - Linux man page"
source: "https://linux.die.net/man/8/pam_sss"
---

# pam_sss(8) - Linux man page

## Name

pam_sss - PAM module for SSSD

## Synopsis

**pam_sss.so** [ *quiet* ] [ *forward_pass* ] [ *use_first_pass* ] [ *use_authtok* ] [ *retry=N* ]

## Description

**pam_sss.so** is the PAM interface to the System Security Services daemon (SSSD). Errors and results are logged through ****[syslog](https://linux.die.net/man/3/syslog)** (3)** with the LOG_AUTHPRIV facility.

## Options

**quiet**

: Suppress log messages for unknown users.

**forward_pass**
: If **forward_pass** is set the entered password is put on the stack for other PAM modules to use.

**use_first_pass**
: The argument use_first_pass forces the module to use a previous stacked modules password and will never prompt the user - if no password is available or the password is not appropriate, the user will be denied access.

**use_authtok**
: When password changing enforce the module to set the new password to the one provided by a previously stacked password module.

**retry=N**
: 
  If specified the user is asked another N times for a password if authentication fails. Default is 0.
  
  Please note that this option might not work as expected if the application calling PAM handles the user dialog on its own. A typical example is **sshd** with **PasswordAuthentication** .

## Module Types Provided

All module types ( **account** , **auth** , **password** and **session** ) are provided.

## Files

If a password reset by root fails, because the corresponding SSSD provider does not support password resets, an individual message can be displayed. This message can e.g. contain instructions about how to reset a password.

The message is read from the file pam_sss_pw_reset_message.LOC where LOC stands for a locale string returned by **[setlocale](https://linux.die.net/man/3/setlocale)** (3). If there is no matching file the content of pam_sss_pw_reset_message.txt is displayed. Root must be the owner of the files and only root may have read and write permissions while all other users must have only read permissions.

These files are searched in the directory /etc/sssd/customize/DOMAIN_NAME/. If no matching file is present a generic message is displayed.

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[sssd-simple](https://linux.die.net/man/5/sssd-simple)** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[sss_cache](https://linux.die.net/man/8/sss_cache)** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **[sss_groupmod](https://linux.die.net/man/8/sss_groupmod)** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **pam_sss** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**

## Referenced By

**[sss_ssh_authorizedkeys](https://linux.die.net/man/1/sss_ssh_authorizedkeys)** (1), **[sss_ssh_knownhostsproxy](https://linux.die.net/man/1/sss_ssh_knownhostsproxy)** (1)
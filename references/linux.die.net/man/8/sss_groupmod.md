---
title: "sss_groupmod(8): modify group - Linux man page"
source: "https://linux.die.net/man/8/sss_groupmod"
---

# sss_groupmod(8) - Linux man page

## Name

sss_groupmod - modify a group

## Synopsis

**sss_groupmod** [ *options* ] *GROUP*

## Description

**sss_groupmod** modifies the group to reflect the changes that are specified on the command line.

## Options

**-a** , **--append-group** *GROUPS*

: Append this group to groups specified by the *GROUPS* parameter. The *GROUPS* parameter is a comma separated list of group names.

**-r** , **--remove-group** *GROUPS*
: Remove this group from groups specified by the *GROUPS* parameter.

**-?** , **--help**
: Display help message and exit.

## The Local Domain

In order to function correctly, a domain with "id_provider=local" must be created and the SSSD must be running.

The administrator might want to use the SSSD local users instead of traditional UNIX users in cases where the group nesting (see **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8)) is needed. The local users are also useful for testing and development of the SSSD without having to deploy a full remote server. The **sss_user*** and **sss_group*** tools use a local LDB storage to store users and groups.

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[sssd-simple](https://linux.die.net/man/5/sssd-simple)** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[sss_cache](https://linux.die.net/man/8/sss_cache)** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **sss_groupmod** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**

## Referenced By

**[sss_ssh_authorizedkeys](https://linux.die.net/man/1/sss_ssh_authorizedkeys)** (1), **[sss_ssh_knownhostsproxy](https://linux.die.net/man/1/sss_ssh_knownhostsproxy)** (1)
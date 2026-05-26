---
title: sssd-simple(5) - Linux man page
source: "https://linux.die.net/man/5/sssd-simple"
---

# sssd-simple(5) - Linux man page

## Name

sssd-simple - the configuration file for SSSD's 'simple' access-control provider

## Description

This manual page describes the configuration of the simple access-control provider for **[sssd](https://linux.die.net/man/8/sssd)** (8). For a detailed syntax reference, refer to the "FILE FORMAT" section of the **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5) manual page.

The simple access provider grants or denies access based on an access or deny list of user or group names. The following rules apply:

: • If all lists are empty, access is granted
: • If any list is provided, the order of evaluation is allow,deny. This means that any matching deny rule will supersede any matched allow rule.
: • If either or both "allow" lists are provided, all users are denied unless they appear in the list.
: • If only "deny" lists are provided, all users are granted access unless they appear in the list.

## Configuration Options

Refer to the section "DOMAIN SECTIONS" of the **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5) manual page for details on the configuration of an SSSD domain.

simple_allow_users (string)

: Comma separated list of users who are allowed to log in.

simple_deny_users (string)
: Comma separated list of users who are explicitly denied access.

simple_allow_groups (string)
: Comma separated list of groups that are allowed to log in. This applies only to groups within this SSSD domain. Local groups are not evaluated.

simple_deny_groups (string)
: Comma separated list of groups that are explicitly denied access. This applies only to groups within this SSSD domain. Local groups are not evaluated.

Please note that it is an configuration error if both, simple_allow_users and simple_deny_users, are defined.

## Example

The following example assumes that SSSD is correctly configured and example.com is one of the domains in the *[sssd]* section. This examples shows only the simple access provider-specific options.

: 
  ```
  [domain/example.com]
  access_provider = simple
  simple_allow_users = user1, user2
  ```

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **sssd-simple** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[sss_cache](https://linux.die.net/man/8/sss_cache)** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **[sss_groupmod](https://linux.die.net/man/8/sss_groupmod)** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**

## Referenced By

**[sss_ssh_authorizedkeys](https://linux.die.net/man/1/sss_ssh_authorizedkeys)** (1), **[sss_ssh_knownhostsproxy](https://linux.die.net/man/1/sss_ssh_knownhostsproxy)** (1)
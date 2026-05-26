---
title: "sss_cache(8): perform cache cleanup - Linux man page"
source: "https://linux.die.net/man/8/sss_cache"
---

# sss_cache(8) - Linux man page

## Name

sss_cache - perform cache cleanup

## Synopsis

**sss_cache** [ *options* ]

## Description

**sss_cache** invalidates records in SSSD cache. Invalidated records are forced to be reloaded from server as soon as related SSSD backend is online.

## Options

**-u** , **--user** *login*

: Invalidate specific user.

**-U** , **--users**
: Invalidate all user records. This option overrides invalidation of specific user if it was also set.

**-g** , **--group** *group*
: Invalidate specific group.

**-G** , **--groups**
: Invalidate all group records. This option overrides invalidation of specific group if it was also set.

**-n** , **--netgroup** *netgroup*
: Invalidate specific netgroup.

**-N** , **--netgroups**
: Invalidate all netgroup records. This option overrides invalidation of specific netgroup if it was also set.

**-s** , **--service** *service*
: Invalidate specific service.

**-S** , **--services**
: Invalidate all service records. This option overrides invalidation of specific service if it was also set.

**-a** , **--autofs-map** *autofs-map*
: Invalidate specific autofs maps.

**-A** , **--autofs-maps**
: Invalidate all autofs maps. This option overrides invalidation of specific map if it was also set.

**-d** , **--domain** *domain*
: Restrict invalidation process only to a particular domain.

**-?** , **--help**
: Display help message and exit.

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[sssd-simple](https://linux.die.net/man/5/sssd-simple)** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **sss_cache** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **[sss_groupmod](https://linux.die.net/man/8/sss_groupmod)** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**

## Referenced By

**[sss_ssh_authorizedkeys](https://linux.die.net/man/1/sss_ssh_authorizedkeys)** (1), **[sss_ssh_knownhostsproxy](https://linux.die.net/man/1/sss_ssh_knownhostsproxy)** (1)
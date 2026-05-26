---
title: kerberos_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/kerberos_selinux"
---

# kerberos_selinux(8) - Linux man page

## Name

kerberos_selinux - Security Enhanced Linux Policy for Kerberos.

## Description

Security-Enhanced Linux secures the system via flexible mandatory access control. By default Kerberos access is not allowed, since it requires daemons to be allowed greater access to certain secure files and additional access to the network.

## Booleans

You must set the allow_kerberos boolean to allow your system to work properly in a Kerberos environment.
setsebool -P allow_kerberos 1
If you are running Kerberos daemons kadmind or krb5kdc you can disable the SELinux protection on these daemons by setting the krb5kdc_disable_trans and kadmind_disable_trans booleans.
: 
  setsebool -P krb5kdc_disable_trans 1  
  service krb5kdc restart  
  setsebool -P kadmind_disable_trans 1
  
  service kadmind restart

system-config-securitylevel is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[kerberos](https://linux.die.net/man/1/kerberos)** (1)* , ***[chcon](https://linux.die.net/man/1/chcon)** (1)* , ***[setsebool](https://linux.die.net/man/8/setsebool)** (8)*
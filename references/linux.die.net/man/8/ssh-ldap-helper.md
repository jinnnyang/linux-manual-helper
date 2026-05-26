---
title: ssh-ldap-helper(8) - Linux man page
source: "https://linux.die.net/man/8/ssh-ldap-helper"
---

# ssh-ldap-helper(8) - Linux man page

## Name

**ssh-ldap-helper** - sshd helper program for ldap support

## Synopsis

**ssh-ldap-helper** [ **-devw** ] [ **-f** *file* ] [ **-s** *user* ]

: 
  ## Description

**ssh-ldap-helper** is used by **sshd** (1) to access keys provided by an LDAP. **ssh-ldap-helper** is disabled by default and can only be enabled in the sshd configuration file */etc/ssh/sshd_config* by setting **AuthorizedKeysCommand** to ''/usr/libexec/openssh/ssh-ldap-wrapper''.

**ssh-ldap-helper** is not intended to be invoked by the user, but from **[sshd](https://linux.die.net/man/8/sshd)** (8) via ssh-ldap-wrapper.

The options are as follows:

```
-d '        Set the debug mode;  ssh-ldap-helper  prints all logs to stderrinstead of syslog.
```

: 
  **-e** ' Implies -w; **ssh-ldap-helper** halts if it encounters an unknown item in the ldap.conf file.
  
  **-f** ' **ssh-ldap-helper** uses this file as the ldap configuration file instead of /etc/ssh/ldap.conf (default).
  
  **-s** ' **ssh-ldap-helper** prints out the user's keys to stdout and exits.
  
  **-v** ' Implies -d; increases verbosity.
  
  **-w** ' **ssh-ldap-helper** writes warnings about unknown items in the ldap.conf configuration file.
  
  ## See Also

**[sshd](https://linux.die.net/man/8/sshd)** (8), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5), **[ssh-ldap.conf](https://linux.die.net/man/5/ssh-ldap.conf)** (5),

## History

**ssh-ldap-helper** first appeared in OpenSSH 5.5 + PKA-LDAP .

## Authors

Jan F. Chadima <[jchadima@redhat.com](mailto:jchadima@redhat.com)>

BSD April 14, 2013 BSD
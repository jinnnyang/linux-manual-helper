---
title: ssh-keysign(8) - Linux man page
source: "https://linux.die.net/man/8/ssh-keysign"
---

# ssh-keysign(8) - Linux man page

## Name

**ssh-keysign** - ssh helper program for host-based authentication

## Synopsis

**ssh-keysign**

: 
  ## Description

**ssh-keysign** is used by **[ssh](https://linux.die.net/man/1/ssh)** (1) to access the local host keys and generate the digital signature required during host-based authentication with SSH protocol version 2.

**ssh-keysign** is disabled by default and can only be enabled in the global client configuration file */etc/ssh/ssh_config* by setting **EnableSSHKeysign** to ''yes''.

**ssh-keysign** is not intended to be invoked by the user, but from **[ssh](https://linux.die.net/man/1/ssh)** (1). See **[ssh](https://linux.die.net/man/1/ssh)** (1) and **[sshd](https://linux.die.net/man/8/sshd)** (8) for more information about host-based authentication.

## Files

```
/etc/ssh/ssh_config
```

: 
  Controls whether **ssh-keysign** is enabled.
  
  /etc/ssh/ssh_host_dsa_key, /etc/ssh/ssh_host_rsa_key  
  These files contain the private parts of the host keys used to generate the digital signature. They should be owned by root, readable only by root, and not accessible to others. Since they are readable only by root, **ssh-keysign** must be set-uid root if host-based authentication is used.
  
  ## Environment

```
SSH_USE_STRONG_RNG
```

: 
  The reseeding of the OpenSSL random generator is usually done from **/dev/urandom** . If the **SSH_USE_STRONG_RNG** environment variable is set to value other than **0** the OpenSSL random generator is reseeded from **/dev/random** . The number of bytes read is defined by the SSH_USE_STRONG_RNG value. Minimum is 6 bytes. This setting is not recommended on the computers without the hardware random generator because insufficient entropy causes the connection to be blocked until enough entropy is available.
  
  ## See Also

**[ssh](https://linux.die.net/man/1/ssh)** (1), **[ssh-keygen](https://linux.die.net/man/1/ssh-keygen)** (1), **[ssh_config](https://linux.die.net/man/5/ssh_config)** (5), **[sshd](https://linux.die.net/man/8/sshd)** (8)

## History

**ssh-keysign** first appeared in OpenBSD 3.2.

## Authors

Markus Friedl <[markus@openbsd.org](mailto:markus@openbsd.org)>

BSD April 14, 2013 BSD

## Referenced By

**[gsissh](https://linux.die.net/man/1/gsissh)** (1), **[gsissh_config](https://linux.die.net/man/5/gsissh_config)** (5)
---
title: "sss_ssh_knownhostsproxy(1): OpenSSH host keys - Linux man page"
source: "https://linux.die.net/man/1/sss_ssh_knownhostsproxy"
---

# sss_ssh_knownhostsproxy(1) - Linux man page

## Name

sss_ssh_knownhostsproxy - get OpenSSH host keys

## Synopsis

**sss_ssh_knownhostsproxy** [ *options* ] *HOST* [ *PROXY_COMMAND* ]

## Description

**sss_ssh_knownhostsproxy** acquires SSH host public keys for host *HOST* , stores them in a custom OpenSSH known_hosts file (see the "SSH_KNOWN_HOSTS FILE FORMAT" section of **[sshd](https://linux.die.net/man/8/sshd)** (8) for more information) /var/lib/sss/pubconf/known_hosts and estabilishes connection to the host.

If *PROXY_COMMAND* is specified, it is used to create the connection to the host instead of opening a socket.

**[ssh](https://linux.die.net/man/1/ssh)** (1) can be configured to use **sss_ssh_knownhostsproxy** for host key authentication by using the following directives for **[ssh](https://linux.die.net/man/1/ssh)** (1) configuration:

: 
  ```
  ProxyCommand /usr/bin/sss_ssh_knownhostsproxy -p %p %h
  GlobalKnownHostsFile /var/lib/sss/pubconf/known_hosts
  ```

## Options

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVjQjTojo2ETB1qDvJqGuQvEMccCeCI5nU1cZAgBhX080eXYYsGS7ingEXWBKB2rJo2Cvm_ziL7K0mC8vQP683GvkikOLPWkAUdjVJX6-7vvT-8hPUSLtqGwX-dLkwayed_CiXrdCLsOdRqkICznDFy-lvRySetJwPccr_dofMGsc3wGmkqE57Q6Albeq1BFCyh69pa1dDBbfn2lY20TLaN4urcE-75iYlHxgiAJxmxz0-3Y5RyfWDThMJUJ11W1iXgklRdNTvWUXFiplu1ylVk044MUUYB5CskKqbfgZLZiDUFcP1AEZS8gxdA5_Q-JPUyOGj9DjGtE7dgvfbRvCbvwsvJwGBZd9jVc_Ws8mIv9Dcn2T0a53qmeSAfgMx-6BuStuHlJUJV8ul0ADETMaSFB7Ak6yyWebBbC0pCAJjDshHojj7V8hgfe5eaBMGZzMVh6qBWCnzX7uA9hvjYSSkk6xFlp2FoCHzT7sN8KlRTe_hNJAZHgH_S9EORB6p17-hxNQVKVMlql7LhJqRu7lEg85CbSSuqJWA6Nb-EIByNqtCWR4FtHchxZfqSkhOQjYFr-9X1nrPulAS_se42PmtT6rfWCk5GTyIY1cix1nRXpwytUnhrbFd8oGGvOjj8DJmA3Es7IwXonn38cpXoVWavrZ0wDNAkAnzunV5KTRWpGfxdNrjnG8rFrX6VztzPGoojIbpFKSOIK7ZLxuQfI2Osdqc10oZD7iaNRvjcbx_3lRhB5GU5DNBz4fASww9lYD6g9mdN3JS3GHUMCWllsDRnF4z9aEo_gwu8SWM6ZVq3CqQJOyd394YQElMsmaKspk99XNG_FIgo97fw9c8f9FZMiNtfOgvu_yAxM7-6DXxVelDKiysgO8YRxNcKi1_J1auTyQL_C9WTTkbwkY0RPzFONwnqNl9f1KbMYyxR827fY4r_szVek6R6-ELALT2TVKid4FLoNldH7qnK3eTkXbtZk2vvH7B6STOLQnUVxBCatExCAH-SsMCHv24pSaJ008yQHola15El9vSQE-1zdDfXul5vRhjtuPUX39vLgDVpgW33zSyaKbsSbaOZIbedaytRsObaB3ppba44X1zh-QskJ6I-c8HxT0HnRSbOt6skKfWtYxZdA76-4z20VdTLmRgascepRY0pQl1DAqUxYrFXv1tTYENlCQXdv1cYoTT9MW50ddC_1rs9jz52GAah_nBcxYPq9mi8Klnz9xwT0KdtvG0DKd9J9DHhCyJV99FLRKCXlFlnn2dfHkOiu82k99U9Kwx556fKiKeI79sXn8vqA5bRERW99c9bqL8_Ja_lvo7mW7k3xS9EYIcBXuRPbaKr_2wyCh3tA1r32DZWOIyVnD1Nq4KVn1S0-B3O6IaluPn8txH810bByc4cv2vc0htt04uuAYQPzYfKUUZUfO9_0589a9Y-PAQ-l8aCxznueAbm3baMXYfjgEfYL16RiqeMwE7hjksNNkMxZqhA2fgfkH2fsZEwz-oXxCZPeTTigYiJhKK6avuu8U8Jt3BAy5UnTkD41dEUvbjkuiw6DJEAonLfxk5ueSKj-4cdeN3s1VAqREtCkfdqiHvYjsRqRP6icOIpGU7MVDX6Tn8Zs0pJy6R-1UZ-fWMqHEiZvNlIXEpqxXD6n-_UUAVO2XDx6Fqp5Gsc9qHbDUL3E0Wauwvh1r_c_Xx4h6mSRu1h_4rsPw-aTnSM3s5MXJs8Az-pGRYztGeJ_O-r9UFapqucvJQK0l98Wuum1KXyZDLTQYktivJZhieakeGNcXgZUxOkbnhGoloW1bJyvIuC7Y6MYC3LhEvloZW1Txch0dmqkaeSLkukbP2XdxIkbVhtsXeyqpYmTnd6I3dFykxcNEDdIGVwJmqV0CP869Qln9VQG7JZpYfHK9tZDjEza81Zd8s4yMcBp_QzsqjGkYjF62bXG4j7Me-4f7MfN32_ZkFZpZJSWdh_347oFtP3JMYF_CqIx8ee-sb7i3MVOBJgaTk4V4KwZRh4NONKu2phPmx5JJ8oBMfZm7zDrPX_du_S2aBxVF-_4iummQT9XMeUYDTFEV-O1Q-bVDn1a8UfI8nfgDLVWWvaMnqCGHwS4kXRfFkL1P8TyQKVNRlwBhGgD5Ju00GzKLZfrombHXgpQigSDDUht7rNFIJPXGDXJ56ptNWOtqDmcpfz50Ukx7i2fMdm4bF5SU3VezPrqV-NUcT5aQapek1VJGbsrNbyvoZCwW_JJ65WIuB07s9p0GW09jq-SJs3LdA3fQngm6u6hymHEEhiK-qevDFphR3TzP74tjyEw1GgMwv5EMC6yzKmFXnHizyPzbGsj_UCtUXAcYHMDe6AOEKpCjQZNrQEktjcdXVewnpWahqZSjEdBGn6w350a-otSPhPu26T&opi=122715837)Learn moreReplayLearn more

**-p** , **--port** *PORT*

: Use port *PORT* to connect to the host. By default, port 22 is used.

**-d** , **--domain** *DOMAIN*
: Search for host public keys in SSSD domain *DOMAIN* .

**-?** , **--help**
: Display help message and exit.

## See Also

**[sssd](https://linux.die.net/man/8/sssd)** (8), **[sssd.conf](https://linux.die.net/man/5/sssd.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[sssd-simple](https://linux.die.net/man/5/sssd-simple)** (5), **[sssd-ipa](https://linux.die.net/man/5/sssd-ipa)** (5), **[sssd-ad](https://linux.die.net/man/5/sssd-ad)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[sss_cache](https://linux.die.net/man/8/sss_cache)** (8), **[sss_debuglevel](https://linux.die.net/man/8/sss_debuglevel)** (8), **[sss_groupadd](https://linux.die.net/man/8/sss_groupadd)** (8), **[sss_groupdel](https://linux.die.net/man/8/sss_groupdel)** (8), **[sss_groupshow](https://linux.die.net/man/8/sss_groupshow)** (8), **[sss_groupmod](https://linux.die.net/man/8/sss_groupmod)** (8), **[sss_useradd](https://linux.die.net/man/8/sss_useradd)** (8), **[sss_userdel](https://linux.die.net/man/8/sss_userdel)** (8), **[sss_usermod](https://linux.die.net/man/8/sss_usermod)** (8), **[sss_obfuscate](https://linux.die.net/man/8/sss_obfuscate)** (8), **[sss_seed](https://linux.die.net/man/8/sss_seed)** (8), **[sssd_krb5_locator_plugin](https://linux.die.net/man/8/sssd_krb5_locator_plugin)** (8), **sss_ssh_authorizedkeys** (8), **sss_ssh_knowhostsproxy** (8), **[pam_sss](https://linux.die.net/man/8/pam_sss)** (8).

## Authors

**The SSSD upstream - [http://fedorahosted.org/sssd](http://fedorahosted.org/sssd)**
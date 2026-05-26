---
title: nslcd.conf(5) - Linux man page
source: "https://linux.die.net/man/5/nslcd.conf"
---

# nslcd.conf(5) - Linux man page

## Name

nslcd.conf - configuration file for LDAP nameservice daemon

## Description

The *nss-pam-ldapd* package allows LDAP directory servers to be used as a primary source of name service information. (Name service information typically includes users, hosts, groups, and other such data historically stored in flat files or NIS.)

The file T< *nslcd.conf* T> contains the configuration information for running **nslcd** (see ***[nslcd](https://linux.die.net/man/8/nslcd)** (8)* ). The file contains options, one on each line, defining the way NSS lookups are mapped onto LDAP lookups.

## Options

### Runtime Options

T< **threads** T> *NUM*
: Specifies the number of threads to start that can handle requests and perform LDAP queries. The default is to start 5 threads.

T< **uid** T> *UID*
: This specifies which user id with which the daemon should be run. This can be a numerical id or a symbolic value. If no uid is specified no attempt to change the user will be made. Note that you should use values that don't need LDAP to resolve.

T< **gid** T> *GID*
: This specifies which group id with which the daemon should be run. This can be a numerical id or a symbolic value. If no gid is specified no attempt to change the group will be made. Note that you should use values that don't need LDAP to resolve.

### General Connection Options

T< **uri** T> *URI*
: 
  Specifies the LDAP URI of the server to connect to. The URI scheme may be T<ldapT>, T<ldapiT> or T<ldapsT>, specifying LDAP over TCP, ICP or SSL respectively (if supported by the LDAP library). Alternatively, the value T<DNST> may be used to try to lookup the server using DNS SRV records. By default the current domain is used but another domain can be queried by using the T<DNS:T> *DOMAIN* syntax.
  
  When using the ldapi scheme, %2f should be used to escape slashes (e.g. ldapi://%2fvar%2frun%2fslapd%2fldapi/), although most of the time this should not be needed.
  
  This option may be specified multiple times. Normally, only the first server will be used with the following servers as fall-back (see T< **bind_timelimit** T> below).
  
  If LDAP lookups are used for host name resolution, any host names should be specified as an IP address or name that can be resolved without using LDAP.

T< **ldap_version** T> *VERSION*
: Specifies the version of the LDAP protocol to use. The default is to use the maximum version supported by the LDAP library.

T< **binddn** T> *DN*
: Specifies the distinguished name with which to bind to the directory server for lookups. The default is to bind anonymously.

T< **bindpw** T> *PASSWORD*
: Specifies the clear text credentials with which to bind. This option is only applicable when used with T< **binddn** T> above. If you set this option you should consider changing the permissions of the T< *nslcd.conf* T> file to only grant access to the root user.

T< **rootpwmoddn** T> *DN*
: Specifies the distinguished name to use when the root user tries to modify a user's password using the PAM module. The PAM module prompts the user for the admin password instead of the user's password.

### Kerberos Authentication Options

T< **krb5_ccname** T> *NAME*
: Set the name for the GSS-API Kerberos credentials cache.

### Search/Mapping Options

T< **base** T> [ *MAP* ] *DN*
: 
  Specifies the base distinguished name (DN) to use as search base. This option may be supplied multiple times and all specified bases will be searched.
  
  A global search base may be specified or a MAP-specific one. If no MAP-specific search bases are defined the global ones are used.
  
  If, instead of a DN, the value *DOMAIN* is specified, the host's DNS domain is used to construct a search base.
  
  If this value is not defined an attempt is made to look it up in the configured LDAP server. Note that if the LDAP server is unavailable during start-up **nslcd** will not start.

T< **scope** T> [ *MAP* ] sub[tree]|one[level]|base
: Specifies the search scope (subtree, one level or base object). The default scope is subtree; base scope is almost never useful for name service lookups.

T< **deref** T> never|searching|finding|always
: Specifies the policy for dereferencing aliases. The default policy is to never dereference aliases.

T< **referrals** T> yes|no
: Specifies whether automatic referral chasing should be enabled. The default behaviour is to chase referrals.

T< **filter** T> *MAP FILTER*
: The *FILTER* is an LDAP search filter to use for a specific map. The default filter is a basic search on the objectClass for the map (e.g. T<(objectClass=posixAccount)T>).

T< **map** T> *MAP ATTRIBUTE NEWATTRIBUTE*
: 
  This option allows for custom attributes to be looked up instead of the default RFC 2307 attributes. The *MAP* may be one of the supported maps below. The *ATTRIBUTE* is the one as used in RFC 2307 (e.g. T<userPasswordT>, T<ipProtocolNumberT> or T<macAddressT>). The *NEWATTRIBUTE* may be any attribute as it is available in the directory.
  
  If the *NEWATTRIBUTE* is presented in quotes (") it is treated as an expression which will be evaluated to build up the actual value used. See the section on attribute mapping expressions below for more details.
  
  Only some attributes for passwd and shadow entries may be mapped with an expression (because other attributes may be used in search filters). For passwd entries the following attributes may be mapped with an expression: T<gidNumberT>, T<gecosT>, T<homeDirectoryT> and T<loginShellT>. For shadow entries the following attributes may be mapped with an expression: T<shadowLastChangeT>, T<shadowMinT>, T<shadowMaxT>, T<shadowWarningT>, T<shadowInactiveT>, T<shadowExpireT> and T<shadowFlagT>.

### Timing/Reconnect Options

T< **bind_timelimit** T> *SECONDS*
: Specifies the time limit (in seconds) to use when connecting to the directory server. This is distinct from the time limit specified in T< **timelimit** T> and affects the setup of the connection only. Note that not all LDAP client libraries have support for setting the connection time out. The default T< **bind_timelimit** T> is 10 seconds.

T< **timelimit** T> *SECONDS*
: Specifies the time limit (in seconds) to wait for a response from the LDAP server. A value of zero (0), which is the default, is to wait indefinitely for searches to be completed.

T< **idle_timelimit** T> *SECONDS*
: Specifies the period if inactivity (in seconds) after which the connection to the LDAP server will be closed. The default is not to time out connections.

T< **reconnect_sleeptime** T> *SECONDS*
: Specifies the number of seconds to sleep when connecting to all LDAP servers fails. By default 1 second is waited between the first failure and the first retry.

T< **reconnect_retrytime** T> *SECONDS*
: Specifies the time after which the LDAP server is considered to be permanently unavailable. Once this time is reached retries will be done only once per this time period. The default value is 10 seconds.

Note that the reconnect logic as described above is the mechanism that is used between **nslcd** and the LDAP server. The mechanism between the NSS client library and **nslcd** is simpler with a fixed compiled-in time out of a 10 seconds for writing to **nslcd** and a time out of 60 seconds for reading answers. **nslcd** itself has a read time out of 0.5 seconds and a write time out of 60 seconds.

### Ssl/Tls Options

T< **ssl** T> on|off|start_tls
: Specifies whether to use SSL/TLS or not (the default is not to). If *start_tls* is specified then StartTLS is used rather than raw LDAP over SSL. Not all LDAP client libraries support both SSL, StartTLS and all related configuration options.

T< **tls_reqcert** T> never|allow|try|demand|hard
: Specifies what checks to perform on a server-supplied certificate. The meaning of the values is described in the ***[ldap.conf](https://linux.die.net/man/5/ldap.conf)** (5)* manual page. At least one of T< **tls_cacertdir** T> and T< **tls_cacertfile** T> is required if peer verification is enabled.

T< **tls_cacertdir** T> *PATH*
: Specifies the directory containing X.509 certificates for peer authentication.

T< **tls_cacertfile** T> *PATH*
: Specifies the path to the X.509 certificate for peer authentication.

T< **tls_randfile** T> *PATH*
: Specifies the path to an entropy source.

T< **tls_ciphers** T> *CIPHERS*
: Specifies the ciphers to use for TLS. See your TLS implementation's documentation for further information.

T< **tls_cert** T> *PATH*
: Specifies the path to the file containing the local certificate for client TLS authentication.

T< **tls_key** T> *PATH*
: Specifies the path to the file containing the private key for client TLS authentication.

### Other Options

T< **pagesize** T> *NUMBER*
: 
  Set this to a number greater than 0 to request paged results from the LDAP server in accordance with RFC2696. The default (0) is to not request paged results.
  
  This is useful for LDAP servers that contain a lot of entries (e.g. more than 500) and limit the number of entries that are returned with one request. For OpenLDAP servers you may need to set T< **sizelimit size.prtotal=unlimited** T> for allowing more entries to be returned over multiple pages.

T< **nss_initgroups_ignoreusers** T> user1,user2,...
: 
  This option prevents group membership lookups through LDAP for the specified users. This can be useful in case of unavailability of the LDAP server. This option may be specified multiple times.
  
  Alternatively, the value T<ALLLOCALT> may be used. With that value nslcd builds a full list of non-LDAP users on startup.

T< **validnames** T> *REGEX*
: 
  This option can be used to specify how user and group names are verified within the system. This pattern is used to check all user and group names that are requested and returned from LDAP.
  
  The regular expression should be specified as a POSIX extended regular expression. The expression itself needs to be separated by slash (/) characters and the 'i' flag may be appended at the end to indicate that the match should be case-insensitive.
  
  The default value is T</^[a-z0-9._@$()][a-z0-9._@$() \~-]*[a-z0-9._@$()~-]?$/iT>

T< **pam_authz_search** T> *FILTER*
: 
  This option allows flexible fine tuning of the authorisation check that should be performed. The search filter specified is executed and if any entries match, access is granted, otherwise access is denied.
  
  The search filter can contain the following variable references: T<$usernameT>, T<$serviceT>, T<$ruserT>, T<$rhostT>, T<$ttyT>, T<$hostnameT>, T<$dnT>, and T<$uidT>. These references are substituted in the search filter using the same syntax as described in the section on attribute mapping expressions below.
  
  For example, to check that the user has a proper authorizedService value if the attribute is present: T<(&(objectClass=posixAccount)(uid=$username) (|(authorizedService=$service)(!(authorizedService=*))))T>
  
  The default behaviour is not to do this extra search and always grant access.

## Supported Maps

The following maps are supported. They are referenced as *MAP* in the options above.

alias[es]
: Mail aliases. Note that most mail servers do not use the NSS interface for requesting mail aliases and parse T< */etc/aliases* T> on their own.

ether[s]
: Ethernet numbers (mac addresses).

group
: Posix groups.

host[s]
: Host names.

netgroup
: Host and user groups used for access control.

network[s]
: Network numbers.

passwd
: Posix users.

protocol[s]
: Protocol definitions (like in T< */etc/protocols* T>).

rpc
: Remote procedure call names and numbers.

service[s]
: Network service names and numbers.

shadow
: Shadow user password information.

## Attribute Mapping Expressions

For some attributes a mapping expression may be used to construct the resulting value. This is currently only possible for attributes that do not need to be used in search filters.

The expressions are a subset of the double quoted string expressions in the Bourne (POSIX) shell. Instead of variable substitution, attribute lookups are done on the current entry and the attribute value is substituted. The following expressions are supported:

T<${attr}T> (or T<$attrT> for short)
: will substitute the value of the attribute

T<${attr:-word}T>
: (use default) will substitbute the value of the attribute or, if the attribute is not set or empty substitute the word

T<${attr:+word}T>
: (use alternative) will substitbute word if attribute is set, otherwise substitute the empty string

The **nslcd** daemon checks the expressions to figure out which attributes to fetch from LDAP. Some examples to demonstrate how these expressions may be used in attribute mapping:

T<"${shadowFlag:-0}"T>
: use the T<shadowFlagT> attribute, using the value 0 as default

T<"${homeDirectory:-/home/$uid}"T>
: use the T<uidT> attribute to build a T<homeDirectoryT> value if that attribute is missing

T<"${isDisabled:+100}"T>
: if the T<isDisabledT> attribute is set, return 100, otherwise leave value empty

## Files

T< */etc/nslcd.conf* T>
: the main configuration file

T< */etc/nsswitch.conf* T>
: Name Service Switch configuration file

## See Also

***[nslcd](https://linux.die.net/man/8/nslcd)** (8)* , ***[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5)*

## Author

This manual was written by Arthur de Jong <[arthur@arthurdejong.org](mailto:arthur@arthurdejong.org)> and is based on the ***[nss_ldap](https://linux.die.net/man/5/nss_ldap)** (5)* manual developed by PADL Software Pty Ltd.
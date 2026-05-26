---
title: "ldap_simple_bind(3): LDAP bind routines - Linux man page"
source: "https://linux.die.net/man/3/ldap_simple_bind"
---

# ldap_simple_bind(3) - Linux man page

## Name

ldap_bind, ldap_bind_s, ldap_simple_bind, ldap_simple_bind_s, ldap_sasl_bind, ldap_sasl_bind_s, ldap_sasl_interactive_bind_s, ldap_parse_sasl_bind_result, ldap_unbind, ldap_unbind_s, ldap_unbind_ext, ldap_unbind_ext_s, ldap_set_rebind_proc - LDAP bind routines

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

```
#include <ldap.h>

int ldap_bind(LDAP *  ld  , const char *  who  , const char *  cred  ,
       int   method  );

int ldap_bind_s(LDAP *  ld  , const char *  who  , const char *  cred  ,
       int   method  );

int ldap_simple_bind(LDAP *  ld  , const char *  who  , const char *  passwd  );

int ldap_simple_bind_s(LDAP *  ld  , const char *  who  , const char *  passwd  );

int ldap_sasl_bind(LDAP *  ld  , const char *  dn  , const char *  mechanism  ,
       struct berval *  cred  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  [], int *  msgidp  );

int ldap_sasl_bind_s(LDAP *  ld  , const char *  dn  , const char *  mechanism  ,
       struct berval *  cred  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  [], struct berval **  servercredp  );

int ldap_parse_sasl_bind_result(LDAP *  ld  , LDAPMessage *  res  ,
       struct berval **  servercredp  , int   freeit  );

int ldap_sasl_interactive_bind_s(LDAP *  ld  , const char *  dn  ,
       const char *  mechs  ,
       LDAPControl *  sctrls  [], LDAPControl *  cctrls  [],
       unsigned   flags  , LDAP_SASL_INTERACT_PROC *  interact  ,
       void *  defaults  );

int (LDAP_SASL_INTERACT_PROC)(LDAP *  ld  , unsigned   flags  , void *  defaults  , void *  sasl_interact  );

int ldap_unbind(LDAP *  ld  );

int ldap_unbind_s(LDAP *  ld  );

int ldap_unbind_ext(LDAP *  ld  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  []);

int ldap_unbind_ext_s(LDAP *  ld  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  []);

int ldap_set_rebind_proc (LDAP *  ld  , LDAP_REBIND_PROC *  ldap_proc  , void *  params  );

int (LDAP_REBIND_PROC)(LDAP *  ld  , LDAP_CONST char *  url  , ber_tag_t   request  , ber_int_t   msgid  , void *  params  );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVl1kH7tFEZAvjdI9omgEJc8CXNQewAKh9-9bpEoQbJrsrTMc9caB9GtHOY1AExo64Jry1BOgZTla08rjACrqtqV-t69AC3YrvuFPwWJCLs_8C34io41VGWW7CZzZnicsOqyAm2u1l42INfEYSMZmRvf54KeHUOGoCvINfpTV6yMK-HrxkKg6xwzJb_hqKHpZJMbQKhd4EbUxQVJMq3Bz_UZzIMgd-BAblDwFK_HfNs7zFdTR1FPfuOvUmueYTzA4CnaZHzWkbWHjl3MVki8qANa_Np3xNaUtljDac4vKCUWDzfqsRvuEigdDXR17JgSQfoAXSLyG6-36um56e96lDJ4YcKivFH9wON0cAJaOyz3lCo4-NZvQBPytCbVubNYr9CauTfBjaLZ2Ec5TngD_gCW1pfrZ-SHSzBtk4k2xWDY5bYKzcLuP1MozKjPHBFYDXxC0qIcmSZ-gVk8ezVARW19TlqAgG8sLVtayBp6FmmENtG4srHnjY6d6rNbfayXkACe-dIVX4LxzD8HA5Mul2OIs2E1Dzn78KCpl_fEGMSyO3OxAneng0ruJibLgv9T7A-mH-AfZgJjidZ-Sk3HyWhvYf9GRZIuHVK00YAUegKwct8LYHFOBxLxR5vP_TXZ15RbSEsa0_4cUOYPfDrDRAevx25kA0mizTSbuN35vVssP2-YDc1amed-maI4CJFMx86JiNqmWF1qZBB9Y9fTbNPqwMhKz39tDByzMPTcQODhCf2BGhXZyBCfY3SmA_VsCQgx2GG5T0DL6S6NyHW_GksVjf0gXyQ0kjygjK8lxGvBlnxNXl8A0mNnPOwSRwCFzxj97fMry4mv6uOcIpDIk14Vn4AAZ4jST1iZn4PIBsKTwySGXiyWiLBGO0Mls_qK1uhyK_k1_WzMrvIhtji-fCGDmpz8Xq8hRTbfY_K1bN2Z-kj2N-NJJX1GFmCMJhIpF4JwKyA7SS3JMfDUGGZpgqKSi8jwKaK5zT85QQ74VdWNxH_FkLFxHcXuLBQSmEsmozeJMtRugyDsHWIINISyhh6aVjPmy1MVxNrm23mCBWGK5OJP9ptxF6TMW2LI3MXpTeclDnL3x3_Q8KQLS3Tyo8RltTRN5RyuANj9k7lVR0oC8U0cScYF-RNSjZXfEaaxyL-gxhRshDUf32VRKBaXGgJiYkS-wurgpVGaieVkj_ghvksI8BemEGowzrqRxAW3rPJUjpndHqy4Hy1MvYWu6dFtjbjUu2N0reCyE29sTzfla5a2jjBb8ZS-MDP0e9633yMteB1VGlG5IyX6ZbCFWdIwa9sOO4gB7CRZ0doIo8TziAqUmrgE-TsKi8wDp102AJYSZRA-8xWuAYxKlGkKcdk9iHkknzeBc-3H2BAumf-ed4ViUdPezYlBlM6yRfo3IhyTTSyv_Aknm6WOQAsl9WUWPdpRTnMuUkcvx6JLGqaw0bjubRPKhofUzVbRk2Kjfd1skZlKUGub4EQjky0lwgsNtW072z4Obo0De5cMXG34aQU07ZLyUXsOxxRXPrkDvsuGfYIT71MTD0ciZszm-cYEAHGT21qakh-gS4DWbcJmf_oWVUrHC5XRw7EaCCBypH6LjWDrwh-BdU_RAifRV01lwgxJTCVT4QHCTHJnlmjEDClb0w-wNvwIkVT3YsSyDTM1guW1HGsm6-z5SRK89l0MNcL5QX2MFuW0XgcLxSIZPmE3MY1qhwoRgHN18IYTkUaLzt_FlG48C6Vp4NQhfOJDDsbnuihZktdTNZIXchA3f-0iNnxxrTPnfj__GYVqZtRn6LnbjGISxter27pwgyijkc_jb2I_Q3od1dA_7i5hmRyeEsJhAQ44VVbifDTP7DQWVXv8qn2gbuCNTUcuf4wkBLzOG49GMIU3GCNpwmya9Q6CJEoAe7waUBHKZLdWvX6c_llLUi-F_nclDxeFQfOs8kic8zXjSe-sOGDawT8NIh22nGJhqwfTzSJzYj46V4NQ2FDkuSTQiwjXgupxOEhktwJro-2vAUBjWF0NsnrQmL4n8JGKWNEhvMxhO6x1b8awe4WeyaM0vquGdByQbB0bXYEqENPOxbc8KqXIkKNv4OdEUnXKmu75oc_uheXGzLb2Fi2uEXOttly_PfRUh31XJKvjcc7NI1Aas_Ecs9wQOGL0ns4CidkTwMZgirPumIpTAZavYKNMGY-Xd4gYc3JXAyzLEHTh67AovyNNvsD-VqjZoGIt5jCIP8k35CUxNWOH4Yt5sNHwv5fx-n4wDcQiodkRgpHR4HAoeT9Mi7-8aP7EBfdmr65cBir_0L5t2Mew-hLCTehvx0IimDXX4KVqu587d-lSnbkPxuiU2wsYnoa9zB3XSQb_f5Zxv5WmIUvUqFxdqxYa4ekVxnxe8udSRHb3040H_KLtl1JV6StXPFrI2emPNkfQbaNAbnpmT0_d57qBl8DCz3wBVI-keOs_SpdzVR8l9cfLdePLZSXkNiDy9E124-IxHe1H9S_V4akFA3mtHmgyHNHFeXGSC0l4Ts&opi=122715837)Learn moreReplayLearn more

These routines provide various interfaces to the LDAP bind operation. After an association with an LDAP server is made using **[ldap_init](https://linux.die.net/man/3/ldap_init)** (3), an LDAP bind operation should be performed before other operations are attempted over the connection. An LDAP bind is required when using Version 2 of the LDAP protocol; it is optional for Version 3 but is usually needed due to security considerations.

There are three types of bind calls, ones providing simple authentication, ones providing SASL authentication, and general routines capable of doing either simple or SASL authentication.

**SASL** (Simple Authentication and Security Layer) that can negotiate one of many different kinds of authentication. Both synchronous and asynchronous versions of each variant of the bind call are provided. All routines take *ld* as their first parameter, as returned from **[ldap_init](https://linux.die.net/man/3/ldap_init)** (3).

## Simple Authentication

The simplest form of the bind call is **ldap_simple_bind_s()** . It takes the DN to bind as in *who* , and the userPassword associated with the entry in *passwd* . It returns an LDAP error indication (see **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3)). The **ldap_simple_bind()** call is asynchronous, taking the same parameters but only initiating the bind operation and returning the message id of the request it sent. The result of the operation can be obtained by a subsequent call to **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3).

## General Authentication

The **ldap_bind()** and **ldap_bind_s()** routines can be used when the authentication method to use needs to be selected at runtime. They both take an extra *method* parameter selecting the authentication method to use. It should be set to LDAP_AUTH_SIMPLE to select simple authentication. **ldap_bind()** returns the message id of the request it initiates. **ldap_bind_s()** returns an LDAP error indication.

## Sasl Authentication

For SASL binds the server always ignores any provided DN, so the *dn* parameter should always be NULL. **ldap_sasl_bind_s** () sends a single SASL bind request with the given SASL *mechanism* and credentials in the *cred* parameter. The format of the credentials depends on the particular SASL mechanism in use. For mechanisms that provide mutual authentication the server's credentials will be returned in the *servercredp* parameter. The routine returns an LDAP error indication (see **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3)). The **ldap_sasl_bind** () call is asynchronous, taking the same parameters but only sending the request and returning the message id of the request it sent. The result of the operation can be obtained by a subsequent call to **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3). The result must be additionally parsed by **ldap_parse_sasl_bind_result** () to obtain any server credentials sent from the server.

Many SASL mechanisms require multiple message exchanges to perform a complete authentication. Applications should generally use **ldap_sasl_interactive_bind_s** () rather than calling the basic **ldap_sasl_bind** () functions directly. The *mechs* parameter should contain a space-separated list of candidate mechanisms to use. If this parameter is NULL or empty the library will query the supportedSASLMechanisms attribute from the server's rootDSE for the list of SASL mechanisms the server supports. The *flags* parameter controls the interaction used to retrieve any necessary SASL authentication parameters and should be one of:

LDAP_SASL_AUTOMATIC
: use defaults if available, prompt otherwise

LDAP_SASL_INTERACTIVE
: always prompt

LDAP_SASL_QUIET
: never prompt

The *interact* function uses the provided *defaults* to handle requests from the SASL library for particular authentication parameters. There is no defined format for the *defaults* information; it is up to the caller to use whatever format is appropriate for the supplied *interact* function. The *sasl_interact* parameter comes from the underlying SASL library. When used with Cyrus SASL this is an array of **sasl_interact_t** structures. The Cyrus SASL library will prompt for a variety of inputs, including:
SASL_CB_GETREALM
: the realm for the authentication attempt

SASL_CB_AUTHNAME
: the username to authenticate

SASL_CB_PASS
: the password for the provided username

SASL_CB_USER
: the username to use for proxy authorization

SASL_CB_NOECHOPROMPT
: generic prompt for input with input echoing disabled

SASL_CB_ECHOPROMPT
: generic prompt for input with input echoing enabled

SASL_CB_LIST_END
: indicates the end of the array of prompts

See the Cyrus SASL documentation for more details.

## Rebinding

The **ldap_set_rebind_proc** function() sets the process to use for binding when an operation returns a referral. This function is used when an application needs to bind to another server in order to follow a referral or search continuation reference.

The function takes *ld* , the *rebind* function, and the *params* , the arbitrary data like state information which the client might need to properly rebind. The LDAP_OPT_REFERRALS option in the *ld* must be set to ON for the libraries to use the rebind function. Use the **ldap_set_option** function to set the value.

The rebind function parameters are as follows:

The *ld* parameter must be used by the application when binding to the referred server if the application wants the libraries to follow the referral.

The *url* parameter points to the URL referral string received from the LDAP server. The LDAP application can use the **[ldap_url_parse](https://linux.die.net/man/3/ldap_url_parse)** (3) function to parse the string into its components.

The *request* parameter specifies the type of request that generated the referral.

The *msgid* parameter specifies the message ID of the request generating the referral.

The *params* parameter is the same value as passed originally to the **ldap_set_rebind_proc** () function.

The LDAP libraries set all the parameters when they call the rebind function. The application should not attempt to free either the ld or the url structures in the rebind function.

The application must supply to the rebind function the required authentication information such as, user name, password, and certificates. The rebind function must use a synchronous bind method.

## Unbinding

The **ldap_unbind()** call is used to unbind from the directory, terminate the current association, and free the resources contained in the *ld* structure. Once it is called, the connection to the LDAP server is closed, and the *ld* structure is invalid. The **ldap_unbind_s()** call is just another name for **ldap_unbind()** ; both of these calls are synchronous in nature.

The **ldap_unbind_ext()** and **ldap_unbind_ext_s()** allows the operations to specify controls.

## Errors

Asynchronous routines will return -1 in case of error, setting the *ld_errno* parameter of the *ld* structure. Synchronous routines return whatever *ld_errno* is set to. See **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3) for more information.

## Notes

If an anonymous bind is sufficient for the application, the rebind process need not be provided. The LDAP libraries with the LDAP_OPT_REFERRALS option set to ON (default value) will automatically follow referrals using an anonymous bind.

If the application needs stronger authentication than an anonymous bind, you need to provide a rebind process for that authentication method. The bind method must be synchronous.

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3), **[ldap_open](https://linux.die.net/man/3/ldap_open)** (3), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3), **[ldap_url_parse](https://linux.die.net/man/3/ldap_url_parse)** (3) **RFC 4422** ([http://www.rfc-editor.org](http://www.rfc-editor.org/)), **Cyrus SASL** ([http://asg.web.cmu.edu/sasl/](http://asg.web.cmu.edu/sasl/))

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.
---
title: pam_mapi(8) - Linux man pagetemutemu
source: "https://linux.die.net/man/8/pam_mapi"
---

# pam_mapi(8) - Linux man page

## Name

pam_mapi - Module for authentication via MAPI against a Zarafa server

## Synopsis

**pam_mapi.so** [socket=http://localhost:236/zarafa] [try_first_pass] [use_first_pass] [quiet] [debug]

## Description

The pam_mapi module is used to verify a username/password pair via MAPI in SOAP against a Zarafa server of the Zarafa Collaboration Platform.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLMDR1tZbESlCpfV-bEy3w&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ3oLqyAlz48TsrMoiHq8JB70Y4wvxy8U7ixaiK0fPu3sXnDN22VcXyFNsa_zz5G74bhZCtsu-amPvUJ_gyGdVlNmtyiQ)

**socket=** http://localhost:236/zarafa

> Use the socket http://localhost:236/zarafa for the Zarafa login. This also can be HTTPS if the Zarafa server is not running on the same machine. The default socket http://localhost:236/zarafa is used, if none has been set.
> 
> Be very careful when specifying the UNIX socket here, because the default Zarafa configuration option **local_admin_users** in */etc/zarafa/server.cfg* contains the root user and saslauthd runs as root user by default, too. In this case, any authentication would succeed, even if wrong credentials are provided, which could make the SMTP service an open relay.

**try_first_pass**

> Use the authentication token previously obtained by another module that did the conversation with the application. If this token can not be obtained then the module will try to converse. This option can be used for stacking different modules that need to deal with the authentication tokens.

**use_first_pass**

> Use the authentication token previously obtained by another module that did the conversation with the application. If this token can not be obtained then the module will fail. This option can be used for stacking different modules that need to deal with the authentication tokens.

**quiet**

> Do not treat **MAPI_E_LOGON_FAILED** authentication failures as errors that need to be logged to ***[syslog](https://linux.die.net/man/3/syslog)** (3)* . This option can be used for stacking different modules, because the existence of an account can be only assured after a succeeded authentication due to limited PAM account functionality.

**debug**

> Turns on debugging via ***[syslog](https://linux.die.net/man/3/syslog)** (3)* .

Invalid arguments are logged with ***[syslog](https://linux.die.net/man/3/syslog)** (3)* .

## Module Types Provided

The **auth** and **account** module types are provided.

## Return Values

PAM_AUTHINFO_UNAVAIL

> Authentication service cannot retrieve authentication info.

PAM_AUTHTOK_ERR

> Authentication token manipulation error.

PAM_AUTHTOK_RECOVERY_ERR

> Authentication information cannot be recovered.

PAM_AUTH_ERR

> Authentication failure.

PAM_IGNORE

> Ignore this module.

PAM_SERVICE_ERR

> Error in service module.

PAM_SUCCESS

> Success.

## Examples

The most typical usage in */etc/pam.d/smtp* when authenticating only against Zarafa users would be:

> ```
> #%PAM-1.0
> auth       required     pam_mapi.so try_first_pass
> account    required     pam_mapi.so
> ```

Another common usage in */etc/pam.d/smtp* could be authenticating against Linux system and Zarafa users:

> ```
> #%PAM-1.0
> auth       sufficient   pam_mapi.so try_first_pass quiet
> auth       include      password-auth
> account    sufficient   pam_mapi.so
> account    include      password-auth
> ```

Keep in mind while editing, that */etc/pam.d/smtp* could be a symbolic link at various Linux systems.

## See Also

***[pam.conf](https://linux.die.net/man/5/pam.conf)** (5)* , ***[pam.d](https://linux.die.net/man/5/pam.d)** (5)* , ***[pam](https://linux.die.net/man/8/pam)** (8)* , ***[zarafa-server.cfg](https://linux.die.net/man/5/zarafa-server.cfg)** (5)* , ***[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1)* , ***[saslauthd](https://linux.die.net/man/8/saslauthd)** (8)*

## Author

pam_mapi was written by Robert Scheck <[zarafa@robert-scheck.de](mailto:zarafa@robert-scheck.de)>.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLMDR1tZbESlCpfV-bEy3w&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlLzyGSw7hAO-182MmmrCGjYTZYkMKjO55zDAYk0-c5QiSwLxFN9O3kCPU7hSVcFVOpnVW6zF90HXyOoOuWwEsalXD_Q)
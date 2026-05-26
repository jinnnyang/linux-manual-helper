---
title: sgepasswd(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/sgepasswd"
---

# sgepasswd(1) - Linux man page

## Name

sgepasswd - Modify the Sun Grid Engine password file of Sun Grid Engine

## Syntax

**sgepasswd** [[ **-D domain** ] **-d user** ]

**sgepasswd** [ **-D domain** ] [ **user** ]

## Description

*sgepasswd* modifies the Sun Grid Engine password file **sgepasswd** (5).

This file contains a list of usernames and their windows password in encrypted form. **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8) and **[sge_shepherd](https://linux.die.net/man/8/sge_shepherd)** (8) on hosts running Microsoft Windows as operating systems use this information to start jobs for a certain user.

Each user can use the *sgepasswd* application to add a new entry for the own user account. It is also possible to change the stored password with *sgepasswd* as far as the user knows the old one.

The root user additionally has the permission to change the password entries for other user accounts. Root can also delete existing entries.

The *sgepasswd* binary is only available on non-Windows hosts.

## Options

**-D domain**

: Per default *sgepasswd* will add/modify the current Unix username without domain specification. This switch can be used to add a domain specification in front of the current user name. Consult your Microsoft Windows documentation to get more information about domain users.

**-d user**
: Only root can use this parameter to delete entries from the **sgepasswd** (5) file.

**-help**

Prints a listing of all options.

## Environmental Variables

**SGE_CERTFILE**

Specifies the location of public key file. Per default *sgepasswd* will use the file $SGE_ROOT/$SGE_CELL/common/sgeCA/certs/cert.pem

**SGE_KEYFILE**

If set, specifies the location of the private key file. Default is /var/sgeCA/port${SGE_QMASTER_PORT}/${SGE_CELL}/private/key.pem

**SGE_RANDFILE**

If set, specifies the location of the seed used to create encrypted versions of user passwords. Default is /var/sgeCA/port${SGE_QMASTER_PORT}/${SGE_CELL}/private/rand.seed

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **sgepasswd** (5)

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.

## Referenced By

**[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_sgepasswd](https://linux.die.net/man/5/sge_sgepasswd)** (5) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL5YJ2gf-j52obQETscBegE&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)
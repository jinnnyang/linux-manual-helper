---
title: reassign_owned(7) - Linux man pagetemu
source: "https://linux.die.net/man/7/reassign_owned"
---

# reassign_owned(7) - Linux man page

## Name

REASSIGN OWNED - change the ownership of database objects owned by a database role

## Synopsis

```
REASSIGN OWNED BY  old_role  [, ...] TO  new_role
```

## Description

**REASSIGN OWNED** instructs the system to change the ownership of the database objects owned by one of the old_roles, to new_role.

## Parameters

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAPJjDLqCEiu-tNUnLw-UXY&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS5e7ChjJG3y5a5ZW8cTQkH23Mxi_vGXfDsgIROljEDI__7r0ZwiTXN8pOwbV-P-5ll7MUD-mgnEMQuKh7K75rN6uQOlg)

*old_role*

: The name of a role. The ownership of all the objects in the current database owned by this role will be reassigned to *new_role* .

*new_role*
: The name of the role that will be made the new owner of the affected objects.

## Notes

**REASSIGN OWNED** is often used to prepare for the removal of one or more roles. Because **REASSIGN OWNED** only affects the objects in the current database, it is usually necessary to execute this command in each database that contains objects owned by a role that is to be removed.

The DROP OWNED [ **[drop_owned](https://linux.die.net/man/7/drop_owned)** (7)] command is an alternative that drops all the database objects owned by one or more roles.

The **REASSIGN OWNED** command does not affect the privileges granted to the old_roles in objects that are not owned by them. Use **DROP OWNED** to revoke those privileges.

## Compatibility

The **REASSIGN OWNED** statement is a PostgreSQL extension.

## See Also

DROP OWNED [ **[drop_owned](https://linux.die.net/man/7/drop_owned)** (7)], DROP ROLE [ **[drop_role](https://linux.die.net/man/7/drop_role)** (7)]
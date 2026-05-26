---
title: "rel(4): Release resource file - Linux man page"
source: "https://linux.die.net/man/4/rel"
---

# rel(4) - Linux man page

## Name

rel - Release resource file

## Description

The *release resource file* specifies which applications are are included in a release (system) based on Erlang/OTP.

This file is used by the functions in *systools* when generating start scripts ( *.script* , *.boot* ) and release upgrade files ( *relup* ).

## File Syntax

The release resource file should be called *Name.rel* .

The *.rel* file contains one single Erlang term, which is called a *release specification* . The file has the following syntax:

```
{release, {RelName,Vsn}, {erts, EVsn},
  [{Application, AppVsn} |
   {Application, AppVsn, Type} |
   {Application, AppVsn, IncApps} |
   {Application, AppVsn, Type, IncApps}]}.
```

> *
> : *RelName = string()* is the name of the release.
> 
> *
> : *Vsn = string()* is the version of the release.
> 
> *
> : *EVsn = string()* is the version of ERTS the release is intended for.
> 
> *
> : *Application = atom()* is the name of an application included in the release.
> 
> *
> : *AppVsn = string()* is the version of an application included in the release.
> 
> *
> : *Type = permanent | transient | temporary | load | none* is the start type of an application included in the release.
> 
> If *Type = permanent | transient | temporary* , the application will be loaded and started in the corresponding way, see ***[application](https://linux.die.net/man/3/application)** (3)* . If *Type = load* , the application will only be loaded. If *Type = none* , the application will be neither loaded nor started, although the code for its modules will be loaded. Defaults to *permanent*

*
: *IncApps = [atom()]* is a list of applications that are included by an application included in the release.

The list must be a subset of the included applications specified in the application resource file ( *Application.app* ) and overrides this value. Defaults to the empty list.

> Note:

The list of applications must contain the *kernel* and *stdlib* applications.

## See Also

***[application](https://linux.die.net/man/3/application)** (3)* , ***[relup](https://linux.die.net/man/4/relup)** (4)* , ***[systools](https://linux.die.net/man/3/systools)** (3)*

## Referenced By

**[release_handler](https://linux.die.net/man/3/release_handler)** (3), **[reltool](https://linux.die.net/man/3/reltool)** (3)
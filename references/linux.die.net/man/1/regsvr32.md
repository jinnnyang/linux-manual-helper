---
title: "regsvr32(1): Wine DLL Registration Server - Linux man page"
source: "https://linux.die.net/man/1/regsvr32"
---

# regsvr32(1) - Linux man page

## Name

regsvr32 - Wine DLL Registration Server

## Synopsis

**regsvr32 [/u] [/s] [/n] [/i [:cmdline]] dllname**

## Description

**regsvr32** is the Wine dll registration server, designed to be compatible with its Microsoft Windows counterpart. By default, it will register the given dll.

## Commands

/u dllname
: Unregister the specified dll.

/s
: Run regsvr32 silently (will not show any GUI dialogs).

/i
: Call DllInstall passing it an optional [cmdline]. When used with /u calls DllUninstall.

/n
: Do not call DllRegisterServer; this option must be used with [/i].

## See Also

*****[wine](https://linux.die.net/man/1/wine)** (1)***
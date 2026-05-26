---
title: "xrdp(8): Remote Desktop Protocol server - Linux man page"
source: "https://linux.die.net/man/8/xrdp"
---

# xrdp(8) - Linux man page

## Name

**xrdp** - a Remote Desktop Protocol (RDP) server

## Syntax

xrdp [ --nodaemon | --kill | --help ]

## Description

**xrdp** is a Remote Desktop Protocol (RDP) Server.  
Unlike Windows NT/2000/2003 server, **xrdp** will not display a Windows desktop but an X window desktop to the user.

It can also be used as a VNC->RDP bridge.

## Options

**-n** , **--nodaemon**
: Starts **xrdp** in foreground instead of starting it as a daemon.

**-k** , **--kill**
: Kills running **xrdp** daemon.

**-h** , **--help**
: Output help information and exit.

## Files

${XRDP_BIN_DIR}/xrdp  
${XRDP_CFG_DIR}/xrdp.ini  
${XRDP_LOG_DIR}/xrdp.log  
${XRDP_PID_DIR}/xrdp.pid

## Authors

Jay Sorg <[jsorg71@users.sourceforge.net](mailto:jsorg71@users.sourceforge.net)>  
Simone Fedele <[ilsimo@users.sourceforge.net](mailto:ilsimo@users.sourceforge.net)>

## See Also

***[xrdp.ini](https://linux.die.net/man/5/xrdp.ini)** (5) **[sesman](https://linux.die.net/man/8/sesman)** (8) **[sesman.ini](https://linux.die.net/man/5/sesman.ini)** (5) **[sesrun](https://linux.die.net/man/8/sesrun)** (8)*

for more info on **xrdp** see [http://xrdp.sf.net](http://xrdp.sf.net/)
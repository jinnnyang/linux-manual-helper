---
title: "xrdp-sesman(8): xrdp session manager - Linux man page"
source: "https://linux.die.net/man/8/xrdp-sesman"
---

# xrdp-sesman(8) - Linux man page

## Name

**sesman** - ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* session manager

## Syntax

sesman [ --nodaemon | --kill | --help ]

## Description

**sesman** is ***[xrdp](https://linux.die.net/man/8/xrdp)** (8)* session manager.  
It manages user sessions by authenticating the user and starting the appropriate Xserver

## Options

**-n** , **--nodaemon**
: Starts **sesman** in foreground instead of starting it as a daemon.

**-k** , **--kill**
: Kills running **sesman** daemon.

**-h** , **--help**
: Output help information and exit.

## Files

${SESMAN_BIN_DIR}/sesman  
${SESMAN_BIN_DIR}/sesrun  
${SESMAN_CFG_DIR}/sesman.ini  
${SESMAN_LOG_DIR}/sesman.log  
${SESMAN_PID_DIR}/sesman.pid

## Authors

Jay Sorg <[jsorg71@users.sourceforge.net](mailto:jsorg71@users.sourceforge.net)>  
Simone Fedele <[ilsimo@users.sourceforge.net](mailto:ilsimo@users.sourceforge.net)>

## See Also

***[sesman.ini](https://linux.die.net/man/5/sesman.ini)** (5) **[sesrun](https://linux.die.net/man/8/sesrun)** (8) **[xrdp](https://linux.die.net/man/8/xrdp)** (8) **[xrdp.ini](https://linux.die.net/man/5/xrdp.ini)** (5)*

for more info on **xrdp** see [http://xrdp.sf.net](http://xrdp.sf.net/)
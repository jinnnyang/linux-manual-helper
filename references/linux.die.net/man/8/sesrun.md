---
title: "sesrun(8): sesman session launcher - Linux man page"
source: "https://linux.die.net/man/8/sesrun"
---

# sesrun(8) - Linux man page

## Name

**sesrun** - ***[sesman](https://linux.die.net/man/8/sesman)** (8)* session launcher

## Syntax

sesrun <server> <username> <password> <width> <height> <bpp>

## Description

**sesrun** starts a session using ***[sesman](https://linux.die.net/man/8/sesman)** (8)* .  
This is a tool useful for testing, it simply behaves like xrdp when some user logs in a new session and authenticates, thus starting a new session.

## Options

<server>
: Server on which sesman is running

<username>
: user name of the session being started

<password>
: user password

<width>
: Screen width

<height>
: Screen height

<bpp>
: Session color depth

## Files

${SESMAN_BIN_DIR}/sesman  
${SESMAN_BIN_DIR}/sesrun

## Authors

Jay Sorg <[jsorg71@users.sourceforge.net](mailto:jsorg71@users.sourceforge.net)>  
Simone Fedele <[ilsimo@users.sourceforge.net](mailto:ilsimo@users.sourceforge.net)>

## See Also

***[sesman](https://linux.die.net/man/8/sesman)** (8) **[sesman.ini](https://linux.die.net/man/5/sesman.ini)** (5) **[xrdp](https://linux.die.net/man/8/xrdp)** (8) **[xrdp.ini](https://linux.die.net/man/5/xrdp.ini)** (5)*

for more info on **xrdp** see [http://xrdp.sf.net](http://xrdp.sf.net/)
---
title: get_refresh_rate(3) - Linux man page
source: "https://linux.die.net/man/3/get_refresh_rate"
---

# get_refresh_rate(3) - Linux man page

## Name

get_refresh_rate - Returns the current refresh rate. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int get_refresh_rate(void);**

## Description

Returns the current refresh rate, if known (not all drivers are able to report this information). Returns zero if the actual rate is unknown.

## See Also

***[request_refresh_rate](https://linux.die.net/man/3/request_refresh_rate)** (3)*
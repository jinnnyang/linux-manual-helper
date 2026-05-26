---
title: cp_client_ssl_init(3) - Linux man page
source: "https://linux.die.net/man/3/cp_client_ssl_init"
---

# cp_client_ssl_init(3) - Linux man page

## Name

cp_client_ssl_init, cp_client_ssl_shutdown - tcp client ssl initialization / shutdown functions

## Synopsis

#include <cprops/client.h>

**void cp_client_ssl_init();**

**void cp_client_ssl_shutdown();**

## Description

Programs using ssl client api functions must call **cp_client_ssl_init** before creating a client structure and **cp_client_ssl_shutdown** to perform cleanup.

## Referenced By

**[cp_client](https://linux.die.net/man/3/cp_client)** (3)
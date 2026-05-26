---
title: "cp_client_connect(3): establish tcp connection - Linux man page"
source: "https://linux.die.net/man/3/cp_client_connect"
---

# cp_client_connect(3) - Linux man page

## Name

cp_client_connect - establish a tcp connection

## Synopsis

#include <cprops/client.h>

**int cp_client_connect(cp_client *** *client* **);**

## Description

**cp_client_connect** attempts to establish the connection described by a **cp_client** created with **cp_client_create** or **cp_client_create_ssl** . By default as many as three retries may be made. This value may be set by calling **cp_client_set_retry** .

For ssl sockets, once the tcp connection is established, an ssl handshake will be attempted and the server certificate will be verified on success. On verification failure the connection will fail or succeed depending on the verification mode requested when creating the cp_client structure. The certificate presented by the server in the ssl handshake process may be retrieved and examined by calling **cp_client_get_server_certificate** .

**cp_client_verify_hostname** may be used to check whether the host name given in the server certificate matches the host name used for the connection.

Successful calls to **cp_client_connect** should be matched with a call to **cp_client_close** once the communication is done.

## Return Value

**cp_client_connect** returns zero on success or -1 on failure. **cp_client_connect_ssl** returns zero on success, -1 on failure or a positive number indicating a verification error if the ssl handshake succeeds but the server certificate does not verify. Positive return codes match the description for the openssl command line utility ***[verify](https://linux.die.net/man/1/verify)** (1)* , with the added semantic of X509_V_ERR_APPLICATION_VERIFICATION possibly indicating that no server certificate was presented.

## See Also

***[cp_client_set_retry](https://linux.die.net/man/3/cp_client_set_retry)** (3)* , ***[cp_client_get_server_certificate](https://linux.die.net/man/3/cp_client_get_server_certificate)** (3)* , ***[cp_client_verify_hostname](https://linux.die.net/man/3/cp_client_verify_hostname)** (3)* , ***[cp_client_set_retry](https://linux.die.net/man/3/cp_client_set_retry)** (3)* , ***[cp_client_close](https://linux.die.net/man/3/cp_client_close)** (3) **[verify](https://linux.die.net/man/1/verify)** (1)*

## Referenced By

**[cp_client](https://linux.die.net/man/3/cp_client)** (3), **[cp_client_create](https://linux.die.net/man/3/cp_client_create)** (3)
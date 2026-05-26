---
title: "cp_client(3): tcp client api - Linux man page"
source: "https://linux.die.net/man/3/cp_client"
---

# cp_client(3) - Linux man page

## Name

cp_client - tcp client api

## Synopsis

#include <cprops/client.h>

**cp_client *cp_client_create(char *** *host* **, int** *port* **);  
void cp_client_destroy(cp_client *** *client* **);  
void cp_client_set_retry(cp_client *** *client* **, int** *retry_count* **);  
int cp_client_connect(cp_client *** *client* **);  
int cp_client_close(cp_client *** *client* **);  
int cp_client_read(cp_client *** *client* **, char *** *buf* **, int** *len* **);  
int cp_client_read_string(cp_client *** *client* **, cp_string *** *str* **, int** *len* **);  
int cp_client_write(cp_client *** *client* **, char *** *buf* **, int** *len* **);  
int cp_client_write_string(cp_client *** *client* **, cp_string *** *str* **);**

**SSL specific functions**

**void cp_client_ssl_init();  
void cp_client_ssl_shutdown();  
cp_client *cp_client_create_ssl(char *host, int** *port* **,**

**char *** *CA_file* **, char *** *CA_directory* **, int** *verification_mode* **);  
int cp_client_verify_hostname(cp_client *** *client* **);  
X509 *cp_client_get_server_certificate(cp_client *** *client* **);**

## Description

cp_client is a tcp client socket. **cp_client_create** or **cp_client_create_ssl** create a socket to connect to the specified host and port, **cp_client_connect** attempt to create the connection, **cp_client_close** closes the connection and **cp_client_destroy** deallocates the client structure. Once a connection has been established **cp_client_read** or **cp_client_read_string** may be used to read from the open connection and **cp_client_write** or **cp_client_write_string** may be used to write.

SSL functionality is implemented using the openssl api. Functions specific to secure connections are available if the libcprops installation was configured to use ssl.

For more on specific functions see the individual function man pages.

## See Also

**[cp_client_ssl_init](https://linux.die.net/man/3/cp_client_ssl_init)** (3), **[cp_client_create](https://linux.die.net/man/3/cp_client_create)** (3), **[cp_client_destroy](https://linux.die.net/man/3/cp_client_destroy)** (3), **[cp_client_set_retry](https://linux.die.net/man/3/cp_client_set_retry)** (3), **[cp_client_connect](https://linux.die.net/man/3/cp_client_connect)** (3), **[cp_client_verify_hostname](https://linux.die.net/man/3/cp_client_verify_hostname)** (3), **[cp_client_read](https://linux.die.net/man/3/cp_client_read)** (3), **[cp_client_write](https://linux.die.net/man/3/cp_client_write)** (3), **[cp_client_close](https://linux.die.net/man/3/cp_client_close)** (3)

## Referenced By

**[cprops](https://linux.die.net/man/3/cprops)** (3)
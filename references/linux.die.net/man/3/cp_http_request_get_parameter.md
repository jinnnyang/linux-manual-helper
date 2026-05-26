---
title: cp_http_request_get_parameter(3) - Linux man page
source: "https://linux.die.net/man/3/cp_http_request_get_parameter"
---

# cp_http_request_get_parameter(3) - Linux man page

## Name

cp_http_request - http request descriptor

## Synopsis

#include <cprops/http.h>

**char *cp_http_request_get_header(cp_http_request *** *req* **, char *** *name* **);**

**char *cp_http_request_get_parameter(cp_http_request *** *req* **, char *** *name* **);**

**cp_http_session ***

: **cp_http_request_get_session(cp_http_request *** *request* **,**

**int** *create* **);**

**void cp_http_request_dump(cp_http_request *** *req* **);**

## Description

When a cp_httpsocket receives a request for a certain service, the request headers and GET or POST variables issued by the remote client are parsed into a request descriptor that is passed to the service handler.

**cp_http_request_get_header** retrieves the value of an HTTP header from the request descriptor.

**cp_http_request_get_parameter** retrieves the value of a GET or POST CGI variable.

**cp_http_request_get_session** returns a cp_http_session object for the given request if one exists. If no active session exists and the *create* parameter is non-zero, a new session is created. See **[cp_http_session](https://linux.die.net/man/3/cp_http_session)** (3) for details of session creation and initialization.

**cp_http_request_dump** dumps the request content to the standard output stream.

## Return Value

**cp_http_request_get_header** and **cp_http_request_get_parameter** return the value set for the *name* parameter or header or NULL if no value is set.

## See Also

**[cp_httpsocket](https://linux.die.net/man/3/cp_httpsocket)** (3), **[cp_http_response](https://linux.die.net/man/3/cp_http_response)** (3), **[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3), **[cp_http_session](https://linux.die.net/man/3/cp_http_session)** (3)
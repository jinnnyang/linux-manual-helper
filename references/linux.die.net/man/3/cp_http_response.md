---
title: "cp_http_response(3): http response descriptor - Linux man page"
source: "https://linux.die.net/man/3/cp_http_response"
---

# cp_http_response(3) - Linux man page

## Name

cp_http_response - http response descriptor

## Synopsis

#include <cprops/http.h>

**cp_http_status_code**

: 
  **cp_http_response_get_status(cp_http_response *** *response* **);**
  
  **char *cp_http_response_get_content_type(cp_http_response *** *response* **);**
  
  **char *cp_http_response_get_header(cp_http_response *** *response* **,**

**char *** *name* **);**

**cp_vector ***

: 
  **cp_http_response_get_header_names(cp_http_response *** *response* **);**
  
  **cp_string *cp_http_response_get_content(cp_http_response *** *response* **);**
  
  **cp_http_status_code cp_http_response_set_status(cp_http_response *** *response* **,**

**cp_http_status_code** *status* **);**

**cp_http_content_type**

: **cp_http_response_set_content_type(cp_http_response *** *response* **,**

**cp_http_content_type** *type* **);**

**void cp_http_response_set_content_type_string**

: 
  **(cp_http_response *** *response* **, char *** *content_type_lit* **);**
  
  **void *cp_http_response_set_header(cp_http_response *** *response* **,**

**char *** *name* **, char *** *value* **);**

**char *cp_http_response_set_body(cp_http_response *** *response* **,**

**char *** *body* **);**

**void cp_http_response_set_content(cp_http_response *** *response* **,**

**cp_string *** *content* **);**

**void cp_http_response_set_connection_policy(cp_http_response *** *response* **,**

**connection_policy** *policy* **);**

**int cp_http_response_set_cookie(cp_http_response *** *response* **,**

**char *** *name* **, char *** *content* **, char *** *host* **, char *** *path* **, long** *validity* **, int** *secure* **);**

## Description

the cp_http_response object represents an http server response and are used in the context of the cp_httpsocket api, to generate an HTTP response to a client, and in the context of the cp_httpclient api to represent an HTTP response read from a remote server.

Client oriented functions are: **  
cp_http_response_get_status** returns the server HTTP status code. **  
cp_http_response_get_content_type** returns a content type literal, if given by the server, or NULL none was given. **  
cp_http_response_get_header** returns the value for the header *name* or NULL if no such header was given. **  
cp_http_response_get_header_names** returns a cp_vector containing all header names or NULL if the server returned no headers or on internal memory allocation failure. **  
cp_httpresponse_get_content** returns a cp_string containing the content for this response.

The rest of this document addresses the usage of cp_http_response in the server context.

Connections accepted by a cp_httpsocket are delegated to a cp_http_service handler with a pre-allocated **cp_http_response** struct to wrap the request response.

**cp_http_response_set_status** sets the status code of the response. For a list of status codes and their usage see RFC 2616.

**cp_http_response_set_content_type** sets the Content-Type header with the specified *cp_http_content_type* code. **cp_http_response_set_content_type_string** allows setting an arbitrary string to be written as "Content-Type".

**cp_response_set_header** sets the header *name* to the value *value* .

**cp_response_set_body** sets the content of the response body to the null terminated string *body* . **cp_http_response_set_content** accepts a **[cp_string](https://linux.die.net/man/3/cp_string)** (3) parameter allowing binary content, and overrides cp_response_set_body.

**cp_http_response_set_connection_policy** sets the "Connection" header to "Close" or "Keep-Alive", or to the default for the http version specified by the request.

If configured with support for cookies, **cp_http_response_set_cookie** adds a "Set-Cookie" header with the speicifed attributes.

## See Also

**[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3), **[cp_http_request](https://linux.die.net/man/3/cp_http_request)** (3), **[cp_httpsocket](https://linux.die.net/man/3/cp_httpsocket)** (3), **RFC 2616**

## Referenced By

**[cp_http_request_get_session](https://linux.die.net/man/3/cp_http_request_get_session)** (3), **[cp_httpclient_fetch](https://linux.die.net/man/3/cp_httpclient_fetch)** (3), **[cp_httpclient_result](https://linux.die.net/man/3/cp_httpclient_result)** (3)
---
title: "cp_http_session_get(3): http session object - Linux man page"
source: "https://linux.die.net/man/3/cp_http_session_get"
---

# cp_http_session_get(3) - Linux man page

## Name

cp_http_session - http session object

## Synopsis

#include <cprops/http.h>

**void *cp_http_session_get(cp_http_session *** *session* **, char *** *key* **);  
void *cp_http_session_set(cp_http_session *** *session* **,**

**char *** *key* **, void *** *value* **);**

**void *cp_http_session_set_dtr(cp_http_session *** *session* **,**

**char *** *key* **, void *** *value* **, cp_destructor_fn** *dtr* **);  
void cp_http_session_set_validity(cp_http_session *** *session* **,**

**long** sec **);**

**short cp_http_session_is_fresh(cp_http_session *** *session* **);**

## Description

If configured with support for http sessions, http services may create a session by calling **cp_http_request_get_session** (3). Sessions are implemented with browser cookies if supported by the client or with url rewriting otherwise. When a new session is created the *fresh* flag on it is set so that **cp_http_session_is_fresh** returns non-zero. In normal operation, when the service function returns cp_http_response object is written to the client. However when a service function creates a new session, the response is set pending and the client receives a redirect to a fixed uri to allow the framework to determine whether it supports cookies. The pending response is written to the client in response to the redirect request. On subsequent calls to the service function cp_http_session_is_fresh returns 0.

**cp_http_session_set** sets the value *value* under the key *key* . **cp_http_session_set_dtr** allows setting a destructor function to be called on the stored value to perform cleanup. No cleanup is done on items stored with cp_http_session_set or with cp_http_session_set_dtr if the specified destructor is null. **  
cp_http_session_get** retrieves the value stored under key *key* .

**cp_http_session_set_validity** sets the session validity to *sec* seconds. Default validity is 24 hours.

## See Also

**[cp_http_request_get_session](https://linux.die.net/man/3/cp_http_request_get_session)** (3), **[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3), **[cp_httpsocket](https://linux.die.net/man/3/cp_httpsocket)** (3)
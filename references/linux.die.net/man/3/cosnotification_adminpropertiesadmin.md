---
title: cosnotification_adminpropertiesadmin(3) - Linux man page
source: "https://linux.die.net/man/3/cosnotification_adminpropertiesadmin"
---

# cosnotification_adminpropertiesadmin(3) - Linux man page

## Name

CosNotification_AdminPropertiesAdmin - This module implements the OMG CosNotification::AdminPropertiesAdmin interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

All objects, which inherit this interface, export functions described in this module.

## Exports

get_admin(Object) -> AdminProperties

> Types:
> : 
>   Object = #objref  
>   AdminProperties = [AdminProperty]  
>   AdminProperty = #'CosNotification_Property'{name, value}  
>   name = string()  
>   value = #any

> This operation returns sequence of name-value pairs which encapsulates the current administrative properties of the target object.

set_admin(Object, AdminProperties) -> Reply

> Types:
> : 
>   Object = #objref  
>   AdminProperties = [AdminProperty]  
>   AdminProperty = #'CosNotification_Property'{name, value}  
>   name = string()  
>   value = #any  
>   Reply = ok | {'EXCEPTION', CosNotification_UnsupportedAdmin}

> As input, this operation accepts a sequence of name-value pairs encapsulating the desired administrative settings for the target object. If it is not possible to set the given properties the exception *UnsupportedAdmin* will be raised.
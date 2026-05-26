---
title: cospropertyservice_propertyset(3) - Linux man page
source: "https://linux.die.net/man/3/cospropertyservice_propertyset"
---

# cospropertyservice_propertyset(3) - Linux man page

## Name

CosPropertyService_PropertySet - This module implements the OMG CosPropertyService::PropertySet interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

## Exports

define_property(PropertySet, Name, Value) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Name = non-empty string()  
>   Value = #any  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}} | {'EXCEPTION', #CosPropertyService_ConflictingProperty{}} | {'EXCEPTION', #CosPropertyService_UnsupportedTypeCode{}} | {'EXCEPTION', #CosPropertyService_UnsupportedProperty{}} | {'EXCEPTION', #CosPropertyService_ReadOnlyProperty{}}

> This operation adds a new property to the given object. Depending on which initial arguments was supplied when starting the object several exceptions may be raised.

define_properties(PropertySet, Properties) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]  
>   Name = string()  
>   Value = #any  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}}  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property

> This operation adds several new properties to the given object. Depending on which initial arguments was supplied when starting the object an exceptions may be raised listing the properties failing.

get_number_of_properties(PropertySet) -> ulong()

> Types:
> : 
>   PropertySet = #objref

> This operation returns the number of properties associated with the target object.

get_all_property_names(PropertySet, Max) -> Reply

> Types:
> : 
>   PropertySet = NamesIterator = #objref  
>   Max = ulong()  
>   Reply = {ok, Names, NamesIterator}  
>   Names = [string()]

> This operation returns up to *Max* property names. If the target object have additional associated properties they will be put in the returned Iterator, otherwise the Iterator will be a *NIL* object.

get_property_value(PropertySet, Name) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Name = string()  
>   Reply = #any | {'EXCEPTION', #CosPropertyService_PropertyNotFound{}} | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}}

> This operation returns the property value associated with given name. If no such property exists or the given name is an empty string an exception will be raised.

get_properties(PropertySet, Names) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Names = [string()]  
>   Reply = {boolean(), Properties}  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]

> This operation returns all properties associated with given names. If the boolean flag is true all properties where retrieved correctly, otherwise, all properties with the type *tk_void* was not found.

get_all_properties(PropertySet, Max) -> Reply

> Types:
> : 
>   PropertySet = PropertiesIterator = #objref  
>   Reply = {ok, Properties, PropertiesIterator}  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]

> This operation return a list *Max* properties or less. If more properties are associated with the target object they will be put in the *PropertiesIterator* . If the object had less than *Max* associated properties the Iterator will be a *NIL* object.

delete_property(PropertySet, Name) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Name = string()  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_FixedProperty{}} | {'EXCEPTION', #CosPropertyService_PropertyNotFound{}} | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}}

> This operation tries to delete the property with given Name. An exception which indicates why it failed is raised if so needed.

delete_properties(PropertySet, Names) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Names = [string()]  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}}  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property

> This operation tries to delete all given Properties. If one or more removal fails an exception is raised which describe why.

delete_all_properties(PropertySet) -> boolean()

> Types:
> : 
>   PropertySet = #objref

> This operation deletes all properties. The boolean flag, if set to false, indicates that it was not possible to remove one or more properties, e.g., may be read only.

is_property_defined(PropertySet, Name) -> Reply

> Types:
> : 
>   PropertySet = #objref  
>   Name = non-empty string()  
>   Reply = boolean() | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}}

> This operation returns true if the target have an associated property with given name.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXCAiS_Jw4rxl5L7zixgITL6fefdAkvLSWX-RUVmCc5-BI9nvmhc0ajeWr_GZOD_w6q1Qw9eaDpzRbQwxFUBrinZkYmkeld_fltrBBYDwaW40OFEOFUUActUB5nNkZXAs-jN6iv0YrcsZ1XGtn-UXdKpB_lJiU43o6LB_Sk3x-QM6UFWc6IyCYPq_tjIvNHAq0XzTFC1mk2GsUlnP0Y-qHB3XDuGgb12wmmxTdOs4LvuA8yCdyyMQuP0t_luzgeeDu-LlUVAKkpzyAxtDmVRpFga7T80vT8uGxHLWgPvAE_NxKagIDKQTKGm2nsEgB9LgNurfTfp96WW78nnF1xvyLqj_uo8e6wg5kGdPLfSnhDBzUXbybSHQImMAueeLpiMjZUqojyiadhK5Dd_sVJHhm9VKiaGxrHxQzM8l-El3VLHzeikURTS3eSFyaRWcw5AdX2BcIqfzTBJasKrSX_IiB--R9J195ML0wUQvgt2hD-pKb0Ke8F0Lzl9r4Hig11Nr4Pu1jvD8MgMPvwdPRVHf3yF7LHDcEuiOaPfNqY5aZFuUPyoANG_kKu1N0PeW7lBfQ05r0JzDadH9OIDasYgtu8S7D9sHdqqLqTkhk88cX5fVVBzUuf5AujJmiv32kZaApy7LIfvbRCKukEU1_zGLfrYMmzRu9ZyzgLGgel4EXjFD1ab_hQ-ob_1MFXWi6CpqHOvaFPlsGLkEGplct2R2hYgUlUrDtHUEd4I6gUjcjvSl9jIbR3MXZe2A9xv-YRmm9miYpaTxSP8oWJ32Yn6iZ8GIQdmlQgr1bvMzZfgCShN8HcuZ6q_j8fVJp0-Vjzm5pQvCGu_LmvWyFsXOliN9diQDZLDiPC-AATKfNh0GVnRmO4LZwDXs1w5-lKVr4pQ1yvdovx542DW_lgwowhcYEsPraqGKK2ObJP5e-NFTlkk5fzTBwEWOZIA7kYlsfOKGmJSkBbph05uE9IjLPsERm3eljybjEBL0klnTiSrjTZL4NUDturHAmmR3FVpLETAIaf_7MbRpXLAtrh3Fyz6S-VDED0QrMJdf2gqgDHmYIKdutEbsnrCA7v3l8NR9zNsAmSUQr4RhkxVL0F8smu4kCbb6lqi0VDT6-Yfd0_agYR1KtzjmUqXBL9T2a_l0TPjwP9ifM7z7eFPlju7Z5fNlVsqGBtNUy5lTYEoNlPZzCUydLhOIHbI2qmncGT2l6VTKUgjx0H1EVoQ0uhxZV7wXW8FBtiZu2jb_onbkqN-3Z9hDQzY_5phW7qDsbMZ29xAh0WXBqfKp3HSkAcLmdEJeysiE_dxt_k5w_4vPjjOPrLR5mkvA0pV_9qX41YdvmJKRMLqablpxp9vGhsHe0N-YTU7F0YFSTk0gwsAmgyhk7bBbSn6uofRMD_VTfvFHrkKMqmLvNbsJ3NEYrjZ-KIBjh9QgiKNz8Hs0-rv_B3q6Lw_RVit7VWM2dqafPAjRfdvnKmmZ8zjCBabyIh8zo3xvvuweuJbYIdXhWOYP_HAwUo8JFl4k3p9jfb7OJzWfrJAL1v7e3LU37fV91nAGgYwKQf9TA3_wwSd_1xKxY48ElTUqVbr8P0gz5UtraHxA3ZYC4bClKzJtfOwSM6fWoA8ifVRENYQX1ULH8MJHI8QOQf5Y7XZr4j9B-hWL0jox-clxs3z2G4SnhrAP8TX8XVcu8VqmzpQTYWEKbHjruYcVYWhDrCPXzBtKvFzCukQO_ZYmUwh1zgNphe_ZxSwRrkzMJiFk8rxHdPtmxJAMWMSoINROkW6_e6bMiHiw2VZXg7Pl_NTzisGzylbp8bPvEBCghNSpYcEsEgAbnVMHANv1R6L1GqJH-Ni-NkAvVN-7Z92PPm9g9WqfPzlxVqmtZJZRvtSLU6o94L_dpDtRH564wttwAG4WrergPOMZ384F1wT1frtJwuJ__6L-9HsHo-RgVz6xXjLZsRxy-7jL42c0IFNtOeatg2r7tuQ8wTDefSmGaBhjJCBn0Xx4rGLN39SNFoz5g5raGpfEpeJ1coYEQgL80x4ZtXTx1BvrkgRtJcBtg8_YxJM74mUkMJRii_Uv0ML0fK3itaSIaCqx21TJlxy_PYRUbJmm0qyxq644eX0DSznoZb-4LdeNUmAVOuk6Ca2NmC9T_6UWNY7K2zHbAAZIuiCDCDmX-YYD-94xiavh2nScxhkpxFvWBUWkHm_kS9HHBnHF8RWhuhbmhxv6Lv8cClR1jKavPUBwjX6AVjP95-WNhroy3zNyOvKx4VNs8ByVHGwNgwiJe1HUplRrMXYRChNVxndsUf1cWjmzVrcSq1lwq8P0XH9bYebpxhOP8EAAeeJnAUayF67P98XmqNRXMZCsXJzI9k_g1vlqGJ_MwfMmnsc3tIqK-G8UxllwJ89k_1ZKd4m9Phxtqd-PkpxtLEpfDrZXBVqG6UILFoZFjK5HG7fbtMNlds9TcSa0bpawyZ2xxx8U2L12-6k21wpRsJEf7JU4eiB2VI57aXiGvxaM-bjOm05AM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTzGdcCgCEhmN4byxg1CgIgQ528fhJmfnc7ggaFhmxcICctwdTpB_l-ezOoT6nU207bC5PPSJhQnkhn1Z7HbR00eGnGNg)
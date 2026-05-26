---
title: cospropertyservice_propertysetdef(3) - Linux man page
source: "https://linux.die.net/man/3/cospropertyservice_propertysetdef"
---

# cospropertyservice_propertysetdef(3) - Linux man page

## Name

CosPropertyService_PropertySetDef - This module implements the OMG CosPropertyService::PropertySetDef interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

This module also exports the functions described in

**CosPropertyService_PropertySet**

## Exports

get_allowed_property_types(PropertySetDef) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Reply = {ok, PropertyTypes}  
>   PropertyTypes = [CORBA::TypeCode]

> This operation return the TypeCodes which we are allowed to use when adding new properties.

get_allowed_properties(PropertySetDef) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Reply = {ok, PropertyDefs}  
>   PropertyDefs = [#'CosPropertyService_PropertyDef'{property_name = Name, property_value = Value, property_mode = Mode}]  
>   Name = string()  
>   Value = #any  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined

> This operation a sequence of the allowed properties we may alter; depends on which mode associated with a certain property.

define_property_with_mode(PropertySetDef, Name, Value, Mode) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Name = non-empty string()  
>   Value = #any  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}} | {'EXCEPTION', #CosPropertyService_ConflictingProperty{}} | {'EXCEPTION', #CosPropertyService_UnsupportedTypeCode{}} | {'EXCEPTION', #CosPropertyService_UnsupportedProperty{}} | {'EXCEPTION', #CosPropertyService_UnsupportedMode{}} | {'EXCEPTION', #CosPropertyService_ReadOnlyProperty{}}

> This operation attempts to associate a new property with the target object. If we fail to do so the appropriate exception is raised.

define_properties_with_modes(PropertySetDef, PropertyDefs) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   PropertyDefs = [#'CosPropertyService_PropertyDef'{property_name = Name, property_value = Value, property_mode = Mode}]  
>   Name = string()  
>   Value = #any  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}}  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property

> This operation attempts to associate the given Property Definitions with the target object. If one or more attempts fail an exception is raised describing which properties we where not able to create.

get_property_mode(PropertySetDef, Name) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Name = string()  
>   Reply = Mode | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}} | {'EXCEPTION', #CosPropertyService_PropertyNotFound{}}  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined

> This operation returns the type of the given property.

get_property_modes(PropertySetDef, Names) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Names = [string()]  
>   Reply = {boolean(), PropertyModes}  
>   PropertyModes = [#'CosPropertyService_PropertyMode'{property_name = Name, property_mode = Mode}]  
>   Name = string()  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined

> This operation returns the modes of the listed properties. If the boolean flag is false, all properties with mode *undefined* this operation failed to comply.

set_property_mode(PropertySetDef, Name, Mode) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   Name = string()  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_InvalidPropertyName{}} | {'EXCEPTION', #CosPropertyService_UnsupportedMode{}} | {'EXCEPTION', #CosPropertyService_PropertyNotFound{}}

> This operation changes the given property's mode. Return the appropriate exception if not able to fulfill the request.

set_property_modes(PropertySetDef, PropertyModes) -> Reply

> Types:
> : 
>   PropertySetDef = #objref  
>   PropertyModes = [#'CosPropertyService_PropertyMode'{property_name = Name, property_mode = Mode}]  
>   Name = string()  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = ok | {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}}  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property

> This operation attempts to update the listed properties mode's. Raises an exception which describe which and why an operation failed.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWFfQAVqTYsoNpNNiJ2ByJIjDg8X_-FpqHmUX02mbFKz0JSD7s9A-MPDGlzPoRx2CE0EsPS2h9IZwvasYktEv1OoaKYtgvbALuPI395fkk_P9ROCJ3CXSULeshiivdHu4AE2hE1ARsM8AV4cRnfGjgLJx_QfJFAAGKfyV_9EeS7f7dSQyCy2Kh0MJSNkQ6xFbhaSxDIbaND7bSycj-jYrIazkq1pEidYUvIoF2HHhGepyB22rNtBNcTh40ijkfufd2VeNCTuMbVoG7cH5obrgVPurDysHTwzV7EyVHpjHWb0FtgkDPM_cwZaLdnsYcssGCmsul9S3Vhm0FTpmGn61LqpK16u8ewEuFdGCrk1o64wR1rGC8f0CpXK_KC2f5w35ombtiR24CXVzcIcg9KfHanGIpjVde-ax_1ubNVsFUXXNV1G79n-Hf8AvvgYD9IszHXU0UcfAf1Cm2arFNoE8LKeCn3yWWCJaNVqQcfq32rWZ_d2pP8dGnSk8ArmDR_cte7UNB3ZBWgGcJzLFDlQIIAZCOitZfaJgs9Llm1rfkOi8eGm8yi20nHdAjLb9CZt5NjzuFRyT-6faUQ8-WXdN3LwPB95sk-gFk9lZbNnBh2nqpMPCjvaOF2OdKbjA1ozNOqVJGuRUJZ4GAEvrGfsF669oed49AN3brI0FBfnnP0rvGd0NqR3n6mdYQSQBvlFjuSzdYwlYTVGZ979i0Y8lC6KjCb2XfXIDaTzoBzVRbtl-AjPKvejcsVxbi10Gg-rPLyXd6AF9UTb0XeYBncJL0Vt2pSTWPpYMKIE53TpVIqzGDW8iG74ZhAUIAIWe9as57W4d0hb2FQlAYtziJ6P19KzcNYSZIID2w8aRR3jiBm26LpiGJrcC6D2_3PPb6Mhevk-kRPM7J0kerqf9M8cPHwIvVH4DXZ2paSaOWXT72l3jQ9vy-3fhOnYp51xX66_Hmd84ZfBvah4xlSfh5l1F4STUzbQyvcjhXpI0g2W0dQ8cSk4ZmFMExOe3ew0yGucxAiHAyhQMb4CcX7FnEOVZSsrwmor0vbsKje4Qr5pce6AabJsThU04tMUd0MH21R23bV1FDdfcOdEc2-NZQVRCVd8HIDDMNmkSkJx0ULHkKFa_M5p-FjzKMlHfRquAytG-o_vTlBRUbC-F1ZTOTj1PTUrnQxbpPe2Rp63-26mmQWLOKZ9wKNJWlYfvQSR9gdx538pfXKOQj-5UUPvnYWajKtfjegiLJW9mMVqiVdVlu-Nh7P8l81QEt6lKK_DvdtB0SSvPVbTJFthBJbHqjKvu9LZDvBSY9EufAm71fjJ_EfG0DIOk0be9_lRWW6Hdsb3CoN2GTS8TZCXT8Ii2nXM-ytTnVVVNlJowODrYCm8A9tGow-LKajlonYd1yz34y0cvbXkjw9IMEd6ShI2vNkKNC5fuYAg7RqlyBF7rEl0td3-89tQpsqBakXnhPiIvZ58tB7jVJoSK-qc_WQQvHY42hoQpS-RK3gXj2vRQdnuCOnPRIILW5Jg4Ig6oHgDzr2MEST-OGKiQocStj8na8kgWtsWNXnHWrnod3WvNXLcOiC7yL5hh95BIvWCv8ZrJ2oMEWEAfVcbkt6l7V08RoPnNzEje59zOBYQaSHt1lZZqfOPWdlyas7PoCQIw_z_QrsFYa78STtreN2M_ofhdDSM4Tt0DcIuQCz2XSSuDN9aBOGooFJlSkV8zpzickSAcXvPC4QWAqzAY4ENSA-P6OjL90vy83c53X5RBkGjRbPSBFCrG-vIHQomKSGpqWUmJbzc5CVmgMrjeFa-VRxNFJ5aI3YWFaw8PD7RcmydMUVmqFy3-GpdTrtOb-tnU5chluhxr1yQr7qUPCdJSyZHRDdne0p9kbqQWP9sB1O9EJkaXfZviPwoKd2aujN_E5NVj7Vw5hbIVvKH2kSUA8o1KXjDTMyn7Fh3Bdy3UYNycAu8x9iz_e03fiyLjQ0eJzmzayxyd3w6uERbdM5t2z3KeizIjeGcbylIfKDQiJxyQIJQzIPpsYxolcA5_ynB88CuEMN6rdQpf6SkOgRV0TiaQdl_w419wE0nVdQu_G_Bhk9cyB4_8IWiySdDaDC2DS4rodVwX3UnleHENFzEnxss2BgIHo_3mddOZh2adol_LPMagquWLS6IkWEwRCkcZkYNp6qTM09DMRPBY-vF2thBF_qMSGB7zrMFlSWXdCj5gF_lmpHDTVabEFO4dYmIFrcvuP9J5E1A8eOX1OIufYCDfEA_S9j6e9CCNDISpRTaVz7xfCk1TNMto_NOKYS34dtmgiMzU6bK2zSCDaqXinzt9GH6Ltoymltq5EVm7HnZLmCnJFx1hL3W4SIIUf5hh2Ylwlu-VgXmuJAUVcMqp6t5jAQ9IQDlTAEKotYmpn-nHu0vHE0VDkJl4quOvGDTMxuYD3gXkZogKqMOoOYxaIQwx9JYHPPprgXSyyz5nB67WzjmBaX-iwY93akTGc6UAItDj3vrzUZfm-ixVou5mNssMd2VjhQ3qzNWLb_GW7R1Un7sDFt163SUI0swppBdhvXbAeGGLSl1XgQ8iP-6g&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSx-aewV4eCOlFqHXH3q79WlLNHTzaaVrhyHdMlfkIc-tyaFBtxxJZRzWSNPX8Y_sFv-vbDFmKX-bOrRyp7uhq7dcJTaQ)
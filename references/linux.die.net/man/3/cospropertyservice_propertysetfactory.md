---
title: cospropertyservice_propertysetfactory(3) - Linux man page
source: "https://linux.die.net/man/3/cospropertyservice_propertysetfactory"
---

# cospropertyservice_propertysetfactory(3) - Linux man page

## Name

CosPropertyService_PropertySetFactory - This module implements the OMG CosPropertyService::PropertySetFactory interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

## Exports

create_propertyset(Factory) -> PropertySet

> Types:
> : 
>   Factory = PropertySet = #objref

> This operation creates a new *PropertySe* t with no predefined properties.

create_constrained_propertyset(Factory, PropertyTypes, Properties) -> Reply

> Types:
> : 
>   Factory = #objref  
>   PropertyTypes = [CORBA::TypeCode]  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]  
>   Name = string()  
>   Value = #any  
>   Reply = {'EXCEPTION', #CosPropertyService_ConstraintNotSupported{}} | PropertySet  
>   PropertySet = #objref

> This operation creates a new *PropertySet* with specific constraints. PropertyTypes states allowed TypeCode's and Properties valid *CosPropertyService::Property* data.

create_initial_propertyset(Factory, Properties) -> Reply

> Types:
> : 
>   Factory = #objref  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]  
>   Name = string()  
>   Value = #any  
>   Reply = {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}} | PropertySet  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property  
>   PropertySet = #objref

> This operation creates a new *PropertySet* with specific initial properties.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXqMPoOwdh46fnDHlcI8kY6K6644jjhejcjcOiyglZYdHaqCFXbAtCJ4c8nBum41KuBQl-Gaxi6S5wflESrkMYmyQwS_JR8Xaaes-s_Y38aAssc_NDO99es2KD9LhzB0j8rzerA8QfcThdF4Y2TMhbgGPYAN9Thaa87OUUtfHobA7uXa5ZFQsvvHiAE4rDgS-Pi2VwINNc_hYPdsA9Z2uwZTVXIt0tVAPW6SQR3PVdsZnJKcJUOMXuiG9xKF40TmxFOi9KxDm0Apn2yfrVktfa1wNah6FxcC-dumCGDFIXMAY5SwhkraruDOXXYV1yVW2mnSCCVxsJGONsnxmHz-g06tBUaOxQiqkjdJFczu85nxn4XaEQ3Az-z-6Ic4Ty9mLojyXanDbJZm1HnjhxEz7OxLUH7yfnq_Yx4lPtRhOUCrtSWL-_ejO5C009cbRhJJnLSnFanogpXogLgKhDzrA-tKew_ORKjjaq7lfciLXFZ7RD5qNsvXFmcuJT9UsJU8hSbHGVxlL7NYYjOHAXtEt2j2rv429AQF9p6MMoWit71oiUEaWNA5QFUGD31dJo8ow9YeDVcgi4pkdq8ObdZya4Dgg9dGjgMuzHa-Hx-G9Qpd_3iW5yEx0fTE_JxNAEoqyZJReiDSAqgL5_oOrzVwe26BzzJ7JoF9YPkZ900dne67sCWx8wkwd6CZCvm8g-e16A_zp0KVoBNda92eqR1pyvU7BFdd3qyNbRjkAzIfCw4mXHycrZRNLVGMmVeJ1xy5lI9TLFQTULr5XKTeU-FhQRASHMV8XRSeiN9Vtm7mHC-T9siivawQit7MnsSP46smJ14cYeC3_YsDEXaXYWloHSph-ciHL0mU-qyW0iwml4LCcY2cbH8JBHBieFSbqobz-CLJqxTjjDRP47wdueRkVHIAQ1YIFL4ci5Qb1cWgxGiO1m-2Z2AhWKspuA9xBh_6MMSH7VtkQAvwh48pM-tBh5k--WI213dsqWwQFX3uH0Zn0km0ciOJlKH42FaMBmR57Frwr6v3dZDkcutpo4cjI6jLnmi6POsCSjU35NB244wmvPGzj8oytld-7MuCSmiKTnxCFCq5e-HxRKggihcmpP_6Knv_Kh5VyUtZ_R77xJ_av8r7uh8ivTK9RtUhzercHTOHOkudVXRz20RXIASq93PXFIDguqijI3Elc9XqHuKejDM0gvISXmMwnKAvYvgQjx6GElc2E9hQb84zlXq1Sx-wy28Z5RNYfCDzlRfuhMLZK-9UvQzfZ3BiR149Q6fG5XoCYx5ElOmxFo-C45SMF3VdIEIV3R6UHExfXb2OLstiPmlpI4EvyUeWoM1KYmqOse2rV_fFWi0nCiGNrAWWaJPPWjt6DkVAMsXCuzoRLBJ_belPL_JwzniQbdOg4VQFJPuwVzhbAUSoQxzgz1hLNTqO4f-XYEz9O353dmEoKqtDAZQDyjBWLG20NHZON91NyN2ftCSZXDMJ7mfSihmyEAU9Gx8m7exqftbI2NhYOWftu5cJxjCqljNVloF_Uhbfaa03Ms_9bPmIX4Ey0PpFDhIqoaLai0D1tMYmlvZMfWASiNCkhSWbVhAxHtC7lQFQTEOWwXIp1B6xf7x1nnbXkVIwwee_rXv45bHntHP6iNycPjvSYexnt_0eMvh3WVPyxpW1B4rQmfu0J5WRBZc74bI-ydgPqNTbDLmEOJlQE2DfwqD9Ch9cZqeLgH9FG6cYwKSNWb-rZ2RZfaTWCvnTfZb80JNXsLKVobkaYnq-s_s8f0Y2yd2unL1A5y4Gg_WvxtPv_ZHjACJ2Bl36vJf2E9CblP60PCwYUkfj2FzpRvKovHQD1h5d7TK9iGdx6hrhjEEB5rFH927gxEpu8hJubjFTpxL1W_EVU7lVaf57BvrzGq-aYkiKw-bTsMFtywKtLxZw0rg0_CHuEHFNRVUjag4wTXKbhoS1-SbN3jqCxOGAxAux9hnvslWESPTnD1hn5D5WgcoJy2fTr-KruMDoNTnv0m_AWZLOAe0rnQZ0W72JPk8by5pf84r3qe9IssibsOJ3kKJyFYreU3eECp9GmgNyNE6JELWf6PZKMSrVV3g2HjP7GupOkDNMNK66X31D1dAAmSBjoLvljiiKXBXpfJxWOk65e35rFbP8ND7v32rGZ3WW22BmkRhY3XMGMrV6ja_s2SJNZWCvd2UzRfJ5EEpRLniIMLMwrOOei9mB0QFieSPCQ0ZvOeKtCmuukD_TlcD9cEm3YKPKL5RZ0y45CWHrlE-1ZWQrqKaqn9L_6xs5PlsYHvOE6VLZV2Kd2BaKnY8RlZTTA2NI1ELZJFC7QiCDlSQAtpqGuyqwvhKIvU-EQwWGwSmEo1M0mxrNUeBT0xQP0GtvK70m4VwUcz2BWAVaRC1CF_DNNEmbvF_wcf0822hDTohjWu7RACpkCO2eRyp_aFHPl0H-uIjqenxbsRG8HJ4YvD1WrXld0vrhNgjrctkQEEuNe9s1uXwechtzkKIQzn-olWG5BUKmpUjb2TqJXPFxeZV1IZT9ek823HtuDKKcoHqbzmiTjZN5rkoGztWOk0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-pnuYJ97z0XGzn7i-3Mh4wWBJQ2PRZrKmQRKE7LF2XqqeaEq1Df7e4hv38BAK_kpHppSOLrcMoncAb6as6BOm06F0yg)
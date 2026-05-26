---
title: cospropertyservice_propertysetdeffactory(3) - Linux man page
source: "https://linux.die.net/man/3/cospropertyservice_propertysetdeffactory"
---

# cospropertyservice_propertysetdeffactory(3) - Linux man page

## Name

CosPropertyService_PropertySetDefFactory - This module implements the OMG CosPropertyService::PropertySetDefFactory interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

## Exports

create_propertysetdef(Factory) ->

> Types:
> : 
>   Factory = PropertySetDef = #objref

> This operation creates a new *PropertySetDef* with no predefined settings.

create_constrained_propertysetdef(Factory, PropertyTypes, PropertyDefs) -> Reply

> Types:
> : 
>   Factory = PropertySetDef = #objref  
>   PropertyTypes = [CORBA::TypeCode]  
>   PropertyDefs = [#'CosPropertyService_PropertyDef'{property_name = Name, property_value = Value, property_mode = Mode}]  
>   Name = string()  
>   Value = #any  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = {'EXCEPTION', #CosPropertyService_ConstraintNotSupported{}} | PropertySetDef  
>   PropertySetDef = #objref

> This operation creates a new *PropertySetDef* with specific constraints. PropertyTypes states allowed TypeCode's and PropertyDefs valid *CosPropertyService::PropertyDef* data.

create_initial_propertysetdef(Factory, PropertyDefs) -> Reply

> Types:
> : 
>   Factory = PropertySetDef = #objref  
>   PropertyDefs = [#'CosPropertyService_PropertyDef'{property_name = Name, property_value = Value, property_mode = Mode}]  
>   Name = string()  
>   Value = #any  
>   Mode = normal | read_only | fixed_normal | fixed_readonly | undefined  
>   Reply = {'EXCEPTION', #CosPropertyService_MultipleExceptions{exceptions = Excs}} | PropertySetDef  
>   Excs = [#'CosPropertyService_PropertyException{reason = Reason, failing_property_name = Name}]  
>   Reason = invalid_property_name | conflicting_property | property_not_found | unsupported_type_code | unsupported_property | unsupported_mode | fixed_property | read_only_property  
>   PropertySetDef = #objref

> This operation creates a new *PropertySetDef* with specific initial properties.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU-P0TQTGU5WaFByVlpyHMr7acgI-6NIMJ-QKu_4fyyIK93wqh2B_EtUx0X6SHOZn_UGXZDNRS7gAhFwuoK4Sb2Thdy98jACIV1J9MhI-MbQ42uMb4VVVGbAtDVg2kjtsrFDjMnGn2-7mItVAkW8Zn518oOScLpZB8kJ5qz5aLfUoW8LKfyXYuRwlwsom89FDD7dlqXLVXNCRXS5i1fGxpoWXxWeClKQ4vlSbaDg7w7jYhDF0ZqNlpnDIyi8BTF6nEO24PfZWRn7qgce1lXB7aDQjeB-MlOpR3Gdf6xvSSQi4Behpij9Yjl97MdZUr-IcAqGeVPXOvWTDilI8F9TZl66F4qHTxs_zBJkZXf8CGs4QuR3FOhfYeHXB_Oy_w21MlruTxwytBUMHvvHk7d-ehLaX6MSCZYUveNoo77MIzDMH7TFz5nMfeTvisENy12ONj0MadQwheV_zXofnWQBUC5BSqqsizu_YgOdUyK-gX2QE6z765DAh7mYWeOzPrcMlQ_wMOEX_DNmT25XbKOB6pEGFIUMaJ7NBZGOOe7r79qGvsV8JfPUMoQcI91MtKpXCVDBbB4_bmBx_nH3zQa2QMGdHHOmCaPT5Zbs4-5AIFZ2ABtBeklqxrOGXDu5zdMIAEfVWazOEkXNGO_2XfgyHNW5x6PdOyMyT8FqLSjQeFNyM_T2jjakd4P_Qld1_qX6MEmB1dxkPDPWocImX3ymUuqje9hQLlqg2qbmzslIR_P1kJFdPLrVO6lrcCkMCsW-kxYY13bKEE8MiXDA8fyt75YbrBhb34oY_yZ4Donj3eUEDAXvOBmZapGM7CKZmCp5BTfZYclbW1_xJH-HA1a6jf2pESz4PH5Uvd0Nw2CjsoDsOj63DoEt6yemQwvnCkvIfdWnjbU-rRubI43rrEZlBwFfi5Pt9FJEWg1WHD2gbSkdljVykRclzna-b0fbYEpXd5nL4o5HQ9Tc5v8B-nfppdAfxO-0sEHGgBND2b_uM4NfbV_GTCEelewNdh02AC8LF7uPnXDO5ZZvtXavRMZ70ccru_5RgorcZxkwNZuAxkZG4YUtjPn6IYblza-nRWi4CGKaNlVQRlUHkToJDQohhQeyMzx-ACx9fq3CGVNrzrg1PK_v9mxf-GLXhFewbGj1MIxxyraj0RFlUTNzLR1x4nBEvIz2EJUsZyEtLalB63XhM59uFgk1asSMq_Pm0VhwQZuc55UTAfX2JqD5kQk903hskXjN6exLPhF1uAtPdrwlaOvvTcSZ0zn77hnJ0eZ4YNpd_LnG-FZZhOQx8yC0Rt6cyVSaWJLPSejUvhC4-i8v0Ee7MXUbBhw_8i-sbIViZo7QIx70vAlj3vtRGXOL7W8IaV9iUpLbSXmGge3-tzXwj-SVMILLx7Ew6LLGwjlYhmYE0MgTOVnUOWVFeTK7D8xYY86NpxVvEvzQtJ3Knka4KPH3jn5muG2Fs0YMEXNW0ETDJlMDLRjw30pWTrFqTqCrJRnyts0HJLhmObxE9e-8UfeLorEXFCwh059kLEQ7_H5gOuvafI9Uo36TX8xl3T0v2SzFEi2aAmRXU3gtBPCDfgRNPe6SKYiksi_KIyBVsPbX7IDHWYH0DcPdNrq7AvtKMqIykKgQ_1ABD-TTnejsVYF8MG-GSkylg5VYrd_CrZoUXaVPvo3U5kYNZoS1RWY0OTGTbczAFkAx9BFhGC-DaqDU4Wc9j1phWRhxC53hEO6zyi28QsCw7YR95l4y-lA69RPJcYnEdXIf3fqQgCtVEWRe9Om5RZlCOKL5mpo878zEtGwYTwZBlB32Xuiw_11IQSp9-_E9K5qrlWunkHUdtJicG6k7CZQn-zQjS8Fgo03YPM-wchzJQE3CpgHWboeezoiOr0n3K8O2RW2Y-qzIwOfIbYIQDlc7gsAgayT98SWcC14BDB-G7Ho8HaEVgYZrcHyCusMs5oYBoN_K1CndC5fFzgFP8_mnx8hq7kqlxsmUI1dBbK9VGEXDoA3FWDI_jNjf6cbY33qSWjHXGYqMceNGJtOkixjIVud7qfGxjmsYd0oiteZ9O41F05U5wjPyiqFLW2o-Gq63DNqJfjFybKvvLRbWVBBREObYkXi2FTBA1mhzu50NL0BZr5ck97vPO7JdHA7mvT7G1Lt7sCN1XMytwU5gR09mIn0LYUP7KhhDsT67H9Kqm1lRb3zYyR8nioRizGYNylCm62A_Jx2mmzxGXr6iN9dcoiHpmCcHzHQCANUc5EW4yH45iihvPcFxTXIeenh_Gr6a0SP1Ym0iPbVC_WhFqtQSZliHfPH6vVHXYAfpUPllTm1OdyNz3PWayWqOgK-VyXci9KAhrlkVrEfetn6FP2NgeXh6fI1Gj8BkhMK1zPJ4Fa_QnWMFilzEhHWzfzIcJU46on5Hw7ILolcOk1E_QgS3IzxFitCmXLwGx1NoYudP9yC_04JokHjAM31gcNvt_WkdaRYAtcMHLPXlWRNBipRpd0W05tfqXjuNmw7lYL128ved8AibNeFepZ-Odekop7OGcZeguJLpIrVS0RpPTurQLV_u1oBXc8FXQzVYDuZ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQCyYYDDwXvidl7WV513ykD9Hdli1fyZLDC_Qbo7k1eHkFixsjABH30nPE1WbsqvqDB566-3G1I9lksvvTgXnuFma0ADQ)
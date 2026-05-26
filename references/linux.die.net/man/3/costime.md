---
title: "costime(3): main module of cosTime application - Linux man page"
source: "https://linux.die.net/man/3/costime"
---

# costime(3) - Linux man page

## Name

cosTime - The main module of the cosTime application

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTime/include/*.hrl").*

This module contains the functions for starting and stopping the application.

This application use the time base *15 october 1582 00:00* . Performing operations using other time bases will not yield correct result.

The OMG CosTime specification defines the operation *secure_universal_time* . As of today we cannot provide this functionality considering the criteria demanded to fulfill the OMG specification.

When using this application, time and inaccuracy supplied by the user must be given in number of *100 nano seconds* . The *Time Displacement Factor* is positive east of the meridian, while those to the west are negative.

This application use *calender:now_to_universal_time(Now)* to create a UTC. Hence, the underlying OS must deliver a correct result when calling *erlang:now()* .

When determining the inaccuracy of the system, the user should consider the way the time objects will be used. Communicating with other ORB's, add a substantial overhead and should be taken into consideration.

## Exports

install_time() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation installs the cosTime Time Service part application.

uninstall_time() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation uninstalls the cosTime Time Service part application.

install_timerevent() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation installs the cosTime Timer Event Service part application.
> 
> > Note:
> 
> The Timer Event Service part requires *Time Service* part and *cosEvent* or the *cosNotification* application to be installed first.

uninstall_timerevent() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation uninstalls the cosTime Timer Event Service part application.

start() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation starts the cosTime application.

stop() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation stops the cosTime application.

start_time_service(Tdf, Inaccuracy) -> Return

> Types:
> : 
>   Tdf = short()  
>   Inaccuracy = ulonglong(), eq. #100 nano seconds  
>   Return = ok | {'EXCEPTION', #'BAD_PARAM'{}}

> This operation starts a Time Service server. Please note that there may only be exactly one Time Service active at a time. The *Inaccuracy* parameter defines the inaccuracy the underlying OS will introduce. Remember to take into account latency when passing time object between nodes.

stop_time_service(TimeService) -> ok

> Types:
> : 
>   TimeService = #objref

> This operation stops the Time Service object.

start_timerevent_service(TimeService) -> ok

> Types:
> : 
>   TimeService = #objref

> This operation starts a Timer Event Service server. Please note that there may only be exactly one Timer Event Service per node active at a time. The supplied TimeServcie reference will be the object Timer Event Service contacts to get access to a new UTC.

stop_timerevent_service(TimerEventService) -> ok

> Types:
> : 
>   TimerEventService = #objref

> This operation stops the Timer Event Service object.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXLXW1qP_DudtWnWVpgMZRR1q5EwqJ8nfZC_jUg-8oJ2OMnycyz5api4AYHvOyDB5PptFa_YbGjsuW723myDoTsbGoOiq12mwnWvh-DTJ2DZqS-uzjOLuettC2eksqpy7pFqB-tWUIbAhakvkURSVe8eEZBZuovAuqS0JritatWHO04fBX08Lg7xOrGT3qJPrETedz4X_VS0fpWNeibPOXfaIMjAev9nKnd9MGckplavVKb4WH_4ega2yv6YAsfaif7yhFm583ZiHkp-3u0CNmzHs7XEjTSbEiX0oo1OAzM1_o761heIA7hZnOPUbwEoZAJ5UWPf3IJcr0dAKlkhOyI22pA--FO5tsrw7u1tKmgvGOjKIUB_98wDZXJT4AQydDOEW8WYwgK6IabETdooRLPOnyUKVI_VKUIoDtgyuo_lQ3nPH_VL5ed6c3C0IVlMsxEtTOkkhs7Hju7St6Kdzp3h8aWR_CpHOcxrql5Tatglf8blM4bqOUkMCriJ7baDbWGeCbDYHWvvJErCnwVPmsuKAQN5JluxIHiOq8MLSccnWb799e9jMK8V7FD3XPxzh36j76nuTPRr1GJtEUYNkarFKpaLQcGQRZ2H5ltuvLQCMyp3x6fyTC2vOFBHrc5xAC2ip8i3Q9tlB3iNM41n88YV0xQSuoSgHOq8H8pchuXZDo2-yZHjH024M8Y7xWtYOQPcXtqz_zyLy3Mpa6Q8_3i7aTeAriLnXd7zNtHgFFD21w9EfNtCnY0BKu7HsNlKCbs0OvRsMzWOb9fetNytu9ELy058hS8TPqeLxW5_TbKXrMrvyicfGXNRytna7dRQpSugOmh3RQcwfSZarTkHrLNbll0wb50YTib87v8lmwTxG3uSzZHO-9ev8r9_vTkE_pq5ohNI-sMjDaiP7PXfXRFhYEVZ9QfdbICLS7sITQnHtxolm4xO4651Y4_dLGenuUk2Vo01orPQZ7od_Ky6IRadpgQnSNiy4ngFNu6FmOcpnp91Ftme7Ft41cQ1DXUFzlR_cM5GT820QuXTyGThqqvRlAfK6y3Qm7nabMTf8sNSsXprq6z8TByhO1KSgnQWbkL5TY0FZLgkTZ7pE0Y6I7lUttJQXNbb9JEpbDLN8RSeFm0LwWhglloGz18nyBjPk5p9qVptQ2w1UcgnCSzCnVn1hzrRH_1gF9E_yoRXQW9p66ibjw4ShVfNYAC-7mvQ0HlL-BKpzJ4YlH91gA7nvsj1QUc7myfcSgzAWLYDtVz5Y6FAE4FSACt0g3yAaw1KmkLNkXL1KzYmLitLFejES-IDOOrVfGxYhijPgh7DAd2cpidT0GEulkSKWF2bVD0Y1vjdPMn8Ut2oZk42ine55vbpGvvJbb4Fb0EtRhBlsf8wd98JNfWo37qGLkkg5ND1gDWmH-Sz_lok6akJ6bxfswvB-gV0aLYF5F7W-fW7ZCvsFnqZSWaj0tWS4ANTLalmLY_irpZUcX_1LIASw_54RadRYqYOrN9c-GeKL4VP35Ft7PzuJHINJVoHbCxP7SssJQlZ0FJDT4O59Bt9Wu1ejKTMmvlRK5cwiQVcxkleWhglI2mibSdZG2Gz6rOMjnr13_WOilh0BwN92rn6QufIFlccEkx4T43H6PARAyH_dro_iWEIQ6E3j2OOSDhGY8KfHw6i5f-lfezY4LOLdxNKycGh9I87M1qUQAmTswlkiXVRaa64xmx9zLt56TAWXGDplFm9RYQChRKxaphbGJqmOSRijoLbnwX0cNULWEE1oMRA4nh6H7VQvml2DOQj9f4ol6qUFmZblib9YPEs1a-hAgfN-kUBxoX3OklNrGvWRJP5qf4pPqX5GpfTz_RJtoxOsiYB1E5PmWzB5i0KxkZEdR4ttqpAaD1Wqt0e9nm2qIlBsFlhRBoIyqVgkogIHmL80VX4WEKg4EeYAAgPQ8oztnZRuXCD12raBodH0ORY7SMAZv4BindhXNUG95Mp-cxmGMdK5Bxz-6h-W8oAG4qUrSlQjdH__SfZtsPYyGF1US8BxRLmYHt53jasoWodwSzEZHRJVhEIng8d-VKtdOPel8TQQtxdfVjo9Dixf8iSIp30ckKVvzFOKgoCoN70zIk3yJRPnhvOyJ4jWEn6GaUjpuCWnCM2ZLww3NT6J1Pd8sGfbjRKWKFQlY4sBMlgxUHiaZBXObsO4q0R2QoP1XDUzgd-3je_zFwGHJ_z9r576Ete_1qUpF7_iwsdcNuDEHOdxI2zua37r0DRBF39jxrVKGOtR6VRJSKEl2RJPiprmLK2MiaUVAVFkO2Jbo3eXFAq9wltXA8qSWWXNmT1FvXtih88a4iBWDqIbTVxF03MNhqnDCjPhy3o2GCDnAEX-rVSBFvQOdUwsrSMYGsTLw0iAJn7hhpP0TAWNazsQBEl6huufX34BqTuGg1Z-rf-mZ5Zx1aP7ElEf-kcg16fZZKoG0cuBLgilGTQ7dnOkxaIJ7_55vJ0XYA9rEgfIqKAGTDagaMwCRkREZYHZhOIjQHu42qrPFKhH0NsFNt-xLeoy_wPyxxsaZ9BVq2He2xk_ciw8hSlQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7-nxlJRZOHdrt2pUXINp38Nx2ipobXp6LU_kg4An_05pe6nIjufL3ItoxnUzFhvMaO0LO4_bEwcjvnard9cKH8r7LoA)
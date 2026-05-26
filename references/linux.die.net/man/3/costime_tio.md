---
title: costime_tio(3) - Linux man page
source: "https://linux.die.net/man/3/costime_tio"
---

# costime_tio(3) - Linux man page

## Name

CosTime_TIO - This module implements the OMG CosTime::TIO interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTime/include/*.hrl").*

## Exports

'_get_time_interval'(TIO) -> TimeInterval

> Types:
> : 
>   TIO = #objref  
>   TimeInterval = #'TimeBase_IntervalT{lower_bound, upper_bound}  
>   lower_bound = upper_bound = ulonglong

> This operation returns the interval associated with the target object.

spans(TIO, UTO) -> Reply

> Types:
> : 
>   TIO = UTO = OtherTIO = #objref  
>   Reply = {OverlapType, OtherTIO}  
>   OverlapType = 'OTContainer' | 'OTContained' | 'OTOverlap' | 'OTNoOverlap'

> This operation returns a *OverlapType* depending on how the interval in the target object and the timerange represented by the UTO object overlap. If the OverlapType is 'OTNoOverlap' the out parameter represents the gap between the two intervals. If OverlapType is one of the others, the out parameter represents the overlap interval. The definitions of the OverlapType's are:
> 
> > *
> > : 'OTContainer' - target objects lower and upper limits are, respectively, less or equal to and greater or equal to given object's.
> > 
> > *
> > : 'OTContained' - target objects lower and upper limits are, respectively, greater or equal to and less or equal to given object's.
> > 
> > *
> > : 'OTOverlap' - target objects interval overlap given object's.
> > 
> > *
> > : 'OTNoOverlap' - target objects interval do not overlap given object's.

overlaps(TIO, OtherTIO) -> Reply

> Types:
> : 
>   TIO = OtherTIO = AnotherTIO = #objref  
>   Reply = {OverlapType, AnotherTIO}  
>   OverlapType = 'OTContainer' | 'OTContained' | 'OTOverlap' | 'OTNoOverlap'

> This operation returns a *OverlapType* depending on how the interval in the target object and the timerange represented by the TIO object overlap. The OverlapType's are described under spans/2.

time(TIO) -> UTO

> Types:
> : 
>   TIO = UTO = #objref

> This operation returns a UTO in which the interval equals the time interval in the target object and time value is the midpoint of the interval.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9gcszwFKb5_oeWu52MPcBRcDMOxvR51KUytWNGthXVOH-mxgANH1rMg-YDz0BXyC-FahlgszksjDbqEPq4bUaDBT44OMfzqHj0v4tvP1_4nESA6Abo8dYtRXtMR72RRSTJgb5Eao3e4yC0BGQNAoHbGD-L3L6K7lGzBq7FChTzhVJlaWrIjMt_f6Yjc_6xRFpzzdFHS-PyQecN1VznCXWORJ8RTU356IQy-5MXnj3meWRcsrN7DZeC1I6J4RbAT-SR2uRfkfhqKDgcsDy6RvW38QZ4Zjqv0wdn5TQXbb1DooDVhDXqQuDFCc4i5lPvNd9AentRDME9WU9aCAUADK_SgN8f1hMTUl_Qn1ZlvU5KZFaOGyedtIiy9ajRAl9NLBXAH4IUNj5UlwnXZ6Y3D6TjhoTO3_sCTcmrv7nqBLn8GSv0JPV_Mqfx7tQBn2rkiLvptO2nh3uCdCGbj2Tmrjb28jl9Okim6AV61zqLsyhLv5SoEFlS3GjGee0PSsCDXSgafVcaE_iAryYyLv7uIfmt2H2qk1NJs718p5hK-ts6KtkRllcV0rSeBxPe0LvNkdlcKJhkFC6nBDB9qjHk3oFy9q4qRu2hbhJuEPI0s9q1uAK3txy4ICCUU1K-LyoElrt0Ka86aXNgZTiKpFTPgXljodwPqNV8EcioXRDvnMMu79dDHEwPPacm5uTxr4DTvdff5_7M4FVYfjmQBgV_2F4mxlixcMue-irPR3OOyiLYYWcgGsP-_5GRmUvBL-q0KM967C4LK-BTh6dlwHsBVMK7cnGVcY_4JG-HrA2x5J7EfPcIMoUFbHMZch23cfIj4q_srVGtrKL-SR3-dqfuwGlRh65bc8B70zp6yNfonVZ3R6AoHV6XYFKyaMxAbmA75C7szqj2FZdQBLwuP6HvU9Te3mvdOogDlV9a-rwPUDdNyBok69Fx7zIlNJiOBBTGv28NaTjpg-Qbxw80t75YCovJBe7Zye8WMxumN0ISDyZoFwLC4R9ARM8wVeCq-6_B8ZYm7pY42W9dnYE3ei2Gf01i_LrJCGMiMSFgdoYv1r7ioDJiRiiMYmNBkNr0U2YmVomruutS61tzSLCV775ud4fRPF0tV7I6F5kXoERt-PPB9DI33QHU_IljaFjn86-6WV-VWagnlAmnlm14z4eE5jqteMyyx_n5la-FgelfOyehxdDlscy1NU5wh85GITxEB2q6HENL41zpSngTGRaIhwM1N7Ue-dVm_40bRoj6RbyJW7aSAmDAhFR5km1mJoX2WqQ3ijaGT9hCktcSiXpZgQx2cmGvyfuUBOBrmbAxUrvMj9NQuw4BB9d3JOHgWIokGJkPfwmDUnwnPgqimpyqZWsSSCInyCyf6tyk_XtYaGj2PqCdNT2JsTInAkSzLZqWeU4wNzOIqY4Klg1k4mrfIGjb7j18ijN9EymqaYq5L-F0jswnNla8OBVJSrO83EKtP4zkA9XvnvWxOjgiJMyARMQAU_2Ivu1cehtjT5NsonQ1JILXaFdL7OvDmSVNxmjtRfktGxTlBiDOypE2kL4nKj-KfgpvvXLzMeSxh-dC0EKEWhg63gH2DyuP-uyX4d2YY2fhcNV4tK0sd1eH1LsPRSqPBfyujgG5LPBKGxoZJtM3rLw0RoTfXdaJsiWRVAQvhjqfObHDhLZecJvhm9CxYcZXH-2IUPlrNkE9Iy1JF6aKHBkV2ysKAtAUkf1G1h5huGBR6TXuGtgOI_38ZDJOZGoeBW2Lsc8P6WdVt224yKw2rl4wcmWvu_b-k7-9qRgZqbKDgORyrW0GUizegWZCVuHMSeww_NK3Ea4f0Hy6F4HZeP9fLUnbi13RAKGDEMG6ITgWlc4x7LbWmdRDy2FjDmF6csRulMn5jqrqpSAaQMKBM8odCVMhy-sRY3cNfIO0UX6x-SyyP59gzjIepyPrmHpNzJaiXVHuxh7LR1Dr2iI58kajARQaDNavCPuA7c90TwiluToU7-mpzkLnqLAmK5wuQF5KR9HV4ijTvQVOCWcB6Ue5kWi7hFVckOdpI7ZKHmQeiNO8LrVJu872d_v09OzT9DN0F7PKpQvSkqdb8j4kFL4GZJKo7D_FPQ-P-JB4LIV-uh9RS0f8GT8tb24CDkTw-aW-pXY3m64DXfcKjirlidfmkBWHlhGdWY0ZsFXC-UyELMJtsQXSf1lMmUiUuK5tBB3jggyAXlq0xkH0dWe_7t33_pYnxbYj-_9AKvZe11UsqCAuBpXiKmQdqFwjoe9ObJc40Z8qentndn9ve4vLZctHtcZ2nbeVd1qZtdvU1r8K2DYqWxfp0PKNzErq-omOuD64GZMxLH88E9RqnHZgr_gjQm3aC_8io79zmAH_VrdvmopL6GiDdGfAbLd28a_hh4L80Ymj6og53H_nFouZRLUrt6c40z-laZrQ_WTjKYYzel3Rsup5aY95kRIKWp7R9X3r3klzIpAeodPvEAFVy0wcJf3pJFZ-pWirzxvIjsLIipk433owHDI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7Ts_K06-LoB1T2FlH6or-nzL3EwKTiyJF6p1q05RArfb5HeToHcTogT5XXBaJ2Eui46kdBerf5V-EcaOuPvWIOgSPLw)
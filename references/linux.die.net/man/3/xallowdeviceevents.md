---
title: "xallowdeviceevents(3): release queued events - Linux man page"
source: "https://linux.die.net/man/3/xallowdeviceevents"
---

# xallowdeviceevents(3) - Linux man page

## Name

XAllowDeviceEvents - release queued events

## Synopsis

```
#include <X11/extensions/XInput.h>

int XAllowDeviceEvents( Display *display,
                        XDevice *device,
                        int event_mode,
                        Time time);
display
       Specifies the connection to the X server.

device
       Specifies the device from which events are to be
       allowed.

event_mode
       Specifies the event mode.You can pass AsyncThisDevice,
       SyncThisDevice, ReplayThisDevice, AsyncOtherDevices,
       SyncAll,or AsyncAll.

time
       Specifies the time.You can pass either a timestamp or
       CurrentTime.
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B6jvZPnAk47d5u6QJ104d3TScpEm5aSR8fFKWmKdv7xIMfrjgkcSnlVznPWGfQPaZiYd9_VqX-IO5BTu1kcXv-mywGhBLhZuo4ozhOaqTYejS7iI4)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjss8PuxgPALZhi1Xj0itP1MYKXjo_OjGBo2VXQLObP6nxHrk41WthOcf4BZV0hoFhc2LT9NHTFplFHGgq9jZOALnhzo7IrRofcuL8qZJZakORulOiKM0utDNfGU4r_Lq78NHEIXVigp7NHVHrC8slV5H9ZeJ69iz0nlZ0mQ4CCQXH2papWI1GAQcGA7KnqxJUeGQ7XfFG1RNYrtltlbUsQDmpG9PrdtC30djh_r-yaEKR-IZOWMVdHt0nMYIkZALg79dP4CrA5WVXcTajLMGWJkDyGuBytYv3o-uG6e2I45-KPv37lk9eBNkZ9oF6i5C_7onqnGYJDpPs3815GOZzkoMj_U95kekUniMvB8bH_Wjzr5KNlkrUtxsg18ESjL-2iwFNk7lUMYguHspA4lGoGsAnBqEGh6k1Z4wyAsOYlNv5e0DzdEUD37Ru1tQ-wVWfv92Fan4j7DeX5SECJ1R2qjjFIfYnbl7jjHJAsH01YXQofRZHZMnUXlJ9mzlNOyqi3dLk5EnoCjL0rfLxbc5u5-mBs0EgzYE_AcOh0ZzroAgygCfkD4AeQY3u9y_jIcM3Nv0sOZ__y41WjXy8jAjgRzHYJ_0uy_yrce02HzCip-ECrsv5Y4E0mV5NAVzrIPjwV1sXkkKRaB2gOvB7WJj6sZfKUo9tWEsyIRntMm8YBXQ4lV9772N0ocRWS8Kf8GBoTwiCi_PzvQCHNJpnAy1bINKM5HegzBn_L5yUBXiCDQSrNtk3OhOyGZITexm1gj96Hp5qr2tHHcKsPsPh34jlOQbcpht-boIRHFWUuxXA5qP3510yBYKCnUyS1E1zCv0ThtGyM8h3BEx2F9dj-gqM3d-T5Xb9CjqfL46kntmOWpUJl5BoMY_1QKcJz3cyjXENmjn_dmZ_d3Whcr1xIIEbzG--OiDaR1yesaGPmSmDCCZrJswAGkLHt1_5-HwdkCGtBo6lrmmySZhUdHXVBWgkzuiDmvGoXjokzWCuIQRx4ofcbLKSqJG7qJHHffFxnrllpt6zXrHZZz1DFnFR7dql-Pw06gxV0W6Bqe5yZorVWrpqzFRplYD4-WvP97nPz8FzBYWxHAoj-kwI1HdLSxVmYEZ-j_U9y3B_JF2wBVAZlaxDBBA0-szeqayBvgz9RFoE_cvd2XXb78AGHQAXQcYFnQrzJDHiRvMwf3fGBgUVzvmszQB9Dn_OzY4YR0h611_9QbaA1dYetFIEzCcVMxyEIr6RBMsiahiSftPKf_BZUGwxbiQJiu4ZnyIppcCdc2QXPxJqrQFW7zxERpM4xn4eGp1RWTaWmaNVrTYSP7MF5Vk6BxC5Ic9uFsNBHW00Lr6UUBi0YG3u1pGLftVqV2s3p8hmMYVwaGodhCKolwPup5P3pUzDf6eKRIXFmRWO2QKRJvKYxVGABLruVUAlXesu8_4cJGXg13_lB0BXKpyREff0Z16xJTvWxcFUVWImpZUa-qpHgHfhwwHL7qaqDc0dL1_gAnde9rZPqk_RJ1JQVA_YenaAdYLzMr8Sq8l8L-s8jkPmGrGldk6zK_Dl8Dcoa683qJUOcW4qORXPmd64kKAIOVsWWViq-v2897F6-5cvMfg4GxQxqngUnws4Oz3X5v0UAvQP_5tvLw5dAvk8GlLifBKlJ7TA92vYzLpRrdIPFyadMUGdT17rLyta3Q5bPekp07cCZ1A4HbqnbyPbkWJIsHG0ZvXtRm6MiTAAJKkk7vMvpHmotJmBLA&sai=AMfl-YRfbJEAA1sDnySXUnZRgJMl3PhU1JZJw6U0a0aQN3AxMyM4dwA49YDn2O3pYS2JWR3Apb7EJl7WGUy0BXYJgy-JzFKi8GUwljHSDRrWIOLfquV3qzUODQv6o_YfbxOkJLyDkQB_QwtGR6Q2080ECJTjIzAhPvIGCxEmBdUx2kflZwHSSVV3nJMLAePI-cuobk90jecPauEth2re24eP6QChNTfc1A2nT05i37OPIh4aN41Dy1QKD442SH1l7nHDe_-c_gG9O0fWqwAQoFiPZSELQxeoXrJFdt3vlbDmErv3IJE1m6a31loM1ceaoTGDbQqntflFSeIbBn1CQL3Qiw5G23p8e9zNHZ3XtvE6N722YHMO7CUmueVoesoL-R0Pe2-l5sN1TUFArZqLBsy5NWpBVxAJH00rbxz3jsJ2SMbXpf3gDwMH9x2XJAAHDvb4f0dWFXeCP7Nvcd14n-X76f3rTb_kdZs_5FGZmkAJzSDqpxX4HiBCXxa7_L5KPp2CWT4OMVZAw_5ikbNj2DEZ18dFBPdRwtIUYBSf2tv8PcQTS2WMsB5mgRDFhFV3g2PjeZTgib1nfM4mttxB-8GRmP4ZRIPPbF-mqqoEuDnaPHb4OAk2Z5tnh2kg2ORZLjlDJqilSkE2ttIhpUp8wRfM4RD9ApD8nKr0BJyfR3X6wsfYg6irdZcIJZEBxv6XnLAzPVNu3T7lYsAAzxho5yDfUh9BFil97l_hhcMN6JSXBdf68VBmwTdmcbo0PAfx65t9fBsOpBQxi_QCqzKDzV3Lv9ngqaSux26YPlkYuJIUAPaarVjZkTwSxR0sutuaDA&sig=Cg0ArKJSzAtxrzQCA9Fa&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU-E8HZ3b2828JRdNlwOrqorTwGnQSOWRRzffjakyNqB1QXVX5YCg4BmP7g-34o5LU4gTfpWDVYIG89YDyAe6ZjNLcZcqgBgfrBWOWKbHQCwi9q7viFCOfJEapihmYxT16W7kUOh0-POpFlJpkkEKz5WcU_t0SR9pXzxY0iNi1IAu6500M-F07XEwrSjIGIXQm8qGUXNfiBviE0nxdnM5zZ2rKZbp9dFW_GyXGMHtkmLl6Z-iST98GVzu9o_v5e7AHrswWFmA5R6-P8PTAL1QDCjJE9h6tBogEQbkhDv_F9-yO-EjN6zQQHdVcv-nV0PRgKIW4Vm2WzPBrfC-zlmcp7MRdF54bb1tSZIHWn1Q71nRaMI836f-tr8ifhys02khkUCUFY9XzzWXy6hreCO82luUzpirbZANrSznxfkPBuJSUEU6rkRZjrC14IpqIQWj_bsMvzRR2IDclXwEKB4NMY-xMm1_OTFYqvvdji_IKPLz3OlxONnVPciVpYpbtXZ9BRRMF2IqXF5NUJsE0IfGb5F--cF03b2778gJCgThd1vlPNSJ2vbYsCa44_GYA3wvD7TujlYqBKSPqxHSWbiaI2yOnTS-0iuXmvWHozhr2uP9HhPnTrdKw5QuBZY0uMLp589cR8CC3ZpyStJyMrBOLMk2fWiNMbElI-gVztPR0n1o5HWCX0qQsKufb2nb7wn-tRa0H7iXin1rBKFZ9yGMWvWUoXHRLOErlA6nBxI8QGY6CtEieIjWJhsYePcdi-7b3gcFAdalIbIibZHcqMUSjiAB-LUPWUsAm8kmGDuCBi_GrpaQgPgx9s_ipN18CkkFFDkYi3BwAIzPrbWBGvqqciErlCWhPVjEdzOE8nezbnochIZlB15WPjGKNUAg8FlCNV1JI0J9TZjwSpmSP8Zt2BlZ-t4o7JW3ISTtrmEHCZ_iLttvZHNlVTTfO4HCO2of5UwuGCpBGg5aQbK4HEd1ONuvFxjj2L3DR-gD_JiDJipXFy1YMvGtOwehV829jP39Wfmkk6WhsAsNlOlFnR76iGW3-mbEp39VOZPH22S9dRTjYSLlGx2Vu-dkEvfpzxRkJ9F5cNXyhEkUZCao_u2ruryXRULQJBqEJ0MgzZ9RDQjHuGDqRi8tIWCdfp4NG9E02WAPPkrU3It4lRReIqlcuJZA6TG_wf6dRDEqwzwHZW2odcJ3LSbC2eYEmpymttVBSkCfrZa4Ec6SkxNYMLoU0ICBJDIy5_0S2TlT3Wq5OWHXJPBuVufo8SdUPRU9UJrO1CtCOFhyzF80YWrq5JdLklqch7J8FYxNkINYf0U_7BFOm0pSz-HqPZZWqBuegvu_3snnG9_KYfA1junZljM7O-BpwEQbNbkbUly3vBbpESkjSTMtYZcCE58rvrZkfVnXmRMowUFxzGGfMfaDfahUEr6HJC3NJ5Iz_k1e8C05_iW4IhvFvVDU7IrqYx65ArHEpyYmM4YYnlfeiz0lWq6lT2kQwwTgThYucciLSKbSvsM7zumQ2IW9wDvcggxNKAvjENh3NWC1ISikRcYODeYWtn9ET31n63R9bwp-wf-HDwP5aDBzmd6bWstsdQYFd8FcmZkAO-Ba6DxCG7CxFQJbRrLa7hPRaCdEG1SIPPos_sH5ukZrWbVA4zB_pqWgmN-T6z8UmgDga47D57_i-2TUcFL6y4SyzCYJAvpnXVh-qvvGFkfgRCcpTlZLk4NyShycIRXcT8JD1G2-bUCOw1h1fMgsRULgvp3yzZXADMJPYl7HGIqoVWg3V_ucyCY8iIgWeUTcqJK-94OrJr3cj1aXSxRYxbKVKJwXtKxEBy6QBsqDhOvmA73chEYMMbPOLRdKIEbwVHi_vJBHFzcPRUY7hBKK9Eh73sfnEbjI0eE33PUtQ5pcm3q8vWUwCXR85Q9j8ZF_QqnGtvXeKvCEZ7QYKYDZtVgqtNVJgYvnVMNn4FoVC6giSOU0MyIfN8bIw4C75bIhAtUzb8frWMlMD201iR5uZdb1uvICStwsKU3HRLH3ydu2iqyDW7jrs0ijGOcZNvpWO_3xB1yHlIg-ncD57JVxHSmVaxr1Gm8c9hmZZTrpP8BtjewUa_QhWQvcGAqhEvsztZucItyaj0nogF3eQrM017Q4h6VDuPSecWdZlBIymYzeWTJbpsRE7Zd1rY_S67RO--mL7ILu3iZPpwuG0UXFwiB_chr8v-Qd13SxfDZm_Mr8vDtnn3ipPdhMptOV33koB6vTnxo7E0q0xXoaVqh0-b_rHC7DdbLnrbYFRm6BwAbnLE9mEyBnG--nKlzgrkJed__OOT-9OAXi1mEN2fEZY_XMPSGMoBgluH9e8gpQr1GgJHDD6tB38ibVPkt9XOXRHFREJ302iMA6tw9HVl6iw9L0pI-ztoIKQb9nf-bMRdaXZycybdr4-bPmn8LEFGDHqr5aI7)

The XAllowDeviceEvents function releases some queued events if the client has caused a device to freeze. It has no effect if the specified time is earlier than the last-grab time of the most recent active grab for the client and device, or if the specified time is later than the current X server time.

The following describes the processing that occurs depending on what constant you pass to the event_mode argument.

: • AsyncThisDevice - If the specified device is frozen by the client, event processing for that device continues as usual. If the device is frozen multiple times by the client on behalf of multiple separate grabs, AsyncThisDevice thaws for all.AsyncThisDevice has no effect if the specified device is not frozen by the client, but the device need not be grabbed by the client.
: • SyncThisDevice - If the specified device is frozen and actively grabbed by the client, event processing for that device continues normally until the next key or button event is reported to the client. At this time, the specified device again appears to freeze. However, if the reported event causes the grab to be released, the specified device does not freeze. SyncThisDevice has no effect if the specified device is not frozen by the client or is not grabbed by the client.
: • ReplayThisDevice - If the specified device is actively grabbed by the client and is frozen as the result of an event having been sent to the client (either from the activation of a GrabDeviceButton or from a previous AllowDeviceEvents with mode SyncThisDevice, but not from a GrabDevice), the grab is released and that event is completely reprocessed. This time, however, the request ignores any passive grabs at or above (toward the root) that the grab-window of the grab just released. The request has no effect if the specified device is not grabbed by the client or if it is not frozen as the result of an event.
: • AsyncOtherDevices - If the remaining devices are frozen by the client, event processing for them continues as usual. If the other devices are frozen multiple times by the client on behalf of multiple grabs, AsyncOtherDevices "thaws" for all. AsyncOtherDevices has no effect if the devices are not frozen by the client.
: • SyncAll - If all devices are frozen by the client, event processing (for all devices) continues normally until the next button or key event is reported to the client for a grabbed device, at which time all devices again appear to freeze. However, if the reported event causes the grab to be released, then the devices do not freeze. If any device is still grabbed, then a subsequent event for it will still cause all devices to freeze. SyncAll has no effect unless all devices are frozen by the client. If any device is frozen twice by the client on behalf of two separate grabs, SyncAll thaws for both. A subsequent freeze for SyncAll will only freeze each device once.
: • AsyncAll - If all devices are frozen by the client, event processing for all devices continues normally. If any device is frozen multiple times by the client on behalf of multiple separate grabs, AsyncAll thaws for all. AsyncAll has no effect unless all devices are frozen by the client.

AsyncThisDevice, SyncThisDevice, and ReplayThisDevice have no effect on the processing of events from the remaining devices.AsyncOtherDevices has no effect on the processing of events from the specified device. When the event_mode is SyncAll or AsyncAll, the device parameter is ignored.

It is possible for several grabs of different devices by the same or different clients to be active simultaneously. If a device is frozen on behalf of any grab, no event processing is performed for the device. It is possible for a single device to be frozen because of several grabs. In this case, the freeze must be released on behalf of each grab before events can again be processed.

XAllowDeviceEvents can generate a BadDevice or BadValue error.

## Diagnostics

```
BadDevice
       An invalid device was specified. The specified device
       does not exist or has not been opened by this client via
       XOpenInputDevice. This error may also occur if the
       specified device is the X keyboard or X pointer device.
```

: 
  ```
  BadValue
         An invalid mode was specified on the request.
  ```

## See Also

```
xgrabdevice (3)
```

## Referenced By

**[xgrabdevicebutton](https://linux.die.net/man/3/xgrabdevicebutton)** (3), **[xgrabdevicekey](https://linux.die.net/man/3/xgrabdevicekey)** (3)
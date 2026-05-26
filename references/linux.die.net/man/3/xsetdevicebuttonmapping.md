---
title: xsetdevicebuttonmapping(3) - Linux man page
source: "https://linux.die.net/man/3/xsetdevicebuttonmapping"
---

# xsetdevicebuttonmapping(3) - Linux man page

## Name

XSetDeviceButtonMapping, XGetDeviceButtonMapping - query or change device button mappings

## Synopsis

```
#include <X11/extensions/XInput.h>

int XSetDeviceButtonMapping( Display *display,
                             XDevice *device,
                             unsigned char map[],
                             int nmap);

int XGetDeviceButtonMapping( Display *display,
                             XDevice *device,
                             unsigned char map_return[],
                             int nmap);

display
       Specifies the connection to the X server.

device
       Specifies the device whose button mapping is to be
       queried or changed.

map
       Specifies the mapping list.

map_return
       Returns the mapping list.

nmap
       Specifies the number of items in the mapping list.
```

## Description

```
The XSetDeviceButtonMapping request sets the mapping of the
specified device. If it succeeds, the X server generates a
DeviceMappingNotify event, and XSetDeviceButtonMapping returns
MappingSuccess. Element map[i] defines the logical button
number for the physical button i+1. The length of the list must
be the same as XGetDeviceButtonMapping would return, or a
BadValue error results. A zero element disables a button, and
elements are not restricted in value by the number of physical
buttons. However, no two elements can have the same nonzero
value, or a BadValue error results. If any of the buttons to be
altered are logically in the down state,
XSetDeviceButtonMapping returns MappingBusy, and the mapping is
not changed.
```

: 
  ```
  XSetDeviceButtonMapping can generate BadDevice, BadMatch, and
  BadValue errors.
  ```
: 
  ```
  The XGetDeviceButtonMapping request returns the current mapping
  of the specified device. Buttons are numbered starting from
  one.XGetDeviceButtonMapping returns the number of physical
  buttons actually on the device. The nominal mapping for a
  device is map[i]=i+1. The nmap argument specifies the length of
  the array where the device mapping is returned, and only the
  first nmap elements are returned in map_return.
  ```
: 
  ```
  XGetDeviceButtonMapping can generate BadDevice or BadMatch
  errors.
  ```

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
  BadMatch
         This error may occur if an XGetDeviceButtonMapping or
         XSetDeviceButtonMapping request was made specifying a
         device that has no buttons.
  ```
: 
  ```
  BadValue
         Some numeric value falls outside the range of values
         accepted by the request. Unless a specific range is
         specified for an argument, the full range defined by the
         argument's type is accepted. Any argument defined as a
         set of alternatives can generate this error.
  ```

## See Also

```
XChangeDeviceKeyboardControl (3),  xchangedevicekeymapping (3),
 XChangeDeviceModifierMapping (3)
```

## Referenced By

**[xsetdevicemodifiermapping](https://linux.die.net/man/3/xsetdevicemodifiermapping)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXwkDQTCVZK_fH8BeNcnnFrg4WjXOGZ5d2hSBs9msSke9H3WjcJa5IgRiNdabAOTiI5GA5vIaEqZKoSaOv41i4zCKPT4mooRgN8TLqb7kdmbYaAarE6M-HqEu5wTWQ8VWtozF3LxLn2kGeYb54BWJ0_uvToTP7JUcRtfPS_HMJa-pl5pK94MkKsT3j3lC9Y2kCcsNS98gG3fjrG4f9rT5dtOH-HiuQ8-Dp-ztrvKb2xFOBfrbld-rha08vt-lZWnS4G6xiqW-YCqCqd0xZwEuaObNvSrR2XjFJklP3Uf-IoDYXkaiucU8MWp4u0m2EvKCJZPuY9HScqrG-gnqvE7D8f_DuU14Sd7nibpzJQO_xOg8tNzwaHvSJf2AA7SrwexAvwkipnxeU45f_2mFIsCjIUhxl3qyy9t9ba-bshBWdnyoaMb5QthFmHK6MokxBQAvuExNXM3UfKNCtpU_M8yiBMxywnJY6KZiGwsNo2rjK6ehp4QcmW6B5vl2QTffPDcltPvNmC8-F4fR_7qCKo4c_H9eCUDLLopLUOBrjx5yOQAs14p6zmAcUaO2hAMkwZRRjTsJVIcOg8L6NFl3-yVviftkRDObYdThKA-7QoFMnFq5iqiqhJ50OWr4Q2Nz6f8_TQaZz2CR18dZHaui9iZxbqVKoh43wA187st2pvjl6wIQT4_gQz7xrxRZO6VU_s1e80r_ImyV9FV6oRuVEjLaJZbSyLoehi8zBRExDpIOqQB2WL-ptNuqbAKXRyFqO4n91TI30idhoZsQNWnHS2Bh5eWeg5eiZMJLPomFruyHg03Ogrob7hOdDqnHrRrTm10v5RHt7Ntsfb1NkxlC_QD3VzJj5171pr_KDpBVusxP_2_ZIpVdC89mXL77u2WlMtvekVQveAVu8S-Rr8oS3Axf7xzWxyWtUj-EB7kTqMHbkl41WWtuEvM0b6E4poBdkvzVkcA3Uww5FP9kgd-I7a9XqdEl9uoGIT49ui8Ne67n0tjto_1Rt21E1AGfElLjJSYdNGU6-tKVCF6zOIrS3F2Am56ClHNQPpweTRONvLntqTglWhWYdiFcdheQzn-a5RTGzYqjs8v3Ep7VkkjqAEuNMpW5nBde8Mm-f35HS9UySzB__MdnHv8oG8i_Z6HnUCApwNpEHr9LtviXcjJnhzcPCaVk0gsipVRSTYkqB1N-FGl8p2X3dAWUgmPwKjHV_bfJ1cRGE_jMj2_bAs4mcUg3ScHgaL0ehnJZBfSGEANoQX-rXlGCD6lw9SGTK0c1Kyaf43dVqxRPjbaniXgZlnI7Z-csgTfLwrTQOrBPUD6aU5ce3dnSdtIJuv8nb-fP_bCP7Fe6kwkAjriBawBqTmSpNVqknLRHS6Qx0pSLzii2MTg1_S8vLcU1_2hCgAxB8Q20cJlA-T7_FDQoGP6EmFiTuv8mB76I8uwDpjiy7SU4eXQVIF0Zn0REGweNnGh2KSPUxQOaLrbx2EUhmIDLqOVF05C6ZfdOdUv3a2xYQgcOSBtfOXFeox3YqX3yrIEEm0mv_UecFiKoAf4GZjDvjsnK9_54QWs964ic6Nsl_WA85SWrMhT9nDcZ0YnR6pmTfe8Dr5229RE9gvYt7rMA9wNugE0Daibe7yNHcmoEfQgoDeeA5zeCXWBi3ma_7ixqdvib3y3S3hyPl7omYSnC3JysIZ7IimgqXwqXAsRBot8i-bxrvoolB9ltk3Rk0wBiiHN7AartMKbtMryVxIwH1JuFm1NQ1E9rdzwRtKzhjEVHom8TJOfFBlc0_noYHMvwD3MWjK_LsVpGwUKlJyBobfOt8RQXkEDlT7GQCNbqt0GwZddwApNQKpjWP83-lmtYmmheATUF3asR579gzgGVPOb0RZB2hrqj9idfiITORxmErdszvtOJCGGvdgJoHEcphgEhDO-3UGBro-qyr92g2N-5zsmv4115wzw-zWLvE_T8AFYv3eoSzv38A06eEzz3qfjsDlusGyPfaRodTLC-UBcPpINXm6B9uL4wx1ERCJ0KuPFDB3tnajVUoCIUoRcGNjnEyJw2lXmlOutHxKEXXGMeYaRC0xWtcA11Kc3P6kNQOebsBUPQvNINYahcUy-wy1CD2gwPXVmIjaSHsKnRmbtL9hRRe4hSsepcuvQKhjrpSWFgsF594f9Ehii-fwt0zIsnv4N-YNKZznaDXzAxiBKcgeI7-2YCYc_bubywEaCcwPOUlqnGixYoN_5zRXK0UMKLOSBhu63pTgzMiMLfP9jBSshf1oGcTOzSGgzMDHLx1edwGGEw5-DtzNCq0hjoh8E7gcBHKvE1MLkbkUhUT75ODrk5Og1IBZ2gXbjuPKNvehHSY2rAK9r16-yKbY6OngpBfWKXaD1SOVLar-GugDYs9ylH_1E4H24PPW3qEKdbqeDWudY-QMJStqWpLydNT0PIetVOF9AvRCvgpKd4CRYxZu_yMjf-1crB99sFNJsmE2EOnDi23DNycbHbeqQrFc8G3WoPYEhLHfvHIDdATke1mF&opi=122715837)Learn moreReplayLearn more
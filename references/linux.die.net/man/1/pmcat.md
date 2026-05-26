---
title: "pmcat(1): page through module file - Linux man page"
source: "https://linux.die.net/man/1/pmcat"
---

# pmcat(1) - Linux man page

## Name

pmcat - page through a module file

## Description

Given a module name, figure out the path name and send that to the user's pager.

```
$ pmcat CGI
```

This works also on alternate installed versions of Perl:

```
$ oldperl -S pmcat strict

$ filsperl -S pmcat Threads
```

This command is mostly here for people too lazy to type

```
$ more `pmpath CGI`
```

## See Also

**[pmpath](https://linux.die.net/man/1/pmpath)** (1)

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".

## Referenced By

**[pmvers](https://linux.die.net/man/1/pmvers)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9_GjJiDfyjU1QKUCfgIBlzwP75QEEJFtPKCy_HI3reueKFKt80hHuJUk1-ZuKA1xGFFpei_0VaqDjxXkuF_xxyns259kYe0mf9C5kkkn24jVrw3SfPLfqDH58nRBohIm4OQV3Pu9X6cevcZ2XFVZrQUKjbhnVQUIXBYFqrXV910BEG9aU-pFh6ua6yg8HM7qofKxOIJrfGstjTbLF1QrYv6xu6tBfV9WP7fLOPiJjzWxkrn6dfbRbl-EqELeEQProFlPmxEk4-HcrUso6f8mkbZzPDEvt2cvJSjvvuiPCtt6ojU_9g-bZBNDik6eSNm7TZ3kuoOTiQPmY-VArFPz4P4krWF-VplJjdnGIGVH1wz_VH4Eyd-cPC5mxyVZrtEXJrUNN8N3ZySS5rC8sDDZJhVBa8ndo3hHr1oIZci5xnNDGgUZV-rpRDwROnC4cislibZEIJiI_c3YwTKrKJoiBF_eCkqwk3-uyV0alNj8xBmnUBFNMAX0MEG4zffmXO0RFGp14tqUtBEBDzu22bSnIcT-GtEFmKw7U40VJIwXzTcOYf2gBBN0RHbVCE5J88ZYrg0dPwZMxAvs9zlIsLYms1_VwDo8TapdGK6KMIF8JBEJT0IvAdps7QjWJbzoVyHh-yX7Anqj1e9Fq2mRhYyk0SXo1PFArhUg1GECrCs2T4edn5AZvtfUQ5LCMCMs_TXvicrS8W4Ej1pKLqb4_sf_XBzG4wfHAuAXaWN9C8sGvRg_qXwta2der8XzUCs1is7vlVOlLf_CJY6HZM4ytGgwEcK2C51zKvWypeK_haafQwByd_0Lbqzw1-aPhBWcwaNLdTJP4jkuToUkmzi4QUUWKHq9bTgBNrB2Nw9vxG5gwVqJeFU6oAauCNneFxlpVdCOEVxcad6dbj3MwgFPHf9apdn0JE1aJmcDN1tpfTvQ0i-Va4uIIrXVb2Thly8wFb8186gRp12LnvV6wzwcXGAMch7772uufAZG4MYYPHXWECymg9gaWYNoqQYOtDnw5Fi0SF-MIcWyQ7UQ_h4qr1fAbIOFlklmDuR64JZiptBb1dSft4LHFfe0jWYbFMyqikaYjy0ggo5e2iOTu7Iu59xJKM80mCpPf5BJhkZL8sZqC6BhlB4CTV-NDftft_scL7x1qPzmX5op538vb9G0gUAaC5xNxwCd4EYqLyqC-jvjrKbYIej3TTbMslcy6UksdmSfz7N3NeYGwo4C1KVg04s-E7PU0dIYg7uZ94MJnZQj2z3OqsO3HGENXH0vOTsfW772l0VLnbYqbom_I-zTHielzR6N6iXZs6-vx04r5VtdzcsaBjFFQFuJGvdVdwN6-IuHMXrO2U3_qk6jIoeZJlAnkvARKve8Norm_6dJL7rDluOaa0lojC_nbJA9Ch9dTKwCFEHBpHCMxeC_8jsdAqPBGSLscHRZBh1WRoLkW4ZVpXejD98Cf6A4DWN0LsQZnNG104q9pqs1zeOxBCLcanObHlpvX8EJX3aMaDPA9KN7l7q48CG_NE3qAI7i3fQFCLUMDyN3OEgeQOq48zp1EJJEpBqdOAnqStoO0IrCCNfr6f7CPYcmYNTNNSReydM7ZWKvAn45bJbzDgYNXItF_tkWr0tX757SjnSVl1ydT4XfRdpQV2NG7z5giURMT3eF3w8fjiAXMDQOlMVFNE82yEbUuE5nqhNCQ3FoxuXEWvi4SPgidTguRAIOFx0jfZrsuE-8AeVkpoKJQtKQASAaywb_flRiSgx7N3sWfaaEu_A3B1_q_Qp0Irxp_RxhXsG5Zjca3kAX8fXc_xFEgGVxSlsiFMKP4d7iXXnRcR4jJLsvHKH4NdPOttOTSn1iKDYA2nDQaaVVzxLoTDs8VaYobOQuC0G8Oa6MsMXa524kycB_io6T0dbJULH5fkGJFf03Dv3sEhkRwHeoFi1L5C_sXcY4YwXJsbFqfMitvwIqzCoDyHP8HzJrDVuO7ZRxlTjQE-vDfvr8p6zWWqTwBeufnXxhH4cEtm3ReokVFw5gtz5BAC8x7kGxUI1IxeHrNtmHKpqEApmNcNKskS_hlkwUekLNUE0GTp7vILLKYW6b8AHcuHKXfO4BlOFYUKjLxkrKKJp8RUMHHTox949jEmnfDRi4VIuhUhBIJmF7oJIEaxYU2cnkRT3IG8a9Bu9jDb1xXPnuOR14UvS6zFKatzJ5a93QDyoVpC1MxPCtdwC9IywuZZhhJKpNjlY4lIPmyBmKVeOw2Xp7Fsx6q9Zklh7twXZLINM_limDPytB4rqsntHFQ1kl2UeLTjd795D1pGMpMZjLqbmLfYVW5TIEe208-ac9v6VRn51IsyJfawrVXaTNHuZSzEQ6zjhLf1tsKkCO_N5MTfTnrG-3sLZqAdiu97Ip8V7ZacmddcqOO7mBqF4cLHYdlOnQuJRXbp-PmITwKyRSHaVVpZJ43ztyuWV1jibj5gtEICKdV-Z45tRKJEjnmL_d2C90aYAIqLghpYWFo2AfrDcpQFU-ROOv6CUwaf1E&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSVsyawPjpwzdfSEezzlpa3q6eHXwgR6WiCzOd5tYDo0FmYpIGcX4jrgocQ30_DfKLN8BNRAfSNLyMI3wdf9nwh_zIDpw)
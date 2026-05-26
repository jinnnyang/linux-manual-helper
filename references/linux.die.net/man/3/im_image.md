---
title: im_image(3) - Linux man page
source: "https://linux.die.net/man/3/im_image"
---

# im_image(3) - Linux man page

## Name

im_binfile, im_image - wrap a raw binary file inside an IMAGE descriptor

## Synopsis

**#include <vips/vips.h>**

IMAGE *im_binfile( name, xs, ys, b, off )  
char *in;  
IMAGE *out;  
int xs, ys, b, off;

IMAGE *  
im_image( void *buffer, int width, int height, int bands, int format )

## Description

*****im_binfile** (3)*** maps the file named, and returns an image descriptor which looks very like the sort of thing that *****[im_mmapin](https://linux.die.net/man/3/im_mmapin)** (3)*** returns.

The parameters specify the image width, height, number of bands and offset in bytes from the start of the file.

*****im_image** (3)*** makes an IMAGE deriptor from an area of pixels in memory. The memory buffer will not be freed when the IMAGE is closed, use **im_add_close_callback()** if you want this.

## Return Value

The functions return NULL on error.

## See Also

***[im_mmapin](https://linux.die.net/man/3/im_mmapin)** (3)* , ***[im_openout](https://linux.die.net/man/3/im_openout)** (3)* , ***[im_setbuf](https://linux.die.net/man/3/im_setbuf)** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 11/04/1990 [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVsQ5VrozkmaGQmbgTfhTFWbq2mgo6oY4ZJj7TRewKOZjVsiob3dnAMf6WW5c_mz3I39TBRHI1ITc_42emhWeSdmIG4Wwsn2j1AbOf-4LsjnEZq9JFqjD1OXDCGnWbRXGAbeLEZuIefudPIE80OIQhSOUkEVVQuEPzahwmeiV8PMUz4BRUeEu81nv3U7RuLaPyoMwdRk3bhxPZ3Lx3h9Q1NJVy6UvH3fNtP1x5VW5KOp8frc1JIbA78F-gNw-NsTIlKC1HP1KxphvGGHusqp_ASAursXONznDKuyJHkQ6dSd3N4GrX90MGF15w8dfA69v0_wIufB9ikldi0e9FsvC5B_nCa1-9YB5Y0N5KtKHUHjHh5w46_dM72U3aDuVOxQrp0aX_oiYrSqXg0X8FhZgCxnpas57dfcdQgrFNuoCf2H-PcGIldcBuhXQc58ugH3ovO5R4uV-X3rLXvIOnQoKAtc4XJ4z1m-n5MTzTUmVlD2IeHZiHbkmV09eEreBmQMipaCH3KyK-4hQ3iB9a_CXpCY2fV_udY8WdLamqJqokNIwquOVH4g-lmiNg-ovL7vUbVTSYBoQfQOwXtC2_wNS4WJdfDatxsZ86KCvaDk9o1qCFY2-csjHGpKE4OIvs3HsJDcYWUorJExViYlMaRmPMHI7w5le85EyagBhObnURu3HrhyHDKfSVbOwxn9mjz_1m5qJKf-xhYAQ5GCJXvxjAgXcbDuO1zhYceAOX0D59QNLwI3g1sXOtSEx8-pnkmJq-71emvEu-tLDpqegSqMt8rGVvQvi1H5iljHHKNdf_mVXuxIy6UnhlTooHo_hFRCIjdqMUejIw4sJuyjALAWHknSvxlpiX2e_99SzUwcETYPguMonj8URHa25MozjfYBTAjLvjyOslbd5WqMmxVMMoHkTj7JPAZu9G-jPd6W0LLzB8s0ssERPcNAcNM14mWY2KT5Wf3imkSVQ4DOywcPHYVND1N55gAQZ3JEASzqCNVh09w0NtQKLhzqVvJoNE-RcX27keFA1M1Ci3OKi71P0HUXcNZQPpHdEwqf9_6oEQ0VTcnHUF_KeMcvoE2L1OUzFvJp_Fiv5L1iCqMcG2yQZuBvmI2hkC47yIbRTyTTqmikv8T0NteMGKFeBHC-ZUtxopzev-vqrKkyWEOrrEmwASLztsNRur8lyEj_ELt411RYX9ZDx3BZVggo_ddX62LFR29sLjBHbjOUG0QittJwgHgdVsKAS2eqvA-ylSj8-PKtTw7UHIBGEMiL2ADGizN1gbDTvYNczPY-yfNCR4LYR4HllIQodNZBF9vMPRS-Oyx3kyW7OKk2iQDZeOYdN_PnYgLC7Hl0yzgoFMPL68tU2I5dnIpENJxETIqIaECxJY42DuI4eP-0tSnlR_yWm9fIiS9fffcPf3zdFCYDMsofYQxca-G-BDwEsbHq2rIc8cY2U6WlUw5gfGxnpX0iw1D0Cy0iTd8t24qaTLRs7D8cxVGJE2eaVztiwx2TTuW2Vm-oz6-OPNialcCPGQ7lpoP3M9jbFbMX0jj0QMV8DtSGPS3ohvvfhoKDoEl_iqlD9JUkoXLTLqcB4QFOl4Yt4aJrEtLq_zKFu3-uu80rZeJEwCE7zd4_rgmkaFjmzisoHmxiej6g0mN8jHG5Sxy8nYrG_S8n7UbKGOrQabBwnk7DuX1TjuhP12jgUqcesOGjcd7N2MgDrlpfUcShtpOOgxk3FGyqvGH_v-qdjw8WdYCQtBBCRwxwUkaAkis_guhTQnKXtNL67g10g_MJqMTbM7-4M9Bs-J16cEl9xyIXH1uh24LdWWrN7jJBndKYxH0XRfJFKA8QMhb_t1pioKW3JqjvXQFlbycOLb223qbT4GNRTEXAdYqlxPPZCN8GVETnQQvv0vsqVsPfdZotIdBUibJg2POsU5yjYMmqcKe0Zqlk_Aic_PapM0OZJks18FOLeqyeiyeng5Mo_V0lmZqdM_iNuQ_kv9vC9DGk4546hXdCPWzMIvgflbPON9_hzEGlpvNUKjKulLZruexW5x4bQ7E2Z6TbWALFz1xB2-5AiNv7BbeP68iIsaotxj-nTz6w7eLh974bRNtql1xdX3IP6jnYz18l4GagfddfNNYJ5nYEGfZ8TkGKknH025CGZyJsOySHYMAzQOS3hTDvHY51dHMuGubXQ9iYIPXv1SiiPcEdB0mzMo4nyhQT9WujObeKdFas8n0dvNuYkHaNAKf-s7TqqUFsHoycShK-khnyDOnsri8BtRxSlPu6GHFJyEtYiNLZqAd0hdGHP2i_so979hsAa-JTFhBOnJqsXgthyN20O1-Gp59jUKbWRjZUZalcrd3jHWz_7r4-qWbJmzrdCaXqZMdVCSXTsenQYhWu6pdg1c1BpM9UJvHY5ywbQkRXbdw21PsSiNVGJ9qXWl8KAPv1IW7MXx6IYT1nFX3xhtWHiEn9Iv51QuVKT2wIflMGVk8dxzoUay9xkIeq3iJAeC9ht_C3aJzEh1GYPfo5eVFFpQc&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQLv7-58Le5f6qw49VatvoXW6Nm0RSUy3L3u1Pikib3Dkw7orNoLkkmT_dL5KH4296S4ZRYWHFaYbvFLbbP69vdAxQBnw)
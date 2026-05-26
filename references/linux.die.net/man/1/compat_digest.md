---
title: compat_digest.plug(1) - Linux man page
source: "https://linux.die.net/man/1/compat_digest.plug"
---

# compat_digest.plug(1) - Linux man page

## Name

compat_digest.plug - a plugin for rpmrebuild, for digest compatibility with rpm 4.4x

## Synopsis

rpmrebuild --change-spec-preamble="compat_digest.sh < *packagename* >  
or  
rpmrebuild --include compat_digest.plug < *packagename* >

## Description

this plugin force the rpm internal digest to be compatible with rpm 4.4.x

## Options

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVIsFdFD7-N191pLxkZuC7BEcnZ8IVIC2Jp36Y-zk_a8IP-ftRZzYv9PBTzSC59KzSA2Jp3faSGiEKFitXOdyyA4XgMOq2EKuD3T0p7xJO5LuUl8r74ToSFvd_rOoS4SjtmswiIfgdnssQh_3pGzWQDyiJZ-IQV1vuj1DTgGyfdiIyrG-UIVWTOYni5Nd36I1mv_Tifmi8Td1hNrPotoy6F4e6m-VorUA0uFqmFdF1mZG71ZkqXmHjt6KkjvMsSiNN72BwR8CyVRuFh5wWizvJytMW0tXLPGWEl8Kj5c42VAtmfVbmL5RRy3gSg2OMbWcS8AKFryhLe_P5K2DwvXWvTuPHKt3LQfHnQrK8GrRRvzlutS9jKsrUZpNLHqHUfOV-ZjEGRZPDJExb59DAa04OC0kr2iWF4aqrdY_d74_ule7GZzxeXkS4gONOnUuIAP8AG4l-skjlrfNMnw-zMrYstcnaMxoGdvU05y-VG08Z3lA3lwtLujFomUWKHSWlwMkB1wWanRWIFP1ABToK-MsPKy2wm3mENstHtnu57_rJOTz1aygfqnv34J1mjjY_l1cTkuy3UmGOIFTivlptoWxL0yPzZ8Hsa-C9UZujgdjiwxCcxujfz57LhS8eptW83w3bCuf0E2nLd9RxxIdThZgYj6HVr11VuxrdIukIW9QK9LgOEuZk-qb-3e4SACQQhkfFEOJYB4oycEvHw7YGIhfH0onc-N0Auodq6R9neWdu-CF2UkpRGK1E8qOLM_Rh364OPEZ8drv5T4lhmxVSukOUXN_B8UZjpS2bLd14WkLXzWNniVE8MIMUVuNIyUJy3CQ7H8Cuaaabkvr1cu1ditlVzf7Vwhy8pVcn1_dwDX3CH4HBhwFI_7EGpGKSOgwDyOAfdZzDDM4zkLlfhQHx3iwoYpfBGJ5SX-2H0ymoCBuHBjSpuScY6YoNit71YgvENTymMm0wi2Ml2kAoWV8h5rO21PFcaOE2yKgoPNEDbJDy-WwUCekDT1guw9fiYo9_7HSD4HkxjdMARSC67TCV2Gbn048pS_lgmc4DaU55a7CnsZpTd1wdvcM4SS4NHZ54URE0FnhFdfmV-1ZYvE2c0GqIEg24yK2PFfDwksdBxKCM8zX3AcqXd-wrzg4pJkVWdzlQaIkCHgxp-dhBDshc98o9UWCRS88HsWUHa5thIaiW3vhjs6FjO836rNmKMozV8iDzQFRhZDgXhyuF73ifKcupr7dt1w54dcqHjJcThsm3-LlhYBwzJ-AaawZfLCivlnTVSp7Y8lFYc3-o7UFlxMJA4tEpgROCftIotG5M78Tvjj8oEzJGOs7KXxj0B_RsLxsKig_cSEbWx0Jua0ELbW_mrr8MYApACutBuH0OsgRf067ajcR4d-oyHykred1RQ0id-9_7RutjNEoPFL97MHsrn_IUO2xXCCaJHBuugiA4y1rNFBXm3ywIOMl7AIaefWjIqIDcxGiTAeEgfb2LmNXska2vmXmRH4lkVlXDZXE8phnHB7lzkE2SwzKQZ7lZiyHQUAVfkQ7Z-d43_5XBqec9Qzv5-zCbBf4YHEhkptOH3ouy6jm6Bo6N-8byfAXj0eeE0npU4EqkSBKZG74yip21K0B-i6a32179--TG8kHq0UZOXI4uaJHhAbXV0A_VOlkWSbomwmdjOn0RsJVrRCqdiWDx_aCbO0pln17oT28SoApUkNp1JmaxIQlqjnvoDZAozzVsDe1B3q6_1dUsHj9SokQHdslB9Jp4LHO5ajNGhdtl-O12qS30nCQXCxJej9EA5r3_Mk5pPp08c8GDncgqvmxZHPwvV-P3rHgHeH9JD8zUGCswfWs9gy8uHI0ACQ49DNNFG3t1ZmSJHjoKoPePD_85Z7k6309DZZzXGwW5Jm-ygY5zQix59Oermsu3tYXhZ5bWtQhMDp-CO0evptLJf3ydYBAG90-ptJBrf8vAsNoUHFdCFEPN0a0JbfPfoSHwmEMHg9YR3uejX9-ZdFJxGnZK6VUzgKxxO-1V9yGzXMbmtbTLzgZ-nz1qnidNlwKmBbytAhIXSHMaQZg5Av0X7v9AmF7cto7Vp5DannlGkjDYwTnTOntyLjgBplYg3RdCVq5q2-_7hj9r6J6LSJvlhzekzYGkx7ciX0NsLIAhhZ9GRlU83rSyDood2bhYjqoh6WoP_ajmS7KkJYkWGsflPn6MpxTh9_ZvusmkEXt6BlMlTsnnsi18w5C_aLHjpLTvJoaLmxanJDIQNrnGdTO6di6YEqRnKu5C6C_y0Tu78_ON00pAcFlhryYzOM8XeUhFyubwZxIkUBw7z6omLUZqmis5g0DAXDCVcp-8jpLECslZNBEkKgxc9zrFrrYTOTP_mfwqyNvjxwN12wL7y-_-ZU-rz6EFnqin6zKtfv3ASzE2UVfn0dwkE4gjrsW4dXiJxLK8eic8M6Zkcwer41WzsV9xv_70bu0qgBvs74TU&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTQWNP9L2C2x_MafrpazWrUnRz3SJBUY6EpsuspN2IbR74RoNUfh-I8GK1x9V3rzSK_xBfhD4mrkQUf7ofheP0Vs726ww)

**-h, --help**
: output help information plugins option and exit.

**-v, --version**
: print plugin version and exit

## Files

**compat_digest.sh**
: contains the code for change-spec-preamble

**compat_digest.plug**
**compat_digest.plug.1**
: is this man page

## Environment

## Examples

**rpmrebuild --change-spec-preamble="compat_digest.sh apache**

you can do the same with the following syntax

rpmrebuild --include compat_digest.plug apache

## Authors

Eric Gerbier <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>

See <URL:[http://rpmrebuild.sourceforge.net/](http://rpmrebuild.sourceforge.net/)>.

## Notes

this can also be done by the --md5-compat-digest core option

## Copyright

rpmrebuild is copyright (C) 2008 by Eric Gerbier.  
this program is distributed under GNU General Public License  
It is provided "as is", without any express or implied warranties. See the file COPYING for details.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* , ***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* , ***[rpmrebuild_plugins](https://linux.die.net/man/1/rpmrebuild_plugins)** (1)*  
***compat_digest.plug** (1)* , ***[demo.plug](https://linux.die.net/man/1/demo.plug)** (1)* , ***[demofiles.plug](https://linux.die.net/man/1/demofiles.plug)** (1)* , ***[nodoc.plug](https://linux.die.net/man/1/nodoc.plug)** (1)* , ***[uniq.plug](https://linux.die.net/man/1/uniq.plug)** (1)* , ***[file2pacdep.plug](https://linux.die.net/man/1/file2pacdep.plug)** (1) **[set_tag.plug](https://linux.die.net/man/1/set_tag.plug)** (1) **[unset_tag.plug](https://linux.die.net/man/1/unset_tag.plug)** (1)*  
man -k rrp for plugins specific manpages

## Referenced By

**[un_prelink.plug](https://linux.die.net/man/1/un_prelink.plug)** (1)
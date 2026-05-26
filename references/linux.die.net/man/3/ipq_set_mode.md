---
title: "ipq_set_mode(3): set ip_queue queuing mode - Linux man page"
source: "https://linux.die.net/man/3/ipq_set_mode"
---

# ipq_set_mode(3) - Linux man page

## Name

ipq_set_mode -- set the ip_queue queuing mode

## Synopsis

**#include <[linux/netfilter.h](https://linux.die.net/include/linux/netfilter.h)>**  
**#include <libipq.h>**

**int ipq_set_mode(const struct ipq_handle *** *h* **, u_int8_t** *mode* **, size_t** *range* **);**

## Description

The **ipq_set_mode** function sends a message to the kernel ip_queue module, specifying whether packet metadata only, or packet payloads as well as metadata should be copied to userspace.

The *h* parameter is a context handle which must previously have been returned successfully from a call to **ipq_create_handle** .

The *mode* parameter must be one of:

**IPQ_COPY_META**
: Copy only packet metadata to userspace.

**IPQ_COPY_PACKET**
: Copy packet metadata and packet payloads to userspace.

The *range* parameter is used to specify how many bytes of the payload to copy to userspace. It is only valid for **IPQ_COPY_PACKET** mode and is otherwise ignored. The maximum useful value for *range* is 65535 (greater values will be clamped to this by ip_queue).

**ipq_set_mode** is usually used immediately following **ipq_create_handle** to enable the flow of packets to userspace.

Note that as the underlying Netlink messaging transport is connectionless, the ip_queue module does not know that a userspace application is ready to communicate until it receives a message such as this.

## Return Value

On failure, -1 is returned.  
On success, a non-zero positive value is returned.

## Errors

On failure, a descriptive error message will be available via the **ipq_errstr** function.

## Diagnostics

A relatively common failure may occur if the ip_queue module is not loaded. In this case, the following code excerpt:

> ```
> status = ipq_set_mode(h, IPQ_COPY_META, 0);
> if (status < 0) {
>     ipq_perror("myapp");
>      ipq_destroy_handle (h);
>      exit (1);
> }
> ```
> 
> would generate the following output:
> 
> *myapp:* Failed to send netlink message: Connection refused
> 
> ## Bugs
> 
> None known.
> 
> ## Author
> 
> James Morris <[jmorris@intercode.com.au](mailto:jmorris@intercode.com.au)>
> 
> ## Copyright
> 
> Copyright © 2000-2001 Netfilter Core Team.
> 
> Distributed under the GNU General Public License.
> 
> ## See Also
> 
> ***[libipq](https://linux.die.net/man/3/libipq)** (3)* , ***[iptables](https://linux.die.net/man/8/iptables)** (8)* . [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUlE2TrPchHiFJN4AlisYTN4YBHSM7J-GUsfm-eMGz_FU4n_QgLsVxRwXAf_dT_AecfeQEr-t41NcOaXKytdMDY63odE5ukyNteI_JDzT4Y6Clw-c2_oAWRnBCjj_5q0TRQ3X-gOGQ02og-WNxi_oygxw94yfG9fnwmFcQxSeUR1kXTnCtUWCX3BLwEpOnVVsJEcnARrrVLr2cheEwr9WBrC0KCxrK9tguLfkcKPG9uYMzV-Z1cdA4GffTRWaTzuhNdARGCZQMh0heatd29gAp-dZcZDEgDG5i6WGnO91CeSn3prKtCfjIYC6GUuqIgrVOJb2R67-B7wYcD3pjuSgDhdcaCCuDH-zBhdpyVEUnEg1PtGwWE2yKchTyNHMB-GeV6e-KQlpIG1dXHg4vY_Dz7MfZD6HfubF7R8NqvSRaBX2Nq7DqXeeiFqfGIvGwyL10fjppVZXaWoeJD8Q_SjlBs3NCMD5vEhLku1ZDdIhG_Ew41eqhozAq8bAhpnEMuduvZnFHZrquTG5bTmQ8wEpEmGca62WoqWsH9bB06XceZhWrRvCEbmUeaNnJNhPxxWip9vhVKFKhxLIxkH1iwfj59C4vTtSch246YdNK4usw_76N4r9xJ7TeOOzSh5DyXLA-taPlH_ZCksl4E5-6HIA6CRmUGTd5Ff3tavE95qLv1qXqkSSZ7fG189kbhV_6Yd0HEOoO_8-Ej_HWGkOfm2csKu_wUSPKgJI_ga4L4nX7jHGTJfsXjlaK1paJUq4z6rvCIvW7B9pJsoV7AHx5GH159vlVjMO6Qx-_-h4Aqe51FcJ0zjyZTYnss6gsoqAfJ_c495RGOvwqlMzd1r1TKuP5YV2fd-CzFBvmgCRoWG6Txad4-4UaEWrYzqoQMaF6PlDZZ_Woxp3lQ5GMLbXHUlRV4Uogr7LqYMfPFzlANf7x2M2f7Tx84JhhBuqUbiL0F-es9SI8YJiAkuak27qWIuGTFGmvI5loNzEyC3pdyjHg6FzlOh6jqsnSTw7nM6tGJBRaSPdA0hgIq6rdifb6oA5_2fMdBap-dISjXg79nX81vyf_XXxQbmmt7GDeNBv4LgZhfKZ9qTEA0tj-tLne12AHf6vkABU-T7u74IO0CFhziM2SjBm5JwapgVvmCQ_1_LEaaGdCU24c-KdUaB5B7kmWAikmLktWo85Ix6eENjdeg2nEqtwkeRyPH2iUT7duVU7dlvUy6ZzVpbYhcmkIi4SRyrW1VazbhEdCj8Nc4pqHmP4ua365l8CK_GV0KJfXlxKyn7194kCNQYJactaGAfbj8eGf6FHneRhVKGnXyldR2HaoF7qXG_Aqyok4s3bnsU2lUOWTetjfoXRggEbtfHYoj_A7HwTBXPCO023Op8DYzxCfWviKDVlRuPR08Y3aW95XrFzn9ziGsdqj-jfr8_s_RjjOg4Q1tck1e2jsXBcGHeczdYvvenqITwifutQEubS8XILQUY9mLUSme4-BM1X-gi_hBm_IbHyhDlpzrYGoBiX6qP5IvWZEk9EFHPpSYk6CM8MdUUhbtfRUgnO0-eHHs7mBB7i-XoAFxFI7EL9rsgIR-YDkS8KCZjsVvDEo4BbQAnI5qDshMwOaiQW8w1rqHAQx9mEgBSD3kgLBjM7YRs7sVMIlTocVputP5imGdKGxU5TM_ef2u_LPgbztqehlgbe3UKyRc5IcrmWE9PR7Tq9HFK5RZYFrioI_Zzho99I7V4AW7RqaTovleLuSiTbusR-yZupg3sCw6t7dLM2is38uHPNv0thTN40d9b6IVMy0KlgPaWsxNV8TX3JrkQwjyX3xpbsjsYjyQxiT-OoXApZiVZQLv2E1Tqym8CCAZ1KprAHxfveECKy3TzSDG9LOF9EkFjJH7fuuOMhhmE7Hg8Gj_OKrKBWNZjuW_82iB2gbr8j7OPJEpCssYFBTpLuh5Wd4PnKxaaUFHg8Ds1WAW6fgyH5vrzlJmkSyeYDD_dfnVyJY2IjAx5HEaPwxt9k3uWw3OTPjOK5K0yp2P4K5dcubi12oylPVHD3jEkcaqlyGSfsMdKP5rMGSPOeImh7QX9OspQ9YaEMPSPGSSmZYo8KL0NWPM5-oe0YF7_1Lo3yEia1sXuVEJ1yPFQYuMFQvb--694nRL--g7Y9FVdPpySzOMU5aweQJzbuCyAJsTd3QQZF2eHx339Xpdn5Id4UNdccW7JhwnWTjGTd4LfmVPI88a-Cv_ZNzk0iDfBOgAYjJ0bNMySnlHkv6LlcPZDwYsbB1923hhPT2RliVoqK-Dq_w3sz4AHPD4As7nytW0-ussvqz6oTgBE5O6_ox5tL8HeYWpE_qxRZAbMtsvPaX80bk8tgNm8_PCyiTUVE17LhuURqUj0JjFa2PwaY2nPLBG8jyC-4yWfq05j-sB2yHbJFGlD6vgvZCi_S9VlLvNkYczc6EFySwx9LW6axjVvLrztOKpgZzvnIUsSxo5KelVyIq_-nCzhbUvLlEsu1kPazKjlHkMdy9_4LiDvJAtLJ_1&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS3NtD-zXWPdrddsyXJR9sCYJer43Jm-rdC3UaJBlxuhm08Do_FZG5B-cRMAQ7r1K3x7OL1IC_GhPc-TVmO-m0wZvQj3g)
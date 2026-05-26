---
title: "isic(1): IP Stack Integrity Checker - Linux man page"
source: "https://linux.die.net/man/1/isic"
---

# isic(1) - Linux man page

## Name

ISIC - IP Stack Integrity Checker

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CF1DtiLkBavnpBeGztdEPluq1cajK3YKHAaTx9ZfJFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgThAU_Q50_ZU-5Yac_sD253YW7yoM758R58CyImJJCN5MYXAytsDTDXczGUN_1dfxoOOIfP76U9NOkuLMYjiZV76V397NPT5hAvgwydr_pPDE0NGlbBQyFNUZmBSRiJk61mHGqOJWHkyBYWbVZSOZmclsWST849i1L_H4j0MhOXFjFLOWrEg1w4JyWw5IkUjkWw9QSt53KECp9aSeAr6cOVP1zzCCP_rFdy5KSk6p9kombRiI6k6Ign20k5ovmdKy4PtOvFHfXDkxUuHAj55ST4s_treQlpPh3X517cZ_ycGlDc2cAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNPU74mNsZQDsQlXKcyVnbTmiIAKAZgLAcgLAaIMDyoKCgiO37ECleKxApABAaoNAkpQyA0B6g0TCOTT84mNsZQDFeFZLQQdFnUtDvANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABgi_xAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI-c3ziY2xlAMV4VktBB0WdS0OEAEYASAAEgKjXfD_BwE&num=1&cid=CAQS5AEABaugfSeaqbAPEzim84bPj0XMtJ2bMbAmIJPmZ37lyVJOetMmbJTLaZUPkWyrz21vMDi9e2jqwjRQCEBP_22TJB6bvTYt-Shk5o5pZChqWtTpfHD__fhGOE1K38PwPm2qLOpCGRD2jmjlH4KYpN5wQq1cpOkpUrZE5N--HY4W5cKHBjnKG8yC2yy2SgYOg6F5U9URseJ5IP2sn8YIb7Uq6KzJALbRa8f4ObdMKauY852zkaU-sXCJPD3tShInd5oM1Sek7QjGs6DbWWWfwjhtBk8FEA32ZNH8L1zUyaRCji-9mwkYAQ&sig=AOD64_2Qq5SnZIcq3-Yv2a7c3yxc2-plDg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI-c3ziY2xlAMV4VktBB0WdS0OEAEYASAAEgKjXfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVy6KIpszzBehgiQPh_8h2cNUPZioNA1AmfivI_ovCLkAP-UWaq-_Yo2IdHjgkjZgVaTmSRGTiVzbdEnVpMEHPlKHvJvlAgyPrxb8OzCV4K-J-oHslX-nLuqVMkDMT1lS4cMMhIzo7eng9kH9wwgdeLcm8-OWVKtVMYSg80c6D5HgTgwqQo65nsF3NxHyVYRcZnPMvGyXlEIjpYNztI_8vHzNoeKigoMUQSov1bK0LKCEPGaNa_YpO2n50uPfSXnN_TNEyDad4pCjSdaWdS262zjmru-N01l1surtO7ZD4zjcjbsUIGC-SVjBbFxWU4nyxBjKnKx0kt4Uws9wzAbBObmCaSdLU43qJLdMp0TYccOdVS4sj_3i76xR7f86tEavXR5U2MkXLUIv9on0YSMuRzVHSVk6gqR1jNrFA0UPzan3Tk518qDIodfOaoCrGswI8YwcQAcmQkms3HKVWl5hispMeETAJosFYshJOCOtRQvDGUIkF6C47a4JpeMUhB02Q7w73cGNgOWT5bdPDTZC7Agn57omOMcpfZseuZSX4zGFEZfDRRQp6FVajhDol_dEtn8mtoI35L1Smbp8wtSh4Dwv5ifL8sT2WR2JnTMfb4BgCPDjDJv1W0R1JufG5CnXwZZrYNe05H0Dr_ZUtn06jsAdMH8kOhfx69ugzXp3Q4sRQK3zmbsvhGuxNmN3Q_sjN4uIoHU284HFQ9Ru-DH5CLuuRUkyArGHHiUZbGInLeo2MmnSHZ0Y340TOmQO4TaxM7oTzV6XIzi-EaXAt7u79Mktb8ZwaAycJO5GwokA028ZKM71tUgSp5RHVx8E-rKpYtbKz7PxouZX1vyj6BBG4XMNEyWfmBWDLqUSehNj0u122tCT1z4Hb75-rZ5M_DxhsnoZeN1-g1g6hCkOkm0Ek7N1IyZcfu9KyR7djk5Z_56lFtAKAqKdySEAkAE41A2uA4J8hGsP4xUUIwh54s06dAHWkWIE_uyO1zSEElsjzD5LCgsdHFhAjDaRDvj_CCiXHuUoyBvXWml0RNFw1FPCla18V0_ckmPmpW2osOiZ_SUl6oxweG37MfrqNDQvzkBzVfjSAxKPf_JvwnPqcFJwh9oTanZgmGWF7bUlOPb1ZSoFRg2AHJiO9A7stN1BFvP-JFAijoYMz_VLnni4xyTOMiQET2vxHcNDeXLYyU384mlOfHtvN8hva9hsPOdjjtfvPsT4rxcsvi8skapVf5B3pEbb_riu1V7MbYsG-TrU1v8O0ikLyFC_R80Pvqb4QdHsUzi3D5G30m0Dk6NfKtG4hSa9oUEwtRshecoLqg2rOhP81UcBM39hUOyfgrRJ_6zxt1UFPgRypjHvpFsef08UmKlRCZI-ZwduknGet_AvJPq78jpaFQQbBmcJSD2k3WUchTZyU_U_dC2aMaM0ioHudInVtjV1GOH9YZkJI6qkq2HyZkd8X7t332gCT09YRTIK9YJ6zkYCq3EQp73KNpsk4OWUZsTg-u4GjaRNI268jjJH5sd1NVB3FLttCGdDvO55o3JEc9fzfEYObE1nXl7K8-d0CygUOum5HWrUZH-v7gvOoQkUt1x3H4wbSltoOeYXc9kWC0Pl4zf1dCwEbNBZt5JwI5Dad2N7_21HHzZK-mt6ijyqBvzCb0ommDjpNGdXMI56h1ybicrOJwyu2hkv_MZHRNr92FMSnaVwtOWOb7kWjwvlmb4Nh72yScgeRimbQUd_JEj6Vdv2xyUO7vL4M6JSf0hYtw0A9_PDERtVf9PH-05hr6wRODDe1qpCBug9WT7tm9r0mX2TQHFTXzfpUhZ2Vey8QiFTBzIJy7DucwKLBsFevxfRSR-p6v54dbdWSkN00pv8lQwrn1wp9NZfn1RyHtQa24xDSBpEAXDFhnEARYZiXdv1ar0pO1VtFzPYzTZlkVATBVnglEC9baZcf6nRUVKJKPZ6YJpucetvwiDHJtKrjkJxa3pjqUqzzoo0KdTMDXeRaHXH_-LV9dHxlXaIsM9Cam9g9YuWhFFd72WzsPx4HPUarotl5wdq5P_55bW_GffMRRUpXdgIlVkX659iISulO5ZSr57gARI1PfrmMoO31WhI0e_6_EZ93g-YG0wnL70z7LS2BpAeGcGNcWtwGcFs8gHta8tiIykpot4U2XIbiQXwauO_1WL66DpIETIyA7eqDD_W9Nbc8CMipm8CdRwwBH_MZuqwRGY-qF4kLvx2K8naArUiCIcqiLuD4MH0zHqXu5ZyhvE3k6QSDIgVa3_qba5n9-i1sbDbGiXjxEyOPM3iV32Bev5XeXc7xDeJLb6lk84LEVlzlQrhiriwjOkjHQsUFkKA6Wemq-su2z_Om-kT7AmoQifUPKH_YDFlvdHTwecEnzVqR4mpUtcHd9vbqloZgJyBC1GSTufaR-v1s4WdRh8EvArnvMMj-_Flzb99N1KzxprOnFJlVhAUVLWJuN8bRB00Gv0yRxFZDjEJ898AyD04dKYQ7vm11OMVQrOdkjUnkmW6HOZvq55qJoGujSQCXFm5Q_JjE9c6Xx07mSUwpfLuKfkg2mxDwI46UNg27qpQdfanVi_Ez5lwTnutY8zwo948k1TrPlXZwWGcGUtE5g5ZpjoP6DVGHkpAL0iNQMXrEU9WTn6LgPlMnPLk7a_gWMaO-_bFNcv_2qRQ9vVZ-VgpK_Ik4Bf853feyB4SlZ7d1Qmen2U5eGjx3LwgN6a3JEPbme9P5BnlJpITYEL0r8NmLySjGOdUaS1lg&opi=122715837) **esic -i** *<interface>* **[...]**  
**isic -s** *<source* ip> **-d** *<destination* ip> **[...]**  
**tcpsic -s** *<source* ip>[,port] **-d** *<destination* ip>[,port] **[...]**  
**udpsic -s** *<source* ip>[,port] **-d** *<destination* ip>[,port] **[...]**  
**icmpsic -s** *<source* ip> **-d** *<destination* ip> **[...]**  
**multisic -s** *<source* ip>[,port] **-d** *<destination* ip>[,port] **-i** *<interface>* **[...]**  
**isic6 -s** *<source* ip> **-d** *<destination* ip> **[...]**  
**tcpsic6 -s** *<source* ip>[,port] **-d** *<destination* ip>[,port] **[...]**  
**udpsic6 -s** *<source* ip>[,port] **-d** *<destination* ip>[,port] **[...]**  
**imcpsic6 -s** *<source* ip> **-d** *<destination* ip> **[...]**

## Description

**ISIC** is a suite of utilities to exercise the stability of an IP Stack and its component stacks (TCP, UDP, ICMP et. al.) It generates piles of pseudo random packets of the target protocol. The packets are given tendancies to conform to. For example 50% of the packets generated can have IP Options, and 25% of the packets can be IP fragments... But the percentages are arbitrary and most of the packet fields have a configurable tendancy.

The packets are then sent against the target machine to either penetrate its firewall rules or find bugs in the IP stack. ISIC also contains an utility (esic) that generates raw Ethernet frames to examine hardware implementations, and the "multisic" tool to check multicast code integrity.

Starting from version *0.07* , ISIC includes utilities (*sic6) to test IPv6 protocol stack. These would of course need IPv6 enabled in the system as a prerequisite.

## General Options

-c <# of packets>
: For esic only, number of packets to send. It is equivlent to -p option used by other utilities. The default is *2^32* .

-d <destination MAC/IP>
: Optional for esic, required for all others. For esic, this specifies destination MAC address, and the default will be broadcast address *ff:ff:ff:ff:ff:ff* . For all others, this specifies destination IP address. Use "-d rand" to send packets to random destination MAC/IP address. For multisic, "-d rand" will make destination IP address picked from the list [224, 225, 232, 233, 234, 235, 236, 237, 238, 239] randomly.

-i <interface>
: Required by esic and multisic. This specifies the interface for outgoing packets.

-k <num>
: This specifies the number of skipped packets. This option is useful for identifying the exact **packet** (s) causing the problem. Default is *0* .

-l <length>
: For esic only, the maximum length of packet generated. Default is maximum ethernet frame size *1500* . Length greater than default value will be rejected.

-m <num>
: For esic, this is the number of packets between printout, default to *1000* . For all others, this specifies the maximum speed of traffic generation, unit is kB/s

-p <num>
: For esic, this specifies upper layer protocol number in the ethernet header, and default to type IP *0x0800* . For all others this is the number of packets to send, default is *2^32* . Note esic uses -c instead for this purpose.

-r <random seed>
: Specify the random seed, default to current process id.

-s <source MAC/IP>
: Optional for esic, required for all others. For esic, this specifies source MAC address, and the default will be the MAC address of given interface. For all others, this specifies source IP address. Use "-s rand" to set source MAC/IP address to random value.

-x <num>
: Available to all but esic. Send each packet <num> times, the default value is *1* .

-v
: Print out the current version of ISIC test suite.

-z <source MAC>
: Optional for multisic. This specifies source MAC address for outgoing multicast packets, and the default will be the MAC address of given interface. Use "-z rand" to set source MAC address to random value.

-D
: Available to all but esic, this turns on the debugging printout. Caution: the program will print out information of every generated packet, the entire output will be huge.

## Percentage Options

These options are defined to all but esic. All percentage options have default value of *10* .

-i
: Available for icmpsic and icmpsic6 only, the percentage of ICMP packets with bad ICMP checksum.

-t
: Available for tcpsic and tcpsic6 only, the percentage of TCP packets with bad TCP checksum.

-u
: Available for tcpsic and tcpsic6 only, the percentage of TCP packets with urgent flag set.

-F
: The percentage of fragmented packets. Note for *sic6, this is the percentage of IPv6 packets with random fragment extension header.

-I
: For *sic6, this is the percentage of IPv6 packets with random destination  
  option header. For isic, this specifies the percentage of packets with random IP header length. For tcpsic, udpsic and icmpsic, this is the percentage of packets with random IP option.

-T
: Available for tcpsic and tcpsic6 only, the percentage of TCP options in the TCP header.

-U
: Available for udpsic and udpsic6 only, the percentage of UDP packets with bad UDP checksum.

-V
: Avialable for isic, tcpsic, udpsic, icmpsic and isic6, this is the percentage of packets with bad IP version value in the header.

## Examples

esic -i eth0 -s 01:02:34:56:07:89 -p rand -m 5000
: 

This will generate ethernet frames with random protocol number in the ethernet
: header, and send out through eth0 interface. In the frames, the source MAC address is fixed 01:02:34:56:07:89, destination will be the default broadcast MAC address. There will be a printout line for every 5000 frames.

isic -s rand -d 10.11.12.13 -F 50 -p 100 -k 20 -r 10
This asks isic to generate 100 IP packets with randsom source address
: and fixed destination address 10.11.12.13. The random seed is set to 10. half of packets will be fragments. When sending out, first 20 packets will be skipped, isic will start from the 21st packet.

tcpsic -s 1.2.3.4,69 -d 21.22.23.24 -x 2 -m 1000 -T 30 -t 50
This advises tcpsic to generate TCP packets with source address 1.2.3,4 and
: source TCP port 69, and destination address 21.22.23.24 and random destination TCP port. Each packet will be sent out twice, and the overall maximum speed is 1000kB/s. Of all the TCP packets generated, 30% of packets will have random TCP options, and 50% will have bad TCP checksum.

multisic -s rand -d 224.0.0.5 -i eth2 -p 50000 -F 50 -z ff:ff:ff:ff:ff:ff
This lets multisic to send 50000 UDP packets to multicast address 224.0.0.5 with
: random source address and source/destination UDP ports. The egress interface is forced to be eth2. 50% of outgoing packets will have fragments. And the source MAC address is set to ff:ff:ff:ff:ff:ff.

udpsic6 -s rand -d 2001:1:2:3:4::2,161 -p 1000000 -I 90 -U 20
This lets udpsic6 to send 1 million IPv6 UDP packets with random source address
: and source UDP port, to destination address 2001:1:2:3:4::2 and UDP port 161 (SNMP port). 90% of outgoing packets will have random IPv6 destination option header, and 20% of total packets will include incorrect UDP checksum.

## Author

Shu Xiao <[sxiao@cisco.com](mailto:sxiao@cisco.com)>

## See Also

Libnet ([http://www.packetfactory.net/projects/libnet](http://www.packetfactory.net/projects/libnet))  
ISIC online ([http://www.packetfactory.net/projects/ISIC](http://www.packetfactory.net/projects/ISIC)) or ([http://isic.sourceforge.net](http://isic.sourceforge.net/))

ip6sic ([http://ip6sic.sourceforge.net](http://ip6sic.sourceforge.net/))
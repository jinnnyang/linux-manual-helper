---
title: getsubopt(3) - Linux man page
source: "https://linux.die.net/man/3/getsubopt"
---

# getsubopt(3) - Linux man page

## Name

getsubopt - parse suboption arguments from a string

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://lg3.media.net/bping.php?vgd_asn=26042&mspa=1&vgd_l2type=weaver&vgd_wlstp=0&prid=8PRVCXX19&ugd=4&vgd_oreqf=one&sc=UT&vgd_ydspr=1&vgd_hb_audit_2=116211091&vi=1778548354992386243&cc=US&wsip=170763683&requrl=https%3A%2F%2Flinux.die.net%2Fman%2F3%2Fgetsubopt&ybn_cc_exp=0&vgd_bqs=6&vgd_tsce=L1227&vgd_setup=c21&hvsid=00001778548354630006471948803368&vgd_hb_audit_1=8CUU9JF8H&r=1778548354631&vgd_cdv=O3181&vgd_oresf=one&crid=475646338&lper=100&vgde_bdata=JLEYv9.9H~myJLEYv9.9H~OQOeLvXif.FA~N7-mzj5ejfLMQOvfhF~J-MQvf~QQOeLvHhh~EQ8MNvA%2CA%2C9%2C9%2C9%2C9%2C9%2C9%2C9~EQ8MOv9~x8OvuwYKdi16dPJcY-3p749sa~jMG8OOJLM8OvHF9~NejfLMGvu.Hu~G7OvhFuXuWXHWhH9hA9FWuX9ffHhXH9FWiFWihiuW9ffufhhXWiX9XHHHHWWXWhuuuAiAAiuAXfWFfWFiuFXfFiAXifiXFhuA9AXXfiXH9WhfHfhfFHFAWhXXW9HfWFhhHWAFuiAFh9fufhXWFuHFuhFHfffffiiuh9Xhi9XX99uF~jMQ7MQNvA.uF~myMYQwv9.9H~myOfEMGv9.iX~-YjMG8Ov9.9H~Q7OvFfHAhhAWX~LEQMGvXi.9H~OQeLvXif.FA~j1Q7v%24%7Bj1Q7Mkj1y%7D~%3DVvAFXu~8EvqI5tF~1GYvu~jM+Q7QvF~xjYMQOv~G1Q8QfvuiF~+GNvu~GO7vuhhWXHWAXH~e8QMGvhu9.fF~G1Q8QuvuiF~8QDJkv%24%7BLJkLJQwMNmxz7JL%7D~jMuMLzMQ7vF~w8Q7ejfLMQOvuXWf9~N7-mzj5ejfLMGvou999~w8Q7ejfLMGvf.Au~G8Ov9.9H~LGYM8Ovu~O1LeLvXif.FA~ejfLMGv9.i~%24%7B%3Dj8Jz73Tmy%7D~8GNvu~zQlvA~7yQvfX9-fX9%7CA99-fX9%7CAAF-fW9~7Y-vfAi~Y-GU7v9~Y-wYQvHW~Y-wYJv9~kExLJ+vu&vgde_ydsp=%7B%225ON%22%3A%22Nfu%22%2C%22GxNUJ7I1YJ4z7875%22%3A%22pJ1eJL%22%2C%22GxNUJ7VO4z7875%22%3A%22iiii%22%2C%22QEx%22%3A%22XuWX~%22%2C%22yE8O%22%3A%22%22%7D&wshp=0&lf=6&ssld=%7B%22QQNN%22%3A%22Pb%22%2C%22QQN75%22%3A%22OL1EJL%22%2C%22QQ8E%22%3A%22AW.uHh.u9X.9%22%2C%22QQQN%22%3A%22P_%22%2C%22QQl8E%22%3A%22%22%7D&vgd_cage=4&cid=8CU7Q771E&vgd_bid=379012&vgd_rpth=%2Fv3%2Fadcode&gdpr=0&vgd_len=1670&vgd_end=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQsI4Z-NDClTaJm5Obf5f1gNOg1SLhKLE34oI6QjV9ULBFirMXAndOcaEjSpnxXDAqYo4-Q3aeLRI9ki-uO5I-TtxfTyA)

**#include <[stdlib.h](https://linux.die.net/include/stdlib.h)>**

**int getsubopt(char **** *optionp* **, char * const *** *tokens* **, char **** *valuep* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getsubopt** ():
: _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

## Description

**getsubopt** () parses the list of comma-separated suboptions provided in *optionp* . (Such a suboption list is typically produced when **[getopt](https://linux.die.net/man/3/getopt)** (3) is used to parse a command line; see for example the *-o* option of **[mount](https://linux.die.net/man/8/mount)** (8).) Each suboption may include an associated value, which is separated from the suboption name by an equal sign. The following is an example of the kind of string that might be passed in *optionp* :

: **ro,name=xyz**

The *tokens* argument is a pointer to a NULL-terminated array of pointers to the tokens that **getsubopt** () will look for in *optionp* . The tokens should be distinct, null-terminated strings containing at least one character, with no embedded equal signs or commas.

Each call to **getsubopt** () returns information about the next unprocessed suboption in *optionp* . The first equal sign in a suboption (if any) is interpreted as a separator between the name and the value of that suboption. The value extends to the next comma, or (for the last suboption) to the end of the string. If the name of the suboption matches a known name from *tokens* , and a value string was found, **getsubopt** () sets **valuep* to the address of that string. The first comma in *optionp* is overwritten with a null byte, so **valuep* is precisely the "value string" for that suboption.

If the suboption is recognized, but no value string was found, **valuep* is set to NULL.

When **getsubopt** () returns, *optionp* points to the next suboption, or to the null byte ('\0') at the end of the string if the last suboption was just processed.

## Return Value

If the first suboption in *optionp* is recognized, **getsubopt** () returns the index of the matching suboption element in *tokens* . Otherwise, -1 is returned and **valuep* is the entire *name* **[=** *value* **]** string.

Since **optionp* is changed, the first suboption before the call to **getsubopt** () is not (necessarily) the same as the first suboption after **getsubopt** ().

## Conforming To

POSIX.1-2001.

## Notes

Since **getsubopt** () overwrites any commas it finds in the string **optionp* , that string must be writable; it cannot be a string constant.

## Example

The following program expects suboptions following a "-o" option.

```
#define _XOPEN_SOURCE 500
#include <stdlib.h>
#include <assert.h>
#include <stdio.h>

int main(int argc, char **argv)
{
    enum {
        RO_OPT = 0,
        RW_OPT,
        NAME_OPT
    };
    char *const token[] = {
        [RO_OPT]   = "ro",
        [RW_OPT]   = "rw",
        [NAME_OPT] = "name",
        NULL
    };
    char *subopts;
    char *value;
    int opt;

   int readonly = 0;
    int readwrite = 0;
    char *name = NULL;
    int errfnd = 0;

   while ((opt = getopt(argc, argv, "o:")) != -1) {
        switch (opt) {
        case 'o':
            subopts = optarg;
            while (*subopts != '\0' && !errfnd) {

           switch (getsubopt(&subopts, token, &value)) {
            case RO_OPT:
                readonly = 1;
                break;

           case RW_OPT:
                readwrite = 1;
                break;

           case NAME_OPT:
                if (value == NULL) {
                    fprintf(stderr, "Missing value for "
                            "suboption '%s'\n", token[NAME_OPT]);
                    errfnd = 1;
                    continue;
                }

               name = value;
                break;

           default:
                fprintf(stderr, "No match found "
                        "for token: /%s/\n", value);
                errfnd = 1;
                break;
            }
        }
        if (readwrite && readonly) {
            fprintf(stderr, "Only one of '%s' and '%s' can be "
                    "specified\n", token[RO_OPT], token[RW_OPT]);
            errfnd = 1;
        }
        break;

       default:
            errfnd = 1;
        }
    }

   if (errfnd || argc == 1) {
        fprintf(stderr, "\nUsage: %s -o <suboptstring>\n", argv[0]);
        fprintf(stderr, "suboptions are 'ro', 'rw', "
                "and 'name=<value>'\n");
        exit(EXIT_FAILURE);
    }

   /* Remainder of program... */

   exit(EXIT_SUCCESS);
}
```

## See Also

**[getopt](https://linux.die.net/man/3/getopt)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=06c5ee2fad7c75035504032baf43758b&acid=35131&data=2NDIYXA1mSWd_mX6-dtNjPktAoXfmj9KngphBuaspTiH1lrnY5V4qTe81kZoRnrBu6BLPHxIth1E9uashbiKja_qStSg3B9OfiozbACPT8iEl9F1Uvy1snV5fhiD5VJ7gKkSoPclLlMp1s9aOV01dUOyFlxXCKylSmlBY65S7suTXwpXLSIv3jFIpCMjGHi42mq5TskRm9WJNRh7hYDgAlZt5BIHzYPBNIXYc3PXek0Xjmkz8G3tFlBAo2lhW2m041488bGAJWhfQMyUvgt4XItXJblktKNHks850mbbnBJzJ-i7r3AUC9PWZTJHxet4s21COWe4jTpioY5fB0NKBD258ONJ1YZXZHQUxqPh2weG-HPISAjkzZIV5yLSSt27XVFjIgs7Hp2hz14iKX1MokquBtUPljBM3AO9mXn4I6f8MymKxPqj76carN6s-kxt3uQXO_LP8dGhbgIzR11wZ5G7YNMb1vcaU2xEcq1VwbI_LwsJQs1TMHQnAvb1bcYsjnW1E08G3UeycD2j6MgS3oxX_rU3hiODreepw_kxiZYQzAoFk9ZlibSN1fdjlmzZ-6-GPUOROlMiD614H_KEm15niwXTHPw7sePyU3FXF19ZsftMN7c89kUDsO6JXBrnlkLa9mvjbOZdpQ5WvVdxMmHO3-QpBBf9B8t5NfZrmTNBI9lWwfY13h5KZ1vMWNV6EIDh8IWhssJY-DuX0lsOOa9ikWe3R1QIOor_9tGjhO61aX6AhkZZLAF_6mrM3J9YwwLbXxPGOzq1WNmICKOY1EZiCVr17kanrfw1eHxBksgp1HRJgptxl8PJ4b42XzKFQyo1EG3IPFHUnUFWTkWXbwgYVzE0LALM1kHd3vJNoNISePrueAYg925NCaLCgL6hirY1aEEX5eQ47UPMZWNDxOhTewKW7dDMLvpcfXLblrjs4Tn45kqTdfoq1pVRhPWC-hR-lmq7aNiS1H0qz3fDHuDs337hiM98rrD5rBeAqrKaguyubUHJkJBLZWvEO-7ngMVYT_qcwaZKL9gk6TimaRpDjfefP0EKwUnAnt3CC_V0xwejdBPuFq6y07Mxr_kIFZJNhAyGKnGYqeiyyVqw_rBHEclgV-UVAqEFkSuFFWmbHDBuaFrYp5Sc_HTcG6Jwb2zqG8vs1P0Za_RW3pttX0lnEeHGTOp--F5evmb8jebwvHHkd4AUw1yBjb9bJNtTadonfqxCMNjhaC-uOYdXqIQcv-jq0681Afz60AAksWlTBJ7q1N58EzCgzZEl0WoEMoj2niAoanCuUXlLbblMe4f329QthKLJxZJ2PnOWOppKOGY7EMcYI11KzGpBTI6x9Kluyw6y6Zx6dm-i5zIf_LUvJIFsw_s6HEyuKcUULOT6pgVsUYHn384e2lOUz6ZdQUlzIlNQPsEayQGc-bIGUkpgnN8y5xYg8QERquE3Kca2JoCFAi5nFioXihsdV9e4z1Gq_U5P6W22qQhr0twltcL0KyZrNsx9QXU41jIsNzqRxS4kxgptZnCGibKygOjzDRTlOujF_e0dQ_Svr6f0gIqJMzwhC4DdEC2wtuXvYCLFziva2-aJIrc3czrQsYXpQa-3OtM7L0krDhKimIbQELrhlUmhAJSxhapW8AbbM1ubuNR_iVvQUsTcFqgmmx51h1CH5cNohBDYRhDJHFjn3nYhIff-ckJF8X3RQSjTSblk6WbXOrCOrRSNcgjDv_zgGWxMGL-a_I8JNHYaITOWrOcXuAiOESCcRzYxCm-EjD1q2G5nsOp1h7yd6dD6TB_OInN2MgsrjpUA989y20gde4HrQUW9CEbjdc_e_NymzVYqBlW0rkvqRVeAkts2LADXpw5wvuC8BVJjYVfdV6dQlF9z5sZ8wqLi-_XriG_7pwhwzeIATMMjksctot7jcyip-7-Y3LA8uf-ONNa9O0blB17-EgL-JR1nEMfGjvUTO1SSkej7Rie_BK2jtkm8kokt1EVq8uzMKPXc6iOa25bmoMLpLPBPlv89h7vzGXBobozNVGcklR0aa5HA_Bhoc1fnp9RETfTfrzY-mQALFyo3b-SvXYvdzEEDzRSmgHVGcLW28Btjqc4EOPhejQIATVxago7t_MVjHBqdKuI2HAd0NbuXI8I9cuCex_kv4GNYLDfd0ZEky-n_ZubjQKXz3iKqo7mEbh0lYiU54026rEi3HnQj3dd3J29Onv1PzPOwr0w0gW85ujwAWK7fut30hQutAbef59xYtGBdrhjpww2kdA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016694&tid=102&gprice=s7TMRMNjTaJwtzbMpXGriO6KxQtMKoVz9L9gRYZZBM0&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCn2sRgn4CavCEFeHLodAPusqxyQWltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_Q5LPCnoAL14sjjoShHrF80Dc7R2KXlRsTUTTgD7YQVyMgr72nqYvFyE2nyXiuqK1NwZGHIK7Yat3NdT25qTOt8C5JLtmmfO_k8zN5qQdZcRv8JPkcTSd0azq08aY9aMT5sJN9aC7mJevpsL6pmV_iWnRYm1aMAci4WUVUZhXSyvI_77FKdnZq8q5XZJt5Ya920UB4kRClMmbBd7t9xBX_9LiznIbU-dzt-mpzQys0eaIG7yJQjIgfWmNP4Qu6R0BIyAoo3hB5X2RN2pXumaWBMFdonlOlWlKsLmnjpQ56pCR5dCxMEhICod8Pyx0LJTykm6D9Lt7jrtW-E87iHqq87J7nA4AG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WIOsgffIspQD-gsCCAGADAGqDQJVU-oNEwiD1IH3yLKUAxXhZQgEHTplLFmIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCRwv3SQGAMlAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1FqNg0a7aS1RPMo0TV1_1O1_GW5Q%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=06c5ee2fad7c75035504032baf43758b&acid=35131&data=RDalu-htalq2GnZsRkV3OQ2admRePiUCpm4ojAyi4s-OHYWqmHBV1V7SYf6vOFk63lfXA8kF-F8Wp9Hh4JBjSnUB2Q5Aa0vUaRQIuKO-A3_iIzTNU13PxYKzVYXzXVEZ--lkBLljDuoIRhv3_9sxx6FN7PedbwduOBTBrEssdp5_it9YnZL-RkCci_R17emwrB9BPr1IV5gaKNqLNQVqETH5iCA2gWsPiT4hk7J_D_rhQzz9_-ZOE8Ejfp4C_b6B6ZgXNwbswfug3KrXSwlu4V2635CVdyc31hno5y9DGH_Z5zJ5GrrUxpSDu_nYS9_IoncF6yTB74pkvHaxSf5GZZ3XRkrRFeU2McwUZNOtebX7q9-RxglLufZxSdtDZGanGoGnb3rD5OB6eQez-QlXWfcMqfJv4czRgwa7TkEarw2PvmVxATOYQu41PBkFPwqlYZ8XNr0JKIuk70jbeNvTsYkMuFNEW-63LeYD2FIPwVDYHWGDrHXlPj1CMYDDYhQnu7I2Nxj9YLDFgBC8v3xx7LOAVwONUsxxyQbLa7q0RINrIsSQDFERedt73GqmO_haJiem7gCu9Ga84llNcD_UL5wil-XK4B-IfYfbRf-l2TTFHJ_j4Py3Eijas-RqY1Rxn1Wk2VsSGNPON6kCSfPCgPiDUqWw46ZKrrgkD-WPrUm6zPoXwJnXxmDkUT3lyW-OQTVEd8DT7mzmUIDmczxudytzrokxcZPN_xaM41OLzciYXczeaOnqM5OwA0QgiOWrN9C97mKUZW4OuP7yL10_cmwEBd1hqld6i68ixDmeRdrABrvsZsY01jw9FPZ9nspAKw4sG6pbznYhY_TvVD81Xc0JmEnVBQjMcshmIvsWQwqeN0O0kpioxsJ4Zs_aIOfo2-t4MWpwZEaKGFEx3QJ7q4chxKlpdoEPLFerjGwKVtbMmX7123yaoAneZVlOT59P6u-XlW73UBTSFjdThrN2Hk8ok0lV9zr2ps0s70xE7FSohHXTtnXf3-2nuADth6K49YdzFxVnnDqWURUu--VmwSEK2HCJ5u3VbMYGV5rDyz5UtSluVhM6GMmiuhVRrHRMpq3VcsWhP7HpAbWhdAvCh4_z7uGCNQ-OnBQxki3QFSGM12yBcfNTjTxrsOHVCTDeOYtMGFuyGNiSDO-fXVEwMRELf7M_-gKd5J8YhM1FpwD12eETpMtKQNZzXCY7GykINDnA-CKCAckfhgnN2I1Mdu8aCO-Vvki9676Fcc0AC1IpKj4otbVnyViDMOjNcYzUXwbc_8DNIbRhb8tPDhIHgIfv7J7aXDuW0rXm_ti-aA5IDk3x9Q9uKT9FtotAq1iRsXRLgsWhyXHKegioTt29M15LmqcmTVylBzWC-8_N7Gf2rfjNZm2BXO7KjtwuChmutbXU0sNM9FiDCRPgmVBlz_5hewQr3eN5bKqlLzFFcDKyBt2Ccz3MHi1CkUpfjDJ7i8hxov3nk75gMBxdMWL2LXX8dsuAXlc3BMcHhw2x2NIk6UTXLWqguSVulM8u7itkRhSOSKVOEQNcjH38VvfsK1YvbutRWXAkmjdNZEnTeY0PGli7UqlDrhqxF4jemMYEazuF6kNg7BwSwEzE1ObtG5bqHW9dZ8BVNnGovwpu5I7GaESk_U6PPh4WiBckojNoJOFD9SHMEq4f0bpFSrvAZveA0b7Yj2sCAv-2_egondRY4E905men-vB3Uachpfx5bxGljXGX87QJq7_Mko8ofw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016694&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRqwPtey3pvEaD7hrsr6fy3mDiA7Zu6JdhuK7EqN6Jn_3GzqNvrmuzQkqt6iD8uVdckPCf-MszzkjyvPPtWuEWdXc6nYQ)
---
title: voms-proxy-info(1) - Linux man page
source: "https://linux.die.net/man/1/voms-proxy-info"
---

# voms-proxy-info(1) - Linux man page

## Name

voms-proxy-info - prints informations about a proxy with VOMS extensions

## Synopsis

**voms-proxy-info** [options]

## Description

The voms-proxy-info command pritns information about a proxy, including information about the VOMS extension.

## Options

Options may be specified indifferently with either a "-" or "--" prefix. The options from -help to -out are present for compatibility with grid-proxy-init, and have the exact same meaning. The meaning of the other ones is the following.

**-help**

**-usage** Displays usage.

**-version** Displays version.

**-debug** Enables extra debug output. This is for bug reports only. Users must not rely on the extra output printed by this option.

**-file** *proxyfile* The name of the file containing the proxy, in case it is in a non-standard place.

**-chain** Prints informations about the proxy's certificate chain.

**-subject** Prints the DN of the proxy's subject.

**-issuer** Prints the DN of the proxy's issuer.

**-identity** Prints the DN of the iodentity represented by the proxy. This is synonimous

**-type** Print the proxy's type (limited or not)

**-strength** Prints the proxy's strength. I.e. the number of bits in the key.

**-valid** Print validity times.

**-timeleft** Prints how much time is left (in seconds) instead of the end time of the proxy. This option implies -valid

**-all** Prints everything.

**-fqan** Prints the VOMS attributes in the FQAN format. Default

**-exists** *-bits N -hours H* Verifies if the proxy is valid for at least other H hours and has a key of at least N bits.

**-acexists** *voname* Verifies if an AC for the VO specified is present in the proxy.

**-conf** *file* Read options from file.

**-text** Prints the certificate to standard output.

**-path** Prints the full path name of the proxy file.

**-vo** Prints the names of the VOs whose AC are present in the proxy

**-acsubject** Prints the subject of the owners of the ACs in the proxy.

**-acissuer** Prints the issuer of the owners of the ACs in the proxy.

**-actimeleft** Prints how much time is left (in seconds) instead of the end time of the AC.

**-serial** Prints the serial number of each AC present in the proxy.

**-dont-verify-ac** Skips the AC verification step. Warning! Data printed when this option is specified may not be reliable.

**-targets** Prints the list of hosts to which the AC has been targeted.

**-included-file** In case the proxy included a user-specified file, this option prints it to screen.

**-uri** Prints the URI of the serve which issued this AC.

**-keyusage** Print the content of the KeyUsage extension of the certificate.

## Bugs

EGEE Bug Tracking Tool: [https://savannah.cern.ch/projects/jra1mdw/](https://savannah.cern.ch/projects/jra1mdw/)

## See Also

**[voms-proxy-init](https://linux.die.net/man/1/voms-proxy-init)** (1), **[voms-proxy-destroy](https://linux.die.net/man/1/voms-proxy-destroy)** (1)

EDT Auth Home page: [http://grid-auth.infn.it](http://grid-auth.infn.it/)

CVSweb: [http://datagrid.in2p3.fr/cgi-bin/cvsweb.cgi/Auth/voms](http://datagrid.in2p3.fr/cgi-bin/cvsweb.cgi/Auth/voms)

RPM repository: [http://datagrid.in2p3.fr/distribution/autobuild/i386-rh7.3](http://datagrid.in2p3.fr/distribution/autobuild/i386-rh7.3)

## Authors

Vincenzo Ciaschini <[Vincenzo.Ciaschini@cnaf.infn.it](mailto:Vincenzo.Ciaschini@cnaf.infn.it)>.

Valerio Venturi <[Valerio.Venturi@cnaf.infn.it](mailto:Valerio.Venturi@cnaf.infn.it)>.

## Copyright

Copyright © Members of the EGEE Collaboration. 2004. See the beneficiaries list for details on the copyright holders.

Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at

www.apache.org/licenses/LICENSE-2.0: [http://www.apache.org/licenses/LICENSE-2.0](http://www.apache.org/licenses/LICENSE-2.0)

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

## Referenced By

**[voms](https://linux.die.net/man/8/voms)** (8), **[voms-proxy-fake](https://linux.die.net/man/1/voms-proxy-fake)** (1), **[voms-proxy-list](https://linux.die.net/man/1/voms-proxy-list)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CHOj5g04CapfXNOOVjeYP8-eWoAvq-9uEhwHhx4j1qRWhpvjz0B0QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTfAU_QoNZosLR2sank1RgxUqvuq-mVhZ8lZKHHt05UIxqPPW2tf933wVovmQFItbLPJ6cxRgFa19g4KIpLfuL9tL3I1GZ_PL_eQQNfFzoDYIe0UAPnKrgE9jfFHkTz9kbhHEUHHNY-BWaVtLLsHnAONkFmGcrAuTYd8MEQLxnkvGjaEAlg03NVzDbIHaqgP-CLfUFLULTBhGe57immCa6x7fZuLuZe0c4XS5EriIg4hKSQT0a7IQwxLeeiHNLEMQY55jYwqDJp7lZ7ol7amAI-oXmwjwCPBH51G41GEEhBITLABKPWnNnIBYgFmoPdk1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljsiK6Um7KUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwixqK6Um7KUAxXjSsMGHfOzBbTwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAAgNjIQBIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI16SulJuylAMV40rDBh3zswW0EAEYASAAEgK8g_D_BwE&num=1&cid=CAQS0gEABaugfY3AOnzgxxVWwTJTSPsvuUMUms1v7kuat27rRqAYa8pO3u0KMJY4CHzMjhSX5QtwwNg5kSdKZ5pEQjtPCe-C4_R2HyCfRk1B2WtF0WjL4oLYpHrQAAEhXODqH7_2u9ltE71rwcV7T-G6v29N2hszVMdLKd9Ug3R74IzZ9EbhvpTmylBWvfx5REVelFJpxZxs2lO19radqLtUyYI9BfnEpQRmBOlOqz-yqvSFvsfznrID52N0bXLMIeyGSgcAMQFrY5QjX-LJXhwxCuCI9f8YAQ&sig=AOD64_2qs-AroAjE71dw_BiUzkZVFv95og&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMI16SulJuylAMV40rDBh3zswW0EAEYASAAEgK8g_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUFqcYri8cFugNl7A361S4AE2Exolrveju2Vs3NgAoRq2-41dMwRvpSfE8jwvmg_17oYPywe1Phkvy2nathkuwwaNzv3ahFb09hTNh-jZvSiFNuYzVYZ0h41vdDKxSCfpPTva0cDMzA1apDwvOIRCrmNtNj76Go3mUJKFVqam82D0pI1BwhfQ5fkEk7BWsFRgvrXWqIQ4GlE5hYoRsJ1eKcMHDV59L92Vi9ew1eTmnCrfwOCO2uW52zHKU2oyrusqIVrdq763ql-T2ruMx1Xgxktj7if6B19NqZedr-GFfCgjRsOsWsG4X07TZbxXj3x5QElmii_h9tH4hbpr3WHpvPeBSAiu-nuhub179riQ3up2JrBjgN2tkMTinOY4iy2mV68hWlfzQXfWMHmUiwK-tjmw3A9zQaUAcajYx3ZK0Hm9z_z6eUnvaPXbmkbCKKX85moLmiLoK15dq1ra2noTuRrSFXBBGIuLbIzi3wgkZX-N_UWBk_cbl28vgU8CqIbQloE-71iwK0CaXGSxQW8-Xg2g2_ZkWsaBrOCerMBkCKFVXbBqRnzjE1mOkm-ofjed5wx79HwoK851YP6gsejIrAzTN53FwQ-eZg_wGMw3Pkf3HRjFk4myUgBemoWJ_arMlCHF1Yis4lT5i-jK1vRfPYcEtJBW8_jmlKlBqawgnLEzhINZiem9ICjj7AYmC-9FBNrIfG9IF67YR56ee5OmwH_1-mpAvfRhw7s9-f7LSIp6VEojhfJBkBR-OBJZQDAv4kTs5X_n2enLY1E-mHxUqM1GZPM-DGpjZgNPtS8xkhDNcVNdmyRVx9KdEarEloPm0tc0noa2qP9itNX1-wJj1mEBl0U7G0ZdRWQSdCXJk33fdfttYFa6qr7e0kRG1hkkRN2Iu4R-GczVzkObt86g9O7i_gwW-_GgYTfOWHrx8egZnCH641OOYgtdkUcLx-5L6bmzeEljexQjd2ryd5-oDYuSUipkHY_PXYHkUYfcYBrEYRt5Pbp8bkSf5PdJ9_f8-X0g5mnixmKdbDoekb3XTM5Yjckey96HfJ-DSsKIa0LDgS4rwlVYlTYusH52ieoAEVx_PLm7fJ8QDgwG7DP9U6wnpAAZfc309QOc4qX1OcWb_DCyuBmGBNA9VNPwQ4kiugvVi1wfl9UtbiOt-RQnHXAiN5Gal_rZhap_7SUMD-cu--qriKvRW-m7vEfK_iD6lVsci_rqipbteH9CFuYpxMwVKwDZNcAmMGDQ2GAxX2IEjeaBjPdGpdHPjHyhHt87Db4inntZr2ORTV9talW05Rnwx6KdsueNSsH6J59n3qRzYTh_psUET6iNNJq0oEfUg_QTEwPCEExzA8Y0czgJiWwPRxbTUbu1ffsoJcr4L9420HWtmqpz2w6G3wKQZN9IRU58A5gZ7JsxyqM83V0Ug0TQrZX8578Is2tCZOAIjSKHkDpMJ9EFipd4fnR8EvMvpXGu1H6w9gaHeAGP5-OFldv2RVbyZH7FL7TfQ1yhQShRHzMAbpeg-VOKrLKdUx2xR2bqrGBFo4lZZTQllAIqnReHF7Wk60BVS9tBVhijCjZWOh3xFkxrh4PfpobbzghPc3KTa-Lx3WCxaCs2sqjDUxwL1ShMKOO9tQfFVod_dDXEzQ4EU4_5glic_x6bUtGmbm6KsZ0OBIcUi1KOIaIuPGWNzTbvMHNLfocWRJpZ3yN5JGJU0GxJJ3ujjnPlfYQ7eR6iqBQ55oXr7ynPmKrj3q7iQJAs2FpN3_HhfRNmCe12qNC9jJR0E6YUAjEYB99JOwteA7nbfA-1ivA4jvAXW0MwittToI6EOCKyuPNhPLeeQzpg31q7KbFCzsngN6twWPD9myiGa7Y9N86cEM5ndZnEqFKUQmqonIeDlgunn0Ui7SOuNK6M5bjatDOkfJToyCW3ZVNALTYxCW11g492S2oV9hURHodMbd8S5jttlKEPaVmzkHRQ9bsIm12c8SVkbLyKevjvLjZJvOrPlz1FWTycEMKnm9YBka79a_qeO2zZ8-gIGJZu1xdKWqq5Do9A9MamKR5nuqwc1FI2cbt62bzbmyIchEFtj_NHszgK79x7jclFMPKNBlulDp1uxb8uCp4cK659rjmDL8sfxTCkSuthcBHoOlk0Q0P-Vx1g3xpMumPraPmPG6S-4si2JfQVjS-KBHxd1CmRgzEkk5m-C8ubNRDnfC5ExWkupuhiu_0sWOs9ULjSsniCLl28KCn6mqV75lmqgSkrXQacTCyJlgx1VkaYGv24JLclAHaa0ldY6NmpwRjVn3pLubeKzDflkDC7whPQyK03vbdyRXo0ubWOjxhNpMrndLHshkg4DzwwwHzUsxjPmurzlu69hhx6ovxjFMrtO6CrU2cu8owOw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTOGR9emBPsy_idXyytOr9JZCVwvR124r--Mxc2LzIBsboO9E2CVEvdCYDftNOEq9VA6u3LbHy9go3AdfAqhFjWlIth8Q)
---
title: pgpverify(1) - Linux man page
source: "https://linux.die.net/man/1/pgpverify"
---

# pgpverify(1) - Linux man page

## Name

pgpverify - Cryptographically verify Usenet control messages

## Synopsis

**pgpverify** [ **-test** ] < *message*

## Description

The **pgpverify** program reads (on standard input) a Usenet control message that has been cryptographically signed using the **signcontrol** program (or some other program that produces a compatible format). **pgpverify** then uses a PGP implementation to determine who signed the control message. If the control message has a valid signature, **pgpverify** prints (to stdout) the user ID of the key that signed the message. Otherwise, it exits with a non-zero exit status.

If **pgpverify** is installed as part of INN , it uses INN 's configuration to determine what signature verification program to use, how to log errors, what temporary directory to use, and what keyring to use. Otherwise, all of those parameters can be set by editing the beginning of this script.

By default, when running as part of INN , **pgpverify** expects the PGP key ring to be found in *pathetc* /pgp (as either *pubring.pgp* or *pubring.gpg* depending on whether PGP or GnuPG is used to verify signatures). If that directory doesn't exist, it will fall back on using the default key ring, which is in a *.pgp* or *.gnupg* subdirectory of the running user's home directory.

## Options

The **-test** flag causes **pgpverify** to print out the input that it is passing to PGP (which is a reconstructed version of the input that supposedly created the control message) as well as the output from PGP 's analysis of the message.

## Exit Status

**pgpverify** may exit with the following statuses:

0

The control message had a good PGP signature.

1

The control message had no PGP signature.

2

The control message had an unknown PGP signature.

3

The control message had a bad PGP signature.

255

A problem occurred not directly related to PGP analysis of signature.

## Environment

**pgpverify** does not modify or otherwise alter the environment before invoking the **pgp** or **gpgv** program. It is the responsibility of the person who installs **pgpverify** to ensure that when **pgp** or **gpgv** runs, it has the ability to locate and read a PGP key file that contains the PGP public keys for the appropriate Usenet hierarchy administrators. **pgpverify** can be pointed to an appropriate key ring by editing variables at the beginning of this script.

## Notes

Historically, Usenet news server administrators have configured their news servers to automatically honor Usenet control messages based on the originator of the control messages and the hierarchies for which the control messages applied. For example, in the past, David Lawrence always issued control messages for the "Big 8" hierarchies (comp, humanities, misc, news, rec, sci, soc, talk). Usenet news administrators would configure their news server software to automatically honor newgroup and rmgroup control messages that originated from David Lawrence and applied to any of the Big 8 hierarchies.

Unfortunately, Usenet news articles (including control messages) are notoriously easy to forge. Soon, malicious users realized they could create or remove (at least temporarily) any Big 8 newsgroup they wanted by simply forging an appropriate control message in David Lawrence's name. As Usenet became more widely used, forgeries became more common.

The **pgpverify** program was designed to allow Usenet news administrators to configure their servers to cryptographically verify control messages before automatically acting on them. Under the pgpverify system, a Usenet hierarchy maintainer creates a PGP public/private key pair and disseminates the public key. Whenever the hierarchy maintainer issues a control message, he uses the **signcontrol** program to sign the control message with the PGP private key. Usenet news administrators configure their news servers to run the **pgpverify** program on the appropriate control messages, and take action based on the PGP key User ID that signed the control message, not the name and address that appear in the control message's From or Sender headers.

Thus, appropriate use of the **signcontrol** and **pgpverify** programs essentially eliminates the possibility of malicious users forging Usenet control messages that sites will act upon, as such users would have to obtain the PGP private key in order to forge a control message that would pass the cryptographic verification step. If the hierarchy administrators properly protect their PGP private keys, the only way a malicious user could forge a validly-signed control message would be by breaking the public key encryption algorithm, which (at least at this time) is believed to be prohibitively difficult for PGP keys of a sufficient bit length.

## See Also

**[gpgv](https://linux.die.net/man/1/gpgv)** (1), **pgp** (1)

<[ftp://ftp.isc.org/pub/pgpcontrol/](ftp://ftp.isc.org/pub/pgpcontrol/)> is where the most recent versions of **signcontrol** and **pgpverify** live, along with PGP public keys used for hierarchy administration.

## History

**pgpverify** was written by David C Lawrence <[tale@isc.org](mailto:tale@isc.org)>. Manual page provided by James Ralston. It is currently maintained by Russ Allbery <[rra@stanford.edu](mailto:rra@stanford.edu)>.

## Copyright And License

David Lawrence wrote: "Our lawyer told me to include the following. The upshot of it is that you can use the software for free as much as you like."

Copyright © 1996 UUNET Technologies, Inc. All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1.

Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

2.

Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

3.

All advertising materials mentioning features or use of this software must display the following acknowledgement:
: 
  ```
  This product includes software developed by UUNET Technologies, Inc.
  ```

4.

The name of UUNET Technologies (" UUNET ") may not be used to endorse or promote products derived from this software without specific prior written permission.
THIS SOFTWARE IS PROVIDED BY UUNET " AS IS " AND ANY EXPRESS OR IMPLIED WARRANTIES , INCLUDING , BUT NOT LIMITED TO , THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED . IN NO EVENT SHALL UUNET BE LIABLE FOR ANY DIRECT , INDIRECT , INCIDENTAL , SPECIAL , EXEMPLARY , OR CONSEQUENTIAL DAMAGES ( INCLUDING , BUT NOT LIMITED TO , PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES ; LOSS OF USE , DATA , OR PROFITS ; OR BUSINESS INTERRUPTION ) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY , WHETHER IN CONTRACT , STRICT LIABILITY , OR TORT ( INCLUDING NEGLIGENCE OR OTHERWISE ) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE , EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE .

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXUxaoPbp4iV52Ikjtutmsr5MOD7zJq4kxERSfl1XNDAY-uEBSMeKnlLanq1ty3Xs37NPHOi33YZ2e4wnFrAZyi7C1eN5SnQH-Eb8TkQDMu1Jhh_QKWY2HVd5smYrCELhnizdEFO4fLUwaB_jJ3TrmIJMkkgdhTZmfORMWxie-cdcWA9IuI0Sz4jCITELt2u5ezN6buCAlPk4UWeYlhqvFCrzImgDUI_9CPOiwqeq1KR0VyGNhTY8hGBMxQEQg-y0IqaGA2vpwk9_KuL-xvb3LVNGNed5Pm8IrIEUbg_sPe24nwvmJULvVYH6SP6B8Stv1AeLt7Xonw3Cle3WWYf2YEhMHj0LLokJhhosnwrBHj2dogPInj7NrqL92pa-caiYclhlR77wdn02DReSwBTDyqNiATtYt91tqw6i2LAYmvyXrxB62P6wMlxj5gCg55SOh3VxU8MOCnDHWFraynFFI22JkBn96kvjEq3f8SnVZYKZiRnplI3azklWn0DZiNbnFaIbBEH_TrhaPEjsezVUhT6RjuezNb32VZWu9x-C3jac8YvpEMyoSPdXjFIsihlSBQh1AY1kF7el_oacRo_MoKPFWro_XTutQT_0oaU20ZWANHYye8WqsCCBzW7wj5gWJyaOtOBg07L689ulTgvHWhfNCv-ZGR2xqyHUvbzzwZVZuXWsPAc5wlwNvXUJPv_gVt-y2ZP91vcgDCXsEDn7ME_BuaBjy9_RgPLA39Rtenmahq9SRM7IM0PJq6W6kmnUHod8p7EqTZ_Z4eRJ4nZCKqL2RlSAjyjP2Zhqhm2ZjYwH3ss1XZ94CJFp19hsEsJUiqqBiBkhC0Jzho5dh5tu0NCN8KgfvCSD1Gv5z4zrFLDf1Fgbt9kgO6LFy7rhyX0yv1w3EGq_HL76QcodGLeNLlaioErgYC085p9ylx8i3s-0m-lUUcGRoF4V8U1kzfKvTp6Sorf1baps2eSPbZrSdbLHWV0-ZnOyEK1I8Tg_gacNuRnpXDxxOFODi9QOPHXscG1UTwTNkf4ea8w6QzmqO1109gJ-9Qzo53PhJf3EfgnHDFWnGnb9o1Y8HcxAGbrxViuwkHfFYsjbGbiJBRaFuHsGcE_lF5ain5d220xpPrwyhhCaK5uLeMNERboJTlHOtmxu-nrFLMDmzuchCWbI4cK0I1eqck_Q_jh5Phkq6fKOj44BmzO9bLhZEocRdWMgBwh-n-G7bL5crn1Gjg-vb5LTtolcGpI2_SxgZ0mraSxcdKug11-_QhaimkA90lfe41hjelU6rCvI_BECCuroI2UderXMu5UImq3BEmudNM4o7k2xCZ__2xpuCu7BTBTd2eqdtrF-9HACdcYeBsabNKAE2Zet8yT7oiCE1SsgJLcZ2j2VekVAwBFj5rJmnZ-tXCVU937Mo2m_WdftBO1JmN5x0Kq_cpJ-F90nk7N41s1Pq1XP_Ui509hgx_oAvpG_Jzg802PewnC6NSVMFhLwcmKwp1vMAyGdLwtXhmq-7j12KN6VW8Fb3efM0D4KQuSz7lmutDnvJQSx9B9KvSj-RYX-_-1N02ydkPy_2pqke5MYYzP4YIkqEHHL9KeMrtrUCtXYf7BaP8i6_RJRXjyWGbsA2vZXTtLHJrRks2nMX24I5MBr-BXUhOLy2dx4goVxEbdGF7PnFcoSLNa77_WZulHT76p--15Qz7jNjdKPfqHVXdcpE9jype9zLkxBKgB6CZGi86r9dT422Nc3Ai6TUCK54sOlW-fdfXH65P7847dQ7TlakLrNTP7DxSeqUfyAR2FI2UY0M1YxwvrYBzQdeFtsO0QwF5wWiJjOnB15c1FBkPkbll-9M79zel_vugED4dVArSCU7tYMH5kETI1_lKQFAJyCAXxmS2vwRY6Q4yja-qPfWKPAabZyzcRr_gKyeNka3PyCyxMA840bN30nov7HIQ_rIomfEb_LgMSJ16UtKI5YVC2MBguxpv1mJGEuSynInBjqGGIkg3JNNAgm_DeI8ko3YJRwXH-fpziZ6i4i5TnSBqUt0MelznCDNRCBzgiwGUG5kPFAfbMS0TzDcfIJ9QCF7a0Bnw2MqNPyMQYQNZq1fXUmfHHjccU8K9d36xl_tZizYiLp5tC62hFGJ5s2gI_hXLv16X4yImnB4Hj1ue4FOt2YjhadIDhKCM1HrG-Dc4eJ4hgqTgtPAxu3RpdvLnQUh5XU2n--iW9NnTAwPeX0vFUs75tx8DE-2Fd3O5jCuOSb-YXjzW4TppvyvaTD9sY4_0e44Hj631YrdSVfm_87YWxGfCBl9O9zjTFjnL3zcOzi2vKnE43GOTkgttY-o2emxey2lxFNS584SKjfPcZnnTpI3KErpZMHUy1gHBbXhYsNb9zEOQEWXsfXN9cgtZXNae_zVsKQwDGBs_4gja3SWzlvDwR12DZYW6LP7MqTmlRN_vCel5vr_0WoCcO2Mx&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTQqqaEyFslIXvzlvQKWV2uPWm3yBtIdIvgLfJkJJ7t56AhWPcRFCQ8IGgmz1Bz1lUEzLSf94w_GbLhpxJhbS7ws_ucoA)
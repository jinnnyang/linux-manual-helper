---
title: ctpmv(l) - Linux man page
source: "https://linux.die.net/man/l/ctpmv"
---

# ctpmv(l) - Linux man page

## Name

CTPMV - performs one of the matrix-vector operations x := A*x, or x := A'*x, or x := conjg( A' )*x,

## Synopsis

: 
  SUBROUTINE CTPMV(UPLO,TRANS,DIAG,N,AP,X,INCX)
  
  INTEGER

INCX,N

: 
  CHARACTER

DIAG,TRANS,UPLO

COMPLEX

AP(*),X(*)

## Purpose

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BEaTIeDS1qWav_B1ZEvbSdMWtuCxFF_J9rspgvlrWKe_3dFjznKL_PZ_PdwAMkzScwSCu4575My0ocUchSoGGIXgeSVpqG77OtwnhjJV9LAJbnEWo)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstmqKBGaeH96tlFrSzWjgHen17S9BwlqxANuxIn85vrkW6w5HS_zGni6RQvBzjHyqxLPZOQu4niFheHmkKmCVPGCpfj_5cSMBxPTSiuiLW8aBMAFIOnixm0NInEk_WJXpewSPbNAdMfs2yt13F7dBoH785Vc4anTiLOyZNlzYVPHAz8XS7Kwb8bjPgTKiG-MOY6h0hUKwE0_u2_F2yNU-5p8b6GBUPdDlSgQVDGcohGqrvlFsaT2o1xbt0zLtnq5Smr8wS-GJLEcNPT0-T7nhFGMmuMGsXGxRlzGi4MX4XMMvAgTVEwCokmQLpFCWCoSp2As1-GB7plSFBEpEJfo9a8JiDmxbNGdpIc2-qRPRxgcwUCLH_pROtjHhYj-WtfPsTcTSmRJpoxWT3EfEP4tpRt1OYDcViCthPzsdOOPbkQeXXVxThoD7WRQoVLGTolsk1uvKmeby0NNnLBd4EIhq1wAdAKG4bcE2p8SOtR0rL42PpmebrWH5lrHa3RUCPt7nmYWkeR39xH38N1QmPE7dmWZyGZ9J0oJY2FrKiQdyRFbhtUqBj6syjLBEO2Z7X_E4zWeVfPrUixdnptfov1YpfMbzVfizBdXnfxT0MDHHNCx6zv-1qjzyCNdNpnXLLpV_h2zD5oJ6HjuRHsNi_fENqZ_u4XlhYcGrc27oChY4mQpGuVW6XyOjyCwH_P2IgVj14tiqeY-eyffsJ739Xml7E7q2PZGReGdWvVirLhxi9jX84njl3QG4JIBladinSnV88yKOH1rg2obbBDPJ2B4FNsQQZKuW1Ba4LtGJ0TO4IZK0mhV6Yb-fp8Zx5qJW6GpFKiegzi7ToImqQjelnOS4hks6-rAmjxiaxGW85oeWHco8taXUmuhy7AJazLHnoaxeZPx5smWFUB00uk6fGgpsrkjuAHq8q5P_VjYI6Ng4chD69Vw8B56ZWKvsRoYhTCKruUiWqtUZtTzN1XhXF1eYPDvUE6pOyuJ8my7b8-21yAhUciHE1ySXe2J-TNW_jO-weDbBl-msTgRo-16TTqEmVzW1oYbPL2fhemECfWnxeQ5ODncduMTW6cdUGmSI5qfTGGswX13P_TB45JyIyh5kHeUOwVUrWTipk1TCiju8IPtzSSrCQqrsePhIBIQd9WmYpPAISKbwnsqbYJsXdt_MB47d43bH7YbHQ09vRs1ca4GsDgcVHNGrsGPfE7a8wgxJ-QlWaOQge9WUN2KgD0BbfqpX6TRXeNMuPSqUD2BRW4DW6GDEng3VlufX2a4js1OcXcbnS1-LPTomCPlm9uXDU9-TfHmbU6cr_MdCZYZ6owykSdsfV9Yf7zNh06K_TBATDadZdk6PmRCtaIQK6F79kwkinIF7GmbLa2i5CEPDMf-jf0-E6wO41S_RisRn2qAHkQGSBa65h85xdodI7eQwQfHA794AgyZux51Fu44Vl_gbdmhATNcdL0ltn5DdrUBWAwn4IJfPCYMldp2w9H4dBeZf3y3S6K3Fb5I_PoHa7f1Q7NbQpBeDx57gWm0XTCmdRoi4YzGilsCeEM9oZbAehrNzZTmaC334UQC80Rlt0yO11uUp1GXSPdG8xUvFIW0TZ7mP63XxoRs6mshhKeUFOk7Awz-ftuXxmZiD8K49QymHDGxvrJ1PJCIDBnOcsZ04umK63aH74szt0Kg8N8-NcQBfsLBDLB7M8Y&sai=AMfl-YQwAdv33Z1hHI64iO2O1kgERUDIYvGGvNnAyF_j_IsV4JU4n1lUYcxjCXhobW3Bffll-WUr5b2PkES_t-pktzKYBF-APTzO9sff_YE4AYGkF-_9kKtBMcm4O9n1i-6CPmkO9jETMu84c5vlpVJGNDPEG77sfpgjPUQz8ZZ8DRXPqU1_4nU2iDLXhyypdHfpgxdJkqfIQK8_s5e6yQYwlpRCH--HlNj838uJyK2Ufk4C0lyzGrYZaBxabzO6Wk_PiFo3Va8CGajl0Tcp6m_MvwUdqY3xvr9Co7uA_CxnHaan22jkQ7urqllDxQ2O1zWeHSZ8kc_cl1f2FR3Q9zLETcv9xgpoHPix7lgBe6nUe6iFz2UP9r4c_1E_c2hzejpI7CEGLn1QYk3dgaj2NIAmvsgyj_0D4gfotXF7M2FDk9lcxhWek3X18AtYWoNPECzH1d86avMRXI1atyrGNw2rEpW4DG9omPsteGd88z_SH_q68HElNzZ4FpGAS5DyokdP5MksQ6bwkiFNTvcH84RAFCx4ancbo8oFiSR6Y_PEOP_uj6wea8NANTBVTxzfCqcqTfdWA4N-ES5P0b8mU-ALiXgsuK_3dfmJXRPRI3GcEYb3YI27r5Uk0xQe2HaU_56TgWhn5x7GAa60Gdvjgp7UpBj3mSZwqJCpueCUB6M-wVfJvZWSiWyHEPdP3YpsbpUF6gmJ7-3tLeqoG50IgrEFfVJ0pes0DiSNluAzZQQYiZooB7MstHKYmyLncAxFeHc&sig=Cg0ArKJSzCyWmDeX5TsY&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVJyRIZsn-S2mtGB4xEIBEHRq-qmjJa1PLhcgtYeiwXfEmHffMLs-TDxim7WSawZ-2QpauFwUBJoRnGwfRgkfnSfBZPTR14rL-4lXcwukYV2fApdoX12n2Sl_2dF6PX5pUx47YFyHEaI_33pUOzYzz61KKb-uhZqThS6fi2ApHOF1fFvGaJX9JHXLo82kH3PbbLAcV1jxiZpbeyB85u0pNpP5DklIgXG6ORnBquXWwXdjBBEfHhcmYyrTG7UjH9fHZDKA2h2nlmIrApJSs3mgscb_RyTkb23exvKwKxUXo4K09nXq-macal3Sz9vldXYCGQgkvyCPeSIRbU9E1nyjpQnYgzfVxU2hA5jkgzBFcU7BMxiXDpjXJ1Q8i05Hvrm-vZzBLv_IXPDH8UtYeHlpybknLJpzX1vepyNXuLbgZPhY3hKrNgFy4auhgEf-IJ9uj-bkKEo9o9vaZJOtf74VAEy8bF8lmAXwDSoA-LMg-h-jPG2nU4Kt7tz-gIm_SMHYcj2geVl9gGsBLFnvh3WZAIwsRPSGMK6IO5RMDsz9scFnDW7sRz7B3J0ttwuaCqqYxMKCUBJiSWXyL_kQgQade4Vqa6VrDdbvUlgpQM2l6awuIiFwqUIA2Sa3_63ErG1fTyGxUTC-PTCB_2apLb3DuL0IZL7AdBGKwl_J7Zu-9qNg73zPow915W4ESMzZlU_axdYg-uS596dIiZ1ieSiOp9Qbb6bBf3tny-TlX-4IwK2E-Mq2jQiHebN0NNEq5fdeedhc4l1qN3RMgAjj4qFHvoVhDozXtNasl9VhH-nas7BE0gTR97eQLFmSGPRMNfeliTQbiVsXBDpC4OqxHrUrRnO9YNlTPAB33RXlgKzc2SJWY96xmn6vzQWlsiHSAwubfZTggQvrA9LqIbZFkLo81NpSOCRptSvU1LFh7dI9MHftwXZOhAhJjxjzZeb_5Yc3gKVPt8mGSOcYzYxh2oH30XmGfNOxQBR0m1bkZph-xLr0iVgRBKVMjHcmOOLckN05WoLJBBRFVAGtkyTcjUopok2q_5v2PDSFBaakxVYds38G7wugiL8SDKWuwIq65LDL1ODmo-hZT3dNCLxunIfclIo048rWLz9nAs5ModMumMS-L-mNyrbsikHz4XGlo8ymXkRNUxldvhpClS7E93VPMk4LSGAbLEbmxzrT8BrOQe0hrKtSjIl2ptiSX2b8Gi-gHcoidh37hv1geCcDqKinW46PhCNXEohyPnfSck6F2MTMIXnD1mXDo2eeU7ZC-Pdzo9E9f5QFaIG9BdiyxrbCarq3k-Cvjr9croUqBuxZrOoA9X8xq6kIZRT7mKSKAxZ4-1TYDjbyfs2xRCD_xoB7W512CRVf_N4DMP-Af-gKoiWtmnznHp8zto5_FiLn86sdOepRzIjxVxIMTOJjRCvBBLFcEGNdFnysf_tDvZi_6eOoZ2bUWVDECfYR0iiNIuBKQ3VPmBsTgyCeeVtZxjhV9dYMTEKmpBwfBn2rg2wnPrY82GW9bAWVy0HVbPPy9iySyQF2r0nNP6wVj4lMhzDZSTqFqEmCIPxNeFJIuS1Fz6tjbRggHkagwuRbZIEJ5pe13DOmdRssoUJMEubmEqbT3wFwkSSrQguwT2tr6MAbkEg83oV1ADSb7iFiVSO9XpFBtz99Gfouh-UPRNT7-LL0i-tB6JMWrykrHD1UlrIMBEXgPbgCNYdxgzfTyq4OFjdndVeIay6BXbK8PJiM0vxdD8OhskEozIiEir-9FawcUDv8OQA001azku64LQnhEEGQIjZUgrNF44ypGRXheUfgou4beemEcKqDHxqxye72t5BltbNmvaxsT2xzYdVTPtkwem6nhU0eHG7dEjt2BmBErDq3-Y5LIZkvdfEwSlgVeycGkxVKJti8TnD2_gHWL3DrGOM71KLRCmxJ7VdFaxhGBN3u3w7n_BjvxQS5xV_NUc2hULHLd2xZQcc249SBJW9QUBbzirrnBmFRfkiiIEoL3LsWZAP2raB83FF627KZ4W4OypTG7roIAXqV22ptTcRNeuNtfwvKI1dwfwI7OqdKAbfp000RDW8ryko5zCl4zMiJaMqc0D6l9I6u3mAtDiwYGVLtS4w1XlbhNwwSjTOh_agdgkySz2PSkXyzj_RLI4S4Pmx80y1Q-VzwuuAaKeTwOAUi2EjfNVrrreS1FlFpEErBo0pzMs-fdO9LC4p0sKsp3w_RmnkeKq8IgOvK7XK9zdlzuYGX5vIoU6x-EuvsYXC0dCQ-XnZ3EyMqYxxCh9CywB9Cdzw1SV6c9Eusuy8tF-rcXNscYrTkefGmJ6_-SwIvTv8oWlm68CaIs3vOtYsSjtO7Kare_OxbqmMQ)

CTPMV performs one of the matrix-vector operations

where x is an n element vector and A is an n by n unit, or non-unit, upper or lower triangular matrix, supplied in packed form.

## Arguments

UPLO - CHARACTER*1.

: 
  On entry, UPLO specifies whether the matrix is an upper or lower triangular matrix as follows:
  
  UPLO = 'U' or 'u' A is an upper triangular matrix.
  
  UPLO = 'L' or 'l' A is a lower triangular matrix.
  
  Unchanged on exit.

TRANS - CHARACTER*1.
: 
  On entry, TRANS specifies the operation to be performed as follows:
  
  TRANS = 'N' or 'n' x := A*x.
  
  TRANS = 'T' or 't' x := A'*x.
  
  TRANS = 'C' or 'c' x := conjg( A' )*x.
  
  Unchanged on exit.

DIAG - CHARACTER*1.
: 
  On entry, DIAG specifies whether or not A is unit triangular as follows:
  
  DIAG = 'U' or 'u' A is assumed to be unit triangular.
  
  DIAG = 'N' or 'n' A is not assumed to be unit triangular.
  
  Unchanged on exit.

N - INTEGER.
: On entry, N specifies the order of the matrix A. N must be at least zero. Unchanged on exit.

AP - COMPLEX array of DIMENSION at least
: ( ( n*( n + 1 ) )/2 ). Before entry with UPLO = 'U' or 'u', the array AP must contain the upper triangular matrix packed sequentially, column by column, so that AP( 1 ) contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 ) respectively, and so on. Before entry with UPLO = 'L' or 'l', the array AP must contain the lower triangular matrix packed sequentially, column by column, so that AP( 1 ) contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 ) respectively, and so on. Note that when DIAG = 'U' or 'u', the diagonal elements of A are not referenced, but are assumed to be unity. Unchanged on exit.

X - COMPLEX array of dimension at least
: ( 1 + ( n - 1 )*abs( INCX ) ). Before entry, the incremented array X must contain the n element vector x. On exit, X is overwritten with the tranformed vector x.

INCX - INTEGER.
: On entry, INCX specifies the increment for the elements of X. INCX must not be zero. Unchanged on exit.

## Further Details

Level 2 Blas routine.

-- Written on 22-October-1986.  
Jack Dongarra, Argonne National Lab.  
Jeremy Du Croz, Nag Central Office.  
Sven Hammarling, Nag Central Office.  
Richard Hanson, Sandia National Labs.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX_Zpi9M3F37Y51Yj4xKFcwdASTnLljdUWzJXD1hjU4rzqBANFedi_D_WWXLp8YWsEROu1JeYEjgqXlwEKvjXonp9OIgeq6tyEZVmnhoZkBLAD9D-J3Saf5_yzb9rSUR7J1amGl0KYc9w0N9kuFVe_wHwR_bNmUJSQiRQy7J-EeIqZLX-u-MTGknqkZycCX8lrWK91DXhqtobmSJ2xfvgY5kIHOnUk5eO6ZEPuJ4AepYvt0N7SA_ucK8T0e1bANbOS0ehdKu7QIpxpFltdeMV-jI66S9JLqIeNx8HlJh2ZexxHymnKvqCyMSnwaRnZsmxgHB6st5n3nP1a-trP0BZWYlhFegki8Ro_1VR69Z6qDtuL5KsWBRkMUO55szkoqfTs-X4LrgokFixMQ1WCbfC4n4FyOdIMyGJyJKS19BZzZgoLfrGb-PaEWVQLfC4IcJY0BHiHKQwzFmMgq4PqInuG-YFRTh-IFbNoZ8yn84-PS7Cc9nBITaumEK0h57CGY6dZLvJGbeq6OtONPBZ5SidxiaKE0HdgoAPU_VEyduHOFCPU7ubhVvkzgOB0SlTIbBnRfn3sEGoyRyrQPk-2-UFLXkttul9EVKWELaZ46iKZaXSKZCAp1J_Pe2VIXpeQftN8P_1bqURZCcXlYcOBKVpL-cg0HhL-gj92VMZFPV6ljIdFwg2k6qrMpgSRq406JmFLmI5Az-m3WXSJEUxM6BnVToB3wY2oRjfNJP6nDzDO0ui4Xrcuqg_Rib7FGJryV08JvcafD348XTGkX6RUpa3HdggqFCstOsGluBJO-jFStsaKjuIILBEFAYbjQ66u4_Tn1edB8_grZt3iZR8UKvid2ku_yDYs4ziRtbvguj-dhrVWxVh8jieuA0f6CYXJpf3c85FUqoA6YcMDSBIq5U08KIDAUa-c_LAvxZtpAN_-xCGucy36M1aW87UT7dAn_4SgheJJFK8_4ADAtNvxdlT7ff9zV7svawYZvvvBQqRPDTTP2sbRcroRPrp4PEwk4XjH8JzCE90buwz7B_3QuLQpUISbrgPwAYa1SUD_ZfWzgvE6gB4pG7MnwK4TjRRoNC-mbunoFXwKJPVRb0wR4lOkvetrwRs8mLJlmFq5jH1j706bTQewYTtmHoTq4IG6BBI7MkTBfJy_aaKK_wUbXfpVYcno030FNdU0Xb9wOjivpoXB2y8rVRFHGRYbZu6p36vennAw8lUPls5-VYZ6DgRHhVks33IVSMDC1n-AN6M0le0AM_EcQb_--Kn0zFVTTIqKxDxvMO49M_kvaKikM-1q4M_LUzI32BWvgNAYICtjSlJo1BjqhZNLANufT369D62vnAwQexIK5oqIrIi3KVS09D5otP54x6Z7FaQrD_3u4urZmexbbServ145xwBksYx6Y6xVBg86GORwIFC6TuOpqXJt-noay3ppVE0w-LP5lE7GvHWsdNp3K_dSHHXLjBUgSVdg1bE7hxSCEWZqB1ViCK4wtQoTHBZwEnq2-TTjapA2ICApSJ6gfExiTZT7RqjB_q_lsD-GRk_MU4JcJ6KCGarajjeymUNvc-YcXgqXRBejwugfE9aM6CvvthOiaeEpkQuSAOJSIWsthWkx6OLxXLlBTBUYEsd02y6yz1c8FrRmmGlxR1HrR10_auZXV_sFeOakCI7F0HbDNNsJQ7HWmYnuAHct6aBKK8icTQiB9P5wfOzqVHLlkaaRfRN_T3BIm04ALYVN_kOzzAYRB7rUyWbv2T3mlMfN-xtNvmFyFkbQbxvqjiAAhaQUPqWe6LxwsCKCQig6dMBMIp-ZRugkZrxgStl762yfOOI0HqPE4kAS2nGBWjDZ5iuII3c0cjoYJP5K954XvPfHozOI3ZpZdJzd80EgmtXXGnW1cLuvAVPX2wSlZZaGuqI33mo4icZSoXAQJBmkZ1FZoAxTLLHyzVKoF4hSjQMsfilsbTYEx-b0dOV-xmCcpyzwwCJEl3aZihHAv6dH_us02yzWCWJYlsu_e0QCaVzpr5js9kyUzdHlnQ1rHHgz3-bdFErG7hUG7e2MnNeZLBPVTbBMEHThhNaDAahqFcywR38jPMGmVvU9GHfzbV3691MERb4VjBkuPkmkGsEqE6uqBhXNQhL5HUb8zNXHVzNeGIyVbuuRYQ7U9BTW6akjhKalbC24ZnuJxRReMA8ciC3rFOGKuPMtde_fc54Pr2fQgbis-qJsMhrxN6WHlkfj_tlitApb_CWQopHlFoLZO8cfM64AWT_-Y0NpDhOulk4f9hGDzEzpsej_jJDfQi2yVHjuhHqq4EA5THryewATU6RPDSApTfpnzZKJA5Iouipt6vp_DpES1r3Q6gyFIgtZUkEdSQqT4oWbwSfa8coJcigWJQxxm68mk4tT82H_5vQUou47B3e_8E-oqhTrnS2fKUoxlKjTkszgYT4SQ4eE47aZuBqO8yASnrCJon7xMSn9GCUusVwZtJ2NnS1DxHOCIcIvVinAz3hImCg&opi=122715837)Learn moreReplayLearn more
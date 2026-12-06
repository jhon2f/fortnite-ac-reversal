# Devirtualized pseudocode — chain driver_140412ee8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140412ee8` |
| seed | `0x1f35499b5bff7825` |
| insns_emulated | `1256` |
| expected_insns | `1044` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1122 |
| raw mem_writes | 1410 |
| stmts after lifting | 2532 |
| constant-only writes before fold | 1400 |
| constant-only writes after fold  | 1400 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 810 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3532 * v3519)
    t2 = (v3540 ^ v3538)
    t3 = (v3542 * v3538)
    t4 = (v3553 >> 0x3c)
    t5 = (v3579 >> 0x3e)
    t6 = zext<?>(v3590)
    t7 = (v3583 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
    t8 = (v3593 ^ v3549)
    t9 = (v3611 * v3538)
   t10 = (v3624 ^ v3622)
   t11 = (v3626 * v3622)
   t12 = (v3637 >> 0x3c)
   t13 = (v3646 >> 0x3e)
   t14 = zext<?>(v3657)
   t15 = (v3650 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t16 = (v3660 ^ v3633)
   t17 = (v3667 * v3622)
   t18 = (v3680 ^ v3678)
   t19 = (v3695 * v3678)
   t20 = (v3706 >> 0x3c)
   t21 = (v3715 >> 0x3e)
   t22 = zext<?>(v3730)
   t23 = (v3723 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t24 = (v3733 ^ v3702)
   t25 = (v3682 ^ v3747)
   t26 = (v3749 * v3747)
   t27 = (v3760 >> 0x3c)
   t28 = (v3780 >> 0x3e)
   t29 = zext<?>(v3791)
   t30 = (v3784 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t31 = (v3740 * v3678)
   t32 = (v3794 ^ v3756)
   t33 = (v3805 * v3747)
   t34 = (v3618 ^ v3674)
   t35 = (v3801 ^ v3674)
   t36 = (v3812 ^ v3674)
   t37 = concat(0x0, ((v3870 == 1) ? 0x1 : 0x0))
   t38 = (v3880 ^ v3841)
   t39 = (v3893 ^ v3834)
   t40 = (v3895 | v3882)
   t41 = concat(0xaf178e, ((v3967 == 1) ? 0x1 : 0x0))
   t42 = (v3982 ^ v3980)
   t43 = (v3986 * v3980)
   t44 = (v3997 >> 0x3c)
   t45 = (v4025 >> 0x16)
   t46 = zext<?>(v4036)
   t47 = (v4029 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t48 = (v4039 ^ v3993)
   t49 = (v4068 * v3980)
   t50 = (v4081 ^ v4079)
   t51 = (v4083 * v4079)
   t52 = (v4094 >> 0x3c)
   t53 = (v4103 >> 0x16)
   t54 = zext<?>(v4116)
   t55 = (v4109 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t56 = (v4119 ^ v4090)
   t57 = (v4126 * v4079)
   t58 = (v4075 ^ v4133)
   t59 = concat(0x0, ((v4168 == 1) ? 0x1 : 0x0))
   t60 = (v4187 ^ v4185)
   t61 = (v4200 * v4185)
   t62 = (v4211 >> 0x3c)
   t63 = (v4220 >> 0x16)
   t64 = zext<?>(v4237)
   t65 = (v4230 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t66 = (v4240 ^ v4207)
   t67 = (v4247 * v4185)
   t68 = (v4254 ^ v4133)
   t69 = concat(0xaf178e, ((v4273 == 1) ? 0x1 : 0x0))
   t70 = (v4283 ^ v4281)
   t71 = (v4285 * v4281)
   t72 = (v4296 >> 0x3c)
   t73 = (v4305 >> 0x16)
   t74 = zext<?>(v4316)
   t75 = (v4309 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
   t76 = (v4319 ^ v4292)
   t77 = (v4326 * v4281)
   t78 = zext<?>(v4337)
   t79 = concat(extract<63:8>(v4338), (((v4168 == 1) ? 0x1 : 0x0) & ((v4273 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v4338), 0x0)
   t81 = (v4333 ^ v4133)
   t82 = concat(0x0, ((v4378 == 1) ? 0x1 : 0x0))
   t83 = (v4865 ^ v4861)
   t84 = (v4867 * v4861)
   t85 = (v4878 >> 0x3c)
   t86 = (v4904 >> 0x2a)
   t87 = zext<?>(v4915)
   t88 = (v4908 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
   t89 = (v4918 ^ v4874)
   t90 = (v4934 ^ v4932)
   t91 = (v4936 * v4932)
   t92 = (v4947 >> 0x3c)
   t93 = (v4956 >> 0x2a)
   t94 = zext<?>(v4967)
   t95 = (v4960 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t96 = (v4925 * v4861)
   t97 = (v4983 ^ v4981)
   t98 = (v4985 * v4981)
   t99 = (v4996 >> 0x3c)
  t100 = (v5005 >> 0x2a)
  t101 = zext<?>(v5016)
  t102 = (v5009 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
  t103 = (v4970 ^ v4943)
  t104 = (v5026 * v4932)
  t105 = (v5019 ^ v4992)
  t106 = (v5039 * v4981)
  t107 = (v5046 ^ v4977)
  t108 = (v5059 ^ v5057)
  t109 = (v5074 * v5057)
  t110 = (v5085 >> 0x3c)
  t111 = (v5094 >> 0x2a)
  t112 = zext<?>(v5105)
  t113 = (v5098 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
  t114 = (v5115 ^ v5050)
  t115 = (v5108 ^ v5081)
  t116 = (v5124 * v5057)
  t117 = (v5131 ^ v4977)
  t118 = (v5142 ^ v5135)
  t119 = (v5151 ^ v4977)
  t120 = (v5171 + v5153)
  t121 = (v5144 | v5117)
  t122 = concat(0x0, ((v5193 == 1) ? 0x1 : 0x0))
  t123 = (v5199 ^ v5197)
  t124 = (v5201 * v5197)
  t125 = (v5212 >> 0x3c)
  t126 = (v5221 >> 0x2a)
  t127 = zext<?>(v5232)
  t128 = (v5225 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t129 = (v5235 ^ v5208)
  t130 = (v5263 * v5197)
  t131 = (v5270 ^ v4977)
  t132 = concat(0x0, ((v5289 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5295)
  t134 = (v5173 * v5296)
  t135 = (v5340 - v5314)
  t136 = (v5350 + v5314)
  t137 = (v5475 - v5467)
  t138 = (v5485 + v5477)
  t139 = (v5501 ^ v5499)
  t140 = (v5503 * v5499)
  t141 = (v5514 >> 0x3c)
  t142 = (v5523 >> 0x3e)
  t143 = zext<?>(v5534)
  t144 = (v5527 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t145 = (v5537 ^ v5510)
  t146 = (v5552 * v5499)
  t147 = (v5559 ^ v3674)
  t148 = (v5581 - v5544)
  t149 = (v5608 - v5544)
  t150 = (v5626 + v5618)
  t151 = (v5652 - v5644)
  t152 = (v5664 ^ v5662)
  t153 = (v5666 * v5662)
  t154 = (v5677 >> 0x3c)
  t155 = concat(extract<63:8>(v5535), 0x96)
  t156 = (v5686 >> 0x16)
  t157 = zext<?>(v5697)
  t158 = (v5690 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t159 = (v5700 ^ v5673)
  t160 = (v5711 * v5662)
  t161 = (v5718 ^ v4133)
  t162 = (v5722 - v5544)
  t163 = (v5761 + v5753)
  t164 = (v5644 + v4671)
  t165 = (v5791 + v5783)
  t166 = (v4684 - v5824)
  t167 = (v5831 + v5839)
  t168 = (v5849 * v5841)
  t169 = (v5855 - v5851)
  t170 = (v5857 - v5824)
  t171 = (v5865 + v5839)
  t172 = (v5841 - v5881)
  t173 = (v5885 - v5851)
  t174 = (v5851 + v5824)
  t175 = (v5901 + v5881)
  t176 = (v5917 + v5909)
  t177 = concat(extract<63:8>(v6687), 0x0)
  t178 = (v6737 | v6739)
  t179 = (v6748 * v6750)
  t180 = (v6756 * v6750)
  t181 = (v6750 - v6728)
  t182 = (v6741 * v6762)
  t183 = (v6728 + v6770)
  t184 = (v6752 - v6774)
  t185 = (v6762 - v6794)
  t186 = (v6758 - v6774)
  t187 = (v6938 + v6930)
  t188 = (v6948 * v6940)
  t189 = (v6958 - v6950)
  t190 = (v6940 - v6950)
  t191 = (v6978 - v6974)
  t192 = (v6950 + v7000)
  t193 = (v7008 + v6974)
  t194 = (v7164 - v7162)
  t195 = (v7197 * v3519)
  t196 = concat(0x0, ((v3887 == 0) ? 0x1 : 0x0))
  t197 = concat(0x0, (((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v7162), 0x1)
  t199 = concat(0xeaa715f35a6379, ((v3900 == 0) ? 0x1 : 0x0))
  t200 = concat(0xeaa715f35a6379, (((v3900 == 0) ? 0x1 : 0x0) | 0x1))
  t201 = concat(0x0, ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1)))
  t202 = concat(0xeaa715f35a6379, (0x43 & ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1))))
  t203 = zext<?>(v7247)
  t204 = (v7199 * v7252)
  t205 = (v7259 + v3534)
  t206 = zext<?>(v7335)
  t207 = concat(extract<63:8>(v7336), (((v4378 == 1) ? 0x1 : 0x0) & ((v4273 == 1) ? 0x1 : 0x0)))
  t208 = (v7327 * v7383)
  t209 = (v7383 * v7319)
  t210 = extract<127:64>((zext<?>(v7383) * 0xd7cc2d33d1afbf1a))
  t211 = (v7395 | v7390)
  t212 = (v7394 + v4631)
  t213 = (v7399 + zext<?>(v7408))
  t214 = (v7453 * v7455)
  t215 = (v7461 * v7455)
  t216 = (v7455 - v6920)
  t217 = (v7467 + v7483)
  t218 = (v7485 * v6735)
  t219 = (v7475 - v7487)
  t220 = (v7499 + v7491)
  t221 = (v7457 + v6930)
  t222 = (v7515 - v7487)
  t223 = (v7523 - v7511)
  t224 = (v7487 + v7511)
  t225 = (v7467 - v7545)
  t226 = (v7555 + v7483)
  t227 = (v7463 + v6930)
  t228 = (v7571 - v7487)
  t229 = (v7579 - v7511)
  t230 = (v7000 + v7545)
  t231 = (v7698 - v7696)
  t232 = (v7708 + v7700)
  t233 = (v7730 - v7722)
  t234 = (v7746 - v7722)
  t235 = (v7766 + v7764)
  t236 = (v7722 + v4671)
  t237 = (v7792 + v7784)
  t238 = (v7825 * v6735)
  t239 = (v7831 * v6735)
  t240 = (v7837 + v7833)
  t241 = (v7833 - v7847)
  t242 = (v7859 + v7851)
  t243 = (v7881 + v7873)
  t244 = (v7903 + v7895)
  t245 = (v7925 + v7917)
  t246 = (v7827 + v2809)
  t247 = (v7939 + v7847)
  t248 = (v7987 + v7979)
  t249 = (v7989 + v5801)
  t250 = zext<?>(v8085)
  t251 = (v8146 * v8144)
  t252 = (v8152 >> 0x20)
  t253 = (v8161 >> 0x3c)
  t254 = (v8154 >> (zext<64>(extract<7:0>(v8163)) & 0x3f))
  t255 = (v8170 ^ v8148)
  t256 = (v8177 * v8144)
  t257 = (v8184 ^ v8088)
  t258 = concat(extract<63:8>(v8081), 0x0)
  t259 = (v8199 * v8188)
  t260 = (v8205 ^ v8088)
  t261 = (v8207 ^ v8201)
  t262 = (v8221 * v8188)
  t263 = (v8227 - v8223)
  t264 = (v8357 * v8355)
  t265 = (v8363 >> 0x20)
  t266 = (v8372 >> 0x3c)
  t267 = (v8365 >> (zext<64>(extract<7:0>(v8374)) & 0x3f))
  t268 = (v8381 ^ v8359)
  t269 = (v8390 * v8355)
  t270 = (v8397 ^ v8353)
  t271 = (v8388 * v8401)
  t272 = -(v8408)
  t273 = zext<?>(v8424)
  t274 = zext<?>(v8431)
  t275 = (v8448 * v8401)
  t276 = -(v8450)
  t277 = (v8466 * v8401)
  t278 = -(v8468)
  t279 = (v8484 * v8401)
  t280 = (v8490 ^ v8353)
  t281 = (v8492 ^ v8486)
  t282 = (v8522 * v8401)
  t283 = (v8528 - v8524)
  t284 = (v8612 * v8610)
  t285 = (v8618 >> 0x20)
  t286 = (v8627 >> 0x3c)
  t287 = (v8620 >> (zext<64>(extract<7:0>(v8629)) & 0x3f))
  t288 = (v8636 ^ v8614)
  t289 = (v8645 * v8610)
  t290 = (v8652 ^ v8606)
  t291 = (v8677 * v8656)
  t292 = -(v8679)
  t293 = (v8695 * v8656)
  t294 = (v8701 ^ v8606)
  t295 = (v8703 ^ v8697)
  t296 = (v8717 * v8656)
  t297 = (v8723 - v8719)
  t298 = (v8789 * v8787)
  t299 = (v8795 >> 0x20)
  t300 = (v8804 >> 0x3c)
  t301 = (v8797 >> (zext<64>(extract<7:0>(v8806)) & 0x3f))
  t302 = (v8813 ^ v8791)
  t303 = (v8820 * v8787)
  t304 = (v8827 ^ v8785)
  t305 = (v8838 * v8831)
  t306 = (v8844 ^ v8840)
  t307 = (v8853 * v8831)
  t308 = (v8859 ^ v8855)
  t309 = (v8868 * v8831)
  t310 = (v8874 ^ v8870)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v3519)
  t396 = extract<55:48>(v3519)
  t397 = extract<47:40>(v3519)
  t398 = extract<39:32>(v3519)
  t399 = extract<31:24>(v3519)
  t400 = extract<23:16>(v3519)
  t401 = extract<15:8>(v3519)
  t402 = extract<31:0>(v3555)
  t403 = extract<31:0>(v3639)
  t404 = extract<63:56>(v3534)
  t405 = extract<55:48>(v3534)
  t406 = extract<47:40>(v3534)
  t407 = extract<39:32>(v3534)
  t408 = extract<31:24>(v3534)
  t409 = extract<23:16>(v3534)
  t410 = extract<15:8>(v3534)
  t411 = extract<31:0>(v3708)
  t412 = extract<31:0>(v3762)
  t413 = extract<63:56>(v3674)
  t414 = extract<55:48>(v3674)
  t415 = extract<47:40>(v3674)
  t416 = extract<39:32>(v3674)
  t417 = extract<31:24>(v3674)
  t418 = extract<23:16>(v3674)
  t419 = extract<15:8>(v3674)
  t420 = (v3848 - v3855)
  t421 = ((v3870 == 0) ? 0x1 : 0x0)
  t422 = ((v3887 == 0) ? 0x1 : 0x0)
  t423 = ((v3900 == 0) ? 0x1 : 0x0)
  t424 = extract<31:0>(v3999)
  t425 = extract<31:0>(v4096)
  t426 = (v4146 - v4153)
  t427 = extract<63:56>(v3984)
  t428 = extract<55:48>(v3984)
  t429 = extract<47:40>(v3984)
  t430 = extract<39:32>(v3984)
  t431 = extract<31:24>(v3984)
  t432 = extract<23:16>(v3984)
  t433 = extract<15:8>(v3984)
  t434 = extract<31:0>(v4213)
  t435 = (v4258 - v4265)
  t436 = ((v4273 == 1) ? 0x1 : 0x0)
  t437 = extract<31:0>(v4298)
  t438 = extract<31:0>(v4172)
  t439 = (v4356 - v4363)
  t440 = ((v4378 == 1) ? 0x1 : 0x0)
  t441 = extract<31:0>(v4380)
  t442 = extract<63:56>(v4686)
  t443 = extract<55:48>(v4686)
  t444 = extract<47:40>(v4686)
  t445 = extract<39:32>(v4686)
  t446 = extract<31:24>(v4686)
  t447 = extract<23:16>(v4686)
  t448 = extract<15:8>(v4686)
  t449 = extract<63:56>(v4701)
  t450 = extract<55:48>(v4701)
  t451 = extract<47:40>(v4701)
  t452 = extract<39:32>(v4701)
  t453 = extract<31:24>(v4701)
  t454 = extract<23:16>(v4701)
  t455 = extract<15:8>(v4701)
  t456 = extract<63:56>(v4740)
  t457 = extract<55:48>(v4740)
  t458 = extract<47:40>(v4740)
  t459 = extract<39:32>(v4740)
  t460 = extract<31:24>(v4740)
  t461 = extract<23:16>(v4740)
  t462 = extract<15:8>(v4740)
  t463 = extract<31:0>(v4880)
  t464 = extract<31:0>(v4949)
  t465 = extract<31:0>(v4998)
  t466 = extract<63:56>(v4863)
  t467 = extract<55:48>(v4863)
  t468 = extract<47:40>(v4863)
  t469 = extract<39:32>(v4863)
  t470 = extract<31:24>(v4863)
  t471 = extract<23:16>(v4863)
  t472 = extract<15:8>(v4863)
  t473 = extract<31:0>(v5087)
  t474 = extract<63:56>(v5153)
  t475 = extract<55:48>(v5153)
  t476 = extract<47:40>(v5153)
  t477 = extract<39:32>(v5153)
  t478 = extract<31:24>(v5153)
  t479 = extract<23:16>(v5153)
  t480 = extract<15:8>(v5153)
  t481 = extract<31:0>(v5214)
  t482 = (v5274 - v5281)
  t483 = (extract<31:0>(v5293) & extract<31:0>(v5195))
  t484 = extract<63:56>(v5296)
  t485 = extract<55:48>(v5296)
  t486 = extract<47:40>(v5296)
  t487 = extract<39:32>(v5296)
  t488 = extract<31:24>(v5295)
  t489 = extract<23:16>(v5295)
  t490 = extract<15:8>(v5295)
  t491 = extract<31:0>(v5516)
  t492 = extract<63:56>(v5563)
  t493 = extract<55:48>(v5563)
  t494 = extract<47:40>(v5563)
  t495 = extract<39:32>(v5563)
  t496 = extract<31:24>(v5563)
  t497 = extract<23:16>(v5563)
  t498 = extract<15:8>(v5563)
  t499 = extract<31:0>(v5679)
  t500 = extract<63:56>(v5801)
  t501 = extract<55:48>(v5801)
  t502 = extract<47:40>(v5801)
  t503 = extract<39:32>(v5801)
  t504 = extract<31:24>(v5801)
  t505 = extract<23:16>(v5801)
  t506 = extract<15:8>(v5801)
  t507 = extract<63:56>(v5963)
  t508 = extract<55:48>(v5963)
  t509 = extract<47:40>(v5963)
  t510 = extract<39:32>(v5963)
  t511 = extract<31:24>(v5963)
  t512 = extract<23:16>(v5963)
  t513 = extract<15:8>(v5963)
  t514 = extract<63:56>(v6674)
  t515 = extract<55:48>(v6674)
  t516 = extract<47:40>(v6674)
  t517 = extract<39:32>(v6674)
  t518 = extract<31:24>(v6674)
  t519 = extract<23:16>(v6674)
  t520 = extract<15:8>(v6674)
  t521 = extract<63:56>(v6687)
  t522 = extract<55:48>(v6687)
  t523 = extract<47:40>(v6687)
  t524 = extract<39:32>(v6687)
  t525 = extract<31:24>(v6687)
  t526 = extract<23:16>(v6687)
  t527 = extract<15:8>(v6687)
  t528 = extract<63:56>(v6892)
  t529 = extract<55:48>(v6892)
  t530 = extract<47:40>(v6892)
  t531 = extract<39:32>(v6892)
  t532 = extract<31:24>(v6892)
  t533 = extract<23:16>(v6892)
  t534 = extract<15:8>(v6892)
  t535 = extract<63:56>(v7024)
  t536 = extract<55:48>(v7024)
  t537 = extract<47:40>(v7024)
  t538 = extract<39:32>(v7024)
  t539 = extract<31:24>(v7024)
  t540 = extract<23:16>(v7024)
  t541 = extract<15:8>(v7024)
  t542 = extract<63:56>(v7178)
  t543 = extract<55:48>(v7178)
  t544 = extract<47:40>(v7178)
  t545 = extract<39:32>(v7178)
  t546 = extract<31:24>(v7178)
  t547 = extract<23:16>(v7178)
  t548 = extract<15:8>(v7178)
  t549 = (0x43 & ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1)))
  t550 = zext<?>(v7246)
  t551 = extract<63:56>(v7263)
  t552 = extract<55:48>(v7263)
  t553 = extract<47:40>(v7263)
  t554 = extract<39:32>(v7263)
  t555 = extract<31:24>(v7263)
  t556 = extract<23:16>(v7263)
  t557 = extract<15:8>(v7263)
  t558 = extract<63:56>(v7414)
  t559 = extract<55:48>(v7414)
  t560 = extract<47:40>(v7414)
  t561 = extract<39:32>(v7414)
  t562 = extract<31:24>(v7414)
  t563 = extract<23:16>(v7414)
  t564 = extract<15:8>(v7414)
  t565 = extract<63:56>(v7406)
  t566 = extract<55:48>(v7406)
  t567 = extract<47:40>(v7406)
  t568 = extract<39:32>(v7406)
  t569 = extract<31:24>(v7406)
  t570 = extract<23:16>(v7406)
  t571 = extract<15:8>(v7406)
  t572 = extract<63:56>(v7677)
  t573 = extract<55:48>(v7677)
  t574 = extract<47:40>(v7677)
  t575 = extract<39:32>(v7677)
  t576 = extract<31:24>(v7677)
  t577 = extract<23:16>(v7677)
  t578 = extract<15:8>(v7677)
  t579 = extract<63:56>(v7806)
  t580 = extract<55:48>(v7806)
  t581 = extract<47:40>(v7806)
  t582 = extract<39:32>(v7806)
  t583 = extract<31:24>(v7806)
  t584 = extract<23:16>(v7806)
  t585 = extract<15:8>(v7806)
  t586 = concat(v7423, v7424, v7425, v7426, v7427, v7428, v7429, v7430, v7434, v7435, v7436, v7437, v7438, v7439, v7440, v7441)
  t587 = extract<63:56>(v8051)
  t588 = extract<55:48>(v8051)
  t589 = extract<47:40>(v8051)
  t590 = extract<39:32>(v8051)
  t591 = extract<31:24>(v8051)
  t592 = extract<23:16>(v8051)
  t593 = extract<15:8>(v8051)
  t594 = extract<63:56>(v8081)
  t595 = extract<55:48>(v8081)
  t596 = extract<47:40>(v8081)
  t597 = extract<39:32>(v8081)
  t598 = extract<31:24>(v8081)
  t599 = extract<23:16>(v8081)
  t600 = extract<15:8>(v8081)
  t601 = extract<63:56>(v8067)
  t602 = extract<55:48>(v8067)
  t603 = extract<47:40>(v8067)
  t604 = extract<39:32>(v8067)
  t605 = extract<31:24>(v8067)
  t606 = extract<23:16>(v8067)
  t607 = extract<15:8>(v8067)
  t608 = extract<63:56>(v8043)
  t609 = extract<55:48>(v8043)
  t610 = extract<47:40>(v8043)
  t611 = extract<39:32>(v8043)
  t612 = extract<31:24>(v8043)
  t613 = extract<23:16>(v8043)
  t614 = extract<15:8>(v8043)
  t615 = extract<63:56>(v8065)
  t616 = extract<55:48>(v8065)
  t617 = extract<47:40>(v8065)
  t618 = extract<39:32>(v8065)
  t619 = extract<31:24>(v8065)
  t620 = extract<23:16>(v8065)
  t621 = extract<15:8>(v8065)
  t622 = extract<63:56>(v8083)
  t623 = extract<55:48>(v8083)
  t624 = extract<47:40>(v8083)
  t625 = extract<39:32>(v8083)
  t626 = extract<31:24>(v8083)
  t627 = extract<23:16>(v8083)
  t628 = extract<15:8>(v8083)
  t629 = extract<63:56>(v8073)
  t630 = extract<55:48>(v8073)
  t631 = extract<47:40>(v8073)
  t632 = extract<39:32>(v8073)
  t633 = extract<31:24>(v8073)
  t634 = extract<23:16>(v8073)
  t635 = extract<15:8>(v8073)
  t636 = (extract<31:0>(v8401) * 0xcdddc476)
  t637 = (v8424 ^ 0xffffffff)
  t638 = (v8431 - 0xe2eaae55)
  t639 = extract<63:56>(v8414)
  t640 = extract<55:48>(v8414)
  t641 = extract<47:40>(v8414)
  t642 = extract<39:32>(v8414)
  t643 = extract<31:24>(v8414)
  t644 = extract<23:16>(v8414)
  t645 = extract<15:8>(v8414)
  t646 = extract<63:56>(v8353)
  t647 = extract<55:48>(v8353)
  t648 = extract<47:40>(v8353)
  t649 = extract<39:32>(v8353)
  t650 = extract<31:24>(v8353)
  t651 = extract<23:16>(v8353)
  t652 = extract<15:8>(v8353)
  t653 = extract<63:56>(v8425)
  t654 = extract<55:48>(v8425)
  t655 = extract<47:40>(v8425)
  t656 = extract<39:32>(v8425)
  t657 = extract<31:24>(v8424)
  t658 = extract<23:16>(v8424)
  t659 = extract<15:8>(v8424)
  t660 = extract<63:56>(v8606)
  t661 = extract<55:48>(v8606)
  t662 = extract<47:40>(v8606)
  t663 = extract<39:32>(v8606)
  t664 = extract<31:24>(v8606)
  t665 = extract<23:16>(v8606)
  t666 = extract<15:8>(v8606)
  t667 = extract<63:56>(v8656)
  t668 = extract<55:48>(v8656)
  t669 = extract<47:40>(v8656)
  t670 = extract<39:32>(v8656)
  t671 = extract<31:24>(v8656)
  t672 = extract<23:16>(v8656)
  t673 = extract<15:8>(v8656)
  t674 = (v8861 & v8846)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420affbd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140540e41: mov rbp, rsp
    rbp = v2783;

    // 0x140540e4b: mov r13, r12
    r13 = v2673;

    // 0x140540e4e: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140540e56: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140540e65: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140540e6d: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x140540ea5: mov r8, rcx
    r8 = v2866;

    // 0x140540ec5: imul rax, r8
    rax = v2889;

    // 0x140540ec9: mov r10, r8
    r10 = v2868;

    // 0x140540f2e: add r11, rdx
    r11 = v3028;

    // 0x140540f5f: imul rdx, r10
    rdx = v3083;

    // 0x140540f86: mov r10, r9
    r10 = v2824;

    // 0x140540f9c: mov r9, rdi
    r9 = v2822;

    // 0x140540f9f: xor r9, rsi
    r9 = v3160;

    // 0x140540fa6: mov rdx, r9
    rdx = v3171;

    // 0x140540fb0: mov r15, r10
    r15 = v3141;

    // 0x140540fbf: mov r10, r9
    r10 = v3171;

    // 0x140540fd7: mov rbx, rdi
    rbx = v2822;

    // 0x140540fda: xor rbx, r11
    rbx = v3234;

    // 0x140540fe1: mov rdx, rbx
    rdx = v3245;

    // 0x140540fe8: mov r8, rbx
    r8 = v3245;

    // 0x140541035: mov r9, rdi
    r9 = v2822;

    // 0x140541038: xor r9, rsi
    r9 = v3347;

    // 0x14054103f: mov rdx, r9
    rdx = v3369;

    // 0x140541046: mov r10, r9
    r10 = v3369;

    // 0x14054108d: mov r10, rdi
    r10 = v2822;

    // 0x140541090: xor r10, r9
    r10 = v3475;

    // 0x140541097: mov rdx, r10
    rdx = v3486;

    // 0x14054109e: mov rbx, r10
    rbx = v3486;

    // 0x1405410ac: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1405410c5: imul rax, rcx
    rax = t1;

    // 0x1405410d3: mov r14, rax
    r14 = v3534;

    // 0x1405410d6: xor r14, r11
    r14 = t2;

    // 0x1405410d9: imul r14, r11
    r14 = t3;

    // 0x1405410dd: mov rsi, r14
    rsi = v3549;

    // 0x1405410e0: shr rsi, 0x3c
    rsi = t4;

    // 0x1405410ef: mov rdx, r14
    rdx = v3549;

    // 0x1405410f4: shr rdx, cl
    rdx = t5;

    // 0x1405410f7: mov ecx, esi
    rcx = t6;

    // 0x1405410f9: shr rdx, cl
    rdx = t7;

    // 0x140541103: xor rdx, r14
    rdx = t8;

    // 0x140541106: imul rdx, r11
    rdx = t9;

    // 0x140541114: mov r10, rax
    r10 = v3534;

    // 0x140541117: xor r10, r9
    r10 = t10;

    // 0x14054111a: imul r10, r9
    r10 = t11;

    // 0x14054111e: mov rsi, r10
    rsi = v3633;

    // 0x140541121: shr rsi, 0x3c
    rsi = t12;

    // 0x140541125: mov r11, r10
    r11 = v3633;

    // 0x14054112a: shr r11, cl
    r11 = t13;

    // 0x14054112d: mov ecx, esi
    rcx = t14;

    // 0x14054112f: shr r11, cl
    r11 = t15;

    // 0x140541132: xor r11, r10
    r11 = t16;

    // 0x140541135: imul r11, r9
    r11 = t17;

    // 0x140541143: mov r14, rax
    r14 = v3534;

    // 0x140541146: mov r15, rax
    r15 = v3534;

    // 0x140541150: xor r14, r10
    r14 = t18;

    // 0x140541153: imul r14, r10
    r14 = t19;

    // 0x140541157: mov rsi, r14
    rsi = v3702;

    // 0x14054115a: shr rsi, 0x3c
    rsi = t20;

    // 0x14054115e: mov r9, r14
    r9 = v3702;

    // 0x140541167: shr r9, cl
    r9 = t21;

    // 0x14054116a: mov ecx, esi
    rcx = t22;

    // 0x14054116c: shr r9, cl
    r9 = t23;

    // 0x14054116f: xor r9, r14
    r9 = t24;

    // 0x14054117c: xor r15, r14
    r15 = t25;

    // 0x14054117f: imul r15, r14
    r15 = t26;

    // 0x140541183: mov rsi, r15
    rsi = v3756;

    // 0x140541186: shr rsi, 0x3c
    rsi = t27;

    // 0x140541191: mov r12, r15
    r12 = v3756;

    // 0x140541196: shr r12, cl
    r12 = t28;

    // 0x140541199: mov ecx, esi
    rcx = t29;

    // 0x14054119b: shr r12, cl
    r12 = t30;

    // 0x14054119e: imul r9, r10
    r9 = t31;

    // 0x1405411a2: xor r12, r15
    r12 = t32;

    // 0x1405411a5: imul r12, r14
    r12 = t33;

    // 0x1405411b0: xor rdx, r11
    rdx = t34;

    // 0x1405411b3: xor r9, r11
    r9 = t35;

    // 0x1405411b6: xor r12, r11
    r12 = t36;

    // 0x1405411c8: sete sil
    rsi = t37;

    // 0x1405411cc: mov rax, rsi
    rax = v3872;

    // 0x1405411dd: xor rcx, r9
    rcx = t38;

    // 0x1405411ee: xor rsi, rdx
    rsi = t39;

    // 0x140541213: mov r10, qword ptr [rbp - 0x10]
    r10 = v3141;

    // 0x14054121a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2945;

    // 0x140541224: or rsi, rcx
    rsi = t40;

    // 0x140541227: sete dl
    rdx = t41;

    // 0x14054122d: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x14054123b: mov rbx, rcx
    rbx = v3978;

    // 0x14054123e: mov r9, rcx
    r9 = v3978;

    // 0x140541241: xor rbx, r8
    rbx = t42;

    // 0x140541244: imul rbx, r8
    rbx = t43;

    // 0x140541248: mov rsi, rbx
    rsi = v3993;

    // 0x14054124b: shr rsi, 0x3c
    rsi = t44;

    // 0x140541252: mov r11, r10
    r11 = v3945;

    // 0x14054125b: mov r10, rbx
    r10 = v3993;

    // 0x140541261: shr r10, cl
    r10 = t45;

    // 0x140541264: mov ecx, esi
    rcx = t46;

    // 0x140541266: shr r10, cl
    r10 = t47;

    // 0x14054126e: mov r13, rax
    r13 = v4048;

    // 0x140541275: xor r10, rbx
    r10 = t48;

    // 0x140541278: imul r10, r8
    r10 = t49;

    // 0x140541286: mov rbx, r9
    rbx = v3984;

    // 0x140541289: xor rbx, rdx
    rbx = t50;

    // 0x14054128c: imul rbx, rdx
    rbx = t51;

    // 0x140541290: mov rsi, rbx
    rsi = v4090;

    // 0x140541293: shr rsi, 0x3c
    rsi = t52;

    // 0x140541297: mov r15, rbx
    r15 = v4090;

    // 0x1405412a0: shr r15, cl
    r15 = t53;

    // 0x1405412a3: mov ecx, esi
    rcx = t54;

    // 0x1405412a5: shr r15, cl
    r15 = t55;

    // 0x1405412a8: xor r15, rbx
    r15 = t56;

    // 0x1405412ab: imul r15, rdx
    r15 = t57;

    // 0x1405412b6: xor r10, r15
    r10 = t58;

    // 0x1405412c8: sete sil
    rsi = t59;

    // 0x1405412cc: mov r12, rsi
    r12 = v4170;

    // 0x1405412e0: mov rbx, r9
    rbx = v3984;

    // 0x1405412ea: xor rbx, r10
    rbx = t60;

    // 0x1405412ed: imul rbx, r10
    rbx = t61;

    // 0x1405412f1: mov rsi, rbx
    rsi = v4207;

    // 0x1405412f4: shr rsi, 0x3c
    rsi = t62;

    // 0x1405412f8: mov r14, rbx
    r14 = v4207;

    // 0x140541302: shr r14, cl
    r14 = t63;

    // 0x140541305: mov ecx, esi
    rcx = t64;

    // 0x140541307: shr r14, cl
    r14 = t65;

    // 0x14054130a: xor r14, rbx
    r14 = t66;

    // 0x14054130d: imul r14, r10
    r14 = t67;

    // 0x140541311: xor r14, r15
    r14 = t68;

    // 0x140541321: sete al
    rax = t69;

    // 0x140541331: mov rbx, r9
    rbx = v3984;

    // 0x140541334: xor rbx, r10
    rbx = t70;

    // 0x140541337: imul rbx, r10
    rbx = t71;

    // 0x14054133b: mov rsi, rbx
    rsi = v4292;

    // 0x14054133e: shr rsi, 0x3c
    rsi = t72;

    // 0x140541342: mov r14, rbx
    r14 = v4292;

    // 0x140541347: shr r14, cl
    r14 = t73;

    // 0x14054134a: mov ecx, esi
    rcx = t74;

    // 0x14054134c: shr r14, cl
    r14 = t75;

    // 0x14054134f: xor r14, rbx
    r14 = t76;

    // 0x140541352: imul r14, r10
    r14 = t77;

    // 0x140541356: mov ecx, r12d
    rcx = t78;

    // 0x140541359: and cl, al
    rcx = t79;

    // 0x14054135b: and cl, r8b
    rcx = t80;

    // 0x140541361: xor r14, r15
    r14 = t81;

    // 0x140541373: sete al
    rax = t82;

    // 0x140541388: or rdi, rsi
    rdi = v3943;

    // 0x1405413a9: mov rax, rcx
    rax = v4420;

    // 0x1405413ac: or rax, rdx
    rax = v4438;

    // 0x1405413bd: or rdi, qword ptr [rbp - 0xc0]
    rdi = v4471;

    // 0x1405413c4: or rdi, rax
    rdi = v4478;

    // 0x1405413c7: or rdi, r13
    rdi = v4485;

    // 0x1405413d4: imul rdx, rdi
    rdx = v4499;

    // 0x1405413e5: mov rdi, rax
    rdi = v4507;

    // 0x1405413f2: mov r13, qword ptr [rbp - 0x10]
    r13 = v3141;

    // 0x1405413f9: mov r11, qword ptr [rbp - 0x90]
    r11 = v2971;

    // 0x140541400: mov rdx, r11
    rdx = v4528;

    // 0x14054141b: imul rsi, rdx
    rsi = v4542;

    // 0x14054141f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2807;

    // 0x14054142c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140541456: mov rdi, r13
    rdi = v4519;

    // 0x140541473: mov r10, rsi
    r10 = v4650;

    // 0x14054147d: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x140541484: mov r13, qword ptr [rax + 8]
    r13 = v2048;

    // 0x140541488: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x140541493: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x14054149a: mov rsi, qword ptr [rax + 0x100]
    rsi = v2055;

    // 0x1405414c4: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x1405414d2: mov rsi, qword ptr [rax + 0x198]
    rsi = v2729;

    // 0x1405414ea: mov rax, qword ptr [rbp - 0x28]
    rax = v3036;

    // 0x1405414ee: mov r14, qword ptr [rbp - 0x40]
    r14 = v3113;

    // 0x14054151d: mov rax, rdi
    rax = v4620;

    // 0x140541523: mov rsi, r11
    rsi = v4528;

    // 0x140541536: imul rcx, rdx
    rcx = v4833;

    // 0x14054154a: mov r9, rbx
    r9 = v4699;

    // 0x14054154d: mov rdx, rbx
    rdx = v4699;

    // 0x140541550: xor rdx, r12
    rdx = t83;

    // 0x140541553: imul rdx, r12
    rdx = t84;

    // 0x140541557: mov rdi, rdx
    rdi = v4874;

    // 0x14054155a: shr rdi, 0x3c
    rdi = t85;

    // 0x140541568: mov rbx, rdx
    rbx = v4874;

    // 0x14054156d: shr rbx, cl
    rbx = t86;

    // 0x140541570: mov ecx, edi
    rcx = t87;

    // 0x140541572: shr rbx, cl
    rbx = t88;

    // 0x140541575: xor rbx, rdx
    rbx = t89;

    // 0x140541582: mov r10, r9
    r10 = v4863;

    // 0x140541585: xor r10, r11
    r10 = t90;

    // 0x140541588: imul r10, r11
    r10 = t91;

    // 0x14054158c: mov rdi, r10
    rdi = v4943;

    // 0x14054158f: shr rdi, 0x3c
    rdi = t92;

    // 0x140541593: mov r8, r10
    r8 = v4943;

    // 0x140541598: shr r8, cl
    r8 = t93;

    // 0x14054159b: mov ecx, edi
    rcx = t94;

    // 0x14054159d: shr r8, cl
    r8 = t95;

    // 0x1405415a0: imul rbx, r12
    rbx = t96;

    // 0x1405415ae: mov rdi, r9
    rdi = v4863;

    // 0x1405415b1: xor rdi, rax
    rdi = t97;

    // 0x1405415b4: imul rdi, rax
    rdi = t98;

    // 0x1405415b8: mov rdx, rdi
    rdx = v4992;

    // 0x1405415bb: shr rdx, 0x3c
    rdx = t99;

    // 0x1405415bf: mov r12, rdi
    r12 = v4992;

    // 0x1405415c4: shr r12, cl
    r12 = t100;

    // 0x1405415c7: mov ecx, edx
    rcx = t101;

    // 0x1405415c9: shr r12, cl
    r12 = t102;

    // 0x1405415cc: xor r8, r10
    r8 = t103;

    // 0x1405415cf: imul r8, r11
    r8 = t104;

    // 0x1405415d3: mov r10, r8
    r10 = v5033;

    // 0x1405415d6: xor r12, rdi
    r12 = t105;

    // 0x1405415d9: imul r12, rax
    r12 = t106;

    // 0x1405415dd: xor r12, rbx
    r12 = t107;

    // 0x1405415ea: mov rdx, r9
    rdx = v4863;

    // 0x1405415ed: mov r11, r9
    r11 = v4863;

    // 0x1405415f7: xor rdx, rax
    rdx = t108;

    // 0x1405415fa: imul rdx, rax
    rdx = t109;

    // 0x1405415fe: mov rdi, rdx
    rdi = v5081;

    // 0x140541601: shr rdi, 0x3c
    rdi = t110;

    // 0x140541605: mov r8, rdx
    r8 = v5081;

    // 0x14054160a: shr r8, cl
    r8 = t111;

    // 0x14054160d: mov ecx, edi
    rcx = t112;

    // 0x14054160f: shr r8, cl
    r8 = t113;

    // 0x14054161c: xor rcx, r12
    rcx = t114;

    // 0x14054161f: xor r8, rdx
    r8 = t115;

    // 0x140541622: imul r8, rax
    r8 = t116;

    // 0x140541626: xor r8, rbx
    r8 = t117;

    // 0x140541633: xor rax, r8
    rax = t118;

    // 0x140541636: mov r9, r10
    r9 = v5037;

    // 0x140541639: xor r9, rbx
    r9 = t119;

    // 0x14054164d: add rdx, r9
    rdx = t120;

    // 0x140541653: or rax, rcx
    rax = t121;

    // 0x140541656: sete r10b
    r10 = t122;

    // 0x140541664: mov r8, r11
    r8 = v5061;

    // 0x140541667: xor r8, rax
    r8 = t123;

    // 0x14054166a: imul r8, rax
    r8 = t124;

    // 0x14054166e: mov rdi, r8
    rdi = v5208;

    // 0x140541671: shr rdi, 0x3c
    rdi = t125;

    // 0x140541675: mov r12, r8
    r12 = v5208;

    // 0x14054167a: shr r12, cl
    r12 = t126;

    // 0x14054167d: mov ecx, edi
    rcx = t127;

    // 0x14054167f: shr r12, cl
    r12 = t128;

    // 0x140541692: xor r12, r8
    r12 = t129;

    // 0x140541695: imul r12, rax
    r12 = t130;

    // 0x140541699: xor r12, rbx
    r12 = t131;

    // 0x1405416ae: sete al
    rax = t132;

    // 0x1405416b1: and eax, r10d
    rax = t133;

    // 0x1405416b8: imul rdx, rax
    rdx = t134;

    // 0x1405416bc: mov rax, qword ptr [rbp - 0x10]
    rax = v3141;

    // 0x1405416c0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2868;

    // 0x1405416d4: sub rdi, rdx
    rdi = t135;

    // 0x1405416d7: imul rdi, rax
    rdi = v5342;

    // 0x1405416db: mov rax, qword ptr [rbp - 0x78]
    rax = v3444;

    // 0x1405416ee: mov r10, qword ptr [rbp - 0x30]
    r10 = v3930;

    // 0x140541703: mov r8, qword ptr [rbp - 0x58]
    r8 = v2822;

    // 0x140541707: xor r8, rax
    r8 = v5394;

    // 0x14054170e: mov rsi, r8
    rsi = v5405;

    // 0x140541715: mov r9, r8
    r9 = v5405;

    // 0x140541735: add rdi, rdx
    rdi = t136;

    // 0x140541738: mov rax, r9
    rax = v5449;

    // 0x14054173b: sub rax, rdi
    rax = t137;

    // 0x140541748: add rdx, rax
    rdx = t138;

    // 0x140541759: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3534;

    // 0x140541760: xor r8, rsi
    r8 = t139;

    // 0x140541763: imul r8, rsi
    r8 = t140;

    // 0x140541767: mov rax, r8
    rax = v5510;

    // 0x14054176a: shr rax, 0x3c
    rax = t141;

    // 0x14054176e: mov r9, r8
    r9 = v5510;

    // 0x140541774: shr r9, cl
    r9 = t142;

    // 0x140541777: mov ecx, eax
    rcx = t143;

    // 0x140541779: shr r9, cl
    r9 = t144;

    // 0x14054177c: add rdx, rdi
    rdx = v5467;

    // 0x14054177f: xor r9, r8
    r9 = t145;

    // 0x140541782: imul r9, rsi
    r9 = t146;

    // 0x140541786: xor r9, qword ptr [rbp - 0x68]
    r9 = t147;

    // 0x140541798: sub rdi, rdx
    rdi = t148;

    // 0x1405417a8: mov rax, r9
    rax = v5563;

    // 0x1405417ab: sub rax, rdx
    rax = t149;

    // 0x1405417ae: sub rax, rdi
    rax = v5610;

    // 0x1405417bb: add r11, rax
    r11 = t150;

    // 0x1405417be: mov r14, qword ptr [rbp - 0x20]
    r14 = v4048;

    // 0x1405417ca: add rsi, rdx
    rsi = v5544;

    // 0x1405417d7: sub r10, rsi
    r10 = t151;

    // 0x1405417e4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3984;

    // 0x1405417eb: xor r8, r9
    r8 = t152;

    // 0x1405417ee: imul r8, r9
    r8 = t153;

    // 0x1405417f2: mov rax, r8
    rax = v5673;

    // 0x1405417f5: shr rax, 0x3c
    rax = t154;

    // 0x1405417f9: mov rbx, r8
    rbx = v5673;

    // 0x1405417fc: mov cl, byte ptr [rbp - 2]
    rcx = t155;

    // 0x1405417ff: shr rbx, cl
    rbx = t156;

    // 0x140541802: mov ecx, eax
    rcx = t157;

    // 0x140541804: shr rbx, cl
    rbx = t158;

    // 0x14054180f: xor rbx, r8
    rbx = t159;

    // 0x140541812: imul rbx, r9
    rbx = t160;

    // 0x140541816: xor rbx, r15
    rbx = t161;

    // 0x140541819: sub rbx, rdx
    rbx = t162;

    // 0x14054181c: sub rbx, rdi
    rbx = v5729;

    // 0x14054181f: sub rbx, r11
    rbx = v5737;

    // 0x140541822: sub rbx, r10
    rbx = v5745;

    // 0x14054182f: add rax, rbx
    rax = t163;

    // 0x14054183a: add rsi, qword ptr [rbp - 0x50]
    rsi = t164;

    // 0x14054183e: add rsi, r10
    rsi = v5775;

    // 0x14054184b: add rcx, rsi
    rcx = t165;

    // 0x14054184e: add rcx, rax
    rcx = v5793;

    // 0x14054185f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3141;

    // 0x140541866: sub r13, rax
    r13 = t166;

    // 0x140541873: add r13, rcx
    r13 = t167;

    // 0x140541876: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5296;

    // 0x14054187a: imul rdx, r13
    rdx = t168;

    // 0x14054187e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3519;

    // 0x140541885: sub rsi, rdx
    rsi = t169;

    // 0x140541888: sub rsi, rax
    rsi = t170;

    // 0x14054188b: add rsi, rcx
    rsi = t171;

    // 0x14054188e: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5873;

    // 0x140541893: sub r13, rsi
    r13 = t172;

    // 0x140541896: sub r13, rdx
    r13 = t173;

    // 0x140541899: add rdx, rax
    rdx = t174;

    // 0x14054189c: add rdx, rsi
    rdx = t175;

    // 0x1405418a9: add rax, rdx
    rax = t176;

    // 0x1405418ac: or r12, qword ptr [rbp - 0x30]
    r12 = v5376;

    // 0x1405418b0: or r12, qword ptr [rbp - 0xb0]
    r12 = v4453;

    // 0x1405418b7: or r12, r14
    r12 = v5636;

    // 0x1405418c2: add rax, r13
    rax = v5919;

    // 0x1405418ce: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2822;

    // 0x1405418d2: mov rsi, rdx
    rsi = v5984;

    // 0x1405418e6: mov rcx, r8
    rcx = v6009;

    // 0x1405418f4: mov rax, r9
    rax = v6022;

    // 0x140541906: add rax, r10
    rax = v6035;

    // 0x140541909: mov r14, rax
    r14 = v6050;

    // 0x14054190c: add rax, rcx
    rax = v6015;

    // 0x140541951: mov rdi, rax
    rdi = v6060;

    // 0x14054199d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2822;

    // 0x1405419bc: mov rsi, r15
    rsi = v6090;

    // 0x140541a6c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x140541a73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5801;

    // 0x140541a7b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5963;

    // 0x140541a84: seta dl
    rdx = t177;

    // 0x140541a87: or dl, cl
    rdx = t177;

    // 0x140541a89: xor dl, sil
    rdx = t177;

    // 0x140541a93: btr rax, 0x3f
    rax = v6572;

    // 0x140541a98: or rax, rcx
    rax = v6726;

    // 0x140541a9b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5296;

    // 0x140541a9f: mov rcx, rbx
    rcx = v6735;

    // 0x140541aa2: mov r8, qword ptr [rbp - 0x28]
    r8 = v5322;

    // 0x140541aa6: or rcx, r8
    rcx = t178;

    // 0x140541ab3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4686;

    // 0x140541aba: imul rsi, rdx
    rsi = t179;

    // 0x140541ac8: imul rdi, rdx
    rdi = t180;

    // 0x140541acc: sub rdx, rax
    rdx = t181;

    // 0x140541acf: imul rcx, rdx
    rcx = t182;

    // 0x140541ad3: add rax, rcx
    rax = t183;

    // 0x140541ad6: sub rsi, rax
    rsi = t184;

    // 0x140541ade: add rcx, rsi
    rcx = v6770;

    // 0x140541ae1: sub rdx, rcx
    rdx = t185;

    // 0x140541ae4: sub rdi, rax
    rdi = t186;

    // 0x140541ae7: add rax, rsi
    rax = v6774;

    // 0x140541aea: sub rdi, rsi
    rdi = v6810;

    // 0x140541aed: mov rcx, rdx
    rcx = v6802;

    // 0x140541af5: add rax, rcx
    rax = v6818;

    // 0x140541af8: sub rdi, rcx
    rdi = v6826;

    // 0x140541afb: sub rdx, rcx
    rdx = v6802;

    // 0x140541afe: mov r10, qword ptr [rbp - 0x20]
    r10 = v4048;

    // 0x140541b06: add rax, rdi
    rax = v6840;

    // 0x140541b09: sub rdx, rdi
    rdx = v6856;

    // 0x140541b0c: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4453;

    // 0x140541b17: add rdx, rax
    rdx = v6870;

    // 0x140541b41: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4863;

    // 0x140541b48: add rdx, r11
    rdx = t187;

    // 0x140541b4b: mov rax, rbx
    rax = v6735;

    // 0x140541b4e: imul rax, rdx
    rax = t188;

    // 0x140541b52: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2822;

    // 0x140541b58: add rcx, r11
    rcx = v6930;

    // 0x140541b5b: sub rcx, rax
    rcx = t189;

    // 0x140541b5e: imul rcx, r8
    rcx = v6966;

    // 0x140541b62: sub rdx, rax
    rdx = t190;

    // 0x140541b65: sub rdx, rcx
    rdx = t191;

    // 0x140541b7a: add rax, r8
    rax = t192;

    // 0x140541b7d: add rax, rcx
    rax = t193;

    // 0x140541b80: add rax, rdx
    rax = v7016;

    // 0x140541b8b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3334;

    // 0x140541bc0: mov rax, r9
    rax = v7067;

    // 0x140541bc7: add rax, rdx
    rax = v7063;

    // 0x140541bd8: mov rdx, rdi
    rdx = v6954;

    // 0x140541be3: add rcx, r9
    rcx = v7087;

    // 0x140541be6: add rdx, r9
    rdx = v7087;

    // 0x140541bed: add rax, rcx
    rax = v7119;

    // 0x140541bf0: sub rdx, rcx
    rdx = v7111;

    // 0x140541bf7: add rdx, rax
    rdx = v7123;

    // 0x140541c02: mov rax, qword ptr [rbp - 0x108]
    rax = v4701;

    // 0x140541c09: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4753;

    // 0x140541c10: sub rcx, rax
    rcx = t194;

    // 0x140541c17: add rcx, rax
    rcx = v7162;

    // 0x140541c2c: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t195;

    // 0x140541c34: mov dl, byte ptr [rbp - 5]
    rdx = t196;

    // 0x140541c37: or dl, byte ptr [rbp - 6]
    rdx = t197;

    // 0x140541c3a: mov al, byte ptr [rbp - 1]
    rax = t198;

    // 0x140541c3d: mov sil, byte ptr [rbp - 4]
    rsi = t199;

    // 0x140541c41: or sil, al
    rsi = t200;

    // 0x140541c44: or dl, sil
    rdx = t201;

    // 0x140541c4e: and sil, dl
    rsi = t202;

    // 0x140541c51: movzx eax, sil
    rax = t203;

    // 0x140541c55: mov rdx, rax
    rdx = v7248;

    // 0x140541c58: or rdx, r13
    rdx = v7250;

    // 0x140541c5b: imul rcx, rdx
    rcx = t204;

    // 0x140541c5f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t205;

    // 0x140541c6e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4585;

    // 0x140541c7d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4727;

    // 0x140541c95: mov r9, qword ptr [rbp - 0x120]
    r9 = v4714;

    // 0x140541caf: mov edi, dword ptr [rbp - 0x94]
    rdi = t206;

    // 0x140541cb5: and dil, byte ptr [rbp - 3]
    rdi = t207;

    // 0x140541cb9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3141;

    // 0x140541ccc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4170;

    // 0x140541cd7: or rax, rdi
    rax = v7248;

    // 0x140541cda: imul r9, rax
    r9 = t208;

    // 0x140541cde: mul rcx
    rax = t209;
    rdx = t210;

    // 0x140541ce1: or rdx, r9
    rdx = t211;

    // 0x140541ce4: add rax, qword ptr [rbp - 0x138]
    rax = t212;

    // 0x140541ceb: adc rdx, qword ptr [rbp - 0x140]
    rdx = t213;

    // 0x140541d19: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4740;

    // 0x140541d20: imul rax, rcx
    rax = t214;

    // 0x140541d2e: imul rdx, rcx
    rdx = t215;

    // 0x140541d32: sub rcx, r15
    rcx = t216;

    // 0x140541d42: lea rdi, [rcx + r10]
    rdi = t217;

    // 0x140541d46: imul rdi, rbx
    rdi = t218;

    // 0x140541d4a: sub rsi, rdi
    rsi = t219;

    // 0x140541d57: add r9, rsi
    r9 = t220;

    // 0x140541d5a: mov r14, qword ptr [rbp - 0x28]
    r14 = v5322;

    // 0x140541d5e: imul r9, r14
    r9 = v7501;

    // 0x140541d62: add rax, r11
    rax = t221;

    // 0x140541d65: sub rax, rdi
    rax = t222;

    // 0x140541d68: sub rax, r9
    rax = t223;

    // 0x140541d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v5376;

    // 0x140541d73: lea rsi, [rdi + r9]
    rsi = t224;

    // 0x140541d77: sub rcx, rsi
    rcx = t225;

    // 0x140541d7a: sub rcx, rax
    rcx = v7547;

    // 0x140541d7d: add rcx, r10
    rcx = t226;

    // 0x140541d80: add rdx, r11
    rdx = t227;

    // 0x140541d83: sub rdx, rdi
    rdx = t228;

    // 0x140541d86: sub rdx, r9
    rdx = t229;

    // 0x140541d89: add r8, rsi
    r8 = t230;

    // 0x140541d8c: sub rdx, rax
    rdx = v7587;

    // 0x140541d8f: add r8, rax
    r8 = v7595;

    // 0x140541d92: mov rax, rcx
    rax = v7563;

    // 0x140541d95: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5591;

    // 0x140541d9d: sub rdx, rax
    rdx = v7603;

    // 0x140541da0: sub rcx, rax
    rcx = v7563;

    // 0x140541da3: add r8, rax
    r8 = v7611;

    // 0x140541da6: mov r9, qword ptr [rbp - 0x20]
    r9 = v4048;

    // 0x140541dae: sub rcx, rdx
    rcx = v7635;

    // 0x140541db1: add r8, rdx
    r8 = v7643;

    // 0x140541db8: add r8, rcx
    r8 = v7665;

    // 0x140541dc3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5153;

    // 0x140541dca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5449;

    // 0x140541dd1: sub rdx, rcx
    rdx = t231;

    // 0x140541dde: add rax, rdx
    rax = t232;

    // 0x140541de5: add rax, rcx
    rax = v7696;

    // 0x140541df2: sub rcx, rax
    rcx = t233;

    // 0x140541df9: mov r8, rdi
    r8 = v7621;

    // 0x140541dfc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5563;

    // 0x140541e00: sub rdx, rax
    rdx = t234;

    // 0x140541e03: sub rdx, rcx
    rdx = v7748;

    // 0x140541e06: mov rdi, rdx
    rdi = v7756;

    // 0x140541e13: add rdx, rdi
    rdx = t235;

    // 0x140541e16: add rax, qword ptr [rbp - 0x50]
    rax = t236;

    // 0x140541e1a: add rax, rcx
    rax = v7776;

    // 0x140541e27: add rcx, rax
    rcx = t237;

    // 0x140541e2e: add rcx, rdx
    rcx = v7794;

    // 0x140541e43: imul rax, rbx
    rax = t238;

    // 0x140541e51: imul rdx, rbx
    rdx = t239;

    // 0x140541e5f: add rcx, rdx
    rcx = t240;

    // 0x140541e62: imul rcx, r14
    rcx = v7839;

    // 0x140541e66: sub rdx, rcx
    rdx = t241;

    // 0x140541e73: add rsi, rdx
    rsi = t242;

    // 0x140541e7a: sub rdx, rsi
    rdx = v7851;

    // 0x140541e87: add rdi, rdx
    rdi = t243;

    // 0x140541e8e: sub rdx, rdi
    rdx = v7873;

    // 0x140541e9b: add r8, rdx
    r8 = t244;

    // 0x140541ea2: sub rdx, r8
    rdx = v7895;

    // 0x140541eaf: add r9, rdx
    r9 = t245;

    // 0x140541eb6: add rax, qword ptr [rbp - 0x158]
    rax = t246;

    // 0x140541ebd: add rax, rcx
    rax = t247;

    // 0x140541ec0: add rax, rsi
    rax = v7947;

    // 0x140541ec3: add rax, rdi
    rax = v7955;

    // 0x140541ec6: add rax, r8
    rax = v7963;

    // 0x140541ec9: add rax, r9
    rax = v7971;

    // 0x140541ed6: add rcx, rax
    rcx = t248;

    // 0x140541ed9: add rcx, qword ptr [rbp - 0x18]
    rcx = t249;

    // 0x140541ee4: pop rbp
    rbp = v2057;

    // 0x1403fda5a: mov rsp, r12
    rsp = v6672;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6892;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7024;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7143;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7178;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7263;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7282;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t250;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v8031;

    // 0x140023671: mov r9, rdx
    r9 = v8088;

    // 0x140023674: imul r9, r8
    r9 = t251;

    // 0x140023678: mov r10, r9
    r10 = v8148;

    // 0x14002367b: shr r10, 0x20
    r10 = t252;

    // 0x14002367f: mov rcx, r9
    rcx = v8148;

    // 0x140023682: shr rcx, 0x3c
    rcx = t253;

    // 0x140023686: shr r10, cl
    r10 = t254;

    // 0x140023689: xor r10, r9
    r10 = t255;

    // 0x14002368c: imul r10, r8
    r10 = t256;

    // 0x140023690: xor r10, rdx
    r10 = t257;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t258;

    // 0x1400236a9: imul rax, r10
    rax = t259;

    // 0x1400236b7: xor rcx, rdx
    rcx = t260;

    // 0x1400236ba: xor rcx, rax
    rcx = t261;

    // 0x1400236c7: imul rax, r10
    rax = t262;

    // 0x1400236d2: sub rdx, rax
    rdx = t263;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8214;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8214;

    // 0x1400bd978: imul rdx, rax
    rdx = t264;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8359;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t265;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8359;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t266;

    // 0x1400bd98a: shr r15, cl
    r15 = t267;

    // 0x1400bd997: xor r15, rdx
    r15 = t268;

    // 0x1400bd99a: imul r15, rax
    r15 = t269;

    // 0x1400bd99e: xor r15, rsi
    r15 = t270;

    // 0x1400bd9a1: imul r14, r15
    r14 = t271;

    // 0x1400bd9ac: neg r14
    r14 = t272;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t273;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t273;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t274;

    // 0x1400bd9d4: imul rax, r15
    rax = t275;

    // 0x1400bd9df: neg rax
    rax = t276;

    // 0x1400bd9f0: imul rax, r15
    rax = t277;

    // 0x1400bd9fb: neg rax
    rax = t278;

    // 0x1400bda0c: imul rax, r15
    rax = t279;

    // 0x1400bda1a: xor r8, rsi
    r8 = t280;

    // 0x1400bda1d: xor r8, rax
    r8 = t281;

    // 0x1400bda3b: imul rax, r15
    rax = t282;

    // 0x1400bda46: sub r10, rax
    r10 = t283;

    // 0x14014ff78: mov rsi, r8
    rsi = v8499;

    // 0x14014ff7b: mov rax, rcx
    rax = v8515;

    // 0x14014ff88: mov r10, rsi
    r10 = v8606;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8614;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v8614;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8482;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffb1: or rax, r9
    rax = v8508;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t291;

    // 0x14014ffc9: neg rcx
    rcx = t292;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t293;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t294;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t295;

    // 0x14014fff8: imul rdx, rbx
    rdx = t296;

    // 0x140150003: sub r9, rdx
    r9 = t297;

    // 0x140150006: mov rdx, rax
    rdx = v8670;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8733;

    // 0x140097d94: mov rax, rcx
    rax = v8710;

    // 0x140097da1: mov r10, rcx
    r10 = v8710;

    // 0x140097da4: imul r10, rdx
    r10 = t298;

    // 0x140097da8: mov rsi, r10
    rsi = v8791;

    // 0x140097dab: shr rsi, 0x20
    rsi = t299;

    // 0x140097daf: mov rcx, r10
    rcx = v8791;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t300;

    // 0x140097db6: shr rsi, cl
    rsi = t301;

    // 0x140097db9: xor rsi, r10
    rsi = t302;

    // 0x140097dbc: imul rsi, rdx
    rsi = t303;

    // 0x140097dc0: xor rsi, rax
    rsi = t304;

    // 0x140097dcd: imul rax, rsi
    rax = t305;

    // 0x140097ddb: xor rcx, rax
    rcx = t306;

    // 0x140097de8: imul rax, rsi
    rax = t307;

    // 0x140097df6: xor r11, rax
    r11 = t308;

    // 0x140097e03: imul rax, rsi
    rax = t309;

    // 0x140097e11: xor rsi, rax
    rsi = t310;

    // 0x140097e14: mov r10, rcx
    r10 = v8846;

    // 0x140097e1c: mov rax, r10
    rax = v8883;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140412eff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420affce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420affdc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1420afff1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x4b;
    *(uint8_t*)0x7fff001fefe6 = 0xfc;
    *(uint8_t*)0x7fff001fefe5 = 0x2f;
    *(uint8_t*)0x7fff001fefe4 = 0xcd;
    *(uint8_t*)0x7fff001fefe3 = 0xaf;
    *(uint8_t*)0x7fff001fefe2 = 0x17;
    *(uint8_t*)0x7fff001fefe1 = 0x8e;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140540e40: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140540e5e: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v2809;

    // 0x140540e8c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x43bfaa3bbab5d1c5;

    // 0x140540e9f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x43bfaa3bbab5d1c6;

    // 0x140540ecc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2868;

    // 0x140540eda: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf6758f06008b9fad;

    // 0x140540edd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140540eee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf6758f06008b9fae;

    // 0x140540ef5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2945;

    // 0x140540f00: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x140540f0a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2971;

    // 0x140540f31: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3036;

    // 0x140540f76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3113;

    // 0x140540f89: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbf5ea932ecb023a;

    // 0x140540f8f: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x140540fb3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x4b;
    *(uint8_t*)0x7fff001fee26 = 0xfc;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0xcd;
    *(uint8_t*)0x7fff001fee23 = 0xaf;
    *(uint8_t*)0x7fff001fee22 = 0x17;
    *(uint8_t*)0x7fff001fee21 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v3141;

    // 0x140541016: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3316;

    // 0x140541020: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3334;

    // 0x140541031: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x140541062: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3296;

    // 0x140541075: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf;
    *(uint8_t*)0x7fff001fedbe = 0x8a;
    *(uint8_t*)0x7fff001fedbd = 0x4b;
    *(uint8_t*)0x7fff001fedbc = 0xdc;
    *(uint8_t*)0x7fff001fedbb = 0xf1;
    *(uint8_t*)0x7fff001fedba = 0xb2;
    *(uint8_t*)0x7fff001fedb9 = 0x49;
    *(uint64_t*)0x7fff001fedb8 = v3444;

    // 0x14054107c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3462;

    // 0x1405410b4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t395;
    *(uint8_t*)0x7fff001fed66 = t396;
    *(uint8_t*)0x7fff001fed65 = t397;
    *(uint8_t*)0x7fff001fed64 = t398;
    *(uint8_t*)0x7fff001fed63 = t399;
    *(uint8_t*)0x7fff001fed62 = t400;
    *(uint8_t*)0x7fff001fed61 = t401;
    *(uint64_t*)0x7fff001fed60 = v3519;

    // 0x1405410f7: mov ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x14054112d: mov ecx, esi
    *(bytes<0>*)<sym> = t403;

    // 0x140541149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v3534;

    // 0x14054116a: mov ecx, esi
    *(bytes<0>*)<sym> = t411;

    // 0x14054118a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140541199: mov ecx, esi
    *(bytes<0>*)<sym> = t412;

    // 0x1405411ac: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v3674;

    // 0x1405411c5: cmp r12, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x1405411cf: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t421;
    *(uint8_t*)0x7fff001fee2a = t421;

    // 0x1405411e0: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2b = t422;

    // 0x1405411f1: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t423;
    *(uint8_t*)0x7fff001fee2c = t423;

    // 0x140541204: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x9aa7502febc17409;

    // 0x14054120b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3930;

    // 0x140541264: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x140541271: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4048;

    // 0x1405412a3: mov ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1405412c5: cmp r10, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x1405412cf: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4170;

    // 0x1405412e3: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t427;
    *(uint8_t*)0x7fff001fed4e = t428;
    *(uint8_t*)0x7fff001fed4d = t429;
    *(uint8_t*)0x7fff001fed4c = t430;
    *(uint8_t*)0x7fff001fed4b = t431;
    *(uint8_t*)0x7fff001fed4a = t432;
    *(uint8_t*)0x7fff001fed49 = t433;
    *(uint64_t*)0x7fff001fed48 = v3984;

    // 0x1405412ff: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x96;

    // 0x140541305: mov ecx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x14054131e: cmp r14, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x140541324: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t436;
    *(uint8_t*)0x7fff001fee2d = t436;

    // 0x14054134a: mov ecx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x140541356: mov ecx, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x140541370: cmp r14, rsi
    *(bytes<0>*)<sym> = t439;

    // 0x140541376: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t440;
    *(uint32_t*)0x7fff001fed9c = t441;

    // 0x14054138b: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4400;

    // 0x140541397: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4420;

    // 0x1405413a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4438;

    // 0x1405413af: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4453;

    // 0x14054143b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4585;

    // 0x14054144f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x32;
    *(uint8_t*)0x7fff001fed0e = 0xaf;
    *(uint8_t*)0x7fff001fed0d = 0xa4;
    *(uint8_t*)0x7fff001fed0c = 0xb6;
    *(uint8_t*)0x7fff001fed0b = 0x29;
    *(uint8_t*)0x7fff001fed0a = 0x22;
    *(uint8_t*)0x7fff001fed09 = 0x87;
    *(uint64_t*)0x7fff001fed08 = v4602;

    // 0x140541468: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x28;
    *(uint8_t*)0x7fff001fecfe = 0x33;
    *(uint8_t*)0x7fff001fecfd = 0xd2;
    *(uint8_t*)0x7fff001fecfc = 0xcc;
    *(uint8_t*)0x7fff001fecfb = 0x2e;
    *(uint8_t*)0x7fff001fecfa = 0x50;
    *(uint8_t*)0x7fff001fecf9 = 0x40;
    *(uint64_t*)0x7fff001fecf8 = v4631;

    // 0x140541476: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4650;

    // 0x140541480: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xae;
    *(uint8_t*)0x7fff001fede6 = 0x25;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x38;
    *(uint8_t*)0x7fff001fede3 = 0xdc;
    *(uint8_t*)0x7fff001fede2 = 0x88;
    *(uint8_t*)0x7fff001fede1 = 0xd2;
    *(uint64_t*)0x7fff001fede0 = v4671;

    // 0x14054148c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t442;
    *(uint8_t*)0x7fff001fed3e = t443;
    *(uint8_t*)0x7fff001fed3d = t444;
    *(uint8_t*)0x7fff001fed3c = t445;
    *(uint8_t*)0x7fff001fed3b = t446;
    *(uint8_t*)0x7fff001fed3a = t447;
    *(uint8_t*)0x7fff001fed39 = t448;
    *(uint64_t*)0x7fff001fed38 = v4686;

    // 0x1405414a1: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t449;
    *(uint8_t*)0x7fff001fed2e = t450;
    *(uint8_t*)0x7fff001fed2d = t451;
    *(uint8_t*)0x7fff001fed2c = t452;
    *(uint8_t*)0x7fff001fed2b = t453;
    *(uint8_t*)0x7fff001fed2a = t454;
    *(uint8_t*)0x7fff001fed29 = t455;
    *(uint64_t*)0x7fff001fed28 = v4701;

    // 0x1405414af: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4714;

    // 0x1405414bd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4727;

    // 0x1405414cb: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t456;
    *(uint8_t*)0x7fff001fecee = t457;
    *(uint8_t*)0x7fff001feced = t458;
    *(uint8_t*)0x7fff001fecec = t459;
    *(uint8_t*)0x7fff001feceb = t460;
    *(uint8_t*)0x7fff001fecea = t461;
    *(uint8_t*)0x7fff001fece9 = t462;
    *(uint64_t*)0x7fff001fece8 = v4740;

    // 0x1405414d9: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0xf;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x57;
    *(uint8_t*)0x7fff001fed33 = 0x75;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0x32;
    *(uint64_t*)0x7fff001fed30 = v4753;

    // 0x1405414f2: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v4770;

    // 0x140541570: mov ecx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x14054159b: mov ecx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x1405415c7: mov ecx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1405415f0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t466;
    *(uint8_t*)0x7fff001fed46 = t467;
    *(uint8_t*)0x7fff001fed45 = t468;
    *(uint8_t*)0x7fff001fed44 = t469;
    *(uint8_t*)0x7fff001fed43 = t470;
    *(uint8_t*)0x7fff001fed42 = t471;
    *(uint8_t*)0x7fff001fed41 = t472;
    *(uint64_t*)0x7fff001fed40 = v4863;

    // 0x14054160d: mov ecx, edi
    *(bytes<0>*)<sym> = t473;

    // 0x14054163c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t474;
    *(uint8_t*)0x7fff001feda6 = t475;
    *(uint8_t*)0x7fff001feda5 = t476;
    *(uint8_t*)0x7fff001feda4 = t477;
    *(uint8_t*)0x7fff001feda3 = t478;
    *(uint8_t*)0x7fff001feda2 = t479;
    *(uint8_t*)0x7fff001feda1 = t480;
    *(uint64_t*)0x7fff001feda0 = v5153;

    // 0x14054167d: mov ecx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x14054168c: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x28;
    *(uint8_t*)0x7fff001fecc6 = 0x33;
    *(uint8_t*)0x7fff001fecc5 = 0xd2;
    *(uint8_t*)0x7fff001fecc4 = 0xcc;
    *(uint8_t*)0x7fff001fecc3 = 0x2e;
    *(uint8_t*)0x7fff001fecc2 = 0x50;
    *(uint8_t*)0x7fff001fecc1 = 0x40;
    *(uint128_t*)0x7fff001fecc0 = 0x2833d2cc2e5040e6;

    // 0x1405416a6: cmp r12, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1405416b1: and eax, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x1405416b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t484;
    *(uint8_t*)0x7fff001fedf6 = t485;
    *(uint8_t*)0x7fff001fedf5 = t486;
    *(uint8_t*)0x7fff001fedf4 = t487;
    *(uint8_t*)0x7fff001fedf3 = t488;
    *(uint8_t*)0x7fff001fedf2 = t489;
    *(uint8_t*)0x7fff001fedf1 = t490;
    *(uint64_t*)0x7fff001fedf0 = v5296;

    // 0x1405416c6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5322;

    // 0x1405416f5: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5376;

    // 0x14054172e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0x32;
    *(uint8_t*)0x7fff001fedad = 0x3f;
    *(uint8_t*)0x7fff001fedac = 0x92;
    *(uint8_t*)0x7fff001fedab = 0xd2;
    *(uint8_t*)0x7fff001fedaa = 0x4b;
    *(uint8_t*)0x7fff001feda9 = 0x27;
    *(uint64_t*)0x7fff001feda8 = v5449;

    // 0x140541777: mov ecx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x14054178a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t492;
    *(uint8_t*)0x7fff001fedb6 = t493;
    *(uint8_t*)0x7fff001fedb5 = t494;
    *(uint8_t*)0x7fff001fedb4 = t495;
    *(uint8_t*)0x7fff001fedb3 = t496;
    *(uint8_t*)0x7fff001fedb2 = t497;
    *(uint8_t*)0x7fff001fedb1 = t498;
    *(uint64_t*)0x7fff001fedb0 = v5563;

    // 0x1405417a4: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5591;

    // 0x140541802: mov ecx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x140541851: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t504;
    *(uint8_t*)0x7fff001fee1a = t505;
    *(uint8_t*)0x7fff001fee19 = t506;
    *(uint64_t*)0x7fff001fee18 = v5801;

    // 0x1405418ba: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5941;

    // 0x1405418c5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v5963;

    // 0x140541902: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6035;

    // 0x14054196a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541971: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x1405419c5: cmp qword ptr [rbp - 0x60], r14
    *(bytes<0>*)<sym> = v6035;

    // 0x1405419cc: cmp r15, r14
    *(bytes<0>*)<sym> = v6090;

    // 0x1405419df: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x1405419fe: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a0c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a47: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x140541a5d: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a6a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140541a77: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v6674;

    // 0x140541a7f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v6687;

    // 0x140541b1a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v6892;

    // 0x140541b83: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t535;
    *(uint8_t*)0x7fff001feece = t536;
    *(uint8_t*)0x7fff001feecd = t537;
    *(uint8_t*)0x7fff001feecc = t538;
    *(uint8_t*)0x7fff001feecb = t539;
    *(uint8_t*)0x7fff001feeca = t540;
    *(uint8_t*)0x7fff001feec9 = t541;
    *(uint64_t*)0x7fff001feec8 = v7024;

    // 0x140541bfa: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7143;

    // 0x140541c1a: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t542;
    *(uint8_t*)0x7fff001fef46 = t543;
    *(uint8_t*)0x7fff001fef45 = t544;
    *(uint8_t*)0x7fff001fef44 = t545;
    *(uint8_t*)0x7fff001fef43 = t546;
    *(uint8_t*)0x7fff001fef42 = t547;
    *(uint8_t*)0x7fff001fef41 = t548;
    *(uint64_t*)0x7fff001fef40 = v7178;

    // 0x140541c51: movzx eax, sil
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x140541c66: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v7263;

    // 0x140541c75: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7282;

    // 0x140541caf: mov edi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t441;

    // 0x140541cf2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t558;
    *(uint8_t*)0x7fff001fefae = t559;
    *(uint8_t*)0x7fff001fefad = t560;
    *(uint8_t*)0x7fff001fefac = t561;
    *(uint8_t*)0x7fff001fefab = t562;
    *(uint8_t*)0x7fff001fefaa = t563;
    *(uint8_t*)0x7fff001fefa9 = t564;
    *(uint64_t*)0x7fff001fefa8 = v7414;

    // 0x140541cfa: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t565;
    *(uint8_t*)0x7fff001fefa6 = t566;
    *(uint8_t*)0x7fff001fefa5 = t567;
    *(uint8_t*)0x7fff001fefa4 = t568;
    *(uint8_t*)0x7fff001fefa3 = t569;
    *(uint8_t*)0x7fff001fefa2 = t570;
    *(uint8_t*)0x7fff001fefa1 = t571;
    *(uint64_t*)0x7fff001fefa0 = v7406;

    // 0x140541dbb: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v7677;

    // 0x140541e31: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t579;
    *(uint8_t*)0x7fff001fefde = t580;
    *(uint8_t*)0x7fff001fefdd = t581;
    *(uint8_t*)0x7fff001fefdc = t582;
    *(uint8_t*)0x7fff001fefdb = t583;
    *(uint8_t*)0x7fff001fefda = t584;
    *(uint8_t*)0x7fff001fefd9 = t585;
    *(uint64_t*)0x7fff001fefd8 = v7806;

    // 0x1403fda5d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1403fda62;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t586;

    // 0x1403fda6a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1403fda6e;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t587;
    *(uint8_t*)0x7fff001feff6 = t588;
    *(uint8_t*)0x7fff001feff5 = t589;
    *(uint8_t*)0x7fff001feff4 = t590;
    *(uint8_t*)0x7fff001feff3 = t591;
    *(uint8_t*)0x7fff001feff2 = t592;
    *(uint8_t*)0x7fff001feff1 = t593;
    *(uint64_t*)0x7fff001feff0 = v8051;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t594;
    *(uint8_t*)0x7fff001fefee = t595;
    *(uint8_t*)0x7fff001fefed = t596;
    *(uint8_t*)0x7fff001fefec = t597;
    *(uint8_t*)0x7fff001fefeb = t598;
    *(uint8_t*)0x7fff001fefea = t599;
    *(uint8_t*)0x7fff001fefe9 = t600;
    *(uint64_t*)0x7fff001fefe8 = v8081;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v8067;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t608;
    *(uint8_t*)0x7fff001fefae = t609;
    *(uint8_t*)0x7fff001fefad = t610;
    *(uint8_t*)0x7fff001fefac = t611;
    *(uint8_t*)0x7fff001fefab = t612;
    *(uint8_t*)0x7fff001fefaa = t613;
    *(uint8_t*)0x7fff001fefa9 = t614;
    *(uint64_t*)0x7fff001fefa8 = v8043;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t615;
    *(uint8_t*)0x7fff001fefa6 = t616;
    *(uint8_t*)0x7fff001fefa5 = t617;
    *(uint8_t*)0x7fff001fefa4 = t618;
    *(uint8_t*)0x7fff001fefa3 = t619;
    *(uint8_t*)0x7fff001fefa2 = t620;
    *(uint8_t*)0x7fff001fefa1 = t621;
    *(uint64_t*)0x7fff001fefa0 = v8065;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v8041;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8197;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t622;
    *(uint8_t*)0x7fff001fef8e = t623;
    *(uint8_t*)0x7fff001fef8d = t624;
    *(uint8_t*)0x7fff001fef8c = t625;
    *(uint8_t*)0x7fff001fef8b = t626;
    *(uint8_t*)0x7fff001fef8a = t627;
    *(uint8_t*)0x7fff001fef89 = t628;
    *(uint64_t*)0x7fff001fef88 = v8083;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t629;
    *(uint8_t*)0x7fff001fef86 = t630;
    *(uint8_t*)0x7fff001fef85 = t631;
    *(uint8_t*)0x7fff001fef84 = t632;
    *(uint8_t*)0x7fff001fef83 = t633;
    *(uint8_t*)0x7fff001fef82 = t634;
    *(uint8_t*)0x7fff001fef81 = t635;
    *(uint64_t*)0x7fff001fef80 = v8073;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t594;
    *(uint8_t*)0x7fff001fef7e = t595;
    *(uint8_t*)0x7fff001fef7d = t596;
    *(uint8_t*)0x7fff001fef7c = t597;
    *(uint8_t*)0x7fff001fef7b = t598;
    *(uint8_t*)0x7fff001fef7a = t599;
    *(uint8_t*)0x7fff001fef79 = t600;
    *(uint64_t*)0x7fff001fef78 = v8195;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t636;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t638;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t639;
    *(uint8_t*)0x7fff001fef16 = t640;
    *(uint8_t*)0x7fff001fef15 = t641;
    *(uint8_t*)0x7fff001fef14 = t642;
    *(uint8_t*)0x7fff001fef13 = t643;
    *(uint8_t*)0x7fff001fef12 = t644;
    *(uint8_t*)0x7fff001fef11 = t645;
    *(uint64_t*)0x7fff001fef10 = v8414;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t646;
    *(uint8_t*)0x7fff001fef0e = t647;
    *(uint8_t*)0x7fff001fef0d = t648;
    *(uint8_t*)0x7fff001fef0c = t649;
    *(uint8_t*)0x7fff001fef0b = t650;
    *(uint8_t*)0x7fff001fef0a = t651;
    *(uint8_t*)0x7fff001fef09 = t652;
    *(uint64_t*)0x7fff001fef08 = v8353;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t622;
    *(uint8_t*)0x7fff001fef06 = t623;
    *(uint8_t*)0x7fff001fef05 = t624;
    *(uint8_t*)0x7fff001fef04 = t625;
    *(uint8_t*)0x7fff001fef03 = t626;
    *(uint8_t*)0x7fff001fef02 = t627;
    *(uint8_t*)0x7fff001fef01 = t628;
    *(uint64_t*)0x7fff001fef00 = v8083;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t653;
    *(uint8_t*)0x7fff001feefe = t654;
    *(uint8_t*)0x7fff001feefd = t655;
    *(uint8_t*)0x7fff001feefc = t656;
    *(uint8_t*)0x7fff001feefb = t657;
    *(uint8_t*)0x7fff001feefa = t658;
    *(uint8_t*)0x7fff001feef9 = t659;
    *(uint64_t*)0x7fff001feef8 = v8425;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t660;
    *(uint8_t*)0x7fff001feec6 = t661;
    *(uint8_t*)0x7fff001feec5 = t662;
    *(uint8_t*)0x7fff001feec4 = t663;
    *(uint8_t*)0x7fff001feec3 = t664;
    *(uint8_t*)0x7fff001feec2 = t665;
    *(uint8_t*)0x7fff001feec1 = t666;
    *(uint64_t*)0x7fff001feec0 = v8606;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8643;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t667;
    *(uint8_t*)0x7fff001feeb6 = t668;
    *(uint8_t*)0x7fff001feeb5 = t669;
    *(uint8_t*)0x7fff001feeb4 = t670;
    *(uint8_t*)0x7fff001feeb3 = t671;
    *(uint8_t*)0x7fff001feeb2 = t672;
    *(uint8_t*)0x7fff001feeb1 = t673;
    *(uint64_t*)0x7fff001feeb0 = v8656;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t674;
```

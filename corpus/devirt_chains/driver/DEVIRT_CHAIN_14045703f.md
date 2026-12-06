# Devirtualized pseudocode — chain driver_14045703f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045703f` |
| seed | `0xfd0ab54cdb423e6e` |
| insns_emulated | `1260` |
| expected_insns | `1044` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 1437 |
| stmts after lifting | 2562 |
| constant-only writes before fold | 1405 |
| constant-only writes after fold  | 1405 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 840 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3532 * v3519)
    t2 = (v3540 ^ v3538)
    t3 = (v3542 * v3538)
    t4 = (v3553 >> 0x3c)
    t5 = (v3579 >> 0x10)
    t6 = zext<?>(v3590)
    t7 = (v3583 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
    t8 = (v3593 ^ v3549)
    t9 = (v3611 * v3538)
   t10 = (v3624 ^ v3622)
   t11 = (v3626 * v3622)
   t12 = (v3637 >> 0x3c)
   t13 = (v3646 >> 0x10)
   t14 = zext<?>(v3657)
   t15 = (v3650 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t16 = (v3660 ^ v3633)
   t17 = (v3667 * v3622)
   t18 = (v3680 ^ v3678)
   t19 = (v3695 * v3678)
   t20 = (v3706 >> 0x3c)
   t21 = (v3715 >> 0x10)
   t22 = zext<?>(v3730)
   t23 = (v3723 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t24 = (v3733 ^ v3702)
   t25 = (v3682 ^ v3747)
   t26 = (v3749 * v3747)
   t27 = (v3760 >> 0x3c)
   t28 = (v3780 >> 0x10)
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
   t41 = concat(0xb89346, ((v3967 == 1) ? 0x1 : 0x0))
   t42 = (v3982 ^ v3980)
   t43 = (v3986 * v3980)
   t44 = (v3997 >> 0x3c)
   t45 = (v4025 >> 0x4)
   t46 = zext<?>(v4036)
   t47 = (v4029 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t48 = (v4039 ^ v3993)
   t49 = (v4068 * v3980)
   t50 = (v4081 ^ v4079)
   t51 = (v4083 * v4079)
   t52 = (v4094 >> 0x3c)
   t53 = (v4103 >> 0x4)
   t54 = zext<?>(v4116)
   t55 = (v4109 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t56 = (v4119 ^ v4090)
   t57 = (v4126 * v4079)
   t58 = (v4075 ^ v4133)
   t59 = concat(0x0, ((v4168 == 1) ? 0x1 : 0x0))
   t60 = (v4187 ^ v4185)
   t61 = (v4200 * v4185)
   t62 = (v4211 >> 0x3c)
   t63 = (v4220 >> 0x4)
   t64 = zext<?>(v4237)
   t65 = (v4230 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t66 = (v4240 ^ v4207)
   t67 = (v4247 * v4185)
   t68 = (v4254 ^ v4133)
   t69 = concat(0xb89346, ((v4273 == 1) ? 0x1 : 0x0))
   t70 = (v4283 ^ v4281)
   t71 = (v4285 * v4281)
   t72 = (v4296 >> 0x3c)
   t73 = (v4305 >> 0x4)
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
   t86 = (v4904 >> 0x20)
   t87 = zext<?>(v4915)
   t88 = (v4908 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
   t89 = (v4918 ^ v4874)
   t90 = (v4934 ^ v4932)
   t91 = (v4936 * v4932)
   t92 = (v4947 >> 0x3c)
   t93 = (v4956 >> 0x20)
   t94 = zext<?>(v4967)
   t95 = (v4960 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t96 = (v4925 * v4861)
   t97 = (v4983 ^ v4981)
   t98 = (v4985 * v4981)
   t99 = (v4996 >> 0x3c)
  t100 = (v5005 >> 0x20)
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
  t111 = (v5094 >> 0x20)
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
  t126 = (v5221 >> 0x20)
  t127 = zext<?>(v5232)
  t128 = (v5225 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t129 = (v5235 ^ v5208)
  t130 = (v5263 * v5197)
  t131 = (v5270 ^ v4977)
  t132 = concat(0x0, ((v5289 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5295)
  t134 = (v5173 * v5296)
  t135 = (v5340 - v5314)
  t136 = (v5475 - v5467)
  t137 = (v5485 + v5477)
  t138 = (v5501 ^ v5499)
  t139 = (v5503 * v5499)
  t140 = (v5514 >> 0x3c)
  t141 = (v5523 >> 0x10)
  t142 = zext<?>(v5534)
  t143 = (v5527 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t144 = (v5537 ^ v5510)
  t145 = (v5552 * v5499)
  t146 = (v5559 ^ v3674)
  t147 = (v5581 - v5544)
  t148 = (v5608 - v5544)
  t149 = (v5626 + v5618)
  t150 = (v5652 - v5644)
  t151 = (v5664 ^ v5662)
  t152 = (v5666 * v5662)
  t153 = (v5677 >> 0x3c)
  t154 = concat(extract<63:8>(v5535), 0x84)
  t155 = (v5686 >> 0x4)
  t156 = zext<?>(v5697)
  t157 = (v5690 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t158 = (v5700 ^ v5673)
  t159 = (v5711 * v5662)
  t160 = (v5718 ^ v4133)
  t161 = (v5722 - v5544)
  t162 = (v5761 + v5753)
  t163 = (v5644 + v4671)
  t164 = (v5791 + v5783)
  t165 = (v4684 - v5824)
  t166 = (v5831 + v5839)
  t167 = (v5849 * v5841)
  t168 = (v5855 - v5851)
  t169 = (v5857 - v5824)
  t170 = (v5865 + v5839)
  t171 = (v5885 - v5851)
  t172 = (v5851 + v5824)
  t173 = (v5917 + v5909)
  t174 = concat(extract<63:8>(v6687), 0x0)
  t175 = (v6748 * v6750)
  t176 = (v6756 * v6750)
  t177 = (v6750 - v6728)
  t178 = (v6741 * v6762)
  t179 = (v6728 + v6770)
  t180 = (v6752 - v6774)
  t181 = (v6762 - v6794)
  t182 = (v6758 - v6774)
  t183 = (v6938 + v6930)
  t184 = (v6948 * v6940)
  t185 = (v6958 - v6950)
  t186 = (v6940 - v6950)
  t187 = (v6950 + v7000)
  t188 = (v7164 - v7162)
  t189 = (v7197 * v3519)
  t190 = concat(0x0, ((v3887 == 0) ? 0x1 : 0x0))
  t191 = concat(0x0, (((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v7162), 0x1)
  t193 = concat(0xeaa715f35a6379, ((v3900 == 0) ? 0x1 : 0x0))
  t194 = concat(0xeaa715f35a6379, (((v3900 == 0) ? 0x1 : 0x0) | 0x1))
  t195 = concat(0x0, ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1)))
  t196 = concat(0xeaa715f35a6379, (0x75 & ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1))))
  t197 = zext<?>(v7247)
  t198 = (v7199 * v7252)
  t199 = (v7259 + v3534)
  t200 = zext<?>(v7335)
  t201 = concat(extract<63:8>(v7336), (((v4378 == 1) ? 0x1 : 0x0) & ((v4273 == 1) ? 0x1 : 0x0)))
  t202 = (v7327 * v7383)
  t203 = (v7383 * v7319)
  t204 = extract<127:64>((zext<?>(v7383) * 0x91927f86bc2bf750))
  t205 = (v7395 | v7390)
  t206 = (v7394 + v4631)
  t207 = (v7399 + zext<?>(v7408))
  t208 = (v7453 * v7455)
  t209 = (v7461 * v7455)
  t210 = (v7455 - v6920)
  t211 = (v7467 + v7483)
  t212 = (v7485 * v6735)
  t213 = (v7475 - v7487)
  t214 = (v7499 + v7491)
  t215 = (v7457 + v6930)
  t216 = (v7515 - v7487)
  t217 = (v7467 - v7545)
  t218 = (v7555 + v7483)
  t219 = (v7463 + v6930)
  t220 = (v7571 - v7487)
  t221 = (v7000 + v7545)
  t222 = (v7698 - v7696)
  t223 = (v7708 + v7700)
  t224 = (v7730 - v7722)
  t225 = (v7746 - v7722)
  t226 = (v7766 + v7764)
  t227 = (v7722 + v4671)
  t228 = (v7792 + v7784)
  t229 = (v7825 * v6735)
  t230 = (v7831 * v6735)
  t231 = (v7837 + v7833)
  t232 = (v7859 + v7851)
  t233 = (v7881 + v7873)
  t234 = (v7903 + v7895)
  t235 = (v7925 + v7917)
  t236 = (v7827 + v2809)
  t237 = (v7987 + v7979)
  t238 = (v7989 + v5801)
  t239 = zext<?>(v8085)
  t240 = (v8174 * v8172)
  t241 = (v8180 >> 0x20)
  t242 = (v8189 >> 0x3c)
  t243 = (v8182 >> (zext<64>(extract<7:0>(v8191)) & 0x3f))
  t244 = (v8198 ^ v8176)
  t245 = (v8205 * v8172)
  t246 = (v8212 ^ v8168)
  t247 = (v8236 * v8216)
  t248 = (v8242 ^ v8168)
  t249 = (v8244 ^ v8238)
  t250 = (v8216 * v8170)
  t251 = (v8262 - v8258)
  t252 = (v8394 * v8392)
  t253 = (v8400 >> 0x20)
  t254 = (v8409 >> 0x3c)
  t255 = (v8402 >> (zext<64>(extract<7:0>(v8411)) & 0x3f))
  t256 = (v8418 ^ v8396)
  t257 = (v8427 * v8392)
  t258 = (v8434 ^ v8390)
  t259 = (v8425 * v8438)
  t260 = -(v8445)
  t261 = zext<?>(v8461)
  t262 = zext<?>(v8468)
  t263 = (v8485 * v8438)
  t264 = -(v8487)
  t265 = (v8503 * v8438)
  t266 = -(v8505)
  t267 = (v8521 * v8438)
  t268 = (v8527 ^ v8390)
  t269 = (v8529 ^ v8523)
  t270 = (v8559 * v8438)
  t271 = (v8565 - v8561)
  t272 = (v8649 * v8647)
  t273 = (v8655 >> 0x20)
  t274 = (v8664 >> 0x3c)
  t275 = (v8657 >> (zext<64>(extract<7:0>(v8666)) & 0x3f))
  t276 = (v8673 ^ v8651)
  t277 = (v8682 * v8647)
  t278 = (v8689 ^ v8643)
  t279 = (v8714 * v8693)
  t280 = -(v8716)
  t281 = (v8732 * v8693)
  t282 = (v8738 ^ v8643)
  t283 = (v8740 ^ v8734)
  t284 = (v8754 * v8693)
  t285 = (v8760 - v8756)
  t286 = (v8826 * v8824)
  t287 = (v8832 >> 0x20)
  t288 = (v8841 >> 0x3c)
  t289 = (v8834 >> (zext<64>(extract<7:0>(v8843)) & 0x3f))
  t290 = (v8850 ^ v8828)
  t291 = (v8857 * v8824)
  t292 = (v8864 ^ v8822)
  t293 = (v8875 * v8868)
  t294 = (v8881 ^ v8877)
  t295 = (v8890 * v8868)
  t296 = (v8896 ^ v8892)
  t297 = (v8905 * v8868)
  t298 = (v8911 ^ v8907)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v3519)
  t384 = extract<55:48>(v3519)
  t385 = extract<47:40>(v3519)
  t386 = extract<39:32>(v3519)
  t387 = extract<31:24>(v3519)
  t388 = extract<23:16>(v3519)
  t389 = extract<15:8>(v3519)
  t390 = extract<31:0>(v3555)
  t391 = extract<31:0>(v3639)
  t392 = extract<63:56>(v3534)
  t393 = extract<55:48>(v3534)
  t394 = extract<47:40>(v3534)
  t395 = extract<39:32>(v3534)
  t396 = extract<31:24>(v3534)
  t397 = extract<23:16>(v3534)
  t398 = extract<15:8>(v3534)
  t399 = extract<31:0>(v3708)
  t400 = extract<31:0>(v3762)
  t401 = extract<63:56>(v3674)
  t402 = extract<55:48>(v3674)
  t403 = extract<47:40>(v3674)
  t404 = extract<39:32>(v3674)
  t405 = extract<31:24>(v3674)
  t406 = extract<23:16>(v3674)
  t407 = extract<15:8>(v3674)
  t408 = (v3848 - v3855)
  t409 = ((v3870 == 0) ? 0x1 : 0x0)
  t410 = ((v3887 == 0) ? 0x1 : 0x0)
  t411 = ((v3900 == 0) ? 0x1 : 0x0)
  t412 = extract<31:0>(v3999)
  t413 = extract<31:0>(v4096)
  t414 = (v4146 - v4153)
  t415 = extract<63:56>(v3984)
  t416 = extract<55:48>(v3984)
  t417 = extract<47:40>(v3984)
  t418 = extract<39:32>(v3984)
  t419 = extract<31:24>(v3984)
  t420 = extract<23:16>(v3984)
  t421 = extract<15:8>(v3984)
  t422 = extract<31:0>(v4213)
  t423 = (v4258 - v4265)
  t424 = ((v4273 == 1) ? 0x1 : 0x0)
  t425 = extract<31:0>(v4298)
  t426 = extract<31:0>(v4172)
  t427 = (v4356 - v4363)
  t428 = ((v4378 == 1) ? 0x1 : 0x0)
  t429 = extract<31:0>(v4380)
  t430 = extract<63:56>(v4686)
  t431 = extract<55:48>(v4686)
  t432 = extract<47:40>(v4686)
  t433 = extract<39:32>(v4686)
  t434 = extract<31:24>(v4686)
  t435 = extract<23:16>(v4686)
  t436 = extract<15:8>(v4686)
  t437 = extract<63:56>(v4701)
  t438 = extract<55:48>(v4701)
  t439 = extract<47:40>(v4701)
  t440 = extract<39:32>(v4701)
  t441 = extract<31:24>(v4701)
  t442 = extract<23:16>(v4701)
  t443 = extract<15:8>(v4701)
  t444 = extract<63:56>(v4740)
  t445 = extract<55:48>(v4740)
  t446 = extract<47:40>(v4740)
  t447 = extract<39:32>(v4740)
  t448 = extract<31:24>(v4740)
  t449 = extract<23:16>(v4740)
  t450 = extract<15:8>(v4740)
  t451 = extract<31:0>(v4880)
  t452 = extract<31:0>(v4949)
  t453 = extract<31:0>(v4998)
  t454 = extract<63:56>(v4863)
  t455 = extract<55:48>(v4863)
  t456 = extract<47:40>(v4863)
  t457 = extract<39:32>(v4863)
  t458 = extract<31:24>(v4863)
  t459 = extract<23:16>(v4863)
  t460 = extract<15:8>(v4863)
  t461 = extract<31:0>(v5087)
  t462 = extract<63:56>(v5153)
  t463 = extract<55:48>(v5153)
  t464 = extract<47:40>(v5153)
  t465 = extract<39:32>(v5153)
  t466 = extract<31:24>(v5153)
  t467 = extract<23:16>(v5153)
  t468 = extract<15:8>(v5153)
  t469 = extract<31:0>(v5214)
  t470 = (v5274 - v5281)
  t471 = (extract<31:0>(v5293) & extract<31:0>(v5195))
  t472 = extract<63:56>(v5296)
  t473 = extract<55:48>(v5296)
  t474 = extract<47:40>(v5296)
  t475 = extract<39:32>(v5296)
  t476 = extract<31:24>(v5295)
  t477 = extract<23:16>(v5295)
  t478 = extract<15:8>(v5295)
  t479 = extract<31:0>(v5516)
  t480 = extract<63:56>(v5563)
  t481 = extract<55:48>(v5563)
  t482 = extract<47:40>(v5563)
  t483 = extract<39:32>(v5563)
  t484 = extract<31:24>(v5563)
  t485 = extract<23:16>(v5563)
  t486 = extract<15:8>(v5563)
  t487 = extract<31:0>(v5679)
  t488 = extract<63:56>(v5801)
  t489 = extract<55:48>(v5801)
  t490 = extract<47:40>(v5801)
  t491 = extract<39:32>(v5801)
  t492 = extract<31:24>(v5801)
  t493 = extract<23:16>(v5801)
  t494 = extract<15:8>(v5801)
  t495 = extract<63:56>(v5963)
  t496 = extract<55:48>(v5963)
  t497 = extract<47:40>(v5963)
  t498 = extract<39:32>(v5963)
  t499 = extract<31:24>(v5963)
  t500 = extract<23:16>(v5963)
  t501 = extract<15:8>(v5963)
  t502 = extract<63:56>(v6674)
  t503 = extract<55:48>(v6674)
  t504 = extract<47:40>(v6674)
  t505 = extract<39:32>(v6674)
  t506 = extract<31:24>(v6674)
  t507 = extract<23:16>(v6674)
  t508 = extract<15:8>(v6674)
  t509 = extract<63:56>(v6687)
  t510 = extract<55:48>(v6687)
  t511 = extract<47:40>(v6687)
  t512 = extract<39:32>(v6687)
  t513 = extract<31:24>(v6687)
  t514 = extract<23:16>(v6687)
  t515 = extract<15:8>(v6687)
  t516 = extract<63:56>(v6892)
  t517 = extract<55:48>(v6892)
  t518 = extract<47:40>(v6892)
  t519 = extract<39:32>(v6892)
  t520 = extract<31:24>(v6892)
  t521 = extract<23:16>(v6892)
  t522 = extract<15:8>(v6892)
  t523 = extract<63:56>(v7024)
  t524 = extract<55:48>(v7024)
  t525 = extract<47:40>(v7024)
  t526 = extract<39:32>(v7024)
  t527 = extract<31:24>(v7024)
  t528 = extract<23:16>(v7024)
  t529 = extract<15:8>(v7024)
  t530 = extract<63:56>(v7178)
  t531 = extract<55:48>(v7178)
  t532 = extract<47:40>(v7178)
  t533 = extract<39:32>(v7178)
  t534 = extract<31:24>(v7178)
  t535 = extract<23:16>(v7178)
  t536 = extract<15:8>(v7178)
  t537 = (0x75 & ((((v3887 == 0) ? 0x1 : 0x0) | ((v3870 == 0) ? 0x1 : 0x0)) | (((v3900 == 0) ? 0x1 : 0x0) | 0x1)))
  t538 = zext<?>(v7246)
  t539 = extract<63:56>(v7263)
  t540 = extract<55:48>(v7263)
  t541 = extract<47:40>(v7263)
  t542 = extract<39:32>(v7263)
  t543 = extract<31:24>(v7263)
  t544 = extract<23:16>(v7263)
  t545 = extract<15:8>(v7263)
  t546 = extract<63:56>(v7414)
  t547 = extract<55:48>(v7414)
  t548 = extract<47:40>(v7414)
  t549 = extract<39:32>(v7414)
  t550 = extract<31:24>(v7414)
  t551 = extract<23:16>(v7414)
  t552 = extract<15:8>(v7414)
  t553 = extract<63:56>(v7406)
  t554 = extract<55:48>(v7406)
  t555 = extract<47:40>(v7406)
  t556 = extract<39:32>(v7406)
  t557 = extract<31:24>(v7406)
  t558 = extract<23:16>(v7406)
  t559 = extract<15:8>(v7406)
  t560 = extract<63:56>(v7677)
  t561 = extract<55:48>(v7677)
  t562 = extract<47:40>(v7677)
  t563 = extract<39:32>(v7677)
  t564 = extract<31:24>(v7677)
  t565 = extract<23:16>(v7677)
  t566 = extract<15:8>(v7677)
  t567 = extract<63:56>(v7806)
  t568 = extract<55:48>(v7806)
  t569 = extract<47:40>(v7806)
  t570 = extract<39:32>(v7806)
  t571 = extract<31:24>(v7806)
  t572 = extract<23:16>(v7806)
  t573 = extract<15:8>(v7806)
  t574 = concat(v7423, v7424, v7425, v7426, v7427, v7428, v7429, v7430, v7434, v7435, v7436, v7437, v7438, v7439, v7440, v7441)
  t575 = extract<63:56>(v8043)
  t576 = extract<55:48>(v8043)
  t577 = extract<47:40>(v8043)
  t578 = extract<39:32>(v8043)
  t579 = extract<31:24>(v8043)
  t580 = extract<23:16>(v8043)
  t581 = extract<15:8>(v8043)
  t582 = extract<63:56>(v8051)
  t583 = extract<55:48>(v8051)
  t584 = extract<47:40>(v8051)
  t585 = extract<39:32>(v8051)
  t586 = extract<31:24>(v8051)
  t587 = extract<23:16>(v8051)
  t588 = extract<15:8>(v8051)
  t589 = extract<63:56>(v8083)
  t590 = extract<55:48>(v8083)
  t591 = extract<47:40>(v8083)
  t592 = extract<39:32>(v8083)
  t593 = extract<31:24>(v8083)
  t594 = extract<23:16>(v8083)
  t595 = extract<15:8>(v8083)
  t596 = extract<63:56>(v8081)
  t597 = extract<55:48>(v8081)
  t598 = extract<47:40>(v8081)
  t599 = extract<39:32>(v8081)
  t600 = extract<31:24>(v8081)
  t601 = extract<23:16>(v8081)
  t602 = extract<15:8>(v8081)
  t603 = extract<63:56>(v8037)
  t604 = extract<55:48>(v8037)
  t605 = extract<47:40>(v8037)
  t606 = extract<39:32>(v8037)
  t607 = extract<31:24>(v8037)
  t608 = extract<23:16>(v8037)
  t609 = extract<15:8>(v8037)
  t610 = extract<63:56>(v8067)
  t611 = extract<55:48>(v8067)
  t612 = extract<47:40>(v8067)
  t613 = extract<39:32>(v8067)
  t614 = extract<31:24>(v8067)
  t615 = extract<23:16>(v8067)
  t616 = extract<15:8>(v8067)
  t617 = extract<63:56>(v8065)
  t618 = extract<55:48>(v8065)
  t619 = extract<47:40>(v8065)
  t620 = extract<39:32>(v8065)
  t621 = extract<31:24>(v8065)
  t622 = extract<23:16>(v8065)
  t623 = extract<15:8>(v8065)
  t624 = extract<63:56>(v8166)
  t625 = extract<55:48>(v8166)
  t626 = extract<47:40>(v8166)
  t627 = extract<39:32>(v8166)
  t628 = extract<31:24>(v8166)
  t629 = extract<23:16>(v8166)
  t630 = extract<15:8>(v8166)
  t631 = extract<63:56>(v8251)
  t632 = extract<55:48>(v8251)
  t633 = extract<47:40>(v8251)
  t634 = extract<39:32>(v8251)
  t635 = extract<31:24>(v8251)
  t636 = extract<23:16>(v8251)
  t637 = extract<15:8>(v8251)
  t638 = extract<63:56>(v8073)
  t639 = extract<55:48>(v8073)
  t640 = extract<47:40>(v8073)
  t641 = extract<39:32>(v8073)
  t642 = extract<31:24>(v8073)
  t643 = extract<23:16>(v8073)
  t644 = extract<15:8>(v8073)
  t645 = extract<63:56>(v8258)
  t646 = extract<55:48>(v8258)
  t647 = extract<47:40>(v8258)
  t648 = extract<39:32>(v8258)
  t649 = extract<31:24>(v8258)
  t650 = extract<23:16>(v8258)
  t651 = extract<15:8>(v8258)
  t652 = (extract<31:0>(v8438) * 0xcdddc476)
  t653 = (v8461 ^ 0xffffffff)
  t654 = (v8468 - 0xe2eaae55)
  t655 = extract<63:56>(v8451)
  t656 = extract<55:48>(v8451)
  t657 = extract<47:40>(v8451)
  t658 = extract<39:32>(v8451)
  t659 = extract<31:24>(v8451)
  t660 = extract<23:16>(v8451)
  t661 = extract<15:8>(v8451)
  t662 = extract<63:56>(v8390)
  t663 = extract<55:48>(v8390)
  t664 = extract<47:40>(v8390)
  t665 = extract<39:32>(v8390)
  t666 = extract<31:24>(v8390)
  t667 = extract<23:16>(v8390)
  t668 = extract<15:8>(v8390)
  t669 = extract<63:56>(v8462)
  t670 = extract<55:48>(v8462)
  t671 = extract<47:40>(v8462)
  t672 = extract<39:32>(v8462)
  t673 = extract<31:24>(v8461)
  t674 = extract<23:16>(v8461)
  t675 = extract<15:8>(v8461)
  t676 = extract<63:56>(v8643)
  t677 = extract<55:48>(v8643)
  t678 = extract<47:40>(v8643)
  t679 = extract<39:32>(v8643)
  t680 = extract<31:24>(v8643)
  t681 = extract<23:16>(v8643)
  t682 = extract<15:8>(v8643)
  t683 = extract<63:56>(v8693)
  t684 = extract<55:48>(v8693)
  t685 = extract<47:40>(v8693)
  t686 = extract<39:32>(v8693)
  t687 = extract<31:24>(v8693)
  t688 = extract<23:16>(v8693)
  t689 = extract<15:8>(v8693)
  t690 = (v8898 & v8883)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14013116f: mov rax, qword ptr [r12]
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

    // 0x140540ec9: mov r10, r8
    r10 = v2868;

    // 0x140540f14: sub rcx, rax
    rcx = v2990;

    // 0x140540f2b: add r11, rax
    r11 = v3020;

    // 0x140540f2e: add r11, rdx
    r11 = v3028;

    // 0x140540f73: add rcx, rdx
    rcx = v3105;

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
    rdi = v5314;

    // 0x140541738: mov rax, r9
    rax = v5449;

    // 0x14054173b: sub rax, rdi
    rax = t136;

    // 0x140541748: add rdx, rax
    rdx = t137;

    // 0x140541759: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3534;

    // 0x140541760: xor r8, rsi
    r8 = t138;

    // 0x140541763: imul r8, rsi
    r8 = t139;

    // 0x140541767: mov rax, r8
    rax = v5510;

    // 0x14054176a: shr rax, 0x3c
    rax = t140;

    // 0x14054176e: mov r9, r8
    r9 = v5510;

    // 0x140541774: shr r9, cl
    r9 = t141;

    // 0x140541777: mov ecx, eax
    rcx = t142;

    // 0x140541779: shr r9, cl
    r9 = t143;

    // 0x14054177c: add rdx, rdi
    rdx = v5467;

    // 0x14054177f: xor r9, r8
    r9 = t144;

    // 0x140541782: imul r9, rsi
    r9 = t145;

    // 0x140541786: xor r9, qword ptr [rbp - 0x68]
    r9 = t146;

    // 0x140541798: sub rdi, rdx
    rdi = t147;

    // 0x1405417a8: mov rax, r9
    rax = v5563;

    // 0x1405417ab: sub rax, rdx
    rax = t148;

    // 0x1405417ae: sub rax, rdi
    rax = v5610;

    // 0x1405417bb: add r11, rax
    r11 = t149;

    // 0x1405417be: mov r14, qword ptr [rbp - 0x20]
    r14 = v4048;

    // 0x1405417ca: add rsi, rdx
    rsi = v5544;

    // 0x1405417d7: sub r10, rsi
    r10 = t150;

    // 0x1405417e4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3984;

    // 0x1405417eb: xor r8, r9
    r8 = t151;

    // 0x1405417ee: imul r8, r9
    r8 = t152;

    // 0x1405417f2: mov rax, r8
    rax = v5673;

    // 0x1405417f5: shr rax, 0x3c
    rax = t153;

    // 0x1405417f9: mov rbx, r8
    rbx = v5673;

    // 0x1405417fc: mov cl, byte ptr [rbp - 2]
    rcx = t154;

    // 0x1405417ff: shr rbx, cl
    rbx = t155;

    // 0x140541802: mov ecx, eax
    rcx = t156;

    // 0x140541804: shr rbx, cl
    rbx = t157;

    // 0x14054180f: xor rbx, r8
    rbx = t158;

    // 0x140541812: imul rbx, r9
    rbx = t159;

    // 0x140541816: xor rbx, r15
    rbx = t160;

    // 0x140541819: sub rbx, rdx
    rbx = t161;

    // 0x14054181c: sub rbx, rdi
    rbx = v5729;

    // 0x14054181f: sub rbx, r11
    rbx = v5737;

    // 0x140541822: sub rbx, r10
    rbx = v5745;

    // 0x14054182f: add rax, rbx
    rax = t162;

    // 0x14054183a: add rsi, qword ptr [rbp - 0x50]
    rsi = t163;

    // 0x14054183e: add rsi, r10
    rsi = v5775;

    // 0x14054184b: add rcx, rsi
    rcx = t164;

    // 0x14054184e: add rcx, rax
    rcx = v5793;

    // 0x14054185f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3141;

    // 0x140541866: sub r13, rax
    r13 = t165;

    // 0x140541873: add r13, rcx
    r13 = t166;

    // 0x140541876: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5296;

    // 0x14054187a: imul rdx, r13
    rdx = t167;

    // 0x14054187e: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3519;

    // 0x140541885: sub rsi, rdx
    rsi = t168;

    // 0x140541888: sub rsi, rax
    rsi = t169;

    // 0x14054188b: add rsi, rcx
    rsi = t170;

    // 0x140541893: sub r13, rsi
    r13 = v5841;

    // 0x140541896: sub r13, rdx
    r13 = t171;

    // 0x140541899: add rdx, rax
    rdx = t172;

    // 0x14054189c: add rdx, rsi
    rdx = v5901;

    // 0x1405418a9: add rax, rdx
    rax = t173;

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
    rdx = t174;

    // 0x140541a87: or dl, cl
    rdx = t174;

    // 0x140541a89: xor dl, sil
    rdx = t174;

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
    rcx = v6737;

    // 0x140541ab3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4686;

    // 0x140541aba: imul rsi, rdx
    rsi = t175;

    // 0x140541ac8: imul rdi, rdx
    rdi = t176;

    // 0x140541acc: sub rdx, rax
    rdx = t177;

    // 0x140541acf: imul rcx, rdx
    rcx = t178;

    // 0x140541ad3: add rax, rcx
    rax = t179;

    // 0x140541ad6: sub rsi, rax
    rsi = t180;

    // 0x140541ade: add rcx, rsi
    rcx = v6770;

    // 0x140541ae1: sub rdx, rcx
    rdx = t181;

    // 0x140541ae4: sub rdi, rax
    rdi = t182;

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
    rdx = t183;

    // 0x140541b4b: mov rax, rbx
    rax = v6735;

    // 0x140541b4e: imul rax, rdx
    rax = t184;

    // 0x140541b52: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2822;

    // 0x140541b58: add rcx, r11
    rcx = v6930;

    // 0x140541b5b: sub rcx, rax
    rcx = t185;

    // 0x140541b62: sub rdx, rax
    rdx = t186;

    // 0x140541b65: sub rdx, rcx
    rdx = v6978;

    // 0x140541b7a: add rax, r8
    rax = t187;

    // 0x140541b7d: add rax, rcx
    rax = v7008;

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
    rcx = t188;

    // 0x140541c17: add rcx, rax
    rcx = v7162;

    // 0x140541c2c: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t189;

    // 0x140541c34: mov dl, byte ptr [rbp - 5]
    rdx = t190;

    // 0x140541c37: or dl, byte ptr [rbp - 6]
    rdx = t191;

    // 0x140541c3a: mov al, byte ptr [rbp - 1]
    rax = t192;

    // 0x140541c3d: mov sil, byte ptr [rbp - 4]
    rsi = t193;

    // 0x140541c41: or sil, al
    rsi = t194;

    // 0x140541c44: or dl, sil
    rdx = t195;

    // 0x140541c4e: and sil, dl
    rsi = t196;

    // 0x140541c51: movzx eax, sil
    rax = t197;

    // 0x140541c55: mov rdx, rax
    rdx = v7248;

    // 0x140541c58: or rdx, r13
    rdx = v7250;

    // 0x140541c5b: imul rcx, rdx
    rcx = t198;

    // 0x140541c5f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t199;

    // 0x140541c6e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4585;

    // 0x140541c7d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4727;

    // 0x140541c95: mov r9, qword ptr [rbp - 0x120]
    r9 = v4714;

    // 0x140541caf: mov edi, dword ptr [rbp - 0x94]
    rdi = t200;

    // 0x140541cb5: and dil, byte ptr [rbp - 3]
    rdi = t201;

    // 0x140541cb9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3141;

    // 0x140541ccc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4170;

    // 0x140541cd7: or rax, rdi
    rax = v7248;

    // 0x140541cda: imul r9, rax
    r9 = t202;

    // 0x140541cde: mul rcx
    rax = t203;
    rdx = t204;

    // 0x140541ce1: or rdx, r9
    rdx = t205;

    // 0x140541ce4: add rax, qword ptr [rbp - 0x138]
    rax = t206;

    // 0x140541ceb: adc rdx, qword ptr [rbp - 0x140]
    rdx = t207;

    // 0x140541d19: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4740;

    // 0x140541d20: imul rax, rcx
    rax = t208;

    // 0x140541d2e: imul rdx, rcx
    rdx = t209;

    // 0x140541d32: sub rcx, r15
    rcx = t210;

    // 0x140541d42: lea rdi, [rcx + r10]
    rdi = t211;

    // 0x140541d46: imul rdi, rbx
    rdi = t212;

    // 0x140541d4a: sub rsi, rdi
    rsi = t213;

    // 0x140541d57: add r9, rsi
    r9 = t214;

    // 0x140541d5a: mov r14, qword ptr [rbp - 0x28]
    r14 = v5322;

    // 0x140541d62: add rax, r11
    rax = t215;

    // 0x140541d65: sub rax, rdi
    rax = t216;

    // 0x140541d68: sub rax, r9
    rax = v7523;

    // 0x140541d6b: mov r15, qword ptr [rbp - 0x30]
    r15 = v5376;

    // 0x140541d73: lea rsi, [rdi + r9]
    rsi = v7487;

    // 0x140541d77: sub rcx, rsi
    rcx = t217;

    // 0x140541d7a: sub rcx, rax
    rcx = v7547;

    // 0x140541d7d: add rcx, r10
    rcx = t218;

    // 0x140541d80: add rdx, r11
    rdx = t219;

    // 0x140541d83: sub rdx, rdi
    rdx = t220;

    // 0x140541d86: sub rdx, r9
    rdx = v7579;

    // 0x140541d89: add r8, rsi
    r8 = t221;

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
    rdx = t222;

    // 0x140541dde: add rax, rdx
    rax = t223;

    // 0x140541de5: add rax, rcx
    rax = v7696;

    // 0x140541df2: sub rcx, rax
    rcx = t224;

    // 0x140541df9: mov r8, rdi
    r8 = v7621;

    // 0x140541dfc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5563;

    // 0x140541e00: sub rdx, rax
    rdx = t225;

    // 0x140541e03: sub rdx, rcx
    rdx = v7748;

    // 0x140541e06: mov rdi, rdx
    rdi = v7756;

    // 0x140541e13: add rdx, rdi
    rdx = t226;

    // 0x140541e16: add rax, qword ptr [rbp - 0x50]
    rax = t227;

    // 0x140541e1a: add rax, rcx
    rax = v7776;

    // 0x140541e27: add rcx, rax
    rcx = t228;

    // 0x140541e2e: add rcx, rdx
    rcx = v7794;

    // 0x140541e43: imul rax, rbx
    rax = t229;

    // 0x140541e51: imul rdx, rbx
    rdx = t230;

    // 0x140541e5f: add rcx, rdx
    rcx = t231;

    // 0x140541e66: sub rdx, rcx
    rdx = v7833;

    // 0x140541e73: add rsi, rdx
    rsi = t232;

    // 0x140541e7a: sub rdx, rsi
    rdx = v7851;

    // 0x140541e87: add rdi, rdx
    rdi = t233;

    // 0x140541e8e: sub rdx, rdi
    rdx = v7873;

    // 0x140541e9b: add r8, rdx
    r8 = t234;

    // 0x140541ea2: sub rdx, r8
    rdx = v7895;

    // 0x140541eaf: add r9, rdx
    r9 = t235;

    // 0x140541eb6: add rax, qword ptr [rbp - 0x158]
    rax = t236;

    // 0x140541ebd: add rax, rcx
    rax = v7939;

    // 0x140541ec0: add rax, rsi
    rax = v7947;

    // 0x140541ec3: add rax, rdi
    rax = v7955;

    // 0x140541ec6: add rax, r8
    rax = v7963;

    // 0x140541ec9: add rax, r9
    rax = v7971;

    // 0x140541ed6: add rcx, rax
    rcx = t237;

    // 0x140541ed9: add rcx, qword ptr [rbp - 0x18]
    rcx = t238;

    // 0x140541ee4: pop rbp
    rbp = v2057;

    // 0x1403ab177: mov rsp, r12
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
    zmm0 = t239;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8088;

    // 0x14001603c: mov rax, rcx
    rax = v8031;

    // 0x140016053: mov r10, rcx
    r10 = v8031;

    // 0x140016056: imul r10, r9
    r10 = t240;

    // 0x14001605a: mov rbx, r10
    rbx = v8176;

    // 0x14001605d: shr rbx, 0x20
    rbx = t241;

    // 0x140016061: mov rcx, r10
    rcx = v8176;

    // 0x140016064: shr rcx, 0x3c
    rcx = t242;

    // 0x140016068: shr rbx, cl
    rbx = t243;

    // 0x14001606b: xor rbx, r10
    rbx = t244;

    // 0x14001606e: imul rbx, r9
    rbx = t245;

    // 0x140016072: xor rbx, rax
    rbx = t246;

    // 0x14001608b: imul rcx, rbx
    rcx = t247;

    // 0x140016099: xor rdi, rax
    rdi = t248;

    // 0x14001609c: xor rdi, rcx
    rdi = t249;

    // 0x14001609f: imul rbx, rdx
    rbx = t250;

    // 0x1400160aa: sub rax, rbx
    rax = t251;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8251;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8272;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8272;

    // 0x1400bd978: imul rdx, rax
    rdx = t252;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8396;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t253;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8396;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t254;

    // 0x1400bd98a: shr r15, cl
    r15 = t255;

    // 0x1400bd997: xor r15, rdx
    r15 = t256;

    // 0x1400bd99a: imul r15, rax
    r15 = t257;

    // 0x1400bd99e: xor r15, rsi
    r15 = t258;

    // 0x1400bd9a1: imul r14, r15
    r14 = t259;

    // 0x1400bd9ac: neg r14
    r14 = t260;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t261;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t261;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t262;

    // 0x1400bd9d4: imul rax, r15
    rax = t263;

    // 0x1400bd9df: neg rax
    rax = t264;

    // 0x1400bd9f0: imul rax, r15
    rax = t265;

    // 0x1400bd9fb: neg rax
    rax = t266;

    // 0x1400bda0c: imul rax, r15
    rax = t267;

    // 0x1400bda1a: xor r8, rsi
    r8 = t268;

    // 0x1400bda1d: xor r8, rax
    r8 = t269;

    // 0x1400bda3b: imul rax, r15
    rax = t270;

    // 0x1400bda46: sub r10, rax
    r10 = t271;

    // 0x14014ff78: mov rsi, r8
    rsi = v8536;

    // 0x14014ff7b: mov rax, rcx
    rax = v8552;

    // 0x14014ff88: mov r10, rsi
    r10 = v8643;

    // 0x14014ff8b: imul r10, r8
    r10 = t272;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8651;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t273;

    // 0x14014ff96: mov rcx, r10
    rcx = v8651;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t274;

    // 0x14014ff9d: shr rbx, cl
    rbx = t275;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8519;

    // 0x14014ffa3: xor rbx, r10
    rbx = t276;

    // 0x14014ffa6: imul rbx, r8
    rbx = t277;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t278;

    // 0x14014ffb1: or rax, r9
    rax = v8545;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t279;

    // 0x14014ffc9: neg rcx
    rcx = t280;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t281;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t282;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t283;

    // 0x14014fff8: imul rdx, rbx
    rdx = t284;

    // 0x140150003: sub r9, rdx
    r9 = t285;

    // 0x140150006: mov rdx, rax
    rdx = v8707;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8770;

    // 0x140097d94: mov rax, rcx
    rax = v8747;

    // 0x140097da1: mov r10, rcx
    r10 = v8747;

    // 0x140097da4: imul r10, rdx
    r10 = t286;

    // 0x140097da8: mov rsi, r10
    rsi = v8828;

    // 0x140097dab: shr rsi, 0x20
    rsi = t287;

    // 0x140097daf: mov rcx, r10
    rcx = v8828;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t288;

    // 0x140097db6: shr rsi, cl
    rsi = t289;

    // 0x140097db9: xor rsi, r10
    rsi = t290;

    // 0x140097dbc: imul rsi, rdx
    rsi = t291;

    // 0x140097dc0: xor rsi, rax
    rsi = t292;

    // 0x140097dcd: imul rax, rsi
    rax = t293;

    // 0x140097ddb: xor rcx, rax
    rcx = t294;

    // 0x140097de8: imul rax, rsi
    rax = t295;

    // 0x140097df6: xor r11, rax
    r11 = t296;

    // 0x140097e03: imul rax, rsi
    rax = t297;

    // 0x140097e11: xor rsi, rax
    rsi = t298;

    // 0x140097e14: mov r10, rcx
    r10 = v8883;

    // 0x140097e1c: mov rax, r10
    rax = v8920;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x140457056: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140131180: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14013118e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401311a3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140540e40: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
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
    *(bytes<0>*)<sym> = 0xf97e5386c43189f7;

    // 0x140540e9f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf97e5386c43189f8;

    // 0x140540ecc: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2868;

    // 0x140540eda: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xac3438510a0757df;

    // 0x140540edd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140540eee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xac3438510a0757e0;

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
    *(bytes<0>*)<sym> = 0x81b493de3846ba6c;

    // 0x140540f8f: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x140540fb3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x1;
    *(uint8_t*)0x7fff001fee26 = 0xba;
    *(uint8_t*)0x7fff001fee25 = 0xd9;
    *(uint8_t*)0x7fff001fee24 = 0x18;
    *(uint8_t*)0x7fff001fee23 = 0xb8;
    *(uint8_t*)0x7fff001fee22 = 0x93;
    *(uint8_t*)0x7fff001fee21 = 0x46;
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
    *(uint8_t*)0x7fff001fedbf = 0xe8;
    *(uint8_t*)0x7fff001fedbe = 0x71;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0x4b;
    *(uint8_t*)0x7fff001fedbb = 0xb1;
    *(uint8_t*)0x7fff001fedba = 0xaa;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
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
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v3519;

    // 0x1405410f7: mov ecx, esi
    *(bytes<0>*)<sym> = t390;

    // 0x14054112d: mov ecx, esi
    *(bytes<0>*)<sym> = t391;

    // 0x140541149: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t392;
    *(uint8_t*)0x7fff001fed7e = t393;
    *(uint8_t*)0x7fff001fed7d = t394;
    *(uint8_t*)0x7fff001fed7c = t395;
    *(uint8_t*)0x7fff001fed7b = t396;
    *(uint8_t*)0x7fff001fed7a = t397;
    *(uint8_t*)0x7fff001fed79 = t398;
    *(uint64_t*)0x7fff001fed78 = v3534;

    // 0x14054116a: mov ecx, esi
    *(bytes<0>*)<sym> = t399;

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
    *(bytes<0>*)<sym> = t400;

    // 0x1405411ac: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v3674;

    // 0x1405411c5: cmp r12, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x1405411cf: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t409;
    *(uint8_t*)0x7fff001fee2a = t409;

    // 0x1405411e0: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2b = t410;

    // 0x1405411f1: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t411;
    *(uint8_t*)0x7fff001fee2c = t411;

    // 0x140541204: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x7614cdabbce578e6;

    // 0x14054120b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3930;

    // 0x140541264: mov ecx, esi
    *(bytes<0>*)<sym> = t412;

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
    *(bytes<0>*)<sym> = t413;

    // 0x1405412c5: cmp r10, rcx
    *(bytes<0>*)<sym> = t414;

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
    *(uint8_t*)0x7fff001fed4f = t415;
    *(uint8_t*)0x7fff001fed4e = t416;
    *(uint8_t*)0x7fff001fed4d = t417;
    *(uint8_t*)0x7fff001fed4c = t418;
    *(uint8_t*)0x7fff001fed4b = t419;
    *(uint8_t*)0x7fff001fed4a = t420;
    *(uint8_t*)0x7fff001fed49 = t421;
    *(uint64_t*)0x7fff001fed48 = v3984;

    // 0x1405412ff: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x84;

    // 0x140541305: mov ecx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x14054131e: cmp r14, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x140541324: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t424;
    *(uint8_t*)0x7fff001fee2d = t424;

    // 0x14054134a: mov ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140541356: mov ecx, r12d
    *(bytes<0>*)<sym> = t426;

    // 0x140541370: cmp r14, rsi
    *(bytes<0>*)<sym> = t427;

    // 0x140541376: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t428;
    *(uint32_t*)0x7fff001fed9c = t429;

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
    *(uint8_t*)0x7fff001fed0f = 0x78;
    *(uint8_t*)0x7fff001fed0e = 0xe9;
    *(uint8_t*)0x7fff001fed0d = 0x52;
    *(uint8_t*)0x7fff001fed0c = 0x63;
    *(uint8_t*)0x7fff001fed0b = 0x3e;
    *(uint8_t*)0x7fff001fed0a = 0xa6;
    *(uint8_t*)0x7fff001fed09 = 0x4f;
    *(uint64_t*)0x7fff001fed08 = v4602;

    // 0x140541468: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x6e;
    *(uint8_t*)0x7fff001fecfe = 0x6d;
    *(uint8_t*)0x7fff001fecfd = 0x80;
    *(uint8_t*)0x7fff001fecfc = 0x79;
    *(uint8_t*)0x7fff001fecfb = 0x43;
    *(uint8_t*)0x7fff001fecfa = 0xd4;
    *(uint8_t*)0x7fff001fecf9 = 0x8;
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
    *(uint8_t*)0x7fff001fed3f = t430;
    *(uint8_t*)0x7fff001fed3e = t431;
    *(uint8_t*)0x7fff001fed3d = t432;
    *(uint8_t*)0x7fff001fed3c = t433;
    *(uint8_t*)0x7fff001fed3b = t434;
    *(uint8_t*)0x7fff001fed3a = t435;
    *(uint8_t*)0x7fff001fed39 = t436;
    *(uint64_t*)0x7fff001fed38 = v4686;

    // 0x1405414a1: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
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
    *(uint8_t*)0x7fff001fecef = t444;
    *(uint8_t*)0x7fff001fecee = t445;
    *(uint8_t*)0x7fff001feced = t446;
    *(uint8_t*)0x7fff001fecec = t447;
    *(uint8_t*)0x7fff001feceb = t448;
    *(uint8_t*)0x7fff001fecea = t449;
    *(uint8_t*)0x7fff001fece9 = t450;
    *(uint64_t*)0x7fff001fece8 = v4740;

    // 0x1405414d9: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x2d;
    *(uint8_t*)0x7fff001fed36 = 0x32;
    *(uint8_t*)0x7fff001fed35 = 0x91;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0x24;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xd8;
    *(uint64_t*)0x7fff001fed30 = v4753;

    // 0x1405414f2: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4770;

    // 0x140541570: mov ecx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x14054159b: mov ecx, edi
    *(bytes<0>*)<sym> = t452;

    // 0x1405415c7: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1405415f0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v4863;

    // 0x14054160d: mov ecx, edi
    *(bytes<0>*)<sym> = t461;

    // 0x14054163c: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t462;
    *(uint8_t*)0x7fff001feda6 = t463;
    *(uint8_t*)0x7fff001feda5 = t464;
    *(uint8_t*)0x7fff001feda4 = t465;
    *(uint8_t*)0x7fff001feda3 = t466;
    *(uint8_t*)0x7fff001feda2 = t467;
    *(uint8_t*)0x7fff001feda1 = t468;
    *(uint64_t*)0x7fff001feda0 = v5153;

    // 0x14054167d: mov ecx, edi
    *(bytes<0>*)<sym> = t469;

    // 0x14054168c: movdqu xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x6e;
    *(uint8_t*)0x7fff001fecc6 = 0x6d;
    *(uint8_t*)0x7fff001fecc5 = 0x80;
    *(uint8_t*)0x7fff001fecc4 = 0x79;
    *(uint8_t*)0x7fff001fecc3 = 0x43;
    *(uint8_t*)0x7fff001fecc2 = 0xd4;
    *(uint8_t*)0x7fff001fecc1 = 0x8;
    *(uint128_t*)0x7fff001fecc0 = 0x6e6d807943d408b0;

    // 0x1405416a6: cmp r12, rax
    *(bytes<0>*)<sym> = t470;

    // 0x1405416b1: and eax, r10d
    *(bytes<0>*)<sym> = t471;

    // 0x1405416b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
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
    *(uint8_t*)0x7fff001fedaf = 0xd7;
    *(uint8_t*)0x7fff001fedae = 0xbe;
    *(uint8_t*)0x7fff001fedad = 0x41;
    *(uint8_t*)0x7fff001fedac = 0xef;
    *(uint8_t*)0x7fff001fedab = 0x5a;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v5449;

    // 0x140541777: mov ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x14054178a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t480;
    *(uint8_t*)0x7fff001fedb6 = t481;
    *(uint8_t*)0x7fff001fedb5 = t482;
    *(uint8_t*)0x7fff001fedb4 = t483;
    *(uint8_t*)0x7fff001fedb3 = t484;
    *(uint8_t*)0x7fff001fedb2 = t485;
    *(uint8_t*)0x7fff001fedb1 = t486;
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
    *(bytes<0>*)<sym> = t487;

    // 0x140541851: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t488;
    *(uint8_t*)0x7fff001fee1e = t489;
    *(uint8_t*)0x7fff001fee1d = t490;
    *(uint8_t*)0x7fff001fee1c = t491;
    *(uint8_t*)0x7fff001fee1b = t492;
    *(uint8_t*)0x7fff001fee1a = t493;
    *(uint8_t*)0x7fff001fee19 = t494;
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
    *(uint8_t*)0x7fff001fedcf = t495;
    *(uint8_t*)0x7fff001fedce = t496;
    *(uint8_t*)0x7fff001fedcd = t497;
    *(uint8_t*)0x7fff001fedcc = t498;
    *(uint8_t*)0x7fff001fedcb = t499;
    *(uint8_t*)0x7fff001fedca = t500;
    *(uint8_t*)0x7fff001fedc9 = t501;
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
    *(uint8_t*)0x7fff001fee47 = t502;
    *(uint8_t*)0x7fff001fee46 = t503;
    *(uint8_t*)0x7fff001fee45 = t504;
    *(uint8_t*)0x7fff001fee44 = t505;
    *(uint8_t*)0x7fff001fee43 = t506;
    *(uint8_t*)0x7fff001fee42 = t507;
    *(uint8_t*)0x7fff001fee41 = t508;
    *(uint64_t*)0x7fff001fee40 = v6674;

    // 0x140541a7f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v6687;

    // 0x140541b1a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v6892;

    // 0x140541b83: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t523;
    *(uint8_t*)0x7fff001feece = t524;
    *(uint8_t*)0x7fff001feecd = t525;
    *(uint8_t*)0x7fff001feecc = t526;
    *(uint8_t*)0x7fff001feecb = t527;
    *(uint8_t*)0x7fff001feeca = t528;
    *(uint8_t*)0x7fff001feec9 = t529;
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
    *(uint8_t*)0x7fff001fef47 = t530;
    *(uint8_t*)0x7fff001fef46 = t531;
    *(uint8_t*)0x7fff001fef45 = t532;
    *(uint8_t*)0x7fff001fef44 = t533;
    *(uint8_t*)0x7fff001fef43 = t534;
    *(uint8_t*)0x7fff001fef42 = t535;
    *(uint8_t*)0x7fff001fef41 = t536;
    *(uint64_t*)0x7fff001fef40 = v7178;

    // 0x140541c51: movzx eax, sil
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x140541c66: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t539;
    *(uint8_t*)0x7fff001fef66 = t540;
    *(uint8_t*)0x7fff001fef65 = t541;
    *(uint8_t*)0x7fff001fef64 = t542;
    *(uint8_t*)0x7fff001fef63 = t543;
    *(uint8_t*)0x7fff001fef62 = t544;
    *(uint8_t*)0x7fff001fef61 = t545;
    *(uint64_t*)0x7fff001fef60 = v7263;

    // 0x140541c75: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v7282;

    // 0x140541caf: mov edi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t429;

    // 0x140541cf2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t546;
    *(uint8_t*)0x7fff001fefae = t547;
    *(uint8_t*)0x7fff001fefad = t548;
    *(uint8_t*)0x7fff001fefac = t549;
    *(uint8_t*)0x7fff001fefab = t550;
    *(uint8_t*)0x7fff001fefaa = t551;
    *(uint8_t*)0x7fff001fefa9 = t552;
    *(uint64_t*)0x7fff001fefa8 = v7414;

    // 0x140541cfa: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t553;
    *(uint8_t*)0x7fff001fefa6 = t554;
    *(uint8_t*)0x7fff001fefa5 = t555;
    *(uint8_t*)0x7fff001fefa4 = t556;
    *(uint8_t*)0x7fff001fefa3 = t557;
    *(uint8_t*)0x7fff001fefa2 = t558;
    *(uint8_t*)0x7fff001fefa1 = t559;
    *(uint64_t*)0x7fff001fefa0 = v7406;

    // 0x140541dbb: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v7677;

    // 0x140541e31: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t567;
    *(uint8_t*)0x7fff001fefde = t568;
    *(uint8_t*)0x7fff001fefdd = t569;
    *(uint8_t*)0x7fff001fefdc = t570;
    *(uint8_t*)0x7fff001fefdb = t571;
    *(uint8_t*)0x7fff001fefda = t572;
    *(uint8_t*)0x7fff001fefd9 = t573;
    *(uint64_t*)0x7fff001fefd8 = v7806;

    // 0x1403ab17a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab17f;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t574;

    // 0x1403ab187: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab18b;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v8043;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v8051;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8083;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v8081;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = t603;
    *(uint8_t*)0x7fff001ff066 = t604;
    *(uint8_t*)0x7fff001ff065 = t605;
    *(uint8_t*)0x7fff001ff064 = t606;
    *(uint8_t*)0x7fff001ff063 = t607;
    *(uint8_t*)0x7fff001ff062 = t608;
    *(uint8_t*)0x7fff001ff061 = t609;
    *(uint64_t*)0x7fff001ff060 = v8037;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t610;
    *(uint8_t*)0x7fff001fefa6 = t611;
    *(uint8_t*)0x7fff001fefa5 = t612;
    *(uint8_t*)0x7fff001fefa4 = t613;
    *(uint8_t*)0x7fff001fefa3 = t614;
    *(uint8_t*)0x7fff001fefa2 = t615;
    *(uint8_t*)0x7fff001fefa1 = t616;
    *(uint64_t*)0x7fff001fefa0 = v8067;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8234;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t617;
    *(uint8_t*)0x7fff001fef96 = t618;
    *(uint8_t*)0x7fff001fef95 = t619;
    *(uint8_t*)0x7fff001fef94 = t620;
    *(uint8_t*)0x7fff001fef93 = t621;
    *(uint8_t*)0x7fff001fef92 = t622;
    *(uint8_t*)0x7fff001fef91 = t623;
    *(uint64_t*)0x7fff001fef90 = v8065;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8041;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t624;
    *(uint8_t*)0x7fff001fef86 = t625;
    *(uint8_t*)0x7fff001fef85 = t626;
    *(uint8_t*)0x7fff001fef84 = t627;
    *(uint8_t*)0x7fff001fef83 = t628;
    *(uint8_t*)0x7fff001fef82 = t629;
    *(uint8_t*)0x7fff001fef81 = t630;
    *(uint64_t*)0x7fff001fef80 = v8166;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t631;
    *(uint8_t*)0x7fff001fef7e = t632;
    *(uint8_t*)0x7fff001fef7d = t633;
    *(uint8_t*)0x7fff001fef7c = t634;
    *(uint8_t*)0x7fff001fef7b = t635;
    *(uint8_t*)0x7fff001fef7a = t636;
    *(uint8_t*)0x7fff001fef79 = t637;
    *(uint64_t*)0x7fff001fef78 = v8251;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t638;
    *(uint8_t*)0x7fff001fef76 = t639;
    *(uint8_t*)0x7fff001fef75 = t640;
    *(uint8_t*)0x7fff001fef74 = t641;
    *(uint8_t*)0x7fff001fef73 = t642;
    *(uint8_t*)0x7fff001fef72 = t643;
    *(uint8_t*)0x7fff001fef71 = t644;
    *(uint64_t*)0x7fff001fef70 = v8073;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t645;
    *(uint8_t*)0x7fff001fef6e = t646;
    *(uint8_t*)0x7fff001fef6d = t647;
    *(uint8_t*)0x7fff001fef6c = t648;
    *(uint8_t*)0x7fff001fef6b = t649;
    *(uint8_t*)0x7fff001fef6a = t650;
    *(uint8_t*)0x7fff001fef69 = t651;
    *(uint64_t*)0x7fff001fef68 = v8258;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t652;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t654;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t655;
    *(uint8_t*)0x7fff001fef06 = t656;
    *(uint8_t*)0x7fff001fef05 = t657;
    *(uint8_t*)0x7fff001fef04 = t658;
    *(uint8_t*)0x7fff001fef03 = t659;
    *(uint8_t*)0x7fff001fef02 = t660;
    *(uint8_t*)0x7fff001fef01 = t661;
    *(uint64_t*)0x7fff001fef00 = v8451;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t662;
    *(uint8_t*)0x7fff001feefe = t663;
    *(uint8_t*)0x7fff001feefd = t664;
    *(uint8_t*)0x7fff001feefc = t665;
    *(uint8_t*)0x7fff001feefb = t666;
    *(uint8_t*)0x7fff001feefa = t667;
    *(uint8_t*)0x7fff001feef9 = t668;
    *(uint64_t*)0x7fff001feef8 = v8390;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t631;
    *(uint8_t*)0x7fff001feef6 = t632;
    *(uint8_t*)0x7fff001feef5 = t633;
    *(uint8_t*)0x7fff001feef4 = t634;
    *(uint8_t*)0x7fff001feef3 = t635;
    *(uint8_t*)0x7fff001feef2 = t636;
    *(uint8_t*)0x7fff001feef1 = t637;
    *(uint64_t*)0x7fff001feef0 = v8251;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t669;
    *(uint8_t*)0x7fff001feeee = t670;
    *(uint8_t*)0x7fff001feeed = t671;
    *(uint8_t*)0x7fff001feeec = t672;
    *(uint8_t*)0x7fff001feeeb = t673;
    *(uint8_t*)0x7fff001feeea = t674;
    *(uint8_t*)0x7fff001feee9 = t675;
    *(uint64_t*)0x7fff001feee8 = v8462;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t676;
    *(uint8_t*)0x7fff001feeb6 = t677;
    *(uint8_t*)0x7fff001feeb5 = t678;
    *(uint8_t*)0x7fff001feeb4 = t679;
    *(uint8_t*)0x7fff001feeb3 = t680;
    *(uint8_t*)0x7fff001feeb2 = t681;
    *(uint8_t*)0x7fff001feeb1 = t682;
    *(uint64_t*)0x7fff001feeb0 = v8643;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8680;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t683;
    *(uint8_t*)0x7fff001feea6 = t684;
    *(uint8_t*)0x7fff001feea5 = t685;
    *(uint8_t*)0x7fff001feea4 = t686;
    *(uint8_t*)0x7fff001feea3 = t687;
    *(uint8_t*)0x7fff001feea2 = t688;
    *(uint8_t*)0x7fff001feea1 = t689;
    *(uint64_t*)0x7fff001feea0 = v8693;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t690;
```

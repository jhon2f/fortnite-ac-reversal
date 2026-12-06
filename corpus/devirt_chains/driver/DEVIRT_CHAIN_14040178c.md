# Devirtualized pseudocode — chain driver_14040178c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040178c` |
| seed | `0x8346f9cd45a8f254` |
| insns_emulated | `3697` |
| expected_insns | `1041` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x64994d15b10a1e4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1018 |
| raw mem_writes | 6297 |
| stmts after lifting | 2265 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 526 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x5da19248986d6ba0
   rcx = 0xb6c31e1607cb1d95
   rdx = 0x64994d15b10a0a40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x64994d15b10a1e50
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2837)
    t2 = (v2911 - v2798)
    t3 = (v2921 + v2913)
    t4 = (v2798 + v2837)
    t5 = (v2946 + v2931)
    t6 = (v2971 - v2964)
    t7 = (v2981 + v2973)
    t8 = (v2964 + v2837)
    t9 = (v2995 + v2991)
   t10 = (v3035 * v3022)
   t11 = zext<?>(v3041)
   t12 = zext<?>(v3044)
   t13 = (v3070 >> 0x1b)
   t14 = concat(0x0, (((~(v3088) & ~(v3092)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3274)
   t16 = zext<?>(v3291)
   t17 = (v3283 << 0x1b)
   t18 = (v3045 | v3299)
   t19 = (v3037 >> 0x36)
   t20 = zext<?>(v3327)
   t21 = concat(0x0, (((~(v3345) & ~(v3349)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3365 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3369)
   t24 = zext<?>(v3377)
   t25 = zext<?>(v3385)
   t26 = (v3394 & v3306)
   t27 = (v3386 << 0x36)
   t28 = (v3396 | v3403)
   t29 = (v2903 - v3612)
   t30 = (v3627 + v3619)
   t31 = (v3612 + v2837)
   t32 = (v3641 + v3637)
   t33 = (v2837 - v3475)
   t34 = (v3702 + v3695)
   t35 = (v3710 - v3668)
   t36 = (v3724 - v3720)
   t37 = (v3740 + v3732)
   t38 = -(v3778)
   t39 = (v3768 + v3778)
   t40 = (v3790 + v3800)
   t41 = zext<?>(v3814)
   t42 = (v3847 - v3608)
   t43 = (v3839 + v3849)
   t44 = (v3471 - v3608)
   t45 = (v3877 - v3865)
   t46 = (v3865 + v3608)
   t47 = (v3923 + v3849)
   t48 = (v3941 + v3849)
   t49 = (v3869 - v3956)
   t50 = (v3948 - v3956)
   t51 = (v3956 + v3608)
   t52 = (v3976 + v3978)
   t53 = (v3968 - v3978)
   t54 = (v3998 + v3990)
   t55 = zext<?>(v4012)
   t56 = zext<?>(v4015)
   t57 = (v3910 >> 0x15)
   t58 = concat(0x0, ((v4041 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4049)
   t60 = (v4058 << 0x15)
   t61 = (v4016 | v4060)
   t62 = (v4074 >> 0x2a)
   t63 = concat(0x0, ((v4108 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4112)
   t65 = zext<?>(v4120)
   t66 = (v4129 & v4067)
   t67 = zext<?>(v4138)
   t68 = (v4121 << 0x2a)
   t69 = (v4131 | v4146)
   t70 = (v4160 >> 0x3f)
   t71 = concat(extract<63:8>(v4139), ((v4174 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, (((v4041 == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, ((((v4041 == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4162)))
   t74 = zext<?>(v4193)
   t75 = (v4194 << 0x3f)
   t76 = ((extract<0:0>((v4153 >> 0x3f)) == 0) ? v4153 : (v4153 & (v4153 - 0x8000000000000000)))
   t77 = (v4204 | v4196)
   t78 = (v4232 - v4206)
   t79 = (v4224 + v4234)
   t80 = (v4252 + v4234)
   t81 = (v4206 + v4267)
   t82 = (v4259 - v4267)
   t83 = (v4287 + v4279)
   t84 = (v4297 + v4271)
   t85 = (v4324 ^ v4320)
   t86 = (v4326 * v4320)
   t87 = (v4337 >> 0x3c)
   t88 = (v4346 >> 0x20)
   t89 = (v4348 >> (zext<64>(extract<7:0>(v4339)) & 0x3f))
   t90 = (v4355 ^ v4333)
   t91 = (v4371 ^ v4369)
   t92 = (v4375 * v4369)
   t93 = (v4386 >> 0x3c)
   t94 = (v4395 >> 0x20)
   t95 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
   t96 = (v4362 * v4320)
   t97 = (v4404 ^ v4382)
   t98 = (v4415 * v4369)
   t99 = (v4430 ^ v4428)
  t100 = (v4432 * v4428)
  t101 = (v4443 >> 0x3c)
  t102 = (v4452 >> 0x20)
  t103 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
  t104 = (v4461 ^ v4439)
  t105 = (v4468 * v4428)
  t106 = (v4475 ^ v4411)
  t107 = (v4486 ^ v4479)
  t108 = (v4497 ^ v4495)
  t109 = (v4499 * v4495)
  t110 = (v4510 >> 0x3c)
  t111 = (v4519 >> 0x20)
  t112 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
  t113 = (v4528 ^ v4506)
  t114 = (v4535 * v4495)
  t115 = (v4542 ^ v4411)
  t116 = (v4553 ^ v4546)
  t117 = (v4426 ^ v4411)
  t118 = (v4580 + v4562)
  t119 = (v4555 | v4488)
  t120 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
  t121 = (v4608 ^ v4606)
  t122 = (v4610 * v4606)
  t123 = (v4621 >> 0x3c)
  t124 = (v4630 >> 0x20)
  t125 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
  t126 = (v4639 ^ v4617)
  t127 = (v4646 * v4606)
  t128 = (v4653 ^ v4411)
  t129 = concat(0x0, ((v4672 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v4678)
  t131 = (v4582 * v4686)
  t132 = (v4912 - v4886)
  t133 = (v4922 + v4886)
  t134 = (v5118 - v5110)
  t135 = (v5128 + v5120)
  t136 = (v5154 ^ v5150)
  t137 = (v5156 * v5150)
  t138 = (v5167 >> 0x3c)
  t139 = (v5176 >> 0x20)
  t140 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
  t141 = (v5185 ^ v5163)
  t142 = (v5201 ^ v5199)
  t143 = (v5203 * v5199)
  t144 = (v5214 >> 0x3c)
  t145 = (v5223 >> 0x20)
  t146 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t147 = (v5192 * v5150)
  t148 = (v5232 ^ v5210)
  t149 = (v5243 * v5199)
  t150 = (v5239 ^ v5250)
  t151 = (v5263 ^ v5261)
  t152 = (v5265 * v5261)
  t153 = (v5276 >> 0x3c)
  t154 = (v5285 >> 0x20)
  t155 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
  t156 = (v5301 ^ v5254)
  t157 = (v5294 ^ v5272)
  t158 = (v5310 * v5261)
  t159 = (v5317 ^ v5250)
  t160 = (v5328 ^ v5321)
  t161 = (v5348 - v5142)
  t162 = (v5330 | v5303)
  t163 = concat(extract<63:8>(v5375), ((v5380 == 1) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v5375), (((v5380 == 1) ? 0x1 : 0x0) & 0x1))
  t165 = (v5393 ^ v5391)
  t166 = (v5395 * v5391)
  t167 = (v5406 >> 0x3c)
  t168 = (v5415 >> 0x20)
  t169 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t170 = (v5424 ^ v5402)
  t171 = (v5431 * v5391)
  t172 = (v5438 ^ v5250)
  t173 = concat(0x0, ((v5464 == 1) ? 0x1 : 0x0))
  t174 = (v5470 ^ v5468)
  t175 = (v5472 * v5468)
  t176 = (v5483 >> 0x3c)
  t177 = (v5492 >> 0x20)
  t178 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t179 = zext<?>(v5509)
  t180 = zext<?>(v5512)
  t181 = (v5501 ^ v5479)
  t182 = (v5520 * v5468)
  t183 = (v5527 ^ v5250)
  t184 = (v5549 - v5142)
  t185 = (v5551 - v5371)
  t186 = (v5609 + v5559)
  t187 = (v5611 * v5513)
  t188 = (v5371 + v5838)
  t189 = (v5853 + v5142)
  t190 = (v5863 - v5855)
  t191 = (v5957 - v5142)
  t192 = (v5964 - v5371)
  t193 = (v5972 - v5838)
  t194 = (v5980 - v5886)
  t195 = (v5996 + v5988)
  t196 = (v5855 + v3107)
  t197 = (v6006 + v5886)
  t198 = (v6022 + v6014)
  t199 = (v6068 - v6066)
  t200 = (v6070 + v6059)
  t201 = (v6086 + v6078)
  t202 = (v6111 * v6066)
  t203 = (v6113 - v6105)
  t204 = (v6127 + v6105)
  t205 = (v6066 + v6131)
  t206 = -(v6131)
  t207 = (v6170 * v6160)
  t208 = (v6160 - v6066)
  t209 = (v6150 ^ v3211)
  t210 = (v6176 + v6184)
  t211 = (v6158 + v6172)
  t212 = (v6191 - v6172)
  t213 = (v6239 + v6199)
  t214 = (v6255 - v6257)
  t215 = (v6267 + v6257)
  t216 = (v6290 * v6292)
  t217 = (v6294 - v6282)
  t218 = (v6292 - v6282)
  t219 = (v6312 - v6306)
  t220 = (v6306 + v6282)
  t221 = (v6338 | v6243)
  t222 = (v6320 * v6340)
  t223 = (v6328 + v6360)
  t224 = (v6383 | v4679)
  t225 = (v6399 | v6385)
  t226 = (v6406 | v6336)
  t227 = (v6431 * v6413)
  t228 = (v6437 + v6433)
  t229 = (v6460 * v6253)
  t230 = (v6466 * v6253)
  t231 = (v6474 * v6472)
  t232 = (v6476 + v6462)
  t233 = (v6488 * v3410)
  t234 = (v6494 * v6253)
  t235 = (v6490 + v6496)
  t236 = (v6468 * v6458)
  t237 = (v6500 + v6508)
  t238 = (v6480 + v6520)
  t239 = (v6508 - v6520)
  t240 = (v6540 * v6253)
  t241 = (v6542 * v6472)
  t242 = (v6544 + v6532)
  t243 = (v6548 + v6532)
  t244 = (v6552 * v6336)
  t245 = (v6524 + v6568)
  t246 = (v6560 - v6568)
  t247 = (v6588 + v6572)
  t248 = (v6663 * v6656)
  t249 = -(v6709)
  t250 = (v6721 * v6340)
  t251 = (v6729 + v6713)
  t252 = (v6752 * v6413)
  t253 = (v6758 + v6754)
  t254 = (v6760 * v3198)
  t255 = (v6785 * v6787)
  t256 = (v6385 * v6787)
  t257 = (v6799 * v6797)
  t258 = (v6801 + v6789)
  t259 = (v6793 * v6783)
  t260 = (v6817 * v6787)
  t261 = (v6787 * v6797)
  t262 = (v6819 + v6813)
  t263 = (v6823 + v6813)
  t264 = (v6805 + v6845)
  t265 = (v6835 - v6845)
  t266 = (v6857 * v6340)
  t267 = (v6865 + v6849)
  t268 = (v6960 & v3237)
  t269 = (v6962 | v6654)
  t270 = (v6978 * v6969)
  t271 = (v6984 * v4679)
  t272 = (v6992 * v6986)
  t273 = (v6994 + v6980)
  t274 = (v6969 * v6990)
  t275 = (v6986 * v6976)
  t276 = (v7025 * v3159)
  t277 = zext<?>(v7044)
  t278 = zext<?>(v7047)
  t279 = zext<?>(v7055)
  t280 = zext<?>(v7066)
  t281 = zext<?>(v7071)
  t282 = zext<?>(v7079)
  t283 = zext<?>(v7088)
  t284 = zext<?>(v7091)
  t285 = zext<?>(v7100)
  t286 = (v7108 >> 0x19)
  t287 = (v7117 >> 0x18)
  t288 = zext<?>(v7126)
  t289 = concat(0x0, ((v7143 == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7168)
  t292 = zext<?>(v7179)
  t293 = zext<?>(v7184)
  t294 = zext<?>(v7192)
  t295 = zext<?>(v7201)
  t296 = zext<?>(v7210)
  t297 = (v7202 << 0x19)
  t298 = (v7101 | v7218)
  t299 = (v7232 >> 0x32)
  t300 = (v7042 >> 0x31)
  t301 = zext<?>(v7248)
  t302 = concat(0x0, ((v7268 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v7272)
  t304 = concat(0x0, ((v7291 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7299)
  t306 = zext<?>(v7314)
  t307 = concat(0x0, ((v7321 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v7325)
  t309 = concat(0x0, (((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v7465)
  t311 = zext<?>(v7473)
  t312 = zext<?>(v7481)
  t313 = zext<?>(v7490)
  t314 = (v7499 & v7225)
  t315 = (v7021 + v7006)
  t316 = zext<?>(v7516)
  t317 = (v7517 << 0x32)
  t318 = (v7501 + v7508)
  t319 = (v7532 + v7525)
  t320 = (v7552 * v7554)
  t321 = (v7556 + v7508)
  t322 = (v7554 + v7508)
  t323 = (v7508 + v3159)
  t324 = (v6998 + v7548)
  t325 = (v7560 - v7548)
  t326 = (v7568 - v7548)
  t327 = (v7576 - v7548)
  t328 = (v7584 + v7618)
  t329 = (v7600 - v7618)
  t330 = (v7608 - v7618)
  t331 = (v7630 * v7646)
  t332 = (v7622 + v7648)
  t333 = (v7638 - v7648)
  t334 = (v7668 + v7652)
  t335 = (v7691 + v4562)
  t336 = (v7693 * v7701)
  t337 = (v7707 - v7703)
  t338 = (v7717 + v7709)
  t339 = (v7741 - v7733)
  t340 = (v7755 - v7733)
  t341 = (v7757 - v7751)
  t342 = (v7775 + v7773)
  t343 = (v7733 + v3107)
  t344 = (v7785 + v7751)
  t345 = (v7801 + v7793)
  t346 = (v7777 * v7646)
  t347 = (v7803 + v7811)
  t348 = (v7834 * v7701)
  t349 = (v7840 * v7701)
  t350 = (v7846 + v7842)
  t351 = (v7842 - v7856)
  t352 = (v7868 + v7860)
  t353 = (v7890 + v7882)
  t354 = (v7882 - v7900)
  t355 = (v7912 + v7904)
  t356 = (v7914 * v7646)
  t357 = (v7904 - v7922)
  t358 = (v7934 + v7926)
  t359 = (v7926 - v7944)
  t360 = (v7956 + v7948)
  t361 = (v7836 + v3185)
  t362 = (v7970 + v7856)
  t363 = (v7986 + v7900)
  t364 = (v7994 + v7922)
  t365 = (v8002 + v7944)
  t366 = (v8026 + v8018)
  t367 = (v8028 + v6036)
  t368 = (v8186 * v8184)
  t369 = (v8192 >> 0x20)
  t370 = (v8201 >> 0x3c)
  t371 = (v8194 >> (zext<64>(extract<7:0>(v8203)) & 0x3f))
  t372 = (v8210 ^ v8188)
  t373 = (v8217 * v8184)
  t374 = (v8224 ^ v8182)
  t375 = concat(extract<63:8>(v8122), 0x0)
  t376 = (v8239 * v8228)
  t377 = (v8245 ^ v8182)
  t378 = (v8247 ^ v8241)
  t379 = (v8261 * v8228)
  t380 = (v8267 - v8263)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2050)
  t389 = extract<55:48>(v2050)
  t390 = extract<47:40>(v2050)
  t391 = extract<39:32>(v2050)
  t392 = extract<31:24>(v2050)
  t393 = extract<23:16>(v2050)
  t394 = extract<15:8>(v2050)
  t395 = extract<63:56>(v2054)
  t396 = extract<55:48>(v2054)
  t397 = extract<47:40>(v2054)
  t398 = extract<39:32>(v2054)
  t399 = extract<31:24>(v2054)
  t400 = extract<23:16>(v2054)
  t401 = extract<15:8>(v2054)
  t402 = extract<63:56>(v2058)
  t403 = extract<55:48>(v2058)
  t404 = extract<47:40>(v2058)
  t405 = extract<39:32>(v2058)
  t406 = extract<31:24>(v2058)
  t407 = extract<23:16>(v2058)
  t408 = extract<15:8>(v2058)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2053)
  t424 = extract<55:48>(v2053)
  t425 = extract<47:40>(v2053)
  t426 = extract<39:32>(v2053)
  t427 = extract<31:24>(v2053)
  t428 = extract<23:16>(v2053)
  t429 = extract<15:8>(v2053)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2403)
  t445 = extract<55:48>(v2403)
  t446 = extract<47:40>(v2403)
  t447 = extract<39:32>(v2403)
  t448 = extract<31:24>(v2403)
  t449 = extract<23:16>(v2403)
  t450 = extract<15:8>(v2403)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v3022)
  t466 = extract<55:48>(v3022)
  t467 = extract<47:40>(v3022)
  t468 = extract<39:32>(v3022)
  t469 = extract<31:24>(v3022)
  t470 = extract<23:16>(v3022)
  t471 = extract<15:8>(v3022)
  t472 = extract<31:0>(v3037)
  t473 = (v3041 & 0x7ffffff)
  t474 = -(v3044)
  t475 = extract<63:56>(v3120)
  t476 = extract<55:48>(v3120)
  t477 = extract<47:40>(v3120)
  t478 = extract<39:32>(v3120)
  t479 = extract<31:24>(v3120)
  t480 = extract<23:16>(v3120)
  t481 = extract<15:8>(v3120)
  t482 = extract<63:56>(v3133)
  t483 = extract<55:48>(v3133)
  t484 = extract<47:40>(v3133)
  t485 = extract<39:32>(v3133)
  t486 = extract<31:24>(v3133)
  t487 = extract<23:16>(v3133)
  t488 = extract<15:8>(v3133)
  t489 = extract<63:56>(v3159)
  t490 = extract<55:48>(v3159)
  t491 = extract<47:40>(v3159)
  t492 = extract<39:32>(v3159)
  t493 = extract<31:24>(v3159)
  t494 = extract<23:16>(v3159)
  t495 = extract<15:8>(v3159)
  t496 = extract<63:56>(v3198)
  t497 = extract<55:48>(v3198)
  t498 = extract<47:40>(v3198)
  t499 = extract<39:32>(v3198)
  t500 = extract<31:24>(v3198)
  t501 = extract<23:16>(v3198)
  t502 = extract<15:8>(v3198)
  t503 = extract<63:56>(v3211)
  t504 = extract<55:48>(v3211)
  t505 = extract<47:40>(v3211)
  t506 = extract<39:32>(v3211)
  t507 = extract<31:24>(v3211)
  t508 = extract<23:16>(v3211)
  t509 = extract<15:8>(v3211)
  t510 = extract<63:56>(v3237)
  t511 = extract<55:48>(v3237)
  t512 = extract<47:40>(v3237)
  t513 = extract<39:32>(v3237)
  t514 = extract<31:24>(v3237)
  t515 = extract<23:16>(v3237)
  t516 = extract<15:8>(v3237)
  t517 = (extract<31:0>(v3072) + extract<31:0>(v3094))
  t518 = (0x7ffffff & v3274)
  t519 = extract<31:0>(v3320)
  t520 = -(v3291)
  t521 = (v3274 & 0x7ffffff)
  t522 = (extract<31:0>(v3367) & extract<31:0>(v3094))
  t523 = (v3369 | extract<31:0>(v3351))
  t524 = (v3377 + v3327)
  t525 = extract<63:56>(v3410)
  t526 = extract<55:48>(v3410)
  t527 = extract<47:40>(v3410)
  t528 = extract<39:32>(v3410)
  t529 = extract<31:24>(v3410)
  t530 = extract<23:16>(v3410)
  t531 = extract<15:8>(v3410)
  t532 = extract<31:24>(v3608)
  t533 = extract<23:16>(v3608)
  t534 = extract<15:8>(v3608)
  t535 = extract<31:0>(v3608)
  t536 = zext<?>(v3663)
  t537 = extract<63:56>(v3815)
  t538 = extract<55:48>(v3815)
  t539 = extract<47:40>(v3815)
  t540 = extract<39:32>(v3815)
  t541 = extract<31:24>(v3814)
  t542 = extract<23:16>(v3814)
  t543 = extract<15:8>(v3814)
  t544 = extract<63:56>(v3608)
  t545 = extract<55:48>(v3608)
  t546 = extract<47:40>(v3608)
  t547 = extract<39:32>(v3608)
  t548 = extract<31:0>((0x45 + v3910))
  t549 = (v4012 & 0x1fffff)
  t550 = (v4015 - 0x45)
  t551 = (extract<31:0>(v4025) + extract<31:0>(v4047))
  t552 = extract<63:56>(v4023)
  t553 = extract<55:48>(v4023)
  t554 = extract<47:40>(v4023)
  t555 = extract<39:32>(v4023)
  t556 = extract<31:24>(v4023)
  t557 = extract<23:16>(v4023)
  t558 = extract<15:8>(v4023)
  t559 = (v4049 & 0x1fffff)
  t560 = (extract<31:0>(v4110) & extract<31:0>(v4047))
  t561 = (v4112 + extract<31:0>(v4089))
  t562 = (v4049 | v4120)
  t563 = (v4138 & 0x1fffff)
  t564 = ((((v4041 == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4162))
  t565 = zext<?>(v4192)
  t566 = extract<63:56>(v4301)
  t567 = extract<55:48>(v4301)
  t568 = extract<47:40>(v4301)
  t569 = extract<39:32>(v4301)
  t570 = extract<31:24>(v4301)
  t571 = extract<23:16>(v4301)
  t572 = extract<15:8>(v4301)
  t573 = extract<63:56>(v4562)
  t574 = extract<55:48>(v4562)
  t575 = extract<47:40>(v4562)
  t576 = extract<39:32>(v4562)
  t577 = extract<31:24>(v4562)
  t578 = extract<23:16>(v4562)
  t579 = extract<15:8>(v4562)
  t580 = (v4657 - v4664)
  t581 = (extract<31:0>(v4676) & extract<31:0>(v4604))
  t582 = extract<63:56>(v4679)
  t583 = extract<55:48>(v4679)
  t584 = extract<47:40>(v4679)
  t585 = extract<39:32>(v4679)
  t586 = extract<31:24>(v4678)
  t587 = extract<23:16>(v4678)
  t588 = extract<15:8>(v4678)
  t589 = (v5442 - v5449)
  t590 = (((v5380 == 1) ? 0x1 : 0x0) & 0x1)
  t591 = zext<?>(v5508)
  t592 = (extract<31:0>(v5466) & v5509)
  t593 = extract<63:56>(v5531)
  t594 = extract<55:48>(v5531)
  t595 = extract<47:40>(v5531)
  t596 = extract<39:32>(v5531)
  t597 = extract<31:24>(v5531)
  t598 = extract<23:16>(v5531)
  t599 = extract<15:8>(v5531)
  t600 = extract<63:56>(v6036)
  t601 = extract<55:48>(v6036)
  t602 = extract<47:40>(v6036)
  t603 = extract<39:32>(v6036)
  t604 = extract<31:24>(v6036)
  t605 = extract<23:16>(v6036)
  t606 = extract<15:8>(v6036)
  t607 = extract<63:56>(v6364)
  t608 = extract<55:48>(v6364)
  t609 = extract<47:40>(v6364)
  t610 = extract<39:32>(v6364)
  t611 = extract<31:24>(v6364)
  t612 = extract<23:16>(v6364)
  t613 = extract<15:8>(v6364)
  t614 = extract<63:56>(v6336)
  t615 = extract<55:48>(v6336)
  t616 = extract<47:40>(v6336)
  t617 = extract<39:32>(v6336)
  t618 = extract<31:24>(v5512)
  t619 = extract<23:16>(v5512)
  t620 = extract<15:8>(v5512)
  t621 = extract<63:56>(v6439)
  t622 = extract<55:48>(v6439)
  t623 = extract<47:40>(v6439)
  t624 = extract<39:32>(v6439)
  t625 = extract<31:24>(v6439)
  t626 = extract<23:16>(v6439)
  t627 = extract<15:8>(v6439)
  t628 = extract<63:56>(v6592)
  t629 = extract<55:48>(v6592)
  t630 = extract<47:40>(v6592)
  t631 = extract<39:32>(v6592)
  t632 = extract<31:24>(v6592)
  t633 = extract<23:16>(v6592)
  t634 = extract<15:8>(v6592)
  t635 = extract<63:56>(v6733)
  t636 = extract<55:48>(v6733)
  t637 = extract<47:40>(v6733)
  t638 = extract<39:32>(v6733)
  t639 = extract<31:24>(v6733)
  t640 = extract<23:16>(v6733)
  t641 = extract<15:8>(v6733)
  t642 = extract<63:56>(v6768)
  t643 = extract<55:48>(v6768)
  t644 = extract<47:40>(v6768)
  t645 = extract<39:32>(v6768)
  t646 = extract<31:24>(v6768)
  t647 = extract<23:16>(v6768)
  t648 = extract<15:8>(v6768)
  t649 = extract<63:56>(v6869)
  t650 = extract<55:48>(v6869)
  t651 = extract<47:40>(v6869)
  t652 = extract<39:32>(v6869)
  t653 = extract<31:24>(v6869)
  t654 = extract<23:16>(v6869)
  t655 = extract<15:8>(v6869)
  t656 = extract<63:56>(v7006)
  t657 = extract<55:48>(v7006)
  t658 = extract<47:40>(v7006)
  t659 = extract<39:32>(v7006)
  t660 = extract<31:24>(v7006)
  t661 = extract<23:16>(v7006)
  t662 = extract<15:8>(v7006)
  t663 = extract<63:56>(v7027)
  t664 = extract<55:48>(v7027)
  t665 = extract<47:40>(v7027)
  t666 = extract<39:32>(v7027)
  t667 = extract<31:24>(v7027)
  t668 = extract<23:16>(v7027)
  t669 = extract<15:8>(v7027)
  t670 = extract<31:0>(v7042)
  t671 = (v7044 & 0x1ec39)
  t672 = (v7047 + v7047)
  t673 = extract<31:0>((v7042 + v7064))
  t674 = (v7066 & 0x1ffffff)
  t675 = -(v7055)
  t676 = extract<31:0>((v7042 + v7080))
  t677 = (v7088 + 0x101ec39)
  t678 = (v7091 & 0x1ffffff)
  t679 = (extract<31:0>(v7119) & 0x7ca5b3)
  t680 = (v7071 - 0x101ec39)
  t681 = (v7100 - v7071)
  t682 = (extract<31:0>(v7110) + extract<31:0>(v7149))
  t683 = extract<31:0>((v7169 + v7177))
  t684 = (v7179 & 0x1ffffff)
  t685 = (v7179 - v7126)
  t686 = (v7192 - extract<31:0>(v7166))
  t687 = (0x1ffffff & v7201)
  t688 = (extract<31:0>(v7241) & 0x36aa)
  t689 = (v7168 & 0x1ffffff)
  t690 = (extract<31:0>(v7270) & extract<31:0>(v7149))
  t691 = (v7184 - 0x3e52d9)
  t692 = (extract<31:0>(v7297) | v7272)
  t693 = (v7126 + extract<31:0>(v7166))
  t694 = (extract<31:0>(v7323) & extract<31:0>(v7166))
  t695 = (v7210 - v7184)
  t696 = extract<63:56>(v7350)
  t697 = extract<55:48>(v7350)
  t698 = extract<47:40>(v7350)
  t699 = extract<39:32>(v7350)
  t700 = extract<31:24>(v7350)
  t701 = extract<23:16>(v7350)
  t702 = extract<15:8>(v7350)
  t703 = extract<63:56>(v6245)
  t704 = extract<55:48>(v6245)
  t705 = extract<47:40>(v6245)
  t706 = extract<39:32>(v6245)
  t707 = extract<31:24>(v6245)
  t708 = extract<23:16>(v6245)
  t709 = extract<15:8>(v6245)
  t710 = extract<63:56>(v7374)
  t711 = extract<55:48>(v7374)
  t712 = extract<47:40>(v7374)
  t713 = extract<39:32>(v7374)
  t714 = extract<31:24>(v7374)
  t715 = extract<23:16>(v7374)
  t716 = extract<15:8>(v7374)
  t717 = extract<63:56>(v7387)
  t718 = extract<55:48>(v7387)
  t719 = extract<47:40>(v7387)
  t720 = extract<39:32>(v7387)
  t721 = extract<31:24>(v7387)
  t722 = extract<23:16>(v7387)
  t723 = extract<15:8>(v7387)
  t724 = extract<63:56>(v7400)
  t725 = extract<55:48>(v7400)
  t726 = extract<47:40>(v7400)
  t727 = extract<39:32>(v7400)
  t728 = extract<31:24>(v7400)
  t729 = extract<23:16>(v7400)
  t730 = extract<15:8>(v7400)
  t731 = extract<63:56>(v7413)
  t732 = extract<55:48>(v7413)
  t733 = extract<47:40>(v7413)
  t734 = extract<39:32>(v7413)
  t735 = extract<31:24>(v7413)
  t736 = extract<23:16>(v7413)
  t737 = extract<15:8>(v7413)
  t738 = extract<63:56>(v7426)
  t739 = extract<55:48>(v7426)
  t740 = extract<47:40>(v7426)
  t741 = extract<39:32>(v7426)
  t742 = extract<31:24>(v7426)
  t743 = extract<23:16>(v7426)
  t744 = extract<15:8>(v7426)
  t745 = extract<63:56>(v7439)
  t746 = extract<55:48>(v7439)
  t747 = extract<47:40>(v7439)
  t748 = extract<39:32>(v7439)
  t749 = extract<31:24>(v7439)
  t750 = extract<23:16>(v7439)
  t751 = extract<15:8>(v7439)
  t752 = (extract<31:0>(v7452) | v7325)
  t753 = (v7465 | v7248)
  t754 = (v7299 + extract<31:0>(v7234))
  t755 = (v7481 - v7473)
  t756 = (v7490 + 0x3b55)
  t757 = extract<63:56>(v7672)
  t758 = extract<55:48>(v7672)
  t759 = extract<47:40>(v7672)
  t760 = extract<39:32>(v7672)
  t761 = extract<31:24>(v7672)
  t762 = extract<23:16>(v7672)
  t763 = extract<15:8>(v7672)
  t764 = extract<63:56>(v7815)
  t765 = extract<55:48>(v7815)
  t766 = extract<47:40>(v7815)
  t767 = extract<39:32>(v7815)
  t768 = extract<31:24>(v7815)
  t769 = extract<23:16>(v7815)
  t770 = extract<15:8>(v7815)
  t771 = extract<63:56>(v8092)
  t772 = extract<55:48>(v8092)
  t773 = extract<47:40>(v8092)
  t774 = extract<39:32>(v8092)
  t775 = extract<31:24>(v8092)
  t776 = extract<23:16>(v8092)
  t777 = extract<15:8>(v8092)
  t778 = extract<63:56>(v8122)
  t779 = extract<55:48>(v8122)
  t780 = extract<47:40>(v8122)
  t781 = extract<39:32>(v8122)
  t782 = extract<31:24>(v8122)
  t783 = extract<23:16>(v8122)
  t784 = extract<15:8>(v8122)
  t785 = extract<7:0>(v8263)
  t786 = (0x2 * extract<7:0>(v8263))
  t787 = (0x3 * extract<7:0>(v8263))
  t788 = (0x4 * extract<7:0>(v8263))
  t789 = (0x5 * extract<7:0>(v8263))
  t790 = (0x6 * extract<7:0>(v8263))
  t791 = (0x7 * extract<7:0>(v8263))
  t792 = (0x8 * extract<7:0>(v8263))
  t793 = (0x9 * extract<7:0>(v8263))
  t794 = (0xa * extract<7:0>(v8263))
  t795 = (0xb * extract<7:0>(v8263))
  t796 = (0xc * extract<7:0>(v8263))
  t797 = (0xd * extract<7:0>(v8263))
  t798 = (0xe * extract<7:0>(v8263))
  t799 = (0xf * extract<7:0>(v8263))
  t800 = (0x10 * extract<7:0>(v8263))
  t801 = (0x11 * extract<7:0>(v8263))
  t802 = (0x12 * extract<7:0>(v8263))
  t803 = (0x13 * extract<7:0>(v8263))
  t804 = (0x14 * extract<7:0>(v8263))
  t805 = (0x15 * extract<7:0>(v8263))
  t806 = (0x16 * extract<7:0>(v8263))
  t807 = (0x17 * extract<7:0>(v8263))
  t808 = (0x18 * extract<7:0>(v8263))
  t809 = (0x19 * extract<7:0>(v8263))
  t810 = (0x1a * extract<7:0>(v8263))
  t811 = (0x1b * extract<7:0>(v8263))
  t812 = (0x1c * extract<7:0>(v8263))
  t813 = (0x1d * extract<7:0>(v8263))
  t814 = (0x1e * extract<7:0>(v8263))
  t815 = (0x1f * extract<7:0>(v8263))
  t816 = (0x20 * extract<7:0>(v8263))
  t817 = (0x21 * extract<7:0>(v8263))
  t818 = (0x22 * extract<7:0>(v8263))
  t819 = (0x23 * extract<7:0>(v8263))
  t820 = (0x24 * extract<7:0>(v8263))
  t821 = (0x25 * extract<7:0>(v8263))
  t822 = (0x26 * extract<7:0>(v8263))
  t823 = (0x27 * extract<7:0>(v8263))
  t824 = (0x28 * extract<7:0>(v8263))
  t825 = (0x29 * extract<7:0>(v8263))
  t826 = (0x2a * extract<7:0>(v8263))
  t827 = (0x2b * extract<7:0>(v8263))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283a6c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142053d8a: mov rbp, rsp
    rbp = v2770;

    // 0x142053d94: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142053d9c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142053dc4: mov r8, rdi
    r8 = v2822;

    // 0x142053dcb: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142053e10: sub r10, rdi
    r10 = t1;

    // 0x142053e13: mov rax, r10
    rax = v2903;

    // 0x142053e16: sub rax, rsi
    rax = t2;

    // 0x142053e23: add rdx, rax
    rdx = t3;

    // 0x142053e26: imul rdx, r8
    rdx = v2923;

    // 0x142053e2e: add rsi, rdi
    rsi = t4;

    // 0x142053e31: add rsi, rdx
    rsi = t5;

    // 0x142053e41: mov rax, r10
    rax = v2903;

    // 0x142053e44: sub rax, r9
    rax = t6;

    // 0x142053e51: add rdx, rax
    rdx = t7;

    // 0x142053e54: imul rdx, r8
    rdx = v2983;

    // 0x142053e58: add r9, rdi
    r9 = t8;

    // 0x142053e5b: add r9, rdx
    r9 = t9;

    // 0x142053e64: mov r8, rcx
    r8 = v2792;

    // 0x142053e6a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142053e80: imul rbx, rax
    rbx = t10;

    // 0x142053e84: lea r11d, [rbx + r8]
    r11 = t11;

    // 0x142053e88: and r11d, r14d
    r11 = t12;

    // 0x142053e8b: mov rax, r8
    rax = v3013;

    // 0x142053e97: mov r13, rbx
    r13 = v3037;

    // 0x142053e9a: shr r13, 0x1b
    r13 = t13;

    // 0x142053ea4: seta r15b
    r15 = t14;

    // 0x142053eaf: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142053eba: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142053ec3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142053ed8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142053ee1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142053eed: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142053efc: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142053f08: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142053f20: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142053f41: add r13d, r15d
    r13 = t15;

    // 0x142053f44: add eax, r13d
    rax = t15;

    // 0x142053f47: and r14d, eax
    r14 = t16;

    // 0x142053f4a: shl rax, 0x1b
    rax = t17;

    // 0x142053f4e: or r11, rax
    r11 = t18;

    // 0x142053f55: shr rbx, 0x36
    rbx = t19;

    // 0x142053f59: add ebx, r8d
    rbx = t20;

    // 0x142053f61: seta al
    rax = t21;

    // 0x142053f6d: sete cl
    rcx = t22;

    // 0x142053f70: and ecx, r15d
    rcx = t23;

    // 0x142053f73: or ecx, eax
    rcx = t24;

    // 0x142053f75: add ecx, ebx
    rcx = t25;

    // 0x142053f81: and rax, r11
    rax = t26;

    // 0x142053f84: shl rcx, 0x36
    rcx = t27;

    // 0x142053f88: or rax, rcx
    rax = t28;

    // 0x142053f9c: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x142053fcf: mov r11, r12
    r11 = v3471;

    // 0x142053fd2: mov r13, qword ptr [rbp - 8]
    r13 = v3172;

    // 0x142053fd9: mov rdx, r11
    rdx = v3477;

    // 0x142053fec: mov rdx, rcx
    rdx = v3497;

    // 0x142053fef: imul rdx, r14
    rdx = v3505;

    // 0x14205401c: mov rax, qword ptr [rbp - 0x10]
    rax = v2856;

    // 0x142054020: imul r9, rax
    r9 = v3538;

    // 0x14205402a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2822;

    // 0x14205402e: imul rcx, r9
    rcx = v3576;

    // 0x14205403f: mov rbx, qword ptr [rcx + rbx]
    rbx = v3410;

    // 0x142054050: sub r10, rcx
    r10 = t29;

    // 0x14205405d: add rdx, r10
    rdx = t30;

    // 0x142054060: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3629;

    // 0x142054065: add rcx, rdi
    rcx = t31;

    // 0x142054068: add rcx, rdx
    rcx = t32;

    // 0x1420540a2: sub rdi, r13
    rdi = t33;

    // 0x1420540a5: add rdi, rdx
    rdi = t34;

    // 0x1420540a8: mov rdx, rcx
    rdx = v3685;

    // 0x1420540ab: imul rdx, r14
    rdx = v3718;

    // 0x1420540af: sub rdi, rsi
    rdi = t35;

    // 0x1420540b2: sub rdi, rdx
    rdi = t36;

    // 0x1420540bf: add r8, rdi
    r8 = t37;

    // 0x1420540c8: mov rdi, r13
    rdi = v3475;

    // 0x1420540ce: mov r11, rax
    r11 = v3570;

    // 0x1420540d1: imul r8, rax
    r8 = v3742;

    // 0x1420540d5: sub rcx, r8
    rcx = t38;

    // 0x1420540d8: add rsi, r8
    rsi = t39;

    // 0x1420540db: mov r13, r9
    r13 = v3592;

    // 0x1420540de: imul rcx, r9
    rcx = v3782;

    // 0x1420540e2: add rsi, rcx
    rsi = t40;

    // 0x1420540ef: movzx ecx, byte ptr [rcx + rsi]
    rcx = t41;

    // 0x142054114: mov rcx, rdi
    rcx = v3766;

    // 0x142054117: sub rcx, rbx
    rcx = t42;

    // 0x14205411a: add rdx, rcx
    rdx = t43;

    // 0x14205411d: imul rdx, r14
    rdx = v3857;

    // 0x142054121: sub r12, rbx
    r12 = t44;

    // 0x142054124: mov rsi, r12
    rsi = v3869;

    // 0x142054127: sub rsi, rdx
    rsi = t45;

    // 0x14205412a: add rdx, rbx
    rdx = t46;

    // 0x142054131: imul rsi, r11
    rsi = v3879;

    // 0x142054135: mov r8, qword ptr [rsi + rdx]
    r8 = v3608;

    // 0x142054153: add rsi, rcx
    rsi = t47;

    // 0x142054163: add rdi, rcx
    rdi = t48;

    // 0x142054166: imul rsi, r14
    rsi = v3931;

    // 0x14205416a: sub r12, rsi
    r12 = t49;

    // 0x14205416d: sub rdi, rsi
    rdi = t50;

    // 0x142054170: lea rdx, [rsi + rbx]
    rdx = t51;

    // 0x142054174: imul r12, r11
    r12 = v3960;

    // 0x142054178: add rdx, r12
    rdx = t52;

    // 0x14205417b: sub rdi, r12
    rdi = t53;

    // 0x142054188: add rcx, rdi
    rcx = t54;

    // 0x14205418b: imul rcx, r9
    rcx = v4000;

    // 0x14205418f: lea r9d, [r8 + 0x45]
    r9 = t55;

    // 0x142054193: and r9d, 0x1fffff
    r9 = t56;

    // 0x14205419a: mov r10, r8
    r10 = v3910;

    // 0x14205419d: shr r8, 0x15
    r8 = t57;

    // 0x1420541a7: setb dil
    rdi = t58;

    // 0x1420541ab: add r8d, edi
    r8 = t59;

    // 0x1420541ae: mov rsi, r8
    rsi = v4050;

    // 0x1420541b1: shl rsi, 0x15
    rsi = t60;

    // 0x1420541b5: or r9, rsi
    r9 = t61;

    // 0x1420541b8: mov rsi, r10
    rsi = v4023;

    // 0x1420541bb: mov r11, r10
    r11 = v4023;

    // 0x1420541c5: shr rsi, 0x2a
    rsi = t62;

    // 0x1420541d3: sete r10b
    r10 = t63;

    // 0x1420541d7: and r10d, edi
    r10 = t64;

    // 0x1420541da: add r10d, esi
    r10 = t65;

    // 0x1420541e7: and rsi, r9
    rsi = t66;

    // 0x1420541ea: or r8d, r10d
    r8 = t67;

    // 0x1420541ed: shl r10, 0x2a
    r10 = t68;

    // 0x1420541f1: or rsi, r10
    rsi = t69;

    // 0x1420541f4: mov r9, r11
    r9 = v4076;

    // 0x1420541f7: shr r9, 0x3f
    r9 = t70;

    // 0x142054202: sete r8b
    r8 = t71;

    // 0x142054206: and dil, r8b
    rdi = t72;

    // 0x142054209: xor dil, r9b
    rdi = t73;

    // 0x14205420c: movzx edi, dil
    rdi = t74;

    // 0x142054210: shl rdi, 0x3f
    rdi = t75;

    // 0x142054214: btr rsi, 0x3f
    rsi = t76;

    // 0x142054219: or rsi, rdi
    rsi = t77;

    // 0x142054236: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3185;

    // 0x14205423d: sub rdi, rsi
    rdi = t78;

    // 0x142054240: add r8, rdi
    r8 = t79;

    // 0x142054250: add r9, rdi
    r9 = t80;

    // 0x142054253: imul r8, r14
    r8 = v4242;

    // 0x142054257: add rsi, r8
    rsi = t81;

    // 0x14205425a: sub r9, r8
    r9 = t82;

    // 0x142054267: add rdi, r9
    rdi = t83;

    // 0x14205426a: imul rdi, r13
    rdi = v4289;

    // 0x14205426e: add rdi, rsi
    rdi = t84;

    // 0x14205427f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3159;

    // 0x142054283: mov rdi, r9
    rdi = v4322;

    // 0x142054286: xor rdi, rdx
    rdi = t85;

    // 0x142054289: imul rdi, rdx
    rdi = t86;

    // 0x14205428d: mov rcx, rdi
    rcx = v4333;

    // 0x142054290: shr rcx, 0x3c
    rcx = t87;

    // 0x142054294: mov rsi, rdi
    rsi = v4333;

    // 0x142054297: shr rsi, 0x20
    rsi = t88;

    // 0x14205429b: shr rsi, cl
    rsi = t89;

    // 0x14205429e: xor rsi, rdi
    rsi = t90;

    // 0x1420542ab: mov r8, r9
    r8 = v4322;

    // 0x1420542ae: mov r11, r9
    r11 = v4322;

    // 0x1420542b1: xor r8, rdi
    r8 = t91;

    // 0x1420542b4: imul r8, rdi
    r8 = t92;

    // 0x1420542b8: mov rcx, r8
    rcx = v4382;

    // 0x1420542bb: shr rcx, 0x3c
    rcx = t93;

    // 0x1420542bf: mov r9, r8
    r9 = v4382;

    // 0x1420542c2: shr r9, 0x20
    r9 = t94;

    // 0x1420542c6: shr r9, cl
    r9 = t95;

    // 0x1420542c9: imul rsi, rdx
    rsi = t96;

    // 0x1420542cd: xor r9, r8
    r9 = t97;

    // 0x1420542d0: imul r9, rdi
    r9 = t98;

    // 0x1420542d4: mov r10, r9
    r10 = v4422;

    // 0x1420542e1: mov rdi, r11
    rdi = v4373;

    // 0x1420542e4: xor rdi, rdx
    rdi = t99;

    // 0x1420542e7: imul rdi, rdx
    rdi = t100;

    // 0x1420542eb: mov rcx, rdi
    rcx = v4439;

    // 0x1420542ee: shr rcx, 0x3c
    rcx = t101;

    // 0x1420542f2: mov r9, rdi
    r9 = v4439;

    // 0x1420542f5: shr r9, 0x20
    r9 = t102;

    // 0x1420542f9: shr r9, cl
    r9 = t103;

    // 0x1420542fc: xor r9, rdi
    r9 = t104;

    // 0x1420542ff: imul r9, rdx
    r9 = t105;

    // 0x142054303: xor r9, rsi
    r9 = t106;

    // 0x142054310: xor r8, r9
    r8 = t107;

    // 0x14205431d: mov rdi, r11
    rdi = v4373;

    // 0x142054320: xor rdi, rdx
    rdi = t108;

    // 0x142054323: imul rdi, rdx
    rdi = t109;

    // 0x142054327: mov rcx, rdi
    rcx = v4506;

    // 0x14205432a: shr rcx, 0x3c
    rcx = t110;

    // 0x14205432e: mov r9, rdi
    r9 = v4506;

    // 0x142054331: shr r9, 0x20
    r9 = t111;

    // 0x142054335: shr r9, cl
    r9 = t112;

    // 0x142054338: xor r9, rdi
    r9 = t113;

    // 0x14205433b: imul r9, rdx
    r9 = t114;

    // 0x14205433f: xor r9, rsi
    r9 = t115;

    // 0x14205434c: xor rcx, r9
    rcx = t116;

    // 0x14205434f: xor r10, rsi
    r10 = t117;

    // 0x142054363: add rdx, r10
    rdx = t118;

    // 0x142054368: or rcx, r8
    rcx = t119;

    // 0x14205436b: sete dil
    rdi = t120;

    // 0x142054379: mov r9, r11
    r9 = v4373;

    // 0x14205437c: xor r9, r8
    r9 = t121;

    // 0x14205437f: imul r9, r8
    r9 = t122;

    // 0x142054383: mov rcx, r9
    rcx = v4617;

    // 0x142054386: shr rcx, 0x3c
    rcx = t123;

    // 0x14205438a: mov r10, r9
    r10 = v4617;

    // 0x14205438d: shr r10, 0x20
    r10 = t124;

    // 0x142054391: shr r10, cl
    r10 = t125;

    // 0x142054394: xor r10, r9
    r10 = t126;

    // 0x142054397: imul r10, r8
    r10 = t127;

    // 0x14205439b: xor r10, rsi
    r10 = t128;

    // 0x1420543b0: sete cl
    rcx = t129;

    // 0x1420543b3: and ecx, edi
    rcx = t130;

    // 0x1420543b5: mov r11, rcx
    r11 = v4679;

    // 0x1420543c6: mov r12, qword ptr [rbp - 0x38]
    r12 = v3013;

    // 0x1420543ca: mov rsi, r12
    rsi = v4701;

    // 0x1420543cd: xor rsi, r8
    rsi = v4699;

    // 0x1420543d4: mov rcx, rsi
    rcx = v4712;

    // 0x1420543db: mov rdi, rsi
    rdi = v4712;

    // 0x1420543f2: mov r10, r12
    r10 = v4701;

    // 0x1420543f5: xor r10, r9
    r10 = v4748;

    // 0x1420543fc: mov rcx, r10
    rcx = v4759;

    // 0x142054403: mov rsi, r10
    rsi = v4759;

    // 0x142054425: mov r9, r12
    r9 = v4701;

    // 0x142054428: xor r9, r8
    r9 = v4810;

    // 0x14205442f: mov rcx, r9
    rcx = v4821;

    // 0x142054436: mov r10, r9
    r10 = v4821;

    // 0x142054464: imul rdx, r11
    rdx = t131;

    // 0x142054468: mov r13, r15
    r13 = v3430;

    // 0x142054482: sub rdi, rdx
    rdi = t132;

    // 0x142054485: imul rdi, r9
    rdi = v4914;

    // 0x14205449a: mov r10, r12
    r10 = v4701;

    // 0x14205449d: xor r10, r9
    r10 = v4935;

    // 0x1420544a4: mov rcx, r10
    rcx = v4946;

    // 0x1420544ab: mov r11, r10
    r11 = v4946;

    // 0x1420544d6: mov r10, r8
    r10 = v5017;

    // 0x1420544e7: mov r9, r12
    r9 = v4701;

    // 0x1420544ea: xor r9, r8
    r9 = v5023;

    // 0x1420544f1: mov rcx, r9
    rcx = v5034;

    // 0x1420544f8: mov r11, r9
    r11 = v5034;

    // 0x14205451a: add rdi, rdx
    rdi = t133;

    // 0x14205451d: mov rcx, r11
    rcx = v5092;

    // 0x142054520: sub rcx, rdi
    rcx = t134;

    // 0x14205452d: add rbx, rcx
    rbx = t135;

    // 0x142054534: add rbx, rdi
    rbx = v5110;

    // 0x142054541: mov r14, qword ptr [rbp - 0x28]
    r14 = v3608;

    // 0x142054545: mov rdx, r14
    rdx = v5152;

    // 0x142054548: xor rdx, rdi
    rdx = t136;

    // 0x14205454b: imul rdx, rdi
    rdx = t137;

    // 0x14205454f: mov rcx, rdx
    rcx = v5163;

    // 0x142054552: shr rcx, 0x3c
    rcx = t138;

    // 0x142054556: mov rsi, rdx
    rsi = v5163;

    // 0x142054559: shr rsi, 0x20
    rsi = t139;

    // 0x14205455d: shr rsi, cl
    rsi = t140;

    // 0x142054560: xor rsi, rdx
    rsi = t141;

    // 0x14205456d: mov r9, r14
    r9 = v5152;

    // 0x142054570: xor r9, r8
    r9 = t142;

    // 0x142054573: imul r9, r8
    r9 = t143;

    // 0x142054577: mov rcx, r9
    rcx = v5210;

    // 0x14205457a: shr rcx, 0x3c
    rcx = t144;

    // 0x14205457e: mov rdx, r9
    rdx = v5210;

    // 0x142054581: shr rdx, 0x20
    rdx = t145;

    // 0x142054585: shr rdx, cl
    rdx = t146;

    // 0x142054588: imul rsi, rdi
    rsi = t147;

    // 0x14205458c: xor rdx, r9
    rdx = t148;

    // 0x14205458f: imul rdx, r8
    rdx = t149;

    // 0x142054593: xor rsi, rdx
    rsi = t150;

    // 0x1420545a0: mov r8, r14
    r8 = v5152;

    // 0x1420545a3: xor r8, rdi
    r8 = t151;

    // 0x1420545a6: imul r8, rdi
    r8 = t152;

    // 0x1420545aa: mov rcx, r8
    rcx = v5272;

    // 0x1420545ad: shr rcx, 0x3c
    rcx = t153;

    // 0x1420545b1: mov r9, r8
    r9 = v5272;

    // 0x1420545b4: shr r9, 0x20
    r9 = t154;

    // 0x1420545b8: shr r9, cl
    r9 = t155;

    // 0x1420545c5: xor rcx, rsi
    rcx = t156;

    // 0x1420545c8: xor r9, r8
    r9 = t157;

    // 0x1420545cb: imul r9, rdi
    r9 = t158;

    // 0x1420545cf: xor r9, rdx
    r9 = t159;

    // 0x1420545dc: xor rdi, r9
    rdi = t160;

    // 0x1420545e2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x1420545f3: sub rsi, rbx
    rsi = t161;

    // 0x1420545fe: imul rsi, rax
    rsi = v5350;

    // 0x142054602: or rdi, rcx
    rdi = t162;

    // 0x142054605: sete dil
    rdi = t163;

    // 0x142054609: and dil, r9b
    rdi = t164;

    // 0x142054616: mov r9, r14
    r9 = v5152;

    // 0x142054619: xor r9, r8
    r9 = t165;

    // 0x14205461c: imul r9, r8
    r9 = t166;

    // 0x142054620: mov rcx, r9
    rcx = v5402;

    // 0x142054623: shr rcx, 0x3c
    rcx = t167;

    // 0x142054627: mov r10, r9
    r10 = v5402;

    // 0x14205462a: shr r10, 0x20
    r10 = t168;

    // 0x14205462e: shr r10, cl
    r10 = t169;

    // 0x142054631: xor r10, r9
    r10 = t170;

    // 0x142054634: imul r10, r8
    r10 = t171;

    // 0x142054638: xor r10, rdx
    r10 = t172;

    // 0x14205464b: sete r12b
    r12 = t173;

    // 0x142054659: mov r9, r14
    r9 = v5152;

    // 0x14205465c: xor r9, r8
    r9 = t174;

    // 0x14205465f: imul r9, r8
    r9 = t175;

    // 0x142054663: mov rcx, r9
    rcx = v5479;

    // 0x142054666: shr rcx, 0x3c
    rcx = t176;

    // 0x14205466a: mov rax, r9
    rax = v5479;

    // 0x14205466d: shr rax, 0x20
    rax = t177;

    // 0x142054671: shr rax, cl
    rax = t178;

    // 0x142054674: movzx ecx, dil
    rcx = t179;

    // 0x142054678: and r12d, ecx
    r12 = t180;

    // 0x14205467b: xor rax, r9
    rax = t181;

    // 0x14205467e: imul rax, r8
    rax = t182;

    // 0x142054682: xor rax, rdx
    rax = t183;

    // 0x14205468c: mov r8, rax
    r8 = v5531;

    // 0x14205468f: sub r8, rbx
    r8 = t184;

    // 0x142054692: sub r8, rsi
    r8 = t185;

    // 0x14205469f: mov rax, qword ptr [rbp - 0x48]
    rax = v3146;

    // 0x1420546a3: mov r10, rax
    r10 = v5569;

    // 0x1420546ad: mov rcx, r10
    rcx = v5580;

    // 0x1420546b4: mov rdi, r10
    rdi = v5580;

    // 0x1420546c8: add rdx, r8
    rdx = t186;

    // 0x1420546dc: mov r9, rax
    r9 = v5569;

    // 0x1420546e6: mov rcx, r9
    rcx = v5641;

    // 0x1420546ed: mov r10, r9
    r10 = v5641;

    // 0x142054718: mov r11, rax
    r11 = v5569;

    // 0x142054722: mov rcx, r11
    rcx = v5708;

    // 0x142054729: mov r9, r11
    r9 = v5708;

    // 0x142054747: mov r11, rax
    r11 = v5569;

    // 0x142054751: mov rcx, r11
    rcx = v5766;

    // 0x142054758: mov r14, r11
    r14 = v5766;

    // 0x142054789: imul rdx, r12
    rdx = t187;

    // 0x14205478d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2822;

    // 0x142054797: lea r8, [rsi + rdx]
    r8 = t188;

    // 0x14205479b: add r8, rbx
    r8 = t189;

    // 0x1420547a8: sub r9, r8
    r9 = t190;

    // 0x1420547b3: imul r9, r11
    r9 = v5865;

    // 0x1420547d8: mov rcx, rax
    rcx = v5917;

    // 0x1420547df: mov r11, rax
    r11 = v5917;

    // 0x1420547f3: sub r11, rbx
    r11 = t191;

    // 0x1420547f6: sub r11, rsi
    r11 = t192;

    // 0x1420547f9: sub r11, rdx
    r11 = t193;

    // 0x1420547fc: sub r11, r9
    r11 = t194;

    // 0x142054809: add rax, r11
    rax = t195;

    // 0x14205480c: add r8, qword ptr [rbp - 0x98]
    r8 = t196;

    // 0x142054813: add r8, r9
    r8 = t197;

    // 0x142054820: add rcx, r8
    rcx = t198;

    // 0x142054827: add rcx, rax
    rcx = v6024;

    // 0x142054838: mov rdi, r13
    rdi = v4890;

    // 0x14205483e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3120;

    // 0x142054842: mov rdx, qword ptr [rbp - 8]
    rdx = v3172;

    // 0x142054846: sub rdx, rsi
    rdx = t199;

    // 0x142054849: add rdx, rax
    rdx = t200;

    // 0x142054856: add rax, rdx
    rax = t201;

    // 0x142054859: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5063;

    // 0x14205485d: or rdx, qword ptr [rbp - 0x88]
    rdx = v4894;

    // 0x142054864: imul rax, rdx
    rax = v6088;

    // 0x142054868: mov r8, rdx
    r8 = v6098;

    // 0x142054875: imul r13, rsi
    r13 = t202;

    // 0x142054879: sub r13, rax
    r13 = t203;

    // 0x14205487c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5358;

    // 0x142054880: imul r13, rbx
    r13 = v6117;

    // 0x142054884: add r13, rax
    r13 = t204;

    // 0x1420548a1: lea rax, [rsi + r13]
    rax = t205;

    // 0x1420548a5: neg r13
    r13 = t206;

    // 0x1420548a8: mov r14, r12
    r14 = v5513;

    // 0x1420548ab: mov rdx, r12
    rdx = v5513;

    // 0x1420548ae: imul rdx, r13
    rdx = t207;

    // 0x1420548b2: sub r13, rsi
    r13 = t208;

    // 0x1420548b5: xor rcx, qword ptr [rbp - 0x40]
    rcx = t209;

    // 0x1420548b9: add r13, rcx
    r13 = t210;

    // 0x1420548bc: add rax, rdx
    rax = t211;

    // 0x1420548bf: sub r13, rdx
    r13 = t212;

    // 0x1420548c2: mov rdi, r15
    rdi = v5901;

    // 0x1420548cc: mov rcx, r15
    rcx = v5901;

    // 0x1420548cf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5873;

    // 0x1420548d3: or rcx, rdx
    rcx = v6230;

    // 0x1420548d6: imul r13, rcx
    r13 = v6207;

    // 0x1420548da: mov r9, rcx
    r9 = v6232;

    // 0x1420548dd: add r13, rax
    r13 = t213;

    // 0x1420548e0: mov r11, qword ptr [rbp - 0x68]
    r11 = v3022;

    // 0x1420548e4: mov rax, r11
    rax = v6253;

    // 0x1420548e7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3608;

    // 0x1420548eb: sub rax, rcx
    rax = t214;

    // 0x1420548ee: imul rax, r8
    rax = v6259;

    // 0x1420548f6: add rax, rcx
    rax = t215;

    // 0x142054903: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3133;

    // 0x14205490a: imul r10, rcx
    r10 = t216;

    // 0x14205490e: sub r10, rax
    r10 = t217;

    // 0x142054911: imul r10, rbx
    r10 = v6298;

    // 0x142054915: mov r12, rbx
    r12 = v6125;

    // 0x142054918: sub rcx, rax
    rcx = t218;

    // 0x14205491b: sub rcx, r10
    rcx = t219;

    // 0x14205491e: add r10, rax
    r10 = t220;

    // 0x142054921: mov rax, r14
    rax = v6168;

    // 0x142054924: mov r15, r14
    r15 = v6168;

    // 0x142054927: or r15, r9
    r15 = t221;

    // 0x14205492a: mov r14, r9
    r14 = v6243;

    // 0x142054931: imul rcx, r15
    rcx = t222;

    // 0x142054935: add r10, rcx
    r10 = t223;

    // 0x14205493c: mov rcx, r8
    rcx = v6109;

    // 0x14205493f: or rcx, qword ptr [rbp - 0x20]
    rcx = t224;

    // 0x142054943: or rdx, rbx
    rdx = v6230;

    // 0x142054946: or rdx, rdi
    rdx = v6392;

    // 0x142054949: or rdx, rcx
    rdx = t225;

    // 0x14205494c: or rdx, rax
    rdx = t226;

    // 0x14205495d: imul rsi, rdx
    rsi = t227;

    // 0x14205496b: add rdi, rsi
    rdi = t228;

    // 0x142054980: imul r10, r11
    r10 = t229;

    // 0x142054984: mov rdi, rcx
    rdi = v6385;

    // 0x142054987: imul rdi, r11
    rdi = t230;

    // 0x142054995: mov rsi, rdi
    rsi = v6468;

    // 0x142054998: imul rsi, r8
    rsi = t231;

    // 0x14205499c: add rsi, r10
    rsi = t232;

    // 0x1420549a9: imul r10, qword ptr [rbp - 0xd8]
    r10 = t233;

    // 0x1420549b5: imul rbx, r11
    rbx = t234;

    // 0x1420549b9: add r10, rbx
    r10 = t235;

    // 0x1420549bc: imul rdi, r9
    rdi = t236;

    // 0x1420549c0: add r10, rdi
    r10 = t237;

    // 0x1420549c3: imul r10, r12
    r10 = v6512;

    // 0x1420549c7: add rsi, r10
    rsi = t238;

    // 0x1420549ca: sub rdi, r10
    rdi = t239;

    // 0x1420549d7: mov r10, r11
    r10 = v6253;

    // 0x1420549da: imul r9, r11
    r9 = t240;

    // 0x1420549de: imul r10, r8
    r10 = t241;

    // 0x1420549e2: add r9, rdi
    r9 = t242;

    // 0x1420549e5: add r10, rdi
    r10 = t243;

    // 0x1420549e8: imul r9, rax
    r9 = t244;

    // 0x1420549ec: add rsi, r9
    rsi = t245;

    // 0x1420549ef: sub r10, r9
    r10 = t246;

    // 0x1420549f2: imul r10, r14
    r10 = v6580;

    // 0x1420549f6: add r10, rsi
    r10 = t247;

    // 0x142054a0b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3013;

    // 0x142054a13: mov rdi, rcx
    rdi = v6385;

    // 0x142054a24: mov rsi, rdi
    rsi = v6623;

    // 0x142054a2b: add rsi, r10
    rsi = v6617;

    // 0x142054a35: mov r10, r14
    r10 = v6615;

    // 0x142054a3b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3815;

    // 0x142054a42: or r10, r11
    r10 = v6654;

    // 0x142054a4f: imul rbx, r10
    rbx = t248;

    // 0x142054a5b: add rbx, r10
    rbx = v6665;

    // 0x142054a62: mov rax, r14
    rax = v6615;

    // 0x142054a69: add rbx, rdi
    rbx = v6675;

    // 0x142054a6c: add rax, rdi
    rax = v6683;

    // 0x142054a6f: imul rbx, r12
    rbx = v6693;

    // 0x142054a73: add rsi, rbx
    rsi = v6709;

    // 0x142054a76: sub rax, rbx
    rax = t249;

    // 0x142054a79: imul rax, r15
    rax = t250;

    // 0x142054a7d: add rax, rsi
    rax = t251;

    // 0x142054a8e: imul rsi, rdx
    rsi = t252;

    // 0x142054a9c: add rax, rsi
    rax = t253;

    // 0x142054a9f: imul rax, qword ptr [rbp - 0x50]
    rax = t254;

    // 0x142054ab6: mov r9, qword ptr [rbp - 0x40]
    r9 = v3211;

    // 0x142054aba: imul rdi, r9
    rdi = t255;

    // 0x142054abe: imul rcx, r9
    rcx = t256;

    // 0x142054acc: mov rdx, rcx
    rdx = v6793;

    // 0x142054acf: imul rdx, r8
    rdx = t257;

    // 0x142054ad3: add rdx, rdi
    rdx = t258;

    // 0x142054ad6: imul rcx, rsi
    rcx = t259;

    // 0x142054ae4: imul rsi, r9
    rsi = t260;

    // 0x142054ae8: imul r9, r8
    r9 = t261;

    // 0x142054aec: add rsi, rcx
    rsi = t262;

    // 0x142054aef: add r9, rcx
    r9 = t263;

    // 0x142054af2: mov rax, r12
    rax = v6310;

    // 0x142054af5: imul rsi, r12
    rsi = v6827;

    // 0x142054af9: add rdx, rsi
    rdx = t264;

    // 0x142054afc: sub r9, rsi
    r9 = t265;

    // 0x142054aff: imul r9, r15
    r9 = t266;

    // 0x142054b03: add r9, rdx
    r9 = t267;

    // 0x142054b0a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3224;

    // 0x142054b20: add rcx, rsi
    rcx = v6888;

    // 0x142054b3f: add rdx, r8
    rdx = v6916;

    // 0x142054b47: add rcx, rdx
    rcx = v6928;

    // 0x142054b4a: sub r8, rdx
    r8 = v6916;

    // 0x142054b52: add r8, rcx
    r8 = v6932;

    // 0x142054b5c: and rcx, qword ptr [rbp - 0x90]
    rcx = t268;

    // 0x142054b63: or rcx, r11
    rcx = t269;

    // 0x142054b74: imul rdx, rcx
    rdx = t270;

    // 0x142054b78: mov r12, rcx
    r12 = v6969;

    // 0x142054b7b: imul r12, qword ptr [rbp - 0x20]
    r12 = t271;

    // 0x142054b8e: imul r11, r12
    r11 = t272;

    // 0x142054b92: add r11, rdx
    r11 = t273;

    // 0x142054b95: imul rcx, rsi
    rcx = t274;

    // 0x142054b9d: imul r12, rax
    r12 = t275;

    // 0x142054ba1: mov rax, qword ptr [rbp - 8]
    rax = v6439;

    // 0x142054ba5: imul rax, qword ptr [rbp - 0x60]
    rax = t276;

    // 0x142054bae: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4023;

    // 0x142054bb5: mov eax, r10d
    rax = t277;

    // 0x142054bb8: and eax, 0x1ec39
    rax = t278;

    // 0x142054bbd: add eax, eax
    rax = t279;

    // 0x142054bc4: lea ebx, [r10 + rsi]
    rbx = t280;

    // 0x142054bce: and ebx, r9d
    rbx = t281;

    // 0x142054bd1: neg eax
    rax = t282;

    // 0x142054bd3: lea r14d, [r10 + rax]
    r14 = t283;

    // 0x142054bd7: add r14d, 0x101ec39
    r14 = t284;

    // 0x142054bde: and r14d, r9d
    r14 = t285;

    // 0x142054be1: mov rax, r10
    rax = v7042;

    // 0x142054be4: shr rax, 0x19
    rax = t286;

    // 0x142054be8: mov rdx, r10
    rdx = v7042;

    // 0x142054beb: shr rdx, 0x18
    rdx = t287;

    // 0x142054bef: and edx, 0x7ca5b3
    rdx = t288;

    // 0x142054bf9: setb dil
    rdi = t289;

    // 0x142054c02: seta sil
    rsi = t290;

    // 0x142054c06: add eax, edi
    rax = t291;

    // 0x142054c0d: lea r15d, [rax + rcx]
    r15 = t292;

    // 0x142054c11: mov ebx, r15d
    rbx = t292;

    // 0x142054c14: and ebx, r9d
    rbx = t293;

    // 0x142054c17: sub r15d, edx
    r15 = t294;

    // 0x142054c1a: sub r15d, esi
    r15 = t295;

    // 0x142054c1d: and r9d, r15d
    r9 = t296;

    // 0x142054c20: shl r15, 0x19
    r15 = t297;

    // 0x142054c24: or r14, r15
    r14 = t298;

    // 0x142054c27: mov r15, r10
    r15 = v7042;

    // 0x142054c2a: shr r15, 0x32
    r15 = t299;

    // 0x142054c2e: shr r10, 0x31
    r10 = t300;

    // 0x142054c32: and r10d, 0x36aa
    r10 = t301;

    // 0x142054c40: sete cl
    rcx = t302;

    // 0x142054c43: and ecx, edi
    rcx = t303;

    // 0x142054c4e: setb al
    rax = t304;

    // 0x142054c51: or eax, ecx
    rax = t305;

    // 0x142054c55: add edx, esi
    rdx = t306;

    // 0x142054c57: sete cl
    rcx = t307;

    // 0x142054c5a: and ecx, esi
    rcx = t308;

    // 0x142054c61: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x142054c68: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6036;

    // 0x142054c73: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6364;

    // 0x142054c7b: mov rdi, qword ptr [rbp - 8]
    rdi = v7027;

    // 0x142054c83: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6592;

    // 0x142054c8e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6733;

    // 0x142054c99: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6768;

    // 0x142054ca4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6869;

    // 0x142054caf: seta dl
    rdx = t309;

    // 0x142054cb9: or edx, ecx
    rdx = t310;

    // 0x142054cbb: or edx, r10d
    rdx = t311;

    // 0x142054cbe: add eax, r15d
    rax = t312;

    // 0x142054cc1: sub eax, edx
    rax = t313;

    // 0x142054ccd: and rdx, r14
    rdx = t314;

    // 0x142054cd0: add r12, qword ptr [rbp - 0x58]
    r12 = t315;

    // 0x142054cd4: add eax, 0x3b55
    rax = t316;

    // 0x142054cd9: shl rax, 0x32
    rax = t317;

    // 0x142054cdd: add rdx, r12
    rdx = t318;

    // 0x142054ce0: add rdx, rax
    rdx = t319;

    // 0x142054ce3: imul rdx, qword ptr [rbp - 0x48]
    rdx = v7540;

    // 0x142054cf2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3237;

    // 0x142054cf9: imul rax, rcx
    rax = t320;

    // 0x142054cfd: add rax, r12
    rax = t321;

    // 0x142054d00: add rcx, r12
    rcx = t322;

    // 0x142054d03: add r12, qword ptr [rbp - 0x60]
    r12 = t323;

    // 0x142054d07: add r11, rdx
    r11 = t324;

    // 0x142054d0a: sub rax, rdx
    rax = t325;

    // 0x142054d0d: sub rcx, rdx
    rcx = t326;

    // 0x142054d10: sub r12, rdx
    r12 = t327;

    // 0x142054d13: mov r10, qword ptr [rbp - 0x70]
    r10 = v5358;

    // 0x142054d17: imul rax, r10
    rax = v7592;

    // 0x142054d1b: add r11, rax
    r11 = t328;

    // 0x142054d1e: sub rcx, rax
    rcx = t329;

    // 0x142054d21: sub r12, rax
    r12 = t330;

    // 0x142054d24: mov r9, qword ptr [rbp - 0x78]
    r9 = v6336;

    // 0x142054d28: imul rcx, r9
    rcx = t331;

    // 0x142054d2c: add r11, rcx
    r11 = t332;

    // 0x142054d2f: sub r12, rcx
    r12 = t333;

    // 0x142054d32: imul r12, qword ptr [rbp - 0x30]
    r12 = v7660;

    // 0x142054d37: add r12, r11
    r12 = t334;

    // 0x142054d4b: add rax, qword ptr [rbp - 0xe0]
    rax = t335;

    // 0x142054d52: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4679;

    // 0x142054d56: imul rax, rsi
    rax = t336;

    // 0x142054d5a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5092;

    // 0x142054d61: sub rdx, rax
    rdx = t337;

    // 0x142054d6e: add rcx, rdx
    rcx = t338;

    // 0x142054d71: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5063;

    // 0x142054d79: add rcx, rax
    rcx = v7703;

    // 0x142054d86: sub rax, rcx
    rax = t339;

    // 0x142054d89: imul rax, r10
    rax = v7743;

    // 0x142054d8d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5531;

    // 0x142054d94: sub rdx, rcx
    rdx = t340;

    // 0x142054d97: sub rdx, rax
    rdx = t341;

    // 0x142054d9a: mov r8, rdx
    r8 = v7765;

    // 0x142054da7: add rdx, r8
    rdx = t342;

    // 0x142054daa: add rcx, qword ptr [rbp - 0x98]
    rcx = t343;

    // 0x142054db1: add rcx, rax
    rcx = t344;

    // 0x142054dbe: add rax, rcx
    rax = t345;

    // 0x142054dc1: imul rdx, r9
    rdx = t346;

    // 0x142054dc5: add rax, rdx
    rax = t347;

    // 0x142054dd9: imul rax, rsi
    rax = t348;

    // 0x142054de7: imul rdx, rsi
    rdx = t349;

    // 0x142054df5: add rcx, rdx
    rcx = t350;

    // 0x142054df8: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7848;

    // 0x142054e00: sub rdx, rcx
    rdx = t351;

    // 0x142054e0d: add rsi, rdx
    rsi = t352;

    // 0x142054e14: sub rdx, rsi
    rdx = v7860;

    // 0x142054e21: add rdi, rdx
    rdi = t353;

    // 0x142054e24: imul rdi, r10
    rdi = v7892;

    // 0x142054e28: sub rdx, rdi
    rdx = t354;

    // 0x142054e35: add r8, rdx
    r8 = t355;

    // 0x142054e38: imul r8, r9
    r8 = t356;

    // 0x142054e3c: sub rdx, r8
    rdx = t357;

    // 0x142054e49: add r9, rdx
    r9 = t358;

    // 0x142054e4c: imul r9, qword ptr [rbp - 0x10]
    r9 = v7936;

    // 0x142054e51: sub rdx, r9
    rdx = t359;

    // 0x142054e5e: add r10, rdx
    r10 = t360;

    // 0x142054e69: add rax, qword ptr [rbp - 0xa0]
    rax = t361;

    // 0x142054e70: add rax, rcx
    rax = t362;

    // 0x142054e73: add rax, rsi
    rax = v7978;

    // 0x142054e76: add rax, rdi
    rax = t363;

    // 0x142054e79: add rax, r8
    rax = t364;

    // 0x142054e7c: add rax, r9
    rax = t365;

    // 0x142054e7f: add rax, r10
    rax = v8010;

    // 0x142054e8c: add rcx, rax
    rcx = t366;

    // 0x142054e8f: add rcx, qword ptr [rbp - 0x18]
    rcx = t367;

    // 0x142054e93: mov r12, rbx
    r12 = v7348;

    // 0x142054e9d: pop rbp
    rbp = v2057;

    // 0x1403a243a: mov rsp, r12
    rsp = v8044;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6245;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7374;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7387;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7400;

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
    rax = v7413;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7426;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7439;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6952;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7672;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8072;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8072;

    // 0x140016112: imul r9, r8
    r9 = t368;

    // 0x140016116: mov r10, r9
    r10 = v8188;

    // 0x140016119: shr r10, 0x20
    r10 = t369;

    // 0x14001611d: mov rcx, r9
    rcx = v8188;

    // 0x140016120: shr rcx, 0x3c
    rcx = t370;

    // 0x140016124: shr r10, cl
    r10 = t371;

    // 0x140016127: xor r10, r9
    r10 = t372;

    // 0x14001612a: imul r10, r8
    r10 = t373;

    // 0x14001612e: xor r10, rax
    r10 = t374;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t375;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t376;

    // 0x140016155: xor rcx, rax
    rcx = t377;

    // 0x140016158: xor rcx, rdx
    rcx = t378;

    // 0x140016165: imul rax, r10
    rax = t379;

    // 0x140016170: sub rdx, rax
    rdx = t380;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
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
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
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
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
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
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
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
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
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
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t423;
    *(uint8_t*)0x7fff001fef3e = t424;
    *(uint8_t*)0x7fff001fef3d = t425;
    *(uint8_t*)0x7fff001fef3c = t426;
    *(uint8_t*)0x7fff001fef3b = t427;
    *(uint8_t*)0x7fff001fef3a = t428;
    *(uint8_t*)0x7fff001fef39 = t429;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t444;
    *(uint8_t*)0x7fff001fef96 = t445;
    *(uint8_t*)0x7fff001fef95 = t446;
    *(uint8_t*)0x7fff001fef94 = t447;
    *(uint8_t*)0x7fff001fef93 = t448;
    *(uint8_t*)0x7fff001fef92 = t449;
    *(uint8_t*)0x7fff001fef91 = t450;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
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

    // 0x1404017a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283a6d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14283a6e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142053d89: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142053dbd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x170087ea3e6d2e14;

    // 0x142053dc7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x142053de0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59220110a9830d78;

    // 0x142053de7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x142053df5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59220110a9830d77;

    // 0x142053df8: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xfa;
    *(uint8_t*)0x7fff001fed8e = 0xfe;
    *(uint8_t*)0x7fff001fed8d = 0x5d;
    *(uint8_t*)0x7fff001fed8c = 0xf7;
    *(uint8_t*)0x7fff001fed8b = 0x5e;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0xbd;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x142053e2a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x142053e72: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t465;
    *(uint8_t*)0x7fff001fedce = t466;
    *(uint8_t*)0x7fff001fedcd = t467;
    *(uint8_t*)0x7fff001fedcc = t468;
    *(uint8_t*)0x7fff001fedcb = t469;
    *(uint8_t*)0x7fff001fedca = t470;
    *(uint8_t*)0x7fff001fedc9 = t471;
    *(uint64_t*)0x7fff001fedc8 = v3022;

    // 0x142053e84: lea r11d, [rbx + r8]
    *(bytes<0>*)<sym> = t472;

    // 0x142053e88: and r11d, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x142053ea1: cmp ecx, r11d
    *(bytes<0>*)<sym> = t474;

    // 0x142053ea8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x142053eb3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbd;
    *(uint8_t*)0x7fff001fed9e = 0x3b;
    *(uint8_t*)0x7fff001fed9d = 0xb8;
    *(uint8_t*)0x7fff001fed9c = 0x33;
    *(uint8_t*)0x7fff001fed9b = 0x37;
    *(uint8_t*)0x7fff001fed9a = 0x11;
    *(uint8_t*)0x7fff001fed99 = 0x49;
    *(uint64_t*)0x7fff001fed98 = v3107;

    // 0x142053ebf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v3120;

    // 0x142053ec8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t482;
    *(uint8_t*)0x7fff001fed4e = t483;
    *(uint8_t*)0x7fff001fed4d = t484;
    *(uint8_t*)0x7fff001fed4c = t485;
    *(uint8_t*)0x7fff001fed4b = t486;
    *(uint8_t*)0x7fff001fed4a = t487;
    *(uint8_t*)0x7fff001fed49 = t488;
    *(uint64_t*)0x7fff001fed48 = v3133;

    // 0x142053ed4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3146;

    // 0x142053edd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v3159;

    // 0x142053ee9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3172;

    // 0x142053ef5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3185;

    // 0x142053f04: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v3198;

    // 0x142053f10: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint64_t*)0x7fff001fedf0 = v3211;

    // 0x142053f1c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3224;

    // 0x142053f28: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t510;
    *(uint8_t*)0x7fff001feda6 = t511;
    *(uint8_t*)0x7fff001feda5 = t512;
    *(uint8_t*)0x7fff001feda4 = t513;
    *(uint8_t*)0x7fff001feda3 = t514;
    *(uint8_t*)0x7fff001feda2 = t515;
    *(uint8_t*)0x7fff001feda1 = t516;
    *(uint64_t*)0x7fff001feda0 = v3237;

    // 0x142053f39: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x142053f3d: mov qword ptr [rcx + rsi], r8
    *(uint64_t*)0x7fff001fed38 = v3013;

    // 0x142053f41: add r13d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x142053f47: and r14d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x142053f59: add ebx, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x142053f5e: cmp edx, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x142053f66: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t521;

    // 0x142053f70: and ecx, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x142053f73: or ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x142053f75: add ecx, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x142053f8b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t525;
    *(uint8_t*)0x7fff001fed5e = t526;
    *(uint8_t*)0x7fff001fed5d = t527;
    *(uint8_t*)0x7fff001fed5c = t528;
    *(uint8_t*)0x7fff001fed5b = t529;
    *(uint8_t*)0x7fff001fed5a = t530;
    *(uint8_t*)0x7fff001fed59 = t531;
    *(uint64_t*)0x7fff001fed58 = v3410;

    // 0x142053fb3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd82cfa83a61286b0;

    // 0x142053fc4: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fed3f = t525;
    *(uint8_t*)0x7fff001fed3e = t526;
    *(uint8_t*)0x7fff001fed3d = t527;
    *(uint8_t*)0x7fff001fed3c = t528;
    *(uint8_t*)0x7fff001fed3b = t529;
    *(uint8_t*)0x7fff001fed3a = t530;
    *(uint8_t*)0x7fff001fed39 = t531;
    *(uint64_t*)0x7fff001fed38 = v3410;

    // 0x142054075: mov dword ptr [rdx + rcx], ebx
    *(uint8_t*)0x7fff001fed3b = t532;
    *(uint8_t*)0x7fff001fed3a = t533;
    *(uint8_t*)0x7fff001fed39 = t534;
    *(uint32_t*)0x7fff001fed38 = t535;

    // 0x1420540ef: movzx ecx, byte ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t536;

    // 0x1420540f3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t537;
    *(uint8_t*)0x7fff001fed6e = t538;
    *(uint8_t*)0x7fff001fed6d = t539;
    *(uint8_t*)0x7fff001fed6c = t540;
    *(uint8_t*)0x7fff001fed6b = t541;
    *(uint8_t*)0x7fff001fed6a = t542;
    *(uint8_t*)0x7fff001fed69 = t543;
    *(uint64_t*)0x7fff001fed68 = v3815;

    // 0x14205412d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t544;
    *(uint8_t*)0x7fff001fee0e = t545;
    *(uint8_t*)0x7fff001fee0d = t546;
    *(uint8_t*)0x7fff001fee0c = t547;
    *(uint8_t*)0x7fff001fee0b = t532;
    *(uint8_t*)0x7fff001fee0a = t533;
    *(uint8_t*)0x7fff001fee09 = t534;
    *(uint64_t*)0x7fff001fee08 = v3608;

    // 0x14205418f: lea r9d, [r8 + 0x45]
    *(bytes<0>*)<sym> = t548;

    // 0x142054193: and r9d, 0x1fffff
    *(bytes<0>*)<sym> = t549;

    // 0x1420541a3: cmp r9d, 0x45
    *(bytes<0>*)<sym> = t550;

    // 0x1420541ab: add r8d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x1420541be: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t552;
    *(uint8_t*)0x7fff001fed66 = t553;
    *(uint8_t*)0x7fff001fed65 = t554;
    *(uint8_t*)0x7fff001fed64 = t555;
    *(uint8_t*)0x7fff001fed63 = t556;
    *(uint8_t*)0x7fff001fed62 = t557;
    *(uint8_t*)0x7fff001fed61 = t558;
    *(uint64_t*)0x7fff001fed60 = v4023;

    // 0x1420541cc: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t559;

    // 0x1420541d7: and r10d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1420541da: add r10d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1420541ea: or r8d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x1420541fb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t563;

    // 0x14205420c: movzx edi, dil
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x142054271: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = t566;
    *(uint8_t*)0x7fff001ff00e = t567;
    *(uint8_t*)0x7fff001ff00d = t568;
    *(uint8_t*)0x7fff001ff00c = t569;
    *(uint8_t*)0x7fff001ff00b = t570;
    *(uint8_t*)0x7fff001ff00a = t571;
    *(uint8_t*)0x7fff001ff009 = t572;
    *(uint64_t*)0x7fff001ff008 = v4301;

    // 0x142054352: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t573;
    *(uint8_t*)0x7fff001fed56 = t574;
    *(uint8_t*)0x7fff001fed55 = t575;
    *(uint8_t*)0x7fff001fed54 = t576;
    *(uint8_t*)0x7fff001fed53 = t577;
    *(uint8_t*)0x7fff001fed52 = t578;
    *(uint8_t*)0x7fff001fed51 = t579;
    *(uint64_t*)0x7fff001fed50 = v4562;

    // 0x1420543a8: cmp r10, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x1420543b3: and ecx, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1420543b8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t582;
    *(uint8_t*)0x7fff001fee16 = t583;
    *(uint8_t*)0x7fff001fee15 = t584;
    *(uint8_t*)0x7fff001fee14 = t585;
    *(uint8_t*)0x7fff001fee13 = t586;
    *(uint8_t*)0x7fff001fee12 = t587;
    *(uint8_t*)0x7fff001fee11 = t588;
    *(uint64_t*)0x7fff001fee10 = v4679;

    // 0x142054471: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4894;

    // 0x1420544cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5bd49dcd8718f99;

    // 0x142054505: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5063;

    // 0x142054513: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x7b;
    *(uint8_t*)0x7fff001fed76 = 0xc8;
    *(uint8_t*)0x7fff001fed75 = 0x47;
    *(uint8_t*)0x7fff001fed74 = 0xc;
    *(uint8_t*)0x7fff001fed73 = 0x48;
    *(uint8_t*)0x7fff001fed72 = 0x83;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v5092;

    // 0x1420545fa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5358;

    // 0x142054648: cmp r10, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x142054674: movzx ecx, dil
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x142054678: and r12d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x142054685: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v5531;

    // 0x1420547af: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5873;

    // 0x14205482a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v6036;

    // 0x1420548c5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5901;

    // 0x1420548f2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6109;

    // 0x14205492d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6243;

    // 0x142054938: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t607;
    *(uint8_t*)0x7fff001fee0e = t608;
    *(uint8_t*)0x7fff001fee0d = t609;
    *(uint8_t*)0x7fff001fee0c = t610;
    *(uint8_t*)0x7fff001fee0b = t611;
    *(uint8_t*)0x7fff001fee0a = t612;
    *(uint8_t*)0x7fff001fee09 = t613;
    *(uint64_t*)0x7fff001fee08 = v6364;

    // 0x14205494f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v6336;

    // 0x14205496e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t621;
    *(uint8_t*)0x7fff001fee2e = t622;
    *(uint8_t*)0x7fff001fee2d = t623;
    *(uint8_t*)0x7fff001fee2c = t624;
    *(uint8_t*)0x7fff001fee2b = t625;
    *(uint8_t*)0x7fff001fee2a = t626;
    *(uint8_t*)0x7fff001fee29 = t627;
    *(uint64_t*)0x7fff001fee28 = v6439;

    // 0x1420549f9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t628;
    *(uint8_t*)0x7fff001fedce = t629;
    *(uint8_t*)0x7fff001fedcd = t630;
    *(uint8_t*)0x7fff001fedcc = t631;
    *(uint8_t*)0x7fff001fedcb = t632;
    *(uint8_t*)0x7fff001fedca = t633;
    *(uint8_t*)0x7fff001fedc9 = t634;
    *(uint64_t*)0x7fff001fedc8 = v6592;

    // 0x142054a80: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t635;
    *(uint8_t*)0x7fff001fedfe = t636;
    *(uint8_t*)0x7fff001fedfd = t637;
    *(uint8_t*)0x7fff001fedfc = t638;
    *(uint8_t*)0x7fff001fedfb = t639;
    *(uint8_t*)0x7fff001fedfa = t640;
    *(uint8_t*)0x7fff001fedf9 = t641;
    *(uint64_t*)0x7fff001fedf8 = v6733;

    // 0x142054aa4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t642;
    *(uint8_t*)0x7fff001fede6 = t643;
    *(uint8_t*)0x7fff001fede5 = t644;
    *(uint8_t*)0x7fff001fede4 = t645;
    *(uint8_t*)0x7fff001fede3 = t646;
    *(uint8_t*)0x7fff001fede2 = t647;
    *(uint8_t*)0x7fff001fede1 = t648;
    *(uint64_t*)0x7fff001fede0 = v6768;

    // 0x142054b06: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t649;
    *(uint8_t*)0x7fff001fedf6 = t650;
    *(uint8_t*)0x7fff001fedf5 = t651;
    *(uint8_t*)0x7fff001fedf4 = t652;
    *(uint8_t*)0x7fff001fedf3 = t653;
    *(uint8_t*)0x7fff001fedf2 = t654;
    *(uint8_t*)0x7fff001fedf1 = t655;
    *(uint64_t*)0x7fff001fedf0 = v6869;

    // 0x142054b99: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t656;
    *(uint8_t*)0x7fff001fedde = t657;
    *(uint8_t*)0x7fff001feddd = t658;
    *(uint8_t*)0x7fff001feddc = t659;
    *(uint8_t*)0x7fff001feddb = t660;
    *(uint8_t*)0x7fff001fedda = t661;
    *(uint8_t*)0x7fff001fedd9 = t662;
    *(uint64_t*)0x7fff001fedd8 = v7006;

    // 0x142054baa: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t663;
    *(uint8_t*)0x7fff001fee2e = t664;
    *(uint8_t*)0x7fff001fee2d = t665;
    *(uint8_t*)0x7fff001fee2c = t666;
    *(uint8_t*)0x7fff001fee2b = t667;
    *(uint8_t*)0x7fff001fee2a = t668;
    *(uint8_t*)0x7fff001fee29 = t669;
    *(uint64_t*)0x7fff001fee28 = v7027;

    // 0x142054bb5: mov eax, r10d
    *(bytes<0>*)<sym> = t670;

    // 0x142054bb8: and eax, 0x1ec39
    *(bytes<0>*)<sym> = t671;

    // 0x142054bbd: add eax, eax
    *(bytes<0>*)<sym> = t672;

    // 0x142054bc4: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t673;

    // 0x142054bce: and ebx, r9d
    *(bytes<0>*)<sym> = t674;

    // 0x142054bd1: neg eax
    *(bytes<0>*)<sym> = t675;

    // 0x142054bd3: lea r14d, [r10 + rax]
    *(bytes<0>*)<sym> = t676;

    // 0x142054bd7: add r14d, 0x101ec39
    *(bytes<0>*)<sym> = t677;

    // 0x142054bde: and r14d, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x142054bef: and edx, 0x7ca5b3
    *(bytes<0>*)<sym> = t679;

    // 0x142054bf7: cmp ebx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x142054bff: cmp r14d, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x142054c06: add eax, edi
    *(bytes<0>*)<sym> = t682;

    // 0x142054c0d: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t683;

    // 0x142054c14: and ebx, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x142054c17: sub r15d, edx
    *(bytes<0>*)<sym> = t685;

    // 0x142054c1a: sub r15d, esi
    *(bytes<0>*)<sym> = t686;

    // 0x142054c1d: and r9d, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x142054c32: and r10d, 0x36aa
    *(bytes<0>*)<sym> = t688;

    // 0x142054c3b: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t689;

    // 0x142054c43: and ecx, edi
    *(bytes<0>*)<sym> = t690;

    // 0x142054c4c: cmp ebx, edi
    *(bytes<0>*)<sym> = t691;

    // 0x142054c51: or eax, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x142054c55: add edx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x142054c5a: and ecx, esi
    *(bytes<0>*)<sym> = t694;

    // 0x142054c5e: cmp r9d, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x142054c6c: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7350;

    // 0x142054c6f: mov qword ptr [rbx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v6245;

    // 0x142054c77: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t710;
    *(uint8_t*)0x7fff001fee76 = t711;
    *(uint8_t*)0x7fff001fee75 = t712;
    *(uint8_t*)0x7fff001fee74 = t713;
    *(uint8_t*)0x7fff001fee73 = t714;
    *(uint8_t*)0x7fff001fee72 = t715;
    *(uint8_t*)0x7fff001fee71 = t716;
    *(uint64_t*)0x7fff001fee70 = v7374;

    // 0x142054c7f: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t717;
    *(uint8_t*)0x7fff001fee96 = t718;
    *(uint8_t*)0x7fff001fee95 = t719;
    *(uint8_t*)0x7fff001fee94 = t720;
    *(uint8_t*)0x7fff001fee93 = t721;
    *(uint8_t*)0x7fff001fee92 = t722;
    *(uint8_t*)0x7fff001fee91 = t723;
    *(uint64_t*)0x7fff001fee90 = v7387;

    // 0x142054c87: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t724;
    *(uint8_t*)0x7fff001feece = t725;
    *(uint8_t*)0x7fff001feecd = t726;
    *(uint8_t*)0x7fff001feecc = t727;
    *(uint8_t*)0x7fff001feecb = t728;
    *(uint8_t*)0x7fff001feeca = t729;
    *(uint8_t*)0x7fff001feec9 = t730;
    *(uint64_t*)0x7fff001feec8 = v7400;

    // 0x142054c92: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t731;
    *(uint8_t*)0x7fff001fef36 = t732;
    *(uint8_t*)0x7fff001fef35 = t733;
    *(uint8_t*)0x7fff001fef34 = t734;
    *(uint8_t*)0x7fff001fef33 = t735;
    *(uint8_t*)0x7fff001fef32 = t736;
    *(uint8_t*)0x7fff001fef31 = t737;
    *(uint64_t*)0x7fff001fef30 = v7413;

    // 0x142054c9d: mov qword ptr [rbx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t738;
    *(uint8_t*)0x7fff001fef46 = t739;
    *(uint8_t*)0x7fff001fef45 = t740;
    *(uint8_t*)0x7fff001fef44 = t741;
    *(uint8_t*)0x7fff001fef43 = t742;
    *(uint8_t*)0x7fff001fef42 = t743;
    *(uint8_t*)0x7fff001fef41 = t744;
    *(uint64_t*)0x7fff001fef40 = v7426;

    // 0x142054ca8: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t745;
    *(uint8_t*)0x7fff001fef66 = t746;
    *(uint8_t*)0x7fff001fef65 = t747;
    *(uint8_t*)0x7fff001fef64 = t748;
    *(uint8_t*)0x7fff001fef63 = t749;
    *(uint8_t*)0x7fff001fef62 = t750;
    *(uint8_t*)0x7fff001fef61 = t751;
    *(uint64_t*)0x7fff001fef60 = v7439;

    // 0x142054cb2: mov qword ptr [rbx + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6952;

    // 0x142054cb9: or edx, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x142054cbb: or edx, r10d
    *(bytes<0>*)<sym> = t753;

    // 0x142054cbe: add eax, r15d
    *(bytes<0>*)<sym> = t754;

    // 0x142054cc1: sub eax, edx
    *(bytes<0>*)<sym> = t755;

    // 0x142054cd4: add eax, 0x3b55
    *(bytes<0>*)<sym> = t756;

    // 0x142054d3a: mov qword ptr [rbx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v7672;

    // 0x142054dc8: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v7815;

    // 0x1403a243d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2442;

    // 0x1403a244a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1403a244e;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v8092;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v8122;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x64994d15b10a0a40: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t785;
    *(uint8_t*)0x5da19248986d6ba0 = t785;

    // 0x64994d15b10a0a42: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t786;
    *(uint8_t*)0x5da19248986d6ba0 = t786;

    // 0x64994d15b10a0a44: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t787;
    *(uint8_t*)0x5da19248986d6ba0 = t787;

    // 0x64994d15b10a0a46: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t788;
    *(uint8_t*)0x5da19248986d6ba0 = t788;

    // 0x64994d15b10a0a48: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t789;
    *(uint8_t*)0x5da19248986d6ba0 = t789;

    // 0x64994d15b10a0a4a: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t790;
    *(uint8_t*)0x5da19248986d6ba0 = t790;

    // 0x64994d15b10a0a4c: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t791;
    *(uint8_t*)0x5da19248986d6ba0 = t791;

    // 0x64994d15b10a0a4e: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t792;
    *(uint8_t*)0x5da19248986d6ba0 = t792;

    // 0x64994d15b10a0a50: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t793;
    *(uint8_t*)0x5da19248986d6ba0 = t793;

    // 0x64994d15b10a0a52: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t794;
    *(uint8_t*)0x5da19248986d6ba0 = t794;

    // 0x64994d15b10a0a54: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t795;
    *(uint8_t*)0x5da19248986d6ba0 = t795;

    // 0x64994d15b10a0a56: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t796;
    *(uint8_t*)0x5da19248986d6ba0 = t796;

    // 0x64994d15b10a0a58: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t797;
    *(uint8_t*)0x5da19248986d6ba0 = t797;

    // 0x64994d15b10a0a5a: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t798;
    *(uint8_t*)0x5da19248986d6ba0 = t798;

    // 0x64994d15b10a0a5c: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t799;
    *(uint8_t*)0x5da19248986d6ba0 = t799;

    // 0x64994d15b10a0a5e: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t800;
    *(uint8_t*)0x5da19248986d6ba0 = t800;

    // 0x64994d15b10a0a60: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t801;
    *(uint8_t*)0x5da19248986d6ba0 = t801;

    // 0x64994d15b10a0a62: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t802;
    *(uint8_t*)0x5da19248986d6ba0 = t802;

    // 0x64994d15b10a0a64: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t803;
    *(uint8_t*)0x5da19248986d6ba0 = t803;

    // 0x64994d15b10a0a66: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t804;
    *(uint8_t*)0x5da19248986d6ba0 = t804;

    // 0x64994d15b10a0a68: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t805;
    *(uint8_t*)0x5da19248986d6ba0 = t805;

    // 0x64994d15b10a0a6a: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t806;
    *(uint8_t*)0x5da19248986d6ba0 = t806;

    // 0x64994d15b10a0a6c: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t807;
    *(uint8_t*)0x5da19248986d6ba0 = t807;

    // 0x64994d15b10a0a6e: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t808;
    *(uint8_t*)0x5da19248986d6ba0 = t808;

    // 0x64994d15b10a0a70: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t809;
    *(uint8_t*)0x5da19248986d6ba0 = t809;

    // 0x64994d15b10a0a72: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t810;
    *(uint8_t*)0x5da19248986d6ba0 = t810;

    // 0x64994d15b10a0a74: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t811;
    *(uint8_t*)0x5da19248986d6ba0 = t811;

    // 0x64994d15b10a0a76: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t812;
    *(uint8_t*)0x5da19248986d6ba0 = t812;

    // 0x64994d15b10a0a78: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t813;
    *(uint8_t*)0x5da19248986d6ba0 = t813;

    // 0x64994d15b10a0a7a: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t814;
    *(uint8_t*)0x5da19248986d6ba0 = t814;

    // 0x64994d15b10a0a7c: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t815;
    *(uint8_t*)0x5da19248986d6ba0 = t815;

    // 0x64994d15b10a0a7e: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t816;
    *(uint8_t*)0x5da19248986d6ba0 = t816;

    // 0x64994d15b10a0a80: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t817;
    *(uint8_t*)0x5da19248986d6ba0 = t817;

    // 0x64994d15b10a0a82: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t818;
    *(uint8_t*)0x5da19248986d6ba0 = t818;

    // 0x64994d15b10a0a84: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t819;
    *(uint8_t*)0x5da19248986d6ba0 = t819;

    // 0x64994d15b10a0a86: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t820;
    *(uint8_t*)0x5da19248986d6ba0 = t820;

    // 0x64994d15b10a0a88: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t821;
    *(uint8_t*)0x5da19248986d6ba0 = t821;

    // 0x64994d15b10a0a8a: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t822;
    *(uint8_t*)0x5da19248986d6ba0 = t822;

    // 0x64994d15b10a0a8c: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t823;
    *(uint8_t*)0x5da19248986d6ba0 = t823;

    // 0x64994d15b10a0a8e: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t824;
    *(uint8_t*)0x5da19248986d6ba0 = t824;

    // 0x64994d15b10a0a90: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t825;
    *(uint8_t*)0x5da19248986d6ba0 = t825;

    // 0x64994d15b10a0a92: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t826;
    *(uint8_t*)0x5da19248986d6ba0 = t826;

    // 0x64994d15b10a0a94: add byte ptr [rax], al
    *(uint8_t*)0x5da19248986d6ba0 = t827;
    *(uint8_t*)0x5da19248986d6ba0 = t827;
```

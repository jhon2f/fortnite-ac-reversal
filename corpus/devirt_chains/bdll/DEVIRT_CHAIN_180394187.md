# Devirtualized pseudocode — chain bdll_180394187

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180394187` |
| seed | `0xd5edf0a221627727` |
| insns_emulated | `3878` |
| expected_insns | `832` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948bec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 6920 |
| stmts after lifting | 2025 |
| constant-only writes before fold | 1031 |
| constant-only writes after fold  | 1031 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948bee
```

## CSE common sub-expressions

```
    t1 = (v3436 ^ v3434)
    t2 = (v3440 * v3434)
    t3 = (v3451 >> 0x3c)
    t4 = (v3460 >> 0x20)
    t5 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
    t6 = (v3478 ^ v3476)
    t7 = (v3480 * v3476)
    t8 = (v3491 >> 0x3c)
    t9 = (v3502 >> 0x20)
   t10 = (v3504 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t11 = (v3469 ^ v3447)
   t12 = (v3518 * v3434)
   t13 = (v3511 ^ v3487)
   t14 = (v3529 * v3476)
   t15 = (v3536 ^ v3525)
   t16 = (v3547 ^ v3540)
   t17 = (v3558 ^ v3556)
   t18 = (v3560 * v3556)
   t19 = (v3571 >> 0x3c)
   t20 = (v3580 >> 0x20)
   t21 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t22 = (v3589 ^ v3567)
   t23 = (v3596 * v3556)
   t24 = (v3603 ^ v3525)
   t25 = (v3614 ^ v3607)
   t26 = (v3616 | v3549)
   t27 = concat(0x0, ((v3635 == 1) ? 0x1 : 0x0))
   t28 = (v3641 ^ v3639)
   t29 = (v3645 * v3639)
   t30 = (v3656 >> 0x3c)
   t31 = (v3665 >> 0x20)
   t32 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
   t33 = (v3674 ^ v3652)
   t34 = (v3681 * v3639)
   t35 = (v3688 ^ v3525)
   t36 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3713)
   t38 = (v3721 * v3714)
   t39 = (v3723 + v2234)
   t40 = (v3938 ^ v3936)
   t41 = (v3942 * v3936)
   t42 = (v3953 >> 0x3c)
   t43 = (v3962 >> 0x20)
   t44 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t45 = (v3971 ^ v3949)
   t46 = (v3978 * v3936)
   t47 = (v3985 ^ v3525)
   t48 = (v3996 + v3989)
   t49 = (v3998 * v3727)
   t50 = (v4325 - v4297)
   t51 = (v4466 - v4458)
   t52 = (v4476 + v4468)
   t53 = (v4500 ^ v4498)
   t54 = (v4502 * v4498)
   t55 = (v4513 >> 0x3c)
   t56 = (v4522 >> 0x20)
   t57 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t58 = (v4540 ^ v4538)
   t59 = (v4542 * v4538)
   t60 = (v4553 >> 0x3c)
   t61 = (v4562 >> 0x20)
   t62 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t63 = (v4531 ^ v4509)
   t64 = (v4578 * v4498)
   t65 = (v4571 ^ v4549)
   t66 = (v4589 * v4538)
   t67 = (v4596 ^ v4585)
   t68 = (v4607 ^ v4600)
   t69 = (v4618 ^ v4616)
   t70 = (v4620 * v4616)
   t71 = (v4631 >> 0x3c)
   t72 = (v4640 >> 0x20)
   t73 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t74 = (v4649 ^ v4627)
   t75 = (v4656 * v4616)
   t76 = (v4663 ^ v4585)
   t77 = (v4674 ^ v4667)
   t78 = (v4685 ^ v4683)
   t79 = (v4687 * v4683)
   t80 = (v4698 >> 0x3c)
   t81 = (v4707 >> 0x20)
   t82 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t83 = (v4676 | v4609)
   t84 = (v4716 ^ v4694)
   t85 = (v4730 * v4683)
   t86 = (v4737 ^ v4585)
   t87 = (v4748 ^ v4741)
   t88 = (v4768 - v4490)
   t89 = (v4750 | v4723)
   t90 = concat(0x0, ((v4807 == 1) ? 0x1 : 0x0))
   t91 = (v4833 ^ v4831)
   t92 = (v4835 * v4831)
   t93 = (v4846 >> 0x3c)
   t94 = (v4855 >> 0x20)
   t95 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t96 = (v4864 ^ v4842)
   t97 = (v4871 * v4831)
   t98 = (v4878 ^ v4585)
   t99 = (v4882 - v4490)
  t100 = (v4905 + v4897)
  t101 = (v4917 ^ v4915)
  t102 = (v4919 * v4915)
  t103 = (v4930 >> 0x3c)
  t104 = (v4939 >> 0x20)
  t105 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t106 = (v4948 ^ v4926)
  t107 = (v4964 ^ v4962)
  t108 = (v4966 * v4962)
  t109 = (v4977 >> 0x3c)
  t110 = (v4986 >> 0x20)
  t111 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t112 = (v4955 * v4915)
  t113 = (v4995 ^ v4973)
  t114 = (v5006 * v4962)
  t115 = (v5002 ^ v5013)
  t116 = (v5026 ^ v5024)
  t117 = (v5028 * v5024)
  t118 = (v5039 >> 0x3c)
  t119 = (v5048 >> 0x20)
  t120 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
  t121 = (v5064 ^ v5017)
  t122 = (v5057 ^ v5035)
  t123 = (v5073 * v5024)
  t124 = (v5080 ^ v5013)
  t125 = (v5091 ^ v5084)
  t126 = (v5093 | v5066)
  t127 = (v5109 ^ v5107)
  t128 = (v5111 * v5107)
  t129 = (v5122 >> 0x3c)
  t130 = (v5131 >> 0x20)
  t131 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
  t132 = (v5140 ^ v5118)
  t133 = (v5147 * v5107)
  t134 = (v5154 ^ v5013)
  t135 = (v5165 ^ v5158)
  t136 = (v5199 - v5191)
  t137 = (v5167 | v5100)
  t138 = concat(0x0, ((v5238 == 1) ? 0x1 : 0x0))
  t139 = (v3940 ^ v5242)
  t140 = (v5244 * v5242)
  t141 = (v5255 >> 0x3c)
  t142 = (v5264 >> 0x20)
  t143 = (v5268 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
  t144 = (v5275 ^ v5266)
  t145 = (v5295 * v5242)
  t146 = (v5302 ^ v5013)
  t147 = (v5324 - v4490)
  t148 = (v5358 + v5350)
  t149 = (v5191 + v3770)
  t150 = (v5384 + v5376)
  t151 = (v5495 - v5482)
  t152 = (v5610 + v5482)
  t153 = (v5648 - v5646)
  t154 = (v5660 * v5650)
  t155 = (v5646 + v5662)
  t156 = (v5747 - v5666)
  t157 = (v5650 - v5768)
  t158 = (v5786 - v5666)
  t159 = (v5934 ^ v5936)
  t160 = (v5945 - v5938)
  t161 = (v5955 * v5658)
  t162 = (v5938 + v5957)
  t163 = (v5971 - v5961)
  t164 = (v5926 + v5973)
  t165 = (v5947 - v5993)
  t166 = (v6034 ^ v5936)
  t167 = (v6036 - v5961)
  t168 = (v6091 ^ v5936)
  t169 = (v6093 - v5961)
  t170 = (v6207 & v5936)
  t171 = (v6209 + v6209)
  t172 = (v6224 + v5936)
  t173 = (v6226 - v6216)
  t174 = (v6244 & v6246)
  t175 = (v6234 & v6246)
  t176 = (v6262 >> 0x23)
  t177 = (v5936 >> 0x22)
  t178 = zext<?>(v6278)
  t179 = zext<?>(v6294)
  t180 = (v6236 & v6246)
  t181 = zext<?>(v6318)
  t182 = zext<?>(v6327)
  t183 = (v6328 << 0x23)
  t184 = (v6336 | v6303)
  t185 = (v6350 - v6343)
  t186 = (v6360 + v6343)
  t187 = (v6383 - v6385)
  t188 = -(v6385)
  t189 = (v6412 - v6404)
  t190 = (v6404 + v6385)
  t191 = (v6548 - v6544)
  t192 = (v6527 - v6572)
  t193 = (v5969 - v6556)
  t194 = (v6670 - v6668)
  t195 = (v6680 + v6672)
  t196 = (v6735 * v3714)
  t197 = (v6741 + v6737)
  t198 = (v6755 + v6763)
  t199 = (v6779 + v6771)
  t200 = (v6801 + v6793)
  t201 = (v6823 + v6815)
  t202 = (v6837 + v6763)
  t203 = (v6905 + v6897)
  t204 = (v6907 + v5409)
  t205 = (v7151 * v7149)
  t206 = (v7157 >> 0x20)
  t207 = (v7166 >> 0x3c)
  t208 = (v7159 >> (zext<64>(extract<7:0>(v7168)) & 0x3f))
  t209 = (v7175 ^ v7153)
  t210 = (v7186 * v7149)
  t211 = (v7195 ^ v7133)
  t212 = (v7193 * v7199)
  t213 = (v7184 ^ v7133)
  t214 = (v7229 ^ v7225)
  t215 = (v7182 * v7199)
  t216 = (v7141 ^ v7133)
  t217 = (v7247 ^ v7243)
  t218 = (v7139 * v7199)
  t219 = (v7261 ^ v7137)
  t220 = (v7147 * v7199)
  t221 = -(v7272)
  t222 = (v7288 * v7199)
  t223 = -(v7290)
  t224 = (v7306 * v7199)
  t225 = -(v7308)
  t226 = (v7145 * v7199)
  t227 = -(v7324)
  t228 = (v7143 * v7199)
  t229 = (v7344 - v7340)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2247)
  t287 = extract<55:48>(v2247)
  t288 = extract<47:40>(v2247)
  t289 = extract<39:32>(v2247)
  t290 = extract<31:24>(v2247)
  t291 = extract<23:16>(v2247)
  t292 = extract<15:8>(v2247)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = (v3692 - v3699)
  t315 = (extract<31:0>(v3711) & extract<31:0>(v3637))
  t316 = extract<63:56>(v3714)
  t317 = extract<55:48>(v3714)
  t318 = extract<47:40>(v3714)
  t319 = extract<39:32>(v3714)
  t320 = extract<31:24>(v3713)
  t321 = extract<23:16>(v3713)
  t322 = extract<15:8>(v3713)
  t323 = extract<63:56>(v3751)
  t324 = extract<55:48>(v3751)
  t325 = extract<47:40>(v3751)
  t326 = extract<39:32>(v3751)
  t327 = extract<31:24>(v3751)
  t328 = extract<23:16>(v3751)
  t329 = extract<15:8>(v3751)
  t330 = extract<63:56>(v3783)
  t331 = extract<55:48>(v3783)
  t332 = extract<47:40>(v3783)
  t333 = extract<39:32>(v3783)
  t334 = extract<31:24>(v3783)
  t335 = extract<23:16>(v3783)
  t336 = extract<15:8>(v3783)
  t337 = extract<63:56>(v3796)
  t338 = extract<55:48>(v3796)
  t339 = extract<47:40>(v3796)
  t340 = extract<39:32>(v3796)
  t341 = extract<31:24>(v3796)
  t342 = extract<23:16>(v3796)
  t343 = extract<15:8>(v3796)
  t344 = extract<63:56>(v3809)
  t345 = extract<55:48>(v3809)
  t346 = extract<47:40>(v3809)
  t347 = extract<39:32>(v3809)
  t348 = extract<31:24>(v3809)
  t349 = extract<23:16>(v3809)
  t350 = extract<15:8>(v3809)
  t351 = extract<63:56>(v3822)
  t352 = extract<55:48>(v3822)
  t353 = extract<47:40>(v3822)
  t354 = extract<39:32>(v3822)
  t355 = extract<31:24>(v3822)
  t356 = extract<23:16>(v3822)
  t357 = extract<15:8>(v3822)
  t358 = extract<63:56>(v3835)
  t359 = extract<55:48>(v3835)
  t360 = extract<47:40>(v3835)
  t361 = extract<39:32>(v3835)
  t362 = extract<31:24>(v3835)
  t363 = extract<23:16>(v3835)
  t364 = extract<15:8>(v3835)
  t365 = extract<63:56>(v3848)
  t366 = extract<55:48>(v3848)
  t367 = extract<47:40>(v3848)
  t368 = extract<39:32>(v3848)
  t369 = extract<31:24>(v3848)
  t370 = extract<23:16>(v3848)
  t371 = extract<15:8>(v3848)
  t372 = extract<63:56>(v3861)
  t373 = extract<55:48>(v3861)
  t374 = extract<47:40>(v3861)
  t375 = extract<39:32>(v3861)
  t376 = extract<31:24>(v3861)
  t377 = extract<23:16>(v3861)
  t378 = extract<15:8>(v3861)
  t379 = extract<63:56>(v3874)
  t380 = extract<55:48>(v3874)
  t381 = extract<47:40>(v3874)
  t382 = extract<39:32>(v3874)
  t383 = extract<31:24>(v3874)
  t384 = extract<23:16>(v3874)
  t385 = extract<15:8>(v3874)
  t386 = extract<63:56>(v5306)
  t387 = extract<55:48>(v5306)
  t388 = extract<47:40>(v5306)
  t389 = extract<39:32>(v5306)
  t390 = extract<31:24>(v5306)
  t391 = extract<23:16>(v5306)
  t392 = extract<15:8>(v5306)
  t393 = extract<63:56>(v5409)
  t394 = extract<55:48>(v5409)
  t395 = extract<47:40>(v5409)
  t396 = extract<39:32>(v5409)
  t397 = extract<31:24>(v5409)
  t398 = extract<23:16>(v5409)
  t399 = extract<15:8>(v5409)
  t400 = extract<63:56>(v5417)
  t401 = extract<55:48>(v5417)
  t402 = extract<47:40>(v5417)
  t403 = extract<39:32>(v5417)
  t404 = extract<31:24>(v5417)
  t405 = extract<23:16>(v5417)
  t406 = extract<15:8>(v5417)
  t407 = extract<63:56>(v5614)
  t408 = extract<55:48>(v5614)
  t409 = extract<47:40>(v5614)
  t410 = extract<39:32>(v5614)
  t411 = extract<31:24>(v5614)
  t412 = extract<23:16>(v5614)
  t413 = extract<15:8>(v5614)
  t414 = extract<63:56>(v5892)
  t415 = extract<55:48>(v5892)
  t416 = extract<47:40>(v5892)
  t417 = extract<39:32>(v5892)
  t418 = extract<31:24>(v5892)
  t419 = extract<23:16>(v5892)
  t420 = extract<15:8>(v5892)
  t421 = extract<63:56>(v6188)
  t422 = extract<55:48>(v6188)
  t423 = extract<47:40>(v6188)
  t424 = extract<39:32>(v6188)
  t425 = extract<31:24>(v6188)
  t426 = extract<23:16>(v6188)
  t427 = extract<15:8>(v6188)
  t428 = (extract<31:0>(v6271) & 0x1e9be74f)
  t429 = (v6255 - v6248)
  t430 = (extract<31:0>(v6264) + zext<?>(v6288))
  t431 = (v6255 - v6303)
  t432 = (v6294 - (v6278 + zext<?>(v6312)))
  t433 = (v6318 + 0x1f4df3a7)
  t434 = extract<63:56>(v6364)
  t435 = extract<55:48>(v6364)
  t436 = extract<47:40>(v6364)
  t437 = extract<39:32>(v6364)
  t438 = extract<31:24>(v6364)
  t439 = extract<23:16>(v6364)
  t440 = extract<15:8>(v6364)
  t441 = extract<63:56>(v6442)
  t442 = extract<55:48>(v6442)
  t443 = extract<47:40>(v6442)
  t444 = extract<39:32>(v6442)
  t445 = extract<31:24>(v6442)
  t446 = extract<23:16>(v6442)
  t447 = extract<15:8>(v6442)
  t448 = extract<63:56>(v6636)
  t449 = extract<55:48>(v6636)
  t450 = extract<47:40>(v6636)
  t451 = extract<39:32>(v6636)
  t452 = extract<31:24>(v6636)
  t453 = extract<23:16>(v6636)
  t454 = extract<15:8>(v6636)
  t455 = extract<63:56>(v6973)
  t456 = extract<55:48>(v6973)
  t457 = extract<47:40>(v6973)
  t458 = extract<39:32>(v6973)
  t459 = extract<31:24>(v6973)
  t460 = extract<23:16>(v6973)
  t461 = extract<15:8>(v6973)
  t462 = extract<63:56>(v6977)
  t463 = extract<55:48>(v6977)
  t464 = extract<47:40>(v6977)
  t465 = extract<39:32>(v6977)
  t466 = extract<31:24>(v6977)
  t467 = extract<23:16>(v6977)
  t468 = extract<15:8>(v6977)
  t469 = extract<63:56>(v6997)
  t470 = extract<55:48>(v6997)
  t471 = extract<47:40>(v6997)
  t472 = extract<39:32>(v6997)
  t473 = extract<31:24>(v6997)
  t474 = extract<23:16>(v6997)
  t475 = extract<15:8>(v6997)
  t476 = extract<63:56>(v6993)
  t477 = extract<55:48>(v6993)
  t478 = extract<47:40>(v6993)
  t479 = extract<39:32>(v6993)
  t480 = extract<31:24>(v6993)
  t481 = extract<23:16>(v6993)
  t482 = extract<15:8>(v6993)
  t483 = extract<63:56>(v6951)
  t484 = extract<55:48>(v6951)
  t485 = extract<47:40>(v6951)
  t486 = extract<39:32>(v6951)
  t487 = extract<31:24>(v6951)
  t488 = extract<23:16>(v6951)
  t489 = extract<15:8>(v6951)
  t490 = extract<63:56>(v7007)
  t491 = extract<55:48>(v7007)
  t492 = extract<47:40>(v7007)
  t493 = extract<39:32>(v7007)
  t494 = extract<31:24>(v7007)
  t495 = extract<23:16>(v7007)
  t496 = extract<15:8>(v7007)
  t497 = extract<63:56>(v6985)
  t498 = extract<55:48>(v6985)
  t499 = extract<47:40>(v6985)
  t500 = extract<39:32>(v6985)
  t501 = extract<31:24>(v6985)
  t502 = extract<23:16>(v6985)
  t503 = extract<15:8>(v6985)
  t504 = extract<63:56>(v7135)
  t505 = extract<55:48>(v7135)
  t506 = extract<47:40>(v7135)
  t507 = extract<39:32>(v7135)
  t508 = extract<31:24>(v7135)
  t509 = extract<23:16>(v7135)
  t510 = extract<15:8>(v7135)
  t511 = extract<7:0>(v7346)
  t512 = (0x2 * extract<7:0>(v7346))
  t513 = (0x3 * extract<7:0>(v7346))
  t514 = (0x4 * extract<7:0>(v7346))
  t515 = (0x5 * extract<7:0>(v7346))
  t516 = (0x6 * extract<7:0>(v7346))
  t517 = (0x7 * extract<7:0>(v7346))
  t518 = (0x8 * extract<7:0>(v7346))
  t519 = (0x9 * extract<7:0>(v7346))
  t520 = (0xa * extract<7:0>(v7346))
  t521 = (0xb * extract<7:0>(v7346))
  t522 = (0xc * extract<7:0>(v7346))
  t523 = (0xd * extract<7:0>(v7346))
  t524 = (0xe * extract<7:0>(v7346))
  t525 = (0xf * extract<7:0>(v7346))
  t526 = (0x10 * extract<7:0>(v7346))
  t527 = (0x11 * extract<7:0>(v7346))
  t528 = (0x12 * extract<7:0>(v7346))
  t529 = (0x13 * extract<7:0>(v7346))
  t530 = (0x14 * extract<7:0>(v7346))
  t531 = (0x15 * extract<7:0>(v7346))
  t532 = (0x16 * extract<7:0>(v7346))
  t533 = (0x17 * extract<7:0>(v7346))
  t534 = (0x18 * extract<7:0>(v7346))
  t535 = (0x19 * extract<7:0>(v7346))
  t536 = (0x1a * extract<7:0>(v7346))
  t537 = (0x1b * extract<7:0>(v7346))
  t538 = (0x1c * extract<7:0>(v7346))
  t539 = (0x1d * extract<7:0>(v7346))
  t540 = (0x1e * extract<7:0>(v7346))
  t541 = (0x1f * extract<7:0>(v7346))
  t542 = (0x20 * extract<7:0>(v7346))
  t543 = (0x21 * extract<7:0>(v7346))
  t544 = (0x22 * extract<7:0>(v7346))
  t545 = (0x23 * extract<7:0>(v7346))
  t546 = (0x24 * extract<7:0>(v7346))
  t547 = (0x25 * extract<7:0>(v7346))
  t548 = (0x26 * extract<7:0>(v7346))
  t549 = (0x27 * extract<7:0>(v7346))
  t550 = (0x28 * extract<7:0>(v7346))
  t551 = (0x29 * extract<7:0>(v7346))
  t552 = (0x2a * extract<7:0>(v7346))
  t553 = (0x2b * extract<7:0>(v7346))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18103e759: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180638719: mov rbp, rsp
    rbp = v2770;

    // 0x180638723: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18063872b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18063873a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180638771: mov r10, r13
    r10 = v2830;

    // 0x180638774: xor r10, rdx
    r10 = v2832;

    // 0x18063877b: mov rcx, r10
    rcx = v2843;

    // 0x180638782: mov r9, r10
    r9 = v2843;

    // 0x1806387a4: mov r11, r13
    r11 = v2830;

    // 0x1806387a7: xor r11, r10
    r11 = v2893;

    // 0x1806387ae: mov rcx, r11
    rcx = v2904;

    // 0x1806387b5: mov rdx, r11
    rdx = v2904;

    // 0x1806387e5: mov r10, r13
    r10 = v2830;

    // 0x1806387e8: xor r10, r9
    r10 = v2970;

    // 0x1806387ef: mov rcx, r10
    rcx = v2981;

    // 0x1806387f6: mov r11, r10
    r11 = v2981;

    // 0x180638830: mov r10, r13
    r10 = v2830;

    // 0x180638833: xor r10, r9
    r10 = v3058;

    // 0x18063883a: mov rcx, r10
    rcx = v3069;

    // 0x180638841: mov r11, r10
    r11 = v3069;

    // 0x180638873: imul r15, r10
    r15 = v2874;

    // 0x1806388a6: mov rdi, r9
    rdi = v3197;

    // 0x1806388fb: imul rsi, rcx
    rsi = v3306;

    // 0x180638944: add r15, r8
    r15 = v3412;

    // 0x180638947: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180638956: mov r11, rax
    r11 = v3432;

    // 0x180638959: mov rdi, rax
    rdi = v3432;

    // 0x18063895c: xor r11, rsi
    r11 = t1;

    // 0x18063895f: imul r11, rsi
    r11 = t2;

    // 0x180638963: mov rcx, r11
    rcx = v3447;

    // 0x180638966: shr rcx, 0x3c
    rcx = t3;

    // 0x18063896a: mov rax, r11
    rax = v3447;

    // 0x18063896d: shr rax, 0x20
    rax = t4;

    // 0x180638971: shr rax, cl
    rax = t5;

    // 0x18063897e: mov r8, rdi
    r8 = v3438;

    // 0x180638981: xor r8, r14
    r8 = t6;

    // 0x180638984: imul r8, r14
    r8 = t7;

    // 0x180638988: mov rcx, r8
    rcx = v3487;

    // 0x18063898b: shr rcx, 0x3c
    rcx = t8;

    // 0x18063898f: mov r9, r12
    r9 = v2673;

    // 0x180638992: mov r12, r8
    r12 = v3487;

    // 0x180638995: shr r12, 0x20
    r12 = t9;

    // 0x180638999: shr r12, cl
    r12 = t10;

    // 0x18063899c: xor rax, r11
    rax = t11;

    // 0x18063899f: imul rax, rsi
    rax = t12;

    // 0x1806389a3: xor r12, r8
    r12 = t13;

    // 0x1806389a6: imul r12, r14
    r12 = t14;

    // 0x1806389aa: xor r12, rax
    r12 = t15;

    // 0x1806389b7: xor r8, r12
    r8 = t16;

    // 0x1806389c4: mov r11, rdi
    r11 = v3438;

    // 0x1806389c7: xor r11, rsi
    r11 = t17;

    // 0x1806389ca: imul r11, rsi
    r11 = t18;

    // 0x1806389ce: mov rcx, r11
    rcx = v3567;

    // 0x1806389d1: shr rcx, 0x3c
    rcx = t19;

    // 0x1806389d5: mov r14, r11
    r14 = v3567;

    // 0x1806389d8: shr r14, 0x20
    r14 = t20;

    // 0x1806389dc: shr r14, cl
    r14 = t21;

    // 0x1806389df: xor r14, r11
    r14 = t22;

    // 0x1806389e2: imul r14, rsi
    r14 = t23;

    // 0x1806389e6: xor r14, rax
    r14 = t24;

    // 0x1806389f3: xor rcx, r14
    rcx = t25;

    // 0x1806389f8: or rcx, r8
    rcx = t26;

    // 0x1806389fb: sete sil
    rsi = t27;

    // 0x180638a09: mov r11, rdi
    r11 = v3438;

    // 0x180638a0c: mov r12, rdi
    r12 = v3438;

    // 0x180638a0f: xor r11, r8
    r11 = t28;

    // 0x180638a12: imul r11, r8
    r11 = t29;

    // 0x180638a16: mov rcx, r11
    rcx = v3652;

    // 0x180638a19: shr rcx, 0x3c
    rcx = t30;

    // 0x180638a1d: mov r14, r11
    r14 = v3652;

    // 0x180638a20: shr r14, 0x20
    r14 = t31;

    // 0x180638a24: shr r14, cl
    r14 = t32;

    // 0x180638a27: xor r14, r11
    r14 = t33;

    // 0x180638a2a: imul r14, r8
    r14 = t34;

    // 0x180638a2e: xor r14, rax
    r14 = t35;

    // 0x180638a44: sete r8b
    r8 = t36;

    // 0x180638a48: and r8d, esi
    r8 = t37;

    // 0x180638a55: imul rcx, r8
    rcx = t38;

    // 0x180638a59: mov r11, r8
    r11 = v3714;

    // 0x180638a67: add rcx, qword ptr [r9 + 0x50]
    rcx = t39;

    // 0x180638a72: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180638a79: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180638a81: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180638a8c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180638a9a: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180638aa8: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180638ab6: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x180638ac4: mov rcx, qword ptr [r9 + 0x138]
    rcx = v2053;

    // 0x180638ad2: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x180638af2: sub rdi, r15
    rdi = v3891;

    // 0x180638af5: imul rdi, r10
    rdi = v3893;

    // 0x180638af9: sub rbx, r15
    rbx = v3288;

    // 0x180638aff: imul rbx, qword ptr [rbp - 0x30]
    rbx = v3913;

    // 0x180638b12: mov r8, r12
    r8 = v3643;

    // 0x180638b15: mov r14, r12
    r14 = v3643;

    // 0x180638b18: xor r8, rsi
    r8 = t40;

    // 0x180638b1b: imul r8, rsi
    r8 = t41;

    // 0x180638b1f: mov rcx, r8
    rcx = v3949;

    // 0x180638b22: shr rcx, 0x3c
    rcx = t42;

    // 0x180638b26: mov r9, r8
    r9 = v3949;

    // 0x180638b29: shr r9, 0x20
    r9 = t43;

    // 0x180638b2d: shr r9, cl
    r9 = t44;

    // 0x180638b30: xor r9, r8
    r9 = t45;

    // 0x180638b33: imul r9, rsi
    r9 = t46;

    // 0x180638b37: xor r9, rax
    r9 = t47;

    // 0x180638b44: add r10, r9
    r10 = t48;

    // 0x180638b51: mov rax, r15
    rax = v3889;

    // 0x180638b54: xor r15, rsi
    r15 = v4006;

    // 0x180638b5b: mov rcx, r15
    rcx = v4017;

    // 0x180638b62: mov r9, r15
    r9 = v4017;

    // 0x180638b76: mov r12, rax
    r12 = v4008;

    // 0x180638b79: mov rbx, rax
    rbx = v4008;

    // 0x180638b7c: xor r12, r8
    r12 = v4046;

    // 0x180638b83: mov rcx, r12
    rcx = v4059;

    // 0x180638b8a: mov rax, r12
    rax = v4059;

    // 0x180638b91: shr rax, cl
    rax = v4074;

    // 0x180638bbc: mov r9, rbx
    r9 = v4050;

    // 0x180638bbf: xor r9, r8
    r9 = v4126;

    // 0x180638bc6: mov rcx, r9
    rcx = v4137;

    // 0x180638bcd: mov r15, r9
    r15 = v4137;

    // 0x180638bf8: mov r15, rbx
    r15 = v4050;

    // 0x180638bff: xor r15, r8
    r15 = v4193;

    // 0x180638c06: mov rcx, r15
    rcx = v4215;

    // 0x180638c0d: mov r12, r15
    r12 = v4215;

    // 0x180638c31: add rdi, rbx
    rdi = v3901;

    // 0x180638c38: imul r10, r11
    r10 = t49;

    // 0x180638c3c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x180638c57: sub rax, r10
    rax = t50;

    // 0x180638c67: mov rdi, rsi
    rdi = v4353;

    // 0x180638c7b: xor r13, rsi
    r13 = v4366;

    // 0x180638c82: mov rcx, r13
    rcx = v4375;

    // 0x180638c89: mov r8, r13
    r8 = v4375;

    // 0x180638caf: add rax, r10
    rax = v4297;

    // 0x180638cb2: mov rcx, r8
    rcx = v4440;

    // 0x180638cb5: sub rcx, rax
    rcx = t51;

    // 0x180638cc2: add r11, rcx
    r11 = t52;

    // 0x180638cc9: add r11, rax
    r11 = v4458;

    // 0x180638cd6: mov rsi, r14
    rsi = v3940;

    // 0x180638cd9: xor rsi, rdx
    rsi = t53;

    // 0x180638cdc: imul rsi, rdx
    rsi = t54;

    // 0x180638ce0: mov rcx, rsi
    rcx = v4509;

    // 0x180638ce3: shr rcx, 0x3c
    rcx = t55;

    // 0x180638ce7: mov rax, rsi
    rax = v4509;

    // 0x180638cea: shr rax, 0x20
    rax = t56;

    // 0x180638cee: shr rax, cl
    rax = t57;

    // 0x180638cfb: mov r9, r14
    r9 = v3940;

    // 0x180638cfe: xor r9, rdi
    r9 = t58;

    // 0x180638d01: imul r9, rdi
    r9 = t59;

    // 0x180638d05: mov rcx, r9
    rcx = v4549;

    // 0x180638d08: shr rcx, 0x3c
    rcx = t60;

    // 0x180638d0c: mov r10, r9
    r10 = v4549;

    // 0x180638d0f: shr r10, 0x20
    r10 = t61;

    // 0x180638d13: shr r10, cl
    r10 = t62;

    // 0x180638d16: xor rax, rsi
    rax = t63;

    // 0x180638d19: imul rax, rdx
    rax = t64;

    // 0x180638d1d: xor r10, r9
    r10 = t65;

    // 0x180638d20: imul r10, rdi
    r10 = t66;

    // 0x180638d24: xor r10, rax
    r10 = t67;

    // 0x180638d31: xor rdx, r10
    rdx = t68;

    // 0x180638d3e: mov rdi, r14
    rdi = v3940;

    // 0x180638d41: xor rdi, rsi
    rdi = t69;

    // 0x180638d44: imul rdi, rsi
    rdi = t70;

    // 0x180638d48: mov rcx, rdi
    rcx = v4627;

    // 0x180638d4b: shr rcx, 0x3c
    rcx = t71;

    // 0x180638d4f: mov r9, rdi
    r9 = v4627;

    // 0x180638d52: shr r9, 0x20
    r9 = t72;

    // 0x180638d56: shr r9, cl
    r9 = t73;

    // 0x180638d59: xor r9, rdi
    r9 = t74;

    // 0x180638d5c: imul r9, rsi
    r9 = t75;

    // 0x180638d60: xor r9, rax
    r9 = t76;

    // 0x180638d6d: xor rsi, r9
    rsi = t77;

    // 0x180638d7a: mov r9, r14
    r9 = v3940;

    // 0x180638d7d: xor r9, rdi
    r9 = t78;

    // 0x180638d80: imul r9, rdi
    r9 = t79;

    // 0x180638d84: mov rcx, r9
    rcx = v4694;

    // 0x180638d87: shr rcx, 0x3c
    rcx = t80;

    // 0x180638d8b: mov r10, r9
    r10 = v4694;

    // 0x180638d8e: shr r10, 0x20
    r10 = t81;

    // 0x180638d92: shr r10, cl
    r10 = t82;

    // 0x180638d95: or rsi, rdx
    rsi = t83;

    // 0x180638d98: xor r10, r9
    r10 = t84;

    // 0x180638d9b: imul r10, rdi
    r10 = t85;

    // 0x180638d9f: xor r10, rax
    r10 = t86;

    // 0x180638dac: xor rcx, r10
    rcx = t87;

    // 0x180638db1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3197;

    // 0x180638dc2: sub r8, r11
    r8 = t88;

    // 0x180638dd2: or rcx, rsi
    rcx = t89;

    // 0x180638dd5: sete dl
    rdx = t90;

    // 0x180638ddb: mov rdi, r9
    rdi = v4811;

    // 0x180638dec: mov rsi, r14
    rsi = v3940;

    // 0x180638def: xor rsi, rdx
    rsi = t91;

    // 0x180638df2: imul rsi, rdx
    rsi = t92;

    // 0x180638df6: mov rcx, rsi
    rcx = v4842;

    // 0x180638df9: shr rcx, 0x3c
    rcx = t93;

    // 0x180638dfd: mov r9, rsi
    r9 = v4842;

    // 0x180638e00: shr r9, 0x20
    r9 = t94;

    // 0x180638e04: shr r9, cl
    r9 = t95;

    // 0x180638e07: xor r9, rsi
    r9 = t96;

    // 0x180638e0a: imul r9, rdx
    r9 = t97;

    // 0x180638e0e: xor r9, rax
    r9 = t98;

    // 0x180638e11: sub r9, r11
    r9 = t99;

    // 0x180638e14: sub r9, r8
    r9 = v4889;

    // 0x180638e21: add r13, r9
    r13 = t100;

    // 0x180638e2e: mov rdx, r14
    rdx = v3940;

    // 0x180638e31: xor rdx, rsi
    rdx = t101;

    // 0x180638e34: imul rdx, rsi
    rdx = t102;

    // 0x180638e38: mov rcx, rdx
    rcx = v4926;

    // 0x180638e3b: shr rcx, 0x3c
    rcx = t103;

    // 0x180638e3f: mov rax, rdx
    rax = v4926;

    // 0x180638e42: shr rax, 0x20
    rax = t104;

    // 0x180638e46: shr rax, cl
    rax = t105;

    // 0x180638e49: xor rax, rdx
    rax = t106;

    // 0x180638e56: mov r10, r14
    r10 = v3940;

    // 0x180638e59: xor r10, r9
    r10 = t107;

    // 0x180638e5c: imul r10, r9
    r10 = t108;

    // 0x180638e60: mov rcx, r10
    rcx = v4973;

    // 0x180638e63: shr rcx, 0x3c
    rcx = t109;

    // 0x180638e67: mov rdx, r10
    rdx = v4973;

    // 0x180638e6a: shr rdx, 0x20
    rdx = t110;

    // 0x180638e6e: shr rdx, cl
    rdx = t111;

    // 0x180638e71: imul rax, rsi
    rax = t112;

    // 0x180638e75: xor rdx, r10
    rdx = t113;

    // 0x180638e78: imul rdx, r9
    rdx = t114;

    // 0x180638e7c: xor rax, rdx
    rax = t115;

    // 0x180638e89: mov r9, r14
    r9 = v3940;

    // 0x180638e8c: xor r9, rsi
    r9 = t116;

    // 0x180638e8f: imul r9, rsi
    r9 = t117;

    // 0x180638e93: mov rcx, r9
    rcx = v5035;

    // 0x180638e96: shr rcx, 0x3c
    rcx = t118;

    // 0x180638e9a: mov r10, r9
    r10 = v5035;

    // 0x180638e9d: shr r10, 0x20
    r10 = t119;

    // 0x180638ea1: shr r10, cl
    r10 = t120;

    // 0x180638eae: xor rcx, rax
    rcx = t121;

    // 0x180638eb1: xor r10, r9
    r10 = t122;

    // 0x180638eb4: imul r10, rsi
    r10 = t123;

    // 0x180638eb8: xor r10, rdx
    r10 = t124;

    // 0x180638ec5: xor r9, r10
    r9 = t125;

    // 0x180638ec8: or r9, rcx
    r9 = t126;

    // 0x180638ed5: mov rsi, r14
    rsi = v3940;

    // 0x180638ed8: xor rsi, rax
    rsi = t127;

    // 0x180638edb: imul rsi, rax
    rsi = t128;

    // 0x180638edf: mov rcx, rsi
    rcx = v5118;

    // 0x180638ee2: shr rcx, 0x3c
    rcx = t129;

    // 0x180638ee6: mov r10, rsi
    r10 = v5118;

    // 0x180638ee9: shr r10, 0x20
    r10 = t130;

    // 0x180638eed: shr r10, cl
    r10 = t131;

    // 0x180638ef0: xor r10, rsi
    r10 = t132;

    // 0x180638ef3: imul r10, rax
    r10 = t133;

    // 0x180638ef7: xor r10, rdx
    r10 = t134;

    // 0x180638f04: xor rcx, r10
    rcx = t135;

    // 0x180638f0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3348;

    // 0x180638f19: add rax, r11
    rax = v4490;

    // 0x180638f26: sub rsi, rax
    rsi = t136;

    // 0x180638f38: or rcx, r9
    rcx = t137;

    // 0x180638f3b: sete r10b
    r10 = t138;

    // 0x180638f49: xor r14, r12
    r14 = t139;

    // 0x180638f4c: imul r14, r12
    r14 = t140;

    // 0x180638f50: mov rcx, r14
    rcx = v5251;

    // 0x180638f53: shr rcx, 0x3c
    rcx = t141;

    // 0x180638f57: mov r15, r14
    r15 = v5251;

    // 0x180638f5a: mov r9, r14
    r9 = v5251;

    // 0x180638f5d: shr r15, 0x20
    r15 = t142;

    // 0x180638f61: shr r15, cl
    r15 = t143;

    // 0x180638f64: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3921;

    // 0x180638f68: mov r14, qword ptr [rbp - 0x40]
    r14 = v4278;

    // 0x180638f74: xor r15, r9
    r15 = t144;

    // 0x180638f77: imul r15, r12
    r15 = t145;

    // 0x180638f7b: xor r15, rdx
    r15 = t146;

    // 0x180638f82: mov rcx, r15
    rcx = v5306;

    // 0x180638f85: sub rcx, r11
    rcx = t147;

    // 0x180638f88: sub rcx, r8
    rcx = v5326;

    // 0x180638f8b: sub rcx, r13
    rcx = v5334;

    // 0x180638f8e: sub rcx, rsi
    rcx = v5342;

    // 0x180638f9b: add rdx, rcx
    rdx = t148;

    // 0x180638f9e: add rax, qword ptr [rbp - 0x78]
    rax = t149;

    // 0x180638fa2: add rax, rsi
    rax = v5368;

    // 0x180638faf: add rcx, rax
    rcx = t150;

    // 0x180638fba: add rcx, rdx
    rcx = v5386;

    // 0x180638fbd: mov rdi, rcx
    rdi = v5409;

    // 0x180638fce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4050;

    // 0x180638fd2: mov rax, rcx
    rax = v5432;

    // 0x180638fed: or rcx, rdx
    rcx = v5445;

    // 0x180638ff0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2807;

    // 0x180638ff8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3783;

    // 0x180638ffc: sub rdx, rcx
    rdx = t151;

    // 0x18063900c: or r10, rbx
    r10 = v5209;

    // 0x180639013: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3266;

    // 0x180639017: or rbx, rax
    rbx = v5543;

    // 0x18063901e: mov r9, qword ptr [rbp - 0x18]
    r9 = v4778;

    // 0x180639022: or rbx, r9
    rbx = v5545;

    // 0x180639025: mov r15, qword ptr [rbp - 0x38]
    r15 = v4811;

    // 0x180639029: or rbx, r15
    rbx = v5565;

    // 0x18063902c: or r10, rbx
    r10 = v5574;

    // 0x18063902f: mov r12, qword ptr [rbp - 8]
    r12 = v4411;

    // 0x180639033: or r10, r12
    r10 = v5581;

    // 0x18063903a: mov rax, rdx
    rax = v5497;

    // 0x18063903d: imul rax, r10
    rax = v5608;

    // 0x180639041: add rax, rcx
    rax = t152;

    // 0x180639044: mov r13, qword ptr [rbp - 0x98]
    r13 = v3500;

    // 0x180639053: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3835;

    // 0x18063905a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3796;

    // 0x180639061: sub rdi, r8
    rdi = t153;

    // 0x180639064: mov r11, qword ptr [rbp - 0x68]
    r11 = v3714;

    // 0x180639068: mov rdx, r11
    rdx = v5658;

    // 0x18063906b: imul rdx, rdi
    rdx = t154;

    // 0x18063906f: add r8, rdx
    r8 = t155;

    // 0x180639084: add rax, r14
    rax = v5691;

    // 0x1806390a6: sub rsi, r8
    rsi = t156;

    // 0x1806390a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v4307;

    // 0x1806390b1: add rdx, rsi
    rdx = v5662;

    // 0x1806390b4: sub rdi, rdx
    rdi = t157;

    // 0x1806390b7: mov r10, qword ptr [rbp - 0x70]
    r10 = v3874;

    // 0x1806390bb: mov rcx, r10
    rcx = v5784;

    // 0x1806390be: sub rcx, r8
    rcx = t158;

    // 0x1806390c1: lea rdx, [r8 + rsi]
    rdx = v5666;

    // 0x1806390c5: sub rcx, rsi
    rcx = v5788;

    // 0x1806390c8: mov rax, r12
    rax = v5588;

    // 0x1806390cf: add rdx, rax
    rdx = v5796;

    // 0x1806390d2: sub rcx, rax
    rcx = v5798;

    // 0x1806390d5: sub rdi, rax
    rdi = v5776;

    // 0x1806390d8: mov rax, rcx
    rax = v5820;

    // 0x1806390df: mov r12, r9
    r12 = v5563;

    // 0x1806390e2: add rdx, rax
    rdx = v5812;

    // 0x1806390e5: sub rdi, rax
    rdi = v5828;

    // 0x1806390e8: sub rcx, rax
    rcx = v5820;

    // 0x1806390ef: add rdx, rdi
    rdx = v5844;

    // 0x1806390f2: sub rcx, rdi
    rcx = v5860;

    // 0x1806390fa: add rcx, rdx
    rcx = v5872;

    // 0x1806390fd: mov r15, r13
    r15 = v5622;

    // 0x18063910e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x180639122: mov rsi, r10
    rsi = v5784;

    // 0x180639125: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3848;

    // 0x18063912c: xor rsi, r9
    rsi = t159;

    // 0x18063912f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3809;

    // 0x180639136: sub rdx, rsi
    rdx = t160;

    // 0x180639139: mov rax, rdx
    rax = v5947;

    // 0x18063913c: imul rax, r11
    rax = t161;

    // 0x180639140: add rsi, rax
    rsi = t162;

    // 0x180639143: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3861;

    // 0x18063914a: mov rcx, r13
    rcx = v5969;

    // 0x18063914d: sub rcx, rsi
    rcx = t163;

    // 0x180639150: add r8, rcx
    r8 = t164;

    // 0x180639157: add rax, r8
    rax = v5957;

    // 0x18063915a: sub rdx, rax
    rdx = t165;

    // 0x18063916a: mov r14, qword ptr [rbp - 8]
    r14 = v4411;

    // 0x18063917f: mov rcx, rdi
    rcx = v6026;

    // 0x180639182: xor rcx, r9
    rcx = t166;

    // 0x180639185: sub rcx, rsi
    rcx = t167;

    // 0x180639188: sub rcx, r8
    rcx = v6043;

    // 0x18063918b: sub rcx, r14
    rcx = v6051;

    // 0x180639192: lea r10, [rsi + r8]
    r10 = v5961;

    // 0x18063919a: add r10, rax
    r10 = v6071;

    // 0x18063919d: sub rdx, rax
    rdx = v6001;

    // 0x1806391a0: mov rax, r13
    rax = v5969;

    // 0x1806391a3: xor rax, r9
    rax = t168;

    // 0x1806391a6: sub rax, rsi
    rax = t169;

    // 0x1806391a9: sub rax, r8
    rax = v6100;

    // 0x1806391ac: sub rax, r14
    rax = v6108;

    // 0x1806391af: sub rax, rcx
    rax = v6116;

    // 0x1806391b2: mov rcx, rdx
    rcx = v6083;

    // 0x1806391b5: mov r14, qword ptr [rbp - 0x38]
    r14 = v4811;

    // 0x1806391bd: add r10, rcx
    r10 = v6075;

    // 0x1806391c0: sub rax, rcx
    rax = v6124;

    // 0x1806391c3: sub rdx, rcx
    rdx = v6083;

    // 0x1806391cb: add r10, rax
    r10 = v6140;

    // 0x1806391ce: sub rdx, rax
    rdx = v6156;

    // 0x1806391d6: add rdx, r10
    rdx = v6168;

    // 0x1806391ea: and rax, r9
    rax = t170;

    // 0x1806391ed: add rax, rax
    rax = t171;

    // 0x1806391fa: add rsi, r9
    rsi = t172;

    // 0x1806391fd: mov rcx, rsi
    rcx = v6226;

    // 0x180639200: sub rsi, rax
    rsi = t173;

    // 0x180639203: mov rax, r9
    rax = v5936;

    // 0x180639210: and rax, rdx
    rax = t174;

    // 0x180639213: and rcx, rdx
    rcx = t175;

    // 0x180639216: mov r8, r9
    r8 = v5936;

    // 0x180639219: shr r8, 0x23
    r8 = t176;

    // 0x18063921d: shr r9, 0x22
    r9 = t177;

    // 0x180639221: and r9d, 0x1e9be74f
    r9 = t178;

    // 0x18063922b: adc r8d, 0
    r8 = t179;

    // 0x18063922f: and rsi, rdx
    rsi = t180;

    // 0x180639235: sbb r8d, r9d
    r8 = t181;

    // 0x180639238: add r8d, 0x1f4df3a7
    r8 = t182;

    // 0x18063923f: shl r8, 0x23
    r8 = t183;

    // 0x180639243: or r8, rsi
    r8 = t184;

    // 0x180639246: mov rax, qword ptr [rbp - 0xc8]
    rax = v3822;

    // 0x18063924d: sub rax, r8
    rax = t185;

    // 0x180639250: imul rax, qword ptr [rbp - 0x80]
    rax = v6352;

    // 0x180639255: add rax, r8
    rax = t186;

    // 0x18063925f: mov rax, r13
    rax = v5969;

    // 0x180639262: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3874;

    // 0x180639266: sub rax, rsi
    rax = t187;

    // 0x180639269: mov r8, qword ptr [rbp - 8]
    r8 = v4411;

    // 0x18063926d: or rbx, r8
    rbx = v5574;

    // 0x180639270: imul rbx, rax
    rbx = v6387;

    // 0x180639274: mov r10, qword ptr [rbp - 0x60]
    r10 = v4050;

    // 0x180639278: mov rax, r10
    rax = v6408;

    // 0x18063927b: sub rax, rsi
    rax = t188;

    // 0x18063927e: sub rax, rbx
    rax = t189;

    // 0x180639281: add rbx, rsi
    rbx = t190;

    // 0x180639284: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5525;

    // 0x18063928c: add rax, rbx
    rax = v6428;

    // 0x180639296: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2794;

    // 0x1806392ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3167;

    // 0x1806392b4: or rcx, qword ptr [rbp - 0x88]
    rcx = v6481;

    // 0x1806392bb: or rcx, r14
    rcx = v6483;

    // 0x1806392be: or rcx, rdx
    rcx = v6490;

    // 0x1806392c1: imul rcx, rax
    rcx = v6473;

    // 0x1806392cf: sub rsi, r10
    rsi = v6385;

    // 0x1806392d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5545;

    // 0x1806392d6: or rcx, r8
    rcx = v6535;

    // 0x1806392d9: imul rcx, rsi
    rcx = v6527;

    // 0x1806392dd: sub rdi, r10
    rdi = v6026;

    // 0x1806392e0: lea rax, [rcx + r10]
    rax = v6544;

    // 0x1806392e4: sub rdi, rcx
    rdi = t191;

    // 0x1806392e7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4778;

    // 0x1806392ef: add rcx, rdi
    rcx = v6544;

    // 0x1806392f2: sub rsi, rcx
    rsi = t192;

    // 0x1806392f5: sub r13, rax
    r13 = t193;

    // 0x1806392f8: add rax, rdi
    rax = v6556;

    // 0x1806392fb: sub r13, rdi
    r13 = v6588;

    // 0x180639302: add rax, rsi
    rax = v6596;

    // 0x180639305: sub r13, rsi
    r13 = v6604;

    // 0x18063930c: add r13, rax
    r13 = v6616;

    // 0x180639327: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4440;

    // 0x18063932e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5306;

    // 0x180639332: sub rdx, rcx
    rdx = t194;

    // 0x18063933f: add rax, rdx
    rax = t195;

    // 0x180639346: mov rdx, rcx
    rdx = v6690;

    // 0x180639356: mov r10, qword ptr [rbp - 0x20]
    r10 = v5288;

    // 0x18063935e: add rcx, rax
    rcx = v6702;

    // 0x180639372: imul rcx, qword ptr [rbp - 0x68]
    rcx = t196;

    // 0x180639381: add rax, rcx
    rax = t197;

    // 0x180639389: sub rcx, rax
    rcx = v6737;

    // 0x180639396: lea rdx, [rcx + rdi]
    rdx = t198;

    // 0x18063939e: sub rcx, rdx
    rcx = v6755;

    // 0x1806393ab: add rsi, rcx
    rsi = t199;

    // 0x1806393b2: sub rcx, rsi
    rcx = v6771;

    // 0x1806393bf: add r8, rcx
    r8 = t200;

    // 0x1806393c6: sub rcx, r8
    rcx = v6793;

    // 0x1806393d3: add r9, rcx
    r9 = t201;

    // 0x1806393db: sub rcx, r9
    rcx = v6815;

    // 0x1806393de: add rcx, rdi
    rcx = t202;

    // 0x1806393e5: add rax, qword ptr [rbp - 0xd0]
    rax = v3751;

    // 0x1806393ec: add rax, rdx
    rax = v6857;

    // 0x1806393ef: add rax, rsi
    rax = v6865;

    // 0x1806393f2: add rax, r8
    rax = v6873;

    // 0x1806393f5: add rax, r9
    rax = v6881;

    // 0x1806393f8: add rax, rcx
    rax = v6889;

    // 0x180639405: add rcx, rax
    rcx = t203;

    // 0x180639408: add rcx, qword ptr [rbp - 0x48]
    rcx = t204;

    // 0x18063940c: mov r12, r15
    r12 = v5900;

    // 0x180639416: pop rbp
    rbp = v2057;

    // 0x180409f3f: mov rsp, r12
    rsp = v6923;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5614;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5892;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6188;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6364;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6442;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6508;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6636;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v6967;

    // 0x180185c2c: mov r8, rcx
    r8 = v6965;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7133;

    // 0x180185c78: imul rax, rdx
    rax = t205;

    // 0x180185c7c: mov rbp, rax
    rbp = v7153;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t206;

    // 0x180185c83: mov rcx, rax
    rcx = v7153;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t207;

    // 0x180185c8a: shr rbp, cl
    rbp = t208;

    // 0x180185ca1: xor rbp, rax
    rbp = t209;

    // 0x180185cae: imul rbp, rdx
    rbp = t210;

    // 0x180185cb2: xor rbp, r15
    rbp = t211;

    // 0x180185e2a: imul rax, rbp
    rax = t212;

    // 0x180185e2e: xor r14, r15
    r14 = t213;

    // 0x180185e31: xor r14, rax
    r14 = t214;

    // 0x180185e34: imul rsi, rbp
    rsi = t215;

    // 0x180185e38: xor rbx, r15
    rbx = t216;

    // 0x180185e3b: xor rbx, rsi
    rbx = t217;

    // 0x180185e3e: imul rdi, rbp
    rdi = t218;

    // 0x180185e42: xor rdi, r10
    rdi = t219;

    // 0x180185e45: imul r12, rbp
    r12 = t220;

    // 0x180185e50: neg r12
    r12 = t221;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t222;

    // 0x180185e6c: neg rax
    rax = t223;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t224;

    // 0x180185e88: neg rax
    rax = t225;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t226;

    // 0x180185e9a: neg r13
    r13 = t227;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t228;

    // 0x180185eac: sub rax, r9
    rax = t229;

    // 0x180185eaf: mov r8, r14
    r8 = v7236;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t237;
    *(uint8_t*)0x7fff001fee7e = t238;
    *(uint8_t*)0x7fff001fee7d = t239;
    *(uint8_t*)0x7fff001fee7c = t240;
    *(uint8_t*)0x7fff001fee7b = t241;
    *(uint8_t*)0x7fff001fee7a = t242;
    *(uint8_t*)0x7fff001fee79 = t243;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t251;
    *(uint8_t*)0x7fff001feebe = t252;
    *(uint8_t*)0x7fff001feebd = t253;
    *(uint8_t*)0x7fff001feebc = t254;
    *(uint8_t*)0x7fff001feebb = t255;
    *(uint8_t*)0x7fff001feeba = t256;
    *(uint8_t*)0x7fff001feeb9 = t257;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t258;
    *(uint8_t*)0x7fff001feec6 = t259;
    *(uint8_t*)0x7fff001feec5 = t260;
    *(uint8_t*)0x7fff001feec4 = t261;
    *(uint8_t*)0x7fff001feec3 = t262;
    *(uint8_t*)0x7fff001feec2 = t263;
    *(uint8_t*)0x7fff001feec1 = t264;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t265;
    *(uint8_t*)0x7fff001feee6 = t266;
    *(uint8_t*)0x7fff001feee5 = t267;
    *(uint8_t*)0x7fff001feee4 = t268;
    *(uint8_t*)0x7fff001feee3 = t269;
    *(uint8_t*)0x7fff001feee2 = t270;
    *(uint8_t*)0x7fff001feee1 = t271;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t272;
    *(uint8_t*)0x7fff001feefe = t273;
    *(uint8_t*)0x7fff001feefd = t274;
    *(uint8_t*)0x7fff001feefc = t275;
    *(uint8_t*)0x7fff001feefb = t276;
    *(uint8_t*)0x7fff001feefa = t277;
    *(uint8_t*)0x7fff001feef9 = t278;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t279;
    *(uint8_t*)0x7fff001fef0e = t280;
    *(uint8_t*)0x7fff001fef0d = t281;
    *(uint8_t*)0x7fff001fef0c = t282;
    *(uint8_t*)0x7fff001fef0b = t283;
    *(uint8_t*)0x7fff001fef0a = t284;
    *(uint8_t*)0x7fff001fef09 = t285;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t286;
    *(uint8_t*)0x7fff001fef36 = t287;
    *(uint8_t*)0x7fff001fef35 = t288;
    *(uint8_t*)0x7fff001fef34 = t289;
    *(uint8_t*)0x7fff001fef33 = t290;
    *(uint8_t*)0x7fff001fef32 = t291;
    *(uint8_t*)0x7fff001fef31 = t292;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t300;
    *(uint8_t*)0x7fff001fef7e = t301;
    *(uint8_t*)0x7fff001fef7d = t302;
    *(uint8_t*)0x7fff001fef7c = t303;
    *(uint8_t*)0x7fff001fef7b = t304;
    *(uint8_t*)0x7fff001fef7a = t305;
    *(uint8_t*)0x7fff001fef79 = t306;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t307;
    *(uint8_t*)0x7fff001fefbe = t308;
    *(uint8_t*)0x7fff001fefbd = t309;
    *(uint8_t*)0x7fff001fefbc = t310;
    *(uint8_t*)0x7fff001fefbb = t311;
    *(uint8_t*)0x7fff001fefba = t312;
    *(uint8_t*)0x7fff001fefb9 = t313;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039419e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18103e76a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18103e77b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180638718: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180638733: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x1806387d5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638814: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638823: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x18063885f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063886a: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180638884: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8c025152f00d45bd;

    // 0x18063888b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x18063889f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8c025152f00d45be;

    // 0x1806388a9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x1806388b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9e333cc341f58ac;

    // 0x1806388bf: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1806388cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9e333cc341f58ab;

    // 0x1806388d2: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x14;
    *(uint8_t*)0x7fff001fede6 = 0xb5;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0x42;
    *(uint8_t*)0x7fff001fede3 = 0xc8;
    *(uint8_t*)0x7fff001fede2 = 0xc2;
    *(uint8_t*)0x7fff001fede1 = 0x56;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1806388da: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3266;

    // 0x1806388f7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3314;

    // 0x18063890c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c7fd093d4ea7d92;

    // 0x180638913: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3348;

    // 0x180638a3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x180638a48: and r8d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x180638a5c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t316;
    *(uint8_t*)0x7fff001fedce = t317;
    *(uint8_t*)0x7fff001fedcd = t318;
    *(uint8_t*)0x7fff001fedcc = t319;
    *(uint8_t*)0x7fff001fedcb = t320;
    *(uint8_t*)0x7fff001fedca = t321;
    *(uint8_t*)0x7fff001fedc9 = t322;
    *(uint64_t*)0x7fff001fedc8 = v3714;

    // 0x180638a60: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3500;

    // 0x180638a6b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t323;
    *(uint8_t*)0x7fff001fed66 = t324;
    *(uint8_t*)0x7fff001fed65 = t325;
    *(uint8_t*)0x7fff001fed64 = t326;
    *(uint8_t*)0x7fff001fed63 = t327;
    *(uint8_t*)0x7fff001fed62 = t328;
    *(uint8_t*)0x7fff001fed61 = t329;
    *(uint64_t*)0x7fff001fed60 = v3751;

    // 0x180638a75: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf2;
    *(uint8_t*)0x7fff001fedbe = 0x1b;
    *(uint8_t*)0x7fff001fedbd = 0xbc;
    *(uint8_t*)0x7fff001fedbc = 0x8;
    *(uint8_t*)0x7fff001fedbb = 0x7c;
    *(uint8_t*)0x7fff001fedba = 0x93;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v3770;

    // 0x180638a7d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v3783;

    // 0x180638a85: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v3796;

    // 0x180638a93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t344;
    *(uint8_t*)0x7fff001fed86 = t345;
    *(uint8_t*)0x7fff001fed85 = t346;
    *(uint8_t*)0x7fff001fed84 = t347;
    *(uint8_t*)0x7fff001fed83 = t348;
    *(uint8_t*)0x7fff001fed82 = t349;
    *(uint8_t*)0x7fff001fed81 = t350;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x180638aa1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v3822;

    // 0x180638aaf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t358;
    *(uint8_t*)0x7fff001fed96 = t359;
    *(uint8_t*)0x7fff001fed95 = t360;
    *(uint8_t*)0x7fff001fed94 = t361;
    *(uint8_t*)0x7fff001fed93 = t362;
    *(uint8_t*)0x7fff001fed92 = t363;
    *(uint8_t*)0x7fff001fed91 = t364;
    *(uint64_t*)0x7fff001fed90 = v3835;

    // 0x180638abd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t365;
    *(uint8_t*)0x7fff001fed8e = t366;
    *(uint8_t*)0x7fff001fed8d = t367;
    *(uint8_t*)0x7fff001fed8c = t368;
    *(uint8_t*)0x7fff001fed8b = t369;
    *(uint8_t*)0x7fff001fed8a = t370;
    *(uint8_t*)0x7fff001fed89 = t371;
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x180638acb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t372;
    *(uint8_t*)0x7fff001fed7e = t373;
    *(uint8_t*)0x7fff001fed7d = t374;
    *(uint8_t*)0x7fff001fed7c = t375;
    *(uint8_t*)0x7fff001fed7b = t376;
    *(uint8_t*)0x7fff001fed7a = t377;
    *(uint8_t*)0x7fff001fed79 = t378;
    *(uint64_t*)0x7fff001fed78 = v3861;

    // 0x180638ad9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t379;
    *(uint8_t*)0x7fff001fedc6 = t380;
    *(uint8_t*)0x7fff001fedc5 = t381;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint8_t*)0x7fff001fedc3 = t383;
    *(uint8_t*)0x7fff001fedc2 = t384;
    *(uint8_t*)0x7fff001fedc1 = t385;
    *(uint64_t*)0x7fff001fedc0 = v3874;

    // 0x180638b04: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x180638bfb: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x180638c34: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4278;

    // 0x180638c49: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4307;

    // 0x180638c9a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4411;

    // 0x180638ca8: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x58;
    *(uint8_t*)0x7fff001fed76 = 0x4;
    *(uint8_t*)0x7fff001fed75 = 0x49;
    *(uint8_t*)0x7fff001fed74 = 0x87;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0xe1;
    *(uint8_t*)0x7fff001fed71 = 0xe3;
    *(uint64_t*)0x7fff001fed70 = v4440;

    // 0x180638dc8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4778;

    // 0x180638dde: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4811;

    // 0x180638f31: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5209;

    // 0x180638f7e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v5306;

    // 0x180638fb2: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5288;

    // 0x180638fc0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v5409;

    // 0x180638fe3: cmp rdx, rax
    *(bytes<0>*)<sym> = v5445;

    // 0x180639005: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5507;

    // 0x18063900f: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5525;

    // 0x18063901a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5545;

    // 0x180639036: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5590;

    // 0x18063904b: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t400;
    *(uint8_t*)0x7fff001fee46 = t401;
    *(uint8_t*)0x7fff001fee45 = t402;
    *(uint8_t*)0x7fff001fee44 = t403;
    *(uint8_t*)0x7fff001fee43 = t404;
    *(uint8_t*)0x7fff001fee42 = t405;
    *(uint8_t*)0x7fff001fee41 = t406;
    *(uint64_t*)0x7fff001fee40 = v5417;

    // 0x18063904f: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t407;
    *(uint8_t*)0x7fff001fee7e = t408;
    *(uint8_t*)0x7fff001fee7d = t409;
    *(uint8_t*)0x7fff001fee7c = t410;
    *(uint8_t*)0x7fff001fee7b = t411;
    *(uint8_t*)0x7fff001fee7a = t412;
    *(uint8_t*)0x7fff001fee79 = t413;
    *(uint64_t*)0x7fff001fee78 = v5614;

    // 0x180639096: cmp rax, r14
    *(bytes<0>*)<sym> = v5703;

    // 0x180639100: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v5892;

    // 0x1806391d9: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
    *(uint64_t*)0x7fff001feec0 = v6188;

    // 0x180639221: and r9d, 0x1e9be74f
    *(bytes<0>*)<sym> = t428;

    // 0x180639228: cmp rcx, rax
    *(bytes<0>*)<sym> = t429;

    // 0x18063922b: adc r8d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x180639232: cmp rcx, rsi
    *(bytes<0>*)<sym> = t431;

    // 0x180639235: sbb r8d, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x180639238: add r8d, 0x1f4df3a7
    *(bytes<0>*)<sym> = t433;

    // 0x180639258: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t434;
    *(uint8_t*)0x7fff001fef0e = t435;
    *(uint8_t*)0x7fff001fef0d = t436;
    *(uint8_t*)0x7fff001fef0c = t437;
    *(uint8_t*)0x7fff001fef0b = t438;
    *(uint8_t*)0x7fff001fef0a = t439;
    *(uint8_t*)0x7fff001fef09 = t440;
    *(uint64_t*)0x7fff001fef08 = v6364;

    // 0x18063928f: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t441;
    *(uint8_t*)0x7fff001fef7e = t442;
    *(uint8_t*)0x7fff001fef7d = t443;
    *(uint8_t*)0x7fff001fef7c = t444;
    *(uint8_t*)0x7fff001fef7b = t445;
    *(uint8_t*)0x7fff001fef7a = t446;
    *(uint8_t*)0x7fff001fef79 = t447;
    *(uint64_t*)0x7fff001fef78 = v6442;

    // 0x1806392c8: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6508;

    // 0x18063930f: mov qword ptr [r15 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t448;
    *(uint8_t*)0x7fff001fefbe = t449;
    *(uint8_t*)0x7fff001fefbd = t450;
    *(uint8_t*)0x7fff001fefbc = t451;
    *(uint8_t*)0x7fff001fefbb = t452;
    *(uint8_t*)0x7fff001fefba = t453;
    *(uint8_t*)0x7fff001fefb9 = t454;
    *(uint64_t*)0x7fff001fefb8 = v6636;

    // 0x180639320: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6655;

    // 0x180639361: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6716;

    // 0x180409f42: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x180409f47;

    // 0x180409f4f: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x180409f54;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t455;
    *(uint8_t*)0x7fff001feff6 = t456;
    *(uint8_t*)0x7fff001feff5 = t457;
    *(uint8_t*)0x7fff001feff4 = t458;
    *(uint8_t*)0x7fff001feff3 = t459;
    *(uint8_t*)0x7fff001feff2 = t460;
    *(uint8_t*)0x7fff001feff1 = t461;
    *(uint64_t*)0x7fff001feff0 = v6973;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v6977;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t469;
    *(uint8_t*)0x7fff001fefe6 = t470;
    *(uint8_t*)0x7fff001fefe5 = t471;
    *(uint8_t*)0x7fff001fefe4 = t472;
    *(uint8_t*)0x7fff001fefe3 = t473;
    *(uint8_t*)0x7fff001fefe2 = t474;
    *(uint8_t*)0x7fff001fefe1 = t475;
    *(uint64_t*)0x7fff001fefe0 = v6997;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6987;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t476;
    *(uint8_t*)0x7fff001fefd6 = t477;
    *(uint8_t*)0x7fff001fefd5 = t478;
    *(uint8_t*)0x7fff001fefd4 = t479;
    *(uint8_t*)0x7fff001fefd3 = t480;
    *(uint8_t*)0x7fff001fefd2 = t481;
    *(uint8_t*)0x7fff001fefd1 = t482;
    *(uint64_t*)0x7fff001fefd0 = v6993;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t483;
    *(uint8_t*)0x7fff001fefce = t484;
    *(uint8_t*)0x7fff001fefcd = t485;
    *(uint8_t*)0x7fff001fefcc = t486;
    *(uint8_t*)0x7fff001fefcb = t487;
    *(uint8_t*)0x7fff001fefca = t488;
    *(uint8_t*)0x7fff001fefc9 = t489;
    *(uint64_t*)0x7fff001fefc8 = v6951;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t490;
    *(uint8_t*)0x7fff001fefc6 = t491;
    *(uint8_t*)0x7fff001fefc5 = t492;
    *(uint8_t*)0x7fff001fefc4 = t493;
    *(uint8_t*)0x7fff001fefc3 = t494;
    *(uint8_t*)0x7fff001fefc2 = t495;
    *(uint8_t*)0x7fff001fefc1 = t496;
    *(uint64_t*)0x7fff001fefc0 = v7007;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v6985;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7135;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
    *(uint64_t*)0x7fff001fef98 = v7135;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t511;
    *(uint8_t*)0xa7a9e26ed394751e = t511;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t512;
    *(uint8_t*)0xa7a9e26ed394751e = t512;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t513;
    *(uint8_t*)0xa7a9e26ed394751e = t513;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t514;
    *(uint8_t*)0xa7a9e26ed394751e = t514;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t515;
    *(uint8_t*)0xa7a9e26ed394751e = t515;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t516;
    *(uint8_t*)0xa7a9e26ed394751e = t516;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t517;
    *(uint8_t*)0xa7a9e26ed394751e = t517;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t518;
    *(uint8_t*)0xa7a9e26ed394751e = t518;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t519;
    *(uint8_t*)0xa7a9e26ed394751e = t519;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t520;
    *(uint8_t*)0xa7a9e26ed394751e = t520;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t521;
    *(uint8_t*)0xa7a9e26ed394751e = t521;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t522;
    *(uint8_t*)0xa7a9e26ed394751e = t522;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t523;
    *(uint8_t*)0xa7a9e26ed394751e = t523;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t524;
    *(uint8_t*)0xa7a9e26ed394751e = t524;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t525;
    *(uint8_t*)0xa7a9e26ed394751e = t525;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t526;
    *(uint8_t*)0xa7a9e26ed394751e = t526;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t527;
    *(uint8_t*)0xa7a9e26ed394751e = t527;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t528;
    *(uint8_t*)0xa7a9e26ed394751e = t528;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t529;
    *(uint8_t*)0xa7a9e26ed394751e = t529;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t530;
    *(uint8_t*)0xa7a9e26ed394751e = t530;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t531;
    *(uint8_t*)0xa7a9e26ed394751e = t531;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t532;
    *(uint8_t*)0xa7a9e26ed394751e = t532;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t533;
    *(uint8_t*)0xa7a9e26ed394751e = t533;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t534;
    *(uint8_t*)0xa7a9e26ed394751e = t534;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t535;
    *(uint8_t*)0xa7a9e26ed394751e = t535;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t536;
    *(uint8_t*)0xa7a9e26ed394751e = t536;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t537;
    *(uint8_t*)0xa7a9e26ed394751e = t537;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t538;
    *(uint8_t*)0xa7a9e26ed394751e = t538;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t539;
    *(uint8_t*)0xa7a9e26ed394751e = t539;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t540;
    *(uint8_t*)0xa7a9e26ed394751e = t540;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t541;
    *(uint8_t*)0xa7a9e26ed394751e = t541;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t542;
    *(uint8_t*)0xa7a9e26ed394751e = t542;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t543;
    *(uint8_t*)0xa7a9e26ed394751e = t543;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t544;
    *(uint8_t*)0xa7a9e26ed394751e = t544;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t545;
    *(uint8_t*)0xa7a9e26ed394751e = t545;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t546;
    *(uint8_t*)0xa7a9e26ed394751e = t546;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t547;
    *(uint8_t*)0xa7a9e26ed394751e = t547;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t548;
    *(uint8_t*)0xa7a9e26ed394751e = t548;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t549;
    *(uint8_t*)0xa7a9e26ed394751e = t549;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t550;
    *(uint8_t*)0xa7a9e26ed394751e = t550;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t551;
    *(uint8_t*)0xa7a9e26ed394751e = t551;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t552;
    *(uint8_t*)0xa7a9e26ed394751e = t552;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t553;
    *(uint8_t*)0xa7a9e26ed394751e = t553;
```

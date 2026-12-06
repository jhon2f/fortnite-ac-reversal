# Devirtualized pseudocode — chain driver_1403b570e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b570e` |
| seed | `0xd6405c3c22c37e55` |
| insns_emulated | `4000` |
| expected_insns | `1266` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1189 |
| raw mem_writes | 6671 |
| stmts after lifting | 7860 |
| constant-only writes before fold | 6864 |
| constant-only writes after fold  | 6864 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 6188 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14e2
```

## CSE common sub-expressions

```
    t1 = (v3233 - v2861)
    t2 = (v3245 + v3235)
    t3 = (v3260 + v3252)
    t4 = (v3272 + v3050)
    t5 = (v3298 - v3279)
    t6 = (v3117 + v3300)
    t7 = (v3344 * v3078)
    t8 = zext<?>(v3350)
    t9 = zext<?>(v3353)
   t10 = zext<?>(v3361)
   t11 = zext<?>(v3366)
   t12 = (v3383 >> 0x16)
   t13 = zext<?>(v3392)
   t14 = zext<?>(v3395)
   t15 = concat(0x0, (((~(v3412) & ~(v3416)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3420)
   t17 = zext<?>(v3429)
   t18 = (v3430 << 0x16)
   t19 = (v3367 | v3434)
   t20 = zext<?>(v3448)
   t21 = (v3463 >> 0x2c)
   t22 = zext<?>(v3472)
   t23 = concat(0x0, (((~(v3501) & ~(v3505)) == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v3521 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3525)
   t26 = zext<?>(v3533)
   t27 = zext<?>(v3541)
   t28 = (v3542 << 0x2c)
   t29 = (v3441 & v3557)
   t30 = (v3559 - v3566)
   t31 = (v3568 + v3550)
   t32 = (v3586 + v3235)
   t33 = (v3048 - v3566)
   t34 = (v3593 - v3609)
   t35 = (v3621 + v3613)
   t36 = (v3609 + v3635)
   t37 = zext<?>(v3675)
   t38 = zext<?>(v3678)
   t39 = concat(0x0, (((~(v3726) & ~(v3730)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3734)
   t41 = zext<?>(v3751)
   t42 = (v3743 << 0x16)
   t43 = (v3679 | v3759)
   t44 = zext<?>(v3782)
   t45 = concat(0x0, (((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3820 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3824)
   t48 = zext<?>(v3832)
   t49 = zext<?>(v3840)
   t50 = (v3766 & v3557)
   t51 = (v3841 << 0x2c)
   t52 = (v3849 - v3647)
   t53 = (v3863 + v3856)
   t54 = (v3879 * v2996)
   t55 = zext<?>(v3894)
   t56 = zext<?>(v3936)
   t57 = zext<?>(v3939)
   t58 = zext<?>(v3947)
   t59 = zext<?>(v3955)
   t60 = zext<?>(v3985)
   t61 = zext<?>(v3999)
   t62 = zext<?>(v4009)
   t63 = zext<?>(v4099)
   t64 = zext<?>(v4107)
   t65 = zext<?>(v4115)
   t66 = zext<?>(v4123)
   t67 = zext<?>(v4149)
   t68 = zext<?>(v4159)
   t69 = zext<?>(v4322)
   t70 = zext<?>(v4346)
   t71 = zext<?>(v4354)
   t72 = zext<?>(v4362)
   t73 = zext<?>(v4370)
   t74 = zext<?>(v4391)
   t75 = concat(extract<63:8>(v4160), 0x0)
   t76 = concat(extract<63:8>(v4323), 0x0)
   t77 = concat(extract<63:8>(v4392), extract<7:0>(v4391))
   t78 = zext<?>(v4570)
   t79 = zext<?>(v4573)
   t80 = zext<?>(v4581)
   t81 = zext<?>(v4589)
   t82 = (v4599 - v4597)
   t83 = (v4624 + v4601)
   t84 = (v4639 + v4631)
   t85 = (v4649 * v3078)
   t86 = (v4657 ^ v4655)
   t87 = (v4661 * v4655)
   t88 = (v4672 >> 0x3c)
   t89 = (v4698 >> 0x1a)
   t90 = zext<?>(v4709)
   t91 = (v4702 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t92 = (v4712 ^ v4668)
   t93 = (v4719 * v4655)
   t94 = (v4732 ^ v4730)
   t95 = (v4734 * v4730)
   t96 = (v4745 >> 0x3c)
   t97 = (v4754 >> 0x1a)
   t98 = zext<?>(v4765)
   t99 = (v4758 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
  t100 = (v4768 ^ v4741)
  t101 = (v4775 * v4730)
  t102 = (v4726 ^ v4782)
  t103 = (v4793 ^ v4786)
  t104 = (v4817 ^ v4802)
  t105 = (v4819 * v4802)
  t106 = (v4830 >> 0x3c)
  t107 = (v4839 >> 0x1a)
  t108 = zext<?>(v4854)
  t109 = (v4847 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t110 = (v4857 ^ v4826)
  t111 = (v4864 * v4802)
  t112 = (v4871 ^ v4782)
  t113 = (v4893 ^ v4886)
  t114 = (v4895 | v4795)
  t115 = concat(0x0, ((v4924 == 1) ? 0x1 : 0x0))
  t116 = (v4930 ^ v4928)
  t117 = (v4932 * v4928)
  t118 = (v4943 >> 0x3c)
  t119 = (v4952 >> 0x1a)
  t120 = zext<?>(v4963)
  t121 = (v4956 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
  t122 = (v4966 ^ v4939)
  t123 = (v4984 * v4928)
  t124 = (v4991 ^ v4782)
  t125 = concat(0x0, ((v5010 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5016)
  t127 = (v4641 * v5017)
  t128 = (v5024 + v4904)
  t129 = (v5055 * v2831)
  t130 = (v5144 + v4601)
  t131 = (v5161 + v5153)
  t132 = (v5163 * v5028)
  t133 = (v5171 + v5134)
  t134 = (v6548 ^ v6546)
  t135 = (v6550 * v6546)
  t136 = (v6561 >> 0x3c)
  t137 = (v6570 >> 0x1a)
  t138 = zext<?>(v6583)
  t139 = (v6576 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
  t140 = (v6586 ^ v6557)
  t141 = (v6662 * v6546)
  t142 = (v6669 ^ v4782)
  t143 = (v6721 - v6607)
  t144 = (v6753 + v6745)
  t145 = (v7305 - v7298)
  t146 = (v7315 + v7307)
  t147 = zext<?>(v7456)
  t148 = zext<?>(v7459)
  t149 = zext<?>(v7467)
  t150 = zext<?>(v7496)
  t151 = zext<?>(v7540)
  t152 = zext<?>(v7567)
  t153 = zext<?>(v7575)
  t154 = zext<?>(v7658)
  t155 = (v7663 * v7659)
  t156 = (v7679 + v7671)
  t157 = (v7665 + v7671)
  t158 = (v7671 + v7475)
  t159 = (v7793 + v7795)
  t160 = (v7831 ^ v7827)
  t161 = (v7833 * v7827)
  t162 = (v7844 >> 0x3c)
  t163 = (v7853 >> 0x1a)
  t164 = zext<?>(v7866)
  t165 = (v7859 >> (zext<64>(extract<7:0>(v7846)) & 0x3f))
  t166 = zext<?>(v7876)
  t167 = zext<?>(v7884)
  t168 = (v7891 ^ v7889)
  t169 = (v7893 * v7889)
  t170 = (v7904 >> 0x3c)
  t171 = (v7913 >> 0x1a)
  t172 = zext<?>(v7924)
  t173 = (v7917 >> (zext<64>(extract<7:0>(v7906)) & 0x3f))
  t174 = zext<?>(v7934)
  t175 = zext<?>(v7942)
  t176 = zext<?>(v7947)
  t177 = concat(extract<63:8>(v7955), (extract<7:0>(v7947) ^ 0xc5))
  t178 = concat(extract<63:8>(v7955), ((extract<7:0>(v7947) ^ 0xc5) + 0xe4))
  t179 = zext<?>(v7974)
  t180 = zext<?>(v7977)
  t181 = (v7985 + v3279)
  t182 = zext<?>(v7999)
  t183 = (v8015 * v8000)
  t184 = (v8017 + v7795)
  t185 = (v8021 + v8000)
  t186 = concat(extract<63:8>(v7948), (extract<7:0>(v7947) ^ 0x1e))
  t187 = concat(extract<63:8>(v7948), ((extract<7:0>(v7947) ^ 0x1e) + 0x15))
  t188 = zext<?>(v8175)
  t189 = zext<?>(v8178)
  t190 = zext<?>(v8194)
  t191 = (v8202 * v8195)
  t192 = (v8262 - v8260)
  t193 = (v8288 + v8286)
  t194 = (v8298 - v8260)
  t195 = (v8888 - v8886)
  t196 = (v8898 + v8890)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2831)
  t282 = extract<55:48>(v2831)
  t283 = extract<47:40>(v2831)
  t284 = extract<39:32>(v2831)
  t285 = extract<31:24>(v2831)
  t286 = extract<23:16>(v2831)
  t287 = extract<15:8>(v2831)
  t288 = extract<63:56>(v2996)
  t289 = extract<55:48>(v2996)
  t290 = extract<47:40>(v2996)
  t291 = extract<39:32>(v2996)
  t292 = extract<31:24>(v2996)
  t293 = extract<23:16>(v2996)
  t294 = extract<15:8>(v2996)
  t295 = extract<63:56>(v3009)
  t296 = extract<55:48>(v3009)
  t297 = extract<47:40>(v3009)
  t298 = extract<39:32>(v3009)
  t299 = extract<31:24>(v3009)
  t300 = extract<23:16>(v3009)
  t301 = extract<15:8>(v3009)
  t302 = extract<63:56>(v3065)
  t303 = extract<55:48>(v3065)
  t304 = extract<47:40>(v3065)
  t305 = extract<39:32>(v3065)
  t306 = extract<31:24>(v3065)
  t307 = extract<23:16>(v3065)
  t308 = extract<15:8>(v3065)
  t309 = extract<63:56>(v3078)
  t310 = extract<55:48>(v3078)
  t311 = extract<47:40>(v3078)
  t312 = extract<39:32>(v3078)
  t313 = extract<31:24>(v3078)
  t314 = extract<23:16>(v3078)
  t315 = extract<15:8>(v3078)
  t316 = extract<63:56>(v3050)
  t317 = extract<55:48>(v3050)
  t318 = extract<47:40>(v3050)
  t319 = extract<39:32>(v3050)
  t320 = extract<31:24>(v3050)
  t321 = extract<23:16>(v3050)
  t322 = extract<15:8>(v3050)
  t323 = extract<63:56>(v3279)
  t324 = extract<55:48>(v3279)
  t325 = extract<47:40>(v3279)
  t326 = extract<39:32>(v3279)
  t327 = extract<31:24>(v3279)
  t328 = extract<23:16>(v3279)
  t329 = extract<15:8>(v3279)
  t330 = extract<63:56>(v3300)
  t331 = extract<55:48>(v3300)
  t332 = extract<47:40>(v3300)
  t333 = extract<39:32>(v3300)
  t334 = extract<31:24>(v3300)
  t335 = extract<23:16>(v3300)
  t336 = extract<15:8>(v3300)
  t337 = extract<63:56>(v3319)
  t338 = extract<55:48>(v3319)
  t339 = extract<47:40>(v3319)
  t340 = extract<39:32>(v3319)
  t341 = extract<31:24>(v3319)
  t342 = extract<23:16>(v3319)
  t343 = extract<15:8>(v3319)
  t344 = extract<31:0>(v3346)
  t345 = (v3350 & 0x3ffffc)
  t346 = (v3361 & 0x3fffff)
  t347 = extract<31:0>(v3385)
  t348 = (v3392 & 0x3fffff)
  t349 = (v3353 - v3366)
  t350 = extract<31:0>(v3418)
  t351 = extract<31:0>((v3421 + v3385))
  t352 = (v3429 & 0x3fffff)
  t353 = extract<31:0>(v3465)
  t354 = (v3395 - v3448)
  t355 = (v3420 & 0x3fffff)
  t356 = (extract<31:0>(v3523) & extract<31:0>(v3418))
  t357 = (v3525 | extract<31:0>(v3507))
  t358 = (v3533 + v3472)
  t359 = (v3675 & 0x3fffff)
  t360 = -(v3678)
  t361 = (extract<31:0>(v3385) + extract<31:0>(v3732))
  t362 = (0x3fffff & v3734)
  t363 = -(v3751)
  t364 = (v3734 & 0x3fffff)
  t365 = (extract<31:0>(v3822) & extract<31:0>(v3732))
  t366 = (v3824 | extract<31:0>(v3806))
  t367 = (v3832 + v3782)
  t368 = extract<31:0>(v3881)
  t369 = (v3936 & 0x3ff)
  t370 = (v3894 & 0x3ff)
  t371 = extract<63:56>(v3881)
  t372 = extract<55:48>(v3881)
  t373 = extract<47:40>(v3881)
  t374 = extract<39:32>(v3881)
  t375 = extract<31:24>(v3881)
  t376 = extract<23:16>(v3881)
  t377 = extract<15:8>(v3881)
  t378 = (v3985 >> 0xa)
  t379 = (v3999 & 0x3ff)
  t380 = (v3999 << 0xa)
  t381 = (v4099 | v3955)
  t382 = (extract<31:0>(v3881) >> 0x14)
  t383 = (v4149 & 0x3ff)
  t384 = (0x3ff & v4149)
  t385 = (v4149 << 0x14)
  t386 = (v4107 & 0xfffff)
  t387 = (v4362 | v4354)
  t388 = (extract<31:0>(v4389) >> 0x1e)
  t389 = extract<7:0>(v4391)
  t390 = zext<?>(v4569)
  t391 = (v4570 << 0x1e)
  t392 = (v4370 & 0x3fffffff)
  t393 = (v4581 | v4573)
  t394 = extract<63:56>(v4601)
  t395 = extract<55:48>(v4601)
  t396 = extract<47:40>(v4601)
  t397 = extract<39:32>(v4601)
  t398 = extract<31:24>(v4601)
  t399 = extract<23:16>(v4601)
  t400 = extract<15:8>(v4601)
  t401 = extract<31:0>(v4674)
  t402 = extract<31:0>(v4747)
  t403 = extract<63:56>(v4659)
  t404 = extract<55:48>(v4659)
  t405 = extract<47:40>(v4659)
  t406 = extract<39:32>(v4659)
  t407 = extract<31:24>(v4659)
  t408 = extract<23:16>(v4659)
  t409 = extract<15:8>(v4659)
  t410 = extract<31:0>(v4832)
  t411 = extract<63:56>(v4782)
  t412 = extract<55:48>(v4782)
  t413 = extract<47:40>(v4782)
  t414 = extract<39:32>(v4782)
  t415 = extract<31:24>(v4782)
  t416 = extract<23:16>(v4782)
  t417 = extract<15:8>(v4782)
  t418 = extract<31:0>(v4945)
  t419 = extract<31:24>(v4589)
  t420 = extract<23:16>(v4589)
  t421 = extract<15:8>(v4589)
  t422 = (v4995 - v5002)
  t423 = (extract<31:0>(v5014) & extract<31:0>(v4926))
  t424 = extract<63:56>(v5017)
  t425 = extract<55:48>(v5017)
  t426 = extract<47:40>(v5017)
  t427 = extract<39:32>(v5017)
  t428 = extract<31:24>(v5016)
  t429 = extract<23:16>(v5016)
  t430 = extract<15:8>(v5016)
  t431 = extract<63:56>(v5057)
  t432 = extract<55:48>(v5057)
  t433 = extract<47:40>(v5057)
  t434 = extract<39:32>(v5057)
  t435 = extract<31:24>(v5057)
  t436 = extract<23:16>(v5057)
  t437 = extract<15:8>(v5057)
  t438 = extract<31:0>(v6563)
  t439 = extract<63:56>(v6673)
  t440 = extract<55:48>(v6673)
  t441 = extract<47:40>(v6673)
  t442 = extract<39:32>(v6673)
  t443 = extract<31:24>(v6673)
  t444 = extract<23:16>(v6673)
  t445 = extract<15:8>(v6673)
  t446 = extract<31:0>(v7454)
  t447 = (v7456 << 0x7)
  t448 = (v7459 ^ extract<31:0>(v7454))
  t449 = (v7467 >> 0x9)
  t450 = (v7496 ^ v7467)
  t451 = (v7540 << 0x13)
  t452 = (v7567 ^ v7540)
  t453 = (v7575 * 0xbbdbc9c1)
  t454 = extract<31:0>(v7846)
  t455 = (extract<31:0>(v7840) ^ extract<31:0>(v7869))
  t456 = (0x51a33b17 * v7876)
  t457 = extract<31:0>(v7906)
  t458 = (extract<31:0>(v7900) ^ extract<31:0>(v7927))
  t459 = (0x6236cd67 * v7934)
  t460 = (v7942 ^ v7884)
  t461 = extract<31:0>(v7972)
  t462 = (v7974 << (zext<32>(((extract<7:0>(v7947) ^ 0xc5) + 0xe4)) & 0x1f))
  t463 = (v7977 ^ extract<31:0>(v7972))
  t464 = extract<63:56>(v8087)
  t465 = extract<55:48>(v8087)
  t466 = extract<47:40>(v8087)
  t467 = extract<39:32>(v8087)
  t468 = extract<31:24>(v8087)
  t469 = extract<23:16>(v8087)
  t470 = extract<15:8>(v8087)
  t471 = extract<31:0>(v8165)
  t472 = (v7999 >> (zext<32>(((extract<7:0>(v7947) ^ 0x1e) + 0x15)) & 0x1f))
  t473 = (v8178 ^ v7999)
  t474 = extract<63:56>(v8007)
  t475 = extract<55:48>(v8007)
  t476 = extract<47:40>(v8007)
  t477 = extract<39:32>(v8007)
  t478 = extract<31:24>(v8007)
  t479 = extract<23:16>(v8007)
  t480 = extract<15:8>(v8007)
  t481 = extract<63:56>(v8566)
  t482 = extract<55:48>(v8566)
  t483 = extract<47:40>(v8566)
  t484 = extract<39:32>(v8566)
  t485 = extract<31:24>(v8566)
  t486 = extract<23:16>(v8566)
  t487 = extract<15:8>(v8566)
  t488 = extract<63:56>(v8350)
  t489 = extract<55:48>(v8350)
  t490 = extract<47:40>(v8350)
  t491 = extract<39:32>(v8350)
  t492 = extract<31:24>(v8350)
  t493 = extract<23:16>(v8350)
  t494 = extract<15:8>(v8350)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b53532: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406a51e9: mov rbp, rsp
    rbp = v2796;

    // 0x1406a51f3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406a51fe: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406a5207: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1406a520f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x1406a522b: mov rcx, rdi
    rcx = v2857;

    // 0x1406a522e: mov r15, rdi
    r15 = v2857;

    // 0x1406a5234: mov rax, rcx
    rax = v2863;

    // 0x1406a529a: add rdx, rdi
    rdx = v2969;

    // 0x1406a529d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406a52a9: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1406a52b5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1406a52c4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406a52d3: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1406a52db: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1406a52f2: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1406a5301: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1406a5310: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1406a531f: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2742;

    // 0x1406a532b: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1406a5369: add rdx, rdi
    rdx = v3174;

    // 0x1406a5398: mov rdi, r14
    rdi = v3050;

    // 0x1406a539b: sub rdi, r15
    rdi = t1;

    // 0x1406a53ab: add rcx, rdi
    rcx = t2;

    // 0x1406a53b8: add rdx, rcx
    rdx = t3;

    // 0x1406a53c8: add rsi, r14
    rsi = t4;

    // 0x1406a53dc: sub rcx, rsi
    rcx = t5;

    // 0x1406a53e6: add r9, rcx
    r9 = t6;

    // 0x1406a5402: imul r9, r10
    r9 = t7;

    // 0x1406a5406: mov r10d, r9d
    r10 = t8;

    // 0x1406a5409: and r10d, 0x3ffffc
    r10 = t9;

    // 0x1406a5410: lea ebx, [rsi + r9]
    rbx = t10;

    // 0x1406a5419: and ebx, ecx
    rbx = t11;

    // 0x1406a541b: mov r8, rsi
    r8 = v3342;

    // 0x1406a5422: mov rdx, r9
    rdx = v3346;

    // 0x1406a5425: shr rdx, 0x16
    rdx = t12;

    // 0x1406a5429: mov r14d, edx
    r14 = t13;

    // 0x1406a542c: and r14d, ecx
    r14 = t14;

    // 0x1406a5435: seta r11b
    r11 = t15;

    // 0x1406a5439: add r8d, r11d
    r8 = t16;

    // 0x1406a543c: lea r10d, [r8 + rdx]
    r10 = t17;

    // 0x1406a5440: mov r15d, r10d
    r15 = t17;

    // 0x1406a5443: shl r10, 0x16
    r10 = t18;

    // 0x1406a5447: or rbx, r10
    rbx = t19;

    // 0x1406a544a: and r15d, ecx
    r15 = t20;

    // 0x1406a5451: mov r10, r9
    r10 = v3346;

    // 0x1406a5454: shr r10, 0x2c
    r10 = t21;

    // 0x1406a5458: add esi, r10d
    rsi = t22;

    // 0x1406a5468: seta r12b
    r12 = t23;

    // 0x1406a5476: sete r14b
    r14 = t24;

    // 0x1406a547a: and r14d, r11d
    r14 = t25;

    // 0x1406a547d: or r14d, r12d
    r14 = t26;

    // 0x1406a5480: add r14d, esi
    r14 = t27;

    // 0x1406a5483: shl r14, 0x2c
    r14 = t28;

    // 0x1406a5491: and rbx, r11
    rbx = t29;

    // 0x1406a549b: sub rbx, r8
    rbx = t30;

    // 0x1406a549e: add rbx, r14
    rbx = t31;

    // 0x1406a54af: add rsi, rdi
    rsi = t32;

    // 0x1406a54b2: sub rax, r8
    rax = t33;

    // 0x1406a54b5: imul rax, qword ptr [rbp - 0x30]
    rax = v3601;

    // 0x1406a54ba: sub rsi, rax
    rsi = t34;

    // 0x1406a54c7: add rdi, rsi
    rdi = t35;

    // 0x1406a54ce: mov rsi, r8
    rsi = v3566;

    // 0x1406a54d5: add rax, rsi
    rax = t36;

    // 0x1406a54d8: mov r15, rsi
    r15 = v3635;

    // 0x1406a54eb: lea r14d, [rax + r9]
    r14 = t37;

    // 0x1406a54ef: and r14d, ecx
    r14 = t38;

    // 0x1406a54f2: mov rdi, rax
    rdi = v3664;

    // 0x1406a54f5: mov r9, rax
    r9 = v3664;

    // 0x1406a5509: seta al
    rax = t39;

    // 0x1406a550c: add edx, eax
    rdx = t40;

    // 0x1406a550e: add edi, edx
    rdi = t40;

    // 0x1406a5510: and ecx, edi
    rcx = t41;

    // 0x1406a5512: shl rdi, 0x16
    rdi = t42;

    // 0x1406a5516: or r14, rdi
    r14 = t43;

    // 0x1406a5519: mov rsi, r9
    rsi = v3688;

    // 0x1406a5520: add esi, r10d
    rsi = t44;

    // 0x1406a5527: seta dil
    rdi = t45;

    // 0x1406a5533: sete cl
    rcx = t46;

    // 0x1406a5536: and ecx, eax
    rcx = t47;

    // 0x1406a5538: or ecx, edi
    rcx = t48;

    // 0x1406a553a: add ecx, esi
    rcx = t49;

    // 0x1406a553c: and r14, r11
    r14 = t50;

    // 0x1406a553f: shl rcx, 0x2c
    rcx = t51;

    // 0x1406a5543: sub r14, r15
    r14 = t52;

    // 0x1406a5546: add r14, rcx
    r14 = t53;

    // 0x1406a5553: imul r9, qword ptr [rbp - 0x90]
    r9 = t54;

    // 0x1406a5561: lea eax, [r8 + r9]
    rax = t55;

    // 0x1406a5565: mov rsi, r8
    rsi = v3637;

    // 0x1406a5568: mov edi, eax
    rdi = t55;

    // 0x1406a556a: mov r11, rdx
    r11 = v3887;

    // 0x1406a556d: sub eax, edx
    rax = t55;

    // 0x1406a556f: sub eax, edx
    rax = t55;

    // 0x1406a557f: mov ebx, r9d
    rbx = t56;

    // 0x1406a5582: and ebx, r8d
    rbx = t57;

    // 0x1406a5585: and edi, r8d
    rdi = t58;

    // 0x1406a5588: and eax, r8d
    rax = t59;

    // 0x1406a558d: mov r10, rsi
    r10 = v3897;

    // 0x1406a5597: mov esi, r9d
    rsi = t60;

    // 0x1406a559e: shr esi, 0xa
    rsi = t61;

    // 0x1406a55a1: lea r14d, [rdx + rsi]
    r14 = t61;

    // 0x1406a55a5: and esi, r8d
    rsi = t62;

    // 0x1406a55c6: add r14d, r12d
    r14 = t61;

    // 0x1406a55c9: mov ebx, r14d
    rbx = t61;

    // 0x1406a55cc: sub r14d, ecx
    r14 = t61;

    // 0x1406a55cf: sub r14d, r13d
    r14 = t61;

    // 0x1406a55d2: mov r15d, r14d
    r15 = t61;

    // 0x1406a55d5: shl r14d, 0xa
    r14 = t63;

    // 0x1406a55d9: or r14d, eax
    r14 = t64;

    // 0x1406a55dc: and ebx, r8d
    rbx = t65;

    // 0x1406a55df: and r15d, r8d
    r15 = t66;

    // 0x1406a55ea: shr r9d, 0x14
    r9 = t67;

    // 0x1406a55ee: lea eax, [r10 + r9]
    rax = t67;

    // 0x1406a55f2: and r9d, r8d
    r9 = t68;

    // 0x1406a5647: add eax, edx
    rax = t67;

    // 0x1406a5649: mov ebx, eax
    rbx = t67;

    // 0x1406a564b: and ebx, r8d
    rbx = t69;

    // 0x1406a564e: sub eax, dword ptr [rbp - 0x38]
    rax = t67;

    // 0x1406a5651: sub eax, ecx
    rax = t67;

    // 0x1406a5653: and r8d, eax
    r8 = t70;

    // 0x1406a5656: shl eax, 0x14
    rax = t71;

    // 0x1406a5659: and r14d, 0xfffff
    r14 = t72;

    // 0x1406a5660: or r14d, eax
    r14 = t73;

    // 0x1406a5663: mov rax, qword ptr [rbp - 0x58]
    rax = v3897;

    // 0x1406a566e: mov rax, qword ptr [rbp - 0x40]
    rax = v3881;

    // 0x1406a5672: shr eax, 0x1e
    rax = t74;

    // 0x1406a5675: mov r13, qword ptr [rbp - 8]
    r13 = v3901;

    // 0x1406a5685: seta r9b
    r9 = t75;

    // 0x1406a56a5: seta bl
    rbx = t76;

    // 0x1406a56c5: add al, r15b
    rax = t77;

    // 0x1406a56c8: add al, dl
    rax = t77;

    // 0x1406a56ca: sub al, cl
    rax = t77;

    // 0x1406a56cc: movzx eax, al
    rax = t78;

    // 0x1406a56cf: shl eax, 0x1e
    rax = t79;

    // 0x1406a56d2: and r14d, 0x3fffffff
    r14 = t80;

    // 0x1406a56d9: or r14d, eax
    r14 = t81;

    // 0x1406a56e3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3050;

    // 0x1406a56e7: sub rcx, r10
    rcx = t82;

    // 0x1406a56f8: mov r13, qword ptr [rbp - 0x18]
    r13 = v2846;

    // 0x1406a56ff: add rax, rcx
    rax = t83;

    // 0x1406a570c: add r11, rax
    r11 = t84;

    // 0x1406a5719: imul rax, qword ptr [rbp - 0x98]
    rax = t85;

    // 0x1406a572b: mov rdi, rax
    rdi = v4651;

    // 0x1406a572e: mov r8, rax
    r8 = v4651;

    // 0x1406a5731: xor rdi, rsi
    rdi = t86;

    // 0x1406a5734: imul rdi, rsi
    rdi = t87;

    // 0x1406a5738: mov rdx, rdi
    rdx = v4668;

    // 0x1406a573b: shr rdx, 0x3c
    rdx = t88;

    // 0x1406a574a: mov rax, rdi
    rax = v4668;

    // 0x1406a5750: shr rax, cl
    rax = t89;

    // 0x1406a5753: mov ecx, edx
    rcx = t90;

    // 0x1406a5755: shr rax, cl
    rax = t91;

    // 0x1406a5758: xor rax, rdi
    rax = t92;

    // 0x1406a575b: imul rax, rsi
    rax = t93;

    // 0x1406a5769: mov rdi, r8
    rdi = v4659;

    // 0x1406a576c: xor rdi, rsi
    rdi = t94;

    // 0x1406a576f: imul rdi, rsi
    rdi = t95;

    // 0x1406a5773: mov rdx, rdi
    rdx = v4741;

    // 0x1406a5776: shr rdx, 0x3c
    rdx = t96;

    // 0x1406a577a: mov r9, rdi
    r9 = v4741;

    // 0x1406a5780: shr r9, cl
    r9 = t97;

    // 0x1406a5783: mov ecx, edx
    rcx = t98;

    // 0x1406a5785: shr r9, cl
    r9 = t99;

    // 0x1406a5788: xor r9, rdi
    r9 = t100;

    // 0x1406a578b: imul r9, rsi
    r9 = t101;

    // 0x1406a578f: xor rax, r9
    rax = t102;

    // 0x1406a579c: xor rsi, rax
    rsi = t103;

    // 0x1406a57a9: mov rbx, r8
    rbx = v4659;

    // 0x1406a57b0: mov rdi, r8
    rdi = v4659;

    // 0x1406a57b3: xor rdi, rax
    rdi = t104;

    // 0x1406a57b6: imul rdi, rax
    rdi = t105;

    // 0x1406a57ba: mov rdx, rdi
    rdx = v4826;

    // 0x1406a57bd: shr rdx, 0x3c
    rdx = t106;

    // 0x1406a57c1: mov r8, rdi
    r8 = v4826;

    // 0x1406a57cb: shr r8, cl
    r8 = t107;

    // 0x1406a57ce: mov ecx, edx
    rcx = t108;

    // 0x1406a57d0: shr r8, cl
    r8 = t109;

    // 0x1406a57d3: xor r8, rdi
    r8 = t110;

    // 0x1406a57d6: imul r8, rax
    r8 = t111;

    // 0x1406a57de: xor r8, r9
    r8 = t112;

    // 0x1406a57eb: xor rcx, r8
    rcx = t113;

    // 0x1406a57fa: or rcx, rsi
    rcx = t114;

    // 0x1406a57fd: sete al
    rax = t115;

    // 0x1406a580a: mov rdi, rbx
    rdi = v4804;

    // 0x1406a580d: xor rdi, rsi
    rdi = t116;

    // 0x1406a5810: imul rdi, rsi
    rdi = t117;

    // 0x1406a5814: mov rdx, rdi
    rdx = v4939;

    // 0x1406a5817: shr rdx, 0x3c
    rdx = t118;

    // 0x1406a581b: mov r8, rdi
    r8 = v4939;

    // 0x1406a5821: shr r8, cl
    r8 = t119;

    // 0x1406a5824: mov ecx, edx
    rcx = t120;

    // 0x1406a5826: shr r8, cl
    r8 = t121;

    // 0x1406a5829: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3919;

    // 0x1406a5831: mov rdx, r12
    rdx = v4902;

    // 0x1406a5834: xor r8, rdi
    r8 = t122;

    // 0x1406a5837: imul r8, rsi
    r8 = t123;

    // 0x1406a583b: xor r8, r9
    r8 = t124;

    // 0x1406a5850: sete cl
    rcx = t125;

    // 0x1406a5853: and ecx, eax
    rcx = t126;

    // 0x1406a5855: imul r11, rcx
    r11 = t127;

    // 0x1406a5859: mov r9, rcx
    r9 = v5017;

    // 0x1406a5860: add r11, r10
    r11 = t128;

    // 0x1406a5863: mov r12, qword ptr [rbp - 0x48]
    r12 = v2908;

    // 0x1406a5875: imul rax, qword ptr [rbp - 0x68]
    rax = t129;

    // 0x1406a587a: mov rdi, rdx
    rdi = v4982;

    // 0x1406a588e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2844;

    // 0x1406a58a8: imul rax, qword ptr [rbp - 0x30]
    rax = v5103;

    // 0x1406a58c4: mov rdx, r13
    rdx = v4622;

    // 0x1406a58c7: add rcx, qword ptr [rbp - 0x10]
    rcx = t130;

    // 0x1406a58d5: add rax, rcx
    rax = t131;

    // 0x1406a58d8: imul rax, r9
    rax = t132;

    // 0x1406a58dc: add rax, r10
    rax = t133;

    // 0x1406a58f1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3664;

    // 0x1406a58f5: sub r13, rcx
    r13 = v5185;

    // 0x1406a58fc: add r13, rcx
    r13 = v5189;

    // 0x1406a5909: mov r9, qword ptr [rbp - 0x60]
    r9 = v3104;

    // 0x1406a590d: mov rdi, r9
    rdi = v5213;

    // 0x1406a5917: mov rsi, rdi
    rsi = v5224;

    // 0x1406a5924: mov r11, rdi
    r11 = v5224;

    // 0x1406a593e: mov r8, r9
    r8 = v5213;

    // 0x1406a5948: mov rsi, r8
    rsi = v5290;

    // 0x1406a594f: mov r15, r8
    r15 = v5290;

    // 0x1406a596a: mov r14, r9
    r14 = v5213;

    // 0x1406a5974: mov rsi, r14
    rsi = v5338;

    // 0x1406a597b: mov r10, r14
    r10 = v5338;

    // 0x1406a59a3: mov r8, r9
    r8 = v5213;

    // 0x1406a59ad: mov rsi, r8
    rsi = v5411;

    // 0x1406a59b4: mov rbx, r8
    rbx = v5411;

    // 0x1406a5a1b: mov rcx, r9
    rcx = v5213;

    // 0x1406a5a25: mov rsi, rcx
    rsi = v5561;

    // 0x1406a5a2c: mov rbx, rcx
    rbx = v5561;

    // 0x1406a5a2f: mov r9, rcx
    r9 = v5561;

    // 0x1406a5a64: mov r15, rcx
    r15 = v5638;

    // 0x1406a5a75: mov r9, qword ptr [rbp - 0x88]
    r9 = v3035;

    // 0x1406a5a7c: mov r11, r9
    r11 = v5660;

    // 0x1406a5a7f: xor r11, rdi
    r11 = v5658;

    // 0x1406a5a86: mov rsi, r11
    rsi = v5671;

    // 0x1406a5a8d: mov r8, r11
    r8 = v5671;

    // 0x1406a5aab: mov r11, r9
    r11 = v5660;

    // 0x1406a5aae: xor r11, rdi
    r11 = v5715;

    // 0x1406a5ab5: mov rsi, r11
    rsi = v5726;

    // 0x1406a5abc: mov rbx, r11
    rbx = v5726;

    // 0x1406a5aea: mov rbx, r9
    rbx = v5660;

    // 0x1406a5aed: xor rbx, rdi
    rbx = v5786;

    // 0x1406a5af4: mov rsi, rbx
    rsi = v5797;

    // 0x1406a5afb: mov r14, rbx
    r14 = v5797;

    // 0x1406a5b36: mov rbx, r9
    rbx = v5660;

    // 0x1406a5b39: xor rbx, r11
    rbx = v5877;

    // 0x1406a5b40: mov rsi, rbx
    rsi = v5888;

    // 0x1406a5b47: mov r14, rbx
    r14 = v5888;

    // 0x1406a5b71: mov r14, rsi
    r14 = v5956;

    // 0x1406a5b7e: mov rbx, r9
    rbx = v5660;

    // 0x1406a5b81: xor rbx, r11
    rbx = v5960;

    // 0x1406a5b88: mov rsi, rbx
    rsi = v5971;

    // 0x1406a5b8f: mov r15, rbx
    r15 = v5971;

    // 0x1406a5bb7: mov rcx, r15
    rcx = v6033;

    // 0x1406a5bba: sub rcx, r10
    rcx = v6051;

    // 0x1406a5bce: add rdx, r10
    rdx = v5857;

    // 0x1406a5bd1: mov r15, rdx
    r15 = v6075;

    // 0x1406a5bde: mov r8, r9
    r8 = v5660;

    // 0x1406a5be1: xor r8, r10
    r8 = v6085;

    // 0x1406a5be8: mov rsi, r8
    rsi = v6096;

    // 0x1406a5bef: mov r14, qword ptr [rbp - 0x18]
    r14 = v2846;

    // 0x1406a5bfc: mov rdi, r8
    rdi = v6096;

    // 0x1406a5c16: mov rbx, r9
    rbx = v5660;

    // 0x1406a5c19: xor rbx, r11
    rbx = v6155;

    // 0x1406a5c20: mov rsi, rbx
    rsi = v6166;

    // 0x1406a5c27: mov r8, rbx
    r8 = v6166;

    // 0x1406a5c4c: mov r11, r9
    r11 = v5660;

    // 0x1406a5c4f: xor r11, r10
    r11 = v6221;

    // 0x1406a5c56: mov rsi, r11
    rsi = v6232;

    // 0x1406a5c5d: mov rbx, r11
    rbx = v6232;

    // 0x1406a5c91: mov r14, qword ptr [rbp - 0x30]
    r14 = v2927;

    // 0x1406a5ca9: sub rdi, r15
    rdi = v6323;

    // 0x1406a5cac: imul rdi, rax
    rdi = v6325;

    // 0x1406a5cb0: mov r10, rdi
    r10 = v6333;

    // 0x1406a5cc3: mov r11, r9
    r11 = v5660;

    // 0x1406a5cc6: xor r11, rdi
    r11 = v6348;

    // 0x1406a5ccd: mov rsi, r11
    rsi = v6359;

    // 0x1406a5cd4: mov r12, r11
    r12 = v6359;

    // 0x1406a5ce1: mov rax, qword ptr [rbp - 0x28]
    rax = v5115;

    // 0x1406a5ce5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5480;

    // 0x1406a5cf4: mov rcx, r14
    rcx = v6303;

    // 0x1406a5d17: mov r14, rsi
    r14 = v6450;

    // 0x1406a5d28: xor r9, rdi
    r9 = v6470;

    // 0x1406a5d2f: mov rsi, r9
    rsi = v6479;

    // 0x1406a5d36: mov rax, r9
    rax = v6479;

    // 0x1406a5d4d: sub rax, r15
    rax = v6523;

    // 0x1406a5d5d: mov r8, qword ptr [rbp - 0x38]
    r8 = v4659;

    // 0x1406a5d61: xor r8, rdi
    r8 = t134;

    // 0x1406a5d64: imul r8, rdi
    r8 = t135;

    // 0x1406a5d68: mov rdx, r8
    rdx = v6557;

    // 0x1406a5d6b: shr rdx, 0x3c
    rdx = t136;

    // 0x1406a5d6f: mov r11, r8
    r11 = v6557;

    // 0x1406a5d77: shr r11, cl
    r11 = t137;

    // 0x1406a5d7a: mov ecx, edx
    rcx = t138;

    // 0x1406a5d7c: shr r11, cl
    r11 = t139;

    // 0x1406a5d90: mov rcx, r10
    rcx = v6337;

    // 0x1406a5d9a: lea rax, [r10 + r12]
    rax = v6337;

    // 0x1406a5da9: add rax, r15
    rax = v6620;

    // 0x1406a5db9: xor r11, r8
    r11 = t140;

    // 0x1406a5dbc: imul r11, rdi
    r11 = t141;

    // 0x1406a5dc0: xor r11, qword ptr [rbp - 0x20]
    r11 = t142;

    // 0x1406a5dc8: mov rax, qword ptr [rbp - 0x18]
    rax = v2846;

    // 0x1406a5dcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2908;

    // 0x1406a5dde: mov rax, r11
    rax = v6673;

    // 0x1406a5de1: sub rax, r15
    rax = v6719;

    // 0x1406a5de4: sub rax, rcx
    rax = t143;

    // 0x1406a5de7: sub rax, r12
    rax = v6729;

    // 0x1406a5dea: sub rax, r10
    rax = v6737;

    // 0x1406a5df7: add r8, rax
    r8 = t144;

    // 0x1406a5e04: mov r15, qword ptr [rbp - 0x58]
    r15 = v3897;

    // 0x1406a5e08: mov r9, r15
    r9 = v6765;

    // 0x1406a5e0b: xor r9, rax
    r9 = v6763;

    // 0x1406a5e12: mov rdx, r9
    rdx = v6776;

    // 0x1406a5e19: mov rdi, r9
    rdi = v6776;

    // 0x1406a5e37: mov r11, r15
    r11 = v6765;

    // 0x1406a5e3a: xor r11, rax
    r11 = v6820;

    // 0x1406a5e41: mov rdx, r11
    rdx = v6831;

    // 0x1406a5e48: mov r9, r11
    r9 = v6831;

    // 0x1406a5e5f: mov rax, qword ptr [rbp - 8]
    rax = v5017;

    // 0x1406a5e69: mov r13, rsi
    r13 = v6693;

    // 0x1406a5e90: mov r11, r15
    r11 = v6765;

    // 0x1406a5e93: xor r11, rdi
    r11 = v6929;

    // 0x1406a5e9a: mov rdx, r11
    rdx = v6940;

    // 0x1406a5ea1: mov rbx, r11
    rbx = v6940;

    // 0x1406a5ed9: mov rbx, r15
    rbx = v6765;

    // 0x1406a5edc: xor rbx, r11
    rbx = v7017;

    // 0x1406a5ee3: mov rdx, rbx
    rdx = v7028;

    // 0x1406a5eea: mov r13, rbx
    r13 = v7028;

    // 0x1406a5f1e: xor r15, r11
    r15 = v7098;

    // 0x1406a5f25: mov rdx, r15
    rdx = v7107;

    // 0x1406a5f2c: mov r13, r15
    r13 = v7107;

    // 0x1406a5f3e: mov rdx, rax
    rdx = v7147;

    // 0x1406a5f4b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6083;

    // 0x1406a5f4f: sub r13, rcx
    r13 = v7167;

    // 0x1406a5f59: sub r13, r12
    r13 = v7184;

    // 0x1406a5f5c: sub r13, r10
    r13 = v7192;

    // 0x1406a5f5f: sub r13, r8
    r13 = v7200;

    // 0x1406a5f6f: add rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x1406a5f7d: add rcx, r10
    rcx = v7234;

    // 0x1406a5f80: add rcx, r8
    rcx = v7242;

    // 0x1406a5f87: mov r11, rdx
    r11 = v7154;

    // 0x1406a5f8e: add rcx, rax
    rcx = v7250;

    // 0x1406a5f9f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2846;

    // 0x1406a5fa6: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x1406a5faa: sub rax, rcx
    rax = t145;

    // 0x1406a5fb7: add rdx, rax
    rdx = t146;

    // 0x1406a5fd4: mov r9, qword ptr [rbp - 0x20]
    r9 = v6702;

    // 0x1406a5fd8: mov r15, r9
    r15 = v7354;

    // 0x1406a5fdb: or r15, rbx
    r15 = v7347;

    // 0x1406a5fde: mov r8, qword ptr [rbp - 0x28]
    r8 = v6450;

    // 0x1406a5fe2: or r15, r8
    r15 = v7365;

    // 0x1406a5fec: sub rsi, rdx
    rsi = v7378;

    // 0x1406a5ffc: add rdx, rcx
    rdx = v7298;

    // 0x1406a600c: mov r10, rcx
    r10 = v7414;

    // 0x1406a600f: mov rcx, r11
    rcx = v7262;

    // 0x1406a6012: mov r11, qword ptr [rbp - 8]
    r11 = v6879;

    // 0x1406a6016: or rcx, r11
    rcx = v7426;

    // 0x1406a6019: mov r14, rcx
    r14 = v7428;

    // 0x1406a6024: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3881;

    // 0x1406a6028: mov edx, esi
    rdx = t147;

    // 0x1406a602a: shl edx, cl
    rdx = t148;

    // 0x1406a602c: xor edx, esi
    rdx = t149;

    // 0x1406a602e: mov r13, rsi
    r13 = v7454;

    // 0x1406a6039: mov esi, edx
    rsi = t149;

    // 0x1406a603b: shr esi, cl
    rsi = t150;

    // 0x1406a6041: mov r12, r14
    r12 = v7435;

    // 0x1406a6048: add r10, rax
    r10 = v7422;

    // 0x1406a604f: xor esi, edx
    rsi = t151;

    // 0x1406a6059: mov edx, esi
    rdx = t151;

    // 0x1406a605b: shl edx, cl
    rdx = t152;

    // 0x1406a605d: xor edx, esi
    rdx = t153;

    // 0x1406a60a7: imul edx, eax
    rdx = t154;

    // 0x1406a60b4: imul rax, rdx
    rax = t155;

    // 0x1406a60c5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2996;

    // 0x1406a60cc: add rsi, rdx
    rsi = t156;

    // 0x1406a60cf: or rbx, r8
    rbx = v7365;

    // 0x1406a60da: add rax, rdx
    rax = t157;

    // 0x1406a60dd: sub rax, rsi
    rax = v7711;

    // 0x1406a60e0: add rdx, r13
    rdx = t158;

    // 0x1406a60e3: sub rdx, rsi
    rdx = v7727;

    // 0x1406a60e6: add rsi, rcx
    rsi = v7585;

    // 0x1406a60ed: sub rdx, rax
    rdx = v7735;

    // 0x1406a60f0: add rsi, rax
    rsi = v7743;

    // 0x1406a6104: add r13, rdx
    r13 = v7773;

    // 0x1406a6107: mov rax, qword ptr [rbp - 0xf8]
    rax = v3009;

    // 0x1406a610e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3300;

    // 0x1406a6115: add rax, r10
    rax = t159;

    // 0x1406a6118: mov r9, r15
    r9 = v7367;

    // 0x1406a611b: or r9, r11
    r9 = v7426;

    // 0x1406a611e: mov r12, qword ptr [rbp - 0x30]
    r12 = v7154;

    // 0x1406a6122: or r9, r12
    r9 = v7814;

    // 0x1406a6133: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4659;

    // 0x1406a6137: mov rsi, rdi
    rsi = v7829;

    // 0x1406a613a: xor rsi, r8
    rsi = t160;

    // 0x1406a613d: imul rsi, r8
    rsi = t161;

    // 0x1406a6141: mov rdx, rsi
    rdx = v7840;

    // 0x1406a6144: shr rdx, 0x3c
    rdx = t162;

    // 0x1406a6148: mov rax, rsi
    rax = v7840;

    // 0x1406a6150: shr rax, cl
    rax = t163;

    // 0x1406a6153: mov ecx, edx
    rcx = t164;

    // 0x1406a6155: shr rax, cl
    rax = t165;

    // 0x1406a6158: xor esi, eax
    rsi = t166;

    // 0x1406a615a: imul r8d, esi
    r8 = t167;

    // 0x1406a6168: mov rax, rdi
    rax = v7829;

    // 0x1406a616b: xor rax, rdx
    rax = t168;

    // 0x1406a616e: imul rax, rdx
    rax = t169;

    // 0x1406a6172: mov rsi, rax
    rsi = v7900;

    // 0x1406a6175: shr rsi, 0x3c
    rsi = t170;

    // 0x1406a6179: mov rdi, rax
    rdi = v7900;

    // 0x1406a617e: shr rdi, cl
    rdi = t171;

    // 0x1406a6181: mov ecx, esi
    rcx = t172;

    // 0x1406a6183: shr rdi, cl
    rdi = t173;

    // 0x1406a6186: xor eax, edi
    rax = t174;

    // 0x1406a6188: imul edx, eax
    rdx = t175;

    // 0x1406a618b: xor edx, r8d
    rdx = t176;

    // 0x1406a618e: mov ecx, edx
    rcx = t176;

    // 0x1406a6190: xor cl, 0xc5
    rcx = t177;

    // 0x1406a6193: add cl, 0xe4
    rcx = t178;

    // 0x1406a6196: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3881;

    // 0x1406a619a: mov eax, esi
    rax = t179;

    // 0x1406a619c: shl eax, cl
    rax = t180;

    // 0x1406a61a8: add rcx, qword ptr [rbp - 0x100]
    rcx = t181;

    // 0x1406a61b7: xor eax, esi
    rax = t182;

    // 0x1406a61b9: add r9, rcx
    r9 = v7987;

    // 0x1406a61c6: imul rsi, rax
    rsi = t183;

    // 0x1406a61ca: mov rdi, r10
    rdi = v7795;

    // 0x1406a61cd: add rsi, r10
    rsi = t184;

    // 0x1406a61d0: sub rsi, r15
    rsi = v8023;

    // 0x1406a61d3: add rdi, rax
    rdi = t185;

    // 0x1406a61d6: sub rdi, r15
    rdi = v8039;

    // 0x1406a61d9: add r15, rcx
    r15 = v7987;

    // 0x1406a61e0: sub rdi, rsi
    rdi = v8047;

    // 0x1406a61e3: add r15, rsi
    r15 = v8055;

    // 0x1406a61ea: add r15, rdi
    r15 = v8075;

    // 0x1406a61fb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3035;

    // 0x1406a6202: sub rcx, rsi
    rcx = v8106;

    // 0x1406a6209: mov r8, qword ptr [rbp - 0x58]
    r8 = v7594;

    // 0x1406a620d: sub r8, rsi
    r8 = v8122;

    // 0x1406a6214: sub r8, rcx
    r8 = v8124;

    // 0x1406a6224: mov r8, r12
    r8 = v7814;

    // 0x1406a622b: xor dl, 0x1e
    rdx = t186;

    // 0x1406a622e: add dl, 0x15
    rdx = t187;

    // 0x1406a6231: mov r12d, eax
    r12 = t182;

    // 0x1406a6234: mov ecx, edx
    rcx = t188;

    // 0x1406a6236: shr r12d, cl
    r12 = t189;

    // 0x1406a6239: add rsi, rdi
    rsi = v8132;

    // 0x1406a623c: xor r12d, eax
    r12 = t190;

    // 0x1406a6249: imul rax, r12
    rax = t191;

    // 0x1406a624d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3052;

    // 0x1406a6254: sub rax, rcx
    rax = v8204;

    // 0x1406a625b: mov r10, r11
    r10 = v7426;

    // 0x1406a625e: sub r12, rcx
    r12 = v8195;

    // 0x1406a6261: add rcx, rax
    rcx = v8218;

    // 0x1406a6264: sub r12, rax
    r12 = v8224;

    // 0x1406a626b: add r12, rcx
    r12 = v8232;

    // 0x1406a626e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3065;

    // 0x1406a6275: mov rax, qword ptr [rbp - 0x98]
    rax = v3078;

    // 0x1406a627c: sub rax, rcx
    rax = t192;

    // 0x1406a627f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7689;

    // 0x1406a6287: sub rax, rdi
    rax = v8264;

    // 0x1406a628a: mov rdx, rax
    rdx = v8278;

    // 0x1406a6297: add rax, rdx
    rax = t193;

    // 0x1406a629a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4659;

    // 0x1406a629e: sub r15, rcx
    r15 = t194;

    // 0x1406a62a1: add rcx, rdi
    rcx = v8260;

    // 0x1406a62a4: sub r15, rdi
    r15 = v8300;

    // 0x1406a62a7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6702;

    // 0x1406a62af: add rcx, rax
    rcx = v8308;

    // 0x1406a62b2: sub r15, rax
    r15 = v8316;

    // 0x1406a62ba: add r15, rcx
    r15 = v8330;

    // 0x1406a62d6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3091;

    // 0x1406a62e0: sub rcx, rax
    rcx = v8382;

    // 0x1406a62e3: mov rdx, rcx
    rdx = v8390;

    // 0x1406a62f3: add rax, r14
    rax = v8358;

    // 0x1406a62f6: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6004;

    // 0x1406a6301: add rax, rcx
    rax = v8410;

    // 0x1406a6315: add rcx, rax
    rcx = v8424;

    // 0x1406a6336: add rdx, rax
    rdx = v8466;

    // 0x1406a634a: mov rax, qword ptr [rbp - 0xe0]
    rax = v5616;

    // 0x1406a6362: mov rax, qword ptr [rbp - 0x10]
    rax = v7275;

    // 0x1406a636e: mov r10, qword ptr [rbp - 0x110]
    r10 = v2673;

    // 0x1406a6378: mov r14, qword ptr [rbp - 0x68]
    r14 = v7521;

    // 0x1406a6388: mov r9, qword ptr [rbp - 0x40]
    r9 = v8087;

    // 0x1406a63af: mov r12, r10
    r12 = v8518;

    // 0x1406a63b6: or r8, r11
    r8 = v8625;

    // 0x1406a63b9: mov r14, r11
    r14 = v8418;

    // 0x1406a63bc: imul r8, rdi
    r8 = v8488;

    // 0x1406a63cd: mov r13, rbx
    r13 = v8324;

    // 0x1406a63d4: add rdx, r8
    rdx = v8636;

    // 0x1406a63f1: mov r15, qword ptr [rbp - 8]
    r15 = v6879;

    // 0x1406a63f9: add rdi, rsi
    rdi = v8676;

    // 0x1406a6403: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3022;

    // 0x1406a640a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5495;

    // 0x1406a641e: mov r11, qword ptr [rbp - 0x60]
    r11 = v5638;

    // 0x1406a6426: add rdx, rbx
    rdx = v8709;

    // 0x1406a6429: mov rsi, rdx
    rsi = v8737;

    // 0x1406a642f: mov rdi, rsi
    rdi = v8747;

    // 0x1406a6432: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x1406a644d: sub rsi, r8
    rsi = v8747;

    // 0x1406a6461: sub rdi, r8
    rdi = v8759;

    // 0x1406a6464: sub rdi, r9
    rdi = v8803;

    // 0x1406a6477: add rdx, r8
    rdx = v8829;

    // 0x1406a647a: add rdx, r9
    rdx = v8837;

    // 0x1406a648e: add rdi, rsi
    rdi = v8855;

    // 0x1406a6499: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6033;

    // 0x1406a64a0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6673;

    // 0x1406a64a4: sub rdi, rsi
    rdi = t195;

    // 0x1406a64b1: add rdx, rdi
    rdx = t196;

    // 0x1406a64b7: mov rdi, rsi
    rdi = v8908;

    // 0x1406a64cb: add rsi, rdx
    rsi = v8920;

    // 0x1406a64fc: add rsi, rdi
    rsi = v8963;

    // 0x1406a6503: sub rdi, rsi
    rdi = v8959;

    // 0x1406a6510: add r8, rdi
    r8 = v8985;

    // 0x1406a6513: imul r8, qword ptr [rbp - 0xd0]
    r8 = v8987;

    // 0x1406a6530: sub rdi, r9
    rdi = v8999;

    // 0x1406a653a: sub rdi, rcx
    rdi = v9021;

    // 0x1406a654e: sub rdi, r10
    rdi = v9041;

    // 0x1406a6563: add rdx, rbx
    rdx = v8709;

    // 0x1406a6566: add rdx, rsi
    rdx = v9085;

    // 0x1406a656c: add rdx, r9
    rdx = v9101;

    // 0x1406a656f: add rdx, rcx
    rdx = v9109;

    // 0x1406a6572: add rdx, r10
    rdx = v9117;

    // 0x1406a6575: add rdx, r11
    rdx = v9125;

    // 0x1406a658f: pop rbp
    rbp = v2057;

    // 0x140421c1f: mov rsp, r12
    rsp = v8623;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8531;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7785;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8007;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8566;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8186;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8252;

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
    rdx = v8350;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140421c2f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x1403b5725: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b53543: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b53551: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b53563: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142b53578: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1406a51e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406a51f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x4d;
    *(uint8_t*)0x7fff001fed8d = 0x50;
    *(uint8_t*)0x7fff001fed8c = 0x34;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0xfb;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1406a5203: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1406a5254: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe922b84dcfc8986c;

    // 0x1406a5268: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa48fb2bf026adbc;

    // 0x1406a526f: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x1406a527d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa48fb2bf026adbb;

    // 0x1406a5293: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x1406a52a2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t288;
    *(uint8_t*)0x7fff001feda6 = t289;
    *(uint8_t*)0x7fff001feda5 = t290;
    *(uint8_t*)0x7fff001feda4 = t291;
    *(uint8_t*)0x7fff001feda3 = t292;
    *(uint8_t*)0x7fff001feda2 = t293;
    *(uint8_t*)0x7fff001feda1 = t294;
    *(uint64_t*)0x7fff001feda0 = v2996;

    // 0x1406a52ae: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t295;
    *(uint8_t*)0x7fff001fed3e = t296;
    *(uint8_t*)0x7fff001fed3d = t297;
    *(uint8_t*)0x7fff001fed3c = t298;
    *(uint8_t*)0x7fff001fed3b = t299;
    *(uint8_t*)0x7fff001fed3a = t300;
    *(uint8_t*)0x7fff001fed39 = t301;
    *(uint64_t*)0x7fff001fed38 = v3009;

    // 0x1406a52bd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3022;

    // 0x1406a52cc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3035;

    // 0x1406a52eb: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3052;

    // 0x1406a52fa: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t302;
    *(uint8_t*)0x7fff001fed16 = t303;
    *(uint8_t*)0x7fff001fed15 = t304;
    *(uint8_t*)0x7fff001fed14 = t305;
    *(uint8_t*)0x7fff001fed13 = t306;
    *(uint8_t*)0x7fff001fed12 = t307;
    *(uint8_t*)0x7fff001fed11 = t308;
    *(uint64_t*)0x7fff001fed10 = v3065;

    // 0x1406a5309: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t309;
    *(uint8_t*)0x7fff001fed9e = t310;
    *(uint8_t*)0x7fff001fed9d = t311;
    *(uint8_t*)0x7fff001fed9c = t312;
    *(uint8_t*)0x7fff001fed9b = t313;
    *(uint8_t*)0x7fff001fed9a = t314;
    *(uint8_t*)0x7fff001fed99 = t315;
    *(uint64_t*)0x7fff001fed98 = v3078;

    // 0x1406a5318: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x14;
    *(uint8_t*)0x7fff001fed0e = 0x11;
    *(uint8_t*)0x7fff001fed0d = 0x91;
    *(uint8_t*)0x7fff001fed0c = 0x43;
    *(uint8_t*)0x7fff001fed0b = 0x61;
    *(uint8_t*)0x7fff001fed0a = 0x43;
    *(uint8_t*)0x7fff001fed09 = 0x6;
    *(uint64_t*)0x7fff001fed08 = v3091;

    // 0x1406a5327: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3104;

    // 0x1406a533d: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001ff02f = t295;
    *(uint8_t*)0x7fff001ff02e = t296;
    *(uint8_t*)0x7fff001ff02d = t297;
    *(uint8_t*)0x7fff001ff02c = t298;
    *(uint8_t*)0x7fff001ff02b = t299;
    *(uint8_t*)0x7fff001ff02a = t300;
    *(uint8_t*)0x7fff001ff029 = t301;
    *(uint64_t*)0x7fff001ff028 = v3009;

    // 0x1406a534b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x1406a5390: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x2;
    *(uint64_t*)0x7fff001ff020 = v3201;

    // 0x1406a5394: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v3050;

    // 0x1406a53cb: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t323;
    *(uint8_t*)0x7fff001fed36 = t324;
    *(uint8_t*)0x7fff001fed35 = t325;
    *(uint8_t*)0x7fff001fed34 = t326;
    *(uint8_t*)0x7fff001fed33 = t327;
    *(uint8_t*)0x7fff001fed32 = t328;
    *(uint8_t*)0x7fff001fed31 = t329;
    *(uint64_t*)0x7fff001fed30 = v3279;

    // 0x1406a53df: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t330;
    *(uint8_t*)0x7fff001fed46 = t331;
    *(uint8_t*)0x7fff001fed45 = t332;
    *(uint8_t*)0x7fff001fed44 = t333;
    *(uint8_t*)0x7fff001fed43 = t334;
    *(uint8_t*)0x7fff001fed42 = t335;
    *(uint8_t*)0x7fff001fed41 = t336;
    *(uint64_t*)0x7fff001fed40 = v3300;

    // 0x1406a53e9: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t337;
    *(uint8_t*)0x7fff001fed2e = t338;
    *(uint8_t*)0x7fff001fed2d = t339;
    *(uint8_t*)0x7fff001fed2c = t340;
    *(uint8_t*)0x7fff001fed2b = t341;
    *(uint8_t*)0x7fff001fed2a = t342;
    *(uint8_t*)0x7fff001fed29 = t343;
    *(uint64_t*)0x7fff001fed28 = v3319;

    // 0x1406a5406: mov r10d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x1406a5409: and r10d, 0x3ffffc
    *(bytes<0>*)<sym> = t345;

    // 0x1406a5410: lea ebx, [rsi + r9]
    *(bytes<0>*)<sym> = t344;

    // 0x1406a5419: and ebx, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x1406a5429: mov r14d, edx
    *(bytes<0>*)<sym> = t347;

    // 0x1406a542c: and r14d, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1406a5432: cmp r10d, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x1406a5439: add r8d, r11d
    *(bytes<0>*)<sym> = t350;

    // 0x1406a543c: lea r10d, [r8 + rdx]
    *(bytes<0>*)<sym> = t351;

    // 0x1406a544a: and r15d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x1406a5458: add esi, r10d
    *(bytes<0>*)<sym> = t353;

    // 0x1406a545b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1406a5465: cmp r14d, r15d
    *(bytes<0>*)<sym> = t354;

    // 0x1406a546f: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t355;

    // 0x1406a547a: and r14d, r11d
    *(bytes<0>*)<sym> = t356;

    // 0x1406a547d: or r14d, r12d
    *(bytes<0>*)<sym> = t357;

    // 0x1406a5480: add r14d, esi
    *(bytes<0>*)<sym> = t358;

    // 0x1406a54df: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2908;

    // 0x1406a54eb: lea r14d, [rax + r9]
    *(bytes<0>*)<sym> = t344;

    // 0x1406a54ef: and r14d, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x1406a54f8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3664;

    // 0x1406a5506: cmp esi, r14d
    *(bytes<0>*)<sym> = t360;

    // 0x1406a550c: add edx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x1406a5510: and ecx, edi
    *(bytes<0>*)<sym> = t362;

    // 0x1406a5520: add esi, r10d
    *(bytes<0>*)<sym> = t353;

    // 0x1406a5525: cmp ebx, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x1406a552d: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t364;

    // 0x1406a5536: and ecx, eax
    *(bytes<0>*)<sym> = t365;

    // 0x1406a5538: or ecx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x1406a553a: add ecx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x1406a5561: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t368;

    // 0x1406a5575: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3919;

    // 0x1406a557f: mov ebx, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x1406a5582: and ebx, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x1406a5585: and edi, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x1406a5588: and eax, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x1406a5590: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3897;

    // 0x1406a5597: mov esi, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x1406a559a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v3881;

    // 0x1406a559e: shr esi, 0xa
    *(bytes<0>*)<sym> = t378;

    // 0x1406a55a5: and esi, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x1406a55ab: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3901;

    // 0x1406a55b5: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a55bf: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a55d5: shl r14d, 0xa
    *(bytes<0>*)<sym> = t380;

    // 0x1406a55d9: or r14d, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1406a55dc: and ebx, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x1406a55df: and r15d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x1406a55e6: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4131;

    // 0x1406a55ea: shr r9d, 0x14
    *(bytes<0>*)<sym> = t382;

    // 0x1406a55f2: and r9d, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x1406a55fb: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1406a5601: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a560d: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a5622: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a562a: mov dword ptr [rbp - 0x20], r13d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1406a5635: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a564b: and ebx, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x1406a5653: and r8d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1406a5656: shl eax, 0x14
    *(bytes<0>*)<sym> = t385;

    // 0x1406a5659: and r14d, 0xfffff
    *(bytes<0>*)<sym> = t386;

    // 0x1406a5660: or r14d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1406a5672: shr eax, 0x1e
    *(bytes<0>*)<sym> = t388;

    // 0x1406a567d: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v4401;

    // 0x1406a5681: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a5692: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a56a1: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a56b4: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406a56cc: movzx eax, al
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x1406a56cf: shl eax, 0x1e
    *(bytes<0>*)<sym> = t391;

    // 0x1406a56d2: and r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t392;

    // 0x1406a56d9: or r14d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x1406a56ea: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v4601;

    // 0x1406a5753: mov ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x1406a5783: mov ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x1406a57ac: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v4659;

    // 0x1406a57ce: mov ecx, edx
    *(bytes<0>*)<sym> = t410;

    // 0x1406a57da: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t411;
    *(uint8_t*)0x7fff001fee16 = t412;
    *(uint8_t*)0x7fff001fee15 = t413;
    *(uint8_t*)0x7fff001fee14 = t414;
    *(uint8_t*)0x7fff001fee13 = t415;
    *(uint8_t*)0x7fff001fee12 = t416;
    *(uint8_t*)0x7fff001fee11 = t417;
    *(uint64_t*)0x7fff001fee10 = v4782;

    // 0x1406a5824: mov ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1406a582d: mov dword ptr [rcx + r12], r14d
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint32_t*)0x7fff001fed80 = v4589;

    // 0x1406a5848: cmp r8, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x1406a5853: and ecx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1406a585c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t424;
    *(uint8_t*)0x7fff001fee2e = t425;
    *(uint8_t*)0x7fff001fee2d = t426;
    *(uint8_t*)0x7fff001fee2c = t427;
    *(uint8_t*)0x7fff001fee2b = t428;
    *(uint8_t*)0x7fff001fee2a = t429;
    *(uint8_t*)0x7fff001fee29 = t430;
    *(uint64_t*)0x7fff001fee28 = v5017;

    // 0x1406a587d: mov qword ptr [r11 + rdx], rax
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v5057;

    // 0x1406a58b0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5115;

    // 0x1406a59e9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5480;

    // 0x1406a59f0: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x7d;
    *(uint8_t*)0x7fff001fedbd = 0x31;
    *(uint8_t*)0x7fff001fedbc = 0x6;
    *(uint8_t*)0x7fff001fedbb = 0x6c;
    *(uint8_t*)0x7fff001fedba = 0x16;
    *(uint8_t*)0x7fff001fedb9 = 0xd5;
    *(uint64_t*)0x7fff001fedb8 = v5495;

    // 0x1406a5a06: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x5f;
    *(uint8_t*)0x7fff001fed4e = 0xf3;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0xb3;
    *(uint8_t*)0x7fff001fed4a = 0xe5;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v5530;

    // 0x1406a5a53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0xa4;
    *(uint8_t*)0x7fff001fed55 = 0x19;
    *(uint8_t*)0x7fff001fed54 = 0x5d;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0x6a;
    *(uint8_t*)0x7fff001fed51 = 0x87;
    *(uint64_t*)0x7fff001fed50 = v5616;

    // 0x1406a5a67: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5638;

    // 0x1406a5b6a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xee0cdc4da65f7cbc;

    // 0x1406a5b9f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6004;

    // 0x1406a5bb0: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x2b;
    *(uint8_t*)0x7fff001fed5d = 0x62;
    *(uint8_t*)0x7fff001fed5c = 0x33;
    *(uint8_t*)0x7fff001fed5b = 0x84;
    *(uint8_t*)0x7fff001fed5a = 0xc3;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v6033;

    // 0x1406a5c98: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6305;

    // 0x1406a5ce9: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5203;

    // 0x1406a5d06: cmp r12, rax
    *(bytes<0>*)<sym> = 0x891dc4450dda5a46;

    // 0x1406a5d1a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6450;

    // 0x1406a5d7a: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1406a5d93: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x57;
    *(uint8_t*)0x7fff001fed7e = 0xde;
    *(uint8_t*)0x7fff001fed7d = 0xa3;
    *(uint8_t*)0x7fff001fed7c = 0x6a;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0xd9;
    *(uint8_t*)0x7fff001fed79 = 0x9a;
    *(uint64_t*)0x7fff001fed78 = v6337;

    // 0x1406a5d9e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x57;
    *(uint8_t*)0x7fff001fed76 = 0xde;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0x6a;
    *(uint8_t*)0x7fff001fed73 = 0xc2;
    *(uint8_t*)0x7fff001fed72 = 0xd9;
    *(uint8_t*)0x7fff001fed71 = 0x9a;
    *(uint64_t*)0x7fff001fed70 = v6620;

    // 0x1406a5da5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6083;

    // 0x1406a5dc4: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t439;
    *(uint8_t*)0x7fff001fedc6 = t440;
    *(uint8_t*)0x7fff001fedc5 = t441;
    *(uint8_t*)0x7fff001fedc4 = t442;
    *(uint8_t*)0x7fff001fedc3 = t443;
    *(uint8_t*)0x7fff001fedc2 = t444;
    *(uint8_t*)0x7fff001fedc1 = t445;
    *(uint64_t*)0x7fff001fedc0 = v6673;

    // 0x1406a5dd6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6702;

    // 0x1406a5e65: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6879;

    // 0x1406a5e7f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea5bc71ec48cb6e5;

    // 0x1406a5ec8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6f02e8954271061;

    // 0x1406a5f0e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x255cbd4be986b316;

    // 0x1406a5f8a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7154;

    // 0x1406a5f91: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x26;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0xf3;
    *(uint8_t*)0x7fff001fee24 = 0x9e;
    *(uint8_t*)0x7fff001fee23 = 0xd8;
    *(uint8_t*)0x7fff001fee22 = 0x88;
    *(uint8_t*)0x7fff001fee21 = 0x96;
    *(uint64_t*)0x7fff001fee20 = v7275;

    // 0x1406a6028: mov edx, esi
    *(bytes<0>*)<sym> = t446;

    // 0x1406a602a: shl edx, cl
    *(bytes<0>*)<sym> = t447;

    // 0x1406a602c: xor edx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x1406a603b: shr esi, cl
    *(bytes<0>*)<sym> = t449;

    // 0x1406a6044: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7435;

    // 0x1406a604b: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v7521;

    // 0x1406a604f: xor esi, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1406a605b: shl edx, cl
    *(bytes<0>*)<sym> = t451;

    // 0x1406a605d: xor edx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x1406a6079: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x78;
    *(uint8_t*)0x7fff001fedde = 0x10;
    *(uint8_t*)0x7fff001feddd = 0x1;
    *(uint8_t*)0x7fff001feddc = 0xb3;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0x55;
    *(uint8_t*)0x7fff001fedd9 = 0x2c;
    *(uint64_t*)0x7fff001fedd8 = v7594;

    // 0x1406a6097: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xa7;
    *(uint8_t*)0x7fff001fedee = 0x78;
    *(uint8_t*)0x7fff001feded = 0x6d;
    *(uint8_t*)0x7fff001fedec = 0xe3;
    *(uint8_t*)0x7fff001fedeb = 0x72;
    *(uint8_t*)0x7fff001fedea = 0x2d;
    *(uint8_t*)0x7fff001fede9 = 0x88;
    *(uint64_t*)0x7fff001fede8 = v7623;

    // 0x1406a60a7: imul edx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1406a60d2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7689;

    // 0x1406a6153: mov ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x1406a6158: xor esi, eax
    *(bytes<0>*)<sym> = t455;

    // 0x1406a615a: imul r8d, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1406a6181: mov ecx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1406a6186: xor eax, edi
    *(bytes<0>*)<sym> = t458;

    // 0x1406a6188: imul edx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x1406a618b: xor edx, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x1406a619a: mov eax, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1406a619c: shl eax, cl
    *(bytes<0>*)<sym> = t462;

    // 0x1406a61b7: xor eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1406a61ed: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t464;
    *(uint8_t*)0x7fff001fedf6 = t465;
    *(uint8_t*)0x7fff001fedf5 = t466;
    *(uint8_t*)0x7fff001fedf4 = t467;
    *(uint8_t*)0x7fff001fedf3 = t468;
    *(uint8_t*)0x7fff001fedf2 = t469;
    *(uint8_t*)0x7fff001fedf1 = t470;
    *(uint64_t*)0x7fff001fedf0 = v8087;

    // 0x1406a6234: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1406a6236: shr r12d, cl
    *(bytes<0>*)<sym> = t472;

    // 0x1406a623c: xor r12d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1406a6375: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0x4c;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v8516;

    // 0x1406a637c: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0xff;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v8531;

    // 0x1406a6380: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7785;

    // 0x1406a6384: mov qword ptr [r10 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t474;
    *(uint8_t*)0x7fff001fee96 = t475;
    *(uint8_t*)0x7fff001fee95 = t476;
    *(uint8_t*)0x7fff001fee94 = t477;
    *(uint8_t*)0x7fff001fee93 = t478;
    *(uint8_t*)0x7fff001fee92 = t479;
    *(uint8_t*)0x7fff001fee91 = t480;
    *(uint64_t*)0x7fff001fee90 = v8007;

    // 0x1406a638c: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v8566;

    // 0x1406a6393: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8186;

    // 0x1406a639a: mov qword ptr [r10 + 0x128], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8252;

    // 0x1406a63a1: mov qword ptr [r10 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v8350;

    // 0x1406a63a8: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdf;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0xd2;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0x13;
    *(uint8_t*)0x7fff001fefda = 0x66;
    *(uint8_t*)0x7fff001fefd9 = 0x8f;
    *(uint64_t*)0x7fff001fefd8 = v8478;

    // 0x1406a63fc: mov qword ptr [r10 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x20;
    *(uint8_t*)0x7fff001fefe6 = 0x62;
    *(uint8_t*)0x7fff001fefe5 = 0xb2;
    *(uint8_t*)0x7fff001fefe4 = 0xbf;
    *(uint8_t*)0x7fff001fefe3 = 0x13;
    *(uint8_t*)0x7fff001fefe2 = 0x96;
    *(uint8_t*)0x7fff001fefe1 = 0x60;
    *(uint64_t*)0x7fff001fefe0 = v8690;

    // 0x1406a6491: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0xbc;
    *(uint64_t*)0x7fff001fefe8 = v8867;

    // 0x1406a64ce: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0xc6;
    *(uint8_t*)0x7fff001feff6 = 0x91;
    *(uint8_t*)0x7fff001feff5 = 0x12;
    *(uint8_t*)0x7fff001feff4 = 0xbf;
    *(uint8_t*)0x7fff001feff3 = 0x51;
    *(uint8_t*)0x7fff001feff2 = 0x2d;
    *(uint8_t*)0x7fff001feff1 = 0x9f;
    *(uint64_t*)0x7fff001feff0 = v8932;

    // 0x140421c22: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140421c27;

    // 0x140421c2f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140421c33;

    // 0x14e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

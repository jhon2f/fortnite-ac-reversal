# Devirtualized pseudocode — chain bdll_1803efb72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803efb72` |
| seed | `0x5c2e045a28c6d83e` |
| insns_emulated | `4000` |
| expected_insns | `1462` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a58089a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1419 |
| raw mem_writes | 6451 |
| stmts after lifting | 3120 |
| constant-only writes before fold | 1652 |
| constant-only writes after fold  | 1652 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 1058 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a58089a6
```

## CSE common sub-expressions

```
    t1 = (v2902 - v2792)
    t2 = (v2915 - v2798)
    t3 = (v2942 + v2934)
    t4 = (v2997 - v2952)
    t5 = (v3013 + v3005)
    t6 = (v2798 + v2792)
    t7 = (v3040 + v2952)
    t8 = (v3451 ^ v3449)
    t9 = (v3453 * v3449)
   t10 = (v3464 >> 0x3c)
   t11 = (v3473 >> 0x20)
   t12 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t13 = (v3491 ^ v3489)
   t14 = (v3493 * v3489)
   t15 = (v3504 >> 0x3c)
   t16 = (v3513 >> 0x20)
   t17 = (v3515 >> (zext<64>(extract<7:0>(v3506)) & 0x3f))
   t18 = (v3482 ^ v3460)
   t19 = (v3529 * v3449)
   t20 = (v3522 ^ v3500)
   t21 = (v3540 * v3489)
   t22 = (v3547 ^ v3536)
   t23 = (v3558 ^ v3551)
   t24 = (v3569 ^ v3567)
   t25 = (v3571 * v3567)
   t26 = (v3582 >> 0x3c)
   t27 = (v3591 >> 0x20)
   t28 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t29 = (v3600 ^ v3578)
   t30 = (v3607 * v3567)
   t31 = (v3614 ^ v3536)
   t32 = (v3625 ^ v3618)
   t33 = (v3627 | v3560)
   t34 = concat(extract<63:8>(v3618), ((v3688 == 1) ? 0x1 : 0x0))
   t35 = (v3694 ^ v3692)
   t36 = (v3696 * v3692)
   t37 = (v3707 >> 0x3c)
   t38 = (v3716 >> 0x20)
   t39 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t40 = (v3725 ^ v3703)
   t41 = (v3732 * v3692)
   t42 = (v3739 ^ v3536)
   t43 = concat(0x0, ((v3765 == 1) ? 0x1 : 0x0))
   t44 = (v3447 ^ v3793)
   t45 = (v3795 * v3793)
   t46 = (v3806 >> 0x3c)
   t47 = (v3815 >> 0x20)
   t48 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t49 = (v3824 ^ v3802)
   t50 = (v3831 * v3793)
   t51 = (v3838 ^ v3536)
   t52 = (v3865 + v3857)
   t53 = concat(extract<63:8>(v3536), 0x0)
   t54 = zext<?>(v3991)
   t55 = concat(extract<63:8>(v3992), 0x0)
   t56 = concat(extract<63:8>(v3618), 0x0)
   t57 = (v4391 ^ v4389)
   t58 = (v4393 * v4389)
   t59 = (v4404 >> 0x3c)
   t60 = (v4413 >> 0x20)
   t61 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t62 = (v4422 ^ v4400)
   t63 = (v4438 ^ v4436)
   t64 = (v4440 * v4436)
   t65 = (v4451 >> 0x3c)
   t66 = (v4460 >> 0x20)
   t67 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t68 = (v4429 * v4389)
   t69 = (v4469 ^ v4447)
   t70 = (v4480 * v4436)
   t71 = (v4487 ^ v4476)
   t72 = (v4500 ^ v4498)
   t73 = (v4502 * v4498)
   t74 = (v4513 >> 0x3c)
   t75 = (v4522 >> 0x20)
   t76 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t77 = (v4538 ^ v4491)
   t78 = (v4531 ^ v4509)
   t79 = (v4547 * v4498)
   t80 = (v4554 ^ v4476)
   t81 = (v4565 ^ v4558)
   t82 = (v4567 | v4540)
   t83 = (v4583 ^ v4581)
   t84 = (v4585 * v4581)
   t85 = (v4596 >> 0x3c)
   t86 = (v4605 >> 0x20)
   t87 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t88 = (v4614 ^ v4592)
   t89 = (v4621 * v4581)
   t90 = (v4628 ^ v4476)
   t91 = (v4639 ^ v4632)
   t92 = (v4641 | v4574)
   t93 = concat(0x0, ((v4738 == 1) ? 0x1 : 0x0))
   t94 = (v4949 - v4942)
   t95 = (v4959 + v4951)
   t96 = (v4982 - v4969)
   t97 = (v4998 + v4990)
   t98 = (v4942 + v2792)
   t99 = (v5008 + v4969)
  t100 = (v4387 ^ v5107)
  t101 = (v5109 * v5107)
  t102 = (v5120 >> 0x3c)
  t103 = (v5129 >> 0x20)
  t104 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t105 = (v5138 ^ v5116)
  t106 = (v5145 * v5107)
  t107 = (v5152 ^ v4476)
  t108 = (v5197 + v5189)
  t109 = (v5331 * v5306)
  t110 = (v5323 * v5306)
  t111 = (v5388 * v5306)
  t112 = (v5525 + v5517)
  t113 = (v5860 * v5862)
  t114 = (v5896 * v5862)
  t115 = (v5862 * v5874)
  t116 = (v5967 * v4902)
  t117 = (v6175 + v6203)
  t118 = (v6175 >> 0x23)
  t119 = (v6205 & v6214)
  t120 = zext<?>(v6231)
  t121 = (v6232 << 0x23)
  t122 = (v6240 | v6216)
  t123 = (v6569 - v6254)
  t124 = (v6762 ^ v6760)
  t125 = (v6764 * v6760)
  t126 = (v6775 >> 0x3c)
  t127 = (v6784 >> 0x20)
  t128 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t129 = (v6793 ^ v6771)
  t130 = (v6800 * v6760)
  t131 = (v6813 ^ v6811)
  t132 = (v6815 * v6811)
  t133 = (v6826 >> 0x3c)
  t134 = (v6835 >> 0x20)
  t135 = (v6837 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t136 = (v6844 ^ v6822)
  t137 = (v6851 * v6811)
  t138 = (v6858 ^ v6807)
  t139 = (v6869 ^ v6862)
  t140 = (v6880 ^ v6878)
  t141 = (v6882 * v6878)
  t142 = (v6893 >> 0x3c)
  t143 = (v6902 >> 0x20)
  t144 = (v6904 >> (zext<64>(extract<7:0>(v6895)) & 0x3f))
  t145 = (v6911 ^ v6889)
  t146 = (v6918 * v6878)
  t147 = (v6925 ^ v6807)
  t148 = (v6936 ^ v6929)
  t149 = (v6956 - v6581)
  t150 = (v6960 - v6664)
  t151 = (v6938 | v6871)
  t152 = concat(0x0, ((v7024 == 1) ? 0x1 : 0x0))
  t153 = (v7030 ^ v7028)
  t154 = (v7032 * v7028)
  t155 = (v7043 >> 0x3c)
  t156 = (v7052 >> 0x20)
  t157 = (v7054 >> (zext<64>(extract<7:0>(v7045)) & 0x3f))
  t158 = (v7061 ^ v7039)
  t159 = (v7068 * v7028)
  t160 = (v7075 ^ v6807)
  t161 = concat(0x0, ((v7094 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7100)
  t163 = (v7136 * v7134)
  t164 = (v7149 + v2234)
  t165 = (v7210 - v6958)
  t166 = (v7233 + v7223)
  t167 = (v7248 + v7240)
  t168 = (v7262 + v7223)
  t169 = (v7277 + v7269)
  t170 = (v6563 ^ v7298)
  t171 = (v7300 * v7298)
  t172 = (v7311 >> 0x3c)
  t173 = (v7320 >> 0x20)
  t174 = (v7322 >> (zext<64>(extract<7:0>(v7313)) & 0x3f))
  t175 = (v7329 ^ v7307)
  t176 = (v7357 * v7298)
  t177 = (v7364 ^ v6807)
  t178 = (v7415 + v7368)
  t179 = (v7417 * v7108)
  t180 = (v7429 - v7425)
  t181 = (v7470 + v7425)
  t182 = (v7775 - v7474)
  t183 = (v8004 - v7474)
  t184 = (v8035 + v8014)
  t185 = (v8049 ^ v8047)
  t186 = (v8051 * v8047)
  t187 = (v8062 >> 0x3c)
  t188 = (v8071 >> 0x20)
  t189 = (v8073 >> (zext<64>(extract<7:0>(v8064)) & 0x3f))
  t190 = (v8089 ^ v8087)
  t191 = (v8091 * v8087)
  t192 = (v8102 >> 0x3c)
  t193 = (v8111 >> 0x20)
  t194 = (v8113 >> (zext<64>(extract<7:0>(v8104)) & 0x3f))
  t195 = (v8080 ^ v8058)
  t196 = (v8127 * v8047)
  t197 = (v8120 ^ v8098)
  t198 = (v8138 * v8087)
  t199 = (v8145 ^ v8134)
  t200 = (v8156 ^ v8149)
  t201 = (v8167 ^ v8165)
  t202 = (v8169 * v8165)
  t203 = (v8180 >> 0x3c)
  t204 = (v8189 >> 0x20)
  t205 = (v8191 >> (zext<64>(extract<7:0>(v8182)) & 0x3f))
  t206 = (v8198 ^ v8176)
  t207 = (v8205 * v8165)
  t208 = (v8212 ^ v8134)
  t209 = (v8223 ^ v8216)
  t210 = (v8259 - v8251)
  t211 = (v8225 | v8158)
  t212 = (v8295 + v8293)
  t213 = concat(0x0, ((v8291 == 1) ? 0x1 : 0x0))
  t214 = (v8451 ^ v8449)
  t215 = (v8453 * v8449)
  t216 = (v8464 >> 0x3c)
  t217 = (v8473 >> 0x20)
  t218 = (v8475 >> (zext<64>(extract<7:0>(v8466)) & 0x3f))
  t219 = (v8482 ^ v8460)
  t220 = (v8511 * v8449)
  t221 = (v8518 ^ v8134)
  t222 = concat(0x0, ((v8544 == 1) ? 0x1 : 0x0))
  t223 = (v8045 ^ v8550)
  t224 = (v8552 * v8550)
  t225 = (v8563 >> 0x3c)
  t226 = (v8572 >> 0x20)
  t227 = (v8574 >> (zext<64>(extract<7:0>(v8565)) & 0x3f))
  t228 = (v8581 ^ v8559)
  t229 = (v8597 * v8550)
  t230 = (v8604 ^ v8134)
  t231 = (v8608 - v7474)
  t232 = (v8647 + v8639)
  t233 = (v8251 + v8301)
  t234 = (v8673 + v8665)
  t235 = -(v8813)
  t236 = zext<?>(v8837)
  t237 = (v8840 | v8721)
  t238 = -(v8842)
  t239 = (v8838 + v8849)
  t240 = (v8857 + 0x1ff)
  t241 = (v8838 + v8721)
  t242 = concat(0x0, ((v8884 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8900)
  t244 = (v8859 & v8804)
  t245 = (v8901 << 0x23)
  t246 = (v8923 + v8833)
  t247 = (v8909 - v8925)
  t248 = (v8933 + v8916)
  t249 = (v8957 - v8959)
  t250 = (v8993 + v8961)
  t251 = (v8955 - v8925)
  t252 = (v9022 - v8951)
  t253 = (v8833 + v8951)
  t254 = (v8951 + v8925)
  t255 = -(v9069)
  t256 = -(v9123)
  t257 = (v9143 - v9137)
  t258 = (v9123 + v9163)
  t259 = -(v9163)
  t260 = (v8961 - v9201)
  t261 = (v9201 + v8959)
  t262 = (v9201 + v9213)
  t263 = -(v9219)
  t264 = (v9235 - v8959)
  t265 = (v9256 + v9237)
  t266 = (v9213 + v9217)
  t267 = -(v9360)
  t268 = (v9376 >> 0x9)
  t269 = (v9370 + v9360)
  t270 = (v9387 - v9385)
  t271 = -(v9385)
  t272 = (v9385 + v9397)
  t273 = (v9403 - v9397)
  t274 = (v9397 + v9370)
  t275 = -(v9447)
  t276 = -(v9475)
  t277 = (v9378 - v9475)
  t278 = (v9489 - v9485)
  t279 = (v9505 + v9485)
  t280 = (v9475 + v9511)
  t281 = -(v9511)
  t282 = (v9564 * v9560)
  t283 = (v9566 + v9558)
  t284 = (v9360 - v9558)
  t285 = (v9586 * v9560)
  t286 = (v9578 + v9588)
  t287 = (v9702 - v9704)
  t288 = (v9714 + v9706)
  t289 = concat(extract<63:8>(v9467), 0x1)
  t290 = (v9876 + v9870)
  t291 = (v9903 * v9905)
  t292 = (v9911 + v9907)
  t293 = (v9933 * v9929)
  t294 = (v9935 + v9927)
  t295 = (v9947 - v9927)
  t296 = (v9957 * v9929)
  t297 = (v9949 + v9959)
  t298 = (v10014 + v7368)
  t299 = (v10016 * v9905)
  t300 = (v10028 - v10024)
  t301 = (v10038 + v10030)
  t302 = (v10062 - v10054)
  t303 = (v10054 + v8301)
  t304 = (v10080 + v10072)
  t305 = (v9907 - v9923)
  t306 = (v10123 + v10115)
  t307 = (v10145 + v10137)
  t308 = (v10169 + v10159)
  t309 = (v10191 + v10183)
  t310 = (v9923 + v7153)
  t311 = (v10245 + v10237)
  t312 = (v10247 + v8698)
  t313 = (v10467 * v10465)
  t314 = (v10473 >> 0x20)
  t315 = (v10482 >> 0x3c)
  t316 = zext<?>(v10493)
  t317 = (v10491 >> (zext<64>(extract<7:0>(v10484)) & 0x3f))
  t318 = (v10496 ^ v10469)
  t319 = (v10503 * v10465)
  t320 = (v10510 ^ v10463)
  t321 = (v10461 << 0x9)
  t322 = (v10521 | v10297)
  t323 = zext<?>(v10536)
  t324 = (v10475 >> (zext<64>(extract<7:0>(v10484)) & 0x3f))
  t325 = (v10469 ^ v10539)
  t326 = (v10546 * v10465)
  t327 = (v10553 ^ v10463)
  t328 = (v10564 * v10514)
  t329 = -(v10566)
  t330 = (v10582 * v10514)
  t331 = -(v10584)
  t332 = (v10600 * v10514)
  t333 = -(v10602)
  t334 = (v10618 * v10514)
  t335 = -(v10620)
  t336 = (v10636 * v10557)
  t337 = (v10642 ^ v10463)
  t338 = (v10644 ^ v10638)
  t339 = (v10658 * v10514)
  t340 = (v10664 - v10660)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2247)
  t398 = extract<55:48>(v2247)
  t399 = extract<47:40>(v2247)
  t400 = extract<39:32>(v2247)
  t401 = extract<31:24>(v2247)
  t402 = extract<23:16>(v2247)
  t403 = extract<15:8>(v2247)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2792)
  t426 = extract<55:48>(v2792)
  t427 = extract<47:40>(v2792)
  t428 = extract<39:32>(v2792)
  t429 = extract<31:24>(v2792)
  t430 = extract<23:16>(v2792)
  t431 = extract<15:8>(v2792)
  t432 = extract<63:56>(v2915)
  t433 = extract<55:48>(v2915)
  t434 = extract<47:40>(v2915)
  t435 = extract<39:32>(v2915)
  t436 = extract<31:24>(v2915)
  t437 = extract<23:16>(v2915)
  t438 = extract<15:8>(v2915)
  t439 = extract<63:56>(v3056)
  t440 = extract<55:48>(v3056)
  t441 = extract<47:40>(v3056)
  t442 = extract<39:32>(v3056)
  t443 = extract<31:24>(v3056)
  t444 = extract<23:16>(v3056)
  t445 = extract<15:8>(v3056)
  t446 = (v3750 - v3757)
  t447 = extract<31:0>(v3989)
  t448 = extract<63:56>(v4844)
  t449 = extract<55:48>(v4844)
  t450 = extract<47:40>(v4844)
  t451 = extract<39:32>(v4844)
  t452 = extract<31:24>(v4844)
  t453 = extract<23:16>(v4844)
  t454 = extract<15:8>(v4844)
  t455 = extract<63:56>(v4859)
  t456 = extract<55:48>(v4859)
  t457 = extract<47:40>(v4859)
  t458 = extract<39:32>(v4859)
  t459 = extract<31:24>(v4859)
  t460 = extract<23:16>(v4859)
  t461 = extract<15:8>(v4859)
  t462 = extract<63:56>(v4889)
  t463 = extract<55:48>(v4889)
  t464 = extract<47:40>(v4889)
  t465 = extract<39:32>(v4889)
  t466 = extract<31:24>(v4889)
  t467 = extract<23:16>(v4889)
  t468 = extract<15:8>(v4889)
  t469 = extract<63:56>(v5199)
  t470 = extract<55:48>(v5199)
  t471 = extract<47:40>(v5199)
  t472 = extract<39:32>(v5199)
  t473 = extract<31:24>(v5199)
  t474 = extract<23:16>(v5199)
  t475 = extract<15:8>(v5199)
  t476 = extract<63:56>(v4902)
  t477 = extract<55:48>(v4902)
  t478 = extract<47:40>(v4902)
  t479 = extract<39:32>(v4902)
  t480 = extract<31:24>(v4902)
  t481 = extract<23:16>(v4902)
  t482 = extract<15:8>(v4902)
  t483 = extract<63:56>(v5776)
  t484 = extract<55:48>(v5776)
  t485 = extract<47:40>(v5776)
  t486 = extract<39:32>(v5776)
  t487 = extract<31:24>(v5776)
  t488 = extract<23:16>(v5776)
  t489 = extract<15:8>(v5776)
  t490 = extract<63:56>(v5789)
  t491 = extract<55:48>(v5789)
  t492 = extract<47:40>(v5789)
  t493 = extract<39:32>(v5789)
  t494 = extract<31:24>(v5789)
  t495 = extract<23:16>(v5789)
  t496 = extract<15:8>(v5789)
  t497 = extract<63:56>(v5946)
  t498 = extract<55:48>(v5946)
  t499 = extract<47:40>(v5946)
  t500 = extract<39:32>(v5946)
  t501 = extract<31:24>(v5946)
  t502 = extract<23:16>(v5946)
  t503 = extract<15:8>(v5946)
  t504 = extract<63:56>(v6002)
  t505 = extract<55:48>(v6002)
  t506 = extract<47:40>(v6002)
  t507 = extract<39:32>(v6002)
  t508 = extract<31:24>(v6002)
  t509 = extract<23:16>(v6002)
  t510 = extract<15:8>(v6002)
  t511 = extract<63:56>(v6148)
  t512 = extract<55:48>(v6148)
  t513 = extract<47:40>(v6148)
  t514 = extract<39:32>(v6148)
  t515 = extract<31:24>(v6148)
  t516 = extract<23:16>(v6148)
  t517 = extract<15:8>(v6148)
  t518 = extract<63:56>(v6175)
  t519 = extract<55:48>(v6175)
  t520 = extract<47:40>(v6175)
  t521 = extract<39:32>(v6175)
  t522 = extract<31:24>(v6175)
  t523 = extract<23:16>(v6175)
  t524 = extract<15:8>(v6175)
  t525 = (v6216 - v6203)
  t526 = ((extract<31:0>(v6207) + 0xffffffff) + zext<?>(v6225))
  t527 = extract<63:56>(v6254)
  t528 = extract<55:48>(v6254)
  t529 = extract<47:40>(v6254)
  t530 = extract<39:32>(v6254)
  t531 = extract<31:24>(v6254)
  t532 = extract<23:16>(v6254)
  t533 = extract<15:8>(v6254)
  t534 = extract<63:56>(v6660)
  t535 = extract<55:48>(v6660)
  t536 = extract<47:40>(v6660)
  t537 = extract<39:32>(v6660)
  t538 = extract<31:24>(v6660)
  t539 = extract<23:16>(v6660)
  t540 = extract<15:8>(v6660)
  t541 = (v7079 - v7086)
  t542 = (extract<31:0>(v7098) & extract<31:0>(v7026))
  t543 = extract<63:56>(v7108)
  t544 = extract<55:48>(v7108)
  t545 = extract<47:40>(v7108)
  t546 = extract<39:32>(v7108)
  t547 = extract<31:24>(v7100)
  t548 = extract<23:16>(v7100)
  t549 = extract<15:8>(v7100)
  t550 = extract<63:56>(v7153)
  t551 = extract<55:48>(v7153)
  t552 = extract<47:40>(v7153)
  t553 = extract<39:32>(v7153)
  t554 = extract<31:24>(v7153)
  t555 = extract<23:16>(v7153)
  t556 = extract<15:8>(v7153)
  t557 = extract<63:56>(v7210)
  t558 = extract<55:48>(v7210)
  t559 = extract<47:40>(v7210)
  t560 = extract<39:32>(v7210)
  t561 = extract<31:24>(v7210)
  t562 = extract<23:16>(v7210)
  t563 = extract<15:8>(v7210)
  t564 = extract<63:56>(v7368)
  t565 = extract<55:48>(v7368)
  t566 = extract<47:40>(v7368)
  t567 = extract<39:32>(v7368)
  t568 = extract<31:24>(v7368)
  t569 = extract<23:16>(v7368)
  t570 = extract<15:8>(v7368)
  t571 = extract<63:56>(v8314)
  t572 = extract<55:48>(v8314)
  t573 = extract<47:40>(v8314)
  t574 = extract<39:32>(v8314)
  t575 = extract<31:24>(v8314)
  t576 = extract<23:16>(v8314)
  t577 = extract<15:8>(v8314)
  t578 = extract<63:56>(v8327)
  t579 = extract<55:48>(v8327)
  t580 = extract<47:40>(v8327)
  t581 = extract<39:32>(v8327)
  t582 = extract<31:24>(v8327)
  t583 = extract<23:16>(v8327)
  t584 = extract<15:8>(v8327)
  t585 = extract<63:56>(v8340)
  t586 = extract<55:48>(v8340)
  t587 = extract<47:40>(v8340)
  t588 = extract<39:32>(v8340)
  t589 = extract<31:24>(v8340)
  t590 = extract<23:16>(v8340)
  t591 = extract<15:8>(v8340)
  t592 = extract<63:56>(v8353)
  t593 = extract<55:48>(v8353)
  t594 = extract<47:40>(v8353)
  t595 = extract<39:32>(v8353)
  t596 = extract<31:24>(v8353)
  t597 = extract<23:16>(v8353)
  t598 = extract<15:8>(v8353)
  t599 = extract<63:56>(v8366)
  t600 = extract<55:48>(v8366)
  t601 = extract<47:40>(v8366)
  t602 = extract<39:32>(v8366)
  t603 = extract<31:24>(v8366)
  t604 = extract<23:16>(v8366)
  t605 = extract<15:8>(v8366)
  t606 = extract<63:56>(v8379)
  t607 = extract<55:48>(v8379)
  t608 = extract<47:40>(v8379)
  t609 = extract<39:32>(v8379)
  t610 = extract<31:24>(v8379)
  t611 = extract<23:16>(v8379)
  t612 = extract<15:8>(v8379)
  t613 = (v8522 - v8529)
  t614 = extract<63:56>(v8698)
  t615 = extract<55:48>(v8698)
  t616 = extract<47:40>(v8698)
  t617 = extract<39:32>(v8698)
  t618 = extract<31:24>(v8698)
  t619 = extract<23:16>(v8698)
  t620 = extract<15:8>(v8698)
  t621 = extract<31:0>(v6175)
  t622 = (v8867 - v8721)
  t623 = (v8867 - v8859)
  t624 = (extract<31:0>(v8890) - zext<?>(v8894))
  t625 = extract<63:56>(v9104)
  t626 = extract<55:48>(v9104)
  t627 = extract<47:40>(v9104)
  t628 = extract<39:32>(v9104)
  t629 = extract<31:24>(v9104)
  t630 = extract<23:16>(v9104)
  t631 = extract<15:8>(v9104)
  t632 = extract<63:56>(v9751)
  t633 = extract<55:48>(v9751)
  t634 = extract<47:40>(v9751)
  t635 = extract<39:32>(v9751)
  t636 = extract<31:24>(v9751)
  t637 = extract<23:16>(v9751)
  t638 = extract<15:8>(v9751)
  t639 = extract<63:56>(v9764)
  t640 = extract<55:48>(v9764)
  t641 = extract<47:40>(v9764)
  t642 = extract<39:32>(v9764)
  t643 = extract<31:24>(v9764)
  t644 = extract<23:16>(v9764)
  t645 = extract<15:8>(v9764)
  t646 = extract<63:56>(v9191)
  t647 = extract<55:48>(v9191)
  t648 = extract<47:40>(v9191)
  t649 = extract<39:32>(v9191)
  t650 = extract<31:24>(v9191)
  t651 = extract<23:16>(v9191)
  t652 = extract<15:8>(v9191)
  t653 = extract<63:56>(v9304)
  t654 = extract<55:48>(v9304)
  t655 = extract<47:40>(v9304)
  t656 = extract<39:32>(v9304)
  t657 = extract<31:24>(v9304)
  t658 = extract<23:16>(v9304)
  t659 = extract<15:8>(v9304)
  t660 = extract<63:56>(v9467)
  t661 = extract<55:48>(v9467)
  t662 = extract<47:40>(v9467)
  t663 = extract<39:32>(v9467)
  t664 = extract<31:24>(v9467)
  t665 = extract<23:16>(v9467)
  t666 = extract<15:8>(v9467)
  t667 = extract<63:56>(v9550)
  t668 = extract<55:48>(v9550)
  t669 = extract<47:40>(v9550)
  t670 = extract<39:32>(v9550)
  t671 = extract<31:24>(v9550)
  t672 = extract<23:16>(v9550)
  t673 = extract<15:8>(v9550)
  t674 = extract<63:56>(v9624)
  t675 = extract<55:48>(v9624)
  t676 = extract<47:40>(v9624)
  t677 = extract<39:32>(v9624)
  t678 = extract<31:24>(v9624)
  t679 = extract<23:16>(v9624)
  t680 = extract<15:8>(v9624)
  t681 = extract<63:56>(v9884)
  t682 = extract<55:48>(v9884)
  t683 = extract<47:40>(v9884)
  t684 = extract<39:32>(v9884)
  t685 = extract<31:24>(v9884)
  t686 = extract<23:16>(v9884)
  t687 = extract<15:8>(v9884)
  t688 = extract<63:56>(v9995)
  t689 = extract<55:48>(v9995)
  t690 = extract<47:40>(v9995)
  t691 = extract<39:32>(v9995)
  t692 = extract<31:24>(v9995)
  t693 = extract<23:16>(v9995)
  t694 = extract<15:8>(v9995)
  t695 = extract<63:56>(v10096)
  t696 = extract<55:48>(v10096)
  t697 = extract<47:40>(v10096)
  t698 = extract<39:32>(v10096)
  t699 = extract<31:24>(v10096)
  t700 = extract<23:16>(v10096)
  t701 = extract<15:8>(v10096)
  t702 = extract<63:56>(v10317)
  t703 = extract<55:48>(v10317)
  t704 = extract<47:40>(v10317)
  t705 = extract<39:32>(v10317)
  t706 = extract<31:24>(v10317)
  t707 = extract<23:16>(v10317)
  t708 = extract<15:8>(v10317)
  t709 = extract<63:56>(v10337)
  t710 = extract<55:48>(v10337)
  t711 = extract<47:40>(v10337)
  t712 = extract<39:32>(v10337)
  t713 = extract<31:24>(v10337)
  t714 = extract<23:16>(v10337)
  t715 = extract<15:8>(v10337)
  t716 = extract<63:56>(v10333)
  t717 = extract<55:48>(v10333)
  t718 = extract<47:40>(v10333)
  t719 = extract<39:32>(v10333)
  t720 = extract<31:24>(v10333)
  t721 = extract<23:16>(v10333)
  t722 = extract<15:8>(v10333)
  t723 = extract<63:56>(v10291)
  t724 = extract<55:48>(v10291)
  t725 = extract<47:40>(v10291)
  t726 = extract<39:32>(v10291)
  t727 = extract<31:24>(v10291)
  t728 = extract<23:16>(v10291)
  t729 = extract<15:8>(v10291)
  t730 = extract<63:56>(v10325)
  t731 = extract<55:48>(v10325)
  t732 = extract<47:40>(v10325)
  t733 = extract<39:32>(v10325)
  t734 = extract<31:24>(v10325)
  t735 = extract<23:16>(v10325)
  t736 = extract<15:8>(v10325)
  t737 = extract<31:0>(v10484)
  t738 = extract<7:0>(v10660)
  t739 = (0x2 * extract<7:0>(v10660))
  t740 = (0x3 * extract<7:0>(v10660))
  t741 = (0x4 * extract<7:0>(v10660))
  t742 = (0x5 * extract<7:0>(v10660))
  t743 = (0x6 * extract<7:0>(v10660))
  t744 = (0x7 * extract<7:0>(v10660))
  t745 = (0x8 * extract<7:0>(v10660))
  t746 = (0x9 * extract<7:0>(v10660))
  t747 = (0xa * extract<7:0>(v10660))
  t748 = (0xb * extract<7:0>(v10660))
  t749 = (0xc * extract<7:0>(v10660))
  t750 = (0xd * extract<7:0>(v10660))
  t751 = (0xe * extract<7:0>(v10660))
  t752 = (0xf * extract<7:0>(v10660))
  t753 = (0x10 * extract<7:0>(v10660))
  t754 = (0x11 * extract<7:0>(v10660))
  t755 = (0x12 * extract<7:0>(v10660))
  t756 = (0x13 * extract<7:0>(v10660))
  t757 = (0x14 * extract<7:0>(v10660))
  t758 = (0x15 * extract<7:0>(v10660))
  t759 = (0x16 * extract<7:0>(v10660))
  t760 = (0x17 * extract<7:0>(v10660))
  t761 = (0x18 * extract<7:0>(v10660))
  t762 = (0x19 * extract<7:0>(v10660))
  t763 = (0x1a * extract<7:0>(v10660))
  t764 = (0x1b * extract<7:0>(v10660))
  t765 = (0x1c * extract<7:0>(v10660))
  t766 = (0x1d * extract<7:0>(v10660))
  t767 = (0x1e * extract<7:0>(v10660))
  t768 = (0x1f * extract<7:0>(v10660))
  t769 = (0x20 * extract<7:0>(v10660))
  t770 = (0x21 * extract<7:0>(v10660))
  t771 = (0x22 * extract<7:0>(v10660))
  t772 = (0x23 * extract<7:0>(v10660))
  t773 = (0x24 * extract<7:0>(v10660))
  t774 = (0x25 * extract<7:0>(v10660))
  t775 = (0x26 * extract<7:0>(v10660))
  t776 = (0x27 * extract<7:0>(v10660))
  t777 = (0x28 * extract<7:0>(v10660))
  t778 = (0x29 * extract<7:0>(v10660))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800749e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180550f81: mov rbp, rsp
    rbp = v2770;

    // 0x180550f8b: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180550f93: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180551007: sub rcx, r8
    rcx = t1;

    // 0x18055100e: sub rcx, r10
    rcx = t2;

    // 0x18055101b: add rsi, rcx
    rsi = t3;

    // 0x18055101e: imul rsi, rax
    rsi = v2944;

    // 0x180551035: mov rax, rdi
    rax = v2973;

    // 0x18055104f: sub rcx, rsi
    rcx = t4;

    // 0x18055105c: add rdi, rcx
    rdi = t5;

    // 0x18055105f: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18055106f: add r10, r8
    r10 = t6;

    // 0x180551072: add r10, rsi
    r10 = t7;

    // 0x180551075: add r10, rdi
    r10 = v3048;

    // 0x180551086: mov rdi, r15
    rdi = v3023;

    // 0x180551089: xor rdi, rsi
    rdi = v3075;

    // 0x180551090: mov rcx, rdi
    rcx = v3086;

    // 0x180551097: mov r8, rdi
    r8 = v3086;

    // 0x18055109e: shr r8, cl
    r8 = v3101;

    // 0x1805510a4: mov r11, r8
    r11 = v3115;

    // 0x1805510b1: mov r9, r15
    r9 = v3023;

    // 0x1805510b4: xor r9, r8
    r9 = v3124;

    // 0x1805510bb: mov rcx, r9
    rcx = v3135;

    // 0x1805510c2: mov rdi, r9
    rdi = v3135;

    // 0x1805510e1: mov r8, r15
    r8 = v3023;

    // 0x1805510e4: xor r8, rsi
    r8 = v3179;

    // 0x1805510eb: mov rcx, r8
    rcx = v3190;

    // 0x1805510f2: mov r9, r8
    r9 = v3190;

    // 0x18055111d: mov r9, r15
    r9 = v3023;

    // 0x180551120: xor r9, rsi
    r9 = v3246;

    // 0x180551127: mov rcx, r9
    rcx = v3257;

    // 0x18055112e: mov r10, r9
    r10 = v3257;

    // 0x180551175: mov r9, r15
    r9 = v3023;

    // 0x180551178: xor r9, r8
    r9 = v3357;

    // 0x18055117f: mov rcx, r9
    rcx = v3368;

    // 0x180551186: mov r10, r9
    r10 = v3368;

    // 0x1805511b5: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1805511c7: mov r10, rdi
    r10 = v3447;

    // 0x1805511ca: xor r10, r9
    r10 = t8;

    // 0x1805511cd: imul r10, r9
    r10 = t9;

    // 0x1805511d1: mov rcx, r10
    rcx = v3460;

    // 0x1805511d4: shr rcx, 0x3c
    rcx = t10;

    // 0x1805511d8: mov r8, r10
    r8 = v3460;

    // 0x1805511db: shr r8, 0x20
    r8 = t11;

    // 0x1805511df: shr r8, cl
    r8 = t12;

    // 0x1805511ec: mov rbx, rdi
    rbx = v3447;

    // 0x1805511ef: xor rbx, r11
    rbx = t13;

    // 0x1805511f2: imul rbx, r11
    rbx = t14;

    // 0x1805511f6: mov rcx, rbx
    rcx = v3500;

    // 0x1805511f9: shr rcx, 0x3c
    rcx = t15;

    // 0x1805511fd: mov r14, rbx
    r14 = v3500;

    // 0x180551200: shr r14, 0x20
    r14 = t16;

    // 0x180551204: shr r14, cl
    r14 = t17;

    // 0x180551207: xor r8, r10
    r8 = t18;

    // 0x18055120a: imul r8, r9
    r8 = t19;

    // 0x18055120e: xor r14, rbx
    r14 = t20;

    // 0x180551211: imul r14, r11
    r14 = t21;

    // 0x180551215: xor r14, r8
    r14 = t22;

    // 0x180551222: xor r10, r14
    r10 = t23;

    // 0x18055122f: mov r11, rdi
    r11 = v3447;

    // 0x180551232: xor r11, r9
    r11 = t24;

    // 0x180551235: imul r11, r9
    r11 = t25;

    // 0x180551239: mov rcx, r11
    rcx = v3578;

    // 0x18055123c: shr rcx, 0x3c
    rcx = t26;

    // 0x180551240: mov rbx, r11
    rbx = v3578;

    // 0x180551243: shr rbx, 0x20
    rbx = t27;

    // 0x180551247: shr rbx, cl
    rbx = t28;

    // 0x18055124a: xor rbx, r11
    rbx = t29;

    // 0x18055124d: imul rbx, r9
    rbx = t30;

    // 0x180551251: xor rbx, r8
    rbx = t31;

    // 0x18055125e: xor rcx, rbx
    rcx = t32;

    // 0x18055127f: sub r9, rsi
    r9 = v3669;

    // 0x180551286: or rcx, r10
    rcx = t33;

    // 0x180551289: sete bl
    rbx = t34;

    // 0x180551296: mov r11, rdi
    r11 = v3447;

    // 0x180551299: xor r11, r10
    r11 = t35;

    // 0x18055129c: imul r11, r10
    r11 = t36;

    // 0x1805512a0: mov rcx, r11
    rcx = v3703;

    // 0x1805512a3: shr rcx, 0x3c
    rcx = t37;

    // 0x1805512a7: mov r14, r11
    r14 = v3703;

    // 0x1805512aa: shr r14, 0x20
    r14 = t38;

    // 0x1805512ae: shr r14, cl
    r14 = t39;

    // 0x1805512b1: xor r14, r11
    r14 = t40;

    // 0x1805512b4: imul r14, r10
    r14 = t41;

    // 0x1805512ba: xor r14, r8
    r14 = t42;

    // 0x1805512d0: sete r10b
    r10 = t43;

    // 0x1805512da: mov rax, r10
    rax = v3773;

    // 0x1805512eb: xor rdi, rdx
    rdi = t44;

    // 0x1805512ee: imul rdi, rdx
    rdi = t45;

    // 0x1805512f2: mov rcx, rdi
    rcx = v3802;

    // 0x1805512f5: shr rcx, 0x3c
    rcx = t46;

    // 0x1805512f9: mov r10, rdi
    r10 = v3802;

    // 0x1805512fc: shr r10, 0x20
    r10 = t47;

    // 0x180551300: shr r10, cl
    r10 = t48;

    // 0x180551303: xor r10, rdi
    r10 = t49;

    // 0x180551306: imul r10, rdx
    r10 = t50;

    // 0x18055130a: xor r10, r8
    r10 = t51;

    // 0x18055130d: add r9, rsi
    r9 = v3634;

    // 0x180551310: sub r10, r9
    r10 = v3842;

    // 0x18055131d: add r12, r10
    r12 = t52;

    // 0x180551324: add r12, r9
    r12 = v3849;

    // 0x180551331: mov r9, r15
    r9 = v3023;

    // 0x180551334: xor r9, rdi
    r9 = v3887;

    // 0x18055133b: mov rcx, r9
    rcx = v3898;

    // 0x180551342: mov rsi, r9
    rsi = v3898;

    // 0x180551356: mov r11, r15
    r11 = v3023;

    // 0x180551359: xor r11, r10
    r11 = v3927;

    // 0x180551360: mov rcx, r11
    rcx = v3938;

    // 0x180551367: mov rdx, r11
    rdx = v3938;

    // 0x18055137f: mov r8b, byte ptr [rbp - 0x10]
    r8 = t53;

    // 0x180551383: mov ecx, r8d
    rcx = t54;

    // 0x180551386: and cl, r13b
    rcx = t55;

    // 0x180551393: sub r10, r12
    r10 = v4001;

    // 0x1805513c2: mov r9, r15
    r9 = v3023;

    // 0x1805513c5: xor r9, rsi
    r9 = v4053;

    // 0x1805513cc: mov rcx, r9
    rcx = v4064;

    // 0x1805513d3: mov r11, r9
    r11 = v4064;

    // 0x180551400: sete bl
    rbx = t56;

    // 0x180551414: mov rdi, r15
    rdi = v3023;

    // 0x180551417: xor rdi, rsi
    rdi = v4149;

    // 0x18055141e: mov rcx, rdi
    rcx = v4171;

    // 0x180551425: mov r9, rdi
    r9 = v4171;

    // 0x180551436: and bl, r8b
    rbx = t56;

    // 0x180551454: mov r9, rcx
    r9 = v4251;

    // 0x180551461: mov rsi, r15
    rsi = v3023;

    // 0x180551464: xor rsi, rax
    rsi = v4255;

    // 0x18055146b: mov rcx, rsi
    rcx = v4266;

    // 0x180551472: mov r11, rsi
    r11 = v4266;

    // 0x180551497: mov rax, r11
    rax = v4326;

    // 0x18055149a: mov r13, r12
    r13 = v3879;

    // 0x18055149d: sub rax, r12
    rax = v4344;

    // 0x1805514a0: sub rax, r10
    rax = v4348;

    // 0x1805514b4: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x1805514b8: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x1805514c6: mov rbx, rsi
    rbx = v4387;

    // 0x1805514c9: xor rbx, r11
    rbx = t57;

    // 0x1805514cc: imul rbx, r11
    rbx = t58;

    // 0x1805514d0: mov rcx, rbx
    rcx = v4400;

    // 0x1805514d3: shr rcx, 0x3c
    rcx = t59;

    // 0x1805514d7: mov rax, rbx
    rax = v4400;

    // 0x1805514da: shr rax, 0x20
    rax = t60;

    // 0x1805514de: shr rax, cl
    rax = t61;

    // 0x1805514e1: xor rax, rbx
    rax = t62;

    // 0x1805514ee: mov rdx, rsi
    rdx = v4387;

    // 0x1805514f1: xor rdx, r12
    rdx = t63;

    // 0x1805514f4: imul rdx, r12
    rdx = t64;

    // 0x1805514f8: mov rcx, rdx
    rcx = v4447;

    // 0x1805514fb: shr rcx, 0x3c
    rcx = t65;

    // 0x1805514ff: mov rbx, rdx
    rbx = v4447;

    // 0x180551502: shr rbx, 0x20
    rbx = t66;

    // 0x180551506: shr rbx, cl
    rbx = t67;

    // 0x180551509: imul rax, r11
    rax = t68;

    // 0x18055150d: xor rbx, rdx
    rbx = t69;

    // 0x180551510: imul rbx, r12
    rbx = t70;

    // 0x180551514: xor rbx, rax
    rbx = t71;

    // 0x180551521: mov r11, rsi
    r11 = v4387;

    // 0x180551524: xor r11, rdx
    r11 = t72;

    // 0x180551527: imul r11, rdx
    r11 = t73;

    // 0x18055152b: mov rcx, r11
    rcx = v4509;

    // 0x18055152e: shr rcx, 0x3c
    rcx = t74;

    // 0x180551532: mov r12, r11
    r12 = v4509;

    // 0x180551535: shr r12, 0x20
    r12 = t75;

    // 0x180551539: shr r12, cl
    r12 = t76;

    // 0x180551546: xor rcx, rbx
    rcx = t77;

    // 0x180551549: xor r12, r11
    r12 = t78;

    // 0x18055154c: imul r12, rdx
    r12 = t79;

    // 0x180551550: xor r12, rax
    r12 = t80;

    // 0x18055155d: xor r11, r12
    r11 = t81;

    // 0x180551560: or r11, rcx
    r11 = t82;

    // 0x18055156d: mov rbx, rsi
    rbx = v4387;

    // 0x180551570: xor rbx, rdx
    rbx = t83;

    // 0x180551573: imul rbx, rdx
    rbx = t84;

    // 0x180551577: mov rcx, rbx
    rcx = v4592;

    // 0x18055157a: shr rcx, 0x3c
    rcx = t85;

    // 0x18055157e: mov r12, rbx
    r12 = v4592;

    // 0x180551581: shr r12, 0x20
    r12 = t86;

    // 0x180551585: shr r12, cl
    r12 = t87;

    // 0x180551588: xor r12, rbx
    r12 = t88;

    // 0x18055158b: imul r12, rdx
    r12 = t89;

    // 0x18055158f: xor r12, rax
    r12 = t90;

    // 0x18055159c: xor rcx, r12
    rcx = t91;

    // 0x1805515a3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2973;

    // 0x1805515ad: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x1805515bb: add rbx, r13
    rbx = v4346;

    // 0x1805515cf: sub r12, rbx
    r12 = v4686;

    // 0x1805515d9: mov r10, rdx
    r10 = v4696;

    // 0x1805515ec: or rcx, r11
    rcx = t92;

    // 0x1805515ef: sete dl
    rdx = t93;

    // 0x1805515f2: or rdi, qword ptr [rbp - 0x20]
    rdi = v4249;

    // 0x1805515f6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4127;

    // 0x1805515fa: or rcx, rdi
    rcx = v4749;

    // 0x18055160a: mov rcx, rdx
    rcx = v4765;

    // 0x18055160d: or rcx, r10
    rcx = v4702;

    // 0x180551614: or r14, rcx
    r14 = v4758;

    // 0x180551621: imul rcx, r14
    rcx = v4810;

    // 0x18055163c: imul rcx, r14
    rcx = v4826;

    // 0x18055164d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x180551651: imul rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x18055165d: imul rdi, qword ptr [rcx + 0x80]
    rdi = v2049;

    // 0x180551673: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x18055167a: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x180551688: mov r11, qword ptr [rcx + 0x178]
    r11 = v2057;

    // 0x18055168f: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x1805516a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3056;

    // 0x1805516b6: mov rdi, qword ptr [rbp - 8]
    rdi = v2915;

    // 0x1805516ba: sub rdi, rcx
    rdi = t94;

    // 0x1805516c7: add rdx, rdi
    rdx = t95;

    // 0x1805516ca: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4961;

    // 0x1805516df: sub rdi, rdx
    rdi = t96;

    // 0x1805516ec: add r10, rdi
    r10 = t97;

    // 0x1805516ef: add rcx, qword ptr [rbp - 0x70]
    rcx = t98;

    // 0x1805516f3: add rcx, rdx
    rcx = t99;

    // 0x1805516fa: add rcx, r10
    rcx = v5016;

    // 0x180551738: add rdi, r10
    rdi = v5078;

    // 0x180551753: xor rsi, rdx
    rsi = t100;

    // 0x180551756: imul rsi, rdx
    rsi = t101;

    // 0x18055175a: mov rcx, rsi
    rcx = v5116;

    // 0x18055175d: shr rcx, 0x3c
    rcx = t102;

    // 0x180551761: mov r10, rsi
    r10 = v5116;

    // 0x180551764: shr r10, 0x20
    r10 = t103;

    // 0x180551768: shr r10, cl
    r10 = t104;

    // 0x18055176b: xor r10, rsi
    r10 = t105;

    // 0x18055176e: imul r10, rdx
    r10 = t106;

    // 0x180551772: xor r10, rax
    r10 = t107;

    // 0x180551775: mov rax, r10
    rax = v5156;

    // 0x180551778: sub rax, r13
    rax = v5163;

    // 0x18055177b: sub rax, qword ptr [rbp - 0x80]
    rax = v5165;

    // 0x18055177f: sub rax, r15
    rax = v5173;

    // 0x180551782: sub rax, r12
    rax = v5181;

    // 0x18055178f: add rcx, rax
    rcx = t108;

    // 0x1805517a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3429;

    // 0x1805517b6: sub r13, r14
    r13 = v5234;

    // 0x1805517b9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3651;

    // 0x1805517d9: add r8, rax
    r8 = v5256;

    // 0x1805517e0: mov r12, qword ptr [rbp - 0x28]
    r12 = v4011;

    // 0x1805517e4: or rbx, r12
    rbx = v5270;

    // 0x1805517e7: mov rdx, rbx
    rdx = v5272;

    // 0x1805517ea: or rbx, rsi
    rbx = v5228;

    // 0x1805517ed: or rbx, qword ptr [rbp - 0x58]
    rbx = v3773;

    // 0x1805517f5: mov rdi, r11
    rdi = v4902;

    // 0x18055180a: mov r9, rbx
    r9 = v5319;

    // 0x18055181b: imul rcx, rdi
    rcx = t109;

    // 0x18055182d: add rcx, rbx
    rcx = v5333;

    // 0x180551830: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4297;

    // 0x18055183c: imul r11, rdi
    r11 = t110;

    // 0x180551840: sub rbx, rcx
    rbx = v5339;

    // 0x180551843: add r11, rbx
    r11 = v5368;

    // 0x180551850: imul r15, rdi
    r15 = t111;

    // 0x180551854: add r15, rbx
    r15 = v5390;

    // 0x180551857: add r13, r14
    r13 = v5230;

    // 0x180551864: sub rbx, r13
    rbx = v5410;

    // 0x18055186b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4326;

    // 0x180551872: sub rdi, r13
    rdi = v5424;

    // 0x180551875: sub rdi, rbx
    rdi = v5426;

    // 0x18055188d: add rsi, r13
    rsi = v5402;

    // 0x180551890: sub r10, r13
    r10 = v5156;

    // 0x180551893: sub r10, rbx
    r10 = v5466;

    // 0x180551896: sub r10, r14
    r10 = v5474;

    // 0x1805518a3: sub rcx, rsi
    rcx = v5490;

    // 0x1805518a6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4696;

    // 0x1805518b5: sub r10, rcx
    r10 = v5482;

    // 0x1805518c2: add r14, r10
    r14 = t112;

    // 0x1805518c5: sub rax, r8
    rax = v5252;

    // 0x1805518d2: add rcx, rax
    rcx = v5543;

    // 0x1805518de: sub rax, rcx
    rax = v5535;

    // 0x1805518eb: add r13, rax
    r13 = v5576;

    // 0x1805518f6: sub rax, r13
    rax = v5568;

    // 0x180551903: add rbx, rax
    rbx = v5602;

    // 0x180551906: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4297;

    // 0x18055190e: sub rax, rbx
    rax = v5594;

    // 0x18055191b: add r10, rax
    r10 = v5626;

    // 0x180551922: sub rax, r10
    rax = v5618;

    // 0x18055192f: add r12, rax
    r12 = v5648;

    // 0x180551932: mov rax, qword ptr [rbp - 0xb8]
    rax = v4765;

    // 0x180551939: mov rdi, qword ptr [rbp - 8]
    rdi = v5199;

    // 0x180551941: sub r15, r11
    r15 = v5394;

    // 0x180551958: mov rax, qword ptr [rbp - 0xc0]
    rax = v4667;

    // 0x18055195f: add rax, qword ptr [rbp - 0x60]
    rax = v4876;

    // 0x180551963: add rax, qword ptr [rbp - 0x90]
    rax = v5710;

    // 0x18055196a: mov r12, rax
    r12 = v5718;

    // 0x18055197a: add rax, rdi
    rax = v5730;

    // 0x180551981: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2673;

    // 0x180551988: mov rax, qword ptr [rbp - 0xb0]
    rax = v4844;

    // 0x180551993: mov rax, qword ptr [rbp - 0xa8]
    rax = v4859;

    // 0x1805519a1: or rdx, qword ptr [rbp - 0x58]
    rdx = v3773;

    // 0x1805519a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3023;

    // 0x1805519ac: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4889;

    // 0x1805519b3: sub r12, rax
    r12 = v5811;

    // 0x1805519b6: or rdx, qword ptr [rbp - 0x18]
    rdx = v4785;

    // 0x1805519ba: or rdx, rcx
    rdx = v5612;

    // 0x1805519c1: add rdx, rax
    rdx = v5809;

    // 0x1805519d9: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x1805519dd: imul rdx, rax
    rdx = t113;

    // 0x1805519e1: mov r12, qword ptr [rbp - 0x40]
    r12 = v5288;

    // 0x1805519f3: mov rcx, r12
    rcx = v5870;

    // 0x1805519fa: add rcx, rdx
    rcx = v5864;

    // 0x180551a15: imul rdx, rax
    rdx = t114;

    // 0x180551a19: add rdx, r12
    rdx = v5898;

    // 0x180551a21: imul rax, r14
    rax = t115;

    // 0x180551a25: add rax, r12
    rax = v5914;

    // 0x180551a28: add rcx, rdx
    rcx = v5882;

    // 0x180551a2b: sub rax, rdx
    rax = v5918;

    // 0x180551a33: add rax, rcx
    rax = v5926;

    // 0x180551a4a: imul rax, qword ptr [rbp - 0x78]
    rax = t116;

    // 0x180551a4f: add r9, rax
    r9 = v5974;

    // 0x180551a52: add r9, qword ptr [rbp - 0x48]
    r9 = v5978;

    // 0x180551a56: add r9, r11
    r9 = v5986;

    // 0x180551a59: add r15, r9
    r15 = v5994;

    // 0x180551a63: add rsi, qword ptr [rbp - 0x60]
    rsi = v4876;

    // 0x180551a67: add rsi, qword ptr [rbp - 0x38]
    rsi = v6021;

    // 0x180551a78: add rax, qword ptr [rbp - 0x28]
    rax = v6039;

    // 0x180551a92: add r8, rax
    r8 = v6068;

    // 0x180551a95: add r8, qword ptr [rbp - 0x30]
    r8 = v5553;

    // 0x180551a99: add r8, r13
    r8 = v5586;

    // 0x180551a9c: add r8, rbx
    r8 = v5614;

    // 0x180551a9f: add r8, r10
    r8 = v5636;

    // 0x180551aa2: add r8, qword ptr [rbp - 8]
    r8 = v5693;

    // 0x180551ab0: add rax, r8
    rax = v6120;

    // 0x180551ab7: mov r12, rdi
    r12 = v5763;

    // 0x180551ac1: pop rbp
    rbp = v2057;

    // 0x180acff25: mov rbp, rsp
    rbp = v6153;

    // 0x180acff2f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180acff46: mov r15, qword ptr [r12 + 0x198]
    r15 = v6047;

    // 0x180acff5c: lea rcx, [rdi + rax]
    rcx = t117;

    // 0x180acff60: shr rdi, 0x23
    rdi = t118;

    // 0x180acff6e: and rcx, rdx
    rcx = t119;

    // 0x180acff74: adc edi, -1
    rdi = t120;

    // 0x180acff77: shl rdi, 0x23
    rdi = t121;

    // 0x180acff7b: or rdi, rcx
    rdi = t122;

    // 0x180acff7e: mov r13, rdi
    r13 = v6247;

    // 0x180acff8a: mov rax, rsi
    rax = v6188;

    // 0x180acffb1: mov r9, rsi
    r9 = v6301;

    // 0x180acffbb: mov rcx, r9
    rcx = v6337;

    // 0x180acffc2: mov rdi, r9
    rdi = v6337;

    // 0x180acffd6: mov r11, rsi
    r11 = v6301;

    // 0x180acffe0: mov rcx, r11
    rcx = v6377;

    // 0x180acffe7: mov rbx, r11
    rbx = v6377;

    // 0x180ad0019: mov r10, rsi
    r10 = v6301;

    // 0x180ad0023: mov rcx, r10
    rcx = v6455;

    // 0x180ad002a: mov r11, r10
    r11 = v6455;

    // 0x180ad0031: shr r11, cl
    r11 = v6470;

    // 0x180ad005f: mov rcx, rsi
    rcx = v6527;

    // 0x180ad0066: mov r10, rsi
    r10 = v6527;

    // 0x180ad0073: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180ad0083: sub rcx, r13
    rcx = t123;

    // 0x180ad0086: mov rsi, rcx
    rsi = v6571;

    // 0x180ad0089: mov r12, r13
    r12 = v6254;

    // 0x180ad00b6: imul rsi, rax
    rsi = v6579;

    // 0x180ad00ba: mov rdi, rsi
    rdi = v6660;

    // 0x180ad00cb: mov r13, r15
    r13 = v6190;

    // 0x180ad010e: mov rsi, rdx
    rsi = v6745;

    // 0x180ad0122: mov r10, r14
    r10 = v6563;

    // 0x180ad0125: xor r10, r9
    r10 = t124;

    // 0x180ad0128: imul r10, r9
    r10 = t125;

    // 0x180ad012c: mov rcx, r10
    rcx = v6771;

    // 0x180ad012f: shr rcx, 0x3c
    rcx = t126;

    // 0x180ad0133: mov rdx, r10
    rdx = v6771;

    // 0x180ad0136: shr rdx, 0x20
    rdx = t127;

    // 0x180ad013a: shr rdx, cl
    rdx = t128;

    // 0x180ad013d: xor rdx, r10
    rdx = t129;

    // 0x180ad0140: imul rdx, r9
    rdx = t130;

    // 0x180ad014e: mov r10, r14
    r10 = v6563;

    // 0x180ad0151: xor r10, r9
    r10 = t131;

    // 0x180ad0154: imul r10, r9
    r10 = t132;

    // 0x180ad0158: mov rcx, r10
    rcx = v6822;

    // 0x180ad015b: shr rcx, 0x3c
    rcx = t133;

    // 0x180ad015f: mov r11, r10
    r11 = v6822;

    // 0x180ad0162: shr r11, 0x20
    r11 = t134;

    // 0x180ad0166: shr r11, cl
    r11 = t135;

    // 0x180ad0169: xor r11, r10
    r11 = t136;

    // 0x180ad016c: imul r11, r9
    r11 = t137;

    // 0x180ad0170: xor r11, rdx
    r11 = t138;

    // 0x180ad017d: xor rbx, r11
    rbx = t139;

    // 0x180ad018a: mov r10, r14
    r10 = v6563;

    // 0x180ad018d: xor r10, r9
    r10 = t140;

    // 0x180ad0190: imul r10, r9
    r10 = t141;

    // 0x180ad0194: mov rcx, r10
    rcx = v6889;

    // 0x180ad0197: shr rcx, 0x3c
    rcx = t142;

    // 0x180ad019b: mov r11, r10
    r11 = v6889;

    // 0x180ad019e: shr r11, 0x20
    r11 = t143;

    // 0x180ad01a2: shr r11, cl
    r11 = t144;

    // 0x180ad01a5: xor r11, r10
    r11 = t145;

    // 0x180ad01a8: imul r11, r9
    r11 = t146;

    // 0x180ad01ac: xor r11, rdx
    r11 = t147;

    // 0x180ad01b9: xor rcx, r11
    rcx = t148;

    // 0x180ad01c9: mov r11, rsi
    r11 = v6954;

    // 0x180ad01cc: mov rax, rsi
    rax = v6954;

    // 0x180ad01cf: sub r11, r12
    r11 = t149;

    // 0x180ad01d2: sub r11, rdi
    r11 = t150;

    // 0x180ad01e2: mov r12, qword ptr [rbp - 0x68]
    r12 = v6138;

    // 0x180ad01fd: or rcx, rbx
    rcx = t151;

    // 0x180ad0200: sete r11b
    r11 = t152;

    // 0x180ad020e: mov rsi, r14
    rsi = v6563;

    // 0x180ad0211: xor rsi, rbx
    rsi = t153;

    // 0x180ad0214: imul rsi, rbx
    rsi = t154;

    // 0x180ad0218: mov rcx, rsi
    rcx = v7039;

    // 0x180ad021b: shr rcx, 0x3c
    rcx = t155;

    // 0x180ad021f: mov r15, rsi
    r15 = v7039;

    // 0x180ad0222: shr r15, 0x20
    r15 = t156;

    // 0x180ad0226: shr r15, cl
    r15 = t157;

    // 0x180ad0229: xor r15, rsi
    r15 = t158;

    // 0x180ad022c: imul r15, rbx
    r15 = t159;

    // 0x180ad0230: xor r15, rdx
    r15 = t160;

    // 0x180ad0245: sete cl
    rcx = t161;

    // 0x180ad0248: and ecx, r11d
    rcx = t162;

    // 0x180ad024b: mov r11, rcx
    r11 = v7101;

    // 0x180ad024e: mov rcx, rax
    rcx = v6958;

    // 0x180ad026f: mov rcx, r11
    rcx = v7108;

    // 0x180ad0279: imul rcx, rsi
    rcx = t163;

    // 0x180ad027d: add rcx, qword ptr [r12 + 0x50]
    rcx = t164;

    // 0x180ad0289: add rdi, r9
    rdi = v6987;

    // 0x180ad02a2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v5946;

    // 0x180ad02b1: sub rcx, rax
    rcx = t165;

    // 0x180ad02c1: add rsi, rcx
    rsi = t166;

    // 0x180ad02ce: add rax, rsi
    rax = t167;

    // 0x180ad02d1: mov rdi, rax
    rdi = v7250;

    // 0x180ad02e1: add rsi, rcx
    rsi = t168;

    // 0x180ad02ee: add rax, rsi
    rax = t169;

    // 0x180ad02f1: mov r15, rax
    r15 = v7279;

    // 0x180ad030b: xor r14, r9
    r14 = t170;

    // 0x180ad030e: imul r14, r9
    r14 = t171;

    // 0x180ad0312: mov rcx, r14
    rcx = v7307;

    // 0x180ad0315: shr rcx, 0x3c
    rcx = t172;

    // 0x180ad0319: mov r10, r14
    r10 = v7307;

    // 0x180ad031c: shr r10, 0x20
    r10 = t173;

    // 0x180ad0320: shr r10, cl
    r10 = t174;

    // 0x180ad0334: xor r10, r14
    r10 = t175;

    // 0x180ad0337: imul r10, r9
    r10 = t176;

    // 0x180ad033b: xor r10, rdx
    r10 = t177;

    // 0x180ad034b: mov rdx, rcx
    rdx = v7388;

    // 0x180ad0363: add rax, r10
    rax = t178;

    // 0x180ad0366: imul rax, r11
    rax = t179;

    // 0x180ad0374: sub r12, rax
    r12 = t180;

    // 0x180ad038c: imul r12, rcx
    r12 = v7431;

    // 0x180ad0390: add r12, rax
    r12 = t181;

    // 0x180ad0393: mov r11, qword ptr [rbp - 0x68]
    r11 = v6138;

    // 0x180ad0397: mov rax, qword ptr [r11 + 0x170]
    rax = v2411;

    // 0x180ad03a8: mov rsi, rax
    rsi = v7484;

    // 0x180ad03ab: mov r10, rax
    r10 = v7484;

    // 0x180ad03ae: xor rsi, rdx
    rsi = v7486;

    // 0x180ad03b5: mov rcx, rsi
    rcx = v7499;

    // 0x180ad03bc: mov rax, rsi
    rax = v7499;

    // 0x180ad03d3: mov r9, r10
    r9 = v7490;

    // 0x180ad03d6: xor r9, r8
    r9 = v7535;

    // 0x180ad03dd: mov rcx, r9
    rcx = v7546;

    // 0x180ad03e4: mov rsi, r9
    rsi = v7546;

    // 0x180ad0406: mov r8, r10
    r8 = v7490;

    // 0x180ad0409: xor r8, rdx
    r8 = v7597;

    // 0x180ad0410: mov rcx, r8
    rcx = v7608;

    // 0x180ad0417: mov r9, r8
    r9 = v7608;

    // 0x180ad041e: shr r9, cl
    r9 = v7623;

    // 0x180ad042e: mov rsi, rcx
    rsi = v7639;

    // 0x180ad044f: mov rdx, rcx
    rdx = v7679;

    // 0x180ad048f: sub rdi, r12
    rdi = t182;

    // 0x180ad049d: mov r14, rdi
    r14 = v7798;

    // 0x180ad04a0: mov rcx, rsi
    rcx = v7646;

    // 0x180ad04b7: mov r8, r10
    r8 = v7490;

    // 0x180ad04ba: xor r8, rsi
    r8 = v7815;

    // 0x180ad04c1: mov rcx, r8
    rcx = v7837;

    // 0x180ad04c8: mov r9, r8
    r9 = v7837;

    // 0x180ad050d: mov rsi, r10
    rsi = v7490;

    // 0x180ad0510: xor rsi, rdx
    rsi = v7935;

    // 0x180ad0517: mov rcx, rsi
    rcx = v7946;

    // 0x180ad051e: mov rdi, rsi
    rdi = v7946;

    // 0x180ad0539: mov rax, rdi
    rax = v7986;

    // 0x180ad053c: sub rax, r12
    rax = t183;

    // 0x180ad053f: sub rax, r14
    rax = v8006;

    // 0x180ad0542: mov r13, r14
    r13 = v7802;

    // 0x180ad0556: add r15, rax
    r15 = t184;

    // 0x180ad0559: mov r8, qword ptr [r11 + 0x120]
    r8 = v2058;

    // 0x180ad056a: mov rdi, r8
    rdi = v8045;

    // 0x180ad056d: xor rdi, r10
    rdi = t185;

    // 0x180ad0570: imul rdi, r10
    rdi = t186;

    // 0x180ad0574: mov rcx, rdi
    rcx = v8058;

    // 0x180ad0577: shr rcx, 0x3c
    rcx = t187;

    // 0x180ad057b: mov rax, rdi
    rax = v8058;

    // 0x180ad057e: shr rax, 0x20
    rax = t188;

    // 0x180ad0582: shr rax, cl
    rax = t189;

    // 0x180ad058f: mov rsi, r8
    rsi = v8045;

    // 0x180ad0592: xor rsi, rdx
    rsi = t190;

    // 0x180ad0595: imul rsi, rdx
    rsi = t191;

    // 0x180ad0599: mov rcx, rsi
    rcx = v8098;

    // 0x180ad059c: shr rcx, 0x3c
    rcx = t192;

    // 0x180ad05a0: mov r14, rsi
    r14 = v8098;

    // 0x180ad05a3: shr r14, 0x20
    r14 = t193;

    // 0x180ad05a7: shr r14, cl
    r14 = t194;

    // 0x180ad05aa: xor rax, rdi
    rax = t195;

    // 0x180ad05ad: imul rax, r10
    rax = t196;

    // 0x180ad05b1: xor r14, rsi
    r14 = t197;

    // 0x180ad05b4: imul r14, rdx
    r14 = t198;

    // 0x180ad05b8: xor r14, rax
    r14 = t199;

    // 0x180ad05c5: xor rdi, r14
    rdi = t200;

    // 0x180ad05d2: mov rsi, r8
    rsi = v8045;

    // 0x180ad05d5: xor rsi, rdx
    rsi = t201;

    // 0x180ad05d8: imul rsi, rdx
    rsi = t202;

    // 0x180ad05dc: mov rcx, rsi
    rcx = v8176;

    // 0x180ad05df: shr rcx, 0x3c
    rcx = t203;

    // 0x180ad05e3: mov r10, rsi
    r10 = v8176;

    // 0x180ad05e6: shr r10, 0x20
    r10 = t204;

    // 0x180ad05ea: shr r10, cl
    r10 = t205;

    // 0x180ad05ed: xor r10, rsi
    r10 = t206;

    // 0x180ad05f0: imul r10, rdx
    r10 = t207;

    // 0x180ad05f4: xor r10, rax
    r10 = t208;

    // 0x180ad0601: xor rcx, r10
    rcx = t209;

    // 0x180ad0608: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6679;

    // 0x180ad060f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7208;

    // 0x180ad061d: add rdx, r12
    rdx = v7474;

    // 0x180ad062a: sub rsi, rdx
    rsi = t210;

    // 0x180ad0639: or rcx, rdi
    rcx = t211;

    // 0x180ad063c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6254;

    // 0x180ad0640: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6660;

    // 0x180ad0644: lea rcx, [rdi + rcx]
    rcx = t212;

    // 0x180ad0650: mov rdi, qword ptr [r11]
    rdi = v5738;

    // 0x180ad0657: mov rdi, qword ptr [r11 + 0x38]
    rdi = v5776;

    // 0x180ad0662: mov rdi, qword ptr [r11 + 0x78]
    rdi = v2048;

    // 0x180ad066a: mov rdi, qword ptr [r11 + 0x80]
    rdi = v5789;

    // 0x180ad0678: mov rdi, qword ptr [r11 + 0xc8]
    rdi = v2051;

    // 0x180ad0686: mov rdi, qword ptr [r11 + 0x138]
    rdi = v2053;

    // 0x180ad0691: mov rdi, qword ptr [r11 + 0x178]
    rdi = v6002;

    // 0x180ad069f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6997;

    // 0x180ad06b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7172;

    // 0x180ad06cb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7710;

    // 0x180ad06d4: sete bl
    rbx = t213;

    // 0x180ad06e1: mov r10, r8
    r10 = v8045;

    // 0x180ad06e4: xor r10, rdi
    r10 = t214;

    // 0x180ad06e7: imul r10, rdi
    r10 = t215;

    // 0x180ad06eb: mov rcx, r10
    rcx = v8460;

    // 0x180ad06ee: shr rcx, 0x3c
    rcx = t216;

    // 0x180ad06f2: mov r13, r10
    r13 = v8460;

    // 0x180ad06f5: shr r13, 0x20
    r13 = t217;

    // 0x180ad06f9: shr r13, cl
    r13 = t218;

    // 0x180ad06fc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7338;

    // 0x180ad0700: mov r14, qword ptr [rbp - 0x40]
    r14 = v7725;

    // 0x180ad070b: xor r13, r10
    r13 = t219;

    // 0x180ad070e: imul r13, rdi
    r13 = t220;

    // 0x180ad0712: xor r13, rax
    r13 = t221;

    // 0x180ad0724: sete dil
    rdi = t222;

    // 0x180ad0728: mov r13, rdi
    r13 = v8546;

    // 0x180ad0735: xor r8, rdi
    r8 = t223;

    // 0x180ad0738: imul r8, rdi
    r8 = t224;

    // 0x180ad073c: mov rcx, r8
    rcx = v8559;

    // 0x180ad073f: shr rcx, 0x3c
    rcx = t225;

    // 0x180ad0743: mov r10, r8
    r10 = v8559;

    // 0x180ad0746: shr r10, 0x20
    r10 = t226;

    // 0x180ad074a: shr r10, cl
    r10 = t227;

    // 0x180ad0753: xor r10, r8
    r10 = t228;

    // 0x180ad0756: imul r10, rdi
    r10 = t229;

    // 0x180ad075a: xor r10, rax
    r10 = t230;

    // 0x180ad075d: sub r10, r12
    r10 = t231;

    // 0x180ad0760: sub r10, qword ptr [rbp - 0x98]
    r10 = v8615;

    // 0x180ad0767: sub r10, r15
    r10 = v8623;

    // 0x180ad076a: sub r10, rsi
    r10 = v8631;

    // 0x180ad0777: add rax, r10
    rax = t232;

    // 0x180ad077a: add rdx, qword ptr [rbp - 0x30]
    rdx = t233;

    // 0x180ad077e: add rdx, rsi
    rdx = v8657;

    // 0x180ad078b: add rcx, rdx
    rcx = t234;

    // 0x180ad0796: add rcx, rax
    rcx = v8675;

    // 0x180ad079d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8394;

    // 0x180ad07ac: mov rcx, rdx
    rcx = v8719;

    // 0x180ad07af: or rcx, rax
    rcx = v8721;

    // 0x180ad07b5: add rcx, rdx
    rcx = v8732;

    // 0x180ad07bf: add rdx, rax
    rdx = v8721;

    // 0x180ad07e2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8314;

    // 0x180ad07e9: sub rcx, r11
    rcx = t235;

    // 0x180ad07ec: add rcx, rsi
    rcx = v8815;

    // 0x180ad07ef: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7388;

    // 0x180ad07f6: imul rcx, r9
    rcx = v8823;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    rsi = t236;

    // 0x180ad0800: mov rdx, rsi
    rdx = v8838;

    // 0x180ad0803: or rdx, rax
    rdx = t237;

    // 0x180ad0806: neg rdx
    rdx = t238;

    // 0x180ad0809: lea r10, [rsi + rdx]
    r10 = t239;

    // 0x180ad080d: add r10, 0x1ff
    r10 = t240;

    // 0x180ad0814: add rsi, rax
    rsi = t241;

    // 0x180ad081c: setb dil
    rdi = t242;

    // 0x180ad0823: sbb edi, 0
    rdi = t243;

    // 0x180ad0826: and r10, r8
    r10 = t244;

    // 0x180ad0829: shl rdi, 0x23
    rdi = t245;

    // 0x180ad082d: mov rdx, r11
    rdx = v8813;

    // 0x180ad0830: add rdx, rcx
    rdx = t246;

    // 0x180ad0833: sub r10, rdx
    r10 = t247;

    // 0x180ad0836: add r10, rdi
    r10 = t248;

    // 0x180ad0839: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7439;

    // 0x180ad0840: imul r10, rsi
    r10 = v8941;

    // 0x180ad0844: mov r8, qword ptr [rbp - 0x60]
    r8 = v6188;

    // 0x180ad0848: mov rdi, r8
    rdi = v8955;

    // 0x180ad084b: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8340;

    // 0x180ad0852: sub rdi, r11
    rdi = t249;

    // 0x180ad085f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6679;

    // 0x180ad0877: lea rax, [r12 + rdi]
    rax = t250;

    // 0x180ad0882: sub r8, rdx
    r8 = t251;

    // 0x180ad0885: sub r8, r10
    r8 = t252;

    // 0x180ad0888: add rcx, r10
    rcx = t253;

    // 0x180ad088b: add r10, rdx
    r10 = t254;

    // 0x180ad088e: mov r12, qword ptr [rbp - 0x10]
    r12 = v7917;

    // 0x180ad0892: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7785;

    // 0x180ad0896: or r12, rdx
    r12 = v9056;

    // 0x180ad089d: add rcx, r8
    rcx = v9038;

    // 0x180ad08a0: add r10, r8
    r10 = v9046;

    // 0x180ad08a3: or r13, qword ptr [rbp - 0x80]
    r13 = v8269;

    // 0x180ad08a7: neg rcx
    rcx = t255;

    // 0x180ad08ae: add r10, rcx
    r10 = v9077;

    // 0x180ad08b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8327;

    // 0x180ad08b9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8411;

    // 0x180ad08bd: sub rdx, rcx
    rdx = t256;

    // 0x180ad08c0: mov r10, qword ptr [rbp - 0x88]
    r10 = v7452;

    // 0x180ad08c7: imul rdx, r10
    rdx = v9127;

    // 0x180ad08cb: mov r8, qword ptr [rbp - 0x78]
    r8 = v7490;

    // 0x180ad08cf: sub r8, rcx
    r8 = t256;

    // 0x180ad08d2: sub r8, rdx
    r8 = t257;

    // 0x180ad08d9: add r8, rdx
    r8 = v9137;

    // 0x180ad08dc: add rcx, r8
    rcx = t258;

    // 0x180ad08df: neg r8
    r8 = t259;

    // 0x180ad08e6: add r8, rcx
    r8 = v9171;

    // 0x180ad08e9: mov rdx, r9
    rdx = v8831;

    // 0x180ad08ec: imul rax, r9
    rax = v9001;

    // 0x180ad08f0: sub rdi, rax
    rdi = t260;

    // 0x180ad08f3: imul rdi, rsi
    rdi = v9205;

    // 0x180ad08f7: lea rcx, [rax + r11]
    rcx = t261;

    // 0x180ad08fb: add rax, rdi
    rax = t262;

    // 0x180ad08fe: neg rax
    rax = t263;

    // 0x180ad0901: mov r9, rax
    r9 = v9227;

    // 0x180ad0904: sub r9, r11
    r9 = t264;

    // 0x180ad0921: add r15, r9
    r15 = t265;

    // 0x180ad0924: add rdi, rcx
    rdi = t266;

    // 0x180ad092b: sub rax, r15
    rax = v9227;

    // 0x180ad092e: add rdi, r15
    rdi = v9272;

    // 0x180ad0935: add rdi, rax
    rdi = v9292;

    // 0x180ad0942: mov rax, rbx
    rax = v8971;

    // 0x180ad0957: mov r11, r14
    r11 = v9351;

    // 0x180ad095a: mov rax, qword ptr [rbp - 0x90]
    rax = v6175;

    // 0x180ad0961: sub r11, rax
    r11 = t267;

    // 0x180ad0964: imul r11, rdx
    r11 = v9362;

    // 0x180ad0968: mov rbx, rdx
    rbx = v9199;

    // 0x180ad096b: mov r9, rax
    r9 = v9360;

    // 0x180ad096e: shr r9, cl
    r9 = t268;

    // 0x180ad0971: lea r15, [r11 + rax]
    r15 = t269;

    // 0x180ad0975: mov rcx, r9
    rcx = v9378;

    // 0x180ad0978: sub rcx, r15
    rcx = t270;

    // 0x180ad097b: imul rcx, rsi
    rcx = v9389;

    // 0x180ad097f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7490;

    // 0x180ad0983: sub rdx, r15
    rdx = t271;

    // 0x180ad0986: add r15, rcx
    r15 = t272;

    // 0x180ad0989: sub rdx, rcx
    rdx = t273;

    // 0x180ad098c: add rcx, r11
    rcx = t274;

    // 0x180ad0993: add r15, rdx
    r15 = v9411;

    // 0x180ad0996: add rcx, rdx
    rcx = v9427;

    // 0x180ad0999: neg rcx
    rcx = t275;

    // 0x180ad09a0: add rcx, r15
    rcx = v9439;

    // 0x180ad09a3: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8353;

    // 0x180ad09aa: sub r14, r11
    r14 = t276;

    // 0x180ad09ad: imul r14, rbx
    r14 = v9477;

    // 0x180ad09b1: sub r9, r11
    r9 = t277;

    // 0x180ad09b4: sub r9, r14
    r9 = t278;

    // 0x180ad09b7: imul r9, rsi
    r9 = v9497;

    // 0x180ad09bb: mov rdx, rsi
    rdx = v8949;

    // 0x180ad09be: add r9, r14
    r9 = t279;

    // 0x180ad09c1: add r11, r9
    r11 = t280;

    // 0x180ad09c4: mov rsi, r11
    rsi = v9519;

    // 0x180ad09c7: mov r11, r13
    r11 = v9085;

    // 0x180ad09ca: or r11, r12
    r11 = v9058;

    // 0x180ad09cd: neg r9
    r9 = t281;

    // 0x180ad09d4: add r9, rsi
    r9 = v9527;

    // 0x180ad09d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7210;

    // 0x180ad09de: imul r10, rsi
    r10 = v9558;

    // 0x180ad09ec: imul r15, r10
    r15 = t282;

    // 0x180ad09f0: add r15, rsi
    r15 = t283;

    // 0x180ad09f3: sub rax, rsi
    rax = t284;

    // 0x180ad0a00: imul r11, r10
    r11 = t285;

    // 0x180ad0a04: add rax, r11
    rax = t286;

    // 0x180ad0a0b: add r15, rax
    r15 = v9570;

    // 0x180ad0a0e: sub r11, rax
    r11 = v9588;

    // 0x180ad0a15: add r11, r15
    r11 = v9604;

    // 0x180ad0a31: or r15, qword ptr [rbp - 0x118]
    r15 = v6745;

    // 0x180ad0a38: or r15, qword ptr [rbp - 0x18]
    r15 = v7785;

    // 0x180ad0a3c: or r15, qword ptr [rbp - 0x10]
    r15 = v7917;

    // 0x180ad0a40: or r15, r13
    r15 = v9085;

    // 0x180ad0a43: or r15, rdx
    r15 = v9509;

    // 0x180ad0a46: imul r15, r14
    r15 = v9634;

    // 0x180ad0a4a: mov rax, qword ptr [rbp - 0x38]
    rax = v9003;

    // 0x180ad0a51: mov r15, qword ptr [rbp - 0x28]
    r15 = v8366;

    // 0x180ad0a55: mov r10, qword ptr [rbp - 0x58]
    r10 = v9316;

    // 0x180ad0a59: sub r15, r10
    r15 = t287;

    // 0x180ad0a66: add r14, r15
    r14 = t288;

    // 0x180ad0a69: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7893;

    // 0x180ad0a84: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6138;

    // 0x180ad0a88: mov r15, qword ptr [rbp - 0x20]
    r15 = v8698;

    // 0x180ad0a8f: mov r15, qword ptr [rbp - 0x60]
    r15 = v9104;

    // 0x180ad0abe: mov r11, rdx
    r11 = v9749;

    // 0x180ad0ac1: setne cl
    rcx = t289;

    // 0x180ad0ac4: or cl, bl
    rcx = t289;

    // 0x180ad0ac6: and cl, sil
    rcx = t289;

    // 0x180ad0acc: or rcx, r13
    rcx = v9861;

    // 0x180ad0acf: imul rcx, r14
    rcx = v9716;

    // 0x180ad0ae0: add rdx, rcx
    rdx = t290;

    // 0x180ad0af4: mov r8, qword ptr [rbp - 0x108]
    r8 = v7108;

    // 0x180ad0afb: imul rcx, r8
    rcx = t291;

    // 0x180ad0b09: add rax, rcx
    rax = t292;

    // 0x180ad0b0c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7452;

    // 0x180ad0b13: imul rax, rdx
    rax = v9913;

    // 0x180ad0b17: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8379;

    // 0x180ad0b1e: imul rdx, rdi
    rdx = v9927;

    // 0x180ad0b2c: imul rsi, rdx
    rsi = t293;

    // 0x180ad0b30: add rsi, rdi
    rsi = t294;

    // 0x180ad0b33: mov r9, qword ptr [rbp - 0x28]
    r9 = v8366;

    // 0x180ad0b37: sub r9, rdi
    r9 = t295;

    // 0x180ad0b44: imul rdi, rdx
    rdi = t296;

    // 0x180ad0b48: add r9, rdi
    r9 = t297;

    // 0x180ad0b4f: add rsi, r9
    rsi = v9939;

    // 0x180ad0b52: sub rdi, r9
    rdi = v9959;

    // 0x180ad0b59: add rdi, rsi
    rdi = v9975;

    // 0x180ad0b6d: add rdx, qword ptr [rbp - 0x110]
    rdx = t298;

    // 0x180ad0b74: imul rdx, r8
    rdx = t299;

    // 0x180ad0b78: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7986;

    // 0x180ad0b7f: sub rdi, rdx
    rdi = t300;

    // 0x180ad0b8c: add rsi, rdi
    rsi = t301;

    // 0x180ad0b8f: mov r8, qword ptr [rbp - 0x10]
    r8 = v7917;

    // 0x180ad0b97: add rsi, rdx
    rsi = v10024;

    // 0x180ad0ba4: sub rdx, rsi
    rdx = t302;

    // 0x180ad0ba7: add rsi, qword ptr [rbp - 0x30]
    rsi = t303;

    // 0x180ad0bb5: add rdi, rsi
    rdi = t304;

    // 0x180ad0bb8: mov r9, qword ptr [rbp - 0x80]
    r9 = v8269;

    // 0x180ad0bc0: add rdi, rdx
    rdi = v10082;

    // 0x180ad0bca: sub rcx, rax
    rcx = t305;

    // 0x180ad0bd7: add rdx, rcx
    rdx = t306;

    // 0x180ad0bdf: sub rcx, rdx
    rcx = v10115;

    // 0x180ad0bec: add rsi, rcx
    rsi = t307;

    // 0x180ad0bf3: sub rcx, rsi
    rcx = v10137;

    // 0x180ad0bf6: mov r8, rsi
    r8 = v10155;

    // 0x180ad0c03: add rsi, rcx
    rsi = t308;

    // 0x180ad0c0a: sub rcx, rsi
    rcx = v10159;

    // 0x180ad0c17: add rdi, rcx
    rdi = t309;

    // 0x180ad0c1f: add rax, qword ptr [rbp - 0x120]
    rax = t310;

    // 0x180ad0c26: add rax, rdx
    rax = v10205;

    // 0x180ad0c29: add rax, r8
    rax = v10213;

    // 0x180ad0c2c: add rax, rsi
    rax = v10221;

    // 0x180ad0c2f: add rax, rdi
    rax = v10229;

    // 0x180ad0c3c: add rcx, rax
    rcx = t311;

    // 0x180ad0c3f: add rcx, qword ptr [rbp - 0x20]
    rcx = t312;

    // 0x180ad0c43: mov r12, r11
    r12 = v9843;

    // 0x180ad0c4d: pop rbp
    rbp = v6148;

    // 0x1803ae94c: mov rsp, r12
    rsp = v10263;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9764;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9191;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9304;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5839;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9467;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9550;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9624;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9694;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9884;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9995;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v10319;

    // 0x180185f4a: mov rdi, rcx
    rdi = v10305;

    // 0x180185f57: mov r15, rcx
    r15 = v10305;

    // 0x180185f5a: imul r15, r14
    r15 = t313;

    // 0x180185f5e: mov r13, r15
    r13 = v10469;

    // 0x180185f61: shr r13, 0x20
    r13 = t314;

    // 0x180185f65: mov rbx, r15
    rbx = v10469;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t315;

    // 0x180185f6c: mov r12, r13
    r12 = v10475;

    // 0x180185f6f: mov ecx, ebx
    rcx = t316;

    // 0x180185f71: shr r12, cl
    r12 = t317;

    // 0x180185f74: xor r12, r15
    r12 = t318;

    // 0x180185f77: imul r12, r14
    r12 = t319;

    // 0x180185f7b: xor r12, rdi
    r12 = t320;

    // 0x180185f7e: shl rsi, 9
    rsi = t321;

    // 0x180185f82: or rsi, r8
    rsi = t322;

    // 0x180185f97: mov ecx, ebx
    rcx = t323;

    // 0x180185f99: shr r13, cl
    r13 = t324;

    // 0x180185f9c: xor r15, r13
    r15 = t325;

    // 0x180185f9f: imul r15, r14
    r15 = t326;

    // 0x180185fa3: xor r15, rdi
    r15 = t327;

    // 0x180185fb0: imul rax, r12
    rax = t328;

    // 0x180185fbb: neg rax
    rax = t329;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t330;

    // 0x180185fd7: neg rax
    rax = t331;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t332;

    // 0x180185ff3: neg rax
    rax = t333;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t334;

    // 0x18018600f: neg rax
    rax = t335;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t336;

    // 0x18018602e: xor r8, rdi
    r8 = t337;

    // 0x180186031: xor r8, rax
    r8 = t338;

    // 0x18018603e: imul rax, r12
    rax = t339;

    // 0x180186049: sub r9, rax
    r9 = t340;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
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
    *(uint8_t*)0x7fff001fee7f = t348;
    *(uint8_t*)0x7fff001fee7e = t349;
    *(uint8_t*)0x7fff001fee7d = t350;
    *(uint8_t*)0x7fff001fee7c = t351;
    *(uint8_t*)0x7fff001fee7b = t352;
    *(uint8_t*)0x7fff001fee7a = t353;
    *(uint8_t*)0x7fff001fee79 = t354;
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
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001feebf = t362;
    *(uint8_t*)0x7fff001feebe = t363;
    *(uint8_t*)0x7fff001feebd = t364;
    *(uint8_t*)0x7fff001feebc = t365;
    *(uint8_t*)0x7fff001feebb = t366;
    *(uint8_t*)0x7fff001feeba = t367;
    *(uint8_t*)0x7fff001feeb9 = t368;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t369;
    *(uint8_t*)0x7fff001feec6 = t370;
    *(uint8_t*)0x7fff001feec5 = t371;
    *(uint8_t*)0x7fff001feec4 = t372;
    *(uint8_t*)0x7fff001feec3 = t373;
    *(uint8_t*)0x7fff001feec2 = t374;
    *(uint8_t*)0x7fff001feec1 = t375;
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
    *(uint8_t*)0x7fff001feee7 = t376;
    *(uint8_t*)0x7fff001feee6 = t377;
    *(uint8_t*)0x7fff001feee5 = t378;
    *(uint8_t*)0x7fff001feee4 = t379;
    *(uint8_t*)0x7fff001feee3 = t380;
    *(uint8_t*)0x7fff001feee2 = t381;
    *(uint8_t*)0x7fff001feee1 = t382;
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
    *(uint8_t*)0x7fff001feeff = t383;
    *(uint8_t*)0x7fff001feefe = t384;
    *(uint8_t*)0x7fff001feefd = t385;
    *(uint8_t*)0x7fff001feefc = t386;
    *(uint8_t*)0x7fff001feefb = t387;
    *(uint8_t*)0x7fff001feefa = t388;
    *(uint8_t*)0x7fff001feef9 = t389;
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
    *(uint8_t*)0x7fff001fef0f = t390;
    *(uint8_t*)0x7fff001fef0e = t391;
    *(uint8_t*)0x7fff001fef0d = t392;
    *(uint8_t*)0x7fff001fef0c = t393;
    *(uint8_t*)0x7fff001fef0b = t394;
    *(uint8_t*)0x7fff001fef0a = t395;
    *(uint8_t*)0x7fff001fef09 = t396;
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
    *(uint8_t*)0x7fff001fef37 = t397;
    *(uint8_t*)0x7fff001fef36 = t398;
    *(uint8_t*)0x7fff001fef35 = t399;
    *(uint8_t*)0x7fff001fef34 = t400;
    *(uint8_t*)0x7fff001fef33 = t401;
    *(uint8_t*)0x7fff001fef32 = t402;
    *(uint8_t*)0x7fff001fef31 = t403;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t411;
    *(uint8_t*)0x7fff001fef7e = t412;
    *(uint8_t*)0x7fff001fef7d = t413;
    *(uint8_t*)0x7fff001fef7c = t414;
    *(uint8_t*)0x7fff001fef7b = t415;
    *(uint8_t*)0x7fff001fef7a = t416;
    *(uint8_t*)0x7fff001fef79 = t417;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t418;
    *(uint8_t*)0x7fff001fefbe = t419;
    *(uint8_t*)0x7fff001fefbd = t420;
    *(uint8_t*)0x7fff001fefbc = t421;
    *(uint8_t*)0x7fff001fefbb = t422;
    *(uint8_t*)0x7fff001fefba = t423;
    *(uint8_t*)0x7fff001fefb9 = t424;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803efb89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800749f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180074a07: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180550f80: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180550fb4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6daf80b5f0ee308d;

    // 0x180550fba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x180550fc8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6daf80b5f0ee308e;

    // 0x180550fdd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc5d667509bb8a446;

    // 0x180550fed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc5d667509bb8a445;

    // 0x180550ff8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2889;

    // 0x180551003: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t425;
    *(uint8_t*)0x7fff001fedc6 = t426;
    *(uint8_t*)0x7fff001fedc5 = t427;
    *(uint8_t*)0x7fff001fedc4 = t428;
    *(uint8_t*)0x7fff001fedc3 = t429;
    *(uint8_t*)0x7fff001fedc2 = t430;
    *(uint8_t*)0x7fff001fedc1 = t431;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18055100a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t432;
    *(uint8_t*)0x7fff001fee2e = t433;
    *(uint8_t*)0x7fff001fee2d = t434;
    *(uint8_t*)0x7fff001fee2c = t435;
    *(uint8_t*)0x7fff001fee2b = t436;
    *(uint8_t*)0x7fff001fee2a = t437;
    *(uint8_t*)0x7fff001fee29 = t438;
    *(uint64_t*)0x7fff001fee28 = v2915;

    // 0x18055102e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x533cbc7ed6118c42;

    // 0x180551038: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2973;

    // 0x180551067: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180551078: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v3056;

    // 0x180551152: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3313;

    // 0x1805511a4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x79321a55d2a189e4;

    // 0x1805511b1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3429;

    // 0x180551265: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180551271: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3651;

    // 0x1805512c7: cmp r14, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x1805512dd: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3773;

    // 0x180551383: mov ecx, r8d
    *(bytes<0>*)<sym> = t447;

    // 0x180551399: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4011;

    // 0x1805513f9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4127;

    // 0x18055140d: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3023;

    // 0x18055144a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa87efb09e87b2149;

    // 0x180551482: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4297;

    // 0x180551490: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4326;

    // 0x1805514a3: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4024;

    // 0x1805515be: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v4667;

    // 0x1805515dc: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4696;

    // 0x1805515e3: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v4698;

    // 0x180551603: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4765;

    // 0x180551610: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4785;

    // 0x180551656: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t448;
    *(uint8_t*)0x7fff001fed86 = t449;
    *(uint8_t*)0x7fff001fed85 = t450;
    *(uint8_t*)0x7fff001fed84 = t451;
    *(uint8_t*)0x7fff001fed83 = t452;
    *(uint8_t*)0x7fff001fed82 = t453;
    *(uint8_t*)0x7fff001fed81 = t454;
    *(uint64_t*)0x7fff001fed80 = v4844;

    // 0x180551665: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t455;
    *(uint8_t*)0x7fff001fed8e = t456;
    *(uint8_t*)0x7fff001fed8d = t457;
    *(uint8_t*)0x7fff001fed8c = t458;
    *(uint8_t*)0x7fff001fed8b = t459;
    *(uint8_t*)0x7fff001fed8a = t460;
    *(uint8_t*)0x7fff001fed89 = t461;
    *(uint64_t*)0x7fff001fed88 = v4859;

    // 0x180551676: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4876;

    // 0x180551681: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v4889;

    // 0x180551693: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4904;

    // 0x1805516a5: movups xmmword ptr [rcx + rdx], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x180551745: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed40 = v5086;

    // 0x180551792: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t469;
    *(uint8_t*)0x7fff001fee2e = t470;
    *(uint8_t*)0x7fff001fee2d = t471;
    *(uint8_t*)0x7fff001fee2c = t472;
    *(uint8_t*)0x7fff001fee2b = t473;
    *(uint8_t*)0x7fff001fee2a = t474;
    *(uint8_t*)0x7fff001fee29 = t475;
    *(uint64_t*)0x7fff001fee28 = v5199;

    // 0x1805517f1: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5288;

    // 0x1805517f8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t476;
    *(uint8_t*)0x7fff001fedbe = t477;
    *(uint8_t*)0x7fff001fedbd = t478;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint8_t*)0x7fff001fedbb = t480;
    *(uint8_t*)0x7fff001fedba = t481;
    *(uint8_t*)0x7fff001fedb9 = t482;
    *(uint64_t*)0x7fff001fedb8 = v4902;

    // 0x180551838: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5353;

    // 0x1805518b1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5502;

    // 0x1805518da: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5553;

    // 0x18055194c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5678;

    // 0x180551954: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5693;

    // 0x180551985: mov qword ptr [rdi], rax
    *(uint64_t*)0x7fff001fee40 = v5738;

    // 0x18055198f: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t483;
    *(uint8_t*)0x7fff001fee7e = t484;
    *(uint8_t*)0x7fff001fee7d = t485;
    *(uint8_t*)0x7fff001fee7c = t486;
    *(uint8_t*)0x7fff001fee7b = t487;
    *(uint8_t*)0x7fff001fee7a = t488;
    *(uint8_t*)0x7fff001fee79 = t489;
    *(uint64_t*)0x7fff001fee78 = v5776;

    // 0x18055199a: mov qword ptr [rdi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t490;
    *(uint8_t*)0x7fff001feec6 = t491;
    *(uint8_t*)0x7fff001feec5 = t492;
    *(uint8_t*)0x7fff001feec4 = t493;
    *(uint8_t*)0x7fff001feec3 = t494;
    *(uint8_t*)0x7fff001feec2 = t495;
    *(uint8_t*)0x7fff001feec1 = t496;
    *(uint64_t*)0x7fff001feec0 = v5789;

    // 0x1805519c4: mov qword ptr [rdi + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v5839;

    // 0x180551a36: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v5946;

    // 0x180551a5c: mov qword ptr [rdi + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t504;
    *(uint8_t*)0x7fff001fefbe = t505;
    *(uint8_t*)0x7fff001fefbd = t506;
    *(uint8_t*)0x7fff001fefbc = t507;
    *(uint8_t*)0x7fff001fefbb = t508;
    *(uint8_t*)0x7fff001fefba = t509;
    *(uint8_t*)0x7fff001fefb9 = t510;
    *(uint64_t*)0x7fff001fefb8 = v6002;

    // 0x180551a7c: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6047;

    // 0x180acff24: push rbp
    *(uint8_t*)0x7fff001fee37 = t511;
    *(uint8_t*)0x7fff001fee36 = t512;
    *(uint8_t*)0x7fff001fee35 = t513;
    *(uint8_t*)0x7fff001fee34 = t514;
    *(uint8_t*)0x7fff001fee33 = t515;
    *(uint8_t*)0x7fff001fee32 = t516;
    *(uint8_t*)0x7fff001fee31 = t517;
    *(uint64_t*)0x7fff001fee30 = v6148;

    // 0x180acff37: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t518;
    *(uint8_t*)0x7fff001feda6 = t519;
    *(uint8_t*)0x7fff001feda5 = t520;
    *(uint8_t*)0x7fff001feda4 = t521;
    *(uint8_t*)0x7fff001feda3 = t522;
    *(uint8_t*)0x7fff001feda2 = t523;
    *(uint8_t*)0x7fff001feda1 = t524;
    *(uint64_t*)0x7fff001feda0 = v6175;

    // 0x180acff4e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v6138;

    // 0x180acff71: cmp rcx, rax
    *(bytes<0>*)<sym> = t525;

    // 0x180acff74: adc edi, -1
    *(bytes<0>*)<sym> = t526;

    // 0x180acff8d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6188;

    // 0x180ad008c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t527;
    *(uint8_t*)0x7fff001fee06 = t528;
    *(uint8_t*)0x7fff001fee05 = t529;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint8_t*)0x7fff001fee03 = t531;
    *(uint8_t*)0x7fff001fee02 = t532;
    *(uint8_t*)0x7fff001fee01 = t533;
    *(uint64_t*)0x7fff001fee00 = v6254;

    // 0x180ad00b2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x180ad00bd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v6660;

    // 0x180ad00ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeeb277026f3c23b5;

    // 0x180ad00d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180ad00df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeeb277026f3c23b6;

    // 0x180ad00f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69016b2e6786b38;

    // 0x180ad0108: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69016b2e6786b37;

    // 0x180ad0111: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6745;

    // 0x180ad01f6: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6997;

    // 0x180ad023d: cmp r15, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x180ad0248: and ecx, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x180ad0272: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t543;
    *(uint8_t*)0x7fff001fed2e = t544;
    *(uint8_t*)0x7fff001fed2d = t545;
    *(uint8_t*)0x7fff001fed2c = t546;
    *(uint8_t*)0x7fff001fed2b = t547;
    *(uint8_t*)0x7fff001fed2a = t548;
    *(uint8_t*)0x7fff001fed29 = t549;
    *(uint64_t*)0x7fff001fed28 = v7108;

    // 0x180ad0282: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t550;
    *(uint8_t*)0x7fff001fed16 = t551;
    *(uint8_t*)0x7fff001fed15 = t552;
    *(uint8_t*)0x7fff001fed14 = t553;
    *(uint8_t*)0x7fff001fed13 = t554;
    *(uint8_t*)0x7fff001fed12 = t555;
    *(uint8_t*)0x7fff001fed11 = t556;
    *(uint64_t*)0x7fff001fed10 = v7153;

    // 0x180ad028c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7172;

    // 0x180ad029c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xba4ab1de44a03618;

    // 0x180ad02aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t557;
    *(uint8_t*)0x7fff001fed36 = t558;
    *(uint8_t*)0x7fff001fed35 = t559;
    *(uint8_t*)0x7fff001fed34 = t560;
    *(uint8_t*)0x7fff001fed33 = t561;
    *(uint8_t*)0x7fff001fed32 = t562;
    *(uint8_t*)0x7fff001fed31 = t563;
    *(uint64_t*)0x7fff001fed30 = v7210;

    // 0x180ad0330: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7338;

    // 0x180ad033e: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t564;
    *(uint8_t*)0x7fff001fed26 = t565;
    *(uint8_t*)0x7fff001fed25 = t566;
    *(uint8_t*)0x7fff001fed24 = t567;
    *(uint8_t*)0x7fff001fed23 = t568;
    *(uint8_t*)0x7fff001fed22 = t569;
    *(uint8_t*)0x7fff001fed21 = t570;
    *(uint64_t*)0x7fff001fed20 = v7368;

    // 0x180ad034e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7388;

    // 0x180ad037b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7439;

    // 0x180ad0385: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7452;

    // 0x180ad0431: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe4;
    *(uint8_t*)0x7fff001fed4e = 0xf9;
    *(uint8_t*)0x7fff001fed4d = 0xf5;
    *(uint8_t*)0x7fff001fed4c = 0x41;
    *(uint8_t*)0x7fff001fed4b = 0x69;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0xbb;
    *(uint64_t*)0x7fff001fed48 = v7639;

    // 0x180ad0452: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x73;
    *(uint8_t*)0x7fff001fed46 = 0x90;
    *(uint8_t*)0x7fff001fed45 = 0x32;
    *(uint8_t*)0x7fff001fed44 = 0xa3;
    *(uint8_t*)0x7fff001fed43 = 0x26;
    *(uint8_t*)0x7fff001fed42 = 0x46;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v7679;

    // 0x180ad0459: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7208;

    // 0x180ad0464: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7710;

    // 0x180ad046c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7725;

    // 0x180ad0470: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x91;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0x44;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0xe5;
    *(uint8_t*)0x7fff001fedc2 = 0xf8;
    *(uint8_t*)0x7fff001fedc1 = 0x95;
    *(uint64_t*)0x7fff001fedc0 = v6679;

    // 0x180ad047a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x180ad0495: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7785;

    // 0x180ad04b3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7490;

    // 0x180ad04eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x72;
    *(uint8_t*)0x7fff001fed56 = 0xa4;
    *(uint8_t*)0x7fff001fed55 = 0x5b;
    *(uint8_t*)0x7fff001fed54 = 0xc;
    *(uint8_t*)0x7fff001fed53 = 0x60;
    *(uint8_t*)0x7fff001fed52 = 0x7b;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v7893;

    // 0x180ad04ff: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7917;

    // 0x180ad0532: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd3;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0xa9;
    *(uint8_t*)0x7fff001fed3b = 0x85;
    *(uint8_t*)0x7fff001fed3a = 0xbf;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v7986;

    // 0x180ad0545: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7802;

    // 0x180ad0631: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8269;

    // 0x180ad0653: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xdb;
    *(uint8_t*)0x7fff001fee06 = 0x44;
    *(uint8_t*)0x7fff001fee05 = 0x57;
    *(uint8_t*)0x7fff001fee04 = 0x29;
    *(uint8_t*)0x7fff001fee03 = 0x91;
    *(uint8_t*)0x7fff001fee02 = 0x44;
    *(uint8_t*)0x7fff001fee01 = 0xef;
    *(uint64_t*)0x7fff001fee00 = v8301;

    // 0x180ad065b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t571;
    *(uint8_t*)0x7fff001fed8e = t572;
    *(uint8_t*)0x7fff001fed8d = t573;
    *(uint8_t*)0x7fff001fed8c = t574;
    *(uint8_t*)0x7fff001fed8b = t575;
    *(uint8_t*)0x7fff001fed8a = t576;
    *(uint8_t*)0x7fff001fed89 = t577;
    *(uint64_t*)0x7fff001fed88 = v8314;

    // 0x180ad0666: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t578;
    *(uint8_t*)0x7fff001fedde = t579;
    *(uint8_t*)0x7fff001feddd = t580;
    *(uint8_t*)0x7fff001feddc = t581;
    *(uint8_t*)0x7fff001feddb = t582;
    *(uint8_t*)0x7fff001fedda = t583;
    *(uint8_t*)0x7fff001fedd9 = t584;
    *(uint64_t*)0x7fff001fedd8 = v8327;

    // 0x180ad0671: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t585;
    *(uint8_t*)0x7fff001fed7e = t586;
    *(uint8_t*)0x7fff001fed7d = t587;
    *(uint8_t*)0x7fff001fed7c = t588;
    *(uint8_t*)0x7fff001fed7b = t589;
    *(uint8_t*)0x7fff001fed7a = t590;
    *(uint8_t*)0x7fff001fed79 = t591;
    *(uint64_t*)0x7fff001fed78 = v8340;

    // 0x180ad067f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t592;
    *(uint8_t*)0x7fff001fed66 = t593;
    *(uint8_t*)0x7fff001fed65 = t594;
    *(uint8_t*)0x7fff001fed64 = t595;
    *(uint8_t*)0x7fff001fed63 = t596;
    *(uint8_t*)0x7fff001fed62 = t597;
    *(uint8_t*)0x7fff001fed61 = t598;
    *(uint64_t*)0x7fff001fed60 = v8353;

    // 0x180ad068d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t599;
    *(uint8_t*)0x7fff001fee0e = t600;
    *(uint8_t*)0x7fff001fee0d = t601;
    *(uint8_t*)0x7fff001fee0c = t602;
    *(uint8_t*)0x7fff001fee0b = t603;
    *(uint8_t*)0x7fff001fee0a = t604;
    *(uint8_t*)0x7fff001fee09 = t605;
    *(uint64_t*)0x7fff001fee08 = v8366;

    // 0x180ad0698: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t606;
    *(uint8_t*)0x7fff001fed5e = t607;
    *(uint8_t*)0x7fff001fed5d = t608;
    *(uint8_t*)0x7fff001fed5c = t609;
    *(uint8_t*)0x7fff001fed5b = t610;
    *(uint8_t*)0x7fff001fed5a = t611;
    *(uint8_t*)0x7fff001fed59 = t612;
    *(uint64_t*)0x7fff001fed58 = v8379;

    // 0x180ad06a7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8394;

    // 0x180ad06c0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8411;

    // 0x180ad06cf: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x180ad0704: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001fed07 = 0x99;
    *(uint8_t*)0x7fff001fed06 = 0x7f;
    *(uint8_t*)0x7fff001fed05 = 0x11;
    *(uint8_t*)0x7fff001fed04 = 0x3f;
    *(uint8_t*)0x7fff001fed03 = 0xa3;
    *(uint8_t*)0x7fff001fed02 = 0x62;
    *(uint8_t*)0x7fff001fed01 = 0x8a;
    *(uint64_t*)0x7fff001fed00 = v8489;

    // 0x180ad0721: cmp r13, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x180ad0792: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8590;

    // 0x180ad0799: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t614;
    *(uint8_t*)0x7fff001fee16 = t615;
    *(uint8_t*)0x7fff001fee15 = t616;
    *(uint8_t*)0x7fff001fee14 = t617;
    *(uint8_t*)0x7fff001fee13 = t618;
    *(uint8_t*)0x7fff001fee12 = t619;
    *(uint8_t*)0x7fff001fee11 = t620;
    *(uint64_t*)0x7fff001fee10 = v8698;

    // 0x180ad07c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad07cb: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8756;

    // 0x180ad07fa: mov esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t621;

    // 0x180ad0819: cmp rsi, rax
    *(bytes<0>*)<sym> = t622;

    // 0x180ad0820: cmp rsi, r10
    *(bytes<0>*)<sym> = t623;

    // 0x180ad0823: sbb edi, 0
    *(bytes<0>*)<sym> = t624;

    // 0x180ad0866: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x3;
    *(uint8_t*)0x7fff001fedf6 = 0x6a;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0x2c;
    *(uint8_t*)0x7fff001fedf3 = 0x2d;
    *(uint8_t*)0x7fff001fedf2 = 0xf;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v8973;

    // 0x180ad087e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v9003;

    // 0x180ad08b1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t625;
    *(uint8_t*)0x7fff001fedd6 = t626;
    *(uint8_t*)0x7fff001fedd5 = t627;
    *(uint8_t*)0x7fff001fedd4 = t628;
    *(uint8_t*)0x7fff001fedd3 = t629;
    *(uint8_t*)0x7fff001fedd2 = t630;
    *(uint8_t*)0x7fff001fedd1 = t631;
    *(uint64_t*)0x7fff001fedd0 = v9104;

    // 0x180ad0948: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xcb;
    *(uint8_t*)0x7fff001fedde = 0x52;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint8_t*)0x7fff001feddb = 0xdf;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v9316;

    // 0x180ad0a8c: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v9751;

    // 0x180ad0a93: mov qword ptr [rdx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t639;
    *(uint8_t*)0x7fff001fee7e = t640;
    *(uint8_t*)0x7fff001fee7d = t641;
    *(uint8_t*)0x7fff001fee7c = t642;
    *(uint8_t*)0x7fff001fee7b = t643;
    *(uint8_t*)0x7fff001fee7a = t644;
    *(uint8_t*)0x7fff001fee79 = t645;
    *(uint64_t*)0x7fff001fee78 = v9764;

    // 0x180ad0a97: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t646;
    *(uint8_t*)0x7fff001feebe = t647;
    *(uint8_t*)0x7fff001feebd = t648;
    *(uint8_t*)0x7fff001feebc = t649;
    *(uint8_t*)0x7fff001feebb = t650;
    *(uint8_t*)0x7fff001feeba = t651;
    *(uint8_t*)0x7fff001feeb9 = t652;
    *(uint64_t*)0x7fff001feeb8 = v9191;

    // 0x180ad0a9b: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t653;
    *(uint8_t*)0x7fff001feec6 = t654;
    *(uint8_t*)0x7fff001feec5 = t655;
    *(uint8_t*)0x7fff001feec4 = t656;
    *(uint8_t*)0x7fff001feec3 = t657;
    *(uint8_t*)0x7fff001feec2 = t658;
    *(uint8_t*)0x7fff001feec1 = t659;
    *(uint64_t*)0x7fff001feec0 = v9304;

    // 0x180ad0aa2: mov qword ptr [rdx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t660;
    *(uint8_t*)0x7fff001feefe = t661;
    *(uint8_t*)0x7fff001feefd = t662;
    *(uint8_t*)0x7fff001feefc = t663;
    *(uint8_t*)0x7fff001feefb = t664;
    *(uint8_t*)0x7fff001feefa = t665;
    *(uint8_t*)0x7fff001feef9 = t666;
    *(uint64_t*)0x7fff001feef8 = v9467;

    // 0x180ad0aa9: mov qword ptr [rdx + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t667;
    *(uint8_t*)0x7fff001fef0e = t668;
    *(uint8_t*)0x7fff001fef0d = t669;
    *(uint8_t*)0x7fff001fef0c = t670;
    *(uint8_t*)0x7fff001fef0b = t671;
    *(uint8_t*)0x7fff001fef0a = t672;
    *(uint8_t*)0x7fff001fef09 = t673;
    *(uint64_t*)0x7fff001fef08 = v9550;

    // 0x180ad0ab0: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t674;
    *(uint8_t*)0x7fff001fef36 = t675;
    *(uint8_t*)0x7fff001fef35 = t676;
    *(uint8_t*)0x7fff001fef34 = t677;
    *(uint8_t*)0x7fff001fef33 = t678;
    *(uint8_t*)0x7fff001fef32 = t679;
    *(uint8_t*)0x7fff001fef31 = t680;
    *(uint64_t*)0x7fff001fef30 = v9624;

    // 0x180ad0ab7: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9694;

    // 0x180ad0ae3: mov qword ptr [r11 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t681;
    *(uint8_t*)0x7fff001fef7e = t682;
    *(uint8_t*)0x7fff001fef7d = t683;
    *(uint8_t*)0x7fff001fef7c = t684;
    *(uint8_t*)0x7fff001fef7b = t685;
    *(uint8_t*)0x7fff001fef7a = t686;
    *(uint8_t*)0x7fff001fef79 = t687;
    *(uint64_t*)0x7fff001fef78 = v9884;

    // 0x180ad0b5c: mov qword ptr [r11 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t688;
    *(uint8_t*)0x7fff001fefbe = t689;
    *(uint8_t*)0x7fff001fefbd = t690;
    *(uint8_t*)0x7fff001fefbc = t691;
    *(uint8_t*)0x7fff001fefbb = t692;
    *(uint8_t*)0x7fff001fefba = t693;
    *(uint8_t*)0x7fff001fefb9 = t694;
    *(uint64_t*)0x7fff001fefb8 = v9995;

    // 0x180ad0bc3: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v10096;

    // 0x1803ae94f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae954;

    // 0x1803ae95c: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae961;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10313;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t702;
    *(uint8_t*)0x7fff001fefee = t703;
    *(uint8_t*)0x7fff001fefed = t704;
    *(uint8_t*)0x7fff001fefec = t705;
    *(uint8_t*)0x7fff001fefeb = t706;
    *(uint8_t*)0x7fff001fefea = t707;
    *(uint8_t*)0x7fff001fefe9 = t708;
    *(uint64_t*)0x7fff001fefe8 = v10317;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint8_t*)0x7fff001fefe3 = t713;
    *(uint8_t*)0x7fff001fefe2 = t714;
    *(uint8_t*)0x7fff001fefe1 = t715;
    *(uint64_t*)0x7fff001fefe0 = v10337;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10327;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t716;
    *(uint8_t*)0x7fff001fefd6 = t717;
    *(uint8_t*)0x7fff001fefd5 = t718;
    *(uint8_t*)0x7fff001fefd4 = t719;
    *(uint8_t*)0x7fff001fefd3 = t720;
    *(uint8_t*)0x7fff001fefd2 = t721;
    *(uint8_t*)0x7fff001fefd1 = t722;
    *(uint64_t*)0x7fff001fefd0 = v10333;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t723;
    *(uint8_t*)0x7fff001fefce = t724;
    *(uint8_t*)0x7fff001fefcd = t725;
    *(uint8_t*)0x7fff001fefcc = t726;
    *(uint8_t*)0x7fff001fefcb = t727;
    *(uint8_t*)0x7fff001fefca = t728;
    *(uint8_t*)0x7fff001fefc9 = t729;
    *(uint64_t*)0x7fff001fefc8 = v10291;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t730;
    *(uint8_t*)0x7fff001fefc6 = t731;
    *(uint8_t*)0x7fff001fefc5 = t732;
    *(uint8_t*)0x7fff001fefc4 = t733;
    *(uint8_t*)0x7fff001fefc3 = t734;
    *(uint8_t*)0x7fff001fefc2 = t735;
    *(uint8_t*)0x7fff001fefc1 = t736;
    *(uint64_t*)0x7fff001fefc0 = v10325;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;
```

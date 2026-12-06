# Devirtualized pseudocode — chain bdll_1803b2ea3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2ea3` |
| seed | `0x7afb088310fd0e9f` |
| insns_emulated | `3693` |
| expected_insns | `1214` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8a2e354550bc7d10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1127 |
| raw mem_writes | 6185 |
| stmts after lifting | 2562 |
| constant-only writes before fold | 1373 |
| constant-only writes after fold  | 1373 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 793 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.21 |

## Final register state (meta.final_regs)

```
   rax = 0x8a2e354550bc6a2e
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8a2e354550bc7d12
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3693)
    t2 = zext<?>(v3696)
    t3 = zext<?>(v3704)
    t4 = zext<?>(v3707)
    t5 = (v3715 >> 0x17)
    t6 = zext<?>(v3724)
    t7 = zext<?>(v3727)
    t8 = zext<?>(v3745)
    t9 = zext<?>(v3748)
   t10 = (v3749 << 0x17)
   t11 = (v3708 | v3759)
   t12 = zext<?>(v3773)
   t13 = (v3781 >> 0x2e)
   t14 = zext<?>(v3800)
   t15 = zext<?>(v3803)
   t16 = (v3804 << 0x2e)
   t17 = (v3766 & v3819)
   t18 = (v3821 | v3812)
   t19 = (v3835 - v3828)
   t20 = zext<?>(v4180)
   t21 = zext<?>(v4185)
   t22 = concat(0x0, ((v4202 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4210)
   t24 = (v4219 << 0x17)
   t25 = (v4186 | v4221)
   t26 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4251)
   t28 = zext<?>(v4259)
   t29 = (v4228 & v4268)
   t30 = (v4270 - v4277)
   t31 = (v4260 << 0x2e)
   t32 = (v4279 + v4287)
   t33 = (v4418 - v4314)
   t34 = (v4420 + v4400)
   t35 = (v4428 - v4334)
   t36 = (v4444 + v4436)
   t37 = -(v4454)
   t38 = (v4496 + v4454)
   t39 = (v4573 ^ v4569)
   t40 = (v4575 * v4569)
   t41 = (v4586 >> 0x3c)
   t42 = (v4595 >> 0x20)
   t43 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t44 = (v4604 ^ v4582)
   t45 = (v4618 * v4569)
   t46 = (v4631 ^ v4629)
   t47 = (v4633 * v4629)
   t48 = (v4644 >> 0x3c)
   t49 = (v4653 >> 0x20)
   t50 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t51 = (v4662 ^ v4640)
   t52 = (v4669 * v4629)
   t53 = (v4676 ^ v4625)
   t54 = (v4687 ^ v4680)
   t55 = (v4698 ^ v4696)
   t56 = (v4700 * v4696)
   t57 = (v4711 >> 0x3c)
   t58 = (v4720 >> 0x20)
   t59 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t60 = (v4729 ^ v4707)
   t61 = (v4736 * v4696)
   t62 = (v4743 ^ v4625)
   t63 = (v4571 ^ v4754)
   t64 = (v4756 * v4754)
   t65 = (v4767 >> 0x3c)
   t66 = (v4776 >> 0x20)
   t67 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t68 = (v4792 ^ v4747)
   t69 = (v4794 | v4689)
   t70 = (v4785 ^ v4763)
   t71 = (v4821 * v4754)
   t72 = (v4828 ^ v4625)
   t73 = (v4875 ^ v4832)
   t74 = concat(0x0, ((v4889 == 1) ? 0x1 : 0x0))
   t75 = (v4884 | v4808)
   t76 = concat(0x0, ((v4916 == 0) ? 0x1 : 0x0))
   t77 = zext<?>(v4943)
   t78 = (v4944 | v4862)
   t79 = (v4969 * v4845)
   t80 = (v5017 + v4611)
   t81 = (v5373 - v5365)
   t82 = (v5423 + v5375)
   t83 = (v5616 - v5608)
   t84 = (v5807 - v5608)
   t85 = (v5814 - v5639)
   t86 = (v5834 ^ v5830)
   t87 = (v5836 * v5830)
   t88 = (v5847 >> 0x3c)
   t89 = (v5856 >> 0x20)
   t90 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t91 = (v5872 + v5822)
   t92 = (v5899 - v5608)
   t93 = (v5901 - v5886)
   t94 = (v5865 ^ v5843)
   t95 = (v5917 * v5830)
   t96 = (v5930 ^ v5928)
   t97 = (v5934 * v5928)
   t98 = (v5945 >> 0x3c)
   t99 = (v5954 >> 0x20)
  t100 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
  t101 = (v5963 ^ v5941)
  t102 = (v5970 * v5928)
  t103 = (v5924 ^ v5977)
  t104 = (v5990 ^ v5988)
  t105 = (v5992 * v5988)
  t106 = (v6003 >> 0x3c)
  t107 = (v6012 >> 0x20)
  t108 = (v6014 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
  t109 = (v6028 ^ v5981)
  t110 = (v6021 ^ v5999)
  t111 = (v6037 * v5988)
  t112 = (v6044 ^ v5977)
  t113 = (v6055 ^ v6048)
  t114 = (v6057 | v6030)
  t115 = (v6073 ^ v6071)
  t116 = (v6075 * v6071)
  t117 = (v6086 >> 0x3c)
  t118 = (v6095 >> 0x20)
  t119 = (v6097 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
  t120 = (v6104 ^ v6082)
  t121 = (v6111 * v6071)
  t122 = (v6118 ^ v5977)
  t123 = (v6129 ^ v6122)
  t124 = (v6131 | v6064)
  t125 = concat(0x0, ((v6173 == 1) ? 0x1 : 0x0))
  t126 = (v5932 ^ v6186)
  t127 = (v6188 * v6186)
  t128 = (v6199 >> 0x3c)
  t129 = (v6208 >> 0x20)
  t130 = (v6210 >> (zext<64>(extract<7:0>(v6201)) & 0x3f))
  t131 = (v6217 ^ v6195)
  t132 = (v6224 * v6186)
  t133 = (v6231 ^ v5977)
  t134 = (v6235 - v5608)
  t135 = (v6253 - v5639)
  t136 = (v6285 + v6277)
  t137 = (v6295 + v5013)
  t138 = (v6311 + v5886)
  t139 = (v6335 + v6327)
  t140 = (v6424 - v6426)
  t141 = (v6499 + v6426)
  t142 = zext<?>(v6561)
  t143 = zext<?>(v6564)
  t144 = zext<?>(v6572)
  t145 = zext<?>(v6583)
  t146 = zext<?>(v6588)
  t147 = zext<?>(v6596)
  t148 = zext<?>(v6605)
  t149 = zext<?>(v6614)
  t150 = zext<?>(v6623)
  t151 = (v6631 >> 0x17)
  t152 = (v6640 >> 0x16)
  t153 = zext<?>(v6649)
  t154 = concat(0x0, ((v6666 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6691)
  t157 = zext<?>(v6702)
  t158 = zext<?>(v6713)
  t159 = zext<?>(v6721)
  t160 = zext<?>(v6730)
  t161 = zext<?>(v6739)
  t162 = (v6731 << 0x17)
  t163 = (v6624 | v6747)
  t164 = (v6761 >> 0x2e)
  t165 = (v6770 >> 0x2d)
  t166 = zext<?>(v6779)
  t167 = concat(0x0, ((v6799 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6803)
  t169 = concat(0x0, ((v6822 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6830)
  t171 = zext<?>(v6838)
  t172 = zext<?>(v6847)
  t173 = concat(0x0, ((v6868 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6872)
  t175 = concat(0x0, (((~(v6889) & ~(v6893)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6897)
  t177 = zext<?>(v6905)
  t178 = zext<?>(v6914)
  t179 = zext<?>(v6923)
  t180 = (v6754 & v6932)
  t181 = zext<?>(v6941)
  t182 = (v6942 << 0x2e)
  t183 = (v6934 | v6950)
  t184 = (v6982 | v6964)
  t185 = (v7002 - v6957)
  t186 = (v6984 * v7004)
  t187 = (v7016 - v6957)
  t188 = (v6957 + v7012)
  t189 = (v7018 - v7012)
  t190 = (v7004 - v7012)
  t191 = (v7026 + v7052)
  t192 = (v7042 - v7052)
  t193 = (v7457 - v7459)
  t194 = (v7469 + v7459)
  t195 = (v7459 - v7450)
  t196 = (v7500 * v6984)
  t197 = (v7517 - v7502)
  t198 = (v7533 + v7525)
  t199 = (v7492 - v7502)
  t200 = (v7502 + v7450)
  t201 = (v7551 + v7559)
  t202 = (v7543 - v7559)
  t203 = (v7611 - v7604)
  t204 = (v7621 + v7613)
  t205 = (v7633 + v7641)
  t206 = (v7687 | v6492)
  t207 = (v7696 - v7450)
  t208 = (v7698 * v7689)
  t209 = (v7706 + v7450)
  t210 = concat(0x0, ((v7767 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7773)
  t212 = (v7781 * v7794)
  t213 = (v7750 - v7796)
  t214 = (v7813 + v7821)
  t215 = concat(extract<63:8>(v8656), 0x0)
  t216 = concat(extract<63:8>(v8656), 0x2f)
  t217 = (v7790 - v8695)
  t218 = (v8697 - v8705)
  t219 = (v8707 + v8688)
  t220 = concat(extract<63:8>(v8656), 0x62)
  t221 = (v8715 + v8733)
  t222 = (v8754 - v8695)
  t223 = (v8756 - v8750)
  t224 = (v8778 + v7733)
  t225 = (v8780 + v8695)
  t226 = (v8788 + v8750)
  t227 = (v8806 + v8804)
  t228 = (v8969 + v6235)
  t229 = (v9022 * v9024)
  t230 = (v9039 * v9024)
  t231 = (v9045 + v9041)
  t232 = (v9041 - v9055)
  t233 = (v9067 + v9059)
  t234 = (v9026 + v8983)
  t235 = (v9081 + v9055)
  t236 = (v9105 + v9097)
  t237 = (v9107 + v8552)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2247)
  t295 = extract<55:48>(v2247)
  t296 = extract<47:40>(v2247)
  t297 = extract<39:32>(v2247)
  t298 = extract<31:24>(v2247)
  t299 = extract<23:16>(v2247)
  t300 = extract<15:8>(v2247)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2805)
  t323 = extract<55:48>(v2805)
  t324 = extract<47:40>(v2805)
  t325 = extract<39:32>(v2805)
  t326 = extract<31:24>(v2805)
  t327 = extract<23:16>(v2805)
  t328 = extract<15:8>(v2805)
  t329 = extract<63:56>(v2949)
  t330 = extract<55:48>(v2949)
  t331 = extract<47:40>(v2949)
  t332 = extract<39:32>(v2949)
  t333 = extract<31:24>(v2949)
  t334 = extract<23:16>(v2949)
  t335 = extract<15:8>(v2949)
  t336 = extract<63:56>(v2968)
  t337 = extract<55:48>(v2968)
  t338 = extract<47:40>(v2968)
  t339 = extract<39:32>(v2968)
  t340 = extract<31:24>(v2968)
  t341 = extract<23:16>(v2968)
  t342 = extract<15:8>(v2968)
  t343 = extract<63:56>(v2987)
  t344 = extract<55:48>(v2987)
  t345 = extract<47:40>(v2987)
  t346 = extract<39:32>(v2987)
  t347 = extract<31:24>(v2987)
  t348 = extract<23:16>(v2987)
  t349 = extract<15:8>(v2987)
  t350 = extract<63:56>(v3000)
  t351 = extract<55:48>(v3000)
  t352 = extract<47:40>(v3000)
  t353 = extract<39:32>(v3000)
  t354 = extract<31:24>(v3000)
  t355 = extract<23:16>(v3000)
  t356 = extract<15:8>(v3000)
  t357 = extract<63:56>(v3015)
  t358 = extract<55:48>(v3015)
  t359 = extract<47:40>(v3015)
  t360 = extract<39:32>(v3015)
  t361 = extract<31:24>(v3015)
  t362 = extract<23:16>(v3015)
  t363 = extract<15:8>(v3015)
  t364 = extract<63:56>(v3028)
  t365 = extract<55:48>(v3028)
  t366 = extract<47:40>(v3028)
  t367 = extract<39:32>(v3028)
  t368 = extract<31:24>(v3028)
  t369 = extract<23:16>(v3028)
  t370 = extract<15:8>(v3028)
  t371 = extract<63:56>(v3043)
  t372 = extract<55:48>(v3043)
  t373 = extract<47:40>(v3043)
  t374 = extract<39:32>(v3043)
  t375 = extract<31:24>(v3043)
  t376 = extract<23:16>(v3043)
  t377 = extract<15:8>(v3043)
  t378 = extract<63:56>(v3071)
  t379 = extract<55:48>(v3071)
  t380 = extract<47:40>(v3071)
  t381 = extract<39:32>(v3071)
  t382 = extract<31:24>(v3071)
  t383 = extract<23:16>(v3071)
  t384 = extract<15:8>(v3071)
  t385 = extract<63:56>(v3013)
  t386 = extract<55:48>(v3013)
  t387 = extract<47:40>(v3013)
  t388 = extract<39:32>(v3013)
  t389 = extract<31:24>(v3013)
  t390 = extract<23:16>(v3013)
  t391 = extract<15:8>(v3013)
  t392 = extract<63:56>(v3056)
  t393 = extract<55:48>(v3056)
  t394 = extract<47:40>(v3056)
  t395 = extract<39:32>(v3056)
  t396 = extract<31:24>(v3056)
  t397 = extract<23:16>(v3056)
  t398 = extract<15:8>(v3056)
  t399 = extract<63:56>(v3396)
  t400 = extract<55:48>(v3396)
  t401 = extract<47:40>(v3396)
  t402 = extract<39:32>(v3396)
  t403 = extract<31:24>(v3396)
  t404 = extract<23:16>(v3396)
  t405 = extract<15:8>(v3396)
  t406 = extract<63:56>(v3460)
  t407 = extract<55:48>(v3460)
  t408 = extract<47:40>(v3460)
  t409 = extract<39:32>(v3460)
  t410 = extract<31:24>(v3460)
  t411 = extract<23:16>(v3460)
  t412 = extract<15:8>(v3460)
  t413 = extract<31:0>(v3691)
  t414 = (v3693 & 0x7fffff)
  t415 = extract<31:0>((0x2b8 + v3691))
  t416 = (v3704 & 0x7fffff)
  t417 = extract<31:0>(v3717)
  t418 = (v3724 & 0x7fffff)
  t419 = (v3707 - v3696)
  t420 = (v3745 + zext<?>(v3739))
  t421 = (v3748 & 0x7fffff)
  t422 = (v3773 - v3727)
  t423 = extract<31:0>(v3785)
  t424 = (v3800 + zext<?>(v3794))
  t425 = extract<31:0>((v3783 + v4178))
  t426 = (v4180 & 0x7fffff)
  t427 = (v4185 - 0x98)
  t428 = (extract<31:0>(v3717) + extract<31:0>(v4208))
  t429 = (v4210 & 0x7fffff)
  t430 = (extract<31:0>(v4249) & extract<31:0>(v4208))
  t431 = (v4251 + extract<31:0>(v3785))
  t432 = extract<63:56>(v4801)
  t433 = extract<55:48>(v4801)
  t434 = extract<47:40>(v4801)
  t435 = extract<39:32>(v4801)
  t436 = extract<31:24>(v4801)
  t437 = extract<23:16>(v4801)
  t438 = extract<15:8>(v4801)
  t439 = (extract<31:0>(v4918) & 0x1)
  t440 = extract<63:56>(v4944)
  t441 = extract<55:48>(v4944)
  t442 = extract<47:40>(v4944)
  t443 = extract<39:32>(v4944)
  t444 = extract<31:24>(v4943)
  t445 = extract<23:16>(v4943)
  t446 = extract<15:8>(v4943)
  t447 = extract<63:56>(v5013)
  t448 = extract<55:48>(v5013)
  t449 = extract<47:40>(v5013)
  t450 = extract<39:32>(v5013)
  t451 = extract<31:24>(v5013)
  t452 = extract<23:16>(v5013)
  t453 = extract<15:8>(v5013)
  t454 = extract<63:56>(v5886)
  t455 = extract<55:48>(v5886)
  t456 = extract<47:40>(v5886)
  t457 = extract<39:32>(v5886)
  t458 = extract<31:24>(v5886)
  t459 = extract<23:16>(v5886)
  t460 = extract<15:8>(v5886)
  t461 = extract<63:56>(v6235)
  t462 = extract<55:48>(v6235)
  t463 = extract<47:40>(v6235)
  t464 = extract<39:32>(v6235)
  t465 = extract<31:24>(v6235)
  t466 = extract<23:16>(v6235)
  t467 = extract<15:8>(v6235)
  t468 = extract<63:56>(v6362)
  t469 = extract<55:48>(v6362)
  t470 = extract<47:40>(v6362)
  t471 = extract<39:32>(v6362)
  t472 = extract<31:24>(v6362)
  t473 = extract<23:16>(v6362)
  t474 = extract<15:8>(v6362)
  t475 = extract<63:56>(v6503)
  t476 = extract<55:48>(v6503)
  t477 = extract<47:40>(v6503)
  t478 = extract<39:32>(v6503)
  t479 = extract<31:24>(v6503)
  t480 = extract<23:16>(v6503)
  t481 = extract<15:8>(v6503)
  t482 = extract<31:0>(v6426)
  t483 = (v6561 & 0x28ec02)
  t484 = (v6564 + v6564)
  t485 = extract<31:0>((v6426 + v6581))
  t486 = (v6583 & 0x7fffff)
  t487 = -(v6572)
  t488 = (v6596 + extract<31:0>(v6426))
  t489 = (v6605 + 0x68ec02)
  t490 = (v6614 & 0x7fffff)
  t491 = (extract<31:0>(v6642) & 0x54cf2d)
  t492 = (v6588 - 0x68ec02)
  t493 = (v6623 - v6588)
  t494 = (extract<31:0>(v6633) + extract<31:0>(v6672))
  t495 = (0x6a6796 + v6691)
  t496 = (v6702 & 0x7fffff)
  t497 = (v6702 - v6649)
  t498 = (v6721 - extract<31:0>(v6689))
  t499 = (0x7fffff & v6730)
  t500 = (extract<31:0>(v6772) & 0x209f9)
  t501 = (v6691 & 0x7fffff)
  t502 = (extract<31:0>(v6801) & extract<31:0>(v6672))
  t503 = (v6713 - 0x6a6796)
  t504 = (extract<31:0>(v6828) | v6803)
  t505 = (v6649 + extract<31:0>(v6689))
  t506 = -(v6838)
  t507 = (v6847 & 0x7fffff)
  t508 = (extract<31:0>(v6870) & extract<31:0>(v6689))
  t509 = (v6739 - v6713)
  t510 = (extract<31:0>(v6895) | v6872)
  t511 = (v6897 + v6779)
  t512 = (v6830 + extract<31:0>(v6763))
  t513 = (v6914 - v6905)
  t514 = (v6923 + 0x304fc)
  t515 = extract<63:56>(v6984)
  t516 = extract<55:48>(v6984)
  t517 = extract<47:40>(v6984)
  t518 = extract<39:32>(v6984)
  t519 = extract<31:24>(v6984)
  t520 = extract<23:16>(v6984)
  t521 = extract<15:8>(v6984)
  t522 = extract<63:56>(v7096)
  t523 = extract<55:48>(v7096)
  t524 = extract<47:40>(v7096)
  t525 = extract<39:32>(v7096)
  t526 = extract<31:24>(v7096)
  t527 = extract<23:16>(v7096)
  t528 = extract<15:8>(v7096)
  t529 = extract<63:56>(v7473)
  t530 = extract<55:48>(v7473)
  t531 = extract<47:40>(v7473)
  t532 = extract<39:32>(v7473)
  t533 = extract<31:24>(v7473)
  t534 = extract<23:16>(v7473)
  t535 = extract<15:8>(v7473)
  t536 = extract<63:56>(v7583)
  t537 = extract<55:48>(v7583)
  t538 = extract<47:40>(v7583)
  t539 = extract<39:32>(v7583)
  t540 = extract<31:24>(v7583)
  t541 = extract<23:16>(v7583)
  t542 = extract<15:8>(v7583)
  t543 = extract<63:56>(v7645)
  t544 = extract<55:48>(v7645)
  t545 = extract<47:40>(v7645)
  t546 = extract<39:32>(v7645)
  t547 = extract<31:24>(v7645)
  t548 = extract<23:16>(v7645)
  t549 = extract<15:8>(v7645)
  t550 = extract<63:56>(v7710)
  t551 = extract<55:48>(v7710)
  t552 = extract<47:40>(v7710)
  t553 = extract<39:32>(v7710)
  t554 = extract<31:24>(v7710)
  t555 = extract<23:16>(v7710)
  t556 = extract<15:8>(v7710)
  t557 = (extract<31:0>(v7771) & extract<31:0>(v7769))
  t558 = extract<63:56>(v7796)
  t559 = extract<55:48>(v7796)
  t560 = extract<47:40>(v7796)
  t561 = extract<39:32>(v7796)
  t562 = extract<31:24>(v7796)
  t563 = extract<23:16>(v7796)
  t564 = extract<15:8>(v7796)
  t565 = extract<63:56>(v7829)
  t566 = extract<55:48>(v7829)
  t567 = extract<47:40>(v7829)
  t568 = extract<39:32>(v7829)
  t569 = extract<31:24>(v7829)
  t570 = extract<23:16>(v7829)
  t571 = extract<15:8>(v7829)
  t572 = extract<63:56>(v7850)
  t573 = extract<55:48>(v7850)
  t574 = extract<47:40>(v7850)
  t575 = extract<39:32>(v7850)
  t576 = extract<31:24>(v7850)
  t577 = extract<23:16>(v7850)
  t578 = extract<15:8>(v7850)
  t579 = extract<63:56>(v8552)
  t580 = extract<55:48>(v8552)
  t581 = extract<47:40>(v8552)
  t582 = extract<39:32>(v8552)
  t583 = extract<31:24>(v8552)
  t584 = extract<23:16>(v8552)
  t585 = extract<15:8>(v8552)
  t586 = extract<63:56>(v8565)
  t587 = extract<55:48>(v8565)
  t588 = extract<47:40>(v8565)
  t589 = extract<39:32>(v8565)
  t590 = extract<31:24>(v8565)
  t591 = extract<23:16>(v8565)
  t592 = extract<15:8>(v8565)
  t593 = extract<63:56>(v8591)
  t594 = extract<55:48>(v8591)
  t595 = extract<47:40>(v8591)
  t596 = extract<39:32>(v8591)
  t597 = extract<31:24>(v8591)
  t598 = extract<23:16>(v8591)
  t599 = extract<15:8>(v8591)
  t600 = extract<63:56>(v8604)
  t601 = extract<55:48>(v8604)
  t602 = extract<47:40>(v8604)
  t603 = extract<39:32>(v8604)
  t604 = extract<31:24>(v8604)
  t605 = extract<23:16>(v8604)
  t606 = extract<15:8>(v8604)
  t607 = extract<63:56>(v8617)
  t608 = extract<55:48>(v8617)
  t609 = extract<47:40>(v8617)
  t610 = extract<39:32>(v8617)
  t611 = extract<31:24>(v8617)
  t612 = extract<23:16>(v8617)
  t613 = extract<15:8>(v8617)
  t614 = extract<63:56>(v8643)
  t615 = extract<55:48>(v8643)
  t616 = extract<47:40>(v8643)
  t617 = extract<39:32>(v8643)
  t618 = extract<31:24>(v8643)
  t619 = extract<23:16>(v8643)
  t620 = extract<15:8>(v8643)
  t621 = extract<63:56>(v8656)
  t622 = extract<55:48>(v8656)
  t623 = extract<47:40>(v8656)
  t624 = extract<39:32>(v8656)
  t625 = extract<31:24>(v8656)
  t626 = extract<23:16>(v8656)
  t627 = extract<15:8>(v8656)
  t628 = extract<63:56>(v8816)
  t629 = extract<55:48>(v8816)
  t630 = extract<47:40>(v8816)
  t631 = extract<39:32>(v8816)
  t632 = extract<31:24>(v8816)
  t633 = extract<23:16>(v8816)
  t634 = extract<15:8>(v8816)
  t635 = extract<7:0>(v9205)
  t636 = (0x2 * extract<7:0>(v9205))
  t637 = (0x3 * extract<7:0>(v9205))
  t638 = (0x4 * extract<7:0>(v9205))
  t639 = (0x5 * extract<7:0>(v9205))
  t640 = (0x6 * extract<7:0>(v9205))
  t641 = (0x7 * extract<7:0>(v9205))
  t642 = (0x8 * extract<7:0>(v9205))
  t643 = (0x9 * extract<7:0>(v9205))
  t644 = (0xa * extract<7:0>(v9205))
  t645 = (0xb * extract<7:0>(v9205))
  t646 = (0xc * extract<7:0>(v9205))
  t647 = (0xd * extract<7:0>(v9205))
  t648 = (0xe * extract<7:0>(v9205))
  t649 = (0xf * extract<7:0>(v9205))
  t650 = (0x10 * extract<7:0>(v9205))
  t651 = (0x11 * extract<7:0>(v9205))
  t652 = (0x12 * extract<7:0>(v9205))
  t653 = (0x13 * extract<7:0>(v9205))
  t654 = (0x14 * extract<7:0>(v9205))
  t655 = (0x15 * extract<7:0>(v9205))
  t656 = (0x16 * extract<7:0>(v9205))
  t657 = (0x17 * extract<7:0>(v9205))
  t658 = (0x18 * extract<7:0>(v9205))
  t659 = (0x19 * extract<7:0>(v9205))
  t660 = (0x1a * extract<7:0>(v9205))
  t661 = (0x1b * extract<7:0>(v9205))
  t662 = (0x1c * extract<7:0>(v9205))
  t663 = (0x1d * extract<7:0>(v9205))
  t664 = (0x1e * extract<7:0>(v9205))
  t665 = (0x1f * extract<7:0>(v9205))
  t666 = (0x20 * extract<7:0>(v9205))
  t667 = (0x21 * extract<7:0>(v9205))
  t668 = (0x22 * extract<7:0>(v9205))
  t669 = (0x23 * extract<7:0>(v9205))
  t670 = (0x24 * extract<7:0>(v9205))
  t671 = (0x25 * extract<7:0>(v9205))
  t672 = (0x26 * extract<7:0>(v9205))
  t673 = (0x27 * extract<7:0>(v9205))
  t674 = (0x28 * extract<7:0>(v9205))
  t675 = (0x29 * extract<7:0>(v9205))
  t676 = (0x2a * extract<7:0>(v9205))
  t677 = (0x2b * extract<7:0>(v9205))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1817300ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807ab148: mov rbp, rsp
    rbp = v2770;

    // 0x1807ab152: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807ab15d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807ab166: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807ab172: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1807ab19b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1807ab1aa: mov rax, rcx
    rax = v2863;

    // 0x1807ab1ad: mov r8, rcx
    r8 = v2863;

    // 0x1807ab1b3: mov rcx, rax
    rcx = v2869;

    // 0x1807ab1c6: imul rdx, r15
    rdx = v2889;

    // 0x1807ab1ee: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1807ab1f3: add rdx, rcx
    rdx = v2947;

    // 0x1807ab1fd: add rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1807ab20c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1807ab218: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1807ab224: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1807ab22c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1807ab23b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x1807ab24f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1807ab25b: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x1807ab263: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1807ab26f: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x1807ab296: mov r10, rax
    r10 = v2869;

    // 0x1807ab2a9: imul r11, r15
    r11 = v3118;

    // 0x1807ab2ce: mov r10, rax
    r10 = v2869;

    // 0x1807ab2e1: imul r11, r15
    r11 = v3180;

    // 0x1807ab306: mov r9, rax
    r9 = v2869;

    // 0x1807ab319: imul r10, r15
    r10 = v3242;

    // 0x1807ab33e: mov rdi, rax
    rdi = v2869;

    // 0x1807ab351: imul r9, r15
    r9 = v3304;

    // 0x1807ab376: mov rdi, rax
    rdi = v2869;

    // 0x1807ab389: imul r9, r15
    r9 = v3366;

    // 0x1807ab39d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x1807ab3b2: mov rdi, rax
    rdi = v2869;

    // 0x1807ab3c5: imul r9, r15
    r9 = v3430;

    // 0x1807ab3d9: mov rcx, qword ptr [rbp - 8]
    rcx = v3071;

    // 0x1807ab3ee: mov rdx, rax
    rdx = v2869;

    // 0x1807ab401: imul rdi, r15
    rdi = v3494;

    // 0x1807ab467: imul rdx, r15
    rdx = v3565;

    // 0x1807ab483: mov r9, r8
    r9 = v2867;

    // 0x1807ab486: mov rdx, r8
    rdx = v2867;

    // 0x1807ab499: imul rdi, r15
    rdi = v3656;

    // 0x1807ab4b3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3000;

    // 0x1807ab4b7: mov ecx, esi
    rcx = t1;

    // 0x1807ab4b9: and ecx, ebx
    rcx = t2;

    // 0x1807ab4bb: lea eax, [rsi + 0x2b8]
    rax = t3;

    // 0x1807ab4c1: and eax, ebx
    rax = t4;

    // 0x1807ab4c3: mov rdx, rsi
    rdx = v3691;

    // 0x1807ab4c6: shr rdx, 0x17
    rdx = t5;

    // 0x1807ab4ca: mov edi, edx
    rdi = t6;

    // 0x1807ab4cc: and edi, ebx
    rdi = t7;

    // 0x1807ab4d6: mov ecx, edx
    rcx = t8;

    // 0x1807ab4d8: adc ecx, 0
    rcx = t9;

    // 0x1807ab4db: mov ebx, ecx
    rbx = t9;

    // 0x1807ab4dd: shl rcx, 0x17
    rcx = t10;

    // 0x1807ab4e1: or rax, rcx
    rax = t11;

    // 0x1807ab4e4: and ebx, r8d
    rbx = t12;

    // 0x1807ab4e7: mov r11, rsi
    r11 = v3691;

    // 0x1807ab4ea: mov r8, rsi
    r8 = v3691;

    // 0x1807ab4ed: shr r11, 0x2e
    r11 = t13;

    // 0x1807ab4f3: mov ecx, r11d
    rcx = t14;

    // 0x1807ab4f6: adc ecx, 0
    rcx = t15;

    // 0x1807ab4f9: shl rcx, 0x2e
    rcx = t16;

    // 0x1807ab507: and rax, rsi
    rax = t17;

    // 0x1807ab50a: or rax, rcx
    rax = t18;

    // 0x1807ab50d: mov rcx, r9
    rcx = v3642;

    // 0x1807ab510: sub rcx, rax
    rcx = t19;

    // 0x1807ab513: imul rcx, r15
    rcx = v3837;

    // 0x1807ab517: mov rax, qword ptr [rcx + rax]
    rax = v3583;

    // 0x1807ab525: mov r10, rax
    r10 = v3849;

    // 0x1807ab52f: mov rcx, r10
    rcx = v3862;

    // 0x1807ab536: mov r9, r10
    r9 = v3862;

    // 0x1807ab54a: mov r14, rax
    r14 = v3849;

    // 0x1807ab554: mov rcx, r14
    rcx = v3902;

    // 0x1807ab562: mov r12, r14
    r12 = v3902;

    // 0x1807ab58a: mov rsi, rcx
    rsi = v3973;

    // 0x1807ab59b: mov r10, rax
    r10 = v3849;

    // 0x1807ab5a5: mov rcx, r10
    rcx = v4004;

    // 0x1807ab5ac: mov rbx, r10
    rbx = v4004;

    // 0x1807ab5e3: mov r14, rax
    r14 = v3849;

    // 0x1807ab5ed: mov rcx, r14
    rcx = v4098;

    // 0x1807ab5f4: mov r12, r14
    r12 = v4098;

    // 0x1807ab61f: mov rsi, rcx
    rsi = v4158;

    // 0x1807ab62e: lea ecx, [r8 + rbx]
    rcx = t20;

    // 0x1807ab638: and ecx, r8d
    rcx = t21;

    // 0x1807ab640: setb r14b
    r14 = t22;

    // 0x1807ab644: add edx, r14d
    rdx = t23;

    // 0x1807ab647: mov rbx, rdx
    rbx = v4211;

    // 0x1807ab64a: shl rbx, 0x17
    rbx = t24;

    // 0x1807ab64e: or rcx, rbx
    rcx = t25;

    // 0x1807ab659: sete bl
    rbx = t26;

    // 0x1807ab65c: and ebx, r14d
    rbx = t27;

    // 0x1807ab65f: add ebx, r11d
    rbx = t28;

    // 0x1807ab66c: and rcx, rdx
    rcx = t29;

    // 0x1807ab676: sub rcx, rdx
    rcx = t30;

    // 0x1807ab679: shl rbx, 0x2e
    rbx = t31;

    // 0x1807ab67d: add rcx, rbx
    rcx = t32;

    // 0x1807ab684: add rcx, rbp
    rcx = v2782;

    // 0x1807ab698: mov r8, r15
    r8 = v2859;

    // 0x1807ab69b: imul r8, rbx
    r8 = v4324;

    // 0x1807ab6de: mov r12, qword ptr [rbp - 0x68]
    r12 = v3043;

    // 0x1807ab6e2: sub r12, rcx
    r12 = t33;

    // 0x1807ab6e5: add r12, rdx
    r12 = t34;

    // 0x1807ab6e8: sub r12, r8
    r12 = t35;

    // 0x1807ab6f5: add r14, r12
    r14 = t36;

    // 0x1807ab6f8: imul r14, rsi
    r14 = v4446;

    // 0x1807ab72b: mov rcx, rax
    rcx = v4513;

    // 0x1807ab732: mov r11, rax
    r11 = v4513;

    // 0x1807ab73c: sub rbx, r14
    rbx = t37;

    // 0x1807ab73f: add r8, r14
    r8 = t38;

    // 0x1807ab753: mov rax, qword ptr [rbp - 0x10]
    rax = v3000;

    // 0x1807ab757: mov r12, rax
    r12 = v4571;

    // 0x1807ab75a: xor r12, r14
    r12 = t39;

    // 0x1807ab75d: imul r12, r14
    r12 = t40;

    // 0x1807ab761: mov rcx, r12
    rcx = v4582;

    // 0x1807ab764: shr rcx, 0x3c
    rcx = t41;

    // 0x1807ab768: mov rdx, r12
    rdx = v4582;

    // 0x1807ab76b: shr rdx, 0x20
    rdx = t42;

    // 0x1807ab76f: shr rdx, cl
    rdx = t43;

    // 0x1807ab775: xor rdx, r12
    rdx = t44;

    // 0x1807ab778: imul rdx, r14
    rdx = t45;

    // 0x1807ab786: mov r14, rax
    r14 = v4571;

    // 0x1807ab789: xor r14, r9
    r14 = t46;

    // 0x1807ab78c: imul r14, r9
    r14 = t47;

    // 0x1807ab790: mov rcx, r14
    rcx = v4640;

    // 0x1807ab793: shr rcx, 0x3c
    rcx = t48;

    // 0x1807ab797: mov r12, r14
    r12 = v4640;

    // 0x1807ab79a: shr r12, 0x20
    r12 = t49;

    // 0x1807ab79e: shr r12, cl
    r12 = t50;

    // 0x1807ab7a1: xor r12, r14
    r12 = t51;

    // 0x1807ab7a4: imul r12, r9
    r12 = t52;

    // 0x1807ab7a8: xor r12, rdx
    r12 = t53;

    // 0x1807ab7b5: xor r9, r12
    r9 = t54;

    // 0x1807ab7c2: mov r13, rax
    r13 = v4571;

    // 0x1807ab7c5: xor r13, r12
    r13 = t55;

    // 0x1807ab7c8: imul r13, r12
    r13 = t56;

    // 0x1807ab7cc: mov rcx, r13
    rcx = v4707;

    // 0x1807ab7cf: shr rcx, 0x3c
    rcx = t57;

    // 0x1807ab7d3: mov r14, r13
    r14 = v4707;

    // 0x1807ab7d6: shr r14, 0x20
    r14 = t58;

    // 0x1807ab7da: shr r14, cl
    r14 = t59;

    // 0x1807ab7dd: xor r14, r13
    r14 = t60;

    // 0x1807ab7e0: imul r14, r12
    r14 = t61;

    // 0x1807ab7e4: xor r14, rdx
    r14 = t62;

    // 0x1807ab7f1: xor rax, r12
    rax = t63;

    // 0x1807ab7f4: imul rax, r12
    rax = t64;

    // 0x1807ab7f8: mov rcx, rax
    rcx = v4763;

    // 0x1807ab7fb: shr rcx, 0x3c
    rcx = t65;

    // 0x1807ab7ff: mov r13, rax
    r13 = v4763;

    // 0x1807ab802: shr r13, 0x20
    r13 = t66;

    // 0x1807ab806: shr r13, cl
    r13 = t67;

    // 0x1807ab813: xor rcx, r14
    rcx = t68;

    // 0x1807ab816: or rcx, r9
    rcx = t69;

    // 0x1807ab819: mov r9, rcx
    r9 = v4801;

    // 0x1807ab823: xor r13, rax
    r13 = t70;

    // 0x1807ab826: imul r13, r12
    r13 = t71;

    // 0x1807ab82a: xor r13, rdx
    r13 = t72;

    // 0x1807ab83e: mov rax, qword ptr [rbp - 0x30]
    rax = v2831;

    // 0x1807ab845: mov rcx, rax
    rcx = v4855;

    // 0x1807ab85b: xor rax, r13
    rax = t73;

    // 0x1807ab85e: sete dl
    rdx = t74;

    // 0x1807ab86a: or rax, r9
    rax = t75;

    // 0x1807ab86d: setne dl
    rdx = t76;

    // 0x1807ab87d: and edx, eax
    rdx = t77;

    // 0x1807ab883: or rdx, rcx
    rdx = t78;

    // 0x1807ab886: mov r9, rdx
    r9 = v4962;

    // 0x1807ab893: mov r10, qword ptr [rbp - 0x50]
    r10 = v3058;

    // 0x1807ab897: mov rdi, r10
    rdi = v4973;

    // 0x1807ab89a: xor rdi, rdx
    rdi = v4971;

    // 0x1807ab8a1: mov rcx, rdi
    rcx = v4984;

    // 0x1807ab8a8: mov rax, rdi
    rax = v4984;

    // 0x1807ab8b2: imul r9, r14
    r9 = t79;

    // 0x1807ab8b6: mov rsi, r9
    rsi = v5013;

    // 0x1807ab8ce: mov rdi, r10
    rdi = v4973;

    // 0x1807ab8d1: mov r9, r10
    r9 = v4973;

    // 0x1807ab8d4: xor rdi, rdx
    rdi = v5041;

    // 0x1807ab8db: mov rcx, rdi
    rcx = v5054;

    // 0x1807ab8e2: mov r10, rdi
    r10 = v5054;

    // 0x1807ab90d: mov r10, r9
    r10 = v5045;

    // 0x1807ab910: xor r10, rdi
    r10 = v5110;

    // 0x1807ab917: mov rcx, r10
    rcx = v5121;

    // 0x1807ab91e: mov r14, r10
    r14 = v5121;

    // 0x1807ab94f: mov r10, r9
    r10 = v5045;

    // 0x1807ab952: xor r10, rdi
    r10 = v5186;

    // 0x1807ab959: mov rcx, r10
    rcx = v5197;

    // 0x1807ab960: mov r14, r10
    r14 = v5197;

    // 0x1807ab98d: mov r10, rdx
    r10 = v5270;

    // 0x1807ab99a: mov rdi, r9
    rdi = v5045;

    // 0x1807ab99d: xor rdi, rdx
    rdi = v5274;

    // 0x1807ab9a4: mov rcx, rdi
    rcx = v5285;

    // 0x1807ab9ab: mov r14, rdi
    r14 = v5285;

    // 0x1807ab9bc: mov r9, r10
    r9 = v5316;

    // 0x1807ab9d7: add rsi, r11
    rsi = t80;

    // 0x1807ab9da: mov rax, r14
    rax = v5347;

    // 0x1807ab9dd: sub rax, rsi
    rax = t81;

    // 0x1807ab9ea: mov r10, r12
    r10 = v5268;

    // 0x1807ab9ed: xor r10, r8
    r10 = v5383;

    // 0x1807ab9f4: mov rcx, r10
    rcx = v5394;

    // 0x1807ab9fb: mov rdi, r10
    rdi = v5394;

    // 0x1807aba0f: add rbx, rax
    rbx = t82;

    // 0x1807aba23: mov r10, r12
    r10 = v5268;

    // 0x1807aba26: xor r10, r8
    r10 = v5444;

    // 0x1807aba2d: mov rcx, r10
    rcx = v5455;

    // 0x1807aba34: mov rax, r10
    rax = v5455;

    // 0x1807aba3b: shr rax, cl
    rax = v5470;

    // 0x1807aba52: mov r10, r12
    r10 = v5268;

    // 0x1807aba55: xor r10, r8
    r10 = v5502;

    // 0x1807aba5c: mov rcx, r10
    rcx = v5513;

    // 0x1807aba63: mov r14, r10
    r14 = v5513;

    // 0x1807aba91: mov r14, rbx
    r14 = v5425;

    // 0x1807aba9c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2831;

    // 0x1807abaa3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4385;

    // 0x1807abaaa: add rsi, r14
    rsi = v5365;

    // 0x1807abab7: sub r8, rsi
    r8 = t83;

    // 0x1807abac2: imul r8, r9
    r8 = v5618;

    // 0x1807abad7: mov r14, r12
    r14 = v5268;

    // 0x1807abade: xor r14, rdi
    r14 = v5652;

    // 0x1807abae5: mov rcx, r14
    rcx = v5674;

    // 0x1807abaec: mov r15, r14
    r15 = v5674;

    // 0x1807abb21: mov r14, r12
    r14 = v5268;

    // 0x1807abb24: xor r14, rbx
    r14 = v5747;

    // 0x1807abb2b: mov rcx, r14
    rcx = v5758;

    // 0x1807abb32: mov rdi, r14
    rdi = v5758;

    // 0x1807abb4d: sub rdi, rsi
    rdi = t84;

    // 0x1807abb50: sub rdi, r8
    rdi = t85;

    // 0x1807abb5d: mov r13, qword ptr [rbp - 0x10]
    r13 = v3000;

    // 0x1807abb61: mov r15, r13
    r15 = v5832;

    // 0x1807abb64: xor r15, rbx
    r15 = t86;

    // 0x1807abb67: imul r15, rbx
    r15 = t87;

    // 0x1807abb6b: mov rcx, r15
    rcx = v5843;

    // 0x1807abb6e: shr rcx, 0x3c
    rcx = t88;

    // 0x1807abb72: mov r14, r15
    r14 = v5843;

    // 0x1807abb75: shr r14, 0x20
    r14 = t89;

    // 0x1807abb79: shr r14, cl
    r14 = t90;

    // 0x1807abb86: add r10, rdi
    r10 = t91;

    // 0x1807abb8d: lea rax, [r8 + r10]
    rax = v5639;

    // 0x1807abb9f: sub rdx, rsi
    rdx = t92;

    // 0x1807abba2: sub rdx, rax
    rdx = t93;

    // 0x1807abba5: xor r14, r15
    r14 = t94;

    // 0x1807abba8: imul r14, rbx
    r14 = t95;

    // 0x1807abbb6: mov r12, r13
    r12 = v5832;

    // 0x1807abbb9: mov rdi, r13
    rdi = v5832;

    // 0x1807abbbc: xor r12, r15
    r12 = t96;

    // 0x1807abbbf: imul r12, r15
    r12 = t97;

    // 0x1807abbc3: mov rcx, r12
    rcx = v5941;

    // 0x1807abbc6: shr rcx, 0x3c
    rcx = t98;

    // 0x1807abbca: mov rbx, r12
    rbx = v5941;

    // 0x1807abbcd: shr rbx, 0x20
    rbx = t99;

    // 0x1807abbd1: shr rbx, cl
    rbx = t100;

    // 0x1807abbd4: xor rbx, r12
    rbx = t101;

    // 0x1807abbd7: imul rbx, r15
    rbx = t102;

    // 0x1807abbdb: xor r14, rbx
    r14 = t103;

    // 0x1807abbe8: mov r12, r13
    r12 = v5832;

    // 0x1807abbeb: xor r12, r15
    r12 = t104;

    // 0x1807abbee: imul r12, r15
    r12 = t105;

    // 0x1807abbf2: mov rcx, r12
    rcx = v5999;

    // 0x1807abbf5: shr rcx, 0x3c
    rcx = t106;

    // 0x1807abbf9: mov r13, r12
    r13 = v5999;

    // 0x1807abbfc: shr r13, 0x20
    r13 = t107;

    // 0x1807abc00: shr r13, cl
    r13 = t108;

    // 0x1807abc0d: xor rcx, r14
    rcx = t109;

    // 0x1807abc10: xor r13, r12
    r13 = t110;

    // 0x1807abc13: imul r13, r15
    r13 = t111;

    // 0x1807abc17: xor r13, rbx
    r13 = t112;

    // 0x1807abc24: xor r14, r13
    r14 = t113;

    // 0x1807abc27: or r14, rcx
    r14 = t114;

    // 0x1807abc34: mov r12, rdi
    r12 = v5932;

    // 0x1807abc37: xor r12, r15
    r12 = t115;

    // 0x1807abc3a: imul r12, r15
    r12 = t116;

    // 0x1807abc3e: mov rcx, r12
    rcx = v6082;

    // 0x1807abc41: shr rcx, 0x3c
    rcx = t117;

    // 0x1807abc45: mov r13, r12
    r13 = v6082;

    // 0x1807abc48: shr r13, 0x20
    r13 = t118;

    // 0x1807abc4c: shr r13, cl
    r13 = t119;

    // 0x1807abc4f: xor r13, r12
    r13 = t120;

    // 0x1807abc52: imul r13, r15
    r13 = t121;

    // 0x1807abc56: xor r13, rbx
    r13 = t122;

    // 0x1807abc63: xor rcx, r13
    rcx = t123;

    // 0x1807abc66: mov rax, qword ptr [rbp - 0x38]
    rax = v4475;

    // 0x1807abc6d: mov r12, qword ptr [rbp - 0x30]
    r12 = v2831;

    // 0x1807abc80: or rcx, r14
    rcx = t124;

    // 0x1807abc89: sete r13b
    r13 = t125;

    // 0x1807abc9a: xor rdi, r14
    rdi = t126;

    // 0x1807abc9d: imul rdi, r14
    rdi = t127;

    // 0x1807abca1: mov rcx, rdi
    rcx = v6195;

    // 0x1807abca4: shr rcx, 0x3c
    rcx = t128;

    // 0x1807abca8: mov r15, rdi
    r15 = v6195;

    // 0x1807abcab: shr r15, 0x20
    r15 = t129;

    // 0x1807abcaf: shr r15, cl
    r15 = t130;

    // 0x1807abcb2: xor r15, rdi
    r15 = t131;

    // 0x1807abcb5: imul r15, r14
    r15 = t132;

    // 0x1807abcb9: xor r15, rbx
    r15 = t133;

    // 0x1807abcc3: sub r15, rsi
    r15 = t134;

    // 0x1807abcc6: sub r15, r8
    r15 = t135;

    // 0x1807abcc9: sub r15, r10
    r15 = v6261;

    // 0x1807abccc: sub r15, rdx
    r15 = v6269;

    // 0x1807abcd9: add r8, r15
    r8 = t136;

    // 0x1807abce3: add r11, qword ptr [rbp - 0x80]
    r11 = t137;

    // 0x1807abce7: add r11, qword ptr [rbp - 0x78]
    r11 = v6303;

    // 0x1807abceb: add r11, qword ptr [rbp - 0x70]
    r11 = t138;

    // 0x1807abcef: add r11, rdx
    r11 = v6319;

    // 0x1807abcfc: add rax, r11
    rax = t139;

    // 0x1807abcff: mov rdi, r13
    rdi = v6179;

    // 0x1807abd0d: add rax, r8
    rax = v6337;

    // 0x1807abd21: or r13, qword ptr [rbp - 0x40]
    r13 = v4355;

    // 0x1807abd33: mov rsi, rax
    rsi = v6403;

    // 0x1807abd3a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x1807abd3e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2987;

    // 0x1807abd45: sub rcx, r12
    rcx = t140;

    // 0x1807abd48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6151;

    // 0x1807abd4c: or rdx, rdi
    rdx = v6345;

    // 0x1807abd53: mov rax, qword ptr [rbp - 0x20]
    rax = v5626;

    // 0x1807abd5e: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5316;

    // 0x1807abd65: or rax, r14
    rax = v6458;

    // 0x1807abd68: or rax, rdx
    rax = v6467;

    // 0x1807abd72: or rax, r9
    rax = v6474;

    // 0x1807abd75: imul rcx, rax
    rcx = v6428;

    // 0x1807abd79: add rcx, r12
    rcx = t141;

    // 0x1807abd80: or r13, rdx
    r13 = v6438;

    // 0x1807abd83: or r13, r9
    r13 = v5789;

    // 0x1807abd86: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2949;

    // 0x1807abd91: add rcx, rsi
    rcx = v6411;

    // 0x1807abd9b: mov ecx, r12d
    rcx = t142;

    // 0x1807abd9e: and ecx, 0x28ec02
    rcx = t143;

    // 0x1807abda4: add ecx, ecx
    rcx = t144;

    // 0x1807abdab: lea ebx, [r12 + rdi]
    rbx = t145;

    // 0x1807abdb4: and ebx, edx
    rbx = t146;

    // 0x1807abdb6: neg ecx
    rcx = t147;

    // 0x1807abdb8: add ecx, r12d
    rcx = t148;

    // 0x1807abdbb: add ecx, 0x68ec02
    rcx = t149;

    // 0x1807abdc1: and ecx, edx
    rcx = t150;

    // 0x1807abdc3: mov r8, r12
    r8 = v6426;

    // 0x1807abdc6: shr r8, 0x17
    r8 = t151;

    // 0x1807abdca: mov rsi, r12
    rsi = v6426;

    // 0x1807abdcd: shr rsi, 0x16
    rsi = t152;

    // 0x1807abdd1: and esi, 0x54cf2d
    rsi = t153;

    // 0x1807abddc: setb r9b
    r9 = t154;

    // 0x1807abde4: seta dil
    rdi = t155;

    // 0x1807abde8: add r8d, r9d
    r8 = t156;

    // 0x1807abdf1: add r10d, r8d
    r10 = t157;

    // 0x1807abdf4: mov ebx, r10d
    rbx = t157;

    // 0x1807abdf7: and ebx, edx
    rbx = t158;

    // 0x1807abdf9: sub r10d, esi
    r10 = t159;

    // 0x1807abdfc: sub r10d, edi
    r10 = t160;

    // 0x1807abdff: and edx, r10d
    rdx = t161;

    // 0x1807abe02: shl r10, 0x17
    r10 = t162;

    // 0x1807abe06: or rcx, r10
    rcx = t163;

    // 0x1807abe09: mov r10, r12
    r10 = v6426;

    // 0x1807abe0c: shr r10, 0x2e
    r10 = t164;

    // 0x1807abe10: mov r11, r12
    r11 = v6426;

    // 0x1807abe13: shr r11, 0x2d
    r11 = t165;

    // 0x1807abe17: and r11d, 0x209f9
    r11 = t166;

    // 0x1807abe28: sete r15b
    r15 = t167;

    // 0x1807abe2c: and r15d, r9d
    r15 = t168;

    // 0x1807abe3b: setb r8b
    r8 = t169;

    // 0x1807abe3f: or r8d, r15d
    r8 = t170;

    // 0x1807abe42: add esi, edi
    rsi = t171;

    // 0x1807abe44: neg esi
    rsi = t172;

    // 0x1807abe4f: sete r9b
    r9 = t173;

    // 0x1807abe53: and r9d, edi
    r9 = t174;

    // 0x1807abe5a: seta sil
    rsi = t175;

    // 0x1807abe5e: or esi, r9d
    rsi = t176;

    // 0x1807abe61: add esi, r11d
    rsi = t177;

    // 0x1807abe64: add r8d, r10d
    r8 = t178;

    // 0x1807abe67: sub r8d, esi
    r8 = t179;

    // 0x1807abe74: and rcx, rdx
    rcx = t180;

    // 0x1807abe77: add r8d, 0x304fc
    r8 = t181;

    // 0x1807abe7e: shl r8, 0x2e
    r8 = t182;

    // 0x1807abe82: or rcx, r8
    rcx = t183;

    // 0x1807abe85: or r14, qword ptr [rbp - 0xa8]
    r14 = v4855;

    // 0x1807abe90: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4944;

    // 0x1807abe94: or rsi, r14
    rsi = t184;

    // 0x1807abe9b: mov r8, r12
    r8 = v6426;

    // 0x1807abe9e: sub r8, rcx
    r8 = t185;

    // 0x1807abea1: imul rsi, r8
    rsi = t186;

    // 0x1807abea5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3028;

    // 0x1807abea9: sub rdi, rcx
    rdi = t187;

    // 0x1807abeac: add rcx, rsi
    rcx = t188;

    // 0x1807abeaf: sub rdi, rsi
    rdi = t189;

    // 0x1807abeb2: sub r8, rsi
    r8 = t190;

    // 0x1807abeb5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5626;

    // 0x1807abeb9: imul rdi, rdx
    rdi = v7034;

    // 0x1807abebd: add rcx, rdi
    rcx = t191;

    // 0x1807abec0: sub r8, rdi
    r8 = t192;

    // 0x1807abec3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6438;

    // 0x1807abec7: or rsi, qword ptr [rbp - 0xd0]
    rsi = v5789;

    // 0x1807abed6: add r8, rcx
    r8 = v7056;

    // 0x1807abee5: mov r12, qword ptr [rbp - 8]
    r12 = v5268;

    // 0x1807abf00: mov rdi, r12
    rdi = v7117;

    // 0x1807abf13: mov r15, r12
    r15 = v7117;

    // 0x1807abf8a: mov rdi, rcx
    rdi = v7372;

    // 0x1807abf91: or rsi, rdi
    rsi = v7251;

    // 0x1807abfba: or rcx, rdi
    rcx = v7436;

    // 0x1807abfbd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3043;

    // 0x1807abfc1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3000;

    // 0x1807abfc5: sub rsi, r10
    rsi = t193;

    // 0x1807abfc8: imul rsi, rax
    rsi = v7461;

    // 0x1807abfcc: add rsi, r10
    rsi = t194;

    // 0x1807abfd3: sub r10, rcx
    r10 = t195;

    // 0x1807abfd6: mov rsi, r10
    rsi = v7492;

    // 0x1807abfd9: imul rsi, qword ptr [rbp - 0x40]
    rsi = t196;

    // 0x1807abfe8: mov r9, qword ptr [rbp - 0x30]
    r9 = v2831;

    // 0x1807abff2: sub rdi, rsi
    rdi = t197;

    // 0x1807abfff: add r8, rdi
    r8 = t198;

    // 0x1807ac002: sub r10, rsi
    r10 = t199;

    // 0x1807ac005: add rsi, rcx
    rsi = t200;

    // 0x1807ac008: imul r8, rdx
    r8 = v7535;

    // 0x1807ac00c: add rsi, r8
    rsi = t201;

    // 0x1807ac00f: sub r10, r8
    r10 = t202;

    // 0x1807ac017: add r10, rsi
    r10 = v7563;

    // 0x1807ac02b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3015;

    // 0x1807ac032: sub r8, rsi
    r8 = t203;

    // 0x1807ac03f: add rdi, r8
    rdi = t204;

    // 0x1807ac04f: imul rdi, rax
    rdi = v7623;

    // 0x1807ac053: add rdx, rdi
    rdx = t205;

    // 0x1807ac065: add r13, qword ptr [rbp - 0x78]
    r13 = v6403;

    // 0x1807ac070: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4944;

    // 0x1807ac074: or rdx, rax
    rdx = t206;

    // 0x1807ac077: mov rax, qword ptr [rbp - 0x58]
    rax = v3028;

    // 0x1807ac07b: sub rax, rcx
    rax = t207;

    // 0x1807ac07e: imul rax, rdx
    rax = t208;

    // 0x1807ac082: add rax, rcx
    rax = t209;

    // 0x1807ac093: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2861;

    // 0x1807ac0ba: sete cl
    rcx = t210;

    // 0x1807ac0bd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4891;

    // 0x1807ac0c4: and esi, ecx
    rsi = t211;

    // 0x1807ac0c6: or esi, dword ptr [rbp - 0x88]
    rsi = t211;

    // 0x1807ac0da: mov r11, qword ptr [rbp - 8]
    r11 = v5268;

    // 0x1807ac0de: lea rdx, [r12 + r11]
    rdx = v7790;

    // 0x1807ac0e2: imul rsi, rdx
    rsi = t212;

    // 0x1807ac0ed: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3058;

    // 0x1807ac0f1: add rdx, rcx
    rdx = v7788;

    // 0x1807ac0f4: sub rax, rsi
    rax = t213;

    // 0x1807ac0f7: add rdx, rax
    rdx = t214;

    // 0x1807ac0fe: mov rax, qword ptr [rbp - 0x28]
    rax = v6964;

    // 0x1807ac102: imul rax, rdx
    rax = v7829;

    // 0x1807ac130: mov r15, r11
    r15 = v7792;

    // 0x1807ac175: mov rsi, rax
    rsi = v8028;

    // 0x1807ac19b: mov r9, rdx
    r9 = v8090;

    // 0x1807ac1ba: mov r8, rdi
    r8 = v8126;

    // 0x1807ac20f: mov rax, rcx
    rax = v8156;

    // 0x1807ac233: mov rdi, qword ptr [rbp - 8]
    rdi = v5268;

    // 0x1807ac237: mov rdx, rdi
    rdx = v8300;

    // 0x1807ac2ce: mov r9, qword ptr [rbp - 0x108]
    r9 = v2673;

    // 0x1807ac2d5: mov r10, qword ptr [rbp - 0x80]
    r10 = v6362;

    // 0x1807ac2dc: mov rax, qword ptr [rbp - 0x60]
    rax = v6503;

    // 0x1807ac2e4: mov rax, qword ptr [rbp - 0xc0]
    rax = v6542;

    // 0x1807ac2ef: mov rax, qword ptr [rbp - 0xb8]
    rax = v7096;

    // 0x1807ac2fa: mov rax, qword ptr [rbp - 0x70]
    rax = v7583;

    // 0x1807ac305: mov rax, qword ptr [rbp - 0x98]
    rax = v7645;

    // 0x1807ac313: mov rax, qword ptr [rbp - 0xa0]
    rax = v7668;

    // 0x1807ac321: mov rax, qword ptr [rbp - 0x58]
    rax = v7710;

    // 0x1807ac32c: mov rax, qword ptr [rbp - 0x68]
    rax = v7473;

    // 0x1807ac337: setb al
    rax = t215;

    // 0x1807ac33a: or al, r13b
    rax = t215;

    // 0x1807ac33d: add al, cl
    rax = t216;

    // 0x1807ac34c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7850;

    // 0x1807ac350: sub r12, rdx
    r12 = t217;

    // 0x1807ac353: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7796;

    // 0x1807ac35a: sub r12, rsi
    r12 = t218;

    // 0x1807ac35d: add r12, rcx
    r12 = t219;

    // 0x1807ac360: add al, 0x33
    rax = t220;

    // 0x1807ac369: add r12, rax
    r12 = t221;

    // 0x1807ac36c: mov r8, qword ptr [rbp - 0x20]
    r8 = v5626;

    // 0x1807ac370: imul r12, r8
    r12 = v8740;

    // 0x1807ac374: mov rax, qword ptr [rbp - 0x50]
    rax = v7829;

    // 0x1807ac378: sub rax, rdx
    rax = t222;

    // 0x1807ac37b: sub rax, r12
    rax = t223;

    // 0x1807ac383: mov rcx, rax
    rcx = v8772;

    // 0x1807ac386: mov rax, rsi
    rax = v8705;

    // 0x1807ac389: add rax, qword ptr [rbp - 0x10]
    rax = t224;

    // 0x1807ac38d: add rax, rdx
    rax = t225;

    // 0x1807ac390: add rax, r12
    rax = t226;

    // 0x1807ac393: mov rdx, rax
    rdx = v8796;

    // 0x1807ac3a0: add rax, rdx
    rax = t227;

    // 0x1807ac3a3: add rax, rcx
    rax = v8808;

    // 0x1807ac3b7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4855;

    // 0x1807ac3be: imul rax, rdx
    rax = v8835;

    // 0x1807ac3cc: imul rcx, rdx
    rcx = v8843;

    // 0x1807ac3fd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x1807ac404: sub rsi, rdx
    rsi = v8880;

    // 0x1807ac41a: mov rsi, rdi
    rsi = v8888;

    // 0x1807ac41d: add rax, rdx
    rax = v8916;

    // 0x1807ac42d: mov r11, qword ptr [rbp - 0x18]
    r11 = v6438;

    // 0x1807ac435: add rdx, rcx
    rdx = v8936;

    // 0x1807ac449: add rax, qword ptr [rbp - 0xf0]
    rax = t228;

    // 0x1807ac458: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2818;

    // 0x1807ac46f: add rcx, rax
    rcx = v8995;

    // 0x1807ac483: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6984;

    // 0x1807ac487: imul rax, rdx
    rax = t229;

    // 0x1807ac48b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5789;

    // 0x1807ac492: or rsi, r8
    rsi = v8748;

    // 0x1807ac49f: imul rcx, rdx
    rcx = t230;

    // 0x1807ac4ad: add rdx, rcx
    rdx = t231;

    // 0x1807ac4b0: imul rdx, rsi
    rdx = v9047;

    // 0x1807ac4b4: sub rcx, rdx
    rcx = t232;

    // 0x1807ac4c1: add rsi, rcx
    rsi = t233;

    // 0x1807ac4c8: add rax, rdi
    rax = t234;

    // 0x1807ac4cb: add rax, rdx
    rax = t235;

    // 0x1807ac4ce: add rax, rsi
    rax = v9089;

    // 0x1807ac4db: add rcx, rax
    rcx = t236;

    // 0x1807ac4de: add rcx, r10
    rcx = t237;

    // 0x1807ac4e1: mov r12, r9
    r12 = v8550;

    // 0x1807ac4eb: pop rbp
    rbp = v2057;

    // 0x1803e7668: mov rsp, r12
    rsp = v9123;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8565;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8578;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8591;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8604;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8617;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8630;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8643;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8656;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8816;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e7678: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee7f = t245;
    *(uint8_t*)0x7fff001fee7e = t246;
    *(uint8_t*)0x7fff001fee7d = t247;
    *(uint8_t*)0x7fff001fee7c = t248;
    *(uint8_t*)0x7fff001fee7b = t249;
    *(uint8_t*)0x7fff001fee7a = t250;
    *(uint8_t*)0x7fff001fee79 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001feebf = t259;
    *(uint8_t*)0x7fff001feebe = t260;
    *(uint8_t*)0x7fff001feebd = t261;
    *(uint8_t*)0x7fff001feebc = t262;
    *(uint8_t*)0x7fff001feebb = t263;
    *(uint8_t*)0x7fff001feeba = t264;
    *(uint8_t*)0x7fff001feeb9 = t265;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t266;
    *(uint8_t*)0x7fff001feec6 = t267;
    *(uint8_t*)0x7fff001feec5 = t268;
    *(uint8_t*)0x7fff001feec4 = t269;
    *(uint8_t*)0x7fff001feec3 = t270;
    *(uint8_t*)0x7fff001feec2 = t271;
    *(uint8_t*)0x7fff001feec1 = t272;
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
    *(uint8_t*)0x7fff001feee7 = t273;
    *(uint8_t*)0x7fff001feee6 = t274;
    *(uint8_t*)0x7fff001feee5 = t275;
    *(uint8_t*)0x7fff001feee4 = t276;
    *(uint8_t*)0x7fff001feee3 = t277;
    *(uint8_t*)0x7fff001feee2 = t278;
    *(uint8_t*)0x7fff001feee1 = t279;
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
    *(uint8_t*)0x7fff001feeff = t280;
    *(uint8_t*)0x7fff001feefe = t281;
    *(uint8_t*)0x7fff001feefd = t282;
    *(uint8_t*)0x7fff001feefc = t283;
    *(uint8_t*)0x7fff001feefb = t284;
    *(uint8_t*)0x7fff001feefa = t285;
    *(uint8_t*)0x7fff001feef9 = t286;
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
    *(uint8_t*)0x7fff001fef0f = t287;
    *(uint8_t*)0x7fff001fef0e = t288;
    *(uint8_t*)0x7fff001fef0d = t289;
    *(uint8_t*)0x7fff001fef0c = t290;
    *(uint8_t*)0x7fff001fef0b = t291;
    *(uint8_t*)0x7fff001fef0a = t292;
    *(uint8_t*)0x7fff001fef09 = t293;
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
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef7f = t308;
    *(uint8_t*)0x7fff001fef7e = t309;
    *(uint8_t*)0x7fff001fef7d = t310;
    *(uint8_t*)0x7fff001fef7c = t311;
    *(uint8_t*)0x7fff001fef7b = t312;
    *(uint8_t*)0x7fff001fef7a = t313;
    *(uint8_t*)0x7fff001fef79 = t314;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t315;
    *(uint8_t*)0x7fff001fefbe = t316;
    *(uint8_t*)0x7fff001fefbd = t317;
    *(uint8_t*)0x7fff001fefbc = t318;
    *(uint8_t*)0x7fff001fefbb = t319;
    *(uint8_t*)0x7fff001fefba = t320;
    *(uint8_t*)0x7fff001fefb9 = t321;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b2eba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1817300cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1817300dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807ab147: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807ab156: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x49;
    *(uint8_t*)0x7fff001fed56 = 0xf2;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x68;
    *(uint8_t*)0x7fff001fed53 = 0x16;
    *(uint8_t*)0x7fff001fed52 = 0xcf;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1807ab162: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t322;
    *(uint8_t*)0x7fff001fedd6 = t323;
    *(uint8_t*)0x7fff001fedd5 = t324;
    *(uint8_t*)0x7fff001fedd4 = t325;
    *(uint8_t*)0x7fff001fedd3 = t326;
    *(uint8_t*)0x7fff001fedd2 = t327;
    *(uint8_t*)0x7fff001fedd1 = t328;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1807ab16b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x1807ab194: cmp r13, rax
    *(bytes<0>*)<sym> = 0x80d7bcf867ea2360;

    // 0x1807ab1dd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2919;

    // 0x1807ab1f6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t329;
    *(uint8_t*)0x7fff001fed76 = t330;
    *(uint8_t*)0x7fff001fed75 = t331;
    *(uint8_t*)0x7fff001fed74 = t332;
    *(uint8_t*)0x7fff001fed73 = t333;
    *(uint8_t*)0x7fff001fed72 = t334;
    *(uint8_t*)0x7fff001fed71 = t335;
    *(uint64_t*)0x7fff001fed70 = v2949;

    // 0x1807ab205: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t336;
    *(uint8_t*)0x7fff001fed96 = t337;
    *(uint8_t*)0x7fff001fed95 = t338;
    *(uint8_t*)0x7fff001fed94 = t339;
    *(uint8_t*)0x7fff001fed93 = t340;
    *(uint8_t*)0x7fff001fed92 = t341;
    *(uint8_t*)0x7fff001fed91 = t342;
    *(uint64_t*)0x7fff001fed90 = v2968;

    // 0x1807ab211: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t343;
    *(uint8_t*)0x7fff001fed7e = t344;
    *(uint8_t*)0x7fff001fed7d = t345;
    *(uint8_t*)0x7fff001fed7c = t346;
    *(uint8_t*)0x7fff001fed7b = t347;
    *(uint8_t*)0x7fff001fed7a = t348;
    *(uint8_t*)0x7fff001fed79 = t349;
    *(uint64_t*)0x7fff001fed78 = v2987;

    // 0x1807ab220: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v3000;

    // 0x1807ab234: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t357;
    *(uint8_t*)0x7fff001fed9e = t358;
    *(uint8_t*)0x7fff001fed9d = t359;
    *(uint8_t*)0x7fff001fed9c = t360;
    *(uint8_t*)0x7fff001fed9b = t361;
    *(uint8_t*)0x7fff001fed9a = t362;
    *(uint8_t*)0x7fff001fed99 = t363;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x1807ab243: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t364;
    *(uint8_t*)0x7fff001fedde = t365;
    *(uint8_t*)0x7fff001feddd = t366;
    *(uint8_t*)0x7fff001feddc = t367;
    *(uint8_t*)0x7fff001feddb = t368;
    *(uint8_t*)0x7fff001fedda = t369;
    *(uint8_t*)0x7fff001fedd9 = t370;
    *(uint64_t*)0x7fff001fedd8 = v3028;

    // 0x1807ab257: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v3043;

    // 0x1807ab26b: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3058;

    // 0x1807ab277: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t378;
    *(uint8_t*)0x7fff001fee2e = t379;
    *(uint8_t*)0x7fff001fee2d = t380;
    *(uint8_t*)0x7fff001fee2c = t381;
    *(uint8_t*)0x7fff001fee2b = t382;
    *(uint8_t*)0x7fff001fee2a = t383;
    *(uint8_t*)0x7fff001fee29 = t384;
    *(uint64_t*)0x7fff001fee28 = v3071;

    // 0x1807ab285: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fed1f = t385;
    *(uint8_t*)0x7fff001fed1e = t386;
    *(uint8_t*)0x7fff001fed1d = t387;
    *(uint8_t*)0x7fff001fed1c = t388;
    *(uint8_t*)0x7fff001fed1b = t389;
    *(uint8_t*)0x7fff001fed1a = t390;
    *(uint8_t*)0x7fff001fed19 = t391;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x1807ab2bd: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fed1f = t357;
    *(uint8_t*)0x7fff001fed1e = t358;
    *(uint8_t*)0x7fff001fed1d = t359;
    *(uint8_t*)0x7fff001fed1c = t360;
    *(uint8_t*)0x7fff001fed1b = t361;
    *(uint8_t*)0x7fff001fed1a = t362;
    *(uint8_t*)0x7fff001fed19 = t363;
    *(uint64_t*)0x7fff001fed18 = v3015;

    // 0x1807ab2f5: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x7fff001fed1f = t392;
    *(uint8_t*)0x7fff001fed1e = t393;
    *(uint8_t*)0x7fff001fed1d = t394;
    *(uint8_t*)0x7fff001fed1c = t395;
    *(uint8_t*)0x7fff001fed1b = t396;
    *(uint8_t*)0x7fff001fed1a = t397;
    *(uint8_t*)0x7fff001fed19 = t398;
    *(uint64_t*)0x7fff001fed18 = v3056;

    // 0x1807ab32d: mov qword ptr [r9 + rdi], rdx
    *(uint64_t*)0x7fff001fed18 = v3041;

    // 0x1807ab365: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fed1f = t371;
    *(uint8_t*)0x7fff001fed1e = t372;
    *(uint8_t*)0x7fff001fed1d = t373;
    *(uint8_t*)0x7fff001fed1c = t374;
    *(uint8_t*)0x7fff001fed1b = t375;
    *(uint8_t*)0x7fff001fed1a = t376;
    *(uint8_t*)0x7fff001fed19 = t377;
    *(uint64_t*)0x7fff001fed18 = v3043;

    // 0x1807ab3a1: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed1f = t399;
    *(uint8_t*)0x7fff001fed1e = t400;
    *(uint8_t*)0x7fff001fed1d = t401;
    *(uint8_t*)0x7fff001fed1c = t402;
    *(uint8_t*)0x7fff001fed1b = t403;
    *(uint8_t*)0x7fff001fed1a = t404;
    *(uint8_t*)0x7fff001fed19 = t405;
    *(uint64_t*)0x7fff001fed18 = v3396;

    // 0x1807ab3dd: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed1f = t406;
    *(uint8_t*)0x7fff001fed1e = t407;
    *(uint8_t*)0x7fff001fed1d = t408;
    *(uint8_t*)0x7fff001fed1c = t409;
    *(uint8_t*)0x7fff001fed1b = t410;
    *(uint8_t*)0x7fff001fed1a = t411;
    *(uint8_t*)0x7fff001fed19 = t412;
    *(uint64_t*)0x7fff001fed18 = v3460;

    // 0x1807ab405: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v2861;

    // 0x1807ab41c: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed1f = t364;
    *(uint8_t*)0x7fff001fed1e = t365;
    *(uint8_t*)0x7fff001fed1d = t366;
    *(uint8_t*)0x7fff001fed1c = t367;
    *(uint8_t*)0x7fff001fed1b = t368;
    *(uint8_t*)0x7fff001fed1a = t369;
    *(uint8_t*)0x7fff001fed19 = t370;
    *(uint64_t*)0x7fff001fed18 = v3028;

    // 0x1807ab46b: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed18 = v3602;

    // 0x1807ab4aa: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed1f = 0x61;
    *(uint8_t*)0x7fff001fed1e = 0x99;
    *(uint8_t*)0x7fff001fed1d = 0x56;
    *(uint8_t*)0x7fff001fed1c = 0xaf;
    *(uint8_t*)0x7fff001fed1b = 0x21;
    *(uint8_t*)0x7fff001fed1a = 0xe2;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3583;

    // 0x1807ab4b7: mov ecx, esi
    *(bytes<0>*)<sym> = t413;

    // 0x1807ab4b9: and ecx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1807ab4bb: lea eax, [rsi + 0x2b8]
    *(bytes<0>*)<sym> = t415;

    // 0x1807ab4c1: and eax, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1807ab4ca: mov edi, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1807ab4cc: and edi, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1807ab4d4: cmp eax, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x1807ab4d6: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1807ab4d8: adc ecx, 0
    *(bytes<0>*)<sym> = t420;

    // 0x1807ab4e4: and ebx, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x1807ab4f1: cmp ebx, edi
    *(bytes<0>*)<sym> = t422;

    // 0x1807ab4f3: mov ecx, r11d
    *(bytes<0>*)<sym> = t423;

    // 0x1807ab4f6: adc ecx, 0
    *(bytes<0>*)<sym> = t424;

    // 0x1807ab55b: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1807ab58d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3973;

    // 0x1807ab5cd: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4053;

    // 0x1807ab622: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x1807ab62e: lea ecx, [r8 + rbx]
    *(bytes<0>*)<sym> = t425;

    // 0x1807ab638: and ecx, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x1807ab63e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x1807ab644: add edx, r14d
    *(bytes<0>*)<sym> = t428;

    // 0x1807ab653: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t429;

    // 0x1807ab65c: and ebx, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x1807ab65f: add ebx, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1807ab6ab: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x298b736db93e8f77;

    // 0x1807ab6b2: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4355;

    // 0x1807ab6c2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x298b736db93e8f78;

    // 0x1807ab6c9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4385;

    // 0x1807ab6da: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xad;
    *(uint8_t*)0x7fff001fee06 = 0xcd;
    *(uint8_t*)0x7fff001fee05 = 0x8b;
    *(uint8_t*)0x7fff001fee04 = 0x41;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xa6;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1807ab709: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdac1e05e208c4d36;

    // 0x1807ab710: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4475;

    // 0x1807ab81c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t432;
    *(uint8_t*)0x7fff001fed3e = t433;
    *(uint8_t*)0x7fff001fed3d = t434;
    *(uint8_t*)0x7fff001fed3c = t435;
    *(uint8_t*)0x7fff001fed3b = t436;
    *(uint8_t*)0x7fff001fed3a = t437;
    *(uint8_t*)0x7fff001fed39 = t438;
    *(uint64_t*)0x7fff001fed38 = v4801;

    // 0x1807ab848: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4855;

    // 0x1807ab861: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4891;

    // 0x1807ab87d: and edx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x1807ab87f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t440;
    *(uint8_t*)0x7fff001fedee = t441;
    *(uint8_t*)0x7fff001feded = t442;
    *(uint8_t*)0x7fff001fedec = t443;
    *(uint8_t*)0x7fff001fedeb = t444;
    *(uint8_t*)0x7fff001fedea = t445;
    *(uint8_t*)0x7fff001fede9 = t446;
    *(uint64_t*)0x7fff001fede8 = v4944;

    // 0x1807ab8b9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t447;
    *(uint8_t*)0x7fff001fedb6 = t448;
    *(uint8_t*)0x7fff001fedb5 = t449;
    *(uint8_t*)0x7fff001fedb4 = t450;
    *(uint8_t*)0x7fff001fedb3 = t451;
    *(uint8_t*)0x7fff001fedb2 = t452;
    *(uint8_t*)0x7fff001fedb1 = t453;
    *(uint64_t*)0x7fff001fedb0 = v5013;

    // 0x1807ab983: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xed90411e45ba0d4b;

    // 0x1807ab9bf: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5316;

    // 0x1807ab9d0: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x5d;
    *(uint8_t*)0x7fff001fed36 = 0xd7;
    *(uint8_t*)0x7fff001fed35 = 0xa4;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0xae;
    *(uint8_t*)0x7fff001fed31 = 0xbc;
    *(uint64_t*)0x7fff001fed30 = v5347;

    // 0x1807aba98: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v5580;

    // 0x1807ababe: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5626;

    // 0x1807abada: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v5268;

    // 0x1807abb10: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8410dc4d4bddface;

    // 0x1807abb91: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v5886;

    // 0x1807abc78: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v6151;

    // 0x1807abcbc: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v6235;

    // 0x1807abd02: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6179;

    // 0x1807abd10: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t468;
    *(uint8_t*)0x7fff001fedb6 = t469;
    *(uint8_t*)0x7fff001fedb5 = t470;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint8_t*)0x7fff001fedb3 = t472;
    *(uint8_t*)0x7fff001fedb2 = t473;
    *(uint8_t*)0x7fff001fedb1 = t474;
    *(uint64_t*)0x7fff001fedb0 = v6362;

    // 0x1807abd36: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6403;

    // 0x1807abd4f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6438;

    // 0x1807abd6b: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5789;

    // 0x1807abd7c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t475;
    *(uint8_t*)0x7fff001fedd6 = t476;
    *(uint8_t*)0x7fff001fedd5 = t477;
    *(uint8_t*)0x7fff001fedd4 = t478;
    *(uint8_t*)0x7fff001fedd3 = t479;
    *(uint8_t*)0x7fff001fedd2 = t480;
    *(uint8_t*)0x7fff001fedd1 = t481;
    *(uint64_t*)0x7fff001fedd0 = v6503;

    // 0x1807abd94: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6542;

    // 0x1807abd9b: mov ecx, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x1807abd9e: and ecx, 0x28ec02
    *(bytes<0>*)<sym> = t483;

    // 0x1807abda4: add ecx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1807abdab: lea ebx, [r12 + rdi]
    *(bytes<0>*)<sym> = t485;

    // 0x1807abdb4: and ebx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1807abdb6: neg ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1807abdb8: add ecx, r12d
    *(bytes<0>*)<sym> = t488;

    // 0x1807abdbb: add ecx, 0x68ec02
    *(bytes<0>*)<sym> = t489;

    // 0x1807abdc1: and ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1807abdd1: and esi, 0x54cf2d
    *(bytes<0>*)<sym> = t491;

    // 0x1807abdda: cmp ebx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1807abde2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1807abde8: add r8d, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1807abdf1: add r10d, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x1807abdf7: and ebx, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1807abdf9: sub r10d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x1807abdfc: sub r10d, edi
    *(bytes<0>*)<sym> = t498;

    // 0x1807abdff: and edx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1807abe17: and r11d, 0x209f9
    *(bytes<0>*)<sym> = t500;

    // 0x1807abe21: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t501;

    // 0x1807abe2c: and r15d, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x1807abe38: cmp ebx, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1807abe3f: or r8d, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x1807abe42: add esi, edi
    *(bytes<0>*)<sym> = t505;

    // 0x1807abe44: neg esi
    *(bytes<0>*)<sym> = t506;

    // 0x1807abe49: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t507;

    // 0x1807abe53: and r9d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x1807abe58: cmp edx, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1807abe5e: or esi, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x1807abe61: add esi, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x1807abe64: add r8d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1807abe67: sub r8d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x1807abe77: add r8d, 0x304fc
    *(bytes<0>*)<sym> = t514;

    // 0x1807abe8c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v6964;

    // 0x1807abe97: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t515;
    *(uint8_t*)0x7fff001fedf6 = t516;
    *(uint8_t*)0x7fff001fedf5 = t517;
    *(uint8_t*)0x7fff001fedf4 = t518;
    *(uint8_t*)0x7fff001fedf3 = t519;
    *(uint8_t*)0x7fff001fedf2 = t520;
    *(uint8_t*)0x7fff001fedf1 = t521;
    *(uint64_t*)0x7fff001fedf0 = v6984;

    // 0x1807abece: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7074;

    // 0x1807abed9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t522;
    *(uint8_t*)0x7fff001fed7e = t523;
    *(uint8_t*)0x7fff001fed7d = t524;
    *(uint8_t*)0x7fff001fed7c = t525;
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint64_t*)0x7fff001fed78 = v7096;

    // 0x1807abf26: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807abf48: cmp esi, 0x7a
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807abf6b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807abf72: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807abf9a: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807abfcf: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t529;
    *(uint8_t*)0x7fff001fedce = t530;
    *(uint8_t*)0x7fff001fedcd = t531;
    *(uint8_t*)0x7fff001fedcc = t532;
    *(uint8_t*)0x7fff001fedcb = t533;
    *(uint8_t*)0x7fff001fedca = t534;
    *(uint8_t*)0x7fff001fedc9 = t535;
    *(uint64_t*)0x7fff001fedc8 = v7473;

    // 0x1807ac01a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v7583;

    // 0x1807ac056: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t543;
    *(uint8_t*)0x7fff001fed9e = t544;
    *(uint8_t*)0x7fff001fed9d = t545;
    *(uint8_t*)0x7fff001fed9c = t546;
    *(uint8_t*)0x7fff001fed9b = t547;
    *(uint8_t*)0x7fff001fed9a = t548;
    *(uint8_t*)0x7fff001fed99 = t549;
    *(uint64_t*)0x7fff001fed98 = v7645;

    // 0x1807ac069: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7668;

    // 0x1807ac085: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t550;
    *(uint8_t*)0x7fff001fedde = t551;
    *(uint8_t*)0x7fff001feddd = t552;
    *(uint8_t*)0x7fff001feddc = t553;
    *(uint8_t*)0x7fff001feddb = t554;
    *(uint8_t*)0x7fff001fedda = t555;
    *(uint8_t*)0x7fff001fedd9 = t556;
    *(uint64_t*)0x7fff001fedd8 = v7710;

    // 0x1807ac09e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xd8;
    *(uint8_t*)0x7fff001fee26 = 0xf4;
    *(uint8_t*)0x7fff001fee25 = 0xf6;
    *(uint8_t*)0x7fff001fee24 = 0xe5;
    *(uint8_t*)0x7fff001fee23 = 0x2;
    *(uint8_t*)0x7fff001fee22 = 0xe1;
    *(uint8_t*)0x7fff001fee21 = 0x70;
    *(uint64_t*)0x7fff001fee20 = v7733;

    // 0x1807ac0b2: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v4801;

    // 0x1807ac0c4: and esi, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1807ac0e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t558;
    *(uint8_t*)0x7fff001fed86 = t559;
    *(uint8_t*)0x7fff001fed85 = t560;
    *(uint8_t*)0x7fff001fed84 = t561;
    *(uint8_t*)0x7fff001fed83 = t562;
    *(uint8_t*)0x7fff001fed82 = t563;
    *(uint8_t*)0x7fff001fed81 = t564;
    *(uint64_t*)0x7fff001fed80 = v7796;

    // 0x1807ac0fa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t565;
    *(uint8_t*)0x7fff001fede6 = t566;
    *(uint8_t*)0x7fff001fede5 = t567;
    *(uint8_t*)0x7fff001fede4 = t568;
    *(uint8_t*)0x7fff001fede3 = t569;
    *(uint8_t*)0x7fff001fede2 = t570;
    *(uint8_t*)0x7fff001fede1 = t571;
    *(uint64_t*)0x7fff001fede0 = v7829;

    // 0x1807ac106: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t572;
    *(uint8_t*)0x7fff001fee0e = t573;
    *(uint8_t*)0x7fff001fee0d = t574;
    *(uint8_t*)0x7fff001fee0c = t575;
    *(uint8_t*)0x7fff001fee0b = t576;
    *(uint8_t*)0x7fff001fee0a = t577;
    *(uint8_t*)0x7fff001fee09 = t578;
    *(uint64_t*)0x7fff001fee08 = v7850;

    // 0x1807ac145: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ac14e: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ac189: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0x13;
    *(uint8_t*)0x7fff001fede9 = 0x14;
    *(uint32_t*)0x7fff001fede8 = 0x12131428;

    // 0x1807ac18e: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x12;
    *(uint8_t*)0x7fff001feda2 = 0x13;
    *(uint8_t*)0x7fff001feda1 = 0x14;
    *(uint32_t*)0x7fff001feda0 = 0x12131428;

    // 0x1807ac1a9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x92;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0xa9;
    *(uint8_t*)0x7fff001fedab = 0xb3;
    *(uint8_t*)0x7fff001fedaa = 0xb5;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v8103;

    // 0x1807ac1ee: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x3b58d0f;

    // 0x1807ac218: cmp qword ptr [rbp - 0x88], r9
    *(bytes<0>*)<sym> = 0x46c934f0000000;

    // 0x1807ac223: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xffb5211820000000;

    // 0x1807ac246: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8318;

    // 0x1807ac24a: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ac261: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ac275: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807ac2c1: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x808ac67;

    // 0x1807ac2cc: cmp edi, edx
    *(bytes<0>*)<sym> = 0x808ac67;

    // 0x1807ac2d9: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v8552;

    // 0x1807ac2e0: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v8565;

    // 0x1807ac2eb: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8578;

    // 0x1807ac2f6: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t593;
    *(uint8_t*)0x7fff001feebe = t594;
    *(uint8_t*)0x7fff001feebd = t595;
    *(uint8_t*)0x7fff001feebc = t596;
    *(uint8_t*)0x7fff001feebb = t597;
    *(uint8_t*)0x7fff001feeba = t598;
    *(uint8_t*)0x7fff001feeb9 = t599;
    *(uint64_t*)0x7fff001feeb8 = v8591;

    // 0x1807ac2fe: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t600;
    *(uint8_t*)0x7fff001feec6 = t601;
    *(uint8_t*)0x7fff001feec5 = t602;
    *(uint8_t*)0x7fff001feec4 = t603;
    *(uint8_t*)0x7fff001feec3 = t604;
    *(uint8_t*)0x7fff001feec2 = t605;
    *(uint8_t*)0x7fff001feec1 = t606;
    *(uint64_t*)0x7fff001feec0 = v8604;

    // 0x1807ac30c: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t607;
    *(uint8_t*)0x7fff001feefe = t608;
    *(uint8_t*)0x7fff001feefd = t609;
    *(uint8_t*)0x7fff001feefc = t610;
    *(uint8_t*)0x7fff001feefb = t611;
    *(uint8_t*)0x7fff001feefa = t612;
    *(uint8_t*)0x7fff001feef9 = t613;
    *(uint64_t*)0x7fff001feef8 = v8617;

    // 0x1807ac31a: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8630;

    // 0x1807ac325: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t614;
    *(uint8_t*)0x7fff001fef36 = t615;
    *(uint8_t*)0x7fff001fef35 = t616;
    *(uint8_t*)0x7fff001fef34 = t617;
    *(uint8_t*)0x7fff001fef33 = t618;
    *(uint8_t*)0x7fff001fef32 = t619;
    *(uint8_t*)0x7fff001fef31 = t620;
    *(uint64_t*)0x7fff001fef30 = v8643;

    // 0x1807ac330: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t621;
    *(uint8_t*)0x7fff001fef66 = t622;
    *(uint8_t*)0x7fff001fef65 = t623;
    *(uint8_t*)0x7fff001fef64 = t624;
    *(uint8_t*)0x7fff001fef63 = t625;
    *(uint8_t*)0x7fff001fef62 = t626;
    *(uint8_t*)0x7fff001fef61 = t627;
    *(uint64_t*)0x7fff001fef60 = v8656;

    // 0x1807ac3a6: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v8816;

    // 0x1807ac438: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xed;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0xa3;
    *(uint8_t*)0x7fff001fefdb = 0x1b;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0xc9;
    *(uint64_t*)0x7fff001fefd8 = v8950;

    // 0x1807ac472: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0xa9;
    *(uint64_t*)0x7fff001fefe0 = v9003;

    // 0x1803e766b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7670;

    // 0x1803e7678: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1803e767a;

    // 0x8a2e354550bc6a2e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t635;
    *(uint8_t*)0x8a2e354550bc6a2e = t635;

    // 0x8a2e354550bc6a30: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t636;
    *(uint8_t*)0x8a2e354550bc6a2e = t636;

    // 0x8a2e354550bc6a32: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t637;
    *(uint8_t*)0x8a2e354550bc6a2e = t637;

    // 0x8a2e354550bc6a34: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t638;
    *(uint8_t*)0x8a2e354550bc6a2e = t638;

    // 0x8a2e354550bc6a36: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t639;
    *(uint8_t*)0x8a2e354550bc6a2e = t639;

    // 0x8a2e354550bc6a38: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t640;
    *(uint8_t*)0x8a2e354550bc6a2e = t640;

    // 0x8a2e354550bc6a3a: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t641;
    *(uint8_t*)0x8a2e354550bc6a2e = t641;

    // 0x8a2e354550bc6a3c: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t642;
    *(uint8_t*)0x8a2e354550bc6a2e = t642;

    // 0x8a2e354550bc6a3e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t643;
    *(uint8_t*)0x8a2e354550bc6a2e = t643;

    // 0x8a2e354550bc6a40: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t644;
    *(uint8_t*)0x8a2e354550bc6a2e = t644;

    // 0x8a2e354550bc6a42: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t645;
    *(uint8_t*)0x8a2e354550bc6a2e = t645;

    // 0x8a2e354550bc6a44: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t646;
    *(uint8_t*)0x8a2e354550bc6a2e = t646;

    // 0x8a2e354550bc6a46: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t647;
    *(uint8_t*)0x8a2e354550bc6a2e = t647;

    // 0x8a2e354550bc6a48: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t648;
    *(uint8_t*)0x8a2e354550bc6a2e = t648;

    // 0x8a2e354550bc6a4a: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t649;
    *(uint8_t*)0x8a2e354550bc6a2e = t649;

    // 0x8a2e354550bc6a4c: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t650;
    *(uint8_t*)0x8a2e354550bc6a2e = t650;

    // 0x8a2e354550bc6a4e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t651;
    *(uint8_t*)0x8a2e354550bc6a2e = t651;

    // 0x8a2e354550bc6a50: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t652;
    *(uint8_t*)0x8a2e354550bc6a2e = t652;

    // 0x8a2e354550bc6a52: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t653;
    *(uint8_t*)0x8a2e354550bc6a2e = t653;

    // 0x8a2e354550bc6a54: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t654;
    *(uint8_t*)0x8a2e354550bc6a2e = t654;

    // 0x8a2e354550bc6a56: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t655;
    *(uint8_t*)0x8a2e354550bc6a2e = t655;

    // 0x8a2e354550bc6a58: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t656;
    *(uint8_t*)0x8a2e354550bc6a2e = t656;

    // 0x8a2e354550bc6a5a: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t657;
    *(uint8_t*)0x8a2e354550bc6a2e = t657;

    // 0x8a2e354550bc6a5c: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t658;
    *(uint8_t*)0x8a2e354550bc6a2e = t658;

    // 0x8a2e354550bc6a5e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t659;
    *(uint8_t*)0x8a2e354550bc6a2e = t659;

    // 0x8a2e354550bc6a60: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t660;
    *(uint8_t*)0x8a2e354550bc6a2e = t660;

    // 0x8a2e354550bc6a62: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t661;
    *(uint8_t*)0x8a2e354550bc6a2e = t661;

    // 0x8a2e354550bc6a64: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t662;
    *(uint8_t*)0x8a2e354550bc6a2e = t662;

    // 0x8a2e354550bc6a66: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t663;
    *(uint8_t*)0x8a2e354550bc6a2e = t663;

    // 0x8a2e354550bc6a68: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t664;
    *(uint8_t*)0x8a2e354550bc6a2e = t664;

    // 0x8a2e354550bc6a6a: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t665;
    *(uint8_t*)0x8a2e354550bc6a2e = t665;

    // 0x8a2e354550bc6a6c: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t666;
    *(uint8_t*)0x8a2e354550bc6a2e = t666;

    // 0x8a2e354550bc6a6e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t667;
    *(uint8_t*)0x8a2e354550bc6a2e = t667;

    // 0x8a2e354550bc6a70: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t668;
    *(uint8_t*)0x8a2e354550bc6a2e = t668;

    // 0x8a2e354550bc6a72: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t669;
    *(uint8_t*)0x8a2e354550bc6a2e = t669;

    // 0x8a2e354550bc6a74: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t670;
    *(uint8_t*)0x8a2e354550bc6a2e = t670;

    // 0x8a2e354550bc6a76: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t671;
    *(uint8_t*)0x8a2e354550bc6a2e = t671;

    // 0x8a2e354550bc6a78: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t672;
    *(uint8_t*)0x8a2e354550bc6a2e = t672;

    // 0x8a2e354550bc6a7a: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t673;
    *(uint8_t*)0x8a2e354550bc6a2e = t673;

    // 0x8a2e354550bc6a7c: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t674;
    *(uint8_t*)0x8a2e354550bc6a2e = t674;

    // 0x8a2e354550bc6a7e: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t675;
    *(uint8_t*)0x8a2e354550bc6a2e = t675;

    // 0x8a2e354550bc6a80: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t676;
    *(uint8_t*)0x8a2e354550bc6a2e = t676;

    // 0x8a2e354550bc6a82: add byte ptr [rax], al
    *(uint8_t*)0x8a2e354550bc6a2e = t677;
    *(uint8_t*)0x8a2e354550bc6a2e = t677;
```

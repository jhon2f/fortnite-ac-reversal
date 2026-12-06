# Devirtualized pseudocode — chain bdll_1803bf8b4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf8b4` |
| seed | `0xf835169de6f48da1` |
| insns_emulated | `4000` |
| expected_insns | `1323` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x577fd131fb06fb8e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1222 |
| raw mem_writes | 6656 |
| stmts after lifting | 2732 |
| constant-only writes before fold | 1616 |
| constant-only writes after fold  | 1616 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 899 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xfb3178885658d110
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x577fd131fb06fb90
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v2942 - v2911)
    t4 = (v2944 - v2835)
    t5 = (v2960 + v2952)
    t6 = zext<?>(v2970)
    t7 = concat(extract<63:8>(v2971), 0x1)
    t8 = (v2835 + v2911)
    t9 = (v2988 + v2984)
   t10 = (v3355 - v3019)
   t11 = (v3381 + v3373)
   t12 = (v3424 + v3019)
   t13 = concat(extract<63:8>(v2051), 0x1)
   t14 = zext<?>(v4048)
   t15 = zext<?>(v4053)
   t16 = (v4061 >> 0x16)
   t17 = concat(0x0, ((v4081 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4089)
   t19 = (v4098 << 0x16)
   t20 = (v4054 | v4100)
   t21 = (v4114 >> 0x2c)
   t22 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4139)
   t24 = zext<?>(v4147)
   t25 = (v4148 << 0x2c)
   t26 = (v4107 & v4163)
   t27 = (v4165 - v2940)
   t28 = (v4172 + v4156)
   t29 = (v4205 - v4190)
   t30 = (v4221 + v4213)
   t31 = (v4231 - v4190)
   t32 = (v4190 + v2940)
   t33 = (v4241 + v4251)
   t34 = (v4233 + v4063)
   t35 = (v4263 - v4251)
   t36 = (v4515 ^ v4511)
   t37 = (v4517 * v4511)
   t38 = (v4528 >> 0x3c)
   t39 = (v4537 >> 0x20)
   t40 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
   t41 = (v4546 ^ v4524)
   t42 = (v4562 ^ v4560)
   t43 = (v4564 * v4560)
   t44 = (v4575 >> 0x3c)
   t45 = (v4584 >> 0x20)
   t46 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t47 = (v4553 * v4511)
   t48 = (v4593 ^ v4571)
   t49 = (v4604 * v4560)
   t50 = (v4611 ^ v4600)
   t51 = (v4624 ^ v4622)
   t52 = (v4628 * v4622)
   t53 = (v4639 >> 0x3c)
   t54 = (v4648 >> 0x20)
   t55 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t56 = (v4664 + v4615)
   t57 = (v4657 ^ v4635)
   t58 = (v4674 * v4622)
   t59 = (v4681 ^ v4600)
   t60 = (v4692 ^ v4685)
   t61 = (v4703 ^ v4701)
   t62 = (v4705 * v4701)
   t63 = (v4716 >> 0x3c)
   t64 = (v4725 >> 0x20)
   t65 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t66 = (v4734 ^ v4712)
   t67 = (v4741 * v4701)
   t68 = (v4748 ^ v4600)
   t69 = (v4759 ^ v4752)
   t70 = (v4761 | v4694)
   t71 = concat(0x0, ((v4784 == 1) ? 0x1 : 0x0))
   t72 = (v4790 ^ v4788)
   t73 = (v4792 * v4788)
   t74 = (v4803 >> 0x3c)
   t75 = (v4812 >> 0x20)
   t76 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
   t77 = (v4821 ^ v4799)
   t78 = (v4828 * v4788)
   t79 = (v4835 ^ v4600)
   t80 = concat(0x0, ((v4854 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4862)
   t82 = (v4863 * v4666)
   t83 = -(v5124)
   t84 = (v5147 - v4874)
   t85 = (v5149 + 0x272b)
   t86 = concat(extract<63:8>(v5126), 0x0)
   t87 = (v5362 - v5165)
   t88 = (v5383 + v5364)
   t89 = (v5385 + v5355)
   t90 = (v5545 + v5537)
   t91 = (v5537 + v5832)
   t92 = (v5850 - v5572)
   t93 = (v5873 + v5865)
   t94 = (v5900 - v5887)
   t95 = (v5952 + v5902)
   t96 = (v5537 + v6325)
   t97 = (v6343 - v5572)
   t98 = (v6359 - v6068)
   t99 = (v6375 + v6367)
  t100 = (v6385 + v6387)
  t101 = (v5165 + v6389)
  t102 = (v6405 + v5887)
  t103 = (v6413 + v6068)
  t104 = (v6429 + v6421)
  t105 = concat(extract<63:8>(v6454), 0x1)
  t106 = (v6520 - v6518)
  t107 = (v6552 + v6518)
  t108 = (v6588 - v6581)
  t109 = (v6598 + v6590)
  t110 = (v6690 - v6688)
  t111 = (v6769 - v6688)
  t112 = (v6771 - v6763)
  t113 = (v6692 - v6763)
  t114 = (v6763 + v6688)
  t115 = (v6795 + v6803)
  t116 = (v6787 - v6803)
  t117 = (v6859 - v6767)
  t118 = -(v6767)
  t119 = (v6873 - v6869)
  t120 = (v6861 - v6869)
  t121 = (v6869 + v6767)
  t122 = (v6897 + v6905)
  t123 = (v6889 - v6905)
  t124 = (v6992 - v6985)
  t125 = (v7002 + v6994)
  t126 = (v7045 - v7047)
  t127 = (v7068 + v7047)
  t128 = (v7126 - v7128)
  t129 = (v7138 + v7128)
  t130 = (v7161 - v7163)
  t131 = (v7173 + v7163)
  t132 = (v7900 ^ v7898)
  t133 = (v7902 * v7898)
  t134 = (v7913 >> 0x3c)
  t135 = (v7922 >> 0x20)
  t136 = (v7924 >> (zext<64>(extract<7:0>(v7915)) & 0x3f))
  t137 = (v7931 ^ v7909)
  t138 = (v7947 ^ v7945)
  t139 = (v7949 * v7945)
  t140 = (v7960 >> 0x3c)
  t141 = (v7969 >> 0x20)
  t142 = (v7971 >> (zext<64>(extract<7:0>(v7962)) & 0x3f))
  t143 = (v7938 * v7898)
  t144 = (v7978 ^ v7956)
  t145 = (v7989 * v7945)
  t146 = (v7985 ^ v7996)
  t147 = (v8009 ^ v8007)
  t148 = (v8011 * v8007)
  t149 = (v8022 >> 0x3c)
  t150 = (v8031 >> 0x20)
  t151 = (v8033 >> (zext<64>(extract<7:0>(v8024)) & 0x3f))
  t152 = (v8047 ^ v8000)
  t153 = (v8040 ^ v8018)
  t154 = (v8056 * v8007)
  t155 = (v8063 ^ v7996)
  t156 = (v8074 ^ v8067)
  t157 = (v8076 | v8049)
  t158 = (v8092 ^ v8090)
  t159 = (v8094 * v8090)
  t160 = (v8105 >> 0x3c)
  t161 = (v8114 >> 0x20)
  t162 = (v8116 >> (zext<64>(extract<7:0>(v8107)) & 0x3f))
  t163 = (v8123 ^ v8101)
  t164 = (v8130 * v8090)
  t165 = (v8137 ^ v7996)
  t166 = (v8148 ^ v8141)
  t167 = (v8150 | v8083)
  t168 = concat(0x0, ((v8169 == 0) ? 0x1 : 0x0))
  t169 = (v8171 - v8184)
  t170 = (v8768 + v8219)
  t171 = (v8778 - v8770)
  t172 = (v8780 + v8761)
  t173 = (v8219 + v7894)
  t174 = (v8796 + v8806)
  t175 = (v8806 + v8770)
  t176 = -(v8810)
  t177 = (v8848 - v8850)
  t178 = (v8860 + v8850)
  t179 = (v9419 - v9333)
  t180 = (v9411 + v9421)
  t181 = (v9451 + v9439)
  t182 = (v9453 + v9447)
  t183 = (v9659 + v9010)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2247)
  t241 = extract<55:48>(v2247)
  t242 = extract<47:40>(v2247)
  t243 = extract<39:32>(v2247)
  t244 = extract<31:24>(v2247)
  t245 = extract<23:16>(v2247)
  t246 = extract<15:8>(v2247)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2805)
  t269 = extract<55:48>(v2805)
  t270 = extract<47:40>(v2805)
  t271 = extract<39:32>(v2805)
  t272 = extract<31:24>(v2805)
  t273 = extract<23:16>(v2805)
  t274 = extract<15:8>(v2805)
  t275 = extract<63:56>(v2818)
  t276 = extract<55:48>(v2818)
  t277 = extract<47:40>(v2818)
  t278 = extract<39:32>(v2818)
  t279 = extract<31:24>(v2818)
  t280 = extract<23:16>(v2818)
  t281 = extract<15:8>(v2818)
  t282 = extract<63:56>(v2911)
  t283 = extract<55:48>(v2911)
  t284 = extract<47:40>(v2911)
  t285 = extract<39:32>(v2911)
  t286 = extract<31:24>(v2911)
  t287 = extract<23:16>(v2911)
  t288 = extract<15:8>(v2911)
  t289 = extract<31:0>(v2934)
  t290 = extract<63:56>(v3021)
  t291 = extract<55:48>(v3021)
  t292 = extract<47:40>(v3021)
  t293 = extract<39:32>(v3021)
  t294 = extract<31:24>(v3021)
  t295 = extract<23:16>(v3021)
  t296 = extract<15:8>(v3021)
  t297 = extract<63:56>(v3034)
  t298 = extract<55:48>(v3034)
  t299 = extract<47:40>(v3034)
  t300 = extract<39:32>(v3034)
  t301 = extract<31:24>(v3034)
  t302 = extract<23:16>(v3034)
  t303 = extract<15:8>(v3034)
  t304 = extract<63:56>(v3047)
  t305 = extract<55:48>(v3047)
  t306 = extract<47:40>(v3047)
  t307 = extract<39:32>(v3047)
  t308 = extract<31:24>(v3047)
  t309 = extract<23:16>(v3047)
  t310 = extract<15:8>(v3047)
  t311 = extract<63:56>(v3062)
  t312 = extract<55:48>(v3062)
  t313 = extract<47:40>(v3062)
  t314 = extract<39:32>(v3062)
  t315 = extract<31:24>(v3062)
  t316 = extract<23:16>(v3062)
  t317 = extract<15:8>(v3062)
  t318 = extract<63:56>(v3088)
  t319 = extract<55:48>(v3088)
  t320 = extract<47:40>(v3088)
  t321 = extract<39:32>(v3088)
  t322 = extract<31:24>(v3088)
  t323 = extract<23:16>(v3088)
  t324 = extract<15:8>(v3088)
  t325 = extract<63:56>(v3101)
  t326 = extract<55:48>(v3101)
  t327 = extract<47:40>(v3101)
  t328 = extract<39:32>(v3101)
  t329 = extract<31:24>(v3101)
  t330 = extract<23:16>(v3101)
  t331 = extract<15:8>(v3101)
  t332 = extract<63:56>(v3153)
  t333 = extract<55:48>(v3153)
  t334 = extract<47:40>(v3153)
  t335 = extract<39:32>(v3153)
  t336 = extract<31:24>(v3153)
  t337 = extract<23:16>(v3153)
  t338 = extract<15:8>(v3153)
  t339 = extract<63:56>(v3019)
  t340 = extract<55:48>(v3019)
  t341 = extract<47:40>(v3019)
  t342 = extract<39:32>(v3019)
  t343 = extract<31:24>(v3019)
  t344 = extract<23:16>(v3019)
  t345 = extract<15:8>(v3019)
  t346 = extract<63:56>(v3428)
  t347 = extract<55:48>(v3428)
  t348 = extract<47:40>(v3428)
  t349 = extract<39:32>(v3428)
  t350 = extract<31:24>(v3428)
  t351 = extract<23:16>(v3428)
  t352 = extract<15:8>(v3428)
  t353 = extract<31:0>((0x8 + v4046))
  t354 = (v4048 & 0x3fffff)
  t355 = (v4053 - 0x8)
  t356 = (extract<31:0>(v4065) + extract<31:0>(v4087))
  t357 = (v4089 & 0x3fffff)
  t358 = (extract<31:0>(v4137) & extract<31:0>(v4087))
  t359 = (v4139 + extract<31:0>(v4116))
  t360 = (v4839 - v4846)
  t361 = (extract<31:0>(v4860) & extract<31:0>(v4786))
  t362 = extract<63:56>(v4874)
  t363 = extract<55:48>(v4874)
  t364 = extract<47:40>(v4874)
  t365 = extract<39:32>(v4874)
  t366 = extract<31:24>(v4874)
  t367 = extract<23:16>(v4874)
  t368 = extract<15:8>(v4874)
  t369 = extract<63:56>(v5126)
  t370 = extract<55:48>(v5126)
  t371 = extract<47:40>(v5126)
  t372 = extract<39:32>(v5126)
  t373 = extract<31:24>(v5126)
  t374 = extract<23:16>(v5126)
  t375 = extract<15:8>(v5126)
  t376 = extract<63:56>(v5572)
  t377 = extract<55:48>(v5572)
  t378 = extract<47:40>(v5572)
  t379 = extract<39:32>(v5572)
  t380 = extract<31:24>(v5572)
  t381 = extract<23:16>(v5572)
  t382 = extract<15:8>(v5572)
  t383 = extract<63:56>(v5887)
  t384 = extract<55:48>(v5887)
  t385 = extract<47:40>(v5887)
  t386 = extract<39:32>(v5887)
  t387 = extract<31:24>(v5887)
  t388 = extract<23:16>(v5887)
  t389 = extract<15:8>(v5887)
  t390 = extract<63:56>(v6454)
  t391 = extract<55:48>(v6454)
  t392 = extract<47:40>(v6454)
  t393 = extract<39:32>(v6454)
  t394 = extract<31:24>(v6454)
  t395 = extract<23:16>(v6454)
  t396 = extract<15:8>(v6454)
  t397 = extract<63:56>(v6558)
  t398 = extract<55:48>(v6558)
  t399 = extract<47:40>(v6558)
  t400 = extract<39:32>(v6558)
  t401 = extract<31:24>(v6558)
  t402 = extract<23:16>(v6558)
  t403 = extract<15:8>(v6558)
  t404 = extract<63:56>(v6840)
  t405 = extract<55:48>(v6840)
  t406 = extract<47:40>(v6840)
  t407 = extract<39:32>(v6840)
  t408 = extract<31:24>(v6840)
  t409 = extract<23:16>(v6840)
  t410 = extract<15:8>(v6840)
  t411 = extract<63:56>(v6929)
  t412 = extract<55:48>(v6929)
  t413 = extract<47:40>(v6929)
  t414 = extract<39:32>(v6929)
  t415 = extract<31:24>(v6929)
  t416 = extract<23:16>(v6929)
  t417 = extract<15:8>(v6929)
  t418 = extract<63:56>(v6964)
  t419 = extract<55:48>(v6964)
  t420 = extract<47:40>(v6964)
  t421 = extract<39:32>(v6964)
  t422 = extract<31:24>(v6964)
  t423 = extract<23:16>(v6964)
  t424 = extract<15:8>(v6964)
  t425 = extract<63:56>(v7072)
  t426 = extract<55:48>(v7072)
  t427 = extract<47:40>(v7072)
  t428 = extract<39:32>(v7072)
  t429 = extract<31:24>(v7072)
  t430 = extract<23:16>(v7072)
  t431 = extract<15:8>(v7072)
  t432 = extract<63:56>(v7142)
  t433 = extract<55:48>(v7142)
  t434 = extract<47:40>(v7142)
  t435 = extract<39:32>(v7142)
  t436 = extract<31:24>(v7142)
  t437 = extract<23:16>(v7142)
  t438 = extract<15:8>(v7142)
  t439 = extract<63:56>(v7177)
  t440 = extract<55:48>(v7177)
  t441 = extract<47:40>(v7177)
  t442 = extract<39:32>(v7177)
  t443 = extract<31:24>(v7177)
  t444 = extract<23:16>(v7177)
  t445 = extract<15:8>(v7177)
  t446 = extract<63:56>(v9010)
  t447 = extract<55:48>(v9010)
  t448 = extract<47:40>(v9010)
  t449 = extract<39:32>(v9010)
  t450 = extract<31:24>(v9010)
  t451 = extract<23:16>(v9010)
  t452 = extract<15:8>(v9010)
  t453 = extract<63:56>(v9023)
  t454 = extract<55:48>(v9023)
  t455 = extract<47:40>(v9023)
  t456 = extract<39:32>(v9023)
  t457 = extract<31:24>(v9023)
  t458 = extract<23:16>(v9023)
  t459 = extract<15:8>(v9023)
  t460 = extract<63:56>(v9049)
  t461 = extract<55:48>(v9049)
  t462 = extract<47:40>(v9049)
  t463 = extract<39:32>(v9049)
  t464 = extract<31:24>(v9049)
  t465 = extract<23:16>(v9049)
  t466 = extract<15:8>(v9049)
  t467 = extract<63:56>(v9062)
  t468 = extract<55:48>(v9062)
  t469 = extract<47:40>(v9062)
  t470 = extract<39:32>(v9062)
  t471 = extract<31:24>(v9062)
  t472 = extract<23:16>(v9062)
  t473 = extract<15:8>(v9062)
  t474 = extract<63:56>(v9075)
  t475 = extract<55:48>(v9075)
  t476 = extract<47:40>(v9075)
  t477 = extract<39:32>(v9075)
  t478 = extract<31:24>(v9075)
  t479 = extract<23:16>(v9075)
  t480 = extract<15:8>(v9075)
  t481 = extract<63:56>(v9101)
  t482 = extract<55:48>(v9101)
  t483 = extract<47:40>(v9101)
  t484 = extract<39:32>(v9101)
  t485 = extract<31:24>(v9101)
  t486 = extract<23:16>(v9101)
  t487 = extract<15:8>(v9101)
  t488 = extract<63:56>(v9127)
  t489 = extract<55:48>(v9127)
  t490 = extract<47:40>(v9127)
  t491 = extract<39:32>(v9127)
  t492 = extract<31:24>(v9127)
  t493 = extract<23:16>(v9127)
  t494 = extract<15:8>(v9127)
  t495 = extract<63:56>(v9140)
  t496 = extract<55:48>(v9140)
  t497 = extract<47:40>(v9140)
  t498 = extract<39:32>(v9140)
  t499 = extract<31:24>(v9140)
  t500 = extract<23:16>(v9140)
  t501 = extract<15:8>(v9140)
  t502 = extract<63:56>(v8840)
  t503 = extract<55:48>(v8840)
  t504 = extract<47:40>(v8840)
  t505 = extract<39:32>(v8840)
  t506 = extract<31:24>(v8840)
  t507 = extract<23:16>(v8840)
  t508 = extract<15:8>(v8840)
  t509 = extract<63:56>(v8864)
  t510 = extract<55:48>(v8864)
  t511 = extract<47:40>(v8864)
  t512 = extract<39:32>(v8864)
  t513 = extract<31:24>(v8864)
  t514 = extract<23:16>(v8864)
  t515 = extract<15:8>(v8864)
  t516 = extract<63:56>(v9461)
  t517 = extract<55:48>(v9461)
  t518 = extract<47:40>(v9461)
  t519 = extract<39:32>(v9461)
  t520 = extract<31:24>(v9461)
  t521 = extract<23:16>(v9461)
  t522 = extract<15:8>(v9461)
  t523 = extract<7:0>(v9755)
  t524 = (0x2 * extract<7:0>(v9755))
  t525 = (0x3 * extract<7:0>(v9755))
  t526 = (0x4 * extract<7:0>(v9755))
  t527 = (0x5 * extract<7:0>(v9755))
  t528 = (0x6 * extract<7:0>(v9755))
  t529 = (0x7 * extract<7:0>(v9755))
  t530 = (0x8 * extract<7:0>(v9755))
  t531 = (0x9 * extract<7:0>(v9755))
  t532 = (0xa * extract<7:0>(v9755))
  t533 = (0xb * extract<7:0>(v9755))
  t534 = (0xc * extract<7:0>(v9755))
  t535 = (0xd * extract<7:0>(v9755))
  t536 = (0xe * extract<7:0>(v9755))
  t537 = (0xf * extract<7:0>(v9755))
  t538 = (0x10 * extract<7:0>(v9755))
  t539 = (0x11 * extract<7:0>(v9755))
  t540 = (0x12 * extract<7:0>(v9755))
  t541 = (0x13 * extract<7:0>(v9755))
  t542 = (0x14 * extract<7:0>(v9755))
  t543 = (0x15 * extract<7:0>(v9755))
  t544 = (0x16 * extract<7:0>(v9755))
  t545 = (0x17 * extract<7:0>(v9755))
  t546 = (0x18 * extract<7:0>(v9755))
  t547 = (0x19 * extract<7:0>(v9755))
  t548 = (0x1a * extract<7:0>(v9755))
  t549 = (0x1b * extract<7:0>(v9755))
  t550 = (0x1c * extract<7:0>(v9755))
  t551 = (0x1d * extract<7:0>(v9755))
  t552 = (0x1e * extract<7:0>(v9755))
  t553 = (0x1f * extract<7:0>(v9755))
  t554 = (0x20 * extract<7:0>(v9755))
  t555 = (0x21 * extract<7:0>(v9755))
  t556 = (0x22 * extract<7:0>(v9755))
  t557 = (0x23 * extract<7:0>(v9755))
  t558 = (0x24 * extract<7:0>(v9755))
  t559 = (0x25 * extract<7:0>(v9755))
  t560 = (0x26 * extract<7:0>(v9755))
  t561 = (0x27 * extract<7:0>(v9755))
  t562 = (0x28 * extract<7:0>(v9755))
  t563 = (0x29 * extract<7:0>(v9755))
  t564 = (0x2a * extract<7:0>(v9755))
  t565 = (0x2b * extract<7:0>(v9755))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801de537: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18132a276: mov rbp, rsp
    rbp = v2770;

    // 0x18132a280: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18132a28b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18132a294: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18132a29d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18132a2bf: setb r9b
    r9 = t1;

    // 0x18132a2da: mov rdi, rsi
    rdi = v2875;

    // 0x18132a2f0: mov r11, rsi
    r11 = v2896;

    // 0x18132a2f7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18132a313: setb bl
    rbx = t2;

    // 0x18132a320: mov rax, r13
    rax = v2940;

    // 0x18132a323: sub rax, rsi
    rax = t3;

    // 0x18132a326: sub rax, rcx
    rax = t4;

    // 0x18132a333: add rdx, rax
    rdx = t5;

    // 0x18132a336: mov eax, ebx
    rax = t6;

    // 0x18132a338: or al, dil
    rax = t7;

    // 0x18132a33b: mov rbx, rdi
    rbx = v2877;

    // 0x18132a341: imul rdx, rdi
    rdx = v2962;

    // 0x18132a345: add rcx, rsi
    rcx = t8;

    // 0x18132a348: add rcx, rdx
    rcx = t9;

    // 0x18132a34b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18132a360: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x18132a365: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18132a374: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18132a383: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18132a392: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x18132a39a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18132a3b8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18132a3c7: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x18132a3f1: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18132a3fd: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18132a436: mov rax, r10
    rax = v3060;

    // 0x18132a450: imul r8, r11
    r8 = v3240;

    // 0x18132a478: imul rsi, rbx
    rsi = v3279;

    // 0x18132a47f: mov rdx, r13
    rdx = v2940;

    // 0x18132a4bc: sub r8, r15
    r8 = t10;

    // 0x18132a4c9: add r11, r8
    r11 = t11;

    // 0x18132a4da: imul rsi, rcx
    rsi = v3401;

    // 0x18132a4e2: imul r11, rbx
    r11 = v3383;

    // 0x18132a4e6: add r11, r15
    r11 = t12;

    // 0x18132a4fa: mov rsi, r13
    rsi = v2940;

    // 0x18132a500: mov r11, rsi
    r11 = v3458;

    // 0x18132a513: imul rbx, rdi
    rbx = v3478;

    // 0x18132a539: mov r11, rsi
    r11 = v3458;

    // 0x18132a54c: imul rbx, rdi
    rbx = v3548;

    // 0x18132a580: mov rdi, rsi
    rdi = v3458;

    // 0x18132a593: or r9b, cl
    r9 = t13;

    // 0x18132a59a: imul r11, rdi
    r11 = v3623;

    // 0x18132a5c1: mov r11, rsi
    r11 = v3458;

    // 0x18132a5d4: imul rbx, rdi
    rbx = v3685;

    // 0x18132a600: mov r11, rsi
    r11 = v3458;

    // 0x18132a613: imul rbx, rdi
    rbx = v3749;

    // 0x18132a63f: mov r11, rsi
    r11 = v3458;

    // 0x18132a652: imul rbx, rdi
    rbx = v3813;

    // 0x18132a67e: mov r11, rsi
    r11 = v3458;

    // 0x18132a691: imul rbx, rdi
    rbx = v3877;

    // 0x18132a6bd: mov r11, rsi
    r11 = v3458;

    // 0x18132a6d0: imul rbx, rdi
    rbx = v3941;

    // 0x18132a70c: imul r11, rdi
    r11 = v4003;

    // 0x18132a72b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x18132a72f: lea eax, [rdi + 8]
    rax = t14;

    // 0x18132a738: and eax, r9d
    rax = t15;

    // 0x18132a73b: mov rsi, rdi
    rsi = v4046;

    // 0x18132a73e: mov rcx, rdi
    rcx = v4046;

    // 0x18132a741: shr rsi, 0x16
    rsi = t16;

    // 0x18132a74a: setb dil
    rdi = t17;

    // 0x18132a74e: add esi, edi
    rsi = t18;

    // 0x18132a750: mov r8, rsi
    r8 = v4090;

    // 0x18132a753: shl r8, 0x16
    r8 = t19;

    // 0x18132a757: or rax, r8
    rax = t20;

    // 0x18132a75a: mov r8, rcx
    r8 = v4063;

    // 0x18132a75d: shr r8, 0x2c
    r8 = t21;

    // 0x18132a76a: sete r11b
    r11 = t22;

    // 0x18132a76e: and r11d, edi
    r11 = t23;

    // 0x18132a771: add r11d, r8d
    r11 = t24;

    // 0x18132a774: shl r11, 0x2c
    r11 = t25;

    // 0x18132a782: and rax, r8
    rax = t26;

    // 0x18132a785: sub rax, r13
    rax = t27;

    // 0x18132a788: add rax, r11
    rax = t28;

    // 0x18132a78b: mov r15, qword ptr [rbp - 0x40]
    r15 = v2896;

    // 0x18132a78f: imul rax, r15
    rax = v4180;

    // 0x18132a7a0: mov r10, qword ptr [rbp - 0x18]
    r10 = v3211;

    // 0x18132a7a7: sub rsi, rax
    rsi = t29;

    // 0x18132a7b4: add rdi, rsi
    rdi = t30;

    // 0x18132a7b7: mov rsi, rdx
    rsi = v3312;

    // 0x18132a7ba: sub rsi, rax
    rsi = t31;

    // 0x18132a7bd: add rax, r13
    rax = t32;

    // 0x18132a7c0: mov r11, qword ptr [rbp - 0x20]
    r11 = v2980;

    // 0x18132a7c4: imul rdi, r11
    rdi = v4223;

    // 0x18132a7c8: add rax, rdi
    rax = t33;

    // 0x18132a7cb: add rsi, rcx
    rsi = t34;

    // 0x18132a7ce: sub rsi, rdi
    rsi = t35;

    // 0x18132a7d1: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4271;

    // 0x18132a7e5: mov rdi, rcx
    rdi = v4283;

    // 0x18132a7fc: or rax, rdi
    rax = v4296;

    // 0x18132a802: mov rdi, rcx
    rdi = v4283;

    // 0x18132a805: mov r9, rcx
    r9 = v4283;

    // 0x18132a81f: add rax, rdi
    rax = v4412;

    // 0x18132a832: imul rax, r15
    rax = v4420;

    // 0x18132a84c: imul rcx, r11
    rcx = v4459;

    // 0x18132a853: add rdx, r9
    rdx = v4475;

    // 0x18132a863: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2818;

    // 0x18132a867: mov rdi, rbx
    rdi = v4513;

    // 0x18132a86a: xor rdi, rsi
    rdi = t36;

    // 0x18132a86d: imul rdi, rsi
    rdi = t37;

    // 0x18132a871: mov rcx, rdi
    rcx = v4524;

    // 0x18132a874: shr rcx, 0x3c
    rcx = t38;

    // 0x18132a878: mov rax, rdi
    rax = v4524;

    // 0x18132a87b: shr rax, 0x20
    rax = t39;

    // 0x18132a87f: shr rax, cl
    rax = t40;

    // 0x18132a882: xor rax, rdi
    rax = t41;

    // 0x18132a88f: mov r11, rbx
    r11 = v4513;

    // 0x18132a892: xor r11, r8
    r11 = t42;

    // 0x18132a895: imul r11, r8
    r11 = t43;

    // 0x18132a899: mov rcx, r11
    rcx = v4571;

    // 0x18132a89c: shr rcx, 0x3c
    rcx = t44;

    // 0x18132a8a0: mov rdi, r11
    rdi = v4571;

    // 0x18132a8a3: shr rdi, 0x20
    rdi = t45;

    // 0x18132a8a7: shr rdi, cl
    rdi = t46;

    // 0x18132a8aa: imul rax, rsi
    rax = t47;

    // 0x18132a8ae: xor rdi, r11
    rdi = t48;

    // 0x18132a8b1: imul rdi, r8
    rdi = t49;

    // 0x18132a8b5: xor rdi, rax
    rdi = t50;

    // 0x18132a8c2: mov r11, rbx
    r11 = v4513;

    // 0x18132a8c5: mov r10, rbx
    r10 = v4513;

    // 0x18132a8c8: xor r11, r8
    r11 = t51;

    // 0x18132a8cb: imul r11, r8
    r11 = t52;

    // 0x18132a8cf: mov rcx, r11
    rcx = v4635;

    // 0x18132a8d2: shr rcx, 0x3c
    rcx = t53;

    // 0x18132a8d6: mov rbx, r11
    rbx = v4635;

    // 0x18132a8d9: shr rbx, 0x20
    rbx = t54;

    // 0x18132a8dd: shr rbx, cl
    rbx = t55;

    // 0x18132a8ea: add rsi, rdi
    rsi = t56;

    // 0x18132a8ed: xor rbx, r11
    rbx = t57;

    // 0x18132a8f0: imul rbx, r8
    rbx = t58;

    // 0x18132a8f4: xor rbx, rax
    rbx = t59;

    // 0x18132a901: xor r8, rbx
    r8 = t60;

    // 0x18132a90e: mov r11, r10
    r11 = v4626;

    // 0x18132a911: xor r11, rdi
    r11 = t61;

    // 0x18132a914: imul r11, rdi
    r11 = t62;

    // 0x18132a918: mov rcx, r11
    rcx = v4712;

    // 0x18132a91b: shr rcx, 0x3c
    rcx = t63;

    // 0x18132a91f: mov rbx, r11
    rbx = v4712;

    // 0x18132a922: shr rbx, 0x20
    rbx = t64;

    // 0x18132a926: shr rbx, cl
    rbx = t65;

    // 0x18132a929: xor rbx, r11
    rbx = t66;

    // 0x18132a92c: imul rbx, rdi
    rbx = t67;

    // 0x18132a930: xor rbx, rax
    rbx = t68;

    // 0x18132a93d: xor rcx, rbx
    rcx = t69;

    // 0x18132a940: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4503;

    // 0x18132a947: or rcx, r8
    rcx = t70;

    // 0x18132a94a: sete dil
    rdi = t71;

    // 0x18132a958: mov r11, r10
    r11 = v4626;

    // 0x18132a95b: xor r11, r8
    r11 = t72;

    // 0x18132a95e: imul r11, r8
    r11 = t73;

    // 0x18132a962: mov rcx, r11
    rcx = v4799;

    // 0x18132a965: shr rcx, 0x3c
    rcx = t74;

    // 0x18132a969: mov rbx, r11
    rbx = v4799;

    // 0x18132a96c: shr rbx, 0x20
    rbx = t75;

    // 0x18132a970: shr rbx, cl
    rbx = t76;

    // 0x18132a973: xor rbx, r11
    rbx = t77;

    // 0x18132a976: imul rbx, r8
    rbx = t78;

    // 0x18132a97a: xor rbx, rax
    rbx = t79;

    // 0x18132a993: sete al
    rax = t80;

    // 0x18132a996: and eax, edi
    rax = t81;

    // 0x18132a998: imul rax, rsi
    rax = t82;

    // 0x18132a99c: mov r11, rax
    r11 = v4870;

    // 0x18132a9a9: mov rax, rcx
    rax = v4856;

    // 0x18132a9ac: mov rdi, rcx
    rdi = v4856;

    // 0x18132a9af: xor rdi, rsi
    rdi = v4876;

    // 0x18132a9b6: mov rcx, rdi
    rcx = v4889;

    // 0x18132a9bd: mov rdx, rdi
    rdx = v4889;

    // 0x18132a9d1: mov r9, rax
    r9 = v4878;

    // 0x18132a9d4: mov r10, rax
    r10 = v4878;

    // 0x18132a9d7: xor r9, r8
    r9 = v4918;

    // 0x18132a9de: mov rcx, r9
    rcx = v4931;

    // 0x18132a9e5: mov rax, r9
    rax = v4931;

    // 0x18132aa0d: mov r8, rcx
    r8 = v4991;

    // 0x18132aa21: mov rsi, r10
    rsi = v4922;

    // 0x18132aa24: xor rsi, rdx
    rsi = v5011;

    // 0x18132aa2b: mov rcx, rsi
    rcx = v5022;

    // 0x18132aa32: mov rdi, rsi
    rdi = v5022;

    // 0x18132aa53: mov rsi, rcx
    rsi = v5071;

    // 0x18132aa60: mov rbx, r15
    rbx = v4188;

    // 0x18132aa73: mov rdx, r11
    rdx = v4874;

    // 0x18132aa76: neg rdx
    rdx = t83;

    // 0x18132aa79: mov r9, rdx
    r9 = v5126;

    // 0x18132aa8d: sub r15, r11
    r15 = t84;

    // 0x18132aa90: add r15, 0x272b
    r15 = t85;

    // 0x18132aa97: imul r15, rcx
    r15 = v5157;

    // 0x18132aa9b: mov rcx, r8
    rcx = v4998;

    // 0x18132aaa1: sete dl
    rdx = t86;

    // 0x18132aab2: mov rdi, r10
    rdi = v4922;

    // 0x18132aab5: xor rdi, rsi
    rdi = v5180;

    // 0x18132aabc: mov rcx, rdi
    rcx = v5202;

    // 0x18132aac3: mov r8, rdi
    r8 = v5202;

    // 0x18132aad4: mov rcx, rbx
    rcx = v5093;

    // 0x18132aafd: mov rbx, rdx
    rbx = v5284;

    // 0x18132ab0e: mov rsi, r10
    rsi = v4922;

    // 0x18132ab11: xor rsi, rdx
    rsi = v5304;

    // 0x18132ab18: mov rcx, rsi
    rcx = v5315;

    // 0x18132ab1f: mov rdi, rsi
    rdi = v5315;

    // 0x18132ab33: mov r11, r9
    r11 = v5134;

    // 0x18132ab36: sub r11, r15
    r11 = t87;

    // 0x18132ab4a: add rax, r11
    rax = t88;

    // 0x18132ab4d: add rax, rdi
    rax = t89;

    // 0x18132ab50: mov r12, rax
    r12 = v5393;

    // 0x18132ab5d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3140;

    // 0x18132ab61: mov r8, rdx
    r8 = v5405;

    // 0x18132ab64: xor r8, rdi
    r8 = v5403;

    // 0x18132ab6b: mov rcx, r8
    rcx = v5416;

    // 0x18132ab72: mov rax, r8
    rax = v5416;

    // 0x18132ab86: mov r10, rdx
    r10 = v5405;

    // 0x18132ab89: mov rsi, rdx
    rsi = v5405;

    // 0x18132ab8c: xor r10, r9
    r10 = v5445;

    // 0x18132ab93: mov rcx, r10
    rcx = v5458;

    // 0x18132ab9a: mov rdx, r10
    rdx = v5458;

    // 0x18132abbd: mov r13, r14
    r13 = v2831;

    // 0x18132abc0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2980;

    // 0x18132abc6: sub r11, r12
    r11 = v5364;

    // 0x18132abd3: add rdi, r11
    rdi = t90;

    // 0x18132abdd: imul rdi, rcx
    rdi = v5547;

    // 0x18132abe1: mov r14, rdi
    r14 = v5568;

    // 0x18132ac02: mov r8, rsi
    r8 = v5449;

    // 0x18132ac05: xor r8, rax
    r8 = v5594;

    // 0x18132ac0c: mov rcx, r8
    rcx = v5605;

    // 0x18132ac13: mov r9, r8
    r9 = v5605;

    // 0x18132ac48: mov r8, rsi
    r8 = v5449;

    // 0x18132ac4b: mov r10, rsi
    r10 = v5449;

    // 0x18132ac4e: xor r8, rdi
    r8 = v5674;

    // 0x18132ac55: mov rcx, r8
    rcx = v5687;

    // 0x18132ac5c: mov r9, r8
    r9 = v5687;

    // 0x18132ac63: shr r9, cl
    r9 = v5702;

    // 0x18132ac90: mov rsi, rcx
    rsi = v5761;

    // 0x18132aca1: mov rdi, r10
    rdi = v5678;

    // 0x18132aca4: xor rdi, rax
    rdi = v5781;

    // 0x18132acab: mov rcx, rdi
    rcx = v5792;

    // 0x18132acb2: mov r8, rdi
    r8 = v5792;

    // 0x18132accd: lea rax, [r11 + r8]
    rax = t91;

    // 0x18132acd1: mov rcx, r14
    rcx = v5572;

    // 0x18132acdb: sub rax, r14
    rax = t92;

    // 0x18132ace8: add r14, rax
    r14 = t93;

    // 0x18132acef: lea rdx, [rcx + r14]
    rdx = v5852;

    // 0x18132acf7: mov rax, r11
    rax = v5537;

    // 0x18132acfa: sub rax, rdx
    rax = t94;

    // 0x18132ad07: mov r12, qword ptr [rbp - 0x30]
    r12 = v4283;

    // 0x18132ad0b: mov rbx, r12
    rbx = v5912;

    // 0x18132ad0e: xor rbx, r9
    rbx = v5910;

    // 0x18132ad15: mov rcx, rbx
    rcx = v5923;

    // 0x18132ad1c: mov rdx, rbx
    rdx = v5923;

    // 0x18132ad30: add r8, rax
    r8 = t95;

    // 0x18132ad44: mov rbx, r12
    rbx = v5912;

    // 0x18132ad47: xor rbx, r9
    rbx = v5973;

    // 0x18132ad4e: mov rcx, rbx
    rcx = v5984;

    // 0x18132ad55: mov rsi, rbx
    rsi = v5984;

    // 0x18132ad66: mov rax, r13
    rax = v5526;

    // 0x18132ad76: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3351;

    // 0x18132ad87: imul r8, rax
    r8 = v5954;

    // 0x18132adb3: mov rax, r12
    rax = v5912;

    // 0x18132adb6: xor rax, rdx
    rax = v6109;

    // 0x18132adbd: mov rcx, rax
    rcx = v6120;

    // 0x18132adc4: mov r9, rax
    r9 = v6120;

    // 0x18132adf5: mov r9, r12
    r9 = v5912;

    // 0x18132adf8: xor r9, rbx
    r9 = v6183;

    // 0x18132adff: mov rcx, r9
    rcx = v6194;

    // 0x18132ae06: mov rdx, r9
    rdx = v6194;

    // 0x18132ae40: xor r12, rdx
    r12 = v6276;

    // 0x18132ae47: mov rcx, r12
    rcx = v6285;

    // 0x18132ae4e: mov rdi, r12
    rdi = v6285;

    // 0x18132ae69: add r11, rdi
    r11 = t96;

    // 0x18132ae6c: sub r11, qword ptr [rbp - 0xe8]
    r11 = t97;

    // 0x18132ae73: sub r11, r14
    r11 = v6351;

    // 0x18132ae76: sub r11, r8
    r11 = t98;

    // 0x18132ae83: add rax, r11
    rax = t99;

    // 0x18132ae86: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x18132ae8d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4874;

    // 0x18132ae94: add rcx, rdx
    rcx = t100;

    // 0x18132ae97: add r15, rcx
    r15 = t101;

    // 0x18132ae9a: add r15, qword ptr [rbp - 0x68]
    r15 = v6397;

    // 0x18132ae9e: add r15, qword ptr [rbp - 0x60]
    r15 = t102;

    // 0x18132aea2: add r15, r8
    r15 = t103;

    // 0x18132aeaf: add rcx, r15
    rcx = t104;

    // 0x18132aebc: mov r11, rdx
    r11 = v6441;

    // 0x18132aebf: add rcx, rax
    rcx = v6431;

    // 0x18132aec6: mov cl, byte ptr [rbp - 1]
    rcx = t105;

    // 0x18132aec9: or cl, byte ptr [rbp - 0x58]
    rcx = t105;

    // 0x18132aed4: or cl, al
    rcx = t105;

    // 0x18132aede: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3843;

    // 0x18132aee5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2805;

    // 0x18132aee9: sub rdx, rcx
    rdx = t106;

    // 0x18132aeec: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6055;

    // 0x18132aefb: or rsi, r11
    rsi = v6541;

    // 0x18132aefe: mov rax, rdx
    rax = v6522;

    // 0x18132af01: imul rax, rsi
    rax = v6550;

    // 0x18132af05: mov r12, rsi
    r12 = v6543;

    // 0x18132af08: add rax, rcx
    rax = t107;

    // 0x18132af19: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5526;

    // 0x18132af23: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x18132af27: sub rax, rcx
    rax = t108;

    // 0x18132af34: add rdx, rax
    rdx = t109;

    // 0x18132af44: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5260;

    // 0x18132af5e: or rcx, r11
    rcx = v6452;

    // 0x18132af65: mov r14, rcx
    r14 = v6645;

    // 0x18132af6c: add rdx, rax
    rdx = v6610;

    // 0x18132af73: mov r15, qword ptr [rbp - 0x148]
    r15 = v3034;

    // 0x18132af7a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3019;

    // 0x18132af81: sub r8, r15
    r8 = t110;

    // 0x18132af84: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5555;

    // 0x18132af88: or rdx, qword ptr [rbp - 0x20]
    rdx = v6700;

    // 0x18132afaa: or rcx, rdx
    rcx = v6702;

    // 0x18132afad: mov rdx, rcx
    rdx = v6754;

    // 0x18132afb0: imul rdx, r8
    rdx = v6692;

    // 0x18132afb4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2911;

    // 0x18132afbb: mov rsi, rdi
    rsi = v6767;

    // 0x18132afbe: sub rsi, r15
    rsi = t111;

    // 0x18132afc1: sub rsi, rdx
    rsi = t112;

    // 0x18132afc4: sub r8, rdx
    r8 = t113;

    // 0x18132afc7: add rdx, r15
    rdx = t114;

    // 0x18132afca: imul rsi, r10
    rsi = v6779;

    // 0x18132afce: add rdx, rsi
    rdx = t115;

    // 0x18132afd1: sub r8, rsi
    r8 = t116;

    // 0x18132afd4: mov rsi, r8
    rsi = v6815;

    // 0x18132afdf: add rsi, rdx
    rsi = v6807;

    // 0x18132afe9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3021;

    // 0x18132aff0: sub rdx, rdi
    rdx = t117;

    // 0x18132aff3: imul rcx, rdx
    rcx = v6861;

    // 0x18132aff7: sub rax, rdi
    rax = t118;

    // 0x18132affa: sub rax, rcx
    rax = t119;

    // 0x18132affd: sub rdx, rcx
    rdx = t120;

    // 0x18132b000: add rcx, rdi
    rcx = t121;

    // 0x18132b003: imul rax, r10
    rax = v6881;

    // 0x18132b007: add rcx, rax
    rcx = t122;

    // 0x18132b00a: sub rdx, rax
    rdx = t123;

    // 0x18132b011: add rdx, rcx
    rdx = v6909;

    // 0x18132b01b: mov rax, qword ptr [rbp - 0xa0]
    rax = v3047;

    // 0x18132b022: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4283;

    // 0x18132b026: sub rax, rcx
    rax = v6948;

    // 0x18132b029: imul rax, r12
    rax = v6952;

    // 0x18132b02d: add rax, rcx
    rax = v6960;

    // 0x18132b044: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3062;

    // 0x18132b04b: sub rdx, rax
    rdx = t124;

    // 0x18132b058: add rcx, rdx
    rcx = t125;

    // 0x18132b06c: add rdx, rcx
    rdx = v7014;

    // 0x18132b073: mov rax, rdi
    rax = v6767;

    // 0x18132b076: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3715;

    // 0x18132b07d: sub rax, rcx
    rax = t126;

    // 0x18132b084: imul rax, r12
    rax = v7049;

    // 0x18132b088: add rax, rcx
    rax = t127;

    // 0x18132b092: mov rax, qword ptr [rbp - 0xa8]
    rax = v3075;

    // 0x18132b099: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3971;

    // 0x18132b0a3: imul rax, r12
    rax = v7095;

    // 0x18132b0b1: mov rax, qword ptr [rbp - 0xb0]
    rax = v3088;

    // 0x18132b0b8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3907;

    // 0x18132b0bf: sub rax, rcx
    rax = t128;

    // 0x18132b0c2: imul rax, r12
    rax = v7130;

    // 0x18132b0c6: add rax, rcx
    rax = t129;

    // 0x18132b0d0: mov rax, qword ptr [rbp - 0xb8]
    rax = v3101;

    // 0x18132b0d7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4033;

    // 0x18132b0de: sub rax, rcx
    rax = t130;

    // 0x18132b0e1: imul rax, r12
    rax = v7165;

    // 0x18132b0e5: add rax, rcx
    rax = t131;

    // 0x18132b0f9: mov r8, qword ptr [rbp - 0x160]
    r8 = v3114;

    // 0x18132b108: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3127;

    // 0x18132b113: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3351;

    // 0x18132b11e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6096;

    // 0x18132b12e: or rax, rdx
    rax = v7249;

    // 0x18132b131: or rax, r9
    rax = v7258;

    // 0x18132b134: imul rdi, rax
    rdi = v7214;

    // 0x18132b138: mul r8
    rax = v7202;

    // 0x18132b13b: or rdx, rdi
    rdx = v7272;

    // 0x18132b14c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4922;

    // 0x18132b150: mov rcx, rdi
    rcx = v7326;

    // 0x18132b161: mov rax, rcx
    rax = v7330;

    // 0x18132b167: mov r8, rax
    r8 = v7341;

    // 0x18132b171: add rsi, rdx
    rsi = v7342;

    // 0x18132b181: mov rcx, rax
    rcx = v7362;

    // 0x18132b188: sub rcx, rax
    rcx = v7371;

    // 0x18132b198: add rdx, rcx
    rdx = v7378;

    // 0x18132b19b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5284;

    // 0x18132b19f: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5095;

    // 0x18132b1a6: add rax, r8
    rax = v7346;

    // 0x18132b1e6: mov r8, rax
    r8 = v7410;

    // 0x18132b2d1: mov r11, qword ptr [rbp - 0x48]
    r11 = v3140;

    // 0x18132b2d5: sub r10, r11
    r10 = v7869;

    // 0x18132b2db: imul r10, rcx
    r10 = v7886;

    // 0x18132b2e9: mov rax, r15
    rax = v6688;

    // 0x18132b2ec: xor rax, rsi
    rax = t132;

    // 0x18132b2ef: imul rax, rsi
    rax = t133;

    // 0x18132b2f3: mov rcx, rax
    rcx = v7909;

    // 0x18132b2f6: shr rcx, 0x3c
    rcx = t134;

    // 0x18132b2fa: mov rdx, rax
    rdx = v7909;

    // 0x18132b2fd: shr rdx, 0x20
    rdx = t135;

    // 0x18132b301: shr rdx, cl
    rdx = t136;

    // 0x18132b304: xor rdx, rax
    rdx = t137;

    // 0x18132b311: mov r8, r15
    r8 = v6688;

    // 0x18132b314: xor r8, rdi
    r8 = t138;

    // 0x18132b317: imul r8, rdi
    r8 = t139;

    // 0x18132b31b: mov rcx, r8
    rcx = v7956;

    // 0x18132b31e: shr rcx, 0x3c
    rcx = t140;

    // 0x18132b322: mov rax, r8
    rax = v7956;

    // 0x18132b325: shr rax, 0x20
    rax = t141;

    // 0x18132b329: shr rax, cl
    rax = t142;

    // 0x18132b32c: imul rdx, rsi
    rdx = t143;

    // 0x18132b330: xor rax, r8
    rax = t144;

    // 0x18132b333: imul rax, rdi
    rax = t145;

    // 0x18132b337: xor rdx, rax
    rdx = t146;

    // 0x18132b344: mov rdi, r15
    rdi = v6688;

    // 0x18132b347: xor rdi, rsi
    rdi = t147;

    // 0x18132b34a: imul rdi, rsi
    rdi = t148;

    // 0x18132b34e: mov rcx, rdi
    rcx = v8018;

    // 0x18132b351: shr rcx, 0x3c
    rcx = t149;

    // 0x18132b355: mov r8, rdi
    r8 = v8018;

    // 0x18132b358: shr r8, 0x20
    r8 = t150;

    // 0x18132b35c: shr r8, cl
    r8 = t151;

    // 0x18132b369: xor rcx, rdx
    rcx = t152;

    // 0x18132b36c: xor r8, rdi
    r8 = t153;

    // 0x18132b36f: imul r8, rsi
    r8 = t154;

    // 0x18132b373: xor r8, rax
    r8 = t155;

    // 0x18132b380: xor rdx, r8
    rdx = t156;

    // 0x18132b383: or rdx, rcx
    rdx = t157;

    // 0x18132b390: mov r8, r15
    r8 = v6688;

    // 0x18132b393: xor r8, rsi
    r8 = t158;

    // 0x18132b396: imul r8, rsi
    r8 = t159;

    // 0x18132b39a: mov rcx, r8
    rcx = v8101;

    // 0x18132b39d: shr rcx, 0x3c
    rcx = t160;

    // 0x18132b3a1: mov rdi, r8
    rdi = v8101;

    // 0x18132b3a4: shr rdi, 0x20
    rdi = t161;

    // 0x18132b3a8: shr rdi, cl
    rdi = t162;

    // 0x18132b3ab: xor rdi, r8
    rdi = t163;

    // 0x18132b3ae: imul rdi, rsi
    rdi = t164;

    // 0x18132b3b2: xor rdi, rax
    rdi = t165;

    // 0x18132b3bf: xor rax, rdi
    rax = t166;

    // 0x18132b3c4: or rax, rdx
    rax = t167;

    // 0x18132b3c7: setne sil
    rsi = t168;

    // 0x18132b3cb: mov rcx, r11
    rcx = v7876;

    // 0x18132b3ce: mov rax, r11
    rax = v7876;

    // 0x18132b3d7: add rcx, r10
    rcx = v7894;

    // 0x18132b3de: sub rsi, rcx
    rsi = t169;

    // 0x18132b3e1: add rsi, rax
    rsi = v8203;

    // 0x18132b3e4: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8211;

    // 0x18132b3ef: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4922;

    // 0x18132b418: mov rdi, rcx
    rdi = v8225;

    // 0x18132b427: mov r9, rcx
    r9 = v8225;

    // 0x18132b45d: mov rax, rdx
    rax = v8402;

    // 0x18132b482: mov r8, r14
    r8 = v8450;

    // 0x18132b493: mov r13, r12
    r13 = v8471;

    // 0x18132b4dc: mov r12, rcx
    r12 = v8225;

    // 0x18132b4df: mov rax, rcx
    rax = v8225;

    // 0x18132b53d: mov rax, rcx
    rax = v8751;

    // 0x18132b544: mov r9, qword ptr [rbp - 0x48]
    r9 = v8184;

    // 0x18132b548: add r9, rsi
    r9 = t170;

    // 0x18132b54b: mov rdi, rdx
    rdi = v8542;

    // 0x18132b54e: sub rdi, r9
    rdi = t171;

    // 0x18132b551: add rdi, rax
    rdi = t172;

    // 0x18132b554: add rsi, r10
    rsi = t173;

    // 0x18132b557: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6055;

    // 0x18132b55e: imul rdi, r14
    rdi = v8788;

    // 0x18132b562: add rsi, rdi
    rsi = t174;

    // 0x18132b565: add rdi, r9
    rdi = t175;

    // 0x18132b568: neg rsi
    rsi = t176;

    // 0x18132b56b: mov r13, qword ptr [rbp - 0x60]
    r13 = v6452;

    // 0x18132b573: add rdi, rsi
    rdi = v8818;

    // 0x18132b576: mov r10, qword ptr [rbp - 0x178]
    r10 = v3153;

    // 0x18132b57d: mov rax, qword ptr [rbp - 0x170]
    rax = v3779;

    // 0x18132b584: sub r10, rax
    r10 = t177;

    // 0x18132b587: imul r10, qword ptr [rbp - 0x58]
    r10 = v8852;

    // 0x18132b58c: add r10, rax
    r10 = t178;

    // 0x18132b5d7: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x18132b5de: mov r11, qword ptr [rbp - 0x68]
    r11 = v6454;

    // 0x18132b5e6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6558;

    // 0x18132b5ef: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6669;

    // 0x18132b5f8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6840;

    // 0x18132b604: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6929;

    // 0x18132b613: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6964;

    // 0x18132b622: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7026;

    // 0x18132b62e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7072;

    // 0x18132b63d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7107;

    // 0x18132b64c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7142;

    // 0x18132b65b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7177;

    // 0x18132b66a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7288;

    // 0x18132b676: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7307;

    // 0x18132b6b2: mov rax, qword ptr [rbp - 0x180]
    rax = v3166;

    // 0x18132b6c1: add rax, rcx
    rax = v9242;

    // 0x18132b6d6: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5526;

    // 0x18132b6e0: mov rax, qword ptr [rbp - 0x80]
    rax = v4922;

    // 0x18132b705: mov r10, qword ptr [rbp - 0x18]
    r10 = v6702;

    // 0x18132b709: imul rdx, r10
    rdx = v9305;

    // 0x18132b70d: mov r8, qword ptr [rbp - 0x188]
    r8 = v3004;

    // 0x18132b714: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x18132b73c: add rcx, rsi
    rcx = v9377;

    // 0x18132b761: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5126;

    // 0x18132b768: sub rcx, rax
    rcx = t179;

    // 0x18132b76b: add rdx, rcx
    rdx = t180;

    // 0x18132b77b: imul rdx, r10
    rdx = v9429;

    // 0x18132b77f: mov rax, qword ptr [rbp - 0xd0]
    rax = v4874;

    // 0x18132b786: add rax, rcx
    rax = t181;

    // 0x18132b789: add rax, rdx
    rax = t182;

    // 0x18132b7aa: add rax, rcx
    rax = v9439;

    // 0x18132b7c5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5095;

    // 0x18132b7cc: imul rax, rdi
    rax = v9521;

    // 0x18132b7da: imul rdi, rcx
    rdi = v9529;

    // 0x18132b7f0: sub rdi, rcx
    rdi = v9531;

    // 0x18132b800: imul rdx, r10
    rdx = v9559;

    // 0x18132b814: imul rsi, r14
    rsi = v9581;

    // 0x18132b81b: mov r9, rdi
    r9 = v9593;

    // 0x18132b832: add rax, rcx
    rax = v9617;

    // 0x18132b83b: add rax, rdi
    rax = v9641;

    // 0x18132b84b: add rcx, r11
    rcx = t183;

    // 0x18132b855: pop rbp
    rbp = v2057;

    // 0x1803e7d50: mov rsp, r12
    rsp = v9008;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9023;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9036;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9049;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9062;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9075;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9088;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9101;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9114;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9127;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9140;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8840;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8864;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9263;

    // 0x1803e7d60: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee7f = t191;
    *(uint8_t*)0x7fff001fee7e = t192;
    *(uint8_t*)0x7fff001fee7d = t193;
    *(uint8_t*)0x7fff001fee7c = t194;
    *(uint8_t*)0x7fff001fee7b = t195;
    *(uint8_t*)0x7fff001fee7a = t196;
    *(uint8_t*)0x7fff001fee79 = t197;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001feebf = t205;
    *(uint8_t*)0x7fff001feebe = t206;
    *(uint8_t*)0x7fff001feebd = t207;
    *(uint8_t*)0x7fff001feebc = t208;
    *(uint8_t*)0x7fff001feebb = t209;
    *(uint8_t*)0x7fff001feeba = t210;
    *(uint8_t*)0x7fff001feeb9 = t211;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t212;
    *(uint8_t*)0x7fff001feec6 = t213;
    *(uint8_t*)0x7fff001feec5 = t214;
    *(uint8_t*)0x7fff001feec4 = t215;
    *(uint8_t*)0x7fff001feec3 = t216;
    *(uint8_t*)0x7fff001feec2 = t217;
    *(uint8_t*)0x7fff001feec1 = t218;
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
    *(uint8_t*)0x7fff001feee7 = t219;
    *(uint8_t*)0x7fff001feee6 = t220;
    *(uint8_t*)0x7fff001feee5 = t221;
    *(uint8_t*)0x7fff001feee4 = t222;
    *(uint8_t*)0x7fff001feee3 = t223;
    *(uint8_t*)0x7fff001feee2 = t224;
    *(uint8_t*)0x7fff001feee1 = t225;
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
    *(uint8_t*)0x7fff001feeff = t226;
    *(uint8_t*)0x7fff001feefe = t227;
    *(uint8_t*)0x7fff001feefd = t228;
    *(uint8_t*)0x7fff001feefc = t229;
    *(uint8_t*)0x7fff001feefb = t230;
    *(uint8_t*)0x7fff001feefa = t231;
    *(uint8_t*)0x7fff001feef9 = t232;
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
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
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
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef7f = t254;
    *(uint8_t*)0x7fff001fef7e = t255;
    *(uint8_t*)0x7fff001fef7d = t256;
    *(uint8_t*)0x7fff001fef7c = t257;
    *(uint8_t*)0x7fff001fef7b = t258;
    *(uint8_t*)0x7fff001fef7a = t259;
    *(uint8_t*)0x7fff001fef79 = t260;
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
    *(uint8_t*)0x7fff001fefbf = t261;
    *(uint8_t*)0x7fff001fefbe = t262;
    *(uint8_t*)0x7fff001fefbd = t263;
    *(uint8_t*)0x7fff001fefbc = t264;
    *(uint8_t*)0x7fff001fefbb = t265;
    *(uint8_t*)0x7fff001fefba = t266;
    *(uint8_t*)0x7fff001fefb9 = t267;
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

    // 0x1803bf8cb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801de548: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801de559: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18132a275: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18132a284: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xdd;
    *(uint8_t*)0x7fff001fed56 = 0x3b;
    *(uint8_t*)0x7fff001fed55 = 0x6f;
    *(uint8_t*)0x7fff001fed54 = 0x52;
    *(uint8_t*)0x7fff001fed53 = 0xfc;
    *(uint8_t*)0x7fff001fed52 = 0xec;
    *(uint8_t*)0x7fff001fed51 = 0xb5;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x18132a290: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x18132a299: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t275;
    *(uint8_t*)0x7fff001fedfe = t276;
    *(uint8_t*)0x7fff001fedfd = t277;
    *(uint8_t*)0x7fff001fedfc = t278;
    *(uint8_t*)0x7fff001fedfb = t279;
    *(uint8_t*)0x7fff001fedfa = t280;
    *(uint8_t*)0x7fff001fedf9 = t281;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x18132a2bc: cmp r14, rax
    *(bytes<0>*)<sym> = 0x58d1328c5861e739;

    // 0x18132a2d3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x58d1328c5861e73a;

    // 0x18132a2e9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x771ca6bfe00211ee;

    // 0x18132a2f3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2896;

    // 0x18132a2ff: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t282;
    *(uint8_t*)0x7fff001feda6 = t283;
    *(uint8_t*)0x7fff001feda5 = t284;
    *(uint8_t*)0x7fff001feda4 = t285;
    *(uint8_t*)0x7fff001feda3 = t286;
    *(uint8_t*)0x7fff001feda2 = t287;
    *(uint8_t*)0x7fff001feda1 = t288;
    *(uint64_t*)0x7fff001feda0 = v2911;

    // 0x18132a310: cmp r14, rax
    *(bytes<0>*)<sym> = 0x771ca6bfe00211ed;

    // 0x18132a316: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18132a336: mov eax, ebx
    *(bytes<0>*)<sym> = t289;

    // 0x18132a350: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3004;

    // 0x18132a36d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t290;
    *(uint8_t*)0x7fff001fed9e = t291;
    *(uint8_t*)0x7fff001fed9d = t292;
    *(uint8_t*)0x7fff001fed9c = t293;
    *(uint8_t*)0x7fff001fed9b = t294;
    *(uint8_t*)0x7fff001fed9a = t295;
    *(uint8_t*)0x7fff001fed99 = t296;
    *(uint64_t*)0x7fff001fed98 = v3021;

    // 0x18132a37c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t297;
    *(uint8_t*)0x7fff001fecee = t298;
    *(uint8_t*)0x7fff001feced = t299;
    *(uint8_t*)0x7fff001fecec = t300;
    *(uint8_t*)0x7fff001feceb = t301;
    *(uint8_t*)0x7fff001fecea = t302;
    *(uint8_t*)0x7fff001fece9 = t303;
    *(uint64_t*)0x7fff001fece8 = v3034;

    // 0x18132a38b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v3047;

    // 0x18132a3a2: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t311;
    *(uint8_t*)0x7fff001fecde = t312;
    *(uint8_t*)0x7fff001fecdd = t313;
    *(uint8_t*)0x7fff001fecdc = t314;
    *(uint8_t*)0x7fff001fecdb = t315;
    *(uint8_t*)0x7fff001fecda = t316;
    *(uint8_t*)0x7fff001fecd9 = t317;
    *(uint64_t*)0x7fff001fecd8 = v3062;

    // 0x18132a3b1: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3075;

    // 0x18132a3c0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t318;
    *(uint8_t*)0x7fff001fed86 = t319;
    *(uint8_t*)0x7fff001fed85 = t320;
    *(uint8_t*)0x7fff001fed84 = t321;
    *(uint8_t*)0x7fff001fed83 = t322;
    *(uint8_t*)0x7fff001fed82 = t323;
    *(uint8_t*)0x7fff001fed81 = t324;
    *(uint64_t*)0x7fff001fed80 = v3088;

    // 0x18132a3cf: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t325;
    *(uint8_t*)0x7fff001fed7e = t326;
    *(uint8_t*)0x7fff001fed7d = t327;
    *(uint8_t*)0x7fff001fed7c = t328;
    *(uint8_t*)0x7fff001fed7b = t329;
    *(uint8_t*)0x7fff001fed7a = t330;
    *(uint8_t*)0x7fff001fed79 = t331;
    *(uint64_t*)0x7fff001fed78 = v3101;

    // 0x18132a3de: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3114;

    // 0x18132a3ed: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3127;

    // 0x18132a3f9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3140;

    // 0x18132a405: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t332;
    *(uint8_t*)0x7fff001fecbe = t333;
    *(uint8_t*)0x7fff001fecbd = t334;
    *(uint8_t*)0x7fff001fecbc = t335;
    *(uint8_t*)0x7fff001fecbb = t336;
    *(uint8_t*)0x7fff001fecba = t337;
    *(uint8_t*)0x7fff001fecb9 = t338;
    *(uint64_t*)0x7fff001fecb8 = v3153;

    // 0x18132a414: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3166;

    // 0x18132a43f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3211;

    // 0x18132a474: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2980;

    // 0x18132a48f: cmp r14, r8
    *(bytes<0>*)<sym> = 0x17d3dcf14446b1d1;

    // 0x18132a4a2: cmp r14, r8
    *(bytes<0>*)<sym> = 0x17d3dcf14446b1d2;

    // 0x18132a4b5: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t339;
    *(uint8_t*)0x7fff001fedae = t340;
    *(uint8_t*)0x7fff001fedad = t341;
    *(uint8_t*)0x7fff001fedac = t342;
    *(uint8_t*)0x7fff001fedab = t343;
    *(uint8_t*)0x7fff001fedaa = t344;
    *(uint8_t*)0x7fff001feda9 = t345;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x18132a4de: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3351;

    // 0x18132a4e9: mov qword ptr [rsi + r8], r11
    *(uint8_t*)0x7fff001fec97 = t346;
    *(uint8_t*)0x7fff001fec96 = t347;
    *(uint8_t*)0x7fff001fec95 = t348;
    *(uint8_t*)0x7fff001fec94 = t349;
    *(uint8_t*)0x7fff001fec93 = t350;
    *(uint8_t*)0x7fff001fec92 = t351;
    *(uint8_t*)0x7fff001fec91 = t352;
    *(uint64_t*)0x7fff001fec90 = v3428;

    // 0x18132a527: movups xmmword ptr [r11 + r8], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x18132a56f: mov dword ptr [r11 + r8], edi
    *(uint8_t*)0x7fff001fec93 = 0x9a;
    *(uint8_t*)0x7fff001fec92 = 0xcb;
    *(uint8_t*)0x7fff001fec91 = 0xe2;
    *(uint32_t*)0x7fff001fec90 = 0x9acbe2c4;

    // 0x18132a5ec: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x9a;
    *(uint8_t*)0x7fff001fecfa = 0xcb;
    *(uint8_t*)0x7fff001fecf9 = 0xe2;
    *(uint64_t*)0x7fff001fecf8 = v3715;

    // 0x18132a62b: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x9a;
    *(uint8_t*)0x7fff001fecc2 = 0xcb;
    *(uint8_t*)0x7fff001fecc1 = 0xe2;
    *(uint64_t*)0x7fff001fecc0 = v3779;

    // 0x18132a66a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x9a;
    *(uint8_t*)0x7fff001fed22 = 0xcb;
    *(uint8_t*)0x7fff001fed21 = 0xe2;
    *(uint64_t*)0x7fff001fed20 = v3843;

    // 0x18132a6a9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x9a;
    *(uint8_t*)0x7fff001fed02 = 0xcb;
    *(uint8_t*)0x7fff001fed01 = 0xe2;
    *(uint64_t*)0x7fff001fed00 = v3907;

    // 0x18132a6e8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x9a;
    *(uint8_t*)0x7fff001fed0a = 0xcb;
    *(uint8_t*)0x7fff001fed09 = 0xe2;
    *(uint64_t*)0x7fff001fed08 = v3971;

    // 0x18132a724: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x9a;
    *(uint8_t*)0x7fff001fed12 = 0xcb;
    *(uint8_t*)0x7fff001fed11 = 0xe2;
    *(uint64_t*)0x7fff001fed10 = v4033;

    // 0x18132a72f: lea eax, [rdi + 8]
    *(bytes<0>*)<sym> = t353;

    // 0x18132a738: and eax, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x18132a747: cmp eax, 8
    *(bytes<0>*)<sym> = t355;

    // 0x18132a74e: add esi, edi
    *(bytes<0>*)<sym> = t356;

    // 0x18132a764: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t357;

    // 0x18132a76e: and r11d, edi
    *(bytes<0>*)<sym> = t358;

    // 0x18132a771: add r11d, r8d
    *(bytes<0>*)<sym> = t359;

    // 0x18132a7f1: cmp eax, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18132a808: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4283;

    // 0x18132a810: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132a987: cmp rbx, rax
    *(bytes<0>*)<sym> = t360;

    // 0x18132a996: and eax, edi
    *(bytes<0>*)<sym> = t361;

    // 0x18132aa10: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x8d;
    *(uint8_t*)0x7fff001fed36 = 0x8b;
    *(uint8_t*)0x7fff001fed35 = 0xc4;
    *(uint8_t*)0x7fff001fed34 = 0xa5;
    *(uint8_t*)0x7fff001fed33 = 0x21;
    *(uint8_t*)0x7fff001fed32 = 0xc5;
    *(uint8_t*)0x7fff001fed31 = 0x66;
    *(uint64_t*)0x7fff001fed30 = v4991;

    // 0x18132aa56: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xc9;
    *(uint8_t*)0x7fff001fed2e = 0x3c;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x8a;
    *(uint8_t*)0x7fff001fed29 = 0x1d;
    *(uint64_t*)0x7fff001fed28 = v5071;

    // 0x18132aa65: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5095;

    // 0x18132aa6c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t362;
    *(uint8_t*)0x7fff001fed66 = t363;
    *(uint8_t*)0x7fff001fed65 = t364;
    *(uint8_t*)0x7fff001fed64 = t365;
    *(uint8_t*)0x7fff001fed63 = t366;
    *(uint8_t*)0x7fff001fed62 = t367;
    *(uint8_t*)0x7fff001fed61 = t368;
    *(uint64_t*)0x7fff001fed60 = v4874;

    // 0x18132aa7c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t369;
    *(uint8_t*)0x7fff001fecce = t370;
    *(uint8_t*)0x7fff001feccd = t371;
    *(uint8_t*)0x7fff001feccc = t372;
    *(uint8_t*)0x7fff001feccb = t373;
    *(uint8_t*)0x7fff001fecca = t374;
    *(uint8_t*)0x7fff001fecc9 = t375;
    *(uint64_t*)0x7fff001fecc8 = v5126;

    // 0x18132aaae: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4922;

    // 0x18132aae9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xd0;
    *(uint8_t*)0x7fff001fed3e = 0x5e;
    *(uint8_t*)0x7fff001fed3d = 0x41;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0x1a;
    *(uint8_t*)0x7fff001fed3a = 0x4d;
    *(uint8_t*)0x7fff001fed39 = 0x93;
    *(uint64_t*)0x7fff001fed38 = v5260;

    // 0x18132ab00: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5284;

    // 0x18132ab39: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x18132abb6: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5509;

    // 0x18132abd9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5555;

    // 0x18132ac34: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18132ac7c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9d8817c33afb3dae;

    // 0x18132ac87: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18132ac93: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5761;

    // 0x18132acc6: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0x2e;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x66;
    *(uint8_t*)0x7fff001fecf3 = 0x38;
    *(uint8_t*)0x7fff001fecf2 = 0x1a;
    *(uint8_t*)0x7fff001fecf1 = 0xdf;
    *(uint64_t*)0x7fff001fecf0 = v5832;

    // 0x18132acd4: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t376;
    *(uint8_t*)0x7fff001fed4e = t377;
    *(uint8_t*)0x7fff001fed4d = t378;
    *(uint8_t*)0x7fff001fed4c = t379;
    *(uint8_t*)0x7fff001fed4b = t380;
    *(uint8_t*)0x7fff001fed4a = t381;
    *(uint8_t*)0x7fff001fed49 = t382;
    *(uint64_t*)0x7fff001fed48 = v5572;

    // 0x18132acf3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t383;
    *(uint8_t*)0x7fff001fedd6 = t384;
    *(uint8_t*)0x7fff001fedd5 = t385;
    *(uint8_t*)0x7fff001fedd4 = t386;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v5887;

    // 0x18132ad69: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xe5;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0xeb;
    *(uint8_t*)0x7fff001fed6b = 0xcb;
    *(uint8_t*)0x7fff001fed6a = 0xa3;
    *(uint8_t*)0x7fff001fed69 = 0x2e;
    *(uint64_t*)0x7fff001fed68 = v5526;

    // 0x18132ad80: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6055;

    // 0x18132ad9b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x75b7be2a9b7c8611;

    // 0x18132ada2: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6096;

    // 0x18132ade2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0a2106ed7017bad;

    // 0x18132ade8: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18132ae2f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x37325e71dd737efe;

    // 0x18132ae62: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xe8;
    *(uint8_t*)0x7fff001fed1e = 0xc6;
    *(uint8_t*)0x7fff001fed1d = 0xb6;
    *(uint8_t*)0x7fff001fed1c = 0xb9;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x99;
    *(uint8_t*)0x7fff001fed19 = 0x80;
    *(uint64_t*)0x7fff001fed18 = v6325;

    // 0x18132aec2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t390;
    *(uint8_t*)0x7fff001fedce = t391;
    *(uint8_t*)0x7fff001fedcd = t392;
    *(uint8_t*)0x7fff001fedcc = t393;
    *(uint8_t*)0x7fff001fedcb = t394;
    *(uint8_t*)0x7fff001fedca = t395;
    *(uint8_t*)0x7fff001fedc9 = t396;
    *(uint64_t*)0x7fff001fedc8 = v6454;

    // 0x18132af0b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v6558;

    // 0x18132af68: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6645;

    // 0x18132af6f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6669;

    // 0x18132af8c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6702;

    // 0x18132afd7: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6452;

    // 0x18132afe2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t404;
    *(uint8_t*)0x7fff001fedae = t405;
    *(uint8_t*)0x7fff001fedad = t406;
    *(uint8_t*)0x7fff001fedac = t407;
    *(uint8_t*)0x7fff001fedab = t408;
    *(uint8_t*)0x7fff001fedaa = t409;
    *(uint8_t*)0x7fff001feda9 = t410;
    *(uint64_t*)0x7fff001feda8 = v6840;

    // 0x18132b014: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v6929;

    // 0x18132b030: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t418;
    *(uint8_t*)0x7fff001fed96 = t419;
    *(uint8_t*)0x7fff001fed95 = t420;
    *(uint8_t*)0x7fff001fed94 = t421;
    *(uint8_t*)0x7fff001fed93 = t422;
    *(uint8_t*)0x7fff001fed92 = t423;
    *(uint8_t*)0x7fff001fed91 = t424;
    *(uint64_t*)0x7fff001fed90 = v6964;

    // 0x18132b06f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7026;

    // 0x18132b080: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6556;

    // 0x18132b08b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t425;
    *(uint8_t*)0x7fff001feda6 = t426;
    *(uint8_t*)0x7fff001feda5 = t427;
    *(uint8_t*)0x7fff001feda4 = t428;
    *(uint8_t*)0x7fff001feda3 = t429;
    *(uint8_t*)0x7fff001feda2 = t430;
    *(uint8_t*)0x7fff001feda1 = t431;
    *(uint64_t*)0x7fff001feda0 = v7072;

    // 0x18132b0aa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v7107;

    // 0x18132b0c9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
    *(uint64_t*)0x7fff001fed80 = v7142;

    // 0x18132b0e8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t439;
    *(uint8_t*)0x7fff001fed7e = t440;
    *(uint8_t*)0x7fff001fed7d = t441;
    *(uint8_t*)0x7fff001fed7c = t442;
    *(uint8_t*)0x7fff001fed7b = t443;
    *(uint8_t*)0x7fff001fed7a = t444;
    *(uint8_t*)0x7fff001fed79 = t445;
    *(uint64_t*)0x7fff001fed78 = v7177;

    // 0x18132b141: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7288;

    // 0x18132b148: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7307;

    // 0x18132b1f9: cmp esi, edi
    *(bytes<0>*)<sym> = 0x3842bf;

    // 0x18132b201: cmp r14d, 0x2315d5
    *(bytes<0>*)<sym> = 0xfff842bf;

    // 0x18132b232: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffffed6;

    // 0x18132b262: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x37a741;

    // 0x18132b26b: cmp r13d, 0x858bf
    *(bytes<0>*)<sym> = 0xfff7a742;

    // 0x18132b27b: cmp r14d, 0x227f71
    *(bytes<0>*)<sym> = 0xfff7a742;

    // 0x18132b2aa: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xfffbb17d;

    // 0x18132b3da: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x75;
    *(uint8_t*)0x7fff001fedee = 0x9e;
    *(uint8_t*)0x7fff001feded = 0x65;
    *(uint8_t*)0x7fff001fedec = 0x76;
    *(uint8_t*)0x7fff001fedeb = 0xc;
    *(uint8_t*)0x7fff001fedea = 0x1b;
    *(uint8_t*)0x7fff001fede9 = 0x57;
    *(uint64_t*)0x7fff001fede8 = v8184;

    // 0x18132b424: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18132b437: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132b43d: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x61b010;

    // 0x18132b4c8: cmp rax, r13
    *(bytes<0>*)<sym> = 0xfffff40de0000000;

    // 0x18132b4cf: cmp rdx, r13
    *(bytes<0>*)<sym> = 0xfffffb90dc400000;

    // 0x18132b4f6: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132b505: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18132b519: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x1cee16c;

    // 0x18132b59c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x58d110;

    // 0x18132b5c7: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xbc442b;

    // 0x18132b5d4: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xbc442b;

    // 0x18132b5e2: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v9010;

    // 0x18132b5ea: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v9023;

    // 0x18132b5f3: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9036;

    // 0x18132b5ff: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t460;
    *(uint8_t*)0x7fff001feebe = t461;
    *(uint8_t*)0x7fff001feebd = t462;
    *(uint8_t*)0x7fff001feebc = t463;
    *(uint8_t*)0x7fff001feebb = t464;
    *(uint8_t*)0x7fff001feeba = t465;
    *(uint8_t*)0x7fff001feeb9 = t466;
    *(uint64_t*)0x7fff001feeb8 = v9049;

    // 0x18132b60b: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t467;
    *(uint8_t*)0x7fff001feec6 = t468;
    *(uint8_t*)0x7fff001feec5 = t469;
    *(uint8_t*)0x7fff001feec4 = t470;
    *(uint8_t*)0x7fff001feec3 = t471;
    *(uint8_t*)0x7fff001feec2 = t472;
    *(uint8_t*)0x7fff001feec1 = t473;
    *(uint64_t*)0x7fff001feec0 = v9062;

    // 0x18132b61a: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t474;
    *(uint8_t*)0x7fff001feefe = t475;
    *(uint8_t*)0x7fff001feefd = t476;
    *(uint8_t*)0x7fff001feefc = t477;
    *(uint8_t*)0x7fff001feefb = t478;
    *(uint8_t*)0x7fff001feefa = t479;
    *(uint8_t*)0x7fff001feef9 = t480;
    *(uint64_t*)0x7fff001feef8 = v9075;

    // 0x18132b626: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9088;

    // 0x18132b635: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t481;
    *(uint8_t*)0x7fff001fef36 = t482;
    *(uint8_t*)0x7fff001fef35 = t483;
    *(uint8_t*)0x7fff001fef34 = t484;
    *(uint8_t*)0x7fff001fef33 = t485;
    *(uint8_t*)0x7fff001fef32 = t486;
    *(uint8_t*)0x7fff001fef31 = t487;
    *(uint64_t*)0x7fff001fef30 = v9101;

    // 0x18132b644: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9114;

    // 0x18132b653: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v9127;

    // 0x18132b662: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t495;
    *(uint8_t*)0x7fff001fef7e = t496;
    *(uint8_t*)0x7fff001fef7d = t497;
    *(uint8_t*)0x7fff001fef7c = t498;
    *(uint8_t*)0x7fff001fef7b = t499;
    *(uint8_t*)0x7fff001fef7a = t500;
    *(uint8_t*)0x7fff001fef79 = t501;
    *(uint64_t*)0x7fff001fef78 = v9140;

    // 0x18132b66e: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9153;

    // 0x18132b67a: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9166;

    // 0x18132b682: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v8840;

    // 0x18132b68a: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001fefbf = t509;
    *(uint8_t*)0x7fff001fefbe = t510;
    *(uint8_t*)0x7fff001fefbd = t511;
    *(uint8_t*)0x7fff001fefbc = t512;
    *(uint8_t*)0x7fff001fefbb = t513;
    *(uint8_t*)0x7fff001fefba = t514;
    *(uint8_t*)0x7fff001fefb9 = t515;
    *(uint64_t*)0x7fff001fefb8 = v8864;

    // 0x18132b6c4: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x57;
    *(uint8_t*)0x7fff001fefd6 = 0x7f;
    *(uint8_t*)0x7fff001fefd5 = 0xd1;
    *(uint8_t*)0x7fff001fefd4 = 0x31;
    *(uint8_t*)0x7fff001fefd3 = 0xfb;
    *(uint8_t*)0x7fff001fefd2 = 0x6;
    *(uint8_t*)0x7fff001fefd1 = 0xe7;
    *(uint64_t*)0x7fff001fefd0 = v9263;

    // 0x18132b73f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9381;

    // 0x18132b78c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t516;
    *(uint8_t*)0x7fff001fefe6 = t517;
    *(uint8_t*)0x7fff001fefe5 = t518;
    *(uint8_t*)0x7fff001fefe4 = t519;
    *(uint8_t*)0x7fff001fefe3 = t520;
    *(uint8_t*)0x7fff001fefe2 = t521;
    *(uint8_t*)0x7fff001fefe1 = t522;
    *(uint64_t*)0x7fff001fefe0 = v9461;

    // 0x18132b7b3: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3d;
    *(uint8_t*)0x7fff001fefe9 = 0x78;
    *(uint64_t*)0x7fff001fefe8 = v9502;

    // 0x1803e7d53: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7d58;

    // 0x1803e7d60: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7d63;

    // 0x577fd131fb06e720: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t523;
    *(uint8_t*)0xfb3178885658d110 = t523;

    // 0x577fd131fb06e722: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t524;
    *(uint8_t*)0xfb3178885658d110 = t524;

    // 0x577fd131fb06e724: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t525;
    *(uint8_t*)0xfb3178885658d110 = t525;

    // 0x577fd131fb06e726: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t526;
    *(uint8_t*)0xfb3178885658d110 = t526;

    // 0x577fd131fb06e728: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t527;
    *(uint8_t*)0xfb3178885658d110 = t527;

    // 0x577fd131fb06e72a: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t528;
    *(uint8_t*)0xfb3178885658d110 = t528;

    // 0x577fd131fb06e72c: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t529;
    *(uint8_t*)0xfb3178885658d110 = t529;

    // 0x577fd131fb06e72e: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t530;
    *(uint8_t*)0xfb3178885658d110 = t530;

    // 0x577fd131fb06e730: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t531;
    *(uint8_t*)0xfb3178885658d110 = t531;

    // 0x577fd131fb06e732: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t532;
    *(uint8_t*)0xfb3178885658d110 = t532;

    // 0x577fd131fb06e734: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t533;
    *(uint8_t*)0xfb3178885658d110 = t533;

    // 0x577fd131fb06e736: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t534;
    *(uint8_t*)0xfb3178885658d110 = t534;

    // 0x577fd131fb06e738: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t535;
    *(uint8_t*)0xfb3178885658d110 = t535;

    // 0x577fd131fb06e73a: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t536;
    *(uint8_t*)0xfb3178885658d110 = t536;

    // 0x577fd131fb06e73c: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t537;
    *(uint8_t*)0xfb3178885658d110 = t537;

    // 0x577fd131fb06e73e: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t538;
    *(uint8_t*)0xfb3178885658d110 = t538;

    // 0x577fd131fb06e740: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t539;
    *(uint8_t*)0xfb3178885658d110 = t539;

    // 0x577fd131fb06e742: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t540;
    *(uint8_t*)0xfb3178885658d110 = t540;

    // 0x577fd131fb06e744: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t541;
    *(uint8_t*)0xfb3178885658d110 = t541;

    // 0x577fd131fb06e746: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t542;
    *(uint8_t*)0xfb3178885658d110 = t542;

    // 0x577fd131fb06e748: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t543;
    *(uint8_t*)0xfb3178885658d110 = t543;

    // 0x577fd131fb06e74a: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t544;
    *(uint8_t*)0xfb3178885658d110 = t544;

    // 0x577fd131fb06e74c: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t545;
    *(uint8_t*)0xfb3178885658d110 = t545;

    // 0x577fd131fb06e74e: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t546;
    *(uint8_t*)0xfb3178885658d110 = t546;

    // 0x577fd131fb06e750: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t547;
    *(uint8_t*)0xfb3178885658d110 = t547;

    // 0x577fd131fb06e752: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t548;
    *(uint8_t*)0xfb3178885658d110 = t548;

    // 0x577fd131fb06e754: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t549;
    *(uint8_t*)0xfb3178885658d110 = t549;

    // 0x577fd131fb06e756: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t550;
    *(uint8_t*)0xfb3178885658d110 = t550;

    // 0x577fd131fb06e758: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t551;
    *(uint8_t*)0xfb3178885658d110 = t551;

    // 0x577fd131fb06e75a: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t552;
    *(uint8_t*)0xfb3178885658d110 = t552;

    // 0x577fd131fb06e75c: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t553;
    *(uint8_t*)0xfb3178885658d110 = t553;

    // 0x577fd131fb06e75e: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t554;
    *(uint8_t*)0xfb3178885658d110 = t554;

    // 0x577fd131fb06e760: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t555;
    *(uint8_t*)0xfb3178885658d110 = t555;

    // 0x577fd131fb06e762: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t556;
    *(uint8_t*)0xfb3178885658d110 = t556;

    // 0x577fd131fb06e764: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t557;
    *(uint8_t*)0xfb3178885658d110 = t557;

    // 0x577fd131fb06e766: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t558;
    *(uint8_t*)0xfb3178885658d110 = t558;

    // 0x577fd131fb06e768: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t559;
    *(uint8_t*)0xfb3178885658d110 = t559;

    // 0x577fd131fb06e76a: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t560;
    *(uint8_t*)0xfb3178885658d110 = t560;

    // 0x577fd131fb06e76c: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t561;
    *(uint8_t*)0xfb3178885658d110 = t561;

    // 0x577fd131fb06e76e: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t562;
    *(uint8_t*)0xfb3178885658d110 = t562;

    // 0x577fd131fb06e770: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t563;
    *(uint8_t*)0xfb3178885658d110 = t563;

    // 0x577fd131fb06e772: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t564;
    *(uint8_t*)0xfb3178885658d110 = t564;

    // 0x577fd131fb06e774: add byte ptr [rax], al
    *(uint8_t*)0xfb3178885658d110 = t565;
    *(uint8_t*)0xfb3178885658d110 = t565;
```

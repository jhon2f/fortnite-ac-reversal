# Devirtualized pseudocode — chain driver_1403e1a20

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1a20` |
| seed | `0xd79030f1b0b39d56` |
| insns_emulated | `2692` |
| expected_insns | `817` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2418 |
| raw mem_writes | 2160 |
| stmts after lifting | 4578 |
| constant-only writes before fold | 2899 |
| constant-only writes after fold  | 2899 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 2163 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4213 ^ v4209)
    t2 = (v4215 * v4209)
    t3 = (v4226 >> 0x3c)
    t4 = (v4235 >> 0x20)
    t5 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
    t6 = (v4253 ^ v4251)
    t7 = (v4255 * v4251)
    t8 = (v4266 >> 0x3c)
    t9 = (v4275 >> 0x20)
   t10 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t11 = (v4244 ^ v4222)
   t12 = (v4291 * v4209)
   t13 = (v4284 ^ v4262)
   t14 = (v4302 * v4251)
   t15 = (v4298 ^ v4309)
   t16 = (v4320 + v4313)
   t17 = (v4332 ^ v4330)
   t18 = (v4334 * v4330)
   t19 = (v4345 >> 0x3c)
   t20 = (v4354 >> 0x20)
   t21 = (v4356 >> (zext<64>(extract<7:0>(v4347)) & 0x3f))
   t22 = (v4363 ^ v4341)
   t23 = (v4370 * v4330)
   t24 = (v4377 ^ v4309)
   t25 = (v4388 ^ v4381)
   t26 = (v4399 ^ v4397)
   t27 = (v4401 * v4397)
   t28 = (v4412 >> 0x3c)
   t29 = (v4421 >> 0x20)
   t30 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t31 = (v4430 ^ v4408)
   t32 = (v4437 * v4397)
   t33 = (v4444 ^ v4309)
   t34 = (v4455 ^ v4448)
   t35 = (v4457 | v4390)
   t36 = concat(0x0, ((v4491 == 1) ? 0x1 : 0x0))
   t37 = (v4497 ^ v4495)
   t38 = (v4499 * v4495)
   t39 = (v4510 >> 0x3c)
   t40 = (v4519 >> 0x20)
   t41 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t42 = (v4528 ^ v4506)
   t43 = (v4535 * v4495)
   t44 = (v4542 ^ v4309)
   t45 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4572)
   t47 = (v4573 * v4322)
   t48 = (v4797 - v4580)
   t49 = (v4799 + 0x1643f)
   t50 = (v4815 + v4580)
   t51 = (v4995 - v4987)
   t52 = (v5005 + v4997)
   t53 = (v5116 - v5108)
   t54 = (v5168 + v5118)
   t55 = (v5108 + v5327)
   t56 = (v5355 - v5353)
   t57 = (v5566 - v5108)
   t58 = (v5568 - v5327)
   t59 = (v5592 + v5584)
   t60 = (v5667 - v5108)
   t61 = (v5669 - v5327)
   t62 = (v5718 + v5710)
   t63 = (v5353 + v3105)
   t64 = (v5752 + v5744)
   t65 = (v5793 - v5795)
   t66 = (v5854 - v5795)
   t67 = (v5861 - v5848)
   t68 = (v5877 + v5869)
   t69 = (v5795 + v5848)
   t70 = (v5797 - v5848)
   t71 = concat(extract<63:8>(v5959), 0x1)
   t72 = -(v6065)
   t73 = (v6112 - v6102)
   t74 = (v6114 - v6126)
   t75 = (v6149 + v6141)
   t76 = (v6183 + v6133)
   t77 = (v6235 - v6237)
   t78 = (v6281 + v6237)
   t79 = (v6402 - v6398)
   t80 = (v6388 - v6398)
   t81 = (v6752 + v5768)
   t82 = (v6768 + v6760)
   t83 = zext<?>(v9198)
   t84 = zext<?>(v9201)
   t85 = (v9209 >> 0x18)
   t86 = concat(0x0, (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v9268)
   t88 = zext<?>(v9277)
   t89 = (v9278 << 0x18)
   t90 = (v9202 | v9282)
   t91 = zext<?>(v9298)
   t92 = (v9211 >> 0x30)
   t93 = concat(0x0, (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v9459 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v9463)
   t96 = zext<?>(v9471)
   t97 = zext<?>(v9479)
   t98 = (v9480 << 0x30)
   t99 = (v9289 & v9495)
  t100 = (v9497 | v9488)
  t101 = (v9543 - v9513)
  t102 = (v10220 * v9393)
  t103 = zext<?>(v10231)
  t104 = zext<?>(v10236)
  t105 = zext<?>(v10244)
  t106 = zext<?>(v10247)
  t107 = (v10255 >> 0x18)
  t108 = zext<?>(v10264)
  t109 = zext<?>(v10267)
  t110 = zext<?>(v10283)
  t111 = (v10284 << 0x18)
  t112 = (v10248 | v10294)
  t113 = zext<?>(v10308)
  t114 = (v10227 >> 0x30)
  t115 = concat(extract<63:16>(v10316), (extract<15:0>(v10316) + zext<?>(v10325)))
  t116 = zext<?>(v10340)
  t117 = (v10341 << 0x30)
  t118 = (v10301 & v10350)
  t119 = (v10352 - v10359)
  t120 = (v10361 + v10343)
  t121 = (v11180 - v11153)
  t122 = (v11153 + v10359)
  t123 = (v11563 + v9328)
  t124 = (v11918 * v9406)
  t125 = (v11926 ^ v11924)
  t126 = (v11928 * v11924)
  t127 = (v11939 >> 0x3c)
  t128 = (v11948 >> 0x20)
  t129 = (v11950 >> (zext<64>(extract<7:0>(v11941)) & 0x3f))
  t130 = (v11966 ^ v11964)
  t131 = (v11968 * v11964)
  t132 = (v11979 >> 0x3c)
  t133 = (v11988 >> 0x20)
  t134 = (v11990 >> (zext<64>(extract<7:0>(v11981)) & 0x3f))
  t135 = (v11957 ^ v11935)
  t136 = (v11997 ^ v11975)
  t137 = (v12011 * v11964)
  t138 = (v12004 * v11924)
  t139 = (v12018 ^ v12022)
  t140 = (v12033 ^ v12026)
  t141 = (v12044 ^ v12042)
  t142 = (v12046 * v12042)
  t143 = (v12057 >> 0x3c)
  t144 = (v12066 >> 0x20)
  t145 = (v12068 >> (zext<64>(extract<7:0>(v12059)) & 0x3f))
  t146 = (v12075 ^ v12053)
  t147 = (v12082 * v12042)
  t148 = (v12089 ^ v12022)
  t149 = (v12100 ^ v12093)
  t150 = (v12102 | v12035)
  t151 = concat(0x0, ((v12164 == 1) ? 0x1 : 0x0))
  t152 = (v12170 ^ v12168)
  t153 = (v12172 * v12168)
  t154 = (v12183 >> 0x3c)
  t155 = (v12192 >> 0x20)
  t156 = (v12194 >> (zext<64>(extract<7:0>(v12185)) & 0x3f))
  t157 = (v12201 ^ v12179)
  t158 = (v12208 * v12168)
  t159 = (v12215 ^ v12022)
  t160 = concat(0x0, ((v12241 == 1) ? 0x1 : 0x0))
  t161 = (v11920 ^ v12247)
  t162 = (v12249 * v12247)
  t163 = (v12260 >> 0x3c)
  t164 = (v12269 >> 0x20)
  t165 = (v12271 >> (zext<64>(extract<7:0>(v12262)) & 0x3f))
  t166 = zext<?>(v12285)
  t167 = (v12278 ^ v12256)
  t168 = (v12304 * v12247)
  t169 = (v12311 ^ v12022)
  t170 = (v12341 + v12315)
  t171 = (v12343 + v12333)
  t172 = (v12351 * v12286)
  t173 = (v12427 - v12384)
  t174 = (v12439 + v12429)
  t175 = (v12467 + v12459)
  t176 = (v12144 + v12384)
  t177 = (v12674 + v12706)
  t178 = (v12927 - v12384)
  t179 = (v12943 - v12706)
  t180 = (v12959 + v12951)
  t181 = (v13012 + v13008)
  t182 = (v13098 - v13087)
  t183 = (v13102 * v12286)
  t184 = (v13110 + v13087)
  t185 = (v12998 + v13114)
  t186 = (v13008 - v13114)
  t187 = (v13464 - v13114)
  t188 = (v13474 + v13456)
  t189 = (v13456 + v13500)
  t190 = (v13492 + v13528)
  t191 = (v13518 - v13528)
  t192 = (v13743 * v13759)
  t193 = (v13677 + v13761)
  t194 = (v13717 - v13761)
  t195 = (v13751 - v13761)
  t196 = (v13827 + v13793)
  t197 = (v13855 * v13841)
  t198 = (v13861 - v13500)
  t199 = (v13863 + v13851)
  t200 = (v13841 * v13879)
  t201 = (v13881 + v13500)
  t202 = (v13879 * v13500)
  t203 = (v13915 + v13907)
  t204 = (v13927 * v13500)
  t205 = (v13907 - v13500)
  t206 = (v13935 + v13954)
  t207 = (v13929 + v13980)
  t208 = (v13996 * v13759)
  t209 = (v13972 + v14004)
  t210 = (v13988 - v14004)
  t211 = (v13980 - v14004)
  t212 = (v14056 + v14038)
  t213 = (v14194 * v14220)
  t214 = (v14202 - v14238)
  t215 = (v14210 + v14238)
  t216 = (v14258 + v14250)
  t217 = (v14260 + v14268)
  t218 = (v14289 - v14291)
  t219 = zext<?>(v14317)
  t220 = (v14318 | v14054)
  t221 = (v14325 * v14293)
  t222 = (v14332 + v14291)
  t223 = (v14641 - v9406)
  t224 = (v14792 * v14775)
  t225 = (v14798 * v14777)
  t226 = (v14794 + v14800)
  t227 = (v14826 + v14655)
  t228 = (v14822 - v14828)
  t229 = (v14962 * v12286)
  t230 = (v14982 + v14978)
  t231 = (v14920 - v14978)
  t232 = (v14970 - v14978)
  t233 = (v15028 + v15012)
  t234 = (v15059 + v15061)
  t235 = (v15137 * v15139)
  t236 = (v15141 + v15145)
  t237 = (v15145 * v15139)
  t238 = (v15155 + v15159)
  t239 = (v15187 * v15195)
  t240 = (v15195 | v15201)
  t241 = (v15135 * v15203)
  t242 = (v15210 + v15119)
  t243 = (v15235 + v15197)
  t244 = (v15243 - v15197)
  t245 = (v15269 + v15251)
  t246 = (v15296 - v15300)
  t247 = (v15332 * v15334)
  t248 = (v15354 - v15300)
  t249 = (v15336 - v15346)
  t250 = (v15372 * v15380)
  t251 = (v15362 + v15382)
  t252 = (v15364 - v15382)
  t253 = (v15382 + v15346)
  t254 = -(v15424)
  t255 = (v15440 + v15416)
  t256 = concat(extract<63:8>(v15416), 0x7f)
  t257 = concat(extract<63:8>(v15416), 0x80)
  t258 = (v15476 - v15474)
  t259 = (v15559 + v15539)
  t260 = (v15579 + v15577)
  t261 = (v15581 * v15380)
  t262 = (v15603 - v15589)
  t263 = (v15621 + v15619)
  t264 = (v15645 - v15589)
  t265 = (v15669 + v15661)
  t266 = (v15679 + v9328)
  t267 = (v15697 + v15589)
  t268 = (v15721 + v15713)
  t269 = (v15774 * v15380)
  t270 = (v15768 - v15782)
  t271 = (v15786 + v15792)
  t272 = (v15822 + v15812)
  t273 = (v15812 - v15832)
  t274 = (v15846 + v15844)
  t275 = (v15860 + v15782)
  t276 = (v15876 + v15832)
  t277 = (v15900 + v15892)
  t278 = (v15902 + v12973)
  t279 = (v16096 * v16094)
  t280 = (v16102 >> 0x20)
  t281 = (v16111 >> 0x3c)
  t282 = (v16120 >> (zext<64>(extract<7:0>(v16113)) & 0x3f))
  t283 = (v16122 ^ v16098)
  t284 = (v16137 * v16094)
  t285 = (v16144 ^ v16092)
  t286 = (v16104 >> (zext<64>(extract<7:0>(v16113)) & 0x3f))
  t287 = (v16155 ^ v16098)
  t288 = (v16162 * v16094)
  t289 = (v16169 ^ v16092)
  t290 = (v16180 * v16173)
  t291 = (v16186 ^ v16182)
  t292 = (v16212 * v16148)
  t293 = -(v16214)
  t294 = (v16245 * v16173)
  t295 = (v16251 ^ v16247)
  t296 = (v16260 * v16148)
  t297 = -(v16262)
  t298 = (v16188 + v16002)
  t299 = (v16297 * v16173)
  t300 = (v16303 ^ v16299)
  t301 = concat(extract<63:8>(v16312), 0x0)
  t302 = concat(extract<63:8>(v16312), 0x8)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2403)
  t367 = extract<55:48>(v2403)
  t368 = extract<47:40>(v2403)
  t369 = extract<39:32>(v2403)
  t370 = extract<31:24>(v2403)
  t371 = extract<23:16>(v2403)
  t372 = extract<15:8>(v2403)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v3118)
  t388 = extract<55:48>(v3118)
  t389 = extract<47:40>(v3118)
  t390 = extract<39:32>(v3118)
  t391 = extract<31:24>(v3118)
  t392 = extract<23:16>(v3118)
  t393 = extract<15:8>(v3118)
  t394 = extract<63:56>(v3144)
  t395 = extract<55:48>(v3144)
  t396 = extract<47:40>(v3144)
  t397 = extract<39:32>(v3144)
  t398 = extract<31:24>(v3144)
  t399 = extract<23:16>(v3144)
  t400 = extract<15:8>(v3144)
  t401 = extract<63:56>(v3157)
  t402 = extract<55:48>(v3157)
  t403 = extract<47:40>(v3157)
  t404 = extract<39:32>(v3157)
  t405 = extract<31:24>(v3157)
  t406 = extract<23:16>(v3157)
  t407 = extract<15:8>(v3157)
  t408 = extract<63:56>(v3196)
  t409 = extract<55:48>(v3196)
  t410 = extract<47:40>(v3196)
  t411 = extract<39:32>(v3196)
  t412 = extract<31:24>(v3196)
  t413 = extract<23:16>(v3196)
  t414 = extract<15:8>(v3196)
  t415 = extract<63:56>(v3209)
  t416 = extract<55:48>(v3209)
  t417 = extract<47:40>(v3209)
  t418 = extract<39:32>(v3209)
  t419 = extract<31:24>(v3209)
  t420 = extract<23:16>(v3209)
  t421 = extract<15:8>(v3209)
  t422 = extract<63:56>(v3222)
  t423 = extract<55:48>(v3222)
  t424 = extract<47:40>(v3222)
  t425 = extract<39:32>(v3222)
  t426 = extract<31:24>(v3222)
  t427 = extract<23:16>(v3222)
  t428 = extract<15:8>(v3222)
  t429 = extract<63:56>(v3235)
  t430 = extract<55:48>(v3235)
  t431 = extract<47:40>(v3235)
  t432 = extract<39:32>(v3235)
  t433 = extract<31:24>(v3235)
  t434 = extract<23:16>(v3235)
  t435 = extract<15:8>(v3235)
  t436 = (v4546 - v4553)
  t437 = (extract<31:0>(v4570) & extract<31:0>(v4493))
  t438 = extract<63:56>(v5768)
  t439 = extract<55:48>(v5768)
  t440 = extract<47:40>(v5768)
  t441 = extract<39:32>(v5768)
  t442 = extract<31:24>(v5768)
  t443 = extract<23:16>(v5768)
  t444 = extract<15:8>(v5768)
  t445 = extract<63:56>(v5982)
  t446 = extract<55:48>(v5982)
  t447 = extract<47:40>(v5982)
  t448 = extract<39:32>(v5982)
  t449 = extract<31:24>(v5982)
  t450 = extract<23:16>(v5982)
  t451 = extract<15:8>(v5982)
  t452 = extract<63:56>(v5959)
  t453 = extract<55:48>(v5959)
  t454 = extract<47:40>(v5959)
  t455 = extract<39:32>(v5959)
  t456 = extract<31:24>(v5959)
  t457 = extract<23:16>(v5959)
  t458 = extract<15:8>(v5959)
  t459 = extract<63:56>(v6081)
  t460 = extract<55:48>(v6081)
  t461 = extract<47:40>(v6081)
  t462 = extract<39:32>(v6081)
  t463 = extract<31:24>(v6081)
  t464 = extract<23:16>(v6081)
  t465 = extract<15:8>(v6081)
  t466 = extract<63:56>(v6285)
  t467 = extract<55:48>(v6285)
  t468 = extract<47:40>(v6285)
  t469 = extract<39:32>(v6285)
  t470 = extract<31:24>(v6285)
  t471 = extract<23:16>(v6285)
  t472 = extract<15:8>(v6285)
  t473 = extract<63:56>(v6187)
  t474 = extract<55:48>(v6187)
  t475 = extract<47:40>(v6187)
  t476 = extract<39:32>(v6187)
  t477 = extract<31:24>(v6187)
  t478 = extract<23:16>(v6187)
  t479 = extract<15:8>(v6187)
  t480 = extract<63:56>(v6458)
  t481 = extract<55:48>(v6458)
  t482 = extract<47:40>(v6458)
  t483 = extract<39:32>(v6458)
  t484 = extract<31:24>(v6458)
  t485 = extract<23:16>(v6458)
  t486 = extract<15:8>(v6458)
  t487 = extract<63:56>(v6786)
  t488 = extract<55:48>(v6786)
  t489 = extract<47:40>(v6786)
  t490 = extract<39:32>(v6786)
  t491 = extract<31:24>(v6786)
  t492 = extract<23:16>(v6786)
  t493 = extract<15:8>(v6786)
  t494 = extract<31:0>((v9196 + v9181))
  t495 = (v9198 & 0xffffff)
  t496 = extract<63:56>(v9196)
  t497 = extract<55:48>(v9196)
  t498 = extract<47:40>(v9196)
  t499 = extract<39:32>(v9196)
  t500 = extract<31:24>(v9196)
  t501 = extract<23:16>(v9196)
  t502 = extract<15:8>(v9196)
  t503 = (0xc26400 - v9201)
  t504 = (extract<31:0>(v9224) + extract<31:0>(v9266))
  t505 = extract<31:0>((v9269 + v9244))
  t506 = (v9277 & 0xffffff)
  t507 = (0xd9 - v9298)
  t508 = extract<63:56>(v9328)
  t509 = extract<55:48>(v9328)
  t510 = extract<47:40>(v9328)
  t511 = extract<39:32>(v9328)
  t512 = extract<31:24>(v9328)
  t513 = extract<23:16>(v9328)
  t514 = extract<15:8>(v9328)
  t515 = extract<63:56>(v9341)
  t516 = extract<55:48>(v9341)
  t517 = extract<47:40>(v9341)
  t518 = extract<39:32>(v9341)
  t519 = extract<31:24>(v9341)
  t520 = extract<23:16>(v9341)
  t521 = extract<15:8>(v9341)
  t522 = extract<63:56>(v9354)
  t523 = extract<55:48>(v9354)
  t524 = extract<47:40>(v9354)
  t525 = extract<39:32>(v9354)
  t526 = extract<31:24>(v9354)
  t527 = extract<23:16>(v9354)
  t528 = extract<15:8>(v9354)
  t529 = extract<63:56>(v9380)
  t530 = extract<55:48>(v9380)
  t531 = extract<47:40>(v9380)
  t532 = extract<39:32>(v9380)
  t533 = extract<31:24>(v9380)
  t534 = extract<23:16>(v9380)
  t535 = extract<15:8>(v9380)
  t536 = extract<63:56>(v9393)
  t537 = extract<55:48>(v9393)
  t538 = extract<47:40>(v9393)
  t539 = extract<39:32>(v9393)
  t540 = extract<31:24>(v9393)
  t541 = extract<23:16>(v9393)
  t542 = extract<15:8>(v9393)
  t543 = extract<63:56>(v9406)
  t544 = extract<55:48>(v9406)
  t545 = extract<47:40>(v9406)
  t546 = extract<39:32>(v9406)
  t547 = extract<31:24>(v9406)
  t548 = extract<23:16>(v9406)
  t549 = extract<15:8>(v9406)
  t550 = extract<63:56>(v9419)
  t551 = extract<55:48>(v9419)
  t552 = extract<47:40>(v9419)
  t553 = extract<39:32>(v9419)
  t554 = extract<31:24>(v9419)
  t555 = extract<23:16>(v9419)
  t556 = extract<15:8>(v9419)
  t557 = (v9268 & 0xffffff)
  t558 = (extract<31:0>(v9461) & extract<31:0>(v9266))
  t559 = (v9463 | extract<31:0>(v9445))
  t560 = (v9471 + extract<31:0>(v9306))
  t561 = extract<31:0>(v10227)
  t562 = (v10231 & 0xffffff)
  t563 = extract<31:0>((0x8 + v10227))
  t564 = (v10244 & 0xffffff)
  t565 = extract<31:0>(v10257)
  t566 = (v10264 & 0xffffff)
  t567 = (v10247 - v10236)
  t568 = (extract<31:0>(v10257) + zext<?>(v10277))
  t569 = (v10283 & 0xffffff)
  t570 = (v10308 - v10267)
  t571 = (extract<15:0>(v10316) + zext<?>(v10325))
  t572 = zext<?>(v10339)
  t573 = extract<63:56>(v11192)
  t574 = extract<55:48>(v11192)
  t575 = extract<47:40>(v11192)
  t576 = extract<39:32>(v11192)
  t577 = extract<31:24>(v11192)
  t578 = extract<23:16>(v11192)
  t579 = extract<15:8>(v11192)
  t580 = extract<63:56>(v11514)
  t581 = extract<55:48>(v11514)
  t582 = extract<47:40>(v11514)
  t583 = extract<39:32>(v11514)
  t584 = extract<31:24>(v11514)
  t585 = extract<23:16>(v11514)
  t586 = extract<15:8>(v11514)
  t587 = (v12219 - v12226)
  t588 = (extract<31:0>(v12245) & extract<31:0>(v12166))
  t589 = extract<63:56>(v12286)
  t590 = extract<55:48>(v12286)
  t591 = extract<47:40>(v12286)
  t592 = extract<39:32>(v12286)
  t593 = extract<31:24>(v12285)
  t594 = extract<23:16>(v12285)
  t595 = extract<15:8>(v12285)
  t596 = extract<63:56>(v12315)
  t597 = extract<55:48>(v12315)
  t598 = extract<47:40>(v12315)
  t599 = extract<39:32>(v12315)
  t600 = extract<31:24>(v12315)
  t601 = extract<23:16>(v12315)
  t602 = extract<15:8>(v12315)
  t603 = extract<63:56>(v12710)
  t604 = extract<55:48>(v12710)
  t605 = extract<47:40>(v12710)
  t606 = extract<39:32>(v12710)
  t607 = extract<31:24>(v12710)
  t608 = extract<23:16>(v12710)
  t609 = extract<15:8>(v12710)
  t610 = extract<63:56>(v12973)
  t611 = extract<55:48>(v12973)
  t612 = extract<47:40>(v12973)
  t613 = extract<39:32>(v12973)
  t614 = extract<31:24>(v12973)
  t615 = extract<23:16>(v12973)
  t616 = extract<15:8>(v12973)
  t617 = extract<63:56>(v13554)
  t618 = extract<55:48>(v13554)
  t619 = extract<47:40>(v13554)
  t620 = extract<39:32>(v13554)
  t621 = extract<31:24>(v13554)
  t622 = extract<23:16>(v13554)
  t623 = extract<15:8>(v13554)
  t624 = extract<63:56>(v14220)
  t625 = extract<55:48>(v14220)
  t626 = extract<47:40>(v14220)
  t627 = extract<39:32>(v14220)
  t628 = (0x1 & v12285)
  t629 = extract<63:56>(v14504)
  t630 = extract<55:48>(v14504)
  t631 = extract<47:40>(v14504)
  t632 = extract<39:32>(v14504)
  t633 = extract<31:24>(v14504)
  t634 = extract<23:16>(v14504)
  t635 = extract<15:8>(v14504)
  t636 = extract<63:56>(v14517)
  t637 = extract<55:48>(v14517)
  t638 = extract<47:40>(v14517)
  t639 = extract<39:32>(v14517)
  t640 = extract<31:24>(v14517)
  t641 = extract<23:16>(v14517)
  t642 = extract<15:8>(v14517)
  t643 = extract<63:56>(v13831)
  t644 = extract<55:48>(v13831)
  t645 = extract<47:40>(v13831)
  t646 = extract<39:32>(v13831)
  t647 = extract<31:24>(v13831)
  t648 = extract<23:16>(v13831)
  t649 = extract<15:8>(v13831)
  t650 = extract<63:56>(v14060)
  t651 = extract<55:48>(v14060)
  t652 = extract<47:40>(v14060)
  t653 = extract<39:32>(v14060)
  t654 = extract<31:24>(v14060)
  t655 = extract<23:16>(v14060)
  t656 = extract<15:8>(v14060)
  t657 = extract<63:56>(v14272)
  t658 = extract<55:48>(v14272)
  t659 = extract<47:40>(v14272)
  t660 = extract<39:32>(v14272)
  t661 = extract<31:24>(v14272)
  t662 = extract<23:16>(v14272)
  t663 = extract<15:8>(v14272)
  t664 = extract<63:56>(v14336)
  t665 = extract<55:48>(v14336)
  t666 = extract<47:40>(v14336)
  t667 = extract<39:32>(v14336)
  t668 = extract<31:24>(v14336)
  t669 = extract<23:16>(v14336)
  t670 = extract<15:8>(v14336)
  t671 = extract<63:56>(v14777)
  t672 = extract<55:48>(v14777)
  t673 = extract<47:40>(v14777)
  t674 = extract<39:32>(v14777)
  t675 = extract<31:24>(v14777)
  t676 = extract<23:16>(v14777)
  t677 = extract<15:8>(v14777)
  t678 = extract<63:56>(v14828)
  t679 = extract<55:48>(v14828)
  t680 = extract<47:40>(v14828)
  t681 = extract<39:32>(v14828)
  t682 = extract<31:24>(v14828)
  t683 = extract<23:16>(v14828)
  t684 = extract<15:8>(v14828)
  t685 = extract<63:56>(v15032)
  t686 = extract<55:48>(v15032)
  t687 = extract<47:40>(v15032)
  t688 = extract<39:32>(v15032)
  t689 = extract<31:24>(v15032)
  t690 = extract<23:16>(v15032)
  t691 = extract<15:8>(v15032)
  t692 = extract<63:56>(v15214)
  t693 = extract<55:48>(v15214)
  t694 = extract<47:40>(v15214)
  t695 = extract<39:32>(v15214)
  t696 = extract<31:24>(v15214)
  t697 = extract<23:16>(v15214)
  t698 = extract<15:8>(v15214)
  t699 = extract<63:56>(v15273)
  t700 = extract<55:48>(v15273)
  t701 = extract<47:40>(v15273)
  t702 = extract<39:32>(v15273)
  t703 = extract<31:24>(v15273)
  t704 = extract<23:16>(v15273)
  t705 = extract<15:8>(v15273)
  t706 = extract<63:56>(v15444)
  t707 = extract<55:48>(v15444)
  t708 = extract<47:40>(v15444)
  t709 = extract<39:32>(v15444)
  t710 = extract<31:24>(v15444)
  t711 = extract<23:16>(v15444)
  t712 = extract<15:8>(v15444)
  t713 = extract<63:56>(v15735)
  t714 = extract<55:48>(v15735)
  t715 = extract<47:40>(v15735)
  t716 = extract<39:32>(v15735)
  t717 = extract<31:24>(v15735)
  t718 = extract<23:16>(v15735)
  t719 = extract<15:8>(v15735)
  t720 = extract<63:56>(v15982)
  t721 = extract<55:48>(v15982)
  t722 = extract<47:40>(v15982)
  t723 = extract<39:32>(v15982)
  t724 = extract<31:24>(v15982)
  t725 = extract<23:16>(v15982)
  t726 = extract<15:8>(v15982)
  t727 = extract<63:56>(v15958)
  t728 = extract<55:48>(v15958)
  t729 = extract<47:40>(v15958)
  t730 = extract<39:32>(v15958)
  t731 = extract<31:24>(v15958)
  t732 = extract<23:16>(v15958)
  t733 = extract<15:8>(v15958)
  t734 = extract<63:56>(v15966)
  t735 = extract<55:48>(v15966)
  t736 = extract<47:40>(v15966)
  t737 = extract<39:32>(v15966)
  t738 = extract<31:24>(v15966)
  t739 = extract<23:16>(v15966)
  t740 = extract<15:8>(v15966)
  t741 = extract<63:56>(v15998)
  t742 = extract<55:48>(v15998)
  t743 = extract<47:40>(v15998)
  t744 = extract<39:32>(v15998)
  t745 = extract<31:24>(v15998)
  t746 = extract<23:16>(v15998)
  t747 = extract<15:8>(v15998)
  t748 = extract<63:56>(v15996)
  t749 = extract<55:48>(v15996)
  t750 = extract<47:40>(v15996)
  t751 = extract<39:32>(v15996)
  t752 = extract<31:24>(v15996)
  t753 = extract<23:16>(v15996)
  t754 = extract<15:8>(v15996)
  t755 = extract<63:56>(-(v16253))
  t756 = extract<55:48>(-(v16253))
  t757 = extract<47:40>(-(v16253))
  t758 = extract<39:32>(-(v16253))
  t759 = extract<31:24>(-(v16253))
  t760 = extract<23:16>(-(v16253))
  t761 = extract<15:8>(-(v16253))
  t762 = -(v16253)
  t763 = (v16312 - 0x40)
  t764 = (v16312 - 0x320)
  t765 = extract<63:56>(v16293)
  t766 = extract<55:48>(v16293)
  t767 = extract<47:40>(v16293)
  t768 = extract<39:32>(v16293)
  t769 = extract<31:24>(v16293)
  t770 = extract<23:16>(v16293)
  t771 = extract<15:8>(v16293)
  t772 = extract<63:56>(v16312)
  t773 = extract<55:48>(v16312)
  t774 = extract<47:40>(v16312)
  t775 = extract<39:32>(v16312)
  t776 = extract<31:24>(v16312)
  t777 = extract<23:16>(v16312)
  t778 = extract<15:8>(v16312)
  t779 = extract<63:56>(v16320)
  t780 = extract<55:48>(v16320)
  t781 = extract<47:40>(v16320)
  t782 = extract<39:32>(v16320)
  t783 = extract<31:24>(v16320)
  t784 = extract<23:16>(v16320)
  t785 = extract<15:8>(v16320)
  t786 = extract<63:56>(v16341)
  t787 = extract<55:48>(v16341)
  t788 = extract<47:40>(v16341)
  t789 = extract<39:32>(v16341)
  t790 = extract<31:24>(v16341)
  t791 = extract<23:16>(v16341)
  t792 = extract<15:8>(v16341)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018346a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b73866: mov rbp, rsp
    rbp = v2783;

    // 0x142b73870: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142b73878: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x142b738bd: mov rdi, rcx
    rdi = v2805;

    // 0x142b738c0: mov r9, rcx
    r9 = v2805;

    // 0x142b738d0: mov rsi, rdi
    rsi = v2884;

    // 0x142b738e8: mov r13, rdx
    r13 = v2856;

    // 0x142b73938: imul rdi, rdx
    rdi = v3019;

    // 0x142b73973: mov rax, rsi
    rax = v3077;

    // 0x142b73986: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b7398e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b739a6: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142b739b2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142b739c1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142b739cd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b739d9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142b739e5: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142b739f4: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142b73a03: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142b73a12: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x142b73a2f: mov r14, rax
    r14 = v3261;

    // 0x142b73a32: mov rdx, rax
    rdx = v3261;

    // 0x142b73a35: xor r14, r9
    r14 = v3263;

    // 0x142b73a3c: mov rcx, r14
    rcx = v3276;

    // 0x142b73a43: mov rax, r14
    rax = v3276;

    // 0x142b73a61: mov r12, rdx
    r12 = v3267;

    // 0x142b73a64: xor r12, r15
    r12 = v3312;

    // 0x142b73a6b: mov rcx, r12
    rcx = v3334;

    // 0x142b73a72: mov r14, r12
    r14 = v3334;

    // 0x142b73a94: mov r15, rdx
    r15 = v3267;

    // 0x142b73a9b: xor r15, r9
    r15 = v3385;

    // 0x142b73aa2: mov rcx, r15
    rcx = v3407;

    // 0x142b73aa9: mov r12, r15
    r12 = v3407;

    // 0x142b73aec: or r14, rcx
    r14 = v3438;

    // 0x142b73afd: mov r15, rdx
    r15 = v3267;

    // 0x142b73b00: xor r15, r14
    r15 = v3513;

    // 0x142b73b07: mov rcx, r15
    rcx = v3524;

    // 0x142b73b0e: mov r12, r15
    r12 = v3524;

    // 0x142b73b53: imul r10, rax
    r10 = v3097;

    // 0x142b73b81: mov rcx, rsi
    rcx = v3077;

    // 0x142b73b9e: mov r15, rdx
    r15 = v3581;

    // 0x142b73ba1: xor r15, r11
    r15 = v3683;

    // 0x142b73ba8: mov rcx, r15
    rcx = v3694;

    // 0x142b73baf: mov r14, r15
    r14 = v3694;

    // 0x142b73bc3: mov rax, rdx
    rax = v3581;

    // 0x142b73bc6: xor rax, r12
    rax = v3723;

    // 0x142b73bcd: mov rcx, rax
    rcx = v3734;

    // 0x142b73bd4: mov r13, rax
    r13 = v3734;

    // 0x142b73bdb: shr r13, cl
    r13 = v3749;

    // 0x142b73c0a: mov r15, rdx
    r15 = v3581;

    // 0x142b73c0d: xor r15, r11
    r15 = v3801;

    // 0x142b73c14: mov rcx, r15
    rcx = v3823;

    // 0x142b73c1b: mov r12, r15
    r12 = v3823;

    // 0x142b73c3c: mov r13, qword ptr [rbp - 8]
    r13 = v2856;

    // 0x142b73c47: or rcx, rax
    rcx = v3794;

    // 0x142b73c58: mov r15, rdx
    r15 = v3581;

    // 0x142b73c5b: xor r15, rax
    r15 = v3901;

    // 0x142b73c62: mov rcx, r15
    rcx = v3912;

    // 0x142b73c69: mov r12, r15
    r12 = v3912;

    // 0x142b73c9d: mov rcx, rax
    rcx = v3986;

    // 0x142b73ca4: mov r9, qword ptr [rbp - 0x10]
    r9 = v2884;

    // 0x142b73cb8: imul r8, rcx
    r8 = v3675;

    // 0x142b73cdf: imul rdi, qword ptr [rbp - 0x20]
    rdi = v4057;

    // 0x142b73ce7: mov r11, qword ptr [rbp - 0x28]
    r11 = v2987;

    // 0x142b73ceb: imul rax, r11
    rax = v4030;

    // 0x142b73d06: mov r10, rax
    r10 = v4120;

    // 0x142b73d13: mov r15, rbx
    r15 = v2807;

    // 0x142b73d4b: add rcx, rdx
    rcx = v4178;

    // 0x142b73d5f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3196;

    // 0x142b73d63: mov r8, rbx
    r8 = v4211;

    // 0x142b73d66: xor r8, rsi
    r8 = t1;

    // 0x142b73d69: imul r8, rsi
    r8 = t2;

    // 0x142b73d6d: mov rcx, r8
    rcx = v4222;

    // 0x142b73d70: shr rcx, 0x3c
    rcx = t3;

    // 0x142b73d74: mov rdi, r8
    rdi = v4222;

    // 0x142b73d77: shr rdi, 0x20
    rdi = t4;

    // 0x142b73d7b: shr rdi, cl
    rdi = t5;

    // 0x142b73d88: mov r9, rbx
    r9 = v4211;

    // 0x142b73d8b: xor r9, rax
    r9 = t6;

    // 0x142b73d8e: imul r9, rax
    r9 = t7;

    // 0x142b73d92: mov rcx, r9
    rcx = v4262;

    // 0x142b73d95: shr rcx, 0x3c
    rcx = t8;

    // 0x142b73d99: mov rdx, r9
    rdx = v4262;

    // 0x142b73d9c: shr rdx, 0x20
    rdx = t9;

    // 0x142b73da0: shr rdx, cl
    rdx = t10;

    // 0x142b73da3: xor rdi, r8
    rdi = t11;

    // 0x142b73da6: imul rdi, rsi
    rdi = t12;

    // 0x142b73daa: xor rdx, r9
    rdx = t13;

    // 0x142b73dad: imul rdx, rax
    rdx = t14;

    // 0x142b73db1: xor rdi, rdx
    rdi = t15;

    // 0x142b73dbe: add rsi, rdi
    rsi = t16;

    // 0x142b73dcb: mov rdi, rbx
    rdi = v4211;

    // 0x142b73dce: xor rdi, rax
    rdi = t17;

    // 0x142b73dd1: imul rdi, rax
    rdi = t18;

    // 0x142b73dd5: mov rcx, rdi
    rcx = v4341;

    // 0x142b73dd8: shr rcx, 0x3c
    rcx = t19;

    // 0x142b73ddc: mov r8, rdi
    r8 = v4341;

    // 0x142b73ddf: shr r8, 0x20
    r8 = t20;

    // 0x142b73de3: shr r8, cl
    r8 = t21;

    // 0x142b73de6: xor r8, rdi
    r8 = t22;

    // 0x142b73de9: imul r8, rax
    r8 = t23;

    // 0x142b73ded: xor r8, rdx
    r8 = t24;

    // 0x142b73dfa: xor rax, r8
    rax = t25;

    // 0x142b73e07: mov r8, rbx
    r8 = v4211;

    // 0x142b73e0a: xor r8, rdi
    r8 = t26;

    // 0x142b73e0d: imul r8, rdi
    r8 = t27;

    // 0x142b73e11: mov rcx, r8
    rcx = v4408;

    // 0x142b73e14: shr rcx, 0x3c
    rcx = t28;

    // 0x142b73e18: mov r9, r8
    r9 = v4408;

    // 0x142b73e1b: shr r9, 0x20
    r9 = t29;

    // 0x142b73e1f: shr r9, cl
    r9 = t30;

    // 0x142b73e22: xor r9, r8
    r9 = t31;

    // 0x142b73e25: imul r9, rdi
    r9 = t32;

    // 0x142b73e29: xor r9, rdx
    r9 = t33;

    // 0x142b73e36: xor rcx, r9
    rcx = t34;

    // 0x142b73e46: or rcx, rax
    rcx = t35;

    // 0x142b73e49: sete dil
    rdi = t36;

    // 0x142b73e57: mov r9, rbx
    r9 = v4211;

    // 0x142b73e5a: xor r9, rax
    r9 = t37;

    // 0x142b73e5d: imul r9, rax
    r9 = t38;

    // 0x142b73e61: mov rcx, r9
    rcx = v4506;

    // 0x142b73e64: shr rcx, 0x3c
    rcx = t39;

    // 0x142b73e68: mov r8, r9
    r8 = v4506;

    // 0x142b73e6b: shr r8, 0x20
    r8 = t40;

    // 0x142b73e6f: shr r8, cl
    r8 = t41;

    // 0x142b73e72: xor r8, r9
    r8 = t42;

    // 0x142b73e75: imul r8, rax
    r8 = t43;

    // 0x142b73e79: xor r8, rdx
    r8 = t44;

    // 0x142b73e8b: sete al
    rax = t45;

    // 0x142b73e8e: and eax, edi
    rax = t46;

    // 0x142b73e90: imul rax, rsi
    rax = t47;

    // 0x142b73e9e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3183;

    // 0x142b73ea2: mov rdx, r10
    rdx = v4586;

    // 0x142b73ea5: xor rdx, rdi
    rdx = v4584;

    // 0x142b73eac: mov rcx, rdx
    rcx = v4597;

    // 0x142b73eb3: mov rsi, rdx
    rsi = v4597;

    // 0x142b73eca: mov r9, r10
    r9 = v4586;

    // 0x142b73ecd: xor r9, r8
    r9 = v4633;

    // 0x142b73ed4: mov rcx, r9
    rcx = v4644;

    // 0x142b73edb: mov rdx, r9
    rdx = v4644;

    // 0x142b73efd: mov r8, r10
    r8 = v4586;

    // 0x142b73f00: mov rbx, r10
    rbx = v4586;

    // 0x142b73f03: xor r8, rdi
    r8 = v4695;

    // 0x142b73f0a: mov rcx, r8
    rcx = v4708;

    // 0x142b73f11: mov r9, r8
    r9 = v4708;

    // 0x142b73f3f: mov r12, r15
    r12 = v4132;

    // 0x142b73f45: mov r9, r11
    r9 = v4085;

    // 0x142b73f59: sub rdi, rax
    rdi = t48;

    // 0x142b73f5c: add rdi, 0x1643f
    rdi = t49;

    // 0x142b73f63: imul rdi, r8
    rdi = v4807;

    // 0x142b73f78: xor r10, r8
    r10 = v4828;

    // 0x142b73f7f: mov rcx, r10
    rcx = v4837;

    // 0x142b73f86: mov r11, r10
    r11 = v4837;

    // 0x142b73fbb: mov r11, rsi
    r11 = v4909;

    // 0x142b73fcc: mov r8, rbx
    r8 = v4699;

    // 0x142b73fcf: xor r8, rsi
    r8 = v4929;

    // 0x142b73fd6: mov rcx, r8
    rcx = v4940;

    // 0x142b73fdd: mov r10, r8
    r10 = v4940;

    // 0x142b73ff1: add rdi, rax
    rdi = t50;

    // 0x142b73ff4: mov rax, r10
    rax = v4980;

    // 0x142b73ff7: sub rax, rdi
    rax = t51;

    // 0x142b74004: add r8, rax
    r8 = t52;

    // 0x142b74011: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3581;

    // 0x142b74015: xor rdx, rax
    rdx = v5015;

    // 0x142b7401c: mov rcx, rdx
    rcx = v5026;

    // 0x142b74023: mov rsi, rdx
    rsi = v5026;

    // 0x142b7402d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3986;

    // 0x142b7404a: add r8, rdi
    r8 = v4987;

    // 0x142b7404d: mov rdx, rsi
    rdx = v5086;

    // 0x142b74050: sub rdx, r8
    rdx = t53;

    // 0x142b7405d: mov r9, qword ptr [rbp - 0x48]
    r9 = v3267;

    // 0x142b74061: mov rdi, r9
    rdi = v5128;

    // 0x142b74064: xor rdi, rsi
    rdi = v5126;

    // 0x142b7406b: mov rcx, rdi
    rcx = v5139;

    // 0x142b74072: mov rax, rdi
    rax = v5139;

    // 0x142b74086: add r15, rdx
    r15 = t54;

    // 0x142b7409a: mov rdi, r9
    rdi = v5128;

    // 0x142b7409d: xor rdi, rsi
    rdi = v5189;

    // 0x142b740a4: mov rcx, rdi
    rcx = v5200;

    // 0x142b740ab: mov rdx, rdi
    rdx = v5200;

    // 0x142b740c9: mov rdi, r9
    rdi = v5128;

    // 0x142b740cc: mov r11, r9
    r11 = v5128;

    // 0x142b740cf: xor rdi, rsi
    rdi = v5247;

    // 0x142b740d6: mov rcx, rdi
    rcx = v5260;

    // 0x142b740dd: mov r14, rdi
    r14 = v5260;

    // 0x142b7410b: mov rdi, rax
    rdi = v5318;

    // 0x142b7410e: imul r15, rbx
    r15 = v5170;

    // 0x142b74119: mov r9, qword ptr [rbp - 8]
    r9 = v2856;

    // 0x142b74120: lea r13, [r8 + r15]
    r13 = t55;

    // 0x142b7412e: sub rsi, r13
    rsi = t56;

    // 0x142b74153: mov rax, r11
    rax = v5251;

    // 0x142b74156: xor rax, rdi
    rax = v5402;

    // 0x142b7415d: mov rcx, rax
    rcx = v5413;

    // 0x142b74164: mov r14, rax
    r14 = v5413;

    // 0x142b7416e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4091;

    // 0x142b74172: mov r12, qword ptr [rbp - 0x98]
    r12 = v4190;

    // 0x142b74179: mov r11, qword ptr [rbp - 0x90]
    r11 = v4464;

    // 0x142b741b8: mov r14, qword ptr [rbp - 0x48]
    r14 = v3267;

    // 0x142b741bc: mov rbx, r14
    rbx = v5508;

    // 0x142b741bf: xor rbx, rax
    rbx = v5506;

    // 0x142b741c6: mov rcx, rbx
    rcx = v5519;

    // 0x142b741cd: mov r9, rbx
    r9 = v5519;

    // 0x142b741e1: mov rcx, r9
    rcx = v5559;

    // 0x142b741e4: sub rcx, r8
    rcx = t57;

    // 0x142b741e7: sub rcx, r15
    rcx = t58;

    // 0x142b741ea: sub rcx, rsi
    rcx = v5576;

    // 0x142b741f7: add rax, rcx
    rax = t59;

    // 0x142b74204: xor r14, rbx
    r14 = v5602;

    // 0x142b7420b: mov rcx, r14
    rcx = v5611;

    // 0x142b74212: mov rdi, r14
    rdi = v5611;

    // 0x142b7421c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3587;

    // 0x142b74231: mov rcx, rdi
    rcx = v5660;

    // 0x142b74234: sub rcx, r8
    rcx = t60;

    // 0x142b74237: sub rcx, r15
    rcx = t61;

    // 0x142b7423a: mov r14, r11
    r14 = v5499;

    // 0x142b74245: sub rcx, rsi
    rcx = v5677;

    // 0x142b74248: sub rcx, rax
    rcx = v5702;

    // 0x142b74255: add r8, rcx
    r8 = t62;

    // 0x142b74258: add r13, qword ptr [rbp - 0x68]
    r13 = t63;

    // 0x142b7425c: add r13, rsi
    r13 = v5728;

    // 0x142b7425f: add r13, rax
    r13 = v5736;

    // 0x142b7426c: add rax, r13
    rax = t64;

    // 0x142b7426f: mov r13, rdx
    r13 = v5642;

    // 0x142b74276: add rax, r8
    rax = v5754;

    // 0x142b7427d: mov r11, qword ptr [rbp - 0x58]
    r11 = v4773;

    // 0x142b74286: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3118;

    // 0x142b7428d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3157;

    // 0x142b74294: sub rdx, rbx
    rdx = t65;

    // 0x142b7429d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2957;

    // 0x142b742a1: or rcx, qword ptr [rbp - 0x10]
    rcx = v4909;

    // 0x142b742a5: or rcx, rax
    rcx = v5807;

    // 0x142b742a8: or rcx, qword ptr [rbp - 0x18]
    rcx = v5057;

    // 0x142b742b0: imul rcx, rdx
    rcx = v5797;

    // 0x142b742c1: sub rsi, rbx
    rsi = t66;

    // 0x142b742c4: sub rsi, rcx
    rsi = t67;

    // 0x142b742d1: add r8, rsi
    r8 = t68;

    // 0x142b742d4: add rbx, rcx
    rbx = t69;

    // 0x142b742d7: sub rdx, rcx
    rdx = t70;

    // 0x142b742da: mov r11, qword ptr [rbp - 0x80]
    r11 = v5365;

    // 0x142b742e2: add rbx, r8
    rbx = v5887;

    // 0x142b742e5: mov rcx, rdx
    rcx = v5895;

    // 0x142b742e8: sub rcx, r8
    rcx = v5917;

    // 0x142b742eb: or r14, r13
    r14 = v5762;

    // 0x142b742ee: mov r15, r13
    r15 = v5762;

    // 0x142b742f9: add rcx, rbx
    rcx = v5909;

    // 0x142b742fc: mov r8, rcx
    r8 = v5951;

    // 0x142b742ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3581;

    // 0x142b74303: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3131;

    // 0x142b74314: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x142b7431b: mov rsi, qword ptr [rbp - 8]
    rsi = v5768;

    // 0x142b74328: setne r8b
    r8 = t71;

    // 0x142b7432c: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2826;

    // 0x142b74333: or rax, rbx
    rax = v6008;

    // 0x142b7433d: mov r13, r11
    r13 = v5903;

    // 0x142b7434a: add rcx, rdx
    rcx = v5963;

    // 0x142b74352: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3144;

    // 0x142b74359: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3267;

    // 0x142b7435d: sub rdx, rcx
    rdx = t72;

    // 0x142b74364: add rdx, rcx
    rdx = v6065;

    // 0x142b74376: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2805;

    // 0x142b74380: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3222;

    // 0x142b74387: sub rdx, rcx
    rdx = t73;

    // 0x142b74394: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4773;

    // 0x142b7439e: sub rdx, rcx
    rdx = t74;

    // 0x142b743ab: add rbx, rdx
    rbx = t75;

    // 0x142b743b6: or rax, r14
    rax = v6010;

    // 0x142b743b9: imul rbx, rax
    rbx = v6151;

    // 0x142b743bd: add rbx, r8
    rbx = t76;

    // 0x142b743c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3183;

    // 0x142b743ca: imul rcx, rax
    rcx = v6204;

    // 0x142b743d9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3209;

    // 0x142b743e0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3248;

    // 0x142b743e7: sub rcx, rdx
    rcx = t77;

    // 0x142b743ea: mov r15, qword ptr [rbp - 0x38]
    r15 = v4779;

    // 0x142b743ee: mov rax, r15
    rax = v6247;

    // 0x142b743f1: or rax, r11
    rax = v6249;

    // 0x142b743f4: or rax, qword ptr [rbp - 0x10]
    rax = v6251;

    // 0x142b743f8: or rax, r14
    rax = v6258;

    // 0x142b743fb: mov r11, qword ptr [rbp - 0x18]
    r11 = v5057;

    // 0x142b74402: imul rax, rcx
    rax = v6239;

    // 0x142b74406: add rax, rdx
    rax = t78;

    // 0x142b74454: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3235;

    // 0x142b7445b: mov rax, qword ptr [rbp - 0x40]
    rax = v3581;

    // 0x142b7445f: sub rcx, rax
    rcx = v6384;

    // 0x142b74462: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5830;

    // 0x142b74466: imul rdx, rcx
    rdx = v6388;

    // 0x142b7446a: sub rsi, rax
    rsi = v6377;

    // 0x142b7446d: add rax, rdx
    rax = v6398;

    // 0x142b74470: sub rsi, rdx
    rsi = t79;

    // 0x142b74473: sub rcx, rdx
    rcx = t80;

    // 0x142b7447a: add rax, rsi
    rax = v6410;

    // 0x142b7447d: sub rcx, rsi
    rcx = v6426;

    // 0x142b74484: add rcx, rax
    rcx = v6438;

    // 0x142b7448f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5086;

    // 0x142b744a3: mov r8, r11
    r8 = v6272;

    // 0x142b744a6: imul rax, r11
    rax = v6489;

    // 0x142b744c1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5499;

    // 0x142b744c9: sub rdi, rsi
    rdi = v6523;

    // 0x142b744e0: mov r11, qword ptr [rbp - 0x20]
    r11 = v5762;

    // 0x142b744e8: add r10, rsi
    r10 = v6563;

    // 0x142b744f8: add rax, rcx
    rax = v6587;

    // 0x142b7450d: imul rax, r15
    rax = v6614;

    // 0x142b7451b: imul r15, rcx
    r15 = v6620;

    // 0x142b74532: sub r15, rdx
    r15 = v6622;

    // 0x142b74543: imul rdi, r8
    rdi = v6644;

    // 0x142b7455b: sub r15, r8
    r15 = v6650;

    // 0x142b74565: sub r15, rcx
    r15 = v6672;

    // 0x142b74573: add rax, rdx
    rax = v6712;

    // 0x142b74579: add rax, r8
    rax = v6728;

    // 0x142b7457c: add rax, rcx
    rax = v6736;

    // 0x142b7457f: add rax, r15
    rax = v6744;

    // 0x142b74582: add rax, qword ptr [rbp - 8]
    rax = t81;

    // 0x142b74590: add rcx, rax
    rcx = t82;

    // 0x142b7459a: pop rbp
    rbp = v2057;

    // 0x142456922: mov rbp, rsp
    rbp = v6791;

    // 0x14245692c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142456947: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6595;

    // 0x1424569a6: imul rcx, rsi
    rcx = v6936;

    // 0x1424569c4: mov rsi, rcx
    rsi = v6977;

    // 0x1424569e6: mov rdi, rsi
    rdi = v6983;

    // 0x142456b2c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6983;

    // 0x142456b3a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7031;

    // 0x142456bb8: mov rax, qword ptr [rbp - 0x40]
    rax = v7417;

    // 0x142456c01: mov r9, qword ptr [rbp - 0x18]
    r9 = v7397;

    // 0x142456ee0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5980;

    // 0x142456ee7: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v6216;

    // 0x142456f03: add rcx, qword ptr [rbp - 0x30]
    rcx = v6907;

    // 0x142456f0a: mov r9, rax
    r9 = v9039;

    // 0x142456f34: imul rax, qword ptr [rbp - 0x48]
    rax = v9098;

    // 0x142456f4e: add rcx, rdi
    rcx = v9150;

    // 0x142456f51: mov rsi, qword ptr [r8 + 0x48]
    rsi = v6046;

    // 0x142456f74: mov rdi, qword ptr [r8 + 0x100]
    rdi = v6285;

    // 0x142456f7b: lea r9d, [rdi + r14]
    r9 = t83;

    // 0x142456f7f: and r9d, ebx
    r9 = t84;

    // 0x142456f82: mov r10, rdi
    r10 = v9196;

    // 0x142456f85: mov r15, rdi
    r15 = v9196;

    // 0x142456f8f: shr r10, 0x18
    r10 = t85;

    // 0x142456fa6: seta bl
    rbx = t86;

    // 0x142456fa9: add r10d, ebx
    r10 = t87;

    // 0x142456fac: lea esi, [r10 + r12]
    rsi = t88;

    // 0x142456fb0: mov r13d, esi
    r13 = t88;

    // 0x142456fb3: shl rsi, 0x18
    rsi = t89;

    // 0x142456fb7: or r9, rsi
    r9 = t90;

    // 0x142456fbf: and r13d, esi
    r13 = t91;

    // 0x142456fc2: shr r15, 0x30
    r15 = t92;

    // 0x142456fcb: mov r11, qword ptr [r8]
    r11 = v5982;

    // 0x142456fd5: mov r11, qword ptr [r8 + 8]
    r11 = v5959;

    // 0x142456fdd: mov r11, qword ptr [r8 + 0x88]
    r11 = v2058;

    // 0x142456feb: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x142456ff9: mov r11, qword ptr [r8 + 0x120]
    r11 = v2057;

    // 0x142457007: mov r11, qword ptr [r8 + 0x150]
    r11 = v6187;

    // 0x142457012: mov r11, qword ptr [r8 + 0x158]
    r11 = v2059;

    // 0x14245701d: mov r11, qword ptr [r8 + 0x170]
    r11 = v6458;

    // 0x142457035: mov r11, qword ptr [rbp - 0x50]
    r11 = v6956;

    // 0x142457041: seta sil
    rsi = t93;

    // 0x14245704e: sete al
    rax = t94;

    // 0x142457051: and eax, ebx
    rax = t95;

    // 0x142457053: or eax, esi
    rax = t96;

    // 0x142457055: add eax, r15d
    rax = t97;

    // 0x142457058: shl rax, 0x30
    rax = t98;

    // 0x142457066: and r9, rcx
    r9 = t99;

    // 0x142457073: or r9, rax
    r9 = t100;

    // 0x14245708d: sub rsi, r9
    rsi = t101;

    // 0x142457090: mov r13, qword ptr [rbp - 0x48]
    r13 = v6892;

    // 0x142457094: imul rsi, r13
    rsi = v9545;

    // 0x1424570fa: mov r9, rcx
    r9 = v9655;

    // 0x142457162: mov r8, qword ptr [rbp - 0x68]
    r8 = v6839;

    // 0x142457169: mov r12, qword ptr [rbp - 0x30]
    r12 = v6907;

    // 0x14245716d: mov rcx, r12
    rcx = v9922;

    // 0x142457180: mov r10, r13
    r10 = v9553;

    // 0x142457183: imul rdx, r13
    rdx = v9936;

    // 0x142457187: mov r11, qword ptr [rbp - 0x28]
    r11 = v6813;

    // 0x1424571b6: mov r14, rsi
    r14 = v9970;

    // 0x142457222: mov rdx, r12
    rdx = v9922;

    // 0x142457235: imul rcx, r10
    rcx = v10183;

    // 0x142457250: imul rcx, qword ptr [rbp - 0x60]
    rcx = t102;

    // 0x142457255: mov esi, ecx
    rsi = t103;

    // 0x14245725c: and esi, edx
    rsi = t104;

    // 0x14245725e: lea r14d, [rcx + 8]
    r14 = t105;

    // 0x142457262: and r14d, edx
    r14 = t106;

    // 0x142457265: mov rbx, rcx
    rbx = v10227;

    // 0x142457268: shr rbx, 0x18
    rbx = t107;

    // 0x14245726c: mov r15d, ebx
    r15 = t108;

    // 0x14245726f: and r15d, edx
    r15 = t109;

    // 0x142457275: adc ebx, 0
    rbx = t110;

    // 0x142457278: mov esi, ebx
    rsi = t110;

    // 0x14245727a: shl rbx, 0x18
    rbx = t111;

    // 0x14245727e: or r14, rbx
    r14 = t112;

    // 0x142457281: and esi, edx
    rsi = t113;

    // 0x142457283: shr rcx, 0x30
    rcx = t114;

    // 0x14245728a: adc cx, 0
    rcx = t115;

    // 0x14245728e: movzx ebx, cx
    rbx = t116;

    // 0x142457291: shl rbx, 0x30
    rbx = t117;

    // 0x14245729f: and r14, rcx
    r14 = t118;

    // 0x1424572a9: sub r14, r10
    r14 = t119;

    // 0x1424572b6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9110;

    // 0x1424572ba: mov rsi, rdx
    rsi = v10371;

    // 0x1424572bd: xor rsi, r15
    rsi = v10369;

    // 0x1424572c4: mov rcx, rsi
    rcx = v10382;

    // 0x1424572cb: mov r12, rsi
    r12 = v10382;

    // 0x1424572d5: add r14, rbx
    r14 = t120;

    // 0x1424572e9: mov rbx, rdx
    rbx = v10371;

    // 0x1424572ec: xor rbx, rsi
    rbx = v10430;

    // 0x1424572f3: mov rcx, rbx
    rcx = v10441;

    // 0x1424572fa: mov r15, rbx
    r15 = v10441;

    // 0x142457325: mov r11, rdx
    r11 = v10371;

    // 0x142457328: xor r11, rbx
    r11 = v10497;

    // 0x14245732f: mov rcx, r11
    rcx = v10508;

    // 0x142457336: mov r15, r11
    r15 = v10508;

    // 0x142457370: mov r11, rdx
    r11 = v10371;

    // 0x142457373: xor r11, rsi
    r11 = v10591;

    // 0x14245737a: mov rcx, r11
    rcx = v10602;

    // 0x142457381: mov r15, r11
    r15 = v10602;

    // 0x1424573c8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9970;

    // 0x1424573cf: mov rsi, r9
    rsi = v10689;

    // 0x1424573d9: mov rcx, rsi
    rcx = v10700;

    // 0x1424573e0: mov r15, rsi
    r15 = v10700;

    // 0x142457402: mov r11, r9
    r11 = v10689;

    // 0x14245740c: mov rcx, r11
    rcx = v10769;

    // 0x142457413: mov rdx, r11
    rdx = v10769;

    // 0x14245743e: mov r11, r9
    r11 = v10689;

    // 0x142457448: mov rcx, r11
    rcx = v10836;

    // 0x14245744f: mov r15, r11
    r15 = v10836;

    // 0x14245746d: mov rax, r9
    rax = v10689;

    // 0x142457477: mov rcx, rax
    rcx = v10894;

    // 0x14245747e: mov r11, rax
    r11 = v10894;

    // 0x1424574f1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9131;

    // 0x1424574fc: mov rsi, rdx
    rsi = v11051;

    // 0x142457524: mov rax, rbx
    rax = v11142;

    // 0x142457527: or rax, r8
    rax = v11144;

    // 0x14245752a: imul r14, rax
    r14 = v10411;

    // 0x14245753c: mov rdi, rcx
    rdi = v11168;

    // 0x142457542: mov rdx, rdi
    rdx = v11172;

    // 0x142457545: sub rdx, r14
    rdx = t121;

    // 0x142457548: mov r11, rdx
    r11 = v11182;

    // 0x14245754b: add r14, r10
    r14 = t122;

    // 0x142457552: imul rsi, rax
    rsi = v11059;

    // 0x142457560: mov r14, rdi
    r14 = v11234;

    // 0x14245756d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6839;

    // 0x142457574: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6813;

    // 0x14245758b: mov r10, rax
    r10 = v11275;

    // 0x1424575ac: mov r8, rax
    r8 = v11296;

    // 0x1424575b9: mov rdi, r9
    rdi = v11029;

    // 0x1424575c3: mov rcx, rdi
    rcx = v11317;

    // 0x1424575ca: mov rax, rdi
    rax = v11317;

    // 0x1424575ef: mov rsi, r9
    rsi = v11029;

    // 0x1424575f9: mov rcx, rsi
    rcx = v11387;

    // 0x142457600: mov rdi, rsi
    rdi = v11387;

    // 0x14245762b: mov rdi, r9
    rdi = v11029;

    // 0x142457635: mov rcx, rdi
    rcx = v11454;

    // 0x14245763c: mov r8, rdi
    r8 = v11454;

    // 0x14245765d: mov rsi, rcx
    rsi = v11503;

    // 0x142457660: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6892;

    // 0x142457664: imul r11, rcx
    r11 = v11190;

    // 0x14245766f: imul r14, rcx
    r14 = v11242;

    // 0x14245767a: imul r10, rcx
    r10 = v11283;

    // 0x14245768f: mov r13, rbx
    r13 = v11142;

    // 0x142457692: imul r13, rcx
    r13 = v11559;

    // 0x142457696: add r13, qword ptr [rbp - 0xa8]
    r13 = t123;

    // 0x1424576bb: mov rsi, r9
    rsi = v11029;

    // 0x1424576c5: mov rcx, rsi
    rcx = v11624;

    // 0x1424576cc: mov r11, rsi
    r11 = v11624;

    // 0x1424576fe: mov r10, rcx
    r10 = v11695;

    // 0x14245770b: mov rsi, r9
    rsi = v11029;

    // 0x142457715: mov rcx, rsi
    rcx = v11715;

    // 0x14245771c: mov rdi, rsi
    rdi = v11715;

    // 0x142457729: mov r9, rdi
    r9 = v11744;

    // 0x142457736: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9110;

    // 0x14245773a: xor rdi, rsi
    rdi = v11753;

    // 0x142457741: mov rcx, rdi
    rcx = v11764;

    // 0x142457748: mov r8, rdi
    r8 = v11764;

    // 0x142457759: mov r11, r9
    r11 = v11797;

    // 0x14245776a: mov r9, r8
    r9 = v11828;

    // 0x142457790: imul r8, rbx
    r8 = v11872;

    // 0x1424577a8: add r13, rcx
    r13 = v11567;

    // 0x1424577ab: sub r8, rcx
    r8 = v11874;

    // 0x1424577bc: imul rdx, qword ptr [rbp - 0x58]
    rdx = t124;

    // 0x1424577cb: mov rdi, rdx
    rdi = v11920;

    // 0x1424577ce: xor rdi, rax
    rdi = t125;

    // 0x1424577d1: imul rdi, rax
    rdi = t126;

    // 0x1424577d5: mov rcx, rdi
    rcx = v11935;

    // 0x1424577d8: shr rcx, 0x3c
    rcx = t127;

    // 0x1424577dc: mov rsi, rdi
    rsi = v11935;

    // 0x1424577df: shr rsi, 0x20
    rsi = t128;

    // 0x1424577e3: shr rsi, cl
    rsi = t129;

    // 0x1424577f0: mov rbx, rdx
    rbx = v11920;

    // 0x1424577f3: xor rbx, r11
    rbx = t130;

    // 0x1424577f6: imul rbx, r11
    rbx = t131;

    // 0x1424577fa: mov rcx, rbx
    rcx = v11975;

    // 0x1424577fd: shr rcx, 0x3c
    rcx = t132;

    // 0x142457801: mov r12, rbx
    r12 = v11975;

    // 0x142457804: shr r12, 0x20
    r12 = t133;

    // 0x142457808: shr r12, cl
    r12 = t134;

    // 0x14245780b: xor rsi, rdi
    rsi = t135;

    // 0x14245780e: xor r12, rbx
    r12 = t136;

    // 0x142457811: imul r12, r11
    r12 = t137;

    // 0x142457815: imul rsi, rax
    rsi = t138;

    // 0x142457819: xor r12, rsi
    r12 = t139;

    // 0x142457826: xor r15, r12
    r15 = t140;

    // 0x142457833: mov r11, rdx
    r11 = v11920;

    // 0x142457836: xor r11, rdi
    r11 = t141;

    // 0x142457839: imul r11, rdi
    r11 = t142;

    // 0x14245783d: mov rcx, r11
    rcx = v12053;

    // 0x142457840: shr rcx, 0x3c
    rcx = t143;

    // 0x142457844: mov rbx, r11
    rbx = v12053;

    // 0x142457847: shr rbx, 0x20
    rbx = t144;

    // 0x14245784b: shr rbx, cl
    rbx = t145;

    // 0x14245784e: xor rbx, r11
    rbx = t146;

    // 0x142457851: imul rbx, rdi
    rbx = t147;

    // 0x142457855: xor rbx, rsi
    rbx = t148;

    // 0x142457862: xor rcx, rbx
    rcx = t149;

    // 0x14245787c: mov rax, qword ptr [rbp - 0x30]
    rax = v10729;

    // 0x142457884: add r13, rdi
    r13 = v11900;

    // 0x142457889: or rcx, r15
    rcx = t150;

    // 0x14245788c: sete bl
    rbx = t151;

    // 0x142457899: mov r15, rdx
    r15 = v11920;

    // 0x14245789c: xor r15, r11
    r15 = t152;

    // 0x14245789f: imul r15, r11
    r15 = t153;

    // 0x1424578a3: mov rcx, r15
    rcx = v12179;

    // 0x1424578a6: shr rcx, 0x3c
    rcx = t154;

    // 0x1424578aa: mov r12, r15
    r12 = v12179;

    // 0x1424578ad: shr r12, 0x20
    r12 = t155;

    // 0x1424578b1: shr r12, cl
    r12 = t156;

    // 0x1424578b4: xor r12, r15
    r12 = t157;

    // 0x1424578b7: imul r12, r11
    r12 = t158;

    // 0x1424578bb: xor r12, rsi
    r12 = t159;

    // 0x1424578ce: sete r11b
    r11 = t160;

    // 0x1424578d2: mov r12, r11
    r12 = v12243;

    // 0x1424578df: xor rdx, r11
    rdx = t161;

    // 0x1424578e2: imul rdx, r11
    rdx = t162;

    // 0x1424578e6: mov rcx, rdx
    rcx = v12256;

    // 0x1424578e9: shr rcx, 0x3c
    rcx = t163;

    // 0x1424578ed: mov r15, rdx
    r15 = v12256;

    // 0x1424578f0: shr r15, 0x20
    r15 = t164;

    // 0x1424578f4: shr r15, cl
    r15 = t165;

    // 0x1424578f7: and r12d, ebx
    r12 = t166;

    // 0x1424578fe: xor r15, rdx
    r15 = t167;

    // 0x142457901: imul r15, r11
    r15 = t168;

    // 0x142457905: xor r15, rsi
    r15 = t169;

    // 0x14245790f: sub r8, rdi
    r8 = v11908;

    // 0x14245791c: add rdi, r15
    rdi = t170;

    // 0x14245791f: add rdi, r8
    rdi = t171;

    // 0x142457922: mov r14, qword ptr [rbp - 0x68]
    r14 = v6839;

    // 0x142457932: mov rdx, r9
    rdx = v11835;

    // 0x142457938: imul rdi, r12
    rdi = t172;

    // 0x14245793c: mov r9, r10
    r9 = v11702;

    // 0x142457951: mov rcx, r8
    rcx = v12333;

    // 0x142457954: sub rcx, rdi
    rcx = t173;

    // 0x142457964: add rsi, rcx
    rsi = t174;

    // 0x14245796b: sub rcx, rsi
    rcx = v12429;

    // 0x142457978: add r9, rcx
    r9 = t175;

    // 0x142457985: mov r10, qword ptr [rbp - 0x88]
    r10 = v9048;

    // 0x14245798c: mov r15, r10
    r15 = v12479;

    // 0x14245798f: xor r15, rbx
    r15 = v12477;

    // 0x142457996: mov rcx, r15
    rcx = v12490;

    // 0x14245799d: mov r12, r15
    r12 = v12490;

    // 0x1424579b1: mov rdx, r10
    rdx = v12479;

    // 0x1424579b4: xor rdx, r11
    rdx = v12519;

    // 0x1424579bb: mov rcx, rdx
    rcx = v12530;

    // 0x1424579c2: mov rax, rdx
    rax = v12530;

    // 0x1424579f4: mov r15, r10
    r15 = v12479;

    // 0x1424579f7: mov rdx, r10
    rdx = v12479;

    // 0x1424579fa: xor rdx, rax
    rdx = v12597;

    // 0x142457a01: mov rcx, rdx
    rcx = v12610;

    // 0x142457a08: mov r11, rdx
    r11 = v12610;

    // 0x142457a29: add r13, rdi
    r13 = t176;

    // 0x142457a2c: add r13, rsi
    r13 = v12666;

    // 0x142457a33: mov r10, qword ptr [rbp - 0x48]
    r10 = v6892;

    // 0x142457a3e: imul r9, r14
    r9 = v12469;

    // 0x142457a42: add r13, r9
    r13 = t177;

    // 0x142457a5c: mov r11, r15
    r11 = v12599;

    // 0x142457a5f: xor r11, rdx
    r11 = v12738;

    // 0x142457a66: mov rcx, r11
    rcx = v12749;

    // 0x142457a6d: mov rbx, r11
    rbx = v12749;

    // 0x142457a77: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11192;

    // 0x142457a7b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11514;

    // 0x142457a86: mov r14, qword ptr [rbp - 0x70]
    r14 = v11215;

    // 0x142457a8a: mov r13, qword ptr [rbp - 0x100]
    r13 = v11529;

    // 0x142457a9d: mov rdx, r10
    rdx = v12686;

    // 0x142457abf: mov r10, rcx
    r10 = v12838;

    // 0x142457ad0: mov rdx, r15
    rdx = v12599;

    // 0x142457ad3: xor rdx, rax
    rdx = v12858;

    // 0x142457ada: mov rcx, rdx
    rcx = v12869;

    // 0x142457ae1: mov rbx, rdx
    rbx = v12869;

    // 0x142457aff: sub r8, rdi
    r8 = t178;

    // 0x142457b02: sub r8, rsi
    r8 = v12935;

    // 0x142457b05: sub r8, r9
    r8 = t179;

    // 0x142457b12: add rax, r8
    rax = t180;

    // 0x142457b19: add rax, qword ptr [rbp - 0xf8]
    rax = v12710;

    // 0x142457b2e: mov r14, qword ptr [rbp - 0x50]
    r14 = v10144;

    // 0x142457b32: mov r15, r14
    r15 = v12994;

    // 0x142457b43: mov rdx, r14
    rdx = v12994;

    // 0x142457b46: mov r8, r14
    r8 = v12994;

    // 0x142457b4d: mov r11, qword ptr [rbp - 0x20]
    r11 = v9341;

    // 0x142457b51: add r11, rdx
    r11 = t181;

    // 0x142457b56: mov rax, qword ptr [rbp - 0x80]
    rax = v11582;

    // 0x142457b64: or rcx, qword ptr [rbp - 0x30]
    rcx = v13047;

    // 0x142457b68: mov r14, qword ptr [rbp - 0x18]
    r14 = v11142;

    // 0x142457b79: or rcx, rdi
    rcx = v13049;

    // 0x142457b7c: imul rcx, r11
    rcx = v13014;

    // 0x142457b87: sub r13, rcx
    r13 = t182;

    // 0x142457b8a: imul r13, qword ptr [rbp - 0x28]
    r13 = t183;

    // 0x142457b8f: add r13, rcx
    r13 = t184;

    // 0x142457b92: mov r9, qword ptr [rbp - 0x40]
    r9 = v9110;

    // 0x142457b96: mov rdi, r9
    rdi = v13122;

    // 0x142457ba3: xor rdi, rax
    rdi = v13126;

    // 0x142457baa: mov rcx, rdi
    rcx = v13135;

    // 0x142457bb1: mov r8, rdi
    r8 = v13135;

    // 0x142457bcb: mov r8, r9
    r8 = v13122;

    // 0x142457bce: xor r8, rdi
    r8 = v13175;

    // 0x142457bd5: mov rcx, r8
    rcx = v13186;

    // 0x142457bd8: mov r9, r8
    r9 = v13186;

    // 0x142457bef: add r15, r13
    r15 = t185;

    // 0x142457bf8: mov rax, qword ptr [rbp - 0xe8]
    rax = v9970;

    // 0x142457c62: mov r10, qword ptr [rbp - 0x110]
    r10 = v11346;

    // 0x142457c69: mov r12, qword ptr [rbp - 0x108]
    r12 = v11544;

    // 0x142457c98: mov rdi, rax
    rdi = v13447;

    // 0x142457c9b: sub rdx, r13
    rdx = t186;

    // 0x142457c9e: mov rax, r11
    rax = v13014;

    // 0x142457ca1: sub rax, r13
    rax = t187;

    // 0x142457ca8: add rsi, rdx
    rsi = t188;

    // 0x142457cab: mov r8, qword ptr [rbp - 0x10]
    r8 = v12390;

    // 0x142457cb3: add r15, rsi
    r15 = v13233;

    // 0x142457cb6: mov r13, qword ptr [rbp - 0x148]
    r13 = v9354;

    // 0x142457cbd: add rdx, r13
    rdx = t189;

    // 0x142457cc0: sub rdx, rsi
    rdx = v13502;

    // 0x142457cc3: sub rax, rsi
    rax = v13466;

    // 0x142457cc6: mov r10, qword ptr [rbp - 0x68]
    r10 = v12688;

    // 0x142457cca: imul rdx, r10
    rdx = v13510;

    // 0x142457cce: add r15, rdx
    r15 = t190;

    // 0x142457cd1: sub rax, rdx
    rax = t191;

    // 0x142457cd4: mov r11, qword ptr [rbp - 0x78]
    r11 = v12838;

    // 0x142457cdc: add rax, r15
    rax = v13532;

    // 0x142457ced: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10144;

    // 0x142457cf5: mov r12, r14
    r12 = v13056;

    // 0x142457cf8: mov rcx, r14
    rcx = v13056;

    // 0x142457cfb: imul rcx, rbx
    rcx = v13575;

    // 0x142457d28: mov rcx, rbx
    rcx = v13575;

    // 0x142457d43: mov r15, qword ptr [rbp - 0xe0]
    r15 = v11850;

    // 0x142457d58: mov r14, rdi
    r14 = v13454;

    // 0x142457d5f: mov rcx, rbx
    rcx = v13631;

    // 0x142457d62: sub rcx, rax
    rcx = v13653;

    // 0x142457d71: add rdx, rdi
    rdx = v13595;

    // 0x142457d82: sub rsi, rdi
    rsi = v13687;

    // 0x142457d85: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9181;

    // 0x142457d8f: sub rdi, rax
    rdi = v13701;

    // 0x142457d9c: sub rbx, rax
    rbx = v13725;

    // 0x142457d9f: mov rax, rdi
    rax = v13709;

    // 0x142457da2: sub rax, rcx
    rax = v13741;

    // 0x142457da5: sub rbx, rcx
    rbx = v13733;

    // 0x142457da8: mov r9, qword ptr [rbp - 0x28]
    r9 = v12286;

    // 0x142457dac: imul rax, r9
    rax = t192;

    // 0x142457db0: add rdx, rax
    rdx = t193;

    // 0x142457db3: sub rsi, rax
    rsi = t194;

    // 0x142457db6: sub rbx, rax
    rbx = t195;

    // 0x142457dbd: add rdx, rsi
    rdx = v13765;

    // 0x142457dc0: sub rbx, rsi
    rbx = v13781;

    // 0x142457dc3: or r11, r10
    r11 = v13526;

    // 0x142457dca: imul rbx, r11
    rbx = v13801;

    // 0x142457dce: add rbx, rdx
    rbx = t196;

    // 0x142457dd1: mov rcx, r12
    rcx = v13581;

    // 0x142457dd4: imul rcx, r13
    rcx = v13500;

    // 0x142457de2: mov r11, qword ptr [rbp - 0x50]
    r11 = v10144;

    // 0x142457de6: mov rsi, r11
    rsi = v13847;

    // 0x142457df7: imul rax, rcx
    rax = t197;

    // 0x142457dfb: mov rdi, rax
    rdi = v13857;

    // 0x142457dfe: sub rdi, r13
    rdi = t198;

    // 0x142457e01: add rdi, rsi
    rdi = t199;

    // 0x142457e0e: imul rcx, rsi
    rcx = t200;

    // 0x142457e12: add rcx, r13
    rcx = t201;

    // 0x142457e19: mov r12, r15
    r12 = v13639;

    // 0x142457e1c: add rcx, rdi
    rcx = v13885;

    // 0x142457e1f: sub rax, rdi
    rax = v13857;

    // 0x142457e22: imul rsi, r13
    rsi = t202;

    // 0x142457e26: add rsi, rax
    rsi = t203;

    // 0x142457e33: imul r8, r13
    r8 = t204;

    // 0x142457e37: mov rdi, rax
    rdi = v13907;

    // 0x142457e3a: sub rax, r13
    rax = t205;

    // 0x142457e45: add rax, rdx
    rax = t206;

    // 0x142457e48: mov r13, qword ptr [rbp - 0x30]
    r13 = v10729;

    // 0x142457e50: add rcx, rsi
    rcx = v13899;

    // 0x142457e53: sub rdi, rsi
    rdi = v13933;

    // 0x142457e56: sub rax, rsi
    rax = v13958;

    // 0x142457e59: add r8, rdi
    r8 = t207;

    // 0x142457e5c: imul r8, r9
    r8 = t208;

    // 0x142457e60: add rcx, r8
    rcx = t209;

    // 0x142457e63: sub rax, r8
    rax = t210;

    // 0x142457e66: sub rdi, r8
    rdi = t211;

    // 0x142457e69: mov r9, qword ptr [rbp - 0x10]
    r9 = v12390;

    // 0x142457e71: add rcx, rax
    rcx = v14008;

    // 0x142457e74: sub rdi, rax
    rdi = v14024;

    // 0x142457e77: mov r15, qword ptr [rbp - 0x48]
    r15 = v13809;

    // 0x142457e7b: imul rdi, r15
    rdi = v14046;

    // 0x142457e7f: add rdi, rcx
    rdi = t212;

    // 0x142457e8c: mov rax, r11
    rax = v13847;

    // 0x142457e93: mov r11, qword ptr [rbp - 0x88]
    r11 = v9048;

    // 0x142457e9a: sub rax, r11
    rax = v14072;

    // 0x142457eaa: imul rax, qword ptr [rbp - 0x18]
    rax = v14088;

    // 0x142457ecc: sub rcx, rdx
    rcx = v14086;

    // 0x142457ecf: mov rsi, rcx
    rsi = v14124;

    // 0x142457ed2: sub rsi, r11
    rsi = v14132;

    // 0x142457ee1: add rax, r11
    rax = v14096;

    // 0x142457ee4: add rax, rdx
    rax = v14174;

    // 0x142457eeb: sub r10, rsi
    r10 = v14158;

    // 0x142457eee: sub rcx, rsi
    rcx = v14166;

    // 0x142457ef1: add rax, rsi
    rax = v14182;

    // 0x142457ef4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12286;

    // 0x142457ef8: or r9, rsi
    r9 = v14218;

    // 0x142457f02: imul r10, r9
    r10 = t213;

    // 0x142457f06: sub rcx, r10
    rcx = t214;

    // 0x142457f09: add rax, r10
    rax = t215;

    // 0x142457f16: add r8, rax
    r8 = t216;

    // 0x142457f19: imul rcx, r15
    rcx = v14242;

    // 0x142457f1d: add r8, rcx
    r8 = t217;

    // 0x142457f20: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10667;

    // 0x142457f2e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v9196;

    // 0x142457f35: mov r10, qword ptr [rbp - 0x118]
    r10 = v11029;

    // 0x142457f3c: sub rcx, r10
    rcx = t218;

    // 0x142457f4b: and eax, esi
    rax = t219;

    // 0x142457f4d: or rax, r15
    rax = t220;

    // 0x142457f50: imul rax, rcx
    rax = t221;

    // 0x142457f54: add rax, r10
    rax = t222;

    // 0x142457f64: mov r10, qword ptr [rbp - 0x168]
    r10 = v9696;

    // 0x142457f6e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9655;

    // 0x142457f8a: mov r11, rsi
    r11 = v14390;

    // 0x142457f90: mov rsi, rdx
    rsi = v14410;

    // 0x142457fb8: or rsi, r10
    rsi = v14445;

    // 0x142457fe5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5980;

    // 0x142457fec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12973;

    // 0x142457ff3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13554;

    // 0x142458020: or r8, r10
    r8 = v14445;

    // 0x142458043: mov rcx, r9
    rcx = v14467;

    // 0x142458053: mov r11, qword ptr [rbp - 0x50]
    r11 = v10144;

    // 0x142458057: mov rbx, r11
    rbx = v14637;

    // 0x14245805e: sub rbx, qword ptr [rbp - 0x58]
    rbx = t223;

    // 0x142458062: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11142;

    // 0x142458066: imul rbx, rdi
    rbx = v14645;

    // 0x142458074: imul rax, rdi
    rax = v14659;

    // 0x142458089: imul r13, rdi
    r13 = v14676;

    // 0x14245808d: mov r9, rdi
    r9 = v14653;

    // 0x142458090: imul rdi, rdx
    rdi = v14627;

    // 0x1424580cb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11850;

    // 0x1424580d6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9393;

    // 0x1424580da: imul r9, rsi
    r9 = v14775;

    // 0x1424580ec: imul r12, rsi
    r12 = t224;

    // 0x1424580fa: imul rsi, r9
    rsi = t225;

    // 0x1424580fe: add r12, rsi
    r12 = t226;

    // 0x142458101: mov r9, r12
    r9 = v14804;

    // 0x142458108: mov r15, r11
    r15 = v14637;

    // 0x142458119: mov r14, qword ptr [rbp - 0x58]
    r14 = v9406;

    // 0x14245811d: add r14, rbx
    r14 = t227;

    // 0x142458124: sub r11, r14
    r11 = t228;

    // 0x14245812b: mov r14, qword ptr [rbp - 0x20]
    r14 = v14600;

    // 0x14245813e: add rdi, rcx
    rdi = v14684;

    // 0x14245814d: mov r14, qword ptr [rbp - 0x90]
    r14 = v14688;

    // 0x142458154: add r14, rdi
    r14 = v14910;

    // 0x142458157: sub rax, rdi
    rax = v14732;

    // 0x14245815a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v14713;

    // 0x142458164: add rdi, qword ptr [rbp - 0x190]
    rdi = v14928;

    // 0x14245816b: sub r8, rcx
    r8 = v14930;

    // 0x14245816e: sub rdi, rcx
    rdi = v14938;

    // 0x142458171: sub r8, rdx
    r8 = v14946;

    // 0x142458174: sub rdi, rdx
    rdi = v14954;

    // 0x142458177: imul r8, qword ptr [rbp - 0x28]
    r8 = t229;

    // 0x14245817c: mov rcx, r14
    rcx = v14912;

    // 0x14245817f: add rcx, r8
    rcx = t230;

    // 0x142458182: sub rax, r8
    rax = t231;

    // 0x142458185: sub rdi, r8
    rdi = t232;

    // 0x14245818d: add rcx, rax
    rcx = v14984;

    // 0x142458190: sub rdi, rax
    rdi = v15000;

    // 0x142458193: imul rdi, qword ptr [rbp - 0x48]
    rdi = v15020;

    // 0x142458198: add rdi, rcx
    rdi = t233;

    // 0x14245819b: mov rax, qword ptr [rbp - 0xc0]
    rax = v5980;

    // 0x1424581b7: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9380;

    // 0x1424581be: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14742;

    // 0x1424581c2: add rcx, rdx
    rcx = t234;

    // 0x1424581cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14757;

    // 0x1424581d5: add r15, rdx
    r15 = v15055;

    // 0x1424581d8: sub rax, rdx
    rax = v15075;

    // 0x1424581db: sub rcx, rdx
    rcx = v15063;

    // 0x1424581de: mov r8, qword ptr [rbp - 0x30]
    r8 = v10729;

    // 0x1424581e6: add r15, rax
    r15 = v15089;

    // 0x1424581e9: sub rcx, rax
    rcx = v15105;

    // 0x1424581ec: mov rdi, rcx
    rdi = v15127;

    // 0x1424581ef: mov rax, qword ptr [rbp - 0x18]
    rax = v14777;

    // 0x1424581fd: imul rax, rcx
    rax = t235;

    // 0x142458201: mov r14, qword ptr [rbp - 0x60]
    r14 = v9393;

    // 0x142458205: add rax, r14
    rax = t236;

    // 0x142458208: imul r14, rcx
    r14 = t237;

    // 0x14245820c: sub rsi, r9
    rsi = v14800;

    // 0x14245820f: add r14, rsi
    r14 = t238;

    // 0x142458216: add r9, r14
    r9 = v15175;

    // 0x142458219: sub r12, r9
    r12 = v14804;

    // 0x14245821c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14220;

    // 0x142458223: imul r12, rcx
    r12 = t239;

    // 0x142458227: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13809;

    // 0x14245822b: or rcx, rdx
    rcx = t240;

    // 0x14245822e: imul rdi, rcx
    rdi = t241;

    // 0x142458232: add rdi, r15
    rdi = t242;

    // 0x142458235: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5980;

    // 0x142458243: add rax, r9
    rax = v15147;

    // 0x142458246: sub rsi, r14
    rsi = v15159;

    // 0x142458249: add rax, r12
    rax = t243;

    // 0x14245824c: sub rsi, r12
    rsi = t244;

    // 0x14245824f: mov rdi, rdx
    rdi = v15201;

    // 0x142458252: imul rsi, rdx
    rsi = v15259;

    // 0x142458256: add rsi, rax
    rsi = t245;

    // 0x142458260: mov r14, rcx
    r14 = v15222;

    // 0x142458263: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13647;

    // 0x14245826b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v14828;

    // 0x14245826f: sub r10, rsi
    r10 = t246;

    // 0x142458272: sub r10, r11
    r10 = v15302;

    // 0x142458279: mov r15, r8
    r15 = v15113;

    // 0x14245827c: add r10, r11
    r10 = v14855;

    // 0x14245827f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9406;

    // 0x14245828d: imul rcx, rax
    rcx = t247;

    // 0x14245829f: add rbx, r10
    rbx = v14655;

    // 0x1424582a2: sub rdx, r10
    rdx = v15342;

    // 0x1424582a5: lea rax, [r10 + rsi]
    rax = v15300;

    // 0x1424582a9: sub rdx, rsi
    rdx = t248;

    // 0x1424582ac: sub rcx, rbx
    rcx = t249;

    // 0x1424582af: mov r8, qword ptr [rbp - 0x28]
    r8 = v12286;

    // 0x1424582b3: imul rcx, r8
    rcx = t250;

    // 0x1424582b7: add rax, rcx
    rax = t251;

    // 0x1424582ba: sub rdx, rcx
    rdx = t252;

    // 0x1424582bd: add rcx, rbx
    rcx = t253;

    // 0x1424582c0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12390;

    // 0x1424582c8: add rax, rdx
    rax = v15386;

    // 0x1424582cb: add rcx, rdx
    rcx = v15402;

    // 0x1424582ce: neg rcx
    rcx = t254;

    // 0x1424582d1: imul rcx, rdi
    rcx = v15432;

    // 0x1424582d5: add rcx, rax
    rcx = t255;

    // 0x1424582df: mov al, byte ptr [rbp - 1]
    rax = t256;

    // 0x1424582e2: not al
    rax = t257;

    // 0x1424582e4: or al, byte ptr [rbp - 2]
    rax = t257;

    // 0x1424582e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9166;

    // 0x1424582ee: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9419;

    // 0x1424582f5: sub rdx, rcx
    rdx = t258;

    // 0x1424582fe: mov r9, qword ptr [rbp - 0x78]
    r9 = v12838;

    // 0x142458302: or rax, r9
    rax = v15495;

    // 0x142458309: add rax, rcx
    rax = v15474;

    // 0x142458324: mov r11, qword ptr [rbp - 0x20]
    r11 = v14869;

    // 0x142458328: sub r13, r11
    r13 = v14678;

    // 0x142458332: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12315;

    // 0x142458339: add rcx, r13
    rcx = t259;

    // 0x14245833c: sub rcx, rax
    rcx = v15561;

    // 0x14245833f: mov rdx, rcx
    rdx = v15569;

    // 0x14245834c: add rcx, rdx
    rcx = t260;

    // 0x14245834f: imul rcx, r8
    rcx = t261;

    // 0x142458353: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12408;

    // 0x14245835d: sub rdx, rax
    rdx = v15595;

    // 0x142458360: sub rdx, rcx
    rdx = t262;

    // 0x142458363: mov rdi, rdx
    rdi = v15611;

    // 0x142458370: add rdx, rdi
    rdx = t263;

    // 0x14245837e: mov rdi, rsi
    rdi = v15410;

    // 0x142458381: sub r13, rax
    r13 = v15631;

    // 0x142458384: sub r13, rcx
    r13 = t264;

    // 0x142458387: sub r13, rdx
    r13 = v15653;

    // 0x142458394: add rsi, r13
    rsi = t265;

    // 0x142458397: mov r10, qword ptr [rbp - 0xb8]
    r10 = v14661;

    // 0x14245839e: add r10, qword ptr [rbp - 0xa8]
    r10 = t266;

    // 0x1424583a5: add r10, r11
    r10 = v15681;

    // 0x1424583a8: add r10, rax
    r10 = v15689;

    // 0x1424583ab: add r10, rcx
    r10 = t267;

    // 0x1424583ae: add r10, rdx
    r10 = v15705;

    // 0x1424583bb: add rax, r10
    rax = t268;

    // 0x1424583c2: add rax, rsi
    rax = v15723;

    // 0x1424583de: mov rax, qword ptr [rbp - 0x170]
    rax = v11146;

    // 0x1424583e5: imul rsi, rax
    rsi = v15758;

    // 0x1424583f6: imul rcx, r8
    rcx = t269;

    // 0x142458404: imul rax, rdx
    rax = v15786;

    // 0x142458408: sub rsi, rcx
    rsi = t270;

    // 0x14245840b: add rdx, rsi
    rdx = t271;

    // 0x142458412: sub rsi, rdx
    rsi = v15792;

    // 0x142458415: mov r8, rdx
    r8 = v15808;

    // 0x142458422: add rdx, rsi
    rdx = t272;

    // 0x142458425: imul rdx, qword ptr [rbp - 0x68]
    rdx = v15824;

    // 0x14245842a: sub rsi, rdx
    rsi = t273;

    // 0x14245842d: mov rdi, rsi
    rdi = v15836;

    // 0x14245843a: add rsi, rdi
    rsi = t274;

    // 0x142458448: add rax, rcx
    rax = t275;

    // 0x14245844b: add rax, r8
    rax = v15868;

    // 0x14245844e: add rax, rdx
    rax = t276;

    // 0x142458451: add rax, rsi
    rax = v15884;

    // 0x14245845e: add rcx, rax
    rcx = t277;

    // 0x142458461: add rcx, qword ptr [rbp - 0x70]
    rcx = t278;

    // 0x142458465: mov r12, r14
    r12 = v15292;

    // 0x14245846f: pop rbp
    rbp = v6786;

    // 0x140415c0c: mov rsp, r12
    rsp = v15918;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13831;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6081;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14060;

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
    rax = v14272;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14336;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15032;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15214;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15273;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15444;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15508;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v15946;

    // 0x1401b0df3: mov r8, rcx
    r8 = v15946;

    // 0x1401b0df6: imul r8, rax
    r8 = t279;

    // 0x1401b0dfa: mov r14, r8
    r14 = v16098;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t280;

    // 0x1401b0e01: mov rcx, r8
    rcx = v16098;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t281;

    // 0x1401b0e08: mov r15, r14
    r15 = v16104;

    // 0x1401b0e0b: shr r15, cl
    r15 = t282;

    // 0x1401b0e17: xor r15, r8
    r15 = t283;

    // 0x1401b0e1a: imul r15, rax
    r15 = t284;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t285;

    // 0x1401b0e21: shr r14, cl
    r14 = t286;

    // 0x1401b0e24: xor r14, r8
    r14 = t287;

    // 0x1401b0e27: imul r14, rax
    r14 = t288;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t289;

    // 0x1401b0e38: imul rcx, r14
    rcx = t290;

    // 0x1401b0e46: xor rax, rcx
    rax = t291;

    // 0x1401b0e51: sub r8, rcx
    r8 = v16197;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t292;

    // 0x1401b0e69: neg rcx
    rcx = t293;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t294;

    // 0x1401b0e89: xor r8, rcx
    r8 = t295;

    // 0x1401b0e96: imul rcx, r15
    rcx = t296;

    // 0x1401b0ea1: neg rcx
    rcx = t297;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t298;

    // 0x1401b0eba: imul rcx, r14
    rcx = t299;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t300;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v16305;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v16293;

    // 0x14027c200: mov rax, rcx
    rax = v16320;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t301;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t302;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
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
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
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
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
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
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t345;
    *(uint8_t*)0x7fff001fef3e = t346;
    *(uint8_t*)0x7fff001fef3d = t347;
    *(uint8_t*)0x7fff001fef3c = t348;
    *(uint8_t*)0x7fff001fef3b = t349;
    *(uint8_t*)0x7fff001fef3a = t350;
    *(uint8_t*)0x7fff001fef39 = t351;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t359;
    *(uint8_t*)0x7fff001fef66 = t360;
    *(uint8_t*)0x7fff001fef65 = t361;
    *(uint8_t*)0x7fff001fef64 = t362;
    *(uint8_t*)0x7fff001fef63 = t363;
    *(uint8_t*)0x7fff001fef62 = t364;
    *(uint8_t*)0x7fff001fef61 = t365;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t373;
    *(uint8_t*)0x7fff001fef9e = t374;
    *(uint8_t*)0x7fff001fef9d = t375;
    *(uint8_t*)0x7fff001fef9c = t376;
    *(uint8_t*)0x7fff001fef9b = t377;
    *(uint8_t*)0x7fff001fef9a = t378;
    *(uint8_t*)0x7fff001fef99 = t379;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e1a37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018347b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140183489: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14018349e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142b73865: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b7388c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf18af8d25781e755;

    // 0x142b73893: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2826;

    // 0x142b738a6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf18af8d25781e756;

    // 0x142b738c3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142b738d3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x142b738eb: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2856;

    // 0x142b738fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x404cb0f9d6591899;

    // 0x142b73901: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2957;

    // 0x142b73911: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x404cb0f9d659189a;

    // 0x142b73917: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x142b7398a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3105;

    // 0x142b73993: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t387;
    *(uint8_t*)0x7fff001fed86 = t388;
    *(uint8_t*)0x7fff001fed85 = t389;
    *(uint8_t*)0x7fff001fed84 = t390;
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint64_t*)0x7fff001fed80 = v3118;

    // 0x142b7399f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3131;

    // 0x142b739ab: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t394;
    *(uint8_t*)0x7fff001fed6e = t395;
    *(uint8_t*)0x7fff001fed6d = t396;
    *(uint8_t*)0x7fff001fed6c = t397;
    *(uint8_t*)0x7fff001fed6b = t398;
    *(uint8_t*)0x7fff001fed6a = t399;
    *(uint8_t*)0x7fff001fed69 = t400;
    *(uint64_t*)0x7fff001fed68 = v3144;

    // 0x142b739ba: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t401;
    *(uint8_t*)0x7fff001fed8e = t402;
    *(uint8_t*)0x7fff001fed8d = t403;
    *(uint8_t*)0x7fff001fed8c = t404;
    *(uint8_t*)0x7fff001fed8b = t405;
    *(uint8_t*)0x7fff001fed8a = t406;
    *(uint8_t*)0x7fff001fed89 = t407;
    *(uint64_t*)0x7fff001fed88 = v3157;

    // 0x142b739c9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3170;

    // 0x142b739d5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3183;

    // 0x142b739e1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t408;
    *(uint8_t*)0x7fff001fedfe = t409;
    *(uint8_t*)0x7fff001fedfd = t410;
    *(uint8_t*)0x7fff001fedfc = t411;
    *(uint8_t*)0x7fff001fedfb = t412;
    *(uint8_t*)0x7fff001fedfa = t413;
    *(uint8_t*)0x7fff001fedf9 = t414;
    *(uint64_t*)0x7fff001fedf8 = v3196;

    // 0x142b739ed: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t415;
    *(uint8_t*)0x7fff001fed4e = t416;
    *(uint8_t*)0x7fff001fed4d = t417;
    *(uint8_t*)0x7fff001fed4c = t418;
    *(uint8_t*)0x7fff001fed4b = t419;
    *(uint8_t*)0x7fff001fed4a = t420;
    *(uint8_t*)0x7fff001fed49 = t421;
    *(uint64_t*)0x7fff001fed48 = v3209;

    // 0x142b739fc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t422;
    *(uint8_t*)0x7fff001fed5e = t423;
    *(uint8_t*)0x7fff001fed5d = t424;
    *(uint8_t*)0x7fff001fed5c = t425;
    *(uint8_t*)0x7fff001fed5b = t426;
    *(uint8_t*)0x7fff001fed5a = t427;
    *(uint8_t*)0x7fff001fed59 = t428;
    *(uint64_t*)0x7fff001fed58 = v3222;

    // 0x142b73a0b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t429;
    *(uint8_t*)0x7fff001fed3e = t430;
    *(uint8_t*)0x7fff001fed3d = t431;
    *(uint8_t*)0x7fff001fed3c = t432;
    *(uint8_t*)0x7fff001fed3b = t433;
    *(uint8_t*)0x7fff001fed3a = t434;
    *(uint8_t*)0x7fff001fed39 = t435;
    *(uint64_t*)0x7fff001fed38 = v3235;

    // 0x142b73a1a: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3248;

    // 0x142b73a5a: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142b73a97: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3267;

    // 0x142b73aca: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3363;

    // 0x142b73b2c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b73b3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3587;

    // 0x142b73c06: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3581;

    // 0x142b73c77: mov qword ptr [r9 + rdx], r10
    *(uint64_t*)0x7fff001fedb8 = v3646;

    // 0x142b73c8f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b73ca0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3986;

    // 0x142b73cf2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4091;

    // 0x142b73d4e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4190;

    // 0x142b73e3d: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4464;

    // 0x142b73e88: cmp r8, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x142b73e8e: and eax, edi
    *(bytes<0>*)<sym> = t437;

    // 0x142b73f4b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4779;

    // 0x142b73faa: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb8404e7f5f21c835;

    // 0x142b73fbe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4909;

    // 0x142b74034: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5057;

    // 0x142b74042: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5086;

    // 0x142b74112: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4773;

    // 0x142b74134: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5365;

    // 0x142b7413f: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5382;

    // 0x142b74180: mov qword ptr [r11 + rcx], r12
    *(uint64_t*)0x7fff001fed30 = v5444;

    // 0x142b7423d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5499;

    // 0x142b74279: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t438;
    *(uint8_t*)0x7fff001fee2e = t439;
    *(uint8_t*)0x7fff001fee2d = t440;
    *(uint8_t*)0x7fff001fee2c = t441;
    *(uint8_t*)0x7fff001fee2b = t442;
    *(uint8_t*)0x7fff001fee2a = t443;
    *(uint8_t*)0x7fff001fee29 = t444;
    *(uint64_t*)0x7fff001fee28 = v5768;

    // 0x142b742ac: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5830;

    // 0x142b742f1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5762;

    // 0x142b7431f: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v5982;

    // 0x142b74323: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v5959;

    // 0x142b7434d: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v6046;

    // 0x142b74367: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v6081;

    // 0x142b743d1: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6216;

    // 0x142b74409: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v6285;

    // 0x142b74411: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t473;
    *(uint8_t*)0x7fff001fef96 = t474;
    *(uint8_t*)0x7fff001fef95 = t475;
    *(uint8_t*)0x7fff001fef94 = t476;
    *(uint8_t*)0x7fff001fef93 = t477;
    *(uint8_t*)0x7fff001fef92 = t478;
    *(uint8_t*)0x7fff001fef91 = t479;
    *(uint64_t*)0x7fff001fef90 = v6187;

    // 0x142b74487: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t480;
    *(uint8_t*)0x7fff001fefb6 = t481;
    *(uint8_t*)0x7fff001fefb5 = t482;
    *(uint8_t*)0x7fff001fefb4 = t483;
    *(uint8_t*)0x7fff001fefb3 = t484;
    *(uint8_t*)0x7fff001fefb2 = t485;
    *(uint8_t*)0x7fff001fefb1 = t486;
    *(uint64_t*)0x7fff001fefb0 = v6458;

    // 0x142b744fb: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6595;

    // 0x142456921: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v6786;

    // 0x142456934: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6813;

    // 0x142456940: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6826;

    // 0x14245694f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6839;

    // 0x14245696a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x88b1e251eb820f9;

    // 0x14245696d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14245697d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x88b1e251eb820fa;

    // 0x142456984: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6892;

    // 0x142456992: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6907;

    // 0x1424569b0: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6956;

    // 0x1424569cd: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424569e9: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v6983;

    // 0x1424569f2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7031;

    // 0x142456a1b: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142456a2c: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456a36: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456a5a: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142456a62: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142456aa1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v5980;

    // 0x142456ad2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7397;

    // 0x142456adc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7417;

    // 0x142456ae8: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456aee: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142456b17: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b1d: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b48: cmp word ptr [rbp - 0x58], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b57: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b67: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b74: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c05: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xf650;

    // 0x142456c1c: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c29: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c2b: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x326c;

    // 0x142456c37: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7926;

    // 0x142456c80: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x142456cc8: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0xa6b;

    // 0x142456cd6: test ax, ax
    *(bytes<0>*)<sym> = 0x7;

    // 0x142456ce2: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x142456cf2: test bx, bx
    *(bytes<0>*)<sym> = 0x8;

    // 0x142456cfb: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x142456d34: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142456d3f: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x142456d6f: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xa;

    // 0x142456d83: cmp dx, ax
    *(bytes<0>*)<sym> = 0x4;

    // 0x142456e11: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x41c000;

    // 0x142456e1f: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456e27: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456e41: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xff89c000;

    // 0x142456e54: cmp ax, bx
    *(bytes<0>*)<sym> = 0xce9f;

    // 0x142456e6e: cmp bx, si
    *(bytes<0>*)<sym> = 0xff13;

    // 0x142456eb2: cmp r8w, di
    *(bytes<0>*)<sym> = 0xc800;

    // 0x142456ebd: cmp bx, dx
    *(bytes<0>*)<sym> = 0x39c0;

    // 0x142456eee: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v9048;

    // 0x142456f0d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9039;

    // 0x142456f30: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9110;

    // 0x142456f47: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9131;

    // 0x142456f55: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v9166;

    // 0x142456f7b: lea r9d, [rdi + r14]
    *(bytes<0>*)<sym> = t494;

    // 0x142456f7f: and r9d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x142456f88: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t496;
    *(uint8_t*)0x7fff001fecbe = t497;
    *(uint8_t*)0x7fff001fecbd = t498;
    *(uint8_t*)0x7fff001fecbc = t499;
    *(uint8_t*)0x7fff001fecbb = t500;
    *(uint8_t*)0x7fff001fecba = t501;
    *(uint8_t*)0x7fff001fecb9 = t502;
    *(uint64_t*)0x7fff001fecb8 = v9196;

    // 0x142456f96: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0xd3;
    *(uint8_t*)0x7fff001fece6 = 0xcb;
    *(uint8_t*)0x7fff001fece5 = 0xa8;
    *(uint8_t*)0x7fff001fece4 = 0xaf;
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0xc2;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v9181;

    // 0x142456fa3: cmp esi, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x142456fa9: add r10d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x142456fac: lea esi, [r10 + r12]
    *(bytes<0>*)<sym> = t505;

    // 0x142456fbf: and r13d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x142456fc8: cmp r12d, r13d
    *(bytes<0>*)<sym> = t507;

    // 0x142456fce: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t508;
    *(uint8_t*)0x7fff001fed8e = t509;
    *(uint8_t*)0x7fff001fed8d = t510;
    *(uint8_t*)0x7fff001fed8c = t511;
    *(uint8_t*)0x7fff001fed8b = t512;
    *(uint8_t*)0x7fff001fed8a = t513;
    *(uint8_t*)0x7fff001fed89 = t514;
    *(uint64_t*)0x7fff001fed88 = v9328;

    // 0x142456fd9: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t515;
    *(uint8_t*)0x7fff001fee16 = t516;
    *(uint8_t*)0x7fff001fee15 = t517;
    *(uint8_t*)0x7fff001fee14 = t518;
    *(uint8_t*)0x7fff001fee13 = t519;
    *(uint8_t*)0x7fff001fee12 = t520;
    *(uint8_t*)0x7fff001fee11 = t521;
    *(uint64_t*)0x7fff001fee10 = v9341;

    // 0x142456fe4: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t522;
    *(uint8_t*)0x7fff001fecee = t523;
    *(uint8_t*)0x7fff001feced = t524;
    *(uint8_t*)0x7fff001fecec = t525;
    *(uint8_t*)0x7fff001feceb = t526;
    *(uint8_t*)0x7fff001fecea = t527;
    *(uint8_t*)0x7fff001fece9 = t528;
    *(uint64_t*)0x7fff001fece8 = v9354;

    // 0x142456ff2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v9367;

    // 0x142457000: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t529;
    *(uint8_t*)0x7fff001fecb6 = t530;
    *(uint8_t*)0x7fff001fecb5 = t531;
    *(uint8_t*)0x7fff001fecb4 = t532;
    *(uint8_t*)0x7fff001fecb3 = t533;
    *(uint8_t*)0x7fff001fecb2 = t534;
    *(uint8_t*)0x7fff001fecb1 = t535;
    *(uint64_t*)0x7fff001fecb0 = v9380;

    // 0x14245700e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t536;
    *(uint8_t*)0x7fff001fedd6 = t537;
    *(uint8_t*)0x7fff001fedd5 = t538;
    *(uint8_t*)0x7fff001fedd4 = t539;
    *(uint8_t*)0x7fff001fedd3 = t540;
    *(uint8_t*)0x7fff001fedd2 = t541;
    *(uint8_t*)0x7fff001fedd1 = t542;
    *(uint64_t*)0x7fff001fedd0 = v9393;

    // 0x142457019: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t543;
    *(uint8_t*)0x7fff001fedde = t544;
    *(uint8_t*)0x7fff001feddd = t545;
    *(uint8_t*)0x7fff001feddc = t546;
    *(uint8_t*)0x7fff001feddb = t547;
    *(uint8_t*)0x7fff001fedda = t548;
    *(uint8_t*)0x7fff001fedd9 = t549;
    *(uint64_t*)0x7fff001fedd8 = v9406;

    // 0x142457024: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t550;
    *(uint8_t*)0x7fff001fecae = t551;
    *(uint8_t*)0x7fff001fecad = t552;
    *(uint8_t*)0x7fff001fecac = t553;
    *(uint8_t*)0x7fff001fecab = t554;
    *(uint8_t*)0x7fff001fecaa = t555;
    *(uint8_t*)0x7fff001feca9 = t556;
    *(uint64_t*)0x7fff001feca8 = v9419;

    // 0x142457047: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t557;

    // 0x142457051: and eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x142457053: or eax, esi
    *(bytes<0>*)<sym> = t559;

    // 0x142457055: add eax, r15d
    *(bytes<0>*)<sym> = t560;

    // 0x1424570af: cmp bl, r10b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1424570b7: cmp bl, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1424570d1: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0xe;
    *(uint8_t*)0x7fff001fed5e = 0x70;
    *(uint8_t*)0x7fff001fed5d = 0xc8;
    *(uint8_t*)0x7fff001fed5c = 0xdd;
    *(uint32_t*)0x7fff001fed5c = 0xe70c8dd;

    // 0x1424570d7: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9443;

    // 0x1424570e2: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xe;
    *(uint8_t*)0x7fff001fecca = 0x70;
    *(uint8_t*)0x7fff001fecc9 = 0xc8;
    *(uint64_t*)0x7fff001fecc8 = v9696;

    // 0x1424570fd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xe;
    *(uint8_t*)0x7fff001fecda = 0x70;
    *(uint8_t*)0x7fff001fecd9 = 0xc8;
    *(uint64_t*)0x7fff001fecd8 = v9655;

    // 0x142457109: cmp di, dx
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142457116: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245712d: test ebx, ebx
    *(bytes<0>*)<sym> = 0x39c3;

    // 0x142457139: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424571a9: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x8dd;

    // 0x1424571b9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0x70;
    *(uint8_t*)0x7fff001fed49 = 0xc8;
    *(uint64_t*)0x7fff001fed48 = v9970;

    // 0x1424571c3: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x39c3;

    // 0x1424571ce: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x39c3;

    // 0x1424571d6: cmp dx, 1
    *(bytes<0>*)<sym> = 0x8dd;

    // 0x1424571f2: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1424571fa: cmp cx, 1
    *(bytes<0>*)<sym> = 0x39de;

    // 0x142457211: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10144;

    // 0x142457255: mov esi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x14245725c: and esi, edx
    *(bytes<0>*)<sym> = t562;

    // 0x14245725e: lea r14d, [rcx + 8]
    *(bytes<0>*)<sym> = t563;

    // 0x142457262: and r14d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x14245726c: mov r15d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x14245726f: and r15d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x142457272: cmp r14d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x142457275: adc ebx, 0
    *(bytes<0>*)<sym> = t568;

    // 0x142457281: and esi, edx
    *(bytes<0>*)<sym> = t569;

    // 0x142457287: cmp esi, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x14245728e: movzx ebx, cx
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x14245735c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xee;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0x7d;
    *(uint8_t*)0x7fff001fecf3 = 0x73;
    *(uint8_t*)0x7fff001fecf2 = 0xee;
    *(uint8_t*)0x7fff001fecf1 = 0x6e;
    *(uint64_t*)0x7fff001fecf0 = v10571;

    // 0x1424573b3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x90;
    *(uint8_t*)0x7fff001fecfe = 0xf9;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x7e;
    *(uint8_t*)0x7fff001fecfb = 0x8a;
    *(uint8_t*)0x7fff001fecfa = 0x15;
    *(uint8_t*)0x7fff001fecf9 = 0xd3;
    *(uint64_t*)0x7fff001fecf8 = v10667;

    // 0x1424573ed: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10729;

    // 0x1424574c0: cmp cx, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x2;

    // 0x1424574d6: cmp cx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x14245752e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11146;

    // 0x14245754e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t573;
    *(uint8_t*)0x7fff001fedbe = t574;
    *(uint8_t*)0x7fff001fedbd = t575;
    *(uint8_t*)0x7fff001fedbc = t576;
    *(uint8_t*)0x7fff001fedbb = t577;
    *(uint8_t*)0x7fff001fedba = t578;
    *(uint8_t*)0x7fff001fedb9 = t579;
    *(uint64_t*)0x7fff001fedb8 = v11192;

    // 0x142457559: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v11215;

    // 0x1424575d7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0xd;
    *(uint64_t*)0x7fff001fed20 = v11346;

    // 0x142457668: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t580;
    *(uint8_t*)0x7fff001fed6e = t581;
    *(uint8_t*)0x7fff001fed6d = t582;
    *(uint8_t*)0x7fff001fed6c = t583;
    *(uint8_t*)0x7fff001fed6b = t584;
    *(uint8_t*)0x7fff001fed6a = t585;
    *(uint8_t*)0x7fff001fed69 = t586;
    *(uint64_t*)0x7fff001fed68 = v11514;

    // 0x142457673: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x80;
    *(uint8_t*)0x7fff001fed36 = 0x3f;
    *(uint8_t*)0x7fff001fed35 = 0x9b;
    *(uint8_t*)0x7fff001fed34 = 0xb6;
    *(uint8_t*)0x7fff001fed33 = 0xdc;
    *(uint8_t*)0x7fff001fed32 = 0xfc;
    *(uint8_t*)0x7fff001fed31 = 0xb3;
    *(uint64_t*)0x7fff001fed30 = v11529;

    // 0x14245767e: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v11544;

    // 0x1424576a2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v11582;

    // 0x1424576b4: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xe;
    *(uint8_t*)0x7fff001fed1a = 0x70;
    *(uint8_t*)0x7fff001fed19 = 0xc8;
    *(uint64_t*)0x7fff001fed18 = v11029;

    // 0x1424576ed: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11673;

    // 0x14245775c: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v11797;

    // 0x14245776d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v11142;

    // 0x142457776: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11850;

    // 0x14245786f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf5;
    *(uint8_t*)0x7fff001fed16 = 0xe2;
    *(uint8_t*)0x7fff001fed15 = 0xf2;
    *(uint8_t*)0x7fff001fed14 = 0x31;
    *(uint8_t*)0x7fff001fed13 = 0xfa;
    *(uint8_t*)0x7fff001fed12 = 0xec;
    *(uint8_t*)0x7fff001fed11 = 0x96;
    *(uint64_t*)0x7fff001fed10 = v11835;

    // 0x1424578cb: cmp r12, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x1424578f7: and r12d, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x1424578fa: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v12286;

    // 0x142457908: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t596;
    *(uint8_t*)0x7fff001fed06 = t597;
    *(uint8_t*)0x7fff001fed05 = t598;
    *(uint8_t*)0x7fff001fed04 = t599;
    *(uint8_t*)0x7fff001fed03 = t600;
    *(uint8_t*)0x7fff001fed02 = t601;
    *(uint8_t*)0x7fff001fed01 = t602;
    *(uint64_t*)0x7fff001fed00 = v12315;

    // 0x142457942: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12390;

    // 0x14245794a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0xdb;
    *(uint8_t*)0x7fff001fed0d = 0x28;
    *(uint8_t*)0x7fff001fed0c = 0x11;
    *(uint8_t*)0x7fff001fed0b = 0x1c;
    *(uint8_t*)0x7fff001fed0a = 0xf8;
    *(uint8_t*)0x7fff001fed09 = 0xf9;
    *(uint64_t*)0x7fff001fed08 = v12408;

    // 0x142457a2f: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x7f;

    // 0x142457a3a: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12688;

    // 0x142457a45: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t603;
    *(uint8_t*)0x7fff001fed3e = t604;
    *(uint8_t*)0x7fff001fed3d = t605;
    *(uint8_t*)0x7fff001fed3c = t606;
    *(uint8_t*)0x7fff001fed3b = t607;
    *(uint8_t*)0x7fff001fed3a = t608;
    *(uint8_t*)0x7fff001fed39 = t609;
    *(uint64_t*)0x7fff001fed38 = v12710;

    // 0x142457a91: mov dword ptr [r13 + r14], ecx
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xc8;
    *(uint32_t*)0x7fff001fed60 = 0xe70c8de;

    // 0x142457aaf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4d677dcad035644b;

    // 0x142457ac2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12838;

    // 0x142457af5: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x3;
    *(uint8_t*)0x7fff001fed6e = 0xa4;
    *(uint8_t*)0x7fff001fed6d = 0x76;
    *(uint8_t*)0x7fff001fed6c = 0x35;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x84;
    *(uint8_t*)0x7fff001fed69 = 0x44;
    *(uint64_t*)0x7fff001fed68 = v12909;

    // 0x142457b20: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t610;
    *(uint8_t*)0x7fff001fedc6 = t611;
    *(uint8_t*)0x7fff001fedc5 = t612;
    *(uint8_t*)0x7fff001fedc4 = t613;
    *(uint8_t*)0x7fff001fedc3 = t614;
    *(uint8_t*)0x7fff001fedc2 = t615;
    *(uint8_t*)0x7fff001fedc1 = t616;
    *(uint64_t*)0x7fff001fedc0 = v12973;

    // 0x142457b5a: or qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xbc;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xf9;
    *(uint8_t*)0x7fff001fed44 = 0xfd;
    *(uint8_t*)0x7fff001fed43 = 0xfb;
    *(uint8_t*)0x7fff001fed42 = 0xef;
    *(uint8_t*)0x7fff001fed41 = 0x7f;
    *(uint64_t*)0x7fff001fed40 = 0xbcfff9fdfbef7fdf;

    // 0x142457b75: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v13067;

    // 0x142457c2e: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xf723;

    // 0x142457c54: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x63d;

    // 0x142457c70: mov qword ptr [r12 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v13383;

    // 0x142457c74: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x39c3;

    // 0x142457cdf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t617;
    *(uint8_t*)0x7fff001fee16 = t618;
    *(uint8_t*)0x7fff001fee15 = t619;
    *(uint8_t*)0x7fff001fee14 = t620;
    *(uint8_t*)0x7fff001fee13 = t621;
    *(uint8_t*)0x7fff001fee12 = t622;
    *(uint8_t*)0x7fff001fee11 = t623;
    *(uint64_t*)0x7fff001fee10 = v13554;

    // 0x142457dc6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13809;

    // 0x142457e3d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0xf6;
    *(uint64_t*)0x7fff001fedf0 = v13647;

    // 0x142457efb: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t624;
    *(uint8_t*)0x7fff001fed9e = t625;
    *(uint8_t*)0x7fff001fed9d = t626;
    *(uint8_t*)0x7fff001fed9c = t627;
    *(uint8_t*)0x7fff001fed9b = t593;
    *(uint8_t*)0x7fff001fed9a = t594;
    *(uint8_t*)0x7fff001fed99 = t595;
    *(uint64_t*)0x7fff001fed98 = v14220;

    // 0x142457f4b: and eax, esi
    *(bytes<0>*)<sym> = t628;

    // 0x142457f7a: cmp dword ptr [rbp - 0x160], edx
    *(bytes<0>*)<sym> = 0xff8f3800;

    // 0x142457f85: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142457fd9: test r11d, r11d
    *(bytes<0>*)<sym> = 0xe;

    // 0x142457fe2: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142457ff0: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v14504;

    // 0x142457ff7: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v14517;

    // 0x142457ffb: mov qword ptr [rcx + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t643;
    *(uint8_t*)0x7fff001fee8e = t644;
    *(uint8_t*)0x7fff001fee8d = t645;
    *(uint8_t*)0x7fff001fee8c = t646;
    *(uint8_t*)0x7fff001fee8b = t647;
    *(uint8_t*)0x7fff001fee8a = t648;
    *(uint8_t*)0x7fff001fee89 = t649;
    *(uint64_t*)0x7fff001fee88 = v13831;

    // 0x142457fff: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t650;
    *(uint8_t*)0x7fff001feece = t651;
    *(uint8_t*)0x7fff001feecd = t652;
    *(uint8_t*)0x7fff001feecc = t653;
    *(uint8_t*)0x7fff001feecb = t654;
    *(uint8_t*)0x7fff001feeca = t655;
    *(uint8_t*)0x7fff001feec9 = t656;
    *(uint64_t*)0x7fff001feec8 = v14060;

    // 0x142458006: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t657;
    *(uint8_t*)0x7fff001fef36 = t658;
    *(uint8_t*)0x7fff001fef35 = t659;
    *(uint8_t*)0x7fff001fef34 = t660;
    *(uint8_t*)0x7fff001fef33 = t661;
    *(uint8_t*)0x7fff001fef32 = t662;
    *(uint8_t*)0x7fff001fef31 = t663;
    *(uint64_t*)0x7fff001fef30 = v14272;

    // 0x14245800d: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t664;
    *(uint8_t*)0x7fff001fef46 = t665;
    *(uint8_t*)0x7fff001fef45 = t666;
    *(uint8_t*)0x7fff001fef44 = t667;
    *(uint8_t*)0x7fff001fef43 = t668;
    *(uint8_t*)0x7fff001fef42 = t669;
    *(uint8_t*)0x7fff001fef41 = t670;
    *(uint64_t*)0x7fff001fef40 = v14336;

    // 0x142458031: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14600;

    // 0x142458078: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0x82;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0x19;
    *(uint8_t*)0x7fff001fed79 = 0xe8;
    *(uint64_t*)0x7fff001fed78 = v14661;

    // 0x142458097: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x28;
    *(uint8_t*)0x7fff001feda6 = 0xbc;
    *(uint8_t*)0x7fff001feda5 = 0xb4;
    *(uint8_t*)0x7fff001feda4 = 0x7c;
    *(uint8_t*)0x7fff001feda3 = 0xe;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0xb7;
    *(uint64_t*)0x7fff001feda0 = v14688;

    // 0x1424580af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd7;
    *(uint8_t*)0x7fff001fedae = 0x43;
    *(uint8_t*)0x7fff001fedad = 0x4b;
    *(uint8_t*)0x7fff001fedac = 0x83;
    *(uint8_t*)0x7fff001fedab = 0xf1;
    *(uint8_t*)0x7fff001fedaa = 0xcb;
    *(uint8_t*)0x7fff001feda9 = 0x48;
    *(uint64_t*)0x7fff001feda8 = v14713;

    // 0x1424580c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x3f;
    *(uint8_t*)0x7fff001fedfe = 0x83;
    *(uint8_t*)0x7fff001fedfd = 0x73;
    *(uint8_t*)0x7fff001fedfc = 0xe7;
    *(uint8_t*)0x7fff001fedfb = 0x35;
    *(uint8_t*)0x7fff001fedfa = 0xcd;
    *(uint8_t*)0x7fff001fedf9 = 0x36;
    *(uint64_t*)0x7fff001fedf8 = v14742;

    // 0x1424580d2: or qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14757;

    // 0x1424580de: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t671;
    *(uint8_t*)0x7fff001fee1e = t672;
    *(uint8_t*)0x7fff001fee1d = t673;
    *(uint8_t*)0x7fff001fee1c = t674;
    *(uint8_t*)0x7fff001fee1b = t675;
    *(uint8_t*)0x7fff001fee1a = t676;
    *(uint8_t*)0x7fff001fee19 = t677;
    *(uint64_t*)0x7fff001fee18 = v14777;

    // 0x142458120: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t678;
    *(uint8_t*)0x7fff001fede6 = t679;
    *(uint8_t*)0x7fff001fede5 = t680;
    *(uint8_t*)0x7fff001fede4 = t681;
    *(uint8_t*)0x7fff001fede3 = t682;
    *(uint8_t*)0x7fff001fede2 = t683;
    *(uint8_t*)0x7fff001fede1 = t684;
    *(uint64_t*)0x7fff001fede0 = v14828;

    // 0x142458136: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14869;

    // 0x1424581a2: mov qword ptr [rax + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = t685;
    *(uint8_t*)0x7fff001fef4e = t686;
    *(uint8_t*)0x7fff001fef4d = t687;
    *(uint8_t*)0x7fff001fef4c = t688;
    *(uint8_t*)0x7fff001fef4b = t689;
    *(uint8_t*)0x7fff001fef4a = t690;
    *(uint8_t*)0x7fff001fef49 = t691;
    *(uint64_t*)0x7fff001fef48 = v15032;

    // 0x14245823c: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v15214;

    // 0x142458259: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t699;
    *(uint8_t*)0x7fff001fef96 = t700;
    *(uint8_t*)0x7fff001fef95 = t701;
    *(uint8_t*)0x7fff001fef94 = t702;
    *(uint8_t*)0x7fff001fef93 = t703;
    *(uint8_t*)0x7fff001fef92 = t704;
    *(uint8_t*)0x7fff001fef91 = t705;
    *(uint64_t*)0x7fff001fef90 = v15273;

    // 0x1424582d8: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t706;
    *(uint8_t*)0x7fff001fef9e = t707;
    *(uint8_t*)0x7fff001fef9d = t708;
    *(uint8_t*)0x7fff001fef9c = t709;
    *(uint8_t*)0x7fff001fef9b = t710;
    *(uint8_t*)0x7fff001fef9a = t711;
    *(uint8_t*)0x7fff001fef99 = t712;
    *(uint64_t*)0x7fff001fef98 = v15444;

    // 0x14245830c: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v15508;

    // 0x1424583c5: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t713;
    *(uint8_t*)0x7fff001fefde = t714;
    *(uint8_t*)0x7fff001fefdd = t715;
    *(uint8_t*)0x7fff001fefdc = t716;
    *(uint8_t*)0x7fff001fefdb = t717;
    *(uint8_t*)0x7fff001fefda = t718;
    *(uint8_t*)0x7fff001fefd9 = t719;
    *(uint64_t*)0x7fff001fefd8 = v15735;

    // 0x140415c0f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x140415c14;

    // 0x140415c1c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x140415c20;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t720;
    *(uint8_t*)0x7fff001feff6 = t721;
    *(uint8_t*)0x7fff001feff5 = t722;
    *(uint8_t*)0x7fff001feff4 = t723;
    *(uint8_t*)0x7fff001feff3 = t724;
    *(uint8_t*)0x7fff001feff2 = t725;
    *(uint8_t*)0x7fff001feff1 = t726;
    *(uint64_t*)0x7fff001feff0 = v15982;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t727;
    *(uint8_t*)0x7fff001fefee = t728;
    *(uint8_t*)0x7fff001fefed = t729;
    *(uint8_t*)0x7fff001fefec = t730;
    *(uint8_t*)0x7fff001fefeb = t731;
    *(uint8_t*)0x7fff001fefea = t732;
    *(uint8_t*)0x7fff001fefe9 = t733;
    *(uint64_t*)0x7fff001fefe8 = v15958;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t734;
    *(uint8_t*)0x7fff001fefe6 = t735;
    *(uint8_t*)0x7fff001fefe5 = t736;
    *(uint8_t*)0x7fff001fefe4 = t737;
    *(uint8_t*)0x7fff001fefe3 = t738;
    *(uint8_t*)0x7fff001fefe2 = t739;
    *(uint8_t*)0x7fff001fefe1 = t740;
    *(uint64_t*)0x7fff001fefe0 = v15966;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t741;
    *(uint8_t*)0x7fff001fefde = t742;
    *(uint8_t*)0x7fff001fefdd = t743;
    *(uint8_t*)0x7fff001fefdc = t744;
    *(uint8_t*)0x7fff001fefdb = t745;
    *(uint8_t*)0x7fff001fefda = t746;
    *(uint8_t*)0x7fff001fefd9 = t747;
    *(uint64_t*)0x7fff001fefd8 = v15998;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t748;
    *(uint8_t*)0x7fff001fefd6 = t749;
    *(uint8_t*)0x7fff001fefd5 = t750;
    *(uint8_t*)0x7fff001fefd4 = t751;
    *(uint8_t*)0x7fff001fefd3 = t752;
    *(uint8_t*)0x7fff001fefd2 = t753;
    *(uint8_t*)0x7fff001fefd1 = t754;
    *(uint64_t*)0x7fff001fefd0 = v15996;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v16002;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v16204;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t755;
    *(uint8_t*)0xbd3692db420d234d = t756;
    *(uint8_t*)0xbd3692db420d234c = t757;
    *(uint8_t*)0xbd3692db420d234b = t758;
    *(uint8_t*)0xbd3692db420d234a = t759;
    *(uint8_t*)0xbd3692db420d2349 = t760;
    *(uint8_t*)0xbd3692db420d2348 = t761;
    *(uint64_t*)0xbd3692db420d2347 = t762;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t763;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t764;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t765;
    *(uint8_t*)0x7fff001fefa6 = t766;
    *(uint8_t*)0x7fff001fefa5 = t767;
    *(uint8_t*)0x7fff001fefa4 = t768;
    *(uint8_t*)0x7fff001fefa3 = t769;
    *(uint8_t*)0x7fff001fefa2 = t770;
    *(uint8_t*)0x7fff001fefa1 = t771;
    *(uint64_t*)0x7fff001fefa0 = v16293;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v16345;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t772;
    *(uint8_t*)0x7fff001fef8e = t773;
    *(uint8_t*)0x7fff001fef8d = t774;
    *(uint8_t*)0x7fff001fef8c = t775;
    *(uint8_t*)0x7fff001fef8b = t776;
    *(uint8_t*)0x7fff001fef8a = t777;
    *(uint8_t*)0x7fff001fef89 = t778;
    *(uint64_t*)0x7fff001fef88 = v16312;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v16347;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t779;
    *(uint8_t*)0x7fff001fef7e = t780;
    *(uint8_t*)0x7fff001fef7d = t781;
    *(uint8_t*)0x7fff001fef7c = t782;
    *(uint8_t*)0x7fff001fef7b = t783;
    *(uint8_t*)0x7fff001fef7a = t784;
    *(uint8_t*)0x7fff001fef79 = t785;
    *(uint64_t*)0x7fff001fef78 = v16320;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t786;
    *(uint8_t*)0x7fff001fef76 = t787;
    *(uint8_t*)0x7fff001fef75 = t788;
    *(uint8_t*)0x7fff001fef74 = t789;
    *(uint8_t*)0x7fff001fef73 = t790;
    *(uint8_t*)0x7fff001fef72 = t791;
    *(uint8_t*)0x7fff001fef71 = t792;
    *(uint64_t*)0x7fff001fef70 = v16341;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v16295;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```

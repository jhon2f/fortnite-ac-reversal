# Devirtualized pseudocode — chain bdll_1803f4bf1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4bf1` |
| seed | `0x22b6eb97f60250ef` |
| insns_emulated | `4000` |
| expected_insns | `2024` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1875 |
| raw mem_writes | 5618 |
| stmts after lifting | 7493 |
| constant-only writes before fold | 6043 |
| constant-only writes after fold  | 6043 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 5350 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x350
   rdx = 0xc802fae7fafe8701
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xef6
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2883 + v3250)
    t3 = (v3354 - v2805)
    t4 = (v2883 + v3367)
    t5 = (v3375 - v3254)
    t6 = (v2811 + v2805)
    t7 = (v3391 + v3254)
    t8 = (v3399 + v3414)
    t9 = (v3985 + v3977)
   t10 = (v3977 + v3367)
   t11 = (v3995 - v4005)
   t12 = (v3968 + v4021)
   t13 = (v4023 + v4005)
   t14 = (v4031 + v4017)
   t15 = (v4101 - v4105)
   t16 = (v4094 + v4107)
   t17 = (v4134 + v4115)
   t18 = (v4146 + v4107)
   t19 = (v4161 + v4153)
   t20 = (v4103 - v4171)
   t21 = (v4183 + v4173)
   t22 = (v4198 + v4190)
   t23 = (v4218 + v4210)
   t24 = (v4245 - v4208)
   t25 = (v4238 + v4247)
   t26 = (v4255 - v4232)
   t27 = (v4271 + v4263)
   t28 = (v4232 + v4310)
   t29 = (v4380 + v4173)
   t30 = (v4395 + v4387)
   t31 = (v4405 + v4210)
   t32 = (v4423 + v4430)
   t33 = (v4432 - v4417)
   t34 = (v4448 + v4440)
   t35 = (v4417 + v4310)
   t36 = (v4485 + v4247)
   t37 = (v4500 + v4492)
   t38 = (v4527 + v4430)
   t39 = (v4542 + v4534)
   t40 = (v4554 + v4247)
   t41 = (v4569 + v4561)
   t42 = (v4600 + v4247)
   t43 = (v4655 + v4607)
   t44 = (v4905 + v4430)
   t45 = (v4960 + v4912)
   t46 = (v6540 - v6547)
   t47 = (v6557 + v6549)
   t48 = (v6576 + v6578)
   t49 = (v6580 + v6569)
   t50 = (v6547 + v6600)
   t51 = zext<?>(v6627)
   t52 = (v6628 - v6604)
   t53 = (v6559 - v6600)
   t54 = (v6649 - v6645)
   t55 = (v6604 + v6671)
   t56 = (v6671 + v6600)
   t57 = -(v6687)
   t58 = (v6838 - v6679)
   t59 = (v6858 - v6821)
   t60 = (v6874 + v6866)
   t61 = (v6888 + v6821)
   t62 = (v6915 - v6917)
   t63 = (v6931 + v6919)
   t64 = (v6946 + v6938)
   t65 = (v6917 + v7020)
   t66 = (v7136 - v7032)
   t67 = (v6948 - v7020)
   t68 = (v7150 - v7146)
   t69 = (v7032 + v7170)
   t70 = (v7170 + v7020)
   t71 = -(v7186)
   t72 = (v7202 + v7178)
   t73 = zext<?>(v7246)
   t74 = zext<?>(v7249)
   t75 = (v7257 >> 0x1a)
   t76 = concat(0x0, (((~(v7293) & ~(v7297)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v7301)
   t78 = zext<?>(v7304)
   t79 = (v7305 << 0x1a)
   t80 = (v7250 | v7315)
   t81 = zext<?>(v7329)
   t82 = (v7337 >> 0x34)
   t83 = zext<?>(v7353)
   t84 = concat(0x0, (((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, ((v7391 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v7395)
   t87 = zext<?>(v7403)
   t88 = zext<?>(v7411)
   t89 = (v7412 << 0x34)
   t90 = (v7322 & v7427)
   t91 = (v7429 - v7206)
   t92 = (v7436 + v7420)
   t93 = (v7477 - v7475)
   t94 = (v6588 >> 0x35)
   t95 = (v7475 + v7515)
   t96 = (v7506 - v7519)
   t97 = (v7519 + v7535)
   t98 = (v7535 + v7515)
   t99 = (v7479 - v7547)
  t100 = -(v7575)
  t101 = (v7567 + v7614)
  t102 = zext<?>(v7637)
  t103 = zext<?>(v7640)
  t104 = concat(0x0, (((~(v7675) & ~(v7679)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v7683)
  t106 = zext<?>(v7692)
  t107 = (v7693 << 0x1a)
  t108 = (v7641 | v7703)
  t109 = zext<?>(v7724)
  t110 = zext<?>(v7733)
  t111 = concat(0x0, (((~(v7750) & ~(v7754)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((v7770 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7774)
  t114 = zext<?>(v7782)
  t115 = zext<?>(v7790)
  t116 = (v7791 << 0x34)
  t117 = (v7710 & v7806)
  t118 = (v7808 + v7799)
  t119 = (v7604 - v3880)
  t120 = (v7823 - v7614)
  t121 = (v7831 + v7815)
  t122 = (v7963 - v7129)
  t123 = (v7987 + v7129)
  t124 = concat(extract<63:8>(v7929), 0x1)
  t125 = (v9080 - v8968)
  t126 = (v9093 - v8974)
  t127 = (v9109 + v9101)
  t128 = (v8974 + v8968)
  t129 = (v9464 ^ v9462)
  t130 = (v9466 * v9462)
  t131 = (v9477 >> 0x3c)
  t132 = (v9486 >> 0x20)
  t133 = (v9488 >> (zext<64>(extract<7:0>(v9479)) & 0x3f))
  t134 = (v9495 ^ v9473)
  t135 = (v9520 * v9462)
  t136 = (v9533 ^ v9531)
  t137 = (v9535 * v9531)
  t138 = (v9546 >> 0x3c)
  t139 = (v9555 >> 0x20)
  t140 = (v9557 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t141 = (v9564 ^ v9542)
  t142 = (v9571 * v9531)
  t143 = (v9578 ^ v9527)
  t144 = (v9589 ^ v9582)
  t145 = (v9611 ^ v9609)
  t146 = (v9624 * v9609)
  t147 = (v9635 >> 0x3c)
  t148 = (v9644 >> 0x20)
  t149 = (v9646 >> (zext<64>(extract<7:0>(v9637)) & 0x3f))
  t150 = (v9653 ^ v9631)
  t151 = (v9660 * v9609)
  t152 = (v9667 ^ v9527)
  t153 = (v9691 ^ v9689)
  t154 = (v9693 * v9689)
  t155 = (v9704 >> 0x3c)
  t156 = (v9713 >> 0x20)
  t157 = (v9715 >> (zext<64>(extract<7:0>(v9706)) & 0x3f))
  t158 = (v9729 ^ v9671)
  t159 = (v9722 ^ v9700)
  t160 = (v9749 * v9689)
  t161 = (v9756 ^ v9527)
  t162 = (v9809 ^ v9760)
  t163 = (v10143 & v10130)
  t164 = (v10209 | v9811)
  t165 = (v10211 | v9731)
  t166 = concat(extract<63:8>(v10218), ((v10223 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v10218), (((v10223 == 0) ? 0x1 : 0x0) | 0x1))
  t168 = concat(extract<63:8>(v10218), ((((v10223 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1))
  t169 = zext<?>(v10242)
  t170 = (v10252 * v10245)
  t171 = (v10258 + v10254)
  t172 = (v10420 & v10416)
  t173 = (v10442 >> 0x29)
  t174 = (v10418 + v10451)
  t175 = (v10453 & v10416)
  t176 = zext<?>(v10470)
  t177 = zext<?>(v10473)
  t178 = (v10474 << 0x29)
  t179 = (v10482 | v10455)
  t180 = (v10507 - v10489)
  t181 = (0x920 + v10418)
  t182 = (v10580 & v10416)
  t183 = zext<?>(v10597)
  t184 = zext<?>(v10600)
  t185 = (v10601 << 0x29)
  t186 = (v10582 - v10574)
  t187 = (v10616 - v10576)
  t188 = (v10624 + v10609)
  t189 = (v11296 | v9591)
  t190 = (v11298 | v9811)
  t191 = concat(0x0, ((v11355 == 1) ? 0x1 : 0x0))
  t192 = (v11378 ^ v11376)
  t193 = (v11380 * v11376)
  t194 = (v11391 >> 0x3c)
  t195 = (v11400 >> 0x20)
  t196 = (v11402 >> (zext<64>(extract<7:0>(v11393)) & 0x3f))
  t197 = (v11409 ^ v11387)
  t198 = (v11434 * v11376)
  t199 = (v11441 ^ v9527)
  t200 = (v11445 - v11288)
  t201 = (v11468 + v11460)
  t202 = -(v11672)
  t203 = (v11672 + v11689)
  t204 = (0x890 + v11701)
  t205 = zext<?>(v11705)
  t206 = (v11703 & v11708)
  t207 = (v11728 | 0x7f)
  t208 = -(v11730)
  t209 = (v11706 + v11737)
  t210 = (v11745 + 0x7f)
  t211 = (0x7f + v11706)
  t212 = concat(0x0, (((~(v11766) & ~(v11770)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v11782)
  t214 = (v11783 << 0x29)
  t215 = (v11747 & v11708)
  t216 = (v11798 - v11693)
  t217 = (v11805 + v11791)
  t218 = -(v11693)
  t219 = -(v11857)
  t220 = (v12026 + v11701)
  t221 = (v12028 + v12008)
  t222 = (v12036 - v12055)
  t223 = (v12055 + v12065)
  t224 = (v12187 - v12069)
  t225 = (v12203 - v12069)
  t226 = -(v12215)
  t227 = (v12307 - v12314)
  t228 = (v12324 + v12316)
  t229 = zext<?>(v12356)
  t230 = (v12357 << 0x29)
  t231 = (v12365 | v12346)
  t232 = (v12372 >> 0x3f)
  t233 = (v12388 + v12334)
  t234 = (v12381 - v12390)
  t235 = (v12418 - v12390)
  t236 = -(v12410)
  t237 = -(v12529)
  t238 = (v12609 - v8968)
  t239 = (v12611 - v12008)
  t240 = (v12629 + v12627)
  t241 = concat(extract<63:8>(v12579), 0x0)
  t242 = concat(extract<63:8>(v12601), 0x1)
  t243 = concat(extract<63:8>(v12601), 0x0)
  t244 = (v12786 * v12788)
  t245 = (v12809 * v12807)
  t246 = (v12811 + v12790)
  t247 = (v12803 * v12784)
  t248 = (v12827 * v12788)
  t249 = (v12829 + v12823)
  t250 = (v12833 + v12180)
  t251 = (v12849 * v12788)
  t252 = (v12788 * v12807)
  t253 = (v12851 + v12865)
  t254 = (v12855 + v12865)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2247)
  t312 = extract<55:48>(v2247)
  t313 = extract<47:40>(v2247)
  t314 = extract<39:32>(v2247)
  t315 = extract<31:24>(v2247)
  t316 = extract<23:16>(v2247)
  t317 = extract<15:8>(v2247)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2820)
  t340 = extract<55:48>(v2820)
  t341 = extract<47:40>(v2820)
  t342 = extract<39:32>(v2820)
  t343 = extract<31:24>(v2820)
  t344 = extract<23:16>(v2820)
  t345 = extract<15:8>(v2820)
  t346 = extract<63:56>(v2805)
  t347 = extract<55:48>(v2805)
  t348 = extract<47:40>(v2805)
  t349 = extract<39:32>(v2805)
  t350 = extract<31:24>(v2805)
  t351 = extract<23:16>(v2805)
  t352 = extract<15:8>(v2805)
  t353 = extract<63:56>(v3854)
  t354 = extract<55:48>(v3854)
  t355 = extract<47:40>(v3854)
  t356 = extract<39:32>(v3854)
  t357 = extract<31:24>(v3854)
  t358 = extract<23:16>(v3854)
  t359 = extract<15:8>(v3854)
  t360 = extract<63:56>(v3867)
  t361 = extract<55:48>(v3867)
  t362 = extract<47:40>(v3867)
  t363 = extract<39:32>(v3867)
  t364 = extract<31:24>(v3867)
  t365 = extract<23:16>(v3867)
  t366 = extract<15:8>(v3867)
  t367 = extract<63:56>(v3880)
  t368 = extract<55:48>(v3880)
  t369 = extract<47:40>(v3880)
  t370 = extract<39:32>(v3880)
  t371 = extract<31:24>(v3880)
  t372 = extract<23:16>(v3880)
  t373 = extract<15:8>(v3880)
  t374 = extract<63:56>(v3893)
  t375 = extract<55:48>(v3893)
  t376 = extract<47:40>(v3893)
  t377 = extract<39:32>(v3893)
  t378 = extract<31:24>(v3893)
  t379 = extract<23:16>(v3893)
  t380 = extract<15:8>(v3893)
  t381 = extract<63:56>(v3906)
  t382 = extract<55:48>(v3906)
  t383 = extract<47:40>(v3906)
  t384 = extract<39:32>(v3906)
  t385 = extract<31:24>(v3906)
  t386 = extract<23:16>(v3906)
  t387 = extract<15:8>(v3906)
  t388 = extract<63:56>(v4107)
  t389 = extract<55:48>(v4107)
  t390 = extract<47:40>(v4107)
  t391 = extract<39:32>(v4107)
  t392 = extract<31:24>(v4107)
  t393 = extract<23:16>(v4107)
  t394 = extract<15:8>(v4107)
  t395 = (0x42d83d19 & extract<31:0>(v6588))
  t396 = extract<63:56>(v6896)
  t397 = extract<55:48>(v6896)
  t398 = extract<47:40>(v6896)
  t399 = extract<39:32>(v6896)
  t400 = extract<31:24>(v6896)
  t401 = extract<23:16>(v6896)
  t402 = extract<15:8>(v6896)
  t403 = extract<31:0>((v7225 + v7244))
  t404 = (v7246 & 0x3ffffff)
  t405 = (0x899751 - v7249)
  t406 = extract<31:0>((v7299 + v7259))
  t407 = (0x7b223d21 + v7301)
  t408 = (v7304 & 0x3ffffff)
  t409 = (0x75e + extract<31:0>(v7339))
  t410 = (0x3223d21 - v7329)
  t411 = (v7301 & 0x3ffffff)
  t412 = (extract<31:0>(v7393) & extract<31:0>(v7299))
  t413 = (v7395 | extract<31:0>(v7377))
  t414 = (v7403 + v7353)
  t415 = extract<63:56>(v7456)
  t416 = extract<55:48>(v7456)
  t417 = extract<47:40>(v7456)
  t418 = extract<39:32>(v7456)
  t419 = extract<31:24>(v7456)
  t420 = extract<23:16>(v7456)
  t421 = extract<15:8>(v7456)
  t422 = extract<31:0>((v7596 + v7635))
  t423 = (v7637 & 0x3ffffff)
  t424 = (0x235b344 - v7640)
  t425 = (extract<31:0>(v7259) + extract<31:0>(v7681))
  t426 = (0x82dd4520 + v7683)
  t427 = (0x860 + extract<31:0>(v7339))
  t428 = (v7692 & 0x3ffffff)
  t429 = (0x2dd4520 - v7733)
  t430 = (v7683 & 0x3ffffff)
  t431 = (extract<31:0>(v7772) & extract<31:0>(v7681))
  t432 = (v7774 | extract<31:0>(v7756))
  t433 = (v7782 + v7724)
  t434 = extract<63:56>(v7853)
  t435 = extract<55:48>(v7853)
  t436 = extract<47:40>(v7853)
  t437 = extract<39:32>(v7853)
  t438 = extract<31:24>(v7853)
  t439 = extract<23:16>(v7853)
  t440 = extract<15:8>(v7853)
  t441 = extract<63:56>(v8458)
  t442 = extract<55:48>(v8458)
  t443 = extract<47:40>(v8458)
  t444 = extract<39:32>(v8458)
  t445 = extract<31:24>(v8458)
  t446 = extract<23:16>(v8458)
  t447 = extract<15:8>(v8458)
  t448 = extract<63:56>(v8471)
  t449 = extract<55:48>(v8471)
  t450 = extract<47:40>(v8471)
  t451 = extract<39:32>(v8471)
  t452 = extract<31:24>(v8471)
  t453 = extract<23:16>(v8471)
  t454 = extract<15:8>(v8471)
  t455 = extract<63:56>(v8484)
  t456 = extract<55:48>(v8484)
  t457 = extract<47:40>(v8484)
  t458 = extract<39:32>(v8484)
  t459 = extract<31:24>(v8484)
  t460 = extract<23:16>(v8484)
  t461 = extract<15:8>(v8484)
  t462 = extract<63:56>(v7929)
  t463 = extract<55:48>(v7929)
  t464 = extract<47:40>(v7929)
  t465 = extract<39:32>(v7929)
  t466 = extract<31:24>(v7929)
  t467 = extract<23:16>(v7929)
  t468 = extract<15:8>(v7929)
  t469 = extract<63:56>(v7991)
  t470 = extract<55:48>(v7991)
  t471 = extract<47:40>(v7991)
  t472 = extract<39:32>(v7991)
  t473 = extract<31:24>(v7991)
  t474 = extract<23:16>(v7991)
  t475 = extract<15:8>(v7991)
  t476 = extract<63:56>(v8939)
  t477 = extract<55:48>(v8939)
  t478 = extract<47:40>(v8939)
  t479 = extract<39:32>(v8939)
  t480 = extract<31:24>(v8939)
  t481 = extract<23:16>(v8939)
  t482 = extract<15:8>(v8939)
  t483 = extract<63:56>(v8968)
  t484 = extract<55:48>(v8968)
  t485 = extract<47:40>(v8968)
  t486 = extract<39:32>(v8968)
  t487 = extract<31:24>(v8968)
  t488 = extract<23:16>(v8968)
  t489 = extract<15:8>(v8968)
  t490 = extract<63:56>(v9591)
  t491 = extract<55:48>(v9591)
  t492 = extract<47:40>(v9591)
  t493 = extract<39:32>(v9591)
  t494 = extract<31:24>(v9591)
  t495 = extract<23:16>(v9591)
  t496 = extract<15:8>(v9591)
  t497 = extract<63:56>(v9460)
  t498 = extract<55:48>(v9460)
  t499 = extract<47:40>(v9460)
  t500 = extract<39:32>(v9460)
  t501 = extract<31:24>(v9460)
  t502 = extract<23:16>(v9460)
  t503 = extract<15:8>(v9460)
  t504 = extract<63:56>(v9527)
  t505 = extract<55:48>(v9527)
  t506 = extract<47:40>(v9527)
  t507 = extract<39:32>(v9527)
  t508 = extract<31:24>(v9527)
  t509 = extract<23:16>(v9527)
  t510 = extract<15:8>(v9527)
  t511 = extract<63:56>(v9731)
  t512 = extract<55:48>(v9731)
  t513 = extract<47:40>(v9731)
  t514 = extract<39:32>(v9731)
  t515 = extract<31:24>(v9731)
  t516 = extract<23:16>(v9731)
  t517 = extract<15:8>(v9731)
  t518 = extract<63:56>(v9811)
  t519 = extract<55:48>(v9811)
  t520 = extract<47:40>(v9811)
  t521 = extract<39:32>(v9811)
  t522 = extract<31:24>(v9811)
  t523 = extract<23:16>(v9811)
  t524 = extract<15:8>(v9811)
  t525 = extract<63:56>(v10145)
  t526 = extract<55:48>(v10145)
  t527 = extract<47:40>(v10145)
  t528 = extract<39:32>(v10145)
  t529 = extract<31:24>(v10145)
  t530 = extract<23:16>(v10145)
  t531 = extract<15:8>(v10145)
  t532 = ((((v10223 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1)
  t533 = zext<?>(v10241)
  t534 = extract<63:56>(v10321)
  t535 = extract<55:48>(v10321)
  t536 = extract<47:40>(v10321)
  t537 = extract<39:32>(v10321)
  t538 = extract<31:24>(v10321)
  t539 = extract<23:16>(v10321)
  t540 = extract<15:8>(v10321)
  t541 = extract<63:56>(v10334)
  t542 = extract<55:48>(v10334)
  t543 = extract<47:40>(v10334)
  t544 = extract<39:32>(v10334)
  t545 = extract<31:24>(v10334)
  t546 = extract<23:16>(v10334)
  t547 = extract<15:8>(v10334)
  t548 = extract<63:56>(v10349)
  t549 = extract<55:48>(v10349)
  t550 = extract<47:40>(v10349)
  t551 = extract<39:32>(v10349)
  t552 = extract<31:24>(v10349)
  t553 = extract<23:16>(v10349)
  t554 = extract<15:8>(v10349)
  t555 = extract<63:56>(v10362)
  t556 = extract<55:48>(v10362)
  t557 = extract<47:40>(v10362)
  t558 = extract<39:32>(v10362)
  t559 = extract<31:24>(v10362)
  t560 = extract<23:16>(v10362)
  t561 = extract<15:8>(v10362)
  t562 = extract<63:56>(v10375)
  t563 = extract<55:48>(v10375)
  t564 = extract<47:40>(v10375)
  t565 = extract<39:32>(v10375)
  t566 = extract<31:24>(v10375)
  t567 = extract<23:16>(v10375)
  t568 = extract<15:8>(v10375)
  t569 = extract<63:56>(v10388)
  t570 = extract<55:48>(v10388)
  t571 = extract<47:40>(v10388)
  t572 = extract<39:32>(v10388)
  t573 = extract<31:24>(v10388)
  t574 = extract<23:16>(v10388)
  t575 = extract<15:8>(v10388)
  t576 = extract<63:56>(v10422)
  t577 = extract<55:48>(v10422)
  t578 = extract<47:40>(v10422)
  t579 = extract<39:32>(v10422)
  t580 = extract<31:24>(v10422)
  t581 = extract<23:16>(v10422)
  t582 = extract<15:8>(v10422)
  t583 = (v10455 - v10451)
  t584 = extract<31:0>(v10444)
  t585 = (v10470 + zext<?>(v10464))
  t586 = extract<63:56>(v10519)
  t587 = extract<55:48>(v10519)
  t588 = extract<47:40>(v10519)
  t589 = extract<39:32>(v10519)
  t590 = extract<31:24>(v10519)
  t591 = extract<23:16>(v10519)
  t592 = extract<15:8>(v10519)
  t593 = (v10582 - v10429)
  t594 = (v10597 + zext<?>(v10591))
  t595 = extract<31:0>(v11703)
  t596 = extract<63:56>(v11710)
  t597 = extract<55:48>(v11710)
  t598 = extract<47:40>(v11710)
  t599 = extract<39:32>(v11710)
  t600 = extract<31:24>(v11710)
  t601 = extract<23:16>(v11710)
  t602 = extract<15:8>(v11710)
  t603 = (v11706 - v11755)
  t604 = (v11755 - v11747)
  t605 = (extract<31:0>(v11772) - zext<?>(v11776))
  t606 = extract<63:56>(v12036)
  t607 = extract<55:48>(v12036)
  t608 = extract<47:40>(v12036)
  t609 = extract<39:32>(v12036)
  t610 = extract<31:24>(v12036)
  t611 = extract<23:16>(v12036)
  t612 = extract<15:8>(v12036)
  t613 = extract<63:56>(v12140)
  t614 = extract<55:48>(v12140)
  t615 = extract<47:40>(v12140)
  t616 = extract<39:32>(v12140)
  t617 = extract<31:24>(v12140)
  t618 = extract<23:16>(v12140)
  t619 = extract<15:8>(v12140)
  t620 = (v12346 - v10422)
  t621 = (extract<31:0>(v10444) + zext<?>(v12350))
  t622 = extract<63:56>(v11935)
  t623 = extract<55:48>(v11935)
  t624 = extract<47:40>(v11935)
  t625 = extract<39:32>(v11935)
  t626 = extract<31:24>(v11935)
  t627 = extract<23:16>(v11935)
  t628 = extract<15:8>(v11935)
  t629 = extract<63:56>(v12297)
  t630 = extract<55:48>(v12297)
  t631 = extract<47:40>(v12297)
  t632 = extract<39:32>(v12297)
  t633 = extract<31:24>(v12297)
  t634 = extract<23:16>(v12297)
  t635 = extract<15:8>(v12297)
  t636 = extract<63:56>(v12510)
  t637 = extract<55:48>(v12510)
  t638 = extract<47:40>(v12510)
  t639 = extract<39:32>(v12510)
  t640 = extract<31:24>(v12510)
  t641 = extract<23:16>(v12510)
  t642 = extract<15:8>(v12510)
  t643 = extract<63:56>(v12601)
  t644 = extract<55:48>(v12601)
  t645 = extract<47:40>(v12601)
  t646 = extract<39:32>(v12601)
  t647 = extract<31:24>(v12601)
  t648 = extract<23:16>(v12601)
  t649 = extract<15:8>(v12601)
  t650 = extract<63:56>(v12765)
  t651 = extract<55:48>(v12765)
  t652 = extract<47:40>(v12765)
  t653 = extract<39:32>(v12765)
  t654 = extract<31:24>(v12765)
  t655 = extract<23:16>(v12765)
  t656 = extract<15:8>(v12765)
  t657 = extract<63:56>(v12923)
  t658 = extract<55:48>(v12923)
  t659 = extract<47:40>(v12923)
  t660 = extract<39:32>(v12923)
  t661 = extract<31:24>(v12923)
  t662 = extract<23:16>(v12923)
  t663 = extract<15:8>(v12923)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811898bf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e73875: mov rbp, rsp
    rbp = v2770;

    // 0x180e7387f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e7388b: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180e73893: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180e738af: sub rax, r13
    rax = t1;

    // 0x180e738cd: mov r11, rax
    r11 = v2841;

    // 0x180e738d0: xor r11, r9
    r11 = v2843;

    // 0x180e738d7: mov rcx, r11
    rcx = v2854;

    // 0x180e738de: mov rsi, r11
    rsi = v2854;

    // 0x180e738fc: mov r11, rax
    r11 = v2841;

    // 0x180e738ff: xor r11, r14
    r11 = v2902;

    // 0x180e73906: mov rcx, r11
    rcx = v2913;

    // 0x180e7390d: mov rbx, r11
    rbx = v2913;

    // 0x180e7394c: mov r11, rax
    r11 = v2841;

    // 0x180e73953: xor r11, rdx
    r11 = v2996;

    // 0x180e7395a: mov rcx, r11
    rcx = v3018;

    // 0x180e73961: mov rbx, r11
    rbx = v3018;

    // 0x180e739ad: xor rax, r9
    rax = v3124;

    // 0x180e739b4: mov rcx, rax
    rcx = v3133;

    // 0x180e739bb: mov rbx, rax
    rbx = v3133;

    // 0x180e73a05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2820;

    // 0x180e73a09: lea rcx, [r10 + rsi]
    rcx = t2;

    // 0x180e73a0d: imul rcx, rax
    rcx = v3252;

    // 0x180e73a23: mov r14, rdx
    r14 = v3275;

    // 0x180e73a4f: mov rbx, rdi
    rbx = v2807;

    // 0x180e73a55: mov r11, rdx
    r11 = v3339;

    // 0x180e73a6a: sub r9, r13
    r9 = t3;

    // 0x180e73a6d: add r10, r9
    r10 = t4;

    // 0x180e73a70: sub r10, rcx
    r10 = t5;

    // 0x180e73a73: add r8, r13
    r8 = t6;

    // 0x180e73a76: add r8, rcx
    r8 = t7;

    // 0x180e73a79: or r11, r14
    r11 = v3277;

    // 0x180e73a7c: imul r10, r11
    r10 = v3383;

    // 0x180e73a80: add r8, r10
    r8 = t8;

    // 0x180e73ab1: mov rdx, rax
    rdx = v3474;

    // 0x180e73ac5: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180e73ac9: mov r15, rax
    r15 = v3497;

    // 0x180e73acc: xor r15, r14
    r15 = v3495;

    // 0x180e73ad3: mov rcx, r15
    rcx = v3508;

    // 0x180e73ada: mov r10, r15
    r10 = v3508;

    // 0x180e73af5: mov r15, rax
    r15 = v3497;

    // 0x180e73af8: xor r15, r14
    r15 = v3548;

    // 0x180e73aff: mov rcx, r15
    rcx = v3559;

    // 0x180e73b0d: mov r12, r15
    r12 = v3559;

    // 0x180e73b38: mov r12, rax
    r12 = v3497;

    // 0x180e73b3b: xor r12, r14
    r12 = v3626;

    // 0x180e73b42: mov rcx, r12
    rcx = v3637;

    // 0x180e73b49: mov r13, r12
    r13 = v3637;

    // 0x180e73b82: xor rax, r15
    rax = v3720;

    // 0x180e73b89: mov rcx, rax
    rcx = v3729;

    // 0x180e73b90: mov r13, rax
    r13 = v3729;

    // 0x180e73bdc: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180e73be3: add rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180e73bee: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180e73bf8: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180e73c00: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180e73c0b: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180e73c19: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x180e73c27: mov r13, qword ptr [rax + 0x120]
    r13 = v2058;

    // 0x180e73c7b: mov rax, rsi
    rax = v3250;

    // 0x180e73c7e: add rax, r8
    rax = t9;

    // 0x180e73c81: add r8, r9
    r8 = t10;

    // 0x180e73c84: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3232;

    // 0x180e73c88: imul rax, rdi
    rax = v3987;

    // 0x180e73c8c: sub r8, rax
    r8 = t11;

    // 0x180e73c8f: imul r8, r11
    r8 = v4009;

    // 0x180e73c93: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x180e73c97: add rcx, rdx
    rcx = t12;

    // 0x180e73c9a: add rcx, rax
    rcx = t13;

    // 0x180e73c9d: add rcx, r8
    rcx = t14;

    // 0x180e73caa: mov r10, rbx
    r10 = v3337;

    // 0x180e73cdc: mov rsi, rdx
    rsi = v4021;

    // 0x180e73cdf: mov r9, rdx
    r9 = v4021;

    // 0x180e73ce9: sub rsi, rdx
    rsi = t15;

    // 0x180e73cec: add rcx, rsi
    rcx = t16;

    // 0x180e73cfd: add r8, rcx
    r8 = t17;

    // 0x180e73d0d: add rcx, rsi
    rcx = t18;

    // 0x180e73d1a: add r11, rcx
    r11 = t19;

    // 0x180e73d24: sub r9, r12
    r9 = t20;

    // 0x180e73d34: add rcx, r9
    rcx = t21;

    // 0x180e73d41: add r14, rcx
    r14 = t22;

    // 0x180e73d44: mov rsi, rdx
    rsi = v4105;

    // 0x180e73d4a: imul r14, rdi
    r14 = v4200;

    // 0x180e73d4e: add r14, r12
    r14 = t23;

    // 0x180e73d51: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3307;

    // 0x180e73d55: imul r14, rdx
    r14 = v4222;

    // 0x180e73d66: mov rcx, r13
    rcx = v3906;

    // 0x180e73d69: sub rcx, rsi
    rcx = t24;

    // 0x180e73d6c: add r15, rcx
    r15 = t25;

    // 0x180e73d6f: sub r15, r14
    r15 = t26;

    // 0x180e73d7c: add r13, r15
    r13 = t27;

    // 0x180e73d7f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3275;

    // 0x180e73d83: imul r8, rbx
    r8 = v4136;

    // 0x180e73d87: mov r15, rsi
    r15 = v4208;

    // 0x180e73d8e: imul r11, rbx
    r11 = v4163;

    // 0x180e73d92: mov r8, rbx
    r8 = v4281;

    // 0x180e73d9d: mov rbx, r15
    rbx = v4287;

    // 0x180e73dc5: add r14, rbx
    r14 = t28;

    // 0x180e73dc8: imul r13, r8
    r13 = v4273;

    // 0x180e73dde: add r11, r9
    r11 = t29;

    // 0x180e73deb: add r9, r11
    r9 = t30;

    // 0x180e73dee: imul r9, rdi
    r9 = v4397;

    // 0x180e73df2: add r9, r12
    r9 = t31;

    // 0x180e73df5: imul r9, rdx
    r9 = v4409;

    // 0x180e73e06: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4107;

    // 0x180e73e0a: add rdx, rdi
    rdx = t32;

    // 0x180e73e0d: sub rdx, r9
    rdx = t33;

    // 0x180e73e1a: add r11, rdx
    r11 = t34;

    // 0x180e73e1d: add r9, rbx
    r9 = t35;

    // 0x180e73e20: imul r11, r8
    r11 = v4450;

    // 0x180e73e39: add rdx, rcx
    rdx = t36;

    // 0x180e73e46: add r9, rdx
    r9 = t37;

    // 0x180e73e49: imul r9, r8
    r9 = v4502;

    // 0x180e73e5e: add rdx, rdi
    rdx = t38;

    // 0x180e73e6b: add r9, rdx
    r9 = t39;

    // 0x180e73e7b: add rdx, rcx
    rdx = t40;

    // 0x180e73e88: add r11, rdx
    r11 = t41;

    // 0x180e73e8b: mov r14, r8
    r14 = v4295;

    // 0x180e73e8e: imul r9, r8
    r9 = v4544;

    // 0x180e73e96: imul r11, r8
    r11 = v4571;

    // 0x180e73eab: add r11, rcx
    r11 = t42;

    // 0x180e73eb8: mov r13, rsi
    r13 = v4289;

    // 0x180e73ebb: xor r13, r15
    r13 = v4615;

    // 0x180e73ec2: mov rcx, r13
    rcx = v4626;

    // 0x180e73ec9: mov r9, r13
    r9 = v4626;

    // 0x180e73edd: add rdx, r11
    rdx = t43;

    // 0x180e73ef1: mov r15, rsi
    r15 = v4289;

    // 0x180e73ef4: xor r15, r11
    r15 = v4676;

    // 0x180e73efb: mov rcx, r15
    rcx = v4687;

    // 0x180e73f02: mov r13, r15
    r13 = v4687;

    // 0x180e73f20: mov r8, rsi
    r8 = v4289;

    // 0x180e73f23: xor r8, r15
    r8 = v4734;

    // 0x180e73f2a: mov rcx, r8
    rcx = v4745;

    // 0x180e73f31: mov r11, r8
    r11 = v4745;

    // 0x180e73f5c: xor rsi, r8
    rsi = v4801;

    // 0x180e73f63: mov rcx, rsi
    rcx = v4810;

    // 0x180e73f6a: mov r15, rsi
    r15 = v4810;

    // 0x180e73f81: or rcx, rax
    rcx = v4776;

    // 0x180e73f9b: mov r15, r14
    r15 = v4579;

    // 0x180e73f9e: imul rdx, r14
    rdx = v4657;

    // 0x180e73fa2: or rax, rcx
    rax = v4848;

    // 0x180e73fba: mov r13, r10
    r13 = v4049;

    // 0x180e73fc0: add rax, rdi
    rax = t44;

    // 0x180e73fcd: mov r8, qword ptr [rbp - 0x80]
    r8 = v2792;

    // 0x180e73fd1: xor r8, rdi
    r8 = v4920;

    // 0x180e73fd8: mov rcx, r8
    rcx = v4931;

    // 0x180e73fdf: mov rdx, r8
    rdx = v4931;

    // 0x180e73ff3: add rsi, rax
    rsi = t45;

    // 0x180e7400b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2841;

    // 0x180e7400f: xor r8, rax
    r8 = v4988;

    // 0x180e74016: mov rcx, r8
    rcx = v4999;

    // 0x180e7401d: mov rdi, r8
    rdi = v4999;

    // 0x180e7404b: mov r12, qword ptr [rbp - 0x70]
    r12 = v3307;

    // 0x180e74060: sub rax, rcx
    rax = v5093;

    // 0x180e74063: imul rax, rdx
    rax = v5095;

    // 0x180e74067: add rax, rcx
    rax = v5103;

    // 0x180e74084: mov r14, qword ptr [rbp - 0x40]
    r14 = v4470;

    // 0x180e74088: mov r9, r14
    r9 = v5135;

    // 0x180e7408b: xor r9, r8
    r9 = v5133;

    // 0x180e74092: mov rcx, r9
    rcx = v5146;

    // 0x180e74099: mov rdi, r9
    rdi = v5146;

    // 0x180e740b0: mov r11, r14
    r11 = v5135;

    // 0x180e740b3: xor r11, r10
    r11 = v5182;

    // 0x180e740ba: mov rcx, r11
    rcx = v5193;

    // 0x180e740c1: mov r9, r11
    r9 = v5193;

    // 0x180e740e3: mov r10, r14
    r10 = v5135;

    // 0x180e740e6: xor r10, r8
    r10 = v5244;

    // 0x180e740ed: mov rcx, r10
    rcx = v5255;

    // 0x180e740f4: mov r11, r10
    r11 = v5255;

    // 0x180e74122: imul rsi, r15
    rsi = v4962;

    // 0x180e74126: mov r8, qword ptr [rbp - 0x10]
    r8 = v3232;

    // 0x180e74131: imul rdx, r8
    rdx = v5125;

    // 0x180e7414d: mov r10, r14
    r10 = v5135;

    // 0x180e74150: xor r10, r9
    r10 = v5368;

    // 0x180e74157: mov rcx, r10
    rcx = v5379;

    // 0x180e7415e: mov r11, r10
    r11 = v5379;

    // 0x180e7419a: mov r11, r9
    r11 = v5459;

    // 0x180e741ab: mov r9, r14
    r9 = v5135;

    // 0x180e741ae: xor r9, r8
    r9 = v5479;

    // 0x180e741b5: mov rcx, r9
    rcx = v5490;

    // 0x180e741bc: mov r10, r9
    r10 = v5490;

    // 0x180e741f1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4297;

    // 0x180e741f5: mov r9, rbx
    r9 = v5569;

    // 0x180e741f8: xor r9, rdi
    r9 = v5567;

    // 0x180e741ff: mov rcx, r9
    rcx = v5580;

    // 0x180e74206: mov r8, r9
    r8 = v5580;

    // 0x180e74210: add rax, rdx
    rax = v5537;

    // 0x180e74224: mov rdi, rbx
    rdi = v5569;

    // 0x180e74227: xor rdi, rdx
    rdi = v5628;

    // 0x180e7422e: mov rcx, rdi
    rcx = v5639;

    // 0x180e74235: mov r9, rdi
    r9 = v5639;

    // 0x180e74249: mov r11, r15
    r11 = v4882;

    // 0x180e74263: imul rdi, rcx
    rdi = v5692;

    // 0x180e7428f: mov r9, rbx
    r9 = v5569;

    // 0x180e74292: xor r9, rdx
    r9 = v5752;

    // 0x180e74299: mov rcx, r9
    rcx = v5763;

    // 0x180e742a0: mov r10, r9
    r10 = v5763;

    // 0x180e742c6: mov r12, rdx
    r12 = v5827;

    // 0x180e742da: mov r9, rbx
    r9 = v5569;

    // 0x180e742dd: xor r9, rdx
    r9 = v5842;

    // 0x180e742e4: mov rcx, r9
    rcx = v5853;

    // 0x180e742eb: mov r10, r9
    r10 = v5853;

    // 0x180e7433f: mov rsi, rbx
    rsi = v5569;

    // 0x180e74342: xor rsi, rdx
    rsi = v5959;

    // 0x180e74349: mov rcx, rsi
    rcx = v5970;

    // 0x180e74350: mov r10, rsi
    r10 = v5970;

    // 0x180e74386: mov r11, rdx
    r11 = v6045;

    // 0x180e74389: xor r11, r10
    r11 = v6052;

    // 0x180e74390: mov rcx, r11
    rcx = v6063;

    // 0x180e74397: mov r8, r11
    r8 = v6063;

    // 0x180e7439e: shr r8, cl
    r8 = v6078;

    // 0x180e743ab: mov r15, rdx
    r15 = v6045;

    // 0x180e743ae: xor r15, rbx
    r15 = v6092;

    // 0x180e743b5: mov rcx, r15
    rcx = v6103;

    // 0x180e743bc: mov r13, r15
    r13 = v6103;

    // 0x180e74404: mov r11, rdx
    r11 = v6045;

    // 0x180e74407: xor r11, r10
    r11 = v6204;

    // 0x180e7440e: mov rcx, r11
    rcx = v6215;

    // 0x180e74415: mov rbx, r11
    rbx = v6215;

    // 0x180e74447: mov rbx, rdx
    rbx = v6045;

    // 0x180e7444a: xor rbx, r11
    rbx = v6281;

    // 0x180e74451: mov rcx, rbx
    rcx = v6292;

    // 0x180e74458: mov r13, rbx
    r13 = v6292;

    // 0x180e7448b: mov rbx, rcx
    rbx = v6367;

    // 0x180e7449c: mov r10, rdx
    r10 = v6045;

    // 0x180e7449f: xor r10, r9
    r10 = v6387;

    // 0x180e744a6: mov rcx, r10
    rcx = v6398;

    // 0x180e744ad: mov r11, r10
    r11 = v6398;

    // 0x180e744c7: sub r11, rsi
    r11 = v6453;

    // 0x180e744e1: add rax, rsi
    rax = v6487;

    // 0x180e744f5: add rsi, rcx
    rsi = v6505;

    // 0x180e74509: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4049;

    // 0x180e74510: mov r13, qword ptr [rbp - 0x38]
    r13 = v3854;

    // 0x180e74514: sub rax, r13
    rax = t46;

    // 0x180e74521: add rsi, rax
    rsi = t47;

    // 0x180e7453b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x180e7453f: add r11, rdi
    r11 = t48;

    // 0x180e74542: add r11, rax
    r11 = t49;

    // 0x180e74545: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5075;

    // 0x180e74549: mov rax, rbx
    rax = v6596;

    // 0x180e7454c: imul rax, rsi
    rax = v6559;

    // 0x180e74550: add r13, rax
    r13 = t50;

    // 0x180e7455f: and ecx, r11d
    rcx = t51;

    // 0x180e74562: sub rcx, r13
    rcx = t52;

    // 0x180e74565: mov r15, qword ptr [rbp - 0x10]
    r15 = v5326;

    // 0x180e74569: imul rcx, r15
    rcx = v6635;

    // 0x180e7456d: sub rsi, rax
    rsi = t53;

    // 0x180e74570: sub rsi, rcx
    rsi = t54;

    // 0x180e74573: mov r14, qword ptr [rbp - 0x18]
    r14 = v5459;

    // 0x180e7457b: add rsi, rcx
    rsi = v6645;

    // 0x180e7457e: add r13, rsi
    r13 = t55;

    // 0x180e74581: add rsi, rax
    rsi = t56;

    // 0x180e7458e: mov r9, rdx
    r9 = v6045;

    // 0x180e74591: xor r9, rax
    r9 = v6695;

    // 0x180e74598: mov rcx, r9
    rcx = v6706;

    // 0x180e7459f: mov r8, r9
    r8 = v6706;

    // 0x180e745b6: xor rdx, r10
    rdx = v6742;

    // 0x180e745bd: mov rcx, rdx
    rcx = v6751;

    // 0x180e745c4: mov r9, rdx
    r9 = v6751;

    // 0x180e745dc: mov rcx, r9
    rcx = v6795;

    // 0x180e745df: mov r9, qword ptr [rbp - 0x48]
    r9 = v6156;

    // 0x180e745e3: or r9, qword ptr [rbp - 0x50]
    r9 = v5700;

    // 0x180e745e7: neg rsi
    rsi = t57;

    // 0x180e745ea: imul rsi, r9
    rsi = v6813;

    // 0x180e745ff: mov r12, rcx
    r12 = v6802;

    // 0x180e74609: sub rax, r13
    rax = t58;

    // 0x180e7460c: sub rax, rsi
    rax = t59;

    // 0x180e74619: add rdx, rax
    rdx = t60;

    // 0x180e74621: add rdx, r13
    rdx = v6679;

    // 0x180e74624: add rdx, rsi
    rdx = t61;

    // 0x180e7462e: mov rax, rdi
    rax = v6578;

    // 0x180e74631: mov r8, qword ptr [rbp - 0x100]
    r8 = v3867;

    // 0x180e74638: sub rax, r8
    rax = t62;

    // 0x180e74645: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4049;

    // 0x180e7464c: add rdx, rax
    rdx = t63;

    // 0x180e74659: add rdi, rdx
    rdi = t64;

    // 0x180e7466a: mov r10, qword ptr [rbp - 0x40]
    r10 = v4470;

    // 0x180e7468c: add rsi, r10
    rsi = v6998;

    // 0x180e7468f: mov rdx, rsi
    rdx = v7000;

    // 0x180e74692: sub rsi, rax
    rsi = v7000;

    // 0x180e74695: mov rax, rdi
    rax = v6948;

    // 0x180e74698: imul rax, rbx
    rax = v7018;

    // 0x180e7469c: add r8, rax
    r8 = t65;

    // 0x180e7469f: mov rcx, r8
    rcx = v7024;

    // 0x180e746ac: mov rbx, r10
    rbx = v6967;

    // 0x180e746b5: mov r13, r10
    r13 = v6967;

    // 0x180e746e5: mov rdx, r13
    rdx = v7129;

    // 0x180e746e8: sub rdx, rcx
    rdx = t66;

    // 0x180e746eb: imul rdx, r15
    rdx = v7138;

    // 0x180e746ef: sub rdi, rax
    rdi = t67;

    // 0x180e746f2: sub rdi, rdx
    rdi = t68;

    // 0x180e746f9: add rdi, rdx
    rdi = v7146;

    // 0x180e746fc: add rcx, rdi
    rcx = t69;

    // 0x180e746ff: add rdi, rax
    rdi = t70;

    // 0x180e74702: neg rdi
    rdi = t71;

    // 0x180e74705: imul rdi, r9
    rdi = v7194;

    // 0x180e74709: add rdi, rcx
    rdi = t72;

    // 0x180e74732: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x180e74736: lea r8d, [rcx + r9]
    r8 = t73;

    // 0x180e7473a: and r8d, r15d
    r8 = t74;

    // 0x180e7473d: mov r12, r9
    r12 = v7244;

    // 0x180e74740: shr r12, 0x1a
    r12 = t75;

    // 0x180e74744: mov rax, rcx
    rax = v7225;

    // 0x180e74756: seta r14b
    r14 = t76;

    // 0x180e7475a: lea ebx, [r14 + r12]
    rbx = t77;

    // 0x180e7475e: add eax, ebx
    rax = t78;

    // 0x180e74760: mov edx, eax
    rdx = t78;

    // 0x180e74762: shl rax, 0x1a
    rax = t79;

    // 0x180e74766: or r8, rax
    r8 = t80;

    // 0x180e74769: and edx, r15d
    rdx = t81;

    // 0x180e7476c: mov r10, r9
    r10 = v7244;

    // 0x180e7476f: shr r10, 0x34
    r10 = t82;

    // 0x180e74777: add ecx, r10d
    rcx = t83;

    // 0x180e7477e: seta al
    rax = t84;

    // 0x180e74789: sete dl
    rdx = t85;

    // 0x180e7478c: and edx, r14d
    rdx = t86;

    // 0x180e7478f: or edx, eax
    rdx = t87;

    // 0x180e74791: add edx, ecx
    rdx = t88;

    // 0x180e74793: shl rdx, 0x34
    rdx = t89;

    // 0x180e747a1: and r8, rax
    r8 = t90;

    // 0x180e747a4: sub r8, rdi
    r8 = t91;

    // 0x180e747a7: add r8, rdx
    r8 = t92;

    // 0x180e747af: add r8, rdi
    r8 = v7206;

    // 0x180e747b6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3880;

    // 0x180e747bd: mov r8, qword ptr [rbp - 0x30]
    r8 = v4060;

    // 0x180e747c1: sub r8, rdx
    r8 = t93;

    // 0x180e747c4: mov rax, qword ptr [rbp - 0x58]
    rax = v4049;

    // 0x180e747d0: shr r11, cl
    r11 = t94;

    // 0x180e747d3: mov rax, qword ptr [rbp - 0x20]
    rax = v5075;

    // 0x180e747d7: imul rax, r8
    rax = v7479;

    // 0x180e747db: add rdx, rax
    rdx = t95;

    // 0x180e747de: sub r11, rdx
    r11 = t96;

    // 0x180e747e1: imul r11, qword ptr [rbp - 0x10]
    r11 = v7527;

    // 0x180e747e6: add rdx, r11
    rdx = t97;

    // 0x180e747e9: add r11, rax
    r11 = t98;

    // 0x180e747ec: sub r8, r11
    r8 = t99;

    // 0x180e747f4: add rdx, r8
    rdx = v7539;

    // 0x180e747f7: add r8, r11
    r8 = v7547;

    // 0x180e74804: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6802;

    // 0x180e7481b: neg r8
    r8 = t100;

    // 0x180e7481e: mov r14, r8
    r14 = v7604;

    // 0x180e74821: imul r14, qword ptr [rbp - 0x38]
    r14 = v7612;

    // 0x180e74826: add rdx, r14
    rdx = t101;

    // 0x180e7482e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x180e74832: lea edi, [rax + rcx]
    rdi = t102;

    // 0x180e74835: and edi, r15d
    rdi = t103;

    // 0x180e74838: mov r11, rax
    r11 = v7596;

    // 0x180e74849: seta cl
    rcx = t104;

    // 0x180e7484c: add r12d, ecx
    r12 = t105;

    // 0x180e7484f: add r11d, r12d
    r11 = t106;

    // 0x180e74852: mov esi, r11d
    rsi = t106;

    // 0x180e74855: shl r11, 0x1a
    r11 = t107;

    // 0x180e74859: or rdi, r11
    rdi = t108;

    // 0x180e74860: add eax, r10d
    rax = t109;

    // 0x180e74863: and esi, r15d
    rsi = t110;

    // 0x180e7486b: seta r10b
    r10 = t111;

    // 0x180e74878: sete sil
    rsi = t112;

    // 0x180e7487c: and esi, ecx
    rsi = t113;

    // 0x180e7487e: or esi, r10d
    rsi = t114;

    // 0x180e74881: add esi, eax
    rsi = t115;

    // 0x180e74883: shl rsi, 0x34
    rsi = t116;

    // 0x180e74891: and rdi, rax
    rdi = t117;

    // 0x180e74894: add rdi, rsi
    rdi = t118;

    // 0x180e74897: sub r8, qword ptr [rbp - 0x98]
    r8 = t119;

    // 0x180e7489e: sub r8, r14
    r8 = t120;

    // 0x180e748a1: add r8, rdi
    r8 = t121;

    // 0x180e748a4: mov r12, qword ptr [rbp - 0x28]
    r12 = v6367;

    // 0x180e748ac: add r8, rdx
    r8 = v7618;

    // 0x180e748b3: mov rax, qword ptr [rbp - 0x20]
    rax = v5075;

    // 0x180e748b7: or rax, qword ptr [rbp - 0x78]
    rax = v7872;

    // 0x180e748bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6806;

    // 0x180e748c6: or rax, r12
    rax = v7890;

    // 0x180e748c9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5459;

    // 0x180e748cd: or rax, rdx
    rax = v7897;

    // 0x180e748da: imul rcx, rax
    rcx = v7913;

    // 0x180e748eb: imul rax, qword ptr [rbp - 0x118]
    rax = v3893;

    // 0x180e748f3: mov r14, qword ptr [rbp - 0x138]
    r14 = v3100;

    // 0x180e748fa: or r14, qword ptr [rbp - 0xb0]
    r14 = v3339;

    // 0x180e74901: or r14, qword ptr [rbp - 0x150]
    r14 = v2977;

    // 0x180e74908: or r14, qword ptr [rbp - 0x130]
    r14 = v3206;

    // 0x180e7490f: or r14, rsi
    r14 = v7888;

    // 0x180e74912: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3906;

    // 0x180e74919: sub rcx, r13
    rcx = t122;

    // 0x180e7491c: or r14, r12
    r14 = v7956;

    // 0x180e7491f: or r14, rdx
    r14 = v7973;

    // 0x180e74922: imul r14, rcx
    r14 = v7965;

    // 0x180e74926: add r14, r13
    r14 = t123;

    // 0x180e74945: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5935;

    // 0x180e7499d: or rcx, r11
    rcx = v8170;

    // 0x180e749e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180e749ed: sub rcx, rdx
    rcx = v8305;

    // 0x180e749f0: add rcx, rdi
    rcx = v8312;

    // 0x180e749f3: mov r11, r12
    r11 = v7847;

    // 0x180e749fa: add rcx, rdx
    rcx = v8319;

    // 0x180e749fd: mov r8, qword ptr [rbp - 0x120]
    r8 = v3932;

    // 0x180e74a15: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3919;

    // 0x180e74a2f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3275;

    // 0x180e74a33: mov r9, qword ptr [rbp - 0x58]
    r9 = v4049;

    // 0x180e74a42: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5827;

    // 0x180e74a56: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5435;

    // 0x180e74a64: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x180e74a6b: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6517;

    // 0x180e74a76: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6896;

    // 0x180e74a82: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7456;

    // 0x180e74a8b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7853;

    // 0x180e74aaf: setne al
    rax = t124;

    // 0x180e74ab2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3339;

    // 0x180e74ab9: or al, cl
    rax = t124;

    // 0x180e74abb: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6976;

    // 0x180e74af0: mov rax, r8
    rax = v8609;

    // 0x180e74af3: mul rdx
    rax = v8375;

    // 0x180e74af6: imul rdi, r8
    rdi = v8383;

    // 0x180e74afa: add rdx, rdi
    rdx = v8623;

    // 0x180e74b25: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3841;

    // 0x180e74b2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v5700;

    // 0x180e74b33: imul rax, r8
    rax = v8677;

    // 0x180e74b7a: add rax, rcx
    rax = v8739;

    // 0x180e74b7d: imul rax, qword ptr [rbp - 0x20]
    rax = v8741;

    // 0x180e74b92: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8763;

    // 0x180e74bac: sub rcx, rsi
    rcx = v8775;

    // 0x180e74bbc: imul rdi, r8
    rdi = v8807;

    // 0x180e74bd5: sub rcx, r8
    rcx = v8819;

    // 0x180e74bd8: mov r9, r8
    r9 = v8837;

    // 0x180e74bf6: add rax, rsi
    rax = v8873;

    // 0x180e74bfc: add rax, r9
    rax = v8889;

    // 0x180e74bff: add rax, r8
    rax = v8897;

    // 0x180e74c19: pop rbp
    rbp = v2057;

    // 0x1813ded38: mov rbp, rsp
    rbp = v8944;

    // 0x1813ded42: mov r10, qword ptr [r12 + 0x170]
    r10 = v8343;

    // 0x1813ded4a: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1813ded52: mov r14, qword ptr [r12 + 0x198]
    r14 = v8693;

    // 0x1813dedc8: sub rdx, rdi
    rdx = t125;

    // 0x1813dedcb: sub rdx, r13
    rdx = t126;

    // 0x1813dedd8: add rsi, rdx
    rsi = t127;

    // 0x1813deddf: add r13, rdi
    r13 = t128;

    // 0x1813dede2: add r13, rsi
    r13 = v9123;

    // 0x1813dee05: mov rsi, r10
    rsi = v8966;

    // 0x1813dee08: xor rsi, rdx
    rsi = v9169;

    // 0x1813dee0f: mov rcx, rsi
    rcx = v9180;

    // 0x1813dee16: mov rax, rsi
    rax = v9180;

    // 0x1813dee31: mov rsi, r10
    rsi = v8966;

    // 0x1813dee34: xor rsi, rdx
    rsi = v9220;

    // 0x1813dee3b: mov rcx, rsi
    rcx = v9231;

    // 0x1813dee42: mov r8, rsi
    r8 = v9231;

    // 0x1813dee6d: mov r8, r10
    r8 = v8966;

    // 0x1813dee70: xor r8, rdx
    r8 = v9287;

    // 0x1813dee77: mov rcx, r8
    rcx = v9298;

    // 0x1813dee7e: mov r9, r8
    r9 = v9298;

    // 0x1813deeb5: mov r8, r10
    r8 = v8966;

    // 0x1813deeb8: xor r8, rsi
    r8 = v9381;

    // 0x1813deebf: mov rcx, r8
    rcx = v9392;

    // 0x1813deec6: mov r9, r8
    r9 = v9392;

    // 0x1813deeed: mov rdi, rsi
    rdi = v9456;

    // 0x1813deef0: mov rax, qword ptr [r12 + 0x78]
    rax = v8471;

    // 0x1813deeff: mov r8, rax
    r8 = v9460;

    // 0x1813def02: xor r8, rsi
    r8 = t129;

    // 0x1813def05: imul r8, rsi
    r8 = t130;

    // 0x1813def09: mov rcx, r8
    rcx = v9473;

    // 0x1813def0c: shr rcx, 0x3c
    rcx = t131;

    // 0x1813def10: mov r15, r8
    r15 = v9473;

    // 0x1813def13: shr r15, 0x20
    r15 = t132;

    // 0x1813def17: shr r15, cl
    r15 = t133;

    // 0x1813def23: xor r15, r8
    r15 = t134;

    // 0x1813def26: imul r15, rsi
    r15 = t135;

    // 0x1813def34: mov rsi, rax
    rsi = v9460;

    // 0x1813def37: xor rsi, rdx
    rsi = t136;

    // 0x1813def3a: imul rsi, rdx
    rsi = t137;

    // 0x1813def3e: mov rcx, rsi
    rcx = v9542;

    // 0x1813def41: shr rcx, 0x3c
    rcx = t138;

    // 0x1813def45: mov r8, rsi
    r8 = v9542;

    // 0x1813def48: shr r8, 0x20
    r8 = t139;

    // 0x1813def4c: shr r8, cl
    r8 = t140;

    // 0x1813def4f: xor r8, rsi
    r8 = t141;

    // 0x1813def52: imul r8, rdx
    r8 = t142;

    // 0x1813def56: xor r8, r15
    r8 = t143;

    // 0x1813def63: xor rcx, r8
    rcx = t144;

    // 0x1813def74: mov r8, rax
    r8 = v9460;

    // 0x1813def7e: xor r8, rdx
    r8 = t145;

    // 0x1813def81: imul r8, rdx
    r8 = t146;

    // 0x1813def85: mov rcx, r8
    rcx = v9631;

    // 0x1813def88: shr rcx, 0x3c
    rcx = t147;

    // 0x1813def8c: mov rsi, r8
    rsi = v9631;

    // 0x1813def8f: shr rsi, 0x20
    rsi = t148;

    // 0x1813def93: shr rsi, cl
    rsi = t149;

    // 0x1813def96: xor rsi, r8
    rsi = t150;

    // 0x1813def99: imul rsi, rdx
    rsi = t151;

    // 0x1813def9d: xor rsi, r15
    rsi = t152;

    // 0x1813defae: mov r9, rax
    r9 = v9460;

    // 0x1813defb1: xor r9, r8
    r9 = t153;

    // 0x1813defb4: imul r9, r8
    r9 = t154;

    // 0x1813defb8: mov rcx, r9
    rcx = v9700;

    // 0x1813defbb: shr rcx, 0x3c
    rcx = t155;

    // 0x1813defbf: mov rdx, r9
    rdx = v9700;

    // 0x1813defc2: shr rdx, 0x20
    rdx = t156;

    // 0x1813defc6: shr rdx, cl
    rdx = t157;

    // 0x1813defd3: xor rax, rsi
    rax = t158;

    // 0x1813defda: xor rdx, r9
    rdx = t159;

    // 0x1813defdd: imul rdx, r8
    rdx = t160;

    // 0x1813defe1: xor rdx, r15
    rdx = t161;

    // 0x1813defee: mov rdi, r10
    rdi = v8966;

    // 0x1813deff1: mov r8, r10
    r8 = v8966;

    // 0x1813deff4: xor r8, rsi
    r8 = v9767;

    // 0x1813deffb: mov rcx, r8
    rcx = v9780;

    // 0x1813df002: mov r9, r8
    r9 = v9780;

    // 0x1813df016: xor r11, rdx
    r11 = t162;

    // 0x1813df031: mov r8, r10
    r8 = v8966;

    // 0x1813df034: xor r8, rsi
    r8 = v9840;

    // 0x1813df03b: mov rcx, r8
    rcx = v9851;

    // 0x1813df042: mov rdx, r8
    rdx = v9851;

    // 0x1813df060: mov r8, r10
    r8 = v8966;

    // 0x1813df06a: xor r8, rsi
    r8 = v9898;

    // 0x1813df071: mov rcx, r8
    rcx = v9920;

    // 0x1813df078: mov r10, r8
    r10 = v9920;

    // 0x1813df0aa: mov r15, r14
    r15 = v8970;

    // 0x1813df0b9: mov rax, qword ptr [rbp - 0x30]
    rax = v9156;

    // 0x1813df0d0: xor rdi, r8
    rdi = v10031;

    // 0x1813df0d7: mov rcx, rdi
    rcx = v10040;

    // 0x1813df0de: mov r14, rdi
    r14 = v10040;

    // 0x1813df0f2: mov r10, rax
    r10 = v10013;

    // 0x1813df127: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1813df12f: and rax, rcx
    rax = t163;

    // 0x1813df143: mov rdx, rdi
    rdx = v10112;

    // 0x1813df146: or rdx, rax
    rdx = v10163;

    // 0x1813df149: mov rax, rdx
    rax = v10178;

    // 0x1813df15a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9591;

    // 0x1813df15e: or rdx, r11
    rdx = t164;

    // 0x1813df161: or rdx, qword ptr [rbp - 0x18]
    rdx = t165;

    // 0x1813df165: setne dl
    rdx = t166;

    // 0x1813df168: or dl, bl
    rdx = t167;

    // 0x1813df16a: and dl, cl
    rdx = t168;

    // 0x1813df16c: movzx ecx, dl
    rcx = t169;

    // 0x1813df16f: or rcx, rax
    rcx = v10243;

    // 0x1813df17c: imul rdx, rcx
    rdx = t170;

    // 0x1813df18a: add rcx, rdx
    rcx = t171;

    // 0x1813df1af: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1813df1bb: mov rcx, qword ptr [r12]
    rcx = v8445;

    // 0x1813df1c6: mov rax, qword ptr [r12 + 0x38]
    rax = v8458;

    // 0x1813df1cf: mov rax, qword ptr [r12 + 0x80]
    rax = v8484;

    // 0x1813df1de: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813df1e6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813df1f5: mov rax, qword ptr [r12 + 0xf0]
    rax = v7929;

    // 0x1813df204: mov rax, qword ptr [r12 + 0x120]
    rax = v7991;

    // 0x1813df213: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813df241: mov r11, qword ptr [rbp - 0x80]
    r11 = v8968;

    // 0x1813df245: mov rax, r11
    rax = v10418;

    // 0x1813df248: and rax, rdi
    rax = t172;

    // 0x1813df24b: mov r8, rax
    r8 = v10422;

    // 0x1813df255: mov r12, r11
    r12 = v10418;

    // 0x1813df258: shr r12, 0x29
    r12 = t173;

    // 0x1813df261: lea rdx, [r11 + rax]
    rdx = t174;

    // 0x1813df265: and rdx, rdi
    rdx = t175;

    // 0x1813df26b: mov r14d, r12d
    r14 = t176;

    // 0x1813df26e: adc r14d, 0
    r14 = t177;

    // 0x1813df272: shl r14, 0x29
    r14 = t178;

    // 0x1813df276: or r14, rdx
    r14 = t179;

    // 0x1813df285: mov rsi, rdx
    rsi = v10505;

    // 0x1813df288: sub rsi, r14
    rsi = t180;

    // 0x1813df28e: imul rsi, rax
    rsi = v10509;

    // 0x1813df296: mov rsi, r15
    rsi = v9996;

    // 0x1813df2ae: mov rax, r13
    rax = v10414;

    // 0x1813df2b4: mov r10, rdx
    r10 = v10505;

    // 0x1813df2b7: imul rax, qword ptr [rbp - 0x28]
    rax = v10566;

    // 0x1813df2bc: lea rdx, [r11 + 0x920]
    rdx = t181;

    // 0x1813df2c3: and rdx, rdi
    rdx = t182;

    // 0x1813df2c9: mov r15d, r12d
    r15 = t183;

    // 0x1813df2cc: adc r15d, 0
    r15 = t184;

    // 0x1813df2d0: shl r15, 0x29
    r15 = t185;

    // 0x1813df2d4: sub rdx, r10
    rdx = t186;

    // 0x1813df2d7: sub rdx, rax
    rdx = t187;

    // 0x1813df2da: add rdx, r15
    rdx = t188;

    // 0x1813df2e2: add rdx, rax
    rdx = v10576;

    // 0x1813df305: mov rdi, rax
    rdi = v10679;

    // 0x1813df326: mov rax, qword ptr [rbp - 0x98]
    rax = v8966;

    // 0x1813df32d: xor rax, rsi
    rax = v10718;

    // 0x1813df334: mov rcx, rax
    rcx = v10729;

    // 0x1813df33b: mov r15, rax
    r15 = v10729;

    // 0x1813df345: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9156;

    // 0x1813df37a: mov rsi, r13
    rsi = v10414;

    // 0x1813df37d: xor rsi, rax
    rsi = v10807;

    // 0x1813df384: mov rcx, rsi
    rcx = v10818;

    // 0x1813df38b: mov rbx, rsi
    rbx = v10818;

    // 0x1813df3a2: mov r8, r13
    r8 = v10414;

    // 0x1813df3a5: xor r8, rsi
    r8 = v10854;

    // 0x1813df3ac: mov rcx, r8
    rcx = v10865;

    // 0x1813df3b3: mov r15, r8
    r15 = v10865;

    // 0x1813df3d5: mov rsi, r13
    rsi = v10414;

    // 0x1813df3d8: xor rsi, rax
    rsi = v10916;

    // 0x1813df3df: mov rcx, rsi
    rcx = v10927;

    // 0x1813df3e6: mov r8, rsi
    r8 = v10927;

    // 0x1813df3fd: mov rdi, rcx
    rdi = v10958;

    // 0x1813df42a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9996;

    // 0x1813df42e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9042;

    // 0x1813df442: sub rax, r10
    rax = v11042;

    // 0x1813df445: imul rax, rcx
    rax = v11044;

    // 0x1813df449: mov rcx, rdi
    rcx = v10965;

    // 0x1813df45d: mov r11, r13
    r11 = v10414;

    // 0x1813df460: xor r11, r8
    r11 = v11067;

    // 0x1813df467: mov rcx, r11
    rcx = v11078;

    // 0x1813df46e: mov r15, r11
    r15 = v11078;

    // 0x1813df478: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10519;

    // 0x1813df487: mov rcx, rsi
    rcx = v11022;

    // 0x1813df4bb: mov r8, r13
    r8 = v10414;

    // 0x1813df4be: xor r8, rsi
    r8 = v11176;

    // 0x1813df4c5: mov rcx, r8
    rcx = v11187;

    // 0x1813df4cc: mov rdi, r8
    rdi = v11187;

    // 0x1813df4d3: shr rdi, cl
    rdi = v11202;

    // 0x1813df4e4: add rax, r10
    rax = v11052;

    // 0x1813df4e7: mov rcx, rdi
    rcx = v11227;

    // 0x1813df505: add rdi, rax
    rdi = v11245;

    // 0x1813df508: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9731;

    // 0x1813df50c: or rcx, qword ptr [rbp - 0x20]
    rcx = t189;

    // 0x1813df510: mov rax, qword ptr [rbp - 0x38]
    rax = v9996;

    // 0x1813df514: mov r8, qword ptr [rbp - 0x10]
    r8 = v9012;

    // 0x1813df536: or rcx, qword ptr [rbp - 0xd0]
    rcx = t190;

    // 0x1813df53d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10691;

    // 0x1813df54c: sete al
    rax = t191;

    // 0x1813df54f: mov r11, rax
    r11 = v11372;

    // 0x1813df55c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9460;

    // 0x1813df563: xor rdx, rax
    rdx = t192;

    // 0x1813df566: imul rdx, rax
    rdx = t193;

    // 0x1813df56a: mov rcx, rdx
    rcx = v11387;

    // 0x1813df56d: shr rcx, 0x3c
    rcx = t194;

    // 0x1813df571: mov rsi, rdx
    rsi = v11387;

    // 0x1813df574: shr rsi, 0x20
    rsi = t195;

    // 0x1813df578: shr rsi, cl
    rsi = t196;

    // 0x1813df582: xor rsi, rdx
    rsi = t197;

    // 0x1813df585: imul rsi, rax
    rsi = t198;

    // 0x1813df589: xor rsi, qword ptr [rbp - 0x58]
    rsi = t199;

    // 0x1813df58d: sub rsi, rdi
    rsi = t200;

    // 0x1813df590: sub rsi, rbx
    rsi = v11452;

    // 0x1813df59d: add rdx, rsi
    rdx = t201;

    // 0x1813df5aa: mov r8, qword ptr [rbp - 0x98]
    r8 = v8966;

    // 0x1813df5b1: xor r8, rax
    r8 = v11478;

    // 0x1813df5b8: mov rcx, r8
    rcx = v11489;

    // 0x1813df5bf: mov rsi, r8
    rsi = v11489;

    // 0x1813df5e0: add rax, rdi
    rax = v11288;

    // 0x1813df5e3: mov rcx, rsi
    rcx = v11529;

    // 0x1813df5e9: sub rcx, rbx
    rcx = v11563;

    // 0x1813df5ec: sub rcx, rdx
    rcx = v11571;

    // 0x1813df5fc: mov r15, qword ptr [rbp - 0x88]
    r15 = v10163;

    // 0x1813df607: sub rcx, rdx
    rcx = v11579;

    // 0x1813df61e: add rax, rdx
    rax = v11621;

    // 0x1813df62e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v10112;

    // 0x1813df639: add rcx, rdi
    rcx = v11639;

    // 0x1813df640: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10321;

    // 0x1813df644: sub r13, rsi
    r13 = t202;

    // 0x1813df647: or r14, qword ptr [rbp - 0x30]
    r14 = v11024;

    // 0x1813df64b: imul r13, r14
    r13 = v11674;

    // 0x1813df64f: add rsi, r13
    rsi = t203;

    // 0x1813df652: mov r11, qword ptr [rbp - 0x80]
    r11 = v8968;

    // 0x1813df656: lea rax, [r11 + 0x890]
    rax = t204;

    // 0x1813df65d: mov ecx, eax
    rcx = t205;

    // 0x1813df669: and rax, r8
    rax = t206;

    // 0x1813df670: mov rax, rcx
    rax = v11706;

    // 0x1813df673: or rax, 0x7f
    rax = t207;

    // 0x1813df677: neg rax
    rax = t208;

    // 0x1813df67a: lea rdx, [rcx + rax]
    rdx = t209;

    // 0x1813df67e: add rdx, 0x7f
    rdx = t210;

    // 0x1813df682: lea rax, [rcx + 0x7f]
    rax = t211;

    // 0x1813df68b: seta dil
    rdi = t212;

    // 0x1813df692: sbb edi, 0
    rdi = t213;

    // 0x1813df695: shl rdi, 0x29
    rdi = t214;

    // 0x1813df699: and rdx, r8
    rdx = t215;

    // 0x1813df69c: sub rdx, rsi
    rdx = t216;

    // 0x1813df69f: add rdx, rdi
    rdx = t217;

    // 0x1813df6a6: mov r10, qword ptr [rbp - 0x38]
    r10 = v9996;

    // 0x1813df6b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10130;

    // 0x1813df6bc: sub rdi, rsi
    rdi = t218;

    // 0x1813df6bf: lea rax, [rsi + rdx]
    rax = v11693;

    // 0x1813df6c3: add r13, rdx
    r13 = v11689;

    // 0x1813df6c6: sub rdi, rdx
    rdi = v11847;

    // 0x1813df6c9: neg r13
    r13 = t219;

    // 0x1813df6cc: mov rcx, r13
    rcx = v11873;

    // 0x1813df6d4: add rax, rcx
    rax = v11855;

    // 0x1813df6d7: sub rdi, rcx
    rdi = v11865;

    // 0x1813df6da: sub r13, rcx
    r13 = v11873;

    // 0x1813df6e1: add rax, rdi
    rax = v11887;

    // 0x1813df6e4: sub r13, rdi
    r13 = v11903;

    // 0x1813df6eb: add r13, rax
    r13 = v11915;

    // 0x1813df6f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v11359;

    // 0x1813df6fc: mov rax, r8
    rax = v11945;

    // 0x1813df711: lea rcx, [r8 + r15]
    rcx = v11943;

    // 0x1813df715: mov rdx, rcx
    rdx = v11978;

    // 0x1813df718: sub rcx, rdi
    rcx = v11978;

    // 0x1813df746: add rbx, r11
    rbx = t220;

    // 0x1813df749: add rbx, rax
    rbx = t221;

    // 0x1813df750: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9460;

    // 0x1813df757: sub rbx, rsi
    rbx = t222;

    // 0x1813df75a: imul rbx, r14
    rbx = v12057;

    // 0x1813df75e: add rsi, rbx
    rsi = t223;

    // 0x1813df761: mov rdi, r8
    rdi = v11945;

    // 0x1813df784: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10388;

    // 0x1813df792: mov r15, qword ptr [rbp - 0xe0]
    r15 = v10764;

    // 0x1813df7ac: mov rax, rdi
    rax = v12180;

    // 0x1813df7af: sub rax, rsi
    rax = t224;

    // 0x1813df7b2: mov r8, qword ptr [rbp - 0x18]
    r8 = v11326;

    // 0x1813df7ba: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10362;

    // 0x1813df7c1: sub rcx, rsi
    rcx = t225;

    // 0x1813df7c4: lea rdx, [rsi + rax]
    rdx = v12069;

    // 0x1813df7c8: add rbx, rax
    rbx = v12065;

    // 0x1813df7cb: sub rcx, rax
    rcx = v12205;

    // 0x1813df7ce: neg rbx
    rbx = t226;

    // 0x1813df7d1: mov rax, rbx
    rax = v12231;

    // 0x1813df7d9: add rdx, rax
    rdx = v12213;

    // 0x1813df7dc: sub rcx, rax
    rcx = v12223;

    // 0x1813df7df: sub rbx, rax
    rbx = v12231;

    // 0x1813df7e2: mov r11, qword ptr [rbp - 0x88]
    r11 = v10163;

    // 0x1813df7ed: add rdx, rcx
    rdx = v12245;

    // 0x1813df7f0: sub rbx, rcx
    rbx = v12261;

    // 0x1813df7f3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v10112;

    // 0x1813df7fe: add rbx, rdx
    rbx = v12275;

    // 0x1813df80f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10334;

    // 0x1813df816: sub rax, rsi
    rax = t227;

    // 0x1813df823: add rdx, rax
    rdx = t228;

    // 0x1813df826: imul rdx, r14
    rdx = v12326;

    // 0x1813df82e: mov rax, qword ptr [rbp - 0x58]
    rax = v11710;

    // 0x1813df839: adc r12d, 0
    r12 = t229;

    // 0x1813df83d: shl r12, 0x29
    r12 = t230;

    // 0x1813df841: or r12, rax
    r12 = t231;

    // 0x1813df847: shr r12, cl
    r12 = t232;

    // 0x1813df84a: mov rax, rsi
    rax = v12314;

    // 0x1813df84d: add rax, rdx
    rax = t233;

    // 0x1813df850: sub r12, rax
    r12 = t234;

    // 0x1813df857: add rdx, r12
    rdx = v12334;

    // 0x1813df85a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10145;

    // 0x1813df861: sub rcx, rax
    rcx = t235;

    // 0x1813df864: sub rcx, r12
    rcx = v12420;

    // 0x1813df867: add r12, rax
    r12 = v12390;

    // 0x1813df86a: neg rdx
    rdx = t236;

    // 0x1813df86d: mov rax, rdx
    rax = v12444;

    // 0x1813df870: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11416;

    // 0x1813df878: sub rcx, rax
    rcx = v12428;

    // 0x1813df87b: sub rdx, rax
    rdx = v12444;

    // 0x1813df87e: add r12, rax
    r12 = v12436;

    // 0x1813df885: mov r9, r11
    r9 = v12269;

    // 0x1813df888: sub rdx, rcx
    rdx = v12468;

    // 0x1813df88b: add r12, rcx
    r12 = v12476;

    // 0x1813df892: add r12, rdx
    r12 = v12498;

    // 0x1813df895: mov rcx, rsi
    rcx = v12454;

    // 0x1813df898: or rcx, r8
    rcx = v12197;

    // 0x1813df89b: mov rdx, rcx
    rdx = v12520;

    // 0x1813df89e: mov rax, qword ptr [rbp - 0x108]
    rax = v10349;

    // 0x1813df8b7: add r8, rax
    r8 = v12529;

    // 0x1813df8ba: mov r15, qword ptr [rbp - 0x98]
    r15 = v8966;

    // 0x1813df8c1: mov r11, r15
    r11 = v12549;

    // 0x1813df8c4: sub r11, rax
    r11 = t237;

    // 0x1813df8d5: add r11, rax
    r11 = v12553;

    // 0x1813df8dc: add r8, r11
    r8 = v12541;

    // 0x1813df8df: sub rax, r11
    rax = v12563;

    // 0x1813df8e6: mov r9, r10
    r9 = v12291;

    // 0x1813df8e9: add rax, r8
    rax = v12579;

    // 0x1813df8ec: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10362;

    // 0x1813df8f3: sub rdx, qword ptr [rbp - 0x80]
    rdx = t238;

    // 0x1813df8f7: sub rdx, qword ptr [rbp - 0x40]
    rdx = t239;

    // 0x1813df8fb: mov rsi, rdx
    rsi = v12619;

    // 0x1813df908: add rdx, rsi
    rdx = t240;

    // 0x1813df90b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11145;

    // 0x1813df916: mov r8b, byte ptr [rbp - 1]
    r8 = t241;

    // 0x1813df91a: mov r10, qword ptr [rbp - 0x70]
    r10 = v11956;

    // 0x1813df925: mov r11, qword ptr [rbp - 0x118]
    r11 = v8443;

    // 0x1813df92c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11653;

    // 0x1813df949: mov r12, r11
    r12 = v12666;

    // 0x1813df94c: setne al
    rax = t242;

    // 0x1813df94f: or al, r8b
    rax = t242;

    // 0x1813df952: and al, r10b
    rax = t243;

    // 0x1813df955: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10178;

    // 0x1813df95c: or rcx, rsi
    rcx = v12743;

    // 0x1813df962: or rcx, rax
    rcx = v12752;

    // 0x1813df969: add rdx, qword ptr [rbp - 0x60]
    rdx = v12036;

    // 0x1813df982: mov rbx, qword ptr [rbp - 0x120]
    rbx = v10375;

    // 0x1813df989: imul r8, rbx
    r8 = t244;

    // 0x1813df98d: mov r11, qword ptr [rbp - 0x90]
    r11 = v9502;

    // 0x1813df994: or r14, r11
    r14 = v11682;

    // 0x1813df997: imul r14, rbx
    r14 = v12788;

    // 0x1813df9a5: mov rdx, r14
    rdx = v12803;

    // 0x1813df9a8: imul rdx, r10
    rdx = t245;

    // 0x1813df9ac: add rdx, r8
    rdx = t246;

    // 0x1813df9af: imul r14, rax
    r14 = t247;

    // 0x1813df9b7: imul rax, rbx
    rax = t248;

    // 0x1813df9bb: add rax, r14
    rax = t249;

    // 0x1813df9be: add rax, rdi
    rax = t250;

    // 0x1813df9cb: imul rdi, rbx
    rdi = t251;

    // 0x1813df9cf: imul rbx, r10
    rbx = t252;

    // 0x1813df9d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v11326;

    // 0x1813df9db: sub r14, rax
    r14 = v12823;

    // 0x1813df9de: add rdi, r14
    rdi = t253;

    // 0x1813df9e1: add rbx, r14
    rbx = t254;

    // 0x1813df9e4: mov r10, qword ptr [rbp - 0x10]
    r10 = v11416;

    // 0x1813df9ec: sub rbx, rdi
    rbx = v12881;

    // 0x1813df9f3: add rax, rdx
    rax = v12815;

    // 0x1813df9f6: add rax, rdi
    rax = v12907;

    // 0x1813df9f9: add rax, rbx
    rax = v12915;

    // 0x1813dfa04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11359;

    // 0x1813dfa08: sub r15, rdx
    r15 = v12549;

    // 0x1813dfa0f: add r15, rdx
    r15 = v12942;

    // 0x1813dfa1a: mov rax, qword ptr [rbp - 0x130]
    rax = v10268;

    // 0x1813dfa33: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10308;

    // 0x1813dfa41: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11169;

    // 0x1813dfa4c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11529;

    // 0x1813dfa53: sub rdx, rax
    rdx = v13016;

    // 0x1813dfa6d: add rdx, rax
    rdx = v13042;

    // 0x1813dfa70: mov rbx, r9
    rbx = v12599;

    // 0x1813dfa77: add rdx, rcx
    rdx = v13044;

    // 0x1813dfaaf: add rax, rcx
    rax = v13104;

    // 0x1813dfab2: imul rax, qword ptr [rbp - 0x30]
    rax = v13106;

    // 0x1813dfacb: sub rcx, rdx
    rcx = v13118;

    // 0x1813dfadf: sub rcx, rsi
    rcx = v13140;

    // 0x1813dfaf3: sub rcx, rdi
    rcx = v13162;

    // 0x1813dfb0b: sub rcx, r8
    rcx = v13184;

    // 0x1813dfb26: add rax, rdx
    rax = v13228;

    // 0x1813dfb29: add rax, rsi
    rax = v13236;

    // 0x1813dfb2c: add rax, rdi
    rax = v13244;

    // 0x1813dfb2f: add rax, r8
    rax = v13252;

    // 0x1813dfb32: add rax, r9
    rax = v13260;

    // 0x1813dfb4d: pop rbp
    rbp = v8939;

    // 0x180399e8b: mov rsp, r12
    rsp = v12725;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11935;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12297;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12510;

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
    r9 = v12601;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12765;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12923;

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
    rax = v12956;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12975;

    // 0x180399e9b: call qword ptr [rax + 0x168]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee7f = t262;
    *(uint8_t*)0x7fff001fee7e = t263;
    *(uint8_t*)0x7fff001fee7d = t264;
    *(uint8_t*)0x7fff001fee7c = t265;
    *(uint8_t*)0x7fff001fee7b = t266;
    *(uint8_t*)0x7fff001fee7a = t267;
    *(uint8_t*)0x7fff001fee79 = t268;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001feebf = t276;
    *(uint8_t*)0x7fff001feebe = t277;
    *(uint8_t*)0x7fff001feebd = t278;
    *(uint8_t*)0x7fff001feebc = t279;
    *(uint8_t*)0x7fff001feebb = t280;
    *(uint8_t*)0x7fff001feeba = t281;
    *(uint8_t*)0x7fff001feeb9 = t282;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t283;
    *(uint8_t*)0x7fff001feec6 = t284;
    *(uint8_t*)0x7fff001feec5 = t285;
    *(uint8_t*)0x7fff001feec4 = t286;
    *(uint8_t*)0x7fff001feec3 = t287;
    *(uint8_t*)0x7fff001feec2 = t288;
    *(uint8_t*)0x7fff001feec1 = t289;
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
    *(uint8_t*)0x7fff001feee7 = t290;
    *(uint8_t*)0x7fff001feee6 = t291;
    *(uint8_t*)0x7fff001feee5 = t292;
    *(uint8_t*)0x7fff001feee4 = t293;
    *(uint8_t*)0x7fff001feee3 = t294;
    *(uint8_t*)0x7fff001feee2 = t295;
    *(uint8_t*)0x7fff001feee1 = t296;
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
    *(uint8_t*)0x7fff001feeff = t297;
    *(uint8_t*)0x7fff001feefe = t298;
    *(uint8_t*)0x7fff001feefd = t299;
    *(uint8_t*)0x7fff001feefc = t300;
    *(uint8_t*)0x7fff001feefb = t301;
    *(uint8_t*)0x7fff001feefa = t302;
    *(uint8_t*)0x7fff001feef9 = t303;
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
    *(uint8_t*)0x7fff001fef0f = t304;
    *(uint8_t*)0x7fff001fef0e = t305;
    *(uint8_t*)0x7fff001fef0d = t306;
    *(uint8_t*)0x7fff001fef0c = t307;
    *(uint8_t*)0x7fff001fef0b = t308;
    *(uint8_t*)0x7fff001fef0a = t309;
    *(uint8_t*)0x7fff001fef09 = t310;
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
    *(uint8_t*)0x7fff001fef37 = t311;
    *(uint8_t*)0x7fff001fef36 = t312;
    *(uint8_t*)0x7fff001fef35 = t313;
    *(uint8_t*)0x7fff001fef34 = t314;
    *(uint8_t*)0x7fff001fef33 = t315;
    *(uint8_t*)0x7fff001fef32 = t316;
    *(uint8_t*)0x7fff001fef31 = t317;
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
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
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
    *(uint8_t*)0x7fff001fef7f = t325;
    *(uint8_t*)0x7fff001fef7e = t326;
    *(uint8_t*)0x7fff001fef7d = t327;
    *(uint8_t*)0x7fff001fef7c = t328;
    *(uint8_t*)0x7fff001fef7b = t329;
    *(uint8_t*)0x7fff001fef7a = t330;
    *(uint8_t*)0x7fff001fef79 = t331;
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
    *(uint8_t*)0x7fff001fefbf = t332;
    *(uint8_t*)0x7fff001fefbe = t333;
    *(uint8_t*)0x7fff001fefbd = t334;
    *(uint8_t*)0x7fff001fefbc = t335;
    *(uint8_t*)0x7fff001fefbb = t336;
    *(uint8_t*)0x7fff001fefba = t337;
    *(uint8_t*)0x7fff001fefb9 = t338;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4c08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811898d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811898e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e73874: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e73887: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180e738b2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t339;
    *(uint8_t*)0x7fff001fee06 = t340;
    *(uint8_t*)0x7fff001fee05 = t341;
    *(uint8_t*)0x7fff001fee04 = t342;
    *(uint8_t*)0x7fff001fee03 = t343;
    *(uint8_t*)0x7fff001fee02 = t344;
    *(uint8_t*)0x7fff001fee01 = t345;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x180e7392d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e73933: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2977;

    // 0x180e7394f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x180e73975: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x180e73988: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7398e: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3100;

    // 0x180e7399c: mov dword ptr [rbp - 0x90], r9d
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x180e739e1: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e739e7: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3206;

    // 0x180e739f6: mov dword ptr [rbp - 0x8c], ebx
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x180e73a01: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3232;

    // 0x180e73a1d: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x526954cdc2b739e0;

    // 0x180e73a26: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3275;

    // 0x180e73a36: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xadef5c2ad0b5a67c;

    // 0x180e73a3c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3307;

    // 0x180e73a4c: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xadef5c2ad0b5a67b;

    // 0x180e73a58: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3339;

    // 0x180e73a66: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t346;
    *(uint8_t*)0x7fff001fedd6 = t347;
    *(uint8_t*)0x7fff001fedd5 = t348;
    *(uint8_t*)0x7fff001fedd4 = t349;
    *(uint8_t*)0x7fff001fedd3 = t350;
    *(uint8_t*)0x7fff001fedd2 = t351;
    *(uint8_t*)0x7fff001fedd1 = t352;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180e73a90: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xba;
    *(uint8_t*)0x7fff001fecde = 0x9f;
    *(uint8_t*)0x7fff001fecdd = 0x4;
    *(uint8_t*)0x7fff001fecdc = 0xe;
    *(uint8_t*)0x7fff001fecdb = 0x1;
    *(uint8_t*)0x7fff001fecda = 0x35;
    *(uint8_t*)0x7fff001fecd9 = 0xd1;
    *(uint64_t*)0x7fff001fecd8 = v3428;

    // 0x180e73aa6: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xa1;
    *(uint8_t*)0x7fff001fecf6 = 0x4b;
    *(uint8_t*)0x7fff001fecf5 = 0x8e;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xba;
    *(uint8_t*)0x7fff001fecf2 = 0x68;
    *(uint8_t*)0x7fff001fecf1 = 0xbf;
    *(uint64_t*)0x7fff001fecf0 = v3455;

    // 0x180e73ab4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3474;

    // 0x180e73b06: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180e73b5d: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3544;

    // 0x180e73bae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe55421b22ca5dd85;

    // 0x180e73bbc: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3790;

    // 0x180e73be7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3822;

    // 0x180e73bf1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3841;

    // 0x180e73bfc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t353;
    *(uint8_t*)0x7fff001fedfe = t354;
    *(uint8_t*)0x7fff001fedfd = t355;
    *(uint8_t*)0x7fff001fedfc = t356;
    *(uint8_t*)0x7fff001fedfb = t357;
    *(uint8_t*)0x7fff001fedfa = t358;
    *(uint8_t*)0x7fff001fedf9 = t359;
    *(uint64_t*)0x7fff001fedf8 = v3854;

    // 0x180e73c04: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v3867;

    // 0x180e73c12: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t367;
    *(uint8_t*)0x7fff001fed9e = t368;
    *(uint8_t*)0x7fff001fed9d = t369;
    *(uint8_t*)0x7fff001fed9c = t370;
    *(uint8_t*)0x7fff001fed9b = t371;
    *(uint8_t*)0x7fff001fed9a = t372;
    *(uint8_t*)0x7fff001fed99 = t373;
    *(uint64_t*)0x7fff001fed98 = v3880;

    // 0x180e73c20: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t374;
    *(uint8_t*)0x7fff001fed1e = t375;
    *(uint8_t*)0x7fff001fed1d = t376;
    *(uint8_t*)0x7fff001fed1c = t377;
    *(uint8_t*)0x7fff001fed1b = t378;
    *(uint8_t*)0x7fff001fed1a = t379;
    *(uint8_t*)0x7fff001fed19 = t380;
    *(uint64_t*)0x7fff001fed18 = v3893;

    // 0x180e73c2e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t381;
    *(uint8_t*)0x7fff001fed26 = t382;
    *(uint8_t*)0x7fff001fed25 = t383;
    *(uint8_t*)0x7fff001fed24 = t384;
    *(uint8_t*)0x7fff001fed23 = t385;
    *(uint8_t*)0x7fff001fed22 = t386;
    *(uint8_t*)0x7fff001fed21 = t387;
    *(uint64_t*)0x7fff001fed20 = v3906;

    // 0x180e73c3c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3919;

    // 0x180e73c4a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3932;

    // 0x180e73c5b: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint128_t*)0x7fff001fed70 = 0xa14b8ea9ba68bf62;

    // 0x180e73cbd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4060;

    // 0x180e73ccb: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fed70 = v4060;

    // 0x180e73cef: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t388;
    *(uint8_t*)0x7fff001fee0e = t389;
    *(uint8_t*)0x7fff001fee0d = t390;
    *(uint8_t*)0x7fff001fee0c = t391;
    *(uint8_t*)0x7fff001fee0b = t392;
    *(uint8_t*)0x7fff001fee0a = t393;
    *(uint8_t*)0x7fff001fee09 = t394;
    *(uint64_t*)0x7fff001fee08 = v4107;

    // 0x180e73d99: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4297;

    // 0x180e73dcc: mov dword ptr [r13 + r14], r11d
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint32_t*)0x20 = 0x0;

    // 0x180e73e28: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4470;

    // 0x180e73e4d: mov qword ptr [r9 + rbx], r11
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v4470;

    // 0x180e73e9a: mov dword ptr [r11 + rbx], edx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x180e73fac: setne byte ptr [rdx + rax]
    *(uint8_t*)0x34 = 0x0;

    // 0x180e74047: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4049;

    // 0x180e74052: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5075;

    // 0x180e7412d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x180e74138: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5348;

    // 0x180e74182: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5435;

    // 0x180e7419d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5459;

    // 0x180e7425f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5700;

    // 0x180e74276: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x79a5548724788a3a;

    // 0x180e7427f: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180e742c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16a60b2473e43eb5;

    // 0x180e742c9: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5827;

    // 0x180e74314: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x98e88f029477adf5;

    // 0x180e74322: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5935;

    // 0x180e7432f: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180e743db: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6156;

    // 0x180e743f3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf8fc81bc2f98278;

    // 0x180e74436: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x43c27280df34bc70;

    // 0x180e7447a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4d113b0cfffb146d;

    // 0x180e7448e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6367;

    // 0x180e744f8: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v6517;

    // 0x180e7455f: and ecx, r11d
    *(bytes<0>*)<sym> = t395;

    // 0x180e745ee: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6806;

    // 0x180e74602: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6802;

    // 0x180e74627: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t400;
    *(uint8_t*)0x7fff001fed5a = t401;
    *(uint8_t*)0x7fff001fed59 = t402;
    *(uint64_t*)0x7fff001fed58 = v6896;

    // 0x180e74674: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6976;

    // 0x180e746c7: cmp rdx, rbx
    *(bytes<0>*)<sym> = v7045;

    // 0x180e746d1: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74736: lea r8d, [rcx + r9]
    *(bytes<0>*)<sym> = t403;

    // 0x180e7473a: and r8d, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x180e74753: cmp r10d, r8d
    *(bytes<0>*)<sym> = t405;

    // 0x180e7475a: lea ebx, [r14 + r12]
    *(bytes<0>*)<sym> = t406;

    // 0x180e7475e: add eax, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x180e74769: and edx, r15d
    *(bytes<0>*)<sym> = t408;

    // 0x180e74777: add ecx, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x180e7477c: cmp esi, edx
    *(bytes<0>*)<sym> = t410;

    // 0x180e74783: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t411;

    // 0x180e7478c: and edx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x180e7478f: or edx, eax
    *(bytes<0>*)<sym> = t413;

    // 0x180e74791: add edx, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x180e747b2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t415;
    *(uint8_t*)0x7fff001fedf6 = t416;
    *(uint8_t*)0x7fff001fedf5 = t417;
    *(uint8_t*)0x7fff001fedf4 = t418;
    *(uint8_t*)0x7fff001fedf3 = t419;
    *(uint8_t*)0x7fff001fedf2 = t420;
    *(uint8_t*)0x7fff001fedf1 = t421;
    *(uint64_t*)0x7fff001fedf0 = v7456;

    // 0x180e74832: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x180e74835: and edi, r15d
    *(bytes<0>*)<sym> = t423;

    // 0x180e74847: cmp esi, edi
    *(bytes<0>*)<sym> = t424;

    // 0x180e7484c: add r12d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x180e7484f: add r11d, r12d
    *(bytes<0>*)<sym> = t426;

    // 0x180e74860: add eax, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x180e74863: and esi, r15d
    *(bytes<0>*)<sym> = t428;

    // 0x180e74869: cmp ebx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x180e74871: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t430;

    // 0x180e7487c: and esi, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x180e7487e: or esi, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x180e74881: add esi, eax
    *(bytes<0>*)<sym> = t433;

    // 0x180e748af: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t434;
    *(uint8_t*)0x7fff001fee06 = t435;
    *(uint8_t*)0x7fff001fee05 = t436;
    *(uint8_t*)0x7fff001fee04 = t437;
    *(uint8_t*)0x7fff001fee03 = t438;
    *(uint8_t*)0x7fff001fee02 = t439;
    *(uint8_t*)0x7fff001fee01 = t440;
    *(uint64_t*)0x7fff001fee00 = v7853;

    // 0x180e74979: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74981: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfe324d66;

    // 0x180e749a2: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e749b8: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xfcdd3add;

    // 0x180e749c5: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0xdd3add;

    // 0x180e74a72: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v8445;

    // 0x180e74a7d: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t441;
    *(uint8_t*)0x7fff001fee7e = t442;
    *(uint8_t*)0x7fff001fee7d = t443;
    *(uint8_t*)0x7fff001fee7c = t444;
    *(uint8_t*)0x7fff001fee7b = t445;
    *(uint8_t*)0x7fff001fee7a = t446;
    *(uint8_t*)0x7fff001fee79 = t447;
    *(uint64_t*)0x7fff001fee78 = v8458;

    // 0x180e74a86: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t448;
    *(uint8_t*)0x7fff001feebe = t449;
    *(uint8_t*)0x7fff001feebd = t450;
    *(uint8_t*)0x7fff001feebc = t451;
    *(uint8_t*)0x7fff001feebb = t452;
    *(uint8_t*)0x7fff001feeba = t453;
    *(uint8_t*)0x7fff001feeb9 = t454;
    *(uint64_t*)0x7fff001feeb8 = v8471;

    // 0x180e74a8f: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t455;
    *(uint8_t*)0x7fff001feec6 = t456;
    *(uint8_t*)0x7fff001feec5 = t457;
    *(uint8_t*)0x7fff001feec4 = t458;
    *(uint8_t*)0x7fff001feec3 = t459;
    *(uint8_t*)0x7fff001feec2 = t460;
    *(uint8_t*)0x7fff001feec1 = t461;
    *(uint64_t*)0x7fff001feec0 = v8484;

    // 0x180e74a97: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v7929;

    // 0x180e74a9f: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v7991;

    // 0x180e74aa7: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8343;

    // 0x180e74b0b: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8635;

    // 0x180e74b13: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8643;

    // 0x180e74b44: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8693;

    // 0x180e74b59: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8714;

    // 0x1813ded37: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v8939;

    // 0x1813ded71: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x948319218cb30903;

    // 0x1813ded84: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x948319218cb30904;

    // 0x1813ded8a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9012;

    // 0x1813ded9a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2ad1013710665b10;

    // 0x1813deda1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9042;

    // 0x1813dedaf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2ad1013710665b0f;

    // 0x1813dedb5: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813dedc4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t483;
    *(uint8_t*)0x7fff001fedb6 = t484;
    *(uint8_t*)0x7fff001fedb5 = t485;
    *(uint8_t*)0x7fff001fedb4 = t486;
    *(uint8_t*)0x7fff001fedb3 = t487;
    *(uint8_t*)0x7fff001fedb2 = t488;
    *(uint8_t*)0x7fff001fedb1 = t489;
    *(uint64_t*)0x7fff001fedb0 = v8968;

    // 0x1813dedf1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80669f5e2e2c045c;

    // 0x1813dedf7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9156;

    // 0x1813dee92: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9216;

    // 0x1813deee6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x369b4cdaf244192d;

    // 0x1813def1c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9502;

    // 0x1813def66: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v9591;

    // 0x1813def77: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t497;
    *(uint8_t*)0x7fff001fed86 = t498;
    *(uint8_t*)0x7fff001fed85 = t499;
    *(uint8_t*)0x7fff001fed84 = t500;
    *(uint8_t*)0x7fff001fed83 = t501;
    *(uint8_t*)0x7fff001fed82 = t502;
    *(uint8_t*)0x7fff001fed81 = t503;
    *(uint64_t*)0x7fff001fed80 = v9460;

    // 0x1813defa0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v9527;

    // 0x1813defd6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t511;
    *(uint8_t*)0x7fff001fee1e = t512;
    *(uint8_t*)0x7fff001fee1d = t513;
    *(uint8_t*)0x7fff001fee1c = t514;
    *(uint8_t*)0x7fff001fee1b = t515;
    *(uint8_t*)0x7fff001fee1a = t516;
    *(uint8_t*)0x7fff001fee19 = t517;
    *(uint64_t*)0x7fff001fee18 = v9731;

    // 0x1813df019: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t518;
    *(uint8_t*)0x7fff001fed66 = t519;
    *(uint8_t*)0x7fff001fed65 = t520;
    *(uint8_t*)0x7fff001fed64 = t521;
    *(uint8_t*)0x7fff001fed63 = t522;
    *(uint8_t*)0x7fff001fed62 = t523;
    *(uint8_t*)0x7fff001fed61 = t524;
    *(uint64_t*)0x7fff001fed60 = v9811;

    // 0x1813df063: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8966;

    // 0x1813df099: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9836;

    // 0x1813df102: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaec38659a1213266;

    // 0x1813df114: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10112;

    // 0x1813df123: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10130;

    // 0x1813df132: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t525;
    *(uint8_t*)0x7fff001fed26 = t526;
    *(uint8_t*)0x7fff001fed25 = t527;
    *(uint8_t*)0x7fff001fed24 = t528;
    *(uint8_t*)0x7fff001fed23 = t529;
    *(uint8_t*)0x7fff001fed22 = t530;
    *(uint8_t*)0x7fff001fed21 = t531;
    *(uint64_t*)0x7fff001fed20 = v10145;

    // 0x1813df13c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10163;

    // 0x1813df14c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10178;

    // 0x1813df16c: movzx ecx, dl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x1813df196: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10268;

    // 0x1813df1b4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v10289;

    // 0x1813df1bf: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x64;
    *(uint8_t*)0x7fff001fed76 = 0xbc;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0xac;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0xdb;
    *(uint64_t*)0x7fff001fed70 = v10308;

    // 0x1813df1cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v10321;

    // 0x1813df1d7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t541;
    *(uint8_t*)0x7fff001fed36 = t542;
    *(uint8_t*)0x7fff001fed35 = t543;
    *(uint8_t*)0x7fff001fed34 = t544;
    *(uint8_t*)0x7fff001fed33 = t545;
    *(uint8_t*)0x7fff001fed32 = t546;
    *(uint8_t*)0x7fff001fed31 = t547;
    *(uint64_t*)0x7fff001fed30 = v10334;

    // 0x1813df1ee: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v10349;

    // 0x1813df1fd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t555;
    *(uint8_t*)0x7fff001fed7e = t556;
    *(uint8_t*)0x7fff001fed7d = t557;
    *(uint8_t*)0x7fff001fed7c = t558;
    *(uint8_t*)0x7fff001fed7b = t559;
    *(uint8_t*)0x7fff001fed7a = t560;
    *(uint8_t*)0x7fff001fed79 = t561;
    *(uint64_t*)0x7fff001fed78 = v10362;

    // 0x1813df20c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t562;
    *(uint8_t*)0x7fff001fed16 = t563;
    *(uint8_t*)0x7fff001fed15 = t564;
    *(uint8_t*)0x7fff001fed14 = t565;
    *(uint8_t*)0x7fff001fed13 = t566;
    *(uint8_t*)0x7fff001fed12 = t567;
    *(uint8_t*)0x7fff001fed11 = t568;
    *(uint64_t*)0x7fff001fed10 = v10375;

    // 0x1813df21b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t569;
    *(uint8_t*)0x7fff001fed46 = t570;
    *(uint8_t*)0x7fff001fed45 = t571;
    *(uint8_t*)0x7fff001fed44 = t572;
    *(uint8_t*)0x7fff001fed43 = t573;
    *(uint8_t*)0x7fff001fed42 = t574;
    *(uint8_t*)0x7fff001fed41 = t575;
    *(uint64_t*)0x7fff001fed40 = v10388;

    // 0x1813df22c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v8443;

    // 0x1813df24e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t576;
    *(uint8_t*)0x7fff001fed3e = t577;
    *(uint8_t*)0x7fff001fed3d = t578;
    *(uint8_t*)0x7fff001fed3c = t579;
    *(uint8_t*)0x7fff001fed3b = t580;
    *(uint8_t*)0x7fff001fed3a = t581;
    *(uint8_t*)0x7fff001fed39 = t582;
    *(uint64_t*)0x7fff001fed38 = v10422;

    // 0x1813df268: cmp rdx, rax
    *(bytes<0>*)<sym> = t583;

    // 0x1813df26b: mov r14d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x1813df26e: adc r14d, 0
    *(bytes<0>*)<sym> = t585;

    // 0x1813df292: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v10519;

    // 0x1813df299: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x72;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0xc3;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x6;
    *(uint8_t*)0x7fff001fedfa = 0x4f;
    *(uint8_t*)0x7fff001fedf9 = 0xa7;
    *(uint64_t*)0x7fff001fedf8 = v9996;

    // 0x1813df2c6: cmp rdx, r8
    *(bytes<0>*)<sym> = t593;

    // 0x1813df2c9: mov r15d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x1813df2cc: adc r15d, 0
    *(bytes<0>*)<sym> = t594;

    // 0x1813df312: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10691;

    // 0x1813df351: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10764;

    // 0x1813df400: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe5;
    *(uint8_t*)0x7fff001fed4e = 0x62;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xf7;
    *(uint8_t*)0x7fff001fed4b = 0x2b;
    *(uint8_t*)0x7fff001fed4a = 0xa8;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v10958;

    // 0x1813df41e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0x33;
    *(uint8_t*)0x7fff001fedcd = 0xe4;
    *(uint8_t*)0x7fff001fedcc = 0xb4;
    *(uint8_t*)0x7fff001fedcb = 0xa9;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x6c;
    *(uint64_t*)0x7fff001fedc8 = v10998;

    // 0x1813df434: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11024;

    // 0x1813df47c: mov dword ptr [rcx + r14], r9d
    *(uint32_t*)0x7fff001fed90 = 0x6aa55499;

    // 0x1813df49d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0xab;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0x12;
    *(uint8_t*)0x7fff001fede1 = 0x2;
    *(uint64_t*)0x7fff001fede0 = v11145;

    // 0x1813df4e0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x9;
    *(uint8_t*)0x7fff001fedbe = 0x52;
    *(uint8_t*)0x7fff001fedbd = 0x77;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0x13;
    *(uint8_t*)0x7fff001fedba = 0x2;
    *(uint8_t*)0x7fff001fedb9 = 0xc1;
    *(uint64_t*)0x7fff001fedb8 = v11227;

    // 0x1813df4fe: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11169;

    // 0x1813df530: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11326;

    // 0x1813df548: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11359;

    // 0x1813df57e: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11416;

    // 0x1813df5d4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x8;
    *(uint8_t*)0x7fff001fedee = 0xe4;
    *(uint8_t*)0x7fff001feded = 0x48;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0xf8;
    *(uint8_t*)0x7fff001fedea = 0x40;
    *(uint8_t*)0x7fff001fede9 = 0xd1;
    *(uint64_t*)0x7fff001fede8 = v11529;

    // 0x1813df63c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x73;
    *(uint8_t*)0x7fff001fee0e = 0x28;
    *(uint8_t*)0x7fff001fee0d = 0x87;
    *(uint8_t*)0x7fff001fee0c = 0x2b;
    *(uint8_t*)0x7fff001fee0b = 0x6b;
    *(uint8_t*)0x7fff001fee0a = 0x3;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v11653;

    // 0x1813df65d: mov ecx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1813df66c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t596;
    *(uint8_t*)0x7fff001fedde = t597;
    *(uint8_t*)0x7fff001feddd = t598;
    *(uint8_t*)0x7fff001feddc = t599;
    *(uint8_t*)0x7fff001feddb = t600;
    *(uint8_t*)0x7fff001fedda = t601;
    *(uint8_t*)0x7fff001fedd9 = t602;
    *(uint64_t*)0x7fff001fedd8 = v11710;

    // 0x1813df688: cmp rcx, rax
    *(bytes<0>*)<sym> = t603;

    // 0x1813df68f: cmp rax, rdx
    *(bytes<0>*)<sym> = t604;

    // 0x1813df692: sbb edi, 0
    *(bytes<0>*)<sym> = t605;

    // 0x1813df706: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11956;

    // 0x1813df738: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x6c;
    *(uint8_t*)0x7fff001fedf6 = 0x9c;
    *(uint8_t*)0x7fff001fedf5 = 0x44;
    *(uint8_t*)0x7fff001fedf4 = 0x96;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0xd7;
    *(uint8_t*)0x7fff001fedf1 = 0x1f;
    *(uint64_t*)0x7fff001fedf0 = v12008;

    // 0x1813df74c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t606;
    *(uint8_t*)0x7fff001fedd6 = t607;
    *(uint8_t*)0x7fff001fedd5 = t608;
    *(uint8_t*)0x7fff001fedd4 = t609;
    *(uint8_t*)0x7fff001fedd3 = t610;
    *(uint8_t*)0x7fff001fedd2 = t611;
    *(uint8_t*)0x7fff001fedd1 = t612;
    *(uint64_t*)0x7fff001fedd0 = v12036;

    // 0x1813df775: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813df77e: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813df799: mov qword ptr [r15 + r11], rdx
    *(uint8_t*)0x7fff001fed97 = t613;
    *(uint8_t*)0x7fff001fed96 = t614;
    *(uint8_t*)0x7fff001fed95 = t615;
    *(uint8_t*)0x7fff001fed94 = t616;
    *(uint8_t*)0x7fff001fed93 = t617;
    *(uint8_t*)0x7fff001fed92 = t618;
    *(uint8_t*)0x7fff001fed91 = t619;
    *(uint64_t*)0x7fff001fed90 = v12140;

    // 0x1813df832: cmp rax, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t620;

    // 0x1813df839: adc r12d, 0
    *(bytes<0>*)<sym> = t621;

    // 0x1813df930: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0x28;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0x2b;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v12668;

    // 0x1813df933: mov qword ptr [r11 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t622;
    *(uint8_t*)0x7fff001fee7e = t623;
    *(uint8_t*)0x7fff001fee7d = t624;
    *(uint8_t*)0x7fff001fee7c = t625;
    *(uint8_t*)0x7fff001fee7b = t626;
    *(uint8_t*)0x7fff001fee7a = t627;
    *(uint8_t*)0x7fff001fee79 = t628;
    *(uint64_t*)0x7fff001fee78 = v11935;

    // 0x1813df937: mov qword ptr [r11 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t629;
    *(uint8_t*)0x7fff001feebe = t630;
    *(uint8_t*)0x7fff001feebd = t631;
    *(uint8_t*)0x7fff001feebc = t632;
    *(uint8_t*)0x7fff001feebb = t633;
    *(uint8_t*)0x7fff001feeba = t634;
    *(uint8_t*)0x7fff001feeb9 = t635;
    *(uint64_t*)0x7fff001feeb8 = v12297;

    // 0x1813df93b: mov qword ptr [r11 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t636;
    *(uint8_t*)0x7fff001feec6 = t637;
    *(uint8_t*)0x7fff001feec5 = t638;
    *(uint8_t*)0x7fff001feec4 = t639;
    *(uint8_t*)0x7fff001feec3 = t640;
    *(uint8_t*)0x7fff001feec2 = t641;
    *(uint8_t*)0x7fff001feec1 = t642;
    *(uint64_t*)0x7fff001feec0 = v12510;

    // 0x1813df942: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t643;
    *(uint8_t*)0x7fff001fef0e = t644;
    *(uint8_t*)0x7fff001fef0d = t645;
    *(uint8_t*)0x7fff001fef0c = t646;
    *(uint8_t*)0x7fff001fef0b = t647;
    *(uint8_t*)0x7fff001fef0a = t648;
    *(uint8_t*)0x7fff001fef09 = t649;
    *(uint64_t*)0x7fff001fef08 = v12601;

    // 0x1813df96d: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t650;
    *(uint8_t*)0x7fff001fef36 = t651;
    *(uint8_t*)0x7fff001fef35 = t652;
    *(uint8_t*)0x7fff001fef34 = t653;
    *(uint8_t*)0x7fff001fef33 = t654;
    *(uint8_t*)0x7fff001fef32 = t655;
    *(uint8_t*)0x7fff001fef31 = t656;
    *(uint64_t*)0x7fff001fef30 = v12765;

    // 0x1813df9fc: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t657;
    *(uint8_t*)0x7fff001fef66 = t658;
    *(uint8_t*)0x7fff001fef65 = t659;
    *(uint8_t*)0x7fff001fef64 = t660;
    *(uint8_t*)0x7fff001fef63 = t661;
    *(uint8_t*)0x7fff001fef62 = t662;
    *(uint8_t*)0x7fff001fef61 = t663;
    *(uint64_t*)0x7fff001fef60 = v12923;

    // 0x1813dfa12: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12956;

    // 0x1813dfa21: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v12975;

    // 0x1813dfa7a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0x60;
    *(uint8_t*)0x7fff001fefdd = 0xc3;
    *(uint8_t*)0x7fff001fefdc = 0x6b;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x9;
    *(uint8_t*)0x7fff001fefd9 = 0xe5;
    *(uint64_t*)0x7fff001fefd8 = v13058;

    // 0x1813dfa8f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xf1;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0x24;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0x8a;
    *(uint8_t*)0x7fff001fefe2 = 0x6f;
    *(uint8_t*)0x7fff001fefe1 = 0x48;
    *(uint64_t*)0x7fff001fefe0 = v13079;

    // 0x180399e8e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x180399e93;

    // 0x180399e9b: call qword ptr [rax + 0x168]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x180399ea1;

    // 0xef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

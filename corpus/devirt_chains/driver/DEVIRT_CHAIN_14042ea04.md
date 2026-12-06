# Devirtualized pseudocode — chain driver_14042ea04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ea04` |
| seed | `0xfe4777d354ef50d0` |
| insns_emulated | `4000` |
| expected_insns | `2160` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d42ff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1933 |
| raw mem_writes | 5702 |
| stmts after lifting | 4159 |
| constant-only writes before fold | 2274 |
| constant-only writes after fold  | 2274 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1455 |
| CSE duplicate RHS avoided | 162 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.63 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d4301
```

## CSE common sub-expressions

```
    t1 = (v5475 >> 0x2)
    t2 = zext<?>(v5484)
    t3 = zext<?>(v5575)
    t4 = zext<?>(v5585)
    t5 = zext<?>(v5593)
    t6 = zext<?>(v5602)
    t7 = zext<?>(v5611)
    t8 = zext<?>(v5614)
    t9 = zext<?>(v5623)
   t10 = zext<?>(v5626)
   t11 = zext<?>(v5634)
   t12 = zext<?>(v5666)
   t13 = zext<?>(v5705)
   t14 = concat(extract<63:16>(v5751), (extract<15:0>(v5666) + zext<?>(v5745)))
   t15 = zext<?>(v5761)
   t16 = zext<?>(v5772)
   t17 = zext<?>(v5780)
   t18 = concat(0x0, (((~(v5808) & ~(v5812)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v5824)
   t20 = concat(extract<63:16>(v5762), ((extract<15:0>(v5666) + zext<?>(v5745)) + zext<?>(v5818)))
   t21 = zext<?>(v5835)
   t22 = zext<?>(v5844)
   t23 = zext<?>(v7390)
   t24 = concat(extract<63:8>(v7406), extract<7:0>(v7390))
   t25 = zext<?>(v7472)
   t26 = concat(extract<63:8>(v7473), 0x0)
   t27 = zext<?>(v7506)
   t28 = concat(extract<63:8>(v7507), (extract<7:0>(v7390) & 0x5))
   t29 = concat(extract<63:8>(v7507), (0x2 * (extract<7:0>(v7390) & 0x5)))
   t30 = concat(extract<63:8>(v7406), (extract<7:0>(v7390) - (0x2 * (extract<7:0>(v7390) & 0x5))))
   t31 = zext<?>(v7698)
   t32 = zext<?>(v7725)
   t33 = zext<?>(v7746)
   t34 = zext<?>(v7763)
   t35 = concat(extract<63:8>(v7764), (extract<7:0>((0xb + v7524)) & 0x1f))
   t36 = concat(extract<63:8>(v7406), ((extract<7:0>(v7390) - (0x2 * (extract<7:0>(v7390) & 0x5))) + 0xa))
   t37 = concat(extract<63:8>(v7406), (((extract<7:0>(v7390) - (0x2 * (extract<7:0>(v7390) & 0x5))) + 0xa) & 0x1f))
   t38 = concat(extract<63:8>(v7747), ((v7794 == 0) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v7747), (((v7794 == 0) ? 0x1 : 0x0) - zext<?>(v7800)))
   t40 = concat(extract<63:8>(v7747), ((((v7794 == 0) ? 0x1 : 0x0) - zext<?>(v7800)) << 0x5))
   t41 = concat(extract<63:8>(v7747), (((((v7794 == 0) ? 0x1 : 0x0) - zext<?>(v7800)) << 0x5) | (extract<7:0>((0xb + v7524)) & 0x1f)))
   t42 = zext<?>(v7847)
   t43 = zext<?>(v7855)
   t44 = zext<?>(v7866)
   t45 = zext<?>(v7877)
   t46 = zext<?>(v7913)
   t47 = concat(0x0, (((~(v8516) & ~(v8520)) == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((~(v8710) & ~(v8714)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v8870)
   t50 = zext<?>(v8873)
   t51 = concat(extract<63:16>(v8890), (extract<15:0>(v8873) + zext<?>(v8902)))
   t52 = zext<?>(v8964)
   t53 = zext<?>(v8989)
   t54 = zext<?>(v8998)
   t55 = zext<?>(v9009)
   t56 = zext<?>(v9025)
   t57 = zext<?>(v9039)
   t58 = concat(extract<63:16>(v8990), extract<15:0>(v8989))
   t59 = zext<?>(v9065)
   t60 = zext<?>(v9074)
   t61 = zext<?>(v9081)
   t62 = zext<?>(v9093)
   t63 = concat(extract<63:16>(v9082), (extract<15:0>(v9081) + zext<?>(v9105)))
   t64 = concat(extract<63:16>(v9129), (extract<15:0>(v8989) + zext<?>(v9123)))
   t65 = zext<?>(v9139)
   t66 = zext<?>(v9148)
   t67 = zext<?>(v9156)
   t68 = zext<?>(v9165)
   t69 = concat(extract<63:8>(v9149), (((((v7794 == 0) ? 0x1 : 0x0) - zext<?>(v7800)) << 0x5) | (extract<7:0>((0xb + v7524)) & 0x1f)))
   t70 = zext<?>(v9176)
   t71 = zext<?>(v9186)
   t72 = zext<?>(v9189)
   t73 = zext<?>(v9197)
   t74 = zext<?>(v9208)
   t75 = zext<?>(v9219)
   t76 = zext<?>(v9227)
   t77 = zext<?>(v9238)
   t78 = zext<?>(v9246)
   t79 = zext<?>(v9254)
   t80 = zext<?>(v9265)
   t81 = zext<?>(v9273)
   t82 = zext<?>(v9283)
   t83 = zext<?>(v9293)
   t84 = zext<?>(v9301)
   t85 = zext<?>(v9312)
   t86 = zext<?>(v9315)
   t87 = zext<?>(v9325)
   t88 = concat(extract<63:16>(v9255), (extract<15:0>(v9254) + zext<?>(v9336)))
   t89 = zext<?>(v9352)
   t90 = concat(extract<63:16>(v9255), ((extract<15:0>(v9254) + zext<?>(v9336)) - zext<?>(v9362)))
   t91 = zext<?>(v9376)
   t92 = zext<?>(v9385)
   t93 = zext<?>(v9394)
   t94 = zext<?>(v9397)
   t95 = zext<?>(v9405)
   t96 = concat(extract<63:16>(v9398), (extract<15:0>(v9397) + zext<?>(v9415)))
   t97 = concat(extract<63:16>(v9255), (((extract<15:0>(v9254) + zext<?>(v9336)) - zext<?>(v9362)) + zext<?>(v9431)))
   t98 = zext<?>(v9445)
   t99 = zext<?>(v9454)
  t100 = zext<?>(v9465)
  t101 = zext<?>(v9473)
  t102 = zext<?>(v9485)
  t103 = zext<?>(v9495)
  t104 = zext<?>(v9503)
  t105 = zext<?>(v9510)
  t106 = zext<?>(v9518)
  t107 = zext<?>(v9526)
  t108 = zext<?>(v9533)
  t109 = zext<?>(v9541)
  t110 = zext<?>(v9546)
  t111 = zext<?>(v9555)
  t112 = zext<?>(v9558)
  t113 = zext<?>(v9567)
  t114 = zext<?>(v9587)
  t115 = zext<?>(v9597)
  t116 = zext<?>(v9607)
  t117 = zext<?>(v9617)
  t118 = zext<?>(v9627)
  t119 = zext<?>(v9637)
  t120 = zext<?>(v9645)
  t121 = zext<?>(v9650)
  t122 = zext<?>(v9658)
  t123 = zext<?>(v9666)
  t124 = zext<?>(v9671)
  t125 = zext<?>(v9679)
  t126 = concat(0x0, (((~(v9696) & ~(v9700)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v9713) & ~(v9717)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v9738)
  t129 = zext<?>(v9747)
  t130 = zext<?>(v9756)
  t131 = zext<?>(v9765)
  t132 = zext<?>(v9774)
  t133 = zext<?>(v9783)
  t134 = zext<?>(v9792)
  t135 = concat(extract<63:16>(v9638), (extract<15:0>(v9637) + zext<?>(v9802)))
  t136 = zext<?>(v9816)
  t137 = zext<?>(v9827)
  t138 = zext<?>(v9832)
  t139 = zext<?>(v9840)
  t140 = zext<?>(v9850)
  t141 = zext<?>(v9858)
  t142 = zext<?>(v9866)
  t143 = zext<?>(v9869)
  t144 = zext<?>(v9880)
  t145 = zext<?>(v9888)
  t146 = zext<?>(v9900)
  t147 = zext<?>(v9910)
  t148 = zext<?>(v9919)
  t149 = zext<?>(v9930)
  t150 = zext<?>(v9941)
  t151 = zext<?>(v9949)
  t152 = zext<?>(v9957)
  t153 = zext<?>(v9967)
  t154 = concat(extract<63:16>(v9889), (extract<15:0>(v9888) + zext<?>(v9977)))
  t155 = concat(extract<63:16>(v9950), ((extract<15:0>(v9949) + extract<15:0>(v9816)) + zext<?>(v9993)))
  t156 = zext<?>(v10020)
  t157 = zext<?>(v10048)
  t158 = zext<?>(v10058)
  t159 = zext<?>(v10068)
  t160 = zext<?>(v10076)
  t161 = zext<?>(v10085)
  t162 = zext<?>(v10093)
  t163 = zext<?>(v10096)
  t164 = zext<?>(v10105)
  t165 = zext<?>(v10113)
  t166 = zext<?>(v10124)
  t167 = zext<?>(v10133)
  t168 = zext<?>(v10141)
  t169 = zext<?>(v10151)
  t170 = zext<?>(v10159)
  t171 = zext<?>(v10168)
  t172 = zext<?>(v10179)
  t173 = zext<?>(v10190)
  t174 = concat(extract<63:16>(v10114), ((extract<15:0>(v10113) + 0x632b) + zext<?>(v10200)))
  t175 = zext<?>(v10214)
  t176 = concat(extract<63:16>(v10114), (((extract<15:0>(v10113) + 0x632b) + zext<?>(v10200)) - zext<?>(v10226)))
  t177 = zext<?>(v10240)
  t178 = zext<?>(v10243)
  t179 = zext<?>(v10251)
  t180 = zext<?>(v10261)
  t181 = zext<?>(v10269)
  t182 = zext<?>(v10277)
  t183 = zext<?>(v10292)
  t184 = zext<?>(v10299)
  t185 = zext<?>(v10307)
  t186 = zext<?>(v10319)
  t187 = zext<?>(v10332)
  t188 = zext<?>(v10340)
  t189 = zext<?>(v10347)
  t190 = zext<?>(v10355)
  t191 = zext<?>(v10358)
  t192 = zext<?>(v10375)
  t193 = concat(extract<63:8>(v10384), (extract<7:0>(v10375) & 0x8))
  t194 = concat(extract<63:8>(v10384), (0x2 * (extract<7:0>(v10375) & 0x8)))
  t195 = zext<?>(v10401)
  t196 = concat(extract<63:8>(v10402), (extract<7:0>((0x8 + v10376)) + (0x2 * (extract<7:0>(v10375) & 0x8))))
  t197 = zext<?>(v10416)
  t198 = concat(extract<63:8>(v10437), (extract<7:0>(v10375) & 0x1f))
  t199 = concat(extract<63:8>(v10404), (extract<7:0>((0x8 + v10376)) & 0x1f))
  t200 = concat(extract<63:8>(v10402), ((extract<7:0>((0x8 + v10376)) + (0x2 * (extract<7:0>(v10375) & 0x8))) & 0x1f))
  t201 = concat(extract<63:8>(v10460), (extract<7:0>(v10375) >> 0x5))
  t202 = concat(extract<63:8>(v10460), ((extract<7:0>(v10375) >> 0x5) + zext<?>(v10471)))
  t203 = concat(extract<63:8>(v10460), (((extract<7:0>(v10375) >> 0x5) + zext<?>(v10471)) - zext<?>(v10500)))
  t204 = zext<?>(v10514)
  t205 = zext<?>(v10523)
  t206 = concat(extract<63:8>(v10460), ((((extract<7:0>(v10375) >> 0x5) + zext<?>(v10471)) - zext<?>(v10500)) << 0x5))
  t207 = concat(extract<63:8>(v10460), (((((extract<7:0>(v10375) >> 0x5) + zext<?>(v10471)) - zext<?>(v10500)) << 0x5) | ((extract<7:0>((0x8 + v10376)) + (0x2 * (extract<7:0>(v10375) & 0x8))) & 0x1f)))
  t208 = zext<?>(v10585)
  t209 = zext<?>(v10590)
  t210 = zext<?>(v10598)
  t211 = zext<?>(v10606)
  t212 = zext<?>(v10611)
  t213 = zext<?>(v10620)
  t214 = zext<?>(v10628)
  t215 = zext<?>(v10637)
  t216 = zext<?>(v10645)
  t217 = zext<?>(v10675)
  t218 = zext<?>(v10683)
  t219 = zext<?>(v10691)
  t220 = zext<?>(v10711)
  t221 = zext<?>(v10724)
  t222 = concat(0x0, (((~(v10741) & ~(v10745)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v10749)
  t224 = concat(0x0, (((~(v10767) & ~(v10771)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v10779)
  t226 = zext<?>(v10788)
  t227 = zext<?>(v10804)
  t228 = zext<?>(v10813)
  t229 = zext<?>(v10821)
  t230 = concat(extract<63:16>(v10822), (extract<15:0>(v10821) + zext<?>(v10833)))
  t231 = zext<?>(v10866)
  t232 = concat(extract<63:16>(v10867), (((extract<15:0>(v10821) + zext<?>(v10833)) + 0x27b9) + zext<?>(v10860)))
  t233 = zext<?>(v10877)
  t234 = concat(extract<63:16>(v10867), ((((extract<15:0>(v10821) + zext<?>(v10833)) + 0x27b9) + zext<?>(v10860)) - zext<?>(v10887)))
  t235 = zext<?>(v10901)
  t236 = zext<?>(v10909)
  t237 = (v10940 ^ v10936)
  t238 = (v10942 * v10936)
  t239 = (v10953 >> 0x3c)
  t240 = (v10962 >> 0x20)
  t241 = (v10964 >> (zext<64>(extract<7:0>(v10955)) & 0x3f))
  t242 = (v10971 ^ v10949)
  t243 = (v10990 * v10936)
  t244 = (v11003 ^ v11001)
  t245 = (v11007 * v11001)
  t246 = (v11018 >> 0x3c)
  t247 = (v11027 >> 0x20)
  t248 = (v11029 >> (zext<64>(extract<7:0>(v11020)) & 0x3f))
  t249 = (v10938 ^ v11043)
  t250 = (v11045 * v11043)
  t251 = (v11056 >> 0x3c)
  t252 = (v11065 >> 0x20)
  t253 = (v11067 >> (zext<64>(extract<7:0>(v11058)) & 0x3f))
  t254 = (v11036 ^ v11014)
  t255 = (v11081 * v11001)
  t256 = (v11074 ^ v11052)
  t257 = (v11092 * v11043)
  t258 = (v11088 ^ v10997)
  t259 = (v11162 + v11144)
  t260 = (v11099 ^ v10997)
  t261 = (v11179 ^ v11172)
  t262 = concat(0x0, ((v11193 == 0) ? 0x1 : 0x0))
  t263 = (v11210 ^ v11208)
  t264 = (v11212 * v11208)
  t265 = (v11223 >> 0x3c)
  t266 = (v11232 >> 0x20)
  t267 = (v11234 >> (zext<64>(extract<7:0>(v11225)) & 0x3f))
  t268 = (v11241 ^ v11219)
  t269 = (v11261 * v11208)
  t270 = (v11268 ^ v10997)
  t271 = (v11279 ^ v11272)
  t272 = concat(0x0, ((v11293 == 0) ? 0x1 : 0x0))
  t273 = (v11288 | v11188)
  t274 = concat(0x0, ((v11320 == 1) ? 0x1 : 0x0))
  t275 = (v11326 ^ v11324)
  t276 = (v11328 * v11324)
  t277 = (v11339 >> 0x3c)
  t278 = (v11348 >> 0x20)
  t279 = (v11350 >> (zext<64>(extract<7:0>(v11341)) & 0x3f))
  t280 = (v11357 ^ v11335)
  t281 = (v11381 * v11324)
  t282 = (v11388 ^ v10997)
  t283 = concat(0x0, ((v11414 == 0) ? 0x1 : 0x0))
  t284 = concat(0x0, ((v11414 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v11433)
  t286 = (v11458 ^ v11454)
  t287 = (v11460 * v11454)
  t288 = (v11471 >> 0x3c)
  t289 = (v11480 >> 0x20)
  t290 = (v11482 >> (zext<64>(extract<7:0>(v11473)) & 0x3f))
  t291 = (v11489 ^ v11467)
  t292 = (v11505 ^ v11503)
  t293 = (v11507 * v11503)
  t294 = (v11518 >> 0x3c)
  t295 = (v11527 >> 0x20)
  t296 = (v11529 >> (zext<64>(extract<7:0>(v11520)) & 0x3f))
  t297 = (v11496 * v11454)
  t298 = (v11536 ^ v11514)
  t299 = (v11547 * v11503)
  t300 = (v11554 ^ v11543)
  t301 = (v11567 ^ v11565)
  t302 = (v11569 * v11565)
  t303 = (v11580 >> 0x3c)
  t304 = (v11589 >> 0x20)
  t305 = (v11591 >> (zext<64>(extract<7:0>(v11582)) & 0x3f))
  t306 = (v11605 ^ v11558)
  t307 = (v11598 ^ v11576)
  t308 = (v11627 * v11565)
  t309 = (v11634 ^ v11543)
  t310 = (v11645 ^ v11638)
  t311 = (v11164 * v11441)
  t312 = (v11691 - v11665)
  t313 = (v11705 | v11647)
  t314 = concat(extract<63:8>(v11638), ((v11712 == 1) ? 0x1 : 0x0))
  t315 = (v11718 ^ v11716)
  t316 = (v11720 * v11716)
  t317 = (v11731 >> 0x3c)
  t318 = (v11740 >> 0x20)
  t319 = (v11742 >> (zext<64>(extract<7:0>(v11733)) & 0x3f))
  t320 = (v11749 ^ v11727)
  t321 = (v11773 * v11716)
  t322 = concat(0x0, (0x1 & ((v11712 == 1) ? 0x1 : 0x0)))
  t323 = (v11780 ^ v11543)
  t324 = (v11798 ^ v11791)
  t325 = concat(0x0, ((v11805 == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v11823)
  t327 = zext<?>(v11826)
  t328 = (v11838 ^ v11836)
  t329 = (v11840 * v11836)
  t330 = (v11851 >> 0x3c)
  t331 = (v11860 >> 0x20)
  t332 = (v11862 >> (zext<64>(extract<7:0>(v11853)) & 0x3f))
  t333 = (v11869 ^ v11847)
  t334 = (v11876 * v11836)
  t335 = (v11883 ^ v11543)
  t336 = (v11701 + v11665)
  t337 = (v11887 - v11894)
  t338 = (v11910 + v11902)
  t339 = (v11912 * v11834)
  t340 = (v11920 + v11894)
  t341 = (v12204 - v11924)
  t342 = (v12329 - v11924)
  t343 = (v12347 + v12339)
  t344 = (v12582 - v12574)
  t345 = (v12762 - v11924)
  t346 = (v12796 + v12788)
  t347 = (v12574 + v3444)
  t348 = (v12822 + v12814)
  t349 = (v12855 * v12857)
  t350 = (v12859 - v12863)
  t351 = (v12865 * v12873)
  t352 = (v12875 + v12863)
  t353 = (v12898 | v12900)
  t354 = (v12909 - v12879)
  t355 = (v12911 * v12902)
  t356 = (v12923 - v12879)
  t357 = (v12879 + v12919)
  t358 = (v12925 - v12919)
  t359 = (v13005 * v13007)
  t360 = (v13009 - v13013)
  t361 = (v13015 * v12873)
  t362 = (v13025 + v13013)
  t363 = (v13062 | v13046)
  t364 = (v13071 * v13007)
  t365 = (v13073 - v13029)
  t366 = (v13079 * v13064)
  t367 = (v13075 - v13029)
  t368 = (v13029 + v13087)
  t369 = (v13102 - v13087)
  t370 = (v13151 * v13153)
  t371 = (v13159 * v13153)
  t372 = (v13169 * v13163)
  t373 = (v13171 + v13155)
  t374 = (v13183 * v13163)
  t375 = (v13189 * v13167)
  t376 = (v13195 * v13167)
  t377 = (v13191 + v13185)
  t378 = (v13197 + v13185)
  t379 = (v13201 * v13064)
  t380 = (v13175 + v13217)
  t381 = (v13209 - v13217)
  t382 = (v13262 | v11647)
  t383 = concat(extract<63:8>(v13243), 0x0)
  t384 = (v13264 | v11607)
  t385 = concat(extract<63:8>(v13282), ((v13287 == 0) ? 0x1 : 0x0))
  t386 = concat(extract<63:8>(v13282), (((v13287 == 0) ? 0x1 : 0x0) & 0xb6))
  t387 = zext<?>(v13306)
  t388 = (v13324 * v13326)
  t389 = (v13332 * v13161)
  t390 = (v13354 * v13309)
  t391 = (v13366 - v13362)
  t392 = (v13386 + v13352)
  t393 = (v13402 | v11416)
  t394 = (v13411 | v13404)
  t395 = (v13413 | v13046)
  t396 = (v13420 | v13055)
  t397 = (v13443 * v13441)
  t398 = (v13449 + v13445)
  t399 = (v13451 * v3574)
  t400 = (v13055 | v13037)
  t401 = (v13546 - v13344)
  t402 = (v13548 * v13491)
  t403 = (v13699 * v13701)
  t404 = (v13556 + v13344)
  t405 = zext<?>(v13729)
  t406 = zext<?>(v13734)
  t407 = zext<?>(v13744)
  t408 = zext<?>(v13747)
  t409 = zext<?>(v13758)
  t410 = zext<?>(v13769)
  t411 = zext<?>(v13777)
  t412 = concat(0x0, ((v13794 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v13804)
  t414 = zext<?>(v13807)
  t415 = zext<?>(v13826)
  t416 = (v13848 << 0x1f)
  t417 = (v13770 | v13850)
  t418 = concat(extract<63:8>(v13850), ((v13869 == 1) ? 0x1 : 0x0))
  t419 = concat(0x0, (((v13794 == 1) ? 0x1 : 0x0) & ((v13869 == 1) ? 0x1 : 0x0)))
  t420 = concat(0x0, ((((v13794 == 1) ? 0x1 : 0x0) & ((v13869 == 1) ? 0x1 : 0x0)) - zext<?>(v13882)))
  t421 = (v13857 & v14005)
  t422 = zext<?>(v14015)
  t423 = (v14016 << 0x3e)
  t424 = (v14007 | v14018)
  t425 = (v14032 * v14025)
  t426 = (v14038 * v3639)
  t427 = (v14034 - v13719)
  t428 = (v14040 - v13719)
  t429 = (v14107 - v14109)
  t430 = (v14133 - v14125)
  t431 = (v14143 + v14135)
  t432 = (v14167 - v14159)
  t433 = (v14183 - v14159)
  t434 = (v14203 + v14201)
  t435 = (v14159 + v3444)
  t436 = (v14229 + v14221)
  t437 = (v14262 * v14264)
  t438 = (v14270 * v14264)
  t439 = (v14276 + v14272)
  t440 = (v14272 - v14286)
  t441 = (v14298 + v14290)
  t442 = (v14300 * v11834)
  t443 = (v14290 - v14308)
  t444 = (v14320 + v14312)
  t445 = (v14342 + v14334)
  t446 = (v14364 + v14356)
  t447 = (v14386 + v14378)
  t448 = (v14266 + v3535)
  t449 = (v14400 + v14286)
  t450 = (v14408 + v14308)
  t451 = (v14456 + v14448)
  t452 = (v14458 + v13890)
  t453 = extract<63:56>(v2048)
  t454 = extract<55:48>(v2048)
  t455 = extract<47:40>(v2048)
  t456 = extract<39:32>(v2048)
  t457 = extract<31:24>(v2048)
  t458 = extract<23:16>(v2048)
  t459 = extract<15:8>(v2048)
  t460 = extract<63:56>(v2050)
  t461 = extract<55:48>(v2050)
  t462 = extract<47:40>(v2050)
  t463 = extract<39:32>(v2050)
  t464 = extract<31:24>(v2050)
  t465 = extract<23:16>(v2050)
  t466 = extract<15:8>(v2050)
  t467 = extract<63:56>(v2054)
  t468 = extract<55:48>(v2054)
  t469 = extract<47:40>(v2054)
  t470 = extract<39:32>(v2054)
  t471 = extract<31:24>(v2054)
  t472 = extract<23:16>(v2054)
  t473 = extract<15:8>(v2054)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2056)
  t482 = extract<55:48>(v2056)
  t483 = extract<47:40>(v2056)
  t484 = extract<39:32>(v2056)
  t485 = extract<31:24>(v2056)
  t486 = extract<23:16>(v2056)
  t487 = extract<15:8>(v2056)
  t488 = extract<63:56>(v2051)
  t489 = extract<55:48>(v2051)
  t490 = extract<47:40>(v2051)
  t491 = extract<39:32>(v2051)
  t492 = extract<31:24>(v2051)
  t493 = extract<23:16>(v2051)
  t494 = extract<15:8>(v2051)
  t495 = extract<63:56>(v2053)
  t496 = extract<55:48>(v2053)
  t497 = extract<47:40>(v2053)
  t498 = extract<39:32>(v2053)
  t499 = extract<31:24>(v2053)
  t500 = extract<23:16>(v2053)
  t501 = extract<15:8>(v2053)
  t502 = extract<63:56>(v2055)
  t503 = extract<55:48>(v2055)
  t504 = extract<47:40>(v2055)
  t505 = extract<39:32>(v2055)
  t506 = extract<31:24>(v2055)
  t507 = extract<23:16>(v2055)
  t508 = extract<15:8>(v2055)
  t509 = extract<63:56>(v2057)
  t510 = extract<55:48>(v2057)
  t511 = extract<47:40>(v2057)
  t512 = extract<39:32>(v2057)
  t513 = extract<31:24>(v2057)
  t514 = extract<23:16>(v2057)
  t515 = extract<15:8>(v2057)
  t516 = extract<63:56>(v2403)
  t517 = extract<55:48>(v2403)
  t518 = extract<47:40>(v2403)
  t519 = extract<39:32>(v2403)
  t520 = extract<31:24>(v2403)
  t521 = extract<23:16>(v2403)
  t522 = extract<15:8>(v2403)
  t523 = extract<63:56>(v2059)
  t524 = extract<55:48>(v2059)
  t525 = extract<47:40>(v2059)
  t526 = extract<39:32>(v2059)
  t527 = extract<31:24>(v2059)
  t528 = extract<23:16>(v2059)
  t529 = extract<15:8>(v2059)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v3457)
  t538 = extract<55:48>(v3457)
  t539 = extract<47:40>(v3457)
  t540 = extract<39:32>(v3457)
  t541 = extract<31:24>(v3457)
  t542 = extract<23:16>(v3457)
  t543 = extract<15:8>(v3457)
  t544 = extract<63:56>(v3470)
  t545 = extract<55:48>(v3470)
  t546 = extract<47:40>(v3470)
  t547 = extract<39:32>(v3470)
  t548 = extract<31:24>(v3470)
  t549 = extract<23:16>(v3470)
  t550 = extract<15:8>(v3470)
  t551 = extract<63:56>(v3496)
  t552 = extract<55:48>(v3496)
  t553 = extract<47:40>(v3496)
  t554 = extract<39:32>(v3496)
  t555 = extract<31:24>(v3496)
  t556 = extract<23:16>(v3496)
  t557 = extract<15:8>(v3496)
  t558 = extract<63:56>(v3509)
  t559 = extract<55:48>(v3509)
  t560 = extract<47:40>(v3509)
  t561 = extract<39:32>(v3509)
  t562 = extract<31:24>(v3509)
  t563 = extract<23:16>(v3509)
  t564 = extract<15:8>(v3509)
  t565 = extract<63:56>(v3548)
  t566 = extract<55:48>(v3548)
  t567 = extract<47:40>(v3548)
  t568 = extract<39:32>(v3548)
  t569 = extract<31:24>(v3548)
  t570 = extract<23:16>(v3548)
  t571 = extract<15:8>(v3548)
  t572 = extract<63:56>(v3561)
  t573 = extract<55:48>(v3561)
  t574 = extract<47:40>(v3561)
  t575 = extract<39:32>(v3561)
  t576 = extract<31:24>(v3561)
  t577 = extract<23:16>(v3561)
  t578 = extract<15:8>(v3561)
  t579 = extract<63:56>(v3574)
  t580 = extract<55:48>(v3574)
  t581 = extract<47:40>(v3574)
  t582 = extract<39:32>(v3574)
  t583 = extract<31:24>(v3574)
  t584 = extract<23:16>(v3574)
  t585 = extract<15:8>(v3574)
  t586 = extract<63:56>(v3613)
  t587 = extract<55:48>(v3613)
  t588 = extract<47:40>(v3613)
  t589 = extract<39:32>(v3613)
  t590 = extract<31:24>(v3613)
  t591 = extract<23:16>(v3613)
  t592 = extract<15:8>(v3613)
  t593 = extract<63:56>(v3626)
  t594 = extract<55:48>(v3626)
  t595 = extract<47:40>(v3626)
  t596 = extract<39:32>(v3626)
  t597 = extract<31:24>(v3626)
  t598 = extract<23:16>(v3626)
  t599 = extract<15:8>(v3626)
  t600 = extract<63:56>(v3639)
  t601 = extract<55:48>(v3639)
  t602 = extract<47:40>(v3639)
  t603 = extract<39:32>(v3639)
  t604 = extract<31:24>(v3639)
  t605 = extract<23:16>(v3639)
  t606 = extract<15:8>(v3639)
  t607 = (extract<31:0>(v5477) * 0xab316cbf)
  t608 = extract<63:56>(v5485)
  t609 = extract<55:48>(v5485)
  t610 = extract<47:40>(v5485)
  t611 = extract<39:32>(v5485)
  t612 = extract<31:24>(v5484)
  t613 = extract<23:16>(v5484)
  t614 = extract<15:8>(v5484)
  t615 = (v5484 & 0x1ffff)
  t616 = (v5484 & 0x7fffc360)
  t617 = (v5585 + v5585)
  t618 = -(v5593)
  t619 = extract<31:0>((v5521 + v5603))
  t620 = (v5611 + 0xc360)
  t621 = extract<31:0>((0xc360 + v5521))
  t622 = (v5623 & 0x1ffff)
  t623 = (v5484 >> 0x11)
  t624 = extract<63:56>(v5667)
  t625 = extract<55:48>(v5667)
  t626 = extract<47:40>(v5667)
  t627 = extract<39:32>(v5667)
  t628 = extract<31:24>(v5666)
  t629 = extract<23:16>(v5666)
  t630 = extract<15:8>(v5666)
  t631 = (v5484 >> 0x10)
  t632 = extract<31:24>(v5705)
  t633 = extract<23:16>(v5705)
  t634 = extract<15:8>(v5705)
  t635 = extract<7:0>(v5705)
  t636 = extract<31:0>(v5753)
  t637 = (v5761 & 0x166f)
  t638 = (v5614 & 0x1ffff)
  t639 = extract<63:56>(v5781)
  t640 = extract<55:48>(v5781)
  t641 = extract<47:40>(v5781)
  t642 = extract<39:32>(v5781)
  t643 = extract<31:24>(v5780)
  t644 = extract<23:16>(v5780)
  t645 = extract<15:8>(v5780)
  t646 = (v5780 - v5634)
  t647 = (v5634 - v5626)
  t648 = extract<31:0>((v5814 + (v5773 * 0x2)))
  t649 = (extract<31:0>(v5827) - v5824)
  t650 = (v5835 << 0x11)
  t651 = extract<63:56>(v5845)
  t652 = extract<55:48>(v5845)
  t653 = extract<47:40>(v5845)
  t654 = extract<39:32>(v5845)
  t655 = extract<31:24>(v5844)
  t656 = extract<23:16>(v5844)
  t657 = extract<15:8>(v5844)
  t658 = (v5484 >> 0x1d)
  t659 = extract<31:0>(v7455)
  t660 = extract<31:0>(v7498)
  t661 = extract<31:24>(v7698)
  t662 = extract<23:16>(v7698)
  t663 = extract<15:8>(v7698)
  t664 = extract<7:0>(v7698)
  t665 = extract<31:24>((v5484 & 0x1ffff))
  t666 = extract<23:16>((v5484 & 0x1ffff))
  t667 = extract<15:8>((v5484 & 0x1ffff))
  t668 = extract<63:56>(v7726)
  t669 = extract<55:48>(v7726)
  t670 = extract<47:40>(v7726)
  t671 = extract<39:32>(v7726)
  t672 = extract<31:24>(v7725)
  t673 = extract<23:16>(v7725)
  t674 = extract<15:8>(v7725)
  t675 = extract<31:24>(v7746)
  t676 = extract<23:16>(v7746)
  t677 = extract<15:8>(v7746)
  t678 = extract<31:0>((0xb + v7524))
  t679 = ((((extract<7:0>(v7390) - (0x2 * (extract<7:0>(v7390) & 0x5))) + 0xa) & 0x1f) - 0x1f)
  t680 = ((((extract<7:0>(v7390) - (0x2 * (extract<7:0>(v7390) & 0x5))) + 0xa) & 0x1f) - (extract<7:0>((0xb + v7524)) & 0x1f))
  t681 = extract<63:56>(v7129)
  t682 = extract<55:48>(v7129)
  t683 = extract<47:40>(v7129)
  t684 = extract<39:32>(v7129)
  t685 = (v5484 & 0x7fffe657)
  t686 = (v7847 + v7847)
  t687 = (0x1e657 + v5484)
  t688 = (v7866 - v7855)
  t689 = extract<63:56>(v7878)
  t690 = extract<55:48>(v7878)
  t691 = extract<47:40>(v7878)
  t692 = extract<39:32>(v7878)
  t693 = extract<31:24>(v7877)
  t694 = extract<23:16>(v7877)
  t695 = extract<15:8>(v7877)
  t696 = (v7866 & 0x1ffff)
  t697 = extract<31:24>(v7913)
  t698 = extract<23:16>(v7913)
  t699 = extract<15:8>(v7913)
  t700 = extract<7:0>(v7913)
  t701 = extract<63:56>(v8186)
  t702 = extract<55:48>(v8186)
  t703 = extract<47:40>(v8186)
  t704 = extract<39:32>(v8186)
  t705 = -((v5484 & 0x1ffff))
  t706 = extract<31:0>(v8522)
  t707 = (v7725 - (v5484 & 0x1ffff))
  t708 = (v5666 + v8870)
  t709 = (extract<31:0>(v8908) - extract<31:0>(v8716))
  t710 = (v8964 - extract<31:0>(v8716))
  t711 = (v7725 >> 0x10)
  t712 = extract<31:0>((v9010 + (v9017 * 0x2)))
  t713 = (v7746 >> 0x10)
  t714 = extract<31:0>(v9057)
  t715 = extract<31:0>((v9040 + (v9066 * 0x2)))
  t716 = (v9074 & 0x23c7)
  t717 = (v7877 & 0x1ffff)
  t718 = (v7913 - v9093)
  t719 = (v7913 - v7746)
  t720 = (extract<31:0>(v9131) - extract<31:0>(v9113))
  t721 = (v9139 << 0x11)
  t722 = (v9093 + v9148)
  t723 = (v9156 + 0xa3c60000)
  t724 = (v9165 >> (zext<32>((((((v7794 == 0) ? 0x1 : 0x0) - zext<?>(v7800)) << 0x5) | (extract<7:0>((0xb + v7524)) & 0x1f))) & 0x1f))
  t725 = extract<31:0>((v9177 + v9184))
  t726 = (v5484 & v9176)
  t727 = (v9189 + v9189)
  t728 = (v9186 - v9197)
  t729 = (v9176 >> 0x11)
  t730 = (v9219 + v9065)
  t731 = (v9176 >> 0x10)
  t732 = (v9238 & v9074)
  t733 = (v9227 - v9246)
  t734 = (v9176 & 0x1ffff)
  t735 = (v9186 & 0x1ffff)
  t736 = (0x7fffe657 & v9208)
  t737 = (v9208 & 0x1ffff)
  t738 = (v9283 + v9283)
  t739 = extract<31:0>((v9209 + v9310))
  t740 = (v9312 & 0x1ffff)
  t741 = -(v9301)
  t742 = (v9273 - v9265)
  t743 = (v9293 >> 0x10)
  t744 = (v9273 - v9293)
  t745 = (v9208 + v9325)
  t746 = (v9376 + 0x1e657)
  t747 = extract<31:0>((v9353 + (v9368 * 0x2)))
  t748 = (v9394 & 0x23c7)
  t749 = (v9385 & 0x1ffff)
  t750 = (v9315 - v9405)
  t751 = (v9315 - 0x1e657)
  t752 = (extract<31:0>(v9437) - extract<31:0>(v9421))
  t753 = (v9445 + 0x51e3)
  t754 = (v9454 << 0x11)
  t755 = (v9465 | v9405)
  t756 = (v9473 & 0x3fff8000)
  t757 = (v9473 & 0x7fff)
  t758 = (v9495 * 0x1bae)
  t759 = (v9503 << 0xf)
  t760 = (v9485 >> 0xf)
  t761 = (v9518 * 0x3307)
  t762 = (v9526 << 0xf)
  t763 = (v9495 * 0x3307)
  t764 = (v9533 + v9541)
  t765 = extract<31:0>((v9547 + v9511))
  t766 = (v9510 + v9546)
  t767 = (v9558 + 0x12b05)
  t768 = extract<31:24>(v9567)
  t769 = extract<23:16>(v9567)
  t770 = extract<15:8>(v9567)
  t771 = (v9546 & 0x3fffffff)
  t772 = (v9555 & 0x3fffffff)
  t773 = (v9555 & 0x1ffff)
  t774 = (v9567 & 0x1ffff)
  t775 = (v9617 >> 0xc)
  t776 = (v9597 >> 0x11)
  t777 = (v9518 * 0x1bae)
  t778 = (v9454 >> 0xd)
  t779 = (v9650 & 0x3)
  t780 = (v9658 * 0x3307)
  t781 = (v9503 >> 0xf)
  t782 = (v9526 >> 0xf)
  t783 = (v9541 - v9587)
  t784 = (v9587 - v9597)
  t785 = (v9666 + v9495)
  t786 = (v9738 + v9645)
  t787 = (v9747 + v9671)
  t788 = (v9756 + v9679)
  t789 = (v9765 + extract<31:0>(v9702))
  t790 = (v9774 + extract<31:0>(v9725))
  t791 = (v9783 << 0xd)
  t792 = (v9617 - v9607)
  t793 = (extract<31:0>(v9808) + v9792)
  t794 = extract<31:0>((v9817 + v9825))
  t795 = (v9827 << 0x5)
  t796 = (v9832 | v9627)
  t797 = (v9827 & 0x7fff)
  t798 = (v9617 >> 0x10)
  t799 = extract<31:0>((v9859 + (v9817 * 0x2)))
  t800 = (v9866 + 0xc656)
  t801 = (v9850 >> 0xb)
  t802 = (v9880 & v9869)
  t803 = (v9840 & v9567)
  t804 = (v9840 + v9567)
  t805 = (v9900 + v9900)
  t806 = (v9910 - v9919)
  t807 = (v9840 & 0x1ffff)
  t808 = (v9850 >> 0xc)
  t809 = (v9910 & 0x1ffff)
  t810 = (v9930 & 0x1ffff)
  t811 = (v9957 - v9967)
  t812 = (v9957 - v9941)
  t813 = (extract<31:0>(v10012) - extract<31:0>(v9983))
  t814 = (v9930 << 0x9)
  t815 = (0xa6 | v10048)
  t816 = (v9930 << 0x8)
  t817 = (v10068 + v10020)
  t818 = (v9967 >> 0x10)
  t819 = extract<31:0>((v10086 + (v10021 * 0x2)))
  t820 = (v10093 + 0x4656)
  t821 = (v10096 & v10058)
  t822 = (v10076 - v10105)
  t823 = (v10113 + 0x632b)
  t824 = (v10124 >> 0xa)
  t825 = (v10133 & 0x1f)
  t826 = (v10141 & v9930)
  t827 = (v10151 + v10151)
  t828 = (v9930 + v10141)
  t829 = (v10168 - v10159)
  t830 = (v10168 & 0x1ffff)
  t831 = (v10190 - v10141)
  t832 = (v10179 & 0x1ffff)
  t833 = (v10190 - v10214)
  t834 = extract<31:0>(v10232)
  t835 = (v10240 << 0x11)
  t836 = (v10243 | v10214)
  t837 = (0x3fff8000 & v10251)
  t838 = (v10251 & 0x7fff)
  t839 = (v10261 >> 0xf)
  t840 = extract<31:24>(v10277)
  t841 = extract<23:16>(v10277)
  t842 = extract<15:8>(v10277)
  t843 = (v10277 * 0x10ad)
  t844 = (v10292 << 0xf)
  t845 = (v10269 * 0x10ad)
  t846 = extract<31:24>(v10307)
  t847 = extract<23:16>(v10307)
  t848 = extract<15:8>(v10307)
  t849 = (v10299 + v10307)
  t850 = (v10319 & 0x3fffffff)
  t851 = (v10269 * 0x4842)
  t852 = (v10340 << 0xf)
  t853 = extract<31:0>((v10320 + v10348))
  t854 = (0x3fffffff & v10355)
  t855 = extract<31:24>(v10358)
  t856 = extract<23:16>(v10358)
  t857 = extract<15:8>(v10358)
  t858 = (v10355 + 0x9ad7)
  t859 = extract<31:0>((0x8 + v10376))
  t860 = (v10375 & 0x1ffff)
  t861 = extract<63:56>(v10417)
  t862 = extract<55:48>(v10417)
  t863 = extract<47:40>(v10417)
  t864 = extract<39:32>(v10417)
  t865 = extract<31:24>(v10416)
  t866 = extract<23:16>(v10416)
  t867 = extract<15:8>(v10416)
  t868 = ((extract<7:0>((0x8 + v10376)) & 0x1f) - (extract<7:0>(v10375) & 0x1f))
  t869 = ((extract<7:0>((0x8 + v10376)) & 0x1f) - ((extract<7:0>((0x8 + v10376)) + (0x2 * (extract<7:0>(v10375) & 0x8))) & 0x1f))
  t870 = (v10347 + v10319)
  t871 = (v10514 + 0x9adf)
  t872 = (v10277 * 0x4842)
  t873 = (extract<31:0>(v10232) >> 0xd)
  t874 = (v10590 & 0x3)
  t875 = (v10598 * 0x10ad)
  t876 = (v10606 + v10585)
  t877 = (v10340 >> 0xf)
  t878 = (v10620 + v10611)
  t879 = (v10292 >> 0xf)
  t880 = (v10637 + v10628)
  t881 = (v10523 & 0x1ffff)
  t882 = (v10375 & 0x8)
  t883 = (v10683 + v10683)
  t884 = extract<63:56>(v10692)
  t885 = extract<55:48>(v10692)
  t886 = extract<47:40>(v10692)
  t887 = extract<39:32>(v10692)
  t888 = extract<31:24>(v10691)
  t889 = extract<23:16>(v10691)
  t890 = extract<15:8>(v10691)
  t891 = (v10523 - v10691)
  t892 = (v10358 >> 0x11)
  t893 = (v10307 - v10332)
  t894 = (extract<31:0>(v10747) + v10645)
  t895 = (v10332 - v10358)
  t896 = (v5780 + v5844)
  t897 = (v10779 + 0x2cde0000)
  t898 = extract<31:24>(v10788)
  t899 = extract<23:16>(v10788)
  t900 = extract<15:8>(v10788)
  t901 = (extract<31:0>(v10773) + v10749)
  t902 = (v10804 << 0xd)
  t903 = (v10813 | v10724)
  t904 = (v10416 - 0x9ad7)
  t905 = extract<63:56>(v10822)
  t906 = extract<55:48>(v10822)
  t907 = extract<47:40>(v10822)
  t908 = extract<39:32>(v10822)
  t909 = extract<31:24>(v10821)
  t910 = extract<23:16>(v10821)
  t911 = extract<15:8>((extract<15:0>(v10821) + zext<?>(v10833)))
  t912 = (v10675 - 0x8)
  t913 = extract<31:0>(v10839)
  t914 = (v10711 & 0x1ffff)
  t915 = (v10675 - v10877)
  t916 = (extract<31:0>(v10893) << 0x11)
  t917 = (v10901 | v10877)
  t918 = extract<63:56>(v11144)
  t919 = extract<55:48>(v11144)
  t920 = extract<47:40>(v11144)
  t921 = extract<39:32>(v11144)
  t922 = extract<31:24>(v11144)
  t923 = extract<23:16>(v11144)
  t924 = extract<15:8>(v11144)
  t925 = (v11392 - v11399)
  t926 = (extract<31:0>(v11431) & extract<31:0>(v11322))
  t927 = extract<63:56>(v11434)
  t928 = extract<55:48>(v11434)
  t929 = extract<47:40>(v11434)
  t930 = extract<39:32>(v11434)
  t931 = extract<31:24>(v11433)
  t932 = extract<23:16>(v11433)
  t933 = extract<15:8>(v11433)
  t934 = extract<63:56>(v11607)
  t935 = extract<55:48>(v11607)
  t936 = extract<47:40>(v11607)
  t937 = extract<39:32>(v11607)
  t938 = extract<31:24>(v11607)
  t939 = extract<23:16>(v11607)
  t940 = extract<15:8>(v11607)
  t941 = extract<63:56>(v11647)
  t942 = extract<55:48>(v11647)
  t943 = extract<47:40>(v11647)
  t944 = extract<39:32>(v11647)
  t945 = extract<31:24>(v11647)
  t946 = extract<23:16>(v11647)
  t947 = extract<15:8>(v11647)
  t948 = extract<31:24>(v10909)
  t949 = extract<23:16>(v10909)
  t950 = extract<15:8>(v10909)
  t951 = extract<63:56>(v11800)
  t952 = extract<55:48>(v11800)
  t953 = extract<47:40>(v11800)
  t954 = extract<39:32>(v11800)
  t955 = extract<31:24>(v11800)
  t956 = extract<23:16>(v11800)
  t957 = extract<15:8>(v11800)
  t958 = (0x1 & ((v11712 == 1) ? 0x1 : 0x0))
  t959 = zext<?>(v11822)
  t960 = (extract<31:0>(v11820) & v11823)
  t961 = extract<63:56>(v12836)
  t962 = extract<55:48>(v12836)
  t963 = extract<47:40>(v12836)
  t964 = extract<39:32>(v12836)
  t965 = extract<31:24>(v12836)
  t966 = extract<23:16>(v12836)
  t967 = extract<15:8>(v12836)
  t968 = extract<63:56>(v11834)
  t969 = extract<55:48>(v11834)
  t970 = extract<47:40>(v11834)
  t971 = extract<39:32>(v11834)
  t972 = extract<31:24>(v11826)
  t973 = extract<23:16>(v11826)
  t974 = extract<15:8>(v11826)
  t975 = extract<63:56>(v12986)
  t976 = extract<55:48>(v12986)
  t977 = extract<47:40>(v12986)
  t978 = extract<39:32>(v12986)
  t979 = extract<31:24>(v12986)
  t980 = extract<23:16>(v12986)
  t981 = extract<15:8>(v12986)
  t982 = extract<63:56>(v13064)
  t983 = extract<55:48>(v13064)
  t984 = extract<47:40>(v13064)
  t985 = extract<39:32>(v13064)
  t986 = extract<31:24>(v13064)
  t987 = extract<23:16>(v13064)
  t988 = extract<15:8>(v13064)
  t989 = extract<63:56>(v13132)
  t990 = extract<55:48>(v13132)
  t991 = extract<47:40>(v13132)
  t992 = extract<39:32>(v13132)
  t993 = extract<31:24>(v13132)
  t994 = extract<23:16>(v13132)
  t995 = extract<15:8>(v13132)
  t996 = extract<63:56>(v13243)
  t997 = extract<55:48>(v13243)
  t998 = extract<47:40>(v13243)
  t999 = extract<39:32>(v13243)
  t1000 = extract<31:24>(v13243)
  t1001 = extract<23:16>(v13243)
  t1002 = extract<15:8>(v13243)
  t1003 = (((v13287 == 0) ? 0x1 : 0x0) & 0xb6)
  t1004 = zext<?>(v13305)
  t1005 = extract<31:0>((0x27b9 + v13727))
  t1006 = (v13729 << 0x11)
  t1007 = extract<31:0>((v13735 + v13742))
  t1008 = (v13744 + 0x8)
  t1009 = (v13747 - v10691)
  t1010 = (v13758 & 0x7fffffff)
  t1011 = (v13747 & 0x7fffffff)
  t1012 = (v13777 - 0x8)
  t1013 = extract<31:0>(v13800)
  t1014 = (v13804 + zext<?>(v13802))
  t1015 = (v13777 - v13769)
  t1016 = (v13807 - zext<?>(v13818))
  t1017 = (v13807 - v13826)
  t1018 = extract<63:56>(v13890)
  t1019 = extract<55:48>(v13890)
  t1020 = extract<47:40>(v13890)
  t1021 = extract<39:32>(v13890)
  t1022 = extract<31:24>(v13890)
  t1023 = extract<23:16>(v13890)
  t1024 = extract<15:8>(v13890)
  t1025 = extract<63:56>(v13903)
  t1026 = extract<55:48>(v13903)
  t1027 = extract<47:40>(v13903)
  t1028 = extract<39:32>(v13903)
  t1029 = extract<31:24>(v13903)
  t1030 = extract<23:16>(v13903)
  t1031 = extract<15:8>(v13903)
  t1032 = extract<63:56>(v13916)
  t1033 = extract<55:48>(v13916)
  t1034 = extract<47:40>(v13916)
  t1035 = extract<39:32>(v13916)
  t1036 = extract<31:24>(v13916)
  t1037 = extract<23:16>(v13916)
  t1038 = extract<15:8>(v13916)
  t1039 = extract<63:56>(v13929)
  t1040 = extract<55:48>(v13929)
  t1041 = extract<47:40>(v13929)
  t1042 = extract<39:32>(v13929)
  t1043 = extract<31:24>(v13929)
  t1044 = extract<23:16>(v13929)
  t1045 = extract<15:8>(v13929)
  t1046 = extract<63:56>(v13394)
  t1047 = extract<55:48>(v13394)
  t1048 = extract<47:40>(v13394)
  t1049 = extract<39:32>(v13394)
  t1050 = extract<31:24>(v13394)
  t1051 = extract<23:16>(v13394)
  t1052 = extract<15:8>(v13394)
  t1053 = extract<63:56>(v13459)
  t1054 = extract<55:48>(v13459)
  t1055 = extract<47:40>(v13459)
  t1056 = extract<39:32>(v13459)
  t1057 = extract<31:24>(v13459)
  t1058 = extract<23:16>(v13459)
  t1059 = extract<15:8>(v13459)
  t1060 = extract<63:56>(v13711)
  t1061 = extract<55:48>(v13711)
  t1062 = extract<47:40>(v13711)
  t1063 = extract<39:32>(v13711)
  t1064 = extract<31:24>(v13711)
  t1065 = extract<23:16>(v13711)
  t1066 = extract<15:8>(v13711)
  t1067 = ((((v13794 == 1) ? 0x1 : 0x0) & ((v13869 == 1) ? 0x1 : 0x0)) - zext<?>(v13882))
  t1068 = zext<?>(v14014)
  t1069 = extract<63:56>(v14088)
  t1070 = extract<55:48>(v14088)
  t1071 = extract<47:40>(v14088)
  t1072 = extract<39:32>(v14088)
  t1073 = extract<31:24>(v14088)
  t1074 = extract<23:16>(v14088)
  t1075 = extract<15:8>(v14088)
  t1076 = extract<63:56>(v14243)
  t1077 = extract<55:48>(v14243)
  t1078 = extract<47:40>(v14243)
  t1079 = extract<39:32>(v14243)
  t1080 = extract<31:24>(v14243)
  t1081 = extract<23:16>(v14243)
  t1082 = extract<15:8>(v14243)
  t1083 = extract<7:0>(v14534)
  t1084 = (0x2 * extract<7:0>(v14534))
  t1085 = (0x3 * extract<7:0>(v14534))
  t1086 = (0x4 * extract<7:0>(v14534))
  t1087 = (0x5 * extract<7:0>(v14534))
  t1088 = (0x6 * extract<7:0>(v14534))
  t1089 = (0x7 * extract<7:0>(v14534))
  t1090 = (0x8 * extract<7:0>(v14534))
  t1091 = (0x9 * extract<7:0>(v14534))
  t1092 = (0xa * extract<7:0>(v14534))
  t1093 = (0xb * extract<7:0>(v14534))
  t1094 = (0xc * extract<7:0>(v14534))
  t1095 = (0xd * extract<7:0>(v14534))
  t1096 = (0xe * extract<7:0>(v14534))
  t1097 = (0xf * extract<7:0>(v14534))
  t1098 = (0x10 * extract<7:0>(v14534))
  t1099 = (0x11 * extract<7:0>(v14534))
  t1100 = (0x12 * extract<7:0>(v14534))
  t1101 = (0x13 * extract<7:0>(v14534))
  t1102 = (0x14 * extract<7:0>(v14534))
  t1103 = (0x15 * extract<7:0>(v14534))
  t1104 = (0x16 * extract<7:0>(v14534))
  t1105 = (0x17 * extract<7:0>(v14534))
  t1106 = (0x18 * extract<7:0>(v14534))
  t1107 = (0x19 * extract<7:0>(v14534))
  t1108 = (0x1a * extract<7:0>(v14534))
  t1109 = (0x1b * extract<7:0>(v14534))
  t1110 = (0x1c * extract<7:0>(v14534))
  t1111 = (0x1d * extract<7:0>(v14534))
  t1112 = (0x1e * extract<7:0>(v14534))
  t1113 = (0x1f * extract<7:0>(v14534))
  t1114 = (0x20 * extract<7:0>(v14534))
  t1115 = (0x21 * extract<7:0>(v14534))
  t1116 = (0x22 * extract<7:0>(v14534))
  t1117 = (0x23 * extract<7:0>(v14534))
  t1118 = (0x24 * extract<7:0>(v14534))
  t1119 = (0x25 * extract<7:0>(v14534))
  t1120 = (0x26 * extract<7:0>(v14534))
  t1121 = (0x27 * extract<7:0>(v14534))
  t1122 = (0x28 * extract<7:0>(v14534))
  t1123 = (0x29 * extract<7:0>(v14534))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423ba525: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14222002f: mov rbp, rsp
    rbp = v2770;

    // 0x142220039: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x142220041: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14222013e: mov rsi, rdi
    rsi = v2794;

    // 0x142220159: mov rax, r13
    rax = v2792;

    // 0x142220167: mov rdx, rcx
    rdx = v2813;

    // 0x142220185: mov rcx, r13
    rcx = v2792;

    // 0x1422201a0: mov r11, rcx
    r11 = v3148;

    // 0x1422201b0: or r8, rax
    r8 = v3139;

    // 0x1422201b5: mov rdi, r13
    rdi = v2792;

    // 0x1422201c1: mov r15, rdi
    r15 = v3231;

    // 0x1422201dd: add r8, rax
    r8 = v3276;

    // 0x142220216: mov rdx, rcx
    rdx = v3359;

    // 0x14222021d: or r8, rdx
    r8 = v3335;

    // 0x14222023f: add r8, rax
    r8 = v3428;

    // 0x142220242: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14222024d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142220259: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142220271: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14222027d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142220289: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142220298: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1422202a7: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1422202b6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1422202c5: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1422202f2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142220301: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142220310: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142220332: mov rsi, rcx
    rsi = v3667;

    // 0x142220337: mov rcx, rax
    rcx = v3665;

    // 0x142220340: mov r10, rsi
    r10 = v3669;

    // 0x14222034a: mov r14, rcx
    r14 = v3673;

    // 0x14222035e: mov rsi, rdx
    rsi = v3736;

    // 0x14222036e: mov rdi, rdx
    rdi = v3758;

    // 0x142220396: mov r11, qword ptr [rbp - 0x68]
    r11 = v2813;

    // 0x142220429: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3148;

    // 0x14222042f: mov rdx, rcx
    rdx = v4086;

    // 0x142220436: or rsi, rdx
    rsi = v4060;

    // 0x14222045e: add rsi, rax
    rsi = v4152;

    // 0x1422204b2: mov rcx, qword ptr [rbp - 8]
    rcx = v2937;

    // 0x142220544: mov r11, qword ptr [rbp - 0x108]
    r11 = v2792;

    // 0x14222054b: mov rdi, r11
    rdi = v4486;

    // 0x142220591: mov r14, rdi
    r14 = v4613;

    // 0x1422205ba: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4396;

    // 0x142220610: mov r12, qword ptr [rbp - 0x10]
    r12 = v3148;

    // 0x142220620: or rdx, rax
    rdx = v4820;

    // 0x14222062c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3248;

    // 0x142220650: add rdx, rax
    rdx = v4914;

    // 0x142220653: mov rax, qword ptr [rbp - 0x30]
    rax = v2979;

    // 0x14222065c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3652;

    // 0x14222066a: mov r11, rsi
    r11 = v4932;

    // 0x142220674: mov rbx, rax
    rbx = v4936;

    // 0x1422206b6: mov r14, qword ptr [rbp - 0x68]
    r14 = v2813;

    // 0x142220753: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2792;

    // 0x142220773: or rdx, rax
    rdx = v5333;

    // 0x14222077f: mov rax, qword ptr [rbp - 0x78]
    rax = v3021;

    // 0x14222078b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3060;

    // 0x14222078f: mov r8, qword ptr [rbp - 0x38]
    r8 = v3089;

    // 0x1422207ae: add rdx, rax
    rdx = v5438;

    // 0x1422207b1: mov rsi, rdx
    rsi = v5446;

    // 0x1422207b4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2794;

    // 0x1422207c8: mov r12, qword ptr [rbp - 0x58]
    r12 = v3509;

    // 0x1422207cc: shr r12, 2
    r12 = t1;

    // 0x1422207d0: imul r12d, eax
    r12 = t2;

    // 0x1422207db: lea edx, [rdi + r12]
    rdx = t2;

    // 0x1422207e3: mov eax, edx
    rax = t2;

    // 0x1422207e5: sub edx, ecx
    rdx = t2;

    // 0x1422207f4: mov r8, rdi
    r8 = v5393;

    // 0x14222080a: and eax, r15d
    rax = t3;

    // 0x14222080d: mov ecx, edx
    rcx = t2;

    // 0x14222080f: and ecx, 0x7fffc360
    rcx = t4;

    // 0x142220815: add ecx, ecx
    rcx = t5;

    // 0x142220817: neg ecx
    rcx = t6;

    // 0x142220819: lea edi, [rdx + rcx]
    rdi = t7;

    // 0x14222081c: add edi, 0xc360
    rdi = t8;

    // 0x142220822: lea ecx, [rdx + 0xc360]
    rcx = t9;

    // 0x142220828: and edx, r15d
    rdx = t10;

    // 0x14222082b: and ecx, r15d
    rcx = t11;

    // 0x142220834: mov r10, rsi
    r10 = v5644;

    // 0x14222083e: mov esi, r12d
    rsi = t2;

    // 0x142220841: shr esi, 0x11
    rsi = t12;

    // 0x142220844: mov r14, rsi
    r14 = v5667;

    // 0x142220857: mov r8d, r12d
    r8 = t2;

    // 0x14222085a: shr r8d, 0x10
    r8 = t13;

    // 0x142220871: mov r9d, r14d
    r9 = t12;

    // 0x142220874: adc r9w, r10w
    r9 = t14;

    // 0x142220878: sub r9d, esi
    r9 = t15;

    // 0x14222087b: mov eax, r9d
    rax = t15;

    // 0x14222087e: and eax, 0x166f
    rax = t16;

    // 0x142220883: and edi, r15d
    rdi = t17;

    // 0x142220891: seta sil
    rsi = t18;

    // 0x142220897: lea eax, [rsi + rax*2]
    rax = t19;

    // 0x14222089a: adc r9w, 0
    r9 = t20;

    // 0x14222089f: sub r9d, eax
    r9 = t21;

    // 0x1422208a2: shl r9d, 0x11
    r9 = t22;

    // 0x1422208b7: mov r8, r11
    r8 = v5456;

    // 0x1422208e0: mov rdx, rcx
    rdx = v5905;

    // 0x142220907: imul rax, rdx
    rax = v5939;

    // 0x14222091d: mov rsi, rdx
    rsi = v5968;

    // 0x142220931: mov r13, qword ptr [rbp - 0x110]
    r13 = v3522;

    // 0x14222094c: mov r11, rbx
    r11 = v5327;

    // 0x14222095e: mov r15, qword ptr [rbp - 0x10]
    r15 = v3148;

    // 0x14222096f: or rdi, rsi
    rdi = v6031;

    // 0x14222097f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3248;

    // 0x1422209a2: add rdi, rdx
    rdi = v6112;

    // 0x1422209b1: sub rdi, rcx
    rdi = v6145;

    // 0x1422209b4: add r9, rcx
    r9 = v6161;

    // 0x1422209b7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2813;

    // 0x1422209bf: mov rsi, r11
    rsi = v6025;

    // 0x1422209d0: mov rax, rsi
    rax = v6193;

    // 0x1422209d6: mov rcx, rax
    rcx = v6204;

    // 0x1422209d9: add r9, rdi
    r9 = v6177;

    // 0x142220a1d: add rax, rcx
    rax = v6209;

    // 0x142220a2c: add rcx, rax
    rcx = v6308;

    // 0x142220a3c: add rdi, rdi
    rdi = v6320;

    // 0x142220a3f: mov r14, rcx
    r14 = v6310;

    // 0x142220a42: sub rcx, rdi
    rcx = v6310;

    // 0x142220a48: mov r13, rax
    r13 = v6292;

    // 0x142220a5c: mov rdi, rax
    rdi = v6292;

    // 0x142220a9a: mov rax, r13
    rax = v6454;

    // 0x142220aad: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v6492;

    // 0x142220ae9: add rax, rdx
    rax = v6549;

    // 0x142220b05: mov rcx, r15
    rcx = v6606;

    // 0x142220b0c: or rdx, rcx
    rdx = v6582;

    // 0x142220b39: add rdx, rax
    rdx = v6674;

    // 0x142220b40: mov r15, qword ptr [rbp - 0x190]
    r15 = v3669;

    // 0x142220b47: mov rbx, qword ptr [rbp - 0x188]
    rbx = v4278;

    // 0x142220b55: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3673;

    // 0x142220b5c: mov r8, qword ptr [rbp - 0x98]
    r8 = v5393;

    // 0x142220b6d: mov rdi, rdx
    rdi = v6715;

    // 0x142220b84: mov r9, qword ptr [rbp - 0x180]
    r9 = v4932;

    // 0x142220bc9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3652;

    // 0x142220be7: mov r12, qword ptr [rbp - 0x58]
    r12 = v5485;

    // 0x142220beb: add edx, r12d
    rdx = t2;

    // 0x142220bee: sub edx, r14d
    rdx = t2;

    // 0x142220bfb: mov rdi, r8
    rdi = v6868;

    // 0x142220c0a: sub edx, r11d
    rdx = t2;

    // 0x142220c13: mov rax, r15
    rax = v6701;

    // 0x142220c22: sub edx, esi
    rdx = t2;

    // 0x142220c2d: mov r15, r12
    r15 = v6919;

    // 0x142220c32: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4257;

    // 0x142220c39: lea r8d, [rdx + rsi]
    r8 = t2;

    // 0x142220c3d: sub r8d, ecx
    r8 = t2;

    // 0x142220c43: sub edx, ecx
    rdx = t2;

    // 0x142220c45: mov r12d, edx
    r12 = t2;

    // 0x142220c4c: mov r10, r8
    r10 = v7085;

    // 0x142220c4f: mov r14d, r10d
    r14 = t2;

    // 0x142220c52: sub r10d, edx
    r10 = t2;

    // 0x142220c60: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3673;

    // 0x142220c9d: mov rax, rdi
    rax = v6957;

    // 0x142220ca3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5393;

    // 0x142220cb0: mov r8, rdx
    r8 = v7287;

    // 0x142220cb3: mov rdx, rax
    rdx = v7278;

    // 0x142220cd5: mov rsi, r15
    rsi = v7071;

    // 0x142220cd8: shr esi, 0x1d
    rsi = t23;

    // 0x142220cdd: lea edx, [rdi + rsi]
    rdx = t23;

    // 0x142220ceb: sub dl, cl
    rdx = t24;

    // 0x142220cf0: sub dl, dil
    rdx = t24;

    // 0x142220cf9: mov eax, edx
    rax = t25;

    // 0x142220cfb: and al, cl
    rax = t26;

    // 0x142220cfd: add dl, cl
    rdx = t24;

    // 0x142220cff: add al, al
    rax = t26;

    // 0x142220d01: sub dl, al
    rdx = t24;

    // 0x142220d03: mov eax, edx
    rax = t27;

    // 0x142220d05: and al, 5
    rax = t28;

    // 0x142220d07: add al, al
    rax = t29;

    // 0x142220d09: sub dl, al
    rdx = t30;

    // 0x142220d0b: mov rax, qword ptr [rbp - 0x48]
    rax = v6682;

    // 0x142220d25: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6796;

    // 0x142220d39: mov r8, qword ptr [rbp - 0x178]
    r8 = v6834;

    // 0x142220d49: mov r15, qword ptr [rbp - 0x40]
    r15 = v6937;

    // 0x142220d5f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6998;

    // 0x142220d6f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7051;

    // 0x142220d79: and r14d, eax
    r14 = t31;

    // 0x142220d83: and r12d, eax
    r12 = t32;

    // 0x142220d8a: mov ecx, r10d
    rcx = t2;

    // 0x142220d8d: and ecx, eax
    rcx = t33;

    // 0x142220d9a: lea eax, [rdx + 0xb]
    rax = t34;

    // 0x142220d9d: and al, 0x1f
    rax = t35;

    // 0x142220d9f: add dl, 0xa
    rdx = t36;

    // 0x142220da2: and dl, 0x1f
    rdx = t37;

    // 0x142220da8: setne cl
    rcx = t38;

    // 0x142220dad: sbb cl, 0
    rcx = t39;

    // 0x142220db0: shl cl, 5
    rcx = t40;

    // 0x142220db3: or cl, al
    rcx = t41;

    // 0x142220dc7: mov eax, r10d
    rax = t2;

    // 0x142220dca: and eax, ecx
    rax = t42;

    // 0x142220dcc: add eax, eax
    rax = t43;

    // 0x142220dd3: add ecx, r10d
    rcx = t44;

    // 0x142220dd6: mov edx, ecx
    rdx = t44;

    // 0x142220dd8: sub ecx, eax
    rcx = t45;

    // 0x142220ded: and edx, ebx
    rdx = t46;

    // 0x142220df5: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v3736;

    // 0x142220e1a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3292;

    // 0x142220e2f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3758;

    // 0x142220e4c: mov rbx, r9
    rbx = v8024;

    // 0x142220e5e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7562;

    // 0x142220e83: mov r13, r8
    r13 = v7591;

    // 0x142220eab: mov r8, qword ptr [rbp - 0x78]
    r8 = v5667;

    // 0x142220eaf: add r8d, eax
    r8 = t12;

    // 0x142220eb2: sub r8d, edx
    r8 = t12;

    // 0x142220ed6: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3977;

    // 0x142220edd: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v4038;

    // 0x142220efb: mov r8, r13
    r8 = v8104;

    // 0x142220f24: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7648;

    // 0x142220f48: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5644;

    // 0x142220f57: mov r8, qword ptr [rbp - 0x40]
    r8 = v7612;

    // 0x142220f84: mov r11, qword ptr [rbp - 0x50]
    r11 = v7680;

    // 0x142220f8c: seta r8b
    r8 = t47;

    // 0x142220fa1: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v3835;

    // 0x142220fd4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7648;

    // 0x142221006: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7726;

    // 0x14222100d: seta r8b
    r8 = t48;

    // 0x14222103c: mov r10, qword ptr [rbp - 0x198]
    r10 = v4613;

    // 0x142221043: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8186;

    // 0x142221047: add r10d, edx
    r10 = t12;

    // 0x14222104a: add r10d, r12d
    r10 = t12;

    // 0x14222104d: sub r10d, r9d
    r10 = t12;

    // 0x142221050: sub r10d, r15d
    r10 = t12;

    // 0x142221053: add r10d, ebx
    r10 = t12;

    // 0x142221059: sub r10d, r13d
    r10 = t12;

    // 0x14222105c: sub r10d, esi
    r10 = t12;

    // 0x14222105f: mov eax, dword ptr [rbp - 0x40]
    rax = t49;

    // 0x142221062: add r10d, eax
    r10 = t50;

    // 0x142221065: sub r10d, r14d
    r10 = t50;

    // 0x142221068: sub r10d, ecx
    r10 = t50;

    // 0x14222106b: mov ebx, dword ptr [rbp - 0x7c]
    rbx = t31;

    // 0x142221074: adc r10w, 0
    r10 = t51;

    // 0x142221079: add edx, r12d
    rdx = t12;

    // 0x14222107c: sub edx, r9d
    rdx = t12;

    // 0x14222107f: sub edx, r15d
    rdx = t12;

    // 0x142221082: add edx, r11d
    rdx = t12;

    // 0x142221085: sub edx, r13d
    rdx = t12;

    // 0x142221088: sub edx, esi
    rdx = t12;

    // 0x14222108a: add edx, eax
    rdx = t52;

    // 0x14222108c: sub edx, r14d
    rdx = t52;

    // 0x14222108f: sub edx, ecx
    rdx = t52;

    // 0x142221091: sub r10d, r8d
    r10 = t53;

    // 0x142221094: sub edx, r8d
    rdx = t54;

    // 0x142221097: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7726;

    // 0x14222109b: shr ecx, 0x10
    rcx = t55;

    // 0x14222109e: sub edx, edi
    rdx = t54;

    // 0x1422210a0: lea ecx, [rcx + rdx*2]
    rcx = t56;

    // 0x1422210a9: mov esi, dword ptr [rbp - 0x98]
    rsi = t33;

    // 0x1422210af: mov edx, esi
    rdx = t33;

    // 0x1422210b1: shr edx, 0x10
    rdx = t57;

    // 0x1422210b6: mov r9d, esi
    r9 = t33;

    // 0x1422210b9: sbb r10w, di
    r10 = t58;

    // 0x1422210bd: sub r10d, ecx
    r10 = t59;

    // 0x1422210c0: lea esi, [rdx + r10*2]
    rsi = t60;

    // 0x1422210c9: mov eax, esi
    rax = t60;

    // 0x1422210cb: and eax, edx
    rax = t61;

    // 0x1422210cd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7878;

    // 0x1422210d9: and ecx, ebx
    rcx = t62;

    // 0x1422210db: mov ebx, dword ptr [rbp - 0x84]
    rbx = t46;

    // 0x1422210e3: mov r8, rcx
    r8 = v9094;

    // 0x1422210e6: adc ax, 0
    rax = t63;

    // 0x1422210ed: mov ecx, r10d
    rcx = t59;

    // 0x1422210f0: adc cx, 0
    rcx = t64;

    // 0x1422210f4: sub ecx, eax
    rcx = t65;

    // 0x1422210f6: shl ecx, 0x11
    rcx = t66;

    // 0x1422210f9: add r8d, ecx
    r8 = t67;

    // 0x1422210fc: add r8d, 0xa3c60000
    r8 = t68;

    // 0x142221103: mov cl, byte ptr [rbp - 0xa0]
    rcx = t69;

    // 0x142221109: shr r8d, cl
    r8 = t70;

    // 0x14222110c: mov rax, qword ptr [rbp - 0xe0]
    rax = v7129;

    // 0x142221113: lea ecx, [r8 + rax]
    rcx = t71;

    // 0x142221117: and eax, r8d
    rax = t72;

    // 0x14222111a: add eax, eax
    rax = t73;

    // 0x14222111c: mov edi, ecx
    rdi = t71;

    // 0x14222111e: sub ecx, eax
    rcx = t74;

    // 0x142221120: mov eax, r8d
    rax = t70;

    // 0x142221123: shr eax, 0x11
    rax = t75;

    // 0x142221126: add eax, r10d
    rax = t76;

    // 0x142221129: mov ebx, r8d
    rbx = t70;

    // 0x14222112c: shr r8d, 0x10
    r8 = t77;

    // 0x142221130: and r8d, esi
    r8 = t78;

    // 0x142221133: sub eax, r8d
    rax = t79;

    // 0x14222113c: and ebx, r9d
    rbx = t80;

    // 0x14222113f: and edi, r9d
    rdi = t81;

    // 0x142221148: and r11d, ecx
    r11 = t82;

    // 0x14222114b: mov esi, ecx
    rsi = t74;

    // 0x14222114d: and esi, r9d
    rsi = t83;

    // 0x142221150: add r11d, r11d
    r11 = t84;

    // 0x142221159: lea r8d, [rcx + r10]
    r8 = t85;

    // 0x14222115d: and r8d, r9d
    r8 = t86;

    // 0x142221166: neg r11d
    r11 = t87;

    // 0x14222116b: adc ax, 0
    rax = t88;

    // 0x14222116f: mov r9d, esi
    r9 = t83;

    // 0x142221172: shr r9d, 0x10
    r9 = t89;

    // 0x142221178: sbb ax, 0
    rax = t90;

    // 0x14222117c: add ecx, r11d
    rcx = t91;

    // 0x14222117f: add ecx, 0x1e657
    rcx = t92;

    // 0x142221185: lea esi, [r9 + rax*2]
    rsi = t93;

    // 0x142221189: and esi, edx
    rsi = t94;

    // 0x14222118b: and ecx, r14d
    rcx = t95;

    // 0x142221191: adc si, 0
    rsi = t96;

    // 0x142221198: adc ax, 0
    rax = t97;

    // 0x14222119c: sub eax, esi
    rax = t98;

    // 0x14222119e: add eax, 0x51e3
    rax = t99;

    // 0x1422211a3: mov edi, eax
    rdi = t99;

    // 0x1422211a5: shl edi, 0x11
    rdi = t100;

    // 0x1422211a8: or edi, ecx
    rdi = t101;

    // 0x1422211af: mov r14d, edi
    r14 = t101;

    // 0x1422211b2: and r14d, ecx
    r14 = t102;

    // 0x1422211ba: and edi, ecx
    rdi = t103;

    // 0x1422211bc: imul ebx, edi, 0x1bae
    rbx = t104;

    // 0x1422211c2: mov edx, ebx
    rdx = t104;

    // 0x1422211c4: shl edx, 0xf
    rdx = t105;

    // 0x1422211c7: shr r14d, 0xf
    r14 = t106;

    // 0x1422211cb: imul r9d, r14d, 0x3307
    r9 = t107;

    // 0x1422211d2: mov esi, r9d
    rsi = t107;

    // 0x1422211d5: shl esi, 0xf
    rsi = t108;

    // 0x1422211d8: imul r15d, edi, 0x3307
    r15 = t109;

    // 0x1422211df: add esi, r15d
    rsi = t110;

    // 0x1422211e2: lea r11d, [rsi + rdx]
    r11 = t111;

    // 0x1422211e6: add edx, esi
    rdx = t112;

    // 0x1422211e8: add edx, 0x12b05
    rdx = t113;

    // 0x1422211f1: mov r12d, esi
    r12 = t110;

    // 0x1422211f9: and r12d, ecx
    r12 = t114;

    // 0x1422211fc: mov r13d, r11d
    r13 = t111;

    // 0x1422211ff: and r13d, ecx
    r13 = t115;

    // 0x142221207: and r11d, ecx
    r11 = t116;

    // 0x14222120a: mov r8d, edx
    r8 = t113;

    // 0x14222120d: and r8d, ecx
    r8 = t117;

    // 0x142221210: mov r10d, r8d
    r10 = t117;

    // 0x142221213: shr r10d, 0xc
    r10 = t118;

    // 0x142221217: mov esi, r13d
    rsi = t115;

    // 0x14222121a: shr esi, 0x11
    rsi = t119;

    // 0x14222121d: imul r14d, r14d, 0x1bae
    r14 = t120;

    // 0x142221224: shr eax, 0xd
    rax = t121;

    // 0x142221227: and eax, 3
    rax = t122;

    // 0x14222122a: imul eax, eax, 0x3307
    rax = t123;

    // 0x142221230: shr ebx, 0xf
    rbx = t124;

    // 0x142221233: shr r9d, 0xf
    r9 = t125;

    // 0x14222123c: seta cl
    rcx = t126;

    // 0x142221245: mov r12, qword ptr [rbp - 0x60]
    r12 = v4694;

    // 0x142221249: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v4798;

    // 0x142221258: seta r15b
    r15 = t127;

    // 0x14222125c: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v4309;

    // 0x14222126c: add eax, edi
    rax = t128;

    // 0x14222126e: add eax, r14d
    rax = t129;

    // 0x142221271: add eax, ebx
    rax = t130;

    // 0x142221273: add eax, r9d
    rax = t131;

    // 0x142221276: add eax, ecx
    rax = t132;

    // 0x142221278: add eax, r15d
    rax = t133;

    // 0x14222127b: shl eax, 0xd
    rax = t134;

    // 0x142221281: adc si, 0
    rsi = t135;

    // 0x142221285: add esi, eax
    rsi = t136;

    // 0x14222128c: lea eax, [rsi + rdi]
    rax = t137;

    // 0x14222128f: mov ebx, eax
    rbx = t137;

    // 0x142221291: shl eax, 5
    rax = t138;

    // 0x142221294: or eax, r10d
    rax = t139;

    // 0x14222129d: and ebx, r11d
    rbx = t140;

    // 0x1422212a0: shr r8d, 0x10
    r8 = t141;

    // 0x1422212a4: lea ecx, [r8 + rsi*2]
    rcx = t142;

    // 0x1422212a8: add ecx, 0xc656
    rcx = t143;

    // 0x1422212ae: mov r8d, ebx
    r8 = t140;

    // 0x1422212b1: shr ebx, 0xb
    rbx = t144;

    // 0x1422212b4: and ebx, ecx
    rbx = t145;

    // 0x1422212b6: mov ecx, eax
    rcx = t139;

    // 0x1422212b8: mov edx, dword ptr [rbp - 8]
    rdx = t113;

    // 0x1422212bb: and ecx, edx
    rcx = t146;

    // 0x1422212bd: mov r10d, eax
    r10 = t139;

    // 0x1422212c0: add eax, edx
    rax = t147;

    // 0x1422212c2: add ecx, ecx
    rcx = t148;

    // 0x1422212c4: mov edx, eax
    rdx = t147;

    // 0x1422212c6: sub eax, ecx
    rax = t149;

    // 0x1422212cd: and r10d, ecx
    r10 = t150;

    // 0x1422212d0: shr r8d, 0xc
    r8 = t151;

    // 0x1422212d4: and edx, ecx
    rdx = t152;

    // 0x1422212d6: mov r9d, eax
    r9 = t149;

    // 0x1422212d9: and r9d, ecx
    r9 = t153;

    // 0x1422212df: adc bx, 0
    rbx = t154;

    // 0x1422212e6: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v5251;

    // 0x1422212ed: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5309;

    // 0x1422212fe: adc r8w, si
    r8 = t155;

    // 0x142221302: sub r8d, ebx
    r8 = t156;

    // 0x142221305: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2794;

    // 0x142221312: mov esi, eax
    rsi = t149;

    // 0x142221314: shl esi, 9
    rsi = t157;

    // 0x14222131a: or ecx, esi
    rcx = t158;

    // 0x14222131c: mov esi, eax
    rsi = t149;

    // 0x14222131e: shl esi, 8
    rsi = t159;

    // 0x142221321: add esi, r8d
    rsi = t160;

    // 0x142221324: shr r9d, 0x10
    r9 = t161;

    // 0x142221328: lea ebx, [r9 + r8*2]
    rbx = t162;

    // 0x14222132c: add ebx, 0x4656
    rbx = t163;

    // 0x142221332: and ebx, ecx
    rbx = t164;

    // 0x142221334: sub esi, ebx
    rsi = t165;

    // 0x142221336: mov ecx, esi
    rcx = t165;

    // 0x142221338: add ecx, edi
    rcx = t166;

    // 0x14222133a: shr ecx, 0xa
    rcx = t167;

    // 0x14222133d: and ecx, 0x1f
    rcx = t168;

    // 0x142221340: mov edi, ecx
    rdi = t168;

    // 0x142221342: and edi, eax
    rdi = t169;

    // 0x142221344: add edi, edi
    rdi = t170;

    // 0x142221346: add eax, ecx
    rax = t171;

    // 0x142221348: mov ebx, eax
    rbx = t171;

    // 0x14222134a: sub eax, edi
    rax = t172;

    // 0x142221351: and ebx, edx
    rbx = t173;

    // 0x142221355: adc si, 0x632b
    rsi = t174;

    // 0x14222135a: and eax, edx
    rax = t175;

    // 0x142221364: sbb si, 0
    rsi = t176;

    // 0x142221368: mov ecx, esi
    rcx = t177;

    // 0x14222136a: shl ecx, 0x11
    rcx = t178;

    // 0x14222136d: or ecx, eax
    rcx = t179;

    // 0x142221374: and eax, ecx
    rax = t180;

    // 0x142221376: and ecx, r11d
    rcx = t181;

    // 0x142221379: shr eax, 0xf
    rax = t182;

    // 0x14222137f: imul edi, eax, 0x10ad
    rdi = t183;

    // 0x142221385: mov r11d, edi
    r11 = t183;

    // 0x142221388: shl r11d, 0xf
    r11 = t184;

    // 0x14222138c: imul eax, ecx, 0x10ad
    rax = t185;

    // 0x142221395: add r11d, eax
    r11 = t186;

    // 0x142221398: mov ebx, r11d
    rbx = t186;

    // 0x1422213a0: and ebx, eax
    rbx = t187;

    // 0x1422213a2: imul r10d, ecx, 0x4842
    r10 = t188;

    // 0x1422213a9: mov r14d, r10d
    r14 = t188;

    // 0x1422213ac: shl r14d, 0xf
    r14 = t189;

    // 0x1422213b0: lea edx, [r11 + r14]
    rdx = t190;

    // 0x1422213b4: and eax, edx
    rax = t191;

    // 0x1422213be: add edx, eax
    rdx = t192;

    // 0x1422213c0: mov eax, edx
    rax = t192;

    // 0x1422213c2: and al, 8
    rax = t193;

    // 0x1422213c4: add al, al
    rax = t194;

    // 0x1422213c6: lea r15d, [rdx + 8]
    r15 = t195;

    // 0x1422213ca: mov ecx, r15d
    rcx = t195;

    // 0x1422213cd: add r15b, al
    r15 = t196;

    // 0x1422213d0: mov eax, edx
    rax = t192;

    // 0x1422213d2: and eax, r8d
    rax = t197;

    // 0x1422213d5: mov r8, rax
    r8 = v10417;

    // 0x1422213dc: mov r12d, edx
    r12 = t192;

    // 0x1422213df: and r12b, 0x1f
    r12 = t198;

    // 0x1422213e3: and cl, 0x1f
    rcx = t199;

    // 0x1422213e6: and r15b, 0x1f
    r15 = t200;

    // 0x1422213ea: mov r13d, edx
    r13 = t192;

    // 0x1422213ed: shr r13b, 5
    r13 = t201;

    // 0x1422213f4: adc r13b, 0
    r13 = t202;

    // 0x1422213fc: mov rax, qword ptr [rbp - 0x200]
    rax = v5080;

    // 0x14222140e: sbb r13b, 0
    r13 = t203;

    // 0x142221412: add r14d, r11d
    r14 = t204;

    // 0x142221415: add r14d, 0x9adf
    r14 = t205;

    // 0x14222141c: shl r13b, 5
    r13 = t206;

    // 0x142221420: or r13b, r15b
    r13 = t207;

    // 0x142221423: mov r11, qword ptr [rbp - 0x110]
    r11 = v3522;

    // 0x142221437: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x142221451: imul ecx, dword ptr [rbp - 0x30], 0x4842
    rcx = t208;

    // 0x142221458: shr esi, 0xd
    rsi = t209;

    // 0x14222145b: and esi, 3
    rsi = t210;

    // 0x14222145e: imul esi, esi, 0x10ad
    rsi = t211;

    // 0x142221464: add esi, ecx
    rsi = t212;

    // 0x142221466: shr r10d, 0xf
    r10 = t213;

    // 0x14222146a: add r10d, esi
    r10 = t214;

    // 0x14222146d: shr edi, 0xf
    rdi = t215;

    // 0x142221470: add edi, r10d
    rdi = t216;

    // 0x142221473: mov r12, qword ptr [rbp - 0x68]
    r12 = v2813;

    // 0x14222147f: mov ecx, r14d
    rcx = t205;

    // 0x142221488: and ecx, r9d
    rcx = t217;

    // 0x14222148b: and edx, 8
    rdx = t218;

    // 0x14222148e: add edx, edx
    rdx = t219;

    // 0x142221494: sub r14d, edx
    r14 = t220;

    // 0x142221497: mov eax, dword ptr [rbp - 0x60]
    rax = t191;

    // 0x14222149a: mov esi, eax
    rsi = t191;

    // 0x14222149c: shr esi, 0x11
    rsi = t221;

    // 0x1422214a5: seta r10b
    r10 = t222;

    // 0x1422214a9: add r10d, edi
    r10 = t223;

    // 0x1422214b0: seta dl
    rdx = t224;

    // 0x1422214b3: mov rax, qword ptr [rbp - 0x1e8]
    rax = v5781;

    // 0x1422214ba: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v5845;

    // 0x1422214c1: add eax, edi
    rax = t225;

    // 0x1422214c3: add eax, 0x2cde0000
    rax = t226;

    // 0x1422214cb: add edx, r10d
    rdx = t227;

    // 0x1422214ce: shl edx, 0xd
    rdx = t228;

    // 0x1422214d1: or edx, esi
    rdx = t229;

    // 0x1422214db: adc dx, 0
    rdx = t230;

    // 0x1422214e6: mov esi, edx
    rsi = t231;

    // 0x1422214e8: adc si, 0x27b9
    rsi = t232;

    // 0x1422214ed: and r14d, r9d
    r14 = t233;

    // 0x1422214f3: sbb si, 0
    rsi = t234;

    // 0x1422214f7: shl esi, 0x11
    rsi = t235;

    // 0x1422214fa: or esi, r14d
    rsi = t236;

    // 0x14222150a: mov rbx, r15
    rbx = v10558;

    // 0x14222151a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3470;

    // 0x142221521: mov r10, r11
    r10 = v10938;

    // 0x142221524: xor r10, r9
    r10 = t237;

    // 0x142221527: imul r10, r9
    r10 = t238;

    // 0x14222152b: mov rcx, r10
    rcx = v10949;

    // 0x14222152e: shr rcx, 0x3c
    rcx = t239;

    // 0x142221532: mov r8, r10
    r8 = v10949;

    // 0x142221535: shr r8, 0x20
    r8 = t240;

    // 0x142221539: shr r8, cl
    r8 = t241;

    // 0x142221549: mov rdx, rax
    rdx = v10980;

    // 0x14222154c: xor r8, r10
    r8 = t242;

    // 0x14222154f: imul r8, r9
    r8 = t243;

    // 0x14222155d: mov r9, r11
    r9 = v10938;

    // 0x142221560: mov r15, r11
    r15 = v10938;

    // 0x142221563: xor r9, rdi
    r9 = t244;

    // 0x142221566: imul r9, rdi
    r9 = t245;

    // 0x14222156a: mov rcx, r9
    rcx = v11014;

    // 0x14222156d: shr rcx, 0x3c
    rcx = t246;

    // 0x142221571: mov rax, r9
    rax = v11014;

    // 0x142221574: shr rax, 0x20
    rax = t247;

    // 0x142221578: shr rax, cl
    rax = t248;

    // 0x142221585: xor r11, r10
    r11 = t249;

    // 0x142221588: imul r11, r10
    r11 = t250;

    // 0x14222158c: mov rcx, r11
    rcx = v11052;

    // 0x14222158f: shr rcx, 0x3c
    rcx = t251;

    // 0x142221593: mov r14, r11
    r14 = v11052;

    // 0x142221596: shr r14, 0x20
    r14 = t252;

    // 0x14222159a: shr r14, cl
    r14 = t253;

    // 0x14222159d: xor rax, r9
    rax = t254;

    // 0x1422215a0: imul rax, rdi
    rax = t255;

    // 0x1422215a4: xor r14, r11
    r14 = t256;

    // 0x1422215a7: imul r14, r10
    r14 = t257;

    // 0x1422215b3: mov r12, rbx
    r12 = v10926;

    // 0x1422215c8: xor rax, r8
    rax = t258;

    // 0x1422215d9: add rdi, rax
    rdi = t259;

    // 0x1422215dc: xor r14, r8
    r14 = t260;

    // 0x1422215eb: xor r9, r14
    r9 = t261;

    // 0x1422215ee: setne al
    rax = t262;

    // 0x1422215ff: mov r11, r15
    r11 = v11005;

    // 0x142221602: xor r11, r10
    r11 = t263;

    // 0x142221605: imul r11, r10
    r11 = t264;

    // 0x142221609: mov rcx, r11
    rcx = v11219;

    // 0x14222160c: shr rcx, 0x3c
    rcx = t265;

    // 0x142221610: mov r14, r11
    r14 = v11219;

    // 0x142221613: shr r14, 0x20
    r14 = t266;

    // 0x142221617: shr r14, cl
    r14 = t267;

    // 0x14222161a: mov rax, qword ptr [rbp - 0x208]
    rax = v5529;

    // 0x142221625: mov edx, dword ptr [rbp - 0x10]
    rdx = t226;

    // 0x14222162b: xor r14, r11
    r14 = t268;

    // 0x14222162e: imul r14, r10
    r14 = t269;

    // 0x142221632: xor r14, r8
    r14 = t270;

    // 0x142221641: xor rcx, r14
    rcx = t271;

    // 0x142221644: setne al
    rax = t272;

    // 0x142221650: or rcx, r9
    rcx = t273;

    // 0x142221653: sete bl
    rbx = t274;

    // 0x142221660: mov r10, r15
    r10 = v11005;

    // 0x142221663: xor r10, r9
    r10 = t275;

    // 0x142221666: imul r10, r9
    r10 = t276;

    // 0x14222166a: mov rcx, r10
    rcx = v11335;

    // 0x14222166d: shr rcx, 0x3c
    rcx = t277;

    // 0x142221671: mov r11, r10
    r11 = v11335;

    // 0x142221674: shr r11, 0x20
    r11 = t278;

    // 0x142221678: shr r11, cl
    r11 = t279;

    // 0x142221685: mov rax, qword ptr [rbp - 0x1f0]
    rax = v6211;

    // 0x14222168c: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v6561;

    // 0x142221697: xor r11, r10
    r11 = t280;

    // 0x14222169a: imul r11, r9
    r11 = t281;

    // 0x14222169e: xor r11, r8
    r11 = t282;

    // 0x1422216b0: setne al
    rax = t283;

    // 0x1422216bf: sete al
    rax = t284;

    // 0x1422216c2: and eax, ebx
    rax = t285;

    // 0x1422216c4: mov r14, rax
    r14 = v11434;

    // 0x1422216d5: mov r15, qword ptr [rbp - 0x220]
    r15 = v3626;

    // 0x1422216dc: mov r10, r15
    r10 = v11456;

    // 0x1422216df: xor r10, r9
    r10 = t286;

    // 0x1422216e2: imul r10, r9
    r10 = t287;

    // 0x1422216e6: mov rcx, r10
    rcx = v11467;

    // 0x1422216e9: shr rcx, 0x3c
    rcx = t288;

    // 0x1422216ed: mov r8, r10
    r8 = v11467;

    // 0x1422216f0: shr r8, 0x20
    r8 = t289;

    // 0x1422216f4: shr r8, cl
    r8 = t290;

    // 0x1422216f7: xor r8, r10
    r8 = t291;

    // 0x142221704: mov rbx, r15
    rbx = v11456;

    // 0x142221707: xor rbx, r11
    rbx = t292;

    // 0x14222170a: imul rbx, r11
    rbx = t293;

    // 0x14222170e: mov rcx, rbx
    rcx = v11514;

    // 0x142221711: shr rcx, 0x3c
    rcx = t294;

    // 0x142221715: mov r10, rbx
    r10 = v11514;

    // 0x142221718: shr r10, 0x20
    r10 = t295;

    // 0x14222171c: shr r10, cl
    r10 = t296;

    // 0x14222171f: imul r8, r9
    r8 = t297;

    // 0x142221723: xor r10, rbx
    r10 = t298;

    // 0x142221726: imul r10, r11
    r10 = t299;

    // 0x14222172a: xor r10, r8
    r10 = t300;

    // 0x142221737: mov r11, r15
    r11 = v11456;

    // 0x14222173a: xor r11, r9
    r11 = t301;

    // 0x14222173d: imul r11, r9
    r11 = t302;

    // 0x142221741: mov rcx, r11
    rcx = v11576;

    // 0x142221744: shr rcx, 0x3c
    rcx = t303;

    // 0x142221748: mov rbx, r11
    rbx = v11576;

    // 0x14222174b: shr rbx, 0x20
    rbx = t304;

    // 0x14222174f: shr rbx, cl
    rbx = t305;

    // 0x14222175c: xor rax, r10
    rax = t306;

    // 0x14222175f: mov rdx, rax
    rdx = v11607;

    // 0x142221769: xor rbx, r11
    rbx = t307;

    // 0x14222176c: imul rbx, r9
    rbx = t308;

    // 0x142221770: xor rbx, r8
    rbx = t309;

    // 0x14222177d: xor r10, rbx
    r10 = t310;

    // 0x142221787: imul rdi, r14
    rdi = t311;

    // 0x14222178e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5905;

    // 0x1422217a5: sub r9, rdi
    r9 = t312;

    // 0x1422217a8: imul r9, rcx
    r9 = v11693;

    // 0x1422217ac: mov rcx, rdx
    rcx = v11614;

    // 0x1422217af: or rcx, r10
    rcx = t313;

    // 0x1422217b2: sete bl
    rbx = t314;

    // 0x1422217bf: mov r11, r15
    r11 = v11456;

    // 0x1422217c2: xor r11, r10
    r11 = t315;

    // 0x1422217c5: imul r11, r10
    r11 = t316;

    // 0x1422217c9: mov rcx, r11
    rcx = v11727;

    // 0x1422217cc: shr rcx, 0x3c
    rcx = t317;

    // 0x1422217d0: mov r14, r11
    r14 = v11727;

    // 0x1422217d3: shr r14, 0x20
    r14 = t318;

    // 0x1422217d7: shr r14, cl
    r14 = t319;

    // 0x1422217de: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7534;

    // 0x1422217e6: mov rdx, qword ptr [rbp - 8]
    rdx = v10656;

    // 0x1422217ed: xor r14, r11
    r14 = t320;

    // 0x1422217f0: imul r14, r10
    r14 = t321;

    // 0x1422217f4: and al, bl
    rax = t322;

    // 0x1422217f6: xor r14, r8
    r14 = t323;

    // 0x142221803: xor rcx, r14
    rcx = t324;

    // 0x142221812: sete cl
    rcx = t325;

    // 0x142221815: movzx eax, al
    rax = t326;

    // 0x142221818: and ecx, eax
    rcx = t327;

    // 0x14222181a: mov r13, rcx
    r13 = v11827;

    // 0x142221827: mov rsi, r15
    rsi = v11456;

    // 0x14222182a: xor rsi, rax
    rsi = t328;

    // 0x14222182d: imul rsi, rax
    rsi = t329;

    // 0x142221831: mov rcx, rsi
    rcx = v11847;

    // 0x142221834: shr rcx, 0x3c
    rcx = t330;

    // 0x142221838: mov rdx, rsi
    rdx = v11847;

    // 0x14222183b: shr rdx, 0x20
    rdx = t331;

    // 0x14222183f: shr rdx, cl
    rdx = t332;

    // 0x142221842: xor rdx, rsi
    rdx = t333;

    // 0x142221845: imul rdx, rax
    rdx = t334;

    // 0x142221849: xor rdx, r8
    rdx = t335;

    // 0x14222184c: add r9, rdi
    r9 = t336;

    // 0x14222184f: sub rdx, r9
    rdx = t337;

    // 0x14222185c: add r15, rdx
    r15 = t338;

    // 0x14222185f: imul r15, r13
    r15 = t339;

    // 0x142221863: add r15, r9
    r15 = t340;

    // 0x142221870: mov rax, qword ptr [rbp - 0x228]
    rax = v3483;

    // 0x142221877: mov rdi, rax
    rdi = v11934;

    // 0x142221881: mov rcx, rdi
    rcx = v11945;

    // 0x142221888: mov rsi, rdi
    rsi = v11945;

    // 0x14222189c: mov r9, rax
    r9 = v11934;

    // 0x1422218a6: mov rcx, r9
    rcx = v11985;

    // 0x1422218ad: mov r10, r9
    r10 = v11985;

    // 0x1422218b4: shr r10, cl
    r10 = v12000;

    // 0x1422218df: mov r8, rax
    r8 = v11934;

    // 0x1422218e9: mov rcx, r8
    rcx = v12063;

    // 0x1422218f0: mov r9, r8
    r9 = v12063;

    // 0x14222191b: mov r9, rax
    r9 = v11934;

    // 0x142221925: mov rcx, r9
    rcx = v12130;

    // 0x14222192c: mov r10, r9
    r10 = v12130;

    // 0x142221950: mov r8, qword ptr [rbp - 0x210]
    r8 = v5968;

    // 0x142221967: sub rdx, r15
    rdx = t341;

    // 0x142221984: mov r14, rcx
    r14 = v12242;

    // 0x14222199c: mov rcx, rax
    rcx = v12271;

    // 0x1422219a3: mov r8, rax
    r8 = v12271;

    // 0x1422219be: mov rcx, r8
    rcx = v12311;

    // 0x1422219c1: sub rcx, r15
    rcx = t342;

    // 0x1422219c4: sub rcx, rdx
    rcx = v12331;

    // 0x1422219d1: add rdi, rcx
    rdi = t343;

    // 0x1422219de: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3673;

    // 0x1422219e5: mov r8, rbx
    r8 = v12359;

    // 0x1422219e8: xor r8, rsi
    r8 = v12357;

    // 0x1422219ef: mov rcx, r8
    rcx = v12370;

    // 0x1422219f6: mov r10, r8
    r10 = v12370;

    // 0x1422219fd: shr r10, cl
    r10 = v12385;

    // 0x142221a0d: mov r11, rbx
    r11 = v12359;

    // 0x142221a10: xor r11, r9
    r11 = v12406;

    // 0x142221a17: mov rcx, r11
    rcx = v12417;

    // 0x142221a1e: mov r8, r11
    r8 = v12417;

    // 0x142221a40: mov r9, rbx
    r9 = v12359;

    // 0x142221a43: xor r9, rsi
    r9 = v12468;

    // 0x142221a4a: mov rcx, r9
    rcx = v12479;

    // 0x142221a51: mov r11, r9
    r11 = v12479;

    // 0x142221a83: mov r8, r12
    r8 = v11118;

    // 0x142221a86: mov rax, qword ptr [rbp - 0x68]
    rax = v2813;

    // 0x142221a99: add r8, r15
    r8 = v11924;

    // 0x142221aa6: sub r14, r8
    r14 = t344;

    // 0x142221ac1: mov rax, rbx
    rax = v12359;

    // 0x142221ac4: xor rax, r9
    rax = v12612;

    // 0x142221acb: mov rcx, rax
    rcx = v12623;

    // 0x142221ad2: mov r11, rax
    r11 = v12623;

    // 0x142221b01: mov r11, rcx
    r11 = v12686;

    // 0x142221b0e: xor rbx, rax
    rbx = v12695;

    // 0x142221b15: mov rcx, rbx
    rcx = v12704;

    // 0x142221b1c: mov r9, rbx
    r9 = v12704;

    // 0x142221b34: mov rax, r9
    rax = v12744;

    // 0x142221b37: sub rax, r15
    rax = t345;

    // 0x142221b3a: sub rax, rdx
    rax = v12764;

    // 0x142221b3d: sub rax, rdi
    rax = v12772;

    // 0x142221b40: sub rax, r14
    rax = v12780;

    // 0x142221b4d: add rcx, rax
    rcx = t346;

    // 0x142221b50: add r8, qword ptr [rbp - 0x168]
    r8 = t347;

    // 0x142221b57: add r8, r14
    r8 = v12806;

    // 0x142221b64: add rax, r8
    rax = t348;

    // 0x142221b6b: add rax, rcx
    rax = v12824;

    // 0x142221b7f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3457;

    // 0x142221b86: imul rcx, rdx
    rcx = t349;

    // 0x142221b8a: mov rax, qword ptr [rbp - 0x230]
    rax = v3496;

    // 0x142221b91: sub rcx, rax
    rcx = t350;

    // 0x142221b94: mov r10, qword ptr [rbp - 0x60]
    r10 = v11434;

    // 0x142221b98: imul rcx, r10
    rcx = t351;

    // 0x142221b9c: add rcx, rax
    rcx = t352;

    // 0x142221ba6: mov rax, r13
    rax = v11834;

    // 0x142221ba9: mov r14, qword ptr [rbp - 0x10]
    r14 = v11673;

    // 0x142221bad: or rax, r14
    rax = t353;

    // 0x142221bb0: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3561;

    // 0x142221bb7: sub rsi, rcx
    rsi = t354;

    // 0x142221bba: imul rsi, rax
    rsi = t355;

    // 0x142221bbe: mov rax, rdx
    rax = v12857;

    // 0x142221bc1: sub rax, rcx
    rax = t356;

    // 0x142221bc4: add rcx, rsi
    rcx = t357;

    // 0x142221bc7: sub rax, rsi
    rax = t358;

    // 0x142221bca: mov rsi, rax
    rsi = v12941;

    // 0x142221bcd: mov r9, qword ptr [rbp - 8]
    r9 = v12559;

    // 0x142221bd1: mov rdx, r9
    rdx = v12951;

    // 0x142221bd4: mov r8, qword ptr [rbp - 0x30]
    r8 = v12214;

    // 0x142221bd8: or rdx, r8
    rdx = v12955;

    // 0x142221bdb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12242;

    // 0x142221bdf: or rdx, rdi
    rdx = v12964;

    // 0x142221be2: mov rax, r11
    rax = v12693;

    // 0x142221be5: or rax, rdx
    rax = v12966;

    // 0x142221bec: add rsi, rcx
    rsi = v12933;

    // 0x142221c00: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3470;

    // 0x142221c07: imul rcx, rbx
    rcx = t359;

    // 0x142221c0b: mov rax, qword ptr [rbp - 0x158]
    rax = v3613;

    // 0x142221c12: sub rcx, rax
    rcx = t360;

    // 0x142221c15: mov rsi, r10
    rsi = v12873;

    // 0x142221c18: imul rcx, r10
    rcx = t361;

    // 0x142221c1c: add rcx, rax
    rcx = t362;

    // 0x142221c1f: or r14, r8
    r14 = v12900;

    // 0x142221c22: mov r10, r14
    r10 = v13037;

    // 0x142221c25: or r10, r9
    r10 = v13044;

    // 0x142221c28: mov r8, r13
    r8 = v11834;

    // 0x142221c2b: or r8, rdi
    r8 = v13053;

    // 0x142221c2e: mov r9, r8
    r9 = v13055;

    // 0x142221c31: or r9, r10
    r9 = t363;

    // 0x142221c3e: mov rax, rbx
    rax = v13007;

    // 0x142221c41: imul rdi, rbx
    rdi = t364;

    // 0x142221c45: sub rax, rcx
    rax = t365;

    // 0x142221c48: imul rax, r9
    rax = t366;

    // 0x142221c53: sub rdi, rcx
    rdi = t367;

    // 0x142221c56: add rcx, rax
    rcx = t368;

    // 0x142221c59: sub rdi, rax
    rdi = t369;

    // 0x142221c5c: mov rbx, r11
    rbx = v12693;

    // 0x142221c63: add rdi, rcx
    rdi = v13110;

    // 0x142221c77: mov rax, qword ptr [rbp - 0x238]
    rax = v3548;

    // 0x142221c7e: imul rcx, rax
    rcx = t370;

    // 0x142221c82: mov r11, rsi
    r11 = v13023;

    // 0x142221c85: mov r13, rsi
    r13 = v13023;

    // 0x142221c88: imul r11, rax
    r11 = t371;

    // 0x142221c8c: mov rsi, rax
    rsi = v13153;

    // 0x142221c99: imul rax, r11
    rax = t372;

    // 0x142221c9d: add rax, rcx
    rax = t373;

    // 0x142221caa: imul r15, r11
    r15 = t374;

    // 0x142221cb8: imul r11, rsi
    r11 = t375;

    // 0x142221cc6: imul rcx, rsi
    rcx = t376;

    // 0x142221cca: add r11, r15
    r11 = t377;

    // 0x142221ccd: add rcx, r15
    rcx = t378;

    // 0x142221cd0: imul r11, r9
    r11 = t379;

    // 0x142221cd4: add rax, r11
    rax = t380;

    // 0x142221cd7: sub rcx, r11
    rcx = t381;

    // 0x142221cde: mov r9, rbx
    r9 = v13126;

    // 0x142221ce1: add rcx, rax
    rcx = v13221;

    // 0x142221ceb: mov rax, qword ptr [rbp - 0x90]
    rax = v11800;

    // 0x142221cf2: or rax, qword ptr [rbp - 0x98]
    rax = t382;

    // 0x142221cfc: mov cl, byte ptr [rbp - 0x11]
    rcx = t383;

    // 0x142221d02: or rax, qword ptr [rbp - 0xc0]
    rax = t384;

    // 0x142221d09: setne al
    rax = t385;

    // 0x142221d0c: or al, cl
    rax = t385;

    // 0x142221d0e: and al, r12b
    rax = t386;

    // 0x142221d11: movzx r12d, al
    r12 = t387;

    // 0x142221d15: or r12, rdx
    r12 = v13307;

    // 0x142221d22: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2792;

    // 0x142221d37: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3639;

    // 0x142221d3e: imul rsi, rcx
    rsi = t388;

    // 0x142221d42: sub rsi, rdx
    rsi = v13328;

    // 0x142221d45: imul rsi, r13
    rsi = t389;

    // 0x142221d49: add rsi, rdx
    rsi = v13340;

    // 0x142221d4c: mov rax, qword ptr [rbp - 0x218]
    rax = v6454;

    // 0x142221d56: imul rdx, r12
    rdx = t390;

    // 0x142221d5d: sub rbx, rdx
    rbx = t391;

    // 0x142221d64: add rbx, rdx
    rbx = v13362;

    // 0x142221d67: add rbx, rax
    rbx = t392;

    // 0x142221d6a: mov rax, qword ptr [rbp - 0x70]
    rax = v11195;

    // 0x142221d6e: or rax, qword ptr [rbp - 0xa0]
    rax = t393;

    // 0x142221d75: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11295;

    // 0x142221d7c: or rdx, rax
    rdx = t394;

    // 0x142221d7f: or rdx, r10
    rdx = t395;

    // 0x142221d82: or rdx, r8
    rdx = t396;

    // 0x142221d85: or rdx, r9
    rdx = v13427;

    // 0x142221d88: mov rax, rdx
    rax = v13434;

    // 0x142221d95: imul rdx, rax
    rdx = t397;

    // 0x142221da3: add r15, rdx
    r15 = t398;

    // 0x142221da6: imul r15, qword ptr [rbp - 0x248]
    r15 = t399;

    // 0x142221db8: mov rax, qword ptr [rbp - 0x250]
    rax = v3587;

    // 0x142221dc3: mov r11, r13
    r11 = v13161;

    // 0x142221dd8: add rdx, r10
    rdx = v13467;

    // 0x142221ddb: or r8, r14
    r8 = t400;

    // 0x142221e15: add rax, r11
    rax = v13506;

    // 0x142221e18: add r14, r10
    r14 = v13500;

    // 0x142221e1b: add rax, r10
    rax = v13522;

    // 0x142221e1e: mov r10, rcx
    r10 = v13326;

    // 0x142221e21: sub r10, rsi
    r10 = t401;

    // 0x142221e24: imul r10, r8
    r10 = t402;

    // 0x142221e2c: sub rax, r8
    rax = v13538;

    // 0x142221e3c: add rdx, r8
    rdx = v13560;

    // 0x142221e3f: sub r14, r8
    r14 = v13530;

    // 0x142221e47: add rdx, r11
    rdx = v13598;

    // 0x142221e4a: sub r14, r11
    r14 = v13590;

    // 0x142221e51: add r14, rdx
    r14 = v13602;

    // 0x142221e5e: mov rcx, qword ptr [rbp - 0x258]
    rcx = v3600;

    // 0x142221e69: mov r8, r13
    r8 = v13161;

    // 0x142221e7e: add r11, rdx
    r11 = v13634;

    // 0x142221e9d: add r12, rdx
    r12 = v13660;

    // 0x142221ea0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v13064;

    // 0x142221ea7: or rdi, r9
    rdi = v13678;

    // 0x142221eae: add rdi, r11
    rdi = v13650;

    // 0x142221ebb: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3613;

    // 0x142221ec2: imul r8, rcx
    r8 = t403;

    // 0x142221eca: add r8, rcx
    r8 = v13701;

    // 0x142221ecd: add r10, rsi
    r10 = t404;

    // 0x142221ed0: mov rax, qword ptr [rbp - 0x50]
    rax = v10839;

    // 0x142221ed4: lea edx, [rax + 0x27b9]
    rdx = t405;

    // 0x142221eda: mov eax, edx
    rax = t405;

    // 0x142221edc: shl eax, 0x11
    rax = t406;

    // 0x142221edf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10417;

    // 0x142221ee3: lea r11d, [rax + rcx]
    r11 = t407;

    // 0x142221ee7: add r11d, 8
    r11 = t408;

    // 0x142221eeb: mov eax, r11d
    rax = t408;

    // 0x142221eee: sub eax, dword ptr [rbp - 0x78]
    rax = t409;

    // 0x142221ef6: and eax, ecx
    rax = t410;

    // 0x142221ef8: and r11d, ecx
    r11 = t411;

    // 0x142221f02: setb r12b
    r12 = t412;

    // 0x142221f0a: mov edx, r12d
    rdx = t413;

    // 0x142221f0d: adc edx, 0
    rdx = t414;

    // 0x142221f13: mov ecx, edx
    rcx = t414;

    // 0x142221f15: sbb ecx, 0
    rcx = t415;

    // 0x142221f18: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11103;

    // 0x142221f28: mov r11, rcx
    r11 = v13827;

    // 0x142221f2b: shl r11, 0x1f
    r11 = t416;

    // 0x142221f2f: or rax, r11
    rax = t417;

    // 0x142221f34: sete r11b
    r11 = t418;

    // 0x142221f38: and r12b, r11b
    r12 = t419;

    // 0x142221f3d: mov r11, qword ptr [rbp - 0x240]
    r11 = v2673;

    // 0x142221f44: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12836;

    // 0x142221f4e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12986;

    // 0x142221f59: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13132;

    // 0x142221f64: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13243;

    // 0x142221f95: sbb r12b, 0
    r12 = t420;

    // 0x142221fa3: and rax, rcx
    rax = t421;

    // 0x142221fa6: movzx ecx, r12b
    rcx = t422;

    // 0x142221faa: shl rcx, 0x3e
    rcx = t423;

    // 0x142221fae: or rax, rcx
    rax = t424;

    // 0x142221fbb: imul rcx, rax
    rcx = t425;

    // 0x142221fc9: imul rax, qword ptr [rbp - 0x160]
    rax = t426;

    // 0x142221fd1: sub rcx, r10
    rcx = t427;

    // 0x142221fd4: mov rsi, qword ptr [rbp - 8]
    rsi = v12559;

    // 0x142221fdc: sub rax, r10
    rax = t428;

    // 0x142221fdf: add r10, rcx
    r10 = v13719;

    // 0x142221fe2: sub rax, rcx
    rax = v14058;

    // 0x142221fe5: mov rbx, r9
    rbx = v13241;

    // 0x142221fec: add rax, r10
    rax = v14066;

    // 0x142222000: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11144;

    // 0x142222004: sub rax, rcx
    rax = t429;

    // 0x142222007: mov r8, qword ptr [rbp - 0x30]
    r8 = v12214;

    // 0x14222200f: add rax, rcx
    rax = v14109;

    // 0x142222012: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12311;

    // 0x142222019: sub rdx, rax
    rdx = t430;

    // 0x142222026: add rcx, rdx
    rcx = t431;

    // 0x142222029: mov r9, qword ptr [rbp - 0x48]
    r9 = v12242;

    // 0x142222031: add rcx, rax
    rcx = v14125;

    // 0x14222203e: sub rax, rcx
    rax = t432;

    // 0x142222045: mov r10, rsi
    r10 = v14052;

    // 0x142222048: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12744;

    // 0x14222204c: sub rdx, rcx
    rdx = t433;

    // 0x14222204f: sub rdx, rax
    rdx = v14185;

    // 0x142222052: mov rsi, rdx
    rsi = v14193;

    // 0x14222205f: add rdx, rsi
    rdx = t434;

    // 0x142222062: add rcx, qword ptr [rbp - 0x168]
    rcx = t435;

    // 0x142222069: add rcx, rax
    rcx = v14213;

    // 0x142222076: add rax, rcx
    rax = t436;

    // 0x14222207d: add rax, rdx
    rax = v14231;

    // 0x142222091: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11434;

    // 0x142222095: imul rax, rcx
    rax = t437;

    // 0x1422220a3: imul rdx, rcx
    rdx = t438;

    // 0x1422220b1: add rcx, rdx
    rcx = t439;

    // 0x1422220b4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v14278;

    // 0x1422220b9: sub rdx, rcx
    rdx = t440;

    // 0x1422220c6: add rsi, rdx
    rsi = t441;

    // 0x1422220c9: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t442;

    // 0x1422220d1: sub rdx, rsi
    rdx = t443;

    // 0x1422220de: add rdi, rdx
    rdi = t444;

    // 0x1422220e5: sub rdx, rdi
    rdx = v14312;

    // 0x1422220f2: add r8, rdx
    r8 = t445;

    // 0x1422220f9: sub rdx, r8
    rdx = v14334;

    // 0x142222106: add r9, rdx
    r9 = t446;

    // 0x14222210d: sub rdx, r9
    rdx = v14356;

    // 0x14222211a: add r10, rdx
    r10 = t447;

    // 0x142222121: add rax, qword ptr [rbp - 0x170]
    rax = t448;

    // 0x142222128: add rax, rcx
    rax = t449;

    // 0x14222212b: add rax, rsi
    rax = t450;

    // 0x14222212e: add rax, rdi
    rax = v14416;

    // 0x142222131: add rax, r8
    rax = v14424;

    // 0x142222134: add rax, r9
    rax = v14432;

    // 0x142222137: add rax, r10
    rax = v14440;

    // 0x142222144: add rcx, rax
    rcx = t451;

    // 0x142222147: add rcx, r13
    rcx = t452;

    // 0x14222214a: mov r12, r11
    r12 = v13888;

    // 0x142222154: pop rbp
    rbp = v2057;

    // 0x140437601: mov rsp, r12
    rsp = v14474;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13903;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13916;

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
    r9 = v13929;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13394;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13459;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13622;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13691;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13711;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14088;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437611: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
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
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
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
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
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
    *(uint8_t*)0x7fff001feecf = t474;
    *(uint8_t*)0x7fff001feece = t475;
    *(uint8_t*)0x7fff001feecd = t476;
    *(uint8_t*)0x7fff001feecc = t477;
    *(uint8_t*)0x7fff001feecb = t478;
    *(uint8_t*)0x7fff001feeca = t479;
    *(uint8_t*)0x7fff001feec9 = t480;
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
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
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
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t495;
    *(uint8_t*)0x7fff001fef3e = t496;
    *(uint8_t*)0x7fff001fef3d = t497;
    *(uint8_t*)0x7fff001fef3c = t498;
    *(uint8_t*)0x7fff001fef3b = t499;
    *(uint8_t*)0x7fff001fef3a = t500;
    *(uint8_t*)0x7fff001fef39 = t501;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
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
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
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
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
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
    *(uint8_t*)0x7fff001fefb7 = t530;
    *(uint8_t*)0x7fff001fefb6 = t531;
    *(uint8_t*)0x7fff001fefb5 = t532;
    *(uint8_t*)0x7fff001fefb4 = t533;
    *(uint8_t*)0x7fff001fefb3 = t534;
    *(uint8_t*)0x7fff001fefb2 = t535;
    *(uint8_t*)0x7fff001fefb1 = t536;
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

    // 0x14042ea1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423ba536: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423ba547: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222002e: push rbp
    *(uint8_t*)0x7fff001fee37 = t509;
    *(uint8_t*)0x7fff001fee36 = t510;
    *(uint8_t*)0x7fff001fee35 = t511;
    *(uint8_t*)0x7fff001fee34 = t512;
    *(uint8_t*)0x7fff001fee33 = t513;
    *(uint8_t*)0x7fff001fee32 = t514;
    *(uint8_t*)0x7fff001fee31 = t515;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142220055: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb9a6deeef201c74c;

    // 0x1422200e3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2937;

    // 0x142220108: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x14222012d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3021;

    // 0x142220141: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x142220155: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3060;

    // 0x142220163: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3089;

    // 0x14222016a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2813;

    // 0x14222017b: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142220193: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14222019b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1422201a3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3148;

    // 0x1422201bc: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422201e4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3292;

    // 0x14222020b: cmp r8d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220220: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222022e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3248;

    // 0x142220246: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xd5;
    *(uint8_t*)0x7fff001fecce = 0x33;
    *(uint8_t*)0x7fff001feccd = 0xe0;
    *(uint8_t*)0x7fff001feccc = 0x90;
    *(uint8_t*)0x7fff001feccb = 0x22;
    *(uint8_t*)0x7fff001fecca = 0x6d;
    *(uint8_t*)0x7fff001fecc9 = 0xae;
    *(uint64_t*)0x7fff001fecc8 = v3444;

    // 0x142220252: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t537;
    *(uint8_t*)0x7fff001fed1e = t538;
    *(uint8_t*)0x7fff001fed1d = t539;
    *(uint8_t*)0x7fff001fed1c = t540;
    *(uint8_t*)0x7fff001fed1b = t541;
    *(uint8_t*)0x7fff001fed1a = t542;
    *(uint8_t*)0x7fff001fed19 = t543;
    *(uint64_t*)0x7fff001fed18 = v3457;

    // 0x14222025e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t544;
    *(uint8_t*)0x7fff001fed5e = t545;
    *(uint8_t*)0x7fff001fed5d = t546;
    *(uint8_t*)0x7fff001fed5c = t547;
    *(uint8_t*)0x7fff001fed5b = t548;
    *(uint8_t*)0x7fff001fed5a = t549;
    *(uint8_t*)0x7fff001fed59 = t550;
    *(uint64_t*)0x7fff001fed58 = v3470;

    // 0x14222026a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x60;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x4;
    *(uint64_t*)0x7fff001fec08 = v3483;

    // 0x142220276: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t551;
    *(uint8_t*)0x7fff001fec06 = t552;
    *(uint8_t*)0x7fff001fec05 = t553;
    *(uint8_t*)0x7fff001fec04 = t554;
    *(uint8_t*)0x7fff001fec03 = t555;
    *(uint8_t*)0x7fff001fec02 = t556;
    *(uint8_t*)0x7fff001fec01 = t557;
    *(uint64_t*)0x7fff001fec00 = v3496;

    // 0x142220285: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t558;
    *(uint8_t*)0x7fff001fedde = t559;
    *(uint8_t*)0x7fff001feddd = t560;
    *(uint8_t*)0x7fff001feddc = t561;
    *(uint8_t*)0x7fff001feddb = t562;
    *(uint8_t*)0x7fff001fedda = t563;
    *(uint8_t*)0x7fff001fedd9 = t564;
    *(uint64_t*)0x7fff001fedd8 = v3509;

    // 0x142220291: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3522;

    // 0x1422202a0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v3535;

    // 0x1422202af: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t565;
    *(uint8_t*)0x7fff001febfe = t566;
    *(uint8_t*)0x7fff001febfd = t567;
    *(uint8_t*)0x7fff001febfc = t568;
    *(uint8_t*)0x7fff001febfb = t569;
    *(uint8_t*)0x7fff001febfa = t570;
    *(uint8_t*)0x7fff001febf9 = t571;
    *(uint64_t*)0x7fff001febf8 = v3548;

    // 0x1422202be: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t572;
    *(uint8_t*)0x7fff001fed36 = t573;
    *(uint8_t*)0x7fff001fed35 = t574;
    *(uint8_t*)0x7fff001fed34 = t575;
    *(uint8_t*)0x7fff001fed33 = t576;
    *(uint8_t*)0x7fff001fed32 = t577;
    *(uint8_t*)0x7fff001fed31 = t578;
    *(uint64_t*)0x7fff001fed30 = v3561;

    // 0x1422202cd: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t579;
    *(uint8_t*)0x7fff001febee = t580;
    *(uint8_t*)0x7fff001febed = t581;
    *(uint8_t*)0x7fff001febec = t582;
    *(uint8_t*)0x7fff001febeb = t583;
    *(uint8_t*)0x7fff001febea = t584;
    *(uint8_t*)0x7fff001febe9 = t585;
    *(uint64_t*)0x7fff001febe8 = v3574;

    // 0x1422202dc: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3587;

    // 0x1422202eb: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3600;

    // 0x1422202fa: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t586;
    *(uint8_t*)0x7fff001fecde = t587;
    *(uint8_t*)0x7fff001fecdd = t588;
    *(uint8_t*)0x7fff001fecdc = t589;
    *(uint8_t*)0x7fff001fecdb = t590;
    *(uint8_t*)0x7fff001fecda = t591;
    *(uint8_t*)0x7fff001fecd9 = t592;
    *(uint64_t*)0x7fff001fecd8 = v3613;

    // 0x142220309: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t593;
    *(uint8_t*)0x7fff001fec16 = t594;
    *(uint8_t*)0x7fff001fec15 = t595;
    *(uint8_t*)0x7fff001fec14 = t596;
    *(uint8_t*)0x7fff001fec13 = t597;
    *(uint8_t*)0x7fff001fec12 = t598;
    *(uint8_t*)0x7fff001fec11 = t599;
    *(uint64_t*)0x7fff001fec10 = v3626;

    // 0x142220318: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t600;
    *(uint8_t*)0x7fff001fecd6 = t601;
    *(uint8_t*)0x7fff001fecd5 = t602;
    *(uint8_t*)0x7fff001fecd4 = t603;
    *(uint8_t*)0x7fff001fecd3 = t604;
    *(uint8_t*)0x7fff001fecd2 = t605;
    *(uint8_t*)0x7fff001fecd1 = t606;
    *(uint64_t*)0x7fff001fecd0 = v3639;

    // 0x142220323: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3652;

    // 0x142220343: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3669;

    // 0x14222034d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3673;

    // 0x142220361: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3736;

    // 0x142220371: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3758;

    // 0x14222037e: mov dword ptr [rbp - 0x14c], edx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x14222039e: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3835;

    // 0x1422203d4: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422203db: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422203f3: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0xe7;
    *(uint64_t*)0x7fff001fec80 = v3977;

    // 0x1422203fc: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220401: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xe772;

    // 0x14222040f: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4038;

    // 0x142220423: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220439: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220461: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14222047c: mov qword ptr [rbp - 0x240], r12
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xee;
    *(uint64_t*)0x7fff001febf0 = v2673;

    // 0x1422204ab: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4257;

    // 0x1422204ce: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4309;

    // 0x1422204ec: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x142220509: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4396;

    // 0x142220525: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4278;

    // 0x14222052f: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142220535: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220577: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222057e: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220586: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142220594: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4613;

    // 0x1422205a7: mov dword ptr [rbp - 0x144], edi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1422205c5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4694;

    // 0x1422205cb: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205d6: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205e9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205f7: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4798;

    // 0x14222060d: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x14;

    // 0x142220629: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222066d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4932;

    // 0x14222068c: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x14222069d: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1422206a8: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1422206be: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5080;

    // 0x1422206d1: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1422206de: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14222070a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222071e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220731: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1;
    *(uint8_t*)0x7fff001fec69 = 0x7c;
    *(uint64_t*)0x7fff001fec68 = v5251;

    // 0x142220738: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222073e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x17c3a;

    // 0x14222074c: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5309;

    // 0x142220764: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x142220778: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220793: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fee0f = 0x1b;
    *(uint8_t*)0x7fff001fee0e = 0xe;
    *(uint8_t*)0x7fff001fee0d = 0x52;
    *(uint8_t*)0x7fff001fee0c = 0x26;
    *(uint64_t*)0x7fff001fee08 = v5405;

    // 0x1422207d0: imul r12d, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1422207df: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t608;
    *(uint8_t*)0x7fff001fedde = t609;
    *(uint8_t*)0x7fff001feddd = t610;
    *(uint8_t*)0x7fff001feddc = t611;
    *(uint8_t*)0x7fff001feddb = t612;
    *(uint8_t*)0x7fff001fedda = t613;
    *(uint8_t*)0x7fff001fedd9 = t614;
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x1422207eb: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5529;

    // 0x1422207f7: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5393;

    // 0x142220804: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x14222080a: and eax, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x14222080f: and ecx, 0x7fffc360
    *(bytes<0>*)<sym> = t616;

    // 0x142220815: add ecx, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x142220817: neg ecx
    *(bytes<0>*)<sym> = t618;

    // 0x142220819: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t619;

    // 0x14222081c: add edi, 0xc360
    *(bytes<0>*)<sym> = t620;

    // 0x142220822: lea ecx, [rdx + 0xc360]
    *(bytes<0>*)<sym> = t621;

    // 0x142220828: and edx, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x14222082b: and ecx, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x142220837: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5644;

    // 0x142220841: shr esi, 0x11
    *(bytes<0>*)<sym> = t623;

    // 0x142220847: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t624;
    *(uint8_t*)0x7fff001fedbe = t625;
    *(uint8_t*)0x7fff001fedbd = t626;
    *(uint8_t*)0x7fff001fedbc = t627;
    *(uint8_t*)0x7fff001fedbb = t628;
    *(uint8_t*)0x7fff001fedba = t629;
    *(uint8_t*)0x7fff001fedb9 = t630;
    *(uint64_t*)0x7fff001fedb8 = v5667;

    // 0x142220851: mov dword ptr [rbp - 0x128], esi
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14222085a: shr r8d, 0x10
    *(bytes<0>*)<sym> = t631;

    // 0x14222085e: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = t632;
    *(uint8_t*)0x7fff001fecfa = t633;
    *(uint8_t*)0x7fff001fecf9 = t634;
    *(uint8_t*)0x7fff001fecf8 = t635;
    *(uint32_t*)0x7fff001fecf8 = v5705;

    // 0x142220868: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222086e: cmp eax, r9d
    *(bytes<0>*)<sym> = v5575;

    // 0x142220878: sub r9d, esi
    *(bytes<0>*)<sym> = t636;

    // 0x14222087e: and eax, 0x166f
    *(bytes<0>*)<sym> = t637;

    // 0x142220883: and edi, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x142220886: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t639;
    *(uint8_t*)0x7fff001fec4e = t640;
    *(uint8_t*)0x7fff001fec4d = t641;
    *(uint8_t*)0x7fff001fec4c = t642;
    *(uint8_t*)0x7fff001fec4b = t643;
    *(uint8_t*)0x7fff001fec4a = t644;
    *(uint8_t*)0x7fff001fec49 = t645;
    *(uint64_t*)0x7fff001fec48 = v5781;

    // 0x14222088f: cmp edi, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x142220895: cmp ecx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x142220897: lea eax, [rsi + rax*2]
    *(bytes<0>*)<sym> = t648;

    // 0x14222089f: sub r9d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1422208a2: shl r9d, 0x11
    *(bytes<0>*)<sym> = t650;

    // 0x1422208a6: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t651;
    *(uint8_t*)0x7fff001fec56 = t652;
    *(uint8_t*)0x7fff001fec55 = t653;
    *(uint8_t*)0x7fff001fec54 = t654;
    *(uint8_t*)0x7fff001fec53 = t655;
    *(uint8_t*)0x7fff001fec52 = t656;
    *(uint8_t*)0x7fff001fec51 = t657;
    *(uint64_t*)0x7fff001fec50 = v5845;

    // 0x1422208c7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2436db884efffda1;

    // 0x1422208ca: setb byte ptr [rbp - 0x11]
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x1422208da: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2436db884efffda2;

    // 0x1422208e3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5905;

    // 0x142220917: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe85ba620d5efa7ee;

    // 0x142220920: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5968;

    // 0x14222095b: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x14222097b: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422209dc: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x74;
    *(uint8_t*)0x7fff001fec46 = 0x8f;
    *(uint8_t*)0x7fff001fec45 = 0x7c;
    *(uint8_t*)0x7fff001fec44 = 0x2f;
    *(uint8_t*)0x7fff001fec43 = 0x38;
    *(uint8_t*)0x7fff001fec42 = 0x4a;
    *(uint8_t*)0x7fff001fec41 = 0xfc;
    *(uint64_t*)0x7fff001fec40 = v6211;

    // 0x142220a6e: cmp r14, rdi
    *(bytes<0>*)<sym> = v6379;

    // 0x142220a78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220a8c: mov qword ptr [rbp - 0x218], r13
    *(uint8_t*)0x7fff001fec1f = 0x7;
    *(uint8_t*)0x7fff001fec1e = 0x4e;
    *(uint8_t*)0x7fff001fec1d = 0xd7;
    *(uint8_t*)0x7fff001fec1c = 0x7e;
    *(uint8_t*)0x7fff001fec1b = 0xd1;
    *(uint8_t*)0x7fff001fec1a = 0x9d;
    *(uint8_t*)0x7fff001fec19 = 0x35;
    *(uint64_t*)0x7fff001fec18 = v6454;

    // 0x142220aec: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x7;
    *(uint8_t*)0x7fff001fec66 = 0x4e;
    *(uint8_t*)0x7fff001fec65 = 0xd7;
    *(uint8_t*)0x7fff001fec64 = 0x7e;
    *(uint8_t*)0x7fff001fec63 = 0xd1;
    *(uint8_t*)0x7fff001fec62 = 0x9d;
    *(uint8_t*)0x7fff001fec61 = 0x35;
    *(uint64_t*)0x7fff001fec60 = v6561;

    // 0x142220afc: cmp edx, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220b0f: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220b3c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6682;

    // 0x142220b7b: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142220b9a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6796;

    // 0x142220ba5: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x142220bb0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6834;

    // 0x142220bf4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6937;

    // 0x142220c0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6998;

    // 0x142220c26: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7051;

    // 0x142220c40: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint32_t*)0x7fff001fedc0 = v5484;

    // 0x142220cd8: shr esi, 0x1d
    *(bytes<0>*)<sym> = t658;

    // 0x142220cf9: mov eax, edx
    *(bytes<0>*)<sym> = t659;

    // 0x142220d03: mov eax, edx
    *(bytes<0>*)<sym> = t660;

    // 0x142220d14: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7534;

    // 0x142220d2b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7562;

    // 0x142220d50: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7612;

    // 0x142220d65: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7648;

    // 0x142220d69: and dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142220d75: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7680;

    // 0x142220d79: and r14d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x142220d7c: mov dword ptr [rbp - 0x7c], r14d
    *(uint8_t*)0x7fff001fedb7 = t661;
    *(uint8_t*)0x7fff001fedb6 = t662;
    *(uint8_t*)0x7fff001fedb5 = t663;
    *(uint8_t*)0x7fff001fedb4 = t664;
    *(uint32_t*)0x7fff001fedb4 = v7698;

    // 0x142220d80: and dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t665;
    *(uint8_t*)0x7fff001fedc2 = t666;
    *(uint8_t*)0x7fff001fedc1 = t667;
    *(uint32_t*)0x7fff001fedc0 = t615;

    // 0x142220d83: and r12d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x142220d86: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t668;
    *(uint8_t*)0x7fff001fedde = t669;
    *(uint8_t*)0x7fff001feddd = t670;
    *(uint8_t*)0x7fff001feddc = t671;
    *(uint8_t*)0x7fff001feddb = t672;
    *(uint8_t*)0x7fff001fedda = t673;
    *(uint8_t*)0x7fff001fedd9 = t674;
    *(uint64_t*)0x7fff001fedd8 = v7726;

    // 0x142220d8d: and ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x142220d8f: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t675;
    *(uint8_t*)0x7fff001fed9a = t676;
    *(uint8_t*)0x7fff001fed99 = t677;
    *(uint32_t*)0x7fff001fed98 = v7746;

    // 0x142220d9a: lea eax, [rdx + 0xb]
    *(bytes<0>*)<sym> = t678;

    // 0x142220da5: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t679;

    // 0x142220dab: cmp dl, al
    *(bytes<0>*)<sym> = t680;

    // 0x142220dc0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t681;
    *(uint8_t*)0x7fff001fed56 = t682;
    *(uint8_t*)0x7fff001fed55 = t683;
    *(uint8_t*)0x7fff001fed54 = t684;
    *(uint8_t*)0x7fff001fed53 = t612;
    *(uint8_t*)0x7fff001fed52 = t613;
    *(uint8_t*)0x7fff001fed51 = t614;
    *(uint64_t*)0x7fff001fed50 = v7129;

    // 0x142220dca: and eax, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x142220dcc: add eax, eax
    *(bytes<0>*)<sym> = t686;

    // 0x142220dd3: add ecx, r10d
    *(bytes<0>*)<sym> = t687;

    // 0x142220dd8: sub ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x142220dda: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t689;
    *(uint8_t*)0x7fff001fed4e = t690;
    *(uint8_t*)0x7fff001fed4d = t691;
    *(uint8_t*)0x7fff001fed4c = t692;
    *(uint8_t*)0x7fff001fed4b = t693;
    *(uint8_t*)0x7fff001fed4a = t694;
    *(uint8_t*)0x7fff001fed49 = t695;
    *(uint64_t*)0x7fff001fed48 = v7878;

    // 0x142220ded: and edx, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x142220def: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = t697;
    *(uint8_t*)0x7fff001fedae = t698;
    *(uint8_t*)0x7fff001fedad = t699;
    *(uint8_t*)0x7fff001fedac = t700;
    *(uint32_t*)0x7fff001fedac = v7913;

    // 0x142220e0b: cmp dword ptr [rbp - 0x80], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e12: mov dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142220e51: cmp dword ptr [rbp - 0x12c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e62: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e72: cmp dword ptr [rbp - 0x124], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e80: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220eb5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t701;
    *(uint8_t*)0x7fff001fedbe = t702;
    *(uint8_t*)0x7fff001fedbd = t703;
    *(uint8_t*)0x7fff001fedbc = t704;
    *(uint8_t*)0x7fff001fedbb = t628;
    *(uint8_t*)0x7fff001fedba = t629;
    *(uint8_t*)0x7fff001fedb9 = t630;
    *(uint64_t*)0x7fff001fedb8 = v8186;

    // 0x142220ebb: cmp dword ptr [rbp - 0x130], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220ec5: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142220ecd: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220ed3: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142220eee: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0xe7;
    *(uint8_t*)0x7fff001feda8 = 0x72;
    *(uint32_t*)0x7fff001feda8 = 0xa6fee772;

    // 0x142220f08: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142220f2f: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220f36: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142220f3e: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220f88: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t705;

    // 0x142220f90: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = t706;

    // 0x142220f97: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222100a: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t707;

    // 0x14222105f: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t706;

    // 0x142221062: add r10d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x14222106e: cmp ebx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = v7698;

    // 0x14222108a: add edx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x142221091: sub r10d, r8d
    *(bytes<0>*)<sym> = t709;

    // 0x142221094: sub edx, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x14222109b: shr ecx, 0x10
    *(bytes<0>*)<sym> = t711;

    // 0x1422210a0: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t712;

    // 0x1422210b1: shr edx, 0x10
    *(bytes<0>*)<sym> = t713;

    // 0x1422210b4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422210bd: sub r10d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x1422210c0: lea esi, [rdx + r10*2]
    *(bytes<0>*)<sym> = t715;

    // 0x1422210cb: and eax, edx
    *(bytes<0>*)<sym> = t716;

    // 0x1422210d9: and ecx, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x1422210e1: cmp ebx, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x1422210ea: cmp ebx, r9d
    *(bytes<0>*)<sym> = t719;

    // 0x1422210f4: sub ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1422210f6: shl ecx, 0x11
    *(bytes<0>*)<sym> = t721;

    // 0x1422210f9: add r8d, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x1422210fc: add r8d, 0xa3c60000
    *(bytes<0>*)<sym> = t723;

    // 0x142221109: shr r8d, cl
    *(bytes<0>*)<sym> = t724;

    // 0x142221113: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t725;

    // 0x142221117: and eax, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x14222111a: add eax, eax
    *(bytes<0>*)<sym> = t727;

    // 0x14222111e: sub ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x142221123: shr eax, 0x11
    *(bytes<0>*)<sym> = t729;

    // 0x142221126: add eax, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x14222112c: shr r8d, 0x10
    *(bytes<0>*)<sym> = t731;

    // 0x142221130: and r8d, esi
    *(bytes<0>*)<sym> = t732;

    // 0x142221133: sub eax, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x14222113c: and ebx, r9d
    *(bytes<0>*)<sym> = t734;

    // 0x14222113f: and edi, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x142221148: and r11d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x14222114d: and esi, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x142221150: add r11d, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x142221159: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t739;

    // 0x14222115d: and r8d, r9d
    *(bytes<0>*)<sym> = t740;

    // 0x142221166: neg r11d
    *(bytes<0>*)<sym> = t741;

    // 0x142221169: cmp edi, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x142221172: shr r9d, 0x10
    *(bytes<0>*)<sym> = t743;

    // 0x142221176: cmp edi, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14222117c: add ecx, r11d
    *(bytes<0>*)<sym> = t745;

    // 0x14222117f: add ecx, 0x1e657
    *(bytes<0>*)<sym> = t746;

    // 0x142221185: lea esi, [r9 + rax*2]
    *(bytes<0>*)<sym> = t747;

    // 0x142221189: and esi, edx
    *(bytes<0>*)<sym> = t748;

    // 0x14222118b: and ecx, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x14222118e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x142221195: cmp r8d, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x14222119c: sub eax, esi
    *(bytes<0>*)<sym> = t752;

    // 0x14222119e: add eax, 0x51e3
    *(bytes<0>*)<sym> = t753;

    // 0x1422211a5: shl edi, 0x11
    *(bytes<0>*)<sym> = t754;

    // 0x1422211a8: or edi, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x1422211b2: and r14d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x1422211ba: and edi, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x1422211bc: imul ebx, edi, 0x1bae
    *(bytes<0>*)<sym> = t758;

    // 0x1422211c4: shl edx, 0xf
    *(bytes<0>*)<sym> = t759;

    // 0x1422211c7: shr r14d, 0xf
    *(bytes<0>*)<sym> = t760;

    // 0x1422211cb: imul r9d, r14d, 0x3307
    *(bytes<0>*)<sym> = t761;

    // 0x1422211d5: shl esi, 0xf
    *(bytes<0>*)<sym> = t762;

    // 0x1422211d8: imul r15d, edi, 0x3307
    *(bytes<0>*)<sym> = t763;

    // 0x1422211df: add esi, r15d
    *(bytes<0>*)<sym> = t764;

    // 0x1422211e2: lea r11d, [rsi + rdx]
    *(bytes<0>*)<sym> = t765;

    // 0x1422211e6: add edx, esi
    *(bytes<0>*)<sym> = t766;

    // 0x1422211e8: add edx, 0x12b05
    *(bytes<0>*)<sym> = t767;

    // 0x1422211ee: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t768;
    *(uint8_t*)0x7fff001fee2a = t769;
    *(uint8_t*)0x7fff001fee29 = t770;
    *(uint32_t*)0x7fff001fee28 = v9567;

    // 0x1422211f9: and r12d, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x1422211ff: and r13d, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x142221207: and r11d, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x14222120d: and r8d, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x142221213: shr r10d, 0xc
    *(bytes<0>*)<sym> = t775;

    // 0x14222121a: shr esi, 0x11
    *(bytes<0>*)<sym> = t776;

    // 0x14222121d: imul r14d, r14d, 0x1bae
    *(bytes<0>*)<sym> = t777;

    // 0x142221224: shr eax, 0xd
    *(bytes<0>*)<sym> = t778;

    // 0x142221227: and eax, 3
    *(bytes<0>*)<sym> = t779;

    // 0x14222122a: imul eax, eax, 0x3307
    *(bytes<0>*)<sym> = t780;

    // 0x142221230: shr ebx, 0xf
    *(bytes<0>*)<sym> = t781;

    // 0x142221233: shr r9d, 0xf
    *(bytes<0>*)<sym> = t782;

    // 0x142221239: cmp r15d, r12d
    *(bytes<0>*)<sym> = t783;

    // 0x142221242: cmp r12d, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x14222126c: add eax, edi
    *(bytes<0>*)<sym> = t785;

    // 0x14222126e: add eax, r14d
    *(bytes<0>*)<sym> = t786;

    // 0x142221271: add eax, ebx
    *(bytes<0>*)<sym> = t787;

    // 0x142221273: add eax, r9d
    *(bytes<0>*)<sym> = t788;

    // 0x142221276: add eax, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x142221278: add eax, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x14222127b: shl eax, 0xd
    *(bytes<0>*)<sym> = t791;

    // 0x14222127e: cmp r8d, r11d
    *(bytes<0>*)<sym> = t792;

    // 0x142221285: add esi, eax
    *(bytes<0>*)<sym> = t793;

    // 0x14222128c: lea eax, [rsi + rdi]
    *(bytes<0>*)<sym> = t794;

    // 0x142221291: shl eax, 5
    *(bytes<0>*)<sym> = t795;

    // 0x142221294: or eax, r10d
    *(bytes<0>*)<sym> = t796;

    // 0x14222129d: and ebx, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x1422212a0: shr r8d, 0x10
    *(bytes<0>*)<sym> = t798;

    // 0x1422212a4: lea ecx, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t799;

    // 0x1422212a8: add ecx, 0xc656
    *(bytes<0>*)<sym> = t800;

    // 0x1422212b1: shr ebx, 0xb
    *(bytes<0>*)<sym> = t801;

    // 0x1422212b4: and ebx, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x1422212bb: and ecx, edx
    *(bytes<0>*)<sym> = t803;

    // 0x1422212c0: add eax, edx
    *(bytes<0>*)<sym> = t804;

    // 0x1422212c2: add ecx, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x1422212c6: sub eax, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x1422212cd: and r10d, ecx
    *(bytes<0>*)<sym> = t807;

    // 0x1422212d0: shr r8d, 0xc
    *(bytes<0>*)<sym> = t808;

    // 0x1422212d4: and edx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1422212d9: and r9d, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x1422212dc: cmp edx, r9d
    *(bytes<0>*)<sym> = t811;

    // 0x1422212e3: cmp edx, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x1422212fb: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x80c77c3a;

    // 0x142221302: sub r8d, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x142221314: shl esi, 9
    *(bytes<0>*)<sym> = t814;

    // 0x14222131a: or ecx, esi
    *(bytes<0>*)<sym> = t815;

    // 0x14222131e: shl esi, 8
    *(bytes<0>*)<sym> = t816;

    // 0x142221321: add esi, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x142221324: shr r9d, 0x10
    *(bytes<0>*)<sym> = t818;

    // 0x142221328: lea ebx, [r9 + r8*2]
    *(bytes<0>*)<sym> = t819;

    // 0x14222132c: add ebx, 0x4656
    *(bytes<0>*)<sym> = t820;

    // 0x142221332: and ebx, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x142221334: sub esi, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x142221338: add ecx, edi
    *(bytes<0>*)<sym> = t823;

    // 0x14222133a: shr ecx, 0xa
    *(bytes<0>*)<sym> = t824;

    // 0x14222133d: and ecx, 0x1f
    *(bytes<0>*)<sym> = t825;

    // 0x142221342: and edi, eax
    *(bytes<0>*)<sym> = t826;

    // 0x142221344: add edi, edi
    *(bytes<0>*)<sym> = t827;

    // 0x142221346: add eax, ecx
    *(bytes<0>*)<sym> = t828;

    // 0x14222134a: sub eax, edi
    *(bytes<0>*)<sym> = t829;

    // 0x142221351: and ebx, edx
    *(bytes<0>*)<sym> = t830;

    // 0x142221353: cmp ebx, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x14222135a: and eax, edx
    *(bytes<0>*)<sym> = t832;

    // 0x142221362: cmp ebx, eax
    *(bytes<0>*)<sym> = t833;

    // 0x142221368: mov ecx, esi
    *(bytes<0>*)<sym> = t834;

    // 0x14222136a: shl ecx, 0x11
    *(bytes<0>*)<sym> = t835;

    // 0x14222136d: or ecx, eax
    *(bytes<0>*)<sym> = t836;

    // 0x142221374: and eax, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x142221376: and ecx, r11d
    *(bytes<0>*)<sym> = t838;

    // 0x142221379: shr eax, 0xf
    *(bytes<0>*)<sym> = t839;

    // 0x14222137c: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t840;
    *(uint8_t*)0x7fff001fee02 = t841;
    *(uint8_t*)0x7fff001fee01 = t842;
    *(uint32_t*)0x7fff001fee00 = v10277;

    // 0x14222137f: imul edi, eax, 0x10ad
    *(bytes<0>*)<sym> = t843;

    // 0x142221388: shl r11d, 0xf
    *(bytes<0>*)<sym> = t844;

    // 0x14222138c: imul eax, ecx, 0x10ad
    *(bytes<0>*)<sym> = t845;

    // 0x142221392: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t846;
    *(uint8_t*)0x7fff001fee22 = t847;
    *(uint8_t*)0x7fff001fee21 = t848;
    *(uint32_t*)0x7fff001fee20 = v10307;

    // 0x142221395: add r11d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x1422213a0: and ebx, eax
    *(bytes<0>*)<sym> = t850;

    // 0x1422213a2: imul r10d, ecx, 0x4842
    *(bytes<0>*)<sym> = t851;

    // 0x1422213ac: shl r14d, 0xf
    *(bytes<0>*)<sym> = t852;

    // 0x1422213b0: lea edx, [r11 + r14]
    *(bytes<0>*)<sym> = t853;

    // 0x1422213b4: and eax, edx
    *(bytes<0>*)<sym> = t854;

    // 0x1422213b6: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t855;
    *(uint8_t*)0x7fff001fedd2 = t856;
    *(uint8_t*)0x7fff001fedd1 = t857;
    *(uint32_t*)0x7fff001fedd0 = v10358;

    // 0x1422213be: add edx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1422213c6: lea r15d, [rdx + 8]
    *(bytes<0>*)<sym> = t859;

    // 0x1422213d2: and eax, r8d
    *(bytes<0>*)<sym> = t860;

    // 0x1422213d8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t861;
    *(uint8_t*)0x7fff001fedde = t862;
    *(uint8_t*)0x7fff001feddd = t863;
    *(uint8_t*)0x7fff001feddc = t864;
    *(uint8_t*)0x7fff001feddb = t865;
    *(uint8_t*)0x7fff001fedda = t866;
    *(uint8_t*)0x7fff001fedd9 = t867;
    *(uint64_t*)0x7fff001fedd8 = v10417;

    // 0x1422213f1: cmp cl, r12b
    *(bytes<0>*)<sym> = t868;

    // 0x14222140b: cmp cl, r15b
    *(bytes<0>*)<sym> = t869;

    // 0x142221412: add r14d, r11d
    *(bytes<0>*)<sym> = t870;

    // 0x142221415: add r14d, 0x9adf
    *(bytes<0>*)<sym> = t871;

    // 0x142221451: imul ecx, dword ptr [rbp - 0x30], 0x4842
    *(bytes<0>*)<sym> = t872;

    // 0x142221458: shr esi, 0xd
    *(bytes<0>*)<sym> = t873;

    // 0x14222145b: and esi, 3
    *(bytes<0>*)<sym> = t874;

    // 0x14222145e: imul esi, esi, 0x10ad
    *(bytes<0>*)<sym> = t875;

    // 0x142221464: add esi, ecx
    *(bytes<0>*)<sym> = t876;

    // 0x142221466: shr r10d, 0xf
    *(bytes<0>*)<sym> = t877;

    // 0x14222146a: add r10d, esi
    *(bytes<0>*)<sym> = t878;

    // 0x14222146d: shr edi, 0xf
    *(bytes<0>*)<sym> = t879;

    // 0x142221470: add edi, r10d
    *(bytes<0>*)<sym> = t880;

    // 0x14222147b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10656;

    // 0x142221488: and ecx, r9d
    *(bytes<0>*)<sym> = t881;

    // 0x14222148b: and edx, 8
    *(bytes<0>*)<sym> = t882;

    // 0x14222148e: add edx, edx
    *(bytes<0>*)<sym> = t883;

    // 0x142221490: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t884;
    *(uint8_t*)0x7fff001fedbe = t885;
    *(uint8_t*)0x7fff001fedbd = t886;
    *(uint8_t*)0x7fff001fedbc = t887;
    *(uint8_t*)0x7fff001fedbb = t888;
    *(uint8_t*)0x7fff001fedba = t889;
    *(uint8_t*)0x7fff001fedb9 = t890;
    *(uint64_t*)0x7fff001fedb8 = v10692;

    // 0x142221494: sub r14d, edx
    *(bytes<0>*)<sym> = t891;

    // 0x14222149c: shr esi, 0x11
    *(bytes<0>*)<sym> = t892;

    // 0x1422214a2: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = t893;

    // 0x1422214a9: add r10d, edi
    *(bytes<0>*)<sym> = t894;

    // 0x1422214ae: cmp ebx, eax
    *(bytes<0>*)<sym> = t895;

    // 0x1422214c1: add eax, edi
    *(bytes<0>*)<sym> = t896;

    // 0x1422214c3: add eax, 0x2cde0000
    *(bytes<0>*)<sym> = t897;

    // 0x1422214c8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t898;
    *(uint8_t*)0x7fff001fee22 = t899;
    *(uint8_t*)0x7fff001fee21 = t900;
    *(uint32_t*)0x7fff001fee20 = v10788;

    // 0x1422214cb: add edx, r10d
    *(bytes<0>*)<sym> = t901;

    // 0x1422214ce: shl edx, 0xd
    *(bytes<0>*)<sym> = t902;

    // 0x1422214d1: or edx, esi
    *(bytes<0>*)<sym> = t903;

    // 0x1422214d8: cmp r8d, eax
    *(bytes<0>*)<sym> = t904;

    // 0x1422214df: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t905;
    *(uint8_t*)0x7fff001fede6 = t906;
    *(uint8_t*)0x7fff001fede5 = t907;
    *(uint8_t*)0x7fff001fede4 = t908;
    *(uint8_t*)0x7fff001fede3 = t909;
    *(uint8_t*)0x7fff001fede2 = t910;
    *(uint8_t*)0x7fff001fede1 = t911;
    *(uint64_t*)0x7fff001fede0 = v10839;

    // 0x1422214e3: cmp ecx, 8
    *(bytes<0>*)<sym> = t912;

    // 0x1422214e6: mov esi, edx
    *(bytes<0>*)<sym> = t913;

    // 0x1422214ed: and r14d, r9d
    *(bytes<0>*)<sym> = t914;

    // 0x1422214f0: cmp ecx, r14d
    *(bytes<0>*)<sym> = t915;

    // 0x1422214f7: shl esi, 0x11
    *(bytes<0>*)<sym> = t916;

    // 0x1422214fa: or esi, r14d
    *(bytes<0>*)<sym> = t917;

    // 0x1422215af: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11103;

    // 0x1422215c5: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x99;
    *(uint8_t*)0x7fff001fedf9 = 0x29;
    *(uint32_t*)0x7fff001fedf8 = 0x809929c3;

    // 0x1422215cb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t918;
    *(uint8_t*)0x7fff001fee16 = t919;
    *(uint8_t*)0x7fff001fee15 = t920;
    *(uint8_t*)0x7fff001fee14 = t921;
    *(uint8_t*)0x7fff001fee13 = t922;
    *(uint8_t*)0x7fff001fee12 = t923;
    *(uint8_t*)0x7fff001fee11 = t924;
    *(uint64_t*)0x7fff001fee10 = v11144;

    // 0x1422215f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11195;

    // 0x142221628: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fee0b = t898;
    *(uint8_t*)0x7fff001fee0a = t899;
    *(uint8_t*)0x7fff001fee09 = t900;
    *(uint32_t*)0x7fff001fee08 = v10788;

    // 0x142221647: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11295;

    // 0x142221693: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v11368;

    // 0x1422216ad: cmp r11, rcx
    *(bytes<0>*)<sym> = t925;

    // 0x1422216b3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11416;

    // 0x1422216c2: and eax, ebx
    *(bytes<0>*)<sym> = t926;

    // 0x1422216c7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t927;
    *(uint8_t*)0x7fff001fedd6 = t928;
    *(uint8_t*)0x7fff001fedd5 = t929;
    *(uint8_t*)0x7fff001fedd4 = t930;
    *(uint8_t*)0x7fff001fedd3 = t931;
    *(uint8_t*)0x7fff001fedd2 = t932;
    *(uint8_t*)0x7fff001fedd1 = t933;
    *(uint64_t*)0x7fff001fedd0 = v11434;

    // 0x142221762: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t934;
    *(uint8_t*)0x7fff001fed76 = t935;
    *(uint8_t*)0x7fff001fed75 = t936;
    *(uint8_t*)0x7fff001fed74 = t937;
    *(uint8_t*)0x7fff001fed73 = t938;
    *(uint8_t*)0x7fff001fed72 = t939;
    *(uint8_t*)0x7fff001fed71 = t940;
    *(uint64_t*)0x7fff001fed70 = v11607;

    // 0x142221780: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t941;
    *(uint8_t*)0x7fff001fed9e = t942;
    *(uint8_t*)0x7fff001fed9d = t943;
    *(uint8_t*)0x7fff001fed9c = t944;
    *(uint8_t*)0x7fff001fed9b = t945;
    *(uint8_t*)0x7fff001fed9a = t946;
    *(uint8_t*)0x7fff001fed99 = t947;
    *(uint64_t*)0x7fff001fed98 = v11647;

    // 0x142221797: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11673;

    // 0x1422217ea: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fee0b = t948;
    *(uint8_t*)0x7fff001fee0a = t949;
    *(uint8_t*)0x7fff001fee09 = t950;
    *(uint32_t*)0x7fff001fee08 = v10909;

    // 0x142221806: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t951;
    *(uint8_t*)0x7fff001feda6 = t952;
    *(uint8_t*)0x7fff001feda5 = t953;
    *(uint8_t*)0x7fff001feda4 = t954;
    *(uint8_t*)0x7fff001feda3 = t955;
    *(uint8_t*)0x7fff001feda2 = t956;
    *(uint8_t*)0x7fff001feda1 = t957;
    *(uint64_t*)0x7fff001feda0 = v11800;

    // 0x142221815: movzx eax, al
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x142221818: and ecx, eax
    *(bytes<0>*)<sym> = t960;

    // 0x14222196e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12214;

    // 0x142221987: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12242;

    // 0x1422219b7: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xc4;
    *(uint8_t*)0x7fff001fed66 = 0xb5;
    *(uint8_t*)0x7fff001fed65 = 0x3e;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0xeb;
    *(uint8_t*)0x7fff001fed61 = 0x6c;
    *(uint64_t*)0x7fff001fed60 = v12311;

    // 0x142221a91: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12559;

    // 0x142221af0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10620ea418d84c07;

    // 0x142221b30: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0xa9;
    *(uint8_t*)0x7fff001fedcc = 0x97;
    *(uint8_t*)0x7fff001fedcb = 0x1c;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0x9;
    *(uint64_t*)0x7fff001fedc8 = v12744;

    // 0x142221b6e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t961;
    *(uint8_t*)0x7fff001fed86 = t962;
    *(uint8_t*)0x7fff001fed85 = t963;
    *(uint8_t*)0x7fff001fed84 = t964;
    *(uint8_t*)0x7fff001fed83 = t965;
    *(uint8_t*)0x7fff001fed82 = t966;
    *(uint8_t*)0x7fff001fed81 = t967;
    *(uint64_t*)0x7fff001fed80 = v12836;

    // 0x142221b9f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t968;
    *(uint8_t*)0x7fff001fed7e = t969;
    *(uint8_t*)0x7fff001fed7d = t970;
    *(uint8_t*)0x7fff001fed7c = t971;
    *(uint8_t*)0x7fff001fed7b = t972;
    *(uint8_t*)0x7fff001fed7a = t973;
    *(uint8_t*)0x7fff001fed79 = t974;
    *(uint64_t*)0x7fff001fed78 = v11834;

    // 0x142221bef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t975;
    *(uint8_t*)0x7fff001fed1e = t976;
    *(uint8_t*)0x7fff001fed1d = t977;
    *(uint8_t*)0x7fff001fed1c = t978;
    *(uint8_t*)0x7fff001fed1b = t979;
    *(uint8_t*)0x7fff001fed1a = t980;
    *(uint8_t*)0x7fff001fed19 = t981;
    *(uint64_t*)0x7fff001fed18 = v12986;

    // 0x142221c4c: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t982;
    *(uint8_t*)0x7fff001fed36 = t983;
    *(uint8_t*)0x7fff001fed35 = t984;
    *(uint8_t*)0x7fff001fed34 = t985;
    *(uint8_t*)0x7fff001fed33 = t986;
    *(uint8_t*)0x7fff001fed32 = t987;
    *(uint8_t*)0x7fff001fed31 = t988;
    *(uint64_t*)0x7fff001fed30 = v13064;

    // 0x142221c66: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t989;
    *(uint8_t*)0x7fff001fed8e = t990;
    *(uint8_t*)0x7fff001fed8d = t991;
    *(uint8_t*)0x7fff001fed8c = t992;
    *(uint8_t*)0x7fff001fed8b = t993;
    *(uint8_t*)0x7fff001fed8a = t994;
    *(uint8_t*)0x7fff001fed89 = t995;
    *(uint64_t*)0x7fff001fed88 = v13132;

    // 0x142221ce4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t996;
    *(uint8_t*)0x7fff001fed5e = t997;
    *(uint8_t*)0x7fff001fed5d = t998;
    *(uint8_t*)0x7fff001fed5c = t999;
    *(uint8_t*)0x7fff001fed5b = t1000;
    *(uint8_t*)0x7fff001fed5a = t1001;
    *(uint8_t*)0x7fff001fed59 = t1002;
    *(uint64_t*)0x7fff001fed58 = v13243;

    // 0x142221d11: movzx r12d, al
    *(bytes<0>*)<sym> = t1003;
    *(bytes<0>*)<sym> = t1004;

    // 0x142221ed4: lea edx, [rax + 0x27b9]
    *(bytes<0>*)<sym> = t1005;

    // 0x142221edc: shl eax, 0x11
    *(bytes<0>*)<sym> = t1006;

    // 0x142221ee3: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t1007;

    // 0x142221ee7: add r11d, 8
    *(bytes<0>*)<sym> = t1008;

    // 0x142221eee: sub eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t1009;

    // 0x142221ef6: and eax, ecx
    *(bytes<0>*)<sym> = t1010;

    // 0x142221ef8: and r11d, ecx
    *(bytes<0>*)<sym> = t1011;

    // 0x142221efe: cmp r11d, 8
    *(bytes<0>*)<sym> = t1012;

    // 0x142221f0a: mov edx, r12d
    *(bytes<0>*)<sym> = t1013;

    // 0x142221f0d: adc edx, 0
    *(bytes<0>*)<sym> = t1014;

    // 0x142221f10: cmp r11d, eax
    *(bytes<0>*)<sym> = t1015;

    // 0x142221f15: sbb ecx, 0
    *(bytes<0>*)<sym> = t1016;

    // 0x142221f24: mov dword ptr [rsi + r13], r11d
    *(uint8_t*)0x7fff001fee0b = 0x80;
    *(uint8_t*)0x7fff001fee0a = 0x99;
    *(uint8_t*)0x7fff001fee09 = 0x29;
    *(uint32_t*)0x7fff001fee08 = 0x809929c3;

    // 0x142221f32: test edx, edx
    *(bytes<0>*)<sym> = v13807;

    // 0x142221f3b: cmp edx, ecx
    *(bytes<0>*)<sym> = t1017;

    // 0x142221f4b: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t1018;
    *(uint8_t*)0x7fff001fee46 = t1019;
    *(uint8_t*)0x7fff001fee45 = t1020;
    *(uint8_t*)0x7fff001fee44 = t1021;
    *(uint8_t*)0x7fff001fee43 = t1022;
    *(uint8_t*)0x7fff001fee42 = t1023;
    *(uint8_t*)0x7fff001fee41 = t1024;
    *(uint64_t*)0x7fff001fee40 = v13890;

    // 0x142221f55: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1025;
    *(uint8_t*)0x7fff001fee4e = t1026;
    *(uint8_t*)0x7fff001fee4d = t1027;
    *(uint8_t*)0x7fff001fee4c = t1028;
    *(uint8_t*)0x7fff001fee4b = t1029;
    *(uint8_t*)0x7fff001fee4a = t1030;
    *(uint8_t*)0x7fff001fee49 = t1031;
    *(uint64_t*)0x7fff001fee48 = v13903;

    // 0x142221f60: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1032;
    *(uint8_t*)0x7fff001fee76 = t1033;
    *(uint8_t*)0x7fff001fee75 = t1034;
    *(uint8_t*)0x7fff001fee74 = t1035;
    *(uint8_t*)0x7fff001fee73 = t1036;
    *(uint8_t*)0x7fff001fee72 = t1037;
    *(uint8_t*)0x7fff001fee71 = t1038;
    *(uint64_t*)0x7fff001fee70 = v13916;

    // 0x142221f6b: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1039;
    *(uint8_t*)0x7fff001fef2e = t1040;
    *(uint8_t*)0x7fff001fef2d = t1041;
    *(uint8_t*)0x7fff001fef2c = t1042;
    *(uint8_t*)0x7fff001fef2b = t1043;
    *(uint8_t*)0x7fff001fef2a = t1044;
    *(uint8_t*)0x7fff001fef29 = t1045;
    *(uint64_t*)0x7fff001fef28 = v13929;

    // 0x142221f72: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t1046;
    *(uint8_t*)0x7fff001fef36 = t1047;
    *(uint8_t*)0x7fff001fef35 = t1048;
    *(uint8_t*)0x7fff001fef34 = t1049;
    *(uint8_t*)0x7fff001fef33 = t1050;
    *(uint8_t*)0x7fff001fef32 = t1051;
    *(uint8_t*)0x7fff001fef31 = t1052;
    *(uint64_t*)0x7fff001fef30 = v13394;

    // 0x142221f79: mov qword ptr [r11 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t1053;
    *(uint8_t*)0x7fff001fef46 = t1054;
    *(uint8_t*)0x7fff001fef45 = t1055;
    *(uint8_t*)0x7fff001fef44 = t1056;
    *(uint8_t*)0x7fff001fef43 = t1057;
    *(uint8_t*)0x7fff001fef42 = t1058;
    *(uint8_t*)0x7fff001fef41 = t1059;
    *(uint64_t*)0x7fff001fef40 = v13459;

    // 0x142221f80: mov qword ptr [r11 + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13622;

    // 0x142221f87: mov qword ptr [r11 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13691;

    // 0x142221f8e: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t1060;
    *(uint8_t*)0x7fff001fef96 = t1061;
    *(uint8_t*)0x7fff001fef95 = t1062;
    *(uint8_t*)0x7fff001fef94 = t1063;
    *(uint8_t*)0x7fff001fef93 = t1064;
    *(uint8_t*)0x7fff001fef92 = t1065;
    *(uint8_t*)0x7fff001fef91 = t1066;
    *(uint64_t*)0x7fff001fef90 = v13711;

    // 0x142221fa6: movzx ecx, r12b
    *(bytes<0>*)<sym> = t1067;
    *(bytes<0>*)<sym> = t1068;

    // 0x142221fef: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1069;
    *(uint8_t*)0x7fff001fefb6 = t1070;
    *(uint8_t*)0x7fff001fefb5 = t1071;
    *(uint8_t*)0x7fff001fefb4 = t1072;
    *(uint8_t*)0x7fff001fefb3 = t1073;
    *(uint8_t*)0x7fff001fefb2 = t1074;
    *(uint8_t*)0x7fff001fefb1 = t1075;
    *(uint64_t*)0x7fff001fefb0 = v14088;

    // 0x142222080: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdc = t1079;
    *(uint8_t*)0x7fff001fefdb = t1080;
    *(uint8_t*)0x7fff001fefda = t1081;
    *(uint8_t*)0x7fff001fefd9 = t1082;
    *(uint64_t*)0x7fff001fefd8 = v14243;

    // 0x140437604: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x140437609;

    // 0x140437611: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x140437615;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1083;
    *(uint8_t*)0x74ed77ed19d351b = t1083;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1084;
    *(uint8_t*)0x74ed77ed19d351b = t1084;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1085;
    *(uint8_t*)0x74ed77ed19d351b = t1085;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1086;
    *(uint8_t*)0x74ed77ed19d351b = t1086;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1087;
    *(uint8_t*)0x74ed77ed19d351b = t1087;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1088;
    *(uint8_t*)0x74ed77ed19d351b = t1088;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1089;
    *(uint8_t*)0x74ed77ed19d351b = t1089;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1090;
    *(uint8_t*)0x74ed77ed19d351b = t1090;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1091;
    *(uint8_t*)0x74ed77ed19d351b = t1091;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1092;
    *(uint8_t*)0x74ed77ed19d351b = t1092;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1093;
    *(uint8_t*)0x74ed77ed19d351b = t1093;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1094;
    *(uint8_t*)0x74ed77ed19d351b = t1094;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1095;
    *(uint8_t*)0x74ed77ed19d351b = t1095;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1096;
    *(uint8_t*)0x74ed77ed19d351b = t1096;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1097;
    *(uint8_t*)0x74ed77ed19d351b = t1097;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1098;
    *(uint8_t*)0x74ed77ed19d351b = t1098;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1099;
    *(uint8_t*)0x74ed77ed19d351b = t1099;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1100;
    *(uint8_t*)0x74ed77ed19d351b = t1100;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1101;
    *(uint8_t*)0x74ed77ed19d351b = t1101;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1102;
    *(uint8_t*)0x74ed77ed19d351b = t1102;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1103;
    *(uint8_t*)0x74ed77ed19d351b = t1103;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1104;
    *(uint8_t*)0x74ed77ed19d351b = t1104;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1105;
    *(uint8_t*)0x74ed77ed19d351b = t1105;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1106;
    *(uint8_t*)0x74ed77ed19d351b = t1106;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1107;
    *(uint8_t*)0x74ed77ed19d351b = t1107;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1108;
    *(uint8_t*)0x74ed77ed19d351b = t1108;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1109;
    *(uint8_t*)0x74ed77ed19d351b = t1109;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1110;
    *(uint8_t*)0x74ed77ed19d351b = t1110;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1111;
    *(uint8_t*)0x74ed77ed19d351b = t1111;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1112;
    *(uint8_t*)0x74ed77ed19d351b = t1112;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1113;
    *(uint8_t*)0x74ed77ed19d351b = t1113;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1114;
    *(uint8_t*)0x74ed77ed19d351b = t1114;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1115;
    *(uint8_t*)0x74ed77ed19d351b = t1115;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1116;
    *(uint8_t*)0x74ed77ed19d351b = t1116;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1117;
    *(uint8_t*)0x74ed77ed19d351b = t1117;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1118;
    *(uint8_t*)0x74ed77ed19d351b = t1118;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1119;
    *(uint8_t*)0x74ed77ed19d351b = t1119;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1120;
    *(uint8_t*)0x74ed77ed19d351b = t1120;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1121;
    *(uint8_t*)0x74ed77ed19d351b = t1121;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1122;
    *(uint8_t*)0x74ed77ed19d351b = t1122;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t1123;
    *(uint8_t*)0x74ed77ed19d351b = t1123;
```

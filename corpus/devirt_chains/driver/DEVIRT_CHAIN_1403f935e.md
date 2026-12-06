# Devirtualized pseudocode — chain driver_1403f935e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f935e` |
| seed | `0xe4740f3ce3a219ec` |
| insns_emulated | `4000` |
| expected_insns | `1690` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7bd7af039bdb7d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1931 |
| raw mem_writes | 7193 |
| stmts after lifting | 5982 |
| constant-only writes before fold | 3767 |
| constant-only writes after fold  | 3767 |
| byte-stores coalesced | 424 |
| stmts killed by DCE | 2893 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.31 |

## Final register state (meta.final_regs)

```
   rax = 0xb7b2c9686c4f2ff8
   rcx = 0xc963890686124abc
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0xd7bd7af039bdb7d2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5642)
    t2 = zext<?>(v5645)
    t3 = (v5646 + v5646)
    t4 = (v5661 + v5640)
    t5 = (v5663 - v5653)
    t6 = (v5713 & v5711)
    t7 = (v5671 & v5711)
    t8 = (v5729 >> 0x21)
    t9 = (v5738 >> 0x20)
   t10 = zext<?>(v5747)
   t11 = zext<?>(v5750)
   t12 = zext<?>(v5766)
   t13 = zext<?>(v5769)
   t14 = (v5673 & v5711)
   t15 = zext<?>(v5793)
   t16 = zext<?>(v5802)
   t17 = (v5803 << 0x21)
   t18 = (v5811 | v5778)
   t19 = (v5818 + v5827)
   t20 = zext<?>(v5979)
   t21 = zext<?>(v5982)
   t22 = (v5983 + v5983)
   t23 = (v5998 + v5640)
   t24 = (v6000 - v5990)
   t25 = (v6008 & v6041)
   t26 = zext<?>(v6050)
   t27 = zext<?>(v6066)
   t28 = (v6010 & v6041)
   t29 = zext<?>(v6090)
   t30 = zext<?>(v6099)
   t31 = (v6100 << 0x21)
   t32 = (v6075 - v6115)
   t33 = (v6117 + v6108)
   t34 = (v6125 - v6034)
   t35 = (v6141 + v6133)
   t36 = (v7157 ^ v7153)
   t37 = (v7159 * v7153)
   t38 = (v7170 >> 0x3c)
   t39 = (v7179 >> 0x20)
   t40 = (v7181 >> (zext<64>(extract<7:0>(v7172)) & 0x3f))
   t41 = (v7188 ^ v7166)
   t42 = (v7213 * v7153)
   t43 = (v7226 ^ v7224)
   t44 = (v7228 * v7224)
   t45 = (v7239 >> 0x3c)
   t46 = (v7248 >> 0x20)
   t47 = (v7250 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
   t48 = (v7257 ^ v7235)
   t49 = (v7264 * v7224)
   t50 = (v7220 ^ v7271)
   t51 = (v7284 ^ v7282)
   t52 = (v7288 * v7282)
   t53 = (v7299 >> 0x3c)
   t54 = (v7308 >> 0x20)
   t55 = (v7310 >> (zext<64>(extract<7:0>(v7301)) & 0x3f))
   t56 = (v7324 + v7275)
   t57 = (v7317 ^ v7295)
   t58 = (v7334 * v7282)
   t59 = (v7341 ^ v7271)
   t60 = (v7354 ^ v7352)
   t61 = (v7356 * v7352)
   t62 = (v7367 >> 0x3c)
   t63 = (v7376 >> 0x20)
   t64 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
   t65 = (v7392 ^ v7345)
   t66 = (v7385 ^ v7363)
   t67 = (v7401 * v7352)
   t68 = (v7408 ^ v7271)
   t69 = (v7419 ^ v7412)
   t70 = (v7421 | v7394)
   t71 = concat(0x0, ((v7450 == 1) ? 0x1 : 0x0))
   t72 = (v7456 ^ v7454)
   t73 = (v7458 * v7454)
   t74 = (v7469 >> 0x3c)
   t75 = (v7478 >> 0x20)
   t76 = (v7480 >> (zext<64>(extract<7:0>(v7471)) & 0x3f))
   t77 = (v7487 ^ v7465)
   t78 = (v7511 * v7454)
   t79 = (v7518 ^ v7271)
   t80 = concat(0x0, ((v7544 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7554)
   t82 = (v7588 * v7605)
   t83 = (v7611 >> 0x21)
   t84 = zext<?>(v7620)
   t85 = (v7326 * v7562)
   t86 = (v7635 - v7629)
   t87 = zext<?>(v7703)
   t88 = (v7550 + v7607)
   t89 = (v7607 & v7686)
   t90 = (v7721 & v7686)
   t91 = (v7712 - v7548)
   t92 = concat(0x0, (((~(v7760) & ~(v7764)) == 1) ? 0x1 : 0x0))
   t93 = (v7730 & v7686)
   t94 = zext<?>(v7783)
   t95 = (v7794 & v7686)
   t96 = (v7605 + v7738)
   t97 = (v7803 & v7686)
   t98 = zext<?>(v7831)
   t99 = zext<?>(v7839)
  t100 = (v7792 >> 0x21)
  t101 = zext<?>(v7869)
  t102 = zext<?>(v7889)
  t103 = zext<?>(v7897)
  t104 = concat(extract<63:8>(v7898), extract<7:0>(v7897))
  t105 = concat(0x0, extract<7:0>(v7839))
  t106 = concat(0x0, (extract<7:0>(v7839) & extract<7:0>(v7897)))
  t107 = concat(0x0, ((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))
  t108 = (v7784 << 0x21)
  t109 = (v7935 | v7768)
  t110 = (v7951 ^ v7949)
  t111 = (v7953 * v7949)
  t112 = (v7964 >> 0x3c)
  t113 = (v7973 >> 0x20)
  t114 = (v7975 >> (zext<64>(extract<7:0>(v7966)) & 0x3f))
  t115 = (v7991 ^ v7989)
  t116 = (v7993 * v7989)
  t117 = (v8004 >> 0x3c)
  t118 = (v8013 >> 0x20)
  t119 = (v8015 >> (zext<64>(extract<7:0>(v8006)) & 0x3f))
  t120 = (v7982 ^ v7960)
  t121 = (v8029 * v7949)
  t122 = (v8022 ^ v8000)
  t123 = (v8040 * v7989)
  t124 = (v8047 ^ v8036)
  t125 = (v8058 ^ v8051)
  t126 = (v8069 ^ v8067)
  t127 = (v8071 * v8067)
  t128 = (v8082 >> 0x3c)
  t129 = (v8091 >> 0x20)
  t130 = (v8093 >> (zext<64>(extract<7:0>(v8084)) & 0x3f))
  t131 = (v8100 ^ v8078)
  t132 = (v8107 * v8067)
  t133 = (v8114 ^ v8036)
  t134 = (v8125 ^ v8118)
  t135 = (v8127 | v8060)
  t136 = (v7942 ^ v8141)
  t137 = (v8143 * v8141)
  t138 = (v8154 >> 0x3c)
  t139 = (v8163 >> 0x20)
  t140 = (v8165 >> (zext<64>(extract<7:0>(v8156)) & 0x3f))
  t141 = (v8172 ^ v8150)
  t142 = (v8179 * v8141)
  t143 = (v8186 ^ v8036)
  t144 = (v8197 ^ v8190)
  t145 = (v8199 | v8134)
  t146 = concat(0x0, ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839))))
  t147 = concat(extract<63:8>(v8206), ((v8211 == 0) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v8206), (((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))))
  t149 = concat(0x0, (((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))))
  t150 = concat(0x0, ((((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))) & extract<7:0>(v7897)))
  t151 = concat(0x0, (((((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))) & extract<7:0>(v7897)) ^ (((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839))))))
  t152 = zext<?>(v8418)
  t153 = (v8504 - v8517)
  t154 = (v8527 + v8519)
  t155 = (v8692 - v8684)
  t156 = (v8702 + v8694)
  t157 = (v7633 - v8684)
  t158 = (v8736 ^ v8732)
  t159 = (v8738 * v8732)
  t160 = (v8749 >> 0x3c)
  t161 = (v8758 >> 0x20)
  t162 = (v8760 >> (zext<64>(extract<7:0>(v8751)) & 0x3f))
  t163 = (v8776 ^ v8774)
  t164 = (v8778 * v8774)
  t165 = (v8789 >> 0x3c)
  t166 = (v8798 >> 0x20)
  t167 = (v8800 >> (zext<64>(extract<7:0>(v8791)) & 0x3f))
  t168 = (v8767 ^ v8745)
  t169 = (v8814 * v8732)
  t170 = (v8807 ^ v8785)
  t171 = (v8825 * v8774)
  t172 = (v8832 ^ v8821)
  t173 = (v8843 ^ v8836)
  t174 = (v8854 ^ v8852)
  t175 = (v8856 * v8852)
  t176 = (v8867 >> 0x3c)
  t177 = (v8876 >> 0x20)
  t178 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t179 = (v8885 ^ v8863)
  t180 = (v8892 * v8852)
  t181 = (v8899 ^ v8821)
  t182 = (v8910 ^ v8903)
  t183 = (v8921 ^ v8919)
  t184 = (v8923 * v8919)
  t185 = (v8934 >> 0x3c)
  t186 = (v8943 >> 0x20)
  t187 = (v8945 >> (zext<64>(extract<7:0>(v8936)) & 0x3f))
  t188 = (v8912 | v8845)
  t189 = (v8952 ^ v8930)
  t190 = (v8966 * v8919)
  t191 = (v8973 ^ v8821)
  t192 = (v8984 ^ v8977)
  t193 = (v8986 | v8959)
  t194 = concat(0x0, ((v9022 == 1) ? 0x1 : 0x0))
  t195 = (v9028 ^ v9026)
  t196 = (v9030 * v9026)
  t197 = (v9041 >> 0x3c)
  t198 = (v9050 >> 0x20)
  t199 = (v9052 >> (zext<64>(extract<7:0>(v9043)) & 0x3f))
  t200 = (v9059 ^ v9037)
  t201 = (v9066 * v9026)
  t202 = (v9073 ^ v8821)
  t203 = (v9095 - v8684)
  t204 = (v9121 + v9113)
  t205 = (v7629 + v2792)
  t206 = (v9171 + v9163)
  t207 = (v9213 * v9215)
  t208 = (v9215 + v9221)
  t209 = (v9217 + v9221)
  t210 = (v9223 + v9239)
  t211 = (v9241 * v9243)
  t212 = (v9231 - v9245)
  t213 = (v9249 + v9239)
  t214 = (v9223 - v9245)
  t215 = (v9283 + v9239)
  t216 = (v9281 + v2938)
  t217 = (v9442 - v9444)
  t218 = (v9446 * v9495)
  t219 = (v9513 + v9444)
  t220 = (v9549 + v3012)
  t221 = (v9760 + v9725)
  t222 = (v9974 * v9966)
  t223 = (v9980 - v9976)
  t224 = (v9950 + v9982)
  t225 = (v10046 + v9960)
  t226 = (v9966 - v10144)
  t227 = (v10154 - v10144)
  t228 = (v10156 + v10140)
  t229 = (v10176 + v10054)
  t230 = (v10224 + v10216)
  t231 = (v9976 + v5855)
  t232 = (v10374 << 0x21)
  t233 = (v10376 + v7811)
  t234 = concat(extract<63:8>(v10432), (v8417 ^ 0x1))
  t235 = zext<?>(v10458)
  t236 = (v10450 | v10459)
  t237 = (v10468 * v10383)
  t238 = (v10470 + v10474)
  t239 = (v10461 * v10476)
  t240 = (v10482 * v10484)
  t241 = (v10474 * v10484)
  t242 = (v10490 + v10470)
  t243 = (v10486 + v10478)
  t244 = (v10494 - v10478)
  t245 = (v10550 * v10552)
  t246 = zext<?>(v10574)
  t247 = zext<?>(v10577)
  t248 = zext<?>(v10585)
  t249 = zext<?>(v10594)
  t250 = zext<?>(v10599)
  t251 = zext<?>(v10607)
  t252 = zext<?>(v10616)
  t253 = zext<?>(v10619)
  t254 = zext<?>(v10628)
  t255 = (v10636 >> 0x19)
  t256 = (v10645 >> 0x18)
  t257 = zext<?>(v10654)
  t258 = concat(0x0, ((v10671 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((~(v10688) & ~(v10692)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v10696)
  t261 = zext<?>(v10707)
  t262 = zext<?>(v10712)
  t263 = zext<?>(v10720)
  t264 = zext<?>(v10729)
  t265 = zext<?>(v10738)
  t266 = (v10730 << 0x19)
  t267 = (v10629 | v10746)
  t268 = (v10760 >> 0x32)
  t269 = (v10572 >> 0x31)
  t270 = zext<?>(v10776)
  t271 = concat(0x0, ((v10796 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v10800)
  t273 = concat(0x0, ((v10817 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v10825)
  t275 = concat(0x0, (((~(v10842) & ~(v10846)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v10978)
  t277 = zext<?>(v10986)
  t278 = concat(0x0, ((v11007 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v11011)
  t280 = zext<?>(v11019)
  t281 = zext<?>(v11027)
  t282 = zext<?>(v11035)
  t283 = zext<?>(v11044)
  t284 = (v11053 & v10753)
  t285 = zext<?>(v11062)
  t286 = (v11063 << 0x32)
  t287 = (v11055 | v11071)
  t288 = (v11085 - v11078)
  t289 = (v11087 * v11095)
  t290 = (v11097 + v11078)
  t291 = (v11120 - v11078)
  t292 = (v11122 * v11095)
  t293 = (v11130 + v11078)
  t294 = (v11251 + v11243)
  t295 = (v11326 * v11328)
  t296 = (v11334 * v11328)
  t297 = (v11336 + v11340)
  t298 = (v11356 + v11348)
  t299 = (v11379 + v11340)
  t300 = (v11330 + v3038)
  t301 = (v11431 + v11423)
  t302 = (v11433 + v10850)
  t303 = zext<?>(v12255)
  t304 = zext<?>(v12332)
  t305 = zext<?>(v12409)
  t306 = zext<?>(v12562)
  t307 = zext<?>(v12791)
  t308 = zext<?>(v12830)
  t309 = zext<?>(v12907)
  t310 = zext<?>(v13022)
  t311 = zext<?>(v13061)
  t312 = zext<?>(v13100)
  t313 = (v13455 ^ v13441)
  t314 = zext<?>(v14560)
  t315 = zext<?>(v14713)
  t316 = zext<?>(v14942)
  t317 = zext<?>(v14981)
  t318 = zext<?>(v15172)
  t319 = zext<?>(v15249)
  t320 = (v15559 ^ v15407)
  t321 = (v15625 ^ v15407)
  t322 = (v15664 ^ v15407)
  t323 = (v15888 * v15886)
  t324 = (v15894 >> 0x20)
  t325 = (v15903 >> 0x3c)
  t326 = (v15896 >> (zext<64>(extract<7:0>(v15905)) & 0x3f))
  t327 = (v15912 ^ v15890)
  t328 = (v15919 * v15886)
  t329 = (v15926 ^ v15884)
  t330 = (v15937 * v15930)
  t331 = (v15943 ^ v15884)
  t332 = (v15945 ^ v15939)
  t333 = (v15959 * v15930)
  t334 = (v15965 ^ v15961)
  t335 = (v15974 * v15930)
  t336 = (v15980 - v15976)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v2805)
  t422 = extract<55:48>(v2805)
  t423 = extract<47:40>(v2805)
  t424 = extract<39:32>(v2805)
  t425 = extract<31:24>(v2805)
  t426 = extract<23:16>(v2805)
  t427 = extract<15:8>(v2805)
  t428 = extract<63:56>(v2986)
  t429 = extract<55:48>(v2986)
  t430 = extract<47:40>(v2986)
  t431 = extract<39:32>(v2986)
  t432 = extract<31:24>(v2986)
  t433 = extract<23:16>(v2986)
  t434 = extract<15:8>(v2986)
  t435 = extract<63:56>(v3012)
  t436 = extract<55:48>(v3012)
  t437 = extract<47:40>(v3012)
  t438 = extract<39:32>(v3012)
  t439 = extract<31:24>(v3012)
  t440 = extract<23:16>(v3012)
  t441 = extract<15:8>(v3012)
  t442 = extract<63:56>(v3025)
  t443 = extract<55:48>(v3025)
  t444 = extract<47:40>(v3025)
  t445 = extract<39:32>(v3025)
  t446 = extract<31:24>(v3025)
  t447 = extract<23:16>(v3025)
  t448 = extract<15:8>(v3025)
  t449 = extract<63:56>(v3051)
  t450 = extract<55:48>(v3051)
  t451 = extract<47:40>(v3051)
  t452 = extract<39:32>(v3051)
  t453 = extract<31:24>(v3051)
  t454 = extract<23:16>(v3051)
  t455 = extract<15:8>(v3051)
  t456 = extract<63:56>(v3077)
  t457 = extract<55:48>(v3077)
  t458 = extract<47:40>(v3077)
  t459 = extract<39:32>(v3077)
  t460 = extract<31:24>(v3077)
  t461 = extract<23:16>(v3077)
  t462 = extract<15:8>(v3077)
  t463 = extract<63:56>(v3090)
  t464 = extract<55:48>(v3090)
  t465 = extract<47:40>(v3090)
  t466 = extract<39:32>(v3090)
  t467 = extract<31:24>(v3090)
  t468 = extract<23:16>(v3090)
  t469 = extract<15:8>(v3090)
  t470 = extract<63:56>(v3103)
  t471 = extract<55:48>(v3103)
  t472 = extract<47:40>(v3103)
  t473 = extract<39:32>(v3103)
  t474 = extract<31:24>(v3103)
  t475 = extract<23:16>(v3103)
  t476 = extract<15:8>(v3103)
  t477 = extract<63:56>(v3118)
  t478 = extract<55:48>(v3118)
  t479 = extract<47:40>(v3118)
  t480 = extract<39:32>(v3118)
  t481 = extract<31:24>(v3118)
  t482 = extract<23:16>(v3118)
  t483 = extract<15:8>(v3118)
  t484 = extract<63:56>(v3116)
  t485 = extract<55:48>(v3116)
  t486 = extract<47:40>(v3116)
  t487 = extract<39:32>(v3116)
  t488 = extract<31:24>(v3116)
  t489 = extract<23:16>(v3116)
  t490 = extract<15:8>(v3116)
  t491 = extract<31:0>(v5640)
  t492 = (v5642 & 0x126e2e5c)
  t493 = extract<31:0>(v5740)
  t494 = (v5747 & 0x5df17e27)
  t495 = (v5722 - v5715)
  t496 = extract<31:0>(v5731)
  t497 = (v5766 + zext<?>(v5760))
  t498 = (v5722 - v5778)
  t499 = (v5769 - (v5750 + zext<?>(v5787)))
  t500 = (v5793 + 0x6ef8bf13)
  t501 = (v5979 & 0xeb9c681d)
  t502 = (extract<31:0>(v5740) & 0x219592c9)
  t503 = (v6043 - v5715)
  t504 = (extract<31:0>(v5731) + zext<?>(v6060))
  t505 = (v6043 - v6075)
  t506 = (v6066 - (v6050 + zext<?>(v6084)))
  t507 = (v6090 + 0x10cac964)
  t508 = (v7522 - v7529)
  t509 = (extract<31:0>(v7552) & extract<31:0>(v7452))
  t510 = extract<63:56>(v7555)
  t511 = extract<55:48>(v7555)
  t512 = extract<47:40>(v7555)
  t513 = extract<39:32>(v7555)
  t514 = extract<31:24>(v7554)
  t515 = extract<23:16>(v7554)
  t516 = extract<15:8>(v7554)
  t517 = extract<31:0>(v7613)
  t518 = extract<63:56>(v7637)
  t519 = extract<55:48>(v7637)
  t520 = extract<47:40>(v7637)
  t521 = extract<39:32>(v7637)
  t522 = extract<31:24>(v7637)
  t523 = extract<23:16>(v7637)
  t524 = extract<15:8>(v7637)
  t525 = (v7620 + 0xffffffff)
  t526 = (v7714 - v7723)
  t527 = (v7768 - v7688)
  t528 = ((extract<31:0>(v7766) + v7703) + zext<?>(v7777))
  t529 = extract<63:56>(v7811)
  t530 = extract<55:48>(v7811)
  t531 = extract<47:40>(v7811)
  t532 = extract<39:32>(v7811)
  t533 = extract<31:24>(v7811)
  t534 = extract<23:16>(v7811)
  t535 = extract<15:8>(v7811)
  t536 = (v7783 >> 0x1e)
  t537 = (v7831 & 0x1)
  t538 = (v7811 - v7796)
  t539 = (extract<31:0>(v7854) + zext<?>(v7863))
  t540 = extract<63:56>(v7870)
  t541 = extract<55:48>(v7870)
  t542 = extract<47:40>(v7870)
  t543 = extract<39:32>(v7870)
  t544 = extract<31:24>(v7869)
  t545 = extract<23:16>(v7869)
  t546 = extract<15:8>(v7869)
  t547 = (v7869 >> 0x1e)
  t548 = (v7889 & 0x1)
  t549 = (((((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))) & extract<7:0>(v7897)) ^ (((v8211 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7839) & extract<7:0>(v7897)) ^ extract<7:0>(v7839)))))
  t550 = zext<?>(v8417)
  t551 = extract<31:24>(v8418)
  t552 = extract<23:16>(v8418)
  t553 = extract<15:8>(v8418)
  t554 = extract<63:56>(v9077)
  t555 = extract<55:48>(v9077)
  t556 = extract<47:40>(v9077)
  t557 = extract<39:32>(v9077)
  t558 = extract<31:24>(v9077)
  t559 = extract<23:16>(v9077)
  t560 = extract<15:8>(v9077)
  t561 = extract<63:56>(v9194)
  t562 = extract<55:48>(v9194)
  t563 = extract<47:40>(v9194)
  t564 = extract<39:32>(v9194)
  t565 = extract<31:24>(v9194)
  t566 = extract<23:16>(v9194)
  t567 = extract<15:8>(v9194)
  t568 = extract<63:56>(v9423)
  t569 = extract<55:48>(v9423)
  t570 = extract<47:40>(v9423)
  t571 = extract<39:32>(v9423)
  t572 = extract<31:24>(v9423)
  t573 = extract<23:16>(v9423)
  t574 = extract<15:8>(v9423)
  t575 = extract<63:56>(v9495)
  t576 = extract<55:48>(v9495)
  t577 = extract<47:40>(v9495)
  t578 = extract<39:32>(v9495)
  t579 = extract<63:56>(v9517)
  t580 = extract<55:48>(v9517)
  t581 = extract<47:40>(v9517)
  t582 = extract<39:32>(v9517)
  t583 = extract<31:24>(v9517)
  t584 = extract<23:16>(v9517)
  t585 = extract<15:8>(v9517)
  t586 = extract<63:56>(v9764)
  t587 = extract<55:48>(v9764)
  t588 = extract<47:40>(v9764)
  t589 = extract<39:32>(v9764)
  t590 = extract<31:24>(v9764)
  t591 = extract<23:16>(v9764)
  t592 = extract<15:8>(v9764)
  t593 = extract<63:56>(v9933)
  t594 = extract<55:48>(v9933)
  t595 = extract<47:40>(v9933)
  t596 = extract<39:32>(v9933)
  t597 = extract<31:24>(v9933)
  t598 = extract<23:16>(v9933)
  t599 = extract<15:8>(v9933)
  t600 = (v8417 ^ 0x1)
  t601 = zext<?>(v10457)
  t602 = extract<63:56>(v10524)
  t603 = extract<55:48>(v10524)
  t604 = extract<47:40>(v10524)
  t605 = extract<39:32>(v10524)
  t606 = extract<31:24>(v10524)
  t607 = extract<23:16>(v10524)
  t608 = extract<15:8>(v10524)
  t609 = extract<31:0>(v10572)
  t610 = (v10574 & 0x3042d)
  t611 = (v10577 + v10577)
  t612 = extract<31:0>((v10572 + v10570))
  t613 = (v10594 & 0x1ffffff)
  t614 = -(v10585)
  t615 = extract<31:0>((v10572 + v10608))
  t616 = (v10616 + 0x3042d)
  t617 = (v10619 & 0x1ffffff)
  t618 = (extract<31:0>(v10647) & 0x1a12420)
  t619 = (v10599 - 0x3042d)
  t620 = (v10628 - v10599)
  t621 = (extract<31:0>(v10638) + extract<31:0>(v10677))
  t622 = extract<31:0>((v10697 + v10705))
  t623 = (v10707 & 0x1ffffff)
  t624 = (v10707 - v10654)
  t625 = (v10720 - extract<31:0>(v10694))
  t626 = (0x1ffffff & v10729)
  t627 = (extract<31:0>(v10769) & 0x17fa)
  t628 = (v10696 & 0x1ffffff)
  t629 = (extract<31:0>(v10798) & extract<31:0>(v10677))
  t630 = (v10712 - 0xd09210)
  t631 = (extract<31:0>(v10823) | v10800)
  t632 = (v10738 - v10712)
  t633 = extract<63:56>(v10850)
  t634 = extract<55:48>(v10850)
  t635 = extract<47:40>(v10850)
  t636 = extract<39:32>(v10850)
  t637 = extract<31:24>(v10850)
  t638 = extract<23:16>(v10850)
  t639 = extract<15:8>(v10850)
  t640 = extract<63:56>(v10863)
  t641 = extract<55:48>(v10863)
  t642 = extract<47:40>(v10863)
  t643 = extract<39:32>(v10863)
  t644 = extract<31:24>(v10863)
  t645 = extract<23:16>(v10863)
  t646 = extract<15:8>(v10863)
  t647 = extract<63:56>(v10876)
  t648 = extract<55:48>(v10876)
  t649 = extract<47:40>(v10876)
  t650 = extract<39:32>(v10876)
  t651 = extract<31:24>(v10876)
  t652 = extract<23:16>(v10876)
  t653 = extract<15:8>(v10876)
  t654 = extract<63:56>(v10902)
  t655 = extract<55:48>(v10902)
  t656 = extract<47:40>(v10902)
  t657 = extract<39:32>(v10902)
  t658 = extract<31:24>(v10902)
  t659 = extract<23:16>(v10902)
  t660 = extract<15:8>(v10902)
  t661 = extract<63:56>(v10928)
  t662 = extract<55:48>(v10928)
  t663 = extract<47:40>(v10928)
  t664 = extract<39:32>(v10928)
  t665 = extract<31:24>(v10928)
  t666 = extract<23:16>(v10928)
  t667 = extract<15:8>(v10928)
  t668 = extract<63:56>(v10366)
  t669 = extract<55:48>(v10366)
  t670 = extract<47:40>(v10366)
  t671 = extract<39:32>(v10366)
  t672 = extract<31:24>(v10366)
  t673 = extract<23:16>(v10366)
  t674 = extract<15:8>(v10366)
  t675 = extract<63:56>(v10952)
  t676 = extract<55:48>(v10952)
  t677 = extract<47:40>(v10952)
  t678 = extract<39:32>(v10952)
  t679 = extract<31:24>(v10952)
  t680 = extract<23:16>(v10952)
  t681 = extract<15:8>(v10952)
  t682 = extract<63:56>(v10562)
  t683 = extract<55:48>(v10562)
  t684 = extract<47:40>(v10562)
  t685 = extract<39:32>(v10562)
  t686 = extract<31:24>(v10562)
  t687 = extract<23:16>(v10562)
  t688 = extract<15:8>(v10562)
  t689 = (v10654 | extract<31:0>(v10694))
  t690 = -(v10978)
  t691 = (v10986 & 0x1ffffff)
  t692 = (extract<31:0>(v11009) & extract<31:0>(v10694))
  t693 = (v11011 | extract<31:0>(v10965))
  t694 = (v11019 | v10776)
  t695 = (v10825 + extract<31:0>(v10762))
  t696 = (v11035 - v11027)
  t697 = (v11044 + 0xbfd)
  t698 = extract<63:56>(v11101)
  t699 = extract<55:48>(v11101)
  t700 = extract<47:40>(v11101)
  t701 = extract<39:32>(v11101)
  t702 = extract<31:24>(v11101)
  t703 = extract<23:16>(v11101)
  t704 = extract<15:8>(v11101)
  t705 = extract<63:56>(v11134)
  t706 = extract<55:48>(v11134)
  t707 = extract<47:40>(v11134)
  t708 = extract<39:32>(v11134)
  t709 = extract<31:24>(v11134)
  t710 = extract<23:16>(v11134)
  t711 = extract<15:8>(v11134)
  t712 = extract<63:56>(v11475)
  t713 = extract<55:48>(v11475)
  t714 = extract<47:40>(v11475)
  t715 = extract<39:32>(v11475)
  t716 = extract<31:24>(v11475)
  t717 = extract<23:16>(v11475)
  t718 = extract<15:8>(v11475)
  t719 = extract<63:56>(v11481)
  t720 = extract<55:48>(v11481)
  t721 = extract<47:40>(v11481)
  t722 = extract<39:32>(v11481)
  t723 = extract<31:24>(v11481)
  t724 = extract<23:16>(v11481)
  t725 = extract<15:8>(v11481)
  t726 = extract<63:56>(v11487)
  t727 = extract<55:48>(v11487)
  t728 = extract<47:40>(v11487)
  t729 = extract<39:32>(v11487)
  t730 = extract<31:24>(v11487)
  t731 = extract<23:16>(v11487)
  t732 = extract<15:8>(v11487)
  t733 = extract<63:56>(v11495)
  t734 = extract<55:48>(v11495)
  t735 = extract<47:40>(v11495)
  t736 = extract<39:32>(v11495)
  t737 = extract<31:24>(v11495)
  t738 = extract<23:16>(v11495)
  t739 = extract<15:8>(v11495)
  t740 = extract<63:56>(v11507)
  t741 = extract<55:48>(v11507)
  t742 = extract<47:40>(v11507)
  t743 = extract<39:32>(v11507)
  t744 = extract<31:24>(v11507)
  t745 = extract<23:16>(v11507)
  t746 = extract<15:8>(v11507)
  t747 = extract<63:56>(v11775)
  t748 = extract<55:48>(v11775)
  t749 = extract<47:40>(v11775)
  t750 = extract<39:32>(v11775)
  t751 = extract<31:24>(v11775)
  t752 = extract<23:16>(v11775)
  t753 = extract<15:8>(v11775)
  t754 = extract<63:56>(v11822)
  t755 = extract<55:48>(v11822)
  t756 = extract<47:40>(v11822)
  t757 = extract<39:32>(v11822)
  t758 = extract<31:24>(v11822)
  t759 = extract<23:16>(v11822)
  t760 = extract<15:8>(v11822)
  t761 = extract<63:56>(v11525)
  t762 = extract<55:48>(v11525)
  t763 = extract<47:40>(v11525)
  t764 = extract<39:32>(v11525)
  t765 = extract<31:24>(v11525)
  t766 = extract<23:16>(v11525)
  t767 = extract<15:8>(v11525)
  t768 = extract<63:56>(v11505)
  t769 = extract<55:48>(v11505)
  t770 = extract<47:40>(v11505)
  t771 = extract<39:32>(v11505)
  t772 = extract<31:24>(v11505)
  t773 = extract<23:16>(v11505)
  t774 = extract<15:8>(v11505)
  t775 = extract<63:56>(v11900)
  t776 = extract<55:48>(v11900)
  t777 = extract<47:40>(v11900)
  t778 = extract<39:32>(v11900)
  t779 = extract<31:24>(v11900)
  t780 = extract<23:16>(v11900)
  t781 = extract<15:8>(v11900)
  t782 = extract<63:56>(v11509)
  t783 = extract<55:48>(v11509)
  t784 = extract<47:40>(v11509)
  t785 = extract<39:32>(v11509)
  t786 = extract<31:24>(v11509)
  t787 = extract<23:16>(v11509)
  t788 = extract<15:8>(v11509)
  t789 = extract<63:56>(v11511)
  t790 = extract<55:48>(v11511)
  t791 = extract<47:40>(v11511)
  t792 = extract<39:32>(v11511)
  t793 = extract<31:24>(v11511)
  t794 = extract<23:16>(v11511)
  t795 = extract<15:8>(v11511)
  t796 = extract<63:56>(v11517)
  t797 = extract<55:48>(v11517)
  t798 = extract<47:40>(v11517)
  t799 = extract<39:32>(v11517)
  t800 = extract<31:24>(v11517)
  t801 = extract<23:16>(v11517)
  t802 = extract<15:8>(v11517)
  t803 = extract<63:56>(v11897)
  t804 = extract<55:48>(v11897)
  t805 = extract<47:40>(v11897)
  t806 = extract<39:32>(v11897)
  t807 = extract<31:24>(v11897)
  t808 = extract<23:16>(v11897)
  t809 = extract<15:8>(v11897)
  t810 = extract<63:56>(v11527)
  t811 = extract<55:48>(v11527)
  t812 = extract<47:40>(v11527)
  t813 = extract<39:32>(v11527)
  t814 = extract<31:24>(v11527)
  t815 = extract<23:16>(v11527)
  t816 = extract<15:8>(v11527)
  t817 = extract<63:56>(v11531)
  t818 = extract<55:48>(v11531)
  t819 = extract<47:40>(v11531)
  t820 = extract<39:32>(v11531)
  t821 = extract<31:24>(v11531)
  t822 = extract<23:16>(v11531)
  t823 = extract<15:8>(v11531)
  t824 = concat(v11588, v11589, v11590, v11591, v11592, v11593, v11594, v11595, v11569, v11570, v11571, v11572, v11573, v11574, v11575, v11576)
  t825 = concat(v11618, v11619, v11620, v11621, v11622, v11623, v11624, v11625, v11599, v11600, v11601, v11602, v11603, v11604, v11605, v11606)
  t826 = concat(v11659, v11660, v11661, v11662, v11663, v11664, v11665, v11666, v11648, v11649, v11650, v11651, v11652, v11653, v11654, v11655)
  t827 = concat(v11765, v11766, v11767, v11768, v11769, v11770, v11771, v11772, v11727, v11728, v11729, v11730, v11731, v11732, v11733, v11734)
  t828 = concat(v11955, v11956, v11957, v11958, v11959, v11960, v11961, v11962, v11944, v11945, v11946, v11947, v11948, v11949, v11950, v11951)
  t829 = concat(v11977, v11978, v11979, v11980, v11981, v11982, v11983, v11984, v11966, v11967, v11968, v11969, v11970, v11971, v11972, v11973)
  t830 = concat(v12018, v12019, v12020, v12021, v12022, v12023, v12024, v12025, v11999, v12000, v12001, v12002, v12003, v12004, v12005, v12006)
  t831 = concat(v12078, v12079, v12080, v12081, v12082, v12083, v12084, v12085, v12059, v12060, v12061, v12062, v12063, v12064, v12065, v12066)
  t832 = concat(v12108, v12109, v12110, v12111, v12112, v12113, v12114, v12115, v12089, v12090, v12091, v12092, v12093, v12094, v12095, v12096)
  t833 = concat(v12119, v12120, v12121, v12122, v12123, v12124, v12125, v12126, v12100, v12101, v12102, v12103, v12104, v12105, v12106, v12107)
  t834 = extract<63:56>(v13244)
  t835 = extract<55:48>(v13244)
  t836 = extract<47:40>(v13244)
  t837 = extract<39:32>(v13244)
  t838 = extract<31:24>(v13244)
  t839 = extract<23:16>(v13244)
  t840 = extract<15:8>(v13244)
  t841 = extract<63:56>(v13236)
  t842 = extract<55:48>(v13236)
  t843 = extract<47:40>(v13236)
  t844 = extract<39:32>(v13236)
  t845 = extract<31:24>(v13236)
  t846 = extract<23:16>(v13236)
  t847 = extract<15:8>(v13236)
  t848 = extract<63:56>(v13238)
  t849 = extract<55:48>(v13238)
  t850 = extract<47:40>(v13238)
  t851 = extract<39:32>(v13238)
  t852 = extract<31:24>(v13238)
  t853 = extract<23:16>(v13238)
  t854 = extract<15:8>(v13238)
  t855 = extract<63:56>(v13248)
  t856 = extract<55:48>(v13248)
  t857 = extract<47:40>(v13248)
  t858 = extract<39:32>(v13248)
  t859 = extract<31:24>(v13248)
  t860 = extract<23:16>(v13248)
  t861 = extract<15:8>(v13248)
  t862 = extract<63:56>(v13246)
  t863 = extract<55:48>(v13246)
  t864 = extract<47:40>(v13246)
  t865 = extract<39:32>(v13246)
  t866 = extract<31:24>(v13246)
  t867 = extract<23:16>(v13246)
  t868 = extract<15:8>(v13246)
  t869 = extract<63:56>(v13234)
  t870 = extract<55:48>(v13234)
  t871 = extract<47:40>(v13234)
  t872 = extract<39:32>(v13234)
  t873 = extract<31:24>(v13234)
  t874 = extract<23:16>(v13234)
  t875 = extract<15:8>(v13234)
  t876 = extract<63:56>(v13498)
  t877 = extract<55:48>(v13498)
  t878 = extract<47:40>(v13498)
  t879 = extract<39:32>(v13498)
  t880 = extract<31:24>(v13498)
  t881 = extract<23:16>(v13498)
  t882 = extract<15:8>(v13498)
  t883 = extract<63:56>(v13504)
  t884 = extract<55:48>(v13504)
  t885 = extract<47:40>(v13504)
  t886 = extract<39:32>(v13504)
  t887 = extract<31:24>(v13504)
  t888 = extract<23:16>(v13504)
  t889 = extract<15:8>(v13504)
  t890 = extract<63:56>(v13587)
  t891 = extract<55:48>(v13587)
  t892 = extract<47:40>(v13587)
  t893 = extract<39:32>(v13587)
  t894 = extract<31:24>(v13587)
  t895 = extract<23:16>(v13587)
  t896 = extract<15:8>(v13587)
  t897 = extract<63:56>(v13640)
  t898 = extract<55:48>(v13640)
  t899 = extract<47:40>(v13640)
  t900 = extract<39:32>(v13640)
  t901 = extract<31:24>(v13640)
  t902 = extract<23:16>(v13640)
  t903 = extract<15:8>(v13640)
  t904 = extract<63:56>(v13648)
  t905 = extract<55:48>(v13648)
  t906 = extract<47:40>(v13648)
  t907 = extract<39:32>(v13648)
  t908 = extract<31:24>(v13648)
  t909 = extract<23:16>(v13648)
  t910 = extract<15:8>(v13648)
  t911 = extract<63:56>(v13678)
  t912 = extract<55:48>(v13678)
  t913 = extract<47:40>(v13678)
  t914 = extract<39:32>(v13678)
  t915 = extract<31:24>(v13678)
  t916 = extract<23:16>(v13678)
  t917 = extract<15:8>(v13678)
  t918 = extract<63:56>(v13658)
  t919 = extract<55:48>(v13658)
  t920 = extract<47:40>(v13658)
  t921 = extract<39:32>(v13658)
  t922 = extract<31:24>(v13658)
  t923 = extract<23:16>(v13658)
  t924 = extract<15:8>(v13658)
  t925 = extract<63:56>(v13662)
  t926 = extract<55:48>(v13662)
  t927 = extract<47:40>(v13662)
  t928 = extract<39:32>(v13662)
  t929 = extract<31:24>(v13662)
  t930 = extract<23:16>(v13662)
  t931 = extract<15:8>(v13662)
  t932 = extract<63:56>(v13664)
  t933 = extract<55:48>(v13664)
  t934 = extract<47:40>(v13664)
  t935 = extract<39:32>(v13664)
  t936 = extract<31:24>(v13664)
  t937 = extract<23:16>(v13664)
  t938 = extract<15:8>(v13664)
  t939 = extract<63:56>(v14050)
  t940 = extract<55:48>(v14050)
  t941 = extract<47:40>(v14050)
  t942 = extract<39:32>(v14050)
  t943 = extract<31:24>(v14050)
  t944 = extract<23:16>(v14050)
  t945 = extract<15:8>(v14050)
  t946 = extract<63:56>(v13684)
  t947 = extract<55:48>(v13684)
  t948 = extract<47:40>(v13684)
  t949 = extract<39:32>(v13684)
  t950 = extract<31:24>(v13684)
  t951 = extract<23:16>(v13684)
  t952 = extract<15:8>(v13684)
  t953 = concat(v13812, v13813, v13814, v13815, v13816, v13817, v13818, v13819, v13801, v13802, v13803, v13804, v13805, v13806, v13807, v13808)
  t954 = concat(v13918, v13919, v13920, v13921, v13922, v13923, v13924, v13925, v13880, v13881, v13882, v13883, v13884, v13885, v13886, v13887)
  t955 = concat(v14108, v14109, v14110, v14111, v14112, v14113, v14114, v14115, v14097, v14098, v14099, v14100, v14101, v14102, v14103, v14104)
  t956 = concat(v14130, v14131, v14132, v14133, v14134, v14135, v14136, v14137, v14119, v14120, v14121, v14122, v14123, v14124, v14125, v14126)
  t957 = concat(v14231, v14232, v14233, v14234, v14235, v14236, v14237, v14238, v14212, v14213, v14214, v14215, v14216, v14217, v14218, v14219)
  t958 = concat(v14272, v14273, v14274, v14275, v14276, v14277, v14278, v14279, v14253, v14254, v14255, v14256, v14257, v14258, v14259, v14260)
  t959 = extract<63:56>(v15399)
  t960 = extract<55:48>(v15399)
  t961 = extract<47:40>(v15399)
  t962 = extract<39:32>(v15399)
  t963 = extract<31:24>(v15399)
  t964 = extract<23:16>(v15399)
  t965 = extract<15:8>(v15399)
  t966 = extract<63:56>(v15389)
  t967 = extract<55:48>(v15389)
  t968 = extract<47:40>(v15389)
  t969 = extract<39:32>(v15389)
  t970 = extract<31:24>(v15389)
  t971 = extract<23:16>(v15389)
  t972 = extract<15:8>(v15389)
  t973 = extract<63:56>(v15397)
  t974 = extract<55:48>(v15397)
  t975 = extract<47:40>(v15397)
  t976 = extract<39:32>(v15397)
  t977 = extract<31:24>(v15397)
  t978 = extract<23:16>(v15397)
  t979 = extract<15:8>(v15397)
  t980 = extract<63:56>(v15391)
  t981 = extract<55:48>(v15391)
  t982 = extract<47:40>(v15391)
  t983 = extract<39:32>(v15391)
  t984 = extract<31:24>(v15391)
  t985 = extract<23:16>(v15391)
  t986 = extract<15:8>(v15391)
  t987 = extract<63:56>(v15403)
  t988 = extract<55:48>(v15403)
  t989 = extract<47:40>(v15403)
  t990 = extract<39:32>(v15403)
  t991 = extract<31:24>(v15403)
  t992 = extract<23:16>(v15403)
  t993 = extract<15:8>(v15403)
  t994 = extract<63:56>(v15561)
  t995 = extract<55:48>(v15561)
  t996 = extract<47:40>(v15561)
  t997 = extract<39:32>(v15561)
  t998 = extract<31:24>(v15561)
  t999 = extract<23:16>(v15561)
  t1000 = extract<15:8>(v15561)
  t1001 = extract<63:56>(v15627)
  t1002 = extract<55:48>(v15627)
  t1003 = extract<47:40>(v15627)
  t1004 = extract<39:32>(v15627)
  t1005 = extract<31:24>(v15627)
  t1006 = extract<23:16>(v15627)
  t1007 = extract<15:8>(v15627)
  t1008 = extract<63:56>(v15666)
  t1009 = extract<55:48>(v15666)
  t1010 = extract<47:40>(v15666)
  t1011 = extract<39:32>(v15666)
  t1012 = extract<31:24>(v15666)
  t1013 = extract<23:16>(v15666)
  t1014 = extract<15:8>(v15666)
  t1015 = extract<63:56>(v15700)
  t1016 = extract<55:48>(v15700)
  t1017 = extract<47:40>(v15700)
  t1018 = extract<39:32>(v15700)
  t1019 = extract<31:24>(v15700)
  t1020 = extract<23:16>(v15700)
  t1021 = extract<15:8>(v15700)
  t1022 = extract<63:56>(v15810)
  t1023 = extract<55:48>(v15810)
  t1024 = extract<47:40>(v15810)
  t1025 = extract<39:32>(v15810)
  t1026 = extract<31:24>(v15810)
  t1027 = extract<23:16>(v15810)
  t1028 = extract<15:8>(v15810)
  t1029 = extract<7:0>(v15976)
  t1030 = (0x2 * extract<7:0>(v15976))
  t1031 = (0x3 * extract<7:0>(v15976))
  t1032 = (0x4 * extract<7:0>(v15976))
  t1033 = (0x5 * extract<7:0>(v15976))
  t1034 = (0x6 * extract<7:0>(v15976))
  t1035 = (0x7 * extract<7:0>(v15976))
  t1036 = (0x8 * extract<7:0>(v15976))
  t1037 = (0x9 * extract<7:0>(v15976))
  t1038 = (0xa * extract<7:0>(v15976))
  t1039 = (0xb * extract<7:0>(v15976))
  t1040 = (0xc * extract<7:0>(v15976))
  t1041 = (0xd * extract<7:0>(v15976))
  t1042 = (0xe * extract<7:0>(v15976))
  t1043 = (0xf * extract<7:0>(v15976))
  t1044 = (0x10 * extract<7:0>(v15976))
  t1045 = (0x11 * extract<7:0>(v15976))
  t1046 = (0x12 * extract<7:0>(v15976))
  t1047 = (0x13 * extract<7:0>(v15976))
  t1048 = (0x14 * extract<7:0>(v15976))
  t1049 = (0x15 * extract<7:0>(v15976))
  t1050 = (0x16 * extract<7:0>(v15976))
  t1051 = (0x17 * extract<7:0>(v15976))
  t1052 = (0x18 * extract<7:0>(v15976))
  t1053 = (0x19 * extract<7:0>(v15976))
  t1054 = (0x1a * extract<7:0>(v15976))
  t1055 = (0x1b * extract<7:0>(v15976))
  t1056 = (0x1c * extract<7:0>(v15976))
  t1057 = (0x1d * extract<7:0>(v15976))
  t1058 = (0x1e * extract<7:0>(v15976))
  t1059 = (0x1f * extract<7:0>(v15976))
  t1060 = (0x20 * extract<7:0>(v15976))
  t1061 = (0x21 * extract<7:0>(v15976))
  t1062 = (0x22 * extract<7:0>(v15976))
  t1063 = (0x23 * extract<7:0>(v15976))
  t1064 = (0x24 * extract<7:0>(v15976))
  t1065 = (0x25 * extract<7:0>(v15976))
  t1066 = (0x26 * extract<7:0>(v15976))
  t1067 = (0x27 * extract<7:0>(v15976))
  t1068 = (0x28 * extract<7:0>(v15976))
  t1069 = (0x29 * extract<7:0>(v15976))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411a72a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b0f6c2: mov rbp, rsp
    rbp = v2770;

    // 0x140b0f6cc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b0f6d7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b0f6e3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140b0f722: mov r11, rdx
    r11 = v2872;

    // 0x140b0f725: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140b0f72d: mov rcx, rdx
    rcx = v2876;

    // 0x140b0f73a: mov rsi, rcx
    rsi = v2880;

    // 0x140b0f740: mov r8, rsi
    r8 = v2901;

    // 0x140b0f765: mov r9, rdx
    r9 = v2876;

    // 0x140b0f76b: mov rdi, rcx
    rdi = v2938;

    // 0x140b0f780: mov r8, r11
    r8 = v2874;

    // 0x140b0f787: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140b0f79f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140b0f7ab: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140b0f7b7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140b0f7c6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140b0f7d5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140b0f7e4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140b0f7f3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140b0f802: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140b0f811: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140b0f819: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140b0f836: mov r11, r10
    r11 = v2818;

    // 0x140b0f84a: mov rcx, rdx
    rcx = v3166;

    // 0x140b0f84d: mov rdi, rdx
    rdi = v3166;

    // 0x140b0f864: mov rcx, r9
    rcx = v2936;

    // 0x140b0f889: add rcx, rdx
    rcx = v3238;

    // 0x140b0f89d: mov rdx, rdi
    rdx = v3176;

    // 0x140b0f8c1: mov r10, rcx
    r10 = v3320;

    // 0x140b0f8c4: mov r9, rcx
    r9 = v3320;

    // 0x140b0f8c7: xor r10, r8
    r10 = v3322;

    // 0x140b0f8ce: mov rcx, r10
    rcx = v3335;

    // 0x140b0f8d5: mov rdx, r10
    rdx = v3335;

    // 0x140b0f8e9: mov r14, r9
    r14 = v3326;

    // 0x140b0f8ec: xor r14, rbx
    r14 = v3364;

    // 0x140b0f8f3: mov rcx, r14
    rcx = v3375;

    // 0x140b0f8fa: mov r15, r14
    r15 = v3375;

    // 0x140b0f92f: mov r10, r9
    r10 = v3326;

    // 0x140b0f932: xor r10, r8
    r10 = v3445;

    // 0x140b0f939: mov rcx, r10
    rcx = v3456;

    // 0x140b0f940: mov r14, r10
    r14 = v3456;

    // 0x140b0f975: mov r14, r9
    r14 = v3326;

    // 0x140b0f978: mov r13, r9
    r13 = v3326;

    // 0x140b0f97f: xor r14, r10
    r14 = v3529;

    // 0x140b0f986: mov rcx, r14
    rcx = v3553;

    // 0x140b0f98d: mov r15, r14
    r15 = v3553;

    // 0x140b0f9b4: or rsi, r8
    rsi = v3617;

    // 0x140b0f9ce: imul rdi, rsi
    rdi = v3308;

    // 0x140b0f9e2: mov r8, qword ptr [rbp - 0x10]
    r8 = v3166;

    // 0x140b0f9f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2874;

    // 0x140b0fa06: mov r8, r13
    r8 = v3533;

    // 0x140b0fa0d: or r8, r9
    r8 = v3702;

    // 0x140b0fa1a: mov r15, r8
    r15 = v3713;

    // 0x140b0fa1d: xor r15, r14
    r15 = v3720;

    // 0x140b0fa24: mov rcx, r15
    rcx = v3731;

    // 0x140b0fa2b: mov rbx, r15
    rbx = v3731;

    // 0x140b0fa46: mov r13, r8
    r13 = v3713;

    // 0x140b0fa49: xor r13, r12
    r13 = v3771;

    // 0x140b0fa50: mov rcx, r13
    rcx = v3782;

    // 0x140b0fa57: mov r10, r13
    r10 = v3782;

    // 0x140b0fa8c: mov r15, r8
    r15 = v3713;

    // 0x140b0fa8f: xor r15, r14
    r15 = v3852;

    // 0x140b0fa96: mov rcx, r15
    rcx = v3863;

    // 0x140b0fa9d: mov r12, r15
    r12 = v3863;

    // 0x140b0faa4: shr r12, cl
    r12 = v3878;

    // 0x140b0facf: xor r8, r15
    r8 = v3929;

    // 0x140b0fad6: mov rcx, r8
    rcx = v3938;

    // 0x140b0fadd: mov r12, r8
    r12 = v3938;

    // 0x140b0fb09: imul rcx, rdi
    rcx = v3686;

    // 0x140b0fb0d: mov r11, qword ptr [rbp - 0x28]
    r11 = v3209;

    // 0x140b0fb41: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x140b0fb45: mov rbx, r15
    rbx = v4073;

    // 0x140b0fb61: mov r12, rdx
    r12 = v4103;

    // 0x140b0fb64: xor r12, r14
    r12 = v4105;

    // 0x140b0fb6b: mov rcx, r12
    rcx = v4116;

    // 0x140b0fb72: mov rdi, r12
    rdi = v4116;

    // 0x140b0fb9a: mov r14, rdx
    r14 = v4103;

    // 0x140b0fb9d: xor r14, rbx
    r14 = v4166;

    // 0x140b0fba4: mov rcx, r14
    rcx = v4177;

    // 0x140b0fbab: mov r12, r14
    r12 = v4177;

    // 0x140b0fbc9: mov rax, rdx
    rax = v4103;

    // 0x140b0fbcc: xor rax, r13
    rax = v4224;

    // 0x140b0fbd3: mov rcx, rax
    rcx = v4235;

    // 0x140b0fbda: mov r14, rax
    r14 = v4235;

    // 0x140b0fc05: xor rdx, rax
    rdx = v4291;

    // 0x140b0fc0c: mov rcx, rdx
    rcx = v4300;

    // 0x140b0fc13: mov r12, rdx
    r12 = v4300;

    // 0x140b0fc51: or rsi, r9
    rsi = v3628;

    // 0x140b0fc57: imul rsi, r10
    rsi = v4147;

    // 0x140b0fc7c: mov rsi, r15
    rsi = v4073;

    // 0x140b0fc8f: mov r15, qword ptr [rbp - 0x58]
    r15 = v2874;

    // 0x140b0fca6: mov rax, qword ptr [rbp - 0x50]
    rax = v3326;

    // 0x140b0fcb8: mov r12, r10
    r12 = v4494;

    // 0x140b0fcbb: xor r12, r13
    r12 = v4496;

    // 0x140b0fcc2: mov rcx, r12
    rcx = v4507;

    // 0x140b0fcc9: mov r14, r12
    r14 = v4507;

    // 0x140b0fcdd: mov rbx, r10
    rbx = v4494;

    // 0x140b0fce0: xor rbx, rsi
    rbx = v4536;

    // 0x140b0fce7: mov rcx, rbx
    rcx = v4547;

    // 0x140b0fcee: mov rax, rbx
    rax = v4547;

    // 0x140b0fd24: mov rbx, r10
    rbx = v4494;

    // 0x140b0fd27: xor rbx, rsi
    rbx = v4617;

    // 0x140b0fd2e: mov rcx, rbx
    rcx = v4628;

    // 0x140b0fd35: mov r12, rbx
    r12 = v4628;

    // 0x140b0fd6b: xor r10, rsi
    r10 = v4701;

    // 0x140b0fd72: mov rcx, r10
    rcx = v4710;

    // 0x140b0fd79: mov rbx, r10
    rbx = v4710;

    // 0x140b0fd9f: or rdi, r9
    rdi = v4389;

    // 0x140b0fda5: or rdi, rcx
    rdi = v4783;

    // 0x140b0fdbf: imul r8, rdi
    r8 = v4456;

    // 0x140b0fdd0: mov r13, qword ptr [rbp - 0x38]
    r13 = v2818;

    // 0x140b0fdde: mov rax, r10
    rax = v4847;

    // 0x140b0fde1: mov r8, qword ptr [rbp - 0x90]
    r8 = v2999;

    // 0x140b0fe20: imul rsi, rdi
    rsi = v4882;

    // 0x140b0fe8e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3038;

    // 0x140b0fe95: mov rcx, r10
    rcx = v4847;

    // 0x140b0fe9e: mov rdx, rcx
    rdx = v5099;

    // 0x140b0feae: mov rdx, rsi
    rdx = v5087;

    // 0x140b0fec4: imul rcx, rdi
    rcx = v5111;

    // 0x140b0fed8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3166;

    // 0x140b0fef0: mov r12, r15
    r12 = v4464;

    // 0x140b0ff01: mov r10, rcx
    r10 = v5194;

    // 0x140b0ff04: mov r14, rcx
    r14 = v5194;

    // 0x140b0ff0e: mov rcx, r10
    rcx = v5209;

    // 0x140b0ff15: mov rsi, r10
    rsi = v5209;

    // 0x140b0ff29: mov rbx, r14
    rbx = v5200;

    // 0x140b0ff33: mov rcx, rbx
    rcx = v5249;

    // 0x140b0ff3a: mov r11, rbx
    r11 = v5249;

    // 0x140b0ff8c: mov r8, r14
    r8 = v5200;

    // 0x140b0ff96: mov rcx, r8
    rcx = v5368;

    // 0x140b0ff9d: mov r9, r8
    r9 = v5368;

    // 0x140b0ffe2: mov r8, r14
    r8 = v5200;

    // 0x140b0ffec: mov rcx, r8
    rcx = v5469;

    // 0x140b0fff3: mov r9, r8
    r9 = v5469;

    // 0x140b10038: or rcx, rdi
    rcx = v4799;

    // 0x140b1004b: imul rdx, rcx
    rdx = v5180;

    // 0x140b10056: mov r10, qword ptr [rbp - 0x80]
    r10 = v2936;

    // 0x140b1005d: add r15, rsi
    r15 = v5613;

    // 0x140b10064: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3012;

    // 0x140b1006b: mov eax, r15d
    rax = t1;

    // 0x140b1006e: and eax, 0x126e2e5c
    rax = t2;

    // 0x140b10073: add rax, rax
    rax = t3;

    // 0x140b10080: add r8, r15
    r8 = t4;

    // 0x140b10083: mov r9, r8
    r9 = v5663;

    // 0x140b10086: sub r8, rax
    r8 = t5;

    // 0x140b10096: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2880;

    // 0x140b100b1: mov rsi, r15
    rsi = v5640;

    // 0x140b100b4: and rsi, r12
    rsi = t6;

    // 0x140b100b7: and r9, r12
    r9 = t7;

    // 0x140b100ba: mov rax, r15
    rax = v5640;

    // 0x140b100bd: shr rax, 0x21
    rax = t8;

    // 0x140b100c1: mov rdx, r15
    rdx = v5640;

    // 0x140b100c4: shr rdx, 0x20
    rdx = t9;

    // 0x140b100c8: mov r14d, edx
    r14 = t10;

    // 0x140b100cb: and r14d, 0x5df17e27
    r14 = t11;

    // 0x140b100d5: mov ebx, eax
    rbx = t12;

    // 0x140b100d7: adc ebx, 0
    rbx = t13;

    // 0x140b100da: and r8, r12
    r8 = t14;

    // 0x140b100e0: sbb ebx, r14d
    rbx = t15;

    // 0x140b100e3: add ebx, 0x6ef8bf13
    rbx = t16;

    // 0x140b100e9: shl rbx, 0x21
    rbx = t17;

    // 0x140b100ed: or rbx, r8
    rbx = t18;

    // 0x140b100fd: add rbx, r8
    rbx = t19;

    // 0x140b1010a: mov r14, r10
    r14 = v5611;

    // 0x140b10124: mov r12, r13
    r12 = v4838;

    // 0x140b1012a: mov r13, qword ptr [rbp - 0x10]
    r13 = v3166;

    // 0x140b1012e: mov r8, r13
    r8 = v5885;

    // 0x140b10141: imul r9, rcx
    r9 = v5899;

    // 0x140b10165: mov r8, qword ptr [rbp - 0x58]
    r8 = v2874;

    // 0x140b10170: add r10, rcx
    r10 = v5952;

    // 0x140b1017a: mov edi, r15d
    rdi = t20;

    // 0x140b1017d: and edi, 0xeb9c681d
    rdi = t21;

    // 0x140b10183: add rdi, rdi
    rdi = t22;

    // 0x140b10190: add rcx, r15
    rcx = t23;

    // 0x140b10193: mov r9, rcx
    r9 = v6000;

    // 0x140b10196: sub rcx, rdi
    rcx = t24;

    // 0x140b1019d: mov r10, r8
    r10 = v5946;

    // 0x140b101a0: add rbx, r11
    rbx = v5855;

    // 0x140b101ba: and r9, rdi
    r9 = t25;

    // 0x140b101bd: and edx, 0x219592c9
    rdx = t26;

    // 0x140b101c6: adc eax, 0
    rax = t27;

    // 0x140b101c9: and rcx, rdi
    rcx = t28;

    // 0x140b101cf: sbb eax, edx
    rax = t29;

    // 0x140b101d1: add eax, 0x10cac964
    rax = t30;

    // 0x140b101d6: shl rax, 0x21
    rax = t31;

    // 0x140b101da: mov r15, qword ptr [rbp - 0x100]
    r15 = v3038;

    // 0x140b101e1: sub rcx, r15
    rcx = t32;

    // 0x140b101e4: add rcx, rax
    rcx = t33;

    // 0x140b101e7: sub rcx, r8
    rcx = t34;

    // 0x140b101f4: add rax, rcx
    rax = t35;

    // 0x140b1020b: add rcx, rax
    rcx = v6161;

    // 0x140b10232: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4474;

    // 0x140b10236: add rcx, qword ptr [rbp - 0x20]
    rcx = v4051;

    // 0x140b10244: mov r9, rcx
    r9 = v6221;

    // 0x140b10247: mov r10, rcx
    r10 = v6221;

    // 0x140b1024a: xor r9, r8
    r9 = v6229;

    // 0x140b10251: mov rcx, r9
    rcx = v6242;

    // 0x140b10258: mov rsi, r9
    rsi = v6242;

    // 0x140b1026f: mov r11, r10
    r11 = v6233;

    // 0x140b10272: mov r15, r10
    r15 = v6233;

    // 0x140b10275: xor r11, r9
    r11 = v6278;

    // 0x140b1027c: mov rcx, r11
    rcx = v6291;

    // 0x140b10283: mov r10, r11
    r10 = v6291;

    // 0x140b102bf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4085;

    // 0x140b102c3: add rcx, qword ptr [rbp - 0x50]
    rcx = v3326;

    // 0x140b102d1: mov r8, rcx
    r8 = v6394;

    // 0x140b102d4: mov r11, rcx
    r11 = v6394;

    // 0x140b102d7: xor r8, rsi
    r8 = v6402;

    // 0x140b102de: mov rcx, r8
    rcx = v6415;

    // 0x140b102e5: mov rax, r8
    rax = v6415;

    // 0x140b102f2: mov rdx, rax
    rdx = v6444;

    // 0x140b102ff: mov r9, r11
    r9 = v6406;

    // 0x140b10302: mov rax, r11
    rax = v6406;

    // 0x140b10305: xor r9, r8
    r9 = v6453;

    // 0x140b1030c: mov rcx, r9
    rcx = v6466;

    // 0x140b10313: mov r11, r9
    r11 = v6466;

    // 0x140b10354: mov r8, rax
    r8 = v6457;

    // 0x140b10357: xor r8, rsi
    r8 = v6546;

    // 0x140b1035e: mov rcx, r8
    rcx = v6568;

    // 0x140b10365: mov r11, r8
    r11 = v6568;

    // 0x140b103a5: xor rax, rsi
    rax = v6655;

    // 0x140b103ac: mov rcx, rax
    rcx = v6664;

    // 0x140b103b3: mov r11, rax
    r11 = v6664;

    // 0x140b103fa: mov r8, r15
    r8 = v6282;

    // 0x140b103fd: xor r8, rsi
    r8 = v6757;

    // 0x140b10404: mov rcx, r8
    rcx = v6779;

    // 0x140b1040b: mov r11, r8
    r11 = v6779;

    // 0x140b1041f: mov rax, qword ptr [rbp - 0x70]
    rax = v5621;

    // 0x140b1042e: mov rbx, r10
    rbx = v6331;

    // 0x140b1046a: mov r8, r15
    r8 = v6282;

    // 0x140b1046d: xor r8, rsi
    r8 = v6902;

    // 0x140b10474: mov rcx, r8
    rcx = v6913;

    // 0x140b1047b: mov r10, r8
    r10 = v6913;

    // 0x140b104d0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3246;

    // 0x140b104f3: add r10, r14
    r10 = v7090;

    // 0x140b10500: mov r14, r12
    r14 = v5876;

    // 0x140b10506: mov rax, qword ptr [rbp - 0xc8]
    rax = v4853;

    // 0x140b10532: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3025;

    // 0x140b10536: mov r11, rbx
    r11 = v7155;

    // 0x140b10539: xor r11, r9
    r11 = t36;

    // 0x140b1053c: imul r11, r9
    r11 = t37;

    // 0x140b10540: mov rcx, r11
    rcx = v7166;

    // 0x140b10543: shr rcx, 0x3c
    rcx = t38;

    // 0x140b10547: mov rsi, r11
    rsi = v7166;

    // 0x140b1054a: shr rsi, 0x20
    rsi = t39;

    // 0x140b1054e: shr rsi, cl
    rsi = t40;

    // 0x140b1055e: add rax, r8
    rax = v7197;

    // 0x140b10561: xor rsi, r11
    rsi = t41;

    // 0x140b10564: imul rsi, r9
    rsi = t42;

    // 0x140b10572: mov r9, rbx
    r9 = v7155;

    // 0x140b10575: xor r9, r8
    r9 = t43;

    // 0x140b10578: imul r9, r8
    r9 = t44;

    // 0x140b1057c: mov rcx, r9
    rcx = v7235;

    // 0x140b1057f: shr rcx, 0x3c
    rcx = t45;

    // 0x140b10583: mov rdx, r9
    rdx = v7235;

    // 0x140b10586: shr rdx, 0x20
    rdx = t46;

    // 0x140b1058a: shr rdx, cl
    rdx = t47;

    // 0x140b1058d: xor rdx, r9
    rdx = t48;

    // 0x140b10590: imul rdx, r8
    rdx = t49;

    // 0x140b10594: xor rsi, rdx
    rsi = t50;

    // 0x140b105a1: mov r9, rbx
    r9 = v7155;

    // 0x140b105a4: mov rdi, rbx
    rdi = v7155;

    // 0x140b105a7: xor r9, r8
    r9 = t51;

    // 0x140b105aa: imul r9, r8
    r9 = t52;

    // 0x140b105ae: mov rcx, r9
    rcx = v7295;

    // 0x140b105b1: shr rcx, 0x3c
    rcx = t53;

    // 0x140b105b5: mov rbx, r9
    rbx = v7295;

    // 0x140b105b8: shr rbx, 0x20
    rbx = t54;

    // 0x140b105bc: shr rbx, cl
    rbx = t55;

    // 0x140b105c9: add r15, rsi
    r15 = t56;

    // 0x140b105cc: xor rbx, r9
    rbx = t57;

    // 0x140b105cf: imul rbx, r8
    rbx = t58;

    // 0x140b105d3: xor rbx, rdx
    rbx = t59;

    // 0x140b105e0: mov r8, rdi
    r8 = v7286;

    // 0x140b105e3: xor r8, rsi
    r8 = t60;

    // 0x140b105e6: imul r8, rsi
    r8 = t61;

    // 0x140b105ea: mov rcx, r8
    rcx = v7363;

    // 0x140b105ed: shr rcx, 0x3c
    rcx = t62;

    // 0x140b105f1: mov r9, r8
    r9 = v7363;

    // 0x140b105f4: shr r9, 0x20
    r9 = t63;

    // 0x140b105f8: shr r9, cl
    r9 = t64;

    // 0x140b10605: xor rcx, rbx
    rcx = t65;

    // 0x140b10608: xor r9, r8
    r9 = t66;

    // 0x140b1060b: imul r9, rsi
    r9 = t67;

    // 0x140b1060f: xor r9, rdx
    r9 = t68;

    // 0x140b1061c: xor r8, r9
    r8 = t69;

    // 0x140b1061f: mov r12, qword ptr [rbp - 0x58]
    r12 = v2874;

    // 0x140b1062d: or r8, rcx
    r8 = t70;

    // 0x140b10630: sete sil
    rsi = t71;

    // 0x140b1063e: mov r9, rdi
    r9 = v7286;

    // 0x140b10641: xor r9, r8
    r9 = t72;

    // 0x140b10644: imul r9, r8
    r9 = t73;

    // 0x140b10648: mov rcx, r9
    rcx = v7465;

    // 0x140b1064b: shr rcx, 0x3c
    rcx = t74;

    // 0x140b1064f: mov rbx, r9
    rbx = v7465;

    // 0x140b10652: shr rbx, 0x20
    rbx = t75;

    // 0x140b10656: shr rbx, cl
    rbx = t76;

    // 0x140b10663: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5960;

    // 0x140b1066a: mov r11, qword ptr [rbp - 0x150]
    r11 = v6173;

    // 0x140b10675: xor rbx, r9
    rbx = t77;

    // 0x140b10678: imul rbx, r8
    rbx = t78;

    // 0x140b1067c: xor rbx, rdx
    rbx = t79;

    // 0x140b1069b: sete dl
    rdx = t80;

    // 0x140b1069e: and edx, esi
    rdx = t81;

    // 0x140b106a0: mov rcx, rdx
    rcx = v7555;

    // 0x140b106b1: mov rdi, r14
    rdi = v7112;

    // 0x140b106c4: mov rax, rbx
    rax = v7550;

    // 0x140b106cb: mov r8, qword ptr [rbp - 0x88]
    r8 = v3077;

    // 0x140b106d2: imul rsi, r8
    rsi = t82;

    // 0x140b106d6: mov rdx, rsi
    rdx = v7607;

    // 0x140b106d9: shr rdx, 0x21
    rdx = t83;

    // 0x140b106dd: add edx, eax
    rdx = t84;

    // 0x140b106df: imul r15, rcx
    r15 = t85;

    // 0x140b106ed: mov rax, r13
    rax = v7633;

    // 0x140b106f0: sub rax, r15
    rax = t86;

    // 0x140b106fe: mov rax, r9
    rax = v7548;

    // 0x140b10704: mov rdi, rax
    rdi = v7676;

    // 0x140b10718: adc edx, -1
    rdx = t87;

    // 0x140b1071b: lea rcx, [rbx + rsi]
    rcx = t88;

    // 0x140b1071f: and rsi, r11
    rsi = t89;

    // 0x140b10722: mov rax, rcx
    rax = v7712;

    // 0x140b10725: and rax, r11
    rax = t90;

    // 0x140b10728: sub rcx, r9
    rcx = t91;

    // 0x140b1072b: mov r10, r9
    r10 = v7548;

    // 0x140b1073b: seta r9b
    r9 = t92;

    // 0x140b1073f: and rcx, r11
    rcx = t93;

    // 0x140b10745: adc r9d, edx
    r9 = t94;

    // 0x140b10748: mov rsi, r8
    rsi = v7605;

    // 0x140b1074b: mov rax, r8
    rax = v7605;

    // 0x140b1074e: and rax, r11
    rax = t95;

    // 0x140b10751: add r8, r10
    r8 = t96;

    // 0x140b10754: and r8, r11
    r8 = t97;

    // 0x140b1075e: mov edx, r9d
    rdx = t94;

    // 0x140b10761: shr edx, 0x1e
    rdx = t98;

    // 0x140b10764: and edx, 1
    rdx = t99;

    // 0x140b1076b: shr rsi, 0x21
    rsi = t100;

    // 0x140b10772: adc esi, 0
    rsi = t101;

    // 0x140b1077c: shr esi, 0x1e
    rsi = t102;

    // 0x140b1077f: and esi, 1
    rsi = t103;

    // 0x140b10782: xor sil, bl
    rsi = t104;

    // 0x140b10788: xor r10b, dl
    r10 = t105;

    // 0x140b1078b: and r10b, sil
    r10 = t106;

    // 0x140b1078e: xor r10b, dl
    r10 = t107;

    // 0x140b10791: shl r9, 0x21
    r9 = t108;

    // 0x140b10795: or r9, rcx
    r9 = t109;

    // 0x140b107a2: mov rax, r9
    rax = v7942;

    // 0x140b107a5: xor rax, r14
    rax = t110;

    // 0x140b107a8: imul rax, r14
    rax = t111;

    // 0x140b107ac: mov rcx, rax
    rcx = v7960;

    // 0x140b107af: shr rcx, 0x3c
    rcx = t112;

    // 0x140b107b3: mov rdx, rax
    rdx = v7960;

    // 0x140b107b6: shr rdx, 0x20
    rdx = t113;

    // 0x140b107ba: shr rdx, cl
    rdx = t114;

    // 0x140b107c7: mov r8, r9
    r8 = v7942;

    // 0x140b107ca: xor r8, r11
    r8 = t115;

    // 0x140b107cd: imul r8, r11
    r8 = t116;

    // 0x140b107d1: mov rcx, r8
    rcx = v8000;

    // 0x140b107d4: shr rcx, 0x3c
    rcx = t117;

    // 0x140b107d8: mov rdi, r8
    rdi = v8000;

    // 0x140b107db: shr rdi, 0x20
    rdi = t118;

    // 0x140b107df: shr rdi, cl
    rdi = t119;

    // 0x140b107e2: xor rdx, rax
    rdx = t120;

    // 0x140b107e5: imul rdx, r14
    rdx = t121;

    // 0x140b107e9: xor rdi, r8
    rdi = t122;

    // 0x140b107ec: imul rdi, r11
    rdi = t123;

    // 0x140b107f0: xor rdi, rdx
    rdi = t124;

    // 0x140b107fd: xor rax, rdi
    rax = t125;

    // 0x140b1080a: mov r8, r9
    r8 = v7942;

    // 0x140b1080d: xor r8, rdi
    r8 = t126;

    // 0x140b10810: imul r8, rdi
    r8 = t127;

    // 0x140b10814: mov rcx, r8
    rcx = v8078;

    // 0x140b10817: shr rcx, 0x3c
    rcx = t128;

    // 0x140b1081b: mov r11, r8
    r11 = v8078;

    // 0x140b1081e: shr r11, 0x20
    r11 = t129;

    // 0x140b10822: shr r11, cl
    r11 = t130;

    // 0x140b10825: xor r11, r8
    r11 = t131;

    // 0x140b10828: imul r11, rdi
    r11 = t132;

    // 0x140b1082c: xor r11, rdx
    r11 = t133;

    // 0x140b10839: xor rdi, r11
    rdi = t134;

    // 0x140b1083c: or rdi, rax
    rdi = t135;

    // 0x140b10849: xor r9, rax
    r9 = t136;

    // 0x140b1084c: imul r9, rax
    r9 = t137;

    // 0x140b10850: mov rcx, r9
    rcx = v8150;

    // 0x140b10853: shr rcx, 0x3c
    rcx = t138;

    // 0x140b10857: mov r8, r9
    r8 = v8150;

    // 0x140b1085a: shr r8, 0x20
    r8 = t139;

    // 0x140b1085e: shr r8, cl
    r8 = t140;

    // 0x140b10861: xor r8, r9
    r8 = t141;

    // 0x140b10864: imul r8, rax
    r8 = t142;

    // 0x140b10868: xor r8, rdx
    r8 = t143;

    // 0x140b10875: xor rax, r8
    rax = t144;

    // 0x140b10878: or rax, rdi
    rax = t145;

    // 0x140b1087b: not r10b
    r10 = t146;

    // 0x140b1087e: setne al
    rax = t147;

    // 0x140b10881: and al, r10b
    rax = t148;

    // 0x140b10884: xor bl, al
    rbx = t149;

    // 0x140b10886: and bl, sil
    rbx = t150;

    // 0x140b1088f: mov r11, r12
    r11 = v7428;

    // 0x140b108a5: mov r14, qword ptr [rbp - 0x10]
    r14 = v6379;

    // 0x140b108be: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6282;

    // 0x140b108c2: xor rdi, rsi
    rdi = v8294;

    // 0x140b108c9: mov rcx, rdi
    rcx = v8305;

    // 0x140b108d0: mov rdx, rdi
    rdx = v8305;

    // 0x140b108e7: mov r8, qword ptr [rbp - 0x30]
    r8 = v6457;

    // 0x140b108eb: xor r8, rdi
    r8 = v8341;

    // 0x140b108f2: mov rcx, r8
    rcx = v8352;

    // 0x140b108f9: mov r10, r8
    r10 = v8352;

    // 0x140b1091c: xor bl, al
    rbx = t151;

    // 0x140b1091e: movzx eax, bl
    rax = t152;

    // 0x140b1092b: or rax, qword ptr [rbp - 0x50]
    rax = v7656;

    // 0x140b10936: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7637;

    // 0x140b10942: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x140b1095e: lea r8, [r15 + rsi]
    r8 = v7629;

    // 0x140b10962: sub rcx, r8
    rcx = t153;

    // 0x140b1096f: add rsi, rcx
    rsi = t154;

    // 0x140b10992: mov r9, qword ptr [rbp - 0x130]
    r9 = v5200;

    // 0x140b109a0: mov rcx, r9
    rcx = v8571;

    // 0x140b109a7: mov r11, r9
    r11 = v8571;

    // 0x140b109c7: mov rax, r14
    rax = v8553;

    // 0x140b109d2: mov rdi, rax
    rdi = v8641;

    // 0x140b109e7: add r8, rsi
    r8 = v8517;

    // 0x140b109ea: mov rcx, r11
    rcx = v8661;

    // 0x140b109ed: sub rcx, r8
    rcx = t155;

    // 0x140b109fa: add rax, rcx
    rax = t156;

    // 0x140b10a01: sub r13, r8
    r13 = t157;

    // 0x140b10a04: sub r13, rax
    r13 = v8716;

    // 0x140b10a11: mov r14, qword ptr [rbp - 0x78]
    r14 = v3025;

    // 0x140b10a15: mov r9, r14
    r9 = v8734;

    // 0x140b10a18: xor r9, rdi
    r9 = t158;

    // 0x140b10a1b: imul r9, rdi
    r9 = t159;

    // 0x140b10a1f: mov rcx, r9
    rcx = v8745;

    // 0x140b10a22: shr rcx, 0x3c
    rcx = t160;

    // 0x140b10a26: mov rdx, r9
    rdx = v8745;

    // 0x140b10a29: shr rdx, 0x20
    rdx = t161;

    // 0x140b10a2d: shr rdx, cl
    rdx = t162;

    // 0x140b10a3a: mov r11, r14
    r11 = v8734;

    // 0x140b10a3d: xor r11, r10
    r11 = t163;

    // 0x140b10a40: imul r11, r10
    r11 = t164;

    // 0x140b10a44: mov rcx, r11
    rcx = v8785;

    // 0x140b10a47: shr rcx, 0x3c
    rcx = t165;

    // 0x140b10a4b: mov rbx, r11
    rbx = v8785;

    // 0x140b10a4e: shr rbx, 0x20
    rbx = t166;

    // 0x140b10a52: shr rbx, cl
    rbx = t167;

    // 0x140b10a55: xor rdx, r9
    rdx = t168;

    // 0x140b10a58: imul rdx, rdi
    rdx = t169;

    // 0x140b10a5c: xor rbx, r11
    rbx = t170;

    // 0x140b10a5f: imul rbx, r10
    rbx = t171;

    // 0x140b10a63: xor rbx, rdx
    rbx = t172;

    // 0x140b10a70: xor rdi, rbx
    rdi = t173;

    // 0x140b10a7d: mov r10, r14
    r10 = v8734;

    // 0x140b10a80: xor r10, r9
    r10 = t174;

    // 0x140b10a83: imul r10, r9
    r10 = t175;

    // 0x140b10a87: mov rcx, r10
    rcx = v8863;

    // 0x140b10a8a: shr rcx, 0x3c
    rcx = t176;

    // 0x140b10a8e: mov r11, r10
    r11 = v8863;

    // 0x140b10a91: shr r11, 0x20
    r11 = t177;

    // 0x140b10a95: shr r11, cl
    r11 = t178;

    // 0x140b10a98: xor r11, r10
    r11 = t179;

    // 0x140b10a9b: imul r11, r9
    r11 = t180;

    // 0x140b10a9f: xor r11, rdx
    r11 = t181;

    // 0x140b10aac: xor r10, r11
    r10 = t182;

    // 0x140b10ab9: mov r11, r14
    r11 = v8734;

    // 0x140b10abc: xor r11, r9
    r11 = t183;

    // 0x140b10abf: imul r11, r9
    r11 = t184;

    // 0x140b10ac3: mov rcx, r11
    rcx = v8930;

    // 0x140b10ac6: shr rcx, 0x3c
    rcx = t185;

    // 0x140b10aca: mov rbx, r11
    rbx = v8930;

    // 0x140b10acd: shr rbx, 0x20
    rbx = t186;

    // 0x140b10ad1: shr rbx, cl
    rbx = t187;

    // 0x140b10ad4: or r10, rdi
    r10 = t188;

    // 0x140b10ad7: xor rbx, r11
    rbx = t189;

    // 0x140b10ada: imul rbx, r9
    rbx = t190;

    // 0x140b10ade: xor rbx, rdx
    rbx = t191;

    // 0x140b10aeb: xor rcx, rbx
    rcx = t192;

    // 0x140b10aee: mov r12, qword ptr [rbp - 0x58]
    r12 = v2874;

    // 0x140b10b02: or rcx, r10
    rcx = t193;

    // 0x140b10b05: sete bl
    rbx = t194;

    // 0x140b10b12: mov r9, r14
    r9 = v8734;

    // 0x140b10b15: xor r9, rdi
    r9 = t195;

    // 0x140b10b18: imul r9, rdi
    r9 = t196;

    // 0x140b10b1c: mov rcx, r9
    rcx = v9037;

    // 0x140b10b1f: shr rcx, 0x3c
    rcx = t197;

    // 0x140b10b23: mov r10, r9
    r10 = v9037;

    // 0x140b10b26: shr r10, 0x20
    r10 = t198;

    // 0x140b10b2a: shr r10, cl
    r10 = t199;

    // 0x140b10b2d: xor r10, r9
    r10 = t200;

    // 0x140b10b30: imul r10, rdi
    r10 = t201;

    // 0x140b10b34: xor r10, rdx
    r10 = t202;

    // 0x140b10b3b: mov rcx, r10
    rcx = v9077;

    // 0x140b10b3e: sub rcx, r8
    rcx = t203;

    // 0x140b10b41: sub rcx, rax
    rcx = v9097;

    // 0x140b10b44: sub rcx, r13
    rcx = v9105;

    // 0x140b10b51: add rdx, rcx
    rdx = t204;

    // 0x140b10b54: add r15, qword ptr [rbp - 0x140]
    r15 = t205;

    // 0x140b10b5b: add r15, qword ptr [rbp - 0x20]
    r15 = v9131;

    // 0x140b10b5f: add r15, rsi
    r15 = v9139;

    // 0x140b10b62: add r15, rax
    r15 = v9147;

    // 0x140b10b65: add r15, r13
    r15 = v9155;

    // 0x140b10b72: add rax, r15
    rax = t206;

    // 0x140b10b7c: mov r10, rbx
    r10 = v9181;

    // 0x140b10b7f: add rax, rdx
    rax = v9173;

    // 0x140b10b93: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2805;

    // 0x140b10b9a: imul rax, rcx
    rax = t207;

    // 0x140b10b9e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2901;

    // 0x140b10ba5: add rcx, rdx
    rcx = t208;

    // 0x140b10ba8: add rax, rdx
    rax = t209;

    // 0x140b10bb5: lea r8, [rcx + rsi]
    r8 = t210;

    // 0x140b10bb9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7555;

    // 0x140b10bbd: imul r8, rdi
    r8 = t211;

    // 0x140b10bc1: sub rax, r8
    rax = t212;

    // 0x140b10bc4: add rax, rsi
    rax = t213;

    // 0x140b10bc7: mov rdx, rax
    rdx = v9257;

    // 0x140b10bca: mov r15, qword ptr [rbp - 0x50]
    r15 = v7656;

    // 0x140b10bd2: sub rcx, r8
    rcx = t214;

    // 0x140b10bd5: mov r9, r8
    r9 = v9245;

    // 0x140b10bd8: sub rcx, rdx
    rcx = v9273;

    // 0x140b10bdb: add rcx, rsi
    rcx = t215;

    // 0x140b10bde: add r9, qword ptr [rbp - 0xd8]
    r9 = t216;

    // 0x140b10be5: sub rax, rdx
    rax = v9257;

    // 0x140b10be8: add r9, rdx
    r9 = v9299;

    // 0x140b10beb: mov r8, qword ptr [rbp - 0x30]
    r8 = v8428;

    // 0x140b10bef: mov r12, r8
    r12 = v9323;

    // 0x140b10bf2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8276;

    // 0x140b10bf6: or r12, rsi
    r12 = v9327;

    // 0x140b10bf9: mov rdx, r12
    rdx = v9329;

    // 0x140b10c00: sub rax, rdx
    rax = v9307;

    // 0x140b10c03: sub rcx, rdx
    rcx = v9291;

    // 0x140b10c06: add r9, rdx
    r9 = v9315;

    // 0x140b10c09: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8641;

    // 0x140b10c0d: mov rdx, rbx
    rdx = v9366;

    // 0x140b10c14: or rdx, r11
    rdx = v9004;

    // 0x140b10c22: sub rcx, rax
    rcx = v9350;

    // 0x140b10c25: add r9, rax
    r9 = v9358;

    // 0x140b10c2c: add r9, rcx
    r9 = v9411;

    // 0x140b10c36: mov rax, qword ptr [rbp - 0x108]
    rax = v2986;

    // 0x140b10c3d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3090;

    // 0x140b10c44: sub rax, rcx
    rax = t217;

    // 0x140b10c47: or rdi, r15
    rdi = v9243;

    // 0x140b10c4a: or rdi, r10
    rdi = v9454;

    // 0x140b10c4d: mov r13, r10
    r13 = v9192;

    // 0x140b10c54: or rdi, rsi
    rdi = v9461;

    // 0x140b10c57: or rdi, rdx
    rdi = v9481;

    // 0x140b10c5a: or rdi, r8
    rdi = v9488;

    // 0x140b10c64: imul rax, rdi
    rax = t218;

    // 0x140b10c68: add rax, rcx
    rax = t219;

    // 0x140b10c7c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x140b10c90: mov r10, qword ptr [rbp - 0x90]
    r10 = v2999;

    // 0x140b10ca5: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6635;

    // 0x140b10cbc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3246;

    // 0x140b10ce2: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6735;

    // 0x140b10cec: or rsi, r13
    rsi = v9656;

    // 0x140b10cf5: mov r13, qword ptr [rbp - 0x160]
    r13 = v6984;

    // 0x140b10cff: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6878;

    // 0x140b10d03: mov rax, rdi
    rax = v9690;

    // 0x140b10d06: mov r11, qword ptr [rbp - 0x128]
    r11 = v6366;

    // 0x140b10d10: or rax, rsi
    rax = v9696;

    // 0x140b10d13: or rax, rbx
    rax = v9703;

    // 0x140b10d16: mov r8, r10
    r8 = v9559;

    // 0x140b10d19: imul r8, rax
    r8 = v9717;

    // 0x140b10d34: add r9, qword ptr [rbp - 0xf8]
    r9 = t220;

    // 0x140b10d3b: imul r9, rax
    r9 = v9752;

    // 0x140b10d3f: add r9, rsi
    r9 = t221;

    // 0x140b10d8b: imul rdx, r14
    rdx = v9886;

    // 0x140b10d9c: imul rcx, qword ptr [rbp - 0x80]
    rcx = v2936;

    // 0x140b10daf: imul rdx, rax
    rdx = v9917;

    // 0x140b10dc0: imul rax, qword ptr [rbp - 0x190]
    rax = v3051;

    // 0x140b10dd9: mov r14, qword ptr [rbp - 0x180]
    r14 = v3064;

    // 0x140b10dea: lea rax, [r14 + rbx]
    rax = v9960;

    // 0x140b10dee: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5692;

    // 0x140b10df8: mov r15, qword ptr [rbp - 0x28]
    r15 = v7555;

    // 0x140b10dfc: imul r15, rax
    r15 = t222;

    // 0x140b10e00: mov rdx, r11
    rdx = v9964;

    // 0x140b10e03: sub rdx, r15
    rdx = t223;

    // 0x140b10e06: add r12, rdx
    r12 = t224;

    // 0x140b10e09: mov r9, qword ptr [rbp - 0x50]
    r9 = v7656;

    // 0x140b10e1b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5200;

    // 0x140b10e22: mov rdi, rsi
    rdi = v10006;

    // 0x140b10e2c: mov rcx, rdi
    rcx = v10017;

    // 0x140b10e33: mov r13, rdi
    r13 = v10017;

    // 0x140b10e3d: sub rdx, r9
    rdx = v9982;

    // 0x140b10e40: add rdx, rbx
    rdx = t225;

    // 0x140b10e5b: mov rcx, rsi
    rcx = v10082;

    // 0x140b10e62: mov rdi, rsi
    rdi = v10082;

    // 0x140b10e91: lea rcx, [r15 + r9]
    rcx = v9976;

    // 0x140b10e95: sub rax, rcx
    rax = t226;

    // 0x140b10e98: mov rdi, r11
    rdi = v9964;

    // 0x140b10e9b: sub rdi, rcx
    rdi = t227;

    // 0x140b10e9e: add rdi, rsi
    rdi = t228;

    // 0x140b10eab: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7548;

    // 0x140b10eb6: add rsi, rdx
    rsi = t229;

    // 0x140b10ebe: sub rax, rsi
    rax = v10146;

    // 0x140b10ec1: mov r11, qword ptr [rbp - 0x60]
    r11 = v8276;

    // 0x140b10ec9: sub rdi, rsi
    rdi = v10164;

    // 0x140b10ecc: mov r8, rsi
    r8 = v10188;

    // 0x140b10ecf: sub rdi, rax
    rdi = v10206;

    // 0x140b10edc: add rsi, rdi
    rsi = t230;

    // 0x140b10ee3: add r14, rdx
    r14 = v10054;

    // 0x140b10ee6: add r9, r8
    r9 = v10214;

    // 0x140b10ee9: sub r14, r8
    r14 = v10238;

    // 0x140b10eec: add r15, qword ptr [rbp - 0x178]
    r15 = t231;

    // 0x140b10ef3: sub r12, r9
    r12 = v9990;

    // 0x140b10ef6: add r15, r9
    r15 = v10262;

    // 0x140b10ef9: sub r12, rax
    r12 = v10270;

    // 0x140b10efc: sub r14, rax
    r14 = v10254;

    // 0x140b10eff: add r15, rax
    r15 = v10278;

    // 0x140b10f02: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8641;

    // 0x140b10f0a: sub r12, rsi
    r12 = v10286;

    // 0x140b10f0d: sub r14, rsi
    r14 = v10294;

    // 0x140b10f10: add r15, rsi
    r15 = v10302;

    // 0x140b10f18: sub r14, r12
    r14 = v10324;

    // 0x140b10f1b: add r15, r12
    r15 = v10332;

    // 0x140b10f1e: mov r8, qword ptr [rbp - 0x20]
    r8 = v9192;

    // 0x140b10f26: add r15, r14
    r15 = v10352;

    // 0x140b10f29: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7870;

    // 0x140b10f30: shl rdx, 0x21
    rdx = t232;

    // 0x140b10f34: add rdx, qword ptr [rbp - 0xc0]
    rdx = t233;

    // 0x140b10f3b: mov rax, qword ptr [rbp - 0x128]
    rax = v6366;

    // 0x140b10f4e: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t152;

    // 0x140b10f53: mov rdi, rax
    rdi = v10423;

    // 0x140b10f56: mov eax, ecx
    rax = t152;

    // 0x140b10f58: xor al, 1
    rax = t234;

    // 0x140b10f5a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9636;

    // 0x140b10f61: or r9, r11
    r9 = v10441;

    // 0x140b10f64: or r9, rbx
    r9 = v10443;

    // 0x140b10f67: movzx eax, al
    rax = t235;

    // 0x140b10f6a: or r9, rax
    r9 = t236;

    // 0x140b10f77: imul rax, rdx
    rax = t237;

    // 0x140b10f7b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3077;

    // 0x140b10f82: lea rcx, [rax + rsi]
    rcx = t238;

    // 0x140b10f86: imul r9, rcx
    r9 = t239;

    // 0x140b10f8a: mov rcx, rdx
    rcx = v10383;

    // 0x140b10f97: imul rcx, rdx
    rcx = t240;

    // 0x140b10f9b: imul rsi, rdx
    rsi = t241;

    // 0x140b10f9f: add rsi, rax
    rsi = t242;

    // 0x140b10fa2: add rcx, r9
    rcx = t243;

    // 0x140b10fa5: sub rsi, r9
    rsi = t244;

    // 0x140b10fa8: mov r14, r8
    r14 = v10360;

    // 0x140b10faf: add rsi, rcx
    rsi = v10502;

    // 0x140b10fc6: mov rax, qword ptr [rbp - 0x138]
    rax = v3090;

    // 0x140b10fcd: imul r8, rax
    r8 = t245;

    // 0x140b10fd5: add r8, rax
    r8 = v10552;

    // 0x140b10fdd: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3012;

    // 0x140b10fe4: mov eax, r10d
    rax = t246;

    // 0x140b10fe7: and eax, ecx
    rax = t247;

    // 0x140b10fe9: add eax, eax
    rax = t248;

    // 0x140b10feb: lea edi, [r10 + rcx]
    rdi = t249;

    // 0x140b10ff5: and edi, r12d
    rdi = t250;

    // 0x140b10ff8: neg eax
    rax = t251;

    // 0x140b10ffa: lea r11d, [r10 + rax]
    r11 = t252;

    // 0x140b10ffe: add r11d, 0x3042d
    r11 = t253;

    // 0x140b11005: and r11d, r12d
    r11 = t254;

    // 0x140b11008: mov rax, r10
    rax = v10572;

    // 0x140b1100b: shr rax, 0x19
    rax = t255;

    // 0x140b1100f: mov r9, r10
    r9 = v10572;

    // 0x140b11012: shr r9, 0x18
    r9 = t256;

    // 0x140b11016: and r9d, 0x1a12420
    r9 = t257;

    // 0x140b11021: setb sil
    rsi = t258;

    // 0x140b1102a: seta bl
    rbx = t259;

    // 0x140b1102d: add eax, esi
    rax = t260;

    // 0x140b11035: lea edi, [rax + r13]
    rdi = t261;

    // 0x140b11039: mov edx, edi
    rdx = t261;

    // 0x140b1103b: and edx, r12d
    rdx = t262;

    // 0x140b1103e: sub edi, r9d
    rdi = t263;

    // 0x140b11041: sub edi, ebx
    rdi = t264;

    // 0x140b11043: and r12d, edi
    r12 = t265;

    // 0x140b11046: shl rdi, 0x19
    rdi = t266;

    // 0x140b1104a: or r11, rdi
    r11 = t267;

    // 0x140b1104d: mov rdi, r10
    rdi = v10572;

    // 0x140b11050: shr rdi, 0x32
    rdi = t268;

    // 0x140b11054: shr r10, 0x31
    r10 = t269;

    // 0x140b11058: and r10d, 0x17fa
    r10 = t270;

    // 0x140b11066: sete cl
    rcx = t271;

    // 0x140b11069: and ecx, esi
    rcx = t272;

    // 0x140b11070: setb al
    rax = t273;

    // 0x140b11073: or eax, ecx
    rax = t274;

    // 0x140b1107a: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x140b11081: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9194;

    // 0x140b1108c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9423;

    // 0x140b11098: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9517;

    // 0x140b110a4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9733;

    // 0x140b110b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9764;

    // 0x140b110b9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9902;

    // 0x140b110c5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9933;

    // 0x140b110d9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10524;

    // 0x140b110e8: seta cl
    rcx = t275;

    // 0x140b110f3: or r9d, ebx
    r9 = t276;

    // 0x140b110f6: neg r9d
    r9 = t277;

    // 0x140b11102: sete dl
    rdx = t278;

    // 0x140b11105: and edx, ebx
    rdx = t279;

    // 0x140b11107: or edx, ecx
    rdx = t280;

    // 0x140b11109: or edx, r10d
    rdx = t281;

    // 0x140b1110c: add eax, edi
    rax = t282;

    // 0x140b1110e: sub eax, edx
    rax = t283;

    // 0x140b1111a: and rcx, r11
    rcx = t284;

    // 0x140b1111d: add eax, 0xbfd
    rax = t285;

    // 0x140b11122: shl rax, 0x32
    rax = t286;

    // 0x140b11126: or rcx, rax
    rcx = t287;

    // 0x140b11129: mov rax, qword ptr [rbp - 0x198]
    rax = v3103;

    // 0x140b11130: sub rax, rcx
    rax = t288;

    // 0x140b11133: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9495;

    // 0x140b1113a: imul rax, rdx
    rax = t289;

    // 0x140b1113e: add rax, rcx
    rax = t290;

    // 0x140b11149: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3118;

    // 0x140b11150: sub rax, rcx
    rax = t291;

    // 0x140b11153: imul rax, rdx
    rax = t292;

    // 0x140b11157: add rax, rcx
    rax = t293;

    // 0x140b1116c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8428;

    // 0x140b111a4: add rcx, rdx
    rcx = v11169;

    // 0x140b111a7: mov r9, qword ptr [rbp - 0x60]
    r9 = v8276;

    // 0x140b111af: sub rdx, rcx
    rdx = v11163;

    // 0x140b111b2: add rsi, rdx
    rsi = v11179;

    // 0x140b111ba: sub rdx, rsi
    rdx = v11201;

    // 0x140b111bd: mov rdi, rdx
    rdi = v11221;

    // 0x140b111c5: add rdx, qword ptr [rbp - 0x78]
    rdx = v9077;

    // 0x140b111c9: sub rdx, rdi
    rdx = v11235;

    // 0x140b111d6: add r8, rdx
    r8 = t294;

    // 0x140b111d9: add rax, qword ptr [rbp - 0x140]
    rax = v2792;

    // 0x140b111e0: add rax, rcx
    rax = v11261;

    // 0x140b111e3: add rax, rsi
    rax = v11269;

    // 0x140b111ea: add rax, rdi
    rax = v11277;

    // 0x140b111fa: add rcx, r8
    rcx = v11299;

    // 0x140b1120f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7555;

    // 0x140b11213: imul rax, rdx
    rax = t295;

    // 0x140b11221: imul rcx, rdx
    rcx = t296;

    // 0x140b1122f: lea rsi, [rcx + rdx]
    rsi = t297;

    // 0x140b1123b: sub rcx, rsi
    rcx = v11336;

    // 0x140b11248: add rdi, rcx
    rdi = t298;

    // 0x140b1124f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9381;

    // 0x140b11256: or r8, r14
    r8 = v10518;

    // 0x140b11259: sub rcx, rdi
    rcx = v11348;

    // 0x140b1125c: add rcx, rdx
    rcx = t299;

    // 0x140b11263: add rax, qword ptr [rbp - 0x100]
    rax = t300;

    // 0x140b1126a: add rax, rsi
    rax = v11399;

    // 0x140b1126d: add rax, rdi
    rax = v11407;

    // 0x140b11270: add rax, rcx
    rax = v11415;

    // 0x140b1127d: add rcx, rax
    rcx = t301;

    // 0x140b11280: add rcx, r13
    rcx = t302;

    // 0x140b1128a: pop rbp
    rbp = v2057;

    // 0x140480136: mov rsp, r12
    rsp = v10848;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10863;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10876;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10889;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10902;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10366;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10952;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10562;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11101;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11134;

    // 0x14038d2f8: pop rax
    rax = v11507;

    // 0x14038d313: pop rax
    rax = v11775;

    // 0x14038d3d5: pop rbx
    rbx = v11525;

    // 0x14038d3d6: pop rax
    rax = v11822;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v11884;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12200;

    // 0x14038efcd: mov rsp, r12
    rsp = v12167;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;

    // 0x14038f004: mov r12, rsp
    r12 = v12240;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v11475;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v11487;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v11495;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v11517;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v11897;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v11527;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v13372;

    // 0x140080a06: mov rbp, rsp
    rbp = v13411;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v13342;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v11531;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v13396;

    // 0x140080a3f: xor rsi, rcx
    rsi = t313;

    // 0x140080a59: cmove r11, r8
    r11 = v13445;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v13474;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v11481;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v11495;

    // 0x140080a6f: cmove rbx, r8
    rbx = v13494;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v13443;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v11897;

    // 0x140080a84: cmove r14, rcx
    r14 = v13441;

    // 0x140080a91: cmovne r9, r8
    r9 = v13517;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v13457;

    // 0x140080ace: cmovne rax, rdi
    rax = v13466;

    // 0x140080ad6: pop rbp
    rbp = v13394;

    // 0x1403fe230: mov rsp, r12
    rsp = v13215;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13492;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v13519;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11487;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v13498;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11505;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v13500;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11509;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v11511;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13305;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13504;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v13587;

    // 0x14038d2f8: pop rax
    rax = v13660;

    // 0x14038d313: pop rax
    rax = v13928;

    // 0x14038d3d5: pop rbx
    rbx = v13678;

    // 0x14038d3d6: pop rax
    rax = v13975;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v14037;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v14353;

    // 0x14038efcd: mov rsp, r12
    rsp = v14320;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t314;
    zmm0 = t315;
    zmm0 = t316;
    zmm0 = t317;
    zmm0 = t318;
    zmm0 = t319;

    // 0x14038f004: mov r12, rsp
    r12 = v14393;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v13640;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v13648;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v13662;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v13664;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v14050;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v13684;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t320;

    // 0x141d0f943: xor rsi, rdx
    rsi = t321;

    // 0x141d0f964: xor rcx, rdx
    rcx = t322;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v15590;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v15666;

    // 0x14045d391: mov rsp, r12
    rsp = v15364;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v15700;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v15546;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v15561;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v13658;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v15627;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v15645;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v15666;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v15698;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v15816;

    // 0x1401b0888: mov rdi, rcx
    rdi = v15760;

    // 0x1401b0895: mov rdx, rcx
    rdx = v15760;

    // 0x1401b0898: imul rdx, rax
    rdx = t323;

    // 0x1401b089c: mov rbx, rdx
    rbx = v15890;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t324;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v15890;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t325;

    // 0x1401b08aa: shr rbx, cl
    rbx = t326;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t327;

    // 0x1401b08b0: imul rbx, rax
    rbx = t328;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t329;

    // 0x1401b08c1: imul rax, rbx
    rax = t330;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t331;

    // 0x1401b08d2: xor rcx, rax
    rcx = t332;

    // 0x1401b08df: imul rax, rbx
    rax = t333;

    // 0x1401b08ed: xor r8, rax
    r8 = t334;

    // 0x1401b08fa: imul rax, rbx
    rax = t335;

    // 0x1401b0905: sub r9, rax
    r9 = t336;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f9375: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411a72b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411a72c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b0f6c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b0f6d0: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x140b0f6dc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t421;
    *(uint8_t*)0x7fff001fed56 = t422;
    *(uint8_t*)0x7fff001fed55 = t423;
    *(uint8_t*)0x7fff001fed54 = t424;
    *(uint8_t*)0x7fff001fed53 = t425;
    *(uint8_t*)0x7fff001fed52 = t426;
    *(uint8_t*)0x7fff001fed51 = t427;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140b0f704: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2078734250cf093;

    // 0x140b0f70a: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x140b0f71c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2078734250cf094;

    // 0x140b0f733: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2880;

    // 0x140b0f743: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2901;

    // 0x140b0f76e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2938;

    // 0x140b0f783: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2874;

    // 0x140b0f78c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t428;
    *(uint8_t*)0x7fff001fed2e = t429;
    *(uint8_t*)0x7fff001fed2d = t430;
    *(uint8_t*)0x7fff001fed2c = t431;
    *(uint8_t*)0x7fff001fed2b = t432;
    *(uint8_t*)0x7fff001fed2a = t433;
    *(uint8_t*)0x7fff001fed29 = t434;
    *(uint64_t*)0x7fff001fed28 = v2986;

    // 0x140b0f798: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2999;

    // 0x140b0f7a4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t435;
    *(uint8_t*)0x7fff001fed3e = t436;
    *(uint8_t*)0x7fff001fed3d = t437;
    *(uint8_t*)0x7fff001fed3c = t438;
    *(uint8_t*)0x7fff001fed3b = t439;
    *(uint8_t*)0x7fff001fed3a = t440;
    *(uint8_t*)0x7fff001fed39 = t441;
    *(uint64_t*)0x7fff001fed38 = v3012;

    // 0x140b0f7b3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t442;
    *(uint8_t*)0x7fff001fedbe = t443;
    *(uint8_t*)0x7fff001fedbd = t444;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint8_t*)0x7fff001fedbb = t446;
    *(uint8_t*)0x7fff001fedba = t447;
    *(uint8_t*)0x7fff001fedb9 = t448;
    *(uint64_t*)0x7fff001fedb8 = v3025;

    // 0x140b0f7bf: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3038;

    // 0x140b0f7ce: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t449;
    *(uint8_t*)0x7fff001feca6 = t450;
    *(uint8_t*)0x7fff001feca5 = t451;
    *(uint8_t*)0x7fff001feca4 = t452;
    *(uint8_t*)0x7fff001feca3 = t453;
    *(uint8_t*)0x7fff001feca2 = t454;
    *(uint8_t*)0x7fff001feca1 = t455;
    *(uint64_t*)0x7fff001feca0 = v3051;

    // 0x140b0f7dd: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3064;

    // 0x140b0f7ec: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t456;
    *(uint8_t*)0x7fff001fedae = t457;
    *(uint8_t*)0x7fff001fedad = t458;
    *(uint8_t*)0x7fff001fedac = t459;
    *(uint8_t*)0x7fff001fedab = t460;
    *(uint8_t*)0x7fff001fedaa = t461;
    *(uint8_t*)0x7fff001feda9 = t462;
    *(uint64_t*)0x7fff001feda8 = v3077;

    // 0x140b0f7fb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t463;
    *(uint8_t*)0x7fff001fecfe = t464;
    *(uint8_t*)0x7fff001fecfd = t465;
    *(uint8_t*)0x7fff001fecfc = t466;
    *(uint8_t*)0x7fff001fecfb = t467;
    *(uint8_t*)0x7fff001fecfa = t468;
    *(uint8_t*)0x7fff001fecf9 = t469;
    *(uint64_t*)0x7fff001fecf8 = v3090;

    // 0x140b0f80a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t470;
    *(uint8_t*)0x7fff001fec9e = t471;
    *(uint8_t*)0x7fff001fec9d = t472;
    *(uint8_t*)0x7fff001fec9c = t473;
    *(uint8_t*)0x7fff001fec9b = t474;
    *(uint8_t*)0x7fff001fec9a = t475;
    *(uint8_t*)0x7fff001fec99 = t476;
    *(uint64_t*)0x7fff001fec98 = v3103;

    // 0x140b0f821: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t477;
    *(uint8_t*)0x7fff001fec96 = t478;
    *(uint8_t*)0x7fff001fec95 = t479;
    *(uint8_t*)0x7fff001fec94 = t480;
    *(uint8_t*)0x7fff001fec93 = t481;
    *(uint8_t*)0x7fff001fec92 = t482;
    *(uint8_t*)0x7fff001fec91 = t483;
    *(uint64_t*)0x7fff001fec90 = v3118;

    // 0x140b0f828: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001ff06f = t484;
    *(uint8_t*)0x7fff001ff06e = t485;
    *(uint8_t*)0x7fff001ff06d = t486;
    *(uint8_t*)0x7fff001ff06c = t487;
    *(uint8_t*)0x7fff001ff06b = t488;
    *(uint8_t*)0x7fff001ff06a = t489;
    *(uint8_t*)0x7fff001ff069 = t490;
    *(uint64_t*)0x7fff001ff068 = v3116;

    // 0x140b0f843: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2936;

    // 0x140b0f850: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x140b0f86a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3209;

    // 0x140b0f885: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3246;

    // 0x140b0f899: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140b0f91f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x40ee8952fc24a7db;

    // 0x140b0f964: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc6a707b66eabdfe4;

    // 0x140b0f97b: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3326;

    // 0x140b0f9ad: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x49618124a0edb4cb;

    // 0x140b0fa35: mov qword ptr [rbp - 0x188], r12
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x140b0fa7c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe08544e50589867e;

    // 0x140b0fabe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5ccbb475d4b9c7a0;

    // 0x140b0fafb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5b88cc5ea21ebe14;

    // 0x140b0fb2f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4051;

    // 0x140b0fb4f: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4085;

    // 0x140b0fc41: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x49590a2105f80112;

    // 0x140b0fca2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4474;

    // 0x140b0fd13: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x40751f600f5caed3;

    // 0x140b0fd5a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4bd1717f386ba44e;

    // 0x140b0fd99: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x21b8491b69737302;

    // 0x140b0fdeb: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4853;

    // 0x140b0fe09: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4892;

    // 0x140b0fe3f: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0fe5a: test r8b, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x140b0fe62: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b0ff6e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xd30f2ff0d86bcec6;

    // 0x140b0ff74: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140b0ff85: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v5200;

    // 0x140b0ffb1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x140b0ffc4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf73da937da7c493d;

    // 0x140b0ffce: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140b10016: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xc6524f96b199e1c5;

    // 0x140b10022: mov dword ptr [rbp - 0x11c], esi
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140b10031: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5552;

    // 0x140b10060: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5621;

    // 0x140b1006b: mov eax, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x140b1006e: and eax, 0x126e2e5c
    *(bytes<0>*)<sym> = t492;

    // 0x140b100a0: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v5692;

    // 0x140b100c8: mov r14d, edx
    *(bytes<0>*)<sym> = t493;

    // 0x140b100cb: and r14d, 0x5df17e27
    *(bytes<0>*)<sym> = t494;

    // 0x140b100d2: cmp r9, rsi
    *(bytes<0>*)<sym> = t495;

    // 0x140b100d5: mov ebx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x140b100d7: adc ebx, 0
    *(bytes<0>*)<sym> = t497;

    // 0x140b100dd: cmp r9, r8
    *(bytes<0>*)<sym> = t498;

    // 0x140b100e0: sbb ebx, r14d
    *(bytes<0>*)<sym> = t499;

    // 0x140b100e3: add ebx, 0x6ef8bf13
    *(bytes<0>*)<sym> = t500;

    // 0x140b10113: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v5855;

    // 0x140b10173: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5960;

    // 0x140b1017a: mov edi, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x140b1017d: and edi, 0xeb9c681d
    *(bytes<0>*)<sym> = t501;

    // 0x140b101bd: and edx, 0x219592c9
    *(bytes<0>*)<sym> = t502;

    // 0x140b101c3: cmp r9, rsi
    *(bytes<0>*)<sym> = t503;

    // 0x140b101c6: adc eax, 0
    *(bytes<0>*)<sym> = t504;

    // 0x140b101cc: cmp r9, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x140b101cf: sbb eax, edx
    *(bytes<0>*)<sym> = t506;

    // 0x140b101d1: add eax, 0x10cac964
    *(bytes<0>*)<sym> = t507;

    // 0x140b1020e: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6173;

    // 0x140b102aa: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7d53b9e8ba6a976c;

    // 0x140b102b1: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v6366;

    // 0x140b102bb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6379;

    // 0x140b1033b: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v6526;

    // 0x140b10350: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6457;

    // 0x140b10379: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v6495;

    // 0x140b10390: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v6635;

    // 0x140b103d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x117be7e1bd418d64;

    // 0x140b103dc: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v6735;

    // 0x140b103e6: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x140b103f6: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6282;

    // 0x140b10423: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x7f;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x1f;
    *(uint8_t*)0x7fff001ff071 = 0xf3;
    *(uint64_t*)0x7fff001ff070 = v6024;

    // 0x140b10431: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6331;

    // 0x140b10449: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69d3f3aa16ac20ee;

    // 0x140b10450: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6878;

    // 0x140b1045a: mov dword ptr [rbp - 0x114], eax
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140b1049d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x69144fd9b2ea8723;

    // 0x140b104a4: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v6984;

    // 0x140b104ae: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140b104b7: mov dword ptr [rbp - 0x110], r13d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140b10671: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v7498;

    // 0x140b1068b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x140b1069e: and edx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x140b106a3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t510;
    *(uint8_t*)0x7fff001fee0e = t511;
    *(uint8_t*)0x7fff001fee0d = t512;
    *(uint8_t*)0x7fff001fee0c = t513;
    *(uint8_t*)0x7fff001fee0b = t514;
    *(uint8_t*)0x7fff001fee0a = t515;
    *(uint8_t*)0x7fff001fee09 = t516;
    *(uint64_t*)0x7fff001fee08 = v7555;

    // 0x140b106dd: add edx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140b106f3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v7637;

    // 0x140b106fa: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7656;

    // 0x140b10714: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffff34;

    // 0x140b10718: adc edx, -1
    *(bytes<0>*)<sym> = t525;

    // 0x140b1072e: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7548;

    // 0x140b10738: cmp rsi, rax
    *(bytes<0>*)<sym> = t526;

    // 0x140b10742: cmp rcx, rdi
    *(bytes<0>*)<sym> = t527;

    // 0x140b10745: adc r9d, edx
    *(bytes<0>*)<sym> = t528;

    // 0x140b10757: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t529;
    *(uint8_t*)0x7fff001fed76 = t530;
    *(uint8_t*)0x7fff001fed75 = t531;
    *(uint8_t*)0x7fff001fed74 = t532;
    *(uint8_t*)0x7fff001fed73 = t533;
    *(uint8_t*)0x7fff001fed72 = t534;
    *(uint8_t*)0x7fff001fed71 = t535;
    *(uint64_t*)0x7fff001fed70 = v7811;

    // 0x140b10761: shr edx, 0x1e
    *(bytes<0>*)<sym> = t536;

    // 0x140b10764: and edx, 1
    *(bytes<0>*)<sym> = t537;

    // 0x140b1076f: cmp r8, rax
    *(bytes<0>*)<sym> = t538;

    // 0x140b10772: adc esi, 0
    *(bytes<0>*)<sym> = t539;

    // 0x140b10775: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v7870;

    // 0x140b1077c: shr esi, 0x1e
    *(bytes<0>*)<sym> = t547;

    // 0x140b1077f: and esi, 1
    *(bytes<0>*)<sym> = t548;

    // 0x140b108b0: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v8276;

    // 0x140b1091e: movzx eax, bl
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x140b10921: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = t551;
    *(uint8_t*)0x7fff001fedf6 = t552;
    *(uint8_t*)0x7fff001fedf5 = t553;
    *(uint8_t*)0x7fff001fedf4 = v8417;
    *(uint32_t*)0x7fff001fedf4 = v8418;

    // 0x140b10927: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8428;

    // 0x140b1092f: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8446;

    // 0x140b1093e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8466;

    // 0x140b10957: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8504;

    // 0x140b109d5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8641;

    // 0x140b109dc: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v8661;

    // 0x140b10b37: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t554;
    *(uint8_t*)0x7fff001fedbe = t555;
    *(uint8_t*)0x7fff001fedbd = t556;
    *(uint8_t*)0x7fff001fedbc = t557;
    *(uint8_t*)0x7fff001fedbb = t558;
    *(uint8_t*)0x7fff001fedba = t559;
    *(uint8_t*)0x7fff001fedb9 = t560;
    *(uint64_t*)0x7fff001fedb8 = v9077;

    // 0x140b10b82: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t561;
    *(uint8_t*)0x7fff001fed96 = t562;
    *(uint8_t*)0x7fff001fed95 = t563;
    *(uint8_t*)0x7fff001fed94 = t564;
    *(uint8_t*)0x7fff001fed93 = t565;
    *(uint8_t*)0x7fff001fed92 = t566;
    *(uint8_t*)0x7fff001fed91 = t567;
    *(uint64_t*)0x7fff001fed90 = v9194;

    // 0x140b10c10: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9004;

    // 0x140b10c1b: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v9381;

    // 0x140b10c2f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t568;
    *(uint8_t*)0x7fff001fed66 = t569;
    *(uint8_t*)0x7fff001fed65 = t570;
    *(uint8_t*)0x7fff001fed64 = t571;
    *(uint8_t*)0x7fff001fed63 = t572;
    *(uint8_t*)0x7fff001fed62 = t573;
    *(uint8_t*)0x7fff001fed61 = t574;
    *(uint64_t*)0x7fff001fed60 = v9423;

    // 0x140b10c50: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9192;

    // 0x140b10c5d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t575;
    *(uint8_t*)0x7fff001fed5e = t576;
    *(uint8_t*)0x7fff001fed5d = t577;
    *(uint8_t*)0x7fff001fed5c = t578;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v9495;

    // 0x140b10c6b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t579;
    *(uint8_t*)0x7fff001fed2e = t580;
    *(uint8_t*)0x7fff001fed2d = t581;
    *(uint8_t*)0x7fff001fed2c = t582;
    *(uint8_t*)0x7fff001fed2b = t583;
    *(uint8_t*)0x7fff001fed2a = t584;
    *(uint8_t*)0x7fff001fed29 = t585;
    *(uint64_t*)0x7fff001fed28 = v9517;

    // 0x140b10cc7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9602;

    // 0x140b10cd9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9636;

    // 0x140b10d2d: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v9733;

    // 0x140b10d42: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t586;
    *(uint8_t*)0x7fff001fedfe = t587;
    *(uint8_t*)0x7fff001fedfd = t588;
    *(uint8_t*)0x7fff001fedfc = t589;
    *(uint8_t*)0x7fff001fedfb = t590;
    *(uint8_t*)0x7fff001fedfa = t591;
    *(uint8_t*)0x7fff001fedf9 = t592;
    *(uint64_t*)0x7fff001fedf8 = v9764;

    // 0x140b10d5e: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140b10da1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9902;

    // 0x140b10dc8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t593;
    *(uint8_t*)0x7fff001fedb6 = t594;
    *(uint8_t*)0x7fff001fedb5 = t595;
    *(uint8_t*)0x7fff001fedb4 = t596;
    *(uint8_t*)0x7fff001fedb3 = t597;
    *(uint8_t*)0x7fff001fedb2 = t598;
    *(uint8_t*)0x7fff001fedb1 = t599;
    *(uint64_t*)0x7fff001fedb0 = v9933;

    // 0x140b10f67: movzx eax, al
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x140b10fb2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t602;
    *(uint8_t*)0x7fff001fedae = t603;
    *(uint8_t*)0x7fff001fedad = t604;
    *(uint8_t*)0x7fff001fedac = t605;
    *(uint8_t*)0x7fff001fedab = t606;
    *(uint8_t*)0x7fff001fedaa = t607;
    *(uint8_t*)0x7fff001feda9 = t608;
    *(uint64_t*)0x7fff001feda8 = v10524;

    // 0x140b10fe4: mov eax, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x140b10fe7: and eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x140b10fe9: add eax, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140b10feb: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t612;

    // 0x140b10ff5: and edi, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x140b10ff8: neg eax
    *(bytes<0>*)<sym> = t614;

    // 0x140b10ffa: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t615;

    // 0x140b10ffe: add r11d, 0x3042d
    *(bytes<0>*)<sym> = t616;

    // 0x140b11005: and r11d, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x140b11016: and r9d, 0x1a12420
    *(bytes<0>*)<sym> = t618;

    // 0x140b1101f: cmp edi, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140b11027: cmp r11d, edi
    *(bytes<0>*)<sym> = t620;

    // 0x140b1102d: add eax, esi
    *(bytes<0>*)<sym> = t621;

    // 0x140b11035: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t622;

    // 0x140b1103b: and edx, r12d
    *(bytes<0>*)<sym> = t623;

    // 0x140b1103e: sub edi, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x140b11041: sub edi, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x140b11043: and r12d, edi
    *(bytes<0>*)<sym> = t626;

    // 0x140b11058: and r10d, 0x17fa
    *(bytes<0>*)<sym> = t627;

    // 0x140b11061: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t628;

    // 0x140b11069: and ecx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x140b1106d: cmp edx, r13d
    *(bytes<0>*)<sym> = t630;

    // 0x140b11073: or eax, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x140b11077: cmp r12d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x140b11088: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t633;
    *(uint8_t*)0x7fff001fee46 = t634;
    *(uint8_t*)0x7fff001fee45 = t635;
    *(uint8_t*)0x7fff001fee44 = t636;
    *(uint8_t*)0x7fff001fee43 = t637;
    *(uint8_t*)0x7fff001fee42 = t638;
    *(uint8_t*)0x7fff001fee41 = t639;
    *(uint64_t*)0x7fff001fee40 = v10850;

    // 0x140b11093: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t640;
    *(uint8_t*)0x7fff001fee4e = t641;
    *(uint8_t*)0x7fff001fee4d = t642;
    *(uint8_t*)0x7fff001fee4c = t643;
    *(uint8_t*)0x7fff001fee4b = t644;
    *(uint8_t*)0x7fff001fee4a = t645;
    *(uint8_t*)0x7fff001fee49 = t646;
    *(uint64_t*)0x7fff001fee48 = v10863;

    // 0x140b1109f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t647;
    *(uint8_t*)0x7fff001fee76 = t648;
    *(uint8_t*)0x7fff001fee75 = t649;
    *(uint8_t*)0x7fff001fee74 = t650;
    *(uint8_t*)0x7fff001fee73 = t651;
    *(uint8_t*)0x7fff001fee72 = t652;
    *(uint8_t*)0x7fff001fee71 = t653;
    *(uint64_t*)0x7fff001fee70 = v10876;

    // 0x140b110ab: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v10889;

    // 0x140b110b4: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t654;
    *(uint8_t*)0x7fff001fee96 = t655;
    *(uint8_t*)0x7fff001fee95 = t656;
    *(uint8_t*)0x7fff001fee94 = t657;
    *(uint8_t*)0x7fff001fee93 = t658;
    *(uint8_t*)0x7fff001fee92 = t659;
    *(uint8_t*)0x7fff001fee91 = t660;
    *(uint64_t*)0x7fff001fee90 = v10902;

    // 0x140b110bd: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v10915;

    // 0x140b110c9: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t661;
    *(uint8_t*)0x7fff001fef2e = t662;
    *(uint8_t*)0x7fff001fef2d = t663;
    *(uint8_t*)0x7fff001fef2c = t664;
    *(uint8_t*)0x7fff001fef2b = t665;
    *(uint8_t*)0x7fff001fef2a = t666;
    *(uint8_t*)0x7fff001fef29 = t667;
    *(uint64_t*)0x7fff001fef28 = v10928;

    // 0x140b110d1: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t668;
    *(uint8_t*)0x7fff001fef36 = t669;
    *(uint8_t*)0x7fff001fef35 = t670;
    *(uint8_t*)0x7fff001fef34 = t671;
    *(uint8_t*)0x7fff001fef33 = t672;
    *(uint8_t*)0x7fff001fef32 = t673;
    *(uint8_t*)0x7fff001fef31 = t674;
    *(uint64_t*)0x7fff001fef30 = v10366;

    // 0x140b110e0: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t675;
    *(uint8_t*)0x7fff001fef3e = t676;
    *(uint8_t*)0x7fff001fef3d = t677;
    *(uint8_t*)0x7fff001fef3c = t678;
    *(uint8_t*)0x7fff001fef3b = t679;
    *(uint8_t*)0x7fff001fef3a = t680;
    *(uint8_t*)0x7fff001fef39 = t681;
    *(uint64_t*)0x7fff001fef38 = v10952;

    // 0x140b110eb: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t682;
    *(uint8_t*)0x7fff001fef46 = t683;
    *(uint8_t*)0x7fff001fef45 = t684;
    *(uint8_t*)0x7fff001fef44 = t685;
    *(uint8_t*)0x7fff001fef43 = t686;
    *(uint8_t*)0x7fff001fef42 = t687;
    *(uint8_t*)0x7fff001fef41 = t688;
    *(uint64_t*)0x7fff001fef40 = v10562;

    // 0x140b110f3: or r9d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x140b110f6: neg r9d
    *(bytes<0>*)<sym> = t690;

    // 0x140b110fb: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t691;

    // 0x140b11105: and edx, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x140b11107: or edx, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x140b11109: or edx, r10d
    *(bytes<0>*)<sym> = t694;

    // 0x140b1110c: add eax, edi
    *(bytes<0>*)<sym> = t695;

    // 0x140b1110e: sub eax, edx
    *(bytes<0>*)<sym> = t696;

    // 0x140b1111d: add eax, 0xbfd
    *(bytes<0>*)<sym> = t697;

    // 0x140b11141: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t698;
    *(uint8_t*)0x7fff001fef96 = t699;
    *(uint8_t*)0x7fff001fef95 = t700;
    *(uint8_t*)0x7fff001fef94 = t701;
    *(uint8_t*)0x7fff001fef93 = t702;
    *(uint8_t*)0x7fff001fef92 = t703;
    *(uint8_t*)0x7fff001fef91 = t704;
    *(uint64_t*)0x7fff001fef90 = v11101;

    // 0x140b1115a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v11134;

    // 0x140b111fd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11307;

    // 0x140480146: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x14048014a;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t712;
    *(uint8_t*)0x7fff001fee3e = t713;
    *(uint8_t*)0x7fff001fee3d = t714;
    *(uint8_t*)0x7fff001fee3c = t715;
    *(uint8_t*)0x7fff001fee3b = t716;
    *(uint8_t*)0x7fff001fee3a = t717;
    *(uint8_t*)0x7fff001fee39 = t718;
    *(uint64_t*)0x7fff001fee38 = v11475;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t719;
    *(uint8_t*)0x7fff001fee66 = t720;
    *(uint8_t*)0x7fff001fee65 = t721;
    *(uint8_t*)0x7fff001fee64 = t722;
    *(uint8_t*)0x7fff001fee63 = t723;
    *(uint8_t*)0x7fff001fee62 = t724;
    *(uint8_t*)0x7fff001fee61 = t725;
    *(uint64_t*)0x7fff001fee60 = v11481;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v11485;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t726;
    *(uint8_t*)0x7fff001fee86 = t727;
    *(uint8_t*)0x7fff001fee85 = t728;
    *(uint8_t*)0x7fff001fee84 = t729;
    *(uint8_t*)0x7fff001fee83 = t730;
    *(uint8_t*)0x7fff001fee82 = t731;
    *(uint8_t*)0x7fff001fee81 = t732;
    *(uint64_t*)0x7fff001fee80 = v11487;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t733;
    *(uint8_t*)0x7fff001feebe = t734;
    *(uint8_t*)0x7fff001feebd = t735;
    *(uint8_t*)0x7fff001feebc = t736;
    *(uint8_t*)0x7fff001feebb = t737;
    *(uint8_t*)0x7fff001feeba = t738;
    *(uint8_t*)0x7fff001feeb9 = t739;
    *(uint64_t*)0x7fff001feeb8 = v11495;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t740;
    *(uint8_t*)0x7fff001fee2e = t741;
    *(uint8_t*)0x7fff001fee2d = t742;
    *(uint8_t*)0x7fff001fee2c = t743;
    *(uint8_t*)0x7fff001fee2b = t744;
    *(uint8_t*)0x7fff001fee2a = t745;
    *(uint8_t*)0x7fff001fee29 = t746;
    *(uint64_t*)0x7fff001fee28 = v11507;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11761;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t747;
    *(uint8_t*)0x7fff001fee2e = t748;
    *(uint8_t*)0x7fff001fee2d = t749;
    *(uint8_t*)0x7fff001fee2c = t750;
    *(uint8_t*)0x7fff001fee2b = t751;
    *(uint8_t*)0x7fff001fee2a = t752;
    *(uint8_t*)0x7fff001fee29 = t753;
    *(uint64_t*)0x7fff001fee28 = v11775;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11809;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t754;
    *(uint8_t*)0x7fff001fee26 = t755;
    *(uint8_t*)0x7fff001fee25 = t756;
    *(uint8_t*)0x7fff001fee24 = t757;
    *(uint8_t*)0x7fff001fee23 = t758;
    *(uint8_t*)0x7fff001fee22 = t759;
    *(uint8_t*)0x7fff001fee21 = t760;
    *(uint64_t*)0x7fff001fee20 = v11822;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t761;
    *(uint8_t*)0x7fff001fee1e = t762;
    *(uint8_t*)0x7fff001fee1d = t763;
    *(uint8_t*)0x7fff001fee1c = t764;
    *(uint8_t*)0x7fff001fee1b = t765;
    *(uint8_t*)0x7fff001fee1a = t766;
    *(uint8_t*)0x7fff001fee19 = t767;
    *(uint64_t*)0x7fff001fee18 = v11525;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11884;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t768;
    *(uint8_t*)0x7fff001fef1e = t769;
    *(uint8_t*)0x7fff001fef1d = t770;
    *(uint8_t*)0x7fff001fef1c = t771;
    *(uint8_t*)0x7fff001fef1b = t772;
    *(uint8_t*)0x7fff001fef1a = t773;
    *(uint8_t*)0x7fff001fef19 = t774;
    *(uint64_t*)0x7fff001fef18 = v11505;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t775;
    *(uint8_t*)0x7fff001fef26 = t776;
    *(uint8_t*)0x7fff001fef25 = t777;
    *(uint8_t*)0x7fff001fef24 = t778;
    *(uint8_t*)0x7fff001fef23 = t779;
    *(uint8_t*)0x7fff001fef22 = t780;
    *(uint8_t*)0x7fff001fef21 = t781;
    *(uint64_t*)0x7fff001fef20 = v11900;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t782;
    *(uint8_t*)0x7fff001fef2e = t783;
    *(uint8_t*)0x7fff001fef2d = t784;
    *(uint8_t*)0x7fff001fef2c = t785;
    *(uint8_t*)0x7fff001fef2b = t786;
    *(uint8_t*)0x7fff001fef2a = t787;
    *(uint8_t*)0x7fff001fef29 = t788;
    *(uint64_t*)0x7fff001fef28 = v11509;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t789;
    *(uint8_t*)0x7fff001fef36 = t790;
    *(uint8_t*)0x7fff001fef35 = t791;
    *(uint8_t*)0x7fff001fef34 = t792;
    *(uint8_t*)0x7fff001fef33 = t793;
    *(uint8_t*)0x7fff001fef32 = t794;
    *(uint8_t*)0x7fff001fef31 = t795;
    *(uint64_t*)0x7fff001fef30 = v11511;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v11513;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t796;
    *(uint8_t*)0x7fff001fef56 = t797;
    *(uint8_t*)0x7fff001fef55 = t798;
    *(uint8_t*)0x7fff001fef54 = t799;
    *(uint8_t*)0x7fff001fef53 = t800;
    *(uint8_t*)0x7fff001fef52 = t801;
    *(uint8_t*)0x7fff001fef51 = t802;
    *(uint64_t*)0x7fff001fef50 = v11517;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v11519;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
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

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t803;
    *(uint8_t*)0x7fff001fef86 = t804;
    *(uint8_t*)0x7fff001fef85 = t805;
    *(uint8_t*)0x7fff001fef84 = t806;
    *(uint8_t*)0x7fff001fef83 = t807;
    *(uint8_t*)0x7fff001fef82 = t808;
    *(uint8_t*)0x7fff001fef81 = t809;
    *(uint64_t*)0x7fff001fef80 = v11897;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t810;
    *(uint8_t*)0x7fff001fef8e = t811;
    *(uint8_t*)0x7fff001fef8d = t812;
    *(uint8_t*)0x7fff001fef8c = t813;
    *(uint8_t*)0x7fff001fef8b = t814;
    *(uint8_t*)0x7fff001fef8a = t815;
    *(uint8_t*)0x7fff001fef89 = t816;
    *(uint64_t*)0x7fff001fef88 = v11527;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t817;
    *(uint8_t*)0x7fff001fefa6 = t818;
    *(uint8_t*)0x7fff001fefa5 = t819;
    *(uint8_t*)0x7fff001fefa4 = t820;
    *(uint8_t*)0x7fff001fefa3 = t821;
    *(uint8_t*)0x7fff001fefa2 = t822;
    *(uint8_t*)0x7fff001fefa1 = t823;
    *(uint64_t*)0x7fff001fefa0 = v11531;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v12200;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12222;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t824;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v11588;
    *(uint8_t*)0x7fff001fed5e = v11589;
    *(uint8_t*)0x7fff001fed5d = v11590;
    *(uint8_t*)0x7fff001fed5c = v11591;
    *(uint8_t*)0x7fff001fed5b = v11592;
    *(uint8_t*)0x7fff001fed5a = v11593;
    *(uint8_t*)0x7fff001fed59 = v11594;
    *(uint8_t*)0x7fff001fed57 = v11569;
    *(uint8_t*)0x7fff001fed56 = v11570;
    *(uint8_t*)0x7fff001fed55 = v11571;
    *(uint8_t*)0x7fff001fed54 = v11572;
    *(uint8_t*)0x7fff001fed53 = v11573;
    *(uint8_t*)0x7fff001fed52 = v11574;
    *(uint8_t*)0x7fff001fed51 = v11575;
    *(uint128_t*)0x7fff001fed50 = v12255;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t825;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v11618;
    *(uint8_t*)0x7fff001fed7e = v11619;
    *(uint8_t*)0x7fff001fed7d = v11620;
    *(uint8_t*)0x7fff001fed7c = v11621;
    *(uint8_t*)0x7fff001fed7b = v11622;
    *(uint8_t*)0x7fff001fed7a = v11623;
    *(uint8_t*)0x7fff001fed79 = v11624;
    *(uint8_t*)0x7fff001fed77 = v11599;
    *(uint8_t*)0x7fff001fed76 = v11600;
    *(uint8_t*)0x7fff001fed75 = v11601;
    *(uint8_t*)0x7fff001fed74 = v11602;
    *(uint8_t*)0x7fff001fed73 = v11603;
    *(uint8_t*)0x7fff001fed72 = v11604;
    *(uint8_t*)0x7fff001fed71 = v11605;
    *(uint128_t*)0x7fff001fed70 = v12332;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t826;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v11659;
    *(uint8_t*)0x7fff001fed9e = v11660;
    *(uint8_t*)0x7fff001fed9d = v11661;
    *(uint8_t*)0x7fff001fed9c = v11662;
    *(uint8_t*)0x7fff001fed9b = v11663;
    *(uint8_t*)0x7fff001fed9a = v11664;
    *(uint8_t*)0x7fff001fed99 = v11665;
    *(uint8_t*)0x7fff001fed97 = v11648;
    *(uint8_t*)0x7fff001fed96 = v11649;
    *(uint8_t*)0x7fff001fed95 = v11650;
    *(uint8_t*)0x7fff001fed94 = v11651;
    *(uint8_t*)0x7fff001fed93 = v11652;
    *(uint8_t*)0x7fff001fed92 = v11653;
    *(uint8_t*)0x7fff001fed91 = v11654;
    *(uint128_t*)0x7fff001fed90 = v12409;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t827;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v11765;
    *(uint8_t*)0x7fff001fedde = v11766;
    *(uint8_t*)0x7fff001feddd = v11767;
    *(uint8_t*)0x7fff001feddc = v11768;
    *(uint8_t*)0x7fff001feddb = v11769;
    *(uint8_t*)0x7fff001fedda = v11770;
    *(uint8_t*)0x7fff001fedd9 = v11771;
    *(uint8_t*)0x7fff001fedd7 = v11727;
    *(uint8_t*)0x7fff001fedd6 = v11728;
    *(uint8_t*)0x7fff001fedd5 = v11729;
    *(uint8_t*)0x7fff001fedd4 = v11730;
    *(uint8_t*)0x7fff001fedd3 = v11731;
    *(uint8_t*)0x7fff001fedd2 = v11732;
    *(uint8_t*)0x7fff001fedd1 = v11733;
    *(uint128_t*)0x7fff001fedd0 = v12562;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t828;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v11955;
    *(uint8_t*)0x7fff001fee3e = v11956;
    *(uint8_t*)0x7fff001fee3d = v11957;
    *(uint8_t*)0x7fff001fee3c = v11958;
    *(uint8_t*)0x7fff001fee3b = v11959;
    *(uint8_t*)0x7fff001fee3a = v11960;
    *(uint8_t*)0x7fff001fee39 = v11961;
    *(uint8_t*)0x7fff001fee37 = v11944;
    *(uint8_t*)0x7fff001fee36 = v11945;
    *(uint8_t*)0x7fff001fee35 = v11946;
    *(uint8_t*)0x7fff001fee34 = v11947;
    *(uint8_t*)0x7fff001fee33 = v11948;
    *(uint8_t*)0x7fff001fee32 = v11949;
    *(uint8_t*)0x7fff001fee31 = v11950;
    *(uint128_t*)0x7fff001fee30 = v12791;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t829;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v11977;
    *(uint8_t*)0x7fff001fee4e = v11978;
    *(uint8_t*)0x7fff001fee4d = v11979;
    *(uint8_t*)0x7fff001fee4c = v11980;
    *(uint8_t*)0x7fff001fee4b = v11981;
    *(uint8_t*)0x7fff001fee4a = v11982;
    *(uint8_t*)0x7fff001fee49 = v11983;
    *(uint8_t*)0x7fff001fee47 = v11966;
    *(uint8_t*)0x7fff001fee46 = v11967;
    *(uint8_t*)0x7fff001fee45 = v11968;
    *(uint8_t*)0x7fff001fee44 = v11969;
    *(uint8_t*)0x7fff001fee43 = v11970;
    *(uint8_t*)0x7fff001fee42 = v11971;
    *(uint8_t*)0x7fff001fee41 = v11972;
    *(uint128_t*)0x7fff001fee40 = v12830;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t830;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v12018;
    *(uint8_t*)0x7fff001fee6e = v12019;
    *(uint8_t*)0x7fff001fee6d = v12020;
    *(uint8_t*)0x7fff001fee6c = v12021;
    *(uint8_t*)0x7fff001fee6b = v12022;
    *(uint8_t*)0x7fff001fee6a = v12023;
    *(uint8_t*)0x7fff001fee69 = v12024;
    *(uint8_t*)0x7fff001fee67 = v11999;
    *(uint8_t*)0x7fff001fee66 = v12000;
    *(uint8_t*)0x7fff001fee65 = v12001;
    *(uint8_t*)0x7fff001fee64 = v12002;
    *(uint8_t*)0x7fff001fee63 = v12003;
    *(uint8_t*)0x7fff001fee62 = v12004;
    *(uint8_t*)0x7fff001fee61 = v12005;
    *(uint128_t*)0x7fff001fee60 = v12907;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t831;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v12078;
    *(uint8_t*)0x7fff001fee9e = v12079;
    *(uint8_t*)0x7fff001fee9d = v12080;
    *(uint8_t*)0x7fff001fee9c = v12081;
    *(uint8_t*)0x7fff001fee9b = v12082;
    *(uint8_t*)0x7fff001fee9a = v12083;
    *(uint8_t*)0x7fff001fee99 = v12084;
    *(uint8_t*)0x7fff001fee97 = v12059;
    *(uint8_t*)0x7fff001fee96 = v12060;
    *(uint8_t*)0x7fff001fee95 = v12061;
    *(uint8_t*)0x7fff001fee94 = v12062;
    *(uint8_t*)0x7fff001fee93 = v12063;
    *(uint8_t*)0x7fff001fee92 = v12064;
    *(uint8_t*)0x7fff001fee91 = v12065;
    *(uint128_t*)0x7fff001fee90 = v13022;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t832;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v12108;
    *(uint8_t*)0x7fff001feeae = v12109;
    *(uint8_t*)0x7fff001feead = v12110;
    *(uint8_t*)0x7fff001feeac = v12111;
    *(uint8_t*)0x7fff001feeab = v12112;
    *(uint8_t*)0x7fff001feeaa = v12113;
    *(uint8_t*)0x7fff001feea9 = v12114;
    *(uint8_t*)0x7fff001feea7 = v12089;
    *(uint8_t*)0x7fff001feea6 = v12090;
    *(uint8_t*)0x7fff001feea5 = v12091;
    *(uint8_t*)0x7fff001feea4 = v12092;
    *(uint8_t*)0x7fff001feea3 = v12093;
    *(uint8_t*)0x7fff001feea2 = v12094;
    *(uint8_t*)0x7fff001feea1 = v12095;
    *(uint128_t*)0x7fff001feea0 = v13061;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t833;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v12119;
    *(uint8_t*)0x7fff001feebe = v12120;
    *(uint8_t*)0x7fff001feebd = v12121;
    *(uint8_t*)0x7fff001feebc = v12122;
    *(uint8_t*)0x7fff001feebb = v12123;
    *(uint8_t*)0x7fff001feeba = v12124;
    *(uint8_t*)0x7fff001feeb9 = v12125;
    *(uint8_t*)0x7fff001feeb7 = v12100;
    *(uint8_t*)0x7fff001feeb6 = v12101;
    *(uint8_t*)0x7fff001feeb5 = v12102;
    *(uint8_t*)0x7fff001feeb4 = v12103;
    *(uint8_t*)0x7fff001feeb3 = v12104;
    *(uint8_t*)0x7fff001feeb2 = v12105;
    *(uint8_t*)0x7fff001feeb1 = v12106;
    *(uint128_t*)0x7fff001feeb0 = v13100;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t834;
    *(uint8_t*)0x7fff001feff6 = t835;
    *(uint8_t*)0x7fff001feff5 = t836;
    *(uint8_t*)0x7fff001feff4 = t837;
    *(uint8_t*)0x7fff001feff3 = t838;
    *(uint8_t*)0x7fff001feff2 = t839;
    *(uint8_t*)0x7fff001feff1 = t840;
    *(uint64_t*)0x7fff001feff0 = v13244;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t841;
    *(uint8_t*)0x7fff001fefee = t842;
    *(uint8_t*)0x7fff001fefed = t843;
    *(uint8_t*)0x7fff001fefec = t844;
    *(uint8_t*)0x7fff001fefeb = t845;
    *(uint8_t*)0x7fff001fefea = t846;
    *(uint8_t*)0x7fff001fefe9 = t847;
    *(uint64_t*)0x7fff001fefe8 = v13236;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t848;
    *(uint8_t*)0x7fff001fefe6 = t849;
    *(uint8_t*)0x7fff001fefe5 = t850;
    *(uint8_t*)0x7fff001fefe4 = t851;
    *(uint8_t*)0x7fff001fefe3 = t852;
    *(uint8_t*)0x7fff001fefe2 = t853;
    *(uint8_t*)0x7fff001fefe1 = t854;
    *(uint64_t*)0x7fff001fefe0 = v13238;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t855;
    *(uint8_t*)0x7fff001fefde = t856;
    *(uint8_t*)0x7fff001fefdd = t857;
    *(uint8_t*)0x7fff001fefdc = t858;
    *(uint8_t*)0x7fff001fefdb = t859;
    *(uint8_t*)0x7fff001fefda = t860;
    *(uint8_t*)0x7fff001fefd9 = t861;
    *(uint64_t*)0x7fff001fefd8 = v13248;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t862;
    *(uint8_t*)0x7fff001fefd6 = t863;
    *(uint8_t*)0x7fff001fefd5 = t864;
    *(uint8_t*)0x7fff001fefd4 = t865;
    *(uint8_t*)0x7fff001fefd3 = t866;
    *(uint8_t*)0x7fff001fefd2 = t867;
    *(uint8_t*)0x7fff001fefd1 = t868;
    *(uint64_t*)0x7fff001fefd0 = v13246;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t869;
    *(uint8_t*)0x7fff001fef96 = t870;
    *(uint8_t*)0x7fff001fef95 = t871;
    *(uint8_t*)0x7fff001fef94 = t872;
    *(uint8_t*)0x7fff001fef93 = t873;
    *(uint8_t*)0x7fff001fef92 = t874;
    *(uint8_t*)0x7fff001fef91 = t875;
    *(uint64_t*)0x7fff001fef90 = v13234;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v13318;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v13342;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v13305;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v13372;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v13396;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v13394;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v13396;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v13453;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v13492;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v13519;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t876;
    *(uint8_t*)0x7fff001fedd6 = t877;
    *(uint8_t*)0x7fff001fedd5 = t878;
    *(uint8_t*)0x7fff001fedd4 = t879;
    *(uint8_t*)0x7fff001fedd3 = t880;
    *(uint8_t*)0x7fff001fedd2 = t881;
    *(uint8_t*)0x7fff001fedd1 = t882;
    *(uint64_t*)0x7fff001fedd0 = v13498;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v13500;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t883;
    *(uint8_t*)0x7fff001fee9e = t884;
    *(uint8_t*)0x7fff001fee9d = t885;
    *(uint8_t*)0x7fff001fee9c = t886;
    *(uint8_t*)0x7fff001fee9b = t887;
    *(uint8_t*)0x7fff001fee9a = t888;
    *(uint8_t*)0x7fff001fee99 = t889;
    *(uint64_t*)0x7fff001fee98 = v13504;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v13587;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v13628;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v13634;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v13638;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t897;
    *(uint8_t*)0x7fff001fed96 = t898;
    *(uint8_t*)0x7fff001fed95 = t899;
    *(uint8_t*)0x7fff001fed94 = t900;
    *(uint8_t*)0x7fff001fed93 = t901;
    *(uint8_t*)0x7fff001fed92 = t902;
    *(uint8_t*)0x7fff001fed91 = t903;
    *(uint64_t*)0x7fff001fed90 = v13640;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t904;
    *(uint8_t*)0x7fff001fedce = t905;
    *(uint8_t*)0x7fff001fedcd = t906;
    *(uint8_t*)0x7fff001fedcc = t907;
    *(uint8_t*)0x7fff001fedcb = t908;
    *(uint8_t*)0x7fff001fedca = t909;
    *(uint8_t*)0x7fff001fedc9 = t910;
    *(uint64_t*)0x7fff001fedc8 = v13648;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v13660;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v13914;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v13928;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v13962;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v13975;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t911;
    *(uint8_t*)0x7fff001fed2e = t912;
    *(uint8_t*)0x7fff001fed2d = t913;
    *(uint8_t*)0x7fff001fed2c = t914;
    *(uint8_t*)0x7fff001fed2b = t915;
    *(uint8_t*)0x7fff001fed2a = t916;
    *(uint8_t*)0x7fff001fed29 = t917;
    *(uint64_t*)0x7fff001fed28 = v13678;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v14037;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t918;
    *(uint8_t*)0x7fff001fee2e = t919;
    *(uint8_t*)0x7fff001fee2d = t920;
    *(uint8_t*)0x7fff001fee2c = t921;
    *(uint8_t*)0x7fff001fee2b = t922;
    *(uint8_t*)0x7fff001fee2a = t923;
    *(uint8_t*)0x7fff001fee29 = t924;
    *(uint64_t*)0x7fff001fee28 = v13658;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v14053;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t925;
    *(uint8_t*)0x7fff001fee3e = t926;
    *(uint8_t*)0x7fff001fee3d = t927;
    *(uint8_t*)0x7fff001fee3c = t928;
    *(uint8_t*)0x7fff001fee3b = t929;
    *(uint8_t*)0x7fff001fee3a = t930;
    *(uint8_t*)0x7fff001fee39 = t931;
    *(uint64_t*)0x7fff001fee38 = v13662;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t932;
    *(uint8_t*)0x7fff001fee46 = t933;
    *(uint8_t*)0x7fff001fee45 = t934;
    *(uint8_t*)0x7fff001fee44 = t935;
    *(uint8_t*)0x7fff001fee43 = t936;
    *(uint8_t*)0x7fff001fee42 = t937;
    *(uint8_t*)0x7fff001fee41 = t938;
    *(uint64_t*)0x7fff001fee40 = v13664;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v13666;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v13670;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v13672;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t939;
    *(uint8_t*)0x7fff001fee96 = t940;
    *(uint8_t*)0x7fff001fee95 = t941;
    *(uint8_t*)0x7fff001fee94 = t942;
    *(uint8_t*)0x7fff001fee93 = t943;
    *(uint8_t*)0x7fff001fee92 = t944;
    *(uint8_t*)0x7fff001fee91 = t945;
    *(uint64_t*)0x7fff001fee90 = v14050;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v13680;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t946;
    *(uint8_t*)0x7fff001feeb6 = t947;
    *(uint8_t*)0x7fff001feeb5 = t948;
    *(uint8_t*)0x7fff001feeb4 = t949;
    *(uint8_t*)0x7fff001feeb3 = t950;
    *(uint8_t*)0x7fff001feeb2 = t951;
    *(uint8_t*)0x7fff001feeb1 = t952;
    *(uint64_t*)0x7fff001feeb0 = v13684;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v14353;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v14375;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t953;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v13812;
    *(uint8_t*)0x7fff001fecce = v13813;
    *(uint8_t*)0x7fff001feccd = v13814;
    *(uint8_t*)0x7fff001feccc = v13815;
    *(uint8_t*)0x7fff001feccb = v13816;
    *(uint8_t*)0x7fff001fecca = v13817;
    *(uint8_t*)0x7fff001fecc9 = v13818;
    *(uint8_t*)0x7fff001fecc7 = v13801;
    *(uint8_t*)0x7fff001fecc6 = v13802;
    *(uint8_t*)0x7fff001fecc5 = v13803;
    *(uint8_t*)0x7fff001fecc4 = v13804;
    *(uint8_t*)0x7fff001fecc3 = v13805;
    *(uint8_t*)0x7fff001fecc2 = v13806;
    *(uint8_t*)0x7fff001fecc1 = v13807;
    *(uint128_t*)0x7fff001fecc0 = v14560;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t954;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v13918;
    *(uint8_t*)0x7fff001fed0e = v13919;
    *(uint8_t*)0x7fff001fed0d = v13920;
    *(uint8_t*)0x7fff001fed0c = v13921;
    *(uint8_t*)0x7fff001fed0b = v13922;
    *(uint8_t*)0x7fff001fed0a = v13923;
    *(uint8_t*)0x7fff001fed09 = v13924;
    *(uint8_t*)0x7fff001fed07 = v13880;
    *(uint8_t*)0x7fff001fed06 = v13881;
    *(uint8_t*)0x7fff001fed05 = v13882;
    *(uint8_t*)0x7fff001fed04 = v13883;
    *(uint8_t*)0x7fff001fed03 = v13884;
    *(uint8_t*)0x7fff001fed02 = v13885;
    *(uint8_t*)0x7fff001fed01 = v13886;
    *(uint128_t*)0x7fff001fed00 = v14713;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t955;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v14108;
    *(uint8_t*)0x7fff001fed6e = v14109;
    *(uint8_t*)0x7fff001fed6d = v14110;
    *(uint8_t*)0x7fff001fed6c = v14111;
    *(uint8_t*)0x7fff001fed6b = v14112;
    *(uint8_t*)0x7fff001fed6a = v14113;
    *(uint8_t*)0x7fff001fed69 = v14114;
    *(uint8_t*)0x7fff001fed67 = v14097;
    *(uint8_t*)0x7fff001fed66 = v14098;
    *(uint8_t*)0x7fff001fed65 = v14099;
    *(uint8_t*)0x7fff001fed64 = v14100;
    *(uint8_t*)0x7fff001fed63 = v14101;
    *(uint8_t*)0x7fff001fed62 = v14102;
    *(uint8_t*)0x7fff001fed61 = v14103;
    *(uint128_t*)0x7fff001fed60 = v14942;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t956;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v14130;
    *(uint8_t*)0x7fff001fed7e = v14131;
    *(uint8_t*)0x7fff001fed7d = v14132;
    *(uint8_t*)0x7fff001fed7c = v14133;
    *(uint8_t*)0x7fff001fed7b = v14134;
    *(uint8_t*)0x7fff001fed7a = v14135;
    *(uint8_t*)0x7fff001fed79 = v14136;
    *(uint8_t*)0x7fff001fed77 = v14119;
    *(uint8_t*)0x7fff001fed76 = v14120;
    *(uint8_t*)0x7fff001fed75 = v14121;
    *(uint8_t*)0x7fff001fed74 = v14122;
    *(uint8_t*)0x7fff001fed73 = v14123;
    *(uint8_t*)0x7fff001fed72 = v14124;
    *(uint8_t*)0x7fff001fed71 = v14125;
    *(uint128_t*)0x7fff001fed70 = v14981;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t957;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v14231;
    *(uint8_t*)0x7fff001fedce = v14232;
    *(uint8_t*)0x7fff001fedcd = v14233;
    *(uint8_t*)0x7fff001fedcc = v14234;
    *(uint8_t*)0x7fff001fedcb = v14235;
    *(uint8_t*)0x7fff001fedca = v14236;
    *(uint8_t*)0x7fff001fedc9 = v14237;
    *(uint8_t*)0x7fff001fedc7 = v14212;
    *(uint8_t*)0x7fff001fedc6 = v14213;
    *(uint8_t*)0x7fff001fedc5 = v14214;
    *(uint8_t*)0x7fff001fedc4 = v14215;
    *(uint8_t*)0x7fff001fedc3 = v14216;
    *(uint8_t*)0x7fff001fedc2 = v14217;
    *(uint8_t*)0x7fff001fedc1 = v14218;
    *(uint128_t*)0x7fff001fedc0 = v15172;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t958;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v14272;
    *(uint8_t*)0x7fff001fedee = v14273;
    *(uint8_t*)0x7fff001feded = v14274;
    *(uint8_t*)0x7fff001fedec = v14275;
    *(uint8_t*)0x7fff001fedeb = v14276;
    *(uint8_t*)0x7fff001fedea = v14277;
    *(uint8_t*)0x7fff001fede9 = v14278;
    *(uint8_t*)0x7fff001fede7 = v14253;
    *(uint8_t*)0x7fff001fede6 = v14254;
    *(uint8_t*)0x7fff001fede5 = v14255;
    *(uint8_t*)0x7fff001fede4 = v14256;
    *(uint8_t*)0x7fff001fede3 = v14257;
    *(uint8_t*)0x7fff001fede2 = v14258;
    *(uint8_t*)0x7fff001fede1 = v14259;
    *(uint128_t*)0x7fff001fede0 = v15249;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v15401;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t959;
    *(uint8_t*)0x7fff001feefe = t960;
    *(uint8_t*)0x7fff001feefd = t961;
    *(uint8_t*)0x7fff001feefc = t962;
    *(uint8_t*)0x7fff001feefb = t963;
    *(uint8_t*)0x7fff001feefa = t964;
    *(uint8_t*)0x7fff001feef9 = t965;
    *(uint64_t*)0x7fff001feef8 = v15399;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t966;
    *(uint8_t*)0x7fff001feef6 = t967;
    *(uint8_t*)0x7fff001feef5 = t968;
    *(uint8_t*)0x7fff001feef4 = t969;
    *(uint8_t*)0x7fff001feef3 = t970;
    *(uint8_t*)0x7fff001feef2 = t971;
    *(uint8_t*)0x7fff001feef1 = t972;
    *(uint64_t*)0x7fff001feef0 = v15389;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t973;
    *(uint8_t*)0x7fff001feeee = t974;
    *(uint8_t*)0x7fff001feeed = t975;
    *(uint8_t*)0x7fff001feeec = t976;
    *(uint8_t*)0x7fff001feeeb = t977;
    *(uint8_t*)0x7fff001feeea = t978;
    *(uint8_t*)0x7fff001feee9 = t979;
    *(uint64_t*)0x7fff001feee8 = v15397;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v15387;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t980;
    *(uint8_t*)0x7fff001feede = t981;
    *(uint8_t*)0x7fff001feedd = t982;
    *(uint8_t*)0x7fff001feedc = t983;
    *(uint8_t*)0x7fff001feedb = t984;
    *(uint8_t*)0x7fff001feeda = t985;
    *(uint8_t*)0x7fff001feed9 = t986;
    *(uint64_t*)0x7fff001feed8 = v15391;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v15405;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t987;
    *(uint8_t*)0x7fff001feece = t988;
    *(uint8_t*)0x7fff001feecd = t989;
    *(uint8_t*)0x7fff001feecc = t990;
    *(uint8_t*)0x7fff001feecb = t991;
    *(uint8_t*)0x7fff001feeca = t992;
    *(uint8_t*)0x7fff001feec9 = t993;
    *(uint64_t*)0x7fff001feec8 = v15403;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v15383;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v15515;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v15546;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t994;
    *(uint8_t*)0x7fff001fecce = t995;
    *(uint8_t*)0x7fff001feccd = t996;
    *(uint8_t*)0x7fff001feccc = t997;
    *(uint8_t*)0x7fff001feccb = t998;
    *(uint8_t*)0x7fff001fecca = t999;
    *(uint8_t*)0x7fff001fecc9 = t1000;
    *(uint64_t*)0x7fff001fecc8 = v15561;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v15590;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t1001;
    *(uint8_t*)0x7fff001fed7e = t1002;
    *(uint8_t*)0x7fff001fed7d = t1003;
    *(uint8_t*)0x7fff001fed7c = t1004;
    *(uint8_t*)0x7fff001fed7b = t1005;
    *(uint8_t*)0x7fff001fed7a = t1006;
    *(uint8_t*)0x7fff001fed79 = t1007;
    *(uint64_t*)0x7fff001fed78 = v15627;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v15645;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t1008;
    *(uint8_t*)0x7fff001fedce = t1009;
    *(uint8_t*)0x7fff001fedcd = t1010;
    *(uint8_t*)0x7fff001fedcc = t1011;
    *(uint8_t*)0x7fff001fedcb = t1012;
    *(uint8_t*)0x7fff001fedca = t1013;
    *(uint8_t*)0x7fff001fedc9 = t1014;
    *(uint64_t*)0x7fff001fedc8 = v15666;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v15702;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t1015;
    *(uint8_t*)0x7fff001fec86 = t1016;
    *(uint8_t*)0x7fff001fec85 = t1017;
    *(uint8_t*)0x7fff001fec84 = t1018;
    *(uint8_t*)0x7fff001fec83 = t1019;
    *(uint8_t*)0x7fff001fec82 = t1020;
    *(uint8_t*)0x7fff001fec81 = t1021;
    *(uint64_t*)0x7fff001fec80 = v15700;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v15698;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v15780;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15812;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1022;
    *(uint8_t*)0x7fff001fee26 = t1023;
    *(uint8_t*)0x7fff001fee25 = t1024;
    *(uint8_t*)0x7fff001fee24 = t1025;
    *(uint8_t*)0x7fff001fee23 = t1026;
    *(uint8_t*)0x7fff001fee22 = t1027;
    *(uint8_t*)0x7fff001fee21 = t1028;
    *(uint64_t*)0x7fff001fee20 = v15810;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0xd7bd7af039bdab3a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1029;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1029;

    // 0xd7bd7af039bdab3c: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1030;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1030;

    // 0xd7bd7af039bdab3e: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1031;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1031;

    // 0xd7bd7af039bdab40: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1032;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1032;

    // 0xd7bd7af039bdab42: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1033;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1033;

    // 0xd7bd7af039bdab44: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1034;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1034;

    // 0xd7bd7af039bdab46: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1035;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1035;

    // 0xd7bd7af039bdab48: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1036;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1036;

    // 0xd7bd7af039bdab4a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1037;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1037;

    // 0xd7bd7af039bdab4c: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1038;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1038;

    // 0xd7bd7af039bdab4e: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1039;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1039;

    // 0xd7bd7af039bdab50: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1040;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1040;

    // 0xd7bd7af039bdab52: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1041;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1041;

    // 0xd7bd7af039bdab54: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1042;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1042;

    // 0xd7bd7af039bdab56: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1043;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1043;

    // 0xd7bd7af039bdab58: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1044;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1044;

    // 0xd7bd7af039bdab5a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1045;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1045;

    // 0xd7bd7af039bdab5c: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1046;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1046;

    // 0xd7bd7af039bdab5e: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1047;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1047;

    // 0xd7bd7af039bdab60: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1048;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1048;

    // 0xd7bd7af039bdab62: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1049;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1049;

    // 0xd7bd7af039bdab64: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1050;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1050;

    // 0xd7bd7af039bdab66: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1051;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1051;

    // 0xd7bd7af039bdab68: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1052;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1052;

    // 0xd7bd7af039bdab6a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1053;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1053;

    // 0xd7bd7af039bdab6c: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1054;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1054;

    // 0xd7bd7af039bdab6e: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1055;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1055;

    // 0xd7bd7af039bdab70: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1056;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1056;

    // 0xd7bd7af039bdab72: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1057;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1057;

    // 0xd7bd7af039bdab74: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1058;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1058;

    // 0xd7bd7af039bdab76: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1059;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1059;

    // 0xd7bd7af039bdab78: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1060;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1060;

    // 0xd7bd7af039bdab7a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1061;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1061;

    // 0xd7bd7af039bdab7c: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1062;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1062;

    // 0xd7bd7af039bdab7e: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1063;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1063;

    // 0xd7bd7af039bdab80: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1064;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1064;

    // 0xd7bd7af039bdab82: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1065;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1065;

    // 0xd7bd7af039bdab84: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1066;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1066;

    // 0xd7bd7af039bdab86: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1067;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1067;

    // 0xd7bd7af039bdab88: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1068;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1068;

    // 0xd7bd7af039bdab8a: add byte ptr [rax], al
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1069;
    *(uint8_t*)0xb7b2c9686c4f2ff8 = t1069;
```

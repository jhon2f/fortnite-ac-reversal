# Devirtualized pseudocode — chain bdll_1803b8042

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8042` |
| seed | `0xb898ef1ca4db8e28` |
| insns_emulated | `4331` |
| expected_insns | `1790` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c27a2d45ddcad6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1671 |
| raw mem_writes | 6860 |
| stmts after lifting | 3727 |
| constant-only writes before fold | 2096 |
| constant-only writes after fold  | 2096 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1225 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0xf1d7e3aa407796e7
   rcx = 0xf1d7e3aa407796e7
   rdx = 0x98
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf4c27a2d45ddcad8
```

## CSE common sub-expressions

```
    t1 = (v3259 ^ v2058)
    t2 = (v3734 + v3741)
    t3 = (v3754 - v3773)
    t4 = (v3775 - v3703)
    t5 = (v3783 - v3728)
    t6 = (v3799 + v3791)
    t7 = (v3933 - v3935)
    t8 = (v3947 + v3937)
    t9 = (v3976 - v3935)
   t10 = (v3984 - v3957)
   t11 = (v3926 + v3935)
   t12 = (v4000 + v3957)
   t13 = (v4041 >> 0x27)
   t14 = zext<?>(v4050)
   t15 = (v4072 + v3937)
   t16 = (v4116 & v4086)
   t17 = (v4125 + v4108)
   t18 = (v4127 & v4086)
   t19 = concat(0x0, (((~(v4153) & ~(v4157)) == 1) ? 0x1 : 0x0))
   t20 = (v4108 + v4183)
   t21 = (v4185 & v4142)
   t22 = zext<?>(v4221)
   t23 = zext<?>(v4238)
   t24 = zext<?>(v4252)
   t25 = (v4072 - v4261)
   t26 = (v4263 + v4135)
   t27 = (v4253 << 0x27)
   t28 = (v4271 + v4279)
   t29 = (v4286 - v4082)
   t30 = (v4296 + v4261)
   t31 = (v4082 + v4323)
   t32 = (v3937 + v4477)
   t33 = (v4477 - v4493)
   t34 = (v4495 + v4193)
   t35 = zext<?>(v4511)
   t36 = (v4512 << 0x27)
   t37 = (v4503 + v4520)
   t38 = (v4527 - v4537)
   t39 = (v4468 + v4493)
   t40 = (v4549 + v4537)
   t41 = (v4723 - v4721)
   t42 = (v4733 + v4725)
   t43 = (v4785 - v4721)
   t44 = (v4775 + v4787)
   t45 = (v4858 - v2792)
   t46 = (v4860 + v4851)
   t47 = (v4868 - v3652)
   t48 = (v4876 - v4845)
   t49 = (v4892 + v4884)
   t50 = zext<?>(v4923)
   t51 = concat(extract<63:8>(v4924), (extract<7:0>(v4749) - 0x69))
   t52 = concat(extract<63:8>(v4924), ((extract<7:0>(v4749) - 0x69) + 0x68))
   t53 = concat(extract<63:16>(v4924), 0x0)
   t54 = concat(extract<63:8>(v4954), 0x1)
   t55 = (v4974 & v4970)
   t56 = (v4983 >> 0x23)
   t57 = (0x8 + v4972)
   t58 = (v4992 & v4970)
   t59 = zext<?>(v5011)
   t60 = zext<?>(v5014)
   t61 = (v5015 << 0x23)
   t62 = (v5023 | v4996)
   t63 = (v5037 - v5030)
   t64 = (0x10 + v4994)
   t65 = (v5053 & v4970)
   t66 = zext<?>(v5070)
   t67 = (v5071 << 0x23)
   t68 = (v5079 | v5055)
   t69 = (v5093 - v5086)
   t70 = (v5109 - v5111)
   t71 = (v5652 - v5111)
   t72 = (v5654 + v5643)
   t73 = (v5662 - v5679)
   t74 = (v5693 + v5685)
   t75 = (v5679 + v5111)
   t76 = (v6299 + 0x30)
   t77 = (v6307 & v6315)
   t78 = zext<?>(v6334)
   t79 = (v6335 << 0x27)
   t80 = (v6317 - v5810)
   t81 = (v6350 + v6343)
   t82 = (v6358 - v6280)
   t83 = (v7788 + v7834)
   t84 = (v7807 + v7834)
   t85 = (v7826 + v7834)
   t86 = (v7944 + 0x20)
   t87 = (v7946 & v7954)
   t88 = zext<?>(v7979)
   t89 = (v7980 << 0x27)
   t90 = (v7956 - v7995)
   t91 = (v7997 + v7988)
   t92 = (v8028 + 0x10)
   t93 = (v8036 & v7954)
   t94 = zext<?>(v8061)
   t95 = (v8062 << 0x27)
   t96 = (v8044 - v7995)
   t97 = (v8077 + v8070)
   t98 = (v8095 << 0x27)
   t99 = (v8104 - v7995)
  t100 = (v8106 + v8097)
  t101 = (v8237 ^ v8233)
  t102 = (v8239 * v8233)
  t103 = (v8250 >> 0x3c)
  t104 = (v8259 >> 0x20)
  t105 = (v8261 >> (zext<64>(extract<7:0>(v8252)) & 0x3f))
  t106 = (v8268 ^ v8246)
  t107 = (v8282 * v8233)
  t108 = (v8295 ^ v8293)
  t109 = (v8297 * v8293)
  t110 = (v8308 >> 0x3c)
  t111 = (v8317 >> 0x20)
  t112 = (v8319 >> (zext<64>(extract<7:0>(v8310)) & 0x3f))
  t113 = (v8326 ^ v8304)
  t114 = (v8333 * v8293)
  t115 = (v8340 ^ v8289)
  t116 = (v8430 ^ v8423)
  t117 = concat(0x0, ((v8444 == 1) ? 0x1 : 0x0))
  t118 = (v8472 ^ v8470)
  t119 = (v8474 * v8470)
  t120 = (v8485 >> 0x3c)
  t121 = (v8494 >> 0x20)
  t122 = (v8496 >> (zext<64>(extract<7:0>(v8487)) & 0x3f))
  t123 = (v8503 ^ v8481)
  t124 = (v8510 * v8470)
  t125 = (v8517 ^ v8289)
  t126 = (v8528 ^ v8521)
  t127 = concat(extract<63:8>(v8304), ((v8535 == 1) ? 0x1 : 0x0))
  t128 = (v8556 ^ v8554)
  t129 = (v8558 * v8554)
  t130 = (v8569 >> 0x3c)
  t131 = (v8578 >> 0x20)
  t132 = (v8580 >> (zext<64>(extract<7:0>(v8571)) & 0x3f))
  t133 = (v8587 ^ v8565)
  t134 = (v8594 * v8554)
  t135 = concat(extract<63:8>(v8304), (((v8535 == 1) ? 0x1 : 0x0) & ((v8444 == 1) ? 0x1 : 0x0)))
  t136 = (v8601 ^ v8289)
  t137 = (v8619 ^ v8612)
  t138 = concat(0x0, ((v8633 == 1) ? 0x1 : 0x0))
  t139 = (v8657 ^ v8655)
  t140 = (v8659 * v8655)
  t141 = (v8670 >> 0x3c)
  t142 = (v8679 >> 0x20)
  t143 = (v8681 >> (zext<64>(extract<7:0>(v8672)) & 0x3f))
  t144 = (v8688 ^ v8666)
  t145 = (v8695 * v8655)
  t146 = (v8702 ^ v8289)
  t147 = (v8742 + v8734)
  t148 = zext<?>(v8792)
  t149 = zext<?>(v8795)
  t150 = (v8744 * v8796)
  t151 = (v8783 - v8814)
  t152 = (v8839 + v8818)
  t153 = (v8851 ^ v8849)
  t154 = (v8853 * v8849)
  t155 = (v8864 >> 0x3c)
  t156 = (v8873 >> 0x20)
  t157 = (v8875 >> (zext<64>(extract<7:0>(v8866)) & 0x3f))
  t158 = (v8882 ^ v8860)
  t159 = (v8898 ^ v8896)
  t160 = (v8902 * v8896)
  t161 = (v8913 >> 0x3c)
  t162 = (v8922 >> 0x20)
  t163 = (v8924 >> (zext<64>(extract<7:0>(v8915)) & 0x3f))
  t164 = (v8889 * v8849)
  t165 = (v8931 ^ v8909)
  t166 = (v8942 * v8896)
  t167 = (v9008 + v8973)
  t168 = -(v9018)
  t169 = (v8938 ^ v8949)
  t170 = concat(0x0, ((v9073 == 1) ? 0x1 : 0x0))
  t171 = (v9083 ^ v9081)
  t172 = (v9085 * v9081)
  t173 = (v9096 >> 0x3c)
  t174 = (v9105 >> 0x20)
  t175 = (v9107 >> (zext<64>(extract<7:0>(v9098)) & 0x3f))
  t176 = (v9114 ^ v9092)
  t177 = (v9121 * v9081)
  t178 = (v9128 ^ v8949)
  t179 = concat(0xba79ffe11a4977, ((v9147 == 1) ? 0x1 : 0x0))
  t180 = (v9157 ^ v9155)
  t181 = (v9159 * v9155)
  t182 = (v9170 >> 0x3c)
  t183 = (v9179 >> 0x20)
  t184 = (v9181 >> (zext<64>(extract<7:0>(v9172)) & 0x3f))
  t185 = (v9188 ^ v9166)
  t186 = (v9195 * v9155)
  t187 = (v9202 ^ v8949)
  t188 = concat(extract<63:8>(v8973), ((v9221 == 1) ? 0x1 : 0x0))
  t189 = (v9231 ^ v9229)
  t190 = (v9233 * v9229)
  t191 = (v9244 >> 0x3c)
  t192 = (v9253 >> 0x20)
  t193 = (v9255 >> (zext<64>(extract<7:0>(v9246)) & 0x3f))
  t194 = (v9262 ^ v9240)
  t195 = (v9298 * v9229)
  t196 = (v9305 ^ v8949)
  t197 = (v9327 - v9020)
  t198 = (v9345 + v9337)
  t199 = (v9399 & v9367)
  t200 = concat(0xba79ffe11a4977, (((v9147 == 1) ? 0x1 : 0x0) & ((v9073 == 1) ? 0x1 : 0x0)))
  t201 = concat(0xba79ffe11a4977, ((((v9147 == 1) ? 0x1 : 0x0) & ((v9073 == 1) ? 0x1 : 0x0)) & ((v9221 == 1) ? 0x1 : 0x0)))
  t202 = zext<?>(v9431)
  t203 = (v9389 >> 0x27)
  t204 = zext<?>(v9482)
  t205 = zext<?>(v9514)
  t206 = (v9523 << 0x27)
  t207 = (v9531 | v9409)
  t208 = (v9547 ^ v9545)
  t209 = (v9549 * v9545)
  t210 = (v9560 >> 0x3c)
  t211 = (v9569 >> 0x20)
  t212 = (v9571 >> (zext<64>(extract<7:0>(v9562)) & 0x3f))
  t213 = (v9578 ^ v9556)
  t214 = (v9594 ^ v9592)
  t215 = (v9596 * v9592)
  t216 = (v9607 >> 0x3c)
  t217 = (v9616 >> 0x20)
  t218 = (v9618 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
  t219 = (v9585 * v9545)
  t220 = (v9625 ^ v9603)
  t221 = (v9636 * v9592)
  t222 = (v9643 ^ v9632)
  t223 = concat(0x0, ((v9669 == 1) ? 0x1 : 0x0))
  t224 = (v9675 ^ v9673)
  t225 = (v9677 * v9673)
  t226 = (v9688 >> 0x3c)
  t227 = (v9697 >> 0x20)
  t228 = (v9699 >> (zext<64>(extract<7:0>(v9690)) & 0x3f))
  t229 = (v9706 ^ v9684)
  t230 = (v9713 * v9673)
  t231 = (v9720 ^ v9632)
  t232 = concat(0x0, ((v9746 == 1) ? 0x1 : 0x0))
  t233 = (v9752 ^ v9750)
  t234 = (v9754 * v9750)
  t235 = (v9765 >> 0x3c)
  t236 = (v9774 >> 0x20)
  t237 = (v9776 >> (zext<64>(extract<7:0>(v9767)) & 0x3f))
  t238 = (v9783 ^ v9761)
  t239 = (v9790 * v9750)
  t240 = zext<?>(v9801)
  t241 = concat(extract<63:8>(v9802), (((v9669 == 1) ? 0x1 : 0x0) & ((v9746 == 1) ? 0x1 : 0x0)))
  t242 = concat(extract<63:8>(v9802), 0x0)
  t243 = (v9797 ^ v9632)
  t244 = zext<?>(v9846)
  t245 = zext<?>(v9851)
  t246 = zext<?>(v9856)
  t247 = concat(0x0, ((v9840 == 1) ? 0x1 : 0x0))
  t248 = (v9538 ^ v9882)
  t249 = (v9884 * v9882)
  t250 = (v9895 >> 0x3c)
  t251 = (v9904 >> 0x20)
  t252 = (v9906 >> (zext<64>(extract<7:0>(v9897)) & 0x3f))
  t253 = (v9913 ^ v9891)
  t254 = (v9941 * v9882)
  t255 = (v9948 ^ v9632)
  t256 = (v9970 - v9010)
  t257 = (v9998 + v9990)
  t258 = (v10008 + v8814)
  t259 = (v10016 + v8973)
  t260 = (v10048 + v10040)
  t261 = zext<?>(v10125)
  t262 = concat(extract<63:8>(v10126), (((v8633 == 1) ? 0x1 : 0x0) & ((v8535 == 1) ? 0x1 : 0x0)))
  t263 = zext<?>(v10136)
  t264 = zext<?>(v10141)
  t265 = zext<?>(v10198)
  t266 = (v10217 | v10199)
  t267 = concat(0x0, ((v9221 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((v9221 == 1) ? 0x1 : 0x0) & ((v9147 == 1) ? 0x1 : 0x0)))
  t269 = concat(0x0, ((((v9221 == 1) ? 0x1 : 0x0) & ((v9147 == 1) ? 0x1 : 0x0)) & ((v9073 == 1) ? 0x1 : 0x0)))
  t270 = zext<?>(v10291)
  t271 = zext<?>(v10310)
  t272 = extract<63:0>(v9851)
  t273 = zext<?>(v10342)
  t274 = extract<63:0>(v10342)
  t275 = (v10345 - zext<?>(v10336))
  t276 = (v10347 - zext<?>(v10357))
  t277 = zext<?>(v10429)
  t278 = extract<63:0>(v9856)
  t279 = extract<63:0>(v10429)
  t280 = (v10444 - zext<?>(v10438))
  t281 = zext<?>(v10526)
  t282 = (v10611 * v10613)
  t283 = (v10613 - v10489)
  t284 = (v10615 - v10489)
  t285 = (v10669 | v8439)
  t286 = (v10678 - v10680)
  t287 = (v10671 | v8530)
  t288 = concat(0x0, ((v10702 == 0) ? 0x1 : 0x0))
  t289 = (v10810 * v10680)
  t290 = (v10814 - v10806)
  t291 = (v10812 + v10832)
  t292 = -(v10832)
  t293 = (v10917 - v10919)
  t294 = (v10952 * v10954)
  t295 = (v11010 * v10954)
  t296 = (v11118 * v11120)
  t297 = (v11149 - v10954)
  t298 = (v11163 * v10954)
  t299 = (v11165 - v11159)
  t300 = (v11181 + v10954)
  t301 = -(v11181)
  t302 = (v11233 - v11226)
  t303 = (v11243 + v11235)
  t304 = (v11300 - v11298)
  t305 = extract<63:0>(v9846)
  t306 = zext<?>(v11356)
  t307 = extract<63:0>(v11356)
  t308 = (v11359 - zext<?>(v11350))
  t309 = (v11361 - zext<?>(v11382))
  t310 = (v11647 | v10169)
  t311 = (v11729 * v11731)
  t312 = (v11753 * v11731)
  t313 = (v11785 * v11731)
  t314 = (v11887 + v11877)
  t315 = (v11889 * v11897)
  t316 = (v11911 - v11903)
  t317 = (v11925 - v11903)
  t318 = (v11945 + v11943)
  t319 = (v11959 - v11903)
  t320 = (v11985 + v11977)
  t321 = (v11903 + v3285)
  t322 = (v12019 + v12011)
  t323 = (v12090 * v11897)
  t324 = (v12072 - v12098)
  t325 = (v12102 - v12112)
  t326 = (v12116 + v12068)
  t327 = (v12138 + v12130)
  t328 = (v12152 + v12068)
  t329 = (v12098 + v12080)
  t330 = (v12172 + v12112)
  t331 = (v12212 + v12204)
  t332 = (v12214 + v10082)
  t333 = (v12372 * v12370)
  t334 = (v12378 >> 0x20)
  t335 = (v12387 >> 0x3c)
  t336 = (v12380 >> (zext<64>(extract<7:0>(v12389)) & 0x3f))
  t337 = (v12374 ^ v12396)
  t338 = (v12411 * v12370)
  t339 = (v12418 ^ v12368)
  t340 = (v12435 * v12422)
  t341 = (v12441 ^ v12437)
  t342 = (v12431 * v12422)
  t343 = (v12368 ^ v12429)
  t344 = (v12463 ^ v12459)
  t345 = (v12433 * v12422)
  t346 = (v12481 - v12477)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2050)
  t355 = extract<55:48>(v2050)
  t356 = extract<47:40>(v2050)
  t357 = extract<39:32>(v2050)
  t358 = extract<31:24>(v2050)
  t359 = extract<23:16>(v2050)
  t360 = extract<15:8>(v2050)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2048)
  t369 = extract<55:48>(v2048)
  t370 = extract<47:40>(v2048)
  t371 = extract<39:32>(v2048)
  t372 = extract<31:24>(v2048)
  t373 = extract<23:16>(v2048)
  t374 = extract<15:8>(v2048)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2247)
  t404 = extract<55:48>(v2247)
  t405 = extract<47:40>(v2247)
  t406 = extract<39:32>(v2247)
  t407 = extract<31:24>(v2247)
  t408 = extract<23:16>(v2247)
  t409 = extract<15:8>(v2247)
  t410 = extract<63:56>(v2058)
  t411 = extract<55:48>(v2058)
  t412 = extract<47:40>(v2058)
  t413 = extract<39:32>(v2058)
  t414 = extract<31:24>(v2058)
  t415 = extract<23:16>(v2058)
  t416 = extract<15:8>(v2058)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2057)
  t425 = extract<55:48>(v2057)
  t426 = extract<47:40>(v2057)
  t427 = extract<39:32>(v2057)
  t428 = extract<31:24>(v2057)
  t429 = extract<23:16>(v2057)
  t430 = extract<15:8>(v2057)
  t431 = extract<63:56>(v3267)
  t432 = extract<55:48>(v3267)
  t433 = extract<47:40>(v3267)
  t434 = extract<39:32>(v3267)
  t435 = extract<31:24>(v3267)
  t436 = extract<23:16>(v3267)
  t437 = extract<15:8>(v3267)
  t438 = extract<63:56>(v3298)
  t439 = extract<55:48>(v3298)
  t440 = extract<47:40>(v3298)
  t441 = extract<39:32>(v3298)
  t442 = extract<31:24>(v3298)
  t443 = extract<23:16>(v3298)
  t444 = extract<15:8>(v3298)
  t445 = extract<63:56>(v3363)
  t446 = extract<55:48>(v3363)
  t447 = extract<47:40>(v3363)
  t448 = extract<39:32>(v3363)
  t449 = extract<31:24>(v3363)
  t450 = extract<23:16>(v3363)
  t451 = extract<15:8>(v3363)
  t452 = extract<63:56>(v3389)
  t453 = extract<55:48>(v3389)
  t454 = extract<47:40>(v3389)
  t455 = extract<39:32>(v3389)
  t456 = extract<31:24>(v3389)
  t457 = extract<23:16>(v3389)
  t458 = extract<15:8>(v3389)
  t459 = extract<63:56>(v3402)
  t460 = extract<55:48>(v3402)
  t461 = extract<47:40>(v3402)
  t462 = extract<39:32>(v3402)
  t463 = extract<31:24>(v3402)
  t464 = extract<23:16>(v3402)
  t465 = extract<15:8>(v3402)
  t466 = extract<63:56>(v3428)
  t467 = extract<55:48>(v3428)
  t468 = extract<47:40>(v3428)
  t469 = extract<39:32>(v3428)
  t470 = extract<31:24>(v3428)
  t471 = extract<23:16>(v3428)
  t472 = extract<15:8>(v3428)
  t473 = extract<63:56>(v3441)
  t474 = extract<55:48>(v3441)
  t475 = extract<47:40>(v3441)
  t476 = extract<39:32>(v3441)
  t477 = extract<31:24>(v3441)
  t478 = extract<23:16>(v3441)
  t479 = extract<15:8>(v3441)
  t480 = extract<63:56>(v3454)
  t481 = extract<55:48>(v3454)
  t482 = extract<47:40>(v3454)
  t483 = extract<39:32>(v3454)
  t484 = extract<31:24>(v3454)
  t485 = extract<23:16>(v3454)
  t486 = extract<15:8>(v3454)
  t487 = extract<63:56>(v3467)
  t488 = extract<55:48>(v3467)
  t489 = extract<47:40>(v3467)
  t490 = extract<39:32>(v3467)
  t491 = extract<31:24>(v3467)
  t492 = extract<23:16>(v3467)
  t493 = extract<15:8>(v3467)
  t494 = extract<63:56>(v3519)
  t495 = extract<55:48>(v3519)
  t496 = extract<47:40>(v3519)
  t497 = extract<39:32>(v3519)
  t498 = extract<31:24>(v3519)
  t499 = extract<23:16>(v3519)
  t500 = extract<15:8>(v3519)
  t501 = extract<63:56>(v3741)
  t502 = extract<55:48>(v3741)
  t503 = extract<47:40>(v3741)
  t504 = extract<39:32>(v3741)
  t505 = extract<31:24>(v3741)
  t506 = extract<23:16>(v3741)
  t507 = extract<15:8>(v3741)
  t508 = extract<63:56>(v3754)
  t509 = extract<55:48>(v3754)
  t510 = extract<47:40>(v3754)
  t511 = extract<39:32>(v3754)
  t512 = extract<31:24>(v3754)
  t513 = extract<23:16>(v3754)
  t514 = extract<15:8>(v3754)
  t515 = extract<31:0>(v4043)
  t516 = -(v4118)
  t517 = extract<63:56>(v4118)
  t518 = extract<55:48>(v4118)
  t519 = extract<47:40>(v4118)
  t520 = extract<39:32>(v4118)
  t521 = extract<31:24>(v4118)
  t522 = extract<23:16>(v4118)
  t523 = extract<15:8>(v4118)
  t524 = (v4193 - v4183)
  t525 = extract<63:56>(v4059)
  t526 = extract<55:48>(v4059)
  t527 = extract<47:40>(v4059)
  t528 = extract<39:32>(v4059)
  t529 = extract<31:24>(v4043)
  t530 = extract<23:16>(v4043)
  t531 = extract<15:8>(v4043)
  t532 = ((v4050 + extract<31:0>(v4170)) + zext<?>(v4202))
  t533 = (v4135 - v4118)
  t534 = extract<31:0>((v4059 + v4170))
  t535 = extract<63:56>(v4239)
  t536 = extract<55:48>(v4239)
  t537 = extract<47:40>(v4239)
  t538 = extract<39:32>(v4239)
  t539 = extract<31:24>((v4059 + v4170))
  t540 = extract<23:16>((v4059 + v4170))
  t541 = extract<15:8>((v4059 + v4170))
  t542 = ((v4238 + 0x1ffffff) + zext<?>(v4232))
  t543 = (v4221 + 0x1ffffff)
  t544 = extract<63:56>(v4749)
  t545 = extract<55:48>(v4749)
  t546 = extract<47:40>(v4749)
  t547 = extract<39:32>(v4749)
  t548 = extract<31:24>(v4749)
  t549 = extract<23:16>(v4749)
  t550 = extract<15:8>(v4749)
  t551 = extract<63:56>(v4787)
  t552 = extract<55:48>(v4787)
  t553 = extract<47:40>(v4787)
  t554 = extract<39:32>(v4787)
  t555 = extract<31:24>(v4787)
  t556 = extract<23:16>(v4787)
  t557 = extract<15:8>(v4787)
  t558 = extract<63:56>(v4818)
  t559 = extract<55:48>(v4818)
  t560 = extract<47:40>(v4818)
  t561 = extract<39:32>(v4818)
  t562 = extract<31:24>(v4818)
  t563 = extract<23:16>(v4818)
  t564 = extract<15:8>(v4818)
  t565 = extract<31:0>(v4749)
  t566 = (v4996 - 0x8)
  t567 = extract<31:0>(v4985)
  t568 = (v5011 + zext<?>(v5005))
  t569 = (v5055 - v4976)
  t570 = (extract<31:0>(v4985) + zext<?>(v5064))
  t571 = (v6317 - v4118)
  t572 = ((v4050 + concat(v4177, v4178, v4179, v4180)) + zext<?>(v6326))
  t573 = (v7956 - v7963)
  t574 = ((v4050 + extract<31:0>(v7977)) + zext<?>(v7967))
  t575 = (v8044 - 0x10)
  t576 = ((v4050 + extract<31:0>(v7977)) + zext<?>(v8053))
  t577 = extract<63:56>(v8439)
  t578 = extract<55:48>(v8439)
  t579 = extract<47:40>(v8439)
  t580 = extract<39:32>(v8439)
  t581 = extract<31:24>(v8439)
  t582 = extract<23:16>(v8439)
  t583 = extract<15:8>(v8439)
  t584 = extract<63:56>(v8530)
  t585 = extract<55:48>(v8530)
  t586 = extract<47:40>(v8530)
  t587 = extract<39:32>(v8530)
  t588 = extract<31:24>(v8530)
  t589 = extract<23:16>(v8530)
  t590 = extract<15:8>(v8530)
  t591 = ((v8535 == 1) ? 0x1 : 0x0)
  t592 = extract<63:56>(v8628)
  t593 = extract<55:48>(v8628)
  t594 = extract<47:40>(v8628)
  t595 = extract<39:32>(v8628)
  t596 = extract<31:24>(v8628)
  t597 = extract<23:16>(v8628)
  t598 = extract<15:8>(v8628)
  t599 = ((v8633 == 1) ? 0x1 : 0x0)
  t600 = extract<31:0>(v8646)
  t601 = extract<63:56>(v8706)
  t602 = extract<55:48>(v8706)
  t603 = extract<47:40>(v8706)
  t604 = extract<39:32>(v8706)
  t605 = extract<31:24>(v8706)
  t606 = extract<23:16>(v8706)
  t607 = extract<15:8>(v8706)
  t608 = (((v8535 == 1) ? 0x1 : 0x0) & ((v8444 == 1) ? 0x1 : 0x0))
  t609 = zext<?>(v8791)
  t610 = (v8792 & extract<31:0>(v8646))
  t611 = extract<63:56>(v8796)
  t612 = extract<55:48>(v8796)
  t613 = extract<47:40>(v8796)
  t614 = extract<39:32>(v8796)
  t615 = extract<31:24>(v8795)
  t616 = extract<23:16>(v8795)
  t617 = extract<15:8>(v8795)
  t618 = extract<63:56>(v8814)
  t619 = extract<55:48>(v8814)
  t620 = extract<47:40>(v8814)
  t621 = extract<39:32>(v8814)
  t622 = extract<31:24>(v8814)
  t623 = extract<23:16>(v8814)
  t624 = extract<15:8>(v8814)
  t625 = extract<63:56>(v8973)
  t626 = extract<55:48>(v8973)
  t627 = extract<47:40>(v8973)
  t628 = extract<39:32>(v8973)
  t629 = extract<31:24>(v8973)
  t630 = extract<23:16>(v8973)
  t631 = extract<15:8>(v8973)
  t632 = extract<63:56>(v9010)
  t633 = extract<55:48>(v9010)
  t634 = extract<47:40>(v9010)
  t635 = extract<39:32>(v9010)
  t636 = extract<31:24>(v9010)
  t637 = extract<23:16>(v9010)
  t638 = extract<15:8>(v9010)
  t639 = (v9058 - v9065)
  t640 = ((v9073 == 1) ? 0x1 : 0x0)
  t641 = (v9132 - v9139)
  t642 = ((v9147 == 1) ? 0x1 : 0x0)
  t643 = (v9206 - v9213)
  t644 = ((v9221 == 1) ? 0x1 : 0x0)
  t645 = extract<63:56>(v9309)
  t646 = extract<55:48>(v9309)
  t647 = extract<47:40>(v9309)
  t648 = extract<39:32>(v9309)
  t649 = extract<31:24>(v9309)
  t650 = extract<23:16>(v9309)
  t651 = extract<15:8>(v9309)
  t652 = ((((v9147 == 1) ? 0x1 : 0x0) & ((v9073 == 1) ? 0x1 : 0x0)) & ((v9221 == 1) ? 0x1 : 0x0))
  t653 = zext<?>(v9430)
  t654 = (extract<31:0>(v9467) + zext<?>(v9476))
  t655 = ((v9482 + 0xffffffff) + 0x1)
  t656 = (v9647 - v9654)
  t657 = (v9724 - v9731)
  t658 = extract<31:0>(v9671)
  t659 = (v9818 - v9825)
  t660 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4821, v4822, v4823, v4824, v4825, v4826, v4827, v4828)
  t661 = extract<63:56>(v9952)
  t662 = extract<55:48>(v9952)
  t663 = extract<47:40>(v9952)
  t664 = extract<39:32>(v9952)
  t665 = extract<31:24>(v9952)
  t666 = extract<23:16>(v9952)
  t667 = extract<15:8>(v9952)
  t668 = extract<63:56>(v10082)
  t669 = extract<55:48>(v10082)
  t670 = extract<47:40>(v10082)
  t671 = extract<39:32>(v10082)
  t672 = extract<31:24>(v10082)
  t673 = extract<23:16>(v10082)
  t674 = extract<15:8>(v10082)
  t675 = (((v8633 == 1) ? 0x1 : 0x0) & ((v8535 == 1) ? 0x1 : 0x0))
  t676 = zext<?>(v10135)
  t677 = (extract<31:0>(v10139) & v10136)
  t678 = (v10141 | 0x1)
  t679 = extract<63:56>(v10199)
  t680 = extract<55:48>(v10199)
  t681 = extract<47:40>(v10199)
  t682 = extract<39:32>(v10199)
  t683 = extract<31:24>(v10198)
  t684 = extract<23:16>(v10198)
  t685 = extract<15:8>(v10198)
  t686 = extract<63:56>(v10219)
  t687 = extract<55:48>(v10219)
  t688 = extract<47:40>(v10219)
  t689 = extract<39:32>(v10219)
  t690 = extract<31:24>(v10219)
  t691 = extract<23:16>(v10219)
  t692 = extract<15:8>(v10219)
  t693 = ((((v9221 == 1) ? 0x1 : 0x0) & ((v9147 == 1) ? 0x1 : 0x0)) & ((v9073 == 1) ? 0x1 : 0x0))
  t694 = zext<?>(v10290)
  t695 = (extract<31:0>(v9671) & extract<31:0>(v9880))
  t696 = concat(extract<31:0>((v9851 >> 0x60)), extract<31:0>((v9851 >> 0x40)), extract<31:0>((v9851 >> 0x60)), extract<31:0>((v9851 >> 0x40)))
  t697 = concat(extract<31:0>((v9856 >> 0x60)), extract<31:0>((v9856 >> 0x40)), extract<31:0>((v9856 >> 0x60)), extract<31:0>((v9856 >> 0x40)))
  t698 = (v8795 | 0x1)
  t699 = extract<63:56>(v10706)
  t700 = extract<55:48>(v10706)
  t701 = extract<47:40>(v10706)
  t702 = extract<39:32>(v10706)
  t703 = extract<31:24>(v10706)
  t704 = extract<23:16>(v10706)
  t705 = extract<15:8>(v10706)
  t706 = extract<63:56>(v10882)
  t707 = extract<55:48>(v10882)
  t708 = extract<47:40>(v10882)
  t709 = extract<39:32>(v10882)
  t710 = extract<31:24>(v10882)
  t711 = extract<23:16>(v10882)
  t712 = extract<15:8>(v10882)
  t713 = extract<63:56>(v11130)
  t714 = extract<55:48>(v11130)
  t715 = extract<47:40>(v11130)
  t716 = extract<39:32>(v11130)
  t717 = extract<31:24>(v11130)
  t718 = extract<23:16>(v11130)
  t719 = extract<15:8>(v11130)
  t720 = extract<63:56>(v11203)
  t721 = extract<55:48>(v11203)
  t722 = extract<47:40>(v11203)
  t723 = extract<39:32>(v11203)
  t724 = extract<31:24>(v11203)
  t725 = extract<23:16>(v11203)
  t726 = extract<15:8>(v11203)
  t727 = concat(extract<31:0>((v9846 >> 0x60)), extract<31:0>((v9846 >> 0x40)), extract<31:0>((v9846 >> 0x60)), extract<31:0>((v9846 >> 0x40)))
  t728 = extract<63:56>(v11314)
  t729 = extract<55:48>(v11314)
  t730 = extract<47:40>(v11314)
  t731 = extract<39:32>(v11314)
  t732 = extract<31:24>(v11314)
  t733 = extract<23:16>(v11314)
  t734 = extract<15:8>(v11314)
  t735 = extract<63:56>(v12033)
  t736 = extract<55:48>(v12033)
  t737 = extract<47:40>(v12033)
  t738 = extract<39:32>(v12033)
  t739 = extract<31:24>(v12033)
  t740 = extract<23:16>(v12033)
  t741 = extract<15:8>(v12033)
  t742 = extract<63:56>(v12300)
  t743 = extract<55:48>(v12300)
  t744 = extract<47:40>(v12300)
  t745 = extract<39:32>(v12300)
  t746 = extract<31:24>(v12300)
  t747 = extract<23:16>(v12300)
  t748 = extract<15:8>(v12300)
  t749 = extract<63:56>(v12258)
  t750 = extract<55:48>(v12258)
  t751 = extract<47:40>(v12258)
  t752 = extract<39:32>(v12258)
  t753 = extract<31:24>(v12258)
  t754 = extract<23:16>(v12258)
  t755 = extract<15:8>(v12258)
  t756 = (v12274 - v12443)
  t757 = extract<7:0>(v12470)
  t758 = (0x2 * extract<7:0>(v12470))
  t759 = (0x3 * extract<7:0>(v12470))
  t760 = (0x4 * extract<7:0>(v12470))
  t761 = (0x5 * extract<7:0>(v12470))
  t762 = (0x6 * extract<7:0>(v12470))
  t763 = (0x7 * extract<7:0>(v12470))
  t764 = (0x8 * extract<7:0>(v12470))
  t765 = (0x9 * extract<7:0>(v12470))
  t766 = (0xa * extract<7:0>(v12470))
  t767 = (0xb * extract<7:0>(v12470))
  t768 = (0xc * extract<7:0>(v12470))
  t769 = (0xd * extract<7:0>(v12470))
  t770 = (0xe * extract<7:0>(v12470))
  t771 = (0xf * extract<7:0>(v12470))
  t772 = (0x10 * extract<7:0>(v12470))
  t773 = (0x11 * extract<7:0>(v12470))
  t774 = (0x12 * extract<7:0>(v12470))
  t775 = (0x13 * extract<7:0>(v12470))
  t776 = (0x14 * extract<7:0>(v12470))
  t777 = (0x15 * extract<7:0>(v12470))
  t778 = (0x16 * extract<7:0>(v12470))
  t779 = (0x17 * extract<7:0>(v12470))
  t780 = (0x18 * extract<7:0>(v12470))
  t781 = (0x19 * extract<7:0>(v12470))
  t782 = (0x1a * extract<7:0>(v12470))
  t783 = (0x1b * extract<7:0>(v12470))
  t784 = (0x1c * extract<7:0>(v12470))
  t785 = (0x1d * extract<7:0>(v12470))
  t786 = (0x1e * extract<7:0>(v12470))
  t787 = (0x1f * extract<7:0>(v12470))
  t788 = (0x20 * extract<7:0>(v12470))
  t789 = (0x21 * extract<7:0>(v12470))
  t790 = (0x22 * extract<7:0>(v12470))
  t791 = (0x23 * extract<7:0>(v12470))
  t792 = (0x24 * extract<7:0>(v12470))
  t793 = (0x25 * extract<7:0>(v12470))
  t794 = (0x26 * extract<7:0>(v12470))
  t795 = (0x27 * extract<7:0>(v12470))
  t796 = (0x28 * extract<7:0>(v12470))
  t797 = (0x29 * extract<7:0>(v12470))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18173f35c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181467421: mov rbp, rsp
    rbp = v2770;

    // 0x18146742b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x181467433: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18146743b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18146746e: mov r9, rdi
    r9 = v2794;

    // 0x181467471: mov r10, rdi
    r10 = v2794;

    // 0x181467474: xor r9, r8
    r9 = v2819;

    // 0x18146747b: mov rcx, r9
    rcx = v2832;

    // 0x181467482: mov rdi, r9
    rdi = v2832;

    // 0x1814674a0: mov r9, r10
    r9 = v2823;

    // 0x1814674a3: xor r9, r8
    r9 = v2880;

    // 0x1814674aa: mov rcx, r9
    rcx = v2891;

    // 0x1814674b1: mov r11, r9
    r11 = v2891;

    // 0x1814674c5: mov rbx, r11
    rbx = v2927;

    // 0x1814674df: mov r9, r10
    r9 = v2823;

    // 0x1814674e2: mov r11, r10
    r11 = v2823;

    // 0x1814674ec: xor r9, rdi
    r9 = v2949;

    // 0x1814674f3: mov rcx, r9
    rcx = v2973;

    // 0x1814674fa: mov r10, r9
    r10 = v2973;

    // 0x181467521: or rcx, r8
    rcx = v2942;

    // 0x181467539: mov r9, r11
    r9 = v2953;

    // 0x18146753c: xor r9, r8
    r9 = v3067;

    // 0x181467543: mov rcx, r9
    rcx = v3078;

    // 0x18146754a: mov r10, r9
    r10 = v3078;

    // 0x181467583: imul rcx, r13
    rcx = v3156;

    // 0x1814675ae: mov r9, r14
    r9 = v2792;

    // 0x1814675bc: add rax, rsi
    rax = v3228;

    // 0x1814675d9: xor rsi, qword ptr [r12 + 0x120]
    rsi = t1;

    // 0x1814675e8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1814675f3: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18146762c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181467638: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181467644: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181467650: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18146766e: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x18146767d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18146768c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18146769b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1814676d7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181467740: imul rsi, r13
    rsi = v3594;

    // 0x181467754: add rax, rcx
    rax = v3624;

    // 0x181467770: mov rbx, r15
    rbx = v2796;

    // 0x1814677af: imul r9, r13
    r9 = v3720;

    // 0x1814677c0: lea rdx, [r10 + r14]
    rdx = v3428;

    // 0x1814677c8: add rax, rdx
    rax = t2;

    // 0x1814677cf: mov r14, qword ptr [rbp - 0x10]
    r14 = v2792;

    // 0x1814677d3: sub rax, r14
    rax = t3;

    // 0x1814677d6: sub rax, rdi
    rax = t4;

    // 0x1814677d9: sub rax, r9
    rax = t5;

    // 0x1814677e6: add r10, rax
    r10 = t6;

    // 0x1814677f3: add rdi, r10
    rdi = v3817;

    // 0x1814677f6: mov rax, r13
    rax = v3149;

    // 0x1814677f9: mov r9, r13
    r9 = v3149;

    // 0x1814677fc: imul r9, rcx
    r9 = v3680;

    // 0x181467807: mov r13, r8
    r13 = v3179;

    // 0x181467852: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3441;

    // 0x181467859: sub r9, rcx
    r9 = t7;

    // 0x181467869: lea r10, [rdi + r9]
    r10 = t8;

    // 0x18146786d: imul r10, rax
    r10 = v3955;

    // 0x181467871: mov r8, rax
    r8 = v3837;

    // 0x181467885: sub rdi, rcx
    rdi = t9;

    // 0x181467888: sub rdi, r10
    rdi = t10;

    // 0x18146788b: add r11, rcx
    r11 = t11;

    // 0x18146788e: add r11, r10
    r11 = t12;

    // 0x181467895: add r11, rdi
    r11 = v4008;

    // 0x181467898: mov r14, qword ptr [rbp - 0x90]
    r14 = v3558;

    // 0x18146789f: mov rdi, r14
    rdi = v4028;

    // 0x1814678a6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3389;

    // 0x1814678ad: mov rax, rcx
    rax = v4039;

    // 0x1814678b0: shr rax, 0x27
    rax = t13;

    // 0x1814678b4: add eax, edi
    rax = t14;

    // 0x1814678b6: mov rsi, rax
    rsi = v4051;

    // 0x1814678d3: lea rbx, [r10 + r9]
    rbx = t15;

    // 0x1814678d7: imul rbx, r8
    rbx = v4080;

    // 0x1814678ec: mov r12, r14
    r12 = v4028;

    // 0x1814678f2: add r14, rcx
    r14 = v4039;

    // 0x1814678f5: mov rax, r14
    rax = v4108;

    // 0x1814678f8: and rax, rdx
    rax = t16;

    // 0x181467905: add rdi, r14
    rdi = t17;

    // 0x181467908: and rdi, rdx
    rdi = t18;

    // 0x18146790b: mov rcx, rdx
    rcx = v4086;

    // 0x181467917: seta dl
    rdx = t19;

    // 0x181467928: add r14, r12
    r14 = t20;

    // 0x18146792b: and r14, rcx
    r14 = t21;

    // 0x181467935: mov r12d, esi
    r12 = t14;

    // 0x181467938: adc r12d, edx
    r12 = t22;

    // 0x18146793e: lea eax, [rsi + rdx]
    rax = t23;

    // 0x181467948: adc eax, 0x1ffffff
    rax = t24;

    // 0x18146794d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3441;

    // 0x181467954: sub r10, rcx
    r10 = t25;

    // 0x181467957: add r10, rdi
    r10 = t26;

    // 0x18146795a: shl rax, 0x27
    rax = t27;

    // 0x18146795e: add r10, rax
    r10 = t28;

    // 0x181467972: sub r10, rbx
    r10 = t29;

    // 0x181467975: add rax, rcx
    rax = t30;

    // 0x181467978: add rbx, rax
    rbx = t31;

    // 0x181467980: mov r8, qword ptr [rbp - 0x20]
    r8 = v3179;

    // 0x18146798d: mov r13, qword ptr [rbp - 0x120]
    r13 = v3506;

    // 0x181467994: sub r13, rsi
    r13 = v4349;

    // 0x1814679aa: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3493;

    // 0x1814679b1: sbb rcx, rdx
    rcx = v4383;

    // 0x1814679c2: mov rax, rcx
    rax = v4385;

    // 0x1814679cd: add r13, rsi
    r13 = v4347;

    // 0x181467a08: add r9, r13
    r9 = t32;

    // 0x181467a0b: mov rax, qword ptr [rbp - 0xa0]
    rax = v3441;

    // 0x181467a12: sub r13, rax
    r13 = t33;

    // 0x181467a15: add r13, r14
    r13 = t34;

    // 0x181467a18: add r12d, 0x1ffffff
    r12 = t35;

    // 0x181467a1f: shl r12, 0x27
    r12 = t36;

    // 0x181467a23: add r13, r12
    r13 = t37;

    // 0x181467a26: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3837;

    // 0x181467a2d: imul r9, rsi
    r9 = v4485;

    // 0x181467a31: sub r13, r9
    r13 = t38;

    // 0x181467a34: add r11, rax
    r11 = t39;

    // 0x181467a37: add r11, r9
    r11 = t40;

    // 0x181467a3e: add r11, r13
    r11 = v4557;

    // 0x181467a67: sub rax, rcx
    rax = v4596;

    // 0x181467a82: sbb rdi, rdx
    rdi = v4630;

    // 0x181467a8d: add rax, rcx
    rax = v4583;

    // 0x181467abe: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3754;

    // 0x181467ac2: sub rdx, r9
    rdx = t41;

    // 0x181467acf: add rax, rdx
    rax = t42;

    // 0x181467ad2: mov rbx, r8
    rbx = v4341;

    // 0x181467ad9: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3402;

    // 0x181467aee: mov r13, qword ptr [rbp - 0x70]
    r13 = v3650;

    // 0x181467b02: mov r10, qword ptr [rbp - 0x28]
    r10 = v3741;

    // 0x181467b06: mov rax, r10
    rax = v4783;

    // 0x181467b09: sub rax, r9
    rax = t43;

    // 0x181467b13: add rdi, rax
    rdi = t44;

    // 0x181467b1a: mov rax, qword ptr [rbp - 0x168]
    rax = v3363;

    // 0x181467b29: or r15, rsi
    r15 = v4535;

    // 0x181467b2c: imul r15, qword ptr [rbp - 0x18]
    r15 = v3680;

    // 0x181467b3e: mov rdi, r10
    rdi = v4783;

    // 0x181467b41: sub rdi, qword ptr [rbp - 0x10]
    rdi = t45;

    // 0x181467b45: add rdi, rax
    rdi = t46;

    // 0x181467b48: sub rdi, qword ptr [rbp - 0x68]
    rdi = t47;

    // 0x181467b4c: sub rdi, r15
    rdi = t48;

    // 0x181467b59: add rcx, rdi
    rcx = t49;

    // 0x181467b6b: mov eax, edx
    rax = t50;

    // 0x181467b6d: sub al, sil
    rax = t51;

    // 0x181467b70: add al, 0x68
    rax = t52;

    // 0x181467b7d: mul bl
    rax = t53;

    // 0x181467b7f: add al, sil
    rax = t54;

    // 0x181467b90: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3298;

    // 0x181467b94: mov rcx, rsi
    rcx = v4972;

    // 0x181467b97: and rcx, r14
    rcx = t55;

    // 0x181467b9a: mov rax, rsi
    rax = v4972;

    // 0x181467b9d: shr rax, 0x23
    rax = t56;

    // 0x181467ba1: lea rdx, [rsi + 8]
    rdx = t57;

    // 0x181467ba5: mov r8, rsi
    r8 = v4972;

    // 0x181467ba8: and rdx, r14
    rdx = t58;

    // 0x181467baf: mov esi, eax
    rsi = t59;

    // 0x181467bb1: adc esi, 0
    rsi = t60;

    // 0x181467bb4: shl rsi, 0x23
    rsi = t61;

    // 0x181467bb8: or rsi, rdx
    rsi = t62;

    // 0x181467bbb: mov rdx, r9
    rdx = v4721;

    // 0x181467bbe: sub rdx, rsi
    rdx = t63;

    // 0x181467bc9: lea rdx, [r8 + 0x10]
    rdx = t64;

    // 0x181467bcd: and rdx, r14
    rdx = t65;

    // 0x181467bd3: adc eax, 0
    rax = t66;

    // 0x181467bd6: shl rax, 0x23
    rax = t67;

    // 0x181467bda: or rax, rdx
    rax = t68;

    // 0x181467bdd: mov rcx, r9
    rcx = v4721;

    // 0x181467be0: sub rcx, rax
    rcx = t69;

    // 0x181467beb: mov rax, r8
    rax = v4994;

    // 0x181467bf5: sub rax, r12
    rax = t70;

    // 0x181467bf8: mov rdx, rcx
    rdx = v5107;

    // 0x181467c01: mov rsi, rdi
    rsi = v5051;

    // 0x181467c04: sub rsi, rcx
    rsi = v5138;

    // 0x181467c07: mov r9, rdi
    r9 = v5051;

    // 0x181467c0a: mov r10, rdi
    r10 = v5051;

    // 0x181467c35: or rdi, rsi
    rdi = v5177;

    // 0x181467c42: mov rsi, rdi
    rsi = v5233;

    // 0x181467c45: mov r8, rdi
    r8 = v5233;

    // 0x181467c48: xor rsi, rdx
    rsi = v5240;

    // 0x181467c4f: mov rcx, rsi
    rcx = v5253;

    // 0x181467c56: mov rdi, rsi
    rdi = v5253;

    // 0x181467c63: mov r11, rdi
    r11 = v5282;

    // 0x181467c70: mov rdi, r8
    rdi = v5244;

    // 0x181467c73: mov r15, r8
    r15 = v5244;

    // 0x181467c76: xor rdi, rsi
    rdi = v5291;

    // 0x181467c7d: mov rcx, rdi
    rcx = v5304;

    // 0x181467c84: mov r8, rdi
    r8 = v5304;

    // 0x181467cb5: mov r8, rdx
    r8 = v5382;

    // 0x181467cc6: mov rsi, r15
    rsi = v5295;

    // 0x181467cd0: xor rsi, rdx
    rsi = v5397;

    // 0x181467cd7: mov rcx, rsi
    rcx = v5419;

    // 0x181467cde: mov rdi, rsi
    rdi = v5419;

    // 0x181467d24: mov rdx, r15
    rdx = v5295;

    // 0x181467d27: xor rdx, rcx
    rdx = v5515;

    // 0x181467d2e: mov r15, rcx
    r15 = v5515;

    // 0x181467d31: mov rcx, rdx
    rcx = v5526;

    // 0x181467d38: mov rsi, rdx
    rsi = v5526;

    // 0x181467d3f: shr rsi, cl
    rsi = v5543;

    // 0x181467d87: mov rsi, r13
    rsi = v4764;

    // 0x181467d8d: mov r8, r12
    r8 = v5111;

    // 0x181467d90: mov r11, qword ptr [rbp - 0x28]
    r11 = v3741;

    // 0x181467d94: sub r11, r12
    r11 = t71;

    // 0x181467d97: add r11, rcx
    r11 = t72;

    // 0x181467d9e: imul rax, rcx
    rax = v5113;

    // 0x181467da2: mov rdx, rcx
    rdx = v5672;

    // 0x181467da5: sub r11, rax
    r11 = t73;

    // 0x181467db2: add rcx, r11
    rcx = t74;

    // 0x181467db5: add rax, r12
    rax = t75;

    // 0x181467dcd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x181467dd7: mov r11, rcx
    r11 = v5728;

    // 0x181467de7: imul rcx, rdx
    rcx = v5748;

    // 0x181467deb: mov r15, rdx
    r15 = v5683;

    // 0x181467e09: mov r13, r8
    r13 = v5650;

    // 0x181467e1f: mov rsi, r12
    rsi = v5715;

    // 0x181467e26: mov rax, r12
    rax = v5715;

    // 0x181467e2f: mov rdx, r10
    rdx = v5150;

    // 0x181467e32: sub rdx, r12
    rdx = v5874;

    // 0x181467e3c: mov r10, r14
    r10 = v4970;

    // 0x181467e55: or r9, rdx
    r9 = v5891;

    // 0x181467e5f: mov rdx, r9
    rdx = v5947;

    // 0x181467e6a: mov rax, rdx
    rax = v5967;

    // 0x181467e70: mov rcx, rdx
    rcx = v5967;

    // 0x181467e88: add rdi, rsi
    rdi = v6001;

    // 0x181467e92: mov rsi, r8
    rsi = v6017;

    // 0x181467e99: add r8, rdi
    r8 = v6009;

    // 0x181467ea3: mov rdi, rcx
    rdi = v6038;

    // 0x181467eb5: add rdx, rcx
    rdx = v6044;

    // 0x181467eb8: add rdx, r8
    rdx = v6030;

    // 0x181467eca: add rsi, rax
    rsi = v6078;

    // 0x181467ed7: mov r8, rsi
    r8 = v6096;

    // 0x181467ee4: mov r9, rcx
    r9 = v6117;

    // 0x181467f25: or rdx, rax
    rdx = v6191;

    // 0x181467f3f: imul r11, r15
    r11 = v6254;

    // 0x181467f47: mov rax, qword ptr [rbp - 0x98]
    rax = v3389;

    // 0x181467f4e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3558;

    // 0x181467f55: add rdx, rax
    rdx = v6295;

    // 0x181467f58: add rdx, 0x30
    rdx = t76;

    // 0x181467f66: and rdx, rax
    rdx = t77;

    // 0x181467f6d: mov rax, qword ptr [rbp - 0x38]
    rax = v4059;

    // 0x181467f71: adc eax, dword ptr [rbp - 0x40]
    rax = t78;

    // 0x181467f74: shl rax, 0x27
    rax = t79;

    // 0x181467f78: sub rdx, r13
    rdx = t80;

    // 0x181467f7b: add rdx, rax
    rdx = t81;

    // 0x181467f7e: mov r13, rcx
    r13 = v6117;

    // 0x181467f8e: sub rdx, r11
    rdx = t82;

    // 0x181467f9c: mov r8, rcx
    r8 = v6117;

    // 0x181467fa2: mov rax, r8
    rax = v6416;

    // 0x181467fa8: add r12, r8
    r12 = v6416;

    // 0x181467faf: mov rsi, r12
    rsi = v6432;

    // 0x181467fe2: and rdx, r10
    rdx = v5898;

    // 0x18146800f: mov r11, r14
    r11 = v6167;

    // 0x181468016: or r11, rcx
    r11 = v6117;

    // 0x18146802c: mov rdx, r11
    rdx = v6636;

    // 0x18146802f: xor rdx, rax
    rdx = v6643;

    // 0x181468036: mov rcx, rdx
    rcx = v6654;

    // 0x18146803d: mov rax, rdx
    rax = v6654;

    // 0x181468051: mov r15, r11
    r15 = v6636;

    // 0x181468054: xor r15, r10
    r15 = v6683;

    // 0x18146805b: mov rcx, r15
    rcx = v6694;

    // 0x181468062: mov rsi, r15
    rsi = v6694;

    // 0x18146809e: mov r10, r11
    r10 = v6636;

    // 0x1814680a1: xor r10, rax
    r10 = v6763;

    // 0x1814680a8: mov rcx, r10
    rcx = v6774;

    // 0x1814680af: mov r15, r10
    r15 = v6774;

    // 0x1814680dd: xor r11, rdx
    r11 = v6837;

    // 0x1814680e4: mov rcx, r11
    rcx = v6846;

    // 0x1814680eb: mov r10, r11
    r10 = v6846;

    // 0x18146812a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6432;

    // 0x18146812e: add rcx, rax
    rcx = v6941;

    // 0x18146813c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v6453;

    // 0x181468143: or r9, r10
    r9 = v6968;

    // 0x181468146: mov rdx, r9
    rdx = v6970;

    // 0x181468159: mov rdi, rdx
    rdi = v7000;

    // 0x181468177: mov rsi, rax
    rsi = v6941;

    // 0x18146817a: sub rsi, r8
    rsi = v7042;

    // 0x1814681d7: mov r8, r9
    r8 = v6970;

    // 0x1814681da: xor r8, rsi
    r8 = v7204;

    // 0x1814681e1: mov rcx, r8
    rcx = v7215;

    // 0x1814681e8: mov r10, r8
    r10 = v7215;

    // 0x181468208: mov r11, r9
    r11 = v6970;

    // 0x18146820b: xor r11, r8
    r11 = v7269;

    // 0x181468212: mov rcx, r11
    rcx = v7280;

    // 0x181468219: mov rsi, r11
    rsi = v7280;

    // 0x181468237: mov r11, r9
    r11 = v6970;

    // 0x18146823a: xor r11, r8
    r11 = v7327;

    // 0x181468241: mov rcx, r11
    rcx = v7338;

    // 0x181468248: mov rbx, r11
    rbx = v7338;

    // 0x181468280: xor r9, r11
    r9 = v7403;

    // 0x181468287: mov rcx, r9
    rcx = v7412;

    // 0x18146828e: mov r10, r9
    r10 = v7412;

    // 0x181468295: shr r10, cl
    r10 = v7427;

    // 0x1814682c5: mov rax, qword ptr [rbp - 0x30]
    rax = v6236;

    // 0x1814682c9: add rax, rdi
    rax = v7514;

    // 0x1814682ed: add rdx, rax
    rdx = v7516;

    // 0x1814682f0: mov rax, rdx
    rax = v7560;

    // 0x181468310: mov rax, r8
    rax = v7597;

    // 0x181468317: add rax, r9
    rax = v7593;

    // 0x18146833d: mov rax, qword ptr [rbp - 0x50]
    rax = v6987;

    // 0x181468374: or rax, rsi
    rax = v7620;

    // 0x181468377: mov rdx, rax
    rdx = v7755;

    // 0x18146838b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3650;

    // 0x1814683d3: mov rax, qword ptr [rbp - 0xc8]
    rax = v4787;

    // 0x1814683da: add rsi, rax
    rsi = t83;

    // 0x1814683dd: add rdi, rax
    rdi = t84;

    // 0x1814683e0: add r8, rax
    r8 = t85;

    // 0x1814683e3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5715;

    // 0x1814683ea: mov r11, qword ptr [rbp - 0x20]
    r11 = v3179;

    // 0x1814683f2: add rcx, rdx
    rcx = v7762;

    // 0x181468417: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3558;

    // 0x18146841e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3389;

    // 0x181468425: lea r10, [rcx + rdx]
    r10 = v7942;

    // 0x181468429: add r10, 0x20
    r10 = t86;

    // 0x181468437: and r10, rbx
    r10 = t87;

    // 0x18146843a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4118;

    // 0x181468441: mov r8, qword ptr [rbp - 0x38]
    r8 = v4059;

    // 0x181468445: mov eax, r8d
    rax = t14;

    // 0x181468448: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4170;

    // 0x18146844c: adc eax, edi
    rax = t88;

    // 0x18146844e: shl rax, 0x27
    rax = t89;

    // 0x181468459: sub r10, r9
    r10 = t90;

    // 0x18146845c: add r10, rax
    r10 = t91;

    // 0x18146846a: add rdx, rcx
    rdx = v7942;

    // 0x18146846d: add rdx, 0x10
    rdx = t92;

    // 0x181468471: and rdx, rbx
    rdx = t93;

    // 0x181468478: mov rax, r8
    rax = v7973;

    // 0x18146847b: adc eax, edi
    rax = t94;

    // 0x18146847d: shl rax, 0x27
    rax = t95;

    // 0x181468481: sub rdx, r9
    rdx = t96;

    // 0x181468484: add rdx, rax
    rdx = t97;

    // 0x181468487: mov r14, rdx
    r14 = v8085;

    // 0x18146848a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4239;

    // 0x181468491: shl rdx, 0x27
    rdx = t98;

    // 0x181468495: mov rax, rsi
    rax = v7963;

    // 0x181468498: sub rax, r9
    rax = t99;

    // 0x18146849b: add rax, rdx
    rax = t100;

    // 0x18146849e: mov rbx, rax
    rbx = v8114;

    // 0x1814684ab: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5295;

    // 0x1814684b2: xor rsi, rax
    rsi = v8124;

    // 0x1814684b9: mov rcx, rsi
    rcx = v8135;

    // 0x1814684c0: mov rdx, rsi
    rdx = v8135;

    // 0x1814684d7: mov r8, qword ptr [rbp - 0x110]
    r8 = v2823;

    // 0x1814684de: xor r8, rdi
    r8 = v8171;

    // 0x1814684e5: mov rcx, r8
    rcx = v8182;

    // 0x1814684ec: mov rsi, r8
    rsi = v8182;

    // 0x181468512: mov r12, qword ptr [rbp - 0x60]
    r12 = v3298;

    // 0x181468516: mov r8, r12
    r8 = v8235;

    // 0x181468519: xor r8, rax
    r8 = t101;

    // 0x18146851c: imul r8, rax
    r8 = t102;

    // 0x181468520: mov rcx, r8
    rcx = v8246;

    // 0x181468523: shr rcx, 0x3c
    rcx = t103;

    // 0x181468527: mov rdi, r8
    rdi = v8246;

    // 0x18146852a: shr rdi, 0x20
    rdi = t104;

    // 0x18146852e: shr rdi, cl
    rdi = t105;

    // 0x181468535: xor rdi, r8
    rdi = t106;

    // 0x181468538: imul rdi, rax
    rdi = t107;

    // 0x181468546: mov r8, r12
    r8 = v8235;

    // 0x181468549: xor r8, rax
    r8 = t108;

    // 0x18146854c: imul r8, rax
    r8 = t109;

    // 0x181468550: mov rcx, r8
    rcx = v8304;

    // 0x181468553: shr rcx, 0x3c
    rcx = t110;

    // 0x181468557: mov r10, r8
    r10 = v8304;

    // 0x18146855a: shr r10, 0x20
    r10 = t111;

    // 0x18146855e: shr r10, cl
    r10 = t112;

    // 0x181468561: xor r10, r8
    r10 = t113;

    // 0x181468564: imul r10, rax
    r10 = t114;

    // 0x181468588: imul rax, qword ptr [rbp - 0x28]
    rax = v8376;

    // 0x1814685a4: mov r13, qword ptr [rbp - 0x88]
    r13 = v3837;

    // 0x1814685ab: imul r15, r13
    r15 = v8409;

    // 0x1814685af: xor r10, rdi
    r10 = t115;

    // 0x1814685bf: xor rcx, r10
    rcx = t116;

    // 0x1814685c9: sete r9b
    r9 = t117;

    // 0x1814685db: mov r11, r12
    r11 = v8235;

    // 0x1814685de: xor r11, r10
    r11 = t118;

    // 0x1814685e1: imul r11, r10
    r11 = t119;

    // 0x1814685e5: mov rcx, r11
    rcx = v8481;

    // 0x1814685e8: shr rcx, 0x3c
    rcx = t120;

    // 0x1814685ec: mov rbx, r11
    rbx = v8481;

    // 0x1814685ef: shr rbx, 0x20
    rbx = t121;

    // 0x1814685f3: shr rbx, cl
    rbx = t122;

    // 0x1814685f6: xor rbx, r11
    rbx = t123;

    // 0x1814685f9: imul rbx, r10
    rbx = t124;

    // 0x1814685fd: xor rbx, rdi
    rbx = t125;

    // 0x18146860a: xor rcx, rbx
    rcx = t126;

    // 0x181468614: sete r8b
    r8 = t127;

    // 0x181468626: mov r11, r12
    r11 = v8235;

    // 0x181468629: xor r11, r10
    r11 = t128;

    // 0x18146862c: imul r11, r10
    r11 = t129;

    // 0x181468630: mov rcx, r11
    rcx = v8565;

    // 0x181468633: shr rcx, 0x3c
    rcx = t130;

    // 0x181468637: mov r14, r11
    r14 = v8565;

    // 0x18146863a: shr r14, 0x20
    r14 = t131;

    // 0x18146863e: shr r14, cl
    r14 = t132;

    // 0x181468641: xor r14, r11
    r14 = t133;

    // 0x181468644: imul r14, r10
    r14 = t134;

    // 0x181468648: and r8b, r9b
    r8 = t135;

    // 0x18146864b: xor r14, rdi
    r14 = t136;

    // 0x18146865a: xor rcx, r14
    rcx = t137;

    // 0x181468664: sete bl
    rbx = t138;

    // 0x181468677: mov r11, r12
    r11 = v8235;

    // 0x18146867a: xor r11, r10
    r11 = t139;

    // 0x18146867d: imul r11, r10
    r11 = t140;

    // 0x181468681: mov rcx, r11
    rcx = v8666;

    // 0x181468684: shr rcx, 0x3c
    rcx = t141;

    // 0x181468688: mov r14, r11
    r14 = v8666;

    // 0x18146868b: shr r14, 0x20
    r14 = t142;

    // 0x18146868f: shr r14, cl
    r14 = t143;

    // 0x181468692: xor r14, r11
    r14 = t144;

    // 0x181468695: imul r14, r10
    r14 = t145;

    // 0x181468699: xor r14, rdi
    r14 = t146;

    // 0x1814686a6: mov rax, r14
    rax = v8706;

    // 0x1814686a9: sub rax, r15
    rax = v8732;

    // 0x1814686b6: add rdi, rax
    rdi = t147;

    // 0x1814686b9: mov r14, qword ptr [rbp - 0x70]
    r14 = v3650;

    // 0x1814686cc: sub rsi, r15
    rsi = v8275;

    // 0x1814686d2: movzx eax, r8b
    rax = t148;

    // 0x1814686d6: and eax, ebx
    rax = t149;

    // 0x1814686dc: imul rdi, rax
    rdi = t150;

    // 0x1814686e0: sub rsi, rdi
    rsi = t151;

    // 0x1814686e3: mov r9, rdi
    r9 = v8814;

    // 0x1814686f7: add r8, rsi
    r8 = t152;

    // 0x181468704: mov rax, r12
    rax = v8235;

    // 0x181468707: xor rax, rsi
    rax = t153;

    // 0x18146870a: imul rax, rsi
    rax = t154;

    // 0x18146870e: mov rcx, rax
    rcx = v8860;

    // 0x181468711: shr rcx, 0x3c
    rcx = t155;

    // 0x181468715: mov rdx, rax
    rdx = v8860;

    // 0x181468718: shr rdx, 0x20
    rdx = t156;

    // 0x18146871c: shr rdx, cl
    rdx = t157;

    // 0x18146871f: xor rdx, rax
    rdx = t158;

    // 0x18146872c: mov r10, r12
    r10 = v8235;

    // 0x18146872f: mov r11, r12
    r11 = v8235;

    // 0x181468732: xor r10, rdi
    r10 = t159;

    // 0x181468735: imul r10, rdi
    r10 = t160;

    // 0x181468739: mov rcx, r10
    rcx = v8909;

    // 0x18146873c: shr rcx, 0x3c
    rcx = t161;

    // 0x181468740: mov rax, r10
    rax = v8909;

    // 0x181468743: shr rax, 0x20
    rax = t162;

    // 0x181468747: shr rax, cl
    rax = t163;

    // 0x18146874a: imul rdx, rsi
    rdx = t164;

    // 0x18146874e: xor rax, r10
    rax = t165;

    // 0x181468751: imul rax, rdi
    rax = t166;

    // 0x181468755: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5683;

    // 0x181468760: imul r8, rcx
    r8 = v8841;

    // 0x181468775: lea rdi, [r15 + r9]
    rdi = v8826;

    // 0x181468779: add rdi, r8
    rdi = t167;

    // 0x18146877c: mov rsi, rdi
    rsi = v9010;

    // 0x18146877f: mov rbx, rdi
    rbx = v9010;

    // 0x181468789: neg rsi
    rsi = t168;

    // 0x181468790: mov r12, rsi
    r12 = v9041;

    // 0x18146879a: xor rdx, rax
    rdx = t169;

    // 0x1814687aa: sete r13b
    r13 = t170;

    // 0x1814687bc: mov rsi, r11
    rsi = v8900;

    // 0x1814687bf: xor rsi, rdx
    rsi = t171;

    // 0x1814687c2: imul rsi, rdx
    rsi = t172;

    // 0x1814687c6: mov rcx, rsi
    rcx = v9092;

    // 0x1814687c9: shr rcx, 0x3c
    rcx = t173;

    // 0x1814687cd: mov rdi, rsi
    rdi = v9092;

    // 0x1814687d0: shr rdi, 0x20
    rdi = t174;

    // 0x1814687d4: shr rdi, cl
    rdi = t175;

    // 0x1814687d7: xor rdi, rsi
    rdi = t176;

    // 0x1814687da: imul rdi, rdx
    rdi = t177;

    // 0x1814687de: xor rdi, rax
    rdi = t178;

    // 0x1814687ee: sete r14b
    r14 = t179;

    // 0x181468800: mov rsi, r11
    rsi = v8900;

    // 0x181468803: xor rsi, rdx
    rsi = t180;

    // 0x181468806: imul rsi, rdx
    rsi = t181;

    // 0x18146880a: mov rcx, rsi
    rcx = v9166;

    // 0x18146880d: shr rcx, 0x3c
    rcx = t182;

    // 0x181468811: mov rdi, rsi
    rdi = v9166;

    // 0x181468814: shr rdi, 0x20
    rdi = t183;

    // 0x181468818: shr rdi, cl
    rdi = t184;

    // 0x18146881b: xor rdi, rsi
    rdi = t185;

    // 0x18146881e: imul rdi, rdx
    rdi = t186;

    // 0x181468822: xor rdi, rax
    rdi = t187;

    // 0x181468832: sete r8b
    r8 = t188;

    // 0x181468844: mov rsi, r11
    rsi = v8900;

    // 0x181468847: xor rsi, rdx
    rsi = t189;

    // 0x18146884a: imul rsi, rdx
    rsi = t190;

    // 0x18146884e: mov rcx, rsi
    rcx = v9240;

    // 0x181468851: shr rcx, 0x3c
    rcx = t191;

    // 0x181468855: mov r9, rsi
    r9 = v9240;

    // 0x181468858: shr r9, 0x20
    r9 = t192;

    // 0x18146885c: shr r9, cl
    r9 = t193;

    // 0x18146885f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5791;

    // 0x181468866: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5812;

    // 0x18146886d: mov r10, qword ptr [rbp - 0x30]
    r10 = v6236;

    // 0x18146887c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6280;

    // 0x181468883: xor r9, rsi
    r9 = t194;

    // 0x181468886: imul r9, rdx
    r9 = t195;

    // 0x18146888a: xor r9, rax
    r9 = t196;

    // 0x181468894: mov rax, r9
    rax = v9309;

    // 0x181468897: sub rax, rbx
    rax = t197;

    // 0x18146889a: sub rax, r12
    rax = v9329;

    // 0x1814688a7: add r12, rax
    r12 = t198;

    // 0x1814688aa: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2823;

    // 0x1814688b1: mov rax, rsi
    rax = v9355;

    // 0x1814688d9: add rdx, qword ptr [rbp - 0x128]
    rdx = v3454;

    // 0x1814688e0: mov rdi, rdx
    rdi = v9389;

    // 0x1814688e3: sub rdi, rsi
    rdi = v9397;

    // 0x1814688e6: mov r9, rsi
    r9 = v9355;

    // 0x1814688e9: and rdi, r10
    rdi = t199;

    // 0x1814688ec: and r14b, r13b
    r14 = t200;

    // 0x1814688ef: and r14b, r8b
    r14 = t201;

    // 0x1814688f2: movzx esi, r14b
    rsi = t202;

    // 0x1814688f6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3179;

    // 0x181468905: mov rsi, r9
    rsi = v9407;

    // 0x18146890c: shr rdx, 0x27
    rdx = t203;

    // 0x181468913: adc edx, 0
    rdx = t204;

    // 0x181468916: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v6399;

    // 0x18146891d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7876;

    // 0x181468929: adc edx, -1
    rdx = t205;

    // 0x18146892c: sub edx, esi
    rdx = t205;

    // 0x18146892e: shl rdx, 0x27
    rdx = t206;

    // 0x181468932: or rdx, rdi
    rdx = t207;

    // 0x18146893f: mov rsi, rdx
    rsi = v9538;

    // 0x181468942: xor rsi, r9
    rsi = t208;

    // 0x181468945: imul rsi, r9
    rsi = t209;

    // 0x181468949: mov rcx, rsi
    rcx = v9556;

    // 0x18146894c: shr rcx, 0x3c
    rcx = t210;

    // 0x181468950: mov rax, rsi
    rax = v9556;

    // 0x181468953: shr rax, 0x20
    rax = t211;

    // 0x181468957: shr rax, cl
    rax = t212;

    // 0x18146895a: xor rax, rsi
    rax = t213;

    // 0x181468967: mov rdi, rdx
    rdi = v9538;

    // 0x18146896a: xor rdi, rsi
    rdi = t214;

    // 0x18146896d: imul rdi, rsi
    rdi = t215;

    // 0x181468971: mov rcx, rdi
    rcx = v9603;

    // 0x181468974: shr rcx, 0x3c
    rcx = t216;

    // 0x181468978: mov rbx, rdi
    rbx = v9603;

    // 0x18146897b: shr rbx, 0x20
    rbx = t217;

    // 0x18146897f: shr rbx, cl
    rbx = t218;

    // 0x181468982: imul rax, r9
    rax = t219;

    // 0x181468986: xor rbx, rdi
    rbx = t220;

    // 0x181468989: imul rbx, rsi
    rbx = t221;

    // 0x18146898d: xor rbx, rax
    rbx = t222;

    // 0x1814689a0: sete r10b
    r10 = t223;

    // 0x1814689ae: mov rsi, rdx
    rsi = v9538;

    // 0x1814689b1: xor rsi, r9
    rsi = t224;

    // 0x1814689b4: imul rsi, r9
    rsi = t225;

    // 0x1814689b8: mov rcx, rsi
    rcx = v9684;

    // 0x1814689bb: shr rcx, 0x3c
    rcx = t226;

    // 0x1814689bf: mov rbx, rsi
    rbx = v9684;

    // 0x1814689c2: shr rbx, 0x20
    rbx = t227;

    // 0x1814689c6: shr rbx, cl
    rbx = t228;

    // 0x1814689c9: xor rbx, rsi
    rbx = t229;

    // 0x1814689cc: imul rbx, r9
    rbx = t230;

    // 0x1814689d0: xor rbx, rax
    rbx = t231;

    // 0x1814689e2: sete sil
    rsi = t232;

    // 0x1814689f0: mov r13, rdx
    r13 = v9538;

    // 0x1814689f3: xor r13, r9
    r13 = t233;

    // 0x1814689f6: imul r13, r9
    r13 = t234;

    // 0x1814689fa: mov rcx, r13
    rcx = v9761;

    // 0x1814689fd: shr rcx, 0x3c
    rcx = t235;

    // 0x181468a01: mov rbx, r13
    rbx = v9761;

    // 0x181468a04: shr rbx, 0x20
    rbx = t236;

    // 0x181468a08: shr rbx, cl
    rbx = t237;

    // 0x181468a0b: xor rbx, r13
    rbx = t238;

    // 0x181468a0e: imul rbx, r9
    rbx = t239;

    // 0x181468a12: mov r13d, r10d
    r13 = t240;

    // 0x181468a15: and r13b, sil
    r13 = t241;

    // 0x181468a18: and r13b, r8b
    r13 = t242;

    // 0x181468a1b: xor rbx, rax
    rbx = t243;

    // 0x181468a35: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7895;

    // 0x181468a39: movdqu xmm0, xmmword ptr [rcx + rdi]
    zmm0 = t244;

    // 0x181468a3e: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v7910;

    // 0x181468a45: movdqu xmm2, xmmword ptr [rcx + rdi]
    zmm2 = t245;

    // 0x181468a4a: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v7925;

    // 0x181468a51: movdqu xmm1, xmmword ptr [rcx + rdi]
    zmm1 = t246;

    // 0x181468a56: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v8013;

    // 0x181468a62: sete r9b
    r9 = t247;

    // 0x181468a70: xor rdx, rbx
    rdx = t248;

    // 0x181468a73: imul rdx, rbx
    rdx = t249;

    // 0x181468a77: mov rcx, rdx
    rcx = v9891;

    // 0x181468a7a: shr rcx, 0x3c
    rcx = t250;

    // 0x181468a7e: mov r11, rdx
    r11 = v9891;

    // 0x181468a81: shr r11, 0x20
    r11 = t251;

    // 0x181468a85: shr r11, cl
    r11 = t252;

    // 0x181468a88: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v8344;

    // 0x181468a94: xor r11, rdx
    r11 = t253;

    // 0x181468a97: imul r11, rbx
    r11 = t254;

    // 0x181468a9b: xor r11, rax
    r11 = t255;

    // 0x181468aa5: mov rax, r11
    rax = v9952;

    // 0x181468aa8: sub rax, qword ptr [rbp - 0x1a0]
    rax = t256;

    // 0x181468aaf: mov rdx, qword ptr [rbp - 0x198]
    rdx = v9041;

    // 0x181468ab6: sub rax, rdx
    rax = v9972;

    // 0x181468ab9: sub rax, r12
    rax = v9982;

    // 0x181468ac6: add rcx, rax
    rcx = t257;

    // 0x181468ac9: add r15, qword ptr [rbp - 0x178]
    r15 = v3285;

    // 0x181468ad0: add r15, qword ptr [rbp - 0x1a8]
    r15 = t258;

    // 0x181468ad7: add r15, qword ptr [rbp - 0x1b0]
    r15 = t259;

    // 0x181468ade: add r15, rdx
    r15 = v10024;

    // 0x181468ae1: add r15, r12
    r15 = v10032;

    // 0x181468aee: add rax, r15
    rax = t260;

    // 0x181468b00: add rax, rcx
    rax = v10050;

    // 0x181468b07: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3324;

    // 0x181468b0e: mov rbx, qword ptr [rbp - 0x200]
    rbx = v4596;

    // 0x181468b15: sub rdx, rbx
    rdx = v10101;

    // 0x181468b18: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3311;

    // 0x181468b1f: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v4630;

    // 0x181468b26: sbb rcx, r11
    rcx = v10113;

    // 0x181468b29: mov eax, dword ptr [rbp - 0x12c]
    rax = t261;

    // 0x181468b2f: and al, byte ptr [rbp - 4]
    rax = t262;

    // 0x181468b32: movzx eax, al
    rax = t263;

    // 0x181468b35: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8457;

    // 0x181468b39: and edi, eax
    rdi = t264;

    // 0x181468b3b: mov r12, qword ptr [rbp - 0x88]
    r12 = v3837;

    // 0x181468b4c: mov r8, qword ptr [rbp - 0x68]
    r8 = v5382;

    // 0x181468b5b: mov r14, rdi
    r14 = v10142;

    // 0x181468b5e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8990;

    // 0x181468b62: or r14d, edi
    r14 = t264;

    // 0x181468b65: or r14d, r12d
    r14 = t265;

    // 0x181468b6c: mov rax, r8
    rax = v10169;

    // 0x181468b6f: or rax, r14
    rax = t266;

    // 0x181468b80: add rdx, rcx
    rdx = v10237;

    // 0x181468b83: mov r15, rax
    r15 = v10241;

    // 0x181468b86: add r15, rbx
    r15 = v10103;

    // 0x181468b89: mov r13, rdx
    r13 = v10246;

    // 0x181468b8f: mov cl, byte ptr [rbp - 1]
    rcx = t267;

    // 0x181468b92: and cl, byte ptr [rbp - 2]
    rcx = t268;

    // 0x181468b95: and cl, byte ptr [rbp - 3]
    rcx = t269;

    // 0x181468b98: movzx ecx, cl
    rcx = t270;

    // 0x181468b9b: mov r8, qword ptr [rbp - 0x20]
    r8 = v3179;

    // 0x181468ba5: and r10d, r9d
    r10 = t271;

    // 0x181468bae: movq r8, xmm2
    r8 = t272;

    // 0x181468bb3: sub r8, rbx
    r8 = v10332;

    // 0x181468bb6: pshufd xmm2, xmm2, 0xee
    zmm2 = t273;

    // 0x181468bbb: movq r14, xmm2
    r14 = t274;

    // 0x181468bc0: sbb r14, r11
    r14 = t275;

    // 0x181468bc3: sub r8, rax
    r8 = v10334;

    // 0x181468bc6: sbb r14, rdx
    r14 = t276;

    // 0x181468bd8: add r8, r15
    r8 = v10256;

    // 0x181468bde: mov rax, qword ptr [rbp - 0x48]
    rax = v8359;

    // 0x181468bee: pshufd xmm2, xmm1, 0xee
    zmm2 = t277;

    // 0x181468bf3: movq rdx, xmm1
    rdx = t278;

    // 0x181468bf8: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3350;

    // 0x181468bff: sub rdx, rcx
    rdx = v10432;

    // 0x181468c02: movq r15, xmm2
    r15 = t279;

    // 0x181468c07: mov rax, qword ptr [rbp - 0x220]
    rax = v3337;

    // 0x181468c0e: sbb r15, rax
    r15 = t280;

    // 0x181468c19: add rdx, rcx
    rdx = v10434;

    // 0x181468c1f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7162;

    // 0x181468c31: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9436;

    // 0x181468c35: or rcx, rdi
    rcx = v10189;

    // 0x181468c3a: mov rax, qword ptr [rbp - 0x1e0]
    rax = v5486;

    // 0x181468c41: or rax, qword ptr [rbp - 0x1e8]
    rax = v5364;

    // 0x181468c4c: mov rax, qword ptr [rbp - 0x78]
    rax = v8796;

    // 0x181468c50: or eax, r12d
    rax = t281;

    // 0x181468c53: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5617;

    // 0x181468c5a: or eax, ebx
    rax = t281;

    // 0x181468c5c: or eax, esi
    rax = t281;

    // 0x181468c5e: mov rdi, rsi
    rdi = v10522;

    // 0x181468c68: mov rsi, qword ptr [rbp - 0x250]
    rsi = v3127;

    // 0x181468c6f: or rsi, qword ptr [rbp - 0x260]
    rsi = v3047;

    // 0x181468c81: mov r9, rbx
    r9 = v10595;

    // 0x181468c84: or r9, rcx
    r9 = v10499;

    // 0x181468c91: mov r10, qword ptr [rbp - 0x168]
    r10 = v3363;

    // 0x181468c98: imul rax, r10
    rax = t282;

    // 0x181468c9c: sub r10, r11
    r10 = t283;

    // 0x181468ca3: sub rax, r11
    rax = t284;

    // 0x181468ca6: sub rax, r10
    rax = v10631;

    // 0x181468ca9: mov r12, qword ptr [rbp - 0x60]
    r12 = v10060;

    // 0x181468cb1: add rax, r10
    rax = v10627;

    // 0x181468cb4: add rax, r11
    rax = v10489;

    // 0x181468cb7: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8628;

    // 0x181468cbe: or r9, qword ptr [rbp - 0xb8]
    r9 = t285;

    // 0x181468cc5: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3267;

    // 0x181468ccc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3389;

    // 0x181468cd3: sub rsi, rdi
    rsi = t286;

    // 0x181468cd9: or r9, qword ptr [rbp - 0xb0]
    r9 = t287;

    // 0x181468ce0: mov r11, qword ptr [rbp - 0x210]
    r11 = v2673;

    // 0x181468ce7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10082;

    // 0x181468d02: mov r15, r11
    r15 = v10704;

    // 0x181468d05: setne r10b
    r10 = t288;

    // 0x181468d1b: imul rsi, r10
    rsi = v10682;

    // 0x181468d29: mov rdx, rdi
    rdx = v10680;

    // 0x181468d2c: imul rax, rdi
    rax = t289;

    // 0x181468d30: sub rax, rsi
    rax = t290;

    // 0x181468d33: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8990;

    // 0x181468d3b: add rax, rsi
    rax = v10806;

    // 0x181468d3e: add rdx, rax
    rdx = t291;

    // 0x181468d41: mov r8, r12
    r8 = v10647;

    // 0x181468d44: mov r11, qword ptr [rbp - 0x10]
    r11 = v9436;

    // 0x181468d48: or r8, r11
    r8 = v10850;

    // 0x181468d4f: neg rax
    rax = t292;

    // 0x181468d56: add rax, rdx
    rax = v10840;

    // 0x181468d5d: or rcx, r12
    rcx = v10647;

    // 0x181468d60: mov r14, r12
    r14 = v10647;

    // 0x181468d63: or rbx, rcx
    rbx = v10901;

    // 0x181468d66: mov rax, qword ptr [rbp - 0x160]
    rax = v3402;

    // 0x181468d6d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7755;

    // 0x181468d74: sub rax, rdx
    rax = t293;

    // 0x181468d7b: add rax, rdx
    rax = v10919;

    // 0x181468d8f: mov r13, qword ptr [rbp - 0x128]
    r13 = v3454;

    // 0x181468d96: imul rax, r13
    rax = t294;

    // 0x181468da4: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3415;

    // 0x181468daf: add rdx, rax
    rdx = v10956;

    // 0x181468db2: mov rax, rdi
    rax = v10826;

    // 0x181468db5: mov r12, rdi
    r12 = v10826;

    // 0x181468dd8: add rdi, rsi
    rdi = v10962;

    // 0x181468df3: imul r9, r13
    r9 = t295;

    // 0x181468df7: add r9, rax
    r9 = v11012;

    // 0x181468dfa: add rdx, r8
    rdx = v10968;

    // 0x181468dfd: add r9, r8
    r9 = v11016;

    // 0x181468e04: add rdi, rdx
    rdi = v11040;

    // 0x181468e07: sub r9, rdx
    r9 = v11032;

    // 0x181468e0e: add r9, rdi
    r9 = v11044;

    // 0x181468e18: mov rax, qword ptr [rbp - 0x258]
    rax = v3428;

    // 0x181468e1f: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v5051;

    // 0x181468e26: sub rax, rdx
    rax = v11083;

    // 0x181468e2d: add rax, rdx
    rax = v11085;

    // 0x181468e41: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3441;

    // 0x181468e48: imul rax, rcx
    rax = t296;

    // 0x181468e50: add rax, rcx
    rax = v11120;

    // 0x181468e5a: mov rax, qword ptr [rbp - 0x30]
    rax = v6236;

    // 0x181468e5e: sub rax, r13
    rax = t297;

    // 0x181468e61: imul rax, r10
    rax = v11151;

    // 0x181468e6f: imul rcx, r13
    rcx = t298;

    // 0x181468e73: sub rcx, rax
    rcx = t299;

    // 0x181468e7a: add rcx, rax
    rcx = v11159;

    // 0x181468e7d: lea rax, [rcx + r13]
    rax = t300;

    // 0x181468e81: neg rcx
    rcx = t301;

    // 0x181468e89: add rcx, rax
    rcx = v11189;

    // 0x181468e9d: mov r13, qword ptr [rbp - 0x70]
    r13 = v3650;

    // 0x181468ea4: mov rdx, qword ptr [rbp - 0x268]
    rdx = v3467;

    // 0x181468eab: sub rdx, rax
    rdx = t302;

    // 0x181468eb8: add rcx, rdx
    rcx = t303;

    // 0x181468ecc: add r8, rcx
    r8 = v11255;

    // 0x181468ecf: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4385;

    // 0x181468ed6: mov rax, qword ptr [rbp - 0x108]
    rax = v10219;

    // 0x181468ee8: mov rdi, rax
    rdi = v11283;

    // 0x181468eeb: add rdx, rcx
    rdx = v11279;

    // 0x181468eee: mov rsi, qword ptr [rbp - 0x270]
    rsi = v3519;

    // 0x181468ef5: mov r11, qword ptr [rbp - 0x278]
    r11 = v3480;

    // 0x181468efc: sub r11, rsi
    r11 = t304;

    // 0x181468f03: add r11, rsi
    r11 = v11298;

    // 0x181468f06: mov rcx, rax
    rcx = v11283;

    // 0x181468f09: mov r12, qword ptr [rbp - 0x230]
    r12 = v4347;

    // 0x181468f10: add rcx, r12
    rcx = v11324;

    // 0x181468f13: mov r9, rdx
    r9 = v11290;

    // 0x181468f16: mov rax, qword ptr [rbp - 0x228]
    rax = v4381;

    // 0x181468f20: movq r14, xmm0
    r14 = t305;

    // 0x181468f25: sub r14, r12
    r14 = v11346;

    // 0x181468f28: pshufd xmm0, xmm0, 0xee
    zmm0 = t306;

    // 0x181468f2d: movq r12, xmm0
    r12 = t307;

    // 0x181468f32: sbb r12, rax
    r12 = t308;

    // 0x181468f3c: sub r14, rdi
    r14 = v11348;

    // 0x181468f3f: sbb r12, rdx
    r12 = t309;

    // 0x181468f49: mov r11, qword ptr [rbp - 0x100]
    r11 = v10325;

    // 0x181468f58: add r14, rcx
    r14 = v11326;

    // 0x181468f79: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6236;

    // 0x181468f80: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2823;

    // 0x181468f87: sub rcx, rdi
    rcx = v11464;

    // 0x181468f8a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7000;

    // 0x181468f8e: add rcx, rdx
    rcx = v11476;

    // 0x181468f91: sub rax, rdx
    rax = v11466;

    // 0x181468fa9: add rdx, rcx
    rdx = v11486;

    // 0x181468fac: imul rdx, r10
    rdx = v10799;

    // 0x181468fba: mov rcx, rdi
    rcx = v11474;

    // 0x181468fc4: mov r9, qword ptr [rbp - 0x38]
    r9 = v8990;

    // 0x181468fcc: add rax, rdx
    rax = v11524;

    // 0x181468fcf: add rcx, rax
    rcx = v11550;

    // 0x181468fda: add rax, rcx
    rax = v11558;

    // 0x181468fe4: mov rcx, qword ptr [rbp - 0x208]
    rcx = v5947;

    // 0x181468feb: sub rsi, rcx
    rsi = v11298;

    // 0x181468ff2: add rsi, rcx
    rsi = v11597;

    // 0x181468ff5: mov rcx, rsi
    rcx = v11611;

    // 0x181468ff8: mov rdx, qword ptr [rbp - 0x280]
    rdx = v3545;

    // 0x181468fff: mov rsi, qword ptr [rbp - 0x240]
    rsi = v4583;

    // 0x181469006: sub rdx, rsi
    rdx = v11621;

    // 0x181469009: mov r8, qword ptr [rbp - 0x288]
    r8 = v3532;

    // 0x181469010: mov rdi, qword ptr [rbp - 0x238]
    rdi = v4617;

    // 0x181469017: sbb r8, rdi
    r8 = v11633;

    // 0x18146901a: mov rax, r11
    rax = v11407;

    // 0x18146901d: or rax, qword ptr [rbp - 0x40]
    rax = v10199;

    // 0x181469021: or rax, qword ptr [rbp - 0x68]
    rax = t310;

    // 0x18146902c: add rdx, r8
    rdx = v11661;

    // 0x18146902f: add rax, rsi
    rax = v11623;

    // 0x181469058: mov r8, qword ptr [rbp - 0x128]
    r8 = v3454;

    // 0x18146905f: imul rcx, r8
    rcx = t311;

    // 0x181469063: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3558;

    // 0x18146906e: add rax, rcx
    rax = v11733;

    // 0x18146907f: imul rdx, r8
    rdx = t312;

    // 0x181469087: add rcx, rdx
    rcx = v11755;

    // 0x18146908a: mov r11, r9
    r11 = v11544;

    // 0x1814690a6: imul rdi, r8
    rdi = t313;

    // 0x1814690aa: add rdi, rsi
    rdi = v11792;

    // 0x1814690ad: sub rcx, rax
    rcx = v11763;

    // 0x1814690b0: sub rdi, rax
    rdi = v11796;

    // 0x1814690b3: mov r10, qword ptr [rbp - 0x10]
    r10 = v9436;

    // 0x1814690bb: add rdx, rcx
    rdx = v11822;

    // 0x1814690be: sub rdi, rcx
    rdi = v11812;

    // 0x1814690c1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10060;

    // 0x1814690c9: add rdi, rdx
    rdi = v11826;

    // 0x1814690d3: mov rax, qword ptr [rbp - 0xf0]
    rax = v8390;

    // 0x1814690da: mov r9, qword ptr [rbp - 0x88]
    r9 = v3837;

    // 0x1814690e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8706;

    // 0x1814690ec: sub rdx, rax
    rdx = v11875;

    // 0x1814690ef: mov rcx, rax
    rcx = v11871;

    // 0x1814690fc: add rax, rdx
    rax = t314;

    // 0x1814690ff: mov r8, qword ptr [rbp - 0x78]
    r8 = v8796;

    // 0x181469103: imul rax, r8
    rax = t315;

    // 0x181469107: add rax, rcx
    rax = v11899;

    // 0x181469114: sub rcx, rax
    rcx = t316;

    // 0x18146911b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9309;

    // 0x181469122: sub rdx, rax
    rdx = t317;

    // 0x181469125: sub rdx, rcx
    rdx = v11927;

    // 0x181469128: mov rsi, rdx
    rsi = v11935;

    // 0x181469135: add rdx, rsi
    rdx = t318;

    // 0x18146913c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9952;

    // 0x181469143: sub rsi, rax
    rsi = t319;

    // 0x181469146: sub rsi, rcx
    rsi = v11961;

    // 0x181469149: sub rsi, rdx
    rsi = v11969;

    // 0x181469156: add rdi, rsi
    rdi = t320;

    // 0x181469159: add rax, qword ptr [rbp - 0x178]
    rax = t321;

    // 0x181469160: add rax, rcx
    rax = v11995;

    // 0x181469163: add rax, rdx
    rax = v12003;

    // 0x181469170: add rcx, rax
    rcx = t322;

    // 0x181469177: add rcx, rdi
    rcx = v12021;

    // 0x181469181: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5617;

    // 0x181469188: or rsi, r9
    rsi = v11869;

    // 0x18146918b: or rsi, qword ptr [rbp - 0x48]
    rsi = v12054;

    // 0x1814691a3: imul rax, rsi
    rax = v12070;

    // 0x1814691a7: imul rsi, rdx
    rsi = v12068;

    // 0x1814691bf: imul rcx, r8
    rcx = t323;

    // 0x1814691c3: sub rax, rcx
    rax = t324;

    // 0x1814691c6: mov rdi, rax
    rdi = v12102;

    // 0x1814691c9: imul rdi, qword ptr [rbp - 0x28]
    rdi = v12110;

    // 0x1814691ce: sub rax, rdi
    rax = t325;

    // 0x1814691d1: lea r8, [rax + rdx]
    r8 = t326;

    // 0x1814691d9: sub rax, r8
    rax = v12116;

    // 0x1814691e6: add r9, rax
    r9 = t327;

    // 0x1814691ed: sub rax, r9
    rax = v12130;

    // 0x1814691f0: add rax, rdx
    rax = t328;

    // 0x1814691f7: add rcx, rsi
    rcx = t329;

    // 0x1814691fa: add rcx, rdi
    rcx = t330;

    // 0x1814691fd: add rcx, r8
    rcx = v12180;

    // 0x181469200: add rcx, r9
    rcx = v12188;

    // 0x181469203: add rcx, rax
    rcx = v12196;

    // 0x181469210: add rax, rcx
    rax = t331;

    // 0x181469213: add rax, qword ptr [rbp - 0x18]
    rax = t332;

    // 0x181469217: mov r12, r15
    r12 = v10774;

    // 0x181469221: pop rbp
    rbp = v2057;

    // 0x1803ff205: mov rsp, r12
    rsp = v12230;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10661;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10882;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10933;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11064;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11099;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11130;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11203;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11267;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11314;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v11578;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11619;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11848;

    // 0x180005711: mov rax, rcx
    rax = v12272;

    // 0x18000571e: mov rsi, rcx
    rsi = v12272;

    // 0x180005721: imul rsi, r8
    rsi = t333;

    // 0x180005725: mov r9, rsi
    r9 = v12374;

    // 0x180005728: shr r9, 0x20
    r9 = t334;

    // 0x18000572c: mov rcx, rsi
    rcx = v12374;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t335;

    // 0x180005733: shr r9, cl
    r9 = t336;

    // 0x18000573f: xor rsi, r9
    rsi = t337;

    // 0x180005742: imul rsi, r8
    rsi = t338;

    // 0x180005746: xor rsi, rax
    rsi = t339;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = t340;

    // 0x18000577f: xor r11, r10
    r11 = t341;

    // 0x1800057f6: imul r8, rsi
    r8 = t342;

    // 0x1800057fa: xor rax, r9
    rax = t343;

    // 0x1800057fd: xor rax, r8
    rax = t344;

    // 0x180005800: imul rcx, rsi
    rcx = t345;

    // 0x18000580b: sub r8, rcx
    r8 = t346;

    // 0x18000580e: mov rcx, rax
    rcx = v12470;

    // 0x180005815: pop rdi
    rdi = v12258;

    // 0x180005816: pop rsi
    rsi = v12300;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t354;
    *(uint8_t*)0x7fff001fee7e = t355;
    *(uint8_t*)0x7fff001fee7d = t356;
    *(uint8_t*)0x7fff001fee7c = t357;
    *(uint8_t*)0x7fff001fee7b = t358;
    *(uint8_t*)0x7fff001fee7a = t359;
    *(uint8_t*)0x7fff001fee79 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001feebf = t368;
    *(uint8_t*)0x7fff001feebe = t369;
    *(uint8_t*)0x7fff001feebd = t370;
    *(uint8_t*)0x7fff001feebc = t371;
    *(uint8_t*)0x7fff001feebb = t372;
    *(uint8_t*)0x7fff001feeba = t373;
    *(uint8_t*)0x7fff001feeb9 = t374;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t375;
    *(uint8_t*)0x7fff001feec6 = t376;
    *(uint8_t*)0x7fff001feec5 = t377;
    *(uint8_t*)0x7fff001feec4 = t378;
    *(uint8_t*)0x7fff001feec3 = t379;
    *(uint8_t*)0x7fff001feec2 = t380;
    *(uint8_t*)0x7fff001feec1 = t381;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t382;
    *(uint8_t*)0x7fff001feee6 = t383;
    *(uint8_t*)0x7fff001feee5 = t384;
    *(uint8_t*)0x7fff001feee4 = t385;
    *(uint8_t*)0x7fff001feee3 = t386;
    *(uint8_t*)0x7fff001feee2 = t387;
    *(uint8_t*)0x7fff001feee1 = t388;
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
    *(uint8_t*)0x7fff001feeff = t389;
    *(uint8_t*)0x7fff001feefe = t390;
    *(uint8_t*)0x7fff001feefd = t391;
    *(uint8_t*)0x7fff001feefc = t392;
    *(uint8_t*)0x7fff001feefb = t393;
    *(uint8_t*)0x7fff001feefa = t394;
    *(uint8_t*)0x7fff001feef9 = t395;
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
    *(uint8_t*)0x7fff001fef0f = t396;
    *(uint8_t*)0x7fff001fef0e = t397;
    *(uint8_t*)0x7fff001fef0d = t398;
    *(uint8_t*)0x7fff001fef0c = t399;
    *(uint8_t*)0x7fff001fef0b = t400;
    *(uint8_t*)0x7fff001fef0a = t401;
    *(uint8_t*)0x7fff001fef09 = t402;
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
    *(uint8_t*)0x7fff001fef37 = t403;
    *(uint8_t*)0x7fff001fef36 = t404;
    *(uint8_t*)0x7fff001fef35 = t405;
    *(uint8_t*)0x7fff001fef34 = t406;
    *(uint8_t*)0x7fff001fef33 = t407;
    *(uint8_t*)0x7fff001fef32 = t408;
    *(uint8_t*)0x7fff001fef31 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef7f = t417;
    *(uint8_t*)0x7fff001fef7e = t418;
    *(uint8_t*)0x7fff001fef7d = t419;
    *(uint8_t*)0x7fff001fef7c = t420;
    *(uint8_t*)0x7fff001fef7b = t421;
    *(uint8_t*)0x7fff001fef7a = t422;
    *(uint8_t*)0x7fff001fef79 = t423;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t424;
    *(uint8_t*)0x7fff001fefbe = t425;
    *(uint8_t*)0x7fff001fefbd = t426;
    *(uint8_t*)0x7fff001fefbc = t427;
    *(uint8_t*)0x7fff001fefbb = t428;
    *(uint8_t*)0x7fff001fefba = t429;
    *(uint8_t*)0x7fff001fefb9 = t430;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b8059: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18173f36d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18173f37e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181467420: push rbp
    *(uint8_t*)0x7fff001fee37 = t424;
    *(uint8_t*)0x7fff001fee36 = t425;
    *(uint8_t*)0x7fff001fee35 = t426;
    *(uint8_t*)0x7fff001fee34 = t427;
    *(uint8_t*)0x7fff001fee33 = t428;
    *(uint8_t*)0x7fff001fee32 = t429;
    *(uint8_t*)0x7fff001fee31 = t430;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814674e5: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2823;

    // 0x18146750e: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2938;

    // 0x181467524: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3047;

    // 0x18146756b: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3127;

    // 0x181467594: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfc8a983eff7fca10;

    // 0x1814675b1: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1814675e1: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t431;
    *(uint8_t*)0x7fff001febee = t432;
    *(uint8_t*)0x7fff001febed = t433;
    *(uint8_t*)0x7fff001febec = t434;
    *(uint8_t*)0x7fff001febeb = t435;
    *(uint8_t*)0x7fff001febea = t436;
    *(uint8_t*)0x7fff001febe9 = t437;
    *(uint64_t*)0x7fff001febe8 = v3267;

    // 0x1814675ec: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x27;
    *(uint8_t*)0x7fff001fecbe = 0xf9;
    *(uint8_t*)0x7fff001fecbd = 0xba;
    *(uint8_t*)0x7fff001fecbc = 0xaf;
    *(uint8_t*)0x7fff001fecbb = 0xc1;
    *(uint8_t*)0x7fff001fecba = 0x29;
    *(uint8_t*)0x7fff001fecb9 = 0xb1;
    *(uint64_t*)0x7fff001fecb8 = v3285;

    // 0x1814675f8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t438;
    *(uint8_t*)0x7fff001fedd6 = t439;
    *(uint8_t*)0x7fff001fedd5 = t440;
    *(uint8_t*)0x7fff001fedd4 = t441;
    *(uint8_t*)0x7fff001fedd3 = t442;
    *(uint8_t*)0x7fff001fedd2 = t443;
    *(uint8_t*)0x7fff001fedd1 = t444;
    *(uint64_t*)0x7fff001fedd0 = v3298;

    // 0x181467601: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3311;

    // 0x18146760d: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3324;

    // 0x181467619: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3337;

    // 0x181467625: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3350;

    // 0x181467631: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t445;
    *(uint8_t*)0x7fff001fecce = t446;
    *(uint8_t*)0x7fff001feccd = t447;
    *(uint8_t*)0x7fff001feccc = t448;
    *(uint8_t*)0x7fff001feccb = t449;
    *(uint8_t*)0x7fff001fecca = t450;
    *(uint8_t*)0x7fff001fecc9 = t451;
    *(uint64_t*)0x7fff001fecc8 = v3363;

    // 0x18146763d: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint8_t*)0x7fff001feba3 = 0x7f;
    *(uint8_t*)0x7fff001feba2 = 0xff;
    *(uint8_t*)0x7fff001feba1 = 0xb6;
    *(uint64_t*)0x7fff001feba0 = v3376;

    // 0x181467649: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v3389;

    // 0x181467658: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t459;
    *(uint8_t*)0x7fff001fecd6 = t460;
    *(uint8_t*)0x7fff001fecd5 = t461;
    *(uint8_t*)0x7fff001fecd4 = t462;
    *(uint8_t*)0x7fff001fecd3 = t463;
    *(uint8_t*)0x7fff001fecd2 = t464;
    *(uint8_t*)0x7fff001fecd1 = t465;
    *(uint64_t*)0x7fff001fecd0 = v3402;

    // 0x181467667: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3415;

    // 0x181467676: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = t466;
    *(uint8_t*)0x7fff001febde = t467;
    *(uint8_t*)0x7fff001febdd = t468;
    *(uint8_t*)0x7fff001febdc = t469;
    *(uint8_t*)0x7fff001febdb = t470;
    *(uint8_t*)0x7fff001febda = t471;
    *(uint8_t*)0x7fff001febd9 = t472;
    *(uint64_t*)0x7fff001febd8 = v3428;

    // 0x181467685: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t473;
    *(uint8_t*)0x7fff001fed96 = t474;
    *(uint8_t*)0x7fff001fed95 = t475;
    *(uint8_t*)0x7fff001fed94 = t476;
    *(uint8_t*)0x7fff001fed93 = t477;
    *(uint8_t*)0x7fff001fed92 = t478;
    *(uint8_t*)0x7fff001fed91 = t479;
    *(uint64_t*)0x7fff001fed90 = v3441;

    // 0x181467694: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t480;
    *(uint8_t*)0x7fff001fed0e = t481;
    *(uint8_t*)0x7fff001fed0d = t482;
    *(uint8_t*)0x7fff001fed0c = t483;
    *(uint8_t*)0x7fff001fed0b = t484;
    *(uint8_t*)0x7fff001fed0a = t485;
    *(uint8_t*)0x7fff001fed09 = t486;
    *(uint64_t*)0x7fff001fed08 = v3454;

    // 0x1814676a3: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t487;
    *(uint8_t*)0x7fff001febce = t488;
    *(uint8_t*)0x7fff001febcd = t489;
    *(uint8_t*)0x7fff001febcc = t490;
    *(uint8_t*)0x7fff001febcb = t491;
    *(uint8_t*)0x7fff001febca = t492;
    *(uint8_t*)0x7fff001febc9 = t493;
    *(uint64_t*)0x7fff001febc8 = v3467;

    // 0x1814676b2: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x60;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x4;
    *(uint64_t*)0x7fff001febb8 = v3480;

    // 0x1814676c1: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3493;

    // 0x1814676d0: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3506;

    // 0x1814676df: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t494;
    *(uint8_t*)0x7fff001febc6 = t495;
    *(uint8_t*)0x7fff001febc5 = t496;
    *(uint8_t*)0x7fff001febc4 = t497;
    *(uint8_t*)0x7fff001febc3 = t498;
    *(uint8_t*)0x7fff001febc2 = t499;
    *(uint8_t*)0x7fff001febc1 = t500;
    *(uint64_t*)0x7fff001febc0 = v3519;

    // 0x1814676ee: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v3532;

    // 0x1814676fd: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v3545;

    // 0x18146770c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3558;

    // 0x181467783: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3652;

    // 0x18146778b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3680;

    // 0x1814677c4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t501;
    *(uint8_t*)0x7fff001fee0e = t502;
    *(uint8_t*)0x7fff001fee0d = t503;
    *(uint8_t*)0x7fff001fee0c = t504;
    *(uint8_t*)0x7fff001fee0b = t505;
    *(uint8_t*)0x7fff001fee0a = t506;
    *(uint8_t*)0x7fff001fee09 = t507;
    *(uint64_t*)0x7fff001fee08 = v3741;

    // 0x1814677cb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t508;
    *(uint8_t*)0x7fff001fedb6 = t509;
    *(uint8_t*)0x7fff001fedb5 = t510;
    *(uint8_t*)0x7fff001fedb4 = t511;
    *(uint8_t*)0x7fff001fedb3 = t512;
    *(uint8_t*)0x7fff001fedb2 = t513;
    *(uint8_t*)0x7fff001fedb1 = t514;
    *(uint64_t*)0x7fff001fedb0 = v3754;

    // 0x18146780a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3179;

    // 0x18146781e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3880;

    // 0x181467844: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xba;
    *(uint8_t*)0x7fff001fedc6 = 0x79;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xe1;
    *(uint8_t*)0x7fff001fedc3 = 0x1a;
    *(uint8_t*)0x7fff001fedc2 = 0x49;
    *(uint8_t*)0x7fff001fedc1 = 0x77;
    *(uint64_t*)0x7fff001fedc0 = v3650;

    // 0x181467874: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3837;

    // 0x1814678b4: add eax, edi
    *(bytes<0>*)<sym> = t515;

    // 0x1814678e5: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v2673;

    // 0x181467910: cmp r12, rax
    *(bytes<0>*)<sym> = t516;

    // 0x181467913: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v4118;

    // 0x18146791a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4170;

    // 0x18146792e: cmp r14, r12
    *(bytes<0>*)<sym> = t524;

    // 0x181467931: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t525;
    *(uint8_t*)0x7fff001fedfe = t526;
    *(uint8_t*)0x7fff001fedfd = t527;
    *(uint8_t*)0x7fff001fedfc = t528;
    *(uint8_t*)0x7fff001fedfb = t529;
    *(uint8_t*)0x7fff001fedfa = t530;
    *(uint8_t*)0x7fff001fedf9 = t531;
    *(uint64_t*)0x7fff001fedf8 = v4059;

    // 0x181467938: adc r12d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x18146793b: cmp rdi, rax
    *(bytes<0>*)<sym> = t533;

    // 0x18146793e: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t534;

    // 0x181467941: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t535;
    *(uint8_t*)0x7fff001fed46 = t536;
    *(uint8_t*)0x7fff001fed45 = t537;
    *(uint8_t*)0x7fff001fed44 = t538;
    *(uint8_t*)0x7fff001fed43 = t539;
    *(uint8_t*)0x7fff001fed42 = t540;
    *(uint8_t*)0x7fff001fed41 = t541;
    *(uint64_t*)0x7fff001fed40 = v4239;

    // 0x181467948: adc eax, 0x1ffffff
    *(bytes<0>*)<sym> = t542;

    // 0x18146796e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4296;

    // 0x181467997: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4351;

    // 0x18146799e: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4347;

    // 0x1814679b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4385;

    // 0x1814679bb: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4381;

    // 0x181467a18: add r12d, 0x1ffffff
    *(bytes<0>*)<sym> = t543;

    // 0x181467a54: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4583;

    // 0x181467a60: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4596;

    // 0x181467a6f: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4617;

    // 0x181467a7b: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4630;

    // 0x181467ab1: movdqu xmmword ptr [rax + r11], xmm1
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x181467ae0: mov qword ptr [rax + r9], rdx
    *(uint8_t*)0x7fff001fece7 = t544;
    *(uint8_t*)0x7fff001fece6 = t545;
    *(uint8_t*)0x7fff001fece5 = t546;
    *(uint8_t*)0x7fff001fece4 = t547;
    *(uint8_t*)0x7fff001fece3 = t548;
    *(uint8_t*)0x7fff001fece2 = t549;
    *(uint8_t*)0x7fff001fece1 = t550;
    *(uint64_t*)0x7fff001fece0 = v4749;

    // 0x181467b0c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v4787;

    // 0x181467b21: mov qword ptr [rdi + r9], rax
    *(uint8_t*)0x7fff001fece7 = t558;
    *(uint8_t*)0x7fff001fece6 = t559;
    *(uint8_t*)0x7fff001fece5 = t560;
    *(uint8_t*)0x7fff001fece4 = t561;
    *(uint8_t*)0x7fff001fece3 = t562;
    *(uint8_t*)0x7fff001fece2 = t563;
    *(uint8_t*)0x7fff001fece1 = t564;
    *(uint64_t*)0x7fff001fece0 = v4818;

    // 0x181467b6b: mov eax, edx
    *(bytes<0>*)<sym> = t565;

    // 0x181467bab: cmp rdx, 8
    *(bytes<0>*)<sym> = t566;

    // 0x181467baf: mov esi, eax
    *(bytes<0>*)<sym> = t567;

    // 0x181467bb1: adc esi, 0
    *(bytes<0>*)<sym> = t568;

    // 0x181467bd0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x181467bd3: adc eax, 0
    *(bytes<0>*)<sym> = t570;

    // 0x181467c0d: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5051;

    // 0x181467c1f: cmp rsi, rdx
    *(bytes<0>*)<sym> = v5177;

    // 0x181467c28: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181467cab: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5364;

    // 0x181467cb8: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5382;

    // 0x181467cc9: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v5295;

    // 0x181467cf2: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5333;

    // 0x181467d08: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5486;

    // 0x181467d14: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x1;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x181467d4c: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint32_t*)0x7fff001fecfc = 0x1;

    // 0x181467d68: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181467d6f: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5617;

    // 0x181467d7a: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x181467dee: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5683;

    // 0x181467e02: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5791;

    // 0x181467e10: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5812;

    // 0x181467e22: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5715;

    // 0x181467e3f: cmp rdx, rax
    *(bytes<0>*)<sym> = v5891;

    // 0x181467e46: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181467e58: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5947;

    // 0x181467eee: cmp rax, r8
    *(bytes<0>*)<sym> = v6078;

    // 0x181467efc: cmp rcx, r8
    *(bytes<0>*)<sym> = v6117;

    // 0x181467f0e: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x181467f15: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v6184;

    // 0x181467f28: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6236;

    // 0x181467f39: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181467f43: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6280;

    // 0x181467f69: cmp rdx, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t571;

    // 0x181467f71: adc eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t572;

    // 0x181467f95: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6399;

    // 0x181467fab: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6432;

    // 0x181467fb5: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6453;

    // 0x181467fc3: cmp rsi, rax
    *(bytes<0>*)<sym> = v6453;

    // 0x181467fd8: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181467fe5: cmp rdx, rax
    *(bytes<0>*)<sym> = v6522;

    // 0x181467ffc: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x181468151: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6987;

    // 0x18146815c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7000;

    // 0x18146816d: cmp rcx, r10
    *(bytes<0>*)<sym> = v7019;

    // 0x181468186: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x3;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0x1a;
    *(uint8_t*)0x7fff001fed59 = 0xf2;
    *(uint64_t*)0x7fff001fed58 = v7067;

    // 0x1814681a8: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814681b1: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814681bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x35;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v7162;

    // 0x1814682e2: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7538;

    // 0x181468367: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18146837a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7755;

    // 0x1814683f5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7876;

    // 0x1814683fd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7895;

    // 0x181468405: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7910;

    // 0x181468410: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7925;

    // 0x18146843e: cmp r10, rsi
    *(bytes<0>*)<sym> = t573;

    // 0x18146844c: adc eax, edi
    *(bytes<0>*)<sym> = t574;

    // 0x181468463: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8013;

    // 0x181468474: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t575;

    // 0x18146847b: adc eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x18146856c: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8344;

    // 0x181468577: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v8359;

    // 0x18146859a: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8390;

    // 0x1814685c2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t577;
    *(uint8_t*)0x7fff001fed7e = t578;
    *(uint8_t*)0x7fff001fed7d = t579;
    *(uint8_t*)0x7fff001fed7c = t580;
    *(uint8_t*)0x7fff001fed7b = t581;
    *(uint8_t*)0x7fff001fed7a = t582;
    *(uint8_t*)0x7fff001fed79 = t583;
    *(uint64_t*)0x7fff001fed78 = v8439;

    // 0x1814685cd: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8457;

    // 0x18146860d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t584;
    *(uint8_t*)0x7fff001fed86 = t585;
    *(uint8_t*)0x7fff001fed85 = t586;
    *(uint8_t*)0x7fff001fed84 = t587;
    *(uint8_t*)0x7fff001fed83 = t588;
    *(uint8_t*)0x7fff001fed82 = t589;
    *(uint8_t*)0x7fff001fed81 = t590;
    *(uint64_t*)0x7fff001fed80 = v8530;

    // 0x181468618: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t591;
    *(uint8_t*)0x7fff001fee2c = t591;

    // 0x18146865d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t592;
    *(uint8_t*)0x7fff001fed8e = t593;
    *(uint8_t*)0x7fff001fed8d = t594;
    *(uint8_t*)0x7fff001fed8c = t595;
    *(uint8_t*)0x7fff001fed8b = t596;
    *(uint8_t*)0x7fff001fed8a = t597;
    *(uint8_t*)0x7fff001fed89 = t598;
    *(uint64_t*)0x7fff001fed88 = v8628;

    // 0x181468667: mov dword ptr [rbp - 0x12c], ebx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = t599;
    *(uint32_t*)0x7fff001fed04 = t600;

    // 0x18146869c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t601;
    *(uint8_t*)0x7fff001fed6e = t602;
    *(uint8_t*)0x7fff001fed6d = t603;
    *(uint8_t*)0x7fff001fed6c = t604;
    *(uint8_t*)0x7fff001fed6b = t605;
    *(uint8_t*)0x7fff001fed6a = t606;
    *(uint8_t*)0x7fff001fed69 = t607;
    *(uint64_t*)0x7fff001fed68 = v8706;

    // 0x1814686d2: movzx eax, r8b
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x1814686d6: and eax, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x1814686d8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v8796;

    // 0x1814686e6: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t618;
    *(uint8_t*)0x7fff001fec8e = t619;
    *(uint8_t*)0x7fff001fec8d = t620;
    *(uint8_t*)0x7fff001fec8c = t621;
    *(uint8_t*)0x7fff001fec8b = t622;
    *(uint8_t*)0x7fff001fec8a = t623;
    *(uint8_t*)0x7fff001fec89 = t624;
    *(uint64_t*)0x7fff001fec88 = v8814;

    // 0x18146875c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8955;

    // 0x181468764: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t625;
    *(uint8_t*)0x7fff001fec86 = t626;
    *(uint8_t*)0x7fff001fec85 = t627;
    *(uint8_t*)0x7fff001fec84 = t628;
    *(uint8_t*)0x7fff001fec83 = t629;
    *(uint8_t*)0x7fff001fec82 = t630;
    *(uint8_t*)0x7fff001fec81 = t631;
    *(uint64_t*)0x7fff001fec80 = v8973;

    // 0x181468771: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8990;

    // 0x181468782: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t632;
    *(uint8_t*)0x7fff001fec96 = t633;
    *(uint8_t*)0x7fff001fec95 = t634;
    *(uint8_t*)0x7fff001fec94 = t635;
    *(uint8_t*)0x7fff001fec93 = t636;
    *(uint8_t*)0x7fff001fec92 = t637;
    *(uint8_t*)0x7fff001fec91 = t638;
    *(uint64_t*)0x7fff001fec90 = v9010;

    // 0x181468793: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9041;

    // 0x1814687a7: cmp rdx, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x1814687ae: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t640;
    *(uint8_t*)0x7fff001fee2d = t640;

    // 0x1814687eb: cmp rdi, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x1814687f2: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t642;
    *(uint8_t*)0x7fff001fee2e = t642;

    // 0x18146882f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t643;

    // 0x181468836: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t644;
    *(uint8_t*)0x7fff001fee2f = t644;

    // 0x181468871: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v9273;

    // 0x18146888d: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t645;
    *(uint8_t*)0x7fff001fed4e = t646;
    *(uint8_t*)0x7fff001fed4d = t647;
    *(uint8_t*)0x7fff001fed4c = t648;
    *(uint8_t*)0x7fff001fed4b = t649;
    *(uint8_t*)0x7fff001fed4a = t650;
    *(uint8_t*)0x7fff001fed49 = t651;
    *(uint64_t*)0x7fff001fed48 = v9309;

    // 0x1814688f2: movzx esi, r14b
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1814688fd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9436;

    // 0x181468910: cmp rdi, rax
    *(bytes<0>*)<sym> = v9409;

    // 0x181468913: adc edx, 0
    *(bytes<0>*)<sym> = t654;

    // 0x181468921: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v9493;

    // 0x181468925: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181468929: adc edx, -1
    *(bytes<0>*)<sym> = t655;

    // 0x18146899d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x1814689df: cmp rbx, rcx
    *(bytes<0>*)<sym> = t657;

    // 0x181468a12: mov r13d, r10d
    *(bytes<0>*)<sym> = t658;

    // 0x181468a2b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x181468a39: movdqu xmm0, xmmword ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t660;

    // 0x181468a45: movdqu xmm2, xmmword ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t660;

    // 0x181468a51: movdqu xmm1, xmmword ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t660;

    // 0x181468a5d: movdqu xmmword ptr [rcx + rdi], xmm1
    *(uint8_t*)0x7fff001fece7 = v4821;
    *(uint8_t*)0x7fff001fece6 = v4822;
    *(uint8_t*)0x7fff001fece5 = v4823;
    *(uint8_t*)0x7fff001fece4 = v4824;
    *(uint8_t*)0x7fff001fece3 = v4825;
    *(uint8_t*)0x7fff001fece2 = v4826;
    *(uint8_t*)0x7fff001fece1 = v4827;
    *(uint128_t*)0x7fff001fece0 = v9856;

    // 0x181468a8f: movdqu xmmword ptr [rcx + rdi], xmm2
    *(uint8_t*)0x7fff001fece7 = v4821;
    *(uint8_t*)0x7fff001fece6 = v4822;
    *(uint8_t*)0x7fff001fece5 = v4823;
    *(uint8_t*)0x7fff001fece4 = v4824;
    *(uint8_t*)0x7fff001fece3 = v4825;
    *(uint8_t*)0x7fff001fece2 = v4826;
    *(uint8_t*)0x7fff001fece1 = v4827;
    *(uint128_t*)0x7fff001fece0 = v9851;

    // 0x181468a9e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t661;
    *(uint8_t*)0x7fff001fed56 = t662;
    *(uint8_t*)0x7fff001fed55 = t663;
    *(uint8_t*)0x7fff001fed54 = t664;
    *(uint8_t*)0x7fff001fed53 = t665;
    *(uint8_t*)0x7fff001fed52 = t666;
    *(uint8_t*)0x7fff001fed51 = t667;
    *(uint64_t*)0x7fff001fed50 = v9952;

    // 0x181468af8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10060;

    // 0x181468b03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t668;
    *(uint8_t*)0x7fff001fee1e = t669;
    *(uint8_t*)0x7fff001fee1d = t670;
    *(uint8_t*)0x7fff001fee1c = t671;
    *(uint8_t*)0x7fff001fee1b = t672;
    *(uint8_t*)0x7fff001fee1a = t673;
    *(uint8_t*)0x7fff001fee19 = t674;
    *(uint64_t*)0x7fff001fee18 = v10082;

    // 0x181468b29: mov eax, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = t600;

    // 0x181468b32: movzx eax, al
    *(bytes<0>*)<sym> = t675;
    *(bytes<0>*)<sym> = t676;

    // 0x181468b39: and edi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x181468b57: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10169;

    // 0x181468b65: or r14d, r12d
    *(bytes<0>*)<sym> = t678;

    // 0x181468b68: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t679;
    *(uint8_t*)0x7fff001fedf6 = t680;
    *(uint8_t*)0x7fff001fedf5 = t681;
    *(uint8_t*)0x7fff001fedf4 = t682;
    *(uint8_t*)0x7fff001fedf3 = t683;
    *(uint8_t*)0x7fff001fedf2 = t684;
    *(uint8_t*)0x7fff001fedf1 = t685;
    *(uint64_t*)0x7fff001fedf0 = v10199;

    // 0x181468b72: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t686;
    *(uint8_t*)0x7fff001fed2e = t687;
    *(uint8_t*)0x7fff001fed2d = t688;
    *(uint8_t*)0x7fff001fed2c = t689;
    *(uint8_t*)0x7fff001fed2b = t690;
    *(uint8_t*)0x7fff001fed2a = t691;
    *(uint8_t*)0x7fff001fed29 = t692;
    *(uint64_t*)0x7fff001fed28 = v10219;

    // 0x181468b98: movzx ecx, cl
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x181468ba5: and r10d, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x181468bb6: pshufd xmm2, xmm2, 0xee
    *(bytes<0>*)<sym> = t696;

    // 0x181468bd1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10325;

    // 0x181468be9: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = v4821;
    *(uint8_t*)0x7fff001fece6 = v4822;
    *(uint8_t*)0x7fff001fece5 = v4823;
    *(uint8_t*)0x7fff001fece4 = v4824;
    *(uint8_t*)0x7fff001fece3 = v4825;
    *(uint8_t*)0x7fff001fece2 = v4826;
    *(uint8_t*)0x7fff001fece1 = v4827;
    *(uint128_t*)0x7fff001fece0 = v9846;

    // 0x181468bee: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t697;

    // 0x181468c50: or eax, r12d
    *(bytes<0>*)<sym> = t698;

    // 0x181468c61: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10522;

    // 0x181468ceb: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t699;
    *(uint8_t*)0x7fff001fee46 = t700;
    *(uint8_t*)0x7fff001fee45 = t701;
    *(uint8_t*)0x7fff001fee44 = t702;
    *(uint8_t*)0x7fff001fee43 = t703;
    *(uint8_t*)0x7fff001fee42 = t704;
    *(uint8_t*)0x7fff001fee41 = t705;
    *(uint64_t*)0x7fff001fee40 = v10706;

    // 0x181468cee: mov qword ptr [r11 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v10390;

    // 0x181468cf2: mov qword ptr [r11 + 0x20], r14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v10398;

    // 0x181468cf6: mov qword ptr [r11 + 0x28], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10464;

    // 0x181468cfa: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10472;

    // 0x181468cfe: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x1;
    *(uint8_t*)0x7fff001fee7e = 0xaf;
    *(uint8_t*)0x7fff001fee7d = 0x28;
    *(uint8_t*)0x7fff001fee7c = 0x6b;
    *(uint8_t*)0x7fff001fee7b = 0xca;
    *(uint8_t*)0x7fff001fee7a = 0x1a;
    *(uint8_t*)0x7fff001fee79 = 0xf2;
    *(uint64_t*)0x7fff001fee78 = v10661;

    // 0x181468d4b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10852;

    // 0x181468d59: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t706;
    *(uint8_t*)0x7fff001feebe = t707;
    *(uint8_t*)0x7fff001feebd = t708;
    *(uint8_t*)0x7fff001feebc = t709;
    *(uint8_t*)0x7fff001feebb = t710;
    *(uint8_t*)0x7fff001feeba = t711;
    *(uint8_t*)0x7fff001feeb9 = t712;
    *(uint64_t*)0x7fff001feeb8 = v10882;

    // 0x181468d7e: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10933;

    // 0x181468e11: mov qword ptr [r15 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11064;

    // 0x181468e30: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11099;

    // 0x181468e53: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t713;
    *(uint8_t*)0x7fff001feefe = t714;
    *(uint8_t*)0x7fff001feefd = t715;
    *(uint8_t*)0x7fff001feefc = t716;
    *(uint8_t*)0x7fff001feefb = t717;
    *(uint8_t*)0x7fff001feefa = t718;
    *(uint8_t*)0x7fff001feef9 = t719;
    *(uint64_t*)0x7fff001feef8 = v11130;

    // 0x181468e8c: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t720;
    *(uint8_t*)0x7fff001fef0e = t721;
    *(uint8_t*)0x7fff001fef0d = t722;
    *(uint8_t*)0x7fff001fef0c = t723;
    *(uint8_t*)0x7fff001fef0b = t724;
    *(uint8_t*)0x7fff001fef0a = t725;
    *(uint8_t*)0x7fff001fef09 = t726;
    *(uint64_t*)0x7fff001fef08 = v11203;

    // 0x181468f28: pshufd xmm0, xmm0, 0xee
    *(bytes<0>*)<sym> = t727;

    // 0x181468f35: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x5a;
    *(uint8_t*)0x7fff001fef36 = 0xf5;
    *(uint8_t*)0x7fff001fef35 = 0x2e;
    *(uint8_t*)0x7fff001fef34 = 0xb6;
    *(uint8_t*)0x7fff001fef33 = 0x92;
    *(uint8_t*)0x7fff001fef32 = 0x14;
    *(uint8_t*)0x7fff001fef31 = 0x76;
    *(uint64_t*)0x7fff001fef30 = v11267;

    // 0x181468f42: mov qword ptr [r15 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t728;
    *(uint8_t*)0x7fff001fef3e = t729;
    *(uint8_t*)0x7fff001fef3d = t730;
    *(uint8_t*)0x7fff001fef3c = t731;
    *(uint8_t*)0x7fff001fef3b = t732;
    *(uint8_t*)0x7fff001fef3a = t733;
    *(uint8_t*)0x7fff001fef39 = t734;
    *(uint64_t*)0x7fff001fef38 = v11314;

    // 0x181468f5e: mov qword ptr [r15 + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11417;

    // 0x181468f65: mov qword ptr [r15 + 0x148], r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11425;

    // 0x181468fdd: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11578;

    // 0x181469035: mov qword ptr [r15 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11619;

    // 0x18146903c: mov qword ptr [r15 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11686;

    // 0x181469043: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11678;

    // 0x1814690cc: mov qword ptr [r15 + 0x190], rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11848;

    // 0x18146917a: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t735;
    *(uint8_t*)0x7fff001fefde = t736;
    *(uint8_t*)0x7fff001fefdd = t737;
    *(uint8_t*)0x7fff001fefdc = t738;
    *(uint8_t*)0x7fff001fefdb = t739;
    *(uint8_t*)0x7fff001fefda = t740;
    *(uint8_t*)0x7fff001fefd9 = t741;
    *(uint64_t*)0x7fff001fefd8 = v12033;

    // 0x1803ff208: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff20d;

    // 0x1803ff215: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ff21a;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t742;
    *(uint8_t*)0x7fff001feff6 = t743;
    *(uint8_t*)0x7fff001feff5 = t744;
    *(uint8_t*)0x7fff001feff4 = t745;
    *(uint8_t*)0x7fff001feff3 = t746;
    *(uint8_t*)0x7fff001feff2 = t747;
    *(uint8_t*)0x7fff001feff1 = t748;
    *(uint64_t*)0x7fff001feff0 = v12300;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t749;
    *(uint8_t*)0x7fff001fefee = t750;
    *(uint8_t*)0x7fff001fefed = t751;
    *(uint8_t*)0x7fff001fefec = t752;
    *(uint8_t*)0x7fff001fefeb = t753;
    *(uint8_t*)0x7fff001fefea = t754;
    *(uint8_t*)0x7fff001fefe9 = t755;
    *(uint64_t*)0x7fff001fefe8 = v12258;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v12274;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t756;

    // 0xf4c27a2d45ddb7c2: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t757;
    *(uint8_t*)0xf1d7e3aa407796e7 = t757;

    // 0xf4c27a2d45ddb7c4: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t758;
    *(uint8_t*)0xf1d7e3aa407796e7 = t758;

    // 0xf4c27a2d45ddb7c6: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t759;
    *(uint8_t*)0xf1d7e3aa407796e7 = t759;

    // 0xf4c27a2d45ddb7c8: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t760;
    *(uint8_t*)0xf1d7e3aa407796e7 = t760;

    // 0xf4c27a2d45ddb7ca: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t761;
    *(uint8_t*)0xf1d7e3aa407796e7 = t761;

    // 0xf4c27a2d45ddb7cc: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t762;
    *(uint8_t*)0xf1d7e3aa407796e7 = t762;

    // 0xf4c27a2d45ddb7ce: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t763;
    *(uint8_t*)0xf1d7e3aa407796e7 = t763;

    // 0xf4c27a2d45ddb7d0: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t764;
    *(uint8_t*)0xf1d7e3aa407796e7 = t764;

    // 0xf4c27a2d45ddb7d2: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t765;
    *(uint8_t*)0xf1d7e3aa407796e7 = t765;

    // 0xf4c27a2d45ddb7d4: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t766;
    *(uint8_t*)0xf1d7e3aa407796e7 = t766;

    // 0xf4c27a2d45ddb7d6: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t767;
    *(uint8_t*)0xf1d7e3aa407796e7 = t767;

    // 0xf4c27a2d45ddb7d8: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t768;
    *(uint8_t*)0xf1d7e3aa407796e7 = t768;

    // 0xf4c27a2d45ddb7da: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t769;
    *(uint8_t*)0xf1d7e3aa407796e7 = t769;

    // 0xf4c27a2d45ddb7dc: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t770;
    *(uint8_t*)0xf1d7e3aa407796e7 = t770;

    // 0xf4c27a2d45ddb7de: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t771;
    *(uint8_t*)0xf1d7e3aa407796e7 = t771;

    // 0xf4c27a2d45ddb7e0: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t772;
    *(uint8_t*)0xf1d7e3aa407796e7 = t772;

    // 0xf4c27a2d45ddb7e2: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t773;
    *(uint8_t*)0xf1d7e3aa407796e7 = t773;

    // 0xf4c27a2d45ddb7e4: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t774;
    *(uint8_t*)0xf1d7e3aa407796e7 = t774;

    // 0xf4c27a2d45ddb7e6: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t775;
    *(uint8_t*)0xf1d7e3aa407796e7 = t775;

    // 0xf4c27a2d45ddb7e8: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t776;
    *(uint8_t*)0xf1d7e3aa407796e7 = t776;

    // 0xf4c27a2d45ddb7ea: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t777;
    *(uint8_t*)0xf1d7e3aa407796e7 = t777;

    // 0xf4c27a2d45ddb7ec: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t778;
    *(uint8_t*)0xf1d7e3aa407796e7 = t778;

    // 0xf4c27a2d45ddb7ee: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t779;
    *(uint8_t*)0xf1d7e3aa407796e7 = t779;

    // 0xf4c27a2d45ddb7f0: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t780;
    *(uint8_t*)0xf1d7e3aa407796e7 = t780;

    // 0xf4c27a2d45ddb7f2: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t781;
    *(uint8_t*)0xf1d7e3aa407796e7 = t781;

    // 0xf4c27a2d45ddb7f4: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t782;
    *(uint8_t*)0xf1d7e3aa407796e7 = t782;

    // 0xf4c27a2d45ddb7f6: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t783;
    *(uint8_t*)0xf1d7e3aa407796e7 = t783;

    // 0xf4c27a2d45ddb7f8: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t784;
    *(uint8_t*)0xf1d7e3aa407796e7 = t784;

    // 0xf4c27a2d45ddb7fa: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t785;
    *(uint8_t*)0xf1d7e3aa407796e7 = t785;

    // 0xf4c27a2d45ddb7fc: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t786;
    *(uint8_t*)0xf1d7e3aa407796e7 = t786;

    // 0xf4c27a2d45ddb7fe: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t787;
    *(uint8_t*)0xf1d7e3aa407796e7 = t787;

    // 0xf4c27a2d45ddb800: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t788;
    *(uint8_t*)0xf1d7e3aa407796e7 = t788;

    // 0xf4c27a2d45ddb802: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t789;
    *(uint8_t*)0xf1d7e3aa407796e7 = t789;

    // 0xf4c27a2d45ddb804: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t790;
    *(uint8_t*)0xf1d7e3aa407796e7 = t790;

    // 0xf4c27a2d45ddb806: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t791;
    *(uint8_t*)0xf1d7e3aa407796e7 = t791;

    // 0xf4c27a2d45ddb808: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t792;
    *(uint8_t*)0xf1d7e3aa407796e7 = t792;

    // 0xf4c27a2d45ddb80a: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t793;
    *(uint8_t*)0xf1d7e3aa407796e7 = t793;

    // 0xf4c27a2d45ddb80c: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t794;
    *(uint8_t*)0xf1d7e3aa407796e7 = t794;

    // 0xf4c27a2d45ddb80e: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t795;
    *(uint8_t*)0xf1d7e3aa407796e7 = t795;

    // 0xf4c27a2d45ddb810: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t796;
    *(uint8_t*)0xf1d7e3aa407796e7 = t796;

    // 0xf4c27a2d45ddb812: add byte ptr [rax], al
    *(uint8_t*)0xf1d7e3aa407796e7 = t797;
    *(uint8_t*)0xf1d7e3aa407796e7 = t797;
```

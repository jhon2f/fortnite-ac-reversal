# Devirtualized pseudocode — chain driver_14040b96c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b96c` |
| seed | `0x2efef5771b43147e` |
| insns_emulated | `4000` |
| expected_insns | `4510` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f480` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1534 |
| raw mem_writes | 8014 |
| stmts after lifting | 5572 |
| constant-only writes before fold | 3921 |
| constant-only writes after fold  | 3921 |
| byte-stores coalesced | 425 |
| stmts killed by DCE | 2971 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.85 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f482
```

## CSE common sub-expressions

```
    t1 = (v3305 * v3290)
    t2 = (v3307 + v2058)
    t3 = zext<?>(v3412)
    t4 = concat(0x0, 0x0, 0x0, 0x0, v4254, v4255, v4256, v4257)
    t5 = (v6557 ^ v6553)
    t6 = (v6559 * v6553)
    t7 = (v6570 >> 0x3c)
    t8 = (v6579 >> 0x20)
    t9 = (v6581 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
   t10 = (v6588 ^ v6566)
   t11 = (v6605 * v6553)
   t12 = (v6618 ^ v6616)
   t13 = (v6620 * v6616)
   t14 = (v6631 >> 0x3c)
   t15 = (v6640 >> 0x20)
   t16 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
   t17 = (v6649 ^ v6627)
   t18 = (v6656 * v6616)
   t19 = (v6612 ^ v6663)
   t20 = concat(0x0, ((v6715 == 1) ? 0x1 : 0x0))
   t21 = (v6728 ^ v6726)
   t22 = (v6730 * v6726)
   t23 = (v6741 >> 0x3c)
   t24 = (v6750 >> 0x20)
   t25 = (v6752 >> (zext<64>(extract<7:0>(v6743)) & 0x3f))
   t26 = (v6759 ^ v6737)
   t27 = (v6783 * v6726)
   t28 = (v6790 ^ v6663)
   t29 = concat(0x0, ((v6816 == 1) ? 0x1 : 0x0))
   t30 = (v6833 ^ v6831)
   t31 = (v6835 * v6831)
   t32 = (v6846 >> 0x3c)
   t33 = (v6855 >> 0x20)
   t34 = (v6857 >> (zext<64>(extract<7:0>(v6848)) & 0x3f))
   t35 = (v6864 ^ v6842)
   t36 = (v6903 * v6831)
   t37 = zext<?>(v6914)
   t38 = concat(extract<63:8>(v6915), (((v6715 == 1) ? 0x1 : 0x0) & ((v6816 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v6915), 0x0)
   t40 = (v6910 ^ v6663)
   t41 = zext<?>(v6959)
   t42 = concat(0x0, ((v6953 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v6975)
   t44 = (v6987 ^ v6985)
   t45 = (v6989 * v6985)
   t46 = (v7000 >> 0x3c)
   t47 = (v7009 >> 0x20)
   t48 = (v7013 >> (zext<64>(extract<7:0>(v7002)) & 0x3f))
   t49 = zext<?>(v7029)
   t50 = (v7020 ^ v7011)
   t51 = (v7043 * v6985)
   t52 = (v7050 ^ v6663)
   t53 = (v7072 - v6422)
   t54 = (v7098 + v7090)
   t55 = (v7207 * v7209)
   t56 = (v7217 * v7215)
   t57 = (v7223 * v7209)
   t58 = (v7234 * v7209)
   t59 = (v7199 + v7219)
   t60 = (v7211 + v7250)
   t61 = (v7230 - v7250)
   t62 = (v7236 - v7278)
   t63 = (v7219 - v7278)
   t64 = (v7294 + v7304)
   t65 = (v7341 + v7333)
   t66 = (v7422 * v7424)
   t67 = (v7424 + v7430)
   t68 = (v7432 + v7414)
   t69 = concat(extract<63:8>(v6663), 0x0)
   t70 = (v7426 + v7498)
   t71 = (v7518 + v7030)
   t72 = (v7690 * v7692)
   t73 = (v7718 * v7720)
   t74 = (v7722 + v7694)
   t75 = (v7714 * v7688)
   t76 = (v7738 * v7720)
   t77 = (v7744 + v7734)
   t78 = (v7740 + v7734)
   t79 = concat(extract<63:8>(v8351), 0x0)
   t80 = zext<?>(v8613)
   t81 = zext<?>(v8623)
   t82 = (v8783 * v8785)
   t83 = (v8785 - v8791)
   t84 = (v8787 - v8807)
   t85 = (v8853 - v8829)
   t86 = (v9077 + v9075)
   t87 = zext<?>(v10161)
   t88 = zext<?>(v10314)
   t89 = zext<?>(v10467)
   t90 = zext<?>(v10696)
   t91 = zext<?>(v10735)
   t92 = zext<?>(v10812)
   t93 = zext<?>(v10927)
   t94 = zext<?>(v10966)
   t95 = zext<?>(v11005)
   t96 = (v11360 ^ v11346)
   t97 = zext<?>(v12465)
   t98 = zext<?>(v12846)
   t99 = zext<?>(v12885)
  t100 = zext<?>(v13076)
  t101 = zext<?>(v13153)
  t102 = (v13463 ^ v13311)
  t103 = (v13529 ^ v13311)
  t104 = (v13568 ^ v13311)
  t105 = (v13792 * v13790)
  t106 = (v13798 >> 0x20)
  t107 = (v13807 >> 0x3c)
  t108 = (v13800 >> (zext<64>(extract<7:0>(v13809)) & 0x3f))
  t109 = (v13816 ^ v13794)
  t110 = (v13823 * v13790)
  t111 = (v13830 ^ v13788)
  t112 = (v13841 * v13834)
  t113 = (v13847 ^ v13788)
  t114 = (v13849 ^ v13843)
  t115 = (v13863 * v13834)
  t116 = (v13869 ^ v13865)
  t117 = (v13878 * v13834)
  t118 = (v13884 - v13880)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v3290)
  t204 = extract<55:48>(v3290)
  t205 = extract<47:40>(v3290)
  t206 = extract<39:32>(v3290)
  t207 = extract<31:24>(v3290)
  t208 = extract<23:16>(v3290)
  t209 = extract<15:8>(v3290)
  t210 = extract<63:56>(v3311)
  t211 = extract<55:48>(v3311)
  t212 = extract<47:40>(v3311)
  t213 = extract<39:32>(v3311)
  t214 = extract<31:24>(v3311)
  t215 = extract<23:16>(v3311)
  t216 = extract<15:8>(v3311)
  t217 = extract<63:56>(v3358)
  t218 = extract<55:48>(v3358)
  t219 = extract<47:40>(v3358)
  t220 = extract<39:32>(v3358)
  t221 = extract<31:24>(v3358)
  t222 = extract<23:16>(v3358)
  t223 = extract<15:8>(v3358)
  t224 = extract<63:56>(v3371)
  t225 = extract<55:48>(v3371)
  t226 = extract<47:40>(v3371)
  t227 = extract<39:32>(v3371)
  t228 = extract<31:24>(v3371)
  t229 = extract<23:16>(v3371)
  t230 = extract<15:8>(v3371)
  t231 = extract<63:56>(v3386)
  t232 = extract<55:48>(v3386)
  t233 = extract<47:40>(v3386)
  t234 = extract<39:32>(v3386)
  t235 = extract<31:24>(v3386)
  t236 = extract<23:16>(v3386)
  t237 = extract<15:8>(v3386)
  t238 = extract<63:56>(v3399)
  t239 = extract<55:48>(v3399)
  t240 = extract<47:40>(v3399)
  t241 = extract<39:32>(v3399)
  t242 = extract<31:24>(v3399)
  t243 = extract<23:16>(v3399)
  t244 = extract<15:8>(v3399)
  t245 = extract<31:0>(v2403)
  t246 = extract<63:56>(v3422)
  t247 = extract<55:48>(v3422)
  t248 = extract<47:40>(v3422)
  t249 = extract<39:32>(v3422)
  t250 = extract<31:24>(v3422)
  t251 = extract<23:16>(v3422)
  t252 = extract<15:8>(v3422)
  t253 = extract<63:56>(v3461)
  t254 = extract<55:48>(v3461)
  t255 = extract<47:40>(v3461)
  t256 = extract<39:32>(v3461)
  t257 = extract<31:24>(v3461)
  t258 = extract<23:16>(v3461)
  t259 = extract<15:8>(v3461)
  t260 = extract<7:0>(v2403)
  t261 = extract<31:0>(v4384)
  t262 = (v6693 - v6700)
  t263 = ((v6715 == 1) ? 0x1 : 0x0)
  t264 = extract<31:0>(v6717)
  t265 = (v6794 - v6801)
  t266 = extract<63:56>(v6555)
  t267 = extract<55:48>(v6555)
  t268 = extract<47:40>(v6555)
  t269 = extract<39:32>(v6555)
  t270 = extract<31:24>(v6555)
  t271 = extract<23:16>(v6555)
  t272 = extract<15:8>(v6555)
  t273 = (v6931 - v6938)
  t274 = extract<63:56>(v6960)
  t275 = extract<55:48>(v6960)
  t276 = extract<47:40>(v6960)
  t277 = extract<39:32>(v6960)
  t278 = extract<31:0>(v6973)
  t279 = extract<63:56>(v7030)
  t280 = extract<55:48>(v7030)
  t281 = extract<47:40>(v7030)
  t282 = extract<39:32>(v7030)
  t283 = extract<63:56>(v7054)
  t284 = extract<55:48>(v7054)
  t285 = extract<47:40>(v7054)
  t286 = extract<39:32>(v7054)
  t287 = extract<31:24>(v7054)
  t288 = extract<23:16>(v7054)
  t289 = extract<15:8>(v7054)
  t290 = extract<63:56>(v7788)
  t291 = extract<55:48>(v7788)
  t292 = extract<47:40>(v7788)
  t293 = extract<39:32>(v7788)
  t294 = extract<31:24>(v7788)
  t295 = extract<23:16>(v7788)
  t296 = extract<15:8>(v7788)
  t297 = extract<63:56>(v7404)
  t298 = extract<55:48>(v7404)
  t299 = extract<47:40>(v7404)
  t300 = extract<39:32>(v7404)
  t301 = extract<31:24>(v7404)
  t302 = extract<23:16>(v7404)
  t303 = extract<15:8>(v7404)
  t304 = extract<63:56>(v8351)
  t305 = extract<55:48>(v8351)
  t306 = extract<47:40>(v8351)
  t307 = extract<39:32>(v8351)
  t308 = extract<31:24>(v8351)
  t309 = extract<23:16>(v8351)
  t310 = extract<15:8>(v8351)
  t311 = extract<63:56>(v8543)
  t312 = extract<55:48>(v8543)
  t313 = extract<47:40>(v8543)
  t314 = extract<39:32>(v8543)
  t315 = extract<31:24>(v8543)
  t316 = extract<23:16>(v8543)
  t317 = extract<15:8>(v8543)
  t318 = (extract<31:0>(v8611) & extract<31:0>(v6973))
  t319 = extract<63:56>(v8889)
  t320 = extract<55:48>(v8889)
  t321 = extract<47:40>(v8889)
  t322 = extract<39:32>(v8889)
  t323 = extract<31:24>(v8889)
  t324 = extract<23:16>(v8889)
  t325 = extract<15:8>(v8889)
  t326 = extract<63:56>(v9381)
  t327 = extract<55:48>(v9381)
  t328 = extract<47:40>(v9381)
  t329 = extract<39:32>(v9381)
  t330 = extract<31:24>(v9381)
  t331 = extract<23:16>(v9381)
  t332 = extract<15:8>(v9381)
  t333 = extract<63:56>(v9393)
  t334 = extract<55:48>(v9393)
  t335 = extract<47:40>(v9393)
  t336 = extract<39:32>(v9393)
  t337 = extract<31:24>(v9393)
  t338 = extract<23:16>(v9393)
  t339 = extract<15:8>(v9393)
  t340 = extract<63:56>(v9401)
  t341 = extract<55:48>(v9401)
  t342 = extract<47:40>(v9401)
  t343 = extract<39:32>(v9401)
  t344 = extract<31:24>(v9401)
  t345 = extract<23:16>(v9401)
  t346 = extract<15:8>(v9401)
  t347 = extract<63:56>(v9431)
  t348 = extract<55:48>(v9431)
  t349 = extract<47:40>(v9431)
  t350 = extract<39:32>(v9431)
  t351 = extract<31:24>(v9431)
  t352 = extract<23:16>(v9431)
  t353 = extract<15:8>(v9431)
  t354 = extract<63:56>(v9411)
  t355 = extract<55:48>(v9411)
  t356 = extract<47:40>(v9411)
  t357 = extract<39:32>(v9411)
  t358 = extract<31:24>(v9411)
  t359 = extract<23:16>(v9411)
  t360 = extract<15:8>(v9411)
  t361 = extract<63:56>(v9415)
  t362 = extract<55:48>(v9415)
  t363 = extract<47:40>(v9415)
  t364 = extract<39:32>(v9415)
  t365 = extract<31:24>(v9415)
  t366 = extract<23:16>(v9415)
  t367 = extract<15:8>(v9415)
  t368 = extract<63:56>(v9417)
  t369 = extract<55:48>(v9417)
  t370 = extract<47:40>(v9417)
  t371 = extract<39:32>(v9417)
  t372 = extract<31:24>(v9417)
  t373 = extract<23:16>(v9417)
  t374 = extract<15:8>(v9417)
  t375 = extract<63:56>(v9423)
  t376 = extract<55:48>(v9423)
  t377 = extract<47:40>(v9423)
  t378 = extract<39:32>(v9423)
  t379 = extract<31:24>(v9423)
  t380 = extract<23:16>(v9423)
  t381 = extract<15:8>(v9423)
  t382 = extract<63:56>(v9803)
  t383 = extract<55:48>(v9803)
  t384 = extract<47:40>(v9803)
  t385 = extract<39:32>(v9803)
  t386 = extract<31:24>(v9803)
  t387 = extract<23:16>(v9803)
  t388 = extract<15:8>(v9803)
  t389 = extract<63:56>(v9433)
  t390 = extract<55:48>(v9433)
  t391 = extract<47:40>(v9433)
  t392 = extract<39:32>(v9433)
  t393 = extract<31:24>(v9433)
  t394 = extract<23:16>(v9433)
  t395 = extract<15:8>(v9433)
  t396 = extract<63:56>(v9437)
  t397 = extract<55:48>(v9437)
  t398 = extract<47:40>(v9437)
  t399 = extract<39:32>(v9437)
  t400 = extract<31:24>(v9437)
  t401 = extract<23:16>(v9437)
  t402 = extract<15:8>(v9437)
  t403 = concat(v9494, v9495, v9496, v9497, v9498, v9499, v9500, v9501, v9475, v9476, v9477, v9478, v9479, v9480, v9481, v9482)
  t404 = concat(v9565, v9566, v9567, v9568, v9569, v9570, v9571, v9572, v9554, v9555, v9556, v9557, v9558, v9559, v9560, v9561)
  t405 = concat(v9671, v9672, v9673, v9674, v9675, v9676, v9677, v9678, v9633, v9634, v9635, v9636, v9637, v9638, v9639, v9640)
  t406 = concat(v9861, v9862, v9863, v9864, v9865, v9866, v9867, v9868, v9850, v9851, v9852, v9853, v9854, v9855, v9856, v9857)
  t407 = concat(v9883, v9884, v9885, v9886, v9887, v9888, v9889, v9890, v9872, v9873, v9874, v9875, v9876, v9877, v9878, v9879)
  t408 = concat(v9924, v9925, v9926, v9927, v9928, v9929, v9930, v9931, v9905, v9906, v9907, v9908, v9909, v9910, v9911, v9912)
  t409 = concat(v9984, v9985, v9986, v9987, v9988, v9989, v9990, v9991, v9965, v9966, v9967, v9968, v9969, v9970, v9971, v9972)
  t410 = concat(v10014, v10015, v10016, v10017, v10018, v10019, v10020, v10021, v9995, v9996, v9997, v9998, v9999, v10000, v10001, v10002)
  t411 = concat(v10025, v10026, v10027, v10028, v10029, v10030, v10031, v10032, v10006, v10007, v10008, v10009, v10010, v10011, v10012, v10013)
  t412 = extract<63:56>(v11149)
  t413 = extract<55:48>(v11149)
  t414 = extract<47:40>(v11149)
  t415 = extract<39:32>(v11149)
  t416 = extract<31:24>(v11149)
  t417 = extract<23:16>(v11149)
  t418 = extract<15:8>(v11149)
  t419 = extract<63:56>(v11141)
  t420 = extract<55:48>(v11141)
  t421 = extract<47:40>(v11141)
  t422 = extract<39:32>(v11141)
  t423 = extract<31:24>(v11141)
  t424 = extract<23:16>(v11141)
  t425 = extract<15:8>(v11141)
  t426 = extract<63:56>(v11143)
  t427 = extract<55:48>(v11143)
  t428 = extract<47:40>(v11143)
  t429 = extract<39:32>(v11143)
  t430 = extract<31:24>(v11143)
  t431 = extract<23:16>(v11143)
  t432 = extract<15:8>(v11143)
  t433 = extract<63:56>(v11153)
  t434 = extract<55:48>(v11153)
  t435 = extract<47:40>(v11153)
  t436 = extract<39:32>(v11153)
  t437 = extract<31:24>(v11153)
  t438 = extract<23:16>(v11153)
  t439 = extract<15:8>(v11153)
  t440 = extract<63:56>(v11151)
  t441 = extract<55:48>(v11151)
  t442 = extract<47:40>(v11151)
  t443 = extract<39:32>(v11151)
  t444 = extract<31:24>(v11151)
  t445 = extract<23:16>(v11151)
  t446 = extract<15:8>(v11151)
  t447 = extract<63:56>(v11139)
  t448 = extract<55:48>(v11139)
  t449 = extract<47:40>(v11139)
  t450 = extract<39:32>(v11139)
  t451 = extract<31:24>(v11139)
  t452 = extract<23:16>(v11139)
  t453 = extract<15:8>(v11139)
  t454 = extract<63:56>(v11409)
  t455 = extract<55:48>(v11409)
  t456 = extract<47:40>(v11409)
  t457 = extract<39:32>(v11409)
  t458 = extract<31:24>(v11409)
  t459 = extract<23:16>(v11409)
  t460 = extract<15:8>(v11409)
  t461 = extract<63:56>(v11492)
  t462 = extract<55:48>(v11492)
  t463 = extract<47:40>(v11492)
  t464 = extract<39:32>(v11492)
  t465 = extract<31:24>(v11492)
  t466 = extract<23:16>(v11492)
  t467 = extract<15:8>(v11492)
  t468 = extract<63:56>(v11545)
  t469 = extract<55:48>(v11545)
  t470 = extract<47:40>(v11545)
  t471 = extract<39:32>(v11545)
  t472 = extract<31:24>(v11545)
  t473 = extract<23:16>(v11545)
  t474 = extract<15:8>(v11545)
  t475 = extract<63:56>(v11583)
  t476 = extract<55:48>(v11583)
  t477 = extract<47:40>(v11583)
  t478 = extract<39:32>(v11583)
  t479 = extract<31:24>(v11583)
  t480 = extract<23:16>(v11583)
  t481 = extract<15:8>(v11583)
  t482 = extract<63:56>(v11563)
  t483 = extract<55:48>(v11563)
  t484 = extract<47:40>(v11563)
  t485 = extract<39:32>(v11563)
  t486 = extract<31:24>(v11563)
  t487 = extract<23:16>(v11563)
  t488 = extract<15:8>(v11563)
  t489 = extract<63:56>(v11567)
  t490 = extract<55:48>(v11567)
  t491 = extract<47:40>(v11567)
  t492 = extract<39:32>(v11567)
  t493 = extract<31:24>(v11567)
  t494 = extract<23:16>(v11567)
  t495 = extract<15:8>(v11567)
  t496 = extract<63:56>(v11569)
  t497 = extract<55:48>(v11569)
  t498 = extract<47:40>(v11569)
  t499 = extract<39:32>(v11569)
  t500 = extract<31:24>(v11569)
  t501 = extract<23:16>(v11569)
  t502 = extract<15:8>(v11569)
  t503 = extract<63:56>(v11955)
  t504 = extract<55:48>(v11955)
  t505 = extract<47:40>(v11955)
  t506 = extract<39:32>(v11955)
  t507 = extract<31:24>(v11955)
  t508 = extract<23:16>(v11955)
  t509 = extract<15:8>(v11955)
  t510 = extract<63:56>(v11589)
  t511 = extract<55:48>(v11589)
  t512 = extract<47:40>(v11589)
  t513 = extract<39:32>(v11589)
  t514 = extract<31:24>(v11589)
  t515 = extract<23:16>(v11589)
  t516 = extract<15:8>(v11589)
  t517 = concat(v11717, v11718, v11719, v11720, v11721, v11722, v11723, v11724, v11706, v11707, v11708, v11709, v11710, v11711, v11712, v11713)
  t518 = concat(v12013, v12014, v12015, v12016, v12017, v12018, v12019, v12020, v12002, v12003, v12004, v12005, v12006, v12007, v12008, v12009)
  t519 = concat(v12035, v12036, v12037, v12038, v12039, v12040, v12041, v12042, v12024, v12025, v12026, v12027, v12028, v12029, v12030, v12031)
  t520 = concat(v12136, v12137, v12138, v12139, v12140, v12141, v12142, v12143, v12117, v12118, v12119, v12120, v12121, v12122, v12123, v12124)
  t521 = concat(v12177, v12178, v12179, v12180, v12181, v12182, v12183, v12184, v12158, v12159, v12160, v12161, v12162, v12163, v12164, v12165)
  t522 = extract<63:56>(v13303)
  t523 = extract<55:48>(v13303)
  t524 = extract<47:40>(v13303)
  t525 = extract<39:32>(v13303)
  t526 = extract<31:24>(v13303)
  t527 = extract<23:16>(v13303)
  t528 = extract<15:8>(v13303)
  t529 = extract<63:56>(v13293)
  t530 = extract<55:48>(v13293)
  t531 = extract<47:40>(v13293)
  t532 = extract<39:32>(v13293)
  t533 = extract<31:24>(v13293)
  t534 = extract<23:16>(v13293)
  t535 = extract<15:8>(v13293)
  t536 = extract<63:56>(v13301)
  t537 = extract<55:48>(v13301)
  t538 = extract<47:40>(v13301)
  t539 = extract<39:32>(v13301)
  t540 = extract<31:24>(v13301)
  t541 = extract<23:16>(v13301)
  t542 = extract<15:8>(v13301)
  t543 = extract<63:56>(v13307)
  t544 = extract<55:48>(v13307)
  t545 = extract<47:40>(v13307)
  t546 = extract<39:32>(v13307)
  t547 = extract<31:24>(v13307)
  t548 = extract<23:16>(v13307)
  t549 = extract<15:8>(v13307)
  t550 = extract<63:56>(v13465)
  t551 = extract<55:48>(v13465)
  t552 = extract<47:40>(v13465)
  t553 = extract<39:32>(v13465)
  t554 = extract<31:24>(v13465)
  t555 = extract<23:16>(v13465)
  t556 = extract<15:8>(v13465)
  t557 = extract<63:56>(v13531)
  t558 = extract<55:48>(v13531)
  t559 = extract<47:40>(v13531)
  t560 = extract<39:32>(v13531)
  t561 = extract<31:24>(v13531)
  t562 = extract<23:16>(v13531)
  t563 = extract<15:8>(v13531)
  t564 = extract<63:56>(v13570)
  t565 = extract<55:48>(v13570)
  t566 = extract<47:40>(v13570)
  t567 = extract<39:32>(v13570)
  t568 = extract<31:24>(v13570)
  t569 = extract<23:16>(v13570)
  t570 = extract<15:8>(v13570)
  t571 = extract<63:56>(v13604)
  t572 = extract<55:48>(v13604)
  t573 = extract<47:40>(v13604)
  t574 = extract<39:32>(v13604)
  t575 = extract<31:24>(v13604)
  t576 = extract<23:16>(v13604)
  t577 = extract<15:8>(v13604)
  t578 = extract<63:56>(v13714)
  t579 = extract<55:48>(v13714)
  t580 = extract<47:40>(v13714)
  t581 = extract<39:32>(v13714)
  t582 = extract<31:24>(v13714)
  t583 = extract<23:16>(v13714)
  t584 = extract<15:8>(v13714)
  t585 = extract<7:0>(v13880)
  t586 = (0x2 * extract<7:0>(v13880))
  t587 = (0x3 * extract<7:0>(v13880))
  t588 = (0x4 * extract<7:0>(v13880))
  t589 = (0x5 * extract<7:0>(v13880))
  t590 = (0x6 * extract<7:0>(v13880))
  t591 = (0x7 * extract<7:0>(v13880))
  t592 = (0x8 * extract<7:0>(v13880))
  t593 = (0x9 * extract<7:0>(v13880))
  t594 = (0xa * extract<7:0>(v13880))
  t595 = (0xb * extract<7:0>(v13880))
  t596 = (0xc * extract<7:0>(v13880))
  t597 = (0xd * extract<7:0>(v13880))
  t598 = (0xe * extract<7:0>(v13880))
  t599 = (0xf * extract<7:0>(v13880))
  t600 = (0x10 * extract<7:0>(v13880))
  t601 = (0x11 * extract<7:0>(v13880))
  t602 = (0x12 * extract<7:0>(v13880))
  t603 = (0x13 * extract<7:0>(v13880))
  t604 = (0x14 * extract<7:0>(v13880))
  t605 = (0x15 * extract<7:0>(v13880))
  t606 = (0x16 * extract<7:0>(v13880))
  t607 = (0x17 * extract<7:0>(v13880))
  t608 = (0x18 * extract<7:0>(v13880))
  t609 = (0x19 * extract<7:0>(v13880))
  t610 = (0x1a * extract<7:0>(v13880))
  t611 = (0x1b * extract<7:0>(v13880))
  t612 = (0x1c * extract<7:0>(v13880))
  t613 = (0x1d * extract<7:0>(v13880))
  t614 = (0x1e * extract<7:0>(v13880))
  t615 = (0x1f * extract<7:0>(v13880))
  t616 = (0x20 * extract<7:0>(v13880))
  t617 = (0x21 * extract<7:0>(v13880))
  t618 = (0x22 * extract<7:0>(v13880))
  t619 = (0x23 * extract<7:0>(v13880))
  t620 = (0x24 * extract<7:0>(v13880))
  t621 = (0x25 * extract<7:0>(v13880))
  t622 = (0x26 * extract<7:0>(v13880))
  t623 = (0x27 * extract<7:0>(v13880))
  t624 = (0x28 * extract<7:0>(v13880))
  t625 = (0x29 * extract<7:0>(v13880))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14117ad51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c2306b: mov rbp, rsp
    rbp = v2783;

    // 0x141c23075: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c2307d: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141c23085: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141c230a1: mov rdx, rax
    rdx = v2805;

    // 0x141c230a4: mov r10, rax
    r10 = v2805;

    // 0x141c230cf: mov rsi, r9
    rsi = v2807;

    // 0x141c230d2: xor rsi, rdx
    rsi = v2874;

    // 0x141c230d9: mov rcx, rsi
    rcx = v2885;

    // 0x141c230e0: mov rdi, rsi
    rdi = v2885;

    // 0x141c230f7: mov r8, r9
    r8 = v2807;

    // 0x141c230fa: mov r14, r9
    r14 = v2807;

    // 0x141c230fd: xor r8, rsi
    r8 = v2921;

    // 0x141c23104: mov rcx, r8
    rcx = v2934;

    // 0x141c2310b: mov r9, r8
    r9 = v2934;

    // 0x141c2313e: mov r8, r14
    r8 = v2925;

    // 0x141c23145: xor r8, rdx
    r8 = v2998;

    // 0x141c2314c: mov rcx, r8
    rcx = v3020;

    // 0x141c23153: mov r9, r8
    r9 = v3020;

    // 0x141c2317e: or rcx, rsi
    rcx = v2987;

    // 0x141c2318e: mov r8, r14
    r8 = v2925;

    // 0x141c23191: xor r8, rsi
    r8 = v3107;

    // 0x141c23198: mov rcx, r8
    rcx = v3118;

    // 0x141c2319f: mov r9, r8
    r9 = v3118;

    // 0x141c231ce: imul rax, rcx
    rax = v2866;

    // 0x141c231d2: mov r9, rcx
    r9 = v3183;

    // 0x141c23207: mov r8, rdx
    r8 = v3254;

    // 0x141c23211: mov r14, rcx
    r14 = v3258;

    // 0x141c23214: mov r15, rcx
    r15 = v3258;

    // 0x141c2321a: mov rcx, r14
    rcx = v3264;

    // 0x141c23223: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141c23240: imul rsi, rdi
    rsi = t1;

    // 0x141c23244: add rsi, qword ptr [r12 + 0x88]
    rsi = t2;

    // 0x141c2325b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141c23266: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141c23272: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c2327e: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141c23286: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141c23295: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141c232a4: mov edx, dword ptr [r12 + 0x150]
    rdx = t3;

    // 0x141c232af: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141c232dc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141c232eb: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x141c23329: imul rax, r9
    rax = v3538;

    // 0x141c2332d: mov rcx, r14
    rcx = v3264;

    // 0x141c23336: mov rdx, rbx
    rdx = v2820;

    // 0x141c2334e: mov rbx, r11
    rbx = v2809;

    // 0x141c23365: mov rcx, r10
    rcx = v2824;

    // 0x141c23388: mov rcx, rdx
    rcx = v3568;

    // 0x141c233b1: mov rax, rsi
    rax = v3384;

    // 0x141c233b4: mov r15, rsi
    r15 = v3384;

    // 0x141c233cb: mov rsi, rdx
    rsi = v3703;

    // 0x141c233d8: mov rcx, rdx
    rcx = v3703;

    // 0x141c233e9: mov rax, rcx
    rax = v3763;

    // 0x141c233f6: mov rdi, rax
    rdi = v3785;

    // 0x141c233f9: mov r10, rdx
    r10 = v3786;

    // 0x141c23406: mov rax, rsi
    rax = v3743;

    // 0x141c2340c: add rax, rdi
    rax = v3790;

    // 0x141c23415: mov rdi, rdx
    rdi = v3813;

    // 0x141c23422: mov rdx, rax
    rdx = v3803;

    // 0x141c23425: xor rdx, r10
    rdx = v3823;

    // 0x141c2342c: mov rcx, rdx
    rcx = v3834;

    // 0x141c23433: mov rsi, rdx
    rsi = v3834;

    // 0x141c2344e: mov rdx, rax
    rdx = v3803;

    // 0x141c23451: xor rdx, r8
    rdx = v3874;

    // 0x141c23458: mov rcx, rdx
    rcx = v3885;

    // 0x141c2345f: mov r10, rdx
    r10 = v3885;

    // 0x141c2347a: mov rdi, rsi
    rdi = v3870;

    // 0x141c2349b: mov rdx, rax
    rdx = v3803;

    // 0x141c234a5: xor rdx, rsi
    rdx = v3971;

    // 0x141c234ac: mov rcx, rdx
    rcx = v3993;

    // 0x141c234b3: mov r10, rdx
    r10 = v3993;

    // 0x141c234e7: xor rax, rsi
    rax = v4070;

    // 0x141c234ee: mov rcx, rax
    rcx = v4079;

    // 0x141c234fc: mov r12, rax
    r12 = v4079;

    // 0x141c2352c: mov rsi, rcx
    rsi = v4168;

    // 0x141c2353a: mov rax, r15
    rax = v3718;

    // 0x141c23560: mov r12, rdx
    r12 = v4226;

    // 0x141c23563: add rcx, r13
    rcx = v4216;

    // 0x141c2356a: mov edx, dword ptr [rbp - 0x18]
    rdx = t3;

    // 0x141c2357d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3662;

    // 0x141c23581: mov rdx, r8
    rdx = v4269;

    // 0x141c235a8: add rdx, r10
    rdx = v4301;

    // 0x141c235b8: mov r10, r8
    r10 = v4269;

    // 0x141c235df: add r10, r11
    r10 = v4360;

    // 0x141c235e6: mov rcx, qword ptr [rdx + rdi]
    rcx = t4;

    // 0x141c235ff: mov rcx, r15
    rcx = v3718;

    // 0x141c23629: mov r11, r8
    r11 = v4269;

    // 0x141c2363c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3183;

    // 0x141c23643: imul rdx, rsi
    rdx = v4428;

    // 0x141c23647: mov r11, r14
    r11 = v3264;

    // 0x141c23656: mov r8, qword ptr [rbp - 0x50]
    r8 = v3256;

    // 0x141c2365e: add rdx, r11
    rdx = v4497;

    // 0x141c23661: sub r10, r11
    r10 = v4489;

    // 0x141c23675: add r11, r15
    r11 = v4529;

    // 0x141c236c0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2837;

    // 0x141c236d4: mov r15, rsi
    r15 = v4465;

    // 0x141c236d7: imul r10, rsi
    r10 = v4646;

    // 0x141c236db: mov rdx, r14
    rdx = v3264;

    // 0x141c236e1: mov r11, r13
    r11 = v4408;

    // 0x141c2370d: imul r10, rsi
    r10 = v4705;

    // 0x141c23711: mov r13, rsi
    r13 = v4465;

    // 0x141c23714: mov rdx, r14
    rdx = v3264;

    // 0x141c23743: imul rdi, r15
    rdi = v4779;

    // 0x141c23747: mov rdx, r14
    rdx = v3264;

    // 0x141c23776: imul rdi, r15
    rdi = v4834;

    // 0x141c2377a: mov rdx, r14
    rdx = v3264;

    // 0x141c237f1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3662;

    // 0x141c237f5: mov rdi, r8
    rdi = v4980;

    // 0x141c23818: mov rsi, r12
    rsi = v4237;

    // 0x141c2381f: add rdi, r11
    rdi = v5012;

    // 0x141c23833: mov rdi, r8
    rdi = v4980;

    // 0x141c2385e: add rax, r11
    rax = v5084;

    // 0x141c2388f: mov rax, r8
    rax = v4980;

    // 0x141c238a2: imul r10, r13
    r10 = v4906;

    // 0x141c238a6: mov r8, r14
    r8 = v3264;

    // 0x141c238e1: imul rcx, r13
    rcx = v5255;

    // 0x141c238e5: mov rax, r14
    rax = v3264;

    // 0x141c238f2: imul r15, r13
    r15 = v4963;

    // 0x141c238f6: mov rcx, r14
    rcx = v3264;

    // 0x141c238fc: mov r10, rcx
    r10 = v5302;

    // 0x141c23906: imul rdi, r13
    rdi = v5145;

    // 0x141c2390a: mov r15, r13
    r15 = v4717;

    // 0x141c23916: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3256;

    // 0x141c2391e: add rdx, r14
    rdx = v5337;

    // 0x141c23928: sub r11, r14
    r11 = v5353;

    // 0x141c2393c: add rcx, r12
    rcx = v5396;

    // 0x141c2393f: mov rdx, rcx
    rdx = v5408;

    // 0x141c2396d: mov r14, rbx
    r14 = v3602;

    // 0x141c23992: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3612;

    // 0x141c23999: mov rax, qword ptr [rbp - 0x10]
    rax = v5026;

    // 0x141c239a5: mov rax, qword ptr [rbp - 0x18]
    rax = v5107;

    // 0x141c239cf: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3803;

    // 0x141c239e1: mov r8, rsi
    r8 = v5576;

    // 0x141c23a0b: mov r11, rsi
    r11 = v5576;

    // 0x141c23a23: mov rax, qword ptr [rbp - 0x80]
    rax = v3925;

    // 0x141c23a5c: mov rdi, rdx
    rdi = v5730;

    // 0x141c23a86: mov r9, qword ptr [rbp - 0x58]
    r9 = v2925;

    // 0x141c23a8a: xor r9, rdi
    r9 = v5786;

    // 0x141c23a91: mov rcx, r9
    rcx = v5797;

    // 0x141c23a98: mov r11, r9
    r11 = v5797;

    // 0x141c23aa6: add rax, r8
    rax = v5778;

    // 0x141c23ad2: mov r10, qword ptr [rbp - 0x38]
    r10 = v3474;

    // 0x141c23ad6: mov r9, r10
    r9 = v5879;

    // 0x141c23ae0: mov rcx, r9
    rcx = v5890;

    // 0x141c23ae7: mov rdi, r9
    rdi = v5890;

    // 0x141c23afe: mov r12, r10
    r12 = v5879;

    // 0x141c23b08: mov rcx, r12
    rcx = v5937;

    // 0x141c23b0f: mov r9, r12
    r9 = v5937;

    // 0x141c23b24: imul r8, r15
    r8 = v5869;

    // 0x141c23b32: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3256;

    // 0x141c23b7f: mov r11, r10
    r11 = v5879;

    // 0x141c23b89: mov rcx, r11
    rcx = v6100;

    // 0x141c23b90: mov r12, r11
    r12 = v6100;

    // 0x141c23bcd: mov r11, r10
    r11 = v5879;

    // 0x141c23bd7: mov rcx, r11
    rcx = v6194;

    // 0x141c23bde: mov r12, r11
    r12 = v6194;

    // 0x141c23c2f: mov rcx, r10
    rcx = v6312;

    // 0x141c23c36: mov rdx, r10
    rdx = v6312;

    // 0x141c23c4e: add rbx, r8
    rbx = v5981;

    // 0x141c23c51: mov rcx, rdx
    rcx = v6352;

    // 0x141c23c72: add rdx, rbx
    rdx = v6370;

    // 0x141c23c7f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3803;

    // 0x141c23c86: xor r8, rdi
    r8 = v6430;

    // 0x141c23c8d: mov rcx, r8
    rcx = v6441;

    // 0x141c23c94: mov rsi, r8
    rsi = v6441;

    // 0x141c23ca9: mov r9, rsi
    r9 = v6481;

    // 0x141c23cd4: sub r9, rsi
    r9 = v6537;

    // 0x141c23ce1: mov r12, qword ptr [rbp - 0x88]
    r12 = v3422;

    // 0x141c23ce8: mov rbx, r12
    rbx = v6555;

    // 0x141c23ceb: xor rbx, r11
    rbx = t5;

    // 0x141c23cee: imul rbx, r11
    rbx = t6;

    // 0x141c23cf2: mov rcx, rbx
    rcx = v6566;

    // 0x141c23cf5: shr rcx, 0x3c
    rcx = t7;

    // 0x141c23cf9: mov rdi, rbx
    rdi = v6566;

    // 0x141c23cfc: shr rdi, 0x20
    rdi = t8;

    // 0x141c23d00: shr rdi, cl
    rdi = t9;

    // 0x141c23d10: xor rdi, rbx
    rdi = t10;

    // 0x141c23d13: imul rdi, r11
    rdi = t11;

    // 0x141c23d21: mov r11, r12
    r11 = v6555;

    // 0x141c23d24: xor r11, r9
    r11 = t12;

    // 0x141c23d27: imul r11, r9
    r11 = t13;

    // 0x141c23d2b: mov rcx, r11
    rcx = v6627;

    // 0x141c23d2e: shr rcx, 0x3c
    rcx = t14;

    // 0x141c23d32: mov rbx, r11
    rbx = v6627;

    // 0x141c23d35: shr rbx, 0x20
    rbx = t15;

    // 0x141c23d39: shr rbx, cl
    rbx = t16;

    // 0x141c23d3c: xor rbx, r11
    rbx = t17;

    // 0x141c23d3f: imul rbx, r9
    rbx = t18;

    // 0x141c23d43: mov rax, qword ptr [rbp - 0x48]
    rax = v4237;

    // 0x141c23d4e: mov r15, r13
    r15 = v5514;

    // 0x141c23d55: xor rdi, rbx
    rdi = t19;

    // 0x141c23d68: sete r14b
    r14 = t20;

    // 0x141c23d7d: mov r9, r12
    r9 = v6555;

    // 0x141c23d80: xor r9, rdi
    r9 = t21;

    // 0x141c23d83: imul r9, rdi
    r9 = t22;

    // 0x141c23d87: mov rcx, r9
    rcx = v6737;

    // 0x141c23d8a: shr rcx, 0x3c
    rcx = t23;

    // 0x141c23d8e: mov r11, r9
    r11 = v6737;

    // 0x141c23d91: shr r11, 0x20
    r11 = t24;

    // 0x141c23d95: shr r11, cl
    r11 = t25;

    // 0x141c23d98: mov rax, qword ptr [rbp - 0x78]
    rax = v4925;

    // 0x141c23d9c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5198;

    // 0x141c23da0: mov r10, qword ptr [rbp - 0x108]
    r10 = v5418;

    // 0x141c23dab: xor r11, r9
    r11 = t26;

    // 0x141c23dae: imul r11, rdi
    r11 = t27;

    // 0x141c23db2: xor r11, rbx
    r11 = t28;

    // 0x141c23dc4: sete dil
    rdi = t29;

    // 0x141c23dd6: mov r9, r12
    r9 = v6555;

    // 0x141c23dd9: xor r9, r10
    r9 = t30;

    // 0x141c23ddc: imul r9, r10
    r9 = t31;

    // 0x141c23de0: mov rcx, r9
    rcx = v6842;

    // 0x141c23de3: shr rcx, 0x3c
    rcx = t32;

    // 0x141c23de7: mov r11, r9
    r11 = v6842;

    // 0x141c23dea: shr r11, 0x20
    r11 = t33;

    // 0x141c23dee: shr r11, cl
    r11 = t34;

    // 0x141c23df1: mov rax, qword ptr [rbp - 0x68]
    rax = v5277;

    // 0x141c23df5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5433;

    // 0x141c23e00: mov rax, qword ptr [rbp - 0xe0]
    rax = v5495;

    // 0x141c23e07: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5312;

    // 0x141c23e0b: mov r13, qword ptr [rbp - 0x118]
    r13 = v5448;

    // 0x141c23e17: xor r11, r9
    r11 = t35;

    // 0x141c23e1a: imul r11, r10
    r11 = t36;

    // 0x141c23e1e: mov r10d, r14d
    r10 = t37;

    // 0x141c23e21: and r10b, dil
    r10 = t38;

    // 0x141c23e24: and r10b, r15b
    r10 = t39;

    // 0x141c23e27: xor r11, rbx
    r11 = t40;

    // 0x141c23e40: mov rax, qword ptr [rbp - 0x10]
    rax = v5518;

    // 0x141c23e44: mov eax, dword ptr [rax + r11]
    rax = t41;

    // 0x141c23e4c: sete cl
    rcx = t42;

    // 0x141c23e4f: mov r15d, ecx
    r15 = t43;

    // 0x141c23e5f: mov rax, r12
    rax = v6555;

    // 0x141c23e62: xor rax, rdi
    rax = t44;

    // 0x141c23e65: imul rax, rdi
    rax = t45;

    // 0x141c23e69: mov rcx, rax
    rcx = v6996;

    // 0x141c23e6c: shr rcx, 0x3c
    rcx = t46;

    // 0x141c23e70: mov r14, rax
    r14 = v6996;

    // 0x141c23e73: mov r9, rax
    r9 = v6996;

    // 0x141c23e76: shr r14, 0x20
    r14 = t47;

    // 0x141c23e7a: shr r14, cl
    r14 = t48;

    // 0x141c23e7d: mov rax, qword ptr [rbp - 0x18]
    rax = v5535;

    // 0x141c23e81: mov eax, dword ptr [rax + r11]
    rax = t49;

    // 0x141c23e89: xor r14, r9
    r14 = t50;

    // 0x141c23e8c: imul r14, rdi
    r14 = t51;

    // 0x141c23e90: xor r14, rbx
    r14 = t52;

    // 0x141c23e97: mov rcx, r14
    rcx = v7054;

    // 0x141c23e9a: sub rcx, rdx
    rcx = t53;

    // 0x141c23e9d: sub rcx, rsi
    rcx = v7074;

    // 0x141c23ea0: sub rcx, r8
    rcx = v7082;

    // 0x141c23ead: add rdi, rcx
    rdi = t54;

    // 0x141c23eb7: add rdx, rsi
    rdx = v7108;

    // 0x141c23eba: add rdx, r8
    rdx = v7116;

    // 0x141c23ec8: mov r9, rcx
    r9 = v7134;

    // 0x141c23edf: add rdx, rdi
    rdx = v7160;

    // 0x141c23ee6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5219;

    // 0x141c23f08: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3358;

    // 0x141c23f0f: imul rcx, rdi
    rcx = t55;

    // 0x141c23f1d: mov rsi, rdi
    rsi = v7209;

    // 0x141c23f20: imul rsi, r15
    rsi = t56;

    // 0x141c23f27: imul r15, rdi
    r15 = t57;

    // 0x141c23f35: imul r8, rdi
    r8 = t58;

    // 0x141c23f39: add rdx, rsi
    rdx = t59;

    // 0x141c23f3c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3183;

    // 0x141c23f43: imul rdx, r14
    rdx = v7240;

    // 0x141c23f47: add rcx, rdx
    rcx = t60;

    // 0x141c23f4a: sub r15, rdx
    r15 = t61;

    // 0x141c23f4d: mov rdi, r15
    rdi = v7262;

    // 0x141c23f50: mov r10, qword ptr [rbp - 0x40]
    r10 = v6000;

    // 0x141c23f58: add rdx, rdi
    rdx = v7250;

    // 0x141c23f5b: sub r8, rdx
    r8 = t62;

    // 0x141c23f5e: sub rsi, rdx
    rsi = t63;

    // 0x141c23f72: add rsi, rdx
    rsi = t64;

    // 0x141c23f75: mov r12, qword ptr [rbp - 0x38]
    r12 = v6400;

    // 0x141c23f7d: add rdi, r8
    rdi = v7321;

    // 0x141c23f80: sub rsi, r8
    rsi = v7311;

    // 0x141c23f8d: add rdx, rsi
    rdx = t65;

    // 0x141c23f90: add rcx, rdi
    rcx = v7254;

    // 0x141c23f93: sub r15, rdi
    r15 = v7262;

    // 0x141c23f96: mov r11, qword ptr [rbp - 0x30]
    r11 = v6520;

    // 0x141c23f9e: add rcx, rdx
    rcx = v7351;

    // 0x141c23fa1: sub r15, rdx
    r15 = v7359;

    // 0x141c23fa4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6669;

    // 0x141c23fa8: or rdx, r9
    rdx = v7145;

    // 0x141c23faf: mov r9, rdx
    r9 = v7391;

    // 0x141c23fb2: add r15, rcx
    r15 = v7373;

    // 0x141c23fb5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3720;

    // 0x141c23fcd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3371;

    // 0x141c23fd4: imul rsi, rdx
    rsi = t66;

    // 0x141c23fe2: add rdx, rdi
    rdx = t67;

    // 0x141c23fe5: add rdx, rcx
    rdx = t68;

    // 0x141c23fe8: mov bl, byte ptr [rbp - 3]
    rbx = t69;

    // 0x141c23feb: or bl, byte ptr [rbp - 1]
    rbx = t69;

    // 0x141c23fee: or bl, byte ptr [rbp - 2]
    rbx = t69;

    // 0x141c23ff4: or rbx, r10
    rbx = v7272;

    // 0x141c23ff7: mov r13, rbx
    r13 = v7466;

    // 0x141c24005: sub rcx, r13
    rcx = v7414;

    // 0x141c2400b: add rsi, rcx
    rsi = t70;

    // 0x141c24012: sub rcx, rsi
    rcx = v7498;

    // 0x141c24015: add rcx, qword ptr [rbp - 0x60]
    rcx = t71;

    // 0x141c24019: sub rdx, r13
    rdx = v7440;

    // 0x141c2401c: add r13, qword ptr [rbp - 0x170]
    r13 = v3519;

    // 0x141c24023: sub rdx, rsi
    rdx = v7534;

    // 0x141c24026: add r13, rsi
    r13 = v7542;

    // 0x141c2402d: sub rdx, rcx
    rdx = v7550;

    // 0x141c24030: add r13, rcx
    r13 = v7558;

    // 0x141c24037: add r13, rdx
    r13 = v7578;

    // 0x141c2403a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3224;

    // 0x141c24041: or rcx, r11
    rcx = v7598;

    // 0x141c2404b: or rcx, qword ptr [rbp - 0x128]
    rcx = v7607;

    // 0x141c24059: or rcx, r9
    rcx = v7621;

    // 0x141c24074: imul rax, rcx
    rax = v7657;

    // 0x141c24085: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3718;

    // 0x141c2409c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3290;

    // 0x141c240a3: imul rcx, rdi
    rcx = t72;

    // 0x141c240a7: or r14, r10
    r14 = v7248;

    // 0x141c240aa: or r14, r12
    r14 = v7698;

    // 0x141c240ad: mov r10, r12
    r10 = v7319;

    // 0x141c240b0: imul r14, rdi
    r14 = v7692;

    // 0x141c240b4: mov rsi, r14
    rsi = v7714;

    // 0x141c240c1: imul rsi, r8
    rsi = t73;

    // 0x141c240c5: add rsi, rcx
    rsi = t74;

    // 0x141c240c8: imul r14, rax
    r14 = t75;

    // 0x141c240cc: mov rax, rdi
    rax = v7692;

    // 0x141c240cf: imul rax, r8
    rax = t76;

    // 0x141c240d3: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3311;

    // 0x141c240da: add rcx, r14
    rcx = t77;

    // 0x141c240dd: add rax, r14
    rax = t78;

    // 0x141c240e4: mov r8, r11
    r8 = v7367;

    // 0x141c240e7: add rsi, rcx
    rsi = v7726;

    // 0x141c240ea: sub rax, rcx
    rax = v7754;

    // 0x141c240f1: add rax, rsi
    rax = v7768;

    // 0x141c240fb: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3720;

    // 0x141c24113: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2925;

    // 0x141c24117: add rdx, rax
    rdx = v7817;

    // 0x141c24121: or r10, rbx
    r10 = v7466;

    // 0x141c24128: sub r14, r10
    r14 = v7809;

    // 0x141c24138: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3803;

    // 0x141c2413f: mov rdx, rdi
    rdx = v7877;

    // 0x141c24142: xor rdx, rax
    rdx = v7875;

    // 0x141c24149: mov rcx, rdx
    rcx = v7888;

    // 0x141c24150: mov rsi, rdx
    rsi = v7888;

    // 0x141c2416b: mov rdx, rdi
    rdx = v7877;

    // 0x141c2416e: xor rdx, rax
    rdx = v7928;

    // 0x141c24175: mov rcx, rdx
    rcx = v7939;

    // 0x141c24178: mov rdi, rdx
    rdi = v7939;

    // 0x141c241b7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5730;

    // 0x141c241e1: mov rax, qword ptr [rbp - 0x160]
    rax = v5367;

    // 0x141c241e8: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5550;

    // 0x141c241ef: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5830;

    // 0x141c24217: add rcx, rdx
    rcx = v8095;

    // 0x141c24221: mov r8, rdx
    r8 = v8121;

    // 0x141c24224: mov rdx, rcx
    rdx = v8112;

    // 0x141c2422f: add rdx, rax
    rdx = v8120;

    // 0x141c2424d: mov rdi, r11
    rdi = v7997;

    // 0x141c24254: mov r12, rdx
    r12 = v8143;

    // 0x141c24289: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x141c24290: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7168;

    // 0x141c242a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7673;

    // 0x141c242ae: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7788;

    // 0x141c242c6: sete sil
    rsi = t79;

    // 0x141c242f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8024;

    // 0x141c242fa: sub r14, rcx
    r14 = v7867;

    // 0x141c24300: mov rax, qword ptr [rbp - 0x58]
    rax = v7829;

    // 0x141c24304: sub rax, r10
    rax = v8446;

    // 0x141c24307: add r10, qword ptr [rbp - 0xe0]
    r10 = v5495;

    // 0x141c2430e: sub rax, rcx
    rax = v8448;

    // 0x141c24311: add r10, rcx
    r10 = v8456;

    // 0x141c24314: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6669;

    // 0x141c2431c: sub rax, r14
    rax = v8464;

    // 0x141c2431f: add r10, r14
    r10 = v8472;

    // 0x141c24322: mov r15, qword ptr [rbp - 0x88]
    r15 = v7134;

    // 0x141c2432d: add r10, rax
    r10 = v8494;

    // 0x141c24342: imul rax, qword ptr [rbp - 0xb0]
    rax = v8527;

    // 0x141c24357: imul rcx, qword ptr [rbp - 0x1b0]
    rcx = v3386;

    // 0x141c24371: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3448;

    // 0x141c24380: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3435;

    // 0x141c24399: mov r11, qword ptr [rbp - 0x148]
    r11 = v6076;

    // 0x141c243a3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6818;

    // 0x141c243a7: and edi, dword ptr [rbp - 0x68]
    rdi = t80;

    // 0x141c243aa: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3612;

    // 0x141c243b1: mov eax, dword ptr [rbp - 0xbc]
    rax = t81;

    // 0x141c243bb: mov r14, rdi
    r14 = v8633;

    // 0x141c243be: mov rax, qword ptr [rbp - 0xd8]
    rax = v5465;

    // 0x141c243c7: mov rdi, rdx
    rdi = v8621;

    // 0x141c243ca: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v4168;

    // 0x141c243d9: mov rdi, rdx
    rdi = v8662;

    // 0x141c243e5: mov r10, qword ptr [rbp - 0x40]
    r10 = v6000;

    // 0x141c243e9: or rax, r10
    rax = v8687;

    // 0x141c243ef: or rax, rdx
    rax = v8696;

    // 0x141c243f2: or rax, r14
    rax = v8640;

    // 0x141c243f5: or rax, r11
    rax = v8604;

    // 0x141c243f8: or rax, rdi
    rax = v8669;

    // 0x141c243fb: mov rdi, rax
    rdi = v8719;

    // 0x141c24405: add rdx, r8
    rdx = v8733;

    // 0x141c24408: add rax, rcx
    rax = v8560;

    // 0x141c2440b: adc rdx, rsi
    rdx = v8572;

    // 0x141c24428: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3461;

    // 0x141c2442f: imul rcx, rax
    rcx = t82;

    // 0x141c24433: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3399;

    // 0x141c2443a: sub rax, rdx
    rax = t83;

    // 0x141c2443d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7466;

    // 0x141c24448: add rdx, rsi
    rdx = v8791;

    // 0x141c2444b: sub rcx, rdx
    rcx = t84;

    // 0x141c2444e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6400;

    // 0x141c24456: add rdx, rcx
    rdx = v8807;

    // 0x141c24459: add rcx, rsi
    rcx = v8803;

    // 0x141c2445c: sub rax, rcx
    rax = v8793;

    // 0x141c2445f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6960;

    // 0x141c24463: sub rcx, rdx
    rcx = t85;

    // 0x141c24466: mov r14, qword ptr [rbp - 0x30]
    r14 = v6520;

    // 0x141c2446e: add rdx, rcx
    rdx = v8829;

    // 0x141c24471: sub rax, rcx
    rax = v8845;

    // 0x141c2447c: add rax, rdx
    rax = v8869;

    // 0x141c24491: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3345;

    // 0x141c2449f: add rax, rsi
    rax = v8910;

    // 0x141c244b3: add rcx, rax
    rcx = v8924;

    // 0x141c244c7: add rax, rcx
    rax = v8946;

    // 0x141c244e8: add rdx, rcx
    rdx = v8988;

    // 0x141c24504: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6481;

    // 0x141c2450b: sub rdx, rax
    rdx = v9033;

    // 0x141c2451f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7054;

    // 0x141c24523: sub rdx, rax
    rdx = v9057;

    // 0x141c24526: sub rdx, rcx
    rdx = v9059;

    // 0x141c24529: mov r11, rdx
    r11 = v9067;

    // 0x141c24536: add rdx, r11
    rdx = t86;

    // 0x141c24539: add rax, rsi
    rax = v8910;

    // 0x141c2453c: add rax, rcx
    rax = v9087;

    // 0x141c24550: add rcx, rdx
    rcx = v9105;

    // 0x141c2457e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3183;

    // 0x141c24585: imul rax, rcx
    rax = v9165;

    // 0x141c24593: imul rdx, rcx
    rdx = v9173;

    // 0x141c245af: sub rdx, rcx
    rdx = v9175;

    // 0x141c245c3: sub rdx, rsi
    rdx = v9201;

    // 0x141c245d7: sub rdx, rdi
    rdx = v9223;

    // 0x141c245eb: sub rdx, r8
    rdx = v9245;

    // 0x141c24606: add rax, rcx
    rax = v9289;

    // 0x141c24609: add rax, rsi
    rax = v9297;

    // 0x141c2460c: add rax, rdi
    rax = v9305;

    // 0x141c2460f: add rax, r8
    rax = v9313;

    // 0x141c24612: add rax, r9
    rax = v9321;

    // 0x141c2462d: pop rbp
    rbp = v2057;

    // 0x140438e47: mov rsp, r12
    rsp = v8301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7404;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7590;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8351;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8508;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8543;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8889;

    // 0x14038d2f8: pop rax
    rax = v9413;

    // 0x14038d313: pop rax
    rax = v9681;

    // 0x14038d3d5: pop rbx
    rbx = v9431;

    // 0x14038d3d6: pop rax
    rax = v9728;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v9790;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10106;

    // 0x14038efcd: mov rsp, r12
    rsp = v10073;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t87;
    zmm0 = t88;
    zmm0 = t89;
    zmm0 = t90;
    zmm0 = t91;
    zmm0 = t92;
    zmm0 = t93;
    zmm0 = t94;
    zmm0 = t95;

    // 0x14038f004: mov r12, rsp
    r12 = v10146;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v9381;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9393;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9401;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v9423;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v9803;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v9433;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11277;

    // 0x140080a06: mov rbp, rsp
    rbp = v11316;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v11247;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9437;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v11301;

    // 0x140080a3f: xor rsi, rcx
    rsi = t96;

    // 0x140080a59: cmove r11, r8
    r11 = v11350;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v11379;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v9401;

    // 0x140080a6f: cmove rbx, r8
    rbx = v11399;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v11348;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v9803;

    // 0x140080a84: cmove r14, rcx
    r14 = v11346;

    // 0x140080a91: cmovne r9, r8
    r9 = v11422;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v11362;

    // 0x140080ace: cmovne rax, rdi
    rax = v11371;

    // 0x140080ad6: pop rbp
    rbp = v11299;

    // 0x1403fe230: mov rsp, r12
    rsp = v11120;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11397;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11424;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9393;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11403;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9411;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11405;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9415;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9417;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11210;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11409;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11492;

    // 0x14038d2f8: pop rax
    rax = v11565;

    // 0x14038d313: pop rax
    rax = v11833;

    // 0x14038d3d5: pop rbx
    rbx = v11583;

    // 0x14038d3d6: pop rax
    rax = v11880;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v11942;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12258;

    // 0x14038efcd: mov rsp, r12
    rsp = v12225;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t97;
    zmm0 = t98;
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;

    // 0x14038f004: mov r12, rsp
    r12 = v12298;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v11545;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v11567;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v11569;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v11955;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v11589;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t102;

    // 0x141d0f943: xor rsi, rdx
    rsi = t103;

    // 0x141d0f964: xor rcx, rdx
    rcx = t104;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v13494;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v13570;

    // 0x14045d391: mov rsp, r12
    rsp = v13268;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13604;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v13450;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13465;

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
    r9 = v11563;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13531;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13549;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13570;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x747865742e0000000000000001;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v13602;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13720;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13664;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13664;

    // 0x1401b0898: imul rdx, rax
    rdx = t105;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13794;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t106;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13794;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t107;

    // 0x1401b08aa: shr rbx, cl
    rbx = t108;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t109;

    // 0x1401b08b0: imul rbx, rax
    rbx = t110;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t111;

    // 0x1401b08c1: imul rax, rbx
    rax = t112;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t113;

    // 0x1401b08d2: xor rcx, rax
    rcx = t114;

    // 0x1401b08df: imul rax, rbx
    rax = t115;

    // 0x1401b08ed: xor r8, rax
    r8 = t116;

    // 0x1401b08fa: imul rax, rbx
    rax = t117;

    // 0x1401b0905: sub r9, rax
    r9 = t118;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040b983: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14117ad62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14117ad70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14117ad85: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c2306a: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c230a7: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x141c230b1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x141c23141: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2925;

    // 0x141c23167: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2963;

    // 0x141c231bd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c231d5: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3183;

    // 0x141c231e8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeeb2488b426649b7;

    // 0x141c231ee: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3224;

    // 0x141c23201: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeeb2488b426649b8;

    // 0x141c2322b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t203;
    *(uint8_t*)0x7fff001fed7e = t204;
    *(uint8_t*)0x7fff001fed7d = t205;
    *(uint8_t*)0x7fff001fed7c = t206;
    *(uint8_t*)0x7fff001fed7b = t207;
    *(uint8_t*)0x7fff001fed7a = t208;
    *(uint8_t*)0x7fff001fed79 = t209;
    *(uint64_t*)0x7fff001fed78 = v3290;

    // 0x141c2324c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t210;
    *(uint8_t*)0x7fff001fecb6 = t211;
    *(uint8_t*)0x7fff001fecb5 = t212;
    *(uint8_t*)0x7fff001fecb4 = t213;
    *(uint8_t*)0x7fff001fecb3 = t214;
    *(uint8_t*)0x7fff001fecb2 = t215;
    *(uint8_t*)0x7fff001fecb1 = t216;
    *(uint64_t*)0x7fff001fecb0 = v3311;

    // 0x141c23253: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3256;

    // 0x141c2325f: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3345;

    // 0x141c2326b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t217;
    *(uint8_t*)0x7fff001feda6 = t218;
    *(uint8_t*)0x7fff001feda5 = t219;
    *(uint8_t*)0x7fff001feda4 = t220;
    *(uint8_t*)0x7fff001feda3 = t221;
    *(uint8_t*)0x7fff001feda2 = t222;
    *(uint8_t*)0x7fff001feda1 = t223;
    *(uint64_t*)0x7fff001feda0 = v3358;

    // 0x141c23277: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t224;
    *(uint8_t*)0x7fff001fed9e = t225;
    *(uint8_t*)0x7fff001fed9d = t226;
    *(uint8_t*)0x7fff001fed9c = t227;
    *(uint8_t*)0x7fff001fed9b = t228;
    *(uint8_t*)0x7fff001fed9a = t229;
    *(uint8_t*)0x7fff001fed99 = t230;
    *(uint64_t*)0x7fff001fed98 = v3371;

    // 0x141c2328e: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t231;
    *(uint8_t*)0x7fff001fec86 = t232;
    *(uint8_t*)0x7fff001fec85 = t233;
    *(uint8_t*)0x7fff001fec84 = t234;
    *(uint8_t*)0x7fff001fec83 = t235;
    *(uint8_t*)0x7fff001fec82 = t236;
    *(uint8_t*)0x7fff001fec81 = t237;
    *(uint64_t*)0x7fff001fec80 = v3386;

    // 0x141c2329d: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t238;
    *(uint8_t*)0x7fff001fec6e = t239;
    *(uint8_t*)0x7fff001fec6d = t240;
    *(uint8_t*)0x7fff001fec6c = t241;
    *(uint8_t*)0x7fff001fec6b = t242;
    *(uint8_t*)0x7fff001fec6a = t243;
    *(uint8_t*)0x7fff001fec69 = t244;
    *(uint64_t*)0x7fff001fec68 = v3399;

    // 0x141c232a4: mov edx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t245;

    // 0x141c232ac: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t186;
    *(uint8_t*)0x7fff001fee1a = t187;
    *(uint8_t*)0x7fff001fee19 = t188;
    *(uint32_t*)0x7fff001fee18 = v3412;

    // 0x141c232b7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t246;
    *(uint8_t*)0x7fff001fedae = t247;
    *(uint8_t*)0x7fff001fedad = t248;
    *(uint8_t*)0x7fff001fedac = t249;
    *(uint8_t*)0x7fff001fedab = t250;
    *(uint8_t*)0x7fff001fedaa = t251;
    *(uint8_t*)0x7fff001feda9 = t252;
    *(uint64_t*)0x7fff001feda8 = v3422;

    // 0x141c232c6: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v3435;

    // 0x141c232d5: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v3448;

    // 0x141c232e4: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t253;
    *(uint8_t*)0x7fff001fec76 = t254;
    *(uint8_t*)0x7fff001fec75 = t255;
    *(uint8_t*)0x7fff001fec74 = t256;
    *(uint8_t*)0x7fff001fec73 = t257;
    *(uint8_t*)0x7fff001fec72 = t258;
    *(uint8_t*)0x7fff001fec71 = t259;
    *(uint64_t*)0x7fff001fec70 = v3461;

    // 0x141c232f3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3474;

    // 0x141c23308: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3491;

    // 0x141c2331f: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3519;

    // 0x141c2333d: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x56;
    *(uint8_t*)0x7fff001ff09e = 0xe7;
    *(uint8_t*)0x7fff001ff09d = 0x59;
    *(uint8_t*)0x7fff001ff09c = 0x83;
    *(uint8_t*)0x7fff001ff09b = 0x68;
    *(uint8_t*)0x7fff001ff09a = 0x32;
    *(uint8_t*)0x7fff001ff099 = 0x77;
    *(uint8_t*)0x7fff001ff098 = 0x91;
    *(uint8_t*)0x7fff001ff097 = 0x74;
    *(uint8_t*)0x7fff001ff096 = 0xa7;
    *(uint8_t*)0x7fff001ff095 = 0xce;
    *(uint8_t*)0x7fff001ff094 = 0x8c;
    *(uint8_t*)0x7fff001ff093 = 0xdc;
    *(uint8_t*)0x7fff001ff092 = 0x39;
    *(uint8_t*)0x7fff001ff091 = 0xbc;
    *(uint128_t*)0x7fff001ff090 = 0x56e759836832779174a7ce8cdc39bc0b;

    // 0x141c23351: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7b2487c934ee2994;

    // 0x141c2338e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3662;

    // 0x141c233aa: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v3703;

    // 0x141c233ba: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3720;

    // 0x141c233d1: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v3743;

    // 0x141c233ec: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3763;

    // 0x141c23473: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3925;

    // 0x141c2348a: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8cb0252d4a70df24;

    // 0x141c2349e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x141c234c7: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3950;

    // 0x141c234d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73d9ece05b4223a;

    // 0x141c234f5: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x141c23509: mov dword ptr [rbp - 0xc4], r8d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141c23526: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa6091228e14215ac;

    // 0x141c2352f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v4168;

    // 0x141c23536: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3718;

    // 0x141c2356d: mov dword ptr [rcx + rdi], edx
    *(uint8_t*)0x7fff001fec43 = t186;
    *(uint8_t*)0x7fff001fec42 = t187;
    *(uint8_t*)0x7fff001fec41 = t188;
    *(uint8_t*)0x7fff001fec40 = t260;
    *(uint32_t*)0x7fff001fec40 = v3412;

    // 0x141c235ee: mov dword ptr [r10 + rdi], ecx
    *(uint8_t*)0x7fff001fec43 = v4254;
    *(uint8_t*)0x7fff001fec42 = v4255;
    *(uint8_t*)0x7fff001fec41 = v4256;
    *(uint8_t*)0x7fff001fec40 = v4257;
    *(uint32_t*)0x7fff001fec40 = t261;

    // 0x141c23696: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3612;

    // 0x141c236af: mov dword ptr [r11 + rdx], r10d
    *(uint8_t*)0x7fff001ff0a3 = 0x64;
    *(uint8_t*)0x7fff001ff0a2 = 0x7;
    *(uint8_t*)0x7fff001ff0a1 = 0x31;
    *(uint8_t*)0x7fff001ff0a0 = 0x29;
    *(uint32_t*)0x7fff001ff0a0 = 0x64073129;

    // 0x141c23721: movups xmmword ptr [rdx + r10], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0xff;
    *(uint8_t*)0x7fff001ff0ce = 0xff;
    *(uint8_t*)0x7fff001ff0cd = 0xb8;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x72;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0xfb;
    *(uint8_t*)0x7fff001ff0c8 = 0x83;
    *(uint8_t*)0x7fff001ff0c7 = 0x80;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0xffffb8007200fb838000000000000006;

    // 0x141c23787: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x74;
    *(uint8_t*)0x7fff001ff0bb = 0x78;
    *(uint8_t*)0x7fff001ff0ba = 0x65;
    *(uint8_t*)0x7fff001ff0b9 = 0x74;
    *(uint8_t*)0x7fff001ff0b8 = 0x2e;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x747865742e0000000000000001;

    // 0x141c237c3: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4925;

    // 0x141c23822: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5026;

    // 0x141c2385a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4237;

    // 0x141c23861: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5107;

    // 0x141c238b6: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5198;

    // 0x141c238c7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5219;

    // 0x141c238ee: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5277;

    // 0x141c23902: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v5312;

    // 0x141c23921: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v5367;

    // 0x141c23946: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v5418;

    // 0x141c23951: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5433;

    // 0x141c2395c: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v5448;

    // 0x141c23973: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5467;

    // 0x141c2398b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5495;

    // 0x141c239a1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5518;

    // 0x141c239ad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5535;

    // 0x141c239b5: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v5550;

    // 0x141c239ea: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c23a12: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c23a20: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c23a51: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5730;

    // 0x141c23aa9: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5830;

    // 0x141c23b28: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v5465;

    // 0x141c23b38: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6000;

    // 0x141c23b5e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa304e1ec54a34b99;

    // 0x141c23b64: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6063;

    // 0x141c23b6e: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v6076;

    // 0x141c23bb0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd6cca52ca3cd2f46;

    // 0x141c23bb6: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v6164;

    // 0x141c23c08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xed1a71cb986c3554;

    // 0x141c23c0e: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v6281;

    // 0x141c23c18: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141c23c4a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6352;

    // 0x141c23c6a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6400;

    // 0x141c23cac: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v6481;

    // 0x141c23cc9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6520;

    // 0x141c23d4a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6669;

    // 0x141c23d65: cmp rdi, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x141c23d6c: mov dword ptr [rbp - 0xbc], r14d
    *(uint8_t*)0x7fff001fed74 = t263;
    *(uint32_t*)0x7fff001fed74 = t264;

    // 0x141c23da7: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0xff;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0xff;
    *(uint64_t*)0x7fff001ff0d0 = v6766;

    // 0x141c23dc1: cmp r11, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x141c23dc8: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6818;

    // 0x141c23dfc: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001ff07f = t266;
    *(uint8_t*)0x7fff001ff07e = t267;
    *(uint8_t*)0x7fff001ff07d = t268;
    *(uint8_t*)0x7fff001ff07c = t269;
    *(uint8_t*)0x7fff001ff07b = t270;
    *(uint8_t*)0x7fff001ff07a = t271;
    *(uint8_t*)0x7fff001ff079 = t272;
    *(uint64_t*)0x7fff001ff078 = v6555;

    // 0x141c23e12: mov qword ptr [r13 + rcx], rax
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x7f;
    *(uint8_t*)0x7fff001ff084 = 0xff;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x1f;
    *(uint8_t*)0x7fff001ff081 = 0xf0;
    *(uint64_t*)0x7fff001ff080 = v6886;

    // 0x141c23e1e: mov r10d, r14d
    *(bytes<0>*)<sym> = t264;

    // 0x141c23e36: cmp r11, rax
    *(bytes<0>*)<sym> = t273;

    // 0x141c23e44: mov eax, dword ptr [rax + r11]
    *(bytes<0>*)<sym> = t261;

    // 0x141c23e48: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t274;
    *(uint8_t*)0x7fff001fedbe = t275;
    *(uint8_t*)0x7fff001fedbd = t276;
    *(uint8_t*)0x7fff001fedbc = t277;
    *(uint8_t*)0x7fff001fedbb = v4254;
    *(uint8_t*)0x7fff001fedba = v4255;
    *(uint8_t*)0x7fff001fedb9 = v4256;
    *(uint64_t*)0x7fff001fedb8 = v6960;

    // 0x141c23e4f: mov r15d, ecx
    *(bytes<0>*)<sym> = t278;

    // 0x141c23e52: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t278;

    // 0x141c23e81: mov eax, dword ptr [rax + r11]
    *(bytes<0>*)<sym> = t261;

    // 0x141c23e85: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t279;
    *(uint8_t*)0x7fff001fedd6 = t280;
    *(uint8_t*)0x7fff001fedd5 = t281;
    *(uint8_t*)0x7fff001fedd4 = t282;
    *(uint8_t*)0x7fff001fedd3 = v4254;
    *(uint8_t*)0x7fff001fedd2 = v4255;
    *(uint8_t*)0x7fff001fedd1 = v4256;
    *(uint64_t*)0x7fff001fedd0 = v7030;

    // 0x141c23e93: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v7054;

    // 0x141c23ecb: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7134;

    // 0x141c23ee2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7168;

    // 0x141c23ffa: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v7466;

    // 0x141c2405c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7628;

    // 0x141c24063: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v7402;

    // 0x141c2408a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7673;

    // 0x141c240f4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t290;
    *(uint8_t*)0x7fff001fed7e = t291;
    *(uint8_t*)0x7fff001fed7d = t292;
    *(uint8_t*)0x7fff001fed7c = t293;
    *(uint8_t*)0x7fff001fed7b = t294;
    *(uint8_t*)0x7fff001fed7a = t295;
    *(uint8_t*)0x7fff001fed79 = t296;
    *(uint64_t*)0x7fff001fed78 = v7788;

    // 0x141c2411d: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7829;

    // 0x141c241c2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8024;

    // 0x141c241f6: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v8082;

    // 0x141c24263: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xabe44b83;

    // 0x141c24286: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x9bab1d03;

    // 0x141c24294: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v8303;

    // 0x141c24298: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v7404;

    // 0x141c2429d: mov qword ptr [r12 + 0x30], r13
    *(uint64_t*)0x7fff001fee70 = v7590;

    // 0x141c242a6: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v8338;

    // 0x141c242b5: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v8351;

    // 0x141c242c0: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x6454e2fd;

    // 0x141c24330: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v8508;

    // 0x141c2435f: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v8543;

    // 0x141c243a7: and edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t318;

    // 0x141c243b1: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t264;

    // 0x141c2440e: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8753;

    // 0x141c24416: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8745;

    // 0x141c2447f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
    *(uint64_t*)0x7fff001fefb0 = v8889;

    // 0x141c244eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9000;

    // 0x141c24553: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9117;

    // 0x141c2456c: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9146;

    // 0x140438e57: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140438e5b;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t326;
    *(uint8_t*)0x7fff001fee3e = t327;
    *(uint8_t*)0x7fff001fee3d = t328;
    *(uint8_t*)0x7fff001fee3c = t329;
    *(uint8_t*)0x7fff001fee3b = t330;
    *(uint8_t*)0x7fff001fee3a = t331;
    *(uint8_t*)0x7fff001fee39 = t332;
    *(uint64_t*)0x7fff001fee38 = v9381;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v9387;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9391;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t333;
    *(uint8_t*)0x7fff001fee86 = t334;
    *(uint8_t*)0x7fff001fee85 = t335;
    *(uint8_t*)0x7fff001fee84 = t336;
    *(uint8_t*)0x7fff001fee83 = t337;
    *(uint8_t*)0x7fff001fee82 = t338;
    *(uint8_t*)0x7fff001fee81 = t339;
    *(uint64_t*)0x7fff001fee80 = v9393;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v9401;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9413;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9667;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9681;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9715;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9728;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t347;
    *(uint8_t*)0x7fff001fee1e = t348;
    *(uint8_t*)0x7fff001fee1d = t349;
    *(uint8_t*)0x7fff001fee1c = t350;
    *(uint8_t*)0x7fff001fee1b = t351;
    *(uint8_t*)0x7fff001fee1a = t352;
    *(uint8_t*)0x7fff001fee19 = t353;
    *(uint64_t*)0x7fff001fee18 = v9431;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9790;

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
    *(uint8_t*)0x7fff001fef1f = t354;
    *(uint8_t*)0x7fff001fef1e = t355;
    *(uint8_t*)0x7fff001fef1d = t356;
    *(uint8_t*)0x7fff001fef1c = t357;
    *(uint8_t*)0x7fff001fef1b = t358;
    *(uint8_t*)0x7fff001fef1a = t359;
    *(uint8_t*)0x7fff001fef19 = t360;
    *(uint64_t*)0x7fff001fef18 = v9411;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint64_t*)0x7fff001fef20 = v9806;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v9415;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
    *(uint64_t*)0x7fff001fef30 = v9417;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9419;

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
    *(uint8_t*)0x7fff001fef57 = t375;
    *(uint8_t*)0x7fff001fef56 = t376;
    *(uint8_t*)0x7fff001fef55 = t377;
    *(uint8_t*)0x7fff001fef54 = t378;
    *(uint8_t*)0x7fff001fef53 = t379;
    *(uint8_t*)0x7fff001fef52 = t380;
    *(uint8_t*)0x7fff001fef51 = t381;
    *(uint64_t*)0x7fff001fef50 = v9423;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v9425;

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
    *(uint8_t*)0x7fff001fef87 = t382;
    *(uint8_t*)0x7fff001fef86 = t383;
    *(uint8_t*)0x7fff001fef85 = t384;
    *(uint8_t*)0x7fff001fef84 = t385;
    *(uint8_t*)0x7fff001fef83 = t386;
    *(uint8_t*)0x7fff001fef82 = t387;
    *(uint8_t*)0x7fff001fef81 = t388;
    *(uint64_t*)0x7fff001fef80 = v9803;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t389;
    *(uint8_t*)0x7fff001fef8e = t390;
    *(uint8_t*)0x7fff001fef8d = t391;
    *(uint8_t*)0x7fff001fef8c = t392;
    *(uint8_t*)0x7fff001fef8b = t393;
    *(uint8_t*)0x7fff001fef8a = t394;
    *(uint8_t*)0x7fff001fef89 = t395;
    *(uint64_t*)0x7fff001fef88 = v9433;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x74;
    *(uint8_t*)0x7fff001fef9b = 0x78;
    *(uint8_t*)0x7fff001fef9a = 0x65;
    *(uint8_t*)0x7fff001fef99 = 0x74;
    *(uint128_t*)0x7fff001fef90 = 0x747865742e0000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t396;
    *(uint8_t*)0x7fff001fefa6 = t397;
    *(uint8_t*)0x7fff001fefa5 = t398;
    *(uint8_t*)0x7fff001fefa4 = t399;
    *(uint8_t*)0x7fff001fefa3 = t400;
    *(uint8_t*)0x7fff001fefa2 = t401;
    *(uint8_t*)0x7fff001fefa1 = t402;
    *(uint64_t*)0x7fff001fefa0 = v9437;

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
    *(uint64_t*)0x7fff001fefd0 = v10106;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10128;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t403;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v9494;
    *(uint8_t*)0x7fff001fed5e = v9495;
    *(uint8_t*)0x7fff001fed5d = v9496;
    *(uint8_t*)0x7fff001fed5c = v9497;
    *(uint8_t*)0x7fff001fed5b = v9498;
    *(uint8_t*)0x7fff001fed5a = v9499;
    *(uint8_t*)0x7fff001fed59 = v9500;
    *(uint8_t*)0x7fff001fed57 = v9475;
    *(uint8_t*)0x7fff001fed56 = v9476;
    *(uint8_t*)0x7fff001fed55 = v9477;
    *(uint8_t*)0x7fff001fed54 = v9478;
    *(uint8_t*)0x7fff001fed53 = v9479;
    *(uint8_t*)0x7fff001fed52 = v9480;
    *(uint8_t*)0x7fff001fed51 = v9481;
    *(uint128_t*)0x7fff001fed50 = v10161;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t404;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9565;
    *(uint8_t*)0x7fff001fed9e = v9566;
    *(uint8_t*)0x7fff001fed9d = v9567;
    *(uint8_t*)0x7fff001fed9c = v9568;
    *(uint8_t*)0x7fff001fed9b = v9569;
    *(uint8_t*)0x7fff001fed9a = v9570;
    *(uint8_t*)0x7fff001fed99 = v9571;
    *(uint8_t*)0x7fff001fed97 = v9554;
    *(uint8_t*)0x7fff001fed96 = v9555;
    *(uint8_t*)0x7fff001fed95 = v9556;
    *(uint8_t*)0x7fff001fed94 = v9557;
    *(uint8_t*)0x7fff001fed93 = v9558;
    *(uint8_t*)0x7fff001fed92 = v9559;
    *(uint8_t*)0x7fff001fed91 = v9560;
    *(uint128_t*)0x7fff001fed90 = v10314;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t405;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9671;
    *(uint8_t*)0x7fff001fedde = v9672;
    *(uint8_t*)0x7fff001feddd = v9673;
    *(uint8_t*)0x7fff001feddc = v9674;
    *(uint8_t*)0x7fff001feddb = v9675;
    *(uint8_t*)0x7fff001fedda = v9676;
    *(uint8_t*)0x7fff001fedd9 = v9677;
    *(uint8_t*)0x7fff001fedd7 = v9633;
    *(uint8_t*)0x7fff001fedd6 = v9634;
    *(uint8_t*)0x7fff001fedd5 = v9635;
    *(uint8_t*)0x7fff001fedd4 = v9636;
    *(uint8_t*)0x7fff001fedd3 = v9637;
    *(uint8_t*)0x7fff001fedd2 = v9638;
    *(uint8_t*)0x7fff001fedd1 = v9639;
    *(uint128_t*)0x7fff001fedd0 = v10467;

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
    *(bytes<0>*)<sym> = t406;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9861;
    *(uint8_t*)0x7fff001fee3e = v9862;
    *(uint8_t*)0x7fff001fee3d = v9863;
    *(uint8_t*)0x7fff001fee3c = v9864;
    *(uint8_t*)0x7fff001fee3b = v9865;
    *(uint8_t*)0x7fff001fee3a = v9866;
    *(uint8_t*)0x7fff001fee39 = v9867;
    *(uint8_t*)0x7fff001fee37 = v9850;
    *(uint8_t*)0x7fff001fee36 = v9851;
    *(uint8_t*)0x7fff001fee35 = v9852;
    *(uint8_t*)0x7fff001fee34 = v9853;
    *(uint8_t*)0x7fff001fee33 = v9854;
    *(uint8_t*)0x7fff001fee32 = v9855;
    *(uint8_t*)0x7fff001fee31 = v9856;
    *(uint128_t*)0x7fff001fee30 = v10696;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t407;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v9883;
    *(uint8_t*)0x7fff001fee4e = v9884;
    *(uint8_t*)0x7fff001fee4d = v9885;
    *(uint8_t*)0x7fff001fee4c = v9886;
    *(uint8_t*)0x7fff001fee4b = v9887;
    *(uint8_t*)0x7fff001fee4a = v9888;
    *(uint8_t*)0x7fff001fee49 = v9889;
    *(uint8_t*)0x7fff001fee47 = v9872;
    *(uint8_t*)0x7fff001fee46 = v9873;
    *(uint8_t*)0x7fff001fee45 = v9874;
    *(uint8_t*)0x7fff001fee44 = v9875;
    *(uint8_t*)0x7fff001fee43 = v9876;
    *(uint8_t*)0x7fff001fee42 = v9877;
    *(uint8_t*)0x7fff001fee41 = v9878;
    *(uint128_t*)0x7fff001fee40 = v10735;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t408;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9924;
    *(uint8_t*)0x7fff001fee6e = v9925;
    *(uint8_t*)0x7fff001fee6d = v9926;
    *(uint8_t*)0x7fff001fee6c = v9927;
    *(uint8_t*)0x7fff001fee6b = v9928;
    *(uint8_t*)0x7fff001fee6a = v9929;
    *(uint8_t*)0x7fff001fee69 = v9930;
    *(uint8_t*)0x7fff001fee67 = v9905;
    *(uint8_t*)0x7fff001fee66 = v9906;
    *(uint8_t*)0x7fff001fee65 = v9907;
    *(uint8_t*)0x7fff001fee64 = v9908;
    *(uint8_t*)0x7fff001fee63 = v9909;
    *(uint8_t*)0x7fff001fee62 = v9910;
    *(uint8_t*)0x7fff001fee61 = v9911;
    *(uint128_t*)0x7fff001fee60 = v10812;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t409;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9984;
    *(uint8_t*)0x7fff001fee9e = v9985;
    *(uint8_t*)0x7fff001fee9d = v9986;
    *(uint8_t*)0x7fff001fee9c = v9987;
    *(uint8_t*)0x7fff001fee9b = v9988;
    *(uint8_t*)0x7fff001fee9a = v9989;
    *(uint8_t*)0x7fff001fee99 = v9990;
    *(uint8_t*)0x7fff001fee97 = v9965;
    *(uint8_t*)0x7fff001fee96 = v9966;
    *(uint8_t*)0x7fff001fee95 = v9967;
    *(uint8_t*)0x7fff001fee94 = v9968;
    *(uint8_t*)0x7fff001fee93 = v9969;
    *(uint8_t*)0x7fff001fee92 = v9970;
    *(uint8_t*)0x7fff001fee91 = v9971;
    *(uint128_t*)0x7fff001fee90 = v10927;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t410;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v10014;
    *(uint8_t*)0x7fff001feeae = v10015;
    *(uint8_t*)0x7fff001feead = v10016;
    *(uint8_t*)0x7fff001feeac = v10017;
    *(uint8_t*)0x7fff001feeab = v10018;
    *(uint8_t*)0x7fff001feeaa = v10019;
    *(uint8_t*)0x7fff001feea9 = v10020;
    *(uint8_t*)0x7fff001feea7 = v9995;
    *(uint8_t*)0x7fff001feea6 = v9996;
    *(uint8_t*)0x7fff001feea5 = v9997;
    *(uint8_t*)0x7fff001feea4 = v9998;
    *(uint8_t*)0x7fff001feea3 = v9999;
    *(uint8_t*)0x7fff001feea2 = v10000;
    *(uint8_t*)0x7fff001feea1 = v10001;
    *(uint128_t*)0x7fff001feea0 = v10966;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t411;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10025;
    *(uint8_t*)0x7fff001feebe = v10026;
    *(uint8_t*)0x7fff001feebd = v10027;
    *(uint8_t*)0x7fff001feebc = v10028;
    *(uint8_t*)0x7fff001feebb = v10029;
    *(uint8_t*)0x7fff001feeba = v10030;
    *(uint8_t*)0x7fff001feeb9 = v10031;
    *(uint8_t*)0x7fff001feeb7 = v10006;
    *(uint8_t*)0x7fff001feeb6 = v10007;
    *(uint8_t*)0x7fff001feeb5 = v10008;
    *(uint8_t*)0x7fff001feeb4 = v10009;
    *(uint8_t*)0x7fff001feeb3 = v10010;
    *(uint8_t*)0x7fff001feeb2 = v10011;
    *(uint8_t*)0x7fff001feeb1 = v10012;
    *(uint128_t*)0x7fff001feeb0 = v11005;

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
    *(uint8_t*)0x7fff001feff7 = t412;
    *(uint8_t*)0x7fff001feff6 = t413;
    *(uint8_t*)0x7fff001feff5 = t414;
    *(uint8_t*)0x7fff001feff4 = t415;
    *(uint8_t*)0x7fff001feff3 = t416;
    *(uint8_t*)0x7fff001feff2 = t417;
    *(uint8_t*)0x7fff001feff1 = t418;
    *(uint64_t*)0x7fff001feff0 = v11149;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t419;
    *(uint8_t*)0x7fff001fefee = t420;
    *(uint8_t*)0x7fff001fefed = t421;
    *(uint8_t*)0x7fff001fefec = t422;
    *(uint8_t*)0x7fff001fefeb = t423;
    *(uint8_t*)0x7fff001fefea = t424;
    *(uint8_t*)0x7fff001fefe9 = t425;
    *(uint64_t*)0x7fff001fefe8 = v11141;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t426;
    *(uint8_t*)0x7fff001fefe6 = t427;
    *(uint8_t*)0x7fff001fefe5 = t428;
    *(uint8_t*)0x7fff001fefe4 = t429;
    *(uint8_t*)0x7fff001fefe3 = t430;
    *(uint8_t*)0x7fff001fefe2 = t431;
    *(uint8_t*)0x7fff001fefe1 = t432;
    *(uint64_t*)0x7fff001fefe0 = v11143;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t433;
    *(uint8_t*)0x7fff001fefde = t434;
    *(uint8_t*)0x7fff001fefdd = t435;
    *(uint8_t*)0x7fff001fefdc = t436;
    *(uint8_t*)0x7fff001fefdb = t437;
    *(uint8_t*)0x7fff001fefda = t438;
    *(uint8_t*)0x7fff001fefd9 = t439;
    *(uint64_t*)0x7fff001fefd8 = v11153;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t440;
    *(uint8_t*)0x7fff001fefd6 = t441;
    *(uint8_t*)0x7fff001fefd5 = t442;
    *(uint8_t*)0x7fff001fefd4 = t443;
    *(uint8_t*)0x7fff001fefd3 = t444;
    *(uint8_t*)0x7fff001fefd2 = t445;
    *(uint8_t*)0x7fff001fefd1 = t446;
    *(uint64_t*)0x7fff001fefd0 = v11151;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t447;
    *(uint8_t*)0x7fff001fef96 = t448;
    *(uint8_t*)0x7fff001fef95 = t449;
    *(uint8_t*)0x7fff001fef94 = t450;
    *(uint8_t*)0x7fff001fef93 = t451;
    *(uint8_t*)0x7fff001fef92 = t452;
    *(uint8_t*)0x7fff001fef91 = t453;
    *(uint64_t*)0x7fff001fef90 = v11139;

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
    *(uint64_t*)0x140377d18 = v11223;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v11247;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v11210;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v11277;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v11301;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v11299;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v11301;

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
    *(uint64_t*)0x7fff001fef18 = v11358;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v11397;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v11424;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint64_t*)0x7fff001fedd0 = v11403;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v11405;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t454;
    *(uint8_t*)0x7fff001fee9e = t455;
    *(uint8_t*)0x7fff001fee9d = t456;
    *(uint8_t*)0x7fff001fee9c = t457;
    *(uint8_t*)0x7fff001fee9b = t458;
    *(uint8_t*)0x7fff001fee9a = t459;
    *(uint8_t*)0x7fff001fee99 = t460;
    *(uint64_t*)0x7fff001fee98 = v11409;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t461;
    *(uint8_t*)0x7fff001feebe = t462;
    *(uint8_t*)0x7fff001feebd = t463;
    *(uint8_t*)0x7fff001feebc = t464;
    *(uint8_t*)0x7fff001feebb = t465;
    *(uint8_t*)0x7fff001feeba = t466;
    *(uint8_t*)0x7fff001feeb9 = t467;
    *(uint64_t*)0x7fff001feeb8 = v11492;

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
    *(uint64_t*)0x7fff001fed48 = v11533;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v11539;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v11543;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v11545;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fedc8 = v11553;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v11565;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v11819;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v11833;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v11867;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v11880;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t475;
    *(uint8_t*)0x7fff001fed2e = t476;
    *(uint8_t*)0x7fff001fed2d = t477;
    *(uint8_t*)0x7fff001fed2c = t478;
    *(uint8_t*)0x7fff001fed2b = t479;
    *(uint8_t*)0x7fff001fed2a = t480;
    *(uint8_t*)0x7fff001fed29 = t481;
    *(uint64_t*)0x7fff001fed28 = v11583;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v11942;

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
    *(uint8_t*)0x7fff001fee2f = t482;
    *(uint8_t*)0x7fff001fee2e = t483;
    *(uint8_t*)0x7fff001fee2d = t484;
    *(uint8_t*)0x7fff001fee2c = t485;
    *(uint8_t*)0x7fff001fee2b = t486;
    *(uint8_t*)0x7fff001fee2a = t487;
    *(uint8_t*)0x7fff001fee29 = t488;
    *(uint64_t*)0x7fff001fee28 = v11563;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v11958;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t489;
    *(uint8_t*)0x7fff001fee3e = t490;
    *(uint8_t*)0x7fff001fee3d = t491;
    *(uint8_t*)0x7fff001fee3c = t492;
    *(uint8_t*)0x7fff001fee3b = t493;
    *(uint8_t*)0x7fff001fee3a = t494;
    *(uint8_t*)0x7fff001fee39 = t495;
    *(uint64_t*)0x7fff001fee38 = v11567;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v11569;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v11571;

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
    *(uint64_t*)0x7fff001fee60 = v11575;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11577;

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
    *(uint8_t*)0x7fff001fee97 = t503;
    *(uint8_t*)0x7fff001fee96 = t504;
    *(uint8_t*)0x7fff001fee95 = t505;
    *(uint8_t*)0x7fff001fee94 = t506;
    *(uint8_t*)0x7fff001fee93 = t507;
    *(uint8_t*)0x7fff001fee92 = t508;
    *(uint8_t*)0x7fff001fee91 = t509;
    *(uint64_t*)0x7fff001fee90 = v11955;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v11585;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x74;
    *(uint128_t*)0x7fff001feea0 = 0x747865742e0000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t510;
    *(uint8_t*)0x7fff001feeb6 = t511;
    *(uint8_t*)0x7fff001feeb5 = t512;
    *(uint8_t*)0x7fff001feeb4 = t513;
    *(uint8_t*)0x7fff001feeb3 = t514;
    *(uint8_t*)0x7fff001feeb2 = t515;
    *(uint8_t*)0x7fff001feeb1 = t516;
    *(uint64_t*)0x7fff001feeb0 = v11589;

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
    *(uint64_t*)0x7fff001feee0 = v12258;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12280;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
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
    *(bytes<0>*)<sym> = t517;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v11717;
    *(uint8_t*)0x7fff001fecce = v11718;
    *(uint8_t*)0x7fff001feccd = v11719;
    *(uint8_t*)0x7fff001feccc = v11720;
    *(uint8_t*)0x7fff001feccb = v11721;
    *(uint8_t*)0x7fff001fecca = v11722;
    *(uint8_t*)0x7fff001fecc9 = v11723;
    *(uint8_t*)0x7fff001fecc7 = v11706;
    *(uint8_t*)0x7fff001fecc6 = v11707;
    *(uint8_t*)0x7fff001fecc5 = v11708;
    *(uint8_t*)0x7fff001fecc4 = v11709;
    *(uint8_t*)0x7fff001fecc3 = v11710;
    *(uint8_t*)0x7fff001fecc2 = v11711;
    *(uint8_t*)0x7fff001fecc1 = v11712;
    *(uint128_t*)0x7fff001fecc0 = v12465;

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

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x1200007fff001ff090;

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
    *(bytes<0>*)<sym> = t518;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v12013;
    *(uint8_t*)0x7fff001fed6e = v12014;
    *(uint8_t*)0x7fff001fed6d = v12015;
    *(uint8_t*)0x7fff001fed6c = v12016;
    *(uint8_t*)0x7fff001fed6b = v12017;
    *(uint8_t*)0x7fff001fed6a = v12018;
    *(uint8_t*)0x7fff001fed69 = v12019;
    *(uint8_t*)0x7fff001fed67 = v12002;
    *(uint8_t*)0x7fff001fed66 = v12003;
    *(uint8_t*)0x7fff001fed65 = v12004;
    *(uint8_t*)0x7fff001fed64 = v12005;
    *(uint8_t*)0x7fff001fed63 = v12006;
    *(uint8_t*)0x7fff001fed62 = v12007;
    *(uint8_t*)0x7fff001fed61 = v12008;
    *(uint128_t*)0x7fff001fed60 = v12846;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t519;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v12035;
    *(uint8_t*)0x7fff001fed7e = v12036;
    *(uint8_t*)0x7fff001fed7d = v12037;
    *(uint8_t*)0x7fff001fed7c = v12038;
    *(uint8_t*)0x7fff001fed7b = v12039;
    *(uint8_t*)0x7fff001fed7a = v12040;
    *(uint8_t*)0x7fff001fed79 = v12041;
    *(uint8_t*)0x7fff001fed77 = v12024;
    *(uint8_t*)0x7fff001fed76 = v12025;
    *(uint8_t*)0x7fff001fed75 = v12026;
    *(uint8_t*)0x7fff001fed74 = v12027;
    *(uint8_t*)0x7fff001fed73 = v12028;
    *(uint8_t*)0x7fff001fed72 = v12029;
    *(uint8_t*)0x7fff001fed71 = v12030;
    *(uint128_t*)0x7fff001fed70 = v12885;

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
    *(bytes<0>*)<sym> = t520;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v12136;
    *(uint8_t*)0x7fff001fedce = v12137;
    *(uint8_t*)0x7fff001fedcd = v12138;
    *(uint8_t*)0x7fff001fedcc = v12139;
    *(uint8_t*)0x7fff001fedcb = v12140;
    *(uint8_t*)0x7fff001fedca = v12141;
    *(uint8_t*)0x7fff001fedc9 = v12142;
    *(uint8_t*)0x7fff001fedc7 = v12117;
    *(uint8_t*)0x7fff001fedc6 = v12118;
    *(uint8_t*)0x7fff001fedc5 = v12119;
    *(uint8_t*)0x7fff001fedc4 = v12120;
    *(uint8_t*)0x7fff001fedc3 = v12121;
    *(uint8_t*)0x7fff001fedc2 = v12122;
    *(uint8_t*)0x7fff001fedc1 = v12123;
    *(uint128_t*)0x7fff001fedc0 = v13076;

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
    *(uint128_t*)0x7fff001fedd0 = 0x10000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t521;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v12177;
    *(uint8_t*)0x7fff001fedee = v12178;
    *(uint8_t*)0x7fff001feded = v12179;
    *(uint8_t*)0x7fff001fedec = v12180;
    *(uint8_t*)0x7fff001fedeb = v12181;
    *(uint8_t*)0x7fff001fedea = v12182;
    *(uint8_t*)0x7fff001fede9 = v12183;
    *(uint8_t*)0x7fff001fede7 = v12158;
    *(uint8_t*)0x7fff001fede6 = v12159;
    *(uint8_t*)0x7fff001fede5 = v12160;
    *(uint8_t*)0x7fff001fede4 = v12161;
    *(uint8_t*)0x7fff001fede3 = v12162;
    *(uint8_t*)0x7fff001fede2 = v12163;
    *(uint8_t*)0x7fff001fede1 = v12164;
    *(uint128_t*)0x7fff001fede0 = v13153;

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
    *(uint64_t*)0x7fff001fef00 = v13305;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t522;
    *(uint8_t*)0x7fff001feefe = t523;
    *(uint8_t*)0x7fff001feefd = t524;
    *(uint8_t*)0x7fff001feefc = t525;
    *(uint8_t*)0x7fff001feefb = t526;
    *(uint8_t*)0x7fff001feefa = t527;
    *(uint8_t*)0x7fff001feef9 = t528;
    *(uint64_t*)0x7fff001feef8 = v13303;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t529;
    *(uint8_t*)0x7fff001feef6 = t530;
    *(uint8_t*)0x7fff001feef5 = t531;
    *(uint8_t*)0x7fff001feef4 = t532;
    *(uint8_t*)0x7fff001feef3 = t533;
    *(uint8_t*)0x7fff001feef2 = t534;
    *(uint8_t*)0x7fff001feef1 = t535;
    *(uint64_t*)0x7fff001feef0 = v13293;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t536;
    *(uint8_t*)0x7fff001feeee = t537;
    *(uint8_t*)0x7fff001feeed = t538;
    *(uint8_t*)0x7fff001feeec = t539;
    *(uint8_t*)0x7fff001feeeb = t540;
    *(uint8_t*)0x7fff001feeea = t541;
    *(uint8_t*)0x7fff001feee9 = t542;
    *(uint64_t*)0x7fff001feee8 = v13301;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v13291;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xf0;
    *(uint64_t*)0x7fff001feed8 = v13295;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13309;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t543;
    *(uint8_t*)0x7fff001feece = t544;
    *(uint8_t*)0x7fff001feecd = t545;
    *(uint8_t*)0x7fff001feecc = t546;
    *(uint8_t*)0x7fff001feecb = t547;
    *(uint8_t*)0x7fff001feeca = t548;
    *(uint8_t*)0x7fff001feec9 = t549;
    *(uint64_t*)0x7fff001feec8 = v13307;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13287;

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
    *(uint64_t*)0x140377d18 = v13419;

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
    *(uint64_t*)0x7fff001fecc0 = v13450;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t550;
    *(uint8_t*)0x7fff001fecce = t551;
    *(uint8_t*)0x7fff001feccd = t552;
    *(uint8_t*)0x7fff001feccc = t553;
    *(uint8_t*)0x7fff001feccb = t554;
    *(uint8_t*)0x7fff001fecca = t555;
    *(uint8_t*)0x7fff001fecc9 = t556;
    *(uint64_t*)0x7fff001fecc8 = v13465;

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
    *(uint64_t*)0x7fff001fed20 = v13494;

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
    *(uint8_t*)0x7fff001fed7f = t557;
    *(uint8_t*)0x7fff001fed7e = t558;
    *(uint8_t*)0x7fff001fed7d = t559;
    *(uint8_t*)0x7fff001fed7c = t560;
    *(uint8_t*)0x7fff001fed7b = t561;
    *(uint8_t*)0x7fff001fed7a = t562;
    *(uint8_t*)0x7fff001fed79 = t563;
    *(uint64_t*)0x7fff001fed78 = v13531;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v13549;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t564;
    *(uint8_t*)0x7fff001fedce = t565;
    *(uint8_t*)0x7fff001fedcd = t566;
    *(uint8_t*)0x7fff001fedcc = t567;
    *(uint8_t*)0x7fff001fedcb = t568;
    *(uint8_t*)0x7fff001fedca = t569;
    *(uint8_t*)0x7fff001fedc9 = t570;
    *(uint64_t*)0x7fff001fedc8 = v13570;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v13606;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t571;
    *(uint8_t*)0x7fff001fec86 = t572;
    *(uint8_t*)0x7fff001fec85 = t573;
    *(uint8_t*)0x7fff001fec84 = t574;
    *(uint8_t*)0x7fff001fec83 = t575;
    *(uint8_t*)0x7fff001fec82 = t576;
    *(uint8_t*)0x7fff001fec81 = t577;
    *(uint64_t*)0x7fff001fec80 = v13604;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v13602;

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
    *(uint64_t*)0x7fff001fee30 = v13684;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13716;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v13714;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t585;
    *(uint8_t*)0x107df725c1f9f68a = t585;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t586;
    *(uint8_t*)0x107df725c1f9f68a = t586;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t587;
    *(uint8_t*)0x107df725c1f9f68a = t587;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t588;
    *(uint8_t*)0x107df725c1f9f68a = t588;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t589;
    *(uint8_t*)0x107df725c1f9f68a = t589;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t590;
    *(uint8_t*)0x107df725c1f9f68a = t590;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t591;
    *(uint8_t*)0x107df725c1f9f68a = t591;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t592;
    *(uint8_t*)0x107df725c1f9f68a = t592;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t593;
    *(uint8_t*)0x107df725c1f9f68a = t593;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t594;
    *(uint8_t*)0x107df725c1f9f68a = t594;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t595;
    *(uint8_t*)0x107df725c1f9f68a = t595;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t596;
    *(uint8_t*)0x107df725c1f9f68a = t596;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t597;
    *(uint8_t*)0x107df725c1f9f68a = t597;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t598;
    *(uint8_t*)0x107df725c1f9f68a = t598;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t599;
    *(uint8_t*)0x107df725c1f9f68a = t599;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t600;
    *(uint8_t*)0x107df725c1f9f68a = t600;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t601;
    *(uint8_t*)0x107df725c1f9f68a = t601;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t602;
    *(uint8_t*)0x107df725c1f9f68a = t602;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t603;
    *(uint8_t*)0x107df725c1f9f68a = t603;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t604;
    *(uint8_t*)0x107df725c1f9f68a = t604;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t605;
    *(uint8_t*)0x107df725c1f9f68a = t605;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t606;
    *(uint8_t*)0x107df725c1f9f68a = t606;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t607;
    *(uint8_t*)0x107df725c1f9f68a = t607;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t608;
    *(uint8_t*)0x107df725c1f9f68a = t608;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t609;
    *(uint8_t*)0x107df725c1f9f68a = t609;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t610;
    *(uint8_t*)0x107df725c1f9f68a = t610;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t611;
    *(uint8_t*)0x107df725c1f9f68a = t611;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t612;
    *(uint8_t*)0x107df725c1f9f68a = t612;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t613;
    *(uint8_t*)0x107df725c1f9f68a = t613;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t614;
    *(uint8_t*)0x107df725c1f9f68a = t614;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t615;
    *(uint8_t*)0x107df725c1f9f68a = t615;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t616;
    *(uint8_t*)0x107df725c1f9f68a = t616;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t617;
    *(uint8_t*)0x107df725c1f9f68a = t617;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t618;
    *(uint8_t*)0x107df725c1f9f68a = t618;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t619;
    *(uint8_t*)0x107df725c1f9f68a = t619;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t620;
    *(uint8_t*)0x107df725c1f9f68a = t620;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t621;
    *(uint8_t*)0x107df725c1f9f68a = t621;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t622;
    *(uint8_t*)0x107df725c1f9f68a = t622;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t623;
    *(uint8_t*)0x107df725c1f9f68a = t623;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t624;
    *(uint8_t*)0x107df725c1f9f68a = t624;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t625;
    *(uint8_t*)0x107df725c1f9f68a = t625;
```

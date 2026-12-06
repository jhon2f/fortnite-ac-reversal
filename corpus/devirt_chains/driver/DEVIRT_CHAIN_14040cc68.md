# Devirtualized pseudocode — chain driver_14040cc68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040cc68` |
| seed | `0xbd6ea3071b54bf8c` |
| insns_emulated | `4000` |
| expected_insns | `1485` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2b83f4c37d304452` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1416 |
| raw mem_writes | 6349 |
| stmts after lifting | 3000 |
| constant-only writes before fold | 1463 |
| constant-only writes after fold  | 1463 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 851 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x2b83f4c37d303166
   rcx = 0xc550a447d8c825bb
   rdx = 0x550923818b22dd3f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2b83f4c37d304454
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x1)
    t2 = zext<?>(v3419)
    t3 = concat(extract<63:8>(v3420), 0x1)
    t4 = (v3278 + v3352)
    t5 = zext<?>(v4182)
    t6 = zext<?>(v4189)
    t7 = zext<?>(v4197)
    t8 = zext<?>(v4202)
    t9 = zext<?>(v4211)
   t10 = zext<?>(v4235)
   t11 = zext<?>(v4243)
   t12 = zext<?>(v4251)
   t13 = zext<?>(v4270)
   t14 = zext<?>(v4278)
   t15 = concat(extract<63:16>(v4279), (extract<15:0>(v4278) + zext<?>(v4288)))
   t16 = concat(extract<63:16>(v4271), ((extract<15:0>(v4270) + 0x9a4) + zext<?>(v4304)))
   t17 = zext<?>(v4318)
   t18 = zext<?>(v4327)
   t19 = zext<?>(v4335)
   t20 = (v4742 * v3174)
   t21 = zext<?>(v4878)
   t22 = zext<?>(v4883)
   t23 = zext<?>(v4891)
   t24 = zext<?>(v4894)
   t25 = (v4902 >> 0x17)
   t26 = zext<?>(v4924)
   t27 = zext<?>(v4927)
   t28 = zext<?>(v4943)
   t29 = (v4944 << 0x17)
   t30 = (v4895 | v4954)
   t31 = zext<?>(v4968)
   t32 = (v4976 >> 0x2e)
   t33 = zext<?>(v4993)
   t34 = (v4994 << 0x2e)
   t35 = (v4961 & v5009)
   t36 = (v5011 - v5018)
   t37 = (v5020 + v5002)
   t38 = zext<?>(v5081)
   t39 = zext<?>(v5110)
   t40 = zext<?>(v5115)
   t41 = zext<?>(v5123)
   t42 = zext<?>(v5126)
   t43 = (v5134 >> 0x17)
   t44 = zext<?>(v5156)
   t45 = zext<?>(v5159)
   t46 = zext<?>(v5175)
   t47 = (v5176 << 0x17)
   t48 = (v5127 | v5186)
   t49 = zext<?>(v5200)
   t50 = (v5208 >> 0x2e)
   t51 = zext<?>(v5225)
   t52 = (v5226 << 0x2e)
   t53 = (v5193 & v5009)
   t54 = (v5241 - v5248)
   t55 = (v5250 + v5234)
   t56 = concat(extract<63:8>(v5266), (v4818 >> 0x3))
   t57 = zext<?>(v5275)
   t58 = concat(extract<63:8>(v5266), ((v4818 >> 0x3) + 0x4))
   t59 = zext<?>(v5286)
   t60 = concat(extract<63:8>(v5266), (((v4818 >> 0x3) + 0x4) << 0x3))
   t61 = concat(extract<63:8>(v5296), (v4818 & 0x7))
   t62 = concat(extract<63:8>(v5296), ((v4818 & 0x7) | (((v4818 >> 0x3) + 0x4) << 0x3)))
   t63 = concat(extract<63:8>(v5276), ((v4818 >> 0x3) & 0x7))
   t64 = concat(extract<63:8>(v5287), (((v4818 >> 0x3) + 0x4) & 0x7))
   t65 = concat(extract<63:8>(v5342), (v4818 >> 0x6))
   t66 = concat(extract<63:8>(v5342), ((v4818 >> 0x6) - zext<?>(v5351)))
   t67 = concat(extract<63:8>(v5342), (((v4818 >> 0x6) - zext<?>(v5351)) + zext<?>(v5363)))
   t68 = concat(extract<63:8>(v5342), ((((v4818 >> 0x6) - zext<?>(v5351)) + zext<?>(v5363)) << 0x6))
   t69 = concat(extract<63:8>(v5296), (((v4818 & 0x7) | (((v4818 >> 0x3) + 0x4) << 0x3)) & 0x3f))
   t70 = concat(extract<63:8>(v5296), ((((v4818 & 0x7) | (((v4818 >> 0x3) + 0x4) << 0x3)) & 0x3f) | ((((v4818 >> 0x6) - zext<?>(v5351)) + zext<?>(v5363)) << 0x6)))
   t71 = concat(v4811, v4812, v4813, v4814, v4815, v4816, v4817, v5403)
   t72 = (v5546 - v5079)
   t73 = (v5894 - v5892)
   t74 = (v5904 + v5896)
   t75 = (v6359 ^ v6355)
   t76 = (v6361 * v6355)
   t77 = (v6372 >> 0x3c)
   t78 = (v6381 >> 0x20)
   t79 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
   t80 = (v6399 ^ v6397)
   t81 = (v6401 * v6397)
   t82 = (v6412 >> 0x3c)
   t83 = (v6421 >> 0x20)
   t84 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
   t85 = (v6390 ^ v6368)
   t86 = (v6437 * v6355)
   t87 = (v6430 ^ v6408)
   t88 = (v6448 * v6397)
   t89 = (v6455 ^ v6444)
   t90 = (v6466 ^ v6459)
   t91 = (v6477 ^ v6475)
   t92 = (v6479 * v6475)
   t93 = (v6490 >> 0x3c)
   t94 = (v6499 >> 0x20)
   t95 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t96 = (v6508 ^ v6486)
   t97 = (v6515 * v6475)
   t98 = (v6522 ^ v6444)
   t99 = (v6533 ^ v6526)
  t100 = (v6544 ^ v6542)
  t101 = (v6546 * v6542)
  t102 = (v6557 >> 0x3c)
  t103 = (v6566 >> 0x20)
  t104 = (v6568 >> (zext<64>(extract<7:0>(v6559)) & 0x3f))
  t105 = (v6535 | v6468)
  t106 = (v6575 ^ v6553)
  t107 = (v6589 * v6542)
  t108 = (v6596 ^ v6444)
  t109 = (v6607 ^ v6600)
  t110 = (v6609 | v6582)
  t111 = concat(0x0, ((v6666 == 1) ? 0x1 : 0x0))
  t112 = (v6678 ^ v6676)
  t113 = (v6680 * v6676)
  t114 = (v6691 >> 0x3c)
  t115 = (v6700 >> 0x20)
  t116 = (v6702 >> (zext<64>(extract<7:0>(v6693)) & 0x3f))
  t117 = (v6709 ^ v6687)
  t118 = (v6734 * v6676)
  t119 = (v6741 ^ v6444)
  t120 = (v6768 + v6760)
  t121 = (v6780 ^ v6778)
  t122 = (v6782 * v6778)
  t123 = (v6793 >> 0x3c)
  t124 = (v6802 >> 0x20)
  t125 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t126 = (v6811 ^ v6789)
  t127 = (v6830 * v6778)
  t128 = (v6843 ^ v6841)
  t129 = (v6845 * v6841)
  t130 = (v6856 >> 0x3c)
  t131 = (v6865 >> 0x20)
  t132 = (v6867 >> (zext<64>(extract<7:0>(v6858)) & 0x3f))
  t133 = (v6874 ^ v6852)
  t134 = (v6881 * v6841)
  t135 = (v6837 ^ v6888)
  t136 = (v6901 ^ v6899)
  t137 = (v6903 * v6899)
  t138 = (v6914 >> 0x3c)
  t139 = (v6923 >> 0x20)
  t140 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
  t141 = (v6939 ^ v6892)
  t142 = (v6932 ^ v6910)
  t143 = (v6948 * v6899)
  t144 = (v6955 ^ v6888)
  t145 = (v6966 ^ v6959)
  t146 = (v6968 | v6941)
  t147 = (v6984 ^ v6982)
  t148 = (v6988 * v6982)
  t149 = (v6999 >> 0x3c)
  t150 = (v7008 >> 0x20)
  t151 = (v7010 >> (zext<64>(extract<7:0>(v7001)) & 0x3f))
  t152 = (v7017 ^ v6995)
  t153 = (v7024 * v6982)
  t154 = (v7031 ^ v6888)
  t155 = (v7042 ^ v7035)
  t156 = (v7044 | v6975)
  t157 = concat(0x0, ((v7116 == 1) ? 0x1 : 0x0))
  t158 = (v7128 ^ v7126)
  t159 = (v7130 * v7126)
  t160 = (v7141 >> 0x3c)
  t161 = (v7150 >> 0x20)
  t162 = (v7152 >> (zext<64>(extract<7:0>(v7143)) & 0x3f))
  t163 = (v7159 ^ v7137)
  t164 = (v7186 * v7126)
  t165 = (v7193 ^ v6888)
  t166 = (v7233 + v7225)
  t167 = (v7466 & v7462)
  t168 = (v7500 >> 0x15)
  t169 = (v7504 & v7462)
  t170 = (v7663 >> 0x2a)
  t171 = zext<?>(v7672)
  t172 = zext<?>(v7690)
  t173 = zext<?>(v7697)
  t174 = (v7749 >> 0x2a)
  t175 = zext<?>(v7772)
  t176 = (v7747 >> 0x29)
  t177 = (v7605 & v7704)
  t178 = zext<?>(v7953)
  t179 = (v7964 & v7962)
  t180 = zext<?>(v7981)
  t181 = (v7982 << 0x2a)
  t182 = zext<?>(v8022)
  t183 = (v7997 | v7966)
  t184 = zext<?>(v8046)
  t185 = zext<?>(v8073)
  t186 = zext<?>(v8081)
  t187 = zext<?>(v8127)
  t188 = zext<?>(v8145)
  t189 = zext<?>(v8153)
  t190 = (v8158 * v8154)
  t191 = -(v8166)
  t192 = (v8187 - v8164)
  t193 = (v8137 + v8218)
  t194 = (v8160 + v8218)
  t195 = (v8259 >> 0x20)
  t196 = (v8261 + v8218)
  t197 = (v8425 + v3344)
  t198 = zext<?>(v8502)
  t199 = zext<?>(v8505)
  t200 = zext<?>(v8513)
  t201 = zext<?>(v8524)
  t202 = zext<?>(v8529)
  t203 = zext<?>(v8537)
  t204 = zext<?>(v8546)
  t205 = zext<?>(v8555)
  t206 = zext<?>(v8564)
  t207 = (v8574 >> 0x17)
  t208 = (v8583 >> 0x16)
  t209 = zext<?>(v8592)
  t210 = concat(0x0, ((v8609 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v8626) & ~(v8630)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v8634)
  t213 = zext<?>(v8645)
  t214 = zext<?>(v8650)
  t215 = zext<?>(v8658)
  t216 = zext<?>(v8667)
  t217 = zext<?>(v8678)
  t218 = (v8668 << 0x17)
  t219 = (v8686 | v8565)
  t220 = (v8700 >> 0x2e)
  t221 = (v8500 >> 0x2d)
  t222 = zext<?>(v8716)
  t223 = concat(0x0, ((v8736 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8740)
  t225 = concat(0x0, ((v8759 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v8767)
  t227 = zext<?>(v8775)
  t228 = zext<?>(v8784)
  t229 = concat(0x0, ((v8805 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8809)
  t231 = concat(0x0, (((~(v8826) & ~(v8830)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v8860)
  t233 = zext<?>(v8868)
  t234 = zext<?>(v8877)
  t235 = zext<?>(v8886)
  t236 = zext<?>(v8895)
  t237 = (v8896 << 0x2e)
  t238 = (v8693 & v8911)
  t239 = (v8913 | v8904)
  t240 = (v8949 + v8920)
  t241 = concat(extract<63:8>(v8717), 0x1)
  t242 = concat(0x7fff001ff0, ((v7116 == 0) ? 0x1 : 0x0))
  t243 = concat(0x7fff001ff0, (((v7116 == 0) ? 0x1 : 0x0) | 0x1))
  t244 = concat(0x7fff001ff0, ((((v7116 == 0) ? 0x1 : 0x0) | 0x1) & 0xc9))
  t245 = (v9059 - v9061)
  t246 = zext<?>(v9072)
  t247 = (v9063 * v9079)
  t248 = (v9105 - v9061)
  t249 = (v9112 - v9097)
  t250 = (v9128 + v9120)
  t251 = (v9097 + v9061)
  t252 = (v9188 + v9212)
  t253 = (v9274 - v9276)
  t254 = (v9278 * v9286)
  t255 = (v9304 + v9276)
  t256 = concat(0x0, ((v6666 == 0) ? 0x1 : 0x0))
  t257 = concat(0x0, (((v6666 == 0) ? 0x1 : 0x0) | 0x1))
  t258 = concat(0x0, ((((v6666 == 0) ? 0x1 : 0x0) | 0x1) & 0xc9))
  t259 = (v9381 + v9348)
  t260 = zext<?>(v9392)
  t261 = (v9395 * v9383)
  t262 = (v9406 >> 0x2e)
  t263 = zext<?>(v9417)
  t264 = zext<?>(v9420)
  t265 = zext<?>(v9428)
  t266 = zext<?>(v9437)
  t267 = zext<?>(v9446)
  t268 = (v9408 & v9455)
  t269 = (v9348 - v9402)
  t270 = (v9464 + v9457)
  t271 = (v9447 << 0x2e)
  t272 = (v9472 + v9480)
  t273 = (v9495 + v9402)
  t274 = (v9511 + v9503)
  t275 = -(v9548)
  t276 = zext<?>(v9576)
  t277 = (v9577 + v9568)
  t278 = (v9621 + v9613)
  t279 = (v9631 & 0xffffffffffffff00)
  t280 = (v9633 + v9568)
  t281 = zext<?>(v9649)
  t282 = (v9640 + v9650)
  t283 = (v9713 - v9715)
  t284 = (v9717 * v9725)
  t285 = (v8920 - v9715)
  t286 = (v9715 + v9727)
  t287 = (v9731 - v9727)
  t288 = (v9782 - v9789)
  t289 = (v9799 + v9791)
  t290 = (v9821 & v9823)
  t291 = (v9825 + v9825)
  t292 = (v9840 + v9823)
  t293 = (v9842 - v9832)
  t294 = (v9860 & v9862)
  t295 = (v9850 & v9862)
  t296 = (v9878 >> 0x2a)
  t297 = (v9823 >> 0x29)
  t298 = zext<?>(v9894)
  t299 = zext<?>(v9910)
  t300 = (v9852 & v9862)
  t301 = zext<?>(v9934)
  t302 = zext<?>(v9954)
  t303 = (v9955 << 0x2a)
  t304 = (v9963 | v9919)
  t305 = (v9977 - v9970)
  t306 = (v9991 - v9970)
  t307 = (v10066 - v10068)
  t308 = (v10070 * v9286)
  t309 = (v10078 + v10068)
  t310 = (v10101 - v10103)
  t311 = (v10105 * v9725)
  t312 = (v10103 + v10113)
  t313 = (v10128 - v10113)
  t314 = (v10152 + v10144)
  t315 = (v10185 - v9970)
  t316 = (v10213 - v10205)
  t317 = (v10271 - v10273)
  t318 = (v10283 + v10275)
  t319 = (v10307 - v10267)
  t320 = (v10381 + v7197)
  t321 = (v10760 * v10758)
  t322 = (v10766 >> 0x20)
  t323 = (v10775 >> 0x3c)
  t324 = (v10768 >> (zext<64>(extract<7:0>(v10777)) & 0x3f))
  t325 = (v10784 ^ v10762)
  t326 = (v10791 * v10758)
  t327 = (v10798 ^ v10674)
  t328 = (v10822 * v10802)
  t329 = (v10828 ^ v10674)
  t330 = (v10830 ^ v10824)
  t331 = (v10802 * v10756)
  t332 = (v10848 - v10844)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v3109)
  t418 = extract<55:48>(v3109)
  t419 = extract<47:40>(v3109)
  t420 = extract<39:32>(v3109)
  t421 = extract<31:24>(v3109)
  t422 = extract<23:16>(v3109)
  t423 = extract<15:8>(v3109)
  t424 = extract<63:56>(v3135)
  t425 = extract<55:48>(v3135)
  t426 = extract<47:40>(v3135)
  t427 = extract<39:32>(v3135)
  t428 = extract<31:24>(v3135)
  t429 = extract<23:16>(v3135)
  t430 = extract<15:8>(v3135)
  t431 = extract<63:56>(v3148)
  t432 = extract<55:48>(v3148)
  t433 = extract<47:40>(v3148)
  t434 = extract<39:32>(v3148)
  t435 = extract<31:24>(v3148)
  t436 = extract<23:16>(v3148)
  t437 = extract<15:8>(v3148)
  t438 = extract<63:56>(v3174)
  t439 = extract<55:48>(v3174)
  t440 = extract<47:40>(v3174)
  t441 = extract<39:32>(v3174)
  t442 = extract<31:24>(v3174)
  t443 = extract<23:16>(v3174)
  t444 = extract<15:8>(v3174)
  t445 = extract<63:56>(v3200)
  t446 = extract<55:48>(v3200)
  t447 = extract<47:40>(v3200)
  t448 = extract<39:32>(v3200)
  t449 = extract<31:24>(v3200)
  t450 = extract<23:16>(v3200)
  t451 = extract<15:8>(v3200)
  t452 = extract<63:56>(v3213)
  t453 = extract<55:48>(v3213)
  t454 = extract<47:40>(v3213)
  t455 = extract<39:32>(v3213)
  t456 = extract<31:24>(v3213)
  t457 = extract<23:16>(v3213)
  t458 = extract<15:8>(v3213)
  t459 = extract<63:56>(v3226)
  t460 = extract<55:48>(v3226)
  t461 = extract<47:40>(v3226)
  t462 = extract<39:32>(v3226)
  t463 = extract<31:24>(v3226)
  t464 = extract<23:16>(v3226)
  t465 = extract<15:8>(v3226)
  t466 = extract<63:56>(v3239)
  t467 = extract<55:48>(v3239)
  t468 = extract<47:40>(v3239)
  t469 = extract<39:32>(v3239)
  t470 = extract<31:24>(v3239)
  t471 = extract<23:16>(v3239)
  t472 = extract<15:8>(v3239)
  t473 = extract<63:56>(v3252)
  t474 = extract<55:48>(v3252)
  t475 = extract<47:40>(v3252)
  t476 = extract<39:32>(v3252)
  t477 = extract<31:24>(v3252)
  t478 = extract<23:16>(v3252)
  t479 = extract<15:8>(v3252)
  t480 = extract<63:56>(v3265)
  t481 = extract<55:48>(v3265)
  t482 = extract<47:40>(v3265)
  t483 = extract<39:32>(v3265)
  t484 = extract<31:24>(v3265)
  t485 = extract<23:16>(v3265)
  t486 = extract<15:8>(v3265)
  t487 = extract<31:0>(v2908)
  t488 = extract<63:56>(v3625)
  t489 = extract<55:48>(v3625)
  t490 = extract<47:40>(v3625)
  t491 = extract<39:32>(v3625)
  t492 = extract<31:24>(v3625)
  t493 = extract<23:16>(v3625)
  t494 = extract<15:8>(v3625)
  t495 = (extract<31:0>(v3109) * 0x4c686ba3)
  t496 = (0x26931dd4 & v4182)
  t497 = extract<31:0>((v3971 + v4183))
  t498 = (v4197 - v4189)
  t499 = (v4202 - v4189)
  t500 = extract<63:56>(v4183)
  t501 = extract<55:48>(v4183)
  t502 = extract<47:40>(v4183)
  t503 = extract<39:32>(v4183)
  t504 = extract<31:24>(v4182)
  t505 = extract<23:16>(v4182)
  t506 = extract<15:8>(v4182)
  t507 = (v4182 & 0x3ffff)
  t508 = (v4197 & 0x3ffff)
  t509 = (v4211 & 0x3ffff)
  t510 = (v4182 >> 0x12)
  t511 = (v4189 >> 0x11)
  t512 = (v4243 - v4251)
  t513 = (v4243 - v4235)
  t514 = (extract<31:0>(v4310) - extract<31:0>(v4294))
  t515 = (v4318 << 0x12)
  t516 = (v4327 | v4251)
  t517 = extract<31:24>(v4335)
  t518 = extract<23:16>(v4335)
  t519 = extract<15:8>(v4335)
  t520 = extract<63:56>(v4744)
  t521 = extract<55:48>(v4744)
  t522 = extract<47:40>(v4744)
  t523 = extract<39:32>(v4744)
  t524 = extract<31:24>(v4744)
  t525 = extract<23:16>(v4744)
  t526 = extract<15:8>(v4744)
  t527 = extract<63:56>(v4808)
  t528 = extract<55:48>(v4808)
  t529 = extract<47:40>(v4808)
  t530 = extract<39:32>(v4808)
  t531 = extract<31:24>(v4808)
  t532 = extract<23:16>(v4808)
  t533 = extract<15:8>(v4808)
  t534 = extract<31:0>(v4876)
  t535 = (v4878 & 0x7fffff)
  t536 = extract<31:0>((0x10 + v4876))
  t537 = (v4891 & 0x7fffff)
  t538 = extract<63:56>(v4876)
  t539 = extract<55:48>(v4876)
  t540 = extract<47:40>(v4876)
  t541 = extract<39:32>(v4876)
  t542 = extract<31:24>(v4876)
  t543 = extract<23:16>(v4876)
  t544 = extract<15:8>(v4876)
  t545 = extract<31:0>(v4917)
  t546 = (v4924 & 0x7fffff)
  t547 = (v4894 - v4883)
  t548 = (extract<31:0>(v4917) + zext<?>(v4937))
  t549 = (v4943 & 0x7fffff)
  t550 = (v4968 - v4927)
  t551 = (extract<31:0>(v4978) + zext<?>(v4987))
  t552 = zext<?>(v4818)
  t553 = extract<31:0>(v5108)
  t554 = (v5110 & 0x7fffff)
  t555 = extract<31:0>((0x10 + v5108))
  t556 = (v5123 & 0x7fffff)
  t557 = extract<63:56>(v5108)
  t558 = extract<55:48>(v5108)
  t559 = extract<47:40>(v5108)
  t560 = extract<39:32>(v5108)
  t561 = extract<31:24>(v5108)
  t562 = extract<23:16>(v5108)
  t563 = extract<15:8>(v5108)
  t564 = extract<31:0>(v5149)
  t565 = (v5156 & 0x7fffff)
  t566 = (v5126 - v5115)
  t567 = (extract<31:0>(v5149) + zext<?>(v5169))
  t568 = (v5175 & 0x7fffff)
  t569 = (v5200 - v5159)
  t570 = (extract<31:0>(v5210) + zext<?>(v5219))
  t571 = extract<31:0>(v5268)
  t572 = extract<31:0>(v5278)
  t573 = ((((v4818 >> 0x3) + 0x4) & 0x7) - ((v4818 >> 0x3) & 0x7))
  t574 = ((((v4818 & 0x7) | (((v4818 >> 0x3) + 0x4) << 0x3)) & 0x3f) | ((((v4818 >> 0x6) - zext<?>(v5351)) + zext<?>(v5363)) << 0x6))
  t575 = ((v6666 == 0) ? 0x1 : 0x0)
  t576 = ((v7116 == 0) ? 0x1 : 0x0)
  t577 = extract<63:56>(v7197)
  t578 = extract<55:48>(v7197)
  t579 = extract<47:40>(v7197)
  t580 = extract<39:32>(v7197)
  t581 = extract<31:24>(v7197)
  t582 = extract<23:16>(v7197)
  t583 = extract<15:8>(v7197)
  t584 = extract<63:56>(v7605)
  t585 = extract<55:48>(v7605)
  t586 = extract<47:40>(v7605)
  t587 = extract<39:32>(v7605)
  t588 = extract<31:24>(v7605)
  t589 = extract<23:16>(v7605)
  t590 = extract<15:8>(v7605)
  t591 = extract<63:56>(v7644)
  t592 = extract<55:48>(v7644)
  t593 = extract<47:40>(v7644)
  t594 = extract<39:32>(v7644)
  t595 = extract<31:24>(v7644)
  t596 = extract<23:16>(v7644)
  t597 = extract<15:8>(v7644)
  t598 = (0x1fffff & extract<31:0>(v7665))
  t599 = extract<31:0>(v7511)
  t600 = extract<31:0>(v7665)
  t601 = extract<63:56>((v7605 & v7704))
  t602 = extract<55:48>((v7605 & v7704))
  t603 = extract<47:40>((v7605 & v7704))
  t604 = extract<39:32>((v7605 & v7704))
  t605 = extract<31:24>((v7605 & v7704))
  t606 = extract<23:16>((v7605 & v7704))
  t607 = extract<15:8>((v7605 & v7704))
  t608 = (v7697 >> 0x15)
  t609 = (extract<31:0>(v7751) + zext<?>(v7947))
  t610 = (v7943 - v7966)
  t611 = (v7953 - zext<?>(v7975))
  t612 = (v4182 << 0x1d)
  t613 = (v8022 ^ v4182)
  t614 = (v8046 >> 0x1)
  t615 = (v8073 ^ v8046)
  t616 = (v8081 << 0x15)
  t617 = (v8127 ^ v8081)
  t618 = extract<63:56>(v8168)
  t619 = extract<55:48>(v8168)
  t620 = extract<47:40>(v8168)
  t621 = extract<39:32>(v8168)
  t622 = extract<31:24>(v8168)
  t623 = extract<23:16>(v8168)
  t624 = extract<15:8>(v8168)
  t625 = extract<63:56>(v8164)
  t626 = extract<55:48>(v8164)
  t627 = extract<47:40>(v8164)
  t628 = extract<39:32>(v8164)
  t629 = extract<31:24>(v8164)
  t630 = extract<23:16>(v8164)
  t631 = extract<15:8>(v8164)
  t632 = extract<63:56>(v8427)
  t633 = extract<55:48>(v8427)
  t634 = extract<47:40>(v8427)
  t635 = extract<39:32>(v8427)
  t636 = extract<31:24>(v8427)
  t637 = extract<23:16>(v8427)
  t638 = extract<15:8>(v8427)
  t639 = extract<31:0>(v8500)
  t640 = (v8502 & 0x351349)
  t641 = (v8505 + v8505)
  t642 = extract<31:0>((v8500 + v8522))
  t643 = (v8524 & 0x7fffff)
  t644 = -(v8513)
  t645 = (v8537 + extract<31:0>(v8500))
  t646 = (v8546 + 0x751349)
  t647 = (v8555 & 0x7fffff)
  t648 = (extract<31:0>(v8585) & 0x4b8a83)
  t649 = (v8529 - 0x751349)
  t650 = (v8564 - v8529)
  t651 = (extract<31:0>(v8576) + extract<31:0>(v8615))
  t652 = extract<31:0>((v8635 + v8643))
  t653 = (v8645 & 0x7fffff)
  t654 = (v8645 - v8592)
  t655 = (v8658 - extract<31:0>(v8632))
  t656 = (v8667 & 0x7fffff)
  t657 = (extract<31:0>(v8709) & 0x18a81)
  t658 = (v8634 & 0x7fffff)
  t659 = (extract<31:0>(v8738) & extract<31:0>(v8615))
  t660 = (v8650 - 0x65c541)
  t661 = (extract<31:0>(v8765) | v8740)
  t662 = (v8592 + extract<31:0>(v8632))
  t663 = -(v8775)
  t664 = (v8784 & 0x7fffff)
  t665 = (extract<31:0>(v8807) & extract<31:0>(v8632))
  t666 = (v8678 - v8650)
  t667 = extract<63:56>(v8409)
  t668 = extract<55:48>(v8409)
  t669 = extract<47:40>(v8409)
  t670 = extract<39:32>(v8409)
  t671 = extract<31:24>(v8409)
  t672 = extract<23:16>(v8409)
  t673 = extract<15:8>(v8409)
  t674 = (extract<31:0>(v8858) | v8809)
  t675 = (v8860 + v8716)
  t676 = (v8767 + extract<31:0>(v8702))
  t677 = (v8877 - v8868)
  t678 = (v8886 + 0x2c540)
  t679 = ((((v7116 == 0) ? 0x1 : 0x0) | 0x1) & 0xc9)
  t680 = zext<?>(v9071)
  t681 = extract<63:56>(v9079)
  t682 = extract<55:48>(v9079)
  t683 = extract<47:40>(v9079)
  t684 = extract<39:32>(v9079)
  t685 = extract<31:24>(v9072)
  t686 = extract<23:16>(v9072)
  t687 = extract<15:8>(v9072)
  t688 = extract<63:56>(v9150)
  t689 = extract<55:48>(v9150)
  t690 = extract<47:40>(v9150)
  t691 = extract<39:32>(v9150)
  t692 = extract<31:24>(v9150)
  t693 = extract<23:16>(v9150)
  t694 = extract<15:8>(v9150)
  t695 = extract<63:56>(v9286)
  t696 = extract<55:48>(v9286)
  t697 = extract<47:40>(v9286)
  t698 = extract<39:32>(v9286)
  t699 = extract<63:56>(v9308)
  t700 = extract<55:48>(v9308)
  t701 = extract<47:40>(v9308)
  t702 = extract<39:32>(v9308)
  t703 = extract<31:24>(v9308)
  t704 = extract<23:16>(v9308)
  t705 = extract<15:8>(v9308)
  t706 = ((((v6666 == 0) ? 0x1 : 0x0) | 0x1) & 0xc9)
  t707 = zext<?>(v9391)
  t708 = extract<31:0>(v9410)
  t709 = (v9417 | 0x3)
  t710 = -(v9420)
  t711 = (extract<31:0>(v9410) + v9428)
  t712 = (v9437 + 0x3)
  t713 = extract<63:56>(v9527)
  t714 = extract<55:48>(v9527)
  t715 = extract<47:40>(v9527)
  t716 = extract<39:32>(v9527)
  t717 = extract<31:24>(v9527)
  t718 = extract<23:16>(v9527)
  t719 = extract<15:8>(v9527)
  t720 = (extract<31:0>(v3252) * 0xfda149c1)
  t721 = zext<?>(v9648)
  t722 = extract<63:56>(v9694)
  t723 = extract<55:48>(v9694)
  t724 = extract<47:40>(v9694)
  t725 = extract<39:32>(v9694)
  t726 = extract<31:24>(v9694)
  t727 = extract<23:16>(v9694)
  t728 = extract<15:8>(v9694)
  t729 = extract<63:56>(v9759)
  t730 = extract<55:48>(v9759)
  t731 = extract<47:40>(v9759)
  t732 = extract<39:32>(v9759)
  t733 = extract<31:24>(v9759)
  t734 = extract<23:16>(v9759)
  t735 = extract<15:8>(v9759)
  t736 = (extract<31:0>(v9887) & 0x2a8491)
  t737 = (v9871 - v9864)
  t738 = (extract<31:0>(v9880) + zext<?>(v9904))
  t739 = (v9871 - v9919)
  t740 = (v9910 - (v9894 + zext<?>(v9928)))
  t741 = extract<63:56>(v9813)
  t742 = extract<55:48>(v9813)
  t743 = extract<47:40>(v9813)
  t744 = extract<39:32>(v9813)
  t745 = extract<31:24>(v9813)
  t746 = extract<23:16>(v9813)
  t747 = extract<15:8>(v9813)
  t748 = (v9934 + 0x154248)
  t749 = extract<63:56>(v10045)
  t750 = extract<55:48>(v10045)
  t751 = extract<47:40>(v10045)
  t752 = extract<39:32>(v10045)
  t753 = extract<31:24>(v10045)
  t754 = extract<23:16>(v10045)
  t755 = extract<15:8>(v10045)
  t756 = extract<63:56>(v10082)
  t757 = extract<55:48>(v10082)
  t758 = extract<47:40>(v10082)
  t759 = extract<39:32>(v10082)
  t760 = extract<31:24>(v10082)
  t761 = extract<23:16>(v10082)
  t762 = extract<15:8>(v10082)
  t763 = extract<63:56>(v10166)
  t764 = extract<55:48>(v10166)
  t765 = extract<47:40>(v10166)
  t766 = extract<39:32>(v10166)
  t767 = extract<31:24>(v10166)
  t768 = extract<23:16>(v10166)
  t769 = extract<15:8>(v10166)
  t770 = extract<63:56>(v10321)
  t771 = extract<55:48>(v10321)
  t772 = extract<47:40>(v10321)
  t773 = extract<39:32>(v10321)
  t774 = extract<31:24>(v10321)
  t775 = extract<23:16>(v10321)
  t776 = extract<15:8>(v10321)
  t777 = extract<63:56>(v10638)
  t778 = extract<55:48>(v10638)
  t779 = extract<47:40>(v10638)
  t780 = extract<39:32>(v10638)
  t781 = extract<31:24>(v10638)
  t782 = extract<23:16>(v10638)
  t783 = extract<15:8>(v10638)
  t784 = extract<63:56>(v10670)
  t785 = extract<55:48>(v10670)
  t786 = extract<47:40>(v10670)
  t787 = extract<39:32>(v10670)
  t788 = extract<31:24>(v10670)
  t789 = extract<23:16>(v10670)
  t790 = extract<15:8>(v10670)
  t791 = extract<63:56>(v10668)
  t792 = extract<55:48>(v10668)
  t793 = extract<47:40>(v10668)
  t794 = extract<39:32>(v10668)
  t795 = extract<31:24>(v10668)
  t796 = extract<23:16>(v10668)
  t797 = extract<15:8>(v10668)
  t798 = extract<63:56>(v10754)
  t799 = extract<55:48>(v10754)
  t800 = extract<47:40>(v10754)
  t801 = extract<39:32>(v10754)
  t802 = extract<31:24>(v10754)
  t803 = extract<23:16>(v10754)
  t804 = extract<15:8>(v10754)
  t805 = extract<7:0>(v10850)
  t806 = (0x2 * extract<7:0>(v10850))
  t807 = (0x3 * extract<7:0>(v10850))
  t808 = (0x4 * extract<7:0>(v10850))
  t809 = (0x5 * extract<7:0>(v10850))
  t810 = (0x6 * extract<7:0>(v10850))
  t811 = (0x7 * extract<7:0>(v10850))
  t812 = (0x8 * extract<7:0>(v10850))
  t813 = (0x9 * extract<7:0>(v10850))
  t814 = (0xa * extract<7:0>(v10850))
  t815 = (0xb * extract<7:0>(v10850))
  t816 = (0xc * extract<7:0>(v10850))
  t817 = (0xd * extract<7:0>(v10850))
  t818 = (0xe * extract<7:0>(v10850))
  t819 = (0xf * extract<7:0>(v10850))
  t820 = (0x10 * extract<7:0>(v10850))
  t821 = (0x11 * extract<7:0>(v10850))
  t822 = (0x12 * extract<7:0>(v10850))
  t823 = (0x13 * extract<7:0>(v10850))
  t824 = (0x14 * extract<7:0>(v10850))
  t825 = (0x15 * extract<7:0>(v10850))
  t826 = (0x16 * extract<7:0>(v10850))
  t827 = (0x17 * extract<7:0>(v10850))
  t828 = (0x18 * extract<7:0>(v10850))
  t829 = (0x19 * extract<7:0>(v10850))
  t830 = (0x1a * extract<7:0>(v10850))
  t831 = (0x1b * extract<7:0>(v10850))
  t832 = (0x1c * extract<7:0>(v10850))
  t833 = (0x1d * extract<7:0>(v10850))
  t834 = (0x1e * extract<7:0>(v10850))
  t835 = (0x1f * extract<7:0>(v10850))
  t836 = (0x20 * extract<7:0>(v10850))
  t837 = (0x21 * extract<7:0>(v10850))
  t838 = (0x22 * extract<7:0>(v10850))
  t839 = (0x23 * extract<7:0>(v10850))
  t840 = (0x24 * extract<7:0>(v10850))
  t841 = (0x25 * extract<7:0>(v10850))
  t842 = (0x26 * extract<7:0>(v10850))
  t843 = (0x27 * extract<7:0>(v10850))
  t844 = (0x28 * extract<7:0>(v10850))
  t845 = (0x29 * extract<7:0>(v10850))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ecbc5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e99656: mov rbp, rsp
    rbp = v2770;

    // 0x140e99660: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e99668: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140e99693: mov rdx, rcx
    rdx = v2827;

    // 0x140e996a1: mov rcx, r11
    rcx = v2792;

    // 0x140e996b7: mov r10, rcx
    r10 = v2846;

    // 0x140e996dc: setb dil
    rdi = t1;

    // 0x140e996f6: mov rsi, rdx
    rsi = v2931;

    // 0x140e99709: sub rdx, rcx
    rdx = v2944;

    // 0x140e9971d: mov r8, rsi
    r8 = v2933;

    // 0x140e99720: add rax, rcx
    rax = v2894;

    // 0x140e9976c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e9977b: mov r13, r8
    r13 = v2974;

    // 0x140e99782: add rcx, rsi
    rcx = v3041;

    // 0x140e99785: lea rdx, [rax + rbp]
    rdx = v2782;

    // 0x140e99797: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140e997ac: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140e997b5: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140e997c4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140e997d3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140e997e2: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140e997ee: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140e997fd: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140e9980c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e9981b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140e9982a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140e99836: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140e99845: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x140e9984e: mov rsi, r11
    rsi = v2792;

    // 0x140e99851: mov rax, r11
    rax = v2792;

    // 0x140e99882: mov r8, rcx
    r8 = v3344;

    // 0x140e998a0: mov rdx, r10
    rdx = v3374;

    // 0x140e998a6: mov rcx, rdx
    rcx = v3378;

    // 0x140e998a9: mov r11, rdx
    r11 = v3378;

    // 0x140e998c0: mov ecx, edi
    rcx = t2;

    // 0x140e998c2: or cl, bl
    rcx = t3;

    // 0x140e998c7: imul rdx, rcx
    rdx = v3411;

    // 0x140e998ce: mov rdi, rsi
    rdi = v3291;

    // 0x140e998e2: mov rax, qword ptr [rdx + rax]
    rax = v3079;

    // 0x140e998fa: mov rdx, r11
    rdx = v3388;

    // 0x140e9990d: imul rsi, rcx
    rsi = v3500;

    // 0x140e99921: mov rax, qword ptr [rcx + rax]
    rax = v3079;

    // 0x140e99939: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x140e99961: sub rax, rcx
    rax = v3585;

    // 0x140e99971: add rcx, r10
    rcx = v3374;

    // 0x140e99978: mov rax, qword ptr [rdx + rcx]
    rax = v3079;

    // 0x140e9997c: add r9, r8
    r9 = t4;

    // 0x140e999a9: mov r11, rax
    r11 = v3623;

    // 0x140e999ac: mov r13, rax
    r13 = v3623;

    // 0x140e999ba: mov rdx, rcx
    rdx = v3646;

    // 0x140e999f4: mov r9, rcx
    r9 = v3646;

    // 0x140e99a2e: mov r13, r10
    r13 = v3374;

    // 0x140e99a44: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x140e99a71: sub rax, r11
    rax = v3939;

    // 0x140e99a85: mov r10, r13
    r10 = v3868;

    // 0x140e99a8c: add r11, r13
    r11 = v3868;

    // 0x140e99a93: mov r13, rbx
    r13 = v3001;

    // 0x140e99a96: mov r11, qword ptr [r14 + r11]
    r11 = v3079;

    // 0x140e99aa5: mov r14, r11
    r14 = v3987;

    // 0x140e99aa8: mov r12, r11
    r12 = v3987;

    // 0x140e99ace: mov rdx, r12
    rdx = v4002;

    // 0x140e99b0c: imul r11d, dword ptr [rbp - 0x30], 0x4c686ba3
    r11 = t5;

    // 0x140e99b17: and edx, r11d
    rdx = t6;

    // 0x140e99b1a: lea ecx, [r8 + r11]
    rcx = t7;

    // 0x140e99b1e: mov esi, ecx
    rsi = t7;

    // 0x140e99b20: sub ecx, edx
    rcx = t8;

    // 0x140e99b22: sub ecx, edx
    rcx = t9;

    // 0x140e99b29: mov r9d, r11d
    r9 = t5;

    // 0x140e99b33: and r9d, edi
    r9 = t10;

    // 0x140e99b36: and esi, edi
    rsi = t11;

    // 0x140e99b38: and ecx, edi
    rcx = t12;

    // 0x140e99b42: shr r11d, 0x12
    r11 = t13;

    // 0x140e99b46: shr edx, 0x11
    rdx = t14;

    // 0x140e99b4b: adc dx, 0
    rdx = t15;

    // 0x140e99b52: adc r11w, r8w
    r11 = t16;

    // 0x140e99b56: sub r11d, edx
    r11 = t17;

    // 0x140e99b59: shl r11d, 0x12
    r11 = t18;

    // 0x140e99b5d: or r11d, ecx
    r11 = t19;

    // 0x140e99b67: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3291;

    // 0x140e99b7e: mov r15, rdx
    r15 = v4347;

    // 0x140e99bab: mov rdi, rcx
    rdi = v4397;

    // 0x140e99bae: mov rdx, rcx
    rdx = v4397;

    // 0x140e99bb1: xor rdi, r9
    rdi = v4401;

    // 0x140e99bb8: mov rcx, rdi
    rcx = v4414;

    // 0x140e99bbf: mov rsi, rdi
    rsi = v4414;

    // 0x140e99bd6: mov r14, rdx
    r14 = v4405;

    // 0x140e99bd9: xor r14, rdi
    r14 = v4450;

    // 0x140e99be0: mov rcx, r14
    rcx = v4461;

    // 0x140e99be7: mov rbx, r14
    rbx = v4461;

    // 0x140e99c09: mov r9, rdx
    r9 = v4405;

    // 0x140e99c10: xor r9, rdi
    r9 = v4512;

    // 0x140e99c17: mov rcx, r9
    rcx = v4534;

    // 0x140e99c1e: mov r14, r9
    r14 = v4534;

    // 0x140e99c50: mov rsi, r12
    rsi = v4343;

    // 0x140e99c6a: mov r14, rdx
    r14 = v4405;

    // 0x140e99c6d: xor r14, rdi
    r14 = v4636;

    // 0x140e99c74: mov rcx, r14
    rcx = v4647;

    // 0x140e99c7b: mov r12, r14
    r12 = v4647;

    // 0x140e99caf: mov rdi, rax
    rdi = v4715;

    // 0x140e99cb2: add r8, rsi
    r8 = v4612;

    // 0x140e99cb5: mov rax, r8
    rax = v4728;

    // 0x140e99cc6: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t20;

    // 0x140e99cdc: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x140e99cf7: mov r15, rdi
    r15 = v4726;

    // 0x140e99cfa: add rax, rsi
    rax = v4612;

    // 0x140e99cfd: mov rcx, rax
    rcx = v4794;

    // 0x140e99d04: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3239;

    // 0x140e99d1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x140e99d30: mov r12, qword ptr [rbp - 0x18]
    r12 = v2974;

    // 0x140e99d38: sub r8, rdi
    r8 = v4728;

    // 0x140e99d3b: add rdi, r10
    rdi = v3969;

    // 0x140e99d42: mov r9, qword ptr [r8 + rdi]
    r9 = v4808;

    // 0x140e99d46: mov edi, r9d
    rdi = t21;

    // 0x140e99d4f: and edi, r11d
    rdi = t22;

    // 0x140e99d52: lea ecx, [r9 + 0x10]
    rcx = t23;

    // 0x140e99d56: and ecx, r11d
    rcx = t24;

    // 0x140e99d59: mov r8, r9
    r8 = v4876;

    // 0x140e99d5c: mov rbx, r9
    rbx = v4876;

    // 0x140e99d66: shr r8, 0x17
    r8 = t25;

    // 0x140e99d6a: mov r9d, r8d
    r9 = t26;

    // 0x140e99d6d: and r9d, r11d
    r9 = t27;

    // 0x140e99d72: adc r8d, 0
    r8 = t28;

    // 0x140e99d76: mov edi, r8d
    rdi = t28;

    // 0x140e99d79: shl r8, 0x17
    r8 = t29;

    // 0x140e99d7d: or rcx, r8
    rcx = t30;

    // 0x140e99d80: and edi, r11d
    rdi = t31;

    // 0x140e99d83: mov r8, rbx
    r8 = v4904;

    // 0x140e99d86: shr r8, 0x2e
    r8 = t32;

    // 0x140e99d8d: adc r8d, 0
    r8 = t33;

    // 0x140e99d91: shl r8, 0x2e
    r8 = t34;

    // 0x140e99d9f: and rcx, r11
    rcx = t35;

    // 0x140e99da9: sub rcx, rdi
    rcx = t36;

    // 0x140e99dac: add rcx, r8
    rcx = t37;

    // 0x140e99dd0: add rcx, rsi
    rcx = v4612;

    // 0x140e99dd7: mov rdx, r10
    rdx = v3969;

    // 0x140e99dda: movzx ecx, byte ptr [rcx + r10]
    rcx = t38;

    // 0x140e99de3: sub rax, r8
    rax = v4794;

    // 0x140e99de6: add r8, r10
    r8 = v3969;

    // 0x140e99ded: mov r9, qword ptr [rax + r8]
    r9 = v4808;

    // 0x140e99df1: mov edi, r9d
    rdi = t39;

    // 0x140e99df9: and edi, ebx
    rdi = t40;

    // 0x140e99dfb: lea eax, [r9 + 0x10]
    rax = t41;

    // 0x140e99dff: and eax, ebx
    rax = t42;

    // 0x140e99e01: mov r8, r9
    r8 = v5108;

    // 0x140e99e04: mov r14, r9
    r14 = v5108;

    // 0x140e99e0e: shr r8, 0x17
    r8 = t43;

    // 0x140e99e12: mov r9d, r8d
    r9 = t44;

    // 0x140e99e15: and r9d, ebx
    r9 = t45;

    // 0x140e99e1a: adc r8d, 0
    r8 = t46;

    // 0x140e99e1e: mov edi, r8d
    rdi = t46;

    // 0x140e99e21: shl r8, 0x17
    r8 = t47;

    // 0x140e99e25: or rax, r8
    rax = t48;

    // 0x140e99e28: and edi, ebx
    rdi = t49;

    // 0x140e99e2a: mov r8, r14
    r8 = v5136;

    // 0x140e99e2d: shr r8, 0x2e
    r8 = t50;

    // 0x140e99e34: adc r8d, 0
    r8 = t51;

    // 0x140e99e38: shl r8, 0x2e
    r8 = t52;

    // 0x140e99e3c: and rax, r11
    rax = t53;

    // 0x140e99e46: sub rax, r14
    rax = t54;

    // 0x140e99e49: add rax, r8
    rax = t55;

    // 0x140e99e4c: mov edi, ecx
    rdi = t38;

    // 0x140e99e4e: shr dil, 3
    rdi = t56;

    // 0x140e99e52: mov r8d, edi
    r8 = t57;

    // 0x140e99e55: add dil, 4
    rdi = t58;

    // 0x140e99e59: mov r9d, edi
    r9 = t59;

    // 0x140e99e5c: shl dil, 3
    rdi = t60;

    // 0x140e99e60: mov r11d, ecx
    r11 = t38;

    // 0x140e99e63: and r11b, 7
    r11 = t61;

    // 0x140e99e67: or r11b, dil
    r11 = t62;

    // 0x140e99e6e: add rax, rsi
    rax = v4612;

    // 0x140e99e75: and r8b, 7
    r8 = t63;

    // 0x140e99e79: and r9b, 7
    r9 = t64;

    // 0x140e99e7d: mov edi, ecx
    rdi = t38;

    // 0x140e99e7f: shr dil, 6
    rdi = t65;

    // 0x140e99e87: sbb dil, 0
    rdi = t66;

    // 0x140e99e8e: adc dil, 0
    rdi = t67;

    // 0x140e99e92: shl dil, 6
    rdi = t68;

    // 0x140e99e96: and r11b, 0x3f
    r11 = t69;

    // 0x140e99e9a: or r11b, dil
    r11 = t70;

    // 0x140e99eaf: mov r10, qword ptr [rbp - 0x48]
    r10 = v2794;

    // 0x140e99eb6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2846;

    // 0x140e99eca: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3161;

    // 0x140e99ed1: mov rax, r9
    rax = v5437;

    // 0x140e99ef4: mov r11, r12
    r11 = v4850;

    // 0x140e99efb: mov rdi, rsi
    rdi = v4612;

    // 0x140e99efe: sub rdi, rcx
    rdi = v5482;

    // 0x140e99f05: add r8, rdi
    r8 = v5484;

    // 0x140e99f08: add rcx, rdx
    rcx = v5079;

    // 0x140e99f0f: mov rcx, qword ptr [r8 + rcx]
    rcx = t71;

    // 0x140e99f2a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3148;

    // 0x140e99f31: sub rdi, rdx
    rdi = t72;

    // 0x140e99f34: mov r12, qword ptr [rbp - 0x38]
    r12 = v2827;

    // 0x140e99f3c: sub rcx, rdi
    rcx = v5538;

    // 0x140e99f4c: add rdx, rdi
    rdx = v5079;

    // 0x140e99f4f: sub rsi, rdi
    rsi = v4612;

    // 0x140e99f73: mov rdi, r15
    rdi = v4792;

    // 0x140e99f7a: add rax, rsi
    rax = v5588;

    // 0x140e99f81: mov rbx, r11
    rbx = v5476;

    // 0x140e99f84: add rdx, r8
    rdx = v5580;

    // 0x140e99f87: sub rax, r8
    rax = v5640;

    // 0x140e99f8e: mov r8, qword ptr [rax + rdx]
    r8 = t71;

    // 0x140e99fb3: mov r15, r10
    r15 = v5408;

    // 0x140e99ff1: mov r10, qword ptr [rbp - 0x40]
    r10 = v3378;

    // 0x140e9a003: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3291;

    // 0x140e9a00a: sub rcx, rax
    rcx = v5790;

    // 0x140e9a00d: add rcx, rsi
    rcx = v5798;

    // 0x140e9a010: sub r10, rax
    r10 = v5764;

    // 0x140e9a016: add r11, rax
    r11 = v5822;

    // 0x140e9a019: mov rax, r10
    rax = v5814;

    // 0x140e9a020: sub rcx, rax
    rcx = v5806;

    // 0x140e9a023: add r11, rax
    r11 = v5830;

    // 0x140e9a02a: add r11, rcx
    r11 = v5852;

    // 0x140e9a045: mov rsi, r8
    rsi = v5674;

    // 0x140e9a048: sub rsi, rcx
    rsi = t73;

    // 0x140e9a055: add rdi, rsi
    rdi = t74;

    // 0x140e9a06c: sub rsi, rdi
    rsi = v5923;

    // 0x140e9a07c: add rdi, rcx
    rdi = v5892;

    // 0x140e9a090: add rcx, rax
    rcx = v5963;

    // 0x140e9a0a4: mov r14, qword ptr [rbp - 0x78]
    r14 = v3187;

    // 0x140e9a0a8: mov rsi, r14
    rsi = v5996;

    // 0x140e9a0ab: xor rsi, rax
    rsi = v5994;

    // 0x140e9a0b2: mov rcx, rsi
    rcx = v6007;

    // 0x140e9a0b9: mov r10, rsi
    r10 = v6007;

    // 0x140e9a0cd: mov r8, r14
    r8 = v5996;

    // 0x140e9a0d0: xor r8, rdi
    r8 = v6036;

    // 0x140e9a0d7: mov rcx, r8
    rcx = v6047;

    // 0x140e9a0de: mov r9, r8
    r9 = v6047;

    // 0x140e9a110: mov rdi, r14
    rdi = v5996;

    // 0x140e9a113: xor rdi, rax
    rdi = v6115;

    // 0x140e9a11a: mov rcx, rdi
    rcx = v6126;

    // 0x140e9a121: mov r8, rdi
    r8 = v6126;

    // 0x140e9a14c: mov r8, r14
    r8 = v5996;

    // 0x140e9a14f: xor r8, rax
    r8 = v6182;

    // 0x140e9a156: mov rcx, r8
    rcx = v6193;

    // 0x140e9a15d: mov r9, r8
    r9 = v6193;

    // 0x140e9a190: mov r8, r14
    r8 = v5996;

    // 0x140e9a193: xor r8, rdi
    r8 = v6265;

    // 0x140e9a19a: mov rcx, r8
    rcx = v6276;

    // 0x140e9a1a1: mov r9, r8
    r9 = v6276;

    // 0x140e9a1da: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3135;

    // 0x140e9a1de: mov r8, rdx
    r8 = v6357;

    // 0x140e9a1e1: xor r8, rax
    r8 = t75;

    // 0x140e9a1e4: imul r8, rax
    r8 = t76;

    // 0x140e9a1e8: mov rcx, r8
    rcx = v6368;

    // 0x140e9a1eb: shr rcx, 0x3c
    rcx = t77;

    // 0x140e9a1ef: mov r10, r8
    r10 = v6368;

    // 0x140e9a1f2: shr r10, 0x20
    r10 = t78;

    // 0x140e9a1f6: shr r10, cl
    r10 = t79;

    // 0x140e9a203: mov r9, rdx
    r9 = v6357;

    // 0x140e9a206: xor r9, rdi
    r9 = t80;

    // 0x140e9a209: imul r9, rdi
    r9 = t81;

    // 0x140e9a20d: mov rcx, r9
    rcx = v6408;

    // 0x140e9a210: shr rcx, 0x3c
    rcx = t82;

    // 0x140e9a214: mov r11, r9
    r11 = v6408;

    // 0x140e9a217: shr r11, 0x20
    r11 = t83;

    // 0x140e9a21b: shr r11, cl
    r11 = t84;

    // 0x140e9a21e: xor r10, r8
    r10 = t85;

    // 0x140e9a221: imul r10, rax
    r10 = t86;

    // 0x140e9a225: xor r11, r9
    r11 = t87;

    // 0x140e9a228: imul r11, rdi
    r11 = t88;

    // 0x140e9a22c: xor r11, r10
    r11 = t89;

    // 0x140e9a239: xor rax, r11
    rax = t90;

    // 0x140e9a246: mov r8, rdx
    r8 = v6357;

    // 0x140e9a249: xor r8, rdi
    r8 = t91;

    // 0x140e9a24c: imul r8, rdi
    r8 = t92;

    // 0x140e9a250: mov rcx, r8
    rcx = v6486;

    // 0x140e9a253: shr rcx, 0x3c
    rcx = t93;

    // 0x140e9a257: mov r9, r8
    r9 = v6486;

    // 0x140e9a25a: shr r9, 0x20
    r9 = t94;

    // 0x140e9a25e: shr r9, cl
    r9 = t95;

    // 0x140e9a261: xor r9, r8
    r9 = t96;

    // 0x140e9a264: imul r9, rdi
    r9 = t97;

    // 0x140e9a268: xor r9, r10
    r9 = t98;

    // 0x140e9a275: xor r8, r9
    r8 = t99;

    // 0x140e9a282: mov r9, rdx
    r9 = v6357;

    // 0x140e9a285: xor r9, rdi
    r9 = t100;

    // 0x140e9a288: imul r9, rdi
    r9 = t101;

    // 0x140e9a28c: mov rcx, r9
    rcx = v6553;

    // 0x140e9a28f: shr rcx, 0x3c
    rcx = t102;

    // 0x140e9a293: mov r11, r9
    r11 = v6553;

    // 0x140e9a296: shr r11, 0x20
    r11 = t103;

    // 0x140e9a29a: shr r11, cl
    r11 = t104;

    // 0x140e9a29d: or r8, rax
    r8 = t105;

    // 0x140e9a2a0: xor r11, r9
    r11 = t106;

    // 0x140e9a2a3: imul r11, rdi
    r11 = t107;

    // 0x140e9a2a7: xor r11, r10
    r11 = t108;

    // 0x140e9a2b4: xor rcx, r11
    rcx = t109;

    // 0x140e9a2d2: sub rax, rsi
    rax = v6640;

    // 0x140e9a2db: or rcx, r8
    rcx = t110;

    // 0x140e9a2de: sete dil
    rdi = t111;

    // 0x140e9a2e2: mov r11, rdi
    r11 = v6668;

    // 0x140e9a2f3: mov r8, rdx
    r8 = v6357;

    // 0x140e9a2f6: xor r8, rdi
    r8 = t112;

    // 0x140e9a2f9: imul r8, rdi
    r8 = t113;

    // 0x140e9a2fd: mov rcx, r8
    rcx = v6687;

    // 0x140e9a300: shr rcx, 0x3c
    rcx = t114;

    // 0x140e9a304: mov r9, r8
    r9 = v6687;

    // 0x140e9a307: shr r9, 0x20
    r9 = t115;

    // 0x140e9a30b: shr r9, cl
    r9 = t116;

    // 0x140e9a315: xor r9, r8
    r9 = t117;

    // 0x140e9a318: imul r9, rdi
    r9 = t118;

    // 0x140e9a31c: xor r9, r10
    r9 = t119;

    // 0x140e9a31f: add rax, rsi
    rax = v6616;

    // 0x140e9a322: sub r9, rax
    r9 = v6745;

    // 0x140e9a32f: add rsi, r9
    rsi = t120;

    // 0x140e9a33c: mov r9, rdx
    r9 = v6357;

    // 0x140e9a33f: xor r9, rdi
    r9 = t121;

    // 0x140e9a342: imul r9, rdi
    r9 = t122;

    // 0x140e9a346: mov rcx, r9
    rcx = v6789;

    // 0x140e9a349: shr rcx, 0x3c
    rcx = t123;

    // 0x140e9a34d: mov r8, r9
    r8 = v6789;

    // 0x140e9a350: shr r8, 0x20
    r8 = t124;

    // 0x140e9a354: shr r8, cl
    r8 = t125;

    // 0x140e9a35b: add rsi, rax
    rsi = v6752;

    // 0x140e9a35e: xor r8, r9
    r8 = t126;

    // 0x140e9a361: imul r8, rdi
    r8 = t127;

    // 0x140e9a36f: mov rdi, rdx
    rdi = v6357;

    // 0x140e9a372: xor rdi, rax
    rdi = t128;

    // 0x140e9a375: imul rdi, rax
    rdi = t129;

    // 0x140e9a379: mov rcx, rdi
    rcx = v6852;

    // 0x140e9a37c: shr rcx, 0x3c
    rcx = t130;

    // 0x140e9a380: mov r11, rdi
    r11 = v6852;

    // 0x140e9a383: shr r11, 0x20
    r11 = t131;

    // 0x140e9a387: shr r11, cl
    r11 = t132;

    // 0x140e9a38a: xor r11, rdi
    r11 = t133;

    // 0x140e9a38d: imul r11, rax
    r11 = t134;

    // 0x140e9a391: xor r8, r11
    r8 = t135;

    // 0x140e9a39e: mov rdi, rdx
    rdi = v6357;

    // 0x140e9a3a1: xor rdi, rax
    rdi = t136;

    // 0x140e9a3a4: imul rdi, rax
    rdi = t137;

    // 0x140e9a3a8: mov rcx, rdi
    rcx = v6910;

    // 0x140e9a3ab: shr rcx, 0x3c
    rcx = t138;

    // 0x140e9a3af: mov r9, rdi
    r9 = v6910;

    // 0x140e9a3b2: shr r9, 0x20
    r9 = t139;

    // 0x140e9a3b6: shr r9, cl
    r9 = t140;

    // 0x140e9a3c3: xor rcx, r8
    rcx = t141;

    // 0x140e9a3c6: xor r9, rdi
    r9 = t142;

    // 0x140e9a3c9: imul r9, rax
    r9 = t143;

    // 0x140e9a3cd: xor r9, r11
    r9 = t144;

    // 0x140e9a3da: xor rax, r9
    rax = t145;

    // 0x140e9a3dd: or rax, rcx
    rax = t146;

    // 0x140e9a3ea: mov r8, rdx
    r8 = v6357;

    // 0x140e9a3ed: mov r10, rdx
    r10 = v6357;

    // 0x140e9a3f0: xor r8, rdi
    r8 = t147;

    // 0x140e9a3f3: imul r8, rdi
    r8 = t148;

    // 0x140e9a3f7: mov rcx, r8
    rcx = v6995;

    // 0x140e9a3fa: shr rcx, 0x3c
    rcx = t149;

    // 0x140e9a3fe: mov r9, r8
    r9 = v6995;

    // 0x140e9a401: shr r9, 0x20
    r9 = t150;

    // 0x140e9a405: shr r9, cl
    r9 = t151;

    // 0x140e9a408: xor r9, r8
    r9 = t152;

    // 0x140e9a40b: imul r9, rdi
    r9 = t153;

    // 0x140e9a40f: xor r9, r11
    r9 = t154;

    // 0x140e9a41c: xor rcx, r9
    rcx = t155;

    // 0x140e9a428: mov r8, qword ptr [rbp - 0x18]
    r8 = v2974;

    // 0x140e9a432: mov r12, r15
    r12 = v5705;

    // 0x140e9a43f: sub rbx, rsi
    rbx = v7077;

    // 0x140e9a450: or rcx, rax
    rcx = t156;

    // 0x140e9a453: sete dil
    rdi = t157;

    // 0x140e9a457: mov r9, rdi
    r9 = v7118;

    // 0x140e9a468: mov rdi, r10
    rdi = v6986;

    // 0x140e9a46b: xor rdi, rax
    rdi = t158;

    // 0x140e9a46e: imul rdi, rax
    rdi = t159;

    // 0x140e9a472: mov rcx, rdi
    rcx = v7137;

    // 0x140e9a475: shr rcx, 0x3c
    rcx = t160;

    // 0x140e9a479: mov r10, rdi
    r10 = v7137;

    // 0x140e9a47c: shr r10, 0x20
    r10 = t161;

    // 0x140e9a480: shr r10, cl
    r10 = t162;

    // 0x140e9a486: mov r15, r9
    r15 = v7166;

    // 0x140e9a48d: xor r10, rdi
    r10 = t163;

    // 0x140e9a490: imul r10, rax
    r10 = t164;

    // 0x140e9a494: xor r10, r11
    r10 = t165;

    // 0x140e9a49e: mov rcx, r10
    rcx = v7197;

    // 0x140e9a4a1: sub rcx, rsi
    rcx = v7215;

    // 0x140e9a4a4: sub rcx, rbx
    rcx = v7217;

    // 0x140e9a4b1: add rax, rcx
    rax = t166;

    // 0x140e9a4ba: mov r10, qword ptr [rbp - 0x50]
    r10 = v4792;

    // 0x140e9a4cf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4405;

    // 0x140e9a4d3: xor rdx, rdi
    rdx = v7272;

    // 0x140e9a4da: mov rcx, rdx
    rcx = v7283;

    // 0x140e9a4e1: mov r9, rdx
    r9 = v7283;

    // 0x140e9a4fe: add rdx, rsi
    rdx = v6822;

    // 0x140e9a501: sub r9, rsi
    r9 = v7323;

    // 0x140e9a504: sub r9, rbx
    r9 = v7344;

    // 0x140e9a507: sub r9, rax
    r9 = v7352;

    // 0x140e9a514: sub rax, rdx
    rax = v7368;

    // 0x140e9a523: sub r9, rax
    r9 = v7360;

    // 0x140e9a533: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3049;

    // 0x140e9a53a: add rdx, rax
    rdx = v7413;

    // 0x140e9a54e: add rdx, rcx
    rdx = v7435;

    // 0x140e9a55a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3213;

    // 0x140e9a561: mov r12, rsi
    r12 = v7464;

    // 0x140e9a564: and r12, rdx
    r12 = t167;

    // 0x140e9a567: mov r13, r14
    r13 = v5996;

    // 0x140e9a56d: mov r8, r14
    r8 = v5996;

    // 0x140e9a577: mov rcx, rsi
    rcx = v7464;

    // 0x140e9a57a: mov r10, rsi
    r10 = v7464;

    // 0x140e9a57d: shr rcx, 0x15
    rcx = t168;

    // 0x140e9a581: and rcx, rdx
    rcx = t169;

    // 0x140e9a584: mov rsi, r14
    rsi = v5996;

    // 0x140e9a59a: mov r15, r12
    r15 = v7468;

    // 0x140e9a5a5: mov rax, r15
    rax = v7548;

    // 0x140e9a5ac: mov r9, rcx
    r9 = v7511;

    // 0x140e9a5b3: mov r11, r9
    r11 = v7563;

    // 0x140e9a5ba: add r11, r12
    r11 = v7544;

    // 0x140e9a5c4: add r11, rax
    r11 = v7554;

    // 0x140e9a5c7: mov rax, qword ptr [rbp - 0x80]
    rax = v3252;

    // 0x140e9a5cb: lea rdi, [r11 + rax]
    rdi = v7603;

    // 0x140e9a5d6: add r11, r11
    r11 = v7618;

    // 0x140e9a5dd: sub rdi, r11
    rdi = v7605;

    // 0x140e9a5e7: mov rax, r10
    rax = v7502;

    // 0x140e9a5ea: shr rax, 0x2a
    rax = t170;

    // 0x140e9a5ee: and r14d, eax
    r14 = t171;

    // 0x140e9a5fb: mov r10d, ecx
    r10 = t172;

    // 0x140e9a602: mov edx, eax
    rdx = t173;

    // 0x140e9a612: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7576;

    // 0x140e9a624: mov r8, qword ptr [rbp - 0x80]
    r8 = v3252;

    // 0x140e9a628: mov r13, r8
    r13 = v7747;

    // 0x140e9a62b: shr r13, 0x2a
    r13 = t174;

    // 0x140e9a637: shr edx, 0x15
    rdx = t175;

    // 0x140e9a67d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5864;

    // 0x140e9a684: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5975;

    // 0x140e9a691: shr r8, 0x29
    r8 = t176;

    // 0x140e9a695: mov rcx, r9
    rcx = v7875;

    // 0x140e9a6a2: mov rdx, qword ptr [rbp - 0x20]
    rdx = t177;

    // 0x140e9a6a9: adc edi, r13d
    rdi = t178;

    // 0x140e9a6b6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7644;

    // 0x140e9a6bd: and r9, rax
    r9 = t179;

    // 0x140e9a6c3: sbb edi, ecx
    rdi = t180;

    // 0x140e9a6c5: shl rdi, 0x2a
    rdi = t181;

    // 0x140e9a6c9: mov r8, rdi
    r8 = v7990;

    // 0x140e9a6cc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140e9a6d8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4183;

    // 0x140e9a6df: mov eax, edx
    rax = t5;

    // 0x140e9a6e1: shl eax, cl
    rax = t182;

    // 0x140e9a6e3: or r8, r9
    r8 = t183;

    // 0x140e9a6e6: mov r10, qword ptr [rbp - 0x10]
    r10 = v6716;

    // 0x140e9a6ea: or r10, qword ptr [rbp - 0xf8]
    r10 = v6622;

    // 0x140e9a6f1: xor eax, edx
    rax = t184;

    // 0x140e9a6fb: mov edx, eax
    rdx = t184;

    // 0x140e9a6fd: shr edx, cl
    rdx = t185;

    // 0x140e9a6ff: xor edx, eax
    rdx = t186;

    // 0x140e9a714: mov r11, rsi
    r11 = v7999;

    // 0x140e9a71d: mov esi, edx
    rsi = t186;

    // 0x140e9a71f: shl esi, cl
    rsi = t187;

    // 0x140e9a72e: xor esi, edx
    rsi = t188;

    // 0x140e9a730: rol esi, 0x1d
    rsi = t189;

    // 0x140e9a73d: imul rax, rsi
    rax = t190;

    // 0x140e9a741: mov rcx, r8
    rcx = v8030;

    // 0x140e9a744: mov rdx, r8
    rdx = v8030;

    // 0x140e9a747: neg rdx
    rdx = t191;

    // 0x140e9a74e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3109;

    // 0x140e9a752: sub r8, rcx
    r8 = t192;

    // 0x140e9a755: mov r14, rcx
    r14 = v8164;

    // 0x140e9a75c: mov rsi, r8
    rsi = v8189;

    // 0x140e9a75f: mov r9, qword ptr [rbp - 0x40]
    r9 = v6337;

    // 0x140e9a767: sub rdx, rsi
    rdx = v8168;

    // 0x140e9a76a: add rdi, rdx
    rdi = t193;

    // 0x140e9a76d: add rax, rdx
    rax = t194;

    // 0x140e9a779: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5516;

    // 0x140e9a780: shr rbx, cl
    rbx = t195;

    // 0x140e9a783: add rbx, rdx
    rbx = t196;

    // 0x140e9a78e: add rsi, rdi
    rsi = v8276;

    // 0x140e9a791: sub rax, rdi
    rax = v8234;

    // 0x140e9a794: sub rbx, rdi
    rbx = v8268;

    // 0x140e9a797: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7087;

    // 0x140e9a79b: or rdx, qword ptr [rbp - 0x68]
    rdx = v7166;

    // 0x140e9a79f: mov rcx, r8
    rcx = v8189;

    // 0x140e9a7a2: sub rcx, rsi
    rcx = v8324;

    // 0x140e9a7a5: add rsi, r14
    rsi = v8197;

    // 0x140e9a7ac: mov r8, rdx
    r8 = v8317;

    // 0x140e9a7b3: add rsi, rcx
    rsi = v8334;

    // 0x140e9a7b6: sub rax, rcx
    rax = v8299;

    // 0x140e9a7b9: sub rbx, rcx
    rbx = v8307;

    // 0x140e9a7bc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7378;

    // 0x140e9a7c4: add rsi, rax
    rsi = v8359;

    // 0x140e9a7c7: sub rbx, rax
    rbx = v8375;

    // 0x140e9a7cf: add rbx, rsi
    rbx = v8389;

    // 0x140e9a7d2: mov rdx, r9
    rdx = v8212;

    // 0x140e9a7d5: mov rax, qword ptr [rbp - 0x130]
    rax = v3625;

    // 0x140e9a7e0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3135;

    // 0x140e9a7e4: add r15, qword ptr [rbp - 0xb8]
    r15 = t197;

    // 0x140e9a7ef: sub r15, rdx
    r15 = v8427;

    // 0x140e9a7f6: mov rsi, r8
    rsi = v8346;

    // 0x140e9a7f9: or rsi, rdi
    rsi = v8383;

    // 0x140e9a800: sub rax, rdx
    rax = v8419;

    // 0x140e9a803: sub rax, r15
    rax = v8478;

    // 0x140e9a80a: mov r13, rax
    r13 = v8494;

    // 0x140e9a80d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3148;

    // 0x140e9a814: mov eax, ecx
    rax = t198;

    // 0x140e9a816: and eax, 0x351349
    rax = t199;

    // 0x140e9a81b: add eax, eax
    rax = t200;

    // 0x140e9a823: lea r8d, [rcx + r10]
    r8 = t201;

    // 0x140e9a82c: and r8d, esi
    r8 = t202;

    // 0x140e9a82f: neg eax
    rax = t203;

    // 0x140e9a831: add eax, ecx
    rax = t204;

    // 0x140e9a833: add eax, 0x751349
    rax = t205;

    // 0x140e9a838: and eax, esi
    rax = t206;

    // 0x140e9a840: mov r9, rcx
    r9 = v8500;

    // 0x140e9a843: shr r9, 0x17
    r9 = t207;

    // 0x140e9a847: mov rsi, rcx
    rsi = v8500;

    // 0x140e9a84a: shr rsi, 0x16
    rsi = t208;

    // 0x140e9a84e: and esi, 0x4b8a83
    rsi = t209;

    // 0x140e9a85a: setb r14b
    r14 = t210;

    // 0x140e9a863: seta dil
    rdi = t211;

    // 0x140e9a867: add r9d, r14d
    r9 = t212;

    // 0x140e9a870: lea r10d, [r9 + r8]
    r10 = t213;

    // 0x140e9a874: mov r8d, r10d
    r8 = t213;

    // 0x140e9a877: and r8d, r11d
    r8 = t214;

    // 0x140e9a87a: sub r10d, esi
    r10 = t215;

    // 0x140e9a87d: sub r10d, edi
    r10 = t216;

    // 0x140e9a880: mov r12d, r10d
    r12 = t216;

    // 0x140e9a883: and r12d, r11d
    r12 = t217;

    // 0x140e9a886: shl r10, 0x17
    r10 = t218;

    // 0x140e9a88a: or r10, rax
    r10 = t219;

    // 0x140e9a88d: mov r11, rcx
    r11 = v8500;

    // 0x140e9a890: shr r11, 0x2e
    r11 = t220;

    // 0x140e9a894: shr rcx, 0x2d
    rcx = t221;

    // 0x140e9a898: and ecx, 0x18a81
    rcx = t222;

    // 0x140e9a8a7: sete al
    rax = t223;

    // 0x140e9a8aa: and eax, r14d
    rax = t224;

    // 0x140e9a8b9: setb r9b
    r9 = t225;

    // 0x140e9a8bd: or r9d, eax
    r9 = t226;

    // 0x140e9a8c0: add esi, edi
    rsi = t227;

    // 0x140e9a8c2: neg esi
    rsi = t228;

    // 0x140e9a8cc: sete al
    rax = t229;

    // 0x140e9a8cf: and eax, edi
    rax = t230;

    // 0x140e9a8d6: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x140e9a8dd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7443;

    // 0x140e9a8ea: seta sil
    rsi = t231;

    // 0x140e9a8ee: or esi, eax
    rsi = t232;

    // 0x140e9a8f0: add esi, ecx
    rsi = t233;

    // 0x140e9a8f2: add r9d, r11d
    r9 = t234;

    // 0x140e9a8f5: sub r9d, esi
    r9 = t235;

    // 0x140e9a8f8: add r9d, 0x2c540
    r9 = t236;

    // 0x140e9a8ff: shl r9, 0x2e
    r9 = t237;

    // 0x140e9a90d: and r10, rax
    r10 = t238;

    // 0x140e9a910: or r10, r9
    r10 = t239;

    // 0x140e9a928: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3344;

    // 0x140e9a92f: mov rax, r9
    rax = v8945;

    // 0x140e9a932: sub rax, rdx
    rax = v8947;

    // 0x140e9a935: add rax, r10
    rax = t240;

    // 0x140e9a938: sub rax, r15
    rax = v8957;

    // 0x140e9a93b: add rdx, rdi
    rdx = v8937;

    // 0x140e9a93e: add rdx, r15
    rdx = v8973;

    // 0x140e9a941: sub rax, r13
    rax = v8965;

    // 0x140e9a944: add rdx, r13
    rdx = v8981;

    // 0x140e9a947: mov r15, qword ptr [rbp - 0x50]
    r15 = v7254;

    // 0x140e9a94f: add rdx, rax
    rdx = v8997;

    // 0x140e9a95e: mov cl, byte ptr [rbp - 5]
    rcx = t241;

    // 0x140e9a963: mov dl, byte ptr [rbp - 1]
    rdx = t242;

    // 0x140e9a966: or dl, cl
    rdx = t243;

    // 0x140e9a968: and dl, al
    rdx = t244;

    // 0x140e9a96a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3122;

    // 0x140e9a971: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4876;

    // 0x140e9a978: sub r8, rbx
    r8 = t245;

    // 0x140e9a97b: movzx r11d, dl
    r11 = t246;

    // 0x140e9a97f: mov rax, r11
    rax = v9073;

    // 0x140e9a982: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7378;

    // 0x140e9a986: or rax, rcx
    rax = v9075;

    // 0x140e9a990: imul r8, rax
    r8 = t247;

    // 0x140e9a99e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140e9a9a5: sub rax, rbx
    rax = t248;

    // 0x140e9a9a8: sub rax, r8
    rax = t249;

    // 0x140e9a9b5: add rdx, rax
    rdx = t250;

    // 0x140e9a9b8: add r8, rbx
    r8 = t251;

    // 0x140e9a9bf: add rdx, r8
    rdx = v9138;

    // 0x140e9a9c7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8039;

    // 0x140e9a9cb: or rbx, qword ptr [rbp - 0x40]
    rbx = v6337;

    // 0x140e9a9cf: mov rax, rbx
    rax = v9171;

    // 0x140e9a9d2: mov r8, qword ptr [rbp - 0x28]
    r8 = v8427;

    // 0x140e9a9da: mov rdx, r9
    rdx = v8945;

    // 0x140e9a9dd: sub rdx, rax
    rdx = v9186;

    // 0x140e9a9e0: sub r8, rax
    r8 = v9180;

    // 0x140e9a9e3: add rax, rdi
    rax = v8937;

    // 0x140e9a9e6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5516;

    // 0x140e9a9ed: add rdx, r9
    rdx = t252;

    // 0x140e9a9f0: mov r14, qword ptr [rbp - 0x38]
    r14 = v8317;

    // 0x140e9a9f8: sub r8, rdx
    r8 = v9196;

    // 0x140e9a9fb: add rax, rdx
    rax = v9204;

    // 0x140e9a9fe: or r15, rcx
    r15 = v9077;

    // 0x140e9aa05: add rax, r8
    rax = v9236;

    // 0x140e9aa0d: mov rax, qword ptr [rbp - 0x88]
    rax = v3148;

    // 0x140e9aa14: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3987;

    // 0x140e9aa1b: sub rax, rdx
    rax = t253;

    // 0x140e9aa1e: or r11, r15
    r11 = v9073;

    // 0x140e9aa25: imul rax, r11
    rax = t254;

    // 0x140e9aa29: add rax, rdx
    rax = t255;

    // 0x140e9aa41: mov rax, qword ptr [rbp - 0x150]
    rax = v3295;

    // 0x140e9aa5e: mov cl, byte ptr [rbp - 3]
    rcx = t256;

    // 0x140e9aa61: or cl, al
    rcx = t257;

    // 0x140e9aa63: and cl, r13b
    rcx = t258;

    // 0x140e9aa66: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3174;

    // 0x140e9aa6d: add rdx, r8
    rdx = t259;

    // 0x140e9aa70: movzx eax, cl
    rax = t260;

    // 0x140e9aa73: or rax, qword ptr [rbp - 0x30]
    rax = v9393;

    // 0x140e9aa77: imul rax, rdx
    rax = t261;

    // 0x140e9aa7b: mov rdx, r9
    rdx = v9212;

    // 0x140e9aa7e: mov rcx, r9
    rcx = v9212;

    // 0x140e9aa81: shr rdx, 0x2e
    rdx = t262;

    // 0x140e9aa85: mov r9d, edx
    r9 = t263;

    // 0x140e9aa88: or r9d, 3
    r9 = t264;

    // 0x140e9aa8c: neg r9d
    r9 = t265;

    // 0x140e9aa8f: add edx, r9d
    rdx = t266;

    // 0x140e9aa92: add edx, 3
    rdx = t267;

    // 0x140e9aa9f: and rcx, r9
    rcx = t268;

    // 0x140e9aaa2: sub r8, rax
    r8 = t269;

    // 0x140e9aaa5: add r8, rcx
    r8 = t270;

    // 0x140e9aaa8: shl rdx, 0x2e
    rdx = t271;

    // 0x140e9aaac: add r8, rdx
    r8 = t272;

    // 0x140e9aab3: add rdi, rax
    rdi = t273;

    // 0x140e9aac0: add rax, rdi
    rax = t274;

    // 0x140e9aac3: mov r11, qword ptr [rbp - 0x50]
    r11 = v7254;

    // 0x140e9aacb: add rax, r8
    rax = v9513;

    // 0x140e9aad6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3187;

    // 0x140e9aada: mov r8, qword ptr [rbp - 0x60]
    r8 = v8164;

    // 0x140e9aade: sub rdx, r8
    rdx = t275;

    // 0x140e9aae1: mov rax, rdx
    rax = v9550;

    // 0x140e9aae4: mov rdi, rdx
    rdi = v9550;

    // 0x140e9aaeb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8168;

    // 0x140e9aaef: sub rsi, rax
    rsi = v9566;

    // 0x140e9aaf2: imul edx, dword ptr [rbp - 0x80], 0xfda149c1
    rdx = t276;

    // 0x140e9aaf9: add rdx, rsi
    rdx = t277;

    // 0x140e9aafc: mov rcx, r14
    rcx = v9222;

    // 0x140e9ab03: add rax, rdx
    rax = v9591;

    // 0x140e9ab06: add r8, rax
    r8 = v9548;

    // 0x140e9ab09: mov r9, r8
    r9 = v9603;

    // 0x140e9ab0c: sub rdi, rax
    rdi = v9560;

    // 0x140e9ab19: add rax, rdi
    rax = t278;

    // 0x140e9ab1c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4876;

    // 0x140e9ab23: and r8, 0xffffffffffffff00
    r8 = t279;

    // 0x140e9ab2a: add r8, rsi
    r8 = t280;

    // 0x140e9ab2d: movzx edi, byte ptr [rbp - 4]
    rdi = t281;

    // 0x140e9ab31: add r8, rdi
    r8 = t282;

    // 0x140e9ab34: sub r8, rdx
    r8 = v9652;

    // 0x140e9ab3c: add r9, rax
    r9 = v9611;

    // 0x140e9ab3f: sub r8, rax
    r8 = v9660;

    // 0x140e9ab42: mov r14, r11
    r14 = v9521;

    // 0x140e9ab49: add r8, r9
    r8 = v9672;

    // 0x140e9ab54: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3200;

    // 0x140e9ab5b: mov rax, qword ptr [rbp - 0x128]
    rax = v5108;

    // 0x140e9ab62: sub rdx, rax
    rdx = t283;

    // 0x140e9ab65: mov r13, qword ptr [rbp - 0x90]
    r13 = v9079;

    // 0x140e9ab6c: imul rdx, r13
    rdx = t284;

    // 0x140e9ab70: sub r10, rax
    r10 = t285;

    // 0x140e9ab73: add rax, rdx
    rax = t286;

    // 0x140e9ab76: sub r10, rdx
    r10 = t287;

    // 0x140e9ab7d: add r10, rax
    r10 = v9739;

    // 0x140e9ab92: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x140e9ab99: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3213;

    // 0x140e9aba0: sub rax, rsi
    rax = t288;

    // 0x140e9abad: add rdx, rax
    rdx = t289;

    // 0x140e9abb4: add rdx, rsi
    rdx = v9789;

    // 0x140e9abc1: mov r10, qword ptr [rbp - 0x88]
    r10 = v3148;

    // 0x140e9abc8: and rax, r10
    rax = t290;

    // 0x140e9abcb: add rax, rax
    rax = t291;

    // 0x140e9abd8: add rdi, r10
    rdi = t292;

    // 0x140e9abdb: mov r8, rdi
    r8 = v9842;

    // 0x140e9abde: sub rdi, rax
    rdi = t293;

    // 0x140e9abe1: mov r9, r10
    r9 = v9823;

    // 0x140e9abee: and r9, rsi
    r9 = t294;

    // 0x140e9abf1: and r8, rsi
    r8 = t295;

    // 0x140e9abf4: mov rax, r10
    rax = v9823;

    // 0x140e9abf7: shr rax, 0x2a
    rax = t296;

    // 0x140e9abfb: shr r10, 0x29
    r10 = t297;

    // 0x140e9abff: and r10d, 0x2a8491
    r10 = t298;

    // 0x140e9ac09: adc eax, 0
    rax = t299;

    // 0x140e9ac0c: and rdi, rsi
    rdi = t300;

    // 0x140e9ac12: sbb eax, r10d
    rax = t301;

    // 0x140e9ac1d: add eax, 0x154248
    rax = t302;

    // 0x140e9ac22: shl rax, 0x2a
    rax = t303;

    // 0x140e9ac26: or rax, rdi
    rax = t304;

    // 0x140e9ac29: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3226;

    // 0x140e9ac30: sub rdi, rax
    rdi = t305;

    // 0x140e9ac37: mov r8, qword ptr [rbp - 0x168]
    r8 = v3530;

    // 0x140e9ac3e: sub r8, rax
    r8 = t306;

    // 0x140e9ac41: sub r8, rbx
    r8 = v9993;

    // 0x140e9ac44: sub rdi, rbx
    rdi = v9979;

    // 0x140e9ac47: lea rdx, [rbx + rax]
    rdx = v9970;

    // 0x140e9ac4b: mov r10, rcx
    r10 = v9589;

    // 0x140e9ac52: add rdx, r8
    rdx = v10017;

    // 0x140e9ac55: sub rdi, r8
    rdi = v10009;

    // 0x140e9ac5c: add rdi, rdx
    rdi = v10025;

    // 0x140e9ac67: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3239;

    // 0x140e9ac6e: mov rdx, rdi
    rdx = v10064;

    // 0x140e9ac71: mov r8, qword ptr [rbp - 0x170]
    r8 = v3466;

    // 0x140e9ac78: sub rdx, r8
    rdx = t307;

    // 0x140e9ac7b: imul rdx, qword ptr [rbp - 0x28]
    rdx = t308;

    // 0x140e9ac80: add rdx, r8
    rdx = t309;

    // 0x140e9ac8b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3252;

    // 0x140e9ac8f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3623;

    // 0x140e9ac96: sub rsi, rdx
    rsi = t310;

    // 0x140e9ac99: imul rsi, r13
    rsi = t311;

    // 0x140e9aca7: mov r9, r11
    r9 = v9780;

    // 0x140e9acb0: add rdx, rsi
    rdx = t312;

    // 0x140e9acb3: sub rcx, rsi
    rcx = t313;

    // 0x140e9acc0: add rsi, rcx
    rsi = t314;

    // 0x140e9acc7: add rsi, rdx
    rsi = v10136;

    // 0x140e9acd2: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3265;

    // 0x140e9acd9: sub rdx, rax
    rdx = t315;

    // 0x140e9acdc: mov rcx, rdx
    rcx = v10187;

    // 0x140e9acdf: mov rsi, rdx
    rsi = v10187;

    // 0x140e9ace2: mov r11, qword ptr [rbp - 0x40]
    r11 = v6337;

    // 0x140e9acea: add rax, rcx
    rax = v9970;

    // 0x140e9aced: mov rdx, rdi
    rdx = v10064;

    // 0x140e9acf0: sub rdx, rax
    rdx = t316;

    // 0x140e9acf3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8039;

    // 0x140e9acfb: add rax, rdx
    rax = v10205;

    // 0x140e9acfe: add rdx, rcx
    rdx = v10201;

    // 0x140e9ad01: mov rcx, rsi
    rcx = v10197;

    // 0x140e9ad04: sub rcx, rdx
    rcx = v10245;

    // 0x140e9ad0c: add rcx, rax
    rcx = v10229;

    // 0x140e9ad0f: mov rsi, rcx
    rsi = v10259;

    // 0x140e9ad12: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3049;

    // 0x140e9ad19: mov rax, rdx
    rax = v10269;

    // 0x140e9ad1c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5674;

    // 0x140e9ad23: sub rax, rdi
    rax = t317;

    // 0x140e9ad30: add rcx, rax
    rcx = t318;

    // 0x140e9ad33: mov r8, qword ptr [rbp - 0x18]
    r8 = v7378;

    // 0x140e9ad3b: add rcx, rdi
    rcx = v10273;

    // 0x140e9ad3e: mov rax, rdi
    rax = v10273;

    // 0x140e9ad41: sub rax, rsi
    rax = t319;

    // 0x140e9ad48: add rax, rsi
    rax = v10267;

    // 0x140e9ad87: add rax, qword ptr [rbp - 0x110]
    rax = t320;

    // 0x140e9ad93: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3161;

    // 0x140e9adaa: add rcx, rax
    rcx = v10407;

    // 0x140e9addb: add rdx, rcx
    rdx = v10446;

    // 0x140e9ade2: sub rcx, rdx
    rcx = v10442;

    // 0x140e9adef: add rsi, rcx
    rsi = v10468;

    // 0x140e9adf6: sub rcx, rsi
    rcx = v10460;

    // 0x140e9ae03: add rdi, rcx
    rdi = v10490;

    // 0x140e9ae11: sub rcx, rdi
    rcx = v10482;

    // 0x140e9ae1e: add r8, rcx
    r8 = v10520;

    // 0x140e9ae25: add rax, r9
    rax = v10395;

    // 0x140e9ae28: add rax, rdx
    rax = v10534;

    // 0x140e9ae2b: add rax, rsi
    rax = v10542;

    // 0x140e9ae2e: add rax, rdi
    rax = v10550;

    // 0x140e9ae31: add rax, r8
    rax = v10558;

    // 0x140e9ae4c: pop rbp
    rbp = v2057;

    // 0x14038e02a: mov rsp, r12
    rsp = v8832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8409;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9011;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9150;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9255;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9308;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9527;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9694;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9759;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9813;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10045;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10082;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10166;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10321;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v10624;

    // 0x14010e4fc: mov rax, rcx
    rax = v10618;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v10674;

    // 0x14010e516: imul r10, r9
    r10 = t321;

    // 0x14010e51a: mov rbx, r10
    rbx = v10762;

    // 0x14010e51d: shr rbx, 0x20
    rbx = t322;

    // 0x14010e521: mov rcx, r10
    rcx = v10762;

    // 0x14010e524: shr rcx, 0x3c
    rcx = t323;

    // 0x14010e528: shr rbx, cl
    rbx = t324;

    // 0x14010e52b: xor rbx, r10
    rbx = t325;

    // 0x14010e52e: imul rbx, r9
    rbx = t326;

    // 0x14010e532: xor rbx, rdx
    rbx = t327;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e54b: imul rax, rbx
    rax = t328;

    // 0x14010e559: xor rdi, rdx
    rdi = t329;

    // 0x14010e55c: xor rdi, rax
    rdi = t330;

    // 0x14010e55f: imul rbx, r8
    rbx = t331;

    // 0x14010e56a: sub rax, rbx
    rax = t332;

    // 0x14010e56d: mov rcx, rdi
    rcx = v10837;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x14040cc7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ecbd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ecbe7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e99655: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e9967a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9d58362682b22ad;

    // 0x140e9967d: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x140e9968d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9d58362682b22ae;

    // 0x140e99696: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2827;

    // 0x140e996ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140e996d9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcfeeeb4d241f25f9;

    // 0x140e996e0: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140e996f0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcfeeeb4d241f25fa;

    // 0x140e9972f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7cb2f88f46922256;

    // 0x140e99770: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x2b;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0x2d;
    *(uint8_t*)0x7fff001fed63 = 0x17;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x97;
    *(uint64_t*)0x7fff001fed60 = v3049;

    // 0x140e9977e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2974;

    // 0x140e9979c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v3109;

    // 0x140e997a5: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3122;

    // 0x140e997b1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t424;
    *(uint8_t*)0x7fff001fee0e = t425;
    *(uint8_t*)0x7fff001fee0d = t426;
    *(uint8_t*)0x7fff001fee0c = t427;
    *(uint8_t*)0x7fff001fee0b = t428;
    *(uint8_t*)0x7fff001fee0a = t429;
    *(uint8_t*)0x7fff001fee09 = t430;
    *(uint64_t*)0x7fff001fee08 = v3135;

    // 0x140e997bd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t431;
    *(uint8_t*)0x7fff001fedae = t432;
    *(uint8_t*)0x7fff001fedad = t433;
    *(uint8_t*)0x7fff001fedac = t434;
    *(uint8_t*)0x7fff001fedab = t435;
    *(uint8_t*)0x7fff001fedaa = t436;
    *(uint8_t*)0x7fff001feda9 = t437;
    *(uint64_t*)0x7fff001feda8 = v3148;

    // 0x140e997cc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3161;

    // 0x140e997db: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t438;
    *(uint8_t*)0x7fff001fed76 = t439;
    *(uint8_t*)0x7fff001fed75 = t440;
    *(uint8_t*)0x7fff001fed74 = t441;
    *(uint8_t*)0x7fff001fed73 = t442;
    *(uint8_t*)0x7fff001fed72 = t443;
    *(uint8_t*)0x7fff001fed71 = t444;
    *(uint64_t*)0x7fff001fed70 = v3174;

    // 0x140e997ea: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3187;

    // 0x140e997f6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t445;
    *(uint8_t*)0x7fff001fecd6 = t446;
    *(uint8_t*)0x7fff001fecd5 = t447;
    *(uint8_t*)0x7fff001fecd4 = t448;
    *(uint8_t*)0x7fff001fecd3 = t449;
    *(uint8_t*)0x7fff001fecd2 = t450;
    *(uint8_t*)0x7fff001fecd1 = t451;
    *(uint64_t*)0x7fff001fecd0 = v3200;

    // 0x140e99805: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v3213;

    // 0x140e99814: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t459;
    *(uint8_t*)0x7fff001fecbe = t460;
    *(uint8_t*)0x7fff001fecbd = t461;
    *(uint8_t*)0x7fff001fecbc = t462;
    *(uint8_t*)0x7fff001fecbb = t463;
    *(uint8_t*)0x7fff001fecba = t464;
    *(uint8_t*)0x7fff001fecb9 = t465;
    *(uint64_t*)0x7fff001fecb8 = v3226;

    // 0x140e99823: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t466;
    *(uint8_t*)0x7fff001fed6e = t467;
    *(uint8_t*)0x7fff001fed6d = t468;
    *(uint8_t*)0x7fff001fed6c = t469;
    *(uint8_t*)0x7fff001fed6b = t470;
    *(uint8_t*)0x7fff001fed6a = t471;
    *(uint8_t*)0x7fff001fed69 = t472;
    *(uint64_t*)0x7fff001fed68 = v3239;

    // 0x140e99832: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v3252;

    // 0x140e9983e: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t480;
    *(uint8_t*)0x7fff001fecb6 = t481;
    *(uint8_t*)0x7fff001fecb5 = t482;
    *(uint8_t*)0x7fff001fecb4 = t483;
    *(uint8_t*)0x7fff001fecb3 = t484;
    *(uint8_t*)0x7fff001fecb2 = t485;
    *(uint8_t*)0x7fff001fecb1 = t486;
    *(uint64_t*)0x7fff001fecb0 = v3265;

    // 0x140e9984a: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed50 = v3079;

    // 0x140e99857: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0x80;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xe0;
    *(uint8_t*)0x7fff001fece1 = 0x10;
    *(uint64_t*)0x7fff001fece0 = v3295;

    // 0x140e9986b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x4;
    *(uint8_t*)0x7fff001fecee = 0x69;
    *(uint8_t*)0x7fff001feced = 0x16;
    *(uint8_t*)0x7fff001fecec = 0x83;
    *(uint8_t*)0x7fff001feceb = 0x7d;
    *(uint8_t*)0x7fff001fecea = 0xae;
    *(uint8_t*)0x7fff001fece9 = 0xaa;
    *(uint64_t*)0x7fff001fece8 = v3316;

    // 0x140e99885: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xe0;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v3344;

    // 0x140e998ac: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3378;

    // 0x140e998c0: mov ecx, edi
    *(bytes<0>*)<sym> = t487;

    // 0x140e998d1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3291;

    // 0x140e998e6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xfe;
    *(uint8_t*)0x7fff001fecc6 = 0x57;
    *(uint8_t*)0x7fff001fecc5 = 0x7d;
    *(uint8_t*)0x7fff001fecc4 = 0xf;
    *(uint8_t*)0x7fff001fecc3 = 0x26;
    *(uint8_t*)0x7fff001fecc2 = 0x93;
    *(uint8_t*)0x7fff001fecc1 = 0x1d;
    *(uint64_t*)0x7fff001fecc0 = v3466;

    // 0x140e99925: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xfe;
    *(uint8_t*)0x7fff001fecce = 0x57;
    *(uint8_t*)0x7fff001feccd = 0x7d;
    *(uint8_t*)0x7fff001feccc = 0xf;
    *(uint8_t*)0x7fff001feccb = 0x26;
    *(uint8_t*)0x7fff001fecca = 0x93;
    *(uint8_t*)0x7fff001fecc9 = 0x1d;
    *(uint64_t*)0x7fff001fecc8 = v3530;

    // 0x140e9997f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t488;
    *(uint8_t*)0x7fff001fed06 = t489;
    *(uint8_t*)0x7fff001fed05 = t490;
    *(uint8_t*)0x7fff001fed04 = t491;
    *(uint8_t*)0x7fff001fed03 = t492;
    *(uint8_t*)0x7fff001fed02 = t493;
    *(uint8_t*)0x7fff001fed01 = t494;
    *(uint64_t*)0x7fff001fed00 = v3625;

    // 0x140e999af: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xfe;
    *(uint8_t*)0x7fff001fecde = 0x57;
    *(uint8_t*)0x7fff001fecdd = 0x7d;
    *(uint8_t*)0x7fff001fecdc = 0xf;
    *(uint8_t*)0x7fff001fecdb = 0x26;
    *(uint8_t*)0x7fff001fecda = 0x93;
    *(uint8_t*)0x7fff001fecd9 = 0x1d;
    *(uint64_t*)0x7fff001fecd8 = v3623;

    // 0x140e999ce: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xffece22c;

    // 0x140e999dc: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x140e99a00: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xff85e1b3;

    // 0x140e99a09: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x7a1e4d;

    // 0x140e99a6a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x20;
    *(uint8_t*)0x7fff001fedee = 0x81;
    *(uint8_t*)0x7fff001feded = 0xac;
    *(uint8_t*)0x7fff001fedec = 0x93;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xa;
    *(uint8_t*)0x7fff001fede9 = 0x27;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140e99aab: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xfe;
    *(uint8_t*)0x7fff001fecf6 = 0x57;
    *(uint8_t*)0x7fff001fecf5 = 0x7d;
    *(uint8_t*)0x7fff001fecf4 = 0xf;
    *(uint8_t*)0x7fff001fecf3 = 0x26;
    *(uint8_t*)0x7fff001fecf2 = 0x93;
    *(uint8_t*)0x7fff001fecf1 = 0x1d;
    *(uint64_t*)0x7fff001fecf0 = v3987;

    // 0x140e99ab9: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffece22c;

    // 0x140e99adc: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xff85e1b3;

    // 0x140e99ae4: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x7a1e4d;

    // 0x140e99b0c: imul r11d, dword ptr [rbp - 0x30], 0x4c686ba3
    *(bytes<0>*)<sym> = t495;

    // 0x140e99b17: and edx, r11d
    *(bytes<0>*)<sym> = t496;

    // 0x140e99b1a: lea ecx, [r8 + r11]
    *(bytes<0>*)<sym> = t497;

    // 0x140e99b20: sub ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140e99b22: sub ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x140e99b2c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t500;
    *(uint8_t*)0x7fff001fed1e = t501;
    *(uint8_t*)0x7fff001fed1d = t502;
    *(uint8_t*)0x7fff001fed1c = t503;
    *(uint8_t*)0x7fff001fed1b = t504;
    *(uint8_t*)0x7fff001fed1a = t505;
    *(uint8_t*)0x7fff001fed19 = t506;
    *(uint64_t*)0x7fff001fed18 = v4183;

    // 0x140e99b33: and r9d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140e99b36: and esi, edi
    *(bytes<0>*)<sym> = t508;

    // 0x140e99b38: and ecx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x140e99b42: shr r11d, 0x12
    *(bytes<0>*)<sym> = t510;

    // 0x140e99b46: shr edx, 0x11
    *(bytes<0>*)<sym> = t511;

    // 0x140e99b49: cmp esi, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x140e99b4f: cmp esi, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x140e99b56: sub r11d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x140e99b59: shl r11d, 0x12
    *(bytes<0>*)<sym> = t515;

    // 0x140e99b5d: or r11d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x140e99b81: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4347;

    // 0x140e99c0c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4405;

    // 0x140e99c3f: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4501;

    // 0x140e99c85: mov dword ptr [rax + r10], r11d
    *(uint8_t*)0x7fff001fed53 = t517;
    *(uint8_t*)0x7fff001fed52 = t518;
    *(uint8_t*)0x7fff001fed51 = t519;
    *(uint32_t*)0x7fff001fed50 = v4335;

    // 0x140e99c9d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x150e17bdcf231105;

    // 0x140e99cce: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v4744;

    // 0x140e99d0b: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001fed57 = t527;
    *(uint8_t*)0x7fff001fed56 = t528;
    *(uint8_t*)0x7fff001fed55 = t529;
    *(uint8_t*)0x7fff001fed54 = t530;
    *(uint8_t*)0x7fff001fed53 = t531;
    *(uint8_t*)0x7fff001fed52 = t532;
    *(uint8_t*)0x7fff001fed51 = t533;
    *(uint64_t*)0x7fff001fed50 = v4808;

    // 0x140e99d46: mov edi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x140e99d4f: and edi, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x140e99d52: lea ecx, [r9 + 0x10]
    *(bytes<0>*)<sym> = t536;

    // 0x140e99d56: and ecx, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x140e99d5f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t538;
    *(uint8_t*)0x7fff001fed8e = t539;
    *(uint8_t*)0x7fff001fed8d = t540;
    *(uint8_t*)0x7fff001fed8c = t541;
    *(uint8_t*)0x7fff001fed8b = t542;
    *(uint8_t*)0x7fff001fed8a = t543;
    *(uint8_t*)0x7fff001fed89 = t544;
    *(uint64_t*)0x7fff001fed88 = v4876;

    // 0x140e99d6a: mov r9d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x140e99d6d: and r9d, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x140e99d70: cmp ecx, edi
    *(bytes<0>*)<sym> = t547;

    // 0x140e99d72: adc r8d, 0
    *(bytes<0>*)<sym> = t548;

    // 0x140e99d80: and edi, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x140e99d8a: cmp edi, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x140e99d8d: adc r8d, 0
    *(bytes<0>*)<sym> = t551;

    // 0x140e99dda: movzx ecx, byte ptr [rcx + r10]
    *(bytes<0>*)<sym> = t552;

    // 0x140e99df1: mov edi, r9d
    *(bytes<0>*)<sym> = t553;

    // 0x140e99df9: and edi, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x140e99dfb: lea eax, [r9 + 0x10]
    *(bytes<0>*)<sym> = t555;

    // 0x140e99dff: and eax, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x140e99e07: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v5108;

    // 0x140e99e12: mov r9d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x140e99e15: and r9d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x140e99e18: cmp eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x140e99e1a: adc r8d, 0
    *(bytes<0>*)<sym> = t567;

    // 0x140e99e28: and edi, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x140e99e31: cmp edi, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x140e99e34: adc r8d, 0
    *(bytes<0>*)<sym> = t570;

    // 0x140e99e52: mov r8d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x140e99e59: mov r9d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x140e99e8b: cmp r9b, r8b
    *(bytes<0>*)<sym> = t573;

    // 0x140e99e9d: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t574;
    *(uint8_t*)0x7fff001fee2c = t574;

    // 0x140e99f13: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = v4811;
    *(uint8_t*)0x7fff001fed96 = v4812;
    *(uint8_t*)0x7fff001fed95 = v4813;
    *(uint8_t*)0x7fff001fed94 = v4814;
    *(uint8_t*)0x7fff001fed93 = v4815;
    *(uint8_t*)0x7fff001fed92 = v4816;
    *(uint8_t*)0x7fff001fed91 = v4817;
    *(uint64_t*)0x7fff001fed90 = v5516;

    // 0x140e99f76: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4792;

    // 0x140e99f92: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = v4811;
    *(uint8_t*)0x7fff001fed16 = v4812;
    *(uint8_t*)0x7fff001fed15 = v4813;
    *(uint8_t*)0x7fff001fed14 = v4814;
    *(uint8_t*)0x7fff001fed13 = v4815;
    *(uint8_t*)0x7fff001fed12 = v4816;
    *(uint8_t*)0x7fff001fed11 = v4817;
    *(uint64_t*)0x7fff001fed10 = v5674;

    // 0x140e9a02d: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x43;
    *(uint8_t*)0x7fff001fed2e = 0xcd;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0x6e;
    *(uint8_t*)0x7fff001fed2b = 0x9e;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x90;
    *(uint64_t*)0x7fff001fed28 = v5864;

    // 0x140e9a093: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x10;
    *(uint8_t*)0x7fff001fed31 = 0xe4;
    *(uint64_t*)0x7fff001fed30 = v5975;

    // 0x140e9a1bf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd3b35f90793f65f6;

    // 0x140e9a1cc: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6337;

    // 0x140e9a2c1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6622;

    // 0x140e9a2e5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t575;
    *(uint8_t*)0x7fff001fee2d = t575;

    // 0x140e9a311: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6716;

    // 0x140e9a425: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xc8;

    // 0x140e9a446: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7087;

    // 0x140e9a45a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2f = t576;

    // 0x140e9a489: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7166;

    // 0x140e9a497: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t577;
    *(uint8_t*)0x7fff001fed26 = t578;
    *(uint8_t*)0x7fff001fed25 = t579;
    *(uint8_t*)0x7fff001fed24 = t580;
    *(uint8_t*)0x7fff001fed23 = t581;
    *(uint8_t*)0x7fff001fed22 = t582;
    *(uint8_t*)0x7fff001fed21 = t583;
    *(uint64_t*)0x7fff001fed20 = v7197;

    // 0x140e9a4c1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7254;

    // 0x140e9a51b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7378;

    // 0x140e9a551: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x9f;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x81;
    *(uint8_t*)0x7fff001fedc4 = 0x9f;
    *(uint8_t*)0x7fff001fedc3 = 0x58;
    *(uint8_t*)0x7fff001fedc2 = 0x3e;
    *(uint8_t*)0x7fff001fedc1 = 0x3b;
    *(uint64_t*)0x7fff001fedc0 = v7443;

    // 0x140e9a5bd: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7576;

    // 0x140e9a5cf: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7595;

    // 0x140e9a5d9: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t584;
    *(uint8_t*)0x7fff001fee16 = t585;
    *(uint8_t*)0x7fff001fee15 = t586;
    *(uint8_t*)0x7fff001fee14 = t587;
    *(uint8_t*)0x7fff001fee13 = t588;
    *(uint8_t*)0x7fff001fee12 = t589;
    *(uint8_t*)0x7fff001fee11 = t590;
    *(uint64_t*)0x7fff001fee10 = v7605;

    // 0x140e9a5e0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t591;
    *(uint8_t*)0x7fff001fed46 = t592;
    *(uint8_t*)0x7fff001fed45 = t593;
    *(uint8_t*)0x7fff001fed44 = t594;
    *(uint8_t*)0x7fff001fed43 = t595;
    *(uint8_t*)0x7fff001fed42 = t596;
    *(uint8_t*)0x7fff001fed41 = t597;
    *(uint64_t*)0x7fff001fed40 = v7644;

    // 0x140e9a5ee: and r14d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x140e9a5fb: mov r10d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x140e9a602: mov edx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x140e9a61c: and qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t601;
    *(uint8_t*)0x7fff001fee16 = t602;
    *(uint8_t*)0x7fff001fee15 = t603;
    *(uint8_t*)0x7fff001fee14 = t604;
    *(uint8_t*)0x7fff001fee13 = t605;
    *(uint8_t*)0x7fff001fee12 = t606;
    *(uint8_t*)0x7fff001fee11 = t607;
    *(uint64_t*)0x7fff001fee10 = t177;

    // 0x140e9a637: shr edx, 0x15
    *(bytes<0>*)<sym> = t608;

    // 0x140e9a64c: cmp r12, rcx
    *(bytes<0>*)<sym> = v7544;

    // 0x140e9a66d: cmp r9, rcx
    *(bytes<0>*)<sym> = v7875;

    // 0x140e9a68b: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v7897;

    // 0x140e9a6a6: cmp rdx, r9
    *(bytes<0>*)<sym> = v7943;

    // 0x140e9a6a9: adc edi, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x140e9a6c0: cmp rdx, r9
    *(bytes<0>*)<sym> = t610;

    // 0x140e9a6c3: sbb edi, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x140e9a6e1: shl eax, cl
    *(bytes<0>*)<sym> = t612;

    // 0x140e9a6f1: xor eax, edx
    *(bytes<0>*)<sym> = t613;

    // 0x140e9a6fd: shr edx, cl
    *(bytes<0>*)<sym> = t614;

    // 0x140e9a6ff: xor edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x140e9a71f: shl esi, cl
    *(bytes<0>*)<sym> = t616;

    // 0x140e9a72e: xor esi, edx
    *(bytes<0>*)<sym> = t617;

    // 0x140e9a74a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t618;
    *(uint8_t*)0x7fff001fee16 = t619;
    *(uint8_t*)0x7fff001fee15 = t620;
    *(uint8_t*)0x7fff001fee14 = t621;
    *(uint8_t*)0x7fff001fee13 = t622;
    *(uint8_t*)0x7fff001fee12 = t623;
    *(uint8_t*)0x7fff001fee11 = t624;
    *(uint64_t*)0x7fff001fee10 = v8168;

    // 0x140e9a758: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t625;
    *(uint8_t*)0x7fff001fedd6 = t626;
    *(uint8_t*)0x7fff001fedd5 = t627;
    *(uint8_t*)0x7fff001fedd4 = t628;
    *(uint8_t*)0x7fff001fedd3 = t629;
    *(uint8_t*)0x7fff001fedd2 = t630;
    *(uint8_t*)0x7fff001fedd1 = t631;
    *(uint64_t*)0x7fff001fedd0 = v8164;

    // 0x140e9a78a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8039;

    // 0x140e9a7af: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8317;

    // 0x140e9a7eb: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t632;
    *(uint8_t*)0x7fff001fee0e = t633;
    *(uint8_t*)0x7fff001fee0d = t634;
    *(uint8_t*)0x7fff001fee0c = t635;
    *(uint8_t*)0x7fff001fee0b = t636;
    *(uint8_t*)0x7fff001fee0a = t637;
    *(uint8_t*)0x7fff001fee09 = t638;
    *(uint64_t*)0x7fff001fee08 = v8427;

    // 0x140e9a7fc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8460;

    // 0x140e9a814: mov eax, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x140e9a816: and eax, 0x351349
    *(bytes<0>*)<sym> = t640;

    // 0x140e9a81b: add eax, eax
    *(bytes<0>*)<sym> = t641;

    // 0x140e9a823: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t642;

    // 0x140e9a82c: and r8d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x140e9a82f: neg eax
    *(bytes<0>*)<sym> = t644;

    // 0x140e9a831: add eax, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x140e9a833: add eax, 0x751349
    *(bytes<0>*)<sym> = t646;

    // 0x140e9a838: and eax, esi
    *(bytes<0>*)<sym> = t647;

    // 0x140e9a84e: and esi, 0x4b8a83
    *(bytes<0>*)<sym> = t648;

    // 0x140e9a857: cmp r8d, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x140e9a860: cmp eax, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x140e9a867: add r9d, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x140e9a870: lea r10d, [r9 + r8]
    *(bytes<0>*)<sym> = t652;

    // 0x140e9a877: and r8d, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x140e9a87a: sub r10d, esi
    *(bytes<0>*)<sym> = t654;

    // 0x140e9a87d: sub r10d, edi
    *(bytes<0>*)<sym> = t655;

    // 0x140e9a883: and r12d, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x140e9a898: and ecx, 0x18a81
    *(bytes<0>*)<sym> = t657;

    // 0x140e9a8a0: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t658;

    // 0x140e9a8aa: and eax, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x140e9a8b6: cmp r8d, r14d
    *(bytes<0>*)<sym> = t660;

    // 0x140e9a8bd: or r9d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x140e9a8c0: add esi, edi
    *(bytes<0>*)<sym> = t662;

    // 0x140e9a8c2: neg esi
    *(bytes<0>*)<sym> = t663;

    // 0x140e9a8c6: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t664;

    // 0x140e9a8cf: and eax, edi
    *(bytes<0>*)<sym> = t665;

    // 0x140e9a8d3: cmp r12d, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x140e9a8e1: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x9f;
    *(uint8_t*)0x7fff001fee46 = 0x7c;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0x3e;
    *(uint8_t*)0x7fff001fee41 = 0x3b;
    *(uint64_t*)0x7fff001fee40 = v8834;

    // 0x140e9a8e5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t667;
    *(uint8_t*)0x7fff001fee4e = t668;
    *(uint8_t*)0x7fff001fee4d = t669;
    *(uint8_t*)0x7fff001fee4c = t670;
    *(uint8_t*)0x7fff001fee4b = t671;
    *(uint8_t*)0x7fff001fee4a = t672;
    *(uint8_t*)0x7fff001fee49 = t673;
    *(uint64_t*)0x7fff001fee48 = v8409;

    // 0x140e9a8ee: or esi, eax
    *(bytes<0>*)<sym> = t674;

    // 0x140e9a8f0: add esi, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x140e9a8f2: add r9d, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x140e9a8f5: sub r9d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x140e9a8f8: add r9d, 0x2c540
    *(bytes<0>*)<sym> = t678;

    // 0x140e9a952: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v9011;

    // 0x140e9a97b: movzx r11d, dl
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x140e9a989: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t681;
    *(uint8_t*)0x7fff001feda6 = t682;
    *(uint8_t*)0x7fff001feda5 = t683;
    *(uint8_t*)0x7fff001feda4 = t684;
    *(uint8_t*)0x7fff001feda3 = t685;
    *(uint8_t*)0x7fff001feda2 = t686;
    *(uint8_t*)0x7fff001feda1 = t687;
    *(uint64_t*)0x7fff001feda0 = v9079;

    // 0x140e9a9c2: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t688;
    *(uint8_t*)0x7fff001fee8e = t689;
    *(uint8_t*)0x7fff001fee8d = t690;
    *(uint8_t*)0x7fff001fee8c = t691;
    *(uint8_t*)0x7fff001fee8b = t692;
    *(uint8_t*)0x7fff001fee8a = t693;
    *(uint8_t*)0x7fff001fee89 = t694;
    *(uint64_t*)0x7fff001fee88 = v9150;

    // 0x140e9aa08: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v9255;

    // 0x140e9aa21: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t695;
    *(uint8_t*)0x7fff001fee0e = t696;
    *(uint8_t*)0x7fff001fee0d = t697;
    *(uint8_t*)0x7fff001fee0c = t698;
    *(uint8_t*)0x7fff001fee0b = t685;
    *(uint8_t*)0x7fff001fee0a = t686;
    *(uint8_t*)0x7fff001fee09 = t687;
    *(uint64_t*)0x7fff001fee08 = v9286;

    // 0x140e9aa2c: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t699;
    *(uint8_t*)0x7fff001feece = t700;
    *(uint8_t*)0x7fff001feecd = t701;
    *(uint8_t*)0x7fff001feecc = t702;
    *(uint8_t*)0x7fff001feecb = t703;
    *(uint8_t*)0x7fff001feeca = t704;
    *(uint8_t*)0x7fff001feec9 = t705;
    *(uint64_t*)0x7fff001feec8 = v9308;

    // 0x140e9aa70: movzx eax, cl
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x140e9aa85: mov r9d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x140e9aa88: or r9d, 3
    *(bytes<0>*)<sym> = t709;

    // 0x140e9aa8c: neg r9d
    *(bytes<0>*)<sym> = t710;

    // 0x140e9aa8f: add edx, r9d
    *(bytes<0>*)<sym> = t711;

    // 0x140e9aa92: add edx, 3
    *(bytes<0>*)<sym> = t712;

    // 0x140e9aace: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t713;
    *(uint8_t*)0x7fff001fef2e = t714;
    *(uint8_t*)0x7fff001fef2d = t715;
    *(uint8_t*)0x7fff001fef2c = t716;
    *(uint8_t*)0x7fff001fef2b = t717;
    *(uint8_t*)0x7fff001fef2a = t718;
    *(uint8_t*)0x7fff001fef29 = t719;
    *(uint64_t*)0x7fff001fef28 = v9527;

    // 0x140e9aaf2: imul edx, dword ptr [rbp - 0x80], 0xfda149c1
    *(bytes<0>*)<sym> = t720;

    // 0x140e9ab2d: movzx edi, byte ptr [rbp - 4]
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t721;

    // 0x140e9ab4c: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t722;
    *(uint8_t*)0x7fff001fef36 = t723;
    *(uint8_t*)0x7fff001fef35 = t724;
    *(uint8_t*)0x7fff001fef34 = t725;
    *(uint8_t*)0x7fff001fef33 = t726;
    *(uint8_t*)0x7fff001fef32 = t727;
    *(uint8_t*)0x7fff001fef31 = t728;
    *(uint64_t*)0x7fff001fef30 = v9694;

    // 0x140e9ab80: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t729;
    *(uint8_t*)0x7fff001fef3e = t730;
    *(uint8_t*)0x7fff001fef3d = t731;
    *(uint8_t*)0x7fff001fef3c = t732;
    *(uint8_t*)0x7fff001fef3b = t733;
    *(uint8_t*)0x7fff001fef3a = t734;
    *(uint8_t*)0x7fff001fef39 = t735;
    *(uint64_t*)0x7fff001fef38 = v9759;

    // 0x140e9abff: and r10d, 0x2a8491
    *(bytes<0>*)<sym> = t736;

    // 0x140e9ac06: cmp r8, r9
    *(bytes<0>*)<sym> = t737;

    // 0x140e9ac09: adc eax, 0
    *(bytes<0>*)<sym> = t738;

    // 0x140e9ac0f: cmp r8, rdi
    *(bytes<0>*)<sym> = t739;

    // 0x140e9ac12: sbb eax, r10d
    *(bytes<0>*)<sym> = t740;

    // 0x140e9ac15: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t741;
    *(uint8_t*)0x7fff001fef46 = t742;
    *(uint8_t*)0x7fff001fef45 = t743;
    *(uint8_t*)0x7fff001fef44 = t744;
    *(uint8_t*)0x7fff001fef43 = t745;
    *(uint8_t*)0x7fff001fef42 = t746;
    *(uint8_t*)0x7fff001fef41 = t747;
    *(uint64_t*)0x7fff001fef40 = v9813;

    // 0x140e9ac1d: add eax, 0x154248
    *(bytes<0>*)<sym> = t748;

    // 0x140e9ac5f: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t749;
    *(uint8_t*)0x7fff001fef66 = t750;
    *(uint8_t*)0x7fff001fef65 = t751;
    *(uint8_t*)0x7fff001fef64 = t752;
    *(uint8_t*)0x7fff001fef63 = t753;
    *(uint8_t*)0x7fff001fef62 = t754;
    *(uint8_t*)0x7fff001fef61 = t755;
    *(uint64_t*)0x7fff001fef60 = v10045;

    // 0x140e9ac83: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t756;
    *(uint8_t*)0x7fff001fef96 = t757;
    *(uint8_t*)0x7fff001fef95 = t758;
    *(uint8_t*)0x7fff001fef94 = t759;
    *(uint8_t*)0x7fff001fef93 = t760;
    *(uint8_t*)0x7fff001fef92 = t761;
    *(uint8_t*)0x7fff001fef91 = t762;
    *(uint64_t*)0x7fff001fef90 = v10082;

    // 0x140e9acca: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t763;
    *(uint8_t*)0x7fff001fef9e = t764;
    *(uint8_t*)0x7fff001fef9d = t765;
    *(uint8_t*)0x7fff001fef9c = t766;
    *(uint8_t*)0x7fff001fef9b = t767;
    *(uint8_t*)0x7fff001fef9a = t768;
    *(uint8_t*)0x7fff001fef99 = t769;
    *(uint64_t*)0x7fff001fef98 = v10166;

    // 0x140e9ad4b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t770;
    *(uint8_t*)0x7fff001fefb6 = t771;
    *(uint8_t*)0x7fff001fefb5 = t772;
    *(uint8_t*)0x7fff001fefb4 = t773;
    *(uint8_t*)0x7fff001fefb3 = t774;
    *(uint8_t*)0x7fff001fefb2 = t775;
    *(uint8_t*)0x7fff001fefb1 = t776;
    *(uint64_t*)0x7fff001fefb0 = v10321;

    // 0x140e9ad53: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = v4811;
    *(uint8_t*)0x7fff001fefde = v4812;
    *(uint8_t*)0x7fff001fefdd = v4813;
    *(uint8_t*)0x7fff001fefdc = v4814;
    *(uint8_t*)0x7fff001fefdb = v4815;
    *(uint8_t*)0x7fff001fefda = v4816;
    *(uint8_t*)0x7fff001fefd9 = v4817;
    *(uint64_t*)0x7fff001fefd8 = v10299;

    // 0x140e9ad75: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10362;

    // 0x140e9adad: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10415;

    // 0x14038e02d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14038e032;

    // 0x14038e03a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14038e03e;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v10630;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t777;
    *(uint8_t*)0x7fff001fefee = t778;
    *(uint8_t*)0x7fff001fefed = t779;
    *(uint8_t*)0x7fff001fefec = t780;
    *(uint8_t*)0x7fff001fefeb = t781;
    *(uint8_t*)0x7fff001fefea = t782;
    *(uint8_t*)0x7fff001fefe9 = t783;
    *(uint64_t*)0x7fff001fefe8 = v10638;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v10670;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint8_t*)0x7fff001fefdb = t795;
    *(uint8_t*)0x7fff001fefda = t796;
    *(uint8_t*)0x7fff001fefd9 = t797;
    *(uint64_t*)0x7fff001fefd8 = v10668;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff087 = t798;
    *(uint8_t*)0x7fff001ff086 = t799;
    *(uint8_t*)0x7fff001ff085 = t800;
    *(uint8_t*)0x7fff001ff084 = t801;
    *(uint8_t*)0x7fff001ff083 = t802;
    *(uint8_t*)0x7fff001ff082 = t803;
    *(uint8_t*)0x7fff001ff081 = t804;
    *(uint64_t*)0x7fff001ff080 = v10754;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0x2b83f4c37d303166: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t805;
    *(uint8_t*)0x2b83f4c37d303166 = t805;

    // 0x2b83f4c37d303168: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t806;
    *(uint8_t*)0x2b83f4c37d303166 = t806;

    // 0x2b83f4c37d30316a: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t807;
    *(uint8_t*)0x2b83f4c37d303166 = t807;

    // 0x2b83f4c37d30316c: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t808;
    *(uint8_t*)0x2b83f4c37d303166 = t808;

    // 0x2b83f4c37d30316e: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t809;
    *(uint8_t*)0x2b83f4c37d303166 = t809;

    // 0x2b83f4c37d303170: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t810;
    *(uint8_t*)0x2b83f4c37d303166 = t810;

    // 0x2b83f4c37d303172: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t811;
    *(uint8_t*)0x2b83f4c37d303166 = t811;

    // 0x2b83f4c37d303174: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t812;
    *(uint8_t*)0x2b83f4c37d303166 = t812;

    // 0x2b83f4c37d303176: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t813;
    *(uint8_t*)0x2b83f4c37d303166 = t813;

    // 0x2b83f4c37d303178: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t814;
    *(uint8_t*)0x2b83f4c37d303166 = t814;

    // 0x2b83f4c37d30317a: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t815;
    *(uint8_t*)0x2b83f4c37d303166 = t815;

    // 0x2b83f4c37d30317c: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t816;
    *(uint8_t*)0x2b83f4c37d303166 = t816;

    // 0x2b83f4c37d30317e: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t817;
    *(uint8_t*)0x2b83f4c37d303166 = t817;

    // 0x2b83f4c37d303180: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t818;
    *(uint8_t*)0x2b83f4c37d303166 = t818;

    // 0x2b83f4c37d303182: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t819;
    *(uint8_t*)0x2b83f4c37d303166 = t819;

    // 0x2b83f4c37d303184: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t820;
    *(uint8_t*)0x2b83f4c37d303166 = t820;

    // 0x2b83f4c37d303186: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t821;
    *(uint8_t*)0x2b83f4c37d303166 = t821;

    // 0x2b83f4c37d303188: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t822;
    *(uint8_t*)0x2b83f4c37d303166 = t822;

    // 0x2b83f4c37d30318a: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t823;
    *(uint8_t*)0x2b83f4c37d303166 = t823;

    // 0x2b83f4c37d30318c: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t824;
    *(uint8_t*)0x2b83f4c37d303166 = t824;

    // 0x2b83f4c37d30318e: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t825;
    *(uint8_t*)0x2b83f4c37d303166 = t825;

    // 0x2b83f4c37d303190: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t826;
    *(uint8_t*)0x2b83f4c37d303166 = t826;

    // 0x2b83f4c37d303192: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t827;
    *(uint8_t*)0x2b83f4c37d303166 = t827;

    // 0x2b83f4c37d303194: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t828;
    *(uint8_t*)0x2b83f4c37d303166 = t828;

    // 0x2b83f4c37d303196: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t829;
    *(uint8_t*)0x2b83f4c37d303166 = t829;

    // 0x2b83f4c37d303198: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t830;
    *(uint8_t*)0x2b83f4c37d303166 = t830;

    // 0x2b83f4c37d30319a: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t831;
    *(uint8_t*)0x2b83f4c37d303166 = t831;

    // 0x2b83f4c37d30319c: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t832;
    *(uint8_t*)0x2b83f4c37d303166 = t832;

    // 0x2b83f4c37d30319e: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t833;
    *(uint8_t*)0x2b83f4c37d303166 = t833;

    // 0x2b83f4c37d3031a0: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t834;
    *(uint8_t*)0x2b83f4c37d303166 = t834;

    // 0x2b83f4c37d3031a2: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t835;
    *(uint8_t*)0x2b83f4c37d303166 = t835;

    // 0x2b83f4c37d3031a4: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t836;
    *(uint8_t*)0x2b83f4c37d303166 = t836;

    // 0x2b83f4c37d3031a6: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t837;
    *(uint8_t*)0x2b83f4c37d303166 = t837;

    // 0x2b83f4c37d3031a8: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t838;
    *(uint8_t*)0x2b83f4c37d303166 = t838;

    // 0x2b83f4c37d3031aa: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t839;
    *(uint8_t*)0x2b83f4c37d303166 = t839;

    // 0x2b83f4c37d3031ac: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t840;
    *(uint8_t*)0x2b83f4c37d303166 = t840;

    // 0x2b83f4c37d3031ae: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t841;
    *(uint8_t*)0x2b83f4c37d303166 = t841;

    // 0x2b83f4c37d3031b0: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t842;
    *(uint8_t*)0x2b83f4c37d303166 = t842;

    // 0x2b83f4c37d3031b2: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t843;
    *(uint8_t*)0x2b83f4c37d303166 = t843;

    // 0x2b83f4c37d3031b4: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t844;
    *(uint8_t*)0x2b83f4c37d303166 = t844;

    // 0x2b83f4c37d3031b6: add byte ptr [rax], al
    *(uint8_t*)0x2b83f4c37d303166 = t845;
    *(uint8_t*)0x2b83f4c37d303166 = t845;
```

# Devirtualized pseudocode — chain driver_140476612

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476612` |
| seed | `0x900f7b3e6f9d302f` |
| insns_emulated | `3925` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782caccb92` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1165 |
| raw mem_writes | 6533 |
| stmts after lifting | 2552 |
| constant-only writes before fold | 1433 |
| constant-only writes after fold  | 1433 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 789 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x7fff001ff020
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782caccb94
```

## CSE common sub-expressions

```
    t1 = (v5256 ^ v5254)
    t2 = (v5258 * v5254)
    t3 = (v5269 >> 0x3c)
    t4 = (v5278 >> 0x20)
    t5 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
    t6 = (v5287 ^ v5265)
    t7 = (v5303 ^ v5301)
    t8 = (v5307 * v5301)
    t9 = (v5318 >> 0x3c)
   t10 = (v5327 >> 0x20)
   t11 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t12 = (v5294 * v5254)
   t13 = (v5336 ^ v5314)
   t14 = (v5347 * v5301)
   t15 = (v5354 ^ v5343)
   t16 = (v5367 ^ v5365)
   t17 = (v5369 * v5365)
   t18 = (v5380 >> 0x3c)
   t19 = (v5389 >> 0x20)
   t20 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t21 = (v5405 ^ v5358)
   t22 = (v5398 ^ v5376)
   t23 = (v5414 * v5365)
   t24 = (v5421 ^ v5343)
   t25 = (v5432 ^ v5425)
   t26 = (v5434 | v5407)
   t27 = concat(0x0, ((v5503 == 1) ? 0x1 : 0x0))
   t28 = (v5509 ^ v5507)
   t29 = (v5511 * v5507)
   t30 = (v5522 >> 0x3c)
   t31 = (v5531 >> 0x20)
   t32 = (v5533 >> (zext<64>(extract<7:0>(v5524)) & 0x3f))
   t33 = (v5540 ^ v5518)
   t34 = (v5547 * v5507)
   t35 = concat(0x0, (0x1 & ((v5503 == 1) ? 0x1 : 0x0)))
   t36 = (v5554 ^ v5343)
   t37 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t38 = (v5595 ^ v5593)
   t39 = (v5597 * v5593)
   t40 = (v5608 >> 0x3c)
   t41 = (v5617 >> 0x20)
   t42 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
   t43 = zext<?>(v5634)
   t44 = zext<?>(v5637)
   t45 = (v5626 ^ v5604)
   t46 = (v5656 * v5593)
   t47 = (v5663 ^ v5343)
   t48 = (v5667 - v5674)
   t49 = (v5690 + v5682)
   t50 = (v5692 * v5638)
   t51 = (v5700 + v5674)
   t52 = (v5716 ^ v5714)
   t53 = (v5718 * v5714)
   t54 = (v5729 >> 0x3c)
   t55 = (v5738 >> 0x20)
   t56 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t57 = (v5747 ^ v5725)
   t58 = (v5763 ^ v5761)
   t59 = (v5765 * v5761)
   t60 = (v5776 >> 0x3c)
   t61 = (v5785 >> 0x20)
   t62 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t63 = (v5754 * v5714)
   t64 = (v5794 ^ v5772)
   t65 = (v5805 * v5761)
   t66 = (v5812 ^ v5801)
   t67 = (v5825 ^ v5823)
   t68 = (v5827 * v5823)
   t69 = (v5838 >> 0x3c)
   t70 = (v5847 >> 0x20)
   t71 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
   t72 = (v5863 ^ v5816)
   t73 = (v5856 ^ v5834)
   t74 = (v5872 * v5823)
   t75 = (v5879 ^ v5801)
   t76 = (v5890 ^ v5883)
   t77 = (v5910 - v5712)
   t78 = (v5892 | v5865)
   t79 = concat(extract<63:8>(v5941), ((v5946 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5941), 0x0)
   t81 = (v5959 ^ v5957)
   t82 = (v5972 * v5957)
   t83 = (v5983 >> 0x3c)
   t84 = (v5992 >> 0x20)
   t85 = (v5994 >> (zext<64>(extract<7:0>(v5985)) & 0x3f))
   t86 = (v6001 ^ v5979)
   t87 = (v6008 * v5957)
   t88 = (v6015 ^ v5801)
   t89 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
   t90 = (v6087 ^ v6085)
   t91 = (v6089 * v6085)
   t92 = (v6100 >> 0x3c)
   t93 = (v6109 >> 0x20)
   t94 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
   t95 = (v6118 ^ v6096)
   t96 = (v6125 * v6085)
   t97 = (v6132 ^ v5801)
   t98 = (v6154 - v5920)
   t99 = (v6176 + v6166)
  t100 = (v6450 - v6429)
  t101 = (v6665 - v6437)
  t102 = (v6699 + v6691)
  t103 = (v6738 ^ v6734)
  t104 = (v6740 * v6734)
  t105 = (v6751 >> 0x3c)
  t106 = (v6760 >> 0x20)
  t107 = (v6762 >> (zext<64>(extract<7:0>(v6753)) & 0x3f))
  t108 = (v6776 - v6726)
  t109 = (v6769 ^ v6747)
  t110 = (v6786 * v6734)
  t111 = (v6799 ^ v6797)
  t112 = (v6801 * v6797)
  t113 = (v6812 >> 0x3c)
  t114 = (v6821 >> 0x20)
  t115 = (v6823 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t116 = (v6830 ^ v6808)
  t117 = (v6837 * v6797)
  t118 = (v6844 ^ v6793)
  t119 = (v6857 ^ v6855)
  t120 = (v6859 * v6855)
  t121 = (v6870 >> 0x3c)
  t122 = (v6879 >> 0x20)
  t123 = (v6881 >> (zext<64>(extract<7:0>(v6872)) & 0x3f))
  t124 = (v6895 ^ v6848)
  t125 = (v6888 ^ v6866)
  t126 = (v6904 * v6855)
  t127 = (v6911 ^ v6793)
  t128 = (v6922 ^ v6915)
  t129 = (v6924 | v6897)
  t130 = concat(extract<63:8>(v6961), ((v6966 == 1) ? 0x1 : 0x0))
  t131 = (v6972 ^ v6970)
  t132 = (v6974 * v6970)
  t133 = (v6985 >> 0x3c)
  t134 = (v6994 >> 0x20)
  t135 = (v6996 >> (zext<64>(extract<7:0>(v6987)) & 0x3f))
  t136 = concat(extract<63:8>(v6961), 0x0)
  t137 = (v7003 ^ v6981)
  t138 = (v7017 * v6970)
  t139 = (v7024 ^ v6793)
  t140 = concat(0x0, ((v7043 == 1) ? 0x1 : 0x0))
  t141 = (v6736 ^ v7075)
  t142 = (v7077 * v7075)
  t143 = (v7088 >> 0x3c)
  t144 = (v7097 >> 0x20)
  t145 = (v7099 >> (zext<64>(extract<7:0>(v7090)) & 0x3f))
  t146 = (v7106 ^ v7084)
  t147 = (v7113 * v7075)
  t148 = (v7120 ^ v6793)
  t149 = (v7142 - v7144)
  t150 = (v7194 + v7186)
  t151 = (v7204 + v5101)
  t152 = concat(extract<63:8>(v7255), 0x0)
  t153 = concat(extract<63:8>(v7255), 0xe6)
  t154 = zext<?>(v7320)
  t155 = zext<?>(v7330)
  t156 = (v7338 - v7340)
  t157 = zext<?>(v7350)
  t158 = (v7360 * v7342)
  t159 = -(v7340)
  t160 = (v7399 - v7395)
  t161 = (v7342 - v7395)
  t162 = (v7395 + v7340)
  t163 = (v7516 - v7518)
  t164 = (v7564 + v7518)
  t165 = (v7589 | v7316)
  t166 = (v7596 * v7614)
  t167 = (v7622 * v7620)
  t168 = (v7624 + v2800)
  t169 = (v7616 * v7636)
  t170 = (v7644 + v7638)
  t171 = (v7656 + v7638)
  t172 = zext<?>(v7729)
  t173 = zext<?>(v7737)
  t174 = zext<?>(v7752)
  t175 = zext<?>(v7755)
  t176 = zext<?>(v7763)
  t177 = (v7727 >> 0x1d)
  t178 = zext<?>(v7785)
  t179 = zext<?>(v7788)
  t180 = zext<?>(v7805)
  t181 = zext<?>(v7808)
  t182 = concat(0x0, (((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7877)
  t184 = zext<?>(v7893)
  t185 = zext<?>(v7902)
  t186 = (v7894 << 0x1d)
  t187 = (v7924 >> 0x3a)
  t188 = concat(0x0, extract<7:0>(v7926))
  t189 = concat(extract<63:8>(v7789), 0x0)
  t190 = (0xfffffffffffc2f4b + (v8000 + v8002))
  t191 = concat(extract<63:8>(v8043), (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v8069)
  t193 = zext<?>(v8078)
  t194 = concat(extract<63:8>(v8079), ((v8092 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)) | (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, ((((((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)) | (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7926)))
  t198 = concat(0x0, (extract<7:0>(v7926) - ((((((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)) | (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7926))))
  t199 = (v8142 & v7917)
  t200 = zext<?>(v8152)
  t201 = (v8153 << 0x3a)
  t202 = (v8144 | v8155)
  t203 = (v8169 - v8162)
  t204 = (v8179 + v8162)
  t205 = (v8261 * v8263)
  t206 = (v8230 + v8265)
  t207 = -(v8269)
  t208 = (v8277 + v4033)
  t209 = -(v8285)
  t210 = (v8234 + v8315)
  t211 = (v8253 - v8315)
  t212 = zext<?>(v8424)
  t213 = zext<?>(v8432)
  t214 = (v8442 * v8405)
  t215 = (v8415 * v8474)
  t216 = (v8474 - v8482)
  t217 = (v8162 - v8486)
  t218 = (v8574 - v8566)
  t219 = (v8576 + v8584)
  t220 = (v8619 * v8586)
  t221 = (v8636 - v8628)
  t222 = (v8644 + v8584)
  t223 = (v8586 - v8628)
  t224 = (v8628 + v8566)
  t225 = (v8700 + v8692)
  t226 = (v8729 + v6136)
  t227 = (v8731 + v8743)
  t228 = (v8904 + v7124)
  t229 = (v8942 + v8934)
  t230 = (v9012 | v8626)
  t231 = (v9021 * v9014)
  t232 = (v9014 * v9027)
  t233 = (v9033 + v9029)
  t234 = (v9047 + v8000)
  t235 = (v9069 + v9061)
  t236 = (v8000 + v9083)
  t237 = (v9113 + v9111)
  t238 = (v9023 + v8882)
  t239 = (v9175 + v9167)
  t240 = (v9177 + v8004)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v5114)
  t326 = extract<55:48>(v5114)
  t327 = extract<47:40>(v5114)
  t328 = extract<39:32>(v5114)
  t329 = extract<31:24>(v5114)
  t330 = extract<23:16>(v5114)
  t331 = extract<15:8>(v5114)
  t332 = extract<63:56>(v5127)
  t333 = extract<55:48>(v5127)
  t334 = extract<47:40>(v5127)
  t335 = extract<39:32>(v5127)
  t336 = extract<31:24>(v5127)
  t337 = extract<23:16>(v5127)
  t338 = extract<15:8>(v5127)
  t339 = extract<63:56>(v5140)
  t340 = extract<55:48>(v5140)
  t341 = extract<47:40>(v5140)
  t342 = extract<39:32>(v5140)
  t343 = extract<31:24>(v5140)
  t344 = extract<23:16>(v5140)
  t345 = extract<15:8>(v5140)
  t346 = extract<63:56>(v5153)
  t347 = extract<55:48>(v5153)
  t348 = extract<47:40>(v5153)
  t349 = extract<39:32>(v5153)
  t350 = extract<31:24>(v5153)
  t351 = extract<23:16>(v5153)
  t352 = extract<15:8>(v5153)
  t353 = extract<63:56>(v5166)
  t354 = extract<55:48>(v5166)
  t355 = extract<47:40>(v5166)
  t356 = extract<39:32>(v5166)
  t357 = extract<31:24>(v5166)
  t358 = extract<23:16>(v5166)
  t359 = extract<15:8>(v5166)
  t360 = extract<63:56>(v5181)
  t361 = extract<55:48>(v5181)
  t362 = extract<47:40>(v5181)
  t363 = extract<39:32>(v5181)
  t364 = extract<31:24>(v5181)
  t365 = extract<23:16>(v5181)
  t366 = extract<15:8>(v5181)
  t367 = (v5565 - v5572)
  t368 = (0x1 & ((v5503 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v5633)
  t370 = (extract<31:0>(v5591) & v5634)
  t371 = extract<63:56>(v5638)
  t372 = extract<55:48>(v5638)
  t373 = extract<47:40>(v5638)
  t374 = extract<39:32>(v5638)
  t375 = extract<31:24>(v5637)
  t376 = extract<23:16>(v5637)
  t377 = extract<15:8>(v5637)
  t378 = extract<63:56>(v5305)
  t379 = extract<55:48>(v5305)
  t380 = extract<47:40>(v5305)
  t381 = extract<39:32>(v5305)
  t382 = extract<31:24>(v5305)
  t383 = extract<23:16>(v5305)
  t384 = extract<15:8>(v5305)
  t385 = (v6019 - v6026)
  t386 = extract<63:56>(v6136)
  t387 = extract<55:48>(v6136)
  t388 = extract<47:40>(v6136)
  t389 = extract<39:32>(v6136)
  t390 = extract<31:24>(v6136)
  t391 = extract<23:16>(v6136)
  t392 = extract<15:8>(v6136)
  t393 = extract<63:56>(v6164)
  t394 = extract<55:48>(v6164)
  t395 = extract<47:40>(v6164)
  t396 = extract<39:32>(v6164)
  t397 = extract<31:24>(v6164)
  t398 = extract<23:16>(v6164)
  t399 = extract<15:8>(v6164)
  t400 = (v7028 - v7035)
  t401 = extract<63:56>(v7124)
  t402 = extract<55:48>(v7124)
  t403 = extract<47:40>(v7124)
  t404 = extract<39:32>(v7124)
  t405 = extract<31:24>(v7124)
  t406 = extract<23:16>(v7124)
  t407 = extract<15:8>(v7124)
  t408 = extract<63:56>(v7255)
  t409 = extract<55:48>(v7255)
  t410 = extract<47:40>(v7255)
  t411 = extract<39:32>(v7255)
  t412 = extract<31:24>(v7255)
  t413 = extract<23:16>(v7255)
  t414 = extract<15:8>(v7255)
  t415 = (v5637 | 0xe6)
  t416 = (0xe7 & v7320)
  t417 = (v7330 & 0x1)
  t418 = extract<63:56>(v7490)
  t419 = extract<55:48>(v7490)
  t420 = extract<47:40>(v7490)
  t421 = extract<39:32>(v7490)
  t422 = extract<31:24>(v7490)
  t423 = extract<23:16>(v7490)
  t424 = extract<15:8>(v7490)
  t425 = extract<63:56>(v7568)
  t426 = extract<55:48>(v7568)
  t427 = extract<47:40>(v7568)
  t428 = extract<39:32>(v7568)
  t429 = extract<31:24>(v7568)
  t430 = extract<23:16>(v7568)
  t431 = extract<15:8>(v7568)
  t432 = extract<63:56>(v7596)
  t433 = extract<55:48>(v7596)
  t434 = extract<47:40>(v7596)
  t435 = extract<39:32>(v7596)
  t436 = extract<31:24>(v7596)
  t437 = extract<23:16>(v7596)
  t438 = extract<15:8>(v7596)
  t439 = extract<31:0>(v7727)
  t440 = (v7752 & 0x1fffffff)
  t441 = (v7737 & 0x1fffffff)
  t442 = extract<31:0>(v7778)
  t443 = (v7785 & 0x1fffffff)
  t444 = -(v7763)
  t445 = (v7805 & 0x1fffffff)
  t446 = -(extract<31:0>(v7848))
  t447 = (0x1fffffff & v7893)
  t448 = (v7902 - v7877)
  t449 = extract<63:56>(v8004)
  t450 = extract<55:48>(v8004)
  t451 = extract<47:40>(v8004)
  t452 = extract<39:32>(v8004)
  t453 = extract<31:24>(v8004)
  t454 = extract<23:16>(v8004)
  t455 = extract<15:8>(v8004)
  t456 = extract<63:56>(v8030)
  t457 = extract<55:48>(v8030)
  t458 = extract<47:40>(v8030)
  t459 = extract<39:32>(v8030)
  t460 = extract<31:24>(v8030)
  t461 = extract<23:16>(v8030)
  t462 = extract<15:8>(v8030)
  t463 = extract<63:56>(v8043)
  t464 = extract<55:48>(v8043)
  t465 = extract<47:40>(v8043)
  t466 = extract<39:32>(v8043)
  t467 = extract<31:24>(v8043)
  t468 = extract<23:16>(v8043)
  t469 = extract<15:8>(v8043)
  t470 = extract<63:56>(v7717)
  t471 = extract<55:48>(v7717)
  t472 = extract<47:40>(v7717)
  t473 = extract<39:32>(v7717)
  t474 = extract<31:24>(v7717)
  t475 = extract<23:16>(v7717)
  t476 = extract<15:8>(v7717)
  t477 = (v7808 + extract<31:0>(v7848))
  t478 = -(v8069)
  t479 = (v8078 & 0x1fffffff)
  t480 = (extract<7:0>(v7926) - ((((((~(v7842) & ~(v7846)) == 1) ? 0x1 : 0x0) & ((v8092 == 1) ? 0x1 : 0x0)) | (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7926)))
  t481 = zext<?>(v8151)
  t482 = extract<63:56>(v8183)
  t483 = extract<55:48>(v8183)
  t484 = extract<47:40>(v8183)
  t485 = extract<39:32>(v8183)
  t486 = extract<31:24>(v8183)
  t487 = extract<23:16>(v8183)
  t488 = extract<15:8>(v8183)
  t489 = extract<63:56>(v8373)
  t490 = extract<55:48>(v8373)
  t491 = extract<47:40>(v8373)
  t492 = extract<39:32>(v8373)
  t493 = extract<31:24>(v8373)
  t494 = extract<23:16>(v8373)
  t495 = extract<15:8>(v8373)
  t496 = (0xe7 & extract<31:0>(v8415))
  t497 = (v8424 & 0x1)
  t498 = extract<63:56>(v8453)
  t499 = extract<55:48>(v8453)
  t500 = extract<47:40>(v8453)
  t501 = extract<39:32>(v8453)
  t502 = extract<31:24>(v8453)
  t503 = extract<23:16>(v8453)
  t504 = extract<15:8>(v8453)
  t505 = extract<63:56>(v8536)
  t506 = extract<55:48>(v8536)
  t507 = extract<47:40>(v8536)
  t508 = extract<39:32>(v8536)
  t509 = extract<31:24>(v8536)
  t510 = extract<23:16>(v8536)
  t511 = extract<15:8>(v8536)
  t512 = extract<63:56>(v8710)
  t513 = extract<55:48>(v8710)
  t514 = extract<47:40>(v8710)
  t515 = extract<39:32>(v8710)
  t516 = extract<31:24>(v8710)
  t517 = extract<23:16>(v8710)
  t518 = extract<15:8>(v8710)
  t519 = extract<7:0>(v9251)
  t520 = (0x2 * extract<7:0>(v9251))
  t521 = (0x3 * extract<7:0>(v9251))
  t522 = (0x4 * extract<7:0>(v9251))
  t523 = (0x5 * extract<7:0>(v9251))
  t524 = (0x6 * extract<7:0>(v9251))
  t525 = (0x7 * extract<7:0>(v9251))
  t526 = (0x8 * extract<7:0>(v9251))
  t527 = (0x9 * extract<7:0>(v9251))
  t528 = (0xa * extract<7:0>(v9251))
  t529 = (0xb * extract<7:0>(v9251))
  t530 = (0xc * extract<7:0>(v9251))
  t531 = (0xd * extract<7:0>(v9251))
  t532 = (0xe * extract<7:0>(v9251))
  t533 = (0xf * extract<7:0>(v9251))
  t534 = (0x10 * extract<7:0>(v9251))
  t535 = (0x11 * extract<7:0>(v9251))
  t536 = (0x12 * extract<7:0>(v9251))
  t537 = (0x13 * extract<7:0>(v9251))
  t538 = (0x14 * extract<7:0>(v9251))
  t539 = (0x15 * extract<7:0>(v9251))
  t540 = (0x16 * extract<7:0>(v9251))
  t541 = (0x17 * extract<7:0>(v9251))
  t542 = (0x18 * extract<7:0>(v9251))
  t543 = (0x19 * extract<7:0>(v9251))
  t544 = (0x1a * extract<7:0>(v9251))
  t545 = (0x1b * extract<7:0>(v9251))
  t546 = (0x1c * extract<7:0>(v9251))
  t547 = (0x1d * extract<7:0>(v9251))
  t548 = (0x1e * extract<7:0>(v9251))
  t549 = (0x1f * extract<7:0>(v9251))
  t550 = (0x20 * extract<7:0>(v9251))
  t551 = (0x21 * extract<7:0>(v9251))
  t552 = (0x22 * extract<7:0>(v9251))
  t553 = (0x23 * extract<7:0>(v9251))
  t554 = (0x24 * extract<7:0>(v9251))
  t555 = (0x25 * extract<7:0>(v9251))
  t556 = (0x26 * extract<7:0>(v9251))
  t557 = (0x27 * extract<7:0>(v9251))
  t558 = (0x28 * extract<7:0>(v9251))
  t559 = (0x29 * extract<7:0>(v9251))
  t560 = (0x2a * extract<7:0>(v9251))
  t561 = (0x2b * extract<7:0>(v9251))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415c839b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cca441: mov rbp, rsp
    rbp = v2770;

    // 0x140cca44b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140cca453: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140cca47f: mov rax, rcx
    rax = v2800;

    // 0x140cca48d: mov r8, r12
    r8 = v2673;

    // 0x140cca497: mov r12, rcx
    r12 = v2800;

    // 0x140cca4b2: mov rdi, rcx
    rdi = v2904;

    // 0x140cca4d8: mov rdx, rcx
    rdx = v2944;

    // 0x140cca4f9: mov rax, r9
    rax = v2792;

    // 0x140cca502: imul rcx, rdx
    rcx = v2988;

    // 0x140cca509: mov r9, rdi
    r9 = v3000;

    // 0x140cca55f: mov rdi, rax
    rdi = v3100;

    // 0x140cca598: mov r10, rcx
    r10 = v3175;

    // 0x140cca59f: mov r14, qword ptr [r8 + 0xf0]
    r14 = v2406;

    // 0x140cca5a6: mov rsi, r14
    rsi = v3190;

    // 0x140cca5b7: mov rax, rsi
    rax = v3194;

    // 0x140cca5bd: mov rcx, rax
    rcx = v3205;

    // 0x140cca5cf: sub rax, rdi
    rax = v3226;

    // 0x140cca601: mov r10, rax
    r10 = v3277;

    // 0x140cca604: add r10, rcx
    r10 = v3210;

    // 0x140cca634: mov rcx, r10
    rcx = v3284;

    // 0x140cca641: mov rdi, r10
    rdi = v3284;

    // 0x140cca673: mov rax, r10
    rax = v3284;

    // 0x140cca6d0: mov r10, rax
    r10 = v3642;

    // 0x140cca6df: mov rsi, r14
    rsi = v3190;

    // 0x140cca6e5: mov rbx, r14
    rbx = v3190;

    // 0x140cca6fd: mov rdx, rcx
    rdx = v3700;

    // 0x140cca70b: add rdx, r15
    rdx = v3713;

    // 0x140cca715: mov rax, r11
    rax = v3725;

    // 0x140cca71c: add rax, rdx
    rax = v3717;

    // 0x140cca72c: add r9, r9
    r9 = v3748;

    // 0x140cca739: add rdi, rax
    rdi = v3763;

    // 0x140cca73c: mov r8, rdi
    r8 = v3765;

    // 0x140cca73f: sub rdi, r9
    rdi = v3765;

    // 0x140cca77c: imul r11, qword ptr [rbp - 8]
    r11 = v3858;

    // 0x140cca781: mov r9, rdx
    r9 = v3717;

    // 0x140cca794: mov rbx, rax
    rbx = v3738;

    // 0x140cca7a7: mov r14, rdx
    r14 = v3875;

    // 0x140cca80e: add rax, rsi
    rax = v4077;

    // 0x140cca815: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2800;

    // 0x140cca845: mov rcx, r10
    rcx = v4155;

    // 0x140cca848: mov r9, qword ptr [rbp - 8]
    r9 = v2944;

    // 0x140cca84c: imul rcx, r9
    rcx = v4163;

    // 0x140cca85a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2794;

    // 0x140cca87e: mov r11, qword ptr [rbp - 0x60]
    r11 = v3175;

    // 0x140cca886: add rsi, r8
    rsi = v4216;

    // 0x140cca8a3: sub r10, r8
    r10 = v4268;

    // 0x140cca8ae: mov rbx, rdi
    rbx = v4266;

    // 0x140cca8d0: mov rax, r13
    rax = v4342;

    // 0x140cca8d6: mov rcx, rax
    rcx = v4346;

    // 0x140cca8d9: imul rcx, r9
    rcx = v4354;

    // 0x140cca8ea: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2673;

    // 0x140cca8f1: mov r10, qword ptr [r8 + 0xc0]
    r10 = v2390;

    // 0x140cca918: mov r14, r11
    r14 = v4224;

    // 0x140cca91b: add rsi, r8
    rsi = v4407;

    // 0x140cca925: sub rax, r8
    rax = v4415;

    // 0x140cca953: mov rsi, r13
    rsi = v4342;

    // 0x140cca959: mov rcx, rsi
    rcx = v4514;

    // 0x140cca95c: mov r8, rsi
    r8 = v4514;

    // 0x140cca95f: imul rcx, r9
    rcx = v4522;

    // 0x140cca96d: mov r11, r15
    r11 = v4173;

    // 0x140cca99b: add rsi, rdi
    rsi = v4586;

    // 0x140cca9a5: sub r8, rdi
    r8 = v4588;

    // 0x140cca9a8: mov r15, r8
    r15 = v4619;

    // 0x140cca9b8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x140cca9cf: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3134;

    // 0x140cca9d6: or rsi, rbx
    rsi = v4666;

    // 0x140cca9d9: mov r12, rbx
    r12 = v4299;

    // 0x140cca9e3: imul rcx, rsi
    rcx = v4658;

    // 0x140ccaa01: mov r13, r11
    r13 = v4532;

    // 0x140ccaa25: mov r9, qword ptr [rbp - 0x40]
    r9 = v2800;

    // 0x140ccaa29: mov r8, r9
    r8 = v4761;

    // 0x140ccaa33: mov rcx, r8
    rcx = v4772;

    // 0x140ccaa3a: mov rsi, r8
    rsi = v4772;

    // 0x140ccaa51: mov rbx, r9
    rbx = v4761;

    // 0x140ccaa54: mov r11, r9
    r11 = v4761;

    // 0x140ccaa5e: mov rcx, rbx
    rcx = v4821;

    // 0x140ccaa65: mov r9, rbx
    r9 = v4821;

    // 0x140ccaa87: mov rbx, r11
    rbx = v4812;

    // 0x140ccaa91: mov rcx, rbx
    rcx = v4883;

    // 0x140ccaa98: mov r14, rbx
    r14 = v4883;

    // 0x140ccaad0: mov rbx, r11
    rbx = v4812;

    // 0x140ccaada: mov rcx, rbx
    rcx = v4960;

    // 0x140ccaae1: mov r14, rbx
    r14 = v4960;

    // 0x140ccab20: mov rbx, r11
    rbx = v4812;

    // 0x140ccab2a: mov rcx, rbx
    rcx = v5058;

    // 0x140ccab31: mov r14, rbx
    r14 = v5058;

    // 0x140ccab3b: mov rax, qword ptr [rbp - 0x38]
    rax = v3000;

    // 0x140ccab3f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3100;

    // 0x140ccab43: add rcx, rax
    rcx = v5087;

    // 0x140ccab46: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2673;

    // 0x140ccab4d: mov r12, qword ptr [r15]
    r12 = v2710;

    // 0x140ccab57: mov r11, qword ptr [r15 + 8]
    r11 = v2048;

    // 0x140ccab5f: mov r11, qword ptr [r15 + 0x30]
    r11 = v2050;

    // 0x140ccab67: mov r11, qword ptr [r15 + 0x88]
    r11 = v2058;

    // 0x140ccab75: mov rax, qword ptr [r15 + 0xe8]
    rax = v2051;

    // 0x140ccab83: mov r11, qword ptr [r15 + 0x150]
    r11 = v2403;

    // 0x140ccab91: mov r11, qword ptr [r15 + 0x158]
    r11 = v2059;

    // 0x140ccab98: mov r12, qword ptr [r15 + 0x170]
    r12 = v2049;

    // 0x140ccaba6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3242;

    // 0x140ccabaa: mov rax, qword ptr [rbp - 0x58]
    rax = v4089;

    // 0x140ccabd7: mov rbx, rax
    rbx = v5248;

    // 0x140ccabe4: mov rdi, r11
    rdi = v5179;

    // 0x140ccabe7: xor rdi, rsi
    rdi = t1;

    // 0x140ccabea: imul rdi, rsi
    rdi = t2;

    // 0x140ccabee: mov rcx, rdi
    rcx = v5265;

    // 0x140ccabf1: shr rcx, 0x3c
    rcx = t3;

    // 0x140ccabf5: mov rax, rdi
    rax = v5265;

    // 0x140ccabf8: shr rax, 0x20
    rax = t4;

    // 0x140ccabfc: shr rax, cl
    rax = t5;

    // 0x140ccabff: xor rax, rdi
    rax = t6;

    // 0x140ccac0c: mov r9, r11
    r9 = v5179;

    // 0x140ccac0f: mov r15, r11
    r15 = v5179;

    // 0x140ccac12: xor r9, r8
    r9 = t7;

    // 0x140ccac15: imul r9, r8
    r9 = t8;

    // 0x140ccac19: mov rcx, r9
    rcx = v5314;

    // 0x140ccac1c: shr rcx, 0x3c
    rcx = t9;

    // 0x140ccac20: mov rdi, r9
    rdi = v5314;

    // 0x140ccac23: shr rdi, 0x20
    rdi = t10;

    // 0x140ccac27: shr rdi, cl
    rdi = t11;

    // 0x140ccac2a: imul rax, rsi
    rax = t12;

    // 0x140ccac2e: xor rdi, r9
    rdi = t13;

    // 0x140ccac31: imul rdi, r8
    rdi = t14;

    // 0x140ccac35: xor rdi, rax
    rdi = t15;

    // 0x140ccac42: mov r8, r11
    r8 = v5179;

    // 0x140ccac45: xor r8, rsi
    r8 = t16;

    // 0x140ccac48: imul r8, rsi
    r8 = t17;

    // 0x140ccac4c: mov rcx, r8
    rcx = v5376;

    // 0x140ccac4f: shr rcx, 0x3c
    rcx = t18;

    // 0x140ccac53: mov r9, r8
    r9 = v5376;

    // 0x140ccac56: shr r9, 0x20
    r9 = t19;

    // 0x140ccac5a: shr r9, cl
    r9 = t20;

    // 0x140ccac67: xor rcx, rdi
    rcx = t21;

    // 0x140ccac6a: xor r9, r8
    r9 = t22;

    // 0x140ccac6d: imul r9, rsi
    r9 = t23;

    // 0x140ccac71: xor r9, rax
    r9 = t24;

    // 0x140ccac7e: xor rdi, r9
    rdi = t25;

    // 0x140ccac84: mov r11, qword ptr [rbp - 8]
    r11 = v2944;

    // 0x140ccac99: sub rsi, rbx
    rsi = v5463;

    // 0x140ccac9c: mov r14, rbx
    r14 = v5252;

    // 0x140ccacad: imul rsi, r8
    rsi = v5486;

    // 0x140ccacb1: or rdi, rcx
    rdi = t26;

    // 0x140ccacb4: sete bl
    rbx = t27;

    // 0x140ccacc1: mov r8, r15
    r8 = v5305;

    // 0x140ccacc4: xor r8, rdi
    r8 = t28;

    // 0x140ccacc7: imul r8, rdi
    r8 = t29;

    // 0x140ccaccb: mov rcx, r8
    rcx = v5518;

    // 0x140ccacce: shr rcx, 0x3c
    rcx = t30;

    // 0x140ccacd2: mov r9, r8
    r9 = v5518;

    // 0x140ccacd5: shr r9, 0x20
    r9 = t31;

    // 0x140ccacd9: shr r9, cl
    r9 = t32;

    // 0x140ccacdc: xor r9, r8
    r9 = t33;

    // 0x140ccacdf: imul r9, rdi
    r9 = t34;

    // 0x140ccace3: and r11b, bl
    r11 = t35;

    // 0x140ccace6: xor r9, rax
    r9 = t36;

    // 0x140ccacf8: sete dil
    rdi = t37;

    // 0x140ccacfc: mov rbx, rdi
    rbx = v5589;

    // 0x140ccad09: mov r8, r15
    r8 = v5305;

    // 0x140ccad0c: xor r8, rdi
    r8 = t38;

    // 0x140ccad0f: imul r8, rdi
    r8 = t39;

    // 0x140ccad13: mov rcx, r8
    rcx = v5604;

    // 0x140ccad16: shr rcx, 0x3c
    rcx = t40;

    // 0x140ccad1a: mov r9, r8
    r9 = v5604;

    // 0x140ccad1d: shr r9, 0x20
    r9 = t41;

    // 0x140ccad21: shr r9, cl
    r9 = t42;

    // 0x140ccad24: movzx ecx, r11b
    rcx = t43;

    // 0x140ccad28: and ebx, ecx
    rbx = t44;

    // 0x140ccad2e: xor r9, r8
    r9 = t45;

    // 0x140ccad31: imul r9, rdi
    r9 = t46;

    // 0x140ccad35: xor r9, rax
    r9 = t47;

    // 0x140ccad38: add rsi, r14
    rsi = v5494;

    // 0x140ccad3b: sub r9, rsi
    r9 = t48;

    // 0x140ccad48: add rax, r9
    rax = t49;

    // 0x140ccad4b: imul rax, rbx
    rax = t50;

    // 0x140ccad4f: add rax, rsi
    rax = t51;

    // 0x140ccad52: mov r10, rax
    r10 = v5704;

    // 0x140ccad5f: mov rdi, r15
    rdi = v5305;

    // 0x140ccad62: xor rdi, rsi
    rdi = t52;

    // 0x140ccad65: imul rdi, rsi
    rdi = t53;

    // 0x140ccad69: mov rcx, rdi
    rcx = v5725;

    // 0x140ccad6c: shr rcx, 0x3c
    rcx = t54;

    // 0x140ccad70: mov rax, rdi
    rax = v5725;

    // 0x140ccad73: shr rax, 0x20
    rax = t55;

    // 0x140ccad77: shr rax, cl
    rax = t56;

    // 0x140ccad7a: xor rax, rdi
    rax = t57;

    // 0x140ccad87: mov r9, r15
    r9 = v5305;

    // 0x140ccad8a: xor r9, r8
    r9 = t58;

    // 0x140ccad8d: imul r9, r8
    r9 = t59;

    // 0x140ccad91: mov rcx, r9
    rcx = v5772;

    // 0x140ccad94: shr rcx, 0x3c
    rcx = t60;

    // 0x140ccad98: mov rdi, r9
    rdi = v5772;

    // 0x140ccad9b: shr rdi, 0x20
    rdi = t61;

    // 0x140ccad9f: shr rdi, cl
    rdi = t62;

    // 0x140ccada2: imul rax, rsi
    rax = t63;

    // 0x140ccada6: xor rdi, r9
    rdi = t64;

    // 0x140ccada9: imul rdi, r8
    rdi = t65;

    // 0x140ccadad: xor rdi, rax
    rdi = t66;

    // 0x140ccadba: mov r8, r15
    r8 = v5305;

    // 0x140ccadbd: xor r8, rsi
    r8 = t67;

    // 0x140ccadc0: imul r8, rsi
    r8 = t68;

    // 0x140ccadc4: mov rcx, r8
    rcx = v5834;

    // 0x140ccadc7: shr rcx, 0x3c
    rcx = t69;

    // 0x140ccadcb: mov r9, r8
    r9 = v5834;

    // 0x140ccadce: shr r9, 0x20
    r9 = t70;

    // 0x140ccadd2: shr r9, cl
    r9 = t71;

    // 0x140ccaddf: xor rcx, rdi
    rcx = t72;

    // 0x140ccade2: xor r9, r8
    r9 = t73;

    // 0x140ccade5: imul r9, rsi
    r9 = t74;

    // 0x140ccade9: xor r9, rax
    r9 = t75;

    // 0x140ccadf6: xor rsi, r9
    rsi = t76;

    // 0x140ccadfc: mov r8, qword ptr [rbp - 0x20]
    r8 = v3052;

    // 0x140ccae0d: sub rdx, r10
    rdx = t77;

    // 0x140ccae10: mov r11, r10
    r11 = v5712;

    // 0x140ccae1f: mov rbx, rdx
    rbx = v5935;

    // 0x140ccae22: or rsi, rcx
    rsi = t78;

    // 0x140ccae25: sete sil
    rsi = t79;

    // 0x140ccae29: and sil, r8b
    rsi = t80;

    // 0x140ccae36: mov r8, r15
    r8 = v5305;

    // 0x140ccae40: xor r8, rdi
    r8 = t81;

    // 0x140ccae43: imul r8, rdi
    r8 = t82;

    // 0x140ccae47: mov rcx, r8
    rcx = v5979;

    // 0x140ccae4a: shr rcx, 0x3c
    rcx = t83;

    // 0x140ccae4e: mov r9, r8
    r9 = v5979;

    // 0x140ccae51: shr r9, 0x20
    r9 = t84;

    // 0x140ccae55: shr r9, cl
    r9 = t85;

    // 0x140ccae58: xor r9, r8
    r9 = t86;

    // 0x140ccae5b: imul r9, rdi
    r9 = t87;

    // 0x140ccae5f: xor r9, rax
    r9 = t88;

    // 0x140ccae6f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4230;

    // 0x140ccae73: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4284;

    // 0x140ccae82: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4429;

    // 0x140ccae89: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4467;

    // 0x140ccae99: sete dl
    rdx = t89;

    // 0x140ccaea2: mov r10, rdx
    r10 = v6065;

    // 0x140ccaeb3: mov rsi, r15
    rsi = v5305;

    // 0x140ccaeb6: xor rsi, rdx
    rsi = t90;

    // 0x140ccaeb9: imul rsi, rdx
    rsi = t91;

    // 0x140ccaebd: mov rcx, rsi
    rcx = v6096;

    // 0x140ccaec0: shr rcx, 0x3c
    rcx = t92;

    // 0x140ccaec4: mov rdi, rsi
    rdi = v6096;

    // 0x140ccaec7: shr rdi, 0x20
    rdi = t93;

    // 0x140ccaecb: shr rdi, cl
    rdi = t94;

    // 0x140ccaece: xor rdi, rsi
    rdi = t95;

    // 0x140ccaed1: imul rdi, rdx
    rdi = t96;

    // 0x140ccaed5: xor rdi, rax
    rdi = t97;

    // 0x140ccaedf: mov rax, rdi
    rax = v6136;

    // 0x140ccaee2: sub rax, r11
    rax = t98;

    // 0x140ccaee5: mov r14, r11
    r14 = v5920;

    // 0x140ccaee8: sub rax, rbx
    rax = v6156;

    // 0x140ccaeeb: mov r11, rbx
    r11 = v5939;

    // 0x140ccaef8: add r15, rax
    r15 = t99;

    // 0x140ccaf05: mov rax, r9
    rax = v6057;

    // 0x140ccaf08: xor rax, rsi
    rax = v6186;

    // 0x140ccaf0f: mov rcx, rax
    rcx = v6197;

    // 0x140ccaf16: mov rdx, rax
    rdx = v6197;

    // 0x140ccaf2d: mov r8, r9
    r8 = v6057;

    // 0x140ccaf30: xor r8, rdi
    r8 = v6233;

    // 0x140ccaf37: mov rcx, r8
    rcx = v6244;

    // 0x140ccaf3e: mov rax, r8
    rax = v6244;

    // 0x140ccaf60: mov rdi, r9
    rdi = v6057;

    // 0x140ccaf63: mov rbx, r9
    rbx = v6057;

    // 0x140ccaf66: xor rdi, rsi
    rdi = v6295;

    // 0x140ccaf6d: mov rcx, rdi
    rcx = v6308;

    // 0x140ccaf74: mov r8, rdi
    r8 = v6308;

    // 0x140ccafa6: mov rsi, r13
    rsi = v4728;

    // 0x140ccafb6: mov r12, qword ptr [rbp - 0x60]
    r12 = v3175;

    // 0x140ccafbd: mov r10, r11
    r10 = v6174;

    // 0x140ccafcf: add rsi, r14
    rsi = v6164;

    // 0x140ccafd2: mov r13, r14
    r13 = v6164;

    // 0x140ccafe3: sub r11, rsi
    r11 = t100;

    // 0x140ccb009: xor r9, r8
    r9 = v6486;

    // 0x140ccb010: mov rcx, r9
    rcx = v6506;

    // 0x140ccb017: mov r14, r9
    r14 = v6506;

    // 0x140ccb049: mov r9, rdi
    r9 = v6576;

    // 0x140ccb05a: mov r8, rbx
    r8 = v6299;

    // 0x140ccb05d: xor r8, rdx
    r8 = v6596;

    // 0x140ccb064: mov rcx, r8
    rcx = v6607;

    // 0x140ccb06b: mov rdi, r8
    rdi = v6607;

    // 0x140ccb083: mov rax, rdi
    rax = v6647;

    // 0x140ccb086: sub rax, r13
    rax = t101;

    // 0x140ccb089: sub rax, r10
    rax = v6667;

    // 0x140ccb08c: sub rax, r15
    rax = v6675;

    // 0x140ccb08f: sub rax, r11
    rax = v6683;

    // 0x140ccb09c: add r13, rax
    r13 = t102;

    // 0x140ccb0ab: add rsi, rax
    rsi = v6429;

    // 0x140ccb0b8: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5153;

    // 0x140ccb0bf: mov r9, rdi
    r9 = v6736;

    // 0x140ccb0c2: xor r9, r8
    r9 = t103;

    // 0x140ccb0c5: imul r9, r8
    r9 = t104;

    // 0x140ccb0c9: mov rcx, r9
    rcx = v6747;

    // 0x140ccb0cc: shr rcx, 0x3c
    rcx = t105;

    // 0x140ccb0d0: mov rax, r9
    rax = v6747;

    // 0x140ccb0d3: shr rax, 0x20
    rax = t106;

    // 0x140ccb0d7: shr rax, cl
    rax = t107;

    // 0x140ccb0e4: sub r10, rsi
    r10 = t108;

    // 0x140ccb0e7: xor rax, r9
    rax = t109;

    // 0x140ccb0ea: imul rax, r8
    rax = t110;

    // 0x140ccb0f8: mov r9, rdi
    r9 = v6736;

    // 0x140ccb0fb: xor r9, r8
    r9 = t111;

    // 0x140ccb0fe: imul r9, r8
    r9 = t112;

    // 0x140ccb102: mov rcx, r9
    rcx = v6808;

    // 0x140ccb105: shr rcx, 0x3c
    rcx = t113;

    // 0x140ccb109: mov rsi, r9
    rsi = v6808;

    // 0x140ccb10c: shr rsi, 0x20
    rsi = t114;

    // 0x140ccb110: shr rsi, cl
    rsi = t115;

    // 0x140ccb113: xor rsi, r9
    rsi = t116;

    // 0x140ccb116: imul rsi, r8
    rsi = t117;

    // 0x140ccb11a: xor rsi, rax
    rsi = t118;

    // 0x140ccb127: mov r9, rdi
    r9 = v6736;

    // 0x140ccb12a: xor r9, r8
    r9 = t119;

    // 0x140ccb12d: imul r9, r8
    r9 = t120;

    // 0x140ccb131: mov rcx, r9
    rcx = v6866;

    // 0x140ccb134: shr rcx, 0x3c
    rcx = t121;

    // 0x140ccb138: mov r12, r9
    r12 = v6866;

    // 0x140ccb13b: shr r12, 0x20
    r12 = t122;

    // 0x140ccb13f: shr r12, cl
    r12 = t123;

    // 0x140ccb14c: xor rcx, rsi
    rcx = t124;

    // 0x140ccb14f: xor r12, r9
    r12 = t125;

    // 0x140ccb152: imul r12, r8
    r12 = t126;

    // 0x140ccb156: xor r12, rax
    r12 = t127;

    // 0x140ccb163: xor rsi, r12
    rsi = t128;

    // 0x140ccb166: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2794;

    // 0x140ccb170: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4299;

    // 0x140ccb189: or rsi, rcx
    rsi = t129;

    // 0x140ccb18c: sete sil
    rsi = t130;

    // 0x140ccb19a: mov r9, rdi
    r9 = v6736;

    // 0x140ccb19d: xor r9, r8
    r9 = t131;

    // 0x140ccb1a0: imul r9, r8
    r9 = t132;

    // 0x140ccb1a4: mov rcx, r9
    rcx = v6981;

    // 0x140ccb1a7: shr rcx, 0x3c
    rcx = t133;

    // 0x140ccb1ab: mov r12, r9
    r12 = v6981;

    // 0x140ccb1ae: shr r12, 0x20
    r12 = t134;

    // 0x140ccb1b2: shr r12, cl
    r12 = t135;

    // 0x140ccb1b5: and sil, dl
    rsi = t136;

    // 0x140ccb1b8: xor r12, r9
    r12 = t137;

    // 0x140ccb1bb: imul r12, r8
    r12 = t138;

    // 0x140ccb1bf: xor r12, rax
    r12 = t139;

    // 0x140ccb1cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4600;

    // 0x140ccb1d6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5016;

    // 0x140ccb1ed: sete dl
    rdx = t140;

    // 0x140ccb200: xor rdi, rsi
    rdi = t141;

    // 0x140ccb203: imul rdi, rsi
    rdi = t142;

    // 0x140ccb207: mov rcx, rdi
    rcx = v7084;

    // 0x140ccb20a: shr rcx, 0x3c
    rcx = t143;

    // 0x140ccb20e: mov r9, rdi
    r9 = v7084;

    // 0x140ccb211: shr r9, 0x20
    r9 = t144;

    // 0x140ccb215: shr r9, cl
    r9 = t145;

    // 0x140ccb218: xor r9, rdi
    r9 = t146;

    // 0x140ccb21b: imul r9, rsi
    r9 = t147;

    // 0x140ccb21f: xor r9, rax
    r9 = t148;

    // 0x140ccb229: mov rax, r9
    rax = v7124;

    // 0x140ccb22c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6164;

    // 0x140ccb230: sub rax, rsi
    rax = t149;

    // 0x140ccb233: sub rax, qword ptr [rbp - 0x100]
    rax = v7146;

    // 0x140ccb23a: sub rax, r15
    rax = v7154;

    // 0x140ccb23d: sub rax, r11
    rax = v7162;

    // 0x140ccb240: sub rax, r13
    rax = v7170;

    // 0x140ccb243: sub rax, r10
    rax = v7178;

    // 0x140ccb250: add rcx, rax
    rcx = t150;

    // 0x140ccb253: mov rax, rsi
    rax = v7144;

    // 0x140ccb256: add rax, qword ptr [rbp - 0xf0]
    rax = t151;

    // 0x140ccb25d: add rax, qword ptr [rbp - 0x78]
    rax = v7206;

    // 0x140ccb261: add rax, qword ptr [rbp - 0x70]
    rax = v7214;

    // 0x140ccb265: add rax, r10
    rax = v7222;

    // 0x140ccb268: mov r10, rdx
    r10 = v7068;

    // 0x140ccb276: add rax, rcx
    rax = v7230;

    // 0x140ccb289: mov al, byte ptr [rbp - 0xc]
    rax = t152;

    // 0x140ccb28c: or al, cl
    rax = t153;

    // 0x140ccb28e: mov r15, rcx
    r15 = v7274;

    // 0x140ccb29b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5638;

    // 0x140ccb29f: mov ecx, esi
    rcx = t44;

    // 0x140ccb2a1: or ecx, eax
    rcx = t154;

    // 0x140ccb2a6: and eax, ecx
    rax = t155;

    // 0x140ccb2a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5114;

    // 0x140ccb2ac: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5166;

    // 0x140ccb2b3: sub rdi, r8
    rdi = t156;

    // 0x140ccb2b6: and eax, 1
    rax = t157;

    // 0x140ccb2b9: mov r9, qword ptr [rbp - 0x48]
    r9 = v6065;

    // 0x140ccb2bd: or eax, r9d
    rax = t157;

    // 0x140ccb2c8: mov r13, qword ptr [rbp - 0x108]
    r13 = v6057;

    // 0x140ccb2cf: mov rdx, r13
    rdx = v7384;

    // 0x140ccb2d5: imul rax, rdi
    rax = t158;

    // 0x140ccb2d9: sub rdx, r8
    rdx = t159;

    // 0x140ccb2dc: sub rdx, rax
    rdx = t160;

    // 0x140ccb2df: sub rdi, rax
    rdi = t161;

    // 0x140ccb2e2: add rax, r8
    rax = t162;

    // 0x140ccb2e5: mov r8, qword ptr [rbp - 0x50]
    r8 = v6460;

    // 0x140ccb2ed: add rax, rdx
    rax = v7423;

    // 0x140ccb2f0: sub rdi, rdx
    rdi = v7415;

    // 0x140ccb2f3: mov rcx, rdi
    rcx = v7445;

    // 0x140ccb2f6: mov rdi, r10
    rdi = v7238;

    // 0x140ccb2f9: or rdi, r14
    rdi = v6944;

    // 0x140ccb2fc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6576;

    // 0x140ccb300: mov r10, rdx
    r10 = v7464;

    // 0x140ccb303: or r10, rdi
    r10 = v7457;

    // 0x140ccb30e: add rcx, rax
    rcx = v7437;

    // 0x140ccb319: mov rax, qword ptr [rbp - 0x38]
    rax = v5127;

    // 0x140ccb31d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5140;

    // 0x140ccb324: sub rax, rcx
    rax = t163;

    // 0x140ccb327: or r15, qword ptr [rbp - 0xd8]
    r15 = v3134;

    // 0x140ccb32e: or r15, rdi
    r15 = v7528;

    // 0x140ccb331: mov r10, rdi
    r10 = v7457;

    // 0x140ccb33b: or r15, rdx
    r15 = v7535;

    // 0x140ccb33e: mov r11, rdx
    r11 = v7464;

    // 0x140ccb341: imul rax, r15
    rax = v7520;

    // 0x140ccb345: add rax, rcx
    rax = t164;

    // 0x140ccb34c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5445;

    // 0x140ccb350: or rcx, qword ptr [rbp - 8]
    rcx = v7587;

    // 0x140ccb354: or rcx, rsi
    rcx = t165;

    // 0x140ccb35b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x140ccb35f: imul rcx, rdi
    rcx = t166;

    // 0x140ccb36d: mov rax, rcx
    rax = v7616;

    // 0x140ccb370: imul rax, rsi
    rax = t167;

    // 0x140ccb374: add rax, qword ptr [rbp - 0x40]
    rax = t168;

    // 0x140ccb382: imul rcx, rdx
    rcx = t169;

    // 0x140ccb394: add rdx, rcx
    rdx = t170;

    // 0x140ccb39b: add rsi, rcx
    rsi = t171;

    // 0x140ccb3a2: add rax, rdx
    rax = v7628;

    // 0x140ccb3a5: sub rsi, rdx
    rsi = v7660;

    // 0x140ccb3a8: or r10, r8
    r10 = v7431;

    // 0x140ccb3ab: or r10, r11
    r10 = v7562;

    // 0x140ccb3b9: add rsi, rax
    rsi = v7672;

    // 0x140ccb3bf: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5305;

    // 0x140ccb3c6: or eax, ebx
    rax = t172;

    // 0x140ccb3c8: lea r8d, [rbx + r13]
    r8 = t173;

    // 0x140ccb3cc: mov edx, r8d
    rdx = t173;

    // 0x140ccb3d8: mov eax, ebx
    rax = t174;

    // 0x140ccb3da: and eax, r10d
    rax = t175;

    // 0x140ccb3dd: and edx, r10d
    rdx = t176;

    // 0x140ccb3e3: shr rbx, 0x1d
    rbx = t177;

    // 0x140ccb3e7: mov r14d, ebx
    r14 = t178;

    // 0x140ccb3ea: and r14d, r10d
    r14 = t179;

    // 0x140ccb3ed: mov r12, r13
    r12 = v7384;

    // 0x140ccb3f4: lea edi, [r12 + rbx]
    rdi = t180;

    // 0x140ccb3f8: or ebx, r12d
    rbx = t181;

    // 0x140ccb407: seta al
    rax = t182;

    // 0x140ccb414: mov r9, qword ptr [rbp - 0x120]
    r9 = v4700;

    // 0x140ccb41b: mov r11, qword ptr [rbp - 0x118]
    r11 = v4740;

    // 0x140ccb426: add edi, ecx
    rdi = t180;

    // 0x140ccb428: mov edx, edi
    rdx = t180;

    // 0x140ccb42a: and edx, r10d
    rdx = t183;

    // 0x140ccb42f: sub edi, eax
    rdi = t184;

    // 0x140ccb431: and r10d, edi
    r10 = t185;

    // 0x140ccb434: shl rdi, 0x1d
    rdi = t186;

    // 0x140ccb438: or r8, rdi
    r8 = v7910;

    // 0x140ccb43b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5305;

    // 0x140ccb442: shr rdi, 0x3a
    rdi = t187;

    // 0x140ccb446: mov r11, r13
    r11 = v7384;

    // 0x140ccb450: or r9b, dil
    r9 = t188;

    // 0x140ccb456: seta r14b
    r14 = t189;

    // 0x140ccb47b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7255;

    // 0x140ccb47f: lea rdx, [r14 + rdx - 0x3d0b5]
    rdx = t190;

    // 0x140ccb48b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x140ccb496: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7490;

    // 0x140ccb49f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7568;

    // 0x140ccb4b0: seta dl
    rdx = t191;

    // 0x140ccb4b3: add ebx, eax
    rbx = t192;

    // 0x140ccb4b5: neg ebx
    rbx = t193;

    // 0x140ccb4bd: sete bl
    rbx = t194;

    // 0x140ccb4c0: add r11b, dil
    r11 = t188;

    // 0x140ccb4c3: add r11b, cl
    r11 = t188;

    // 0x140ccb4c6: and al, bl
    rax = t195;

    // 0x140ccb4c8: or al, dl
    rax = t196;

    // 0x140ccb4ca: add al, r9b
    rax = t197;

    // 0x140ccb4cd: sub r11b, al
    r11 = t198;

    // 0x140ccb4da: and rdx, r8
    rdx = t199;

    // 0x140ccb4dd: movzx eax, r11b
    rax = t200;

    // 0x140ccb4e1: shl rax, 0x3a
    rax = t201;

    // 0x140ccb4e5: or rdx, rax
    rdx = t202;

    // 0x140ccb4e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v5153;

    // 0x140ccb4ef: sub rax, rdx
    rax = t203;

    // 0x140ccb4f2: imul rax, r15
    rax = v8171;

    // 0x140ccb4f6: add rax, rdx
    rax = t204;

    // 0x140ccb50b: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3190;

    // 0x140ccb520: mov rsi, rdi
    rsi = v8204;

    // 0x140ccb523: mov r9, rdi
    r9 = v8204;

    // 0x140ccb52a: mov r8, qword ptr [rbp - 0x148]
    r8 = v3642;

    // 0x140ccb531: add r8, rsi
    r8 = v8220;

    // 0x140ccb534: imul r8, qword ptr [rbp - 0x18]
    r8 = v8222;

    // 0x140ccb539: add rax, r8
    rax = v8230;

    // 0x140ccb546: mov rdi, rcx
    rdi = v8253;

    // 0x140ccb549: mov r10, qword ptr [rbp - 0x58]
    r10 = v5638;

    // 0x140ccb54d: imul rdi, r10
    rdi = t205;

    // 0x140ccb551: add r8, rdi
    r8 = t206;

    // 0x140ccb554: sub rsi, r8
    rsi = t207;

    // 0x140ccb557: mov r11, r8
    r11 = v8269;

    // 0x140ccb55a: add rsi, qword ptr [rbp - 0x138]
    rsi = t208;

    // 0x140ccb56f: sub r8, r11
    r8 = t209;

    // 0x140ccb572: mov r9, qword ptr [rbp - 8]
    r9 = v5922;

    // 0x140ccb57a: add rdi, rsi
    rdi = v8265;

    // 0x140ccb57d: sub r8, rsi
    r8 = v8301;

    // 0x140ccb580: add rax, rdi
    rax = t210;

    // 0x140ccb583: sub rcx, rdi
    rcx = t211;

    // 0x140ccb586: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6065;

    // 0x140ccb58e: add rax, r8
    rax = v8331;

    // 0x140ccb591: sub rcx, r8
    rcx = v8339;

    // 0x140ccb59c: add rcx, rax
    rcx = v8353;

    // 0x140ccb5a7: mov rax, qword ptr [rbp - 0xd8]
    rax = v3134;

    // 0x140ccb5b1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6040;

    // 0x140ccb5b8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5166;

    // 0x140ccb5bf: sub rsi, rcx
    rsi = v8403;

    // 0x140ccb5c2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7596;

    // 0x140ccb5c6: or rdi, rbx
    rdi = v8413;

    // 0x140ccb5cc: and eax, edi
    rax = t212;

    // 0x140ccb5ce: and eax, 1
    rax = t213;

    // 0x140ccb5d1: mov r11, qword ptr [rbp - 0x80]
    r11 = v7468;

    // 0x140ccb5d5: or rax, r11
    rax = v8433;

    // 0x140ccb5d8: imul rax, rsi
    rax = t214;

    // 0x140ccb5dc: add rax, rcx
    rax = v8449;

    // 0x140ccb5e7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5305;

    // 0x140ccb5ee: sub rax, r13
    rax = v8472;

    // 0x140ccb5f1: imul rdi, rax
    rdi = t215;

    // 0x140ccb5f5: add r13, rdi
    r13 = v8482;

    // 0x140ccb5f8: sub rax, rdi
    rax = t216;

    // 0x140ccb5fb: sub rdx, r13
    rdx = t217;

    // 0x140ccb5fe: mov r15, qword ptr [rbp - 0x50]
    r15 = v6460;

    // 0x140ccb606: add r13, rdx
    r13 = v8486;

    // 0x140ccb609: sub rax, rdx
    rax = v8494;

    // 0x140ccb610: add rax, r13
    rax = v8516;

    // 0x140ccb625: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2794;

    // 0x140ccb633: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5181;

    // 0x140ccb63a: sub rdi, rax
    rdi = t218;

    // 0x140ccb647: add rdi, rdx
    rdi = t219;

    // 0x140ccb656: or rcx, rbx
    rcx = v8347;

    // 0x140ccb659: or rcx, r10
    rcx = v8263;

    // 0x140ccb65c: mov r9, r10
    r9 = v8263;

    // 0x140ccb65f: imul rcx, rdi
    rcx = t220;

    // 0x140ccb663: mov r13, qword ptr [rbp - 0x98]
    r13 = v7049;

    // 0x140ccb66a: mov rsi, r13
    rsi = v8632;

    // 0x140ccb670: sub rsi, rcx
    rsi = t221;

    // 0x140ccb673: add rsi, rdx
    rsi = t222;

    // 0x140ccb67a: sub rdi, rcx
    rdi = t223;

    // 0x140ccb67d: sub rdi, rsi
    rdi = v8664;

    // 0x140ccb684: add rcx, rax
    rcx = t224;

    // 0x140ccb687: add rcx, rsi
    rcx = v8684;

    // 0x140ccb694: add rax, rcx
    rax = t225;

    // 0x140ccb697: add rax, rdi
    rax = v8702;

    // 0x140ccb6ac: add rax, qword ptr [rbp - 0xb0]
    rax = t226;

    // 0x140ccb6b3: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5101;

    // 0x140ccb6ba: mov rcx, rdi
    rcx = v8739;

    // 0x140ccb6bd: sub rcx, r13
    rcx = v8741;

    // 0x140ccb6c0: add rax, rcx
    rax = t227;

    // 0x140ccb6cb: sub rcx, rax
    rcx = v8759;

    // 0x140ccb6e8: sub rcx, r13
    rcx = v8791;

    // 0x140ccb6ef: sub rcx, rax
    rcx = v8798;

    // 0x140ccb6f2: mov r10, qword ptr [rbp - 0x20]
    r10 = v6576;

    // 0x140ccb6fa: add rsi, rdx
    rsi = v8818;

    // 0x140ccb6fd: sub rcx, rdx
    rcx = v8808;

    // 0x140ccb70d: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7457;

    // 0x140ccb718: add rax, rsi
    rax = v8822;

    // 0x140ccb730: mov r8, qword ptr [rbp - 0x140]
    r8 = v4371;

    // 0x140ccb737: mov rdx, rdi
    rdx = v8739;

    // 0x140ccb762: add rdx, qword ptr [rbp - 0xa8]
    rdx = t228;

    // 0x140ccb769: sub rdx, rsi
    rdx = v8926;

    // 0x140ccb776: add rdi, rdx
    rdi = t229;

    // 0x140ccb781: add rsi, rax
    rsi = v8875;

    // 0x140ccb791: add rax, rdi
    rax = v8966;

    // 0x140ccb79c: add rcx, qword ptr [rbp - 0x128]
    rcx = v8896;

    // 0x140ccb7ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5445;

    // 0x140ccb7af: or rdi, r9
    rdi = t230;

    // 0x140ccb7bc: imul rax, rdi
    rax = t231;

    // 0x140ccb7ca: imul rdi, rcx
    rdi = t232;

    // 0x140ccb7d8: add rcx, rdi
    rcx = t233;

    // 0x140ccb7e0: sub rdi, rcx
    rdi = v9029;

    // 0x140ccb7e3: lea rdx, [rdi + r14]
    rdx = t234;

    // 0x140ccb7eb: sub rdi, rdx
    rdi = v9047;

    // 0x140ccb7f8: add rsi, rdi
    rsi = t235;

    // 0x140ccb7ff: sub rdi, rsi
    rdi = v9061;

    // 0x140ccb802: add r14, rdi
    r14 = t236;

    // 0x140ccb809: sub rdi, r14
    rdi = v9083;

    // 0x140ccb80c: mov r9, rdi
    r9 = v9103;

    // 0x140ccb819: add rdi, r9
    rdi = t237;

    // 0x140ccb820: add rax, r8
    rax = t238;

    // 0x140ccb823: add rax, rcx
    rax = v9127;

    // 0x140ccb826: add rax, rdx
    rax = v9135;

    // 0x140ccb829: add rax, rsi
    rax = v9143;

    // 0x140ccb82c: add rax, r14
    rax = v9151;

    // 0x140ccb82f: add rax, rdi
    rax = v9159;

    // 0x140ccb83c: add rcx, rax
    rcx = t239;

    // 0x140ccb83f: add rcx, qword ptr [rbp - 0x40]
    rcx = t240;

    // 0x140ccb84a: pop rbp
    rbp = v2057;

    // 0x1403a0203: mov rsp, r12
    rsp = v8017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8030;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8043;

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
    r9 = v8183;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8373;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8453;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8536;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8710;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a0213: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x140476629: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415c83ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415c83bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cca440: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cca46d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2800;

    // 0x140cca471: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140cca485: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2830;

    // 0x140cca490: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140cca4a1: cmp rax, 0x48
    *(bytes<0>*)<sym> = 0x2a6b49d7000;

    // 0x140cca4bf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x14393db76bfcdfd5;

    // 0x140cca4d2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x14393db76bfcdfd6;

    // 0x140cca4db: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2944;

    // 0x140cca50c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3000;

    // 0x140cca51a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf4d3ffcf2bbf78b7;

    // 0x140cca530: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf4d3ffcf2bbf78b8;

    // 0x140cca537: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x140cca562: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3100;

    // 0x140cca572: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd6b005603104df8f;

    // 0x140cca578: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3134;

    // 0x140cca58b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd6b005603104df90;

    // 0x140cca58e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x9f;
    *(uint8_t*)0x7fff001fed76 = 0x4a;
    *(uint8_t*)0x7fff001fed75 = 0x4c;
    *(uint8_t*)0x7fff001fed74 = 0xe;
    *(uint8_t*)0x7fff001fed73 = 0xd3;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x140cca59b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3175;

    // 0x140cca5d6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3242;

    // 0x140cca651: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca658: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2cb724;

    // 0x140cca695: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca6a3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca6ae: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x74f059;

    // 0x140cca6d3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x88;
    *(uint8_t*)0x7fff001fecee = 0xfe;
    *(uint8_t*)0x7fff001feced = 0x3a;
    *(uint8_t*)0x7fff001fecec = 0x78;
    *(uint8_t*)0x7fff001feceb = 0x2c;
    *(uint8_t*)0x7fff001fecea = 0xac;
    *(uint8_t*)0x7fff001fece9 = 0xb7;
    *(uint64_t*)0x7fff001fece8 = v3642;

    // 0x140cca6e8: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3190;

    // 0x140cca7b0: cmp r15, r9
    *(bytes<0>*)<sym> = v3713;

    // 0x140cca7b6: cmp rdx, r9
    *(bytes<0>*)<sym> = v3875;

    // 0x140cca7cf: cmp r8, rbx
    *(bytes<0>*)<sym> = v3893;

    // 0x140cca7d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cca7ec: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0xb4;
    *(uint8_t*)0x7fff001fecfe = 0x73;
    *(uint8_t*)0x7fff001fecfd = 0xee;
    *(uint8_t*)0x7fff001fecfc = 0x7a;
    *(uint8_t*)0x7fff001fecfb = 0xc7;
    *(uint8_t*)0x7fff001fecfa = 0xc8;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v4033;

    // 0x140cca811: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4089;

    // 0x140cca82a: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x50;

    // 0x140cca889: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4230;

    // 0x140cca899: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc1b0055387acbbcc;

    // 0x140cca8aa: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4284;

    // 0x140cca8b8: cmp rcx, 0x58
    *(bytes<0>*)<sym> = 0x2a6b49d7000;

    // 0x140cca91e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4429;

    // 0x140cca93d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4467;

    // 0x140cca944: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x60;

    // 0x140cca973: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v4371;

    // 0x140cca99e: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4600;

    // 0x140cca9dc: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4299;

    // 0x140cca9ed: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x49;
    *(uint8_t*)0x7fff001fed16 = 0xb1;
    *(uint8_t*)0x7fff001fed15 = 0xc0;
    *(uint8_t*)0x7fff001fed14 = 0xf7;
    *(uint8_t*)0x7fff001fed13 = 0xaa;
    *(uint8_t*)0x7fff001fed12 = 0xd9;
    *(uint8_t*)0x7fff001fed11 = 0x24;
    *(uint64_t*)0x7fff001fed10 = v4700;

    // 0x140ccaa14: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0x5;
    *(uint8_t*)0x7fff001fed1d = 0xf4;
    *(uint8_t*)0x7fff001fed1c = 0x8e;
    *(uint8_t*)0x7fff001fed1b = 0x52;
    *(uint8_t*)0x7fff001fed1a = 0xdc;
    *(uint8_t*)0x7fff001fed19 = 0x6b;
    *(uint64_t*)0x7fff001fed18 = v4740;

    // 0x140ccab06: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v5016;

    // 0x140ccab50: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xe2;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0x8;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0x53;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0x36;
    *(uint64_t*)0x7fff001fed40 = v5101;

    // 0x140ccab5b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v5114;

    // 0x140ccab63: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t332;
    *(uint8_t*)0x7fff001fedfe = t333;
    *(uint8_t*)0x7fff001fedfd = t334;
    *(uint8_t*)0x7fff001fedfc = t335;
    *(uint8_t*)0x7fff001fedfb = t336;
    *(uint8_t*)0x7fff001fedfa = t337;
    *(uint8_t*)0x7fff001fedf9 = t338;
    *(uint64_t*)0x7fff001fedf8 = v5127;

    // 0x140ccab6e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t339;
    *(uint8_t*)0x7fff001fed96 = t340;
    *(uint8_t*)0x7fff001fed95 = t341;
    *(uint8_t*)0x7fff001fed94 = t342;
    *(uint8_t*)0x7fff001fed93 = t343;
    *(uint8_t*)0x7fff001fed92 = t344;
    *(uint8_t*)0x7fff001fed91 = t345;
    *(uint64_t*)0x7fff001fed90 = v5140;

    // 0x140ccab7c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t346;
    *(uint8_t*)0x7fff001fed56 = t347;
    *(uint8_t*)0x7fff001fed55 = t348;
    *(uint8_t*)0x7fff001fed54 = t349;
    *(uint8_t*)0x7fff001fed53 = t350;
    *(uint8_t*)0x7fff001fed52 = t351;
    *(uint8_t*)0x7fff001fed51 = t352;
    *(uint64_t*)0x7fff001fed50 = v5153;

    // 0x140ccab8a: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t353;
    *(uint8_t*)0x7fff001fed4e = t354;
    *(uint8_t*)0x7fff001fed4d = t355;
    *(uint8_t*)0x7fff001fed4c = t356;
    *(uint8_t*)0x7fff001fed4b = t357;
    *(uint8_t*)0x7fff001fed4a = t358;
    *(uint8_t*)0x7fff001fed49 = t359;
    *(uint64_t*)0x7fff001fed48 = v5166;

    // 0x140ccab9f: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t360;
    *(uint8_t*)0x7fff001fed06 = t361;
    *(uint8_t*)0x7fff001fed05 = t362;
    *(uint8_t*)0x7fff001fed04 = t363;
    *(uint8_t*)0x7fff001fed03 = t364;
    *(uint8_t*)0x7fff001fed02 = t365;
    *(uint8_t*)0x7fff001fed01 = t366;
    *(uint64_t*)0x7fff001fed00 = v5181;

    // 0x140ccabae: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v5196;

    // 0x140ccabc6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9187a49e42ce063f;

    // 0x140ccac8b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5445;

    // 0x140ccac9f: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5252;

    // 0x140ccacf5: cmp r9, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x140ccad24: movzx ecx, r11b
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x140ccad28: and ebx, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x140ccad2a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t371;
    *(uint8_t*)0x7fff001fedde = t372;
    *(uint8_t*)0x7fff001feddd = t373;
    *(uint8_t*)0x7fff001feddc = t374;
    *(uint8_t*)0x7fff001feddb = t375;
    *(uint8_t*)0x7fff001fedda = t376;
    *(uint8_t*)0x7fff001fedd9 = t377;
    *(uint64_t*)0x7fff001fedd8 = v5638;

    // 0x140ccae17: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5922;

    // 0x140ccae39: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v5305;

    // 0x140ccae6c: cmp r9, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x140ccae7b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6040;

    // 0x140ccaea5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6065;

    // 0x140ccaed8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t386;
    *(uint8_t*)0x7fff001fed86 = t387;
    *(uint8_t*)0x7fff001fed85 = t388;
    *(uint8_t*)0x7fff001fed84 = t389;
    *(uint8_t*)0x7fff001fed83 = t390;
    *(uint8_t*)0x7fff001fed82 = t391;
    *(uint8_t*)0x7fff001fed81 = t392;
    *(uint64_t*)0x7fff001fed80 = v6136;

    // 0x140ccafc0: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6174;

    // 0x140ccafcb: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6416;

    // 0x140ccafd5: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
    *(uint64_t*)0x7fff001fee08 = v6164;

    // 0x140ccafea: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6460;

    // 0x140ccb002: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6057;

    // 0x140ccb038: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1c889c6773da78d6;

    // 0x140ccb04c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6576;

    // 0x140ccb07f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0x94;
    *(uint8_t*)0x7fff001fedd4 = 0xb;
    *(uint8_t*)0x7fff001fedd3 = 0xe4;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0xd5;
    *(uint64_t*)0x7fff001fedd0 = v6647;

    // 0x140ccb0a7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6713;

    // 0x140ccb182: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6944;

    // 0x140ccb1cc: cmp r12, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140ccb1e1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7049;

    // 0x140ccb222: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t401;
    *(uint8_t*)0x7fff001fed8e = t402;
    *(uint8_t*)0x7fff001fed8d = t403;
    *(uint8_t*)0x7fff001fed8c = t404;
    *(uint8_t*)0x7fff001fed8b = t405;
    *(uint8_t*)0x7fff001fed8a = t406;
    *(uint8_t*)0x7fff001fed89 = t407;
    *(uint64_t*)0x7fff001fed88 = v7124;

    // 0x140ccb26b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7068;

    // 0x140ccb279: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t408;
    *(uint8_t*)0x7fff001fee0e = t409;
    *(uint8_t*)0x7fff001fee0d = t410;
    *(uint8_t*)0x7fff001fee0c = t411;
    *(uint8_t*)0x7fff001fee0b = t412;
    *(uint8_t*)0x7fff001fee0a = t413;
    *(uint8_t*)0x7fff001fee09 = t414;
    *(uint64_t*)0x7fff001fee08 = v7255;

    // 0x140ccb291: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7274;

    // 0x140ccb298: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0xe6;
    *(uint32_t*)0x7fff001fee24 = 0xe6;

    // 0x140ccb2a1: or ecx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x140ccb2a6: and eax, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x140ccb2b6: and eax, 1
    *(bytes<0>*)<sym> = t417;

    // 0x140ccb306: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7468;

    // 0x140ccb311: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v7490;

    // 0x140ccb334: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7457;

    // 0x140ccb348: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v7568;

    // 0x140ccb357: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v7596;

    // 0x140ccb3ae: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7695;

    // 0x140ccb3c6: or eax, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x140ccb3c8: lea r8d, [rbx + r13]
    *(bytes<0>*)<sym> = t439;

    // 0x140ccb3d8: mov eax, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x140ccb3da: and eax, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x140ccb3dd: and edx, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x140ccb3e7: mov r14d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x140ccb3ea: and r14d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140ccb3f4: lea edi, [r12 + rbx]
    *(bytes<0>*)<sym> = t442;

    // 0x140ccb3f8: or ebx, r12d
    *(bytes<0>*)<sym> = t442;

    // 0x140ccb3fd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb404: cmp r8d, edx
    *(bytes<0>*)<sym> = t444;

    // 0x140ccb422: mov qword ptr [rdx + r9], r11
    *(uint8_t*)0x7fff001fed3f = 0x35;
    *(uint8_t*)0x7fff001fed3e = 0x5;
    *(uint8_t*)0x7fff001fed3d = 0xf4;
    *(uint8_t*)0x7fff001fed3c = 0x8e;
    *(uint8_t*)0x7fff001fed3b = 0x52;
    *(uint8_t*)0x7fff001fed3a = 0xdc;
    *(uint8_t*)0x7fff001fed39 = 0x6b;
    *(uint64_t*)0x7fff001fed38 = v7854;

    // 0x140ccb42a: and edx, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x140ccb42f: sub edi, eax
    *(bytes<0>*)<sym> = t446;

    // 0x140ccb431: and r10d, edi
    *(bytes<0>*)<sym> = t447;

    // 0x140ccb453: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb45d: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ccb46e: cmp r10d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x140ccb487: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v8004;

    // 0x140ccb492: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t449;
    *(uint8_t*)0x7fff001fee46 = t450;
    *(uint8_t*)0x7fff001fee45 = t451;
    *(uint8_t*)0x7fff001fee44 = t452;
    *(uint8_t*)0x7fff001fee43 = t453;
    *(uint8_t*)0x7fff001fee42 = t454;
    *(uint8_t*)0x7fff001fee41 = t455;
    *(uint64_t*)0x7fff001fee40 = v8004;

    // 0x140ccb49a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v8030;

    // 0x140ccb4a3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v8043;

    // 0x140ccb4a8: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t470;
    *(uint8_t*)0x7fff001feeee = t471;
    *(uint8_t*)0x7fff001feeed = t472;
    *(uint8_t*)0x7fff001feeec = t473;
    *(uint8_t*)0x7fff001feeeb = t474;
    *(uint8_t*)0x7fff001feeea = t475;
    *(uint8_t*)0x7fff001feee9 = t476;
    *(uint64_t*)0x7fff001feee8 = v7717;

    // 0x140ccb4b3: add ebx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x140ccb4b5: neg ebx
    *(bytes<0>*)<sym> = t478;

    // 0x140ccb4b7: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t479;

    // 0x140ccb4dd: movzx eax, r11b
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x140ccb4f9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v8183;

    // 0x140ccb59f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v8373;

    // 0x140ccb5cc: and eax, edi
    *(bytes<0>*)<sym> = t496;

    // 0x140ccb5ce: and eax, 1
    *(bytes<0>*)<sym> = t497;

    // 0x140ccb5df: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t498;
    *(uint8_t*)0x7fff001fef96 = t499;
    *(uint8_t*)0x7fff001fef95 = t500;
    *(uint8_t*)0x7fff001fef94 = t501;
    *(uint8_t*)0x7fff001fef93 = t502;
    *(uint8_t*)0x7fff001fef92 = t503;
    *(uint8_t*)0x7fff001fef91 = t504;
    *(uint64_t*)0x7fff001fef90 = v8453;

    // 0x140ccb613: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
    *(uint64_t*)0x7fff001fef98 = v8536;

    // 0x140ccb69a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v8710;

    // 0x140ccb71b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8854;

    // 0x140ccb794: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0xd5;
    *(uint8_t*)0x7fff001fefe5 = 0x17;
    *(uint8_t*)0x7fff001fefe4 = 0x5a;
    *(uint8_t*)0x7fff001fefe3 = 0xc;
    *(uint8_t*)0x7fff001fefe2 = 0xe2;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v8974;

    // 0x140ccb7a3: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x40;
    *(uint64_t*)0x7fff001fefe8 = v8993;

    // 0x1403a0206: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1403a020b;

    // 0x1403a0213: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1403a0217;

    // 0x88fe3a782cacb724: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t519;
    *(uint8_t*)0x88fe3a782cacb724 = t519;

    // 0x88fe3a782cacb726: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t520;
    *(uint8_t*)0x88fe3a782cacb724 = t520;

    // 0x88fe3a782cacb728: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t521;
    *(uint8_t*)0x88fe3a782cacb724 = t521;

    // 0x88fe3a782cacb72a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t522;
    *(uint8_t*)0x88fe3a782cacb724 = t522;

    // 0x88fe3a782cacb72c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t523;
    *(uint8_t*)0x88fe3a782cacb724 = t523;

    // 0x88fe3a782cacb72e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t524;
    *(uint8_t*)0x88fe3a782cacb724 = t524;

    // 0x88fe3a782cacb730: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t525;
    *(uint8_t*)0x88fe3a782cacb724 = t525;

    // 0x88fe3a782cacb732: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t526;
    *(uint8_t*)0x88fe3a782cacb724 = t526;

    // 0x88fe3a782cacb734: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t527;
    *(uint8_t*)0x88fe3a782cacb724 = t527;

    // 0x88fe3a782cacb736: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t528;
    *(uint8_t*)0x88fe3a782cacb724 = t528;

    // 0x88fe3a782cacb738: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t529;
    *(uint8_t*)0x88fe3a782cacb724 = t529;

    // 0x88fe3a782cacb73a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t530;
    *(uint8_t*)0x88fe3a782cacb724 = t530;

    // 0x88fe3a782cacb73c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t531;
    *(uint8_t*)0x88fe3a782cacb724 = t531;

    // 0x88fe3a782cacb73e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t532;
    *(uint8_t*)0x88fe3a782cacb724 = t532;

    // 0x88fe3a782cacb740: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t533;
    *(uint8_t*)0x88fe3a782cacb724 = t533;

    // 0x88fe3a782cacb742: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t534;
    *(uint8_t*)0x88fe3a782cacb724 = t534;

    // 0x88fe3a782cacb744: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t535;
    *(uint8_t*)0x88fe3a782cacb724 = t535;

    // 0x88fe3a782cacb746: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t536;
    *(uint8_t*)0x88fe3a782cacb724 = t536;

    // 0x88fe3a782cacb748: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t537;
    *(uint8_t*)0x88fe3a782cacb724 = t537;

    // 0x88fe3a782cacb74a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t538;
    *(uint8_t*)0x88fe3a782cacb724 = t538;

    // 0x88fe3a782cacb74c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t539;
    *(uint8_t*)0x88fe3a782cacb724 = t539;

    // 0x88fe3a782cacb74e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t540;
    *(uint8_t*)0x88fe3a782cacb724 = t540;

    // 0x88fe3a782cacb750: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t541;
    *(uint8_t*)0x88fe3a782cacb724 = t541;

    // 0x88fe3a782cacb752: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t542;
    *(uint8_t*)0x88fe3a782cacb724 = t542;

    // 0x88fe3a782cacb754: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t543;
    *(uint8_t*)0x88fe3a782cacb724 = t543;

    // 0x88fe3a782cacb756: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t544;
    *(uint8_t*)0x88fe3a782cacb724 = t544;

    // 0x88fe3a782cacb758: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t545;
    *(uint8_t*)0x88fe3a782cacb724 = t545;

    // 0x88fe3a782cacb75a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t546;
    *(uint8_t*)0x88fe3a782cacb724 = t546;

    // 0x88fe3a782cacb75c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t547;
    *(uint8_t*)0x88fe3a782cacb724 = t547;

    // 0x88fe3a782cacb75e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t548;
    *(uint8_t*)0x88fe3a782cacb724 = t548;

    // 0x88fe3a782cacb760: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t549;
    *(uint8_t*)0x88fe3a782cacb724 = t549;

    // 0x88fe3a782cacb762: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t550;
    *(uint8_t*)0x88fe3a782cacb724 = t550;

    // 0x88fe3a782cacb764: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t551;
    *(uint8_t*)0x88fe3a782cacb724 = t551;

    // 0x88fe3a782cacb766: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t552;
    *(uint8_t*)0x88fe3a782cacb724 = t552;

    // 0x88fe3a782cacb768: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t553;
    *(uint8_t*)0x88fe3a782cacb724 = t553;

    // 0x88fe3a782cacb76a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t554;
    *(uint8_t*)0x88fe3a782cacb724 = t554;

    // 0x88fe3a782cacb76c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t555;
    *(uint8_t*)0x88fe3a782cacb724 = t555;

    // 0x88fe3a782cacb76e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t556;
    *(uint8_t*)0x88fe3a782cacb724 = t556;

    // 0x88fe3a782cacb770: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t557;
    *(uint8_t*)0x88fe3a782cacb724 = t557;

    // 0x88fe3a782cacb772: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t558;
    *(uint8_t*)0x88fe3a782cacb724 = t558;

    // 0x88fe3a782cacb774: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t559;
    *(uint8_t*)0x88fe3a782cacb724 = t559;

    // 0x88fe3a782cacb776: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t560;
    *(uint8_t*)0x88fe3a782cacb724 = t560;

    // 0x88fe3a782cacb778: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t561;
    *(uint8_t*)0x88fe3a782cacb724 = t561;
```

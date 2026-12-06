# Devirtualized pseudocode — chain bdll_1803a6945

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a6945` |
| seed | `0x58b3353d6d42ee1a` |
| insns_emulated | `3773` |
| expected_insns | `1275` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30461fc1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6302 |
| stmts after lifting | 2694 |
| constant-only writes before fold | 1345 |
| constant-only writes after fold  | 1345 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 105 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30461fc3
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = zext<?>(v3856)
    t3 = zext<?>(v3861)
    t4 = (v3869 >> 0x1a)
    t5 = concat(0x0, ((v3887 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3895)
    t7 = (v3904 << 0x1a)
    t8 = (v3862 | v3906)
    t9 = (v3920 >> 0x34)
   t10 = concat(0x0, ((v3941 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3945)
   t12 = zext<?>(v3953)
   t13 = (v3913 & v3962)
   t14 = (v3983 + v3964)
   t15 = (v3954 << 0x34)
   t16 = (v3991 + v3999)
   t17 = (v4788 ^ v4784)
   t18 = (v4790 * v4784)
   t19 = (v4801 >> 0x3c)
   t20 = (v4810 >> 0x20)
   t21 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t22 = (v4819 ^ v4797)
   t23 = (v4835 ^ v4833)
   t24 = (v4837 * v4833)
   t25 = (v4848 >> 0x3c)
   t26 = (v4857 >> 0x20)
   t27 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t28 = (v4826 * v4784)
   t29 = (v4866 ^ v4844)
   t30 = (v4877 * v4833)
   t31 = (v4884 ^ v4873)
   t32 = (v4897 ^ v4895)
   t33 = (v4899 * v4895)
   t34 = (v4910 >> 0x3c)
   t35 = (v4919 >> 0x20)
   t36 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t37 = (v4935 ^ v4888)
   t38 = (v4928 ^ v4906)
   t39 = (v4955 * v4895)
   t40 = (v4962 ^ v4873)
   t41 = (v4973 ^ v4966)
   t42 = (v4999 ^ v4995)
   t43 = (v5001 * v4995)
   t44 = (v5012 >> 0x3c)
   t45 = (v5021 >> 0x20)
   t46 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
   t47 = (v5030 ^ v5008)
   t48 = (v5037 * v4995)
   t49 = (v5044 ^ v4873)
   t50 = (v5055 ^ v5048)
   t51 = (v5117 | v4937)
   t52 = (v5119 | v5064)
   t53 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t54 = (v5159 ^ v5157)
   t55 = (v5161 * v5157)
   t56 = (v5172 >> 0x3c)
   t57 = (v5181 >> 0x20)
   t58 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t59 = (v5190 ^ v5168)
   t60 = (v5197 * v5157)
   t61 = (v5204 ^ v4873)
   t62 = (v5231 + v5223)
   t63 = (v6217 | v4937)
   t64 = (v6226 - v6228)
   t65 = (v6219 | v4975)
   t66 = concat(0x0, ((v6340 == 0) ? 0x1 : 0x0))
   t67 = concat(0x0, (((v6340 == 0) ? 0x1 : 0x0) | 0x1))
   t68 = concat(0x0, ((((v6340 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7))
   t69 = zext<?>(v6359)
   t70 = (v6230 * v6373)
   t71 = (v6391 + v6228)
   t72 = zext<?>(v6438)
   t73 = zext<?>(v6441)
   t74 = zext<?>(v6449)
   t75 = zext<?>(v6458)
   t76 = zext<?>(v6463)
   t77 = zext<?>(v6471)
   t78 = zext<?>(v6480)
   t79 = zext<?>(v6483)
   t80 = zext<?>(v6492)
   t81 = (v6500 >> 0x1a)
   t82 = (v6509 >> 0x19)
   t83 = zext<?>(v6518)
   t84 = concat(0x0, ((v6535 == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, (((~(v6552) & ~(v6556)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6560)
   t87 = zext<?>(v6571)
   t88 = zext<?>(v6576)
   t89 = zext<?>(v6585)
   t90 = (v6586 << 0x1a)
   t91 = (v6493 | v6596)
   t92 = zext<?>(v6612)
   t93 = zext<?>(v6620)
   t94 = (v6628 >> 0x34)
   t95 = (v6637 >> 0x33)
   t96 = zext<?>(v6646)
   t97 = concat(0x0, ((v6663 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, ((v6683 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6687)
  t100 = zext<?>(v6695)
  t101 = concat(0x0, (((~(v6712) & ~(v6716)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6720)
  t103 = zext<?>(v6728)
  t104 = concat(0x0, ((v6749 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6753)
  t106 = zext<?>(v6761)
  t107 = zext<?>(v6769)
  t108 = zext<?>(v6778)
  t109 = zext<?>(v6787)
  t110 = zext<?>(v6796)
  t111 = (v6797 << 0x34)
  t112 = (v6603 & v6812)
  t113 = (v6814 | v6805)
  t114 = (v6848 - v6850)
  t115 = (v6852 + v6841)
  t116 = (v6868 - v6850)
  t117 = (v6892 + v6884)
  t118 = (v7267 & v7263)
  t119 = (v7269 + v7269)
  t120 = (v7265 + v7263)
  t121 = (v7284 - v7276)
  t122 = (v7286 & v7296)
  t123 = (v7288 & v7296)
  t124 = (v7318 >> 0x28)
  t125 = (v7327 >> 0x27)
  t126 = zext<?>(v7336)
  t127 = concat(0x0, (((~(v7353) & ~(v7357)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7361)
  t129 = zext<?>(v7377)
  t130 = concat(extract<63:8>(v7298), 0x68)
  t131 = zext<?>(v7396)
  t132 = zext<?>(v7405)
  t133 = (v7406 << 0x28)
  t134 = (v7414 | v7305)
  t135 = (v7455 - v7421)
  t136 = (v7481 + v7421)
  t137 = (v7651 - v7658)
  t138 = (v7668 + v7660)
  t139 = (v7711 - v7703)
  t140 = (v7689 ^ v7265)
  t141 = (v7742 - v7703)
  t142 = (v7865 - v7867)
  t143 = (v7877 * v7869)
  t144 = (v7735 - v7867)
  t145 = (v7867 + v7879)
  t146 = (v7883 - v7879)
  t147 = (v7869 - v7879)
  t148 = (v7960 - v7962)
  t149 = (v7964 * v7972)
  t150 = (v7974 + v7962)
  t151 = (v8006 - v8008)
  t152 = (v8010 + v7999)
  t153 = (v8030 * v7972)
  t154 = -(v8008)
  t155 = (v8083 + v8075)
  t156 = (v8142 - v8135)
  t157 = (v8144 + v8152)
  t158 = (v7858 * v8154)
  t159 = -(v8162)
  t160 = (v8170 - v8135)
  t161 = (v8178 + v8152)
  t162 = (v8198 - v8162)
  t163 = (v8162 + v8135)
  t164 = (v8234 + v8226)
  t165 = (v8296 >> 0x1f)
  t166 = zext<?>(v8373)
  t167 = (v8385 << 0x1f)
  t168 = zext<?>(v8402)
  t169 = zext<?>(v8405)
  t170 = (v8406 | v8395)
  t171 = (v8422 & v8420)
  t172 = (v8413 >> 0x17)
  t173 = (v8431 & v8420)
  t174 = zext<?>(v8461)
  t175 = zext<?>(v8476)
  t176 = (v8438 * 0x18e353)
  t177 = (v8495 << 0x17)
  t178 = (v8424 * 0x18e353)
  t179 = (v8497 + v8504)
  t180 = (v8424 * 0x42dab0)
  t181 = (v8520 << 0x17)
  t182 = (v8522 + v8508)
  t183 = (v8508 & v8537)
  t184 = (v8537 & v8529)
  t185 = zext<?>(v8555)
  t186 = zext<?>(v8558)
  t187 = zext<?>(v8566)
  t188 = zext<?>(v8575)
  t189 = zext<?>(v8584)
  t190 = zext<?>(v8593)
  t191 = zext<?>(v8602)
  t192 = zext<?>(v8611)
  t193 = zext<?>(v8614)
  t194 = zext<?>(v8622)
  t195 = zext<?>(v8632)
  t196 = concat(0x0, (((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v8668)
  t198 = zext<?>(v8673)
  t199 = zext<?>(v8678)
  t200 = (v8516 >> 0x17)
  t201 = zext<?>(v8694)
  t202 = (v8703 >> 0x1f)
  t203 = (v8491 >> 0x17)
  t204 = zext<?>(v8727)
  t205 = zext<?>(v8740)
  t206 = (v8748 >> 0x3e)
  t207 = concat(0x0, (extract<7:0>(v8750) + zext<?>(v8777)))
  t208 = zext<?>(v8808)
  t209 = zext<?>(v8811)
  t210 = zext<?>(v8819)
  t211 = zext<?>(v8827)
  t212 = zext<?>(v8835)
  t213 = zext<?>(v8848)
  t214 = zext<?>(v8859)
  t215 = zext<?>(v8867)
  t216 = (v8546 >> 0x1e)
  t217 = zext<?>(v8884)
  t218 = zext<?>(v8892)
  t219 = zext<?>(v8904)
  t220 = zext<?>(v8912)
  t221 = zext<?>(v8928)
  t222 = zext<?>(v8939)
  t223 = zext<?>(v8948)
  t224 = (v8949 << 0x1f)
  t225 = (v8966 | v8959)
  t226 = zext<?>(v8975)
  t227 = zext<?>(v8983)
  t228 = zext<?>(v8991)
  t229 = concat(extract<63:8>(v8992), (extract<7:0>(v8991) + zext<?>(v9001)))
  t230 = concat(extract<63:8>(v8905), (((~(v9017) & ~(v9021)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v9168)
  t232 = zext<?>(v9176)
  t233 = concat(extract<63:8>(v9153), ((v9190 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, ((((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0) & ((v9190 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, (((((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0) & ((v9190 == 1) ? 0x1 : 0x0)) | (((~(v9017) & ~(v9021)) == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v8992), ((extract<7:0>(v8991) + zext<?>(v9001)) - (((((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0) & ((v9190 == 1) ? 0x1 : 0x0)) | (((~(v9017) & ~(v9021)) == 1) ? 0x1 : 0x0))))
  t237 = (v9216 & v8968)
  t238 = zext<?>(v9226)
  t239 = (v9227 << 0x3e)
  t240 = (v9218 | v9229)
  t241 = -(v9236)
  t242 = (v9261 - v9236)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2049)
  t272 = extract<55:48>(v2049)
  t273 = extract<47:40>(v2049)
  t274 = extract<39:32>(v2049)
  t275 = extract<31:24>(v2049)
  t276 = extract<23:16>(v2049)
  t277 = extract<15:8>(v2049)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2247)
  t300 = extract<55:48>(v2247)
  t301 = extract<47:40>(v2247)
  t302 = extract<39:32>(v2247)
  t303 = extract<31:24>(v2247)
  t304 = extract<23:16>(v2247)
  t305 = extract<15:8>(v2247)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v3000)
  t328 = extract<55:48>(v3000)
  t329 = extract<47:40>(v3000)
  t330 = extract<39:32>(v3000)
  t331 = extract<31:24>(v3000)
  t332 = extract<23:16>(v3000)
  t333 = extract<15:8>(v3000)
  t334 = extract<63:56>(v3015)
  t335 = extract<55:48>(v3015)
  t336 = extract<47:40>(v3015)
  t337 = extract<39:32>(v3015)
  t338 = extract<31:24>(v3015)
  t339 = extract<23:16>(v3015)
  t340 = extract<15:8>(v3015)
  t341 = extract<63:56>(v3041)
  t342 = extract<55:48>(v3041)
  t343 = extract<47:40>(v3041)
  t344 = extract<39:32>(v3041)
  t345 = extract<31:24>(v3041)
  t346 = extract<23:16>(v3041)
  t347 = extract<15:8>(v3041)
  t348 = extract<63:56>(v3054)
  t349 = extract<55:48>(v3054)
  t350 = extract<47:40>(v3054)
  t351 = extract<39:32>(v3054)
  t352 = extract<31:24>(v3054)
  t353 = extract<23:16>(v3054)
  t354 = extract<15:8>(v3054)
  t355 = extract<63:56>(v3067)
  t356 = extract<55:48>(v3067)
  t357 = extract<47:40>(v3067)
  t358 = extract<39:32>(v3067)
  t359 = extract<31:24>(v3067)
  t360 = extract<23:16>(v3067)
  t361 = extract<15:8>(v3067)
  t362 = extract<63:56>(v3080)
  t363 = extract<55:48>(v3080)
  t364 = extract<47:40>(v3080)
  t365 = extract<39:32>(v3080)
  t366 = extract<31:24>(v3080)
  t367 = extract<23:16>(v3080)
  t368 = extract<15:8>(v3080)
  t369 = extract<63:56>(v3093)
  t370 = extract<55:48>(v3093)
  t371 = extract<47:40>(v3093)
  t372 = extract<39:32>(v3093)
  t373 = extract<31:24>(v3093)
  t374 = extract<23:16>(v3093)
  t375 = extract<15:8>(v3093)
  t376 = extract<63:56>(v3106)
  t377 = extract<55:48>(v3106)
  t378 = extract<47:40>(v3106)
  t379 = extract<39:32>(v3106)
  t380 = extract<31:24>(v3106)
  t381 = extract<23:16>(v3106)
  t382 = extract<15:8>(v3106)
  t383 = extract<63:56>(v3132)
  t384 = extract<55:48>(v3132)
  t385 = extract<47:40>(v3132)
  t386 = extract<39:32>(v3132)
  t387 = extract<31:24>(v3132)
  t388 = extract<23:16>(v3132)
  t389 = extract<15:8>(v3132)
  t390 = extract<63:56>(v3145)
  t391 = extract<55:48>(v3145)
  t392 = extract<47:40>(v3145)
  t393 = extract<39:32>(v3145)
  t394 = extract<31:24>(v3145)
  t395 = extract<23:16>(v3145)
  t396 = extract<15:8>(v3145)
  t397 = extract<63:56>(v3171)
  t398 = extract<55:48>(v3171)
  t399 = extract<47:40>(v3171)
  t400 = extract<39:32>(v3171)
  t401 = extract<31:24>(v3171)
  t402 = extract<23:16>(v3171)
  t403 = extract<15:8>(v3171)
  t404 = extract<63:56>(v3609)
  t405 = extract<55:48>(v3609)
  t406 = extract<47:40>(v3609)
  t407 = extract<39:32>(v3609)
  t408 = extract<31:24>(v3609)
  t409 = extract<23:16>(v3609)
  t410 = extract<15:8>(v3609)
  t411 = extract<31:0>((0xc + v3854))
  t412 = (v3856 & 0x3ffffff)
  t413 = (v3861 - 0xc)
  t414 = (extract<31:0>(v3871) + extract<31:0>(v3893))
  t415 = (v3895 & 0x3ffffff)
  t416 = (extract<31:0>(v3943) & extract<31:0>(v3893))
  t417 = (v3945 + extract<31:0>(v3922))
  t418 = extract<63:56>(v4937)
  t419 = extract<55:48>(v4937)
  t420 = extract<47:40>(v4937)
  t421 = extract<39:32>(v4937)
  t422 = extract<31:24>(v4937)
  t423 = extract<23:16>(v4937)
  t424 = extract<15:8>(v4937)
  t425 = extract<63:56>(v4975)
  t426 = extract<55:48>(v4975)
  t427 = extract<47:40>(v4975)
  t428 = extract<39:32>(v4975)
  t429 = extract<31:24>(v4975)
  t430 = extract<23:16>(v4975)
  t431 = extract<15:8>(v4975)
  t432 = extract<63:56>(v5057)
  t433 = extract<55:48>(v5057)
  t434 = extract<47:40>(v5057)
  t435 = extract<39:32>(v5057)
  t436 = extract<31:24>(v5057)
  t437 = extract<23:16>(v5057)
  t438 = extract<15:8>(v5057)
  t439 = ((((v6340 == 0) ? 0x1 : 0x0) | 0x1) & 0xc7)
  t440 = zext<?>(v6358)
  t441 = extract<63:56>(v6360)
  t442 = extract<55:48>(v6360)
  t443 = extract<47:40>(v6360)
  t444 = extract<39:32>(v6360)
  t445 = extract<31:24>(v6359)
  t446 = extract<23:16>(v6359)
  t447 = extract<15:8>(v6359)
  t448 = extract<63:56>(v6373)
  t449 = extract<55:48>(v6373)
  t450 = extract<47:40>(v6373)
  t451 = extract<39:32>(v6373)
  t452 = extract<63:56>(v6395)
  t453 = extract<55:48>(v6395)
  t454 = extract<47:40>(v6395)
  t455 = extract<39:32>(v6395)
  t456 = extract<31:24>(v6395)
  t457 = extract<23:16>(v6395)
  t458 = extract<15:8>(v6395)
  t459 = extract<31:0>(v6436)
  t460 = (v6438 & 0x18abba7)
  t461 = (v6441 + v6441)
  t462 = extract<31:0>((v6436 + v6434))
  t463 = (v6458 & 0x3ffffff)
  t464 = -(v6449)
  t465 = extract<31:0>((v6436 + v6472))
  t466 = (v6480 + 0x18abba7)
  t467 = (v6483 & 0x3ffffff)
  t468 = (extract<31:0>(v6511) & 0x13805ce)
  t469 = (v6463 - 0x18abba7)
  t470 = (v6492 - v6463)
  t471 = (extract<31:0>(v6502) + extract<31:0>(v6541))
  t472 = extract<31:0>((v6561 + v6569))
  t473 = (v6571 - v6518)
  t474 = (v6576 - extract<31:0>(v6558))
  t475 = (v6571 & 0x3ffffff)
  t476 = (v6585 & 0x3ffffff)
  t477 = (extract<31:0>(v6639) & 0x169)
  t478 = (v6612 - 0x29c02e7)
  t479 = (v6560 & 0x3ffffff)
  t480 = (extract<31:0>(v6685) & extract<31:0>(v6541))
  t481 = (v6687 | extract<31:0>(v6669))
  t482 = (v6620 - v6612)
  t483 = (v6518 | extract<31:0>(v6558))
  t484 = -(v6720)
  t485 = (v6728 & 0x3ffffff)
  t486 = (extract<31:0>(v6751) & extract<31:0>(v6558))
  t487 = (v6753 | extract<31:0>(v6718))
  t488 = (v6761 + v6646)
  t489 = (v6695 + extract<31:0>(v6630))
  t490 = (v6778 - v6769)
  t491 = (v6787 + 0xb4)
  t492 = extract<63:56>(v6821)
  t493 = extract<55:48>(v6821)
  t494 = extract<47:40>(v6821)
  t495 = extract<39:32>(v6821)
  t496 = extract<31:24>(v6821)
  t497 = extract<23:16>(v6821)
  t498 = extract<15:8>(v6821)
  t499 = extract<63:56>(v6934)
  t500 = extract<55:48>(v6934)
  t501 = extract<47:40>(v6934)
  t502 = extract<39:32>(v6934)
  t503 = extract<31:24>(v6934)
  t504 = extract<23:16>(v6934)
  t505 = extract<15:8>(v6934)
  t506 = extract<63:56>(v6957)
  t507 = extract<55:48>(v6957)
  t508 = extract<47:40>(v6957)
  t509 = extract<39:32>(v6957)
  t510 = extract<31:24>(v6957)
  t511 = extract<23:16>(v6957)
  t512 = extract<15:8>(v6957)
  t513 = (extract<31:0>(v7329) & 0x6bbe54)
  t514 = (v7305 - v7298)
  t515 = (extract<31:0>(v7359) | v7336)
  t516 = (v7298 - v7263)
  t517 = (extract<31:0>(v7320) + zext<?>(v7371))
  t518 = (v7377 - v7361)
  t519 = (v7396 + 0xffb5df2a)
  t520 = extract<63:56>(v7485)
  t521 = extract<55:48>(v7485)
  t522 = extract<47:40>(v7485)
  t523 = extract<39:32>(v7485)
  t524 = extract<31:24>(v7485)
  t525 = extract<23:16>(v7485)
  t526 = extract<15:8>(v7485)
  t527 = extract<63:56>(v7830)
  t528 = extract<55:48>(v7830)
  t529 = extract<47:40>(v7830)
  t530 = extract<39:32>(v7830)
  t531 = extract<31:24>(v7830)
  t532 = extract<23:16>(v7830)
  t533 = extract<15:8>(v7830)
  t534 = extract<63:56>(v7941)
  t535 = extract<55:48>(v7941)
  t536 = extract<47:40>(v7941)
  t537 = extract<39:32>(v7941)
  t538 = extract<31:24>(v7941)
  t539 = extract<23:16>(v7941)
  t540 = extract<15:8>(v7941)
  t541 = extract<63:56>(v7978)
  t542 = extract<55:48>(v7978)
  t543 = extract<47:40>(v7978)
  t544 = extract<39:32>(v7978)
  t545 = extract<31:24>(v7978)
  t546 = extract<23:16>(v7978)
  t547 = extract<15:8>(v7978)
  t548 = extract<63:56>(v8042)
  t549 = extract<55:48>(v8042)
  t550 = extract<47:40>(v8042)
  t551 = extract<39:32>(v8042)
  t552 = extract<31:24>(v8042)
  t553 = extract<23:16>(v8042)
  t554 = extract<15:8>(v8042)
  t555 = extract<63:56>(v8244)
  t556 = extract<55:48>(v8244)
  t557 = extract<47:40>(v8244)
  t558 = extract<39:32>(v8244)
  t559 = extract<31:24>(v8244)
  t560 = extract<23:16>(v8244)
  t561 = extract<15:8>(v8244)
  t562 = extract<31:0>(v8298)
  t563 = extract<31:0>(v8294)
  t564 = (v8402 & 0x7fffffff)
  t565 = (v8373 & 0x7fffffff)
  t566 = extract<31:24>(v8461)
  t567 = extract<23:16>(v8461)
  t568 = extract<15:8>(v8461)
  t569 = extract<31:24>(v8476)
  t570 = extract<23:16>(v8476)
  t571 = extract<15:8>(v8476)
  t572 = extract<31:0>(v8529)
  t573 = (v8555 & 0x30460cb9)
  t574 = (v8558 + v8558)
  t575 = (0x30460cb9 + extract<31:0>(v8529))
  t576 = -(v8566)
  t577 = (v8584 + extract<31:0>(v8529))
  t578 = (v8593 + 0x30460cb9)
  t579 = (v8611 & 0x7fffffff)
  t580 = (v8575 & 0x7fffffff)
  t581 = (v8602 & 0x7fffffff)
  t582 = extract<63:56>(v8633)
  t583 = extract<55:48>(v8633)
  t584 = extract<47:40>(v8633)
  t585 = extract<39:32>(v8633)
  t586 = extract<31:24>(v8632)
  t587 = extract<23:16>(v8632)
  t588 = extract<15:8>(v8632)
  t589 = (v8632 - v8622)
  t590 = (extract<31:0>(v8424) * 0x7ea090)
  t591 = (extract<31:0>(v8438) * 0x42dab0)
  t592 = (v8673 + v8668)
  t593 = (extract<31:0>(v8687) + v8678)
  t594 = (v8539 - v8504)
  t595 = ((extract<31:0>(v8712) + v8694) + zext<?>(v8721))
  t596 = (v8476 >> 0xf)
  t597 = (extract<7:0>(v8750) + zext<?>(v8777))
  t598 = zext<?>(v8807)
  t599 = (v8808 << 0x10)
  t600 = (v8811 | v8740)
  t601 = (v8819 & 0x3ffff)
  t602 = (v8827 * 0x18e353)
  t603 = (v8546 - v8539)
  t604 = ((v8835 + v8727) + zext<?>(v8842))
  t605 = (v8848 << 0xf)
  t606 = (extract<31:0>(v8705) | v8859)
  t607 = (v8848 << 0x10)
  t608 = (extract<31:0>(v8875) | v8884)
  t609 = (v8867 & 0x7fffffff)
  t610 = (v8892 & 0x69d27138)
  t611 = (v8622 - v8614)
  t612 = ((v8867 + 0x34e9389c) + zext<?>(v8922))
  t613 = (v8928 - extract<31:0>(v8666))
  t614 = (v8939 - v8912)
  t615 = (v8948 & 0x7fffffff)
  t616 = (v8928 & 0x7fffffff)
  t617 = (v8848 >> 0x10)
  t618 = (v8983 - v8904)
  t619 = (v8975 - v8983)
  t620 = extract<63:56>(v9038)
  t621 = extract<55:48>(v9038)
  t622 = extract<47:40>(v9038)
  t623 = extract<39:32>(v9038)
  t624 = extract<31:24>(v9038)
  t625 = extract<23:16>(v9038)
  t626 = extract<15:8>(v9038)
  t627 = extract<63:56>(v9051)
  t628 = extract<55:48>(v9051)
  t629 = extract<47:40>(v9051)
  t630 = extract<39:32>(v9051)
  t631 = extract<31:24>(v9051)
  t632 = extract<23:16>(v9051)
  t633 = extract<15:8>(v9051)
  t634 = extract<63:56>(v9077)
  t635 = extract<55:48>(v9077)
  t636 = extract<47:40>(v9077)
  t637 = extract<39:32>(v9077)
  t638 = extract<31:24>(v9077)
  t639 = extract<23:16>(v9077)
  t640 = extract<15:8>(v9077)
  t641 = extract<63:56>(v9090)
  t642 = extract<55:48>(v9090)
  t643 = extract<47:40>(v9090)
  t644 = extract<39:32>(v9090)
  t645 = extract<31:24>(v9090)
  t646 = extract<23:16>(v9090)
  t647 = extract<15:8>(v9090)
  t648 = extract<63:56>(v9103)
  t649 = extract<55:48>(v9103)
  t650 = extract<47:40>(v9103)
  t651 = extract<39:32>(v9103)
  t652 = extract<31:24>(v9103)
  t653 = extract<23:16>(v9103)
  t654 = extract<15:8>(v9103)
  t655 = extract<63:56>(v8125)
  t656 = extract<55:48>(v8125)
  t657 = extract<47:40>(v8125)
  t658 = extract<39:32>(v8125)
  t659 = extract<31:24>(v8125)
  t660 = extract<23:16>(v8125)
  t661 = extract<15:8>(v8125)
  t662 = extract<63:56>(v9127)
  t663 = extract<55:48>(v9127)
  t664 = extract<47:40>(v9127)
  t665 = extract<39:32>(v9127)
  t666 = extract<31:24>(v9127)
  t667 = extract<23:16>(v9127)
  t668 = extract<15:8>(v9127)
  t669 = extract<63:56>(v9140)
  t670 = extract<55:48>(v9140)
  t671 = extract<47:40>(v9140)
  t672 = extract<39:32>(v9140)
  t673 = extract<31:24>(v9140)
  t674 = extract<23:16>(v9140)
  t675 = extract<15:8>(v9140)
  t676 = extract<63:56>(v9153)
  t677 = extract<55:48>(v9153)
  t678 = extract<47:40>(v9153)
  t679 = extract<39:32>(v9153)
  t680 = extract<31:24>(v9153)
  t681 = extract<23:16>(v9153)
  t682 = extract<15:8>(v9153)
  t683 = (v8912 | extract<31:0>(v8666))
  t684 = -(v9168)
  t685 = (v9176 & 0x7fffffff)
  t686 = ((extract<7:0>(v8991) + zext<?>(v9001)) - (((((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0) & ((v9190 == 1) ? 0x1 : 0x0)) | (((~(v9017) & ~(v9021)) == 1) ? 0x1 : 0x0)))
  t687 = zext<?>(v9225)
  t688 = extract<63:56>(v9319)
  t689 = extract<55:48>(v9319)
  t690 = extract<47:40>(v9319)
  t691 = extract<39:32>(v9319)
  t692 = extract<31:24>(v9319)
  t693 = extract<23:16>(v9319)
  t694 = extract<15:8>(v9319)
  t695 = extract<7:0>(v9627)
  t696 = (0x2 * extract<7:0>(v9627))
  t697 = (0x3 * extract<7:0>(v9627))
  t698 = (0x4 * extract<7:0>(v9627))
  t699 = (0x5 * extract<7:0>(v9627))
  t700 = (0x6 * extract<7:0>(v9627))
  t701 = (0x7 * extract<7:0>(v9627))
  t702 = (0x8 * extract<7:0>(v9627))
  t703 = (0x9 * extract<7:0>(v9627))
  t704 = (0xa * extract<7:0>(v9627))
  t705 = (0xb * extract<7:0>(v9627))
  t706 = (0xc * extract<7:0>(v9627))
  t707 = (0xd * extract<7:0>(v9627))
  t708 = (0xe * extract<7:0>(v9627))
  t709 = (0xf * extract<7:0>(v9627))
  t710 = (0x10 * extract<7:0>(v9627))
  t711 = (0x11 * extract<7:0>(v9627))
  t712 = (0x12 * extract<7:0>(v9627))
  t713 = (0x13 * extract<7:0>(v9627))
  t714 = (0x14 * extract<7:0>(v9627))
  t715 = (0x15 * extract<7:0>(v9627))
  t716 = (0x16 * extract<7:0>(v9627))
  t717 = (0x17 * extract<7:0>(v9627))
  t718 = (0x18 * extract<7:0>(v9627))
  t719 = (0x19 * extract<7:0>(v9627))
  t720 = (0x1a * extract<7:0>(v9627))
  t721 = (0x1b * extract<7:0>(v9627))
  t722 = (0x1c * extract<7:0>(v9627))
  t723 = (0x1d * extract<7:0>(v9627))
  t724 = (0x1e * extract<7:0>(v9627))
  t725 = (0x1f * extract<7:0>(v9627))
  t726 = (0x20 * extract<7:0>(v9627))
  t727 = (0x21 * extract<7:0>(v9627))
  t728 = (0x22 * extract<7:0>(v9627))
  t729 = (0x23 * extract<7:0>(v9627))
  t730 = (0x24 * extract<7:0>(v9627))
  t731 = (0x25 * extract<7:0>(v9627))
  t732 = (0x26 * extract<7:0>(v9627))
  t733 = (0x27 * extract<7:0>(v9627))
  t734 = (0x28 * extract<7:0>(v9627))
  t735 = (0x29 * extract<7:0>(v9627))
  t736 = (0x2a * extract<7:0>(v9627))
  t737 = (0x2b * extract<7:0>(v9627))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e8e8f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816a4cce: mov rbp, rsp
    rbp = v2770;

    // 0x1816a4cd8: mov r9, r12
    r9 = v2673;

    // 0x1816a4ce2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816a4ced: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816a4cf5: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1816a4d60: setb bl
    rbx = t1;

    // 0x1816a4d66: or bl, sil
    rbx = t1;

    // 0x1816a4d70: mov r11, r15
    r11 = v2944;

    // 0x1816a4d76: mov rsi, r11
    rsi = v2948;

    // 0x1816a4d8d: imul r8, r14
    r8 = v2968;

    // 0x1816a4d97: mov r8, r9
    r8 = v2792;

    // 0x1816a4d9a: mov r10, qword ptr [r9 + 8]
    r10 = v2059;

    // 0x1816a4dad: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x1816a4db5: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x1816a4dc0: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x1816a4dc8: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x1816a4dd3: mov r9, qword ptr [r9 + 0xa0]
    r9 = v2055;

    // 0x1816a4de1: mov rax, qword ptr [r8 + 0xb8]
    rax = v2054;

    // 0x1816a4def: mov rsi, qword ptr [r8 + 0xc8]
    rsi = v2051;

    // 0x1816a4dfd: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x1816a4e16: mov rbx, qword ptr [r8 + 0x120]
    rbx = v2058;

    // 0x1816a4e24: mov rcx, qword ptr [r8 + 0x138]
    rcx = v2053;

    // 0x1816a4e32: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2411;

    // 0x1816a4e40: mov rsi, qword ptr [r8 + 0x178]
    rsi = v2057;

    // 0x1816a4e62: mov r8, r11
    r8 = v2948;

    // 0x1816a4e75: imul r9, r14
    r9 = v3207;

    // 0x1816a4e9a: mov r8, r11
    r8 = v2948;

    // 0x1816a4ead: imul r9, r14
    r9 = v3269;

    // 0x1816a4ed2: mov r8, r11
    r8 = v2948;

    // 0x1816a4ee5: imul r9, r14
    r9 = v3331;

    // 0x1816a4f0a: mov r8, r11
    r8 = v2948;

    // 0x1816a4f1d: imul r9, r14
    r9 = v3393;

    // 0x1816a4f42: mov r8, r11
    r8 = v2948;

    // 0x1816a4f55: imul r9, r14
    r9 = v3455;

    // 0x1816a4f7a: mov r8, r11
    r8 = v2948;

    // 0x1816a4f8d: imul r9, r14
    r9 = v3517;

    // 0x1816a4fb2: mov rdi, r11
    rdi = v2948;

    // 0x1816a4fc5: imul r8, r14
    r8 = v3579;

    // 0x1816a4fd9: mov rax, qword ptr [rbp - 0x60]
    rax = v3106;

    // 0x1816a4fee: mov rdi, r11
    rdi = v2948;

    // 0x1816a5001: imul r8, r14
    r8 = v3643;

    // 0x1816a5026: mov rsi, r11
    rsi = v2948;

    // 0x1816a5063: imul r8, r14
    r8 = v3713;

    // 0x1816a5078: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3028;

    // 0x1816a5082: mov r8, r15
    r8 = v3784;

    // 0x1816a5095: imul r9, r14
    r9 = v3804;

    // 0x1816a50ba: mov rax, qword ptr [rbp - 0x30]
    rax = v3054;

    // 0x1816a50be: lea edi, [rax + 0xc]
    rdi = t2;

    // 0x1816a50c6: and edi, ecx
    rdi = t3;

    // 0x1816a50c8: mov r8, rax
    r8 = v3854;

    // 0x1816a50cb: shr r8, 0x1a
    r8 = t4;

    // 0x1816a50d4: setb bl
    rbx = t5;

    // 0x1816a50d7: add r8d, ebx
    r8 = t6;

    // 0x1816a50da: mov r9, r8
    r9 = v3896;

    // 0x1816a50dd: shl r9, 0x1a
    r9 = t7;

    // 0x1816a50e1: or rdi, r9
    rdi = t8;

    // 0x1816a50e4: mov r9, rax
    r9 = v3854;

    // 0x1816a50e7: shr r9, 0x34
    r9 = t9;

    // 0x1816a50f5: sete r10b
    r10 = t10;

    // 0x1816a50f9: and r10d, ebx
    r10 = t11;

    // 0x1816a50fc: add r10d, r9d
    r10 = t12;

    // 0x1816a5109: and rdi, rax
    rdi = t13;

    // 0x1816a5119: mov r9, r8
    r9 = v3973;

    // 0x1816a511f: add r9, rdi
    r9 = t14;

    // 0x1816a5122: shl r10, 0x34
    r10 = t15;

    // 0x1816a5126: add r9, r10
    r9 = t16;

    // 0x1816a5131: sub r8, r9
    r8 = v4018;

    // 0x1816a5137: add rsi, r9
    rsi = v4034;

    // 0x1816a513f: add rsi, r8
    rsi = v4042;

    // 0x1816a5170: imul rdi, r14
    rdi = v4096;

    // 0x1816a5197: mov r8, rdx
    r8 = v2818;

    // 0x1816a51bd: add rsi, rcx
    rsi = v4199;

    // 0x1816a51ca: mov r8, qword ptr [rcx + rsi]
    r8 = v3731;

    // 0x1816a51e2: mov rcx, r11
    rcx = v2948;

    // 0x1816a51f5: imul rdi, r14
    rdi = v4255;

    // 0x1816a5241: imul rcx, r14
    rcx = v4361;

    // 0x1816a525c: mov r15, qword ptr [rbp - 0x88]
    r15 = v3158;

    // 0x1816a5263: mov r9, r15
    r9 = v4402;

    // 0x1816a5266: xor r9, rax
    r9 = v4400;

    // 0x1816a526d: mov rcx, r9
    rcx = v4413;

    // 0x1816a5274: mov rdi, r9
    rdi = v4413;

    // 0x1816a5288: mov rbx, r15
    rbx = v4402;

    // 0x1816a528b: xor rbx, r11
    rbx = v4442;

    // 0x1816a5292: mov rcx, rbx
    rcx = v4453;

    // 0x1816a5299: mov rsi, rbx
    rsi = v4453;

    // 0x1816a52cb: mov r9, r15
    r9 = v4402;

    // 0x1816a52ce: xor r9, rdi
    r9 = v4521;

    // 0x1816a52d5: mov rcx, r9
    rcx = v4532;

    // 0x1816a52dc: mov r11, r9
    r11 = v4532;

    // 0x1816a5307: mov r11, r15
    r11 = v4402;

    // 0x1816a530a: xor r11, rdi
    r11 = v4588;

    // 0x1816a5311: mov rcx, r11
    rcx = v4599;

    // 0x1816a5318: mov rbx, r11
    rbx = v4599;

    // 0x1816a5358: mov r11, r15
    r11 = v4402;

    // 0x1816a535b: xor r11, r9
    r11 = v4692;

    // 0x1816a5362: mov rcx, r11
    rcx = v4703;

    // 0x1816a5369: mov rbx, r11
    rbx = v4703;

    // 0x1816a5394: mov rdx, rcx
    rdx = v4764;

    // 0x1816a53a8: mov r8, qword ptr [rbp - 0x28]
    r8 = v3041;

    // 0x1816a53ac: mov r9, r8
    r9 = v4786;

    // 0x1816a53af: xor r9, rdi
    r9 = t17;

    // 0x1816a53b2: imul r9, rdi
    r9 = t18;

    // 0x1816a53b6: mov rcx, r9
    rcx = v4797;

    // 0x1816a53b9: shr rcx, 0x3c
    rcx = t19;

    // 0x1816a53bd: mov rsi, r9
    rsi = v4797;

    // 0x1816a53c0: shr rsi, 0x20
    rsi = t20;

    // 0x1816a53c4: shr rsi, cl
    rsi = t21;

    // 0x1816a53c7: xor rsi, r9
    rsi = t22;

    // 0x1816a53d4: mov rbx, r8
    rbx = v4786;

    // 0x1816a53d7: xor rbx, r11
    rbx = t23;

    // 0x1816a53da: imul rbx, r11
    rbx = t24;

    // 0x1816a53de: mov rcx, rbx
    rcx = v4844;

    // 0x1816a53e1: shr rcx, 0x3c
    rcx = t25;

    // 0x1816a53e5: mov r9, rbx
    r9 = v4844;

    // 0x1816a53e8: shr r9, 0x20
    r9 = t26;

    // 0x1816a53ec: shr r9, cl
    r9 = t27;

    // 0x1816a53ef: imul rsi, rdi
    rsi = t28;

    // 0x1816a53f3: xor r9, rbx
    r9 = t29;

    // 0x1816a53f6: imul r9, r11
    r9 = t30;

    // 0x1816a53fa: xor r9, rsi
    r9 = t31;

    // 0x1816a5407: mov r11, r8
    r11 = v4786;

    // 0x1816a540a: xor r11, rdi
    r11 = t32;

    // 0x1816a540d: imul r11, rdi
    r11 = t33;

    // 0x1816a5411: mov rcx, r11
    rcx = v4906;

    // 0x1816a5414: shr rcx, 0x3c
    rcx = t34;

    // 0x1816a5418: mov rbx, r11
    rbx = v4906;

    // 0x1816a541b: shr rbx, 0x20
    rbx = t35;

    // 0x1816a541f: shr rbx, cl
    rbx = t36;

    // 0x1816a542c: xor rax, r9
    rax = t37;

    // 0x1816a5433: xor rbx, r11
    rbx = t38;

    // 0x1816a5436: imul rbx, rdi
    rbx = t39;

    // 0x1816a543a: xor rbx, rsi
    rbx = t40;

    // 0x1816a5447: xor rcx, rbx
    rcx = t41;

    // 0x1816a544a: mov r14, rcx
    r14 = v4975;

    // 0x1816a545b: mov rbx, r8
    rbx = v4786;

    // 0x1816a545e: mov r9, r8
    r9 = v4786;

    // 0x1816a5461: xor r9, rdi
    r9 = t42;

    // 0x1816a5464: imul r9, rdi
    r9 = t43;

    // 0x1816a5468: mov rcx, r9
    rcx = v5008;

    // 0x1816a546b: shr rcx, 0x3c
    rcx = t44;

    // 0x1816a546f: mov r11, r9
    r11 = v5008;

    // 0x1816a5472: shr r11, 0x20
    r11 = t45;

    // 0x1816a5476: shr r11, cl
    r11 = t46;

    // 0x1816a5479: xor r11, r9
    r11 = t47;

    // 0x1816a547c: imul r11, rdi
    r11 = t48;

    // 0x1816a5480: xor r11, rsi
    r11 = t49;

    // 0x1816a548d: xor rcx, r11
    rcx = t50;

    // 0x1816a5490: mov r8, rcx
    r8 = v5057;

    // 0x1816a549e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2908;

    // 0x1816a54b5: sub rdi, r10
    rdi = v5103;

    // 0x1816a54bc: mov rcx, r14
    rcx = v4982;

    // 0x1816a54bf: or rcx, rax
    rcx = t51;

    // 0x1816a54c2: or rcx, r8
    rcx = t52;

    // 0x1816a54ca: sete cl
    rcx = t53;

    // 0x1816a54cf: mov r8, rcx
    r8 = v5137;

    // 0x1816a54e3: mov r11, rbx
    r11 = v4997;

    // 0x1816a54e6: xor r11, rdx
    r11 = t54;

    // 0x1816a54e9: imul r11, rdx
    r11 = t55;

    // 0x1816a54ed: mov rcx, r11
    rcx = v5168;

    // 0x1816a54f0: shr rcx, 0x3c
    rcx = t56;

    // 0x1816a54f4: mov rbx, r11
    rbx = v5168;

    // 0x1816a54f7: shr rbx, 0x20
    rbx = t57;

    // 0x1816a54fb: shr rbx, cl
    rbx = t58;

    // 0x1816a54fe: xor rbx, r11
    rbx = t59;

    // 0x1816a5501: imul rbx, rdx
    rbx = t60;

    // 0x1816a5505: xor rbx, rsi
    rbx = t61;

    // 0x1816a5508: add rdi, r10
    rdi = v5077;

    // 0x1816a550b: sub rbx, rdi
    rbx = v5208;

    // 0x1816a5518: add r9, rbx
    r9 = t62;

    // 0x1816a5529: mov r11, r15
    r11 = v4402;

    // 0x1816a552c: xor r11, rax
    r11 = v5245;

    // 0x1816a5533: mov rcx, r11
    rcx = v5256;

    // 0x1816a553a: mov rsi, r11
    rsi = v5256;

    // 0x1816a5544: add r9, rdi
    r9 = v5215;

    // 0x1816a5558: mov r11, r15
    r11 = v4402;

    // 0x1816a555b: xor r11, rdi
    r11 = v5304;

    // 0x1816a5562: mov rcx, r11
    rcx = v5315;

    // 0x1816a5569: mov rax, r11
    rax = v5315;

    // 0x1816a5594: mov r11, r15
    r11 = v4402;

    // 0x1816a5597: xor r11, rsi
    r11 = v5371;

    // 0x1816a559e: mov rcx, r11
    rcx = v5382;

    // 0x1816a55a5: mov rbx, r11
    rbx = v5382;

    // 0x1816a55d2: mov r14, r12
    r14 = v2820;

    // 0x1816a55d9: mov r12, qword ptr [rbp - 0x18]
    r12 = v2878;

    // 0x1816a55ea: sub rsi, r9
    rsi = v5475;

    // 0x1816a560d: mov r12, r15
    r12 = v4402;

    // 0x1816a5610: xor r12, r11
    r12 = v5518;

    // 0x1816a5617: mov rcx, r12
    rcx = v5529;

    // 0x1816a561e: mov r13, r12
    r13 = v5529;

    // 0x1816a5646: mov r13, r8
    r13 = v5593;

    // 0x1816a5653: xor r15, r11
    r15 = v5597;

    // 0x1816a565a: mov rcx, r15
    rcx = v5606;

    // 0x1816a5661: mov r8, r15
    r8 = v5606;

    // 0x1816a5672: mov rdx, r13
    rdx = v5637;

    // 0x1816a568a: mov r11, r8
    r11 = v5668;

    // 0x1816a568d: sub r11, r9
    r11 = v5686;

    // 0x1816a5690: sub r11, rsi
    r11 = v5688;

    // 0x1816a569d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4221;

    // 0x1816a56a4: mov r13, r10
    r13 = v5706;

    // 0x1816a56ae: mov rcx, r13
    rcx = v5717;

    // 0x1816a56b5: mov rax, r13
    rax = v5717;

    // 0x1816a56dd: mov r13, r10
    r13 = v5706;

    // 0x1816a56e7: mov rcx, r13
    rcx = v5778;

    // 0x1816a56ee: mov r12, r13
    r12 = v5778;

    // 0x1816a5719: mov r8, r10
    r8 = v5706;

    // 0x1816a5723: mov rcx, r8
    rcx = v5845;

    // 0x1816a572a: mov r12, r8
    r12 = v5845;

    // 0x1816a5752: mov r14, qword ptr [rbp - 0x50]
    r14 = v4125;

    // 0x1816a575d: add r11, r9
    r11 = v5285;

    // 0x1816a576a: sub r12, r11
    r12 = v5926;

    // 0x1816a578d: mov r15, r10
    r15 = v5706;

    // 0x1816a5790: mov rdx, r10
    rdx = v5706;

    // 0x1816a579a: mov rcx, r15
    rcx = v5975;

    // 0x1816a57a1: mov r10, r15
    r10 = v5975;

    // 0x1816a57cc: mov r14, r8
    r14 = v6046;

    // 0x1816a57e0: mov rcx, rdx
    rcx = v6059;

    // 0x1816a57e7: mov r15, rdx
    r15 = v6059;

    // 0x1816a5802: sub r15, r9
    r15 = v6108;

    // 0x1816a5805: sub r15, rsi
    r15 = v6115;

    // 0x1816a5808: sub r15, rdi
    r15 = v6123;

    // 0x1816a580b: sub r15, r12
    r15 = v6131;

    // 0x1816a581b: add r11, qword ptr [rbp - 0xe0]
    r11 = v2805;

    // 0x1816a5822: add r11, r12
    r11 = v6157;

    // 0x1816a583d: add rcx, rax
    rcx = v6175;

    // 0x1816a5847: mov r8, qword ptr [rbp - 0x70]
    r8 = v5057;

    // 0x1816a584b: or r8, qword ptr [rbp - 0x80]
    r8 = t63;

    // 0x1816a584f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3000;

    // 0x1816a5856: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3054;

    // 0x1816a585a: sub rdi, rdx
    rdi = t64;

    // 0x1816a585d: mov rax, r14
    rax = v6090;

    // 0x1816a5860: or rax, rbx
    rax = v5936;

    // 0x1816a5867: mov rcx, rax
    rcx = v6240;

    // 0x1816a586a: or rcx, qword ptr [rbp - 0x18]
    rcx = v5637;

    // 0x1816a586e: mov rax, rcx
    rax = v6260;

    // 0x1816a5871: mov r15, rcx
    r15 = v6260;

    // 0x1816a587b: mov r10, qword ptr [rbp - 0x10]
    r10 = v5485;

    // 0x1816a587f: or rax, r10
    rax = v6282;

    // 0x1816a5882: mov rsi, rax
    rsi = v6284;

    // 0x1816a589e: or r8, qword ptr [rbp - 0x78]
    r8 = t65;

    // 0x1816a58a2: setne cl
    rcx = t66;

    // 0x1816a58a5: or cl, bl
    rcx = t67;

    // 0x1816a58a7: and cl, al
    rcx = t68;

    // 0x1816a58a9: movzx eax, cl
    rax = t69;

    // 0x1816a58b3: or rsi, rax
    rsi = v6360;

    // 0x1816a58ba: imul rdi, rsi
    rdi = t70;

    // 0x1816a58be: add rdi, rdx
    rdi = t71;

    // 0x1816a58c5: mov rax, qword ptr [rbp - 0xc8]
    rax = v5137;

    // 0x1816a58cc: or rax, qword ptr [rbp - 0xd0]
    rax = v5085;

    // 0x1816a58dc: mov r14, qword ptr [rbp - 0x28]
    r14 = v3041;

    // 0x1816a58e0: mov eax, r14d
    rax = t72;

    // 0x1816a58e3: and eax, ecx
    rax = t73;

    // 0x1816a58e5: add eax, eax
    rax = t74;

    // 0x1816a58e7: lea ebx, [r14 + rcx]
    rbx = t75;

    // 0x1816a58f0: and ebx, edx
    rbx = t76;

    // 0x1816a58f2: neg eax
    rax = t77;

    // 0x1816a58f4: lea esi, [r14 + rax]
    rsi = t78;

    // 0x1816a58f8: add esi, 0x18abba7
    rsi = t79;

    // 0x1816a58fe: and esi, edx
    rsi = t80;

    // 0x1816a5900: mov rdx, r14
    rdx = v6436;

    // 0x1816a5903: shr rdx, 0x1a
    rdx = t81;

    // 0x1816a5907: mov rax, r14
    rax = v6436;

    // 0x1816a590a: shr rax, 0x19
    rax = t82;

    // 0x1816a590e: and eax, 0x13805ce
    rax = t83;

    // 0x1816a5917: setb dil
    rdi = t84;

    // 0x1816a591f: seta cl
    rcx = t85;

    // 0x1816a5922: add edx, edi
    rdx = t86;

    // 0x1816a592a: lea r8d, [rdx + r11]
    r8 = t87;

    // 0x1816a592e: mov ebx, r8d
    rbx = t87;

    // 0x1816a5931: sub r8d, eax
    r8 = t88;

    // 0x1816a5934: sub r8d, ecx
    r8 = t89;

    // 0x1816a5937: mov r13d, r8d
    r13 = t89;

    // 0x1816a593a: shl r8, 0x1a
    r8 = t90;

    // 0x1816a593e: or rsi, r8
    rsi = t91;

    // 0x1816a5947: and ebx, r8d
    rbx = t92;

    // 0x1816a594a: and r13d, r8d
    r13 = t93;

    // 0x1816a594d: mov r9, r14
    r9 = v6436;

    // 0x1816a5950: shr r9, 0x34
    r9 = t94;

    // 0x1816a5954: mov r12, r14
    r12 = v6436;

    // 0x1816a5957: shr r12, 0x33
    r12 = t95;

    // 0x1816a595b: and r12d, 0x169
    r12 = t96;

    // 0x1816a5968: setb r8b
    r8 = t97;

    // 0x1816a5975: sete r11b
    r11 = t98;

    // 0x1816a5979: and r11d, edi
    r11 = t99;

    // 0x1816a597c: or r11d, r8d
    r11 = t100;

    // 0x1816a5984: seta dl
    rdx = t101;

    // 0x1816a5987: or eax, ecx
    rax = t102;

    // 0x1816a5989: neg eax
    rax = t103;

    // 0x1816a5992: sete dil
    rdi = t104;

    // 0x1816a5996: and edi, ecx
    rdi = t105;

    // 0x1816a5998: or edi, edx
    rdi = t106;

    // 0x1816a599a: add edi, r12d
    rdi = t107;

    // 0x1816a599d: add r11d, r9d
    r11 = t108;

    // 0x1816a59a0: sub r11d, edi
    r11 = t109;

    // 0x1816a59a3: add r11d, 0xb4
    r11 = t110;

    // 0x1816a59aa: shl r11, 0x34
    r11 = t111;

    // 0x1816a59b8: and rsi, rax
    rsi = t112;

    // 0x1816a59bb: or rsi, r11
    rsi = t113;

    // 0x1816a59d3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x1816a59d7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3015;

    // 0x1816a59db: sub rcx, rdx
    rcx = t114;

    // 0x1816a59de: add rcx, rax
    rcx = t115;

    // 0x1816a59e1: mov rax, rsi
    rax = v6821;

    // 0x1816a59e4: sub rax, rdx
    rax = t116;

    // 0x1816a59e7: mov r13, qword ptr [rbp - 0x38]
    r13 = v6416;

    // 0x1816a59ef: sub rcx, rax
    rcx = v6860;

    // 0x1816a59fc: add rdi, rcx
    rdi = t117;

    // 0x1816a5a03: add rdi, rax
    rdi = v6880;

    // 0x1816a5a06: add rdx, rdi
    rdx = v6850;

    // 0x1816a5a10: add rdi, rdx
    rdi = v6914;

    // 0x1816a5a17: mov r9, r14
    r9 = v6436;

    // 0x1816a5a1a: mov r12, qword ptr [rbp - 0x48]
    r12 = v4064;

    // 0x1816a5a1e: sub r9, r12
    r9 = v6953;

    // 0x1816a5a2d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4221;

    // 0x1816a5a3e: mov rcx, r14
    rcx = v6980;

    // 0x1816a5a7e: mov r11, r14
    r11 = v6980;

    // 0x1816a5ad7: sub rdx, rbx
    rdx = v7223;

    // 0x1816a5ae7: mov r15, qword ptr [rbp - 0x90]
    r15 = v3080;

    // 0x1816a5aee: mov rax, r15
    rax = v7265;

    // 0x1816a5af1: and rax, rdi
    rax = t118;

    // 0x1816a5af4: add rax, rax
    rax = t119;

    // 0x1816a5af7: lea rcx, [r15 + rdi]
    rcx = t120;

    // 0x1816a5afb: mov r11, rcx
    r11 = v7284;

    // 0x1816a5afe: sub rcx, rax
    rcx = t121;

    // 0x1816a5b0b: and r11, rax
    r11 = t122;

    // 0x1816a5b0e: and rcx, rax
    rcx = t123;

    // 0x1816a5b15: mov r12, r13
    r12 = v6878;

    // 0x1816a5b18: mov rax, r15
    rax = v7265;

    // 0x1816a5b1b: shr rax, 0x28
    rax = t124;

    // 0x1816a5b1f: mov r8, r15
    r8 = v7265;

    // 0x1816a5b22: shr r8, 0x27
    r8 = t125;

    // 0x1816a5b26: and r8d, 0x6bbe54
    r8 = t126;

    // 0x1816a5b33: seta r10b
    r10 = t127;

    // 0x1816a5b37: or r10d, r8d
    r10 = t128;

    // 0x1816a5b3d: adc eax, 0
    rax = t129;

    // 0x1816a5b4a: mov r8, qword ptr [rbp - 0x120]
    r8 = v4381;

    // 0x1816a5b51: mov r11b, byte ptr [rbp - 1]
    r11 = t130;

    // 0x1816a5b59: sub eax, r10d
    rax = t131;

    // 0x1816a5b5c: add eax, 0xffb5df2a
    rax = t132;

    // 0x1816a5b61: shl rax, 0x28
    rax = t133;

    // 0x1816a5b65: or rax, rcx
    rax = t134;

    // 0x1816a5b68: add r9, rdx
    r9 = v7312;

    // 0x1816a5b6b: mov r13, qword ptr [rbp - 0x20]
    r13 = v6957;

    // 0x1816a5b6f: sub r13, r9
    r13 = v7436;

    // 0x1816a5b72: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2848;

    // 0x1816a5b79: or rcx, qword ptr [rbp - 0xf8]
    rcx = v7446;

    // 0x1816a5b80: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3119;

    // 0x1816a5b87: sub rdi, rax
    rdi = t135;

    // 0x1816a5b8a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5637;

    // 0x1816a5b8e: or rcx, rsi
    rcx = v7448;

    // 0x1816a5b91: or rcx, qword ptr [rbp - 0x50]
    rcx = v7467;

    // 0x1816a5b95: imul rcx, rdi
    rcx = v7457;

    // 0x1816a5b99: add rcx, rax
    rcx = t136;

    // 0x1816a5ba3: sub rax, rbx
    rax = v7421;

    // 0x1816a5ba6: mov rdi, r14
    rdi = v6980;

    // 0x1816a5ba9: sub rdi, rbx
    rdi = v7512;

    // 0x1816a5bb0: sub rax, rdx
    rax = v7504;

    // 0x1816a5bb3: sub rdi, rdx
    rdi = v7514;

    // 0x1816a5bb6: mov r9, qword ptr [rbp - 0x10]
    r9 = v5485;

    // 0x1816a5bbe: add rcx, rax
    rcx = v7542;

    // 0x1816a5bc1: sub r13, rax
    r13 = v7438;

    // 0x1816a5bc4: sub rdi, rax
    rdi = v7532;

    // 0x1816a5bc7: mov rax, r13
    rax = v7554;

    // 0x1816a5bce: add rcx, rax
    rcx = v7572;

    // 0x1816a5bd1: sub rdi, rax
    rdi = v7562;

    // 0x1816a5bd4: sub r13, rax
    r13 = v7554;

    // 0x1816a5bd7: mov r14, qword ptr [rbp - 0x100]
    r14 = v5936;

    // 0x1816a5be2: add rcx, rdi
    rcx = v7602;

    // 0x1816a5be5: sub r13, rdi
    r13 = v7592;

    // 0x1816a5be8: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6090;

    // 0x1816a5bf3: add r13, rcx
    r13 = v7606;

    // 0x1816a5c04: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x1816a5c0b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3054;

    // 0x1816a5c0f: sub rax, rdi
    rax = t137;

    // 0x1816a5c1c: add rdx, rax
    rdx = t138;

    // 0x1816a5c39: mov r10, r12
    r10 = v7316;

    // 0x1816a5c40: add rdi, rdx
    rdi = v7658;

    // 0x1816a5c43: mov r8, qword ptr [rbp - 0x98]
    r8 = v3145;

    // 0x1816a5c4a: sub r8, rdi
    r8 = t139;

    // 0x1816a5c51: mov r12, r9
    r12 = v7540;

    // 0x1816a5c54: add rdx, r8
    rdx = v7721;

    // 0x1816a5c57: xor rcx, r15
    rcx = t140;

    // 0x1816a5c5a: mov rax, rcx
    rax = v7735;

    // 0x1816a5c5d: sub rax, rdi
    rax = t141;

    // 0x1816a5c60: sub rax, r8
    rax = v7744;

    // 0x1816a5c63: add r8, rdi
    r8 = v7703;

    // 0x1816a5c69: mov rdi, rsi
    rdi = v7465;

    // 0x1816a5c70: sub rax, rdi
    rax = v7752;

    // 0x1816a5c73: sub rdx, rdi
    rdx = v7768;

    // 0x1816a5c76: add r8, rdi
    r8 = v7760;

    // 0x1816a5c7d: sub rdx, rax
    rdx = v7790;

    // 0x1816a5c80: add r8, rax
    r8 = v7798;

    // 0x1816a5c87: add r8, rdx
    r8 = v7818;

    // 0x1816a5c91: mov rax, rsi
    rax = v7465;

    // 0x1816a5c94: or rax, r9
    rax = v7540;

    // 0x1816a5c97: or rax, qword ptr [rbp - 0x110]
    rax = v6360;

    // 0x1816a5c9e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3067;

    // 0x1816a5ca5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6821;

    // 0x1816a5cac: sub rdi, rsi
    rdi = t142;

    // 0x1816a5caf: mov rdx, rax
    rdx = v7858;

    // 0x1816a5cb2: imul rdx, rdi
    rdx = t143;

    // 0x1816a5cb6: sub rcx, rsi
    rcx = t144;

    // 0x1816a5cb9: add rsi, rdx
    rsi = t145;

    // 0x1816a5cbc: sub rcx, rdx
    rcx = t146;

    // 0x1816a5cbf: sub rdi, rdx
    rdi = t147;

    // 0x1816a5cc6: mov r9, r14
    r9 = v7600;

    // 0x1816a5cc9: add rsi, rcx
    rsi = v7891;

    // 0x1816a5ccc: sub rdi, rcx
    rdi = v7907;

    // 0x1816a5cd3: add rdi, rsi
    rdi = v7921;

    // 0x1816a5cdd: mov rcx, r15
    rcx = v7265;

    // 0x1816a5ce0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3041;

    // 0x1816a5ce4: sub rcx, rdx
    rcx = t148;

    // 0x1816a5ce7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6373;

    // 0x1816a5ceb: imul rcx, rdi
    rcx = t149;

    // 0x1816a5cef: add rcx, rdx
    rcx = t150;

    // 0x1816a5d06: mov r14, qword ptr [rbp - 0x58]
    r14 = v2818;

    // 0x1816a5d0a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3093;

    // 0x1816a5d11: sub r14, rsi
    r14 = t151;

    // 0x1816a5d14: add r14, rcx
    r14 = t152;

    // 0x1816a5d17: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3106;

    // 0x1816a5d1b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4064;

    // 0x1816a5d1f: sub rcx, rdx
    rcx = v8026;

    // 0x1816a5d22: imul rcx, rdi
    rcx = t153;

    // 0x1816a5d26: add rcx, rdx
    rcx = v8038;

    // 0x1816a5d2d: mov rcx, rdx
    rcx = v8028;

    // 0x1816a5d30: sub rcx, rsi
    rcx = t154;

    // 0x1816a5d37: sub r14, rcx
    r14 = v8018;

    // 0x1816a5d44: add r15, r14
    r15 = t155;

    // 0x1816a5d4b: add r15, rcx
    r15 = v8071;

    // 0x1816a5d4e: add rsi, r15
    rsi = v8008;

    // 0x1816a5d5c: add r15, rsi
    r15 = v8105;

    // 0x1816a5d6c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3132;

    // 0x1816a5d73: sub rdi, rcx
    rdi = t156;

    // 0x1816a5d80: add rdi, rdx
    rdi = t157;

    // 0x1816a5d83: imul rax, rdi
    rax = t158;

    // 0x1816a5d87: mov r8, qword ptr [rbp - 0x88]
    r8 = v3158;

    // 0x1816a5d91: sub rsi, rax
    rsi = t159;

    // 0x1816a5d94: sub rsi, rcx
    rsi = t160;

    // 0x1816a5d97: add rsi, rdx
    rsi = t161;

    // 0x1816a5d9e: sub rdi, rsi
    rdi = v8154;

    // 0x1816a5da1: sub rdi, rax
    rdi = t162;

    // 0x1816a5da8: add rax, rcx
    rax = t163;

    // 0x1816a5dab: add rax, rsi
    rax = v8218;

    // 0x1816a5db8: add rcx, rax
    rcx = t164;

    // 0x1816a5dbb: add rcx, rdi
    rcx = v8236;

    // 0x1816a5dc2: mov rdx, r8
    rdx = v8166;

    // 0x1816a5dd2: mov r9, r8
    r9 = v8166;

    // 0x1816a5ddd: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3000;

    // 0x1816a5de4: mov rax, r8
    rax = v8294;

    // 0x1816a5de7: shr rax, 0x1f
    rax = t165;

    // 0x1816a5def: mov rdi, r9
    rdi = v8283;

    // 0x1816a5e12: lea edx, [rcx + rax]
    rdx = t166;

    // 0x1816a5e17: mov ebx, edx
    rbx = t166;

    // 0x1816a5e19: sub edx, ecx
    rdx = t166;

    // 0x1816a5e1b: mov ecx, edx
    rcx = t166;

    // 0x1816a5e1d: shl rdx, 0x1f
    rdx = t167;

    // 0x1816a5e21: mov esi, r8d
    rsi = t168;

    // 0x1816a5e24: and esi, 0x7fffffff
    rsi = t169;

    // 0x1816a5e2a: or rsi, rdx
    rsi = t170;

    // 0x1816a5e32: mov rdx, rsi
    rdx = v8413;

    // 0x1816a5e35: and rdx, rax
    rdx = t171;

    // 0x1816a5e38: shr rsi, 0x17
    rsi = t172;

    // 0x1816a5e3c: and rsi, rax
    rsi = t173;

    // 0x1816a5e4d: and ebx, eax
    rbx = t174;

    // 0x1816a5e52: and ecx, eax
    rcx = t175;

    // 0x1816a5e57: imul r14, rsi, 0x18e353
    r14 = t176;

    // 0x1816a5e5e: mov r11, r14
    r11 = v8491;

    // 0x1816a5e61: shl r11, 0x17
    r11 = t177;

    // 0x1816a5e65: imul rdi, rdx, 0x18e353
    rdi = t178;

    // 0x1816a5e6c: add r11, rdi
    r11 = t179;

    // 0x1816a5e6f: imul rcx, rdx, 0x42dab0
    rcx = t180;

    // 0x1816a5e76: mov r10, rcx
    r10 = v8516;

    // 0x1816a5e79: shl r10, 0x17
    r10 = t181;

    // 0x1816a5e7d: add r10, r11
    r10 = t182;

    // 0x1816a5e8a: and r11, r8
    r11 = t183;

    // 0x1816a5e8d: and r8, r10
    r8 = t184;

    // 0x1816a5e96: mov ebx, r10d
    rbx = t185;

    // 0x1816a5e99: and ebx, r13d
    rbx = t186;

    // 0x1816a5e9c: add ebx, ebx
    rbx = t187;

    // 0x1816a5e9e: add r13d, r10d
    r13 = t188;

    // 0x1816a5ea1: neg ebx
    rbx = t189;

    // 0x1816a5ea3: add ebx, r10d
    rbx = t190;

    // 0x1816a5ea6: add ebx, 0x30460cb9
    rbx = t191;

    // 0x1816a5eac: mov r12d, r10d
    r12 = t192;

    // 0x1816a5eaf: and r12d, eax
    r12 = t193;

    // 0x1816a5eb2: and r13d, eax
    r13 = t194;

    // 0x1816a5eb5: mov r10, rbx
    r10 = v8603;

    // 0x1816a5eb8: and r10d, eax
    r10 = t195;

    // 0x1816a5ec4: seta bl
    rbx = t196;

    // 0x1816a5ec7: imul edx, edx, 0x7ea090
    rdx = t197;

    // 0x1816a5ecd: imul esi, esi, 0x42dab0
    rsi = t198;

    // 0x1816a5ed3: add esi, edx
    rsi = t199;

    // 0x1816a5ed5: shr rcx, 0x17
    rcx = t200;

    // 0x1816a5ed9: add ecx, esi
    rcx = t201;

    // 0x1816a5edb: mov rsi, r8
    rsi = v8546;

    // 0x1816a5ede: shr rsi, 0x1f
    rsi = t202;

    // 0x1816a5ee2: shr r14, 0x17
    r14 = t203;

    // 0x1816a5ee9: adc r14d, ecx
    r14 = t204;

    // 0x1816a5eec: mov edi, dword ptr [rbp - 0x40]
    rdi = t175;

    // 0x1816a5eef: mov ecx, edi
    rcx = t175;

    // 0x1816a5ef1: shr ecx, 0xf
    rcx = t205;

    // 0x1816a5ef4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3000;

    // 0x1816a5efb: shr r10, 0x3e
    r10 = t206;

    // 0x1816a5f09: mov eax, dword ptr [rbp - 0x48]
    rax = t174;

    // 0x1816a5f0f: adc r9b, r10b
    r9 = t207;

    // 0x1816a5f14: sbb r9b, dl
    r9 = t207;

    // 0x1816a5f17: movzx edx, r9b
    rdx = t208;

    // 0x1816a5f1b: shl edx, 0x10
    rdx = t209;

    // 0x1816a5f1e: or edx, ecx
    rdx = t210;

    // 0x1816a5f20: and edx, 0x3ffff
    rdx = t211;

    // 0x1816a5f26: imul edx, edx, 0x18e353
    rdx = t212;

    // 0x1816a5f2f: adc edx, r14d
    rdx = t213;

    // 0x1816a5f32: mov ecx, edx
    rcx = t213;

    // 0x1816a5f34: shl ecx, 0xf
    rcx = t214;

    // 0x1816a5f37: or esi, ecx
    rsi = t215;

    // 0x1816a5f39: shr r8, 0x1e
    r8 = t216;

    // 0x1816a5f3d: mov ecx, edx
    rcx = t213;

    // 0x1816a5f3f: shl ecx, 0x10
    rcx = t217;

    // 0x1816a5f42: or r8d, ecx
    r8 = t218;

    // 0x1816a5f45: mov ecx, esi
    rcx = t215;

    // 0x1816a5f4c: and ecx, eax
    rcx = t219;

    // 0x1816a5f4e: and r8d, 0x69d27138
    r8 = t220;

    // 0x1816a5f58: adc esi, 0x34e9389c
    rsi = t221;

    // 0x1816a5f5e: mov edi, esi
    rdi = t221;

    // 0x1816a5f60: sub edi, ebx
    rdi = t222;

    // 0x1816a5f62: sub edi, r8d
    rdi = t223;

    // 0x1816a5f65: mov r9d, edi
    r9 = t223;

    // 0x1816a5f68: shl rdi, 0x1f
    rdi = t224;

    // 0x1816a5f6c: mov r10, qword ptr [rbp - 0x58]
    r10 = v8633;

    // 0x1816a5f70: or r10, rdi
    r10 = t225;

    // 0x1816a5f73: and r9d, eax
    r9 = t226;

    // 0x1816a5f76: and esi, eax
    rsi = t227;

    // 0x1816a5f78: shr edx, 0x10
    rdx = t228;

    // 0x1816a5f7d: adc dl, 0
    rdx = t229;

    // 0x1816a5f83: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1816a5f8a: mov r11, qword ptr [rbp - 0x118]
    r11 = v6198;

    // 0x1816a5f95: mov rax, qword ptr [rbp - 0x78]
    rax = v6395;

    // 0x1816a5f9e: mov rax, qword ptr [rbp - 0x70]
    rax = v6934;

    // 0x1816a5fa7: mov rax, qword ptr [rbp - 0x20]
    rax = v7628;

    // 0x1816a5fb0: mov rax, qword ptr [rbp - 0x98]
    rax = v7830;

    // 0x1816a5fbf: mov rax, qword ptr [rbp - 0xa8]
    rax = v7941;

    // 0x1816a5fce: mov rax, qword ptr [rbp - 0x90]
    rax = v7978;

    // 0x1816a5fe5: mov rax, qword ptr [rbp - 0x60]
    rax = v8042;

    // 0x1816a5ff1: mov rax, qword ptr [rbp - 0xa0]
    rax = v7485;

    // 0x1816a6000: mov rax, qword ptr [rbp - 0x30]
    rax = v8244;

    // 0x1816a600c: seta cl
    rcx = t230;

    // 0x1816a600f: or r8d, ebx
    r8 = t231;

    // 0x1816a6012: neg r8d
    r8 = t232;

    // 0x1816a601c: sete al
    rax = t233;

    // 0x1816a601f: and bl, al
    rbx = t234;

    // 0x1816a6021: or bl, cl
    rbx = t235;

    // 0x1816a6023: sub dl, bl
    rdx = t236;

    // 0x1816a602f: and rax, r10
    rax = t237;

    // 0x1816a6032: movzx ecx, dl
    rcx = t238;

    // 0x1816a6035: shl rcx, 0x3e
    rcx = t239;

    // 0x1816a6039: or rax, rcx
    rax = t240;

    // 0x1816a603c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3158;

    // 0x1816a6043: sub rdx, rax
    rdx = t241;

    // 0x1816a6046: mov rcx, rdx
    rcx = v9245;

    // 0x1816a6049: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4764;

    // 0x1816a6054: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4284;

    // 0x1816a605b: sub rsi, rax
    rsi = t242;

    // 0x1816a605e: sub rsi, rcx
    rsi = v9263;

    // 0x1816a6066: add rax, rcx
    rax = v9236;

    // 0x1816a6069: sub rdx, rcx
    rdx = v9245;

    // 0x1816a606c: add rax, rsi
    rax = v9283;

    // 0x1816a606f: sub rdx, rsi
    rdx = v9291;

    // 0x1816a6077: add rdx, rax
    rdx = v9299;

    // 0x1816a60c8: add rcx, rdx
    rcx = v9379;

    // 0x1816a60d3: sub rdx, rcx
    rdx = v9375;

    // 0x1816a60e0: add rsi, rdx
    rsi = v9401;

    // 0x1816a60eb: sub rdx, rsi
    rdx = v9393;

    // 0x1816a60f8: add rdi, rdx
    rdi = v9423;

    // 0x1816a6100: sub rdx, rdi
    rdx = v9415;

    // 0x1816a610d: add r8, rdx
    r8 = v9445;

    // 0x1816a6115: sub rdx, r8
    rdx = v9437;

    // 0x1816a6122: add r9, rdx
    r9 = v9467;

    // 0x1816a612a: add rax, qword ptr [rbp - 0xd8]
    rax = v3028;

    // 0x1816a6131: add rax, rcx
    rax = v9481;

    // 0x1816a6134: add rax, rsi
    rax = v9489;

    // 0x1816a6137: add rax, rdi
    rax = v9497;

    // 0x1816a613a: add rax, r8
    rax = v9505;

    // 0x1816a613d: add rax, r9
    rax = v9513;

    // 0x1816a6157: pop rbp
    rbp = v2057;

    // 0x1803a4baa: mov rsp, r12
    rsp = v9023;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9038;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9051;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9064;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9077;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9090;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9103;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8125;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9127;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9140;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9153;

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
    rax = v9319;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a4bba: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee7f = t250;
    *(uint8_t*)0x7fff001fee7e = t251;
    *(uint8_t*)0x7fff001fee7d = t252;
    *(uint8_t*)0x7fff001fee7c = t253;
    *(uint8_t*)0x7fff001fee7b = t254;
    *(uint8_t*)0x7fff001fee7a = t255;
    *(uint8_t*)0x7fff001fee79 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001feebf = t264;
    *(uint8_t*)0x7fff001feebe = t265;
    *(uint8_t*)0x7fff001feebd = t266;
    *(uint8_t*)0x7fff001feebc = t267;
    *(uint8_t*)0x7fff001feebb = t268;
    *(uint8_t*)0x7fff001feeba = t269;
    *(uint8_t*)0x7fff001feeb9 = t270;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t271;
    *(uint8_t*)0x7fff001feec6 = t272;
    *(uint8_t*)0x7fff001feec5 = t273;
    *(uint8_t*)0x7fff001feec4 = t274;
    *(uint8_t*)0x7fff001feec3 = t275;
    *(uint8_t*)0x7fff001feec2 = t276;
    *(uint8_t*)0x7fff001feec1 = t277;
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
    *(uint8_t*)0x7fff001feee7 = t278;
    *(uint8_t*)0x7fff001feee6 = t279;
    *(uint8_t*)0x7fff001feee5 = t280;
    *(uint8_t*)0x7fff001feee4 = t281;
    *(uint8_t*)0x7fff001feee3 = t282;
    *(uint8_t*)0x7fff001feee2 = t283;
    *(uint8_t*)0x7fff001feee1 = t284;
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
    *(uint8_t*)0x7fff001feeff = t285;
    *(uint8_t*)0x7fff001feefe = t286;
    *(uint8_t*)0x7fff001feefd = t287;
    *(uint8_t*)0x7fff001feefc = t288;
    *(uint8_t*)0x7fff001feefb = t289;
    *(uint8_t*)0x7fff001feefa = t290;
    *(uint8_t*)0x7fff001feef9 = t291;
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
    *(uint8_t*)0x7fff001fef0f = t292;
    *(uint8_t*)0x7fff001fef0e = t293;
    *(uint8_t*)0x7fff001fef0d = t294;
    *(uint8_t*)0x7fff001fef0c = t295;
    *(uint8_t*)0x7fff001fef0b = t296;
    *(uint8_t*)0x7fff001fef0a = t297;
    *(uint8_t*)0x7fff001fef09 = t298;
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
    *(uint8_t*)0x7fff001fef37 = t299;
    *(uint8_t*)0x7fff001fef36 = t300;
    *(uint8_t*)0x7fff001fef35 = t301;
    *(uint8_t*)0x7fff001fef34 = t302;
    *(uint8_t*)0x7fff001fef33 = t303;
    *(uint8_t*)0x7fff001fef32 = t304;
    *(uint8_t*)0x7fff001fef31 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef7f = t313;
    *(uint8_t*)0x7fff001fef7e = t314;
    *(uint8_t*)0x7fff001fef7d = t315;
    *(uint8_t*)0x7fff001fef7c = t316;
    *(uint8_t*)0x7fff001fef7b = t317;
    *(uint8_t*)0x7fff001fef7a = t318;
    *(uint8_t*)0x7fff001fef79 = t319;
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
    *(uint8_t*)0x7fff001fefbf = t320;
    *(uint8_t*)0x7fff001fefbe = t321;
    *(uint8_t*)0x7fff001fefbd = t322;
    *(uint8_t*)0x7fff001fefbc = t323;
    *(uint8_t*)0x7fff001fefbb = t324;
    *(uint8_t*)0x7fff001fefba = t325;
    *(uint8_t*)0x7fff001fefb9 = t326;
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

    // 0x1803a695c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e8ea0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e8eb1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816a4ccd: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816a4cdb: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1816a4ce6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x6;
    *(uint8_t*)0x7fff001fed55 = 0x52;
    *(uint8_t*)0x7fff001fed54 = 0xbe;
    *(uint8_t*)0x7fff001fed53 = 0xf0;
    *(uint8_t*)0x7fff001fed52 = 0x5f;
    *(uint8_t*)0x7fff001fed51 = 0xb9;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1816a4d16: cmp r12, rax
    *(bytes<0>*)<sym> = 0x79b86636428ef831;

    // 0x1816a4d1d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2848;

    // 0x1816a4d30: cmp r12, rax
    *(bytes<0>*)<sym> = 0x79b86636428ef832;

    // 0x1816a4d37: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2878;

    // 0x1816a4d48: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2bfa633fa3d0652;

    // 0x1816a4d4f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x1816a4d5d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2bfa633fa3d0651;

    // 0x1816a4d9e: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v3000;

    // 0x1816a4db1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t334;
    *(uint8_t*)0x7fff001fee16 = t335;
    *(uint8_t*)0x7fff001fee15 = t336;
    *(uint8_t*)0x7fff001fee14 = t337;
    *(uint8_t*)0x7fff001fee13 = t338;
    *(uint8_t*)0x7fff001fee12 = t339;
    *(uint8_t*)0x7fff001fee11 = t340;
    *(uint64_t*)0x7fff001fee10 = v3015;

    // 0x1816a4db9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3028;

    // 0x1816a4dc4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t341;
    *(uint8_t*)0x7fff001fee0e = t342;
    *(uint8_t*)0x7fff001fee0d = t343;
    *(uint8_t*)0x7fff001fee0c = t344;
    *(uint8_t*)0x7fff001fee0b = t345;
    *(uint8_t*)0x7fff001fee0a = t346;
    *(uint8_t*)0x7fff001fee09 = t347;
    *(uint64_t*)0x7fff001fee08 = v3041;

    // 0x1816a4dcf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v3054;

    // 0x1816a4dda: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t355;
    *(uint8_t*)0x7fff001fed8e = t356;
    *(uint8_t*)0x7fff001fed8d = t357;
    *(uint8_t*)0x7fff001fed8c = t358;
    *(uint8_t*)0x7fff001fed8b = t359;
    *(uint8_t*)0x7fff001fed8a = t360;
    *(uint8_t*)0x7fff001fed89 = t361;
    *(uint64_t*)0x7fff001fed88 = v3067;

    // 0x1816a4de8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t362;
    *(uint8_t*)0x7fff001feda6 = t363;
    *(uint8_t*)0x7fff001feda5 = t364;
    *(uint8_t*)0x7fff001feda4 = t365;
    *(uint8_t*)0x7fff001feda3 = t366;
    *(uint8_t*)0x7fff001feda2 = t367;
    *(uint8_t*)0x7fff001feda1 = t368;
    *(uint64_t*)0x7fff001feda0 = v3080;

    // 0x1816a4df6: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t369;
    *(uint8_t*)0x7fff001fece6 = t370;
    *(uint8_t*)0x7fff001fece5 = t371;
    *(uint8_t*)0x7fff001fece4 = t372;
    *(uint8_t*)0x7fff001fece3 = t373;
    *(uint8_t*)0x7fff001fece2 = t374;
    *(uint8_t*)0x7fff001fece1 = t375;
    *(uint64_t*)0x7fff001fece0 = v3093;

    // 0x1816a4e04: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t376;
    *(uint8_t*)0x7fff001fedd6 = t377;
    *(uint8_t*)0x7fff001fedd5 = t378;
    *(uint8_t*)0x7fff001fedd4 = t379;
    *(uint8_t*)0x7fff001fedd3 = t380;
    *(uint8_t*)0x7fff001fedd2 = t381;
    *(uint8_t*)0x7fff001fedd1 = t382;
    *(uint64_t*)0x7fff001fedd0 = v3106;

    // 0x1816a4e0f: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3119;

    // 0x1816a4e1d: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t383;
    *(uint8_t*)0x7fff001fecf6 = t384;
    *(uint8_t*)0x7fff001fecf5 = t385;
    *(uint8_t*)0x7fff001fecf4 = t386;
    *(uint8_t*)0x7fff001fecf3 = t387;
    *(uint8_t*)0x7fff001fecf2 = t388;
    *(uint8_t*)0x7fff001fecf1 = t389;
    *(uint64_t*)0x7fff001fecf0 = v3132;

    // 0x1816a4e2b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t390;
    *(uint8_t*)0x7fff001fed9e = t391;
    *(uint8_t*)0x7fff001fed9d = t392;
    *(uint8_t*)0x7fff001fed9c = t393;
    *(uint8_t*)0x7fff001fed9b = t394;
    *(uint8_t*)0x7fff001fed9a = t395;
    *(uint8_t*)0x7fff001fed99 = t396;
    *(uint64_t*)0x7fff001fed98 = v3145;

    // 0x1816a4e39: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3158;

    // 0x1816a4e51: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fecd7 = t355;
    *(uint8_t*)0x7fff001fecd6 = t356;
    *(uint8_t*)0x7fff001fecd5 = t357;
    *(uint8_t*)0x7fff001fecd4 = t358;
    *(uint8_t*)0x7fff001fecd3 = t359;
    *(uint8_t*)0x7fff001fecd2 = t360;
    *(uint8_t*)0x7fff001fecd1 = t361;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x1816a4e89: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t362;
    *(uint8_t*)0x7fff001fecd6 = t363;
    *(uint8_t*)0x7fff001fecd5 = t364;
    *(uint8_t*)0x7fff001fecd4 = t365;
    *(uint8_t*)0x7fff001fecd3 = t366;
    *(uint8_t*)0x7fff001fecd2 = t367;
    *(uint8_t*)0x7fff001fecd1 = t368;
    *(uint64_t*)0x7fff001fecd0 = v3080;

    // 0x1816a4ec1: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecd7 = t390;
    *(uint8_t*)0x7fff001fecd6 = t391;
    *(uint8_t*)0x7fff001fecd5 = t392;
    *(uint8_t*)0x7fff001fecd4 = t393;
    *(uint8_t*)0x7fff001fecd3 = t394;
    *(uint8_t*)0x7fff001fecd2 = t395;
    *(uint8_t*)0x7fff001fecd1 = t396;
    *(uint64_t*)0x7fff001fecd0 = v3145;

    // 0x1816a4ef9: mov qword ptr [r8 + rdi], r13
    *(uint64_t*)0x7fff001fecd0 = v3119;

    // 0x1816a4f31: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fecd7 = t383;
    *(uint8_t*)0x7fff001fecd6 = t384;
    *(uint8_t*)0x7fff001fecd5 = t385;
    *(uint8_t*)0x7fff001fecd4 = t386;
    *(uint8_t*)0x7fff001fecd3 = t387;
    *(uint8_t*)0x7fff001fecd2 = t388;
    *(uint8_t*)0x7fff001fecd1 = t389;
    *(uint64_t*)0x7fff001fecd0 = v3132;

    // 0x1816a4f69: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = t327;
    *(uint8_t*)0x7fff001fecd6 = t328;
    *(uint8_t*)0x7fff001fecd5 = t329;
    *(uint8_t*)0x7fff001fecd4 = t330;
    *(uint8_t*)0x7fff001fecd3 = t331;
    *(uint8_t*)0x7fff001fecd2 = t332;
    *(uint8_t*)0x7fff001fecd1 = t333;
    *(uint64_t*)0x7fff001fecd0 = v3000;

    // 0x1816a4fa1: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fecd7 = t397;
    *(uint8_t*)0x7fff001fecd6 = t398;
    *(uint8_t*)0x7fff001fecd5 = t399;
    *(uint8_t*)0x7fff001fecd4 = t400;
    *(uint8_t*)0x7fff001fecd3 = t401;
    *(uint8_t*)0x7fff001fecd2 = t402;
    *(uint8_t*)0x7fff001fecd1 = t403;
    *(uint64_t*)0x7fff001fecd0 = v3171;

    // 0x1816a4fdd: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecd7 = t404;
    *(uint8_t*)0x7fff001fecd6 = t405;
    *(uint8_t*)0x7fff001fecd5 = t406;
    *(uint8_t*)0x7fff001fecd4 = t407;
    *(uint8_t*)0x7fff001fecd3 = t408;
    *(uint8_t*)0x7fff001fecd2 = t409;
    *(uint8_t*)0x7fff001fecd1 = t410;
    *(uint64_t*)0x7fff001fecd0 = v3609;

    // 0x1816a5015: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1816a5067: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v3750;

    // 0x1816a50a9: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fecd0 = v3731;

    // 0x1816a50be: lea edi, [rax + 0xc]
    *(bytes<0>*)<sym> = t411;

    // 0x1816a50c6: and edi, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x1816a50d1: cmp edi, 0xc
    *(bytes<0>*)<sym> = t413;

    // 0x1816a50d7: add r8d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x1816a50ee: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t415;

    // 0x1816a50f9: and r10d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1816a50fc: add r10d, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x1816a514f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4064;

    // 0x1816a5180: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x68bf6c85997b0fc6;

    // 0x1816a5186: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4125;

    // 0x1816a51ce: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x12;
    *(uint8_t*)0x7fff001fed7e = 0xc6;
    *(uint8_t*)0x7fff001fed7d = 0x71;
    *(uint8_t*)0x7fff001fed7c = 0xf9;
    *(uint8_t*)0x7fff001fed7b = 0x8b;
    *(uint8_t*)0x7fff001fed7a = 0x62;
    *(uint8_t*)0x7fff001fed79 = 0x93;
    *(uint64_t*)0x7fff001fed78 = v4221;

    // 0x1816a5205: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x4;
    *(uint8_t*)0x7fff001fecec = 0xb1;
    *(uint8_t*)0x7fff001feceb = 0x9c;
    *(uint8_t*)0x7fff001fecea = 0x7e;
    *(uint8_t*)0x7fff001fece9 = 0x62;
    *(uint64_t*)0x7fff001fece8 = v4284;

    // 0x1816a520c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x1816a5220: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x4;
    *(uint8_t*)0x7fff001fecd4 = 0xb1;
    *(uint8_t*)0x7fff001fecd3 = 0x9c;
    *(uint8_t*)0x7fff001fecd2 = 0x7e;
    *(uint8_t*)0x7fff001fecd1 = 0x62;
    *(uint64_t*)0x7fff001fecd0 = v4284;

    // 0x1816a524b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x1a;
    *(uint8_t*)0x7fff001fed16 = 0x5a;
    *(uint8_t*)0x7fff001fed15 = 0xa8;
    *(uint8_t*)0x7fff001fed14 = 0x6;
    *(uint8_t*)0x7fff001fed13 = 0xb0;
    *(uint8_t*)0x7fff001fed12 = 0x7;
    *(uint8_t*)0x7fff001fed11 = 0x61;
    *(uint64_t*)0x7fff001fed10 = v4381;

    // 0x1816a5342: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x68;

    // 0x1816a5387: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x530a4026f74466dd;

    // 0x1816a5397: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4764;

    // 0x1816a542f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t418;
    *(uint8_t*)0x7fff001fedb6 = t419;
    *(uint8_t*)0x7fff001fedb5 = t420;
    *(uint8_t*)0x7fff001fedb4 = t421;
    *(uint8_t*)0x7fff001fedb3 = t422;
    *(uint8_t*)0x7fff001fedb2 = t423;
    *(uint8_t*)0x7fff001fedb1 = t424;
    *(uint64_t*)0x7fff001fedb0 = v4937;

    // 0x1816a544d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t425;
    *(uint8_t*)0x7fff001fedbe = t426;
    *(uint8_t*)0x7fff001fedbd = t427;
    *(uint8_t*)0x7fff001fedbc = t428;
    *(uint8_t*)0x7fff001fedbb = t429;
    *(uint8_t*)0x7fff001fedba = t430;
    *(uint8_t*)0x7fff001fedb9 = t431;
    *(uint64_t*)0x7fff001fedb8 = v4975;

    // 0x1816a5493: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v5057;

    // 0x1816a54a4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5085;

    // 0x1816a54d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5137;

    // 0x1816a55d5: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x45;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0x26;
    *(uint8_t*)0x7fff001fedf4 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1816a55f1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5485;

    // 0x1816a563f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x89eb703f5b754b05;

    // 0x1816a5675: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5637;

    // 0x1816a5683: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x58;
    *(uint8_t*)0x7fff001fed06 = 0x92;
    *(uint8_t*)0x7fff001fed05 = 0xd;
    *(uint8_t*)0x7fff001fed04 = 0xbf;
    *(uint8_t*)0x7fff001fed03 = 0xe0;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0x3;
    *(uint64_t*)0x7fff001fed00 = v5668;

    // 0x1816a5775: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5936;

    // 0x1816a57c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa0549d62299df3;

    // 0x1816a5832: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6090;

    // 0x1816a5840: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xe9;
    *(uint8_t*)0x7fff001fed1e = 0xe4;
    *(uint8_t*)0x7fff001fed1d = 0x7a;
    *(uint8_t*)0x7fff001fed1c = 0x4b;
    *(uint8_t*)0x7fff001fed1b = 0x49;
    *(uint8_t*)0x7fff001fed1a = 0x29;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v6198;

    // 0x1816a5863: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6240;

    // 0x1816a5874: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6260;

    // 0x1816a5885: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6284;

    // 0x1816a5892: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6308;

    // 0x1816a58a9: movzx eax, cl
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x1816a58ac: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t441;
    *(uint8_t*)0x7fff001fed26 = t442;
    *(uint8_t*)0x7fff001fed25 = t443;
    *(uint8_t*)0x7fff001fed24 = t444;
    *(uint8_t*)0x7fff001fed23 = t445;
    *(uint8_t*)0x7fff001fed22 = t446;
    *(uint8_t*)0x7fff001fed21 = t447;
    *(uint64_t*)0x7fff001fed20 = v6360;

    // 0x1816a58b6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t445;
    *(uint8_t*)0x7fff001fedca = t446;
    *(uint8_t*)0x7fff001fedc9 = t447;
    *(uint64_t*)0x7fff001fedc8 = v6373;

    // 0x1816a58c1: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v6395;

    // 0x1816a58d3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6416;

    // 0x1816a58e0: mov eax, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x1816a58e3: and eax, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1816a58e5: add eax, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1816a58e7: lea ebx, [r14 + rcx]
    *(bytes<0>*)<sym> = t462;

    // 0x1816a58f0: and ebx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1816a58f2: neg eax
    *(bytes<0>*)<sym> = t464;

    // 0x1816a58f4: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t465;

    // 0x1816a58f8: add esi, 0x18abba7
    *(bytes<0>*)<sym> = t466;

    // 0x1816a58fe: and esi, edx
    *(bytes<0>*)<sym> = t467;

    // 0x1816a590e: and eax, 0x13805ce
    *(bytes<0>*)<sym> = t468;

    // 0x1816a5915: cmp ebx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1816a591d: cmp esi, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x1816a5922: add edx, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1816a592a: lea r8d, [rdx + r11]
    *(bytes<0>*)<sym> = t472;

    // 0x1816a5931: sub r8d, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1816a5934: sub r8d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1816a5947: and ebx, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x1816a594a: and r13d, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x1816a595b: and r12d, 0x169
    *(bytes<0>*)<sym> = t477;

    // 0x1816a5965: cmp ebx, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x1816a596f: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t479;

    // 0x1816a5979: and r11d, edi
    *(bytes<0>*)<sym> = t480;

    // 0x1816a597c: or r11d, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1816a5981: cmp r13d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1816a5987: or eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1816a5989: neg eax
    *(bytes<0>*)<sym> = t484;

    // 0x1816a598d: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t485;

    // 0x1816a5996: and edi, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1816a5998: or edi, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1816a599a: add edi, r12d
    *(bytes<0>*)<sym> = t488;

    // 0x1816a599d: add r11d, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x1816a59a0: sub r11d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x1816a59a3: add r11d, 0xb4
    *(bytes<0>*)<sym> = t491;

    // 0x1816a59be: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t492;
    *(uint8_t*)0x7fff001fed4e = t493;
    *(uint8_t*)0x7fff001fed4d = t494;
    *(uint8_t*)0x7fff001fed4c = t495;
    *(uint8_t*)0x7fff001fed4b = t496;
    *(uint8_t*)0x7fff001fed4a = t497;
    *(uint8_t*)0x7fff001fed49 = t498;
    *(uint64_t*)0x7fff001fed48 = v6821;

    // 0x1816a5a13: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t499;
    *(uint8_t*)0x7fff001fedc6 = t500;
    *(uint8_t*)0x7fff001fedc5 = t501;
    *(uint8_t*)0x7fff001fedc4 = t502;
    *(uint8_t*)0x7fff001fedc3 = t503;
    *(uint8_t*)0x7fff001fedc2 = t504;
    *(uint8_t*)0x7fff001fedc1 = t505;
    *(uint64_t*)0x7fff001fedc0 = v6934;

    // 0x1816a5a21: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t510;
    *(uint8_t*)0x7fff001fee12 = t511;
    *(uint8_t*)0x7fff001fee11 = t512;
    *(uint64_t*)0x7fff001fee10 = v6957;

    // 0x1816a5a4d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xff629348;

    // 0x1816a5a5a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816a5a8f: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x19c7e63;

    // 0x1816a5aa5: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfd9c7e63;

    // 0x1816a5aad: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a5b26: and r8d, 0x6bbe54
    *(bytes<0>*)<sym> = t513;

    // 0x1816a5b30: cmp rcx, r11
    *(bytes<0>*)<sym> = t514;

    // 0x1816a5b37: or r10d, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1816a5b3a: cmp r11, rdi
    *(bytes<0>*)<sym> = t516;

    // 0x1816a5b3d: adc eax, 0
    *(bytes<0>*)<sym> = t517;

    // 0x1816a5b59: sub eax, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1816a5b5c: add eax, 0xffb5df2a
    *(bytes<0>*)<sym> = t519;

    // 0x1816a5b9c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t520;
    *(uint8_t*)0x7fff001fed96 = t521;
    *(uint8_t*)0x7fff001fed95 = t522;
    *(uint8_t*)0x7fff001fed94 = t523;
    *(uint8_t*)0x7fff001fed93 = t524;
    *(uint8_t*)0x7fff001fed92 = t525;
    *(uint8_t*)0x7fff001fed91 = t526;
    *(uint64_t*)0x7fff001fed90 = v7485;

    // 0x1816a5bf6: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7628;

    // 0x1816a5c8a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t527;
    *(uint8_t*)0x7fff001fed9e = t528;
    *(uint8_t*)0x7fff001fed9d = t529;
    *(uint8_t*)0x7fff001fed9c = t530;
    *(uint8_t*)0x7fff001fed9b = t531;
    *(uint8_t*)0x7fff001fed9a = t532;
    *(uint8_t*)0x7fff001fed99 = t533;
    *(uint64_t*)0x7fff001fed98 = v7830;

    // 0x1816a5cd6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t534;
    *(uint8_t*)0x7fff001fed8e = t535;
    *(uint8_t*)0x7fff001fed8d = t536;
    *(uint8_t*)0x7fff001fed8c = t537;
    *(uint8_t*)0x7fff001fed8b = t538;
    *(uint8_t*)0x7fff001fed8a = t539;
    *(uint8_t*)0x7fff001fed89 = t540;
    *(uint64_t*)0x7fff001fed88 = v7941;

    // 0x1816a5cf2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t541;
    *(uint8_t*)0x7fff001feda6 = t542;
    *(uint8_t*)0x7fff001feda5 = t543;
    *(uint8_t*)0x7fff001feda4 = t544;
    *(uint8_t*)0x7fff001feda3 = t545;
    *(uint8_t*)0x7fff001feda2 = t546;
    *(uint8_t*)0x7fff001feda1 = t547;
    *(uint64_t*)0x7fff001feda0 = v7978;

    // 0x1816a5d29: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v8042;

    // 0x1816a5dbe: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t555;
    *(uint8_t*)0x7fff001fee06 = t556;
    *(uint8_t*)0x7fff001fee05 = t557;
    *(uint8_t*)0x7fff001fee04 = t558;
    *(uint8_t*)0x7fff001fee03 = t559;
    *(uint8_t*)0x7fff001fee02 = t560;
    *(uint8_t*)0x7fff001fee01 = t561;
    *(uint64_t*)0x7fff001fee00 = v8244;

    // 0x1816a5dfe: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a5e12: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x1816a5e21: mov esi, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x1816a5e24: and esi, 0x7fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x1816a5e45: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1816a5e4d: and ebx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1816a5e4f: mov dword ptr [rbp - 0x48], ebx
    *(uint8_t*)0x7fff001fedeb = t566;
    *(uint8_t*)0x7fff001fedea = t567;
    *(uint8_t*)0x7fff001fede9 = t568;
    *(uint32_t*)0x7fff001fede8 = v8461;

    // 0x1816a5e52: and ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1816a5e54: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t569;
    *(uint8_t*)0x7fff001fedf2 = t570;
    *(uint8_t*)0x7fff001fedf1 = t571;
    *(uint32_t*)0x7fff001fedf0 = v8476;

    // 0x1816a5e96: mov ebx, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x1816a5e99: and ebx, r13d
    *(bytes<0>*)<sym> = t573;

    // 0x1816a5e9c: add ebx, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1816a5e9e: add r13d, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x1816a5ea1: neg ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1816a5ea3: add ebx, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1816a5ea6: add ebx, 0x30460cb9
    *(bytes<0>*)<sym> = t578;

    // 0x1816a5eac: mov r12d, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x1816a5eaf: and r12d, eax
    *(bytes<0>*)<sym> = t579;

    // 0x1816a5eb2: and r13d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1816a5eb8: and r10d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1816a5ebb: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t582;
    *(uint8_t*)0x7fff001fedde = t583;
    *(uint8_t*)0x7fff001feddd = t584;
    *(uint8_t*)0x7fff001feddc = t585;
    *(uint8_t*)0x7fff001feddb = t586;
    *(uint8_t*)0x7fff001fedda = t587;
    *(uint8_t*)0x7fff001fedd9 = t588;
    *(uint64_t*)0x7fff001fedd8 = v8633;

    // 0x1816a5ec1: cmp r10d, r13d
    *(bytes<0>*)<sym> = t589;

    // 0x1816a5ec7: imul edx, edx, 0x7ea090
    *(bytes<0>*)<sym> = t590;

    // 0x1816a5ecd: imul esi, esi, 0x42dab0
    *(bytes<0>*)<sym> = t591;

    // 0x1816a5ed3: add esi, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1816a5ed9: add ecx, esi
    *(bytes<0>*)<sym> = t593;

    // 0x1816a5ee6: cmp r11, rdi
    *(bytes<0>*)<sym> = t594;

    // 0x1816a5ee9: adc r14d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x1816a5ef1: shr ecx, 0xf
    *(bytes<0>*)<sym> = t596;

    // 0x1816a5f0c: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v8461;

    // 0x1816a5f12: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816a5f17: movzx edx, r9b
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x1816a5f1b: shl edx, 0x10
    *(bytes<0>*)<sym> = t599;

    // 0x1816a5f1e: or edx, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1816a5f20: and edx, 0x3ffff
    *(bytes<0>*)<sym> = t601;

    // 0x1816a5f26: imul edx, edx, 0x18e353
    *(bytes<0>*)<sym> = t602;

    // 0x1816a5f2c: cmp r8, r11
    *(bytes<0>*)<sym> = t603;

    // 0x1816a5f2f: adc edx, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x1816a5f34: shl ecx, 0xf
    *(bytes<0>*)<sym> = t605;

    // 0x1816a5f37: or esi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x1816a5f3f: shl ecx, 0x10
    *(bytes<0>*)<sym> = t607;

    // 0x1816a5f42: or r8d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1816a5f4c: and ecx, eax
    *(bytes<0>*)<sym> = t609;

    // 0x1816a5f4e: and r8d, 0x69d27138
    *(bytes<0>*)<sym> = t610;

    // 0x1816a5f55: cmp r13d, r12d
    *(bytes<0>*)<sym> = t611;

    // 0x1816a5f58: adc esi, 0x34e9389c
    *(bytes<0>*)<sym> = t612;

    // 0x1816a5f60: sub edi, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1816a5f62: sub edi, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x1816a5f73: and r9d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1816a5f76: and esi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1816a5f78: shr edx, 0x10
    *(bytes<0>*)<sym> = t617;

    // 0x1816a5f7b: cmp esi, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1816a5f80: cmp r9d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x1816a5f91: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0xe4;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v9025;

    // 0x1816a5f99: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v9038;

    // 0x1816a5fa2: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t627;
    *(uint8_t*)0x7fff001fee7e = t628;
    *(uint8_t*)0x7fff001fee7d = t629;
    *(uint8_t*)0x7fff001fee7c = t630;
    *(uint8_t*)0x7fff001fee7b = t631;
    *(uint8_t*)0x7fff001fee7a = t632;
    *(uint8_t*)0x7fff001fee79 = t633;
    *(uint64_t*)0x7fff001fee78 = v9051;

    // 0x1816a5fab: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9064;

    // 0x1816a5fb7: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t634;
    *(uint8_t*)0x7fff001feec6 = t635;
    *(uint8_t*)0x7fff001feec5 = t636;
    *(uint8_t*)0x7fff001feec4 = t637;
    *(uint8_t*)0x7fff001feec3 = t638;
    *(uint8_t*)0x7fff001feec2 = t639;
    *(uint8_t*)0x7fff001feec1 = t640;
    *(uint64_t*)0x7fff001feec0 = v9077;

    // 0x1816a5fc6: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t641;
    *(uint8_t*)0x7fff001feee6 = t642;
    *(uint8_t*)0x7fff001feee5 = t643;
    *(uint8_t*)0x7fff001feee4 = t644;
    *(uint8_t*)0x7fff001feee3 = t645;
    *(uint8_t*)0x7fff001feee2 = t646;
    *(uint8_t*)0x7fff001feee1 = t647;
    *(uint64_t*)0x7fff001feee0 = v9090;

    // 0x1816a5fd5: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t648;
    *(uint8_t*)0x7fff001feefe = t649;
    *(uint8_t*)0x7fff001feefd = t650;
    *(uint8_t*)0x7fff001feefc = t651;
    *(uint8_t*)0x7fff001feefb = t652;
    *(uint8_t*)0x7fff001feefa = t653;
    *(uint8_t*)0x7fff001feef9 = t654;
    *(uint64_t*)0x7fff001feef8 = v9103;

    // 0x1816a5fdd: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t655;
    *(uint8_t*)0x7fff001fef0e = t656;
    *(uint8_t*)0x7fff001fef0d = t657;
    *(uint8_t*)0x7fff001fef0c = t658;
    *(uint8_t*)0x7fff001fef0b = t659;
    *(uint8_t*)0x7fff001fef0a = t660;
    *(uint8_t*)0x7fff001fef09 = t661;
    *(uint64_t*)0x7fff001fef08 = v8125;

    // 0x1816a5fe9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t662;
    *(uint8_t*)0x7fff001fef36 = t663;
    *(uint8_t*)0x7fff001fef35 = t664;
    *(uint8_t*)0x7fff001fef34 = t665;
    *(uint8_t*)0x7fff001fef33 = t666;
    *(uint8_t*)0x7fff001fef32 = t667;
    *(uint8_t*)0x7fff001fef31 = t668;
    *(uint64_t*)0x7fff001fef30 = v9127;

    // 0x1816a5ff8: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t669;
    *(uint8_t*)0x7fff001fef3e = t670;
    *(uint8_t*)0x7fff001fef3d = t671;
    *(uint8_t*)0x7fff001fef3c = t672;
    *(uint8_t*)0x7fff001fef3b = t673;
    *(uint8_t*)0x7fff001fef3a = t674;
    *(uint8_t*)0x7fff001fef39 = t675;
    *(uint64_t*)0x7fff001fef38 = v9140;

    // 0x1816a6004: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t676;
    *(uint8_t*)0x7fff001fef66 = t677;
    *(uint8_t*)0x7fff001fef65 = t678;
    *(uint8_t*)0x7fff001fef64 = t679;
    *(uint8_t*)0x7fff001fef63 = t680;
    *(uint8_t*)0x7fff001fef62 = t681;
    *(uint8_t*)0x7fff001fef61 = t682;
    *(uint64_t*)0x7fff001fef60 = v9153;

    // 0x1816a600f: or r8d, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x1816a6012: neg r8d
    *(bytes<0>*)<sym> = t684;

    // 0x1816a6015: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t685;

    // 0x1816a6032: movzx ecx, dl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x1816a607a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v9319;

    // 0x1816a609a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1c;
    *(uint8_t*)0x7fff001fefde = 0x57;
    *(uint8_t*)0x7fff001fefdd = 0x5d;
    *(uint8_t*)0x7fff001fefdc = 0x1c;
    *(uint8_t*)0x7fff001fefdb = 0xda;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0x3f;
    *(uint64_t*)0x7fff001fefd8 = v9348;

    // 0x1803a4bad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a4bb2;

    // 0x1803a4bba: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a4bbc;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t695;
    *(uint8_t*)0x1a749c4e30460cb9 = t695;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t696;
    *(uint8_t*)0x1a749c4e30460cb9 = t696;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t697;
    *(uint8_t*)0x1a749c4e30460cb9 = t697;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t698;
    *(uint8_t*)0x1a749c4e30460cb9 = t698;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t699;
    *(uint8_t*)0x1a749c4e30460cb9 = t699;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t700;
    *(uint8_t*)0x1a749c4e30460cb9 = t700;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t701;
    *(uint8_t*)0x1a749c4e30460cb9 = t701;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t702;
    *(uint8_t*)0x1a749c4e30460cb9 = t702;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t703;
    *(uint8_t*)0x1a749c4e30460cb9 = t703;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t704;
    *(uint8_t*)0x1a749c4e30460cb9 = t704;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t705;
    *(uint8_t*)0x1a749c4e30460cb9 = t705;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t706;
    *(uint8_t*)0x1a749c4e30460cb9 = t706;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t707;
    *(uint8_t*)0x1a749c4e30460cb9 = t707;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t708;
    *(uint8_t*)0x1a749c4e30460cb9 = t708;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t709;
    *(uint8_t*)0x1a749c4e30460cb9 = t709;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t710;
    *(uint8_t*)0x1a749c4e30460cb9 = t710;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t711;
    *(uint8_t*)0x1a749c4e30460cb9 = t711;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t712;
    *(uint8_t*)0x1a749c4e30460cb9 = t712;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t713;
    *(uint8_t*)0x1a749c4e30460cb9 = t713;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t714;
    *(uint8_t*)0x1a749c4e30460cb9 = t714;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t715;
    *(uint8_t*)0x1a749c4e30460cb9 = t715;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t716;
    *(uint8_t*)0x1a749c4e30460cb9 = t716;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t717;
    *(uint8_t*)0x1a749c4e30460cb9 = t717;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t718;
    *(uint8_t*)0x1a749c4e30460cb9 = t718;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t719;
    *(uint8_t*)0x1a749c4e30460cb9 = t719;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t720;
    *(uint8_t*)0x1a749c4e30460cb9 = t720;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t721;
    *(uint8_t*)0x1a749c4e30460cb9 = t721;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t722;
    *(uint8_t*)0x1a749c4e30460cb9 = t722;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t723;
    *(uint8_t*)0x1a749c4e30460cb9 = t723;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t724;
    *(uint8_t*)0x1a749c4e30460cb9 = t724;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t725;
    *(uint8_t*)0x1a749c4e30460cb9 = t725;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t726;
    *(uint8_t*)0x1a749c4e30460cb9 = t726;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t727;
    *(uint8_t*)0x1a749c4e30460cb9 = t727;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t728;
    *(uint8_t*)0x1a749c4e30460cb9 = t728;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t729;
    *(uint8_t*)0x1a749c4e30460cb9 = t729;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t730;
    *(uint8_t*)0x1a749c4e30460cb9 = t730;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t731;
    *(uint8_t*)0x1a749c4e30460cb9 = t731;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t732;
    *(uint8_t*)0x1a749c4e30460cb9 = t732;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t733;
    *(uint8_t*)0x1a749c4e30460cb9 = t733;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t734;
    *(uint8_t*)0x1a749c4e30460cb9 = t734;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t735;
    *(uint8_t*)0x1a749c4e30460cb9 = t735;

    // 0x1a749c4e30460d0b: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t736;
    *(uint8_t*)0x1a749c4e30460cb9 = t736;

    // 0x1a749c4e30460d0d: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t737;
    *(uint8_t*)0x1a749c4e30460cb9 = t737;
```

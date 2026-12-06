# Devirtualized pseudocode — chain driver_14041d360

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d360` |
| seed | `0x9a5883ba5540a3f6` |
| insns_emulated | `4000` |
| expected_insns | `1461` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25922` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1395 |
| raw mem_writes | 6468 |
| stmts after lifting | 3063 |
| constant-only writes before fold | 1584 |
| constant-only writes after fold  | 1584 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1046 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25924
```

## CSE common sub-expressions

```
    t1 = (v3973 * v3960)
    t2 = (v3981 ^ v3979)
    t3 = (v3983 * v3979)
    t4 = (v3994 >> 0x3c)
    t5 = (v4003 >> 0x20)
    t6 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
    t7 = (v4021 ^ v4019)
    t8 = (v4023 * v4019)
    t9 = (v4034 >> 0x3c)
   t10 = (v4043 >> 0x20)
   t11 = (v4045 >> (zext<64>(extract<7:0>(v4036)) & 0x3f))
   t12 = (v4012 ^ v3990)
   t13 = (v4059 * v3979)
   t14 = (v4052 ^ v4030)
   t15 = (v4070 * v4019)
   t16 = (v4077 ^ v4066)
   t17 = (v4088 + v4081)
   t18 = (v4100 ^ v4098)
   t19 = (v4102 * v4098)
   t20 = (v4113 >> 0x3c)
   t21 = (v4122 >> 0x20)
   t22 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t23 = (v4131 ^ v4109)
   t24 = (v4138 * v4098)
   t25 = (v4145 ^ v4066)
   t26 = (v4156 ^ v4149)
   t27 = (v4167 ^ v4165)
   t28 = (v4180 * v4165)
   t29 = (v4191 >> 0x3c)
   t30 = (v4200 >> 0x20)
   t31 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t32 = (v4209 ^ v4187)
   t33 = (v4216 * v4165)
   t34 = (v4223 ^ v4066)
   t35 = (v4234 ^ v4227)
   t36 = (v4236 | v4158)
   t37 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t38 = (v4261 ^ v4259)
   t39 = (v4263 * v4259)
   t40 = (v4274 >> 0x3c)
   t41 = (v4283 >> 0x20)
   t42 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t43 = (v4292 ^ v4270)
   t44 = (v4299 * v4259)
   t45 = (v4306 ^ v4066)
   t46 = concat(0x0, ((v4332 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4380)
   t48 = (v4090 * v4381)
   t49 = (v4465 - v4430)
   t50 = (v4475 + v4430)
   t51 = (v4417 - v4479)
   t52 = (v4495 + v4487)
   t53 = (v4712 + v4479)
   t54 = (v4905 - v4897)
   t55 = (v4926 + v4907)
   t56 = (v5149 - v5147)
   t57 = (v5490 - v5497)
   t58 = (v5509 - v5172)
   t59 = (v5525 + v5517)
   t60 = (v5613 - v5497)
   t61 = (v5623 - v5172)
   t62 = (v5662 + v5654)
   t63 = (v5147 + v5185)
   t64 = (v5672 + v5172)
   t65 = (v5696 + v5688)
   t66 = (v5698 + v5706)
   t67 = (v5801 * v5791)
   t68 = (v5753 ^ v5265)
   t69 = (v5832 >> 0xf)
   t70 = (v5839 - v5807)
   t71 = (v5803 + v5856)
   t72 = (v5791 - v5860)
   t73 = (v5224 - v5807)
   t74 = (v5807 + v5856)
   t75 = (v5876 - v5856)
   t76 = (v5884 + v5905)
   t77 = (v5886 - v5905)
   t78 = (v5868 - v5905)
   t79 = (v5920 + v5946)
   t80 = (v5936 - v5946)
   t81 = (v5975 + v5950)
   t82 = (v6000 - v6002)
   t83 = (v6014 | v5799)
   t84 = (v6021 * v6004)
   t85 = (v6036 - v6002)
   t86 = (v6043 - v6028)
   t87 = (v6059 + v6051)
   t88 = (v6028 + v6002)
   t89 = (v6032 - v6028)
   t90 = (v6069 + v6079)
   t91 = (v6091 - v6079)
   t92 = (v6101 + v6083)
   t93 = zext<?>(v6128)
   t94 = zext<?>(v6136)
   t95 = zext<?>(v6160)
   t96 = (v6195 >> 0x1f)
   t97 = zext<?>(v6204)
   t98 = zext<?>(v6207)
   t99 = concat(0x0, (((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6249)
  t102 = zext<?>(v6260)
  t103 = zext<?>(v6268)
  t104 = zext<?>(v6277)
  t105 = zext<?>(v6286)
  t106 = (v6278 << 0x1f)
  t107 = (v6126 >> 0x3e)
  t108 = concat(0x0, extract<7:0>(v6308))
  t109 = concat(extract<63:8>(v6161), (((~(v6333) & ~(v6337)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6341)
  t111 = concat(extract<63:8>(v6294), ((v6355 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) | (((~(v6333) & ~(v6337)) == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6422)
  t116 = zext<?>(v6431)
  t117 = concat(extract<63:8>(v6432), ((v6445 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (extract<7:0>(v6308) + (((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) | (((~(v6333) & ~(v6337)) == 1) ? 0x1 : 0x0))))
  t119 = concat(0x0, ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, (((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)) | (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0)))
  t121 = concat(0x0, ((((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)) | (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6308)))
  t122 = concat(0x0, ((extract<7:0>(v6308) + (((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) | (((~(v6333) & ~(v6337)) == 1) ? 0x1 : 0x0))) - ((((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)) | (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6308))))
  t123 = (v6495 & v6301)
  t124 = zext<?>(v6505)
  t125 = (v6506 << 0x3e)
  t126 = (v6497 | v6508)
  t127 = (v6522 * v3960)
  t128 = (v6528 - v6515)
  t129 = (v6565 | v6587)
  t130 = (v6589 * v6530)
  t131 = (v6596 + v6515)
  t132 = zext<?>(v6659)
  t133 = (v6660 ^ v6651)
  t134 = (v6662 & v6632)
  t135 = (v6699 * v6680)
  t136 = (v6669 - v6716)
  t137 = (v6756 * v6587)
  t138 = (v6779 + v6764)
  t139 = (v6995 - v6999)
  t140 = (v7009 + v7001)
  t141 = (v7021 + v6999)
  t142 = (v6984 - v7025)
  t143 = (v7041 + v7033)
  t144 = (v7184 - v7025)
  t145 = (v7194 + v7202)
  t146 = (v7216 - v7025)
  t147 = (v7226 - v7212)
  t148 = (v7242 + v7234)
  t149 = (v7252 - v6789)
  t150 = (v7262 + v7254)
  t151 = (v7295 * v7297)
  t152 = (v7254 - v7272)
  t153 = (v7311 + v7303)
  t154 = (v7344 + v7336)
  t155 = (v7336 - v7356)
  t156 = (v7379 + v7371)
  t157 = (v7495 - v7025)
  t158 = (v7507 + v7212)
  t159 = (v7509 - v7212)
  t160 = (v7549 + v7541)
  t161 = (v7559 + v7533)
  t162 = (v7582 + v3975)
  t163 = (v7609 - v7605)
  t164 = (v7611 - v7607)
  t165 = (v7627 - v7607)
  t166 = (v7635 - v7605)
  t167 = (v7643 - v7653)
  t168 = (v7657 + v7665)
  t169 = (v7619 - v7653)
  t170 = (v7679 - v7675)
  t171 = (v7699 + v6716)
  t172 = (v7701 + v7653)
  t173 = (v7709 + v7675)
  t174 = (v7717 + v7695)
  t175 = (v7851 + v7859)
  t176 = (v7299 + v2805)
  t177 = (v7873 + v6789)
  t178 = (v7881 + v7272)
  t179 = (v7897 + v7356)
  t180 = (v7913 + v7869)
  t181 = (v7929 + v7921)
  t182 = (v7931 + v5721)
  t183 = (v8099 ^ v2403)
  t184 = (v9334 + v8995)
  t185 = (v9350 + v9342)
  t186 = (v8719 - v9383)
  t187 = -(v9423)
  t188 = (v9423 + v9447)
  t189 = (v9451 - v9447)
  t190 = (v9511 - v9513)
  t191 = (v9532 + v9513)
  t192 = (v9569 & v9567)
  t193 = (v9557 & v9567)
  t194 = (v9585 >> 0x24)
  t195 = zext<?>(v9603)
  t196 = zext<?>(v9619)
  t197 = zext<?>(v9643)
  t198 = (v9644 << 0x24)
  t199 = (v9546 - v9670)
  t200 = (v9766 * v9670)
  t201 = (v9670 - v9772)
  t202 = (v9768 - v9772)
  t203 = (v9772 + v9782)
  t204 = (v9786 - v9782)
  t205 = (v9894 * v9890)
  t206 = (v9896 + v9888)
  t207 = (v9908 * v9888)
  t208 = (v9914 * v9890)
  t209 = (v9916 + v9910)
  t210 = (v9988 - v9986)
  t211 = -(v9986)
  t212 = (v10028 + v10012)
  t213 = (v10051 + v10053)
  t214 = (v10055 + v8583)
  t215 = zext<?>(v10098)
  t216 = zext<?>(v10111)
  t217 = (v10063 >> 0x20)
  t218 = zext<?>(v10136)
  t219 = zext<?>(v10149)
  t220 = (v10178 + v10053)
  t221 = (v10180 + v9299)
  t222 = (v10251 + v9364)
  t223 = (v10267 + v10259)
  t224 = (v10443 * v10441)
  t225 = (v10449 >> 0x20)
  t226 = (v10458 >> 0x3c)
  t227 = (v10451 >> (zext<64>(extract<7:0>(v10460)) & 0x3f))
  t228 = (v10467 ^ v10445)
  t229 = (v10476 * v10441)
  t230 = (v10483 ^ v10437)
  t231 = (v10439 << 0x30)
  t232 = (v10494 | v10333)
  t233 = (v10508 * v10487)
  t234 = -(v10510)
  t235 = (v10526 * v10487)
  t236 = (v10532 ^ v10437)
  t237 = (v10534 ^ v10528)
  t238 = (v10548 * v10487)
  t239 = (v10554 - v10550)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v3960)
  t325 = extract<55:48>(v3960)
  t326 = extract<47:40>(v3960)
  t327 = extract<39:32>(v3960)
  t328 = extract<31:24>(v3960)
  t329 = extract<23:16>(v3960)
  t330 = extract<15:8>(v3960)
  t331 = extract<63:56>(v3975)
  t332 = extract<55:48>(v3975)
  t333 = extract<47:40>(v3975)
  t334 = extract<39:32>(v3975)
  t335 = extract<31:24>(v3975)
  t336 = extract<23:16>(v3975)
  t337 = extract<15:8>(v3975)
  t338 = (v4310 - v4317)
  t339 = (extract<31:0>(v4336) & extract<31:0>(v4257))
  t340 = extract<63:56>(v4381)
  t341 = extract<55:48>(v4381)
  t342 = extract<47:40>(v4381)
  t343 = extract<39:32>(v4381)
  t344 = extract<31:24>(v4380)
  t345 = extract<23:16>(v4380)
  t346 = extract<15:8>(v4380)
  t347 = extract<63:56>(v4897)
  t348 = extract<55:48>(v4897)
  t349 = extract<47:40>(v4897)
  t350 = extract<39:32>(v4897)
  t351 = extract<31:24>(v4897)
  t352 = extract<23:16>(v4897)
  t353 = extract<15:8>(v4897)
  t354 = extract<63:56>(v5198)
  t355 = extract<55:48>(v5198)
  t356 = extract<47:40>(v5198)
  t357 = extract<39:32>(v5198)
  t358 = extract<31:24>(v5198)
  t359 = extract<23:16>(v5198)
  t360 = extract<15:8>(v5198)
  t361 = extract<63:56>(v5211)
  t362 = extract<55:48>(v5211)
  t363 = extract<47:40>(v5211)
  t364 = extract<39:32>(v5211)
  t365 = extract<31:24>(v5211)
  t366 = extract<23:16>(v5211)
  t367 = extract<15:8>(v5211)
  t368 = extract<63:56>(v5226)
  t369 = extract<55:48>(v5226)
  t370 = extract<47:40>(v5226)
  t371 = extract<39:32>(v5226)
  t372 = extract<31:24>(v5226)
  t373 = extract<23:16>(v5226)
  t374 = extract<15:8>(v5226)
  t375 = extract<63:56>(v5239)
  t376 = extract<55:48>(v5239)
  t377 = extract<47:40>(v5239)
  t378 = extract<39:32>(v5239)
  t379 = extract<31:24>(v5239)
  t380 = extract<23:16>(v5239)
  t381 = extract<15:8>(v5239)
  t382 = extract<63:56>(v5252)
  t383 = extract<55:48>(v5252)
  t384 = extract<47:40>(v5252)
  t385 = extract<39:32>(v5252)
  t386 = extract<31:24>(v5252)
  t387 = extract<23:16>(v5252)
  t388 = extract<15:8>(v5252)
  t389 = extract<63:56>(v5265)
  t390 = extract<55:48>(v5265)
  t391 = extract<47:40>(v5265)
  t392 = extract<39:32>(v5265)
  t393 = extract<31:24>(v5265)
  t394 = extract<23:16>(v5265)
  t395 = extract<15:8>(v5265)
  t396 = extract<63:56>(v5278)
  t397 = extract<55:48>(v5278)
  t398 = extract<47:40>(v5278)
  t399 = extract<39:32>(v5278)
  t400 = extract<31:24>(v5278)
  t401 = extract<23:16>(v5278)
  t402 = extract<15:8>(v5278)
  t403 = extract<63:56>(v5291)
  t404 = extract<55:48>(v5291)
  t405 = extract<47:40>(v5291)
  t406 = extract<39:32>(v5291)
  t407 = extract<31:24>(v5291)
  t408 = extract<23:16>(v5291)
  t409 = extract<15:8>(v5291)
  t410 = extract<63:56>(v5721)
  t411 = extract<55:48>(v5721)
  t412 = extract<47:40>(v5721)
  t413 = extract<39:32>(v5721)
  t414 = extract<31:24>(v5721)
  t415 = extract<23:16>(v5721)
  t416 = extract<15:8>(v5721)
  t417 = extract<63:56>(v6105)
  t418 = extract<55:48>(v6105)
  t419 = extract<47:40>(v6105)
  t420 = extract<39:32>(v6105)
  t421 = extract<31:24>(v6105)
  t422 = extract<23:16>(v6105)
  t423 = extract<15:8>(v6105)
  t424 = extract<31:0>(v6126)
  t425 = (v6136 & 0x7fffffff)
  t426 = extract<31:0>(v6197)
  t427 = -(v6160)
  t428 = (v6204 + extract<31:0>(v6230))
  t429 = (v6249 & 0x7fffffff)
  t430 = (v6249 - v6207)
  t431 = (v6268 - extract<31:0>(v6247))
  t432 = (0x7fffffff & v6277)
  t433 = -(v6260)
  t434 = (extract<31:0>(v6197) + extract<31:0>(v6230))
  t435 = (v6341 & 0x7fffffff)
  t436 = (v6286 - v6260)
  t437 = extract<63:56>(v6383)
  t438 = extract<55:48>(v6383)
  t439 = extract<47:40>(v6383)
  t440 = extract<39:32>(v6383)
  t441 = extract<31:24>(v6383)
  t442 = extract<23:16>(v6383)
  t443 = extract<15:8>(v6383)
  t444 = extract<63:56>(v5992)
  t445 = extract<55:48>(v5992)
  t446 = extract<47:40>(v5992)
  t447 = extract<39:32>(v5992)
  t448 = extract<31:24>(v5992)
  t449 = extract<23:16>(v5992)
  t450 = extract<15:8>(v5992)
  t451 = extract<63:56>(v6407)
  t452 = extract<55:48>(v6407)
  t453 = extract<47:40>(v6407)
  t454 = extract<39:32>(v6407)
  t455 = extract<31:24>(v6407)
  t456 = extract<23:16>(v6407)
  t457 = extract<15:8>(v6407)
  t458 = (v6207 + extract<31:0>(v6247))
  t459 = -(v6422)
  t460 = (v6431 & 0x7fffffff)
  t461 = ((extract<7:0>(v6308) + (((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) | (((~(v6333) & ~(v6337)) == 1) ? 0x1 : 0x0))) - ((((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)) | (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6308)))
  t462 = zext<?>(v6504)
  t463 = extract<63:56>(v6572)
  t464 = extract<55:48>(v6572)
  t465 = extract<47:40>(v6572)
  t466 = extract<39:32>(v6572)
  t467 = extract<31:24>(v6572)
  t468 = extract<23:16>(v6572)
  t469 = extract<15:8>(v6572)
  t470 = extract<63:56>(v6600)
  t471 = extract<55:48>(v6600)
  t472 = extract<47:40>(v6600)
  t473 = extract<39:32>(v6600)
  t474 = extract<31:24>(v6600)
  t475 = extract<23:16>(v6600)
  t476 = extract<15:8>(v6600)
  t477 = extract<31:0>(v5265)
  t478 = extract<63:56>(v6680)
  t479 = extract<55:48>(v6680)
  t480 = extract<47:40>(v6680)
  t481 = extract<39:32>(v6680)
  t482 = extract<31:24>(v6680)
  t483 = extract<23:16>(v6680)
  t484 = extract<15:8>(v6680)
  t485 = extract<63:56>(v6701)
  t486 = extract<55:48>(v6701)
  t487 = extract<47:40>(v6701)
  t488 = extract<39:32>(v6701)
  t489 = extract<31:24>(v6701)
  t490 = extract<23:16>(v6701)
  t491 = extract<15:8>(v6701)
  t492 = extract<63:56>(v6716)
  t493 = extract<55:48>(v6716)
  t494 = extract<47:40>(v6716)
  t495 = extract<39:32>(v6716)
  t496 = extract<31:24>(v6716)
  t497 = extract<23:16>(v6716)
  t498 = extract<15:8>(v6716)
  t499 = extract<63:56>(v6737)
  t500 = extract<55:48>(v6737)
  t501 = extract<47:40>(v6737)
  t502 = extract<39:32>(v6737)
  t503 = extract<31:24>(v6737)
  t504 = extract<23:16>(v6737)
  t505 = extract<15:8>(v6737)
  t506 = extract<63:56>(v6764)
  t507 = extract<55:48>(v6764)
  t508 = extract<47:40>(v6764)
  t509 = extract<39:32>(v6764)
  t510 = extract<31:24>(v6764)
  t511 = extract<23:16>(v6764)
  t512 = extract<15:8>(v6764)
  t513 = extract<63:56>(v6789)
  t514 = extract<55:48>(v6789)
  t515 = extract<47:40>(v6789)
  t516 = extract<39:32>(v6789)
  t517 = extract<31:24>(v6789)
  t518 = extract<23:16>(v6789)
  t519 = extract<15:8>(v6789)
  t520 = extract<63:56>(v7272)
  t521 = extract<55:48>(v7272)
  t522 = extract<47:40>(v7272)
  t523 = extract<39:32>(v7272)
  t524 = extract<31:24>(v7272)
  t525 = extract<23:16>(v7272)
  t526 = extract<15:8>(v7272)
  t527 = extract<63:56>(v7356)
  t528 = extract<55:48>(v7356)
  t529 = extract<47:40>(v7356)
  t530 = extract<39:32>(v7356)
  t531 = extract<31:24>(v7356)
  t532 = extract<23:16>(v7356)
  t533 = extract<15:8>(v7356)
  t534 = extract<63:56>(v7563)
  t535 = extract<55:48>(v7563)
  t536 = extract<47:40>(v7563)
  t537 = extract<39:32>(v7563)
  t538 = extract<31:24>(v7563)
  t539 = extract<23:16>(v7563)
  t540 = extract<15:8>(v7563)
  t541 = extract<63:56>(v7584)
  t542 = extract<55:48>(v7584)
  t543 = extract<47:40>(v7584)
  t544 = extract<39:32>(v7584)
  t545 = extract<31:24>(v7584)
  t546 = extract<23:16>(v7584)
  t547 = extract<15:8>(v7584)
  t548 = extract<63:56>(v7725)
  t549 = extract<55:48>(v7725)
  t550 = extract<47:40>(v7725)
  t551 = extract<39:32>(v7725)
  t552 = extract<31:24>(v7725)
  t553 = extract<23:16>(v7725)
  t554 = extract<15:8>(v7725)
  t555 = extract<63:56>(v7957)
  t556 = extract<55:48>(v7957)
  t557 = extract<47:40>(v7957)
  t558 = extract<39:32>(v7957)
  t559 = extract<31:24>(v7957)
  t560 = extract<23:16>(v7957)
  t561 = extract<15:8>(v7957)
  t562 = extract<63:56>(v8546)
  t563 = extract<55:48>(v8546)
  t564 = extract<47:40>(v8546)
  t565 = extract<39:32>(v8546)
  t566 = extract<31:24>(v8546)
  t567 = extract<23:16>(v8546)
  t568 = extract<15:8>(v8546)
  t569 = extract<63:56>(v8706)
  t570 = extract<55:48>(v8706)
  t571 = extract<47:40>(v8706)
  t572 = extract<39:32>(v8706)
  t573 = extract<31:24>(v8706)
  t574 = extract<23:16>(v8706)
  t575 = extract<15:8>(v8706)
  t576 = extract<63:56>(v8721)
  t577 = extract<55:48>(v8721)
  t578 = extract<47:40>(v8721)
  t579 = extract<39:32>(v8721)
  t580 = extract<31:24>(v8721)
  t581 = extract<23:16>(v8721)
  t582 = extract<15:8>(v8721)
  t583 = extract<63:56>(v8734)
  t584 = extract<55:48>(v8734)
  t585 = extract<47:40>(v8734)
  t586 = extract<39:32>(v8734)
  t587 = extract<31:24>(v8734)
  t588 = extract<23:16>(v8734)
  t589 = extract<15:8>(v8734)
  t590 = extract<63:56>(v8747)
  t591 = extract<55:48>(v8747)
  t592 = extract<47:40>(v8747)
  t593 = extract<39:32>(v8747)
  t594 = extract<31:24>(v8747)
  t595 = extract<23:16>(v8747)
  t596 = extract<15:8>(v8747)
  t597 = extract<63:56>(v8760)
  t598 = extract<55:48>(v8760)
  t599 = extract<47:40>(v8760)
  t600 = extract<39:32>(v8760)
  t601 = extract<31:24>(v8760)
  t602 = extract<23:16>(v8760)
  t603 = extract<15:8>(v8760)
  t604 = extract<63:56>(v8773)
  t605 = extract<55:48>(v8773)
  t606 = extract<47:40>(v8773)
  t607 = extract<39:32>(v8773)
  t608 = extract<31:24>(v8773)
  t609 = extract<23:16>(v8773)
  t610 = extract<15:8>(v8773)
  t611 = extract<63:56>(v8786)
  t612 = extract<55:48>(v8786)
  t613 = extract<47:40>(v8786)
  t614 = extract<39:32>(v8786)
  t615 = extract<31:24>(v8786)
  t616 = extract<23:16>(v8786)
  t617 = extract<15:8>(v8786)
  t618 = extract<63:56>(v8799)
  t619 = extract<55:48>(v8799)
  t620 = extract<47:40>(v8799)
  t621 = extract<39:32>(v8799)
  t622 = extract<31:24>(v8799)
  t623 = extract<23:16>(v8799)
  t624 = extract<15:8>(v8799)
  t625 = extract<63:56>(v8812)
  t626 = extract<55:48>(v8812)
  t627 = extract<47:40>(v8812)
  t628 = extract<39:32>(v8812)
  t629 = extract<31:24>(v8812)
  t630 = extract<23:16>(v8812)
  t631 = extract<15:8>(v8812)
  t632 = extract<63:56>(v9364)
  t633 = extract<55:48>(v9364)
  t634 = extract<47:40>(v9364)
  t635 = extract<39:32>(v9364)
  t636 = extract<31:24>(v9364)
  t637 = extract<23:16>(v9364)
  t638 = extract<15:8>(v9364)
  t639 = extract<63:56>(v9479)
  t640 = extract<55:48>(v9479)
  t641 = extract<47:40>(v9479)
  t642 = extract<39:32>(v9479)
  t643 = extract<31:24>(v9479)
  t644 = extract<23:16>(v9479)
  t645 = extract<15:8>(v9479)
  t646 = extract<31:0>(v9587)
  t647 = (v9578 - v9571)
  t648 = (extract<31:0>(v9587) + zext<?>(v9613))
  t649 = (v9619 - (v9603 + zext<?>(v9637)))
  t650 = extract<63:56>(v9536)
  t651 = extract<55:48>(v9536)
  t652 = extract<47:40>(v9536)
  t653 = extract<39:32>(v9536)
  t654 = extract<31:24>(v9536)
  t655 = extract<23:16>(v9536)
  t656 = extract<15:8>(v9536)
  t657 = extract<63:56>(v9716)
  t658 = extract<55:48>(v9716)
  t659 = extract<47:40>(v9716)
  t660 = extract<39:32>(v9716)
  t661 = extract<31:24>(v9716)
  t662 = extract<23:16>(v9716)
  t663 = extract<15:8>(v9716)
  t664 = extract<63:56>(v9814)
  t665 = extract<55:48>(v9814)
  t666 = extract<47:40>(v9814)
  t667 = extract<39:32>(v9814)
  t668 = extract<31:24>(v9814)
  t669 = extract<23:16>(v9814)
  t670 = extract<15:8>(v9814)
  t671 = extract<63:56>(v9932)
  t672 = extract<55:48>(v9932)
  t673 = extract<47:40>(v9932)
  t674 = extract<39:32>(v9932)
  t675 = extract<31:24>(v9932)
  t676 = extract<23:16>(v9932)
  t677 = extract<15:8>(v9932)
  t678 = extract<63:56>(v9967)
  t679 = extract<55:48>(v9967)
  t680 = extract<47:40>(v9967)
  t681 = extract<39:32>(v9967)
  t682 = extract<31:24>(v9967)
  t683 = extract<23:16>(v9967)
  t684 = extract<15:8>(v9967)
  t685 = extract<63:56>(v10032)
  t686 = extract<55:48>(v10032)
  t687 = extract<47:40>(v10032)
  t688 = extract<39:32>(v10032)
  t689 = extract<31:24>(v10032)
  t690 = extract<23:16>(v10032)
  t691 = extract<15:8>(v10032)
  t692 = (0x77239018 - extract<31:0>(v10063))
  t693 = extract<31:0>(v10063)
  t694 = extract<31:24>(v10063)
  t695 = extract<23:16>(v10063)
  t696 = extract<15:8>(v10063)
  t697 = (0xa30d88cf - extract<31:0>(v10127))
  t698 = extract<31:0>(v10127)
  t699 = extract<31:24>(v10127)
  t700 = extract<23:16>(v10127)
  t701 = extract<15:8>(v10127)
  t702 = extract<7:0>(v10127)
  t703 = extract<63:56>(v10188)
  t704 = extract<55:48>(v10188)
  t705 = extract<47:40>(v10188)
  t706 = extract<39:32>(v10188)
  t707 = extract<31:24>(v10188)
  t708 = extract<23:16>(v10188)
  t709 = extract<15:8>(v10188)
  t710 = extract<63:56>(v10315)
  t711 = extract<55:48>(v10315)
  t712 = extract<47:40>(v10315)
  t713 = extract<39:32>(v10315)
  t714 = extract<31:24>(v10315)
  t715 = extract<23:16>(v10315)
  t716 = extract<15:8>(v10315)
  t717 = extract<63:56>(v10323)
  t718 = extract<55:48>(v10323)
  t719 = extract<47:40>(v10323)
  t720 = extract<39:32>(v10323)
  t721 = extract<31:24>(v10323)
  t722 = extract<23:16>(v10323)
  t723 = extract<15:8>(v10323)
  t724 = extract<63:56>(v10355)
  t725 = extract<55:48>(v10355)
  t726 = extract<47:40>(v10355)
  t727 = extract<39:32>(v10355)
  t728 = extract<31:24>(v10355)
  t729 = extract<23:16>(v10355)
  t730 = extract<15:8>(v10355)
  t731 = extract<63:56>(v10353)
  t732 = extract<55:48>(v10353)
  t733 = extract<47:40>(v10353)
  t734 = extract<39:32>(v10353)
  t735 = extract<31:24>(v10353)
  t736 = extract<23:16>(v10353)
  t737 = extract<15:8>(v10353)
  t738 = extract<7:0>(v10501)
  t739 = (0x2 * extract<7:0>(v10501))
  t740 = (0x3 * extract<7:0>(v10501))
  t741 = (0x4 * extract<7:0>(v10501))
  t742 = (0x5 * extract<7:0>(v10501))
  t743 = (0x6 * extract<7:0>(v10501))
  t744 = (0x7 * extract<7:0>(v10501))
  t745 = (0x8 * extract<7:0>(v10501))
  t746 = (0x9 * extract<7:0>(v10501))
  t747 = (0xa * extract<7:0>(v10501))
  t748 = (0xb * extract<7:0>(v10501))
  t749 = (0xc * extract<7:0>(v10501))
  t750 = (0xd * extract<7:0>(v10501))
  t751 = (0xe * extract<7:0>(v10501))
  t752 = (0xf * extract<7:0>(v10501))
  t753 = (0x10 * extract<7:0>(v10501))
  t754 = (0x11 * extract<7:0>(v10501))
  t755 = (0x12 * extract<7:0>(v10501))
  t756 = (0x13 * extract<7:0>(v10501))
  t757 = (0x14 * extract<7:0>(v10501))
  t758 = (0x15 * extract<7:0>(v10501))
  t759 = (0x16 * extract<7:0>(v10501))
  t760 = (0x17 * extract<7:0>(v10501))
  t761 = (0x18 * extract<7:0>(v10501))
  t762 = (0x19 * extract<7:0>(v10501))
  t763 = (0x1a * extract<7:0>(v10501))
  t764 = (0x1b * extract<7:0>(v10501))
  t765 = (0x1c * extract<7:0>(v10501))
  t766 = (0x1d * extract<7:0>(v10501))
  t767 = (0x1e * extract<7:0>(v10501))
  t768 = (0x1f * extract<7:0>(v10501))
  t769 = (0x20 * extract<7:0>(v10501))
  t770 = (0x21 * extract<7:0>(v10501))
  t771 = (0x22 * extract<7:0>(v10501))
  t772 = (0x23 * extract<7:0>(v10501))
  t773 = (0x24 * extract<7:0>(v10501))
  t774 = (0x25 * extract<7:0>(v10501))
  t775 = (0x26 * extract<7:0>(v10501))
  t776 = (0x27 * extract<7:0>(v10501))
  t777 = (0x28 * extract<7:0>(v10501))
  t778 = (0x29 * extract<7:0>(v10501))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425b5d6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14221c046: mov rbp, rsp
    rbp = v2770;

    // 0x14221c050: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14221c05c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14221c064: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14221c08b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14221c09d: mov rsi, rcx
    rsi = v2841;

    // 0x14221c0b0: imul rdi, rdx
    rdi = v2861;

    // 0x14221c0e2: imul rsi, rdx
    rsi = v2930;

    // 0x14221c10b: mov r8, rdi
    r8 = v2991;

    // 0x14221c11b: mov rax, r10
    rax = v2837;

    // 0x14221c11e: mov rbx, r10
    rbx = v2837;

    // 0x14221c121: xor rbx, r11
    rbx = v3009;

    // 0x14221c128: mov rcx, rbx
    rcx = v3022;

    // 0x14221c12f: mov rsi, rbx
    rsi = v3022;

    // 0x14221c157: mov rbx, rax
    rbx = v3011;

    // 0x14221c15a: xor rbx, r11
    rbx = v3072;

    // 0x14221c161: mov rcx, rbx
    rcx = v3083;

    // 0x14221c168: mov r8, rbx
    r8 = v3083;

    // 0x14221c186: mov rbx, rax
    rbx = v3011;

    // 0x14221c189: xor rbx, r11
    rbx = v3130;

    // 0x14221c190: mov rcx, rbx
    rcx = v3141;

    // 0x14221c197: mov r15, rbx
    r15 = v3141;

    // 0x14221c1d4: or rbx, rcx
    rbx = v3172;

    // 0x14221c1e5: mov r15, rax
    r15 = v3011;

    // 0x14221c1e8: mov r13, rax
    r13 = v3011;

    // 0x14221c1ef: xor r15, rbx
    r15 = v3231;

    // 0x14221c1f6: mov rcx, r15
    rcx = v3255;

    // 0x14221c201: mov r12, r15
    r12 = v3255;

    // 0x14221c240: imul r10, rax
    r10 = v3053;

    // 0x14221c247: imul rsi, rdx
    rsi = v3367;

    // 0x14221c28f: mov r15, rdx
    r15 = v3436;

    // 0x14221c292: xor r15, rbx
    r15 = v3438;

    // 0x14221c299: mov rcx, r15
    rcx = v3449;

    // 0x14221c2a0: mov rdi, r15
    rdi = v3449;

    // 0x14221c2b4: mov r13, rdx
    r13 = v3436;

    // 0x14221c2b7: xor r13, r12
    r13 = v3478;

    // 0x14221c2be: mov rcx, r13
    rcx = v3489;

    // 0x14221c2c5: mov rax, r13
    rax = v3489;

    // 0x14221c2fb: mov r15, rdx
    r15 = v3436;

    // 0x14221c2fe: xor r15, rdi
    r15 = v3556;

    // 0x14221c305: mov rcx, r15
    rcx = v3578;

    // 0x14221c30c: mov r12, r15
    r12 = v3578;

    // 0x14221c333: or rcx, rbx
    rcx = v3549;

    // 0x14221c344: xor rdx, rbx
    rdx = v3661;

    // 0x14221c34b: mov rcx, rdx
    rcx = v3670;

    // 0x14221c352: mov r12, rdx
    r12 = v3670;

    // 0x14221c381: imul r10, rax
    r10 = v3428;

    // 0x14221c385: mov rax, r11
    rax = v3208;

    // 0x14221c3a5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3396;

    // 0x14221c3b0: add rax, rcx
    rax = v3797;

    // 0x14221c3c4: mov r12, r14
    r12 = v2807;

    // 0x14221c3e7: mov r11, qword ptr [rbp - 0x10]
    r11 = v2835;

    // 0x14221c3eb: imul rsi, r11
    rsi = v3860;

    // 0x14221c426: imul rdi, r13
    rdi = v3901;

    // 0x14221c434: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x14221c438: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14221c450: imul rax, rcx
    rax = t1;

    // 0x14221c45e: mov rdi, rax
    rdi = v3975;

    // 0x14221c461: xor rdi, rsi
    rdi = t2;

    // 0x14221c464: imul rdi, rsi
    rdi = t3;

    // 0x14221c468: mov rcx, rdi
    rcx = v3990;

    // 0x14221c46b: shr rcx, 0x3c
    rcx = t4;

    // 0x14221c46f: mov rdx, rdi
    rdx = v3990;

    // 0x14221c472: shr rdx, 0x20
    rdx = t5;

    // 0x14221c476: shr rdx, cl
    rdx = t6;

    // 0x14221c483: mov r10, rax
    r10 = v3975;

    // 0x14221c486: xor r10, r9
    r10 = t7;

    // 0x14221c489: imul r10, r9
    r10 = t8;

    // 0x14221c48d: mov rcx, r10
    rcx = v4030;

    // 0x14221c490: shr rcx, 0x3c
    rcx = t9;

    // 0x14221c494: mov rbx, r10
    rbx = v4030;

    // 0x14221c497: shr rbx, 0x20
    rbx = t10;

    // 0x14221c49b: shr rbx, cl
    rbx = t11;

    // 0x14221c49e: xor rdx, rdi
    rdx = t12;

    // 0x14221c4a1: imul rdx, rsi
    rdx = t13;

    // 0x14221c4a5: xor rbx, r10
    rbx = t14;

    // 0x14221c4a8: imul rbx, r9
    rbx = t15;

    // 0x14221c4ac: xor rbx, rdx
    rbx = t16;

    // 0x14221c4b9: add rsi, rbx
    rsi = t17;

    // 0x14221c4c6: mov r9, rax
    r9 = v3975;

    // 0x14221c4c9: xor r9, rdi
    r9 = t18;

    // 0x14221c4cc: imul r9, rdi
    r9 = t19;

    // 0x14221c4d0: mov rcx, r9
    rcx = v4109;

    // 0x14221c4d3: shr rcx, 0x3c
    rcx = t20;

    // 0x14221c4d7: mov r10, r9
    r10 = v4109;

    // 0x14221c4da: shr r10, 0x20
    r10 = t21;

    // 0x14221c4de: shr r10, cl
    r10 = t22;

    // 0x14221c4e1: xor r10, r9
    r10 = t23;

    // 0x14221c4e4: imul r10, rdi
    r10 = t24;

    // 0x14221c4e8: xor r10, rdx
    r10 = t25;

    // 0x14221c4f5: xor r9, r10
    r9 = t26;

    // 0x14221c502: mov r10, rax
    r10 = v3975;

    // 0x14221c50c: xor r10, rdi
    r10 = t27;

    // 0x14221c50f: imul r10, rdi
    r10 = t28;

    // 0x14221c513: mov rcx, r10
    rcx = v4187;

    // 0x14221c516: shr rcx, 0x3c
    rcx = t29;

    // 0x14221c51a: mov rbx, r10
    rbx = v4187;

    // 0x14221c51d: shr rbx, 0x20
    rbx = t30;

    // 0x14221c521: shr rbx, cl
    rbx = t31;

    // 0x14221c524: xor rbx, r10
    rbx = t32;

    // 0x14221c527: imul rbx, rdi
    rbx = t33;

    // 0x14221c52b: xor rbx, rdx
    rbx = t34;

    // 0x14221c538: xor rcx, rbx
    rcx = t35;

    // 0x14221c53d: or rcx, r9
    rcx = t36;

    // 0x14221c540: sete dil
    rdi = t37;

    // 0x14221c54e: mov r10, rax
    r10 = v3975;

    // 0x14221c551: xor r10, r9
    r10 = t38;

    // 0x14221c554: imul r10, r9
    r10 = t39;

    // 0x14221c558: mov rcx, r10
    rcx = v4270;

    // 0x14221c55b: shr rcx, 0x3c
    rcx = t40;

    // 0x14221c55f: mov rbx, r10
    rbx = v4270;

    // 0x14221c562: shr rbx, 0x20
    rbx = t41;

    // 0x14221c566: shr rbx, cl
    rbx = t42;

    // 0x14221c569: xor rbx, r10
    rbx = t43;

    // 0x14221c56c: imul rbx, r9
    rbx = t44;

    // 0x14221c570: xor rbx, rdx
    rbx = t45;

    // 0x14221c582: sete al
    rax = t46;

    // 0x14221c585: mov r10, rax
    r10 = v4334;

    // 0x14221c592: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3011;

    // 0x14221c596: mov r9, rbx
    r9 = v4340;

    // 0x14221c599: xor r9, rdx
    r9 = v4338;

    // 0x14221c5a0: mov rcx, r9
    rcx = v4351;

    // 0x14221c5a7: mov rax, r9
    rax = v4351;

    // 0x14221c5b1: and r10d, edi
    r10 = t47;

    // 0x14221c5c2: mov rcx, rax
    rcx = v4410;

    // 0x14221c5cc: imul rsi, r10
    rsi = t48;

    // 0x14221c5eb: sub rdx, rsi
    rdx = t49;

    // 0x14221c5ee: imul rdx, rax
    rdx = v4467;

    // 0x14221c5f2: add rdx, rsi
    rdx = t50;

    // 0x14221c5f5: sub rcx, rdx
    rcx = t51;

    // 0x14221c602: add r15, rcx
    r15 = t52;

    // 0x14221c60f: mov r14, rbx
    r14 = v4340;

    // 0x14221c612: mov r9, rbx
    r9 = v4340;

    // 0x14221c615: xor r9, r8
    r9 = v4505;

    // 0x14221c61c: mov rcx, r9
    rcx = v4518;

    // 0x14221c623: mov rdi, r9
    rdi = v4518;

    // 0x14221c637: xor rbx, r10
    rbx = v4547;

    // 0x14221c63e: mov rcx, rbx
    rcx = v4556;

    // 0x14221c645: mov rsi, rbx
    rsi = v4556;

    // 0x14221c677: mov r9, r14
    r9 = v4507;

    // 0x14221c67a: xor r9, rdi
    r9 = v4623;

    // 0x14221c681: mov rcx, r9
    rcx = v4634;

    // 0x14221c688: mov r10, r9
    r10 = v4634;

    // 0x14221c6a9: mov rax, qword ptr [rbp - 0x20]
    rax = v3327;

    // 0x14221c6ad: mov r10, r11
    r10 = v3868;

    // 0x14221c6b7: imul r15, rax
    r15 = v4497;

    // 0x14221c6cb: mov r8, r14
    r8 = v4507;

    // 0x14221c6ce: xor r8, rdi
    r8 = v4725;

    // 0x14221c6d5: mov rcx, r8
    rcx = v4736;

    // 0x14221c6dc: mov r9, r8
    r9 = v4736;

    // 0x14221c6ed: mov rax, r11
    rax = v3868;

    // 0x14221c70f: mov rbx, rcx
    rbx = v4808;

    // 0x14221c720: mov rdi, r14
    rdi = v4507;

    // 0x14221c723: xor rdi, rax
    rdi = v4828;

    // 0x14221c72a: mov rcx, rdi
    rcx = v4839;

    // 0x14221c731: mov r8, rdi
    r8 = v4839;

    // 0x14221c74c: add r15, rdx
    r15 = t53;

    // 0x14221c74f: mov rax, r8
    rax = v4879;

    // 0x14221c752: sub rax, r15
    rax = t54;

    // 0x14221c766: add r10, rax
    r10 = t55;

    // 0x14221c773: mov rax, r14
    rax = v4507;

    // 0x14221c776: xor rax, rsi
    rax = v4936;

    // 0x14221c77d: mov rcx, rax
    rcx = v4947;

    // 0x14221c784: mov rdx, rax
    rdx = v4947;

    // 0x14221c79b: mov r11, r14
    r11 = v4507;

    // 0x14221c79e: mov r8, r14
    r8 = v4507;

    // 0x14221c7a1: xor r8, rdi
    r8 = v4983;

    // 0x14221c7a8: mov rcx, r8
    rcx = v4996;

    // 0x14221c7af: mov r9, r8
    r9 = v4996;

    // 0x14221c7d1: mov rdi, r14
    rdi = v4507;

    // 0x14221c7d4: xor rdi, rsi
    rdi = v5047;

    // 0x14221c7db: mov rcx, rdi
    rcx = v5058;

    // 0x14221c7e2: mov r8, rdi
    r8 = v5058;

    // 0x14221c821: lea rdi, [r15 + r10]
    rdi = v4897;

    // 0x14221c82f: sub r8, rdi
    r8 = t56;

    // 0x14221c839: imul r8, rax
    r8 = v5151;

    // 0x14221c840: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x14221c844: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14221c84e: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14221c859: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14221c861: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x14221c865: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14221c870: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14221c87e: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14221c88c: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14221c897: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14221c8a2: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14221c8ba: mov rax, qword ptr [rbp - 0x30]
    rax = v2892;

    // 0x14221c8cc: mov rax, qword ptr [rbp - 0x58]
    rax = v2961;

    // 0x14221c8e9: mov rdx, r14
    rdx = v4507;

    // 0x14221c8ec: xor rdx, r10
    rdx = v5329;

    // 0x14221c8f3: mov rcx, rdx
    rcx = v5340;

    // 0x14221c8fa: mov rax, rdx
    rax = v5340;

    // 0x14221c90e: mov r15, qword ptr [rbp - 0x98]
    r15 = v3811;

    // 0x14221c915: mov r14, qword ptr [rbp - 0x90]
    r14 = v3939;

    // 0x14221c92a: mov r14, r13
    r14 = v3805;

    // 0x14221c955: xor r11, rax
    r11 = v5441;

    // 0x14221c95c: mov rcx, r11
    rcx = v5450;

    // 0x14221c963: mov r12, r11
    r12 = v5450;

    // 0x14221c977: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4897;

    // 0x14221c97e: sub r12, r10
    r12 = t57;

    // 0x14221c981: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5123;

    // 0x14221c988: sub r12, r11
    r12 = v5499;

    // 0x14221c98b: sub r12, r8
    r12 = t58;

    // 0x14221c998: add rax, r12
    rax = t59;

    // 0x14221c9a5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3436;

    // 0x14221c9a9: xor r9, rdx
    r9 = v5535;

    // 0x14221c9b0: mov rcx, r9
    rcx = v5546;

    // 0x14221c9b7: mov r13, r9
    r13 = v5546;

    // 0x14221c9c1: mov r12, qword ptr [rbp - 0x70]
    r12 = v3731;

    // 0x14221c9da: mov rcx, r13
    rcx = v5595;

    // 0x14221c9dd: sub rcx, r10
    rcx = t60;

    // 0x14221c9e0: sub rcx, r11
    rcx = v5615;

    // 0x14221c9eb: sub rcx, r8
    rcx = t61;

    // 0x14221c9ee: sub rcx, rax
    rcx = v5646;

    // 0x14221c9fb: add rdx, rcx
    rdx = t62;

    // 0x14221c9fe: add rdi, qword ptr [rbp - 0xc0]
    rdi = t63;

    // 0x14221ca05: add rdi, r8
    rdi = t64;

    // 0x14221ca08: add rdi, rax
    rdi = v5680;

    // 0x14221ca15: add rax, rdi
    rax = t65;

    // 0x14221ca18: imul rdx, r12
    rdx = v5664;

    // 0x14221ca20: add rax, rdx
    rax = t66;

    // 0x14221ca31: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2807;

    // 0x14221ca4b: mov r8, r13
    r8 = v5742;

    // 0x14221ca54: mov rdx, rbx
    rdx = v5308;

    // 0x14221ca5a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5198;

    // 0x14221ca61: sub r14, rdx
    r14 = v5789;

    // 0x14221ca64: mov r11, qword ptr [rbp - 0x28]
    r11 = v4381;

    // 0x14221ca68: mov rdi, r11
    rdi = v5799;

    // 0x14221ca6b: imul rdi, r14
    rdi = t67;

    // 0x14221ca6f: add rdx, rdi
    rdx = v5803;

    // 0x14221ca7b: xor rax, qword ptr [rbp - 0x40]
    rax = t68;

    // 0x14221ca7f: shr rax, cl
    rax = t69;

    // 0x14221ca82: sub rax, rdx
    rax = t70;

    // 0x14221ca85: mov r8, qword ptr [rbp - 0x38]
    r8 = v4447;

    // 0x14221ca89: imul rax, r8
    rax = v5846;

    // 0x14221ca8d: add rdi, rax
    rdi = t71;

    // 0x14221ca90: sub r14, rdi
    r14 = t72;

    // 0x14221ca93: sub rsi, rdx
    rsi = t73;

    // 0x14221ca96: lea rcx, [rdx + rax]
    rcx = t74;

    // 0x14221ca9a: sub rsi, rax
    rsi = t75;

    // 0x14221ca9d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4694;

    // 0x14221caa1: or rdx, qword ptr [rbp - 0x18]
    rdx = v5894;

    // 0x14221caa5: mov rax, r14
    rax = v5868;

    // 0x14221caa8: imul rax, rdx
    rax = v5903;

    // 0x14221cab0: add rcx, rax
    rcx = t76;

    // 0x14221cab3: sub rsi, rax
    rsi = t77;

    // 0x14221cab6: sub r14, rax
    r14 = t78;

    // 0x14221cab9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5159;

    // 0x14221cabd: imul rsi, rdi
    rsi = v5928;

    // 0x14221cac1: add rcx, rsi
    rcx = t79;

    // 0x14221cac4: sub r14, rsi
    r14 = t80;

    // 0x14221cac7: mov rax, r12
    rax = v5577;

    // 0x14221caca: or rax, r15
    rax = v5966;

    // 0x14221cacd: imul r14, rax
    r14 = v5958;

    // 0x14221cad1: mov rsi, rax
    rsi = v5968;

    // 0x14221cadb: add r14, rcx
    r14 = t81;

    // 0x14221cade: mov rcx, qword ptr [rbp - 8]
    rcx = v5211;

    // 0x14221cae2: mov r9, qword ptr [rbp - 0x78]
    r9 = v5278;

    // 0x14221cae6: sub rcx, r9
    rcx = t82;

    // 0x14221cae9: mov rax, rdx
    rax = v5896;

    // 0x14221caef: or rax, r11
    rax = t83;

    // 0x14221caf2: imul rax, rcx
    rax = t84;

    // 0x14221caf6: mov r8, rcx
    r8 = v6004;

    // 0x14221cb06: sub rcx, r9
    rcx = t85;

    // 0x14221cb09: sub rcx, rax
    rcx = t86;

    // 0x14221cb16: add rdx, rcx
    rdx = t87;

    // 0x14221cb19: lea rcx, [rax + r9]
    rcx = t88;

    // 0x14221cb1d: sub r8, rax
    r8 = t89;

    // 0x14221cb20: imul rdx, rdi
    rdx = v6061;

    // 0x14221cb24: add rcx, rdx
    rcx = t90;

    // 0x14221cb27: mov rax, r8
    rax = v6071;

    // 0x14221cb2a: sub rax, rdx
    rax = t91;

    // 0x14221cb2d: imul rax, rsi
    rax = v6093;

    // 0x14221cb31: add rax, rcx
    rax = t92;

    // 0x14221cb3a: mov r13, qword ptr [rbp - 0x80]
    r13 = v5226;

    // 0x14221cb3e: or ecx, r13d
    rcx = t93;

    // 0x14221cb41: lea r11d, [rbx + r13]
    r11 = t94;

    // 0x14221cb45: mov edi, r11d
    rdi = t94;

    // 0x14221cb56: and edi, r9d
    rdi = t95;

    // 0x14221cb5c: mov rcx, rbx
    rcx = v5308;

    // 0x14221cb5f: mov rax, rbx
    rax = v5308;

    // 0x14221cb6b: mov r10, r13
    r10 = v6126;

    // 0x14221cb6e: shr r10, 0x1f
    r10 = t96;

    // 0x14221cb72: lea r8d, [rcx + r10]
    r8 = t97;

    // 0x14221cb76: or ecx, r10d
    rcx = t98;

    // 0x14221cb7d: seta dl
    rdx = t99;

    // 0x14221cb85: seta sil
    rsi = t100;

    // 0x14221cb89: add r8d, edx
    r8 = t101;

    // 0x14221cb8c: mov r12d, r8d
    r12 = t101;

    // 0x14221cb8f: and r12d, r9d
    r12 = t102;

    // 0x14221cb92: sub r8d, ecx
    r8 = t103;

    // 0x14221cb95: sub r8d, esi
    r8 = t104;

    // 0x14221cb98: and r9d, r8d
    r9 = t105;

    // 0x14221cb9b: shl r8, 0x1f
    r8 = t106;

    // 0x14221cb9f: or r11, r8
    r11 = v6294;

    // 0x14221cba2: shr r13, 0x3e
    r13 = t107;

    // 0x14221cbad: or r15b, r13b
    r15 = t108;

    // 0x14221cbb3: seta dil
    rdi = t109;

    // 0x14221cbb7: add r10d, edx
    r10 = t110;

    // 0x14221cbc1: sete r8b
    r8 = t111;

    // 0x14221cbc5: and dl, r8b
    rdx = t112;

    // 0x14221cbc8: or dl, dil
    rdx = t113;

    // 0x14221cbce: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2673;

    // 0x14221cbd2: mov r8, qword ptr [rbp - 0x58]
    r8 = v5721;

    // 0x14221cbdd: mov r8, qword ptr [rbp - 8]
    r8 = v6105;

    // 0x14221cbe5: seta bl
    rbx = t114;

    // 0x14221cbe8: add ecx, esi
    rcx = t115;

    // 0x14221cbea: neg ecx
    rcx = t116;

    // 0x14221cbf2: sete cl
    rcx = t117;

    // 0x14221cbf5: add al, r13b
    rax = t108;

    // 0x14221cbf8: add al, dl
    rax = t118;

    // 0x14221cbfa: and sil, cl
    rsi = t119;

    // 0x14221cbfd: or sil, bl
    rsi = t120;

    // 0x14221cc00: add sil, r15b
    rsi = t121;

    // 0x14221cc03: sub al, sil
    rax = t122;

    // 0x14221cc10: and rcx, r11
    rcx = t123;

    // 0x14221cc13: movzx eax, al
    rax = t124;

    // 0x14221cc16: shl rax, 0x3e
    rax = t125;

    // 0x14221cc1a: or rcx, rax
    rcx = t126;

    // 0x14221cc27: imul r8, qword ptr [rbp - 0xa0]
    r8 = t127;

    // 0x14221cc2f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5239;

    // 0x14221cc36: sub rdx, rcx
    rdx = t128;

    // 0x14221cc39: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4447;

    // 0x14221cc3d: mov rax, rsi
    rax = v6538;

    // 0x14221cc40: mov r11, qword ptr [rbp - 0x10]
    r11 = v5159;

    // 0x14221cc47: or rax, qword ptr [rbp - 0x30]
    rax = v6544;

    // 0x14221cc4f: or rax, qword ptr [rbp - 0x70]
    rax = v6558;

    // 0x14221cc53: imul r8, rax
    r8 = v6524;

    // 0x14221cc5e: mov r12, qword ptr [rbp - 0x28]
    r12 = v4381;

    // 0x14221cc62: or rax, r12
    rax = t129;

    // 0x14221cc65: imul rax, rdx
    rax = t130;

    // 0x14221cc69: add rax, rcx
    rax = t131;

    // 0x14221cc7d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2807;

    // 0x14221ccae: mov r8d, dword ptr [rbp - 0x40]
    r8 = t132;

    // 0x14221ccb2: xor r8, rdx
    r8 = t133;

    // 0x14221ccb5: and r8, rcx
    r8 = t134;

    // 0x14221ccb8: mov rax, qword ptr [rbp - 0xa8]
    rax = v5291;

    // 0x14221ccbf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5314;

    // 0x14221ccc6: sub rax, rcx
    rax = v6676;

    // 0x14221ccd0: mov rdx, r12
    rdx = v6587;

    // 0x14221ccd3: imul rdx, rax
    rdx = t135;

    // 0x14221ccde: lea rax, [rcx + rdx]
    rax = v6701;

    // 0x14221cce6: sub r8, rax
    r8 = t136;

    // 0x14221cce9: imul r8, rsi
    r8 = v6729;

    // 0x14221ccf1: mov rax, rsi
    rax = v6538;

    // 0x14221cd05: imul rdx, r12
    rdx = t137;

    // 0x14221cd17: add rcx, rdx
    rcx = t138;

    // 0x14221cd1a: imul rcx, rsi
    rcx = v6781;

    // 0x14221cd30: mov r8, qword ptr [rbp - 0x50]
    r8 = v3011;

    // 0x14221cd46: mov rsi, rax
    rsi = v6814;

    // 0x14221cd4d: add rsi, rdx
    rsi = v6810;

    // 0x14221cd66: add r15, rax
    r15 = v6845;

    // 0x14221cd6d: add rbx, rax
    rbx = v6845;

    // 0x14221cd7a: mov rdx, r8
    rdx = v6808;

    // 0x14221cd7d: xor rdx, rax
    rdx = v6875;

    // 0x14221cd84: mov rcx, rdx
    rcx = v6886;

    // 0x14221cd8b: mov rsi, rdx
    rsi = v6886;

    // 0x14221cda2: xor r8, rdx
    r8 = v6922;

    // 0x14221cda9: mov rcx, r8
    rcx = v6931;

    // 0x14221cdb0: mov rdi, r8
    rdi = v6931;

    // 0x14221cddf: mov rcx, rax
    rcx = v6984;

    // 0x14221cde6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5252;

    // 0x14221cded: sub rcx, rdx
    rcx = t139;

    // 0x14221cdfa: add r14, rcx
    r14 = t140;

    // 0x14221cdfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v4694;

    // 0x14221ce01: imul r14, r10
    r14 = v7011;

    // 0x14221ce05: add r14, rdx
    r14 = t141;

    // 0x14221ce08: sub rax, r14
    rax = t142;

    // 0x14221ce15: add r13, rax
    r13 = t143;

    // 0x14221ce2f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3436;

    // 0x14221ce33: mov rsi, rdx
    rsi = v7062;

    // 0x14221ce36: xor rsi, rax
    rsi = v7060;

    // 0x14221ce3d: mov rcx, rsi
    rcx = v7073;

    // 0x14221ce44: mov r8, rsi
    r8 = v7073;

    // 0x14221ce5f: xor rdx, rax
    rdx = v7113;

    // 0x14221ce66: mov rcx, rdx
    rcx = v7122;

    // 0x14221ce6d: mov rsi, rdx
    rsi = v7122;

    // 0x14221ce8e: mov r8, qword ptr [rbp - 0x18]
    r8 = v4808;

    // 0x14221ce96: mov r9, rdi
    r9 = v7053;

    // 0x14221ce99: sub r9, r14
    r9 = t144;

    // 0x14221ce9c: sub r9, r13
    r9 = v7186;

    // 0x14221cea9: add r9, rax
    r9 = t145;

    // 0x14221ceac: imul r9, r11
    r9 = v7204;

    // 0x14221ceb0: mov rcx, rdx
    rcx = v7171;

    // 0x14221ceb3: sub rcx, r14
    rcx = t146;

    // 0x14221ceb6: sub rcx, r13
    rcx = v7218;

    // 0x14221ceb9: sub rcx, r9
    rcx = t147;

    // 0x14221cec6: add r12, rcx
    r12 = t148;

    // 0x14221cec9: mov r11, qword ptr [rbp - 0x80]
    r11 = v6764;

    // 0x14221cecd: sub r11, qword ptr [rbp - 8]
    r11 = t149;

    // 0x14221cedb: add rax, r11
    rax = t150;

    // 0x14221cede: imul rax, r10
    rax = v7264;

    // 0x14221ceef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4381;

    // 0x14221cefd: imul rcx, rsi
    rcx = t151;

    // 0x14221cf01: sub r11, rax
    r11 = t152;

    // 0x14221cf0e: add rax, r11
    rax = t153;

    // 0x14221cf19: sub r11, rax
    r11 = v7303;

    // 0x14221cf1c: mov rax, rsi
    rax = v7297;

    // 0x14221cf1f: add rax, r11
    rax = t154;

    // 0x14221cf22: mov r8, qword ptr [rbp - 0x10]
    r8 = v5159;

    // 0x14221cf26: imul rax, r8
    rax = v7346;

    // 0x14221cf2e: sub r11, rax
    r11 = t155;

    // 0x14221cf3b: add rax, r11
    rax = t156;

    // 0x14221cf3e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5434;

    // 0x14221cf4a: or rsi, qword ptr [rbp - 0x18]
    rsi = v4808;

    // 0x14221cf4e: or rsi, r8
    rsi = v7354;

    // 0x14221cf51: sub rbx, r10
    rbx = v6867;

    // 0x14221cf58: mov rax, qword ptr [rbp - 0x38]
    rax = v6826;

    // 0x14221cf5c: add rax, r10
    rax = v7287;

    // 0x14221cf5f: sub r15, r10
    r15 = v6855;

    // 0x14221cf62: add rax, rbx
    rax = v7428;

    // 0x14221cf65: sub r15, rbx
    r15 = v7442;

    // 0x14221cf68: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5577;

    // 0x14221cf70: add r15, rax
    r15 = v7450;

    // 0x14221cf73: mov r8, qword ptr [rbp - 0x68]
    r8 = v2673;

    // 0x14221cf8c: sub rdx, r14
    rdx = t157;

    // 0x14221cf8f: lea rax, [r14 + r13]
    rax = v7025;

    // 0x14221cf93: sub rdx, r13
    rdx = v7499;

    // 0x14221cf96: add rax, r9
    rax = t158;

    // 0x14221cf99: sub rdx, r9
    rdx = t159;

    // 0x14221cf9c: add rax, r12
    rax = v7517;

    // 0x14221cf9f: sub rdx, r12
    rdx = v7525;

    // 0x14221cfac: add rsi, rdx
    rsi = t160;

    // 0x14221cfaf: imul rsi, rbx
    rsi = v7551;

    // 0x14221cfb3: add rsi, rax
    rsi = t161;

    // 0x14221cfbd: mov rax, qword ptr [rbp - 0xa0]
    rax = v6572;

    // 0x14221cfc4: add rax, qword ptr [rbp - 0x108]
    rax = t162;

    // 0x14221cfd2: mov r9, r8
    r9 = v7480;

    // 0x14221cfd5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6701;

    // 0x14221cfdc: mov r8, qword ptr [rbp - 0x78]
    r8 = v6737;

    // 0x14221cfe0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6680;

    // 0x14221cfe7: sub rdx, rsi
    rdx = t163;

    // 0x14221cfea: sub rdx, r8
    rdx = t164;

    // 0x14221cfed: sub rdi, qword ptr [rbp - 0xb8]
    rdi = v7053;

    // 0x14221cff4: sub rdi, r8
    rdi = t165;

    // 0x14221cff7: sub rdi, rsi
    rdi = t166;

    // 0x14221cffa: mov rax, qword ptr [rbp - 0x48]
    rax = v5896;

    // 0x14221cffe: imul rax, rdx
    rax = v7619;

    // 0x14221d002: sub rdi, rax
    rdi = t167;

    // 0x14221d00f: add rdi, rsi
    rdi = t168;

    // 0x14221d012: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7667;

    // 0x14221d017: sub rdx, rax
    rdx = t169;

    // 0x14221d01a: sub rdx, rdi
    rdx = t170;

    // 0x14221d01d: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7687;

    // 0x14221d025: mov rsi, r8
    rsi = v7607;

    // 0x14221d028: add rsi, qword ptr [rbp - 0x40]
    rsi = t171;

    // 0x14221d02c: add rsi, rax
    rsi = t172;

    // 0x14221d02f: add rsi, rdi
    rsi = t173;

    // 0x14221d032: add rsi, rdx
    rsi = t174;

    // 0x14221d03c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4410;

    // 0x14221d043: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4879;

    // 0x14221d05f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5595;

    // 0x14221d069: sub rdx, rax
    rdx = v7772;

    // 0x14221d06c: mov rdi, rdx
    rdi = v7780;

    // 0x14221d083: add rsi, rax
    rsi = v7800;

    // 0x14221d097: add rax, rdx
    rax = v7818;

    // 0x14221d0a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7391;

    // 0x14221d0a5: sub r11, rsi
    r11 = v7371;

    // 0x14221d0b2: add r11, rdx
    r11 = t175;

    // 0x14221d0b5: imul r11, rbx
    r11 = v7861;

    // 0x14221d0b9: add rcx, qword ptr [rbp - 0xc8]
    rcx = t176;

    // 0x14221d0c0: add rcx, qword ptr [rbp - 8]
    rcx = t177;

    // 0x14221d0c4: add rcx, qword ptr [rbp - 0x60]
    rcx = t178;

    // 0x14221d0c8: add rcx, qword ptr [rbp - 0x20]
    rcx = v7889;

    // 0x14221d0cc: add rcx, qword ptr [rbp - 0x28]
    rcx = t179;

    // 0x14221d0d0: add rcx, rsi
    rcx = v7905;

    // 0x14221d0d3: add rcx, r11
    rcx = t180;

    // 0x14221d0e0: add rax, rcx
    rax = t181;

    // 0x14221d0e3: add rax, qword ptr [rbp - 0x58]
    rax = t182;

    // 0x14221d0e7: mov r12, r9
    r12 = v7603;

    // 0x14221d0f1: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v7962;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140232169: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7830;

    // 0x1402321a3: mov rax, rdx
    rax = v7999;

    // 0x1402321ad: mov rdx, rsi
    rdx = v7997;

    // 0x1402321b0: mov rdi, rsi
    rdi = v7997;

    // 0x14023222e: imul rdx, r13
    rdx = v8162;

    // 0x140232256: mov r11, rax
    r11 = v8043;

    // 0x14023227d: imul rsi, r13
    rsi = v8242;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7472;

    // 0x14023229a: mov rdi, rdx
    rdi = v8291;

    // 0x14023229d: xor rdi, r9
    rdi = v8293;

    // 0x1402322a4: mov rcx, rdi
    rcx = v8304;

    // 0x1402322ab: mov rsi, rdi
    rsi = v8304;

    // 0x1402322bf: mov rax, rdx
    rax = v8291;

    // 0x1402322c2: xor rax, r8
    rax = v8333;

    // 0x1402322c9: mov rcx, rax
    rcx = v8344;

    // 0x1402322d0: mov r14, rax
    r14 = v8344;

    // 0x1402322e8: mov rax, r14
    rax = v8391;

    // 0x1402322f5: mov r14, rdx
    r14 = v8291;

    // 0x1402322f8: mov r8, rdx
    r8 = v8291;

    // 0x1402322fb: xor r8, rdi
    r8 = v8397;

    // 0x140232302: mov rcx, r8
    rcx = v8410;

    // 0x140232309: mov rdx, r8
    rdx = v8410;

    // 0x140232327: mov r8, r14
    r8 = v8399;

    // 0x14023232a: mov rdi, r14
    rdi = v8399;

    // 0x140232334: xor r8, r9
    r8 = v8457;

    // 0x14023233b: mov rcx, r8
    rcx = v8481;

    // 0x140232342: mov r14, r8
    r14 = v8481;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t183;

    // 0x140232383: imul r10, r13
    r10 = v8080;

    // 0x140232387: imul r15, r13
    r15 = v8126;

    // 0x140232395: mov r9, r12
    r9 = v7947;

    // 0x1402323b7: xor rdi, r8
    rdi = v8629;

    // 0x1402323be: mov rcx, rdi
    rcx = v8638;

    // 0x1402323c5: mov r13, rdi
    r13 = v8638;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v6383;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v5992;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v6407;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v6600;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v7563;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v7584;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v7725;

    // 0x14023246c: mov r10, rcx
    r10 = v8835;

    // 0x14023247d: mov rsi, rdi
    rsi = v8829;

    // 0x140232480: xor rsi, rdx
    rsi = v8855;

    // 0x140232487: mov rcx, rsi
    rcx = v8866;

    // 0x14023248e: mov r13, rsi
    r13 = v8866;

    // 0x1402324a2: mov r14, rdi
    r14 = v8829;

    // 0x1402324a5: xor r14, rbx
    r14 = v8895;

    // 0x1402324ac: mov rcx, r14
    rcx = v8906;

    // 0x1402324b3: mov r15, r14
    r15 = v8906;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v8032;

    // 0x1402324e3: sub rdx, r12
    rdx = v8972;

    // 0x1402324ed: imul rdx, rax
    rdx = v8974;

    // 0x140232514: mov r15, rdi
    r15 = v8829;

    // 0x140232517: mov rbx, rdi
    rbx = v8829;

    // 0x14023251a: xor rbx, r11
    rbx = v9032;

    // 0x140232521: mov rcx, rbx
    rcx = v9045;

    // 0x140232528: mov r14, rbx
    r14 = v9045;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v8182;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8272;

    // 0x140232577: mov r10, r15
    r10 = v9034;

    // 0x14023257e: xor r10, rbx
    r10 = v9144;

    // 0x140232585: mov rcx, r10
    rcx = v9166;

    // 0x14023258c: mov r14, r10
    r14 = v9166;

    // 0x1402325c6: xor r15, r14
    r15 = v9243;

    // 0x1402325cd: mov rcx, r15
    rcx = v9252;

    // 0x1402325d4: mov r10, r15
    r10 = v9252;

    // 0x1402325ea: mov rcx, r10
    rcx = v9299;

    // 0x1402325ed: sub rcx, r12
    rcx = v9306;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v8706;

    // 0x140232604: add r12, rdx
    r12 = t184;

    // 0x140232611: add rax, r12
    rax = t185;

    // 0x140232618: add rax, rsi
    rax = v9352;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8734;

    // 0x140232623: sub r8, rsi
    r8 = t186;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8043;

    // 0x140232630: mov rdx, r9
    rdx = v8827;

    // 0x14023263b: add r8, rsi
    r8 = v9383;

    // 0x14023264c: sub rdx, r8
    rdx = t187;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v8982;

    // 0x140232653: imul rdx, r11
    rdx = v9437;

    // 0x140232657: sub rcx, r8
    rcx = t187;

    // 0x14023265a: add r8, rdx
    r8 = t188;

    // 0x14023265d: sub rcx, rdx
    rcx = t189;

    // 0x140232664: add rcx, r8
    rcx = v9459;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v8601;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8799;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v8721;

    // 0x14023267c: sub rcx, rax
    rcx = t190;

    // 0x14023267f: mov r13, rbx
    r13 = v9281;

    // 0x140232682: or r13, r11
    r13 = v9445;

    // 0x140232685: imul rcx, r13
    rcx = v9515;

    // 0x140232689: add rcx, rax
    rcx = t191;

    // 0x14023268c: mov rsi, r9
    rsi = v8827;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v8747;

    // 0x140232693: or rsi, rax
    rsi = v9546;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v9546;

    // 0x14023269a: mov rdi, rdx
    rdi = v9555;

    // 0x1402326aa: mov r8, rax
    r8 = v9546;

    // 0x1402326ad: and r8, rsi
    r8 = t192;

    // 0x1402326b0: and rdi, rsi
    rdi = t193;

    // 0x1402326b3: mov r14, rax
    r14 = v9546;

    // 0x1402326b6: shr r14, 0x24
    r14 = t194;

    // 0x1402326c1: or r15d, r14d
    r15 = t195;

    // 0x1402326c7: adc r9d, r14d
    r9 = t196;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t197;

    // 0x1402326d8: shl r9, 0x24
    r9 = t198;

    // 0x1402326dc: or r9, rdx
    r9 = v9663;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8043;

    // 0x1402326e8: sub rax, r9
    rax = t199;

    // 0x1402326f1: or rdx, rbx
    rdx = v9281;

    // 0x1402326f8: add rdx, r9
    rdx = v9670;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7984;

    // 0x14023271c: add rdx, rsi
    rdx = v9737;

    // 0x140232731: imul rdx, r9
    rdx = t200;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8760;

    // 0x14023273c: sub r9, rsi
    r9 = t201;

    // 0x14023273f: imul r9, r11
    r9 = v9774;

    // 0x140232743: sub rdx, rsi
    rdx = t202;

    // 0x140232746: add rsi, r9
    rsi = t203;

    // 0x140232749: sub rdx, r9
    rdx = t204;

    // 0x140232750: add rdx, rsi
    rdx = v9794;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v8399;

    // 0x140232774: add rax, r14
    rax = v9835;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v8835;

    // 0x14023279b: add rax, rdx
    rax = v9872;

    // 0x14023279e: imul rax, r11
    rax = v9874;

    // 0x1402327a2: mov rsi, r11
    rsi = v9445;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v8773;

    // 0x1402327ac: imul rsi, r11
    rsi = v9888;

    // 0x1402327ba: imul rdi, rsi
    rdi = t205;

    // 0x1402327be: add rdi, r11
    rdi = t206;

    // 0x1402327cb: imul r8, r11
    r8 = t207;

    // 0x1402327d9: imul r11, rsi
    r11 = t208;

    // 0x1402327dd: add r11, r8
    r11 = t209;

    // 0x1402327e4: add r11, rdi
    r11 = v9900;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8786;

    // 0x1402327f9: sub rdi, rsi
    rdi = v9953;

    // 0x1402327fc: imul rdi, r13
    rdi = v9955;

    // 0x140232800: add rdi, rsi
    rdi = v9963;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8546;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8812;

    // 0x140232819: sub r11, rsi
    r11 = t210;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9034;

    // 0x140232824: sub rdi, rsi
    rdi = t211;

    // 0x140232827: add rsi, r11
    rsi = v9986;

    // 0x14023282a: sub rdi, r11
    rdi = v10004;

    // 0x14023282d: imul rdi, r13
    rdi = v10020;

    // 0x140232831: add rdi, rsi
    rdi = t212;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8706;

    // 0x14023284a: add rcx, rdi
    rcx = t213;

    // 0x14023284d: add rcx, qword ptr [rbp - 0xc0]
    rcx = t214;

    // 0x14023286a: sub esi, ecx
    rsi = t215;

    // 0x140232870: add esi, ecx
    rsi = t216;

    // 0x14023287a: shr rcx, 0x20
    rcx = t217;

    // 0x140232883: sub esi, ecx
    rsi = t218;

    // 0x140232889: add esi, ecx
    rsi = t219;

    // 0x1402328af: add rcx, rdi
    rcx = t220;

    // 0x1402328b2: add rcx, r10
    rcx = t221;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v7997;

    // 0x1402328e9: add rcx, rsi
    rcx = v10243;

    // 0x1402328ec: add rcx, qword ptr [rbp - 0x78]
    rcx = t222;

    // 0x1402328fa: add rax, rcx
    rax = t223;

    // 0x140232904: pop rbp
    rbp = v7957;

    // 0x140464527: mov rsp, r12
    rsp = v9487;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9479;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9536;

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
    rsi = v9716;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9814;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9845;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9932;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9967;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10032;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10309;

    // 0x14014ff7b: mov rax, rcx
    rax = v10303;

    // 0x14014ff88: mov r10, rsi
    r10 = v10437;

    // 0x14014ff8b: imul r10, r8
    r10 = t224;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10445;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t225;

    // 0x14014ff96: mov rcx, r10
    rcx = v10445;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t226;

    // 0x14014ff9d: shr rbx, cl
    rbx = t227;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10359;

    // 0x14014ffa3: xor rbx, r10
    rbx = t228;

    // 0x14014ffa6: imul rbx, r8
    rbx = t229;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t230;

    // 0x14014ffad: shl rax, 0x30
    rax = t231;

    // 0x14014ffb1: or rax, r9
    rax = t232;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t233;

    // 0x14014ffc9: neg rcx
    rcx = t234;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t235;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t236;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t237;

    // 0x14014fff8: imul rdx, rbx
    rdx = t238;

    // 0x140150003: sub r9, rdx
    r9 = t239;

    // 0x140150006: mov rdx, rax
    rdx = v10501;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x14041d377: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425b5d7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425b5d8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14221c045: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14221c058: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14221c085: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8da4ea38dd72a174;

    // 0x14221c0b7: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14221c0c1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2892;

    // 0x14221c0e6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x14221c0f0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2961;

    // 0x14221c1eb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3011;

    // 0x14221c1fd: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14221c21f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221c22c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3327;

    // 0x14221c257: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x207b3c495dc68aa0;

    // 0x14221c25d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3396;

    // 0x14221c2f7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3436;

    // 0x14221c320: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3536;

    // 0x14221c370: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221c37d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3731;

    // 0x14221c3b3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3811;

    // 0x14221c42d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3939;

    // 0x14221c43f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t324;
    *(uint8_t*)0x7fff001fed96 = t325;
    *(uint8_t*)0x7fff001fed95 = t326;
    *(uint8_t*)0x7fff001fed94 = t327;
    *(uint8_t*)0x7fff001fed93 = t328;
    *(uint8_t*)0x7fff001fed92 = t329;
    *(uint8_t*)0x7fff001fed91 = t330;
    *(uint64_t*)0x7fff001fed90 = v3960;

    // 0x14221c505: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t331;
    *(uint8_t*)0x7fff001fed2e = t332;
    *(uint8_t*)0x7fff001fed2d = t333;
    *(uint8_t*)0x7fff001fed2c = t334;
    *(uint8_t*)0x7fff001fed2b = t335;
    *(uint8_t*)0x7fff001fed2a = t336;
    *(uint8_t*)0x7fff001fed29 = t337;
    *(uint64_t*)0x7fff001fed28 = v3975;

    // 0x14221c57f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x14221c5b1: and r10d, edi
    *(bytes<0>*)<sym> = t339;

    // 0x14221c5b4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v4381;

    // 0x14221c5c5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfa;
    *(uint8_t*)0x7fff001fed36 = 0x27;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0x69;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0x5;
    *(uint8_t*)0x7fff001fed31 = 0xa8;
    *(uint64_t*)0x7fff001fed30 = v4410;

    // 0x14221c5d3: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x14221c5dd: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4447;

    // 0x14221c6b3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4694;

    // 0x14221c6ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd4b5f701a66bd77;

    // 0x14221c712: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4808;

    // 0x14221c745: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x8;
    *(uint8_t*)0x7fff001fed3e = 0x63;
    *(uint8_t*)0x7fff001fed3d = 0x93;
    *(uint8_t*)0x7fff001fed3c = 0xb8;
    *(uint8_t*)0x7fff001fed3b = 0x3d;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v4879;

    // 0x14221c755: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t347;
    *(uint8_t*)0x7fff001fed66 = t348;
    *(uint8_t*)0x7fff001fed65 = t349;
    *(uint8_t*)0x7fff001fed64 = t350;
    *(uint8_t*)0x7fff001fed63 = t351;
    *(uint8_t*)0x7fff001fed62 = t352;
    *(uint8_t*)0x7fff001fed61 = t353;
    *(uint64_t*)0x7fff001fed60 = v4897;

    // 0x14221c814: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5123;

    // 0x14221c835: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5159;

    // 0x14221c847: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5185;

    // 0x14221c852: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v5198;

    // 0x14221c85d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2d = t363;
    *(uint8_t*)0x7fff001fee2c = t364;
    *(uint8_t*)0x7fff001fee2b = t365;
    *(uint8_t*)0x7fff001fee2a = t366;
    *(uint8_t*)0x7fff001fee29 = t367;
    *(uint64_t*)0x7fff001fee28 = v5211;

    // 0x14221c86c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t368;
    *(uint8_t*)0x7fff001fedb6 = t369;
    *(uint8_t*)0x7fff001fedb5 = t370;
    *(uint8_t*)0x7fff001fedb4 = t371;
    *(uint8_t*)0x7fff001fedb3 = t372;
    *(uint8_t*)0x7fff001fedb2 = t373;
    *(uint8_t*)0x7fff001fedb1 = t374;
    *(uint64_t*)0x7fff001fedb0 = v5226;

    // 0x14221c877: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t375;
    *(uint8_t*)0x7fff001fedae = t376;
    *(uint8_t*)0x7fff001fedad = t377;
    *(uint8_t*)0x7fff001fedac = t378;
    *(uint8_t*)0x7fff001fedab = t379;
    *(uint8_t*)0x7fff001fedaa = t380;
    *(uint8_t*)0x7fff001feda9 = t381;
    *(uint64_t*)0x7fff001feda8 = v5239;

    // 0x14221c885: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v5252;

    // 0x14221c893: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
    *(uint64_t*)0x7fff001fedf0 = v5265;

    // 0x14221c89e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v5278;

    // 0x14221c8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t403;
    *(uint8_t*)0x7fff001fed8e = t404;
    *(uint8_t*)0x7fff001fed8d = t405;
    *(uint8_t*)0x7fff001fed8c = t406;
    *(uint8_t*)0x7fff001fed8b = t407;
    *(uint8_t*)0x7fff001fed8a = t408;
    *(uint8_t*)0x7fff001fed89 = t409;
    *(uint64_t*)0x7fff001fed88 = v5291;

    // 0x14221c8d4: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5314;

    // 0x14221c91c: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x25;
    *(uint8_t*)0x7fff001fed21 = 0xc0;
    *(uint64_t*)0x7fff001fed20 = v5373;

    // 0x14221c93d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfae407d5124d98f2;

    // 0x14221c9d3: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v5595;

    // 0x14221c9e3: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v5434;

    // 0x14221ca1c: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v5577;

    // 0x14221ca23: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t410;
    *(uint8_t*)0x7fff001fedde = t411;
    *(uint8_t*)0x7fff001feddd = t412;
    *(uint8_t*)0x7fff001feddc = t413;
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint64_t*)0x7fff001fedd8 = v5721;

    // 0x14221caac: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5896;

    // 0x14221cad4: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5968;

    // 0x14221cb34: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t417;
    *(uint8_t*)0x7fff001fee2e = t418;
    *(uint8_t*)0x7fff001fee2d = t419;
    *(uint8_t*)0x7fff001fee2c = t420;
    *(uint8_t*)0x7fff001fee2b = t421;
    *(uint8_t*)0x7fff001fee2a = t422;
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint64_t*)0x7fff001fee28 = v6105;

    // 0x14221cb3e: or ecx, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x14221cb41: lea r11d, [rbx + r13]
    *(bytes<0>*)<sym> = t424;

    // 0x14221cb56: and edi, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x14221cb72: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t426;

    // 0x14221cb76: or ecx, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x14221cb7b: cmp esi, edi
    *(bytes<0>*)<sym> = t427;

    // 0x14221cb82: cmp r11d, edi
    *(bytes<0>*)<sym> = t427;

    // 0x14221cb89: add r8d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14221cb8f: and r12d, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x14221cb92: sub r8d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x14221cb95: sub r8d, esi
    *(bytes<0>*)<sym> = t431;

    // 0x14221cb98: and r9d, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x14221cbb0: cmp ebx, r12d
    *(bytes<0>*)<sym> = t433;

    // 0x14221cbb7: add r10d, edx
    *(bytes<0>*)<sym> = t434;

    // 0x14221cbba: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t435;

    // 0x14221cbcb: cmp r9d, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x14221cbd6: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6383;

    // 0x14221cbd9: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v5992;

    // 0x14221cbe1: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v6407;

    // 0x14221cbe8: add ecx, esi
    *(bytes<0>*)<sym> = t458;

    // 0x14221cbea: neg ecx
    *(bytes<0>*)<sym> = t459;

    // 0x14221cbec: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t460;

    // 0x14221cc13: movzx eax, al
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14221cc57: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t463;
    *(uint8_t*)0x7fff001fed96 = t464;
    *(uint8_t*)0x7fff001fed95 = t465;
    *(uint8_t*)0x7fff001fed94 = t466;
    *(uint8_t*)0x7fff001fed93 = t467;
    *(uint8_t*)0x7fff001fed92 = t468;
    *(uint8_t*)0x7fff001fed91 = t469;
    *(uint64_t*)0x7fff001fed90 = v6572;

    // 0x14221cc6c: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v6600;

    // 0x14221ccae: mov r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t477;

    // 0x14221ccc9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v6680;

    // 0x14221ccd7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v6701;

    // 0x14221cce2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v6716;

    // 0x14221cced: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v6737;

    // 0x14221cd09: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t506;
    *(uint8_t*)0x7fff001fedb6 = t507;
    *(uint8_t*)0x7fff001fedb5 = t508;
    *(uint8_t*)0x7fff001fedb4 = t509;
    *(uint8_t*)0x7fff001fedb3 = t510;
    *(uint8_t*)0x7fff001fedb2 = t511;
    *(uint8_t*)0x7fff001fedb1 = t512;
    *(uint64_t*)0x7fff001fedb0 = v6764;

    // 0x14221cd1e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t513;
    *(uint8_t*)0x7fff001fee2e = t514;
    *(uint8_t*)0x7fff001fee2d = t515;
    *(uint8_t*)0x7fff001fee2c = t516;
    *(uint8_t*)0x7fff001fee2b = t517;
    *(uint8_t*)0x7fff001fee2a = t518;
    *(uint8_t*)0x7fff001fee29 = t519;
    *(uint64_t*)0x7fff001fee28 = v6789;

    // 0x14221cd50: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6826;

    // 0x14221cee2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t520;
    *(uint8_t*)0x7fff001fedd6 = t521;
    *(uint8_t*)0x7fff001fedd5 = t522;
    *(uint8_t*)0x7fff001fedd4 = t523;
    *(uint8_t*)0x7fff001fedd3 = t524;
    *(uint8_t*)0x7fff001fedd2 = t525;
    *(uint8_t*)0x7fff001fedd1 = t526;
    *(uint64_t*)0x7fff001fedd0 = v7272;

    // 0x14221cf15: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7321;

    // 0x14221cf2a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t527;
    *(uint8_t*)0x7fff001fee0e = t528;
    *(uint8_t*)0x7fff001fee0d = t529;
    *(uint8_t*)0x7fff001fee0c = t530;
    *(uint8_t*)0x7fff001fee0b = t531;
    *(uint8_t*)0x7fff001fee0a = t532;
    *(uint8_t*)0x7fff001fee09 = t533;
    *(uint64_t*)0x7fff001fee08 = v7356;

    // 0x14221cf46: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7391;

    // 0x14221cf77: mov qword ptr [r8 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v7472;

    // 0x14221cfb6: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t534;
    *(uint8_t*)0x7fff001fef46 = t535;
    *(uint8_t*)0x7fff001fef45 = t536;
    *(uint8_t*)0x7fff001fef44 = t537;
    *(uint8_t*)0x7fff001fef43 = t538;
    *(uint8_t*)0x7fff001fef42 = t539;
    *(uint8_t*)0x7fff001fef41 = t540;
    *(uint64_t*)0x7fff001fef40 = v7563;

    // 0x14221cfcb: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v7584;

    // 0x14221d035: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v7725;

    // 0x14221d09a: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7830;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t555;
    *(uint8_t*)0x7fff001fee36 = t556;
    *(uint8_t*)0x7fff001fee35 = t557;
    *(uint8_t*)0x7fff001fee34 = t558;
    *(uint8_t*)0x7fff001fee33 = t559;
    *(uint8_t*)0x7fff001fee32 = t560;
    *(uint8_t*)0x7fff001fee31 = t561;
    *(uint64_t*)0x7fff001fee30 = v7957;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7984;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce561;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce562;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v7997;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v8182;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0x6c;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x44;
    *(uint64_t*)0x7fff001fee08 = v8043;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v8272;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8399;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t562;
    *(uint8_t*)0x7fff001fed7e = t563;
    *(uint8_t*)0x7fff001fed7d = t564;
    *(uint8_t*)0x7fff001fed7c = t565;
    *(uint8_t*)0x7fff001fed7b = t566;
    *(uint8_t*)0x7fff001fed7a = t567;
    *(uint8_t*)0x7fff001fed79 = t568;
    *(uint64_t*)0x7fff001fed78 = v8546;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8032;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v8583;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8601;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t569;
    *(uint8_t*)0x7fff001fedf6 = t570;
    *(uint8_t*)0x7fff001fedf5 = t571;
    *(uint8_t*)0x7fff001fedf4 = t572;
    *(uint8_t*)0x7fff001fedf3 = t573;
    *(uint8_t*)0x7fff001fedf2 = t574;
    *(uint8_t*)0x7fff001fedf1 = t575;
    *(uint64_t*)0x7fff001fedf0 = v8706;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t576;
    *(uint8_t*)0x7fff001fedce = t577;
    *(uint8_t*)0x7fff001fedcd = t578;
    *(uint8_t*)0x7fff001fedcc = t579;
    *(uint8_t*)0x7fff001fedcb = t580;
    *(uint8_t*)0x7fff001fedca = t581;
    *(uint8_t*)0x7fff001fedc9 = t582;
    *(uint64_t*)0x7fff001fedc8 = v8721;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t583;
    *(uint8_t*)0x7fff001fede6 = t584;
    *(uint8_t*)0x7fff001fede5 = t585;
    *(uint8_t*)0x7fff001fede4 = t586;
    *(uint8_t*)0x7fff001fede3 = t587;
    *(uint8_t*)0x7fff001fede2 = t588;
    *(uint8_t*)0x7fff001fede1 = t589;
    *(uint64_t*)0x7fff001fede0 = v8734;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t590;
    *(uint8_t*)0x7fff001fedc6 = t591;
    *(uint8_t*)0x7fff001fedc5 = t592;
    *(uint8_t*)0x7fff001fedc4 = t593;
    *(uint8_t*)0x7fff001fedc3 = t594;
    *(uint8_t*)0x7fff001fedc2 = t595;
    *(uint8_t*)0x7fff001fedc1 = t596;
    *(uint64_t*)0x7fff001fedc0 = v8747;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t597;
    *(uint8_t*)0x7fff001fedae = t598;
    *(uint8_t*)0x7fff001fedad = t599;
    *(uint8_t*)0x7fff001fedac = t600;
    *(uint8_t*)0x7fff001fedab = t601;
    *(uint8_t*)0x7fff001fedaa = t602;
    *(uint8_t*)0x7fff001feda9 = t603;
    *(uint64_t*)0x7fff001feda8 = v8760;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t604;
    *(uint8_t*)0x7fff001fed9e = t605;
    *(uint8_t*)0x7fff001fed9d = t606;
    *(uint8_t*)0x7fff001fed9c = t607;
    *(uint8_t*)0x7fff001fed9b = t608;
    *(uint8_t*)0x7fff001fed9a = t609;
    *(uint8_t*)0x7fff001fed99 = t610;
    *(uint64_t*)0x7fff001fed98 = v8773;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t611;
    *(uint8_t*)0x7fff001fed96 = t612;
    *(uint8_t*)0x7fff001fed95 = t613;
    *(uint8_t*)0x7fff001fed94 = t614;
    *(uint8_t*)0x7fff001fed93 = t615;
    *(uint8_t*)0x7fff001fed92 = t616;
    *(uint8_t*)0x7fff001fed91 = t617;
    *(uint64_t*)0x7fff001fed90 = v8786;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t622;
    *(uint8_t*)0x7fff001fedd2 = t623;
    *(uint8_t*)0x7fff001fedd1 = t624;
    *(uint64_t*)0x7fff001fedd0 = v8799;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t625;
    *(uint8_t*)0x7fff001fed8e = t626;
    *(uint8_t*)0x7fff001fed8d = t627;
    *(uint8_t*)0x7fff001fed8c = t628;
    *(uint8_t*)0x7fff001fed8b = t629;
    *(uint8_t*)0x7fff001fed8a = t630;
    *(uint8_t*)0x7fff001fed89 = t631;
    *(uint64_t*)0x7fff001fed88 = v8812;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8835;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8982;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9078;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9034;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t632;
    *(uint8_t*)0x7fff001fedbe = t633;
    *(uint8_t*)0x7fff001fedbd = t634;
    *(uint8_t*)0x7fff001fedbc = t635;
    *(uint8_t*)0x7fff001fedbb = t636;
    *(uint8_t*)0x7fff001fedba = t637;
    *(uint8_t*)0x7fff001fedb9 = t638;
    *(uint64_t*)0x7fff001fedb8 = v9364;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v9364;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v9479;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t646;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t647;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t648;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9578;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t650;
    *(uint8_t*)0x7fff001fee76 = t651;
    *(uint8_t*)0x7fff001fee75 = t652;
    *(uint8_t*)0x7fff001fee74 = t653;
    *(uint8_t*)0x7fff001fee73 = t654;
    *(uint8_t*)0x7fff001fee72 = t655;
    *(uint8_t*)0x7fff001fee71 = t656;
    *(uint64_t*)0x7fff001fee70 = v9536;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t657;
    *(uint8_t*)0x7fff001feece = t658;
    *(uint8_t*)0x7fff001feecd = t659;
    *(uint8_t*)0x7fff001feecc = t660;
    *(uint8_t*)0x7fff001feecb = t661;
    *(uint8_t*)0x7fff001feeca = t662;
    *(uint8_t*)0x7fff001feec9 = t663;
    *(uint64_t*)0x7fff001feec8 = v9716;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9747;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t664;
    *(uint8_t*)0x7fff001fef2e = t665;
    *(uint8_t*)0x7fff001fef2d = t666;
    *(uint8_t*)0x7fff001fef2c = t667;
    *(uint8_t*)0x7fff001fef2b = t668;
    *(uint8_t*)0x7fff001fef2a = t669;
    *(uint8_t*)0x7fff001fef29 = t670;
    *(uint64_t*)0x7fff001fef28 = v9814;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9845;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t671;
    *(uint8_t*)0x7fff001fef46 = t672;
    *(uint8_t*)0x7fff001fef45 = t673;
    *(uint8_t*)0x7fff001fef44 = t674;
    *(uint8_t*)0x7fff001fef43 = t675;
    *(uint8_t*)0x7fff001fef42 = t676;
    *(uint8_t*)0x7fff001fef41 = t677;
    *(uint64_t*)0x7fff001fef40 = v9932;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t678;
    *(uint8_t*)0x7fff001fef66 = t679;
    *(uint8_t*)0x7fff001fef65 = t680;
    *(uint8_t*)0x7fff001fef64 = t681;
    *(uint8_t*)0x7fff001fef63 = t682;
    *(uint8_t*)0x7fff001fef62 = t683;
    *(uint8_t*)0x7fff001fef61 = t684;
    *(uint64_t*)0x7fff001fef60 = v9967;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v10032;

    // 0x14023286a: sub esi, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x140232870: add esi, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint32_t*)0x7fff001fefd8 = v10111;

    // 0x140232883: sub esi, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x140232889: add esi, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t699;
    *(uint8_t*)0x7fff001fefde = t700;
    *(uint8_t*)0x7fff001fefdd = t701;
    *(uint8_t*)0x7fff001fefdc = t702;
    *(uint32_t*)0x7fff001fefdc = v10149;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10165;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t703;
    *(uint8_t*)0x7fff001fefee = t704;
    *(uint8_t*)0x7fff001fefed = t705;
    *(uint8_t*)0x7fff001fefec = t706;
    *(uint8_t*)0x7fff001fefeb = t707;
    *(uint8_t*)0x7fff001fefea = t708;
    *(uint8_t*)0x7fff001fefe9 = t709;
    *(uint64_t*)0x7fff001fefe8 = v10188;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v10315;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v10323;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v10355;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v10353;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;
```

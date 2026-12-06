# Devirtualized pseudocode — chain driver_1403c9b99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9b99` |
| seed | `0xb82c98c226566e9e` |
| insns_emulated | `4000` |
| expected_insns | `1295` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7b5cc74763f721` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1201 |
| raw mem_writes | 6645 |
| stmts after lifting | 7846 |
| constant-only writes before fold | 6706 |
| constant-only writes after fold  | 6706 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6053 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xf7b5cc74763e27b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf7b5cc74763f723
```

## CSE common sub-expressions

```
    t1 = (v4252 ^ v4248)
    t2 = (v4254 * v4248)
    t3 = (v4265 >> 0x3c)
    t4 = (v4274 >> 0x20)
    t5 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
    t6 = (v4283 ^ v4261)
    t7 = (v4300 * v4248)
    t8 = (v4313 ^ v4311)
    t9 = (v4315 * v4311)
   t10 = (v4326 >> 0x3c)
   t11 = (v4335 >> 0x20)
   t12 = (v4337 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t13 = (v4344 ^ v4322)
   t14 = (v4351 * v4311)
   t15 = (v4307 ^ v4358)
   t16 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t17 = (v4411 ^ v4409)
   t18 = (v4413 * v4409)
   t19 = (v4424 >> 0x3c)
   t20 = (v4433 >> 0x20)
   t21 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t22 = (v4442 ^ v4420)
   t23 = (v4449 * v4409)
   t24 = (v4456 ^ v4388)
   t25 = concat(0x0, ((v4486 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4492)
   t27 = (v4250 ^ v4509)
   t28 = (v4511 * v4509)
   t29 = (v4522 >> 0x3c)
   t30 = (v4531 >> 0x20)
   t31 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t32 = (v4540 ^ v4518)
   t33 = (v4547 * v4509)
   t34 = (v4554 ^ v4388)
   t35 = concat(0x0, ((v4580 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4584)
   t37 = zext<?>(v4636)
   t38 = (v4292 * v4637)
   t39 = (v4626 + v4644)
   t40 = (v4806 * v4637)
   t41 = (v4838 + v4846)
   t42 = (v4868 * v4637)
   t43 = (v4880 + v4876)
   t44 = (v4882 + 0xffffffffffffffa0)
   t45 = (v4936 ^ v4932)
   t46 = (v4938 * v4932)
   t47 = (v4949 >> 0x3c)
   t48 = (v4958 >> 0x20)
   t49 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t50 = (v4976 ^ v4974)
   t51 = (v4978 * v4974)
   t52 = (v4989 >> 0x3c)
   t53 = (v4998 >> 0x20)
   t54 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
   t55 = (v4967 ^ v4945)
   t56 = (v5014 * v4932)
   t57 = (v5007 ^ v4985)
   t58 = (v5025 * v4974)
   t59 = (v5032 ^ v5021)
   t60 = (v5043 + v5036)
   t61 = (v5055 ^ v5053)
   t62 = (v5057 * v5053)
   t63 = (v5068 >> 0x3c)
   t64 = (v5077 >> 0x20)
   t65 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t66 = (v5086 ^ v5064)
   t67 = (v5093 * v5053)
   t68 = (v5100 ^ v5021)
   t69 = (v5111 ^ v5104)
   t70 = (v5122 ^ v5120)
   t71 = (v5124 * v5120)
   t72 = (v5135 >> 0x3c)
   t73 = (v5144 >> 0x20)
   t74 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t75 = (v5153 ^ v5131)
   t76 = (v5160 * v5120)
   t77 = (v5167 ^ v5021)
   t78 = (v5178 ^ v5171)
   t79 = (v5180 | v5113)
   t80 = concat(0x0, ((v5250 == 1) ? 0x1 : 0x0))
   t81 = (v5256 ^ v5254)
   t82 = (v5258 * v5254)
   t83 = (v5269 >> 0x3c)
   t84 = (v5278 >> 0x20)
   t85 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t86 = (v5287 ^ v5265)
   t87 = (v5294 * v5254)
   t88 = (v5301 ^ v5021)
   t89 = concat(0x0, ((v5320 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5326)
   t91 = (v5351 ^ v5347)
   t92 = (v5353 * v5347)
   t93 = (v5364 >> 0x3c)
   t94 = (v5373 >> 0x20)
   t95 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
   t96 = (v5382 ^ v5360)
   t97 = (v5398 ^ v5396)
   t98 = (v5400 * v5396)
   t99 = (v5411 >> 0x3c)
  t100 = (v5420 >> 0x20)
  t101 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t102 = (v5389 * v5347)
  t103 = (v5429 ^ v5407)
  t104 = (v5440 * v5396)
  t105 = (v5436 ^ v5447)
  t106 = (v5460 ^ v5458)
  t107 = (v5462 * v5458)
  t108 = (v5473 >> 0x3c)
  t109 = (v5482 >> 0x20)
  t110 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
  t111 = (v5498 ^ v5451)
  t112 = (v5491 ^ v5469)
  t113 = (v5507 * v5458)
  t114 = (v5514 ^ v5447)
  t115 = (v5525 ^ v5518)
  t116 = (v5045 * v5334)
  t117 = (v5549 - v5534)
  t118 = (v5527 | v5500)
  t119 = concat(extract<63:8>(v5576), ((v5581 == 1) ? 0x1 : 0x0))
  t120 = (v5587 ^ v5585)
  t121 = (v5589 * v5585)
  t122 = (v5600 >> 0x3c)
  t123 = (v5609 >> 0x20)
  t124 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t125 = concat(extract<63:8>(v5576), 0x0)
  t126 = (v5618 ^ v5596)
  t127 = (v5632 * v5585)
  t128 = (v5639 ^ v5447)
  t129 = concat(0x0, ((v5658 == 1) ? 0x1 : 0x0))
  t130 = (v5694 ^ v5692)
  t131 = (v5696 * v5692)
  t132 = (v5707 >> 0x3c)
  t133 = (v5716 >> 0x20)
  t134 = (v5718 >> (zext<64>(extract<7:0>(v5709)) & 0x3f))
  t135 = (v5725 ^ v5703)
  t136 = (v5732 * v5692)
  t137 = (v5739 ^ v5447)
  t138 = (v5769 - v5761)
  t139 = (v5779 + v5771)
  t140 = (v6042 - v5833)
  t141 = concat(extract<63:8>(v5761), 0x0)
  t142 = (v6273 - v5833)
  t143 = (v6291 + v6283)
  t144 = (v6315 - v6307)
  t145 = (v6327 ^ v6325)
  t146 = (v6329 * v6325)
  t147 = (v6340 >> 0x3c)
  t148 = (v6349 >> 0x20)
  t149 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
  t150 = (v6367 ^ v6365)
  t151 = (v6369 * v6365)
  t152 = (v6380 >> 0x3c)
  t153 = (v6389 >> 0x20)
  t154 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
  t155 = (v6358 ^ v6336)
  t156 = (v6405 * v6325)
  t157 = (v6398 ^ v6376)
  t158 = (v6416 * v6365)
  t159 = (v6423 ^ v6412)
  t160 = (v6434 ^ v6427)
  t161 = (v6445 ^ v6443)
  t162 = (v6447 * v6443)
  t163 = (v6458 >> 0x3c)
  t164 = (v6467 >> 0x20)
  t165 = (v6469 >> (zext<64>(extract<7:0>(v6460)) & 0x3f))
  t166 = (v6476 ^ v6454)
  t167 = (v6483 * v6443)
  t168 = (v6490 ^ v6412)
  t169 = (v6501 ^ v6494)
  t170 = (v5349 ^ v6510)
  t171 = (v6512 * v6510)
  t172 = (v6523 >> 0x3c)
  t173 = (v6532 >> 0x20)
  t174 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
  t175 = (v6503 | v6436)
  t176 = (v6541 ^ v6519)
  t177 = (v6555 * v6510)
  t178 = (v6562 ^ v6412)
  t179 = (v6573 ^ v6566)
  t180 = (v6575 | v6548)
  t181 = concat(0x0, ((v6615 == 0) ? 0x1 : 0x0))
  t182 = (v6651 ^ v6649)
  t183 = (v6653 * v6649)
  t184 = (v6664 >> 0x3c)
  t185 = (v6673 >> 0x20)
  t186 = (v6675 >> (zext<64>(extract<7:0>(v6666)) & 0x3f))
  t187 = (v6682 ^ v6660)
  t188 = (v6705 * v6649)
  t189 = (v6712 ^ v4388)
  t190 = (v6734 - v5833)
  t191 = (v6768 + v6760)
  t192 = (v5833 + v2792)
  t193 = (v6835 - v6837)
  t194 = (v6898 - v6837)
  t195 = zext<?>(v7010)
  t196 = zext<?>(v7013)
  t197 = zext<?>(v7021)
  t198 = zext<?>(v7030)
  t199 = zext<?>(v7035)
  t200 = zext<?>(v7043)
  t201 = zext<?>(v7052)
  t202 = zext<?>(v7055)
  t203 = zext<?>(v7064)
  t204 = (v7072 >> 0x19)
  t205 = (v7081 >> 0x18)
  t206 = zext<?>(v7090)
  t207 = concat(0x0, ((v7107 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7132)
  t210 = zext<?>(v7143)
  t211 = zext<?>(v7148)
  t212 = zext<?>(v7157)
  t213 = (v7158 << 0x19)
  t214 = (v7065 | v7168)
  t215 = zext<?>(v7182)
  t216 = zext<?>(v7190)
  t217 = (v7198 >> 0x32)
  t218 = (v6833 >> 0x31)
  t219 = zext<?>(v7214)
  t220 = concat(0x0, ((v7231 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((v7251 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v7255)
  t223 = zext<?>(v7263)
  t224 = concat(0x0, (((~(v7280) & ~(v7284)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7288)
  t226 = zext<?>(v7296)
  t227 = concat(0x0, ((v7317 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7321)
  t229 = zext<?>(v7329)
  t230 = zext<?>(v7337)
  t231 = zext<?>(v7346)
  t232 = zext<?>(v7355)
  t233 = zext<?>(v7364)
  t234 = (v7365 << 0x32)
  t235 = (v7175 & v7380)
  t236 = (v7382 | v7373)
  t237 = concat(extract<63:8>(v7191), 0xc2)
  t238 = (v7443 - v7389)
  t239 = (v7464 + v7389)
  t240 = (v7489 - v7487)
  t241 = (v7499 + v7487)
  t242 = concat(extract<63:8>(v7503), 0x1)
  t243 = concat(extract<63:8>(v7191), 0xc3)
  t244 = concat(extract<63:8>(v7468), 0x1)
  t245 = (v7595 ^ v7593)
  t246 = (v7597 * v7593)
  t247 = (v7608 >> 0x3c)
  t248 = (v7617 >> 0x20)
  t249 = (v7619 >> (zext<64>(extract<7:0>(v7610)) & 0x3f))
  t250 = (v7635 ^ v7633)
  t251 = (v7637 * v7633)
  t252 = (v7648 >> 0x3c)
  t253 = (v7657 >> 0x20)
  t254 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t255 = (v7626 ^ v7604)
  t256 = (v7673 * v7593)
  t257 = (v7666 ^ v7644)
  t258 = (v7684 * v7633)
  t259 = (v7691 ^ v7680)
  t260 = (v7702 ^ v7695)
  t261 = (v7711 + v7704)
  t262 = zext<?>(v7754)
  t263 = zext<?>(v7757)
  t264 = zext<?>(v7765)
  t265 = zext<?>(v7768)
  t266 = (v7803 >> 0x19)
  t267 = zext<?>(v7812)
  t268 = zext<?>(v7815)
  t269 = concat(0x0, (((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v7840)
  t271 = zext<?>(v7843)
  t272 = (v7844 << 0x19)
  t273 = (v7769 | v7854)
  t274 = zext<?>(v7868)
  t275 = (v7713 >> 0x32)
  t276 = zext<?>(v7903)
  t277 = concat(0x0, (((~(v7921) & ~(v7925)) == 1) ? 0x1 : 0x0))
  t278 = concat(0x0, ((v7975 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v7979)
  t280 = zext<?>(v7987)
  t281 = zext<?>(v7995)
  t282 = (v7996 << 0x32)
  t283 = (v7861 & v8011)
  t284 = (v8013 | v8004)
  t285 = (v8027 * v8020)
  t286 = (v8029 + v7723)
  t287 = (v8033 + v7589)
  t288 = (v8343 - v8336)
  t289 = (v8353 + v8336)
  t290 = (v8462 ^ v7695)
  t291 = (v8471 + v8464)
  t292 = zext<?>(v8489)
  t293 = zext<?>(v8492)
  t294 = (v8500 >> 0x19)
  t295 = concat(0x0, (((~(v8518) & ~(v8522)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v8526)
  t297 = zext<?>(v8535)
  t298 = zext<?>(v8544)
  t299 = (v8536 << 0x19)
  t300 = (v8493 | v8552)
  t301 = (v8473 >> 0x32)
  t302 = zext<?>(v8573)
  t303 = (0x1765a + (v8597 + v8599))
  t304 = concat(0x0, (((~(v8591) & ~(v8595)) == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, ((v8691 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8695)
  t307 = zext<?>(v8703)
  t308 = zext<?>(v8711)
  t309 = (v8559 & v8720)
  t310 = (v8712 << 0x32)
  t311 = (v8722 | v8729)
  t312 = (v8743 * v8736)
  t313 = (v8745 - v8427)
  t314 = (v8800 - v8798)
  t315 = (v8820 - v8798)
  t316 = (v8843 + v8835)
  t317 = (v8061 - v8906)
  t318 = (v8920 - v8906)
  t319 = (v8989 - v8991)
  t320 = (v9001 + v8991)
  t321 = (v9057 + v6716)
  t322 = (v9085 + v9077)
  t323 = (v9136 + v5743)
  t324 = (v9289 * v9291)
  t325 = (v9297 * v9291)
  t326 = (v9303 + v9299)
  t327 = (v9325 + v9317)
  t328 = (v9347 + v9339)
  t329 = (v9361 + v9369)
  t330 = (v9293 + v9159)
  t331 = (v9423 + v9415)
  t332 = (v9425 + v8601)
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
  t417 = extract<63:56>(v2805)
  t418 = extract<55:48>(v2805)
  t419 = extract<47:40>(v2805)
  t420 = extract<39:32>(v2805)
  t421 = extract<31:24>(v2805)
  t422 = extract<23:16>(v2805)
  t423 = extract<15:8>(v2805)
  t424 = extract<63:56>(v2818)
  t425 = extract<55:48>(v2818)
  t426 = extract<47:40>(v2818)
  t427 = extract<39:32>(v2818)
  t428 = extract<31:24>(v2818)
  t429 = extract<23:16>(v2818)
  t430 = extract<15:8>(v2818)
  t431 = extract<63:56>(v2831)
  t432 = extract<55:48>(v2831)
  t433 = extract<47:40>(v2831)
  t434 = extract<39:32>(v2831)
  t435 = extract<31:24>(v2831)
  t436 = extract<23:16>(v2831)
  t437 = extract<15:8>(v2831)
  t438 = extract<63:56>(v2939)
  t439 = extract<55:48>(v2939)
  t440 = extract<47:40>(v2939)
  t441 = extract<39:32>(v2939)
  t442 = extract<31:24>(v2939)
  t443 = extract<23:16>(v2939)
  t444 = extract<15:8>(v2939)
  t445 = extract<63:56>(v2965)
  t446 = extract<55:48>(v2965)
  t447 = extract<47:40>(v2965)
  t448 = extract<39:32>(v2965)
  t449 = extract<31:24>(v2965)
  t450 = extract<23:16>(v2965)
  t451 = extract<15:8>(v2965)
  t452 = extract<63:56>(v2978)
  t453 = extract<55:48>(v2978)
  t454 = extract<47:40>(v2978)
  t455 = extract<39:32>(v2978)
  t456 = extract<31:24>(v2978)
  t457 = extract<23:16>(v2978)
  t458 = extract<15:8>(v2978)
  t459 = extract<63:56>(v2991)
  t460 = extract<55:48>(v2991)
  t461 = extract<47:40>(v2991)
  t462 = extract<39:32>(v2991)
  t463 = extract<31:24>(v2991)
  t464 = extract<23:16>(v2991)
  t465 = extract<15:8>(v2991)
  t466 = (v4381 - v4390)
  t467 = extract<63:56>(v4388)
  t468 = extract<55:48>(v4388)
  t469 = extract<47:40>(v4388)
  t470 = extract<39:32>(v4388)
  t471 = extract<31:24>(v4388)
  t472 = extract<23:16>(v4388)
  t473 = extract<15:8>(v4388)
  t474 = (v4460 - v4478)
  t475 = (extract<31:0>(v4490) & extract<31:0>(v4407))
  t476 = extract<31:24>(v4492)
  t477 = extract<23:16>(v4492)
  t478 = extract<15:8>(v4492)
  t479 = (v4558 - v4565)
  t480 = extract<31:0>(v4582)
  t481 = (v4492 & v4584)
  t482 = (v5305 - v5312)
  t483 = (extract<31:0>(v5324) & extract<31:0>(v5252))
  t484 = extract<63:56>(v5327)
  t485 = extract<55:48>(v5327)
  t486 = extract<47:40>(v5327)
  t487 = extract<39:32>(v5327)
  t488 = extract<31:24>(v5326)
  t489 = extract<23:16>(v5326)
  t490 = extract<15:8>(v5326)
  t491 = (v5643 - v5650)
  t492 = extract<63:56>(v5743)
  t493 = extract<55:48>(v5743)
  t494 = extract<47:40>(v5743)
  t495 = extract<39:32>(v5743)
  t496 = extract<31:24>(v5743)
  t497 = extract<23:16>(v5743)
  t498 = extract<15:8>(v5743)
  t499 = extract<63:56>(v6716)
  t500 = extract<55:48>(v6716)
  t501 = extract<47:40>(v6716)
  t502 = extract<39:32>(v6716)
  t503 = extract<31:24>(v6716)
  t504 = extract<23:16>(v6716)
  t505 = extract<15:8>(v6716)
  t506 = extract<63:56>(v6814)
  t507 = extract<55:48>(v6814)
  t508 = extract<47:40>(v6814)
  t509 = extract<39:32>(v6814)
  t510 = extract<31:24>(v6814)
  t511 = extract<23:16>(v6814)
  t512 = extract<15:8>(v6814)
  t513 = extract<63:56>(v6989)
  t514 = extract<55:48>(v6989)
  t515 = extract<47:40>(v6989)
  t516 = extract<39:32>(v6989)
  t517 = extract<31:24>(v6989)
  t518 = extract<23:16>(v6989)
  t519 = extract<15:8>(v6989)
  t520 = extract<31:0>(v6833)
  t521 = (v7010 & 0x5e19b4)
  t522 = (v7013 + v7013)
  t523 = extract<31:0>((v7008 + v6833))
  t524 = (v7030 & 0x1ffffff)
  t525 = -(v7021)
  t526 = extract<31:0>((v7044 + v6833))
  t527 = (v7052 + 0x5e19b4)
  t528 = (v7055 & 0x1ffffff)
  t529 = (extract<31:0>(v7083) & 0xd7c09a)
  t530 = (v7035 - 0x5e19b4)
  t531 = (v7064 - v7035)
  t532 = (extract<31:0>(v7074) + extract<31:0>(v7113))
  t533 = extract<31:0>((v7133 + v7141))
  t534 = (v7143 - v7090)
  t535 = (v7148 - extract<31:0>(v7130))
  t536 = (v7143 & 0x1ffffff)
  t537 = (v7157 & 0x1ffffff)
  t538 = (extract<31:0>(v7207) & 0x429)
  t539 = (v7182 - 0x16be04d)
  t540 = (v7132 & 0x1ffffff)
  t541 = (extract<31:0>(v7253) & extract<31:0>(v7113))
  t542 = (v7255 | extract<31:0>(v7237))
  t543 = (v7190 - v7182)
  t544 = (v7090 | extract<31:0>(v7130))
  t545 = -(v7288)
  t546 = (v7296 & 0x1ffffff)
  t547 = (extract<31:0>(v7319) & extract<31:0>(v7130))
  t548 = (v7321 | extract<31:0>(v7286))
  t549 = (v7329 + v7214)
  t550 = (v7263 + extract<31:0>(v7200))
  t551 = (v7346 - v7337)
  t552 = (v7355 + 0x2214)
  t553 = extract<63:56>(v7389)
  t554 = extract<55:48>(v7389)
  t555 = extract<47:40>(v7389)
  t556 = extract<39:32>(v7389)
  t557 = extract<31:24>(v7389)
  t558 = extract<23:16>(v7389)
  t559 = extract<15:8>(v7389)
  t560 = extract<63:56>(v7468)
  t561 = extract<55:48>(v7468)
  t562 = extract<47:40>(v7468)
  t563 = extract<39:32>(v7468)
  t564 = extract<31:24>(v7468)
  t565 = extract<23:16>(v7468)
  t566 = extract<15:8>(v7468)
  t567 = extract<63:56>(v7503)
  t568 = extract<55:48>(v7503)
  t569 = extract<47:40>(v7503)
  t570 = extract<39:32>(v7503)
  t571 = extract<31:24>(v7503)
  t572 = extract<23:16>(v7503)
  t573 = extract<15:8>(v7503)
  t574 = extract<31:0>(v7713)
  t575 = (v7754 & 0x1ffffff)
  t576 = extract<31:0>((v7713 + v7565))
  t577 = (v7765 & 0x1ffffff)
  t578 = extract<31:0>(v7805)
  t579 = (v7812 & 0x1ffffff)
  t580 = (v7757 - v7768)
  t581 = extract<31:0>((v7838 + v7780))
  t582 = (extract<31:0>(v7805) + v7840)
  t583 = (v7843 & 0x1ffffff)
  t584 = extract<31:0>(v7896)
  t585 = (v7815 - v7868)
  t586 = (v7840 & 0x1ffffff)
  t587 = (extract<31:0>(v7977) & extract<31:0>(v7838))
  t588 = (v7979 | extract<31:0>(v7944))
  t589 = (v7987 + v7903)
  t590 = extract<31:0>((v8487 + v8473))
  t591 = (v8489 & 0x1ffffff)
  t592 = (0x1ff000 - v8492)
  t593 = (extract<31:0>(v8502) + extract<31:0>(v8524))
  t594 = (0x3fff80 + v8526)
  t595 = (0x1ffffff & v8535)
  t596 = extract<31:0>(v8566)
  t597 = (0x3fff80 - v8544)
  t598 = extract<63:56>(v8601)
  t599 = extract<55:48>(v8601)
  t600 = extract<47:40>(v8601)
  t601 = extract<39:32>(v8601)
  t602 = extract<31:24>(v8601)
  t603 = extract<23:16>(v8601)
  t604 = extract<15:8>(v8601)
  t605 = extract<63:56>(v8616)
  t606 = extract<55:48>(v8616)
  t607 = extract<47:40>(v8616)
  t608 = extract<39:32>(v8616)
  t609 = extract<31:24>(v8616)
  t610 = extract<23:16>(v8616)
  t611 = extract<15:8>(v8616)
  t612 = extract<63:56>(v8629)
  t613 = extract<55:48>(v8629)
  t614 = extract<47:40>(v8629)
  t615 = extract<39:32>(v8629)
  t616 = extract<31:24>(v8629)
  t617 = extract<23:16>(v8629)
  t618 = extract<15:8>(v8629)
  t619 = extract<63:56>(v8642)
  t620 = extract<55:48>(v8642)
  t621 = extract<47:40>(v8642)
  t622 = extract<39:32>(v8642)
  t623 = extract<31:24>(v8642)
  t624 = extract<23:16>(v8642)
  t625 = extract<15:8>(v8642)
  t626 = extract<63:56>(v8357)
  t627 = extract<55:48>(v8357)
  t628 = extract<47:40>(v8357)
  t629 = extract<39:32>(v8357)
  t630 = extract<31:24>(v8357)
  t631 = extract<23:16>(v8357)
  t632 = extract<15:8>(v8357)
  t633 = (v8526 & 0x1ffffff)
  t634 = (extract<31:0>(v8693) & extract<31:0>(v8524))
  t635 = (v8695 | extract<31:0>(v8666))
  t636 = (v8703 + v8573)
  t637 = extract<63:56>(v8887)
  t638 = extract<55:48>(v8887)
  t639 = extract<47:40>(v8887)
  t640 = extract<39:32>(v8887)
  t641 = extract<31:24>(v8887)
  t642 = extract<23:16>(v8887)
  t643 = extract<15:8>(v8887)
  t644 = extract<63:56>(v8970)
  t645 = extract<55:48>(v8970)
  t646 = extract<47:40>(v8970)
  t647 = extract<39:32>(v8970)
  t648 = extract<31:24>(v8970)
  t649 = extract<23:16>(v8970)
  t650 = extract<15:8>(v8970)
  t651 = extract<63:56>(v9005)
  t652 = extract<55:48>(v9005)
  t653 = extract<47:40>(v9005)
  t654 = extract<39:32>(v9005)
  t655 = extract<31:24>(v9005)
  t656 = extract<23:16>(v9005)
  t657 = extract<15:8>(v9005)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417cad90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412a3ddb: mov rbp, rsp
    rbp = v2770;

    // 0x1412a3de5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412a3df0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412a3dfc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412a3e08: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1412a3e14: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1412a3e1c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1412a3e5a: mov rsi, r14
    rsi = v2844;

    // 0x1412a3e63: mov rbx, rsi
    rbx = v2894;

    // 0x1412a3e73: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412a3e83: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412a3e92: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1412a3ea1: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1412a3eb0: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412a3ebf: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412a3f83: mov rcx, rdx
    rcx = v3202;

    // 0x1412a3f8a: mov rsi, r14
    rsi = v2844;

    // 0x1412a3fcd: mov r14, rdi
    r14 = v3285;

    // 0x1412a3ff6: mov r15, rax
    r15 = v3293;

    // 0x1412a4058: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2922;

    // 0x1412a4062: sub rcx, r11
    rcx = v3467;

    // 0x1412a406d: sub rsi, r11
    rsi = v3494;

    // 0x1412a4070: sub rsi, rcx
    rsi = v3525;

    // 0x1412a4080: add r11, r8
    r11 = v3230;

    // 0x1412a4083: add r11, rcx
    r11 = v3551;

    // 0x1412a408a: mov r8, r13
    r8 = v2879;

    // 0x1412a408d: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2952;

    // 0x1412a4094: mov rsi, r13
    rsi = v3573;

    // 0x1412a40a5: mov rax, rsi
    rax = v3577;

    // 0x1412a40ab: mov rcx, rax
    rcx = v3588;

    // 0x1412a40ae: add r11, rbx
    r11 = v3559;

    // 0x1412a40da: add rax, rcx
    rax = v3593;

    // 0x1412a40ec: add rdx, rdx
    rdx = v3659;

    // 0x1412a40f9: add rcx, rax
    rcx = v3674;

    // 0x1412a40fc: mov rbx, rcx
    rbx = v3676;

    // 0x1412a40ff: sub rcx, rdx
    rcx = v3676;

    // 0x1412a4108: mov r13, rax
    r13 = v3641;

    // 0x1412a411c: mov rsi, rax
    rsi = v3641;

    // 0x1412a4142: mov rax, qword ptr [rbp - 0x20]
    rax = v3140;

    // 0x1412a4146: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3161;

    // 0x1412a4169: mov rbx, r10
    rbx = v2846;

    // 0x1412a4198: sub r9, rcx
    r9 = v3897;

    // 0x1412a419b: add rcx, r13
    rcx = v3827;

    // 0x1412a419e: mov r10, r8
    r10 = v3571;

    // 0x1412a41a9: add r9, rcx
    r9 = v3913;

    // 0x1412a41ba: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3293;

    // 0x1412a41eb: mov r9, qword ptr [rbp - 0x10]
    r9 = v3405;

    // 0x1412a4219: mov rax, rdi
    rax = v3795;

    // 0x1412a421c: mov rdx, rdi
    rdx = v3795;

    // 0x1412a4225: imul rdx, rcx
    rdx = v4084;

    // 0x1412a4242: mov rdi, rdx
    rdi = v4141;

    // 0x1412a426a: mov rdx, rsi
    rdx = v4207;

    // 0x1412a4281: mov r14, r12
    r14 = v4226;

    // 0x1412a4288: mov r9, r14
    r9 = v4230;

    // 0x1412a4298: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2991;

    // 0x1412a429c: mov rax, rsi
    rax = v4250;

    // 0x1412a429f: xor rax, rbx
    rax = t1;

    // 0x1412a42a2: imul rax, rbx
    rax = t2;

    // 0x1412a42a6: mov rcx, rax
    rcx = v4261;

    // 0x1412a42a9: shr rcx, 0x3c
    rcx = t3;

    // 0x1412a42ad: mov r11, rax
    r11 = v4261;

    // 0x1412a42b0: shr r11, 0x20
    r11 = t4;

    // 0x1412a42b4: shr r11, cl
    r11 = t5;

    // 0x1412a42c4: xor r11, rax
    r11 = t6;

    // 0x1412a42c7: imul r11, rbx
    r11 = t7;

    // 0x1412a42d5: mov rbx, rsi
    rbx = v4250;

    // 0x1412a42d8: xor rbx, rax
    rbx = t8;

    // 0x1412a42db: imul rbx, rax
    rbx = t9;

    // 0x1412a42df: mov rcx, rbx
    rcx = v4322;

    // 0x1412a42e2: shr rcx, 0x3c
    rcx = t10;

    // 0x1412a42e6: mov rdi, rbx
    rdi = v4322;

    // 0x1412a42e9: shr rdi, 0x20
    rdi = t11;

    // 0x1412a42ed: shr rdi, cl
    rdi = t12;

    // 0x1412a42f0: xor rdi, rbx
    rdi = t13;

    // 0x1412a42f3: imul rdi, rax
    rdi = t14;

    // 0x1412a42f7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3287;

    // 0x1412a42ff: mov r9, rdx
    r9 = v4364;

    // 0x1412a4309: xor r11, rdi
    r11 = t15;

    // 0x1412a430c: mov rdx, rdi
    rdx = v4358;

    // 0x1412a431e: sete bl
    rbx = t16;

    // 0x1412a432b: mov rax, rsi
    rax = v4250;

    // 0x1412a432e: xor rax, rdi
    rax = t17;

    // 0x1412a4331: imul rax, rdi
    rax = t18;

    // 0x1412a4335: mov rcx, rax
    rcx = v4420;

    // 0x1412a4338: shr rcx, 0x3c
    rcx = t19;

    // 0x1412a433c: mov r11, rax
    r11 = v4420;

    // 0x1412a433f: shr r11, 0x20
    r11 = t20;

    // 0x1412a4343: shr r11, cl
    r11 = t21;

    // 0x1412a4346: xor r11, rax
    r11 = t22;

    // 0x1412a4349: imul r11, rdi
    r11 = t23;

    // 0x1412a434d: xor r11, rdx
    r11 = t24;

    // 0x1412a4369: sete al
    rax = t25;

    // 0x1412a436c: and eax, ebx
    rax = t26;

    // 0x1412a436e: mov edi, eax
    rdi = t26;

    // 0x1412a4380: xor rsi, rax
    rsi = t27;

    // 0x1412a4383: imul rsi, rax
    rsi = t28;

    // 0x1412a4387: mov rcx, rsi
    rcx = v4518;

    // 0x1412a438a: shr rcx, 0x3c
    rcx = t29;

    // 0x1412a438e: mov r11, rsi
    r11 = v4518;

    // 0x1412a4391: shr r11, 0x20
    r11 = t30;

    // 0x1412a4395: shr r11, cl
    r11 = t31;

    // 0x1412a4398: xor r11, rsi
    r11 = t32;

    // 0x1412a439b: imul r11, rax
    r11 = t33;

    // 0x1412a439f: xor r11, rdx
    r11 = t34;

    // 0x1412a43b1: sete cl
    rcx = t35;

    // 0x1412a43b4: mov eax, ecx
    rax = t36;

    // 0x1412a43b9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2922;

    // 0x1412a43bd: mov rbx, rsi
    rbx = v4594;

    // 0x1412a43ca: sub r8, r9
    r8 = v4608;

    // 0x1412a43da: mov ecx, edi
    rcx = t26;

    // 0x1412a43dc: and ecx, eax
    rcx = t37;

    // 0x1412a43de: imul r10, rcx
    r10 = t38;

    // 0x1412a43e2: add rdx, r10
    rdx = t39;

    // 0x1412a43e5: mov rax, qword ptr [rbp - 0x40]
    rax = v3293;

    // 0x1412a43f5: mov r9, qword ptr [rbp - 0x38]
    r9 = v3571;

    // 0x1412a4410: mov rdx, r15
    rdx = v4703;

    // 0x1412a444d: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2846;

    // 0x1412a446e: sub rax, r10
    rax = v4814;

    // 0x1412a4471: mov r8, r10
    r8 = v4822;

    // 0x1412a4481: imul rdx, rcx
    rdx = t40;

    // 0x1412a4485: add rdi, rdx
    rdi = t41;

    // 0x1412a4488: mov rbx, rdi
    rbx = v4850;

    // 0x1412a4493: imul r12, rcx
    r12 = t42;

    // 0x1412a4497: mov rax, qword ptr [rbp - 0x58]
    rax = v2910;

    // 0x1412a449b: lea r14, [rax + r12]
    r14 = t43;

    // 0x1412a449f: add r14, -0x60
    r14 = t44;

    // 0x1412a44b0: mov r12, r11
    r12 = v4787;

    // 0x1412a44d4: mov r15, qword ptr [rbp - 0x48]
    r15 = v2831;

    // 0x1412a44d8: mov r10, r15
    r10 = v4934;

    // 0x1412a44db: xor r10, rdi
    r10 = t45;

    // 0x1412a44de: imul r10, rdi
    r10 = t46;

    // 0x1412a44e2: mov rcx, r10
    rcx = v4945;

    // 0x1412a44e5: shr rcx, 0x3c
    rcx = t47;

    // 0x1412a44e9: mov rdx, r10
    rdx = v4945;

    // 0x1412a44ec: shr rdx, 0x20
    rdx = t48;

    // 0x1412a44f0: shr rdx, cl
    rdx = t49;

    // 0x1412a44fd: mov rsi, r15
    rsi = v4934;

    // 0x1412a4500: xor rsi, rax
    rsi = t50;

    // 0x1412a4503: imul rsi, rax
    rsi = t51;

    // 0x1412a4507: mov rcx, rsi
    rcx = v4985;

    // 0x1412a450a: shr rcx, 0x3c
    rcx = t52;

    // 0x1412a450e: mov r11, rsi
    r11 = v4985;

    // 0x1412a4511: shr r11, 0x20
    r11 = t53;

    // 0x1412a4515: shr r11, cl
    r11 = t54;

    // 0x1412a4518: xor rdx, r10
    rdx = t55;

    // 0x1412a451b: imul rdx, rdi
    rdx = t56;

    // 0x1412a451f: xor r11, rsi
    r11 = t57;

    // 0x1412a4522: imul r11, rax
    r11 = t58;

    // 0x1412a4526: xor r11, rdx
    r11 = t59;

    // 0x1412a4533: add rdi, r11
    rdi = t60;

    // 0x1412a4540: mov rsi, r15
    rsi = v4934;

    // 0x1412a4543: xor rsi, rax
    rsi = t61;

    // 0x1412a4546: imul rsi, rax
    rsi = t62;

    // 0x1412a454a: mov rcx, rsi
    rcx = v5064;

    // 0x1412a454d: shr rcx, 0x3c
    rcx = t63;

    // 0x1412a4551: mov r11, rsi
    r11 = v5064;

    // 0x1412a4554: shr r11, 0x20
    r11 = t64;

    // 0x1412a4558: shr r11, cl
    r11 = t65;

    // 0x1412a455b: xor r11, rsi
    r11 = t66;

    // 0x1412a455e: imul r11, rax
    r11 = t67;

    // 0x1412a4562: xor r11, rdx
    r11 = t68;

    // 0x1412a456f: xor r10, r11
    r10 = t69;

    // 0x1412a457c: mov rsi, r15
    rsi = v4934;

    // 0x1412a457f: xor rsi, rax
    rsi = t70;

    // 0x1412a4582: imul rsi, rax
    rsi = t71;

    // 0x1412a4586: mov rcx, rsi
    rcx = v5131;

    // 0x1412a4589: shr rcx, 0x3c
    rcx = t72;

    // 0x1412a458d: mov r11, rsi
    r11 = v5131;

    // 0x1412a4590: shr r11, 0x20
    r11 = t73;

    // 0x1412a4594: shr r11, cl
    r11 = t74;

    // 0x1412a4597: xor r11, rsi
    r11 = t75;

    // 0x1412a459a: imul r11, rax
    r11 = t76;

    // 0x1412a459e: xor r11, rdx
    r11 = t77;

    // 0x1412a45ab: xor rax, r11
    rax = t78;

    // 0x1412a45b2: add r8, rcx
    r8 = v5187;

    // 0x1412a45d4: or rax, r10
    rax = t79;

    // 0x1412a45d7: sete bl
    rbx = t80;

    // 0x1412a45e4: mov rsi, r15
    rsi = v4934;

    // 0x1412a45e7: xor rsi, rax
    rsi = t81;

    // 0x1412a45ea: imul rsi, rax
    rsi = t82;

    // 0x1412a45ee: mov rcx, rsi
    rcx = v5265;

    // 0x1412a45f1: shr rcx, 0x3c
    rcx = t83;

    // 0x1412a45f5: mov r10, rsi
    r10 = v5265;

    // 0x1412a45f8: shr r10, 0x20
    r10 = t84;

    // 0x1412a45fc: shr r10, cl
    r10 = t85;

    // 0x1412a45ff: xor r10, rsi
    r10 = t86;

    // 0x1412a4602: imul r10, rax
    r10 = t87;

    // 0x1412a4606: xor r10, rdx
    r10 = t88;

    // 0x1412a461b: sete al
    rax = t89;

    // 0x1412a461e: and eax, ebx
    rax = t90;

    // 0x1412a4620: mov rbx, rax
    rbx = v5327;

    // 0x1412a4634: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2939;

    // 0x1412a463b: mov rax, r15
    rax = v5349;

    // 0x1412a463e: xor rax, r11
    rax = t91;

    // 0x1412a4641: imul rax, r11
    rax = t92;

    // 0x1412a4645: mov rcx, rax
    rcx = v5360;

    // 0x1412a4648: shr rcx, 0x3c
    rcx = t93;

    // 0x1412a464c: mov r10, rax
    r10 = v5360;

    // 0x1412a464f: shr r10, 0x20
    r10 = t94;

    // 0x1412a4653: shr r10, cl
    r10 = t95;

    // 0x1412a4656: xor r10, rax
    r10 = t96;

    // 0x1412a4663: mov rsi, r15
    rsi = v5349;

    // 0x1412a4666: xor rsi, rax
    rsi = t97;

    // 0x1412a4669: imul rsi, rax
    rsi = t98;

    // 0x1412a466d: mov rcx, rsi
    rcx = v5407;

    // 0x1412a4670: shr rcx, 0x3c
    rcx = t99;

    // 0x1412a4674: mov rdx, rsi
    rdx = v5407;

    // 0x1412a4677: shr rdx, 0x20
    rdx = t100;

    // 0x1412a467b: shr rdx, cl
    rdx = t101;

    // 0x1412a467e: imul r10, r11
    r10 = t102;

    // 0x1412a4682: xor rdx, rsi
    rdx = t103;

    // 0x1412a4685: imul rdx, rax
    rdx = t104;

    // 0x1412a4689: xor r10, rdx
    r10 = t105;

    // 0x1412a4696: mov rsi, r15
    rsi = v5349;

    // 0x1412a4699: xor rsi, rax
    rsi = t106;

    // 0x1412a469c: imul rsi, rax
    rsi = t107;

    // 0x1412a46a0: mov rcx, rsi
    rcx = v5469;

    // 0x1412a46a3: shr rcx, 0x3c
    rcx = t108;

    // 0x1412a46a7: mov r11, rsi
    r11 = v5469;

    // 0x1412a46aa: shr r11, 0x20
    r11 = t109;

    // 0x1412a46ae: shr r11, cl
    r11 = t110;

    // 0x1412a46bb: xor rcx, r10
    rcx = t111;

    // 0x1412a46be: xor r11, rsi
    r11 = t112;

    // 0x1412a46c1: imul r11, rax
    r11 = t113;

    // 0x1412a46c5: xor r11, rdx
    r11 = t114;

    // 0x1412a46d2: xor rax, r11
    rax = t115;

    // 0x1412a46d5: imul rdi, rbx
    rdi = t116;

    // 0x1412a46d9: mov r8, qword ptr [rbp - 0x30]
    r8 = v3202;

    // 0x1412a46ed: sub rbx, rdi
    rbx = t117;

    // 0x1412a46fc: or rax, rcx
    rax = t118;

    // 0x1412a46ff: sete al
    rax = t119;

    // 0x1412a470c: mov r10, r15
    r10 = v5349;

    // 0x1412a470f: xor r10, rsi
    r10 = t120;

    // 0x1412a4712: imul r10, rsi
    r10 = t121;

    // 0x1412a4716: mov rcx, r10
    rcx = v5596;

    // 0x1412a4719: shr rcx, 0x3c
    rcx = t122;

    // 0x1412a471d: mov r11, r10
    r11 = v5596;

    // 0x1412a4720: shr r11, 0x20
    r11 = t123;

    // 0x1412a4724: shr r11, cl
    r11 = t124;

    // 0x1412a4727: and al, r8b
    rax = t125;

    // 0x1412a472a: xor r11, r10
    r11 = t126;

    // 0x1412a472d: imul r11, rsi
    r11 = t127;

    // 0x1412a4731: xor r11, rdx
    r11 = t128;

    // 0x1412a4741: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4053;

    // 0x1412a4748: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4094;

    // 0x1412a474f: mov r11, qword ptr [rsi + rcx]
    r11 = v3797;

    // 0x1412a4758: sete cl
    rcx = t129;

    // 0x1412a4760: mov r8, rcx
    r8 = v5672;

    // 0x1412a4771: mov rsi, r15
    rsi = v5349;

    // 0x1412a4774: xor rsi, rax
    rsi = t130;

    // 0x1412a4777: imul rsi, rax
    rsi = t131;

    // 0x1412a477b: mov rcx, rsi
    rcx = v5703;

    // 0x1412a477e: shr rcx, 0x3c
    rcx = t132;

    // 0x1412a4782: mov r10, rsi
    r10 = v5703;

    // 0x1412a4785: shr r10, 0x20
    r10 = t133;

    // 0x1412a4789: shr r10, cl
    r10 = t134;

    // 0x1412a478c: xor r10, rsi
    r10 = t135;

    // 0x1412a478f: imul r10, rax
    r10 = t136;

    // 0x1412a4793: xor r10, rdx
    r10 = t137;

    // 0x1412a479d: add rbx, rdi
    rbx = v5534;

    // 0x1412a47a0: mov rax, r10
    rax = v5743;

    // 0x1412a47a3: sub rax, rbx
    rax = t138;

    // 0x1412a47b0: add r13, rax
    r13 = t139;

    // 0x1412a47c1: mov rdx, r11
    rdx = v5664;

    // 0x1412a47cb: mov rcx, rdx
    rcx = v5804;

    // 0x1412a47d2: mov rsi, rdx
    rsi = v5804;

    // 0x1412a47dc: add r13, rbx
    r13 = v5761;

    // 0x1412a47f0: mov rdx, r11
    rdx = v5664;

    // 0x1412a47f3: mov r8, r11
    r8 = v5664;

    // 0x1412a47fd: mov rcx, rdx
    rcx = v5865;

    // 0x1412a4804: mov rdi, rdx
    rdi = v5865;

    // 0x1412a480b: shr rdi, cl
    rdi = v5880;

    // 0x1412a4825: mov r11, rax
    r11 = v5914;

    // 0x1412a4839: mov rdx, r8
    rdx = v5856;

    // 0x1412a4843: mov rcx, rdx
    rcx = v5945;

    // 0x1412a484a: mov rdi, rdx
    rdi = v5945;

    // 0x1412a486b: mov rdx, rax
    rdx = v5994;

    // 0x1412a4872: mov r14, r12
    r14 = v4901;

    // 0x1412a4880: mov r9, r12
    r9 = v4901;

    // 0x1412a4883: mov r10, qword ptr [rbp - 0x28]
    r10 = v3287;

    // 0x1412a4894: sub rax, r13
    rax = t140;

    // 0x1412a48a2: mov rcx, r11
    rcx = v5921;

    // 0x1412a48a8: sete bl
    rbx = t141;

    // 0x1412a48b5: mov r11, r8
    r11 = v5856;

    // 0x1412a48bf: mov rdi, r8
    rdi = v5856;

    // 0x1412a48c9: mov rcx, rdi
    rcx = v6104;

    // 0x1412a48d0: mov r8, rdi
    r8 = v6104;

    // 0x1412a48da: and bl, r10b
    rbx = t141;

    // 0x1412a4909: mov r10, rdi
    r10 = v6184;

    // 0x1412a491a: mov r8, r11
    r8 = v6082;

    // 0x1412a4924: mov rcx, r8
    rcx = v6215;

    // 0x1412a492b: mov r11, r8
    r11 = v6215;

    // 0x1412a4946: mov rcx, r11
    rcx = v6255;

    // 0x1412a4949: sub rcx, r13
    rcx = t142;

    // 0x1412a494c: sub rcx, rax
    rcx = v6275;

    // 0x1412a4959: add r14, rcx
    r14 = t143;

    // 0x1412a4964: add rcx, r13
    rcx = v5833;

    // 0x1412a4971: sub r12, rcx
    r12 = t144;

    // 0x1412a497e: mov r10, r15
    r10 = v5349;

    // 0x1412a4981: xor r10, rdi
    r10 = t145;

    // 0x1412a4984: imul r10, rdi
    r10 = t146;

    // 0x1412a4988: mov rcx, r10
    rcx = v6336;

    // 0x1412a498b: shr rcx, 0x3c
    rcx = t147;

    // 0x1412a498f: mov rsi, r10
    rsi = v6336;

    // 0x1412a4992: shr rsi, 0x20
    rsi = t148;

    // 0x1412a4996: shr rsi, cl
    rsi = t149;

    // 0x1412a49a3: mov r11, r15
    r11 = v5349;

    // 0x1412a49a6: xor r11, r8
    r11 = t150;

    // 0x1412a49a9: imul r11, r8
    r11 = t151;

    // 0x1412a49ad: mov rcx, r11
    rcx = v6376;

    // 0x1412a49b0: shr rcx, 0x3c
    rcx = t152;

    // 0x1412a49b4: mov rbx, r11
    rbx = v6376;

    // 0x1412a49b7: shr rbx, 0x20
    rbx = t153;

    // 0x1412a49bb: shr rbx, cl
    rbx = t154;

    // 0x1412a49be: xor rsi, r10
    rsi = t155;

    // 0x1412a49c1: imul rsi, rdi
    rsi = t156;

    // 0x1412a49c5: xor rbx, r11
    rbx = t157;

    // 0x1412a49c8: imul rbx, r8
    rbx = t158;

    // 0x1412a49cc: xor rbx, rsi
    rbx = t159;

    // 0x1412a49d9: xor rdi, rbx
    rdi = t160;

    // 0x1412a49e6: mov r10, r15
    r10 = v5349;

    // 0x1412a49e9: xor r10, r8
    r10 = t161;

    // 0x1412a49ec: imul r10, r8
    r10 = t162;

    // 0x1412a49f0: mov rcx, r10
    rcx = v6454;

    // 0x1412a49f3: shr rcx, 0x3c
    rcx = t163;

    // 0x1412a49f7: mov r11, r10
    r11 = v6454;

    // 0x1412a49fa: shr r11, 0x20
    r11 = t164;

    // 0x1412a49fe: shr r11, cl
    r11 = t165;

    // 0x1412a4a01: xor r11, r10
    r11 = t166;

    // 0x1412a4a04: imul r11, r8
    r11 = t167;

    // 0x1412a4a08: xor r11, rsi
    r11 = t168;

    // 0x1412a4a15: xor r10, r11
    r10 = t169;

    // 0x1412a4a22: xor r15, r8
    r15 = t170;

    // 0x1412a4a25: imul r15, r8
    r15 = t171;

    // 0x1412a4a29: mov rcx, r15
    rcx = v6519;

    // 0x1412a4a2c: shr rcx, 0x3c
    rcx = t172;

    // 0x1412a4a30: mov rbx, r15
    rbx = v6519;

    // 0x1412a4a33: shr rbx, 0x20
    rbx = t173;

    // 0x1412a4a37: shr rbx, cl
    rbx = t174;

    // 0x1412a4a3a: or r10, rdi
    r10 = t175;

    // 0x1412a4a3d: xor rbx, r15
    rbx = t176;

    // 0x1412a4a40: imul rbx, r8
    rbx = t177;

    // 0x1412a4a44: xor rbx, rsi
    rbx = t178;

    // 0x1412a4a51: xor rcx, rbx
    rcx = t179;

    // 0x1412a4a54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3571;

    // 0x1412a4a5a: mov r8, r9
    r8 = v6031;

    // 0x1412a4a67: mov r15, rsi
    r15 = v6595;

    // 0x1412a4a6d: or rcx, r10
    rcx = t180;

    // 0x1412a4a74: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4364;

    // 0x1412a4a7b: lea rcx, [rsi + rcx]
    rcx = v6617;

    // 0x1412a4a7f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4671;

    // 0x1412a4a86: mov r9, qword ptr [rsi + rcx]
    r9 = v3797;

    // 0x1412a4a91: setne r11b
    r11 = t181;

    // 0x1412a4a95: mov ebx, dword ptr [rbp - 0x90]
    rbx = t26;

    // 0x1412a4aa7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2991;

    // 0x1412a4aab: xor rdi, rsi
    rdi = t182;

    // 0x1412a4aae: imul rdi, rsi
    rdi = t183;

    // 0x1412a4ab2: mov rcx, rdi
    rcx = v6660;

    // 0x1412a4ab5: shr rcx, 0x3c
    rcx = t184;

    // 0x1412a4ab9: mov r10, rdi
    r10 = v6660;

    // 0x1412a4abc: shr r10, 0x20
    r10 = t185;

    // 0x1412a4ac0: shr r10, cl
    r10 = t186;

    // 0x1412a4ac3: mov rdx, r11
    rdx = v6638;

    // 0x1412a4acb: xor r10, rdi
    r10 = t187;

    // 0x1412a4ace: imul r10, rsi
    r10 = t188;

    // 0x1412a4ad2: xor r10, qword ptr [rbp - 0xa0]
    r10 = t189;

    // 0x1412a4ae0: mov rcx, r10
    rcx = v6716;

    // 0x1412a4ae3: sub rcx, r13
    rcx = t190;

    // 0x1412a4ae6: sub rcx, rax
    rcx = v6736;

    // 0x1412a4ae9: sub rcx, r12
    rcx = v6744;

    // 0x1412a4aec: sub rcx, r14
    rcx = v6752;

    // 0x1412a4af9: add rsi, rcx
    rsi = t191;

    // 0x1412a4afc: add r13, qword ptr [rbp - 0xf0]
    r13 = t192;

    // 0x1412a4b03: add r13, rax
    r13 = v6778;

    // 0x1412a4b06: add r13, r14
    r13 = v6786;

    // 0x1412a4b09: add r13, r12
    r13 = v6794;

    // 0x1412a4b10: add r13, rsi
    r13 = v6802;

    // 0x1412a4b1a: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2805;

    // 0x1412a4b21: mov rdi, r13
    rdi = v6833;

    // 0x1412a4b24: mov r12, qword ptr [rbp - 0x48]
    r12 = v2831;

    // 0x1412a4b28: sub rdi, r12
    rdi = t193;

    // 0x1412a4b2b: mov rax, qword ptr [rbp - 0x10]
    rax = v5559;

    // 0x1412a4b2f: or rax, qword ptr [rbp - 0x58]
    rax = v5672;

    // 0x1412a4b37: or rax, qword ptr [rbp - 0x30]
    rax = v6052;

    // 0x1412a4b3b: or rax, qword ptr [rbp - 0x28]
    rax = v6184;

    // 0x1412a4b4f: sub r9, r12
    r9 = t194;

    // 0x1412a4b52: sub r9, rax
    r9 = v6909;

    // 0x1412a4b55: sub rdi, rax
    rdi = v6839;

    // 0x1412a4b58: add rax, r12
    rax = v6837;

    // 0x1412a4b5f: mov r12, r15
    r12 = v6601;

    // 0x1412a4b69: add rax, r9
    rax = v6933;

    // 0x1412a4b6c: sub rdi, r9
    rdi = v6925;

    // 0x1412a4b77: add rdi, rax
    rdi = v6958;

    // 0x1412a4b86: mov eax, r13d
    rax = t195;

    // 0x1412a4b89: and eax, ecx
    rax = t196;

    // 0x1412a4b8b: add eax, eax
    rax = t197;

    // 0x1412a4b8d: lea ebx, [rcx + r13]
    rbx = t198;

    // 0x1412a4b97: and ebx, r15d
    rbx = t199;

    // 0x1412a4b9a: neg eax
    rax = t200;

    // 0x1412a4b9c: lea r10d, [rax + r13]
    r10 = t201;

    // 0x1412a4ba0: add r10d, 0x5e19b4
    r10 = t202;

    // 0x1412a4ba7: and r10d, r15d
    r10 = t203;

    // 0x1412a4baa: mov rsi, r13
    rsi = v6833;

    // 0x1412a4bad: shr rsi, 0x19
    rsi = t204;

    // 0x1412a4bb1: mov rax, r13
    rax = v6833;

    // 0x1412a4bb4: shr rax, 0x18
    rax = t205;

    // 0x1412a4bb8: and eax, 0xd7c09a
    rax = t206;

    // 0x1412a4bc1: setb dil
    rdi = t207;

    // 0x1412a4bca: seta cl
    rcx = t208;

    // 0x1412a4bcd: add esi, edi
    rsi = t209;

    // 0x1412a4bd5: lea r8d, [rsi + r9]
    r8 = t210;

    // 0x1412a4bd9: mov r11d, r8d
    r11 = t210;

    // 0x1412a4bdc: sub r8d, eax
    r8 = t211;

    // 0x1412a4bdf: sub r8d, ecx
    r8 = t212;

    // 0x1412a4be2: mov ebx, r8d
    rbx = t212;

    // 0x1412a4be5: shl r8, 0x19
    r8 = t213;

    // 0x1412a4be9: or r10, r8
    r10 = t214;

    // 0x1412a4bec: and r11d, r15d
    r11 = t215;

    // 0x1412a4bef: and ebx, r15d
    rbx = t216;

    // 0x1412a4bf2: mov r8, r13
    r8 = v6833;

    // 0x1412a4bf5: shr r8, 0x32
    r8 = t217;

    // 0x1412a4bf9: shr r13, 0x31
    r13 = t218;

    // 0x1412a4bfd: and r13d, 0x429
    r13 = t219;

    // 0x1412a4c0a: setb r14b
    r14 = t220;

    // 0x1412a4c17: sete r9b
    r9 = t221;

    // 0x1412a4c1b: and r9d, edi
    r9 = t222;

    // 0x1412a4c1e: or r9d, r14d
    r9 = t223;

    // 0x1412a4c26: seta sil
    rsi = t224;

    // 0x1412a4c2a: or eax, ecx
    rax = t225;

    // 0x1412a4c2c: neg eax
    rax = t226;

    // 0x1412a4c35: sete dil
    rdi = t227;

    // 0x1412a4c39: and edi, ecx
    rdi = t228;

    // 0x1412a4c3b: or edi, esi
    rdi = t229;

    // 0x1412a4c3d: add edi, r13d
    rdi = t230;

    // 0x1412a4c40: add r9d, r8d
    r9 = t231;

    // 0x1412a4c43: sub r9d, edi
    r9 = t232;

    // 0x1412a4c46: add r9d, 0x2214
    r9 = t233;

    // 0x1412a4c4d: shl r9, 0x32
    r9 = t234;

    // 0x1412a4c5b: and r10, rax
    r10 = t235;

    // 0x1412a4c5e: or r10, r9
    r10 = t236;

    // 0x1412a4c61: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6160;

    // 0x1412a4c72: mov bl, byte ptr [rbp - 0x78]
    rbx = t237;

    // 0x1412a4c7d: or rsi, rdx
    rsi = v7418;

    // 0x1412a4c84: mov rax, qword ptr [rbp - 0xd8]
    rax = v2818;

    // 0x1412a4c92: sub rax, r10
    rax = t238;

    // 0x1412a4c95: imul rax, rsi
    rax = v7456;

    // 0x1412a4c99: add rax, r10
    rax = t239;

    // 0x1412a4ca3: mov r14, qword ptr [rbp - 0x60]
    r14 = v2991;

    // 0x1412a4ca7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x1412a4cab: sub rcx, r14
    rcx = t240;

    // 0x1412a4cae: imul rcx, rsi
    rcx = v7491;

    // 0x1412a4cb2: add rcx, r14
    rcx = t241;

    // 0x1412a4cb9: mov cl, byte ptr [rbp - 4]
    rcx = t242;

    // 0x1412a4cbc: or bl, cl
    rbx = t243;

    // 0x1412a4cc2: setne al
    rax = t244;

    // 0x1412a4cc5: or al, cl
    rax = t244;

    // 0x1412a4cc7: and al, bl
    rax = t244;

    // 0x1412a4cd1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2844;

    // 0x1412a4cd5: imul rdi, rsi
    rdi = v7565;

    // 0x1412a4d07: mov r9, r14
    r9 = v7487;

    // 0x1412a4d0a: xor r9, rax
    r9 = t245;

    // 0x1412a4d0d: imul r9, rax
    r9 = t246;

    // 0x1412a4d11: mov rcx, r9
    rcx = v7604;

    // 0x1412a4d14: shr rcx, 0x3c
    rcx = t247;

    // 0x1412a4d18: mov rdx, r9
    rdx = v7604;

    // 0x1412a4d1b: shr rdx, 0x20
    rdx = t248;

    // 0x1412a4d1f: shr rdx, cl
    rdx = t249;

    // 0x1412a4d2c: mov rbx, r14
    rbx = v7487;

    // 0x1412a4d2f: xor rbx, r11
    rbx = t250;

    // 0x1412a4d32: imul rbx, r11
    rbx = t251;

    // 0x1412a4d36: mov rcx, rbx
    rcx = v7644;

    // 0x1412a4d39: shr rcx, 0x3c
    rcx = t252;

    // 0x1412a4d3d: mov r13, rbx
    r13 = v7644;

    // 0x1412a4d40: shr r13, 0x20
    r13 = t253;

    // 0x1412a4d44: shr r13, cl
    r13 = t254;

    // 0x1412a4d47: xor rdx, r9
    rdx = t255;

    // 0x1412a4d4a: imul rdx, rax
    rdx = t256;

    // 0x1412a4d4e: xor r13, rbx
    r13 = t257;

    // 0x1412a4d51: imul r13, r11
    r13 = t258;

    // 0x1412a4d55: xor r13, rdx
    r13 = t259;

    // 0x1412a4d62: xor rax, r13
    rax = t260;

    // 0x1412a4d6f: add rcx, rax
    rcx = t261;

    // 0x1412a4d72: mov rdx, rsi
    rdx = v7565;

    // 0x1412a4d85: mov r9d, ecx
    r9 = t262;

    // 0x1412a4d88: and r9d, r15d
    r9 = t263;

    // 0x1412a4d8b: lea eax, [rcx + rsi]
    rax = t264;

    // 0x1412a4d8e: and eax, r15d
    rax = t265;

    // 0x1412a4d91: mov r11, rsi
    r11 = v7565;

    // 0x1412a4d94: mov r10, rsi
    r10 = v7565;

    // 0x1412a4da4: mov r14, rcx
    r14 = v7713;

    // 0x1412a4da7: shr r14, 0x19
    r14 = t266;

    // 0x1412a4dab: mov ebx, r14d
    rbx = t267;

    // 0x1412a4dae: and ebx, r15d
    rbx = t268;

    // 0x1412a4db6: seta sil
    rsi = t269;

    // 0x1412a4dba: lea r9d, [rsi + r11]
    r9 = t270;

    // 0x1412a4dbe: add r14d, r9d
    r14 = t271;

    // 0x1412a4dc1: mov edx, r14d
    rdx = t271;

    // 0x1412a4dc4: shl r14, 0x19
    r14 = t272;

    // 0x1412a4dc8: or rax, r14
    rax = t273;

    // 0x1412a4dcb: and edx, r15d
    rdx = t274;

    // 0x1412a4dce: mov r14, r10
    r14 = v7778;

    // 0x1412a4dd9: shr rcx, 0x32
    rcx = t275;

    // 0x1412a4ddd: add ecx, r14d
    rcx = t276;

    // 0x1412a4de5: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5189;

    // 0x1412a4dec: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5208;

    // 0x1412a4df3: mov rdx, qword ptr [rbx + rdx]
    rdx = v3797;

    // 0x1412a4dfb: seta r14b
    r14 = t277;

    // 0x1412a4dff: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4913;

    // 0x1412a4e0a: mov r12, qword ptr [rbp - 0x120]
    r12 = v5223;

    // 0x1412a4e1e: sete dl
    rdx = t278;

    // 0x1412a4e21: and edx, esi
    rdx = t279;

    // 0x1412a4e23: or edx, r14d
    rdx = t280;

    // 0x1412a4e26: add edx, ecx
    rdx = t281;

    // 0x1412a4e28: shl rdx, 0x32
    rdx = t282;

    // 0x1412a4e36: and rax, rcx
    rax = t283;

    // 0x1412a4e39: or rax, rdx
    rax = t284;

    // 0x1412a4e46: imul r9, rax
    r9 = t285;

    // 0x1412a4e4a: add r9, qword ptr [rbp - 0x78]
    r9 = t286;

    // 0x1412a4e4e: add r9, rdi
    r9 = t287;

    // 0x1412a4e56: add r9, r8
    r9 = v7579;

    // 0x1412a4e59: mov r10, qword ptr [rbp - 0x88]
    r10 = v6625;

    // 0x1412a4e66: mov r8, r10
    r8 = v8061;

    // 0x1412a4f04: or rsi, r14
    rsi = v8329;

    // 0x1412a4f07: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2939;

    // 0x1412a4f0e: sub rcx, rsi
    rcx = t288;

    // 0x1412a4f11: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8345;

    // 0x1412a4f16: add rcx, rsi
    rcx = t289;

    // 0x1412a4f23: mov rax, qword ptr [rbp - 0xe8]
    rax = v2952;

    // 0x1412a4f2e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3827;

    // 0x1412a4f3d: add rax, rdx
    rax = v8373;

    // 0x1412a4f40: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6052;

    // 0x1412a4f44: or rdx, qword ptr [rbp - 0x28]
    rdx = v6184;

    // 0x1412a4f53: add rdi, rax
    rdi = v8387;

    // 0x1412a4f81: xor rax, r13
    rax = t290;

    // 0x1412a4f8e: add r13, rax
    r13 = t291;

    // 0x1412a4f91: mov rax, qword ptr [rbp - 0xf8]
    rax = v6601;

    // 0x1412a4f9c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2844;

    // 0x1412a4fa0: lea esi, [rdx + r13]
    rsi = t292;

    // 0x1412a4fa4: and esi, r15d
    rsi = t293;

    // 0x1412a4fa7: mov r14, r13
    r14 = v8473;

    // 0x1412a4faa: shr r14, 0x19
    r14 = t294;

    // 0x1412a4fb3: seta dl
    rdx = t295;

    // 0x1412a4fb6: add r14d, edx
    r14 = t296;

    // 0x1412a4fb9: add r11d, r14d
    r11 = t297;

    // 0x1412a4fbc: and r15d, r11d
    r15 = t298;

    // 0x1412a4fbf: shl r11, 0x19
    r11 = t299;

    // 0x1412a4fc3: or rsi, r11
    rsi = t300;

    // 0x1412a4fc6: shr r13, 0x32
    r13 = t301;

    // 0x1412a4fca: add r13d, dword ptr [rbp - 0x80]
    r13 = t302;

    // 0x1412a4fde: mov r11, qword ptr [rbp - 0x98]
    r11 = v6814;

    // 0x1412a4fe5: lea r11, [r15 + r11 + 0x1765a]
    r11 = t303;

    // 0x1412a4fed: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1412a4ff8: mov r15, qword ptr [rbp - 0x90]
    r15 = v6989;

    // 0x1412a5004: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7468;

    // 0x1412a5010: mov r15, qword ptr [rbp - 0x48]
    r15 = v7503;

    // 0x1412a5024: seta bl
    rbx = t304;

    // 0x1412a5039: sete r9b
    r9 = t305;

    // 0x1412a503d: and r9d, edx
    r9 = t306;

    // 0x1412a5040: or r9d, ebx
    r9 = t307;

    // 0x1412a5043: add r9d, r13d
    r9 = t308;

    // 0x1412a5050: and rsi, rcx
    rsi = t309;

    // 0x1412a5053: shl r9, 0x32
    r9 = t310;

    // 0x1412a5057: or rsi, r9
    rsi = t311;

    // 0x1412a5064: imul rdx, rsi
    rdx = t312;

    // 0x1412a5068: sub rdx, rdi
    rdx = t313;

    // 0x1412a506b: sub rdx, r8
    rdx = v8749;

    // 0x1412a506e: mov r14, qword ptr [rbp - 0x20]
    r14 = v6698;

    // 0x1412a5076: add rdx, rdi
    rdx = v8427;

    // 0x1412a5079: add rdx, r8
    rdx = v8771;

    // 0x1412a5084: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2965;

    // 0x1412a508b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5856;

    // 0x1412a5092: sub rcx, rdi
    rcx = t314;

    // 0x1412a5095: mov r15, qword ptr [rbp - 0x30]
    r15 = v8397;

    // 0x1412a50a7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2846;

    // 0x1412a50b1: sub rdx, rdi
    rdx = t315;

    // 0x1412a50b4: sub rdx, rcx
    rdx = v8827;

    // 0x1412a50c1: add rsi, rdx
    rsi = t316;

    // 0x1412a50c4: mov rbx, rax
    rbx = v8481;

    // 0x1412a50cb: add rsi, rcx
    rsi = v8812;

    // 0x1412a50ce: add rdi, rsi
    rdi = v8798;

    // 0x1412a50d8: add rsi, rdi
    rsi = v8867;

    // 0x1412a50e3: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2978;

    // 0x1412a50ea: sub r10, rdx
    r10 = t317;

    // 0x1412a50f1: mov rax, qword ptr [rbp - 0xc0]
    rax = v7389;

    // 0x1412a50f8: sub rax, rdx
    rax = t318;

    // 0x1412a50fb: sub rax, r10
    rax = v8922;

    // 0x1412a5102: add rax, r10
    rax = v8916;

    // 0x1412a5105: add rdx, rax
    rdx = v8906;

    // 0x1412a510f: add rax, rdx
    rax = v8950;

    // 0x1412a511a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2991;

    // 0x1412a511e: mov rax, qword ptr [rbp - 0x40]
    rax = v7931;

    // 0x1412a5122: sub rdx, rax
    rdx = t319;

    // 0x1412a5125: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8993;

    // 0x1412a512a: add rdx, rax
    rdx = t320;

    // 0x1412a5142: mov rcx, r8
    rcx = v8818;

    // 0x1412a5155: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2792;

    // 0x1412a515c: mov rdi, r9
    rdi = v9053;

    // 0x1412a5162: add rdi, qword ptr [rbp - 0xa0]
    rdi = t321;

    // 0x1412a516d: sub rdi, rsi
    rdi = v9065;

    // 0x1412a517a: add r8, rdi
    r8 = t322;

    // 0x1412a517d: add rsi, rdx
    rsi = v9026;

    // 0x1412a5191: add rdx, r8
    rdx = v9105;

    // 0x1412a51a6: add rdx, qword ptr [rbp - 0xb0]
    rdx = t323;

    // 0x1412a51bf: mov r10, qword ptr [rbp - 0x68]
    r10 = v2922;

    // 0x1412a51c3: mov r8, r9
    r8 = v9053;

    // 0x1412a51ca: add r8, rdx
    r8 = v9161;

    // 0x1412a51e4: add rdx, rdi
    rdx = v9163;

    // 0x1412a51e7: add rdx, r8
    rdx = v9203;

    // 0x1412a521f: add rdi, rdx
    rdi = v9262;

    // 0x1412a5234: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5327;

    // 0x1412a523b: imul rdx, rcx
    rdx = t324;

    // 0x1412a5249: imul rsi, rcx
    rsi = t325;

    // 0x1412a5257: add rdi, rsi
    rdi = t326;

    // 0x1412a525f: sub rsi, rdi
    rsi = v9299;

    // 0x1412a526c: add r8, rsi
    r8 = t327;

    // 0x1412a5273: sub rsi, r8
    rsi = v9317;

    // 0x1412a5280: add r9, rsi
    r9 = t328;

    // 0x1412a5287: sub rsi, r9
    rsi = v9339;

    // 0x1412a5294: add rsi, rax
    rsi = t329;

    // 0x1412a529b: add rdx, r10
    rdx = t330;

    // 0x1412a529e: add rdx, rdi
    rdx = v9383;

    // 0x1412a52a1: add rdx, r8
    rdx = v9391;

    // 0x1412a52a4: add rdx, r9
    rdx = v9399;

    // 0x1412a52a7: add rdx, rsi
    rdx = v9407;

    // 0x1412a52b4: add rax, rdx
    rax = t331;

    // 0x1412a52b7: add rax, r11
    rax = t332;

    // 0x1412a52c1: pop rbp
    rbp = v2057;

    // 0x14040dbe2: mov rsp, r12
    rsp = v8603;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8616;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8629;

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
    rsi = v8642;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8357;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8779;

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
    rbx = v8887;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8970;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9005;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040dbf2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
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

    // 0x1403c9bb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417cada1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417cadb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412a3dda: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412a3de9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x79;
    *(uint8_t*)0x7fff001fed46 = 0x2e;
    *(uint8_t*)0x7fff001fed45 = 0x10;
    *(uint8_t*)0x7fff001fed44 = 0xc3;
    *(uint8_t*)0x7fff001fed43 = 0x17;
    *(uint8_t*)0x7fff001fed42 = 0x20;
    *(uint8_t*)0x7fff001fed41 = 0xbb;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1412a3df5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t417;
    *(uint8_t*)0x7fff001fed76 = t418;
    *(uint8_t*)0x7fff001fed75 = t419;
    *(uint8_t*)0x7fff001fed74 = t420;
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1412a3e01: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x1412a3e10: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1412a3e2e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaac2810a493801fb;

    // 0x1412a3e42: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaac2810a493801fc;

    // 0x1412a3e7b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2922;

    // 0x1412a3e8b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t438;
    *(uint8_t*)0x7fff001fed56 = t439;
    *(uint8_t*)0x7fff001fed55 = t440;
    *(uint8_t*)0x7fff001fed54 = t441;
    *(uint8_t*)0x7fff001fed53 = t442;
    *(uint8_t*)0x7fff001fed52 = t443;
    *(uint8_t*)0x7fff001fed51 = t444;
    *(uint64_t*)0x7fff001fed50 = v2939;

    // 0x1412a3e9a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2952;

    // 0x1412a3ea9: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t445;
    *(uint8_t*)0x7fff001fecf6 = t446;
    *(uint8_t*)0x7fff001fecf5 = t447;
    *(uint8_t*)0x7fff001fecf4 = t448;
    *(uint8_t*)0x7fff001fecf3 = t449;
    *(uint8_t*)0x7fff001fecf2 = t450;
    *(uint8_t*)0x7fff001fecf1 = t451;
    *(uint64_t*)0x7fff001fecf0 = v2965;

    // 0x1412a3eb8: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t452;
    *(uint8_t*)0x7fff001fecee = t453;
    *(uint8_t*)0x7fff001feced = t454;
    *(uint8_t*)0x7fff001fecec = t455;
    *(uint8_t*)0x7fff001feceb = t456;
    *(uint8_t*)0x7fff001fecea = t457;
    *(uint8_t*)0x7fff001fece9 = t458;
    *(uint64_t*)0x7fff001fece8 = v2978;

    // 0x1412a3ec7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v2991;

    // 0x1412a3ecb: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001fede7 = t431;
    *(uint8_t*)0x7fff001fede6 = t432;
    *(uint8_t*)0x7fff001fede5 = t433;
    *(uint8_t*)0x7fff001fede4 = t434;
    *(uint8_t*)0x7fff001fede3 = t435;
    *(uint8_t*)0x7fff001fede2 = t436;
    *(uint8_t*)0x7fff001fede1 = t437;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1412a3ef0: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001fede7 = t452;
    *(uint8_t*)0x7fff001fede6 = t453;
    *(uint8_t*)0x7fff001fede5 = t454;
    *(uint8_t*)0x7fff001fede4 = t455;
    *(uint8_t*)0x7fff001fede3 = t456;
    *(uint8_t*)0x7fff001fede2 = t457;
    *(uint8_t*)0x7fff001fede1 = t458;
    *(uint64_t*)0x7fff001fede0 = v2978;

    // 0x1412a3f04: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2910;

    // 0x1412a3f19: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fede7 = t445;
    *(uint8_t*)0x7fff001fede6 = t446;
    *(uint8_t*)0x7fff001fede5 = t447;
    *(uint8_t*)0x7fff001fede4 = t448;
    *(uint8_t*)0x7fff001fede3 = t449;
    *(uint8_t*)0x7fff001fede2 = t450;
    *(uint8_t*)0x7fff001fede1 = t451;
    *(uint64_t*)0x7fff001fede0 = v2965;

    // 0x1412a3f51: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3140;

    // 0x1412a3f5d: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x1412a3f7d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfefaada1650c58ba;

    // 0x1412a3f86: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3202;

    // 0x1412a3f8d: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x1412a3fb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xec5e3f102057d3bf;

    // 0x1412a3fc6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xec5e3f102057d3c0;

    // 0x1412a3feb: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0x79089000;

    // 0x1412a3ff9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3293;

    // 0x1412a4001: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1412a400e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x48;

    // 0x1412a4025: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3405;

    // 0x1412a4029: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a4069: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3287;

    // 0x1412a412e: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3735;

    // 0x1412a4138: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a414d: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fede0 = v3797;

    // 0x1412a416c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x45;
    *(uint8_t*)0x7fff001fed66 = 0x26;
    *(uint8_t*)0x7fff001fed65 = 0x87;
    *(uint8_t*)0x7fff001fed64 = 0xf1;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0xd7;
    *(uint8_t*)0x7fff001fed61 = 0xe7;
    *(uint64_t*)0x7fff001fed60 = v2846;

    // 0x1412a418e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xf;
    *(uint8_t*)0x7fff001fed6e = 0x7b;
    *(uint8_t*)0x7fff001fed6d = 0x5c;
    *(uint8_t*)0x7fff001fed6c = 0xc7;
    *(uint8_t*)0x7fff001fed6b = 0x47;
    *(uint8_t*)0x7fff001fed6a = 0x63;
    *(uint8_t*)0x7fff001fed69 = 0xe2;
    *(uint64_t*)0x7fff001fed68 = v3827;

    // 0x1412a41a1: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3571;

    // 0x1412a41b6: mov qword ptr [rax + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0x5c;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xe2;
    *(uint64_t*)0x7fff001ff008 = v3938;

    // 0x1412a41ca: cmp r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x50;

    // 0x1412a41e8: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a420c: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4053;

    // 0x1412a4229: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4094;

    // 0x1412a4238: cmp esi, 0x58
    *(bytes<0>*)<sym> = 0x79089000;

    // 0x1412a424c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7481054;

    // 0x1412a4302: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4364;

    // 0x1412a431b: cmp r11, rax
    *(bytes<0>*)<sym> = t466;

    // 0x1412a4350: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v4388;

    // 0x1412a4361: cmp r11, rax
    *(bytes<0>*)<sym> = t474;

    // 0x1412a436c: and eax, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1412a4370: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t476;
    *(uint8_t*)0x7fff001feda2 = t477;
    *(uint8_t*)0x7fff001feda1 = t478;
    *(uint32_t*)0x7fff001feda0 = v4492;

    // 0x1412a43ae: cmp r11, rax
    *(bytes<0>*)<sym> = t479;

    // 0x1412a43b4: mov eax, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1412a43b6: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = t480;

    // 0x1412a43dc: and ecx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1412a43fd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4671;

    // 0x1412a4406: cmp r10d, 0x60
    *(bytes<0>*)<sym> = 0x79089000;

    // 0x1412a441a: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7481054;

    // 0x1412a44c3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x68;
    *(uint8_t*)0x7fff001fed06 = 0x42;
    *(uint8_t*)0x7fff001fed05 = 0x33;
    *(uint8_t*)0x7fff001fed04 = 0xee;
    *(uint8_t*)0x7fff001fed03 = 0xf6;
    *(uint8_t*)0x7fff001fed02 = 0x85;
    *(uint8_t*)0x7fff001fed01 = 0xa4;
    *(uint64_t*)0x7fff001fed00 = v4913;

    // 0x1412a45b5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v5189;

    // 0x1412a45c0: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5208;

    // 0x1412a45cb: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5223;

    // 0x1412a4613: cmp r10, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1412a461e: and eax, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1412a4623: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t484;
    *(uint8_t*)0x7fff001fed7e = t485;
    *(uint8_t*)0x7fff001fed7d = t486;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint8_t*)0x7fff001fed7b = t488;
    *(uint8_t*)0x7fff001fed7a = t489;
    *(uint8_t*)0x7fff001fed79 = t490;
    *(uint64_t*)0x7fff001fed78 = v5327;

    // 0x1412a46f4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5559;

    // 0x1412a473e: cmp r11, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x1412a4763: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5672;

    // 0x1412a4796: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t492;
    *(uint8_t*)0x7fff001fed86 = t493;
    *(uint8_t*)0x7fff001fed85 = t494;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint8_t*)0x7fff001fed83 = t496;
    *(uint8_t*)0x7fff001fed82 = t497;
    *(uint8_t*)0x7fff001fed81 = t498;
    *(uint64_t*)0x7fff001fed80 = v5743;

    // 0x1412a4828: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xde;
    *(uint8_t*)0x7fff001fed2e = 0x28;
    *(uint8_t*)0x7fff001fed2d = 0xf0;
    *(uint8_t*)0x7fff001fed2c = 0x65;
    *(uint8_t*)0x7fff001fed2b = 0x6c;
    *(uint8_t*)0x7fff001fed2a = 0x53;
    *(uint8_t*)0x7fff001fed29 = 0xa4;
    *(uint64_t*)0x7fff001fed28 = v5914;

    // 0x1412a486e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5994;

    // 0x1412a489a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6052;

    // 0x1412a48b8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x28;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0x4b;
    *(uint8_t*)0x7fff001fed24 = 0x91;
    *(uint8_t*)0x7fff001fed23 = 0x53;
    *(uint8_t*)0x7fff001fed22 = 0xbd;
    *(uint8_t*)0x7fff001fed21 = 0x39;
    *(uint64_t*)0x7fff001fed20 = v5856;

    // 0x1412a48f4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9f;
    *(uint8_t*)0x7fff001fed36 = 0x74;
    *(uint8_t*)0x7fff001fed35 = 0xfc;
    *(uint8_t*)0x7fff001fed34 = 0x14;
    *(uint8_t*)0x7fff001fed33 = 0xbc;
    *(uint8_t*)0x7fff001fed32 = 0x5;
    *(uint8_t*)0x7fff001fed31 = 0xe7;
    *(uint64_t*)0x7fff001fed30 = v6160;

    // 0x1412a490c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6184;

    // 0x1412a493f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xa8;
    *(uint8_t*)0x7fff001fed8e = 0x7c;
    *(uint8_t*)0x7fff001fed8d = 0x81;
    *(uint8_t*)0x7fff001fed8c = 0x2f;
    *(uint8_t*)0x7fff001fed8b = 0x47;
    *(uint8_t*)0x7fff001fed8a = 0xf6;
    *(uint8_t*)0x7fff001fed89 = 0x5e;
    *(uint64_t*)0x7fff001fed88 = v6255;

    // 0x1412a4a8a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x28;
    *(uint8_t*)0x7fff001fedae = 0x38;
    *(uint8_t*)0x7fff001fedad = 0x4b;
    *(uint8_t*)0x7fff001fedac = 0x91;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0xbd;
    *(uint8_t*)0x7fff001feda9 = 0x39;
    *(uint64_t*)0x7fff001feda8 = v6625;

    // 0x1412a4ad9: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t499;
    *(uint8_t*)0x7fff001fed96 = t500;
    *(uint8_t*)0x7fff001fed95 = t501;
    *(uint8_t*)0x7fff001fed94 = t502;
    *(uint8_t*)0x7fff001fed93 = t503;
    *(uint8_t*)0x7fff001fed92 = t504;
    *(uint8_t*)0x7fff001fed91 = t505;
    *(uint64_t*)0x7fff001fed90 = v6716;

    // 0x1412a4b13: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t506;
    *(uint8_t*)0x7fff001fed9e = t507;
    *(uint8_t*)0x7fff001fed9d = t508;
    *(uint8_t*)0x7fff001fed9c = t509;
    *(uint8_t*)0x7fff001fed9b = t510;
    *(uint8_t*)0x7fff001fed9a = t511;
    *(uint8_t*)0x7fff001fed99 = t512;
    *(uint64_t*)0x7fff001fed98 = v6814;

    // 0x1412a4b33: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6849;

    // 0x1412a4b62: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6601;

    // 0x1412a4b73: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6698;

    // 0x1412a4b7a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v6989;

    // 0x1412a4b86: mov eax, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x1412a4b89: and eax, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1412a4b8b: add eax, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1412a4b8d: lea ebx, [rcx + r13]
    *(bytes<0>*)<sym> = t523;

    // 0x1412a4b97: and ebx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x1412a4b9a: neg eax
    *(bytes<0>*)<sym> = t525;

    // 0x1412a4b9c: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t526;

    // 0x1412a4ba0: add r10d, 0x5e19b4
    *(bytes<0>*)<sym> = t527;

    // 0x1412a4ba7: and r10d, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x1412a4bb8: and eax, 0xd7c09a
    *(bytes<0>*)<sym> = t529;

    // 0x1412a4bbf: cmp ebx, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x1412a4bc7: cmp r10d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x1412a4bcd: add esi, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1412a4bd5: lea r8d, [rsi + r9]
    *(bytes<0>*)<sym> = t533;

    // 0x1412a4bdc: sub r8d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1412a4bdf: sub r8d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1412a4bec: and r11d, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1412a4bef: and ebx, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x1412a4bfd: and r13d, 0x429
    *(bytes<0>*)<sym> = t538;

    // 0x1412a4c07: cmp r11d, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x1412a4c11: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x1412a4c1b: and r9d, edi
    *(bytes<0>*)<sym> = t541;

    // 0x1412a4c1e: or r9d, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x1412a4c23: cmp ebx, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x1412a4c2a: or eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x1412a4c2c: neg eax
    *(bytes<0>*)<sym> = t545;

    // 0x1412a4c30: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t546;

    // 0x1412a4c39: and edi, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1412a4c3b: or edi, esi
    *(bytes<0>*)<sym> = t548;

    // 0x1412a4c3d: add edi, r13d
    *(bytes<0>*)<sym> = t549;

    // 0x1412a4c40: add r9d, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x1412a4c43: sub r9d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x1412a4c46: add r9d, 0x2214
    *(bytes<0>*)<sym> = t552;

    // 0x1412a4c80: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7425;

    // 0x1412a4c8b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t553;
    *(uint8_t*)0x7fff001fed76 = t554;
    *(uint8_t*)0x7fff001fed75 = t555;
    *(uint8_t*)0x7fff001fed74 = t556;
    *(uint8_t*)0x7fff001fed73 = t557;
    *(uint8_t*)0x7fff001fed72 = t558;
    *(uint8_t*)0x7fff001fed71 = t559;
    *(uint64_t*)0x7fff001fed70 = v7389;

    // 0x1412a4c9c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t560;
    *(uint8_t*)0x7fff001fed5e = t561;
    *(uint8_t*)0x7fff001fed5d = t562;
    *(uint8_t*)0x7fff001fed5c = t563;
    *(uint8_t*)0x7fff001fed5b = t564;
    *(uint8_t*)0x7fff001fed5a = t565;
    *(uint8_t*)0x7fff001fed59 = t566;
    *(uint64_t*)0x7fff001fed58 = v7468;

    // 0x1412a4cb5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v7503;

    // 0x1412a4d79: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x3c;
    *(uint8_t*)0x7fff001fedbe = 0x5b;
    *(uint8_t*)0x7fff001fedbd = 0xf7;
    *(uint8_t*)0x7fff001fedbc = 0xd5;
    *(uint8_t*)0x7fff001fedbb = 0x86;
    *(uint8_t*)0x7fff001fedba = 0xf7;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v7723;

    // 0x1412a4d82: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x1f;
    *(uint8_t*)0x7fff001fee1d = 0xf0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x1ff000;

    // 0x1412a4d85: mov r9d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1412a4d88: and r9d, r15d
    *(bytes<0>*)<sym> = t575;

    // 0x1412a4d8b: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t576;

    // 0x1412a4d8e: and eax, r15d
    *(bytes<0>*)<sym> = t577;

    // 0x1412a4da1: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x3f;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0x80;
    *(uint32_t*)0x7fff001fee2c = 0x3fff80;

    // 0x1412a4dab: mov ebx, r14d
    *(bytes<0>*)<sym> = t578;

    // 0x1412a4dae: and ebx, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x1412a4db3: cmp r9d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1412a4dba: lea r9d, [rsi + r11]
    *(bytes<0>*)<sym> = t581;

    // 0x1412a4dbe: add r14d, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1412a4dcb: and edx, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1412a4dd5: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7878;

    // 0x1412a4ddd: add ecx, r14d
    *(bytes<0>*)<sym> = t584;

    // 0x1412a4de3: cmp ebx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1412a4df7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x28;
    *(uint8_t*)0x7fff001fedf6 = 0x38;
    *(uint8_t*)0x7fff001fedf5 = 0x4b;
    *(uint8_t*)0x7fff001fedf4 = 0x91;
    *(uint8_t*)0x7fff001fedf3 = 0x53;
    *(uint8_t*)0x7fff001fedf2 = 0xbd;
    *(uint8_t*)0x7fff001fedf1 = 0x39;
    *(uint64_t*)0x7fff001fedf0 = v7931;

    // 0x1412a4e11: mov qword ptr [r12 + rbx], rdx
    *(uint8_t*)0x7fff001fede7 = 0x68;
    *(uint8_t*)0x7fff001fede6 = 0x42;
    *(uint8_t*)0x7fff001fede5 = 0x33;
    *(uint8_t*)0x7fff001fede4 = 0xee;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0x85;
    *(uint8_t*)0x7fff001fede1 = 0xa4;
    *(uint64_t*)0x7fff001fede0 = v7946;

    // 0x1412a4e17: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t586;

    // 0x1412a4e21: and edx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x1412a4e23: or edx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x1412a4e26: add edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x1412a4e82: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xffbd3909;

    // 0x1412a4e8a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1412a4ebc: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x25c8aa;

    // 0x1412a4ec6: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x25c8aa;

    // 0x1412a4edd: test eax, 0x1800001
    *(bytes<0>*)<sym> = 0x1800000;

    // 0x1412a4ee9: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xff800000;

    // 0x1412a4f48: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8397;

    // 0x1412a4fa0: lea esi, [rdx + r13]
    *(bytes<0>*)<sym> = t590;

    // 0x1412a4fa4: and esi, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x1412a4fb0: cmp dword ptr [rbp - 0x14], esi
    *(bytes<0>*)<sym> = t592;

    // 0x1412a4fb6: add r14d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x1412a4fb9: add r11d, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x1412a4fbc: and r15d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x1412a4fca: add r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t596;

    // 0x1412a4fd0: cmp dword ptr [rbp - 4], r15d
    *(bytes<0>*)<sym> = t597;

    // 0x1412a4ff4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t598;
    *(uint8_t*)0x7fff001fee46 = t599;
    *(uint8_t*)0x7fff001fee45 = t600;
    *(uint8_t*)0x7fff001fee44 = t601;
    *(uint8_t*)0x7fff001fee43 = t602;
    *(uint8_t*)0x7fff001fee42 = t603;
    *(uint8_t*)0x7fff001fee41 = t604;
    *(uint64_t*)0x7fff001fee40 = v8601;

    // 0x1412a4fff: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v8616;

    // 0x1412a500b: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t612;
    *(uint8_t*)0x7fff001fee76 = t613;
    *(uint8_t*)0x7fff001fee75 = t614;
    *(uint8_t*)0x7fff001fee74 = t615;
    *(uint8_t*)0x7fff001fee73 = t616;
    *(uint8_t*)0x7fff001fee72 = t617;
    *(uint8_t*)0x7fff001fee71 = t618;
    *(uint64_t*)0x7fff001fee70 = v8629;

    // 0x1412a5014: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t619;
    *(uint8_t*)0x7fff001feece = t620;
    *(uint8_t*)0x7fff001feecd = t621;
    *(uint8_t*)0x7fff001feecc = t622;
    *(uint8_t*)0x7fff001feecb = t623;
    *(uint8_t*)0x7fff001feeca = t624;
    *(uint8_t*)0x7fff001feec9 = t625;
    *(uint64_t*)0x7fff001feec8 = v8642;

    // 0x1412a501c: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8053;

    // 0x1412a5027: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t626;
    *(uint8_t*)0x7fff001fef2e = t627;
    *(uint8_t*)0x7fff001fef2d = t628;
    *(uint8_t*)0x7fff001fef2c = t629;
    *(uint8_t*)0x7fff001fef2b = t630;
    *(uint8_t*)0x7fff001fef2a = t631;
    *(uint8_t*)0x7fff001fef29 = t632;
    *(uint64_t*)0x7fff001fef28 = v8357;

    // 0x1412a5032: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t633;

    // 0x1412a503d: and r9d, edx
    *(bytes<0>*)<sym> = t634;

    // 0x1412a5040: or r9d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x1412a5043: add r9d, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x1412a507c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xf;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0x5c;
    *(uint8_t*)0x7fff001fef34 = 0xc7;
    *(uint8_t*)0x7fff001fef33 = 0x47;
    *(uint8_t*)0x7fff001fef32 = 0x63;
    *(uint8_t*)0x7fff001fef31 = 0xe2;
    *(uint64_t*)0x7fff001fef30 = v8779;

    // 0x1412a50db: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t637;
    *(uint8_t*)0x7fff001fef96 = t638;
    *(uint8_t*)0x7fff001fef95 = t639;
    *(uint8_t*)0x7fff001fef94 = t640;
    *(uint8_t*)0x7fff001fef93 = t641;
    *(uint8_t*)0x7fff001fef92 = t642;
    *(uint8_t*)0x7fff001fef91 = t643;
    *(uint64_t*)0x7fff001fef90 = v8887;

    // 0x1412a5112: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t644;
    *(uint8_t*)0x7fff001fef9e = t645;
    *(uint8_t*)0x7fff001fef9d = t646;
    *(uint8_t*)0x7fff001fef9c = t647;
    *(uint8_t*)0x7fff001fef9b = t648;
    *(uint8_t*)0x7fff001fef9a = t649;
    *(uint8_t*)0x7fff001fef99 = t650;
    *(uint64_t*)0x7fff001fef98 = v8970;

    // 0x1412a512d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v9005;

    // 0x1412a5194: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x8;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0x27;
    *(uint8_t*)0x7fff001fefda = 0x50;
    *(uint8_t*)0x7fff001fefd9 = 0x3c;
    *(uint64_t*)0x7fff001fefd8 = v9117;

    // 0x1412a51fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint64_t*)0x7fff001fefe0 = v9229;

    // 0x1412a5222: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xbd;
    *(uint64_t*)0x7fff001fefe8 = v9270;

    // 0x14040dbe5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14040dbea;

    // 0x14040dbf2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14040dbf6;

    // 0xf7b5cc74763f721: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = 0x5c;
```

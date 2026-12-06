# Devirtualized pseudocode — chain driver_1404989e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404989e8` |
| seed | `0x12410e6abc607638` |
| insns_emulated | `4000` |
| expected_insns | `1124` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25bc4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1100 |
| raw mem_writes | 6781 |
| stmts after lifting | 2410 |
| constant-only writes before fold | 1153 |
| constant-only writes after fold  | 1153 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 613 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25bc6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2808)
    t3 = (v2858 * v2809)
    t4 = (v2971 - v2866)
    t5 = (v2993 + v2866)
    t6 = (v3249 * v2870)
    t7 = (v3277 + v3285)
    t8 = (v3343 - v3299)
    t9 = (v3359 + v3351)
   t10 = (v3299 + v3333)
   t11 = (v3203 + v3413)
   t12 = (v3451 * v3190)
   t13 = (v3457 & v3453)
   t14 = (v3488 & v3490)
   t15 = (v3506 >> 0x21)
   t16 = zext<?>(v3523)
   t17 = (v3524 << 0x21)
   t18 = (v3492 - v3539)
   t19 = (v3541 + v3532)
   t20 = (v3576 * v3289)
   t21 = (v3594 + v3602)
   t22 = (v3634 - v3642)
   t23 = (v3654 + v3646)
   t24 = (v3642 + v3539)
   t25 = (v3706 & v3490)
   t26 = zext<?>(v3736)
   t27 = (v3737 << 0x21)
   t28 = (v3714 - v3539)
   t29 = (v3752 + v3745)
   t30 = zext<?>(v3798)
   t31 = zext<?>(v3803)
   t32 = zext<?>(v3808)
   t33 = zext<?>(v3817)
   t34 = zext<?>(v3828)
   t35 = zext<?>(v3836)
   t36 = zext<?>(v3839)
   t37 = zext<?>(v3850)
   t38 = zext<?>(v3906)
   t39 = zext<?>(v3930)
   t40 = zext<?>(v3938)
   t41 = zext<?>(v3968)
   t42 = concat(extract<63:16>(v3969), (extract<15:0>(v3968) + zext<?>(v3994)))
   t43 = zext<?>(v4008)
   t44 = zext<?>(v4017)
   t45 = zext<?>(v4025)
   t46 = (v4104 * v3289)
   t47 = (v4116 + v4112)
   t48 = (v4118 + v4169)
   t49 = (v4224 * v3190)
   t50 = (v4232 ^ v4230)
   t51 = (v4236 * v4230)
   t52 = (v4247 >> 0x3c)
   t53 = (v4256 >> 0x20)
   t54 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t55 = (v4274 ^ v4272)
   t56 = (v4276 * v4272)
   t57 = (v4287 >> 0x3c)
   t58 = (v4296 >> 0x20)
   t59 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t60 = (v4265 ^ v4243)
   t61 = (v4312 * v4230)
   t62 = (v4305 ^ v4283)
   t63 = (v4323 * v4272)
   t64 = (v4319 ^ v4330)
   t65 = (v4341 ^ v4334)
   t66 = (v4354 ^ v4350)
   t67 = (v4356 * v4350)
   t68 = (v4367 >> 0x3c)
   t69 = (v4376 >> 0x20)
   t70 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
   t71 = (v4385 ^ v4363)
   t72 = (v4392 * v4350)
   t73 = (v4399 ^ v4330)
   t74 = (v4421 ^ v4403)
   t75 = (v4423 | v4343)
   t76 = concat(0x0, ((v4448 == 1) ? 0x1 : 0x0))
   t77 = (v4454 ^ v4452)
   t78 = (v4467 * v4452)
   t79 = (v4478 >> 0x3c)
   t80 = (v4487 >> 0x20)
   t81 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t82 = (v4496 ^ v4474)
   t83 = (v4503 * v4452)
   t84 = (v4510 ^ v4330)
   t85 = concat(0x0, ((v4529 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4535)
   t87 = (v4216 * v4536)
   t88 = (v4562 - v4432)
   t89 = (v4574 + v4570)
   t90 = (v4590 + v4432)
   t91 = (v5134 ^ v5130)
   t92 = (v5136 * v5130)
   t93 = (v5147 >> 0x3c)
   t94 = (v5156 >> 0x20)
   t95 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
   t96 = (v5165 ^ v5143)
   t97 = (v5192 * v5130)
   t98 = (v5205 ^ v5203)
   t99 = (v5209 * v5203)
  t100 = (v5220 >> 0x3c)
  t101 = (v5229 >> 0x20)
  t102 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
  t103 = (v5238 ^ v5216)
  t104 = (v5245 * v5203)
  t105 = (v5199 ^ v5252)
  t106 = (v5263 ^ v5256)
  t107 = (v5132 ^ v5272)
  t108 = (v5274 * v5272)
  t109 = (v5285 >> 0x3c)
  t110 = (v5294 >> 0x20)
  t111 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
  t112 = (v5303 ^ v5281)
  t113 = (v5310 * v5272)
  t114 = (v5317 ^ v5252)
  t115 = (v5330 ^ v5328)
  t116 = (v5334 * v5328)
  t117 = (v5345 >> 0x3c)
  t118 = (v5354 >> 0x20)
  t119 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t120 = (v5370 ^ v5321)
  t121 = (v5372 | v5265)
  t122 = (v5363 ^ v5341)
  t123 = (v5386 * v5328)
  t124 = (v5393 ^ v5252)
  t125 = (v5404 ^ v5397)
  t126 = (v5406 | v5379)
  t127 = concat(0x0, ((v5454 == 1) ? 0x1 : 0x0))
  t128 = (v5462 ^ v5460)
  t129 = (v5464 * v5460)
  t130 = (v5475 >> 0x3c)
  t131 = (v5484 >> 0x20)
  t132 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t133 = zext<?>(v5500)
  t134 = (v5493 ^ v5471)
  t135 = (v5519 * v5460)
  t136 = (v5526 ^ v5252)
  t137 = (v5556 - v5548)
  t138 = (v5566 + v5558)
  t139 = (v5568 * v5501)
  t140 = (v5576 + v5548)
  t141 = (v5592 ^ v5588)
  t142 = (v5594 * v5588)
  t143 = (v5605 >> 0x3c)
  t144 = (v5614 >> 0x20)
  t145 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t146 = (v5623 ^ v5601)
  t147 = (v5639 ^ v5637)
  t148 = (v5641 * v5637)
  t149 = (v5652 >> 0x3c)
  t150 = (v5661 >> 0x20)
  t151 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t152 = (v5630 * v5588)
  t153 = (v5670 ^ v5648)
  t154 = (v5681 * v5637)
  t155 = (v5688 ^ v5677)
  t156 = (v5701 ^ v5699)
  t157 = (v5703 * v5699)
  t158 = (v5714 >> 0x3c)
  t159 = (v5723 >> 0x20)
  t160 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t161 = (v5739 ^ v5692)
  t162 = (v5732 ^ v5710)
  t163 = (v5748 * v5699)
  t164 = (v5755 ^ v5677)
  t165 = (v5766 ^ v5759)
  t166 = (v5768 | v5741)
  t167 = (v5784 ^ v5782)
  t168 = (v5786 * v5782)
  t169 = (v5797 >> 0x3c)
  t170 = (v5806 >> 0x20)
  t171 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
  t172 = (v5815 ^ v5793)
  t173 = (v5822 * v5782)
  t174 = (v5829 ^ v5677)
  t175 = (v5840 ^ v5833)
  t176 = (v5873 - v5580)
  t177 = (v5842 | v5775)
  t178 = concat(0x0, ((v5905 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5915)
  t180 = zext<?>(v5923)
  t181 = (v5580 + v5896)
  t182 = (v6207 - v6205)
  t183 = (v6209 * v5931)
  t184 = (v6205 + v6217)
  t185 = (v6245 - v6237)
  t186 = (v4352 ^ v6275)
  t187 = (v6277 * v6275)
  t188 = (v6288 >> 0x3c)
  t189 = (v6297 >> 0x20)
  t190 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t191 = (v6306 ^ v6284)
  t192 = (v6333 * v6275)
  t193 = (v6340 ^ v4330)
  t194 = (v6366 - v5580)
  t195 = (v6368 - v5896)
  t196 = (v6376 - v6217)
  t197 = (v6400 + v6392)
  t198 = (v5580 + v3060)
  t199 = (v6410 + v5896)
  t200 = (v6418 + v6217)
  t201 = zext<?>(v6458)
  t202 = zext<?>(v6461)
  t203 = zext<?>(v6469)
  t204 = zext<?>(v6478)
  t205 = zext<?>(v6483)
  t206 = zext<?>(v6491)
  t207 = zext<?>(v6500)
  t208 = zext<?>(v6503)
  t209 = zext<?>(v6512)
  t210 = (v6520 >> 0x18)
  t211 = (v6529 >> 0x17)
  t212 = zext<?>(v6538)
  t213 = concat(0x0, ((v6555 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v6572) & ~(v6576)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6580)
  t216 = zext<?>(v6591)
  t217 = zext<?>(v6596)
  t218 = zext<?>(v6605)
  t219 = (v6606 << 0x18)
  t220 = (v6616 | v6513)
  t221 = zext<?>(v6630)
  t222 = zext<?>(v6638)
  t223 = (v6646 >> 0x30)
  t224 = (v6456 >> 0x2f)
  t225 = zext<?>(v6662)
  t226 = concat(0x0, ((v6679 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, ((v6699 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6703)
  t229 = zext<?>(v6711)
  t230 = concat(0x0, (((~(v6728) & ~(v6732)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6753)
  t232 = zext<?>(v6761)
  t233 = concat(0x0, ((v6782 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6786)
  t235 = zext<?>(v6794)
  t236 = zext<?>(v6802)
  t237 = zext<?>(v6810)
  t238 = zext<?>(v6819)
  t239 = zext<?>(v6828)
  t240 = (v6829 << 0x30)
  t241 = (v6623 & v6844)
  t242 = (v6846 | v6837)
  t243 = (v6860 | v5421)
  t244 = (v6898 - v6853)
  t245 = (v6908 * v6880)
  t246 = (v6853 + v6910)
  t247 = -(v6914)
  t248 = (v6910 + v6956)
  t249 = (v6900 - v6960)
  t250 = (v6976 * v3851)
  t251 = (v6978 - v6914)
  t252 = (v6992 - v6914)
  t253 = (v6914 + v6956)
  t254 = (v6982 - v6956)
  t255 = (v6996 - v6956)
  t256 = (v7028 * v5924)
  t257 = (v7004 + v7030)
  t258 = (v7012 - v7030)
  t259 = (v7020 - v7030)
  t260 = (v7080 + v7072)
  t261 = (0x64b55 + (v7429 + v6446))
  t262 = (v7515 - v7508)
  t263 = (v7525 * v6880)
  t264 = (v7531 - v7508)
  t265 = (v7527 + v7508)
  t266 = (v7533 - v7527)
  t267 = (v7551 - v7527)
  t268 = (v7541 + v7561)
  t269 = (v7553 - v7561)
  t270 = (v7573 * v7594)
  t271 = (v7601 + v7565)
  t272 = (v7624 - v3019)
  t273 = (v7634 + v7626)
  t274 = concat(extract<63:8>(v7644), (extract<7:0>(v2808) ^ 0x1))
  t275 = concat(extract<63:8>(v7644), ((extract<7:0>(v2808) ^ 0x1) & ((v5905 == 0) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v7096), 0x0)
  t277 = concat(extract<63:8>(v7626), 0x48)
  t278 = concat(0x0, (0x48 & ((extract<7:0>(v2808) ^ 0x1) & ((v5905 == 0) ? 0x1 : 0x0))))
  t279 = zext<?>(v7692)
  t280 = (v7695 * v7636)
  t281 = (v7771 & v7790)
  t282 = (v7760 >> 0x25)
  t283 = zext<?>(v7822)
  t284 = zext<?>(v7838)
  t285 = zext<?>(v7862)
  t286 = (v7863 << 0x25)
  t287 = (v7892 - v7878)
  t288 = (v7885 * v7894)
  t289 = (v7902 + v7878)
  t290 = (v7958 | v7592)
  t291 = (v7976 | v7983)
  t292 = (v7992 * v3432)
  t293 = (v7999 + v8007)
  t294 = (v8034 - v8005)
  t295 = (v8036 + v8044)
  t296 = (v8046 * v6880)
  t297 = (v8056 - v8048)
  t298 = (v8048 + v8072)
  t299 = (v8036 - v8076)
  t300 = (v8044 + v8078)
  t301 = (v8086 * v7965)
  t302 = (v8078 - v8094)
  t303 = (v8112 + v8110)
  t304 = (v8122 + v8052)
  t305 = (v8124 - v8048)
  t306 = (v8132 - v8072)
  t307 = (v8007 + v8076)
  t308 = (v8140 - v8108)
  t309 = (v8148 + v8108)
  t310 = (v8226 + v5530)
  t311 = (v8228 * v7983)
  t312 = (v8242 * v8098)
  t313 = (v8236 + v8254)
  t314 = (v8264 - v8256)
  t315 = (v8256 + v8274)
  t316 = (v8284 - v8250)
  t317 = (v8300 + v8292)
  t318 = (v8292 + v6344)
  t319 = (v8332 + v8324)
  t320 = (v8250 + v8219)
  t321 = (v8358 + v8350)
  t322 = (v8391 + v8276)
  t323 = (v8266 * v8098)
  t324 = (v8393 + v8401)
  t325 = (v8438 * v6862)
  t326 = -(v8446)
  t327 = (v8458 + v8450)
  t328 = (v8450 - v8468)
  t329 = (v8480 + v8472)
  t330 = (v8482 * v8098)
  t331 = (v8472 - v8490)
  t332 = (v8502 + v8494)
  t333 = (v8526 + v8516)
  t334 = (v8540 + v8446)
  t335 = (v8548 + v8468)
  t336 = (v8556 + v8490)
  t337 = (v8588 + v8580)
  t338 = (v8590 + v7431)
  t339 = (v8774 * v8772)
  t340 = (v8780 >> 0x20)
  t341 = (v8789 >> 0x3c)
  t342 = (v8782 >> (zext<64>(extract<7:0>(v8791)) & 0x3f))
  t343 = (v8798 ^ v8776)
  t344 = (v8807 * v8772)
  t345 = (v8814 ^ v8768)
  t346 = (v8770 << 0x30)
  t347 = (v8825 | v8664)
  t348 = (v8839 * v8818)
  t349 = -(v8841)
  t350 = (v8857 * v8818)
  t351 = (v8863 ^ v8768)
  t352 = (v8865 ^ v8859)
  t353 = (v8879 * v8818)
  t354 = (v8885 - v8881)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<31:0>(v2057)
  t440 = (v2794 >> 0x1f)
  t441 = extract<63:56>(v3073)
  t442 = extract<55:48>(v3073)
  t443 = extract<47:40>(v3073)
  t444 = extract<39:32>(v3073)
  t445 = extract<31:24>(v3073)
  t446 = extract<23:16>(v3073)
  t447 = extract<15:8>(v3073)
  t448 = extract<63:56>(v3086)
  t449 = extract<55:48>(v3086)
  t450 = extract<47:40>(v3086)
  t451 = extract<39:32>(v3086)
  t452 = extract<31:24>(v3086)
  t453 = extract<23:16>(v3086)
  t454 = extract<15:8>(v3086)
  t455 = extract<63:56>(v3099)
  t456 = extract<55:48>(v3099)
  t457 = extract<47:40>(v3099)
  t458 = extract<39:32>(v3099)
  t459 = extract<31:24>(v3099)
  t460 = extract<23:16>(v3099)
  t461 = extract<15:8>(v3099)
  t462 = extract<63:56>(v3112)
  t463 = extract<55:48>(v3112)
  t464 = extract<47:40>(v3112)
  t465 = extract<39:32>(v3112)
  t466 = extract<31:24>(v3112)
  t467 = extract<23:16>(v3112)
  t468 = extract<15:8>(v3112)
  t469 = extract<63:56>(v3138)
  t470 = extract<55:48>(v3138)
  t471 = extract<47:40>(v3138)
  t472 = extract<39:32>(v3138)
  t473 = extract<31:24>(v3138)
  t474 = extract<23:16>(v3138)
  t475 = extract<15:8>(v3138)
  t476 = extract<63:56>(v3164)
  t477 = extract<55:48>(v3164)
  t478 = extract<47:40>(v3164)
  t479 = extract<39:32>(v3164)
  t480 = extract<31:24>(v3164)
  t481 = extract<23:16>(v3164)
  t482 = extract<15:8>(v3164)
  t483 = extract<63:56>(v3177)
  t484 = extract<55:48>(v3177)
  t485 = extract<47:40>(v3177)
  t486 = extract<39:32>(v3177)
  t487 = extract<31:24>(v3177)
  t488 = extract<23:16>(v3177)
  t489 = extract<15:8>(v3177)
  t490 = extract<63:56>(v3190)
  t491 = extract<55:48>(v3190)
  t492 = extract<47:40>(v3190)
  t493 = extract<39:32>(v3190)
  t494 = extract<31:24>(v3190)
  t495 = extract<23:16>(v3190)
  t496 = extract<15:8>(v3190)
  t497 = extract<63:56>(v3432)
  t498 = extract<55:48>(v3432)
  t499 = extract<47:40>(v3432)
  t500 = extract<39:32>(v3432)
  t501 = extract<31:24>(v3432)
  t502 = extract<23:16>(v3432)
  t503 = extract<15:8>(v3432)
  t504 = (v3492 - v3459)
  t505 = (extract<31:0>(v3508) + zext<?>(v3517))
  t506 = extract<63:56>(v3289)
  t507 = extract<55:48>(v3289)
  t508 = extract<47:40>(v3289)
  t509 = extract<39:32>(v3289)
  t510 = extract<31:24>(v2808)
  t511 = extract<23:16>(v2808)
  t512 = extract<15:8>(v2808)
  t513 = (v3714 - v3459)
  t514 = (extract<31:0>(v3508) + zext<?>(v3730))
  t515 = (0xdb4627b * extract<31:0>(v3073))
  t516 = (v3798 * 0xc73adfa3)
  t517 = (0x6fef15ba + v3803)
  t518 = (v3808 + 0x866e2b8b)
  t519 = (v3817 >> 0x1d)
  t520 = extract<31:0>((v3818 * 0x8))
  t521 = (v3836 + v3828)
  t522 = extract<63:56>(v3851)
  t523 = extract<55:48>(v3851)
  t524 = extract<47:40>(v3851)
  t525 = extract<39:32>(v3851)
  t526 = extract<31:24>(v3850)
  t527 = extract<23:16>(v3850)
  t528 = extract<15:8>(v3850)
  t529 = (v3817 >> 0xf)
  t530 = (v3839 & 0x7ffff)
  t531 = (v3817 >> 0x10)
  t532 = extract<31:0>(v4000)
  t533 = (v4008 << 0x13)
  t534 = (v4017 | v3938)
  t535 = extract<63:56>(v4330)
  t536 = extract<55:48>(v4330)
  t537 = extract<47:40>(v4330)
  t538 = extract<39:32>(v4330)
  t539 = extract<31:24>(v4330)
  t540 = extract<23:16>(v4330)
  t541 = extract<15:8>(v4330)
  t542 = extract<63:56>(v4234)
  t543 = extract<55:48>(v4234)
  t544 = extract<47:40>(v4234)
  t545 = extract<39:32>(v4234)
  t546 = extract<31:24>(v4234)
  t547 = extract<23:16>(v4234)
  t548 = extract<15:8>(v4234)
  t549 = (v4514 - v4521)
  t550 = (extract<31:0>(v4533) & extract<31:0>(v4450))
  t551 = extract<63:56>(v4536)
  t552 = extract<55:48>(v4536)
  t553 = extract<47:40>(v4536)
  t554 = extract<39:32>(v4536)
  t555 = extract<31:24>(v4535)
  t556 = extract<23:16>(v4535)
  t557 = extract<15:8>(v4535)
  t558 = extract<63:56>(v4612)
  t559 = extract<55:48>(v4612)
  t560 = extract<47:40>(v4612)
  t561 = extract<39:32>(v4612)
  t562 = extract<31:24>(v4612)
  t563 = extract<23:16>(v4612)
  t564 = extract<15:8>(v4612)
  t565 = extract<31:24>(v4025)
  t566 = extract<23:16>(v4025)
  t567 = extract<15:8>(v4025)
  t568 = extract<7:0>(v4025)
  t569 = (extract<31:0>(v5458) & 0x1)
  t570 = extract<63:56>(v5501)
  t571 = extract<55:48>(v5501)
  t572 = extract<47:40>(v5501)
  t573 = extract<39:32>(v5501)
  t574 = extract<31:24>(v5500)
  t575 = extract<23:16>(v5500)
  t576 = extract<15:8>(v5500)
  t577 = extract<63:56>(v5530)
  t578 = extract<55:48>(v5530)
  t579 = extract<47:40>(v5530)
  t580 = extract<39:32>(v5530)
  t581 = extract<31:24>(v5530)
  t582 = extract<23:16>(v5530)
  t583 = extract<15:8>(v5530)
  t584 = ((v5905 == 0) ? 0x1 : 0x0)
  t585 = (extract<31:0>(v5909) | v2808)
  t586 = (v5915 & 0x1)
  t587 = extract<63:56>(v5924)
  t588 = extract<55:48>(v5924)
  t589 = extract<47:40>(v5924)
  t590 = extract<39:32>(v5924)
  t591 = extract<31:24>(v5923)
  t592 = extract<23:16>(v5923)
  t593 = extract<15:8>(v5923)
  t594 = extract<63:56>(v6344)
  t595 = extract<55:48>(v6344)
  t596 = extract<47:40>(v6344)
  t597 = extract<39:32>(v6344)
  t598 = extract<31:24>(v6344)
  t599 = extract<23:16>(v6344)
  t600 = extract<15:8>(v6344)
  t601 = extract<31:0>(v6456)
  t602 = (v6458 & 0x22726a)
  t603 = (v6461 + v6461)
  t604 = extract<31:0>((v5590 + v6454))
  t605 = (v6478 & 0xffffff)
  t606 = -(v6469)
  t607 = extract<31:0>((v5590 + v6492))
  t608 = (v6500 + 0x22726a)
  t609 = (v6503 & 0xffffff)
  t610 = (extract<31:0>(v6531) & 0x6ea0a0)
  t611 = (v6483 - 0x22726a)
  t612 = (v6512 - v6483)
  t613 = (extract<31:0>(v6522) + extract<31:0>(v6561))
  t614 = extract<31:0>((v6581 + v6589))
  t615 = (v6591 - v6538)
  t616 = (v6596 - extract<31:0>(v6578))
  t617 = (v6591 & 0xffffff)
  t618 = (v6605 & 0xffffff)
  t619 = (extract<31:0>(v6655) & 0x1f016)
  t620 = (v6630 - 0x375050)
  t621 = (v6580 & 0xffffff)
  t622 = (extract<31:0>(v6701) & extract<31:0>(v6561))
  t623 = (v6703 | extract<31:0>(v6685))
  t624 = (v6638 - v6630)
  t625 = (v6538 | extract<31:0>(v6578))
  t626 = -(v6753)
  t627 = (v6761 & 0xffffff)
  t628 = (extract<31:0>(v6784) & extract<31:0>(v6578))
  t629 = (v6786 | extract<31:0>(v6734))
  t630 = (v6794 | v6662)
  t631 = (v6711 + extract<31:0>(v6648))
  t632 = (v6810 - v6802)
  t633 = (v6819 + 0xfffff80b)
  t634 = extract<63:56>(v6862)
  t635 = extract<55:48>(v6862)
  t636 = extract<47:40>(v6862)
  t637 = extract<39:32>(v6862)
  t638 = extract<31:24>(v6862)
  t639 = extract<23:16>(v6862)
  t640 = extract<15:8>(v6862)
  t641 = extract<63:56>(v6880)
  t642 = extract<55:48>(v6880)
  t643 = extract<47:40>(v6880)
  t644 = extract<39:32>(v6880)
  t645 = extract<31:24>(v6880)
  t646 = extract<23:16>(v6880)
  t647 = extract<15:8>(v6880)
  t648 = extract<63:56>(v7431)
  t649 = extract<55:48>(v7431)
  t650 = extract<47:40>(v7431)
  t651 = extract<39:32>(v7431)
  t652 = extract<31:24>(v7431)
  t653 = extract<23:16>(v7431)
  t654 = extract<15:8>(v7431)
  t655 = extract<63:56>(v7096)
  t656 = extract<55:48>(v7096)
  t657 = extract<47:40>(v7096)
  t658 = extract<39:32>(v7096)
  t659 = extract<31:24>(v7096)
  t660 = extract<23:16>(v7096)
  t661 = extract<15:8>(v7096)
  t662 = extract<63:56>(v7605)
  t663 = extract<55:48>(v7605)
  t664 = extract<47:40>(v7605)
  t665 = extract<39:32>(v7605)
  t666 = extract<31:24>(v7605)
  t667 = extract<23:16>(v7605)
  t668 = extract<15:8>(v7605)
  t669 = (0x48 & ((extract<7:0>(v2808) ^ 0x1) & ((v5905 == 0) ? 0x1 : 0x0)))
  t670 = zext<?>(v7691)
  t671 = extract<63:56>(v7706)
  t672 = extract<55:48>(v7706)
  t673 = extract<47:40>(v7706)
  t674 = extract<39:32>(v7706)
  t675 = extract<31:24>(v7706)
  t676 = extract<23:16>(v7706)
  t677 = extract<15:8>(v7706)
  t678 = extract<31:0>(v7806)
  t679 = (extract<31:0>(v7806) + zext<?>(v7832))
  t680 = (v7838 - (v7822 + zext<?>(v7856)))
  t681 = extract<63:56>(v7906)
  t682 = extract<55:48>(v7906)
  t683 = extract<47:40>(v7906)
  t684 = extract<39:32>(v7906)
  t685 = extract<31:24>(v7906)
  t686 = extract<23:16>(v7906)
  t687 = extract<15:8>(v7906)
  t688 = extract<63:56>(v8015)
  t689 = extract<55:48>(v8015)
  t690 = extract<47:40>(v8015)
  t691 = extract<39:32>(v8015)
  t692 = extract<31:24>(v8015)
  t693 = extract<23:16>(v8015)
  t694 = extract<15:8>(v8015)
  t695 = extract<63:56>(v8198)
  t696 = extract<55:48>(v8198)
  t697 = extract<47:40>(v8198)
  t698 = extract<39:32>(v8198)
  t699 = extract<31:24>(v8198)
  t700 = extract<23:16>(v8198)
  t701 = extract<15:8>(v8198)
  t702 = extract<63:56>(v8372)
  t703 = extract<55:48>(v8372)
  t704 = extract<47:40>(v8372)
  t705 = extract<39:32>(v8372)
  t706 = extract<31:24>(v8372)
  t707 = extract<23:16>(v8372)
  t708 = extract<15:8>(v8372)
  t709 = extract<63:56>(v8405)
  t710 = extract<55:48>(v8405)
  t711 = extract<47:40>(v8405)
  t712 = extract<39:32>(v8405)
  t713 = extract<31:24>(v8405)
  t714 = extract<23:16>(v8405)
  t715 = extract<15:8>(v8405)
  t716 = extract<63:56>(v8646)
  t717 = extract<55:48>(v8646)
  t718 = extract<47:40>(v8646)
  t719 = extract<39:32>(v8646)
  t720 = extract<31:24>(v8646)
  t721 = extract<23:16>(v8646)
  t722 = extract<15:8>(v8646)
  t723 = extract<63:56>(v8654)
  t724 = extract<55:48>(v8654)
  t725 = extract<47:40>(v8654)
  t726 = extract<39:32>(v8654)
  t727 = extract<31:24>(v8654)
  t728 = extract<23:16>(v8654)
  t729 = extract<15:8>(v8654)
  t730 = extract<63:56>(v8686)
  t731 = extract<55:48>(v8686)
  t732 = extract<47:40>(v8686)
  t733 = extract<39:32>(v8686)
  t734 = extract<31:24>(v8686)
  t735 = extract<23:16>(v8686)
  t736 = extract<15:8>(v8686)
  t737 = extract<63:56>(v8684)
  t738 = extract<55:48>(v8684)
  t739 = extract<47:40>(v8684)
  t740 = extract<39:32>(v8684)
  t741 = extract<31:24>(v8684)
  t742 = extract<23:16>(v8684)
  t743 = extract<15:8>(v8684)
  t744 = extract<7:0>(v8832)
  t745 = (0x2 * extract<7:0>(v8832))
  t746 = (0x3 * extract<7:0>(v8832))
  t747 = (0x4 * extract<7:0>(v8832))
  t748 = (0x5 * extract<7:0>(v8832))
  t749 = (0x6 * extract<7:0>(v8832))
  t750 = (0x7 * extract<7:0>(v8832))
  t751 = (0x8 * extract<7:0>(v8832))
  t752 = (0x9 * extract<7:0>(v8832))
  t753 = (0xa * extract<7:0>(v8832))
  t754 = (0xb * extract<7:0>(v8832))
  t755 = (0xc * extract<7:0>(v8832))
  t756 = (0xd * extract<7:0>(v8832))
  t757 = (0xe * extract<7:0>(v8832))
  t758 = (0xf * extract<7:0>(v8832))
  t759 = (0x10 * extract<7:0>(v8832))
  t760 = (0x11 * extract<7:0>(v8832))
  t761 = (0x12 * extract<7:0>(v8832))
  t762 = (0x13 * extract<7:0>(v8832))
  t763 = (0x14 * extract<7:0>(v8832))
  t764 = (0x15 * extract<7:0>(v8832))
  t765 = (0x16 * extract<7:0>(v8832))
  t766 = (0x17 * extract<7:0>(v8832))
  t767 = (0x18 * extract<7:0>(v8832))
  t768 = (0x19 * extract<7:0>(v8832))
  t769 = (0x1a * extract<7:0>(v8832))
  t770 = (0x1b * extract<7:0>(v8832))
  t771 = (0x1c * extract<7:0>(v8832))
  t772 = (0x1d * extract<7:0>(v8832))
  t773 = (0x1e * extract<7:0>(v8832))
  t774 = (0x1f * extract<7:0>(v8832))
  t775 = (0x20 * extract<7:0>(v8832))
  t776 = (0x21 * extract<7:0>(v8832))
  t777 = (0x22 * extract<7:0>(v8832))
  t778 = (0x23 * extract<7:0>(v8832))
  t779 = (0x24 * extract<7:0>(v8832))
  t780 = (0x25 * extract<7:0>(v8832))
  t781 = (0x26 * extract<7:0>(v8832))
  t782 = (0x27 * extract<7:0>(v8832))
  t783 = (0x28 * extract<7:0>(v8832))
  t784 = (0x29 * extract<7:0>(v8832))
  t785 = (0x2a * extract<7:0>(v8832))
  t786 = (0x2b * extract<7:0>(v8832))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418b55f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141586490: mov rbp, rsp
    rbp = v2770;

    // 0x14158649a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415864a2: mov r8d, dword ptr [r12 + 0x120]
    r8 = t1;

    // 0x1415864aa: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1415864bf: shr r8d, 0x1f
    r8 = t2;

    // 0x1415864e5: imul rsi, r8
    rsi = t3;

    // 0x1415864e9: mov r10, r8
    r10 = v2809;

    // 0x141586513: mov r13, rdi
    r13 = v2908;

    // 0x14158653c: mov rdi, r11
    rdi = v2948;

    // 0x141586549: sub rdx, rsi
    rdx = t4;

    // 0x141586557: add rax, rsi
    rax = t5;

    // 0x14158655a: add rax, rdx
    rax = v3001;

    // 0x14158657e: mov rsi, rdx
    rsi = v3039;

    // 0x141586588: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141586593: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14158659c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1415865a5: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1415865b1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1415865bd: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1415865cc: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1415865db: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1415865e7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1415865f6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141586605: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141586614: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x141586641: mov rdx, rax
    rdx = v3229;

    // 0x141586654: mov rsi, rdi
    rsi = v3125;

    // 0x14158666a: imul r9, r10
    r9 = t6;

    // 0x14158666e: mov r8, r10
    r8 = v2870;

    // 0x141586671: add rdx, r9
    rdx = t7;

    // 0x141586674: imul rdx, r13
    rdx = v3291;

    // 0x141586693: mov r13, qword ptr [rbp - 0x50]
    r13 = v2792;

    // 0x14158669f: mov rdi, r11
    rdi = v2948;

    // 0x1415866a8: sub r10, rdx
    r10 = t8;

    // 0x1415866b5: add r11, r10
    r11 = t9;

    // 0x1415866b8: add rdx, rdi
    rdx = t10;

    // 0x1415866ee: add r15, rdx
    r15 = t11;

    // 0x141586702: imul r15, rbx
    r15 = t12;

    // 0x141586710: and r10, r15
    r10 = t13;

    // 0x14158671e: lea r12, [r11 + r15]
    r12 = v3453;

    // 0x14158672c: and r12, rbx
    r12 = t14;

    // 0x141586733: mov rdi, r15
    rdi = v3453;

    // 0x141586736: shr rdi, 0x21
    rdi = t15;

    // 0x14158673d: adc r11d, edi
    r11 = t16;

    // 0x141586740: shl r11, 0x21
    r11 = t17;

    // 0x14158674b: sub r12, rdx
    r12 = t18;

    // 0x14158674e: add r12, r11
    r12 = t19;

    // 0x14158677e: imul r13, r8
    r13 = t20;

    // 0x141586789: add rsi, r13
    rsi = t21;

    // 0x14158679c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3617;

    // 0x1415867a1: sub rax, rsi
    rax = t22;

    // 0x1415867ae: add r9, rax
    r9 = t23;

    // 0x1415867b9: add rsi, rdx
    rsi = t24;

    // 0x1415867cf: add r15, rsi
    r15 = v3453;

    // 0x1415867d2: and r15, rbx
    r15 = t25;

    // 0x1415867dc: adc esi, edi
    rsi = t26;

    // 0x1415867de: shl rsi, 0x21
    rsi = t27;

    // 0x1415867e2: sub r15, rdx
    r15 = t28;

    // 0x1415867e5: add r15, rsi
    r15 = t29;

    // 0x1415867e8: mov rdx, r15
    rdx = v3760;

    // 0x1415867f5: mov r12, rcx
    r12 = v2797;

    // 0x141586804: imul ebx, dword ptr [rbp - 0x48]
    rbx = t30;

    // 0x141586808: imul r9d, ebx, 0xc73adfa3
    r9 = t31;

    // 0x14158680f: add esi, r9d
    rsi = t32;

    // 0x141586812: add esi, 0x866e2b8b
    rsi = t33;

    // 0x141586818: mov r9d, esi
    r9 = t33;

    // 0x14158681b: shr r9d, 0x1d
    r9 = t34;

    // 0x14158681f: lea ebx, [rax + rsi*8]
    rbx = t35;

    // 0x141586822: add ebx, r9d
    rbx = t36;

    // 0x141586825: mov ecx, esi
    rcx = t33;

    // 0x141586827: rol ecx, 3
    rcx = t37;

    // 0x141586831: mov r10d, ecx
    r10 = t37;

    // 0x14158683a: mov r9d, ebx
    r9 = t36;

    // 0x14158683d: sub ebx, r10d
    rbx = t36;

    // 0x141586849: mov r15d, esi
    r15 = t33;

    // 0x14158684c: shr esi, 0xf
    rsi = t38;

    // 0x141586859: and r9d, eax
    r9 = t39;

    // 0x14158685c: and ebx, eax
    rbx = t40;

    // 0x14158686a: shr r15d, 0x10
    r15 = t41;

    // 0x141586878: adc r15w, r11w
    r15 = t42;

    // 0x14158687c: sub r15d, esi
    r15 = t43;

    // 0x14158687f: shl r15d, 0x13
    r15 = t44;

    // 0x141586883: or r15d, ebx
    r15 = t45;

    // 0x1415868ba: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x1415868ce: imul rsi, r8
    rsi = t46;

    // 0x1415868dc: add rax, rsi
    rax = t47;

    // 0x1415868ec: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2952;

    // 0x1415868f3: imul rdx, rcx
    rdx = v4138;

    // 0x141586901: add rax, r10
    rax = t48;

    // 0x14158690b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3318;

    // 0x141586939: imul rcx, qword ptr [rbp - 0x98]
    rcx = t49;

    // 0x14158694b: mov r11, rcx
    r11 = v4226;

    // 0x14158694e: mov r14, rcx
    r14 = v4226;

    // 0x141586951: xor r11, r10
    r11 = t50;

    // 0x141586954: imul r11, r10
    r11 = t51;

    // 0x141586958: mov rcx, r11
    rcx = v4243;

    // 0x14158695b: shr rcx, 0x3c
    rcx = t52;

    // 0x14158695f: mov r8, r11
    r8 = v4243;

    // 0x141586962: shr r8, 0x20
    r8 = t53;

    // 0x141586966: shr r8, cl
    r8 = t54;

    // 0x141586973: mov r13, r14
    r13 = v4234;

    // 0x141586976: xor r13, r12
    r13 = t55;

    // 0x141586979: imul r13, r12
    r13 = t56;

    // 0x14158697d: mov rcx, r13
    rcx = v4283;

    // 0x141586980: shr rcx, 0x3c
    rcx = t57;

    // 0x141586984: mov rdx, r13
    rdx = v4283;

    // 0x141586987: shr rdx, 0x20
    rdx = t58;

    // 0x14158698b: shr rdx, cl
    rdx = t59;

    // 0x14158698e: xor r8, r11
    r8 = t60;

    // 0x141586991: imul r8, r10
    r8 = t61;

    // 0x141586995: xor rdx, r13
    rdx = t62;

    // 0x141586998: imul rdx, r12
    rdx = t63;

    // 0x14158699c: xor r8, rdx
    r8 = t64;

    // 0x1415869a9: xor r10, r8
    r10 = t65;

    // 0x1415869b6: mov r13, r14
    r13 = v4234;

    // 0x1415869b9: mov r11, r14
    r11 = v4234;

    // 0x1415869bc: xor r11, r8
    r11 = t66;

    // 0x1415869bf: imul r11, r8
    r11 = t67;

    // 0x1415869c3: mov rcx, r11
    rcx = v4363;

    // 0x1415869c6: shr rcx, 0x3c
    rcx = t68;

    // 0x1415869ca: mov r12, r11
    r12 = v4363;

    // 0x1415869cd: shr r12, 0x20
    r12 = t69;

    // 0x1415869d1: shr r12, cl
    r12 = t70;

    // 0x1415869d4: xor r12, r11
    r12 = t71;

    // 0x1415869d7: imul r12, r8
    r12 = t72;

    // 0x1415869db: xor r12, rdx
    r12 = t73;

    // 0x1415869ec: xor rcx, r12
    rcx = t74;

    // 0x1415869ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v2908;

    // 0x1415869f3: imul rax, r9
    rax = v4177;

    // 0x1415869fa: or rcx, r10
    rcx = t75;

    // 0x1415869fd: sete r8b
    r8 = t76;

    // 0x141586a0b: mov r11, r14
    r11 = v4234;

    // 0x141586a15: xor r11, r10
    r11 = t77;

    // 0x141586a18: imul r11, r10
    r11 = t78;

    // 0x141586a1c: mov rcx, r11
    rcx = v4474;

    // 0x141586a1f: shr rcx, 0x3c
    rcx = t79;

    // 0x141586a23: mov r12, r11
    r12 = v4474;

    // 0x141586a26: shr r12, 0x20
    r12 = t80;

    // 0x141586a2a: shr r12, cl
    r12 = t81;

    // 0x141586a2d: xor r12, r11
    r12 = t82;

    // 0x141586a30: imul r12, r10
    r12 = t83;

    // 0x141586a34: xor r12, rdx
    r12 = t84;

    // 0x141586a49: sete cl
    rcx = t85;

    // 0x141586a4c: and ecx, r8d
    rcx = t86;

    // 0x141586a5b: imul rbx, rcx
    rbx = t87;

    // 0x141586a5f: sub rsi, rax
    rsi = t88;

    // 0x141586a62: add rsi, rbx
    rsi = t89;

    // 0x141586a69: add rdi, rax
    rdi = t90;

    // 0x141586a6c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2889;

    // 0x141586a74: add rdi, rsi
    rdi = v4598;

    // 0x141586a88: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3781;

    // 0x141586aac: imul rsi, r9
    rsi = v4661;

    // 0x141586abd: mov r8, qword ptr [rbp - 0x90]
    r8 = v3125;

    // 0x141586af1: add rcx, rdi
    rcx = v4736;

    // 0x141586b05: mov rax, qword ptr [rbp - 0x68]
    rax = v3151;

    // 0x141586b09: mov r8, rax
    r8 = v4769;

    // 0x141586b0c: xor r8, rdi
    r8 = v4767;

    // 0x141586b13: mov rcx, r8
    rcx = v4780;

    // 0x141586b1a: mov rsi, r8
    rsi = v4780;

    // 0x141586b2e: mov r11, rax
    r11 = v4769;

    // 0x141586b31: mov rdx, rax
    rdx = v4769;

    // 0x141586b34: xor r11, r10
    r11 = v4809;

    // 0x141586b3b: mov rcx, r11
    rcx = v4822;

    // 0x141586b42: mov rax, r11
    rax = v4822;

    // 0x141586b74: mov rdi, rdx
    rdi = v4813;

    // 0x141586b77: xor rdi, rsi
    rdi = v4890;

    // 0x141586b7e: mov rcx, rdi
    rcx = v4901;

    // 0x141586b85: mov r8, rdi
    r8 = v4901;

    // 0x141586bb0: mov r8, rdx
    r8 = v4813;

    // 0x141586bb3: xor r8, rsi
    r8 = v4957;

    // 0x141586bba: mov rcx, r8
    rcx = v4968;

    // 0x141586bc1: mov r10, r8
    r10 = v4968;

    // 0x141586bc8: shr r10, cl
    r10 = v4983;

    // 0x141586bf5: mov r8, rdx
    r8 = v4813;

    // 0x141586bf8: xor r8, rdi
    r8 = v5040;

    // 0x141586bff: mov rcx, r8
    rcx = v5051;

    // 0x141586c06: mov r10, r8
    r10 = v5051;

    // 0x141586c17: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3946;

    // 0x141586c3b: mov r10, rcx
    r10 = v5126;

    // 0x141586c48: mov r8, qword ptr [rbp - 0x80]
    r8 = v3086;

    // 0x141586c4c: mov rdx, r8
    rdx = v5132;

    // 0x141586c4f: xor rdx, rax
    rdx = t91;

    // 0x141586c52: imul rdx, rax
    rdx = t92;

    // 0x141586c56: mov rcx, rdx
    rcx = v5143;

    // 0x141586c59: shr rcx, 0x3c
    rcx = t93;

    // 0x141586c5d: mov rdi, rdx
    rdi = v5143;

    // 0x141586c60: shr rdi, 0x20
    rdi = t94;

    // 0x141586c64: shr rdi, cl
    rdi = t95;

    // 0x141586c6a: mov r11, r10
    r11 = v5172;

    // 0x141586c71: xor rdi, rdx
    rdi = t96;

    // 0x141586c74: imul rdi, rax
    rdi = t97;

    // 0x141586c82: mov rsi, r8
    rsi = v5132;

    // 0x141586c85: mov r10, r8
    r10 = v5132;

    // 0x141586c88: xor rsi, rdx
    rsi = t98;

    // 0x141586c8b: imul rsi, rdx
    rsi = t99;

    // 0x141586c8f: mov rcx, rsi
    rcx = v5216;

    // 0x141586c92: shr rcx, 0x3c
    rcx = t100;

    // 0x141586c96: mov rax, rsi
    rax = v5216;

    // 0x141586c99: shr rax, 0x20
    rax = t101;

    // 0x141586c9d: shr rax, cl
    rax = t102;

    // 0x141586ca0: xor rax, rsi
    rax = t103;

    // 0x141586ca3: imul rax, rdx
    rax = t104;

    // 0x141586ca7: xor rdi, rax
    rdi = t105;

    // 0x141586cb4: xor rdx, rdi
    rdx = t106;

    // 0x141586cc1: xor r8, rdi
    r8 = t107;

    // 0x141586cc4: imul r8, rdi
    r8 = t108;

    // 0x141586cc8: mov rcx, r8
    rcx = v5281;

    // 0x141586ccb: shr rcx, 0x3c
    rcx = t109;

    // 0x141586ccf: mov rsi, r8
    rsi = v5281;

    // 0x141586cd2: shr rsi, 0x20
    rsi = t110;

    // 0x141586cd6: shr rsi, cl
    rsi = t111;

    // 0x141586cd9: xor rsi, r8
    rsi = t112;

    // 0x141586cdc: imul rsi, rdi
    rsi = t113;

    // 0x141586ce0: xor rsi, rax
    rsi = t114;

    // 0x141586ced: mov r8, r10
    r8 = v5207;

    // 0x141586cf0: mov r15, r10
    r15 = v5207;

    // 0x141586cf3: xor r8, rdi
    r8 = t115;

    // 0x141586cf6: imul r8, rdi
    r8 = t116;

    // 0x141586cfa: mov rcx, r8
    rcx = v5341;

    // 0x141586cfd: shr rcx, 0x3c
    rcx = t117;

    // 0x141586d01: mov r10, r8
    r10 = v5341;

    // 0x141586d04: shr r10, 0x20
    r10 = t118;

    // 0x141586d08: shr r10, cl
    r10 = t119;

    // 0x141586d15: xor rcx, rsi
    rcx = t120;

    // 0x141586d18: or rcx, rdx
    rcx = t121;

    // 0x141586d1b: xor r10, r8
    r10 = t122;

    // 0x141586d1e: imul r10, rdi
    r10 = t123;

    // 0x141586d22: xor r10, rax
    r10 = t124;

    // 0x141586d2f: xor rsi, r10
    rsi = t125;

    // 0x141586d39: mov r9, qword ptr [rbp - 0x40]
    r9 = v4059;

    // 0x141586d4a: sub rdx, r14
    rdx = v5428;

    // 0x141586d4d: imul rdx, r12
    rdx = v5430;

    // 0x141586d53: or rsi, rcx
    rsi = t126;

    // 0x141586d56: sete dil
    rdi = t127;

    // 0x141586d5a: mov r8, rdi
    r8 = v5456;

    // 0x141586d67: mov rdi, r15
    rdi = v5332;

    // 0x141586d6a: xor rdi, rsi
    rdi = t128;

    // 0x141586d6d: imul rdi, rsi
    rdi = t129;

    // 0x141586d71: mov rcx, rdi
    rcx = v5471;

    // 0x141586d74: shr rcx, 0x3c
    rcx = t130;

    // 0x141586d78: mov r10, rdi
    r10 = v5471;

    // 0x141586d7b: shr r10, 0x20
    r10 = t131;

    // 0x141586d7f: shr r10, cl
    r10 = t132;

    // 0x141586d82: and r8d, r9d
    r8 = t133;

    // 0x141586d89: xor r10, rdi
    r10 = t134;

    // 0x141586d8c: imul r10, rsi
    r10 = t135;

    // 0x141586d90: xor r10, rax
    r10 = t136;

    // 0x141586d9a: add rdx, r14
    rdx = v5438;

    // 0x141586d9d: mov rax, r10
    rax = v5530;

    // 0x141586da0: sub rax, rdx
    rax = t137;

    // 0x141586dad: add r15, rax
    r15 = t138;

    // 0x141586db0: imul r15, r8
    r15 = t139;

    // 0x141586db4: add r15, rdx
    r15 = t140;

    // 0x141586dc1: mov r10, qword ptr [rbp - 0x60]
    r10 = v3112;

    // 0x141586dc5: mov rsi, r10
    rsi = v5590;

    // 0x141586dc8: xor rsi, rdx
    rsi = t141;

    // 0x141586dcb: imul rsi, rdx
    rsi = t142;

    // 0x141586dcf: mov rcx, rsi
    rcx = v5601;

    // 0x141586dd2: shr rcx, 0x3c
    rcx = t143;

    // 0x141586dd6: mov rax, rsi
    rax = v5601;

    // 0x141586dd9: shr rax, 0x20
    rax = t144;

    // 0x141586ddd: shr rax, cl
    rax = t145;

    // 0x141586de0: xor rax, rsi
    rax = t146;

    // 0x141586ded: mov r8, r10
    r8 = v5590;

    // 0x141586df0: xor r8, rdi
    r8 = t147;

    // 0x141586df3: imul r8, rdi
    r8 = t148;

    // 0x141586df7: mov rcx, r8
    rcx = v5648;

    // 0x141586dfa: shr rcx, 0x3c
    rcx = t149;

    // 0x141586dfe: mov rsi, r8
    rsi = v5648;

    // 0x141586e01: shr rsi, 0x20
    rsi = t150;

    // 0x141586e05: shr rsi, cl
    rsi = t151;

    // 0x141586e08: imul rax, rdx
    rax = t152;

    // 0x141586e0c: xor rsi, r8
    rsi = t153;

    // 0x141586e0f: imul rsi, rdi
    rsi = t154;

    // 0x141586e13: xor rsi, rax
    rsi = t155;

    // 0x141586e20: mov rdi, r10
    rdi = v5590;

    // 0x141586e23: xor rdi, rdx
    rdi = t156;

    // 0x141586e26: imul rdi, rdx
    rdi = t157;

    // 0x141586e2a: mov rcx, rdi
    rcx = v5710;

    // 0x141586e2d: shr rcx, 0x3c
    rcx = t158;

    // 0x141586e31: mov r8, rdi
    r8 = v5710;

    // 0x141586e34: shr r8, 0x20
    r8 = t159;

    // 0x141586e38: shr r8, cl
    r8 = t160;

    // 0x141586e45: xor rcx, rsi
    rcx = t161;

    // 0x141586e48: xor r8, rdi
    r8 = t162;

    // 0x141586e4b: imul r8, rdx
    r8 = t163;

    // 0x141586e4f: xor r8, rax
    r8 = t164;

    // 0x141586e5c: xor rdx, r8
    rdx = t165;

    // 0x141586e5f: or rdx, rcx
    rdx = t166;

    // 0x141586e6c: mov rdi, r10
    rdi = v5590;

    // 0x141586e6f: xor rdi, rsi
    rdi = t167;

    // 0x141586e72: imul rdi, rsi
    rdi = t168;

    // 0x141586e76: mov rcx, rdi
    rcx = v5793;

    // 0x141586e79: shr rcx, 0x3c
    rcx = t169;

    // 0x141586e7d: mov r8, rdi
    r8 = v5793;

    // 0x141586e80: shr r8, 0x20
    r8 = t170;

    // 0x141586e84: shr r8, cl
    r8 = t171;

    // 0x141586e87: xor r8, rdi
    r8 = t172;

    // 0x141586e8a: imul r8, rsi
    r8 = t173;

    // 0x141586e8e: xor r8, rax
    r8 = t174;

    // 0x141586e9b: xor rcx, r8
    rcx = t175;

    // 0x141586e9e: mov rax, rbx
    rax = v4633;

    // 0x141586ea7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2908;

    // 0x141586eb9: sub rax, r15
    rax = t176;

    // 0x141586ec3: imul rax, rdi
    rax = v5875;

    // 0x141586ec7: or rcx, rdx
    rcx = t177;

    // 0x141586ecf: sete cl
    rcx = t178;

    // 0x141586ed6: or ecx, dword ptr [rbp - 0x88]
    rcx = t179;

    // 0x141586edc: and ecx, esi
    rcx = t180;

    // 0x141586ede: mov rbx, rcx
    rbx = v5924;

    // 0x141586eef: mov r9, qword ptr [rbp - 0x78]
    r9 = v3381;

    // 0x141586ef3: mov rdx, r9
    rdx = v5946;

    // 0x141586ef6: xor rdx, rdi
    rdx = v5944;

    // 0x141586efd: mov rcx, rdx
    rcx = v5957;

    // 0x141586f04: mov rsi, rdx
    rsi = v5957;

    // 0x141586f1b: mov r11, r9
    r11 = v5946;

    // 0x141586f1e: xor r11, r8
    r11 = v5993;

    // 0x141586f25: mov rcx, r11
    rcx = v6004;

    // 0x141586f2c: mov rdx, r11
    rdx = v6004;

    // 0x141586f4e: mov r8, r9
    r8 = v5946;

    // 0x141586f51: xor r8, rdi
    r8 = v6055;

    // 0x141586f58: mov rcx, r8
    rcx = v6066;

    // 0x141586f5f: mov r11, r8
    r11 = v6066;

    // 0x141586f9a: mov r8, r9
    r8 = v5946;

    // 0x141586f9d: xor r8, rdi
    r8 = v6138;

    // 0x141586fa4: mov rcx, r8
    rcx = v6149;

    // 0x141586fab: mov r11, r8
    r11 = v6149;

    // 0x141586fcc: lea rdi, [r15 + rax]
    rdi = t181;

    // 0x141586fda: sub rdx, rdi
    rdx = t182;

    // 0x141586fdd: imul rdx, rbx
    rdx = t183;

    // 0x141586feb: add rdi, rdx
    rdi = t184;

    // 0x141586ff8: sub rsi, rdi
    rsi = t185;

    // 0x141586ffb: mov r9, qword ptr [rbp - 0x20]
    r9 = v2889;

    // 0x141587010: xor r13, rdi
    r13 = t186;

    // 0x141587013: imul r13, rdi
    r13 = t187;

    // 0x141587017: mov rcx, r13
    rcx = v6284;

    // 0x14158701a: shr rcx, 0x3c
    rcx = t188;

    // 0x14158701e: mov rbx, r13
    rbx = v6284;

    // 0x141587021: shr rbx, 0x20
    rbx = t189;

    // 0x141587025: shr rbx, cl
    rbx = t190;

    // 0x141587028: mov r14, qword ptr [rbp - 0x30]
    r14 = v4536;

    // 0x141587033: xor rbx, r13
    rbx = t191;

    // 0x141587036: imul rbx, rdi
    rbx = t192;

    // 0x14158703a: xor rbx, qword ptr [rbp - 0x58]
    rbx = t193;

    // 0x141587046: mov rcx, rbx
    rcx = v6344;

    // 0x141587049: sub rcx, r15
    rcx = t194;

    // 0x14158704c: sub rcx, rax
    rcx = t195;

    // 0x14158704f: sub rcx, rdx
    rcx = t196;

    // 0x141587052: sub rcx, rsi
    rcx = v6384;

    // 0x14158705f: add rdi, rcx
    rdi = t197;

    // 0x141587062: add r15, qword ptr [rbp - 0xa0]
    r15 = t198;

    // 0x141587069: add r15, rax
    r15 = t199;

    // 0x14158706c: add r15, rdx
    r15 = t200;

    // 0x14158706f: add r15, rsi
    r15 = v6426;

    // 0x141587076: add r15, rdi
    r15 = v6434;

    // 0x14158707e: mov r9, r10
    r9 = v5590;

    // 0x141587081: mov ecx, r9d
    rcx = t201;

    // 0x141587084: and ecx, eax
    rcx = t202;

    // 0x141587086: add ecx, ecx
    rcx = t203;

    // 0x141587088: lea ebx, [r10 + rax]
    rbx = t204;

    // 0x141587092: and ebx, r11d
    rbx = t205;

    // 0x141587095: neg ecx
    rcx = t206;

    // 0x141587097: lea edi, [r10 + rcx]
    rdi = t207;

    // 0x14158709b: add edi, 0x22726a
    rdi = t208;

    // 0x1415870a1: and edi, r11d
    rdi = t209;

    // 0x1415870a4: mov rsi, r10
    rsi = v5590;

    // 0x1415870a7: shr rsi, 0x18
    rsi = t210;

    // 0x1415870ab: mov rcx, r10
    rcx = v5590;

    // 0x1415870ae: shr rcx, 0x17
    rcx = t211;

    // 0x1415870b2: and ecx, 0x6ea0a0
    rcx = t212;

    // 0x1415870bd: setb r14b
    r14 = t213;

    // 0x1415870c6: seta r10b
    r10 = t214;

    // 0x1415870ca: add esi, r14d
    rsi = t215;

    // 0x1415870d2: lea eax, [rsi + rbx]
    rax = t216;

    // 0x1415870d5: mov r13d, eax
    r13 = t216;

    // 0x1415870d8: sub eax, ecx
    rax = t217;

    // 0x1415870da: sub eax, r10d
    rax = t218;

    // 0x1415870dd: mov r8d, eax
    r8 = t218;

    // 0x1415870e0: shl rax, 0x18
    rax = t219;

    // 0x1415870e4: or rax, rdi
    rax = t220;

    // 0x1415870e7: and r13d, r11d
    r13 = t221;

    // 0x1415870ea: and r8d, r11d
    r8 = t222;

    // 0x1415870ed: mov rdi, r9
    rdi = v6456;

    // 0x1415870f0: shr rdi, 0x30
    rdi = t223;

    // 0x1415870f4: shr r9, 0x2f
    r9 = t224;

    // 0x1415870f8: and r9d, 0x1f016
    r9 = t225;

    // 0x141587104: setb dl
    rdx = t226;

    // 0x14158710f: sete bl
    rbx = t227;

    // 0x141587112: and ebx, r14d
    rbx = t228;

    // 0x141587115: or ebx, edx
    rbx = t229;

    // 0x14158711c: seta dl
    rdx = t230;

    // 0x141587129: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4612;

    // 0x141587130: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4748;

    // 0x14158713b: or ecx, r10d
    rcx = t231;

    // 0x14158713e: neg ecx
    rcx = t232;

    // 0x141587148: sete sil
    rsi = t233;

    // 0x14158714c: and esi, r10d
    rsi = t234;

    // 0x14158714f: or esi, edx
    rsi = t235;

    // 0x141587151: or esi, r9d
    rsi = t236;

    // 0x141587154: add ebx, edi
    rbx = t237;

    // 0x141587156: sub ebx, esi
    rbx = t238;

    // 0x141587158: add ebx, 0xfffff80b
    rbx = t239;

    // 0x14158715e: shl rbx, 0x30
    rbx = t240;

    // 0x14158716c: and rax, rcx
    rax = t241;

    // 0x14158716f: or rax, rbx
    rax = t242;

    // 0x141587172: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5501;

    // 0x141587176: or rcx, r12
    rcx = t243;

    // 0x14158717d: or rcx, qword ptr [rbp - 0x28]
    rcx = v6862;

    // 0x141587185: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3073;

    // 0x141587189: sub rdi, rax
    rdi = t244;

    // 0x14158718c: mov rsi, rdi
    rsi = v6900;

    // 0x14158718f: imul rsi, rcx
    rsi = t245;

    // 0x141587193: add rax, rsi
    rax = t246;

    // 0x141587196: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3781;

    // 0x1415871a0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3381;

    // 0x1415871a7: sub rdx, rax
    rdx = t247;

    // 0x1415871aa: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6948;

    // 0x1415871af: add rsi, rdx
    rsi = t248;

    // 0x1415871b2: sub rdi, rsi
    rdi = t249;

    // 0x1415871bf: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t250;

    // 0x1415871c7: sub rcx, rax
    rcx = t251;

    // 0x1415871d9: sub rsi, rax
    rsi = t252;

    // 0x1415871dc: add rax, rdx
    rax = t253;

    // 0x1415871df: sub rcx, rdx
    rcx = t254;

    // 0x1415871e2: sub rsi, rdx
    rsi = t255;

    // 0x1415871e5: mov rdx, rdi
    rdx = v6968;

    // 0x1415871e8: imul rdx, qword ptr [rbp - 0x18]
    rdx = t256;

    // 0x1415871ed: add rax, rdx
    rax = t257;

    // 0x1415871f0: sub rcx, rdx
    rcx = t258;

    // 0x1415871f3: sub rsi, rdx
    rsi = t259;

    // 0x1415871f6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6257;

    // 0x1415871fe: add rax, rcx
    rax = v7034;

    // 0x141587201: sub rsi, rcx
    rsi = v7050;

    // 0x14158720e: add r8, rsi
    r8 = t260;

    // 0x141587211: mov r14, qword ptr [rbp - 0x30]
    r14 = v6315;

    // 0x141587219: add r8, rax
    r8 = v7064;

    // 0x14158721c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3151;

    // 0x141587220: mov rax, rcx
    rax = v7104;

    // 0x14158723f: mov rax, rcx
    rax = v7104;

    // 0x141587253: add rcx, rdx
    rcx = v7117;

    // 0x14158727c: mov r13, rcx
    r13 = v7138;

    // 0x141587289: mov rdx, rcx
    rdx = v7138;

    // 0x1415872c0: mov r11, rcx
    r11 = v7138;

    // 0x141587301: lea rcx, [rcx + r15 + 0x64b55]
    rcx = t261;

    // 0x14158730d: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x14158733f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3086;

    // 0x141587343: sub rcx, rax
    rcx = t262;

    // 0x141587346: mov rdx, rcx
    rdx = v7517;

    // 0x141587349: imul rdx, qword ptr [rbp - 0x20]
    rdx = t263;

    // 0x14158734e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3164;

    // 0x141587355: sub rdi, rax
    rdi = t264;

    // 0x141587358: lea rsi, [rdx + rax]
    rsi = t265;

    // 0x14158735c: sub rdi, rdx
    rdi = t266;

    // 0x14158735f: mov rax, rcx
    rax = v7517;

    // 0x141587362: sub rax, rdx
    rax = t267;

    // 0x141587365: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7543;

    // 0x14158736a: add rsi, rdi
    rsi = t268;

    // 0x14158736d: sub rax, rdi
    rax = t269;

    // 0x141587370: mov rcx, r10
    rcx = v7058;

    // 0x141587373: or rcx, r14
    rcx = v7090;

    // 0x141587376: mov rdx, rcx
    rdx = v7583;

    // 0x141587379: mov r15, qword ptr [rbp - 0x18]
    r15 = v5924;

    // 0x14158737d: or rdx, r15
    rdx = v7592;

    // 0x141587380: imul rax, rdx
    rax = t270;

    // 0x141587384: add rax, rsi
    rax = t271;

    // 0x14158738b: mov rax, qword ptr [rbp - 0xf8]
    rax = v3099;

    // 0x141587392: sub rax, qword ptr [rbp - 0x100]
    rax = t272;

    // 0x1415873a3: add rdi, rax
    rdi = t273;

    // 0x1415873a6: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3289;

    // 0x1415873ad: xor sil, 1
    rsi = t274;

    // 0x1415873b1: and sil, byte ptr [rbp - 1]
    rsi = t275;

    // 0x1415873b5: mov r8b, byte ptr [rbp - 3]
    r8 = t276;

    // 0x1415873b9: mov al, byte ptr [rbp - 2]
    rax = t277;

    // 0x1415873bc: or al, r8b
    rax = t277;

    // 0x1415873bf: or sil, r8b
    rsi = t275;

    // 0x1415873c2: mov r9, rsi
    r9 = v7671;

    // 0x1415873cc: and r8b, r9b
    r8 = t278;

    // 0x1415873cf: movzx r8d, r8b
    r8 = t279;

    // 0x1415873d3: or r8, rcx
    r8 = v7693;

    // 0x1415873d6: imul r8, rdi
    r8 = t280;

    // 0x1415873da: add r8, qword ptr [rbp - 0x108]
    r8 = v7702;

    // 0x1415873e5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x1415873fb: add rax, rdi
    rax = v7725;

    // 0x141587405: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3381;

    // 0x141587409: mov r10, rdi
    r10 = v7756;

    // 0x14158740c: mov r11, qword ptr [rbp - 0x120]
    r11 = v3177;

    // 0x141587413: or r10, r11
    r10 = v7760;

    // 0x141587416: lea r8, [rdi + r11]
    r8 = v7760;

    // 0x14158741a: mov r9, r8
    r9 = v7769;

    // 0x141587423: mov rax, rdi
    rax = v7756;

    // 0x141587433: and r9, rbx
    r9 = t281;

    // 0x141587436: shr r11, 0x25
    r11 = t282;

    // 0x141587441: or r10d, r11d
    r10 = t283;

    // 0x141587447: adc edi, r11d
    rdi = t284;

    // 0x141587450: sbb edi, r10d
    rdi = t285;

    // 0x141587453: shl rdi, 0x25
    rdi = t286;

    // 0x141587457: or rdi, r8
    rdi = v7871;

    // 0x14158745a: or rsi, rdx
    rsi = v7594;

    // 0x14158745d: mov rax, qword ptr [rbp - 0x130]
    rax = v3138;

    // 0x141587464: sub rax, rdi
    rax = t287;

    // 0x141587467: imul rsi, rax
    rsi = t288;

    // 0x14158746b: add rsi, rdi
    rsi = t289;

    // 0x14158747f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3151;

    // 0x14158748b: add rax, rdx
    rax = v7927;

    // 0x141587495: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5883;

    // 0x14158749c: mov r9, r15
    r9 = v7592;

    // 0x14158749f: or r12, r15
    r12 = t290;

    // 0x1415874a2: mov r11, qword ptr [rbp - 0x28]
    r11 = v5172;

    // 0x1415874a6: or r12, r11
    r12 = v7967;

    // 0x1415874a9: mov r15, qword ptr [rbp - 0x40]
    r15 = v5501;

    // 0x1415874ad: or r12, r15
    r12 = t291;

    // 0x1415874b0: or r12, rcx
    r12 = v7985;

    // 0x1415874b3: imul r12, qword ptr [rbp - 0x110]
    r12 = t292;

    // 0x1415874c5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3392;

    // 0x1415874cf: add r12, rax
    r12 = t293;

    // 0x1415874d9: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3190;

    // 0x1415874e0: sub rdi, rdx
    rdi = t294;

    // 0x1415874ed: lea rdx, [rdi + r8]
    rdx = t295;

    // 0x1415874f1: imul rdx, qword ptr [rbp - 0x20]
    rdx = t296;

    // 0x1415874f6: mov r10, qword ptr [rbp - 0x128]
    r10 = v3413;

    // 0x1415874fd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3693;

    // 0x141587504: add rcx, r10
    rcx = v8052;

    // 0x141587507: sub rcx, rdx
    rcx = t297;

    // 0x14158750a: imul rcx, rbx
    rcx = v8064;

    // 0x14158750e: lea rsi, [rdx + rcx]
    rsi = t298;

    // 0x141587512: sub rdi, rsi
    rdi = t299;

    // 0x141587515: add r8, rdi
    r8 = t300;

    // 0x141587518: imul r8, r9
    r8 = t301;

    // 0x14158751c: mov r12, r9
    r12 = v7965;

    // 0x14158751f: sub rdi, r8
    rdi = t302;

    // 0x141587522: mov r9, r8
    r9 = v8094;

    // 0x141587525: mov r8, rdi
    r8 = v8100;

    // 0x141587532: add rdi, r8
    rdi = t303;

    // 0x141587535: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4234;

    // 0x14158753c: add r8, r10
    r8 = t304;

    // 0x14158753f: sub r8, rdx
    r8 = t305;

    // 0x141587542: sub r8, rcx
    r8 = t306;

    // 0x141587545: add rax, rsi
    rax = t307;

    // 0x141587548: sub r8, r9
    r8 = t308;

    // 0x14158754b: add rax, r9
    rax = t309;

    // 0x14158754e: mov r10, qword ptr [rbp - 0x38]
    r10 = v6257;

    // 0x141587556: sub r8, rdi
    r8 = v8156;

    // 0x141587559: add rax, rdi
    rax = v8164;

    // 0x141587560: add rax, r8
    rax = v8186;

    // 0x141587582: add rdx, qword ptr [rbp - 0xd0]
    rdx = t310;

    // 0x141587589: imul rdx, r15
    rdx = t311;

    // 0x14158759a: imul rdi, r12
    rdi = t312;

    // 0x14158759e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3125;

    // 0x1415875a5: add rdx, rcx
    rdx = t313;

    // 0x1415875b2: sub rsi, rdx
    rsi = t314;

    // 0x1415875b5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3060;

    // 0x1415875bc: add rdx, r8
    rdx = t315;

    // 0x1415875c2: sub r8, rdi
    r8 = t316;

    // 0x1415875cf: add r9, r8
    r9 = t317;

    // 0x1415875d2: add r8, qword ptr [rbp - 0x58]
    r8 = t318;

    // 0x1415875da: mov r15, r10
    r15 = v8172;

    // 0x1415875dd: sub r8, r9
    r8 = v8310;

    // 0x1415875ea: add r10, r8
    r10 = t319;

    // 0x1415875ed: add rdi, rax
    rdi = t320;

    // 0x1415875f0: add rdi, r9
    rdi = v8342;

    // 0x1415875fd: add rax, rdi
    rax = t321;

    // 0x141587604: add rax, r10
    rax = v8360;

    // 0x141587618: add rax, rdx
    rax = t322;

    // 0x14158761b: imul rsi, r12
    rsi = t323;

    // 0x14158761f: add rax, rsi
    rax = t324;

    // 0x14158764f: add rdx, rsi
    rdx = v8436;

    // 0x141587652: imul rdx, qword ptr [rbp - 0x60]
    rdx = t325;

    // 0x141587657: sub rsi, rdx
    rsi = t326;

    // 0x141587664: add rdi, rsi
    rdi = t327;

    // 0x141587667: imul rdi, rbx
    rdi = v8460;

    // 0x14158766b: sub rsi, rdi
    rsi = t328;

    // 0x141587678: add r8, rsi
    r8 = t329;

    // 0x14158767b: imul r8, r12
    r8 = t330;

    // 0x14158767f: sub rsi, r8
    rsi = t331;

    // 0x14158768c: add r9, rsi
    r9 = t332;

    // 0x141587693: sub rsi, r9
    rsi = v8494;

    // 0x141587696: mov r10, r9
    r10 = v8512;

    // 0x1415876a3: add r9, rsi
    r9 = t333;

    // 0x1415876aa: add rax, rcx
    rax = v8254;

    // 0x1415876ad: add rax, rdx
    rax = t334;

    // 0x1415876b0: add rax, rdi
    rax = t335;

    // 0x1415876b3: add rax, r8
    rax = t336;

    // 0x1415876b6: add rax, r10
    rax = v8564;

    // 0x1415876b9: add rax, r9
    rax = v8572;

    // 0x1415876c6: add rcx, rax
    rcx = t337;

    // 0x1415876c9: add rcx, qword ptr [rbp - 0x48]
    rcx = t338;

    // 0x1415876cd: mov r12, r13
    r12 = v7444;

    // 0x1415876d7: pop rbp
    rbp = v2057;

    // 0x14048d23a: mov rsp, r12
    rsp = v8606;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7096;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7605;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7706;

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
    r9 = v7906;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7937;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8015;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v8198;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8640;

    // 0x14014ff7b: mov rax, rcx
    rax = v8634;

    // 0x14014ff88: mov r10, rsi
    r10 = v8768;

    // 0x14014ff8b: imul r10, r8
    r10 = t339;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8776;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t340;

    // 0x14014ff96: mov rcx, r10
    rcx = v8776;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t341;

    // 0x14014ff9d: shr rbx, cl
    rbx = t342;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8690;

    // 0x14014ffa3: xor rbx, r10
    rbx = t343;

    // 0x14014ffa6: imul rbx, r8
    rbx = t344;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t345;

    // 0x14014ffad: shl rax, 0x30
    rax = t346;

    // 0x14014ffb1: or rax, r9
    rax = t347;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t348;

    // 0x14014ffc9: neg rcx
    rcx = t349;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t350;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t351;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t352;

    // 0x14014fff8: imul rdx, rbx
    rdx = t353;

    // 0x140150003: sub r9, rdx
    r9 = t354;

    // 0x140150006: mov rdx, rax
    rdx = v8832;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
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
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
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

    // 0x1404989ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418b5604: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418b5615: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14158648f: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415864a2: mov r8d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t439;

    // 0x1415864bf: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t440;

    // 0x1415864cd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1415864d1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1415864f9: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xbc2486451c1ef89a;

    // 0x14158650c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x58d55ce1de5b050;

    // 0x141586516: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x141586524: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x58d55ce1de5b04f;

    // 0x14158652b: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141586542: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x14158656a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x91;
    *(uint8_t*)0x7fff001fed36 = 0x52;
    *(uint8_t*)0x7fff001fed35 = 0x59;
    *(uint8_t*)0x7fff001fed34 = 0x60;
    *(uint8_t*)0x7fff001fed33 = 0xd5;
    *(uint8_t*)0x7fff001fed32 = 0xdc;
    *(uint8_t*)0x7fff001fed31 = 0x47;
    *(uint64_t*)0x7fff001fed30 = v3019;

    // 0x141586581: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3039;

    // 0x14158658c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x77;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0xc7;
    *(uint8_t*)0x7fff001fed93 = 0x41;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0xb;
    *(uint64_t*)0x7fff001fed90 = v3060;

    // 0x141586598: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v3073;

    // 0x1415865a1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t448;
    *(uint8_t*)0x7fff001fedb6 = t449;
    *(uint8_t*)0x7fff001fedb5 = t450;
    *(uint8_t*)0x7fff001fedb4 = t451;
    *(uint8_t*)0x7fff001fedb3 = t452;
    *(uint8_t*)0x7fff001fedb2 = t453;
    *(uint8_t*)0x7fff001fedb1 = t454;
    *(uint64_t*)0x7fff001fedb0 = v3086;

    // 0x1415865aa: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t455;
    *(uint8_t*)0x7fff001fed3e = t456;
    *(uint8_t*)0x7fff001fed3d = t457;
    *(uint8_t*)0x7fff001fed3c = t458;
    *(uint8_t*)0x7fff001fed3b = t459;
    *(uint8_t*)0x7fff001fed3a = t460;
    *(uint8_t*)0x7fff001fed39 = t461;
    *(uint64_t*)0x7fff001fed38 = v3099;

    // 0x1415865b9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v3112;

    // 0x1415865c5: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3125;

    // 0x1415865d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t469;
    *(uint8_t*)0x7fff001fed06 = t470;
    *(uint8_t*)0x7fff001fed05 = t471;
    *(uint8_t*)0x7fff001fed04 = t472;
    *(uint8_t*)0x7fff001fed03 = t473;
    *(uint8_t*)0x7fff001fed02 = t474;
    *(uint8_t*)0x7fff001fed01 = t475;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x1415865e3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3151;

    // 0x1415865ef: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
    *(uint64_t*)0x7fff001fed48 = v3164;

    // 0x1415865fe: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t483;
    *(uint8_t*)0x7fff001fed16 = t484;
    *(uint8_t*)0x7fff001fed15 = t485;
    *(uint8_t*)0x7fff001fed14 = t486;
    *(uint8_t*)0x7fff001fed13 = t487;
    *(uint8_t*)0x7fff001fed12 = t488;
    *(uint8_t*)0x7fff001fed11 = t489;
    *(uint64_t*)0x7fff001fed10 = v3177;

    // 0x14158660d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v3190;

    // 0x141586626: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v3047;

    // 0x14158669b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3318;

    // 0x1415866d3: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x2e;
    *(uint8_t*)0x7fff001fed1e = 0xd6;
    *(uint8_t*)0x7fff001fed1d = 0xb9;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x71;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0xf2;
    *(uint64_t*)0x7fff001fed18 = v3392;

    // 0x1415866e7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x7c;
    *(uint8_t*)0x7fff001fed0e = 0x35;
    *(uint8_t*)0x7fff001fed0d = 0x1;
    *(uint8_t*)0x7fff001fed0c = 0x91;
    *(uint8_t*)0x7fff001fed0b = 0xf9;
    *(uint8_t*)0x7fff001fed0a = 0x35;
    *(uint8_t*)0x7fff001fed09 = 0x2b;
    *(uint64_t*)0x7fff001fed08 = v3413;

    // 0x1415866f1: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t497;
    *(uint8_t*)0x7fff001fed26 = t498;
    *(uint8_t*)0x7fff001fed25 = t499;
    *(uint8_t*)0x7fff001fed24 = t500;
    *(uint8_t*)0x7fff001fed23 = t501;
    *(uint8_t*)0x7fff001fed22 = t502;
    *(uint8_t*)0x7fff001fed21 = t503;
    *(uint64_t*)0x7fff001fed20 = v3432;

    // 0x141586713: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14158671a: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3381;

    // 0x14158673a: cmp r12, r10
    *(bytes<0>*)<sym> = t504;

    // 0x14158673d: adc r11d, edi
    *(bytes<0>*)<sym> = t505;

    // 0x141586782: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t506;
    *(uint8_t*)0x7fff001fedae = t507;
    *(uint8_t*)0x7fff001fedad = t508;
    *(uint8_t*)0x7fff001fedac = t509;
    *(uint8_t*)0x7fff001fedab = t510;
    *(uint8_t*)0x7fff001fedaa = t511;
    *(uint8_t*)0x7fff001feda9 = t512;
    *(uint64_t*)0x7fff001feda8 = v3289;

    // 0x1415867c0: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2889;

    // 0x1415867c8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3693;

    // 0x1415867d9: cmp r15, r10
    *(bytes<0>*)<sym> = t513;

    // 0x1415867dc: adc esi, edi
    *(bytes<0>*)<sym> = t514;

    // 0x141586804: imul ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t515;

    // 0x141586808: imul r9d, ebx, 0xc73adfa3
    *(bytes<0>*)<sym> = t516;

    // 0x14158680f: add esi, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x141586812: add esi, 0x866e2b8b
    *(bytes<0>*)<sym> = t518;

    // 0x14158681b: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t519;

    // 0x14158681f: lea ebx, [rax + rsi*8]
    *(bytes<0>*)<sym> = t520;

    // 0x141586822: add ebx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14158682a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t522;
    *(uint8_t*)0x7fff001fed5e = t523;
    *(uint8_t*)0x7fff001fed5d = t524;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint8_t*)0x7fff001fed5b = t526;
    *(uint8_t*)0x7fff001fed5a = t527;
    *(uint8_t*)0x7fff001fed59 = t528;
    *(uint64_t*)0x7fff001fed58 = v3851;

    // 0x14158684c: shr esi, 0xf
    *(bytes<0>*)<sym> = t529;

    // 0x141586859: and r9d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x14158685c: and ebx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141586862: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3946;

    // 0x14158686a: shr r15d, 0x10
    *(bytes<0>*)<sym> = t531;

    // 0x14158686e: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141586875: cmp r9d, r10d
    *(bytes<0>*)<sym> = v3930;

    // 0x14158687c: sub r15d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x14158687f: shl r15d, 0x13
    *(bytes<0>*)<sym> = t533;

    // 0x141586883: or r15d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x14158689f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x76c2cd4ff72c23a0;

    // 0x1415868a5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4059;

    // 0x1415868b6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xb0;
    *(uint8_t*)0x7fff001fedc6 = 0xea;
    *(uint8_t*)0x7fff001fedc5 = 0xfd;
    *(uint8_t*)0x7fff001fedc4 = 0xf;
    *(uint8_t*)0x7fff001fedc3 = 0xf4;
    *(uint8_t*)0x7fff001fedc2 = 0xa1;
    *(uint8_t*)0x7fff001fedc1 = 0x10;
    *(uint64_t*)0x7fff001fedc0 = v3781;

    // 0x1415868f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4146;

    // 0x1415869de: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t535;
    *(uint8_t*)0x7fff001fedde = t536;
    *(uint8_t*)0x7fff001feddd = t537;
    *(uint8_t*)0x7fff001feddc = t538;
    *(uint8_t*)0x7fff001feddb = t539;
    *(uint8_t*)0x7fff001fedda = t540;
    *(uint8_t*)0x7fff001fedd9 = t541;
    *(uint64_t*)0x7fff001fedd8 = v4330;

    // 0x141586a0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t542;
    *(uint8_t*)0x7fff001fed7e = t543;
    *(uint8_t*)0x7fff001fed7d = t544;
    *(uint8_t*)0x7fff001fed7c = t545;
    *(uint8_t*)0x7fff001fed7b = t546;
    *(uint8_t*)0x7fff001fed7a = t547;
    *(uint8_t*)0x7fff001fed79 = t548;
    *(uint64_t*)0x7fff001fed78 = v4234;

    // 0x141586a41: cmp r12, rcx
    *(bytes<0>*)<sym> = t549;

    // 0x141586a4c: and ecx, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x141586a4f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v4536;

    // 0x141586a77: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t558;
    *(uint8_t*)0x7fff001fed6e = t559;
    *(uint8_t*)0x7fff001fed6d = t560;
    *(uint8_t*)0x7fff001fed6c = t561;
    *(uint8_t*)0x7fff001fed6b = t562;
    *(uint8_t*)0x7fff001fed6a = t563;
    *(uint8_t*)0x7fff001fed69 = t564;
    *(uint64_t*)0x7fff001fed68 = v4612;

    // 0x141586af4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v4748;

    // 0x141586c1b: mov dword ptr [rdx + rcx], r15d
    *(uint8_t*)0x7fff001fed83 = t565;
    *(uint8_t*)0x7fff001fed82 = t566;
    *(uint8_t*)0x7fff001fed81 = t567;
    *(uint8_t*)0x7fff001fed80 = t568;
    *(uint32_t*)0x7fff001fed80 = v4025;

    // 0x141586c35: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb1463889e26b6a06;

    // 0x141586c6d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5172;

    // 0x141586d82: and r8d, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x141586d85: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v5501;

    // 0x141586d93: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v5530;

    // 0x141586ea4: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x48;

    // 0x141586ebf: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5883;

    // 0x141586ed2: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t584;
    *(uint8_t*)0x7fff001fee2f = t584;

    // 0x141586ed6: or ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t585;

    // 0x141586edc: and ecx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x141586ee1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t587;
    *(uint8_t*)0x7fff001fee1e = t588;
    *(uint8_t*)0x7fff001fee1d = t589;
    *(uint8_t*)0x7fff001fee1c = t590;
    *(uint8_t*)0x7fff001fee1b = t591;
    *(uint8_t*)0x7fff001fee1a = t592;
    *(uint8_t*)0x7fff001fee19 = t593;
    *(uint64_t*)0x7fff001fee18 = v5924;

    // 0x141587002: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6257;

    // 0x14158702f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6315;

    // 0x14158703e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t594;
    *(uint8_t*)0x7fff001fedde = t595;
    *(uint8_t*)0x7fff001feddd = t596;
    *(uint8_t*)0x7fff001feddc = t597;
    *(uint8_t*)0x7fff001feddb = t598;
    *(uint8_t*)0x7fff001fedda = t599;
    *(uint8_t*)0x7fff001fedd9 = t600;
    *(uint64_t*)0x7fff001fedd8 = v6344;

    // 0x141587081: mov ecx, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x141587084: and ecx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141587086: add ecx, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x141587088: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t604;

    // 0x141587092: and ebx, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x141587095: neg ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141587097: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x14158709b: add edi, 0x22726a
    *(bytes<0>*)<sym> = t608;

    // 0x1415870a1: and edi, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1415870b2: and ecx, 0x6ea0a0
    *(bytes<0>*)<sym> = t610;

    // 0x1415870bb: cmp ebx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x1415870c4: cmp edi, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x1415870ca: add esi, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x1415870d2: lea eax, [rsi + rbx]
    *(bytes<0>*)<sym> = t614;

    // 0x1415870d8: sub eax, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1415870da: sub eax, r10d
    *(bytes<0>*)<sym> = t616;

    // 0x1415870e7: and r13d, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1415870ea: and r8d, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x1415870f8: and r9d, 0x1f016
    *(bytes<0>*)<sym> = t619;

    // 0x141587101: cmp r13d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x141587109: test esi, 0xffffff
    *(bytes<0>*)<sym> = t621;

    // 0x141587112: and ebx, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x141587115: or ebx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x141587119: cmp r8d, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x141587137: mov qword ptr [rsi + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6740;

    // 0x14158713b: or ecx, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x14158713e: neg ecx
    *(bytes<0>*)<sym> = t626;

    // 0x141587142: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t627;

    // 0x14158714c: and esi, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x14158714f: or esi, edx
    *(bytes<0>*)<sym> = t629;

    // 0x141587151: or esi, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x141587154: add ebx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141587156: sub ebx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x141587158: add ebx, 0xfffff80b
    *(bytes<0>*)<sym> = t633;

    // 0x141587179: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t634;
    *(uint8_t*)0x7fff001fedd6 = t635;
    *(uint8_t*)0x7fff001fedd5 = t636;
    *(uint8_t*)0x7fff001fedd4 = t637;
    *(uint8_t*)0x7fff001fedd3 = t638;
    *(uint8_t*)0x7fff001fedd2 = t639;
    *(uint8_t*)0x7fff001fedd1 = t640;
    *(uint64_t*)0x7fff001fedd0 = v6862;

    // 0x141587181: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t641;
    *(uint8_t*)0x7fff001fee16 = t642;
    *(uint8_t*)0x7fff001fee15 = t643;
    *(uint8_t*)0x7fff001fee14 = t644;
    *(uint8_t*)0x7fff001fee13 = t645;
    *(uint8_t*)0x7fff001fee12 = t646;
    *(uint8_t*)0x7fff001fee11 = t647;
    *(uint64_t*)0x7fff001fee10 = v6880;

    // 0x141587298: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14158729f: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8fcbe;

    // 0x1415872d3: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415872e1: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415872f4: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x54db99;

    // 0x141587309: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t648;
    *(uint8_t*)0x7fff001fedee = t649;
    *(uint8_t*)0x7fff001feded = t650;
    *(uint8_t*)0x7fff001fedec = t651;
    *(uint8_t*)0x7fff001fedeb = t652;
    *(uint8_t*)0x7fff001fedea = t653;
    *(uint8_t*)0x7fff001fede9 = t654;
    *(uint64_t*)0x7fff001fede8 = v7431;

    // 0x141587314: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v7431;

    // 0x141587318: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t655;
    *(uint8_t*)0x7fff001fee4e = t656;
    *(uint8_t*)0x7fff001fee4d = t657;
    *(uint8_t*)0x7fff001fee4c = t658;
    *(uint8_t*)0x7fff001fee4b = t659;
    *(uint8_t*)0x7fff001fee4a = t660;
    *(uint8_t*)0x7fff001fee49 = t661;
    *(uint64_t*)0x7fff001fee48 = v7096;

    // 0x141587387: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t662;
    *(uint8_t*)0x7fff001fee76 = t663;
    *(uint8_t*)0x7fff001fee75 = t664;
    *(uint8_t*)0x7fff001fee74 = t665;
    *(uint8_t*)0x7fff001fee73 = t666;
    *(uint8_t*)0x7fff001fee72 = t667;
    *(uint8_t*)0x7fff001fee71 = t668;
    *(uint64_t*)0x7fff001fee70 = v7605;

    // 0x1415873cf: movzx r8d, r8b
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x1415873e1: mov qword ptr [r13 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t671;
    *(uint8_t*)0x7fff001fee96 = t672;
    *(uint8_t*)0x7fff001fee95 = t673;
    *(uint8_t*)0x7fff001fee94 = t674;
    *(uint8_t*)0x7fff001fee93 = t675;
    *(uint8_t*)0x7fff001fee92 = t676;
    *(uint8_t*)0x7fff001fee91 = t677;
    *(uint64_t*)0x7fff001fee90 = v7706;

    // 0x1415873fe: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7737;

    // 0x141587441: or r10d, r11d
    *(bytes<0>*)<sym> = t678;

    // 0x141587444: cmp r9, rax
    *(bytes<0>*)<sym> = v7799;

    // 0x141587447: adc edi, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x14158744d: cmp r9, r8
    *(bytes<0>*)<sym> = v7799;

    // 0x141587450: sbb edi, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x14158746e: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v7906;

    // 0x14158748e: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7937;

    // 0x1415874d2: mov qword ptr [r13 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t688;
    *(uint8_t*)0x7fff001fef46 = t689;
    *(uint8_t*)0x7fff001fef45 = t690;
    *(uint8_t*)0x7fff001fef44 = t691;
    *(uint8_t*)0x7fff001fef43 = t692;
    *(uint8_t*)0x7fff001fef42 = t693;
    *(uint8_t*)0x7fff001fef41 = t694;
    *(uint64_t*)0x7fff001fef40 = v8015;

    // 0x141587563: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t695;
    *(uint8_t*)0x7fff001fefb6 = t696;
    *(uint8_t*)0x7fff001fefb5 = t697;
    *(uint8_t*)0x7fff001fefb4 = t698;
    *(uint8_t*)0x7fff001fefb3 = t699;
    *(uint8_t*)0x7fff001fefb2 = t700;
    *(uint8_t*)0x7fff001fefb1 = t701;
    *(uint64_t*)0x7fff001fefb0 = v8198;

    // 0x141587607: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v8372;

    // 0x141587622: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint8_t*)0x7fff001fefe3 = t713;
    *(uint8_t*)0x7fff001fefe2 = t714;
    *(uint8_t*)0x7fff001fefe1 = t715;
    *(uint64_t*)0x7fff001fefe0 = v8405;

    // 0x14048d23d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14048d242;

    // 0x14048d24a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14048d24e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t716;
    *(uint8_t*)0x7fff001feff6 = t717;
    *(uint8_t*)0x7fff001feff5 = t718;
    *(uint8_t*)0x7fff001feff4 = t719;
    *(uint8_t*)0x7fff001feff3 = t720;
    *(uint8_t*)0x7fff001feff2 = t721;
    *(uint8_t*)0x7fff001feff1 = t722;
    *(uint64_t*)0x7fff001feff0 = v8646;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t723;
    *(uint8_t*)0x7fff001fefee = t724;
    *(uint8_t*)0x7fff001fefed = t725;
    *(uint8_t*)0x7fff001fefec = t726;
    *(uint8_t*)0x7fff001fefeb = t727;
    *(uint8_t*)0x7fff001fefea = t728;
    *(uint8_t*)0x7fff001fefe9 = t729;
    *(uint64_t*)0x7fff001fefe8 = v8654;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t730;
    *(uint8_t*)0x7fff001fefe6 = t731;
    *(uint8_t*)0x7fff001fefe5 = t732;
    *(uint8_t*)0x7fff001fefe4 = t733;
    *(uint8_t*)0x7fff001fefe3 = t734;
    *(uint8_t*)0x7fff001fefe2 = t735;
    *(uint8_t*)0x7fff001fefe1 = t736;
    *(uint64_t*)0x7fff001fefe0 = v8686;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t737;
    *(uint8_t*)0x7fff001fefde = t738;
    *(uint8_t*)0x7fff001fefdd = t739;
    *(uint8_t*)0x7fff001fefdc = t740;
    *(uint8_t*)0x7fff001fefdb = t741;
    *(uint8_t*)0x7fff001fefda = t742;
    *(uint8_t*)0x7fff001fefd9 = t743;
    *(uint64_t*)0x7fff001fefd8 = v8684;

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
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;
```

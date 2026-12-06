# Devirtualized pseudocode — chain bdll_1803bc180

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc180` |
| seed | `0xd224d89b9b311d8b` |
| insns_emulated | `1279` |
| expected_insns | `1051` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1134 |
| raw mem_writes | 1575 |
| stmts after lifting | 2709 |
| constant-only writes before fold | 1514 |
| constant-only writes after fold  | 1514 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x9d172c70935f530
   r13 = 0x3f800000
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (0x50 + v2805)
    t2 = (v2809 >> 0x24)
    t3 = (v2818 & v2807)
    t4 = zext<?>(v2835)
    t5 = (v2836 << 0x24)
    t6 = (v2846 | v2820)
    t7 = (v2894 - v2853)
    t8 = (v3418 - v2805)
    t9 = (v3430 - v3411)
   t10 = (v3440 + v3432)
   t11 = (v3411 + v2805)
   t12 = (v3492 - v3485)
   t13 = (v3502 + v3494)
   t14 = (v3485 + v2805)
   t15 = (v3554 - v3547)
   t16 = (v3564 + v3556)
   t17 = (v3574 + v2805)
   t18 = (v3576 + v3547)
   t19 = (v3635 - v3628)
   t20 = (v3645 + v3637)
   t21 = (v3628 + v2805)
   t22 = (v3740 - v3731)
   t23 = (v3750 + v3742)
   t24 = (v3731 + v2805)
   t25 = (v3422 - v3782)
   t26 = (v3797 + v3789)
   t27 = (v3782 + v2805)
   t28 = (v3902 ^ v3900)
   t29 = (v3904 * v3900)
   t30 = (v3915 >> 0x3c)
   t31 = (v3924 >> 0x20)
   t32 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t33 = (v3933 ^ v3911)
   t34 = (v3951 ^ v3949)
   t35 = (v3953 * v3949)
   t36 = (v3964 >> 0x3c)
   t37 = (v3973 >> 0x20)
   t38 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t39 = (v3947 * v3900)
   t40 = (v3982 ^ v3960)
   t41 = (v3993 * v3949)
   t42 = (v4006 ^ v4004)
   t43 = (v4008 * v4004)
   t44 = (v4019 >> 0x3c)
   t45 = (v4028 >> 0x20)
   t46 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t47 = (v4037 ^ v4015)
   t48 = (v4044 * v4004)
   t49 = (v3989 ^ v4000)
   t50 = (v4140 + v4122)
   t51 = (v4051 ^ v4000)
   t52 = (v4157 ^ v4150)
   t53 = concat(0x0, ((v4171 == 0) ? 0x1 : 0x0))
   t54 = (v4188 ^ v4186)
   t55 = (v4190 * v4186)
   t56 = (v4201 >> 0x3c)
   t57 = (v4210 >> 0x20)
   t58 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t59 = (v4219 ^ v4197)
   t60 = (v4239 * v4186)
   t61 = (v4246 ^ v4000)
   t62 = (v4257 ^ v4250)
   t63 = concat(0x0, ((v4271 == 0) ? 0x1 : 0x0))
   t64 = (v4266 | v4166)
   t65 = concat(0x0, ((v4298 == 1) ? 0x1 : 0x0))
   t66 = (v3247 ^ v4302)
   t67 = (v4304 * v4302)
   t68 = (v4315 >> 0x3c)
   t69 = (v4324 >> 0x20)
   t70 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
   t71 = (v4333 ^ v4311)
   t72 = (v4340 * v4302)
   t73 = (v4347 ^ v4000)
   t74 = concat(0x0, ((v4380 == 0) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t76 = (v4399 ^ v4397)
   t77 = (v4401 * v4397)
   t78 = (v4412 >> 0x3c)
   t79 = (v4421 >> 0x20)
   t80 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t81 = zext<?>(v4437)
   t82 = (v4430 ^ v4408)
   t83 = (v4456 * v4397)
   t84 = (v4469 ^ v4467)
   t85 = (v4471 * v4467)
   t86 = (v4482 >> 0x3c)
   t87 = (v4491 >> 0x20)
   t88 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t89 = (v4500 ^ v4478)
   t90 = (v4507 * v4467)
   t91 = (v4514 ^ v4463)
   t92 = (v4525 ^ v4518)
   t93 = (v4536 ^ v4534)
   t94 = (v4538 * v4534)
   t95 = (v4549 >> 0x3c)
   t96 = (v4558 >> 0x20)
   t97 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t98 = (v4567 ^ v4545)
   t99 = (v4574 * v4534)
  t100 = (v4581 ^ v4463)
  t101 = (v4594 ^ v4592)
  t102 = (v4596 * v4592)
  t103 = (v4607 >> 0x3c)
  t104 = (v4616 >> 0x20)
  t105 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
  t106 = (v4632 ^ v4585)
  t107 = (v4634 | v4527)
  t108 = (v4625 ^ v4603)
  t109 = (v4648 * v4592)
  t110 = (v4655 ^ v4463)
  t111 = (v4666 ^ v4659)
  t112 = (v4142 * v4438)
  t113 = (v4692 - v4675)
  t114 = (v4668 | v4641)
  t115 = concat(0x0, ((v4731 == 1) ? 0x1 : 0x0))
  t116 = (v3141 ^ v4735)
  t117 = (v4737 * v4735)
  t118 = (v4748 >> 0x3c)
  t119 = (v4757 >> 0x20)
  t120 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t121 = zext<?>(v4773)
  t122 = (v4766 ^ v4744)
  t123 = (v4792 * v4735)
  t124 = (v4799 ^ v4463)
  t125 = (v4715 + v4675)
  t126 = (v4829 - v4821)
  t127 = (v4839 + v4831)
  t128 = (v4841 * v4774)
  t129 = (v4849 + v4821)
  t130 = (v5087 - v4853)
  t131 = (v5312 - v4853)
  t132 = (v5314 - v5114)
  t133 = (v5347 ^ v5343)
  t134 = (v5349 * v5343)
  t135 = (v5360 >> 0x3c)
  t136 = (v5369 >> 0x20)
  t137 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
  t138 = (v5385 + v5322)
  t139 = (v5378 ^ v5356)
  t140 = (v5395 * v5343)
  t141 = (v5408 ^ v5406)
  t142 = (v5410 * v5406)
  t143 = (v5421 >> 0x3c)
  t144 = (v5430 >> 0x20)
  t145 = (v5432 >> (zext<64>(extract<7:0>(v5423)) & 0x3f))
  t146 = (v5439 ^ v5417)
  t147 = (v5446 * v5406)
  t148 = (v5453 ^ v5402)
  t149 = (v5466 ^ v5464)
  t150 = (v5468 * v5464)
  t151 = (v5479 >> 0x3c)
  t152 = (v5488 >> 0x20)
  t153 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t154 = (v5504 ^ v5457)
  t155 = (v5497 ^ v5475)
  t156 = (v5513 * v5464)
  t157 = (v5520 ^ v5402)
  t158 = (v5345 ^ v5531)
  t159 = (v5533 * v5531)
  t160 = (v5544 >> 0x3c)
  t161 = (v5553 >> 0x20)
  t162 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
  t163 = (v5569 ^ v5524)
  t164 = (v5571 | v5506)
  t165 = (v5562 ^ v5540)
  t166 = (v5585 * v5531)
  t167 = (v5592 ^ v5402)
  t168 = (v5603 ^ v5596)
  t169 = (v4853 + v5330)
  t170 = (v5650 - v5642)
  t171 = (v5605 | v5578)
  t172 = (v5699 * v3195)
  t173 = zext<?>(v5713)
  t174 = zext<?>(v5716)
  t175 = zext<?>(v5726)
  t176 = zext<?>(v5729)
  t177 = (v5737 >> 0x16)
  t178 = (v5746 >> 0x16)
  t179 = zext<?>(v5755)
  t180 = zext<?>(v5758)
  t181 = concat(0x0, (((~(v5775) & ~(v5779)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5783)
  t183 = zext<?>(v5792)
  t184 = zext<?>(v5801)
  t185 = (v5793 << 0x16)
  t186 = (v5730 | v5809)
  t187 = (v5724 >> 0x2c)
  t188 = (v5707 >> 0x2c)
  t189 = zext<?>(v5837)
  t190 = concat(0x0, (((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, ((v5886 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v5890)
  t193 = zext<?>(v5898)
  t194 = zext<?>(v5906)
  t195 = (v5915 & v5816)
  t196 = (v5907 << 0x2c)
  t197 = (v5917 | v5924)
  t198 = (v5940 ^ v5938)
  t199 = (v5942 * v5938)
  t200 = (v5953 >> 0x3c)
  t201 = (v5962 >> 0x20)
  t202 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
  t203 = (v5971 ^ v5949)
  t204 = (v5995 * v5938)
  t205 = (v6008 ^ v6006)
  t206 = (v6010 * v6006)
  t207 = (v6021 >> 0x3c)
  t208 = (v6030 >> 0x20)
  t209 = (v6032 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
  t210 = (v6039 ^ v6017)
  t211 = (v6046 * v6006)
  t212 = (v6002 ^ v6053)
  t213 = (v6064 ^ v6057)
  t214 = (v6075 ^ v6073)
  t215 = (v6077 * v6073)
  t216 = (v6088 >> 0x3c)
  t217 = (v6097 >> 0x20)
  t218 = (v6099 >> (zext<64>(extract<7:0>(v6090)) & 0x3f))
  t219 = (v6106 ^ v6084)
  t220 = (v6113 * v6073)
  t221 = (v6120 ^ v6053)
  t222 = (v6133 ^ v6131)
  t223 = (v6135 * v6131)
  t224 = (v6146 >> 0x3c)
  t225 = (v6155 >> 0x20)
  t226 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t227 = (v6171 ^ v6124)
  t228 = (v6173 | v6066)
  t229 = (v6164 ^ v6142)
  t230 = (v6187 * v6131)
  t231 = (v6194 ^ v6053)
  t232 = (v6205 ^ v6198)
  t233 = (v6207 | v6180)
  t234 = concat(extract<63:8>(v6214), ((v6219 == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v6214), (((v6219 == 1) ? 0x1 : 0x0) | ((v5682 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v6231)
  t237 = (v5931 ^ v6254)
  t238 = (v6256 * v6254)
  t239 = (v6267 >> 0x3c)
  t240 = (v6276 >> 0x20)
  t241 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t242 = (v6285 ^ v6263)
  t243 = (v6292 * v6254)
  t244 = (v6299 ^ v6053)
  t245 = -(v5642)
  t246 = (v6326 + v6303)
  t247 = (v6328 + v6318)
  t248 = (v4853 + v6344)
  t249 = (v6346 + v5114)
  t250 = (v6378 + v6370)
  t251 = (v6433 - v6426)
  t252 = (v6443 + v6435)
  t253 = (v6507 + v4803)
  t254 = (v6509 * v6517)
  t255 = (v6534 * v6536)
  t256 = (v6542 + v6538)
  t257 = (v6538 - v6554)
  t258 = (v6577 + v6569)
  t259 = (v6579 * v6517)
  t260 = (v6517 | v6552)
  t261 = (v6654 * v6604)
  t262 = (v6666 - v6662)
  t263 = (v6701 - v6682)
  t264 = (v6344 - v6682)
  t265 = (v6746 + v6738)
  t266 = (v6748 + v6303)
  t267 = (v6569 - v6591)
  t268 = (v6774 + v6766)
  t269 = (v6766 - v6786)
  t270 = (v6809 + v6801)
  t271 = (v6842 + v6834)
  t272 = (v6877 + v6869)
  t273 = concat(extract<63:8>(v6756), 0x1)
  t274 = concat(extract<63:8>(v6756), 0x0)
  t275 = (v7041 - v7034)
  t276 = (v7043 + v7051)
  t277 = (v7061 * v6536)
  t278 = (v7034 + v7065)
  t279 = (v7077 - v7069)
  t280 = (v7079 + v7051)
  t281 = (v7095 + v6728)
  t282 = (v7105 - v7097)
  t283 = (v7107 * v6604)
  t284 = (v7115 + v7097)
  t285 = (v7145 - v7119)
  t286 = (v7087 * v6604)
  t287 = (v7212 - v7069)
  t288 = (v7219 - v7206)
  t289 = (v7235 + v7227)
  t290 = (v7063 - v7065)
  t291 = (v7245 - v7206)
  t292 = (v7206 + v7069)
  t293 = (v7253 - v7269)
  t294 = (v7261 + v7269)
  t295 = (v7289 + v7281)
  t296 = (v7347 * v7349)
  t297 = (v7349 * v7339)
  t298 = (v7388 - v7369)
  t299 = (v7395 * v6604)
  t300 = (v7369 + v7403)
  t301 = (v7361 - v7355)
  t302 = (v7415 - v7403)
  t303 = (v7403 + v7355)
  t304 = (v7439 - v7431)
  t305 = (v7407 + v7449)
  t306 = (v7441 - v7449)
  t307 = (v7494 - v3677)
  t308 = (v7504 + v7496)
  t309 = (v7537 | v4273)
  t310 = (v7546 | v7539)
  t311 = (v7548 | v6604)
  t312 = (v7564 * v7566)
  t313 = (v7572 * v7566)
  t314 = (v7580 * v7574)
  t315 = (v7582 + v7568)
  t316 = (v7574 * v7562)
  t317 = (v7578 * v7566)
  t318 = (v7602 * v7566)
  t319 = (v7610 + v7594)
  t320 = (v7604 + v7594)
  t321 = (v7586 + v7634)
  t322 = (v7626 - v7634)
  t323 = (v7722 - v7326)
  t324 = (v7732 + v7724)
  t325 = (v7555 | v7199)
  t326 = (v7896 + v7888)
  t327 = (v7933 - v7925)
  t328 = (v7943 + v7925)
  t329 = (v8068 + v6519)
  t330 = (v7351 + v8056)
  t331 = (v8095 + v6554)
  t332 = (v8103 + v6587)
  t333 = (v8111 + v6786)
  t334 = (v8151 + v8143)
  t335 = (v8153 + v6392)
  t336 = (v8375 << 0x3)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2051)
  t387 = extract<55:48>(v2051)
  t388 = extract<47:40>(v2051)
  t389 = extract<39:32>(v2051)
  t390 = extract<31:24>(v2051)
  t391 = extract<23:16>(v2051)
  t392 = extract<15:8>(v2051)
  t393 = extract<63:56>(v2247)
  t394 = extract<55:48>(v2247)
  t395 = extract<47:40>(v2247)
  t396 = extract<39:32>(v2247)
  t397 = extract<31:24>(v2247)
  t398 = extract<23:16>(v2247)
  t399 = extract<15:8>(v2247)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = (v2820 - 0x50)
  t422 = (extract<31:0>(v2811) + zext<?>(v2829))
  t423 = extract<63:56>(v3143)
  t424 = extract<55:48>(v3143)
  t425 = extract<47:40>(v3143)
  t426 = extract<39:32>(v3143)
  t427 = extract<31:24>(v3143)
  t428 = extract<23:16>(v3143)
  t429 = extract<15:8>(v3143)
  t430 = extract<63:56>(v3169)
  t431 = extract<55:48>(v3169)
  t432 = extract<47:40>(v3169)
  t433 = extract<39:32>(v3169)
  t434 = extract<31:24>(v3169)
  t435 = extract<23:16>(v3169)
  t436 = extract<15:8>(v3169)
  t437 = extract<63:56>(v3182)
  t438 = extract<55:48>(v3182)
  t439 = extract<47:40>(v3182)
  t440 = extract<39:32>(v3182)
  t441 = extract<31:24>(v3182)
  t442 = extract<23:16>(v3182)
  t443 = extract<15:8>(v3182)
  t444 = extract<63:56>(v3195)
  t445 = extract<55:48>(v3195)
  t446 = extract<47:40>(v3195)
  t447 = extract<39:32>(v3195)
  t448 = extract<31:24>(v3195)
  t449 = extract<23:16>(v3195)
  t450 = extract<15:8>(v3195)
  t451 = extract<63:56>(v3208)
  t452 = extract<55:48>(v3208)
  t453 = extract<47:40>(v3208)
  t454 = extract<39:32>(v3208)
  t455 = extract<31:24>(v3208)
  t456 = extract<23:16>(v3208)
  t457 = extract<15:8>(v3208)
  t458 = extract<63:56>(v3221)
  t459 = extract<55:48>(v3221)
  t460 = extract<47:40>(v3221)
  t461 = extract<39:32>(v3221)
  t462 = extract<31:24>(v3221)
  t463 = extract<23:16>(v3221)
  t464 = extract<15:8>(v3221)
  t465 = extract<63:56>(v3249)
  t466 = extract<55:48>(v3249)
  t467 = extract<47:40>(v3249)
  t468 = extract<39:32>(v3249)
  t469 = extract<31:24>(v3249)
  t470 = extract<23:16>(v3249)
  t471 = extract<15:8>(v3249)
  t472 = extract<63:56>(v3141)
  t473 = extract<55:48>(v3141)
  t474 = extract<47:40>(v3141)
  t475 = extract<39:32>(v3141)
  t476 = extract<31:24>(v3141)
  t477 = extract<23:16>(v3141)
  t478 = extract<15:8>(v3141)
  t479 = extract<63:56>(v3584)
  t480 = extract<55:48>(v3584)
  t481 = extract<47:40>(v3584)
  t482 = extract<39:32>(v3584)
  t483 = extract<31:24>(v3584)
  t484 = extract<23:16>(v3584)
  t485 = extract<15:8>(v3584)
  t486 = extract<63:56>(v4122)
  t487 = extract<55:48>(v4122)
  t488 = extract<47:40>(v4122)
  t489 = extract<39:32>(v4122)
  t490 = extract<31:24>(v4122)
  t491 = extract<23:16>(v4122)
  t492 = extract<15:8>(v4122)
  t493 = (v4351 - v4358)
  t494 = (extract<31:0>(v4395) & extract<31:0>(v4300))
  t495 = extract<63:56>(v4438)
  t496 = extract<55:48>(v4438)
  t497 = extract<47:40>(v4438)
  t498 = extract<39:32>(v4438)
  t499 = extract<31:24>(v4437)
  t500 = extract<23:16>(v4437)
  t501 = extract<15:8>(v4437)
  t502 = (extract<31:0>(v4733) & 0x1)
  t503 = extract<63:56>(v4774)
  t504 = extract<55:48>(v4774)
  t505 = extract<47:40>(v4774)
  t506 = extract<39:32>(v4774)
  t507 = extract<31:24>(v4773)
  t508 = extract<23:16>(v4773)
  t509 = extract<15:8>(v4773)
  t510 = extract<63:56>(v4803)
  t511 = extract<55:48>(v4803)
  t512 = extract<47:40>(v4803)
  t513 = extract<39:32>(v4803)
  t514 = extract<31:24>(v4803)
  t515 = extract<23:16>(v4803)
  t516 = extract<15:8>(v4803)
  t517 = extract<63:56>(v5114)
  t518 = extract<55:48>(v5114)
  t519 = extract<47:40>(v5114)
  t520 = extract<39:32>(v5114)
  t521 = extract<31:24>(v5114)
  t522 = extract<23:16>(v5114)
  t523 = extract<15:8>(v5114)
  t524 = extract<31:0>(v5707)
  t525 = (v5713 & 0x3fffff)
  t526 = extract<31:0>((v5724 + v5707))
  t527 = (v5726 & 0x3fffff)
  t528 = extract<31:0>(v5748)
  t529 = (v5755 & 0x3fffff)
  t530 = (v5716 - v5729)
  t531 = (extract<31:0>(v5739) + extract<31:0>(v5781))
  t532 = (extract<31:0>(v5748) + v5783)
  t533 = (0x3fffff & v5792)
  t534 = (extract<31:0>(v5830) + extract<31:0>(v5823))
  t535 = (v5758 - v5801)
  t536 = (v5783 & 0x3fffff)
  t537 = (extract<31:0>(v5888) & extract<31:0>(v5781))
  t538 = (v5890 | extract<31:0>(v5861))
  t539 = (v5898 + v5837)
  t540 = (((v6219 == 1) ? 0x1 : 0x0) | ((v5682 == 1) ? 0x1 : 0x0))
  t541 = zext<?>(v6230)
  t542 = extract<63:56>(v6392)
  t543 = extract<55:48>(v6392)
  t544 = extract<47:40>(v6392)
  t545 = extract<39:32>(v6392)
  t546 = extract<31:24>(v6392)
  t547 = extract<23:16>(v6392)
  t548 = extract<15:8>(v6392)
  t549 = extract<63:56>(v6445)
  t550 = extract<55:48>(v6445)
  t551 = extract<47:40>(v6445)
  t552 = extract<39:32>(v6445)
  t553 = extract<31:24>(v6445)
  t554 = extract<23:16>(v6445)
  t555 = extract<15:8>(v6445)
  t556 = extract<63:56>(v6519)
  t557 = extract<55:48>(v6519)
  t558 = extract<47:40>(v6519)
  t559 = extract<39:32>(v6519)
  t560 = extract<31:24>(v6519)
  t561 = extract<23:16>(v6519)
  t562 = extract<15:8>(v6519)
  t563 = extract<63:56>(v6554)
  t564 = extract<55:48>(v6554)
  t565 = extract<47:40>(v6554)
  t566 = extract<39:32>(v6554)
  t567 = extract<31:24>(v6554)
  t568 = extract<23:16>(v6554)
  t569 = extract<15:8>(v6554)
  t570 = extract<63:56>(v6587)
  t571 = extract<55:48>(v6587)
  t572 = extract<47:40>(v6587)
  t573 = extract<39:32>(v6587)
  t574 = extract<31:24>(v6587)
  t575 = extract<23:16>(v6587)
  t576 = extract<15:8>(v6587)
  t577 = extract<63:56>(v6682)
  t578 = extract<55:48>(v6682)
  t579 = extract<47:40>(v6682)
  t580 = extract<39:32>(v6682)
  t581 = extract<31:24>(v6682)
  t582 = extract<23:16>(v6682)
  t583 = extract<15:8>(v6682)
  t584 = extract<63:56>(v6786)
  t585 = extract<55:48>(v6786)
  t586 = extract<47:40>(v6786)
  t587 = extract<39:32>(v6786)
  t588 = extract<31:24>(v6786)
  t589 = extract<23:16>(v6786)
  t590 = extract<15:8>(v6786)
  t591 = extract<63:56>(v7004)
  t592 = extract<55:48>(v7004)
  t593 = extract<47:40>(v7004)
  t594 = extract<39:32>(v7004)
  t595 = extract<31:24>(v7004)
  t596 = extract<23:16>(v7004)
  t597 = extract<15:8>(v7004)
  t598 = extract<63:56>(v7303)
  t599 = extract<55:48>(v7303)
  t600 = extract<47:40>(v7303)
  t601 = extract<39:32>(v7303)
  t602 = extract<31:24>(v7303)
  t603 = extract<23:16>(v7303)
  t604 = extract<15:8>(v7303)
  t605 = extract<63:56>(v7475)
  t606 = extract<55:48>(v7475)
  t607 = extract<47:40>(v7475)
  t608 = extract<39:32>(v7475)
  t609 = extract<31:24>(v7475)
  t610 = extract<23:16>(v7475)
  t611 = extract<15:8>(v7475)
  t612 = extract<63:56>(v7658)
  t613 = extract<55:48>(v7658)
  t614 = extract<47:40>(v7658)
  t615 = extract<39:32>(v7658)
  t616 = extract<31:24>(v7658)
  t617 = extract<23:16>(v7658)
  t618 = extract<15:8>(v7658)
  t619 = extract<63:56>(v7906)
  t620 = extract<55:48>(v7906)
  t621 = extract<47:40>(v7906)
  t622 = extract<39:32>(v7906)
  t623 = extract<31:24>(v7906)
  t624 = extract<23:16>(v7906)
  t625 = extract<15:8>(v7906)
  t626 = extract<63:56>(v7959)
  t627 = extract<55:48>(v7959)
  t628 = extract<47:40>(v7959)
  t629 = extract<39:32>(v7959)
  t630 = extract<31:24>(v7959)
  t631 = extract<23:16>(v7959)
  t632 = extract<15:8>(v7959)
  t633 = extract<63:56>(v8076)
  t634 = extract<55:48>(v8076)
  t635 = extract<47:40>(v8076)
  t636 = extract<39:32>(v8076)
  t637 = extract<31:24>(v8076)
  t638 = extract<23:16>(v8076)
  t639 = extract<15:8>(v8076)
  t640 = extract<63:56>(v8223)
  t641 = extract<55:48>(v8223)
  t642 = extract<47:40>(v8223)
  t643 = extract<39:32>(v8223)
  t644 = extract<31:24>(v8223)
  t645 = extract<23:16>(v8223)
  t646 = extract<15:8>(v8223)
  t647 = extract<63:56>(v8239)
  t648 = extract<55:48>(v8239)
  t649 = extract<47:40>(v8239)
  t650 = extract<39:32>(v8239)
  t651 = extract<31:24>(v8239)
  t652 = extract<23:16>(v8239)
  t653 = extract<15:8>(v8239)
  t654 = extract<63:56>(v8197)
  t655 = extract<55:48>(v8197)
  t656 = extract<47:40>(v8197)
  t657 = extract<39:32>(v8197)
  t658 = extract<31:24>(v8197)
  t659 = extract<23:16>(v8197)
  t660 = extract<15:8>(v8197)
  t661 = extract<63:56>(v8231)
  t662 = extract<55:48>(v8231)
  t663 = extract<47:40>(v8231)
  t664 = extract<39:32>(v8231)
  t665 = extract<31:24>(v8231)
  t666 = extract<23:16>(v8231)
  t667 = extract<15:8>(v8231)
  t668 = -(v8375)
  t669 = extract<63:56>(v8355)
  t670 = extract<55:48>(v8355)
  t671 = extract<47:40>(v8355)
  t672 = extract<39:32>(v8355)
  t673 = extract<31:24>(v8355)
  t674 = extract<23:16>(v8355)
  t675 = extract<15:8>(v8355)
  t676 = extract<63:56>(v8473)
  t677 = extract<55:48>(v8473)
  t678 = extract<47:40>(v8473)
  t679 = extract<39:32>(v8473)
  t680 = extract<31:24>(v8473)
  t681 = extract<23:16>(v8473)
  t682 = extract<15:8>(v8473)
  t683 = (v8518 - v8639)
  t684 = extract<63:56>(v8700)
  t685 = extract<55:48>(v8700)
  t686 = extract<47:40>(v8700)
  t687 = extract<39:32>(v8700)
  t688 = extract<31:24>(v8700)
  t689 = extract<23:16>(v8700)
  t690 = extract<15:8>(v8700)
  t691 = extract<63:56>(v8697)
  t692 = extract<55:48>(v8697)
  t693 = extract<47:40>(v8697)
  t694 = extract<39:32>(v8697)
  t695 = extract<31:24>(v8697)
  t696 = extract<23:16>(v8697)
  t697 = extract<15:8>(v8697)
  t698 = extract<63:56>(v8359)
  t699 = extract<55:48>(v8359)
  t700 = extract<47:40>(v8359)
  t701 = extract<39:32>(v8359)
  t702 = extract<31:24>(v8359)
  t703 = extract<23:16>(v8359)
  t704 = extract<15:8>(v8359)
  t705 = extract<63:56>(v8784)
  t706 = extract<55:48>(v8784)
  t707 = extract<47:40>(v8784)
  t708 = extract<39:32>(v8784)
  t709 = extract<31:24>(v8784)
  t710 = extract<23:16>(v8784)
  t711 = extract<15:8>(v8784)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c60974: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18059ceea: mov rbp, rsp
    rbp = v2783;

    // 0x18059cef4: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x18059cefc: lea rax, [r10 + 0x50]
    rax = t1;

    // 0x18059cf00: mov r11, r10
    r11 = v2805;

    // 0x18059cf03: shr r11, 0x24
    r11 = t2;

    // 0x18059cf11: and rdx, rax
    rdx = t3;

    // 0x18059cf18: adc r11d, 0
    r11 = t4;

    // 0x18059cf1c: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x18059cf24: shl r11, 0x24
    r11 = t5;

    // 0x18059cf28: or r11, rdx
    r11 = t6;

    // 0x18059cf41: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x18059cf50: mov rbx, rcx
    rbx = v2892;

    // 0x18059cf53: mov r14, rcx
    r14 = v2892;

    // 0x18059cf56: sub rbx, r11
    rbx = t7;

    // 0x18059cf72: imul rbx, rax
    rbx = v2898;

    // 0x18059cf76: sub r14, r13
    r14 = v2896;

    // 0x18059cfc5: mov rcx, r13
    rcx = v2890;

    // 0x18059cfd5: mov rax, r12
    rax = v2673;

    // 0x18059cfd8: mov r12, r13
    r12 = v2890;

    // 0x18059cff3: or r15, r12
    r15 = v3034;

    // 0x18059cff6: mov r12, rcx
    r12 = v3021;

    // 0x18059d00e: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x18059d018: mov r13, qword ptr [rax + 8]
    r13 = v2059;

    // 0x18059d01c: mov rdx, qword ptr [rax + 0x38]
    rdx = v2050;

    // 0x18059d024: mov rsi, qword ptr [rax + 0x50]
    rsi = v2234;

    // 0x18059d02f: mov rdx, qword ptr [rax + 0x78]
    rdx = v2048;

    // 0x18059d03a: mov rdx, qword ptr [rax + 0x80]
    rdx = v2049;

    // 0x18059d048: mov rdx, qword ptr [rax + 0xa0]
    rdx = v2055;

    // 0x18059d056: mov rdx, qword ptr [rax + 0xc8]
    rdx = v2051;

    // 0x18059d064: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2247;

    // 0x18059d07d: mov rsi, qword ptr [rax + 0x120]
    rsi = v2058;

    // 0x18059d084: mov rdx, qword ptr [rax + 0x138]
    rdx = v2053;

    // 0x18059d0a0: mov rdx, qword ptr [rax + 0x198]
    rdx = v2729;

    // 0x18059d0ee: or r11, rbx
    r11 = v3348;

    // 0x18059d0f8: mov rbx, rax
    rbx = v3371;

    // 0x18059d11a: mov r14, rax
    r14 = v3371;

    // 0x18059d11d: mov r12, rax
    r12 = v3371;

    // 0x18059d120: sub r14, r10
    r14 = t8;

    // 0x18059d123: mov rbx, r14
    rbx = v3422;

    // 0x18059d126: sub rbx, r11
    rbx = t9;

    // 0x18059d133: add r15, rbx
    r15 = t10;

    // 0x18059d13a: add r11, r10
    r11 = t11;

    // 0x18059d13d: add r11, r15
    r11 = v3454;

    // 0x18059d15b: mov rbx, r14
    rbx = v3422;

    // 0x18059d15e: sub rbx, r11
    rbx = t12;

    // 0x18059d16b: add r15, rbx
    r15 = t13;

    // 0x18059d172: add r11, r10
    r11 = t14;

    // 0x18059d175: add r11, r15
    r11 = v3516;

    // 0x18059d193: mov rbx, r14
    rbx = v3422;

    // 0x18059d196: sub rbx, r11
    rbx = t15;

    // 0x18059d1a3: add r15, rbx
    r15 = t16;

    // 0x18059d1b0: add rax, r10
    rax = t17;

    // 0x18059d1b3: add rax, r11
    rax = t18;

    // 0x18059d1d3: mov rbx, r14
    rbx = v3422;

    // 0x18059d1d6: sub rbx, r11
    rbx = t19;

    // 0x18059d1e3: add r15, rbx
    r15 = t20;

    // 0x18059d1ea: add r11, r10
    r11 = t21;

    // 0x18059d1ed: add r11, r15
    r11 = v3659;

    // 0x18059d233: mov r9, rdi
    r9 = v2844;

    // 0x18059d236: mov rbx, r14
    rbx = v3422;

    // 0x18059d239: sub rbx, r11
    rbx = t22;

    // 0x18059d246: add r15, rbx
    r15 = t23;

    // 0x18059d24d: add r11, r10
    r11 = t24;

    // 0x18059d250: add r11, r15
    r11 = v3764;

    // 0x18059d260: sub r14, rbx
    r14 = t25;

    // 0x18059d26d: add r15, r14
    r15 = t26;

    // 0x18059d270: add rbx, r10
    rbx = t27;

    // 0x18059d277: add rbx, r15
    rbx = v3807;

    // 0x18059d27a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2915;

    // 0x18059d292: add rax, rcx
    rax = v3827;

    // 0x18059d2c1: mov r8, rsi
    r8 = v3247;

    // 0x18059d2c4: xor r8, rdi
    r8 = t28;

    // 0x18059d2c7: imul r8, rdi
    r8 = t29;

    // 0x18059d2cb: mov rcx, r8
    rcx = v3911;

    // 0x18059d2ce: shr rcx, 0x3c
    rcx = t30;

    // 0x18059d2d2: mov rax, r8
    rax = v3911;

    // 0x18059d2d5: shr rax, 0x20
    rax = t31;

    // 0x18059d2d9: shr rax, cl
    rax = t32;

    // 0x18059d2dc: xor rax, r8
    rax = t33;

    // 0x18059d2df: mov r12, rax
    r12 = v3940;

    // 0x18059d2ec: mov r14, rsi
    r14 = v3247;

    // 0x18059d2ef: xor r14, r10
    r14 = t34;

    // 0x18059d2f2: imul r14, r10
    r14 = t35;

    // 0x18059d2f6: mov rcx, r14
    rcx = v3960;

    // 0x18059d2f9: shr rcx, 0x3c
    rcx = t36;

    // 0x18059d2fd: mov r8, r14
    r8 = v3960;

    // 0x18059d300: shr r8, 0x20
    r8 = t37;

    // 0x18059d304: shr r8, cl
    r8 = t38;

    // 0x18059d307: imul r12, rdi
    r12 = t39;

    // 0x18059d30b: xor r8, r14
    r8 = t40;

    // 0x18059d30e: imul r8, r10
    r8 = t41;

    // 0x18059d31c: mov r10, rsi
    r10 = v3247;

    // 0x18059d31f: xor r10, rdi
    r10 = t42;

    // 0x18059d322: imul r10, rdi
    r10 = t43;

    // 0x18059d326: mov rcx, r10
    rcx = v4015;

    // 0x18059d329: shr rcx, 0x3c
    rcx = t44;

    // 0x18059d32d: mov r15, r10
    r15 = v4015;

    // 0x18059d330: shr r15, 0x20
    r15 = t45;

    // 0x18059d334: shr r15, cl
    r15 = t46;

    // 0x18059d337: xor r15, r10
    r15 = t47;

    // 0x18059d33a: imul r15, rdi
    r15 = t48;

    // 0x18059d35f: mov rdx, rcx
    rdx = v4077;

    // 0x18059d37b: xor r12, r8
    r12 = t49;

    // 0x18059d38f: add rdi, r12
    rdi = t50;

    // 0x18059d392: xor r15, r8
    r15 = t51;

    // 0x18059d3a1: xor r14, r15
    r14 = t52;

    // 0x18059d3a4: setne al
    rax = t53;

    // 0x18059d3b8: mov r15, rsi
    r15 = v3247;

    // 0x18059d3bb: xor r15, r10
    r15 = t54;

    // 0x18059d3be: imul r15, r10
    r15 = t55;

    // 0x18059d3c2: mov rcx, r15
    rcx = v4197;

    // 0x18059d3c5: shr rcx, 0x3c
    rcx = t56;

    // 0x18059d3c9: mov r12, r15
    r12 = v4197;

    // 0x18059d3cc: shr r12, 0x20
    r12 = t57;

    // 0x18059d3d0: shr r12, cl
    r12 = t58;

    // 0x18059d3e1: xor r12, r15
    r12 = t59;

    // 0x18059d3e4: imul r12, r10
    r12 = t60;

    // 0x18059d3e8: xor r12, r8
    r12 = t61;

    // 0x18059d3f7: xor rcx, r12
    rcx = t62;

    // 0x18059d3fa: setne al
    rax = t63;

    // 0x18059d407: or rcx, r14
    rcx = t64;

    // 0x18059d40a: sete r10b
    r10 = t65;

    // 0x18059d418: xor rsi, r11
    rsi = t66;

    // 0x18059d41b: imul rsi, r11
    rsi = t67;

    // 0x18059d41f: mov rcx, rsi
    rcx = v4311;

    // 0x18059d422: shr rcx, 0x3c
    rcx = t68;

    // 0x18059d426: mov r14, rsi
    r14 = v4311;

    // 0x18059d429: shr r14, 0x20
    r14 = t69;

    // 0x18059d42d: shr r14, cl
    r14 = t70;

    // 0x18059d430: xor r14, rsi
    r14 = t71;

    // 0x18059d433: imul r14, r11
    r14 = t72;

    // 0x18059d437: xor r14, r8
    r14 = t73;

    // 0x18059d44b: setne al
    rax = t74;

    // 0x18059d455: sete dl
    rdx = t75;

    // 0x18059d462: mov r11, r13
    r11 = v3141;

    // 0x18059d465: xor r11, r8
    r11 = t76;

    // 0x18059d468: imul r11, r8
    r11 = t77;

    // 0x18059d46c: mov rcx, r11
    rcx = v4408;

    // 0x18059d46f: shr rcx, 0x3c
    rcx = t78;

    // 0x18059d473: mov rsi, r11
    rsi = v4408;

    // 0x18059d476: shr rsi, 0x20
    rsi = t79;

    // 0x18059d47a: shr rsi, cl
    rsi = t80;

    // 0x18059d47d: and edx, r10d
    rdx = t81;

    // 0x18059d484: xor rsi, r11
    rsi = t82;

    // 0x18059d487: imul rsi, r8
    rsi = t83;

    // 0x18059d495: mov r10, r13
    r10 = v3141;

    // 0x18059d498: xor r10, r8
    r10 = t84;

    // 0x18059d49b: imul r10, r8
    r10 = t85;

    // 0x18059d49f: mov rcx, r10
    rcx = v4478;

    // 0x18059d4a2: shr rcx, 0x3c
    rcx = t86;

    // 0x18059d4a6: mov r11, r10
    r11 = v4478;

    // 0x18059d4a9: shr r11, 0x20
    r11 = t87;

    // 0x18059d4ad: shr r11, cl
    r11 = t88;

    // 0x18059d4b0: xor r11, r10
    r11 = t89;

    // 0x18059d4b3: imul r11, r8
    r11 = t90;

    // 0x18059d4b7: xor r11, rsi
    r11 = t91;

    // 0x18059d4c4: xor r8, r11
    r8 = t92;

    // 0x18059d4d1: mov r14, r13
    r14 = v3141;

    // 0x18059d4d4: xor r14, r11
    r14 = t93;

    // 0x18059d4d7: imul r14, r11
    r14 = t94;

    // 0x18059d4db: mov rcx, r14
    rcx = v4545;

    // 0x18059d4de: shr rcx, 0x3c
    rcx = t95;

    // 0x18059d4e2: mov r10, r14
    r10 = v4545;

    // 0x18059d4e5: shr r10, 0x20
    r10 = t96;

    // 0x18059d4e9: shr r10, cl
    r10 = t97;

    // 0x18059d4ec: xor r10, r14
    r10 = t98;

    // 0x18059d4ef: imul r10, r11
    r10 = t99;

    // 0x18059d4f3: xor r10, rsi
    r10 = t100;

    // 0x18059d500: mov r14, r13
    r14 = v3141;

    // 0x18059d503: xor r14, r11
    r14 = t101;

    // 0x18059d506: imul r14, r11
    r14 = t102;

    // 0x18059d50a: mov rcx, r14
    rcx = v4603;

    // 0x18059d50d: shr rcx, 0x3c
    rcx = t103;

    // 0x18059d511: mov r15, r14
    r15 = v4603;

    // 0x18059d514: shr r15, 0x20
    r15 = t104;

    // 0x18059d518: shr r15, cl
    r15 = t105;

    // 0x18059d525: xor rcx, r10
    rcx = t106;

    // 0x18059d528: or rcx, r8
    rcx = t107;

    // 0x18059d52b: xor r15, r14
    r15 = t108;

    // 0x18059d52e: imul r15, r11
    r15 = t109;

    // 0x18059d532: xor r15, rsi
    r15 = t110;

    // 0x18059d53f: xor r10, r15
    r10 = t111;

    // 0x18059d542: imul rdi, rdx
    rdi = t112;

    // 0x18059d546: mov r14, qword ptr [rbp - 0x20]
    r14 = v2877;

    // 0x18059d54d: mov r15, r9
    r15 = v3738;

    // 0x18059d55d: sub r8, rdi
    r8 = t113;

    // 0x18059d56b: imul r8, rax
    r8 = v4694;

    // 0x18059d571: or r10, rcx
    r10 = t114;

    // 0x18059d574: sete al
    rax = t115;

    // 0x18059d581: xor r13, r11
    r13 = t116;

    // 0x18059d584: imul r13, r11
    r13 = t117;

    // 0x18059d588: mov rcx, r13
    rcx = v4744;

    // 0x18059d58b: shr rcx, 0x3c
    rcx = t118;

    // 0x18059d58f: mov rdx, r13
    rdx = v4744;

    // 0x18059d592: shr rdx, 0x20
    rdx = t119;

    // 0x18059d596: shr rdx, cl
    rdx = t120;

    // 0x18059d599: and eax, r14d
    rax = t121;

    // 0x18059d5a0: xor rdx, r13
    rdx = t122;

    // 0x18059d5a3: imul rdx, r11
    rdx = t123;

    // 0x18059d5a7: xor rdx, rsi
    rdx = t124;

    // 0x18059d5ae: add r8, rdi
    r8 = t125;

    // 0x18059d5b1: mov rcx, rdx
    rcx = v4803;

    // 0x18059d5b4: sub rcx, r8
    rcx = t126;

    // 0x18059d5c1: add r10, rcx
    r10 = t127;

    // 0x18059d5c4: imul r10, rax
    r10 = t128;

    // 0x18059d5c8: add r10, r8
    r10 = t129;

    // 0x18059d5d5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3021;

    // 0x18059d5dc: mov r8, rax
    r8 = v4863;

    // 0x18059d5df: xor r8, rdi
    r8 = v4861;

    // 0x18059d5e6: mov rcx, r8
    rcx = v4874;

    // 0x18059d5ed: mov rsi, r8
    rsi = v4874;

    // 0x18059d604: mov r11, rax
    r11 = v4863;

    // 0x18059d607: xor r11, r9
    r11 = v4910;

    // 0x18059d60e: mov rcx, r11
    rcx = v4921;

    // 0x18059d615: mov r8, r11
    r8 = v4921;

    // 0x18059d637: mov r9, rax
    r9 = v4863;

    // 0x18059d63a: mov rdx, rax
    rdx = v4863;

    // 0x18059d63d: xor r9, rdi
    r9 = v4972;

    // 0x18059d644: mov rcx, r9
    rcx = v4985;

    // 0x18059d64b: mov r11, r9
    r11 = v4985;

    // 0x18059d662: mov r8, rax
    r8 = v5016;

    // 0x18059d687: mov r13, r15
    r13 = v4683;

    // 0x18059d69b: sub r9, r10
    r9 = t130;

    // 0x18059d6a8: imul r9, rax
    r9 = v5089;

    // 0x18059d6ac: mov r12, r9
    r12 = v5110;

    // 0x18059d6af: mov rcx, r8
    rcx = v5023;

    // 0x18059d6c3: mov r9, rdx
    r9 = v4976;

    // 0x18059d6c6: mov r15, rdx
    r15 = v4976;

    // 0x18059d6c9: xor r9, rdi
    r9 = v5127;

    // 0x18059d6d0: mov rcx, r9
    rcx = v5140;

    // 0x18059d6d7: mov r14, r9
    r14 = v5140;

    // 0x18059d70f: mov r9, r15
    r9 = v5131;

    // 0x18059d712: xor r9, rdx
    r9 = v5223;

    // 0x18059d719: mov rcx, r9
    rcx = v5234;

    // 0x18059d720: mov rax, r9
    rax = v5234;

    // 0x18059d748: mov r8, rax
    r8 = v5294;

    // 0x18059d74b: sub r8, r10
    r8 = t131;

    // 0x18059d74e: sub r8, r12
    r8 = t132;

    // 0x18059d751: mov rax, r12
    rax = v5114;

    // 0x18059d762: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3221;

    // 0x18059d766: mov r14, rdx
    r14 = v5345;

    // 0x18059d769: xor r14, r9
    r14 = t133;

    // 0x18059d76c: imul r14, r9
    r14 = t134;

    // 0x18059d770: mov rcx, r14
    rcx = v5356;

    // 0x18059d773: shr rcx, 0x3c
    rcx = t135;

    // 0x18059d777: mov rsi, r14
    rsi = v5356;

    // 0x18059d77a: shr rsi, 0x20
    rsi = t136;

    // 0x18059d77e: shr rsi, cl
    rsi = t137;

    // 0x18059d78b: add r11, r8
    r11 = t138;

    // 0x18059d78e: xor rsi, r14
    rsi = t139;

    // 0x18059d791: imul rsi, r9
    rsi = t140;

    // 0x18059d79f: mov r14, rdx
    r14 = v5345;

    // 0x18059d7a2: xor r14, r8
    r14 = t141;

    // 0x18059d7a5: imul r14, r8
    r14 = t142;

    // 0x18059d7a9: mov rcx, r14
    rcx = v5417;

    // 0x18059d7ac: shr rcx, 0x3c
    rcx = t143;

    // 0x18059d7b0: mov r9, r14
    r9 = v5417;

    // 0x18059d7b3: shr r9, 0x20
    r9 = t144;

    // 0x18059d7b7: shr r9, cl
    r9 = t145;

    // 0x18059d7ba: xor r9, r14
    r9 = t146;

    // 0x18059d7bd: imul r9, r8
    r9 = t147;

    // 0x18059d7c1: xor r9, rsi
    r9 = t148;

    // 0x18059d7ce: mov r15, rdx
    r15 = v5345;

    // 0x18059d7d1: xor r15, r14
    r15 = t149;

    // 0x18059d7d4: imul r15, r14
    r15 = t150;

    // 0x18059d7d8: mov rcx, r15
    rcx = v5475;

    // 0x18059d7db: shr rcx, 0x3c
    rcx = t151;

    // 0x18059d7df: mov r8, r15
    r8 = v5475;

    // 0x18059d7e2: shr r8, 0x20
    r8 = t152;

    // 0x18059d7e6: shr r8, cl
    r8 = t153;

    // 0x18059d7f3: xor r12, r9
    r12 = t154;

    // 0x18059d7f6: xor r8, r15
    r8 = t155;

    // 0x18059d7f9: imul r8, r14
    r8 = t156;

    // 0x18059d7fd: xor r8, rsi
    r8 = t157;

    // 0x18059d80a: xor rdx, r9
    rdx = t158;

    // 0x18059d80d: imul rdx, r9
    rdx = t159;

    // 0x18059d811: mov rcx, rdx
    rcx = v5540;

    // 0x18059d814: shr rcx, 0x3c
    rcx = t160;

    // 0x18059d818: mov r14, rdx
    r14 = v5540;

    // 0x18059d81b: shr r14, 0x20
    r14 = t161;

    // 0x18059d81f: shr r14, cl
    r14 = t162;

    // 0x18059d82c: xor rcx, r8
    rcx = t163;

    // 0x18059d82f: or rcx, r12
    rcx = t164;

    // 0x18059d832: xor r14, rdx
    r14 = t165;

    // 0x18059d835: imul r14, r9
    r14 = t166;

    // 0x18059d839: xor r14, rsi
    r14 = t167;

    // 0x18059d846: xor rsi, r14
    rsi = t168;

    // 0x18059d849: mov rdx, r11
    rdx = v5387;

    // 0x18059d854: mov r11, r13
    r11 = v5076;

    // 0x18059d85e: lea r13, [r10 + rax]
    r13 = t169;

    // 0x18059d862: add r13, rdx
    r13 = v5640;

    // 0x18059d86f: sub r15, r13
    r15 = t170;

    // 0x18059d87e: or rsi, rcx
    rsi = t171;

    // 0x18059d89f: imul rax, qword ptr [rbp - 0xc8]
    rax = t172;

    // 0x18059d8ad: mov edx, eax
    rdx = t173;

    // 0x18059d8af: and edx, r8d
    rdx = t174;

    // 0x18059d8b2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3182;

    // 0x18059d8b9: lea r9d, [rdi + rax]
    r9 = t175;

    // 0x18059d8bd: and r9d, r8d
    r9 = t176;

    // 0x18059d8c0: mov r14, rdi
    r14 = v5724;

    // 0x18059d8c3: shr r14, 0x16
    r14 = t177;

    // 0x18059d8c7: mov rcx, rax
    rcx = v5707;

    // 0x18059d8ca: shr rcx, 0x16
    rcx = t178;

    // 0x18059d8ce: mov esi, ecx
    rsi = t179;

    // 0x18059d8d0: and esi, r8d
    rsi = t180;

    // 0x18059d8d9: seta r12b
    r12 = t181;

    // 0x18059d8dd: add r14d, r12d
    r14 = t182;

    // 0x18059d8e0: add ecx, r14d
    rcx = t183;

    // 0x18059d8e3: and r8d, ecx
    r8 = t184;

    // 0x18059d8e6: shl rcx, 0x16
    rcx = t185;

    // 0x18059d8ea: or r9, rcx
    r9 = t186;

    // 0x18059d8ed: shr rdi, 0x2c
    rdi = t187;

    // 0x18059d8f1: shr rax, 0x2c
    rax = t188;

    // 0x18059d8f5: add eax, edi
    rax = t189;

    // 0x18059d8fc: seta cl
    rcx = t190;

    // 0x18059d918: sete dl
    rdx = t191;

    // 0x18059d91b: and edx, r12d
    rdx = t192;

    // 0x18059d91e: or edx, ecx
    rdx = t193;

    // 0x18059d920: add edx, eax
    rdx = t194;

    // 0x18059d92c: and r8, r9
    r8 = t195;

    // 0x18059d92f: shl rdx, 0x2c
    rdx = t196;

    // 0x18059d933: or r8, rdx
    r8 = t197;

    // 0x18059d940: mov rdx, r8
    rdx = v5931;

    // 0x18059d943: xor rdx, rax
    rdx = t198;

    // 0x18059d946: imul rdx, rax
    rdx = t199;

    // 0x18059d94a: mov rcx, rdx
    rcx = v5949;

    // 0x18059d94d: shr rcx, 0x3c
    rcx = t200;

    // 0x18059d951: mov r14, rdx
    r14 = v5949;

    // 0x18059d954: shr r14, 0x20
    r14 = t201;

    // 0x18059d958: shr r14, cl
    r14 = t202;

    // 0x18059d965: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3851;

    // 0x18059d969: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3881;

    // 0x18059d971: xor r14, rdx
    r14 = t203;

    // 0x18059d974: imul r14, rax
    r14 = t204;

    // 0x18059d982: mov rdx, r8
    rdx = v5931;

    // 0x18059d985: xor rdx, rax
    rdx = t205;

    // 0x18059d988: imul rdx, rax
    rdx = t206;

    // 0x18059d98c: mov rcx, rdx
    rcx = v6017;

    // 0x18059d98f: shr rcx, 0x3c
    rcx = t207;

    // 0x18059d993: mov r9, rdx
    r9 = v6017;

    // 0x18059d996: shr r9, 0x20
    r9 = t208;

    // 0x18059d99a: shr r9, cl
    r9 = t209;

    // 0x18059d99d: xor r9, rdx
    r9 = t210;

    // 0x18059d9a0: imul r9, rax
    r9 = t211;

    // 0x18059d9a4: xor r14, r9
    r14 = t212;

    // 0x18059d9b1: xor rbx, r14
    rbx = t213;

    // 0x18059d9be: mov rdx, r8
    rdx = v5931;

    // 0x18059d9c1: xor rdx, rax
    rdx = t214;

    // 0x18059d9c4: imul rdx, rax
    rdx = t215;

    // 0x18059d9c8: mov rcx, rdx
    rcx = v6084;

    // 0x18059d9cb: shr rcx, 0x3c
    rcx = t216;

    // 0x18059d9cf: mov r14, rdx
    r14 = v6084;

    // 0x18059d9d2: shr r14, 0x20
    r14 = t217;

    // 0x18059d9d6: shr r14, cl
    r14 = t218;

    // 0x18059d9d9: xor r14, rdx
    r14 = t219;

    // 0x18059d9dc: imul r14, rax
    r14 = t220;

    // 0x18059d9e0: xor r14, r9
    r14 = t221;

    // 0x18059d9ed: mov rdx, r8
    rdx = v5931;

    // 0x18059d9f0: xor rdx, rax
    rdx = t222;

    // 0x18059d9f3: imul rdx, rax
    rdx = t223;

    // 0x18059d9f7: mov rcx, rdx
    rcx = v6142;

    // 0x18059d9fa: shr rcx, 0x3c
    rcx = t224;

    // 0x18059d9fe: mov rsi, rdx
    rsi = v6142;

    // 0x18059da01: shr rsi, 0x20
    rsi = t225;

    // 0x18059da05: shr rsi, cl
    rsi = t226;

    // 0x18059da12: xor rcx, r14
    rcx = t227;

    // 0x18059da15: or rcx, rbx
    rcx = t228;

    // 0x18059da18: xor rsi, rdx
    rsi = t229;

    // 0x18059da1b: imul rsi, rax
    rsi = t230;

    // 0x18059da1f: xor rsi, r9
    rsi = t231;

    // 0x18059da2c: xor rax, rsi
    rax = t232;

    // 0x18059da2f: or rax, rcx
    rax = t233;

    // 0x18059da32: sete al
    rax = t234;

    // 0x18059da35: or al, byte ptr [rbp - 0x50]
    rax = t235;

    // 0x18059da38: movzx eax, al
    rax = t236;

    // 0x18059da3b: mov rdx, qword ptr [rbp - 8]
    rdx = v2963;

    // 0x18059da4f: xor r8, rax
    r8 = t237;

    // 0x18059da52: imul r8, rax
    r8 = t238;

    // 0x18059da56: mov rcx, r8
    rcx = v6263;

    // 0x18059da59: shr rcx, 0x3c
    rcx = t239;

    // 0x18059da5d: mov rsi, r8
    rsi = v6263;

    // 0x18059da60: shr rsi, 0x20
    rsi = t240;

    // 0x18059da64: shr rsi, cl
    rsi = t241;

    // 0x18059da67: xor rsi, r8
    rsi = t242;

    // 0x18059da6a: imul rsi, rax
    rsi = t243;

    // 0x18059da6e: xor rsi, r9
    rsi = t244;

    // 0x18059da71: neg r13
    r13 = t245;

    // 0x18059da74: sub r13, r15
    r13 = v6310;

    // 0x18059da81: add rax, rsi
    rax = t246;

    // 0x18059da84: add rax, r13
    rax = t247;

    // 0x18059da87: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3128;

    // 0x18059da8e: add r10, r9
    r10 = t248;

    // 0x18059da91: add r10, qword ptr [rbp - 0x58]
    r10 = t249;

    // 0x18059da95: add r10, qword ptr [rbp - 0x10]
    r10 = v6354;

    // 0x18059da99: add r10, r15
    r10 = v6362;

    // 0x18059daa6: add rcx, r10
    rcx = t250;

    // 0x18059daad: add rcx, rax
    rcx = v6380;

    // 0x18059dabe: mov rcx, r11
    rcx = v5629;

    // 0x18059dacb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3143;

    // 0x18059dacf: sub rdx, rax
    rdx = t251;

    // 0x18059dadc: add rdi, rdx
    rdi = t252;

    // 0x18059dae3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5203;

    // 0x18059db12: add rax, qword ptr [rbp - 0x20]
    rax = t253;

    // 0x18059db16: mov r12, qword ptr [rbp - 0x80]
    r12 = v4774;

    // 0x18059db1a: imul rax, r12
    rax = t254;

    // 0x18059db2c: mov r14, qword ptr [rbp - 0x40]
    r14 = v4438;

    // 0x18059db30: imul rcx, r14
    rcx = t255;

    // 0x18059db3e: add rdi, rcx
    rdi = t256;

    // 0x18059db41: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4702;

    // 0x18059db48: imul rdi, rdx
    rdi = v6544;

    // 0x18059db50: sub rcx, rdi
    rcx = t257;

    // 0x18059db5d: add rdi, rcx
    rdi = t258;

    // 0x18059db60: imul rdi, r12
    rdi = t259;

    // 0x18059db64: mov r15, rdi
    r15 = v6587;

    // 0x18059db6b: or r12, rdx
    r12 = t260;

    // 0x18059db6e: mov r11, qword ptr [rbp - 0x38]
    r11 = v5660;

    // 0x18059db72: mov rax, r11
    rax = v6611;

    // 0x18059db75: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3021;

    // 0x18059dba0: add r8, rdx
    r8 = v6634;

    // 0x18059dbad: add rdx, qword ptr [rbp - 0x98]
    rdx = v6652;

    // 0x18059dbb4: imul rdx, r12
    rdx = t261;

    // 0x18059dbc2: sub rax, rdx
    rax = t262;

    // 0x18059dbc5: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5265;

    // 0x18059dbd0: add rax, rdx
    rax = v6662;

    // 0x18059dbe1: sub rdx, rax
    rdx = t263;

    // 0x18059dbec: mov rdi, r11
    rdi = v6611;

    // 0x18059dbef: mov r11, r9
    r11 = v6344;

    // 0x18059dbf2: sub r9, rax
    r9 = t264;

    // 0x18059dbf5: sub r9, rdx
    r9 = v6730;

    // 0x18059dc02: add rax, r9
    rax = t265;

    // 0x18059dc05: add rax, rsi
    rax = t266;

    // 0x18059dc08: mov r9, rax
    r9 = v6756;

    // 0x18059dc0b: sub rcx, r15
    rcx = t267;

    // 0x18059dc18: add rdx, rcx
    rdx = t268;

    // 0x18059dc1b: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5097;

    // 0x18059dc22: imul rdx, r13
    rdx = v6776;

    // 0x18059dc2d: sub rcx, rdx
    rcx = t269;

    // 0x18059dc3a: add rdx, rcx
    rdx = t270;

    // 0x18059dc48: sub rcx, rdx
    rcx = v6801;

    // 0x18059dc55: add rsi, rcx
    rsi = t271;

    // 0x18059dc58: mov rdx, rdi
    rdx = v6726;

    // 0x18059dc63: sub rcx, rsi
    rcx = v6834;

    // 0x18059dc70: add rdi, rcx
    rdi = t272;

    // 0x18059dc73: mov al, byte ptr [rbp - 0x18]
    rax = t273;

    // 0x18059dc76: or al, byte ptr [rbp - 0x48]
    rax = t273;

    // 0x18059dc79: and al, byte ptr [rbp - 0x28]
    rax = t274;

    // 0x18059dc7c: mov r15, qword ptr [rbp - 8]
    r15 = v6236;

    // 0x18059dc98: or r15, rdx
    r15 = v6852;

    // 0x18059dc9e: or rcx, r15
    rcx = v6950;

    // 0x18059dca9: mov r8, qword ptr [rbp - 0x58]
    r8 = v6445;

    // 0x18059dcb1: add r10, r8
    r10 = v6499;

    // 0x18059dcb4: mov r9, qword ptr [rbp - 0x138]
    r9 = v3041;

    // 0x18059dcbb: mov rax, qword ptr [rbp - 0x30]
    rax = v6392;

    // 0x18059dcc6: mov r10, r9
    r10 = v7002;

    // 0x18059dcd3: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5629;

    // 0x18059dcdd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3169;

    // 0x18059dce4: sub rcx, rsi
    rcx = t275;

    // 0x18059dcf1: add rcx, rax
    rcx = t276;

    // 0x18059dcf4: mov r8, rcx
    r8 = v7053;

    // 0x18059dcf7: mov rdi, rcx
    rdi = v7053;

    // 0x18059dcfa: imul r8, r14
    r8 = t277;

    // 0x18059dcfe: add rsi, r8
    rsi = t278;

    // 0x18059dd01: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3275;

    // 0x18059dd08: sub rcx, rsi
    rcx = t279;

    // 0x18059dd0b: add rcx, rax
    rcx = t280;

    // 0x18059dd0e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4122;

    // 0x18059dd15: add rdx, r11
    rdx = t281;

    // 0x18059dd22: sub r14, rdx
    r14 = t282;

    // 0x18059dd25: imul r14, r12
    r14 = t283;

    // 0x18059dd29: add r14, rdx
    r14 = t284;

    // 0x18059dd4a: sub r11, r14
    r11 = t285;

    // 0x18059dd5b: sub rax, qword ptr [rbp - 0xd0]
    rax = v7159;

    // 0x18059dd78: or rbx, r13
    rbx = v6784;

    // 0x18059dd7b: imul rcx, r12
    rcx = t286;

    // 0x18059dd8c: sub rax, rsi
    rax = t287;

    // 0x18059dd8f: sub rax, rcx
    rax = t288;

    // 0x18059dd9c: add rdx, rax
    rdx = t289;

    // 0x18059dd9f: sub rdi, r8
    rdi = t290;

    // 0x18059dda2: sub rdi, rcx
    rdi = t291;

    // 0x18059dda5: add rcx, rsi
    rcx = t292;

    // 0x18059dda8: imul rdx, rbx
    rdx = v7237;

    // 0x18059ddac: sub rdi, rdx
    rdi = t293;

    // 0x18059ddaf: add rcx, rdx
    rcx = t294;

    // 0x18059ddbc: add rax, rcx
    rax = t295;

    // 0x18059ddc3: add rax, rdi
    rax = v7291;

    // 0x18059ddd4: mov rax, r9
    rax = v7032;

    // 0x18059dddc: mov rax, qword ptr [rbp - 0x140]
    rax = v3314;

    // 0x18059dde3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3182;

    // 0x18059ddea: sub r15, rax
    r15 = v7337;

    // 0x18059ddf7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4438;

    // 0x18059ddfb: imul r9, rdx
    r9 = t296;

    // 0x18059ddff: imul rdx, r15
    rdx = t297;

    // 0x18059de03: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3584;

    // 0x18059de0a: sub rdi, rax
    rdi = v7359;

    // 0x18059de0d: lea rsi, [rdx + rax]
    rsi = v7355;

    // 0x18059de17: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3275;

    // 0x18059de21: sub r8, rsi
    r8 = t298;

    // 0x18059de24: imul r8, r12
    r8 = t299;

    // 0x18059de28: add rsi, r8
    rsi = t300;

    // 0x18059de2b: sub rdi, rdx
    rdi = t301;

    // 0x18059de2e: sub rdi, r8
    rdi = t302;

    // 0x18059de31: add r8, rdx
    r8 = t303;

    // 0x18059de34: mov rax, r15
    rax = v7339;

    // 0x18059de37: sub rax, r8
    rax = t304;

    // 0x18059de3a: imul rdi, rbx
    rdi = v7423;

    // 0x18059de3e: add rsi, rdi
    rsi = t305;

    // 0x18059de41: sub rax, rdi
    rax = t306;

    // 0x18059de44: mov r15, qword ptr [rbp - 0x50]
    r15 = v6950;

    // 0x18059de4c: add rax, rsi
    rax = v7453;

    // 0x18059de56: mov rax, qword ptr [rbp - 0xc8]
    rax = v3195;

    // 0x18059de5d: sub rax, qword ptr [rbp - 0x120]
    rax = t307;

    // 0x18059de6e: add rcx, rax
    rcx = t308;

    // 0x18059de76: add rcx, qword ptr [rbp - 0x130]
    rcx = v3697;

    // 0x18059de84: mov rax, qword ptr [rbp - 0x108]
    rax = v4173;

    // 0x18059de8b: or rax, qword ptr [rbp - 0x100]
    rax = t309;

    // 0x18059de92: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4382;

    // 0x18059de99: or rdi, rax
    rdi = t310;

    // 0x18059de9c: or rdi, r12
    rdi = t311;

    // 0x18059dead: mov r8, qword ptr [rbp - 0x148]
    r8 = v3208;

    // 0x18059deb4: imul rdx, r8
    rdx = t312;

    // 0x18059deb8: mov rsi, rdi
    rsi = v7555;

    // 0x18059debb: imul rsi, r8
    rsi = t313;

    // 0x18059dece: imul rax, rsi
    rax = t314;

    // 0x18059ded2: add rax, rdx
    rax = t315;

    // 0x18059ded5: imul rsi, rcx
    rsi = t316;

    // 0x18059ded9: imul r12, r8
    r12 = t317;

    // 0x18059dee7: imul rcx, r8
    rcx = t318;

    // 0x18059deeb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3021;

    // 0x18059def2: add r12, rdx
    r12 = v7598;

    // 0x18059def5: add r12, rsi
    r12 = t319;

    // 0x18059def8: add rcx, rsi
    rcx = t320;

    // 0x18059defb: imul r12, rbx
    r12 = v7618;

    // 0x18059deff: add rax, r12
    rax = t321;

    // 0x18059df02: sub rcx, r12
    rcx = t322;

    // 0x18059df09: add rcx, rax
    rcx = v7638;

    // 0x18059df13: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3234;

    // 0x18059df2e: mov rsi, qword ptr [rbp - 8]
    rsi = v6959;

    // 0x18059df36: add rax, qword ptr [rbp - 0x110]
    rax = v4077;

    // 0x18059df44: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3249;

    // 0x18059df4b: sub rcx, r13
    rcx = t323;

    // 0x18059df58: add rax, rcx
    rax = t324;

    // 0x18059df6c: add rcx, rax
    rcx = v7748;

    // 0x18059df85: add rax, rdx
    rax = v7608;

    // 0x18059df88: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6905;

    // 0x18059df8c: add rcx, rax
    rcx = v7781;

    // 0x18059df96: or rdi, rbx
    rdi = t325;

    // 0x18059dfa7: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3262;

    // 0x18059dfc4: add rdx, rcx
    rdx = v7823;

    // 0x18059dfd9: add rdi, rcx
    rdi = v7847;

    // 0x18059dfe0: add rdi, rdx
    rdi = v7837;

    // 0x18059dfea: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6711;

    // 0x18059dfee: add rcx, qword ptr [rbp - 0x68]
    rcx = v6682;

    // 0x18059dffc: add rax, rcx
    rax = t326;

    // 0x18059dfff: add rax, qword ptr [rbp - 0x28]
    rax = v7898;

    // 0x18059e00a: add r11, r14
    r11 = v7119;

    // 0x18059e017: sub rax, r11
    rax = t327;

    // 0x18059e024: add rcx, r11
    rcx = t328;

    // 0x18059e027: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5660;

    // 0x18059e02f: add rcx, rax
    rcx = v7945;

    // 0x18059e039: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3128;

    // 0x18059e040: mov rax, rdi
    rax = v7978;

    // 0x18059e043: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3301;

    // 0x18059e04a: sub rax, rcx
    rax = v7980;

    // 0x18059e04d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7169;

    // 0x18059e054: add rcx, rdx
    rcx = v7992;

    // 0x18059e057: sub rax, rdx
    rax = v7984;

    // 0x18059e06b: add rdx, rcx
    rdx = v7994;

    // 0x18059e075: mov rax, qword ptr [rbp - 0xa0]
    rax = v7184;

    // 0x18059e083: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3156;

    // 0x18059e09a: add rax, qword ptr [rbp - 0x20]
    rax = t329;

    // 0x18059e0a5: add r9, rcx
    r9 = t330;

    // 0x18059e0a8: add r9, qword ptr [rbp - 0x78]
    r9 = t331;

    // 0x18059e0ac: add r9, qword ptr [rbp - 0x70]
    r9 = t332;

    // 0x18059e0b0: add r9, qword ptr [rbp - 0x98]
    r9 = t333;

    // 0x18059e0b7: add r9, qword ptr [rbp - 0x88]
    r9 = v8119;

    // 0x18059e0be: add r9, qword ptr [rbp - 0x80]
    r9 = v8127;

    // 0x18059e0c2: add r9, qword ptr [rbp - 0x48]
    r9 = v8135;

    // 0x18059e0d0: add rax, r9
    rax = t334;

    // 0x18059e0d3: add rax, qword ptr [rbp - 0x30]
    rax = t335;

    // 0x18059e0d7: mov r12, r10
    r12 = v7028;

    // 0x18059e0e1: pop rbp
    rbp = v2057;

    // 0x180395d89: mov rsp, r12
    rsp = v8169;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6994;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7303;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7475;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7518;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7658;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7703;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7756;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7791;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7867;

    // 0x1801426b3: mov rsi, r9
    rsi = v8225;

    // 0x1801426b6: mov r14, r8
    r14 = v8203;

    // 0x1801426b9: mov rbx, rdx
    rbx = v8213;

    // 0x1801426c8: mov rdi, rcx
    rdi = v8211;

    // 0x1801426d5: mov rdx, r14
    rdx = v8368;

    // 0x1801426dc: mov r12, rdx
    r12 = v8381;

    // 0x1801426e3: mov rcx, rdx
    rcx = v8381;

    // 0x1801426f4: xor r12, r14
    r12 = 0x9d172c70935f530;

    // 0x1801426fe: mov r8, rdx
    r8 = v8430;

    // 0x180142701: sub r8, rax
    r8 = v8432;

    // 0x18014272b: shl rdi, cl
    rdi = t336;

    // 0x180142764: mov rdx, rdi
    rdx = v8473;

    // 0x180005711: mov rax, rcx
    rax = v8495;

    // 0x18000571e: mov rsi, rcx
    rsi = v8495;

    // 0x180005725: mov r9, rsi
    r9 = v8570;

    // 0x18000572c: mov rcx, rsi
    rcx = v8570;

    // 0x18000580e: mov rcx, rax
    rcx = v8666;

    // 0x180005815: pop rdi
    rdi = v8473;

    // 0x180005816: pop rsi
    rsi = v8355;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8518;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8687;

    // 0x180185aad: mov rdx, rcx
    rdx = v8687;

    // 0x180185ab4: mov r15, rdx
    r15 = v8792;

    // 0x180185abb: mov rcx, rdx
    rcx = v8792;

    // 0x180185acc: xor r15, rbx
    r15 = 0xdd1d73d274abf43c;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v8909;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8873;

    // 0x18000fb89: mov rdx, r8
    rdx = v8926;

    // 0x18000fb90: mov r10, rdx
    r10 = v9005;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9005;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9060;

    // 0x18000fc04: mov rax, r10
    rax = v9097;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001feebf = t358;
    *(uint8_t*)0x7fff001feebe = t359;
    *(uint8_t*)0x7fff001feebd = t360;
    *(uint8_t*)0x7fff001feebc = t361;
    *(uint8_t*)0x7fff001feebb = t362;
    *(uint8_t*)0x7fff001feeba = t363;
    *(uint8_t*)0x7fff001feeb9 = t364;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t365;
    *(uint8_t*)0x7fff001feec6 = t366;
    *(uint8_t*)0x7fff001feec5 = t367;
    *(uint8_t*)0x7fff001feec4 = t368;
    *(uint8_t*)0x7fff001feec3 = t369;
    *(uint8_t*)0x7fff001feec2 = t370;
    *(uint8_t*)0x7fff001feec1 = t371;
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
    *(uint8_t*)0x7fff001feee7 = t372;
    *(uint8_t*)0x7fff001feee6 = t373;
    *(uint8_t*)0x7fff001feee5 = t374;
    *(uint8_t*)0x7fff001feee4 = t375;
    *(uint8_t*)0x7fff001feee3 = t376;
    *(uint8_t*)0x7fff001feee2 = t377;
    *(uint8_t*)0x7fff001feee1 = t378;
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
    *(uint8_t*)0x7fff001feeff = t379;
    *(uint8_t*)0x7fff001feefe = t380;
    *(uint8_t*)0x7fff001feefd = t381;
    *(uint8_t*)0x7fff001feefc = t382;
    *(uint8_t*)0x7fff001feefb = t383;
    *(uint8_t*)0x7fff001feefa = t384;
    *(uint8_t*)0x7fff001feef9 = t385;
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
    *(uint8_t*)0x7fff001fef0f = t386;
    *(uint8_t*)0x7fff001fef0e = t387;
    *(uint8_t*)0x7fff001fef0d = t388;
    *(uint8_t*)0x7fff001fef0c = t389;
    *(uint8_t*)0x7fff001fef0b = t390;
    *(uint8_t*)0x7fff001fef0a = t391;
    *(uint8_t*)0x7fff001fef09 = t392;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t407;
    *(uint8_t*)0x7fff001fef7e = t408;
    *(uint8_t*)0x7fff001fef7d = t409;
    *(uint8_t*)0x7fff001fef7c = t410;
    *(uint8_t*)0x7fff001fef7b = t411;
    *(uint8_t*)0x7fff001fef7a = t412;
    *(uint8_t*)0x7fff001fef79 = t413;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t414;
    *(uint8_t*)0x7fff001fefbe = t415;
    *(uint8_t*)0x7fff001fefbd = t416;
    *(uint8_t*)0x7fff001fefbc = t417;
    *(uint8_t*)0x7fff001fefbb = t418;
    *(uint8_t*)0x7fff001fefba = t419;
    *(uint8_t*)0x7fff001fefb9 = t420;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bc197: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c60985: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c60993: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180c609a8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18059cee9: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18059cf14: cmp rdx, 0x50
    *(bytes<0>*)<sym> = t421;

    // 0x18059cf18: adc r11d, 0
    *(bytes<0>*)<sym> = t422;

    // 0x18059cf37: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x65e75f611a158e7c;

    // 0x18059cf3d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x18059cf6e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2915;

    // 0x18059cf85: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe1ea4916308a5920;

    // 0x18059cf8b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2963;

    // 0x18059cf99: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x262337b7c77592c;

    // 0x18059cfaa: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x262337b7c77592b;

    // 0x18059cfe5: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18059cffd: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18059d000: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3041;

    // 0x18059d011: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x81;
    *(uint8_t*)0x7fff001fed7e = 0xfc;
    *(uint8_t*)0x7fff001fed7d = 0xce;
    *(uint8_t*)0x7fff001fed7c = 0x26;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x68;
    *(uint8_t*)0x7fff001fed79 = 0x7e;
    *(uint64_t*)0x7fff001fed78 = v3128;

    // 0x18059d020: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t423;
    *(uint8_t*)0x7fff001fee0e = t424;
    *(uint8_t*)0x7fff001fee0d = t425;
    *(uint8_t*)0x7fff001fee0c = t426;
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x18059d028: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3156;

    // 0x18059d033: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v3169;

    // 0x18059d041: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t437;
    *(uint8_t*)0x7fff001fed86 = t438;
    *(uint8_t*)0x7fff001fed85 = t439;
    *(uint8_t*)0x7fff001fed84 = t440;
    *(uint8_t*)0x7fff001fed83 = t441;
    *(uint8_t*)0x7fff001fed82 = t442;
    *(uint8_t*)0x7fff001fed81 = t443;
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x18059d04f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t444;
    *(uint8_t*)0x7fff001fed6e = t445;
    *(uint8_t*)0x7fff001fed6d = t446;
    *(uint8_t*)0x7fff001fed6c = t447;
    *(uint8_t*)0x7fff001fed6b = t448;
    *(uint8_t*)0x7fff001fed6a = t449;
    *(uint8_t*)0x7fff001fed69 = t450;
    *(uint64_t*)0x7fff001fed68 = v3195;

    // 0x18059d05d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t451;
    *(uint8_t*)0x7fff001fecee = t452;
    *(uint8_t*)0x7fff001feced = t453;
    *(uint8_t*)0x7fff001fecec = t454;
    *(uint8_t*)0x7fff001feceb = t455;
    *(uint8_t*)0x7fff001fecea = t456;
    *(uint8_t*)0x7fff001fece9 = t457;
    *(uint64_t*)0x7fff001fece8 = v3208;

    // 0x18059d06b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v3221;

    // 0x18059d076: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3234;

    // 0x18059d08b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t465;
    *(uint8_t*)0x7fff001fecde = t466;
    *(uint8_t*)0x7fff001fecdd = t467;
    *(uint8_t*)0x7fff001fecdc = t468;
    *(uint8_t*)0x7fff001fecdb = t469;
    *(uint8_t*)0x7fff001fecda = t470;
    *(uint8_t*)0x7fff001fecd9 = t471;
    *(uint64_t*)0x7fff001fecd8 = v3249;

    // 0x18059d099: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3262;

    // 0x18059d0a7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0xcd;
    *(uint8_t*)0x7fff001fed75 = 0xb0;
    *(uint8_t*)0x7fff001fed74 = 0x30;
    *(uint8_t*)0x7fff001fed73 = 0x2a;
    *(uint8_t*)0x7fff001fed72 = 0xa7;
    *(uint8_t*)0x7fff001fed71 = 0x4b;
    *(uint64_t*)0x7fff001fed70 = v3275;

    // 0x18059d0b4: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3288;

    // 0x18059d0be: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3301;

    // 0x18059d0c9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3314;

    // 0x18059d0d0: mov qword ptr [r14 + rcx], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3021;

    // 0x18059d102: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3021;

    // 0x18059d106: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x18059d14a: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint64_t*)0xa8 = v3021;

    // 0x18059d182: mov qword ptr [rbx + r11], r13
    *(uint8_t*)0xcf = t472;
    *(uint8_t*)0xce = t473;
    *(uint8_t*)0xcd = t474;
    *(uint8_t*)0xcc = t475;
    *(uint8_t*)0xcb = t476;
    *(uint8_t*)0xca = t477;
    *(uint8_t*)0xc9 = t478;
    *(uint64_t*)0xc8 = v3141;

    // 0x18059d1b6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t479;
    *(uint8_t*)0x7fff001fed0e = t480;
    *(uint8_t*)0x7fff001fed0d = t481;
    *(uint8_t*)0x7fff001fed0c = t482;
    *(uint8_t*)0x7fff001fed0b = t483;
    *(uint8_t*)0x7fff001fed0a = t484;
    *(uint8_t*)0x7fff001fed09 = t485;
    *(uint64_t*)0x7fff001fed08 = v3584;

    // 0x18059d1c1: movups xmmword ptr [r15 + rax], xmm0
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint8_t*)0xc0 = 0x0;
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint128_t*)0xb8 = 0x0;

    // 0x18059d1fd: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x85;
    *(uint8_t*)0x7fff001fed16 = 0xc1;
    *(uint8_t*)0x7fff001fed15 = 0xb7;
    *(uint8_t*)0x7fff001fed14 = 0xc8;
    *(uint8_t*)0x7fff001fed13 = 0x41;
    *(uint8_t*)0x7fff001fed12 = 0xcb;
    *(uint8_t*)0x7fff001fed11 = 0x9d;
    *(uint64_t*)0x7fff001fed10 = v3677;

    // 0x18059d211: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3697;

    // 0x18059d222: mov qword ptr [rbx + r11], rax
    *(uint8_t*)0xd7 = 0x0;
    *(uint8_t*)0xd6 = 0x0;
    *(uint8_t*)0xd5 = 0x0;
    *(uint8_t*)0xd4 = 0x0;
    *(uint8_t*)0xd3 = 0x0;
    *(uint8_t*)0xd2 = 0x0;
    *(uint8_t*)0xd1 = 0x0;
    *(uint64_t*)0xd0 = v3697;

    // 0x18059d295: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3851;

    // 0x18059d2b3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3881;

    // 0x18059d34b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x34;
    *(uint8_t*)0x7fff001fed1e = 0x21;
    *(uint8_t*)0x7fff001fed1d = 0x91;
    *(uint8_t*)0x7fff001fed1c = 0x8e;
    *(uint8_t*)0x7fff001fed1b = 0xec;
    *(uint8_t*)0x7fff001fed1a = 0x69;
    *(uint8_t*)0x7fff001fed19 = 0x99;
    *(uint64_t*)0x7fff001fed18 = v4057;

    // 0x18059d362: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4077;

    // 0x18059d378: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x3f800000;

    // 0x18059d37e: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t486;
    *(uint8_t*)0x7fff001feda6 = t487;
    *(uint8_t*)0x7fff001feda5 = t488;
    *(uint8_t*)0x7fff001feda4 = t489;
    *(uint8_t*)0x7fff001feda3 = t490;
    *(uint8_t*)0x7fff001feda2 = t491;
    *(uint8_t*)0x7fff001feda1 = t492;
    *(uint64_t*)0x7fff001feda0 = v4122;

    // 0x18059d3a7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4173;

    // 0x18059d3dd: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0xdf = 0x0;
    *(uint8_t*)0xde = 0x0;
    *(uint8_t*)0xdd = 0x0;
    *(uint8_t*)0xdc = 0x0;
    *(uint8_t*)0xdb = 0x0;
    *(uint8_t*)0xda = 0x0;
    *(uint8_t*)0xd9 = 0x0;
    *(uint64_t*)0xd8 = v4085;

    // 0x18059d3fd: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4273;

    // 0x18059d448: cmp r14, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x18059d44e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4382;

    // 0x18059d47d: and edx, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x18059d480: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t495;
    *(uint8_t*)0x7fff001fedf6 = t496;
    *(uint8_t*)0x7fff001fedf5 = t497;
    *(uint8_t*)0x7fff001fedf4 = t498;
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint64_t*)0x7fff001fedf0 = v4438;

    // 0x18059d564: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4702;

    // 0x18059d599: and eax, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x18059d59c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t503;
    *(uint8_t*)0x7fff001fedb6 = t504;
    *(uint8_t*)0x7fff001fedb5 = t505;
    *(uint8_t*)0x7fff001fedb4 = t506;
    *(uint8_t*)0x7fff001fedb3 = t507;
    *(uint8_t*)0x7fff001fedb2 = t508;
    *(uint8_t*)0x7fff001fedb1 = t509;
    *(uint64_t*)0x7fff001fedb0 = v4774;

    // 0x18059d5aa: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t510;
    *(uint8_t*)0x7fff001fee16 = t511;
    *(uint8_t*)0x7fff001fee15 = t512;
    *(uint8_t*)0x7fff001fee14 = t513;
    *(uint8_t*)0x7fff001fee13 = t514;
    *(uint8_t*)0x7fff001fee12 = t515;
    *(uint8_t*)0x7fff001fee11 = t516;
    *(uint64_t*)0x7fff001fee10 = v4803;

    // 0x18059d665: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5016;

    // 0x18059d680: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5056;

    // 0x18059d6a1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5097;

    // 0x18059d6fd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5203;

    // 0x18059d730: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5265;

    // 0x18059d741: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x3;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xf1;
    *(uint8_t*)0x7fff001fed4c = 0x11;
    *(uint8_t*)0x7fff001fed4b = 0x9f;
    *(uint8_t*)0x7fff001fed4a = 0xa1;
    *(uint8_t*)0x7fff001fed49 = 0x71;
    *(uint64_t*)0x7fff001fed48 = v5294;

    // 0x18059d754: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v5114;

    // 0x18059d850: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5614;

    // 0x18059d876: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5660;

    // 0x18059d8ad: mov edx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x18059d8af: and edx, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x18059d8b9: lea r9d, [rdi + rax]
    *(bytes<0>*)<sym> = t526;

    // 0x18059d8bd: and r9d, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x18059d8ce: mov esi, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x18059d8d0: and esi, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x18059d8d6: cmp edx, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x18059d8dd: add r14d, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x18059d8e0: add ecx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x18059d8e3: and r8d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x18059d8f5: add eax, edi
    *(bytes<0>*)<sym> = t534;

    // 0x18059d8f9: cmp esi, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x18059d90c: mov dword ptr [rdx + rbx], esi
    *(uint8_t*)0xa3 = 0x3f;
    *(uint8_t*)0xa2 = 0x80;
    *(uint8_t*)0xa1 = 0x0;
    *(uint8_t*)0xa0 = 0x0;
    *(uint32_t*)0xa0 = 0x3f800000;

    // 0x18059d911: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t536;

    // 0x18059d91b: and edx, r12d
    *(bytes<0>*)<sym> = t537;

    // 0x18059d91e: or edx, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x18059d920: add edx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x18059d96d: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0xa9;
    *(uint8_t*)0x7fff001ff023 = 0xbe;
    *(uint8_t*)0x7fff001ff022 = 0x6e;
    *(uint8_t*)0x7fff001ff021 = 0xa;
    *(uint64_t*)0x7fff001ff020 = v5982;

    // 0x18059da38: movzx eax, al
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x18059da41: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6236;

    // 0x18059dab0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t542;
    *(uint8_t*)0x7fff001fee06 = t543;
    *(uint8_t*)0x7fff001fee05 = t544;
    *(uint8_t*)0x7fff001fee04 = t545;
    *(uint8_t*)0x7fff001fee03 = t546;
    *(uint8_t*)0x7fff001fee02 = t547;
    *(uint8_t*)0x7fff001fee01 = t548;
    *(uint64_t*)0x7fff001fee00 = v6392;

    // 0x18059dac1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xdb;
    *(uint8_t*)0x7fff001fed5e = 0xd5;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0x97;
    *(uint8_t*)0x7fff001fed5b = 0xdf;
    *(uint8_t*)0x7fff001fed5a = 0xc2;
    *(uint8_t*)0x7fff001fed59 = 0x46;
    *(uint64_t*)0x7fff001fed58 = v5629;

    // 0x18059dadf: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t549;
    *(uint8_t*)0x7fff001fedde = t550;
    *(uint8_t*)0x7fff001feddd = t551;
    *(uint8_t*)0x7fff001feddc = t552;
    *(uint8_t*)0x7fff001feddb = t553;
    *(uint8_t*)0x7fff001fedda = t554;
    *(uint8_t*)0x7fff001fedd9 = t555;
    *(uint64_t*)0x7fff001fedd8 = v6445;

    // 0x18059db1e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t556;
    *(uint8_t*)0x7fff001fee16 = t557;
    *(uint8_t*)0x7fff001fee15 = t558;
    *(uint8_t*)0x7fff001fee14 = t559;
    *(uint8_t*)0x7fff001fee13 = t560;
    *(uint8_t*)0x7fff001fee12 = t561;
    *(uint8_t*)0x7fff001fee11 = t562;
    *(uint64_t*)0x7fff001fee10 = v6519;

    // 0x18059db4c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t563;
    *(uint8_t*)0x7fff001fedbe = t564;
    *(uint8_t*)0x7fff001fedbd = t565;
    *(uint8_t*)0x7fff001fedbc = t566;
    *(uint8_t*)0x7fff001fedbb = t567;
    *(uint8_t*)0x7fff001fedba = t568;
    *(uint8_t*)0x7fff001fedb9 = t569;
    *(uint64_t*)0x7fff001fedb8 = v6554;

    // 0x18059db67: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t570;
    *(uint8_t*)0x7fff001fedc6 = t571;
    *(uint8_t*)0x7fff001fedc5 = t572;
    *(uint8_t*)0x7fff001fedc4 = t573;
    *(uint8_t*)0x7fff001fedc3 = t574;
    *(uint8_t*)0x7fff001fedc2 = t575;
    *(uint8_t*)0x7fff001fedc1 = t576;
    *(uint64_t*)0x7fff001fedc0 = v6587;

    // 0x18059db80: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6617;

    // 0x18059dbd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t577;
    *(uint8_t*)0x7fff001fedce = t578;
    *(uint8_t*)0x7fff001fedcd = t579;
    *(uint8_t*)0x7fff001fedcc = t580;
    *(uint8_t*)0x7fff001fedcb = t581;
    *(uint8_t*)0x7fff001fedca = t582;
    *(uint8_t*)0x7fff001fedc9 = t583;
    *(uint64_t*)0x7fff001fedc8 = v6682;

    // 0x18059dbe8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6711;

    // 0x18059dc26: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t584;
    *(uint8_t*)0x7fff001fed9e = t585;
    *(uint8_t*)0x7fff001fed9d = t586;
    *(uint8_t*)0x7fff001fed9c = t587;
    *(uint8_t*)0x7fff001fed9b = t588;
    *(uint8_t*)0x7fff001fed9a = t589;
    *(uint8_t*)0x7fff001fed99 = t590;
    *(uint64_t*)0x7fff001fed98 = v6786;

    // 0x18059dc41: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6819;

    // 0x18059dc5f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6854;

    // 0x18059dc84: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6905;

    // 0x18059dc8c: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6920;

    // 0x18059dc94: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6935;

    // 0x18059dca1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6959;

    // 0x18059dca5: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6950;

    // 0x18059dcbf: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t591;
    *(uint8_t*)0x7fff001fee46 = t592;
    *(uint8_t*)0x7fff001fee45 = t593;
    *(uint8_t*)0x7fff001fee44 = t594;
    *(uint8_t*)0x7fff001fee43 = t595;
    *(uint8_t*)0x7fff001fee42 = t596;
    *(uint8_t*)0x7fff001fee41 = t597;
    *(uint64_t*)0x7fff001fee40 = v7004;

    // 0x18059dcc2: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x5a;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6994;

    // 0x18059dd66: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7169;

    // 0x18059dd71: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7184;

    // 0x18059ddc6: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t598;
    *(uint8_t*)0x7fff001feebe = t599;
    *(uint8_t*)0x7fff001feebd = t600;
    *(uint8_t*)0x7fff001feebc = t601;
    *(uint8_t*)0x7fff001feebb = t602;
    *(uint8_t*)0x7fff001feeba = t603;
    *(uint8_t*)0x7fff001feeb9 = t604;
    *(uint64_t*)0x7fff001feeb8 = v7303;

    // 0x18059de4f: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t605;
    *(uint8_t*)0x7fff001feec6 = t606;
    *(uint8_t*)0x7fff001feec5 = t607;
    *(uint8_t*)0x7fff001feec4 = t608;
    *(uint8_t*)0x7fff001feec3 = t609;
    *(uint8_t*)0x7fff001feec2 = t610;
    *(uint8_t*)0x7fff001feec1 = t611;
    *(uint64_t*)0x7fff001feec0 = v7475;

    // 0x18059de7d: mov qword ptr [r10 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v7518;

    // 0x18059df0c: mov qword ptr [r10 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v7658;

    // 0x18059df3d: mov qword ptr [r10 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7703;

    // 0x18059df6f: mov qword ptr [r10 + 0x138], rcx
    *(uint64_t*)0x7fff001fef78 = v7756;

    // 0x18059df8f: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7791;

    // 0x18059dfe3: mov qword ptr [r10 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v7867;

    // 0x18059e003: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v7906;

    // 0x18059e032: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t626;
    *(uint8_t*)0x7fff001fefe6 = t627;
    *(uint8_t*)0x7fff001fefe5 = t628;
    *(uint8_t*)0x7fff001fefe4 = t629;
    *(uint8_t*)0x7fff001fefe3 = t630;
    *(uint8_t*)0x7fff001fefe2 = t631;
    *(uint8_t*)0x7fff001fefe1 = t632;
    *(uint64_t*)0x7fff001fefe0 = v7959;

    // 0x18059e06e: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8024;

    // 0x18059e07c: mov qword ptr [r10 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8043;

    // 0x18059e09e: mov qword ptr [r10 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = t633;
    *(uint8_t*)0x7fff001feffe = t634;
    *(uint8_t*)0x7fff001feffd = t635;
    *(uint8_t*)0x7fff001feffc = t636;
    *(uint8_t*)0x7fff001feffb = t637;
    *(uint8_t*)0x7fff001feffa = t638;
    *(uint8_t*)0x7fff001feff9 = t639;
    *(uint64_t*)0x7fff001feff8 = v8076;

    // 0x180395d8c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x180395d91;

    // 0x180395d99: call 0x1801426a6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x180395d9e;

    // 0x1801426a6: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8219;

    // 0x1801426a8: push r14
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v8223;

    // 0x1801426aa: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8233;

    // 0x1801426ac: push rsi
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v8239;

    // 0x1801426ad: push rdi
    *(uint8_t*)0x7fff001fefd7 = t654;
    *(uint8_t*)0x7fff001fefd6 = t655;
    *(uint8_t*)0x7fff001fefd5 = t656;
    *(uint8_t*)0x7fff001fefd4 = t657;
    *(uint8_t*)0x7fff001fefd3 = t658;
    *(uint8_t*)0x7fff001fefd2 = t659;
    *(uint8_t*)0x7fff001fefd1 = t660;
    *(uint64_t*)0x7fff001fefd0 = v8197;

    // 0x1801426ae: push rbx
    *(uint8_t*)0x7fff001fefcf = t661;
    *(uint8_t*)0x7fff001fefce = t662;
    *(uint8_t*)0x7fff001fefcd = t663;
    *(uint8_t*)0x7fff001fefcc = t664;
    *(uint8_t*)0x7fff001fefcb = t665;
    *(uint8_t*)0x7fff001fefca = t666;
    *(uint8_t*)0x7fff001fefc9 = t667;
    *(uint64_t*)0x7fff001fefc8 = v8231;

    // 0x180142722: cmp r8, rdi
    *(bytes<0>*)<sym> = t668;

    // 0x180142767: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x27;
    *(uint64_t*)0x7fff001fef98 = 0x18014276a;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef97 = t669;
    *(uint8_t*)0x7fff001fef96 = t670;
    *(uint8_t*)0x7fff001fef95 = t671;
    *(uint8_t*)0x7fff001fef94 = t672;
    *(uint8_t*)0x7fff001fef93 = t673;
    *(uint8_t*)0x7fff001fef92 = t674;
    *(uint8_t*)0x7fff001fef91 = t675;
    *(uint64_t*)0x7fff001fef90 = v8355;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef8f = t676;
    *(uint8_t*)0x7fff001fef8e = t677;
    *(uint8_t*)0x7fff001fef8d = t678;
    *(uint8_t*)0x7fff001fef8c = t679;
    *(uint8_t*)0x7fff001fef8b = t680;
    *(uint8_t*)0x7fff001fef8a = t681;
    *(uint8_t*)0x7fff001fef89 = t682;
    *(uint64_t*)0x7fff001fef88 = v8473;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v8518;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t683;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8219;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = 0xb4;
    *(uint8_t*)0x7fff001fef8e = 0x1;
    *(uint8_t*)0x7fff001fef8d = 0xd4;
    *(uint8_t*)0x7fff001fef8c = 0xa9;
    *(uint8_t*)0x7fff001fef8b = 0xbe;
    *(uint8_t*)0x7fff001fef8a = 0x6e;
    *(uint8_t*)0x7fff001fef89 = 0xa;
    *(uint64_t*)0x7fff001fef88 = v8368;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = 0x9;
    *(uint8_t*)0x7fff001fef86 = 0xd1;
    *(uint8_t*)0x7fff001fef85 = 0x72;
    *(uint8_t*)0x7fff001fef84 = 0xc7;
    *(uint8_t*)0x7fff001fef83 = 0x9;
    *(uint8_t*)0x7fff001fef82 = 0x35;
    *(uint8_t*)0x7fff001fef81 = 0xf5;
    *(uint64_t*)0x7fff001fef80 = v8421;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = t684;
    *(uint8_t*)0x7fff001fef7e = t685;
    *(uint8_t*)0x7fff001fef7d = t686;
    *(uint8_t*)0x7fff001fef7c = t687;
    *(uint8_t*)0x7fff001fef7b = t688;
    *(uint8_t*)0x7fff001fef7a = t689;
    *(uint8_t*)0x7fff001fef79 = t690;
    *(uint64_t*)0x7fff001fef78 = v8700;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = t691;
    *(uint8_t*)0x7fff001fef76 = t692;
    *(uint8_t*)0x7fff001fef75 = t693;
    *(uint8_t*)0x7fff001fef74 = t694;
    *(uint8_t*)0x7fff001fef73 = t695;
    *(uint8_t*)0x7fff001fef72 = t696;
    *(uint8_t*)0x7fff001fef71 = t697;
    *(uint64_t*)0x7fff001fef70 = v8697;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = t698;
    *(uint8_t*)0x7fff001fef6e = t699;
    *(uint8_t*)0x7fff001fef6d = t700;
    *(uint8_t*)0x7fff001fef6c = t701;
    *(uint8_t*)0x7fff001fef6b = t702;
    *(uint8_t*)0x7fff001fef6a = t703;
    *(uint8_t*)0x7fff001fef69 = t704;
    *(uint64_t*)0x7fff001fef68 = v8359;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v8784;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8855;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = 0x5f;
    *(uint8_t*)0x7fff001fef26 = 0x80;
    *(uint8_t*)0x7fff001fef25 = 0xd0;
    *(uint8_t*)0x7fff001fef24 = 0x93;
    *(uint8_t*)0x7fff001fef23 = 0xcf;
    *(uint8_t*)0x7fff001fef22 = 0x5c;
    *(uint8_t*)0x7fff001fef21 = 0x13;
    *(uint64_t*)0x7fff001fef20 = v8786;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```

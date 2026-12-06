# Devirtualized pseudocode — chain driver_1403929d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403929d4` |
| seed | `0xaddcce469226ffcb` |
| insns_emulated | `3518` |
| expected_insns | `1029` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a9d5ab7b4fe18ed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 992 |
| raw mem_writes | 6036 |
| stmts after lifting | 2318 |
| constant-only writes before fold | 1247 |
| constant-only writes after fold  | 1247 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 660 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x846def56cb2228e0
   rcx = 0x40a1d57eaf303e09
   rdx = 0x1a9d5ab7b4fe0633
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1a9d5ab7b4fe18ef
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2859)
    t2 = (v3431 ^ v3429)
    t3 = (v3433 * v3429)
    t4 = (v3444 >> 0x3c)
    t5 = (v3453 >> 0x20)
    t6 = (v3455 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
    t7 = (v3471 ^ v3469)
    t8 = (v3473 * v3469)
    t9 = (v3484 >> 0x3c)
   t10 = (v3493 >> 0x20)
   t11 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t12 = (v3462 ^ v3440)
   t13 = (v3509 * v3429)
   t14 = (v3502 ^ v3480)
   t15 = (v3520 * v3469)
   t16 = (v3533 ^ v3531)
   t17 = (v3535 * v3531)
   t18 = (v3546 >> 0x3c)
   t19 = (v3555 >> 0x20)
   t20 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t21 = (v3564 ^ v3542)
   t22 = (v3571 * v3531)
   t23 = (v3578 ^ v3516)
   t24 = (v3591 ^ v3589)
   t25 = (v3593 * v3589)
   t26 = (v3604 >> 0x3c)
   t27 = (v3613 >> 0x20)
   t28 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
   t29 = (v3629 ^ v3582)
   t30 = (v3622 ^ v3600)
   t31 = (v3638 * v3589)
   t32 = (v3645 ^ v3516)
   t33 = (v3656 ^ v3649)
   t34 = (v3527 ^ v3516)
   t35 = (v3683 + v3665)
   t36 = (v3658 | v3631)
   t37 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t38 = (v3155 ^ v3709)
   t39 = (v3711 * v3709)
   t40 = (v3722 >> 0x3c)
   t41 = (v3731 >> 0x20)
   t42 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t43 = (v3740 ^ v3718)
   t44 = (v3747 * v3709)
   t45 = (v3754 ^ v3516)
   t46 = concat(0x0, ((v3773 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3779)
   t48 = (v3685 * v3787)
   t49 = (v4009 - v3985)
   t50 = (v4228 - v4220)
   t51 = (v4238 + v4230)
   t52 = (v4299 ^ v4295)
   t53 = (v4301 * v4295)
   t54 = (v4312 >> 0x3c)
   t55 = (v4321 >> 0x20)
   t56 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t57 = (v4330 ^ v4308)
   t58 = (v4346 ^ v4344)
   t59 = (v4348 * v4344)
   t60 = (v4359 >> 0x3c)
   t61 = (v4368 >> 0x20)
   t62 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
   t63 = (v4337 * v4295)
   t64 = (v4377 ^ v4355)
   t65 = (v4388 * v4344)
   t66 = (v4384 ^ v4395)
   t67 = (v4408 ^ v4406)
   t68 = (v4410 * v4406)
   t69 = (v4421 >> 0x3c)
   t70 = (v4430 >> 0x20)
   t71 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t72 = (v4446 ^ v4399)
   t73 = (v4439 ^ v4417)
   t74 = (v4468 * v4406)
   t75 = (v4475 ^ v4395)
   t76 = (v4486 ^ v4479)
   t77 = (v4510 ^ v4508)
   t78 = (v4512 * v4508)
   t79 = (v4523 >> 0x3c)
   t80 = (v4532 >> 0x20)
   t81 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t82 = (v4541 ^ v4519)
   t83 = (v4548 * v4508)
   t84 = (v4555 ^ v4395)
   t85 = (v4566 ^ v4559)
   t86 = (v4610 - v4287)
   t87 = (v4637 | v4455)
   t88 = (v4639 | v4568)
   t89 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t90 = (v4297 ^ v4662)
   t91 = (v4664 * v4662)
   t92 = (v4675 >> 0x3c)
   t93 = (v4684 >> 0x20)
   t94 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t95 = (v4693 ^ v4671)
   t96 = (v4720 * v4662)
   t97 = (v4727 ^ v4395)
   t98 = (v4749 - v4287)
   t99 = (v4767 + v4759)
  t100 = (v4779 * v3129)
  t101 = (v4787 ^ v4785)
  t102 = (v4789 * v4785)
  t103 = (v4800 >> 0x3c)
  t104 = (v4809 >> 0x20)
  t105 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
  t106 = (v4827 ^ v4825)
  t107 = (v4829 * v4825)
  t108 = (v4840 >> 0x3c)
  t109 = (v4849 >> 0x20)
  t110 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
  t111 = (v4818 ^ v4796)
  t112 = (v4865 * v4785)
  t113 = (v4858 ^ v4836)
  t114 = (v4876 * v4825)
  t115 = (v4872 ^ v4883)
  t116 = (v4894 ^ v4887)
  t117 = (v4905 ^ v4903)
  t118 = (v4907 * v4903)
  t119 = (v4918 >> 0x3c)
  t120 = (v4927 >> 0x20)
  t121 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
  t122 = (v4936 ^ v4914)
  t123 = (v4943 * v4903)
  t124 = (v4950 ^ v4883)
  t125 = (v4961 ^ v4954)
  t126 = (v4997 - v4989)
  t127 = (v4963 | v4896)
  t128 = concat(extract<63:8>(v4896), ((v5029 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v4896), 0x0)
  t130 = (v5042 ^ v5040)
  t131 = (v5044 * v5040)
  t132 = (v5055 >> 0x3c)
  t133 = (v5064 >> 0x20)
  t134 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
  t135 = (v5073 ^ v5051)
  t136 = (v5080 * v5040)
  t137 = (v5087 ^ v4883)
  t138 = concat(0x0, ((v5106 == 1) ? 0x1 : 0x0))
  t139 = (v4781 ^ v5123)
  t140 = (v5125 * v5123)
  t141 = (v5136 >> 0x3c)
  t142 = (v5145 >> 0x20)
  t143 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
  t144 = (v5154 ^ v5132)
  t145 = (v5161 * v5123)
  t146 = (v5168 ^ v4883)
  t147 = (v5172 - v4287)
  t148 = (v5211 + v5203)
  t149 = (v4989 + v3038)
  t150 = (v5237 + v5229)
  t151 = (v5283 ^ v3129)
  t152 = -(v5298)
  t153 = (v5323 * v5325)
  t154 = (v5325 - v5300)
  t155 = (v5327 + v5380)
  t156 = -(v5545)
  t157 = (v4568 | v4488)
  t158 = concat(extract<63:8>(v5524), 0xd8)
  t159 = zext<?>(v5674)
  t160 = concat(extract<63:8>(v5613), 0x1)
  t161 = concat(extract<63:8>(v5675), 0xd9)
  t162 = (v5632 | v4448)
  t163 = concat(0x0, ((v5691 == 0) ? 0x1 : 0x0))
  t164 = concat(0x0, (((v5691 == 0) ? 0x1 : 0x0) | 0x1))
  t165 = concat(0x0, ((((v5691 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9))
  t166 = zext<?>(v5710)
  t167 = (v5720 * v5713)
  t168 = (v5726 + v5722)
  t169 = (v5728 * v2820)
  t170 = zext<?>(v5852)
  t171 = concat(extract<63:8>(v5853), 0xd9)
  t172 = (v6520 & 0xffffffffffffff00)
  t173 = (v6529 | v6522)
  t174 = (v6538 * v6531)
  t175 = (v6540 - v6518)
  t176 = (v6556 * v6518)
  t177 = (v6588 * v6586)
  t178 = (v6617 * v6619)
  t179 = (v6621 - v6625)
  t180 = (v6619 + v6649)
  t181 = (v7448 * v7450)
  t182 = (v7450 - v7440)
  t183 = (v7452 - v7440)
  t184 = (v7589 - v7591)
  t185 = (v7591 + v7607)
  t186 = (v7625 - v7617)
  t187 = (v7635 + v7627)
  t188 = (v7659 - v7651)
  t189 = (v7669 + v7651)
  t190 = (v7765 + v4731)
  t191 = (v7808 * v7810)
  t192 = (v7816 * v7810)
  t193 = (v7822 + v7818)
  t194 = (v7844 + v7836)
  t195 = (v7866 + v7858)
  t196 = (v7888 + v7880)
  t197 = (v7910 + v7902)
  t198 = (v7812 + v6792)
  t199 = (v7972 + v7964)
  t200 = (v7974 + v7310)
  t201 = (v8156 * v8154)
  t202 = (v8162 >> 0x20)
  t203 = (v8171 >> 0x3c)
  t204 = (v8164 >> (zext<64>(extract<7:0>(v8173)) & 0x3f))
  t205 = (v8158 ^ v8180)
  t206 = (v8195 * v8154)
  t207 = (v8202 ^ v8152)
  t208 = (v8213 * v8206)
  t209 = (v8219 ^ v8152)
  t210 = (v8221 ^ v8215)
  t211 = (v8235 * v8206)
  t212 = (v8241 - v8237)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2807)
  t298 = extract<55:48>(v2807)
  t299 = extract<47:40>(v2807)
  t300 = extract<39:32>(v2807)
  t301 = extract<31:24>(v2807)
  t302 = extract<23:16>(v2807)
  t303 = extract<15:8>(v2807)
  t304 = extract<63:56>(v3051)
  t305 = extract<55:48>(v3051)
  t306 = extract<47:40>(v3051)
  t307 = extract<39:32>(v3051)
  t308 = extract<31:24>(v3051)
  t309 = extract<23:16>(v3051)
  t310 = extract<15:8>(v3051)
  t311 = extract<63:56>(v3064)
  t312 = extract<55:48>(v3064)
  t313 = extract<47:40>(v3064)
  t314 = extract<39:32>(v3064)
  t315 = extract<31:24>(v3064)
  t316 = extract<23:16>(v3064)
  t317 = extract<15:8>(v3064)
  t318 = extract<63:56>(v3090)
  t319 = extract<55:48>(v3090)
  t320 = extract<47:40>(v3090)
  t321 = extract<39:32>(v3090)
  t322 = extract<31:24>(v3090)
  t323 = extract<23:16>(v3090)
  t324 = extract<15:8>(v3090)
  t325 = extract<63:56>(v3116)
  t326 = extract<55:48>(v3116)
  t327 = extract<47:40>(v3116)
  t328 = extract<39:32>(v3116)
  t329 = extract<31:24>(v3116)
  t330 = extract<23:16>(v3116)
  t331 = extract<15:8>(v3116)
  t332 = extract<63:56>(v3129)
  t333 = extract<55:48>(v3129)
  t334 = extract<47:40>(v3129)
  t335 = extract<39:32>(v3129)
  t336 = extract<31:24>(v3129)
  t337 = extract<23:16>(v3129)
  t338 = extract<15:8>(v3129)
  t339 = extract<63:56>(v3142)
  t340 = extract<55:48>(v3142)
  t341 = extract<47:40>(v3142)
  t342 = extract<39:32>(v3142)
  t343 = extract<31:24>(v3142)
  t344 = extract<23:16>(v3142)
  t345 = extract<15:8>(v3142)
  t346 = extract<63:56>(v3157)
  t347 = extract<55:48>(v3157)
  t348 = extract<47:40>(v3157)
  t349 = extract<39:32>(v3157)
  t350 = extract<31:24>(v3157)
  t351 = extract<23:16>(v3157)
  t352 = extract<15:8>(v3157)
  t353 = extract<63:56>(v3665)
  t354 = extract<55:48>(v3665)
  t355 = extract<47:40>(v3665)
  t356 = extract<39:32>(v3665)
  t357 = extract<31:24>(v3665)
  t358 = extract<23:16>(v3665)
  t359 = extract<15:8>(v3665)
  t360 = (v3758 - v3765)
  t361 = (extract<31:0>(v3777) & extract<31:0>(v3707))
  t362 = extract<63:56>(v3780)
  t363 = extract<55:48>(v3780)
  t364 = extract<47:40>(v3780)
  t365 = extract<39:32>(v3780)
  t366 = extract<31:24>(v3779)
  t367 = extract<23:16>(v3779)
  t368 = extract<15:8>(v3779)
  t369 = extract<63:56>(v4448)
  t370 = extract<55:48>(v4448)
  t371 = extract<47:40>(v4448)
  t372 = extract<39:32>(v4448)
  t373 = extract<31:24>(v4448)
  t374 = extract<23:16>(v4448)
  t375 = extract<15:8>(v4448)
  t376 = extract<63:56>(v4488)
  t377 = extract<55:48>(v4488)
  t378 = extract<47:40>(v4488)
  t379 = extract<39:32>(v4488)
  t380 = extract<31:24>(v4488)
  t381 = extract<23:16>(v4488)
  t382 = extract<15:8>(v4488)
  t383 = extract<63:56>(v4731)
  t384 = extract<55:48>(v4731)
  t385 = extract<47:40>(v4731)
  t386 = extract<39:32>(v4731)
  t387 = extract<31:24>(v4731)
  t388 = extract<23:16>(v4731)
  t389 = extract<15:8>(v4731)
  t390 = (v5091 - v5098)
  t391 = extract<63:56>(v5251)
  t392 = extract<55:48>(v5251)
  t393 = extract<47:40>(v5251)
  t394 = extract<39:32>(v5251)
  t395 = extract<31:24>(v5251)
  t396 = extract<23:16>(v5251)
  t397 = extract<15:8>(v5251)
  t398 = extract<63:56>(v5302)
  t399 = extract<55:48>(v5302)
  t400 = extract<47:40>(v5302)
  t401 = extract<39:32>(v5302)
  t402 = extract<31:24>(v5302)
  t403 = extract<23:16>(v5302)
  t404 = extract<15:8>(v5302)
  t405 = extract<63:56>(v5300)
  t406 = extract<55:48>(v5300)
  t407 = extract<47:40>(v5300)
  t408 = extract<39:32>(v5300)
  t409 = extract<31:24>(v5300)
  t410 = extract<23:16>(v5300)
  t411 = extract<15:8>(v5300)
  t412 = extract<63:56>(v5524)
  t413 = extract<55:48>(v5524)
  t414 = extract<47:40>(v5524)
  t415 = extract<39:32>(v5524)
  t416 = extract<31:24>(v5524)
  t417 = extract<23:16>(v5524)
  t418 = extract<15:8>(v5524)
  t419 = extract<63:56>(v5613)
  t420 = extract<55:48>(v5613)
  t421 = extract<47:40>(v5613)
  t422 = extract<39:32>(v5613)
  t423 = extract<31:24>(v5613)
  t424 = extract<23:16>(v5613)
  t425 = extract<15:8>(v5613)
  t426 = extract<31:0>(v5672)
  t427 = ((((v5691 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9)
  t428 = zext<?>(v5709)
  t429 = extract<63:56>(v5736)
  t430 = extract<55:48>(v5736)
  t431 = extract<47:40>(v5736)
  t432 = extract<39:32>(v5736)
  t433 = extract<31:24>(v5736)
  t434 = extract<23:16>(v5736)
  t435 = extract<15:8>(v5736)
  t436 = extract<63:56>(v5892)
  t437 = extract<55:48>(v5892)
  t438 = extract<47:40>(v5892)
  t439 = extract<39:32>(v5892)
  t440 = extract<31:24>(v5892)
  t441 = extract<23:16>(v5892)
  t442 = extract<15:8>(v5892)
  t443 = extract<63:56>(v6598)
  t444 = extract<55:48>(v6598)
  t445 = extract<47:40>(v6598)
  t446 = extract<39:32>(v6598)
  t447 = extract<31:24>(v6598)
  t448 = extract<23:16>(v6598)
  t449 = extract<15:8>(v6598)
  t450 = extract<63:56>(v6734)
  t451 = extract<55:48>(v6734)
  t452 = extract<47:40>(v6734)
  t453 = extract<39:32>(v6734)
  t454 = extract<31:24>(v6734)
  t455 = extract<23:16>(v6734)
  t456 = extract<15:8>(v6734)
  t457 = extract<63:56>(v7310)
  t458 = extract<55:48>(v7310)
  t459 = extract<47:40>(v7310)
  t460 = extract<39:32>(v7310)
  t461 = extract<31:24>(v7310)
  t462 = extract<23:16>(v7310)
  t463 = extract<15:8>(v7310)
  t464 = extract<63:56>(v7325)
  t465 = extract<55:48>(v7325)
  t466 = extract<47:40>(v7325)
  t467 = extract<39:32>(v7325)
  t468 = extract<31:24>(v7325)
  t469 = extract<23:16>(v7325)
  t470 = extract<15:8>(v7325)
  t471 = extract<63:56>(v7338)
  t472 = extract<55:48>(v7338)
  t473 = extract<47:40>(v7338)
  t474 = extract<39:32>(v7338)
  t475 = extract<31:24>(v7338)
  t476 = extract<23:16>(v7338)
  t477 = extract<15:8>(v7338)
  t478 = extract<63:56>(v7351)
  t479 = extract<55:48>(v7351)
  t480 = extract<47:40>(v7351)
  t481 = extract<39:32>(v7351)
  t482 = extract<31:24>(v7351)
  t483 = extract<23:16>(v7351)
  t484 = extract<15:8>(v7351)
  t485 = extract<63:56>(v7364)
  t486 = extract<55:48>(v7364)
  t487 = extract<47:40>(v7364)
  t488 = extract<39:32>(v7364)
  t489 = extract<31:24>(v7364)
  t490 = extract<23:16>(v7364)
  t491 = extract<15:8>(v7364)
  t492 = extract<63:56>(v6578)
  t493 = extract<55:48>(v6578)
  t494 = extract<47:40>(v6578)
  t495 = extract<39:32>(v6578)
  t496 = extract<31:24>(v6578)
  t497 = extract<23:16>(v6578)
  t498 = extract<15:8>(v6578)
  t499 = extract<63:56>(v7401)
  t500 = extract<55:48>(v7401)
  t501 = extract<47:40>(v7401)
  t502 = extract<39:32>(v7401)
  t503 = extract<31:24>(v7401)
  t504 = extract<23:16>(v7401)
  t505 = extract<15:8>(v7401)
  t506 = extract<63:56>(v7414)
  t507 = extract<55:48>(v7414)
  t508 = extract<47:40>(v7414)
  t509 = extract<39:32>(v7414)
  t510 = extract<31:24>(v7414)
  t511 = extract<23:16>(v7414)
  t512 = extract<15:8>(v7414)
  t513 = extract<63:56>(v7683)
  t514 = extract<55:48>(v7683)
  t515 = extract<47:40>(v7683)
  t516 = extract<39:32>(v7683)
  t517 = extract<31:24>(v7683)
  t518 = extract<23:16>(v7683)
  t519 = extract<15:8>(v7683)
  t520 = extract<63:56>(v8028)
  t521 = extract<55:48>(v8028)
  t522 = extract<47:40>(v8028)
  t523 = extract<39:32>(v8028)
  t524 = extract<31:24>(v8028)
  t525 = extract<23:16>(v8028)
  t526 = extract<15:8>(v8028)
  t527 = extract<63:56>(v8036)
  t528 = extract<55:48>(v8036)
  t529 = extract<47:40>(v8036)
  t530 = extract<39:32>(v8036)
  t531 = extract<31:24>(v8036)
  t532 = extract<23:16>(v8036)
  t533 = extract<15:8>(v8036)
  t534 = extract<63:56>(v8068)
  t535 = extract<55:48>(v8068)
  t536 = extract<47:40>(v8068)
  t537 = extract<39:32>(v8068)
  t538 = extract<31:24>(v8068)
  t539 = extract<23:16>(v8068)
  t540 = extract<15:8>(v8068)
  t541 = extract<63:56>(v8066)
  t542 = extract<55:48>(v8066)
  t543 = extract<47:40>(v8066)
  t544 = extract<39:32>(v8066)
  t545 = extract<31:24>(v8066)
  t546 = extract<23:16>(v8066)
  t547 = extract<15:8>(v8066)
  t548 = extract<7:0>(v8237)
  t549 = (0x2 * extract<7:0>(v8237))
  t550 = (0x3 * extract<7:0>(v8237))
  t551 = (0x4 * extract<7:0>(v8237))
  t552 = (0x5 * extract<7:0>(v8237))
  t553 = (0x6 * extract<7:0>(v8237))
  t554 = (0x7 * extract<7:0>(v8237))
  t555 = (0x8 * extract<7:0>(v8237))
  t556 = (0x9 * extract<7:0>(v8237))
  t557 = (0xa * extract<7:0>(v8237))
  t558 = (0xb * extract<7:0>(v8237))
  t559 = (0xc * extract<7:0>(v8237))
  t560 = (0xd * extract<7:0>(v8237))
  t561 = (0xe * extract<7:0>(v8237))
  t562 = (0xf * extract<7:0>(v8237))
  t563 = (0x10 * extract<7:0>(v8237))
  t564 = (0x11 * extract<7:0>(v8237))
  t565 = (0x12 * extract<7:0>(v8237))
  t566 = (0x13 * extract<7:0>(v8237))
  t567 = (0x14 * extract<7:0>(v8237))
  t568 = (0x15 * extract<7:0>(v8237))
  t569 = (0x16 * extract<7:0>(v8237))
  t570 = (0x17 * extract<7:0>(v8237))
  t571 = (0x18 * extract<7:0>(v8237))
  t572 = (0x19 * extract<7:0>(v8237))
  t573 = (0x1a * extract<7:0>(v8237))
  t574 = (0x1b * extract<7:0>(v8237))
  t575 = (0x1c * extract<7:0>(v8237))
  t576 = (0x1d * extract<7:0>(v8237))
  t577 = (0x1e * extract<7:0>(v8237))
  t578 = (0x1f * extract<7:0>(v8237))
  t579 = (0x20 * extract<7:0>(v8237))
  t580 = (0x21 * extract<7:0>(v8237))
  t581 = (0x22 * extract<7:0>(v8237))
  t582 = (0x23 * extract<7:0>(v8237))
  t583 = (0x24 * extract<7:0>(v8237))
  t584 = (0x25 * extract<7:0>(v8237))
  t585 = (0x26 * extract<7:0>(v8237))
  t586 = (0x27 * extract<7:0>(v8237))
  t587 = (0x28 * extract<7:0>(v8237))
  t588 = (0x29 * extract<7:0>(v8237))
  t589 = (0x2a * extract<7:0>(v8237))
  t590 = (0x2b * extract<7:0>(v8237))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f83b30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a0b205: mov rbp, rsp
    rbp = v2783;

    // 0x140a0b20f: mov r14, r12
    r14 = v2673;

    // 0x140a0b212: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a0b21b: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x140a0b223: mov r8, qword ptr [r14 + 0xc0]
    r8 = v2390;

    // 0x140a0b22a: mov r13, qword ptr [r14 + 0x1a0]
    r13 = v2744;

    // 0x140a0b25b: sub rdi, rcx
    rdi = t1;

    // 0x140a0b262: mov rax, r8
    rax = v2822;

    // 0x140a0b265: mov rbx, r8
    rbx = v2822;

    // 0x140a0b2c1: mov r8, r12
    r8 = v2820;

    // 0x140a0b2f7: mov rax, r14
    rax = v2805;

    // 0x140a0b301: mov r8, qword ptr [r14]
    r8 = v2710;

    // 0x140a0b30b: mov r8, qword ptr [r14 + 8]
    r8 = v2048;

    // 0x140a0b313: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x140a0b326: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x140a0b334: mov r8, qword ptr [r14 + 0xf0]
    r8 = v2406;

    // 0x140a0b33f: mov r8, qword ptr [r14 + 0xf8]
    r8 = v2053;

    // 0x140a0b34d: mov r8, qword ptr [r14 + 0x100]
    r8 = v2055;

    // 0x140a0b358: mov r8, qword ptr [r14 + 0x120]
    r8 = v2057;

    // 0x140a0b366: mov r8, qword ptr [r14 + 0x158]
    r8 = v2059;

    // 0x140a0b36d: mov r14, qword ptr [r14 + 0x170]
    r14 = v2049;

    // 0x140a0b37b: mov r14, qword ptr [rax + 0x198]
    r14 = v2729;

    // 0x140a0b3d7: sub rcx, rdi
    rcx = v3276;

    // 0x140a0b3ea: add r15, rdi
    r15 = v3302;

    // 0x140a0b3f5: add r15, r9
    r15 = v3310;

    // 0x140a0b43d: add rdi, r9
    rdi = v3398;

    // 0x140a0b451: mov r10, r8
    r10 = v3155;

    // 0x140a0b454: xor r10, rdi
    r10 = t2;

    // 0x140a0b457: imul r10, rdi
    r10 = t3;

    // 0x140a0b45b: mov rcx, r10
    rcx = v3440;

    // 0x140a0b45e: shr rcx, 0x3c
    rcx = t4;

    // 0x140a0b462: mov r9, r10
    r9 = v3440;

    // 0x140a0b465: shr r9, 0x20
    r9 = t5;

    // 0x140a0b469: shr r9, cl
    r9 = t6;

    // 0x140a0b476: mov rbx, r8
    rbx = v3155;

    // 0x140a0b479: xor rbx, r11
    rbx = t7;

    // 0x140a0b47c: imul rbx, r11
    rbx = t8;

    // 0x140a0b480: mov rcx, rbx
    rcx = v3480;

    // 0x140a0b483: shr rcx, 0x3c
    rcx = t9;

    // 0x140a0b487: mov r15, rbx
    r15 = v3480;

    // 0x140a0b48a: shr r15, 0x20
    r15 = t10;

    // 0x140a0b48e: shr r15, cl
    r15 = t11;

    // 0x140a0b491: xor r9, r10
    r9 = t12;

    // 0x140a0b494: imul r9, rdi
    r9 = t13;

    // 0x140a0b498: xor r15, rbx
    r15 = t14;

    // 0x140a0b49b: imul r15, r11
    r15 = t15;

    // 0x140a0b4a9: mov r11, r8
    r11 = v3155;

    // 0x140a0b4ac: xor r11, r10
    r11 = t16;

    // 0x140a0b4af: imul r11, r10
    r11 = t17;

    // 0x140a0b4b3: mov rcx, r11
    rcx = v3542;

    // 0x140a0b4b6: shr rcx, 0x3c
    rcx = t18;

    // 0x140a0b4ba: mov rdi, r11
    rdi = v3542;

    // 0x140a0b4bd: shr rdi, 0x20
    rdi = t19;

    // 0x140a0b4c1: shr rdi, cl
    rdi = t20;

    // 0x140a0b4c4: xor rdi, r11
    rdi = t21;

    // 0x140a0b4c7: imul rdi, r10
    rdi = t22;

    // 0x140a0b4cb: xor rdi, r9
    rdi = t23;

    // 0x140a0b4d8: mov r11, r8
    r11 = v3155;

    // 0x140a0b4db: xor r11, r10
    r11 = t24;

    // 0x140a0b4de: imul r11, r10
    r11 = t25;

    // 0x140a0b4e2: mov rcx, r11
    rcx = v3600;

    // 0x140a0b4e5: shr rcx, 0x3c
    rcx = t26;

    // 0x140a0b4e9: mov rbx, r11
    rbx = v3600;

    // 0x140a0b4ec: shr rbx, 0x20
    rbx = t27;

    // 0x140a0b4f0: shr rbx, cl
    rbx = t28;

    // 0x140a0b4fd: xor rcx, rdi
    rcx = t29;

    // 0x140a0b500: xor rbx, r11
    rbx = t30;

    // 0x140a0b503: imul rbx, r10
    rbx = t31;

    // 0x140a0b507: xor rbx, r9
    rbx = t32;

    // 0x140a0b514: xor r10, rbx
    r10 = t33;

    // 0x140a0b517: xor r15, r9
    r15 = t34;

    // 0x140a0b52b: add rdi, r15
    rdi = t35;

    // 0x140a0b530: or r10, rcx
    r10 = t36;

    // 0x140a0b533: sete bl
    rbx = t37;

    // 0x140a0b540: xor r8, r10
    r8 = t38;

    // 0x140a0b543: imul r8, r10
    r8 = t39;

    // 0x140a0b547: mov rcx, r8
    rcx = v3718;

    // 0x140a0b54a: shr rcx, 0x3c
    rcx = t40;

    // 0x140a0b54e: mov r11, r8
    r11 = v3718;

    // 0x140a0b551: shr r11, 0x20
    r11 = t41;

    // 0x140a0b555: shr r11, cl
    r11 = t42;

    // 0x140a0b558: xor r11, r8
    r11 = t43;

    // 0x140a0b55b: imul r11, r10
    r11 = t44;

    // 0x140a0b55f: xor r11, r9
    r11 = t45;

    // 0x140a0b574: sete cl
    rcx = t46;

    // 0x140a0b577: and ecx, ebx
    rcx = t47;

    // 0x140a0b579: mov r15, rcx
    r15 = v3780;

    // 0x140a0b58d: mov r10, r14
    r10 = v3170;

    // 0x140a0b597: mov rcx, r10
    rcx = v3811;

    // 0x140a0b59e: mov r8, r10
    r8 = v3811;

    // 0x140a0b5b5: mov rbx, r14
    rbx = v3170;

    // 0x140a0b5bf: mov rcx, rbx
    rcx = v3858;

    // 0x140a0b5c6: mov r10, rbx
    r10 = v3858;

    // 0x140a0b5e8: mov r11, r14
    r11 = v3170;

    // 0x140a0b5f2: mov rcx, r11
    rcx = v3920;

    // 0x140a0b5f9: mov rbx, r11
    rbx = v3920;

    // 0x140a0b627: imul rdi, r15
    rdi = t48;

    // 0x140a0b63f: sub r9, rdi
    r9 = t49;

    // 0x140a0b656: mov r11, r14
    r11 = v3170;

    // 0x140a0b659: mov r15, r14
    r15 = v3170;

    // 0x140a0b66a: mov rcx, r11
    rcx = v4056;

    // 0x140a0b671: mov r14, r11
    r14 = v4056;

    // 0x140a0b69c: mov rbx, r10
    rbx = v4127;

    // 0x140a0b6ad: mov r11, r15
    r11 = v4036;

    // 0x140a0b6b7: mov rcx, r11
    rcx = v4144;

    // 0x140a0b6be: mov r14, r11
    r14 = v4144;

    // 0x140a0b6df: add r9, rdi
    r9 = v3985;

    // 0x140a0b6e2: mov rax, r14
    rax = v4202;

    // 0x140a0b6e5: sub rax, r9
    rax = t50;

    // 0x140a0b6f2: add rdi, rax
    rdi = t51;

    // 0x140a0b71c: mov rbx, rcx
    rbx = v4283;

    // 0x140a0b71f: add rdi, r9
    rdi = v4220;

    // 0x140a0b72c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x140a0b730: mov r9, rdx
    r9 = v4297;

    // 0x140a0b733: xor r9, r8
    r9 = t52;

    // 0x140a0b736: imul r9, r8
    r9 = t53;

    // 0x140a0b73a: mov rcx, r9
    rcx = v4308;

    // 0x140a0b73d: shr rcx, 0x3c
    rcx = t54;

    // 0x140a0b741: mov rax, r9
    rax = v4308;

    // 0x140a0b744: shr rax, 0x20
    rax = t55;

    // 0x140a0b748: shr rax, cl
    rax = t56;

    // 0x140a0b74b: xor rax, r9
    rax = t57;

    // 0x140a0b758: mov r11, rdx
    r11 = v4297;

    // 0x140a0b75b: xor r11, r10
    r11 = t58;

    // 0x140a0b75e: imul r11, r10
    r11 = t59;

    // 0x140a0b762: mov rcx, r11
    rcx = v4355;

    // 0x140a0b765: shr rcx, 0x3c
    rcx = t60;

    // 0x140a0b769: mov r9, r11
    r9 = v4355;

    // 0x140a0b76c: shr r9, 0x20
    r9 = t61;

    // 0x140a0b770: shr r9, cl
    r9 = t62;

    // 0x140a0b773: imul rax, r8
    rax = t63;

    // 0x140a0b777: xor r9, r11
    r9 = t64;

    // 0x140a0b77a: imul r9, r10
    r9 = t65;

    // 0x140a0b77e: xor rax, r9
    rax = t66;

    // 0x140a0b78b: mov r10, rdx
    r10 = v4297;

    // 0x140a0b78e: xor r10, r8
    r10 = t67;

    // 0x140a0b791: imul r10, r8
    r10 = t68;

    // 0x140a0b795: mov rcx, r10
    rcx = v4417;

    // 0x140a0b798: shr rcx, 0x3c
    rcx = t69;

    // 0x140a0b79c: mov r11, r10
    r11 = v4417;

    // 0x140a0b79f: shr r11, 0x20
    r11 = t70;

    // 0x140a0b7a3: shr r11, cl
    r11 = t71;

    // 0x140a0b7b0: xor rcx, rax
    rcx = t72;

    // 0x140a0b7b3: mov rsi, rcx
    rsi = v4448;

    // 0x140a0b7bd: xor r11, r10
    r11 = t73;

    // 0x140a0b7c0: imul r11, r8
    r11 = t74;

    // 0x140a0b7c4: xor r11, r9
    r11 = t75;

    // 0x140a0b7d1: xor rax, r11
    rax = t76;

    // 0x140a0b7d4: mov r11, rax
    r11 = v4488;

    // 0x140a0b7e8: mov r8, rdx
    r8 = v4297;

    // 0x140a0b7eb: xor r8, rax
    r8 = t77;

    // 0x140a0b7ee: imul r8, rax
    r8 = t78;

    // 0x140a0b7f2: mov rcx, r8
    rcx = v4519;

    // 0x140a0b7f5: shr rcx, 0x3c
    rcx = t79;

    // 0x140a0b7f9: mov r10, r8
    r10 = v4519;

    // 0x140a0b7fc: shr r10, 0x20
    r10 = t80;

    // 0x140a0b800: shr r10, cl
    r10 = t81;

    // 0x140a0b803: xor r10, r8
    r10 = t82;

    // 0x140a0b806: imul r10, rax
    r10 = t83;

    // 0x140a0b80a: xor r10, r9
    r10 = t84;

    // 0x140a0b817: xor r14, r10
    r14 = t85;

    // 0x140a0b829: mov rax, rbx
    rax = v4285;

    // 0x140a0b838: sub r8, rdi
    r8 = t86;

    // 0x140a0b846: mov rcx, r11
    rcx = v4495;

    // 0x140a0b849: or rcx, rsi
    rcx = t87;

    // 0x140a0b84e: or rcx, r14
    rcx = t88;

    // 0x140a0b851: sete bl
    rbx = t89;

    // 0x140a0b85e: xor rdx, r10
    rdx = t90;

    // 0x140a0b861: imul rdx, r10
    rdx = t91;

    // 0x140a0b865: mov rcx, rdx
    rcx = v4671;

    // 0x140a0b868: shr rcx, 0x3c
    rcx = t92;

    // 0x140a0b86c: mov r11, rdx
    r11 = v4671;

    // 0x140a0b86f: shr r11, 0x20
    r11 = t93;

    // 0x140a0b873: shr r11, cl
    r11 = t94;

    // 0x140a0b878: mov r12, rax
    r12 = v4700;

    // 0x140a0b882: xor r11, rdx
    r11 = t95;

    // 0x140a0b885: imul r11, r10
    r11 = t96;

    // 0x140a0b889: xor r11, r9
    r11 = t97;

    // 0x140a0b893: mov rcx, r11
    rcx = v4731;

    // 0x140a0b896: sub rcx, rdi
    rcx = t98;

    // 0x140a0b899: sub rcx, r8
    rcx = v4751;

    // 0x140a0b8a6: add rdx, rcx
    rdx = t99;

    // 0x140a0b8b7: imul r9, qword ptr [rbp - 0x20]
    r9 = t100;

    // 0x140a0b8c6: mov r15, r9
    r15 = v4781;

    // 0x140a0b8c9: xor r15, rbx
    r15 = t101;

    // 0x140a0b8cc: imul r15, rbx
    r15 = t102;

    // 0x140a0b8d0: mov rcx, r15
    rcx = v4796;

    // 0x140a0b8d3: shr rcx, 0x3c
    rcx = t103;

    // 0x140a0b8d7: mov r11, r15
    r11 = v4796;

    // 0x140a0b8da: shr r11, 0x20
    r11 = t104;

    // 0x140a0b8de: shr r11, cl
    r11 = t105;

    // 0x140a0b8eb: mov r10, r9
    r10 = v4781;

    // 0x140a0b8ee: xor r10, r13
    r10 = t106;

    // 0x140a0b8f1: imul r10, r13
    r10 = t107;

    // 0x140a0b8f5: mov rcx, r10
    rcx = v4836;

    // 0x140a0b8f8: shr rcx, 0x3c
    rcx = t108;

    // 0x140a0b8fc: mov rax, r10
    rax = v4836;

    // 0x140a0b8ff: shr rax, 0x20
    rax = t109;

    // 0x140a0b903: shr rax, cl
    rax = t110;

    // 0x140a0b906: xor r11, r15
    r11 = t111;

    // 0x140a0b909: imul r11, rbx
    r11 = t112;

    // 0x140a0b90d: xor rax, r10
    rax = t113;

    // 0x140a0b910: imul rax, r13
    rax = t114;

    // 0x140a0b914: xor r11, rax
    r11 = t115;

    // 0x140a0b921: xor rbx, r11
    rbx = t116;

    // 0x140a0b92e: mov r11, r9
    r11 = v4781;

    // 0x140a0b931: xor r11, r10
    r11 = t117;

    // 0x140a0b934: imul r11, r10
    r11 = t118;

    // 0x140a0b938: mov rcx, r11
    rcx = v4914;

    // 0x140a0b93b: shr rcx, 0x3c
    rcx = t119;

    // 0x140a0b93f: mov r15, r11
    r15 = v4914;

    // 0x140a0b942: shr r15, 0x20
    r15 = t120;

    // 0x140a0b946: shr r15, cl
    r15 = t121;

    // 0x140a0b949: xor r15, r11
    r15 = t122;

    // 0x140a0b94c: imul r15, r10
    r15 = t123;

    // 0x140a0b950: xor r15, rax
    r15 = t124;

    // 0x140a0b95d: xor rcx, r15
    rcx = t125;

    // 0x140a0b964: mov r12, qword ptr [rbp - 0x30]
    r12 = v2824;

    // 0x140a0b96b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2857;

    // 0x140a0b976: add r11, rdi
    r11 = v4287;

    // 0x140a0b983: sub r15, r11
    r15 = t126;

    // 0x140a0b992: or rcx, rbx
    rcx = t127;

    // 0x140a0b995: sete bl
    rbx = t128;

    // 0x140a0b998: and bl, sil
    rbx = t129;

    // 0x140a0b9a5: mov r10, r9
    r10 = v4781;

    // 0x140a0b9a8: xor r10, rsi
    r10 = t130;

    // 0x140a0b9ab: imul r10, rsi
    r10 = t131;

    // 0x140a0b9af: mov rcx, r10
    rcx = v5051;

    // 0x140a0b9b2: shr rcx, 0x3c
    rcx = t132;

    // 0x140a0b9b6: mov r13, r10
    r13 = v5051;

    // 0x140a0b9b9: shr r13, 0x20
    r13 = t133;

    // 0x140a0b9bd: shr r13, cl
    r13 = t134;

    // 0x140a0b9c0: xor r13, r10
    r13 = t135;

    // 0x140a0b9c3: imul r13, rsi
    r13 = t136;

    // 0x140a0b9c7: xor r13, rax
    r13 = t137;

    // 0x140a0b9dc: sete sil
    rsi = t138;

    // 0x140a0b9e5: mov rbx, rsi
    rbx = v5114;

    // 0x140a0b9f2: xor r9, rsi
    r9 = t139;

    // 0x140a0b9f5: imul r9, rsi
    r9 = t140;

    // 0x140a0b9f9: mov rcx, r9
    rcx = v5132;

    // 0x140a0b9fc: shr rcx, 0x3c
    rcx = t141;

    // 0x140a0ba00: mov r10, r9
    r10 = v5132;

    // 0x140a0ba03: shr r10, 0x20
    r10 = t142;

    // 0x140a0ba07: shr r10, cl
    r10 = t143;

    // 0x140a0ba0a: xor r10, r9
    r10 = t144;

    // 0x140a0ba0d: imul r10, rsi
    r10 = t145;

    // 0x140a0ba11: xor r10, rax
    r10 = t146;

    // 0x140a0ba14: sub r10, rdi
    r10 = t147;

    // 0x140a0ba17: sub r10, r8
    r10 = v5179;

    // 0x140a0ba1a: sub r10, rdx
    r10 = v5187;

    // 0x140a0ba1d: sub r10, r15
    r10 = v5195;

    // 0x140a0ba2a: add rax, r10
    rax = t148;

    // 0x140a0ba2d: add r11, qword ptr [rbp - 0xa8]
    r11 = t149;

    // 0x140a0ba34: add r11, r15
    r11 = v5221;

    // 0x140a0ba41: add rcx, r11
    rcx = t150;

    // 0x140a0ba48: add rcx, rax
    rcx = v5239;

    // 0x140a0ba5c: mov rdi, r12
    rdi = v4974;

    // 0x140a0ba6f: xor rcx, qword ptr [rbp - 0x20]
    rcx = t151;

    // 0x140a0ba73: mov rax, rcx
    rax = v5291;

    // 0x140a0ba76: mov r8, rcx
    r8 = v5291;

    // 0x140a0ba79: neg rax
    rax = t152;

    // 0x140a0ba7c: mov rcx, rax
    rcx = v5302;

    // 0x140a0ba90: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3051;

    // 0x140a0ba94: imul rsi, rdx
    rsi = t153;

    // 0x140a0ba98: sub rdx, r8
    rdx = t154;

    // 0x140a0ba9b: mov r10, r8
    r10 = v5300;

    // 0x140a0baa5: mov rax, qword ptr [rbp - 0x48]
    rax = v4173;

    // 0x140a0baa9: or rax, qword ptr [rbp - 0x50]
    rax = v3991;

    // 0x140a0bab1: mov r9, rax
    r9 = v5354;

    // 0x140a0bab8: mov rax, rcx
    rax = v5310;

    // 0x140a0babb: sub rax, r9
    rax = v5378;

    // 0x140a0bac6: mov r8, qword ptr [rbp - 0x68]
    r8 = v3185;

    // 0x140a0baca: mov rdi, r8
    rdi = v5405;

    // 0x140a0bad0: add rsi, rax
    rsi = t155;

    // 0x140a0bad3: add rdi, rax
    rdi = v5380;

    // 0x140a0bad6: mov rax, qword ptr [rbp - 0x38]
    rax = v4620;

    // 0x140a0bada: or rax, qword ptr [rbp - 0xa0]
    rax = v4700;

    // 0x140a0bae5: mov rcx, rax
    rcx = v5434;

    // 0x140a0baec: sub rdx, r9
    rdx = v5331;

    // 0x140a0baef: sub rdx, rsi
    rdx = v5458;

    // 0x140a0baf2: sub rdi, rsi
    rdi = v5424;

    // 0x140a0baf5: add r9, r10
    r9 = v5339;

    // 0x140a0baf8: add r9, rsi
    r9 = v5482;

    // 0x140a0bafb: mov r10, qword ptr [rbp - 0x10]
    r10 = v5007;

    // 0x140a0bb03: sub rdx, rdi
    rdx = v5466;

    // 0x140a0bb06: add r9, rdi
    r9 = v5490;

    // 0x140a0bb0d: add r9, rdx
    r9 = v5512;

    // 0x140a0bb17: mov rax, rcx
    rax = v5445;

    // 0x140a0bb1a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3064;

    // 0x140a0bb30: add rcx, rdx
    rcx = v5545;

    // 0x140a0bb33: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3213;

    // 0x140a0bb37: sub rsi, rdx
    rsi = t156;

    // 0x140a0bb48: add rsi, rdx
    rsi = v5567;

    // 0x140a0bb4f: add rcx, rsi
    rcx = v5557;

    // 0x140a0bb52: sub rdx, rsi
    rdx = v5577;

    // 0x140a0bb59: add rdx, rcx
    rdx = v5593;

    // 0x140a0bb60: or r14, qword ptr [rbp - 0xb8]
    r14 = t157;

    // 0x140a0bb67: mov rcx, rbx
    rcx = v5121;

    // 0x140a0bb6e: or rcx, r10
    rcx = v5498;

    // 0x140a0bb71: mov rsi, rcx
    rsi = v5652;

    // 0x140a0bb78: mov r9b, byte ptr [rbp - 1]
    r9 = t158;

    // 0x140a0bb7c: mov eax, r9d
    rax = t159;

    // 0x140a0bb7f: mov dl, byte ptr [rbp - 0x58]
    rdx = t160;

    // 0x140a0bb82: or al, dl
    rax = t161;

    // 0x140a0bb84: or r14, qword ptr [rbp - 0xc0]
    r14 = t162;

    // 0x140a0bb8b: setne cl
    rcx = t163;

    // 0x140a0bb8e: or cl, dl
    rcx = t164;

    // 0x140a0bb90: and cl, al
    rcx = t165;

    // 0x140a0bb92: movzx eax, cl
    rax = t166;

    // 0x140a0bb95: or rax, rsi
    rax = v5711;

    // 0x140a0bba2: imul rcx, rax
    rcx = t167;

    // 0x140a0bbb0: add rax, rcx
    rax = t168;

    // 0x140a0bbb3: imul rax, qword ptr [rbp - 0x80]
    rax = t169;

    // 0x140a0bbbc: mov rcx, r8
    rcx = v5405;

    // 0x140a0bbd6: and rsi, rdi
    rsi = v5771;

    // 0x140a0bbe3: mov rcx, r8
    rcx = v5405;

    // 0x140a0bbf5: or rax, rcx
    rax = v5807;

    // 0x140a0bbf8: mov edx, r9d
    rdx = t170;

    // 0x140a0bbfb: or dl, byte ptr [rbp - 0x28]
    rdx = t171;

    // 0x140a0bbfe: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3090;

    // 0x140a0bc05: sub rcx, rax
    rcx = v5862;

    // 0x140a0bc0e: or rdx, rbx
    rdx = v5874;

    // 0x140a0bc11: imul rdx, rcx
    rdx = v5864;

    // 0x140a0bc15: add rdx, rax
    rdx = v5888;

    // 0x140a0bc1f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3103;

    // 0x140a0bc23: mov rax, rcx
    rax = v5911;

    // 0x140a0bc53: add rcx, rdx
    rcx = v5924;

    // 0x140a0bc58: mov r10, qword ptr [rbp - 0x90]
    r10 = v3077;

    // 0x140a0bc6e: mov rax, r10
    rax = v5953;

    // 0x140a0bc75: mov r12, rcx
    r12 = v5943;

    // 0x140a0bc94: mov rsi, r10
    rsi = v5953;

    // 0x140a0bc9b: mov rdi, rcx
    rdi = v5943;

    // 0x140a0bcd6: mov rdx, r15
    rdx = v6139;

    // 0x140a0bce0: mov rdx, rcx
    rdx = v5943;

    // 0x140a0bd05: mov r10, r8
    r10 = v6079;

    // 0x140a0bd2d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6126;

    // 0x140a0bd49: mov rax, r8
    rax = v6353;

    // 0x140a0bd5a: mov r12, r11
    r12 = v6156;

    // 0x140a0bd60: or r12, rax
    r12 = v6374;

    // 0x140a0bd6d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3103;

    // 0x140a0bd7d: mov r10, qword ptr [rbp - 0x38]
    r10 = v5434;

    // 0x140a0bd81: mov rcx, r10
    rcx = v6408;

    // 0x140a0bd84: or rcx, qword ptr [rbp - 0x10]
    rcx = v5007;

    // 0x140a0bd88: or rcx, qword ptr [rbp - 0x48]
    rcx = v4173;

    // 0x140a0bd8c: or rcx, qword ptr [rbp - 0x18]
    rcx = v5121;

    // 0x140a0bd93: sub rdx, rax
    rdx = v6433;

    // 0x140a0bd9a: add rax, r12
    rax = v6381;

    // 0x140a0bda4: add rdx, rax
    rdx = v6453;

    // 0x140a0bdb5: mov rax, qword ptr [rbp - 0x30]
    rax = v2824;

    // 0x140a0bdcb: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3116;

    // 0x140a0bdd2: mov rcx, rbx
    rcx = v6518;

    // 0x140a0bdd5: and rcx, 0xffffffffffffff00
    rcx = t172;

    // 0x140a0bddf: or rax, rcx
    rax = t173;

    // 0x140a0bdec: imul rcx, rax
    rcx = t174;

    // 0x140a0bdf0: sub rcx, rbx
    rcx = t175;

    // 0x140a0be01: imul rsi, rbx
    rsi = t176;

    // 0x140a0be05: lea rax, [rcx + rbx]
    rax = v6518;

    // 0x140a0be09: sub rsi, rcx
    rsi = v6558;

    // 0x140a0be0c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5652;

    // 0x140a0be14: add rsi, rax
    rsi = v6562;

    // 0x140a0be17: mov rax, qword ptr [rbp - 0x20]
    rax = v3129;

    // 0x140a0be25: imul rcx, rax
    rcx = t177;

    // 0x140a0be2d: add rcx, rax
    rcx = v6586;

    // 0x140a0be3e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3142;

    // 0x140a0be45: imul rax, rcx
    rax = t178;

    // 0x140a0be49: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5300;

    // 0x140a0be50: sub rax, r11
    rax = t179;

    // 0x140a0be58: add r11, rax
    r11 = v6625;

    // 0x140a0be5b: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5302;

    // 0x140a0be62: sub rbx, rax
    rbx = v6647;

    // 0x140a0be65: add rcx, rbx
    rcx = t180;

    // 0x140a0be68: add rbx, qword ptr [rbp - 0x110]
    rbx = v6649;

    // 0x140a0be6f: mov rax, qword ptr [rbp - 0x48]
    rax = v4173;

    // 0x140a0be73: or rax, r10
    rax = v6408;

    // 0x140a0be7a: add r11, rax
    r11 = v6639;

    // 0x140a0be7d: sub rbx, rax
    rbx = v6665;

    // 0x140a0be80: sub rcx, rax
    rcx = v6657;

    // 0x140a0be88: add r11, rbx
    r11 = v6686;

    // 0x140a0be8b: sub rcx, rbx
    rcx = v6702;

    // 0x140a0be93: add rcx, r11
    rcx = v6714;

    // 0x140a0bebe: mov r13, qword ptr [rbp - 0x100]
    r13 = v2822;

    // 0x140a0bed5: mov rcx, r10
    rcx = v6794;

    // 0x140a0bf36: or r9, r10
    r9 = v6998;

    // 0x140a0bf43: mov rdi, r9
    rdi = v7012;

    // 0x140a0bf4d: mov rcx, rdi
    rcx = v7030;

    // 0x140a0bf54: mov rax, rdi
    rax = v7030;

    // 0x140a0bf68: mov r8, qword ptr [rbp - 0x128]
    r8 = v3333;

    // 0x140a0bf6f: mov r10, qword ptr [rbp - 0x120]
    r10 = v3410;

    // 0x140a0bf8b: mov rdi, r9
    rdi = v7012;

    // 0x140a0bf95: mov rcx, rdi
    rcx = v7098;

    // 0x140a0bf9c: mov r8, rdi
    r8 = v7098;

    // 0x140a0bfc7: mov r8, r9
    r8 = v7012;

    // 0x140a0bfd1: mov rcx, r8
    rcx = v7165;

    // 0x140a0bfd8: mov r10, r8
    r10 = v7165;

    // 0x140a0c012: mov rcx, r9
    rcx = v7246;

    // 0x140a0c019: mov r8, r9
    r8 = v7246;

    // 0x140a0c03c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5251;

    // 0x140a0c043: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2805;

    // 0x140a0c04e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5524;

    // 0x140a0c05a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5613;

    // 0x140a0c063: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5736;

    // 0x140a0c06f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5892;

    // 0x140a0c07e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6472;

    // 0x140a0c092: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6598;

    // 0x140a0c09e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6734;

    // 0x140a0c0b7: add rax, qword ptr [rbp - 0x90]
    rax = v6381;

    // 0x140a0c0c8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3157;

    // 0x140a0c0cf: imul rcx, rdx
    rcx = t181;

    // 0x140a0c0d3: sub rdx, rax
    rdx = t182;

    // 0x140a0c0d6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5354;

    // 0x140a0c0de: sub rcx, rax
    rcx = t183;

    // 0x140a0c0e1: sub rcx, rdi
    rcx = v7470;

    // 0x140a0c0e4: mov r14, qword ptr [rbp - 0x38]
    r14 = v5434;

    // 0x140a0c0ec: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3198;

    // 0x140a0c0f6: sub rsi, rdi
    rsi = v7494;

    // 0x140a0c0f9: sub rsi, rcx
    rsi = v7502;

    // 0x140a0c0fc: add rcx, rdi
    rcx = v7466;

    // 0x140a0c0ff: sub rdx, rcx
    rdx = v7456;

    // 0x140a0c102: add rcx, rax
    rcx = v7440;

    // 0x140a0c105: mov r9, qword ptr [rbp - 0x10]
    r9 = v5007;

    // 0x140a0c10d: sub rdx, rsi
    rdx = v7526;

    // 0x140a0c110: add rcx, rsi
    rcx = v7534;

    // 0x140a0c113: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5121;

    // 0x140a0c11b: add rcx, rdx
    rcx = v7556;

    // 0x140a0c130: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3665;

    // 0x140a0c137: sub rax, rdx
    rax = t184;

    // 0x140a0c13a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3991;

    // 0x140a0c142: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3038;

    // 0x140a0c149: add rdx, rsi
    rdx = t185;

    // 0x140a0c14c: add rdx, rax
    rdx = v7609;

    // 0x140a0c14f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3170;

    // 0x140a0c156: sub rcx, rdx
    rcx = t186;

    // 0x140a0c163: add rax, rcx
    rax = t187;

    // 0x140a0c166: mov r8, qword ptr [rbp - 0x48]
    r8 = v4173;

    // 0x140a0c16e: add rax, rdx
    rax = v7617;

    // 0x140a0c17b: sub rcx, rax
    rcx = t188;

    // 0x140a0c188: add rdx, rax
    rdx = t189;

    // 0x140a0c18f: add rdx, rcx
    rdx = v7671;

    // 0x140a0c19a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4202;

    // 0x140a0c1b4: mov rdx, rcx
    rdx = v7712;

    // 0x140a0c1c8: add rcx, rax
    rcx = v7734;

    // 0x140a0c1dd: add rax, qword ptr [rbp - 0xe8]
    rax = t190;

    // 0x140a0c1f9: add rcx, rax
    rcx = v7781;

    // 0x140a0c20e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3780;

    // 0x140a0c215: imul rax, rcx
    rax = t191;

    // 0x140a0c223: imul rdx, rcx
    rdx = t192;

    // 0x140a0c231: add rcx, rdx
    rcx = t193;

    // 0x140a0c238: sub rdx, rcx
    rdx = v7818;

    // 0x140a0c245: add rsi, rdx
    rsi = t194;

    // 0x140a0c24c: sub rdx, rsi
    rdx = v7836;

    // 0x140a0c259: add rdi, rdx
    rdi = t195;

    // 0x140a0c260: sub rdx, rdi
    rdx = v7858;

    // 0x140a0c26d: add r8, rdx
    r8 = t196;

    // 0x140a0c274: sub rdx, r8
    rdx = v7880;

    // 0x140a0c281: add r9, rdx
    r9 = t197;

    // 0x140a0c288: add rax, r13
    rax = t198;

    // 0x140a0c28b: add rax, rcx
    rax = v7924;

    // 0x140a0c28e: add rax, rsi
    rax = v7932;

    // 0x140a0c291: add rax, rdi
    rax = v7940;

    // 0x140a0c294: add rax, r8
    rax = v7948;

    // 0x140a0c297: add rax, r9
    rax = v7956;

    // 0x140a0c2a4: add rcx, rax
    rcx = t199;

    // 0x140a0c2a7: add rcx, r11
    rcx = t200;

    // 0x140a0c2b1: pop rbp
    rbp = v2057;

    // 0x1404323d5: mov rsp, r12
    rsp = v7312;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7325;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7338;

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
    r9 = v7364;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7377;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6578;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7401;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7414;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7570;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cc112: mov rsi, rdx
    rsi = v8072;

    // 0x1400cc115: mov rdi, rcx
    rdi = v8016;

    // 0x1400cc122: mov r14, rcx
    r14 = v8016;

    // 0x1400cc125: imul r14, rax
    r14 = t201;

    // 0x1400cc129: mov rdx, r14
    rdx = v8158;

    // 0x1400cc12c: shr rdx, 0x20
    rdx = t202;

    // 0x1400cc130: mov rcx, r14
    rcx = v8158;

    // 0x1400cc133: shr rcx, 0x3c
    rcx = t203;

    // 0x1400cc137: shr rdx, cl
    rdx = t204;

    // 0x1400cc143: xor r14, rdx
    r14 = t205;

    // 0x1400cc146: imul r14, rax
    r14 = t206;

    // 0x1400cc14a: xor r14, rdi
    r14 = t207;

    // 0x1400cc157: imul rax, r14
    rax = t208;

    // 0x1400cc165: xor rcx, rdi
    rcx = t209;

    // 0x1400cc168: xor rcx, rax
    rcx = t210;

    // 0x1400cc175: imul rax, r14
    rax = t211;

    // 0x1400cc180: sub rdx, rax
    rdx = t212;

    // 0x1400cc183: call rdx
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x1403929eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f83b41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f83b4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f83b64: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a0b204: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a0b217: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140a0b23b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d51bdf6088e3cbf;

    // 0x140a0b24e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d51bdf6088e3cc0;

    // 0x140a0b268: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2822;

    // 0x140a0b2f4: cmp r13, r8
    *(bytes<0>*)<sym> = 0xd8060163afd31cba;

    // 0x140a0b2fa: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140a0b304: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x55;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0xe6;
    *(uint8_t*)0x7fff001fed8c = 0x6f;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0x91;
    *(uint64_t*)0x7fff001fed88 = v3038;

    // 0x140a0b30f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t304;
    *(uint8_t*)0x7fff001fedd6 = t305;
    *(uint8_t*)0x7fff001fedd5 = t306;
    *(uint8_t*)0x7fff001fedd4 = t307;
    *(uint8_t*)0x7fff001fedd3 = t308;
    *(uint8_t*)0x7fff001fedd2 = t309;
    *(uint8_t*)0x7fff001fedd1 = t310;
    *(uint64_t*)0x7fff001fedd0 = v3051;

    // 0x140a0b317: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v3064;

    // 0x140a0b31f: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3077;

    // 0x140a0b32d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t318;
    *(uint8_t*)0x7fff001fedae = t319;
    *(uint8_t*)0x7fff001fedad = t320;
    *(uint8_t*)0x7fff001fedac = t321;
    *(uint8_t*)0x7fff001fedab = t322;
    *(uint8_t*)0x7fff001fedaa = t323;
    *(uint8_t*)0x7fff001feda9 = t324;
    *(uint64_t*)0x7fff001feda8 = v3090;

    // 0x140a0b33b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3103;

    // 0x140a0b346: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t325;
    *(uint8_t*)0x7fff001fed2e = t326;
    *(uint8_t*)0x7fff001fed2d = t327;
    *(uint8_t*)0x7fff001fed2c = t328;
    *(uint8_t*)0x7fff001fed2b = t329;
    *(uint8_t*)0x7fff001fed2a = t330;
    *(uint8_t*)0x7fff001fed29 = t331;
    *(uint64_t*)0x7fff001fed28 = v3116;

    // 0x140a0b354: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t332;
    *(uint8_t*)0x7fff001fee16 = t333;
    *(uint8_t*)0x7fff001fee15 = t334;
    *(uint8_t*)0x7fff001fee14 = t335;
    *(uint8_t*)0x7fff001fee13 = t336;
    *(uint8_t*)0x7fff001fee12 = t337;
    *(uint8_t*)0x7fff001fee11 = t338;
    *(uint64_t*)0x7fff001fee10 = v3129;

    // 0x140a0b35f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v3142;

    // 0x140a0b374: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t346;
    *(uint8_t*)0x7fff001fecfe = t347;
    *(uint8_t*)0x7fff001fecfd = t348;
    *(uint8_t*)0x7fff001fecfc = t349;
    *(uint8_t*)0x7fff001fecfb = t350;
    *(uint8_t*)0x7fff001fecfa = t351;
    *(uint8_t*)0x7fff001fecf9 = t352;
    *(uint64_t*)0x7fff001fecf8 = v3157;

    // 0x140a0b386: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3172;

    // 0x140a0b391: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3185;

    // 0x140a0b399: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3198;

    // 0x140a0b3a8: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3213;

    // 0x140a0b3ac: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x140a0b3ed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x140a0b3f8: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0x9d;
    *(uint8_t*)0x7fff001fed0d = 0xd9;
    *(uint8_t*)0x7fff001fed0c = 0x3b;
    *(uint8_t*)0x7fff001fed0b = 0x71;
    *(uint8_t*)0x7fff001fed0a = 0xb6;
    *(uint8_t*)0x7fff001fed09 = 0x10;
    *(uint64_t*)0x7fff001fed08 = v3333;

    // 0x140a0b440: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0xc1;
    *(uint64_t*)0x7fff001fed10 = v3410;

    // 0x140a0b51a: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v3665;

    // 0x140a0b56c: cmp r11, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x140a0b577: and ecx, ebx
    *(bytes<0>*)<sym> = t361;

    // 0x140a0b57c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t362;
    *(uint8_t*)0x7fff001fed1e = t363;
    *(uint8_t*)0x7fff001fed1d = t364;
    *(uint8_t*)0x7fff001fed1c = t365;
    *(uint8_t*)0x7fff001fed1b = t366;
    *(uint8_t*)0x7fff001fed1a = t367;
    *(uint8_t*)0x7fff001fed19 = t368;
    *(uint64_t*)0x7fff001fed18 = v3780;

    // 0x140a0b631: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3991;

    // 0x140a0b65c: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x65;
    *(uint8_t*)0x7fff001fed45 = 0x66;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0xe5;
    *(uint8_t*)0x7fff001fed42 = 0xda;
    *(uint8_t*)0x7fff001fed41 = 0x68;
    *(uint64_t*)0x7fff001fed40 = v3170;

    // 0x140a0b695: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaa3ab57241160da2;

    // 0x140a0b6ca: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4173;

    // 0x140a0b6d8: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0xe5;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0x26;
    *(uint8_t*)0x7fff001fed3c = 0xdc;
    *(uint8_t*)0x7fff001fed3b = 0xe2;
    *(uint8_t*)0x7fff001fed3a = 0x55;
    *(uint8_t*)0x7fff001fed39 = 0xc6;
    *(uint64_t*)0x7fff001fed38 = v4202;

    // 0x140a0b703: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7c404a760b783f75;

    // 0x140a0b716: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7c404a760b783f76;

    // 0x140a0b7b6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v4448;

    // 0x140a0b7d7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t376;
    *(uint8_t*)0x7fff001fed7e = t377;
    *(uint8_t*)0x7fff001fed7d = t378;
    *(uint8_t*)0x7fff001fed7c = t379;
    *(uint8_t*)0x7fff001fed7b = t380;
    *(uint8_t*)0x7fff001fed7a = t381;
    *(uint8_t*)0x7fff001fed79 = t382;
    *(uint64_t*)0x7fff001fed78 = v4488;

    // 0x140a0b81a: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x140a0b823: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xd8;

    // 0x140a0b83e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4620;

    // 0x140a0b87b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4700;

    // 0x140a0b88c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t383;
    *(uint8_t*)0x7fff001fed4e = t384;
    *(uint8_t*)0x7fff001fed4d = t385;
    *(uint8_t*)0x7fff001fed4c = t386;
    *(uint8_t*)0x7fff001fed4b = t387;
    *(uint8_t*)0x7fff001fed4a = t388;
    *(uint8_t*)0x7fff001fed49 = t389;
    *(uint64_t*)0x7fff001fed48 = v4731;

    // 0x140a0b98a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5007;

    // 0x140a0b9d4: cmp r13, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x140a0ba4b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t391;
    *(uint8_t*)0x7fff001fed5e = t392;
    *(uint8_t*)0x7fff001fed5d = t393;
    *(uint8_t*)0x7fff001fed5c = t394;
    *(uint8_t*)0x7fff001fed5b = t395;
    *(uint8_t*)0x7fff001fed5a = t396;
    *(uint8_t*)0x7fff001fed59 = t397;
    *(uint64_t*)0x7fff001fed58 = v5251;

    // 0x140a0ba7f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t398;
    *(uint8_t*)0x7fff001fed6e = t399;
    *(uint8_t*)0x7fff001fed6d = t400;
    *(uint8_t*)0x7fff001fed6c = t401;
    *(uint8_t*)0x7fff001fed6b = t402;
    *(uint8_t*)0x7fff001fed6a = t403;
    *(uint8_t*)0x7fff001fed69 = t404;
    *(uint64_t*)0x7fff001fed68 = v5302;

    // 0x140a0ba9e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t405;
    *(uint8_t*)0x7fff001fed86 = t406;
    *(uint8_t*)0x7fff001fed85 = t407;
    *(uint8_t*)0x7fff001fed84 = t408;
    *(uint8_t*)0x7fff001fed83 = t409;
    *(uint8_t*)0x7fff001fed82 = t410;
    *(uint8_t*)0x7fff001fed81 = t411;
    *(uint64_t*)0x7fff001fed80 = v5300;

    // 0x140a0baad: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5354;

    // 0x140a0bae8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5434;

    // 0x140a0bb10: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t412;
    *(uint8_t*)0x7fff001fed66 = t413;
    *(uint8_t*)0x7fff001fed65 = t414;
    *(uint8_t*)0x7fff001fed64 = t415;
    *(uint8_t*)0x7fff001fed63 = t416;
    *(uint8_t*)0x7fff001fed62 = t417;
    *(uint8_t*)0x7fff001fed61 = t418;
    *(uint64_t*)0x7fff001fed60 = v5524;

    // 0x140a0bb5c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v5613;

    // 0x140a0bb6a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5121;

    // 0x140a0bb74: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5652;

    // 0x140a0bb7c: mov eax, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x140a0bb92: movzx eax, cl
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x140a0bbb8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t429;
    *(uint8_t*)0x7fff001fedb6 = t430;
    *(uint8_t*)0x7fff001fedb5 = t431;
    *(uint8_t*)0x7fff001fedb4 = t432;
    *(uint8_t*)0x7fff001fedb3 = t433;
    *(uint8_t*)0x7fff001fedb2 = t434;
    *(uint8_t*)0x7fff001fedb1 = t435;
    *(uint64_t*)0x7fff001fedb0 = v5736;

    // 0x140a0bbdb: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0bbe9: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5773;

    // 0x140a0bbf8: mov edx, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x140a0bc18: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v5892;

    // 0x140a0bca9: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x140a0bcc3: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6000;

    // 0x140a0bcc9: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0bccf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6126;

    // 0x140a0bcff: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xffa00000;

    // 0x140a0bd08: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6079;

    // 0x140a0bd12: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x140a0bd27: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0bd39: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0bd9d: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v6381;

    // 0x140a0bda7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v6472;

    // 0x140a0be30: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v6598;

    // 0x140a0be96: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t450;
    *(uint8_t*)0x7fff001fed9e = t451;
    *(uint8_t*)0x7fff001fed9d = t452;
    *(uint8_t*)0x7fff001fed9c = t453;
    *(uint8_t*)0x7fff001fed9b = t454;
    *(uint8_t*)0x7fff001fed9a = t455;
    *(uint8_t*)0x7fff001fed99 = t456;
    *(uint64_t*)0x7fff001fed98 = v6734;

    // 0x140a0bead: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0x9f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v6763;

    // 0x140a0bee3: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x140a0bf06: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xa00000;

    // 0x140a0bf11: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x600000;

    // 0x140a0bf76: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xc1;
    *(uint64_t*)0x7fff001ff008 = v7063;

    // 0x140a0c039: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x21718f3309edd798;

    // 0x140a0c04a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v7310;

    // 0x140a0c055: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v7325;

    // 0x140a0c05e: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v7338;

    // 0x140a0c067: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t478;
    *(uint8_t*)0x7fff001feeee = t479;
    *(uint8_t*)0x7fff001feeed = t480;
    *(uint8_t*)0x7fff001feeec = t481;
    *(uint8_t*)0x7fff001feeeb = t482;
    *(uint8_t*)0x7fff001feeea = t483;
    *(uint8_t*)0x7fff001feee9 = t484;
    *(uint64_t*)0x7fff001feee8 = v7351;

    // 0x140a0c076: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v7364;

    // 0x140a0c082: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v7377;

    // 0x140a0c08a: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v6578;

    // 0x140a0c096: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
    *(uint64_t*)0x7fff001fef40 = v7401;

    // 0x140a0c0a5: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v7414;

    // 0x140a0c11e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7570;

    // 0x140a0c192: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t513;
    *(uint8_t*)0x7fff001fefde = t514;
    *(uint8_t*)0x7fff001fefdd = t515;
    *(uint8_t*)0x7fff001fefdc = t516;
    *(uint8_t*)0x7fff001fefdb = t517;
    *(uint8_t*)0x7fff001fefda = t518;
    *(uint8_t*)0x7fff001fefd9 = t519;
    *(uint64_t*)0x7fff001fefd8 = v7683;

    // 0x140a0c1cb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7746;

    // 0x140a0c1fc: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7789;

    // 0x1404323d8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x1404323dd;

    // 0x1404323e5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x1404323e9;

    // 0x1400cc109: push r14
    *(uint8_t*)0x7fff001feff7 = t520;
    *(uint8_t*)0x7fff001feff6 = t521;
    *(uint8_t*)0x7fff001feff5 = t522;
    *(uint8_t*)0x7fff001feff4 = t523;
    *(uint8_t*)0x7fff001feff3 = t524;
    *(uint8_t*)0x7fff001feff2 = t525;
    *(uint8_t*)0x7fff001feff1 = t526;
    *(uint64_t*)0x7fff001feff0 = v8028;

    // 0x1400cc10b: push rsi
    *(uint8_t*)0x7fff001fefef = t527;
    *(uint8_t*)0x7fff001fefee = t528;
    *(uint8_t*)0x7fff001fefed = t529;
    *(uint8_t*)0x7fff001fefec = t530;
    *(uint8_t*)0x7fff001fefeb = t531;
    *(uint8_t*)0x7fff001fefea = t532;
    *(uint8_t*)0x7fff001fefe9 = t533;
    *(uint64_t*)0x7fff001fefe8 = v8036;

    // 0x1400cc10c: push rdi
    *(uint8_t*)0x7fff001fefe7 = t534;
    *(uint8_t*)0x7fff001fefe6 = t535;
    *(uint8_t*)0x7fff001fefe5 = t536;
    *(uint8_t*)0x7fff001fefe4 = t537;
    *(uint8_t*)0x7fff001fefe3 = t538;
    *(uint8_t*)0x7fff001fefe2 = t539;
    *(uint8_t*)0x7fff001fefe1 = t540;
    *(uint64_t*)0x7fff001fefe0 = v8068;

    // 0x1400cc10d: push rbx
    *(uint8_t*)0x7fff001fefdf = t541;
    *(uint8_t*)0x7fff001fefde = t542;
    *(uint8_t*)0x7fff001fefdd = t543;
    *(uint8_t*)0x7fff001fefdc = t544;
    *(uint8_t*)0x7fff001fefdb = t545;
    *(uint8_t*)0x7fff001fefda = t546;
    *(uint8_t*)0x7fff001fefd9 = t547;
    *(uint64_t*)0x7fff001fefd8 = v8066;

    // 0x1400cc13a: test rsi, rsi
    *(bytes<0>*)<sym> = v8150;

    // 0x1400cc183: call rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0xc1;
    *(uint64_t*)0x7fff001fefa8 = 0x1400cc185;

    // 0x1a9d5ab7b4fe0633: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t548;
    *(uint8_t*)0x846def56cb2228e0 = t548;

    // 0x1a9d5ab7b4fe0635: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t549;
    *(uint8_t*)0x846def56cb2228e0 = t549;

    // 0x1a9d5ab7b4fe0637: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t550;
    *(uint8_t*)0x846def56cb2228e0 = t550;

    // 0x1a9d5ab7b4fe0639: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t551;
    *(uint8_t*)0x846def56cb2228e0 = t551;

    // 0x1a9d5ab7b4fe063b: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t552;
    *(uint8_t*)0x846def56cb2228e0 = t552;

    // 0x1a9d5ab7b4fe063d: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t553;
    *(uint8_t*)0x846def56cb2228e0 = t553;

    // 0x1a9d5ab7b4fe063f: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t554;
    *(uint8_t*)0x846def56cb2228e0 = t554;

    // 0x1a9d5ab7b4fe0641: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t555;
    *(uint8_t*)0x846def56cb2228e0 = t555;

    // 0x1a9d5ab7b4fe0643: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t556;
    *(uint8_t*)0x846def56cb2228e0 = t556;

    // 0x1a9d5ab7b4fe0645: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t557;
    *(uint8_t*)0x846def56cb2228e0 = t557;

    // 0x1a9d5ab7b4fe0647: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t558;
    *(uint8_t*)0x846def56cb2228e0 = t558;

    // 0x1a9d5ab7b4fe0649: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t559;
    *(uint8_t*)0x846def56cb2228e0 = t559;

    // 0x1a9d5ab7b4fe064b: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t560;
    *(uint8_t*)0x846def56cb2228e0 = t560;

    // 0x1a9d5ab7b4fe064d: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t561;
    *(uint8_t*)0x846def56cb2228e0 = t561;

    // 0x1a9d5ab7b4fe064f: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t562;
    *(uint8_t*)0x846def56cb2228e0 = t562;

    // 0x1a9d5ab7b4fe0651: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t563;
    *(uint8_t*)0x846def56cb2228e0 = t563;

    // 0x1a9d5ab7b4fe0653: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t564;
    *(uint8_t*)0x846def56cb2228e0 = t564;

    // 0x1a9d5ab7b4fe0655: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t565;
    *(uint8_t*)0x846def56cb2228e0 = t565;

    // 0x1a9d5ab7b4fe0657: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t566;
    *(uint8_t*)0x846def56cb2228e0 = t566;

    // 0x1a9d5ab7b4fe0659: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t567;
    *(uint8_t*)0x846def56cb2228e0 = t567;

    // 0x1a9d5ab7b4fe065b: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t568;
    *(uint8_t*)0x846def56cb2228e0 = t568;

    // 0x1a9d5ab7b4fe065d: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t569;
    *(uint8_t*)0x846def56cb2228e0 = t569;

    // 0x1a9d5ab7b4fe065f: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t570;
    *(uint8_t*)0x846def56cb2228e0 = t570;

    // 0x1a9d5ab7b4fe0661: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t571;
    *(uint8_t*)0x846def56cb2228e0 = t571;

    // 0x1a9d5ab7b4fe0663: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t572;
    *(uint8_t*)0x846def56cb2228e0 = t572;

    // 0x1a9d5ab7b4fe0665: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t573;
    *(uint8_t*)0x846def56cb2228e0 = t573;

    // 0x1a9d5ab7b4fe0667: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t574;
    *(uint8_t*)0x846def56cb2228e0 = t574;

    // 0x1a9d5ab7b4fe0669: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t575;
    *(uint8_t*)0x846def56cb2228e0 = t575;

    // 0x1a9d5ab7b4fe066b: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t576;
    *(uint8_t*)0x846def56cb2228e0 = t576;

    // 0x1a9d5ab7b4fe066d: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t577;
    *(uint8_t*)0x846def56cb2228e0 = t577;

    // 0x1a9d5ab7b4fe066f: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t578;
    *(uint8_t*)0x846def56cb2228e0 = t578;

    // 0x1a9d5ab7b4fe0671: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t579;
    *(uint8_t*)0x846def56cb2228e0 = t579;

    // 0x1a9d5ab7b4fe0673: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t580;
    *(uint8_t*)0x846def56cb2228e0 = t580;

    // 0x1a9d5ab7b4fe0675: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t581;
    *(uint8_t*)0x846def56cb2228e0 = t581;

    // 0x1a9d5ab7b4fe0677: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t582;
    *(uint8_t*)0x846def56cb2228e0 = t582;

    // 0x1a9d5ab7b4fe0679: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t583;
    *(uint8_t*)0x846def56cb2228e0 = t583;

    // 0x1a9d5ab7b4fe067b: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t584;
    *(uint8_t*)0x846def56cb2228e0 = t584;

    // 0x1a9d5ab7b4fe067d: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t585;
    *(uint8_t*)0x846def56cb2228e0 = t585;

    // 0x1a9d5ab7b4fe067f: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t586;
    *(uint8_t*)0x846def56cb2228e0 = t586;

    // 0x1a9d5ab7b4fe0681: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t587;
    *(uint8_t*)0x846def56cb2228e0 = t587;

    // 0x1a9d5ab7b4fe0683: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t588;
    *(uint8_t*)0x846def56cb2228e0 = t588;

    // 0x1a9d5ab7b4fe0685: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t589;
    *(uint8_t*)0x846def56cb2228e0 = t589;

    // 0x1a9d5ab7b4fe0687: add byte ptr [rax], al
    *(uint8_t*)0x846def56cb2228e0 = t590;
    *(uint8_t*)0x846def56cb2228e0 = t590;
```

# Devirtualized pseudocode — chain driver_1403d6cd1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6cd1` |
| seed | `0xef608e9fa443aa3a` |
| insns_emulated | `3521` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 6084 |
| stmts after lifting | 2401 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ba
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = (v3280 - v2941)
    t3 = (v3282 + v3273)
    t4 = (v3311 + v3303)
    t5 = zext<?>(v3330)
    t6 = (v3371 * v3331)
    t7 = (v3387 - v3373)
    t8 = (v3403 + v3373)
    t9 = (v3463 * v3377)
   t10 = (v3471 + v3446)
   t11 = (v3379 - v3486)
   t12 = (v3494 + v3461)
   t13 = (v3603 * v3377)
   t14 = (v3611 + v3576)
   t15 = (v3634 - v3615)
   t16 = (v3651 - v3615)
   t17 = (v3668 - v3615)
   t18 = (v3615 + v3583)
   t19 = (v3583 - v3486)
   t20 = (v3691 - v3411)
   t21 = (v3699 + v3625)
   t22 = (v3723 + v3715)
   t23 = (v3486 + v3411)
   t24 = (v3815 + v3641)
   t25 = (v3837 + v3829)
   t26 = (v3878 + v3870)
   t27 = (v4016 - v4008)
   t28 = (v4034 + v4026)
   t29 = (v4072 ^ v4068)
   t30 = (v4074 * v4068)
   t31 = (v4085 >> 0x3c)
   t32 = (v4094 >> 0x20)
   t33 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t34 = (v4103 ^ v4081)
   t35 = (v4129 * v4068)
   t36 = (v4142 ^ v4140)
   t37 = (v4144 * v4140)
   t38 = (v4155 >> 0x3c)
   t39 = (v4164 >> 0x20)
   t40 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t41 = (v4173 ^ v4151)
   t42 = (v4180 * v4140)
   t43 = (v4217 * v4213)
   t44 = (v4223 + v4219)
   t45 = (v4187 ^ v4136)
   t46 = (v4287 + v4261)
   t47 = (v4289 + v4280)
   t48 = (v4309 ^ v4307)
   t49 = (v4311 * v4307)
   t50 = (v4322 >> 0x3c)
   t51 = (v4331 >> 0x20)
   t52 = (v4333 >> (zext<64>(extract<7:0>(v4324)) & 0x3f))
   t53 = (v4340 ^ v4318)
   t54 = (v4347 * v4307)
   t55 = (v4354 ^ v4136)
   t56 = (v4365 ^ v4358)
   t57 = (v4376 ^ v4374)
   t58 = (v4378 * v4374)
   t59 = (v4389 >> 0x3c)
   t60 = (v4398 >> 0x20)
   t61 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t62 = (v4407 ^ v4385)
   t63 = (v4414 * v4374)
   t64 = (v4421 ^ v4136)
   t65 = (v4432 ^ v4425)
   t66 = (v4445 * v4215)
   t67 = (v4434 | v4367)
   t68 = concat(extract<63:8>(v4215), ((v4456 == 1) ? 0x1 : 0x0))
   t69 = (v4462 ^ v4460)
   t70 = (v4464 * v4460)
   t71 = (v4475 >> 0x3c)
   t72 = (v4484 >> 0x20)
   t73 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t74 = concat(extract<63:8>(v4215), 0x0)
   t75 = (v4493 ^ v4471)
   t76 = (v4524 * v4460)
   t77 = (v4531 ^ v4136)
   t78 = concat(0x0, ((v4550 == 1) ? 0x1 : 0x0))
   t79 = (v4875 + v4867)
   t80 = (v4885 + v4991)
   t81 = (v5032 + v5024)
   t82 = (v5107 + v5059)
   t83 = (v5463 + v4885)
   t84 = (v5502 + v5494)
   t85 = (v4447 + v2792)
   t86 = (v5552 + v5544)
   t87 = (v5647 * v5649)
   t88 = (v5663 - v5655)
   t89 = (v5639 - v5679)
   t90 = -(v5655)
   t91 = (v5757 - v5655)
   t92 = (v5858 - v5860)
   t93 = (v5870 * v5649)
   t94 = (v5878 - v5860)
   t95 = (v5860 + v5872)
   t96 = (v5880 - v5872)
   t97 = (v5862 - v5872)
   t98 = (v6242 * v5876)
   t99 = (v6252 - v6244)
  t100 = (v6234 - v6244)
  t101 = (v6495 * v6248)
  t102 = concat(extract<63:8>(v6501), (extract<7:0>(v3330) ^ 0x1))
  t103 = zext<?>(v6511)
  t104 = (v6535 * v6248)
  t105 = (v6543 * v6541)
  t106 = (v6545 + v6497)
  t107 = (v6537 * v6493)
  t108 = (v6561 * v6248)
  t109 = (v6248 * v6541)
  t110 = (v6563 + v6557)
  t111 = (v6567 + v6557)
  t112 = (v6701 * v6691)
  t113 = (v6675 + v6703)
  t114 = (v6693 - v6703)
  t115 = (v6691 - v6703)
  t116 = (v6776 - v6767)
  t117 = (v6786 + v6778)
  t118 = (v6828 * v6788)
  t119 = (v6841 + v6835)
  t120 = (v6870 * v6872)
  t121 = (v6528 * v6872)
  t122 = (v6884 * v6882)
  t123 = (v6886 + v6874)
  t124 = (v6878 * v6868)
  t125 = (v6902 * v6872)
  t126 = (v6872 * v6882)
  t127 = (v6904 + v6898)
  t128 = (v6908 + v6898)
  t129 = (v7074 * v5876)
  t130 = (v7088 - v7080)
  t131 = (v7066 - v7124)
  t132 = zext<?>(v7191)
  t133 = zext<?>(v7194)
  t134 = zext<?>(v7202)
  t135 = zext<?>(v7205)
  t136 = zext<?>(v7213)
  t137 = zext<?>(v7222)
  t138 = zext<?>(v7225)
  t139 = zext<?>(v7233)
  t140 = zext<?>(v7242)
  t141 = zext<?>(v7245)
  t142 = zext<?>(v7254)
  t143 = (v7262 >> 0x16)
  t144 = zext<?>(v7271)
  t145 = zext<?>(v7274)
  t146 = (v7282 >> 0x15)
  t147 = zext<?>(v7291)
  t148 = concat(0x0, (((~(v7308) & ~(v7312)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7324)
  t150 = zext<?>(v7335)
  t151 = zext<?>(v7344)
  t152 = (v7345 << 0x16)
  t153 = (v7255 | v7355)
  t154 = zext<?>(v7369)
  t155 = zext<?>(v7377)
  t156 = (v7385 >> 0x2c)
  t157 = (v7189 >> 0x2b)
  t158 = zext<?>(v7401)
  t159 = concat(0x0, (((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7443)
  t161 = zext<?>(v7452)
  t162 = concat(0x0, ((v7473 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7477)
  t164 = zext<?>(v7485)
  t165 = zext<?>(v7493)
  t166 = zext<?>(v7650)
  t167 = zext<?>(v7659)
  t168 = (v7668 & v7362)
  t169 = (v7670 - v7080)
  t170 = zext<?>(v7685)
  t171 = (v7686 << 0x2c)
  t172 = (v7677 + v7694)
  t173 = (v7866 * v7874)
  t174 = (v7874 * v7880)
  t175 = (v7886 + v7882)
  t176 = (v7908 + v7900)
  t177 = (v7930 + v7922)
  t178 = (v7952 + v7944)
  t179 = (v7974 + v7966)
  t180 = (v7998 + v7996)
  t181 = (v8012 + v3411)
  t182 = (v8070 + v8062)
  t183 = (v8072 + v7511)
  t184 = (v8256 * v8254)
  t185 = (v8262 >> 0x20)
  t186 = (v8271 >> 0x3c)
  t187 = (v8264 >> (zext<64>(extract<7:0>(v8273)) & 0x3f))
  t188 = (v8280 ^ v8258)
  t189 = (v8289 * v8254)
  t190 = (v8296 ^ v8250)
  t191 = (v8252 << 0x30)
  t192 = (v8307 | v8146)
  t193 = (v8321 * v8300)
  t194 = -(v8323)
  t195 = (v8339 * v8300)
  t196 = (v8345 ^ v8250)
  t197 = (v8347 ^ v8341)
  t198 = (v8361 * v8300)
  t199 = (v8367 - v8363)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2805)
  t285 = extract<55:48>(v2805)
  t286 = extract<47:40>(v2805)
  t287 = extract<39:32>(v2805)
  t288 = extract<31:24>(v2805)
  t289 = extract<23:16>(v2805)
  t290 = extract<15:8>(v2805)
  t291 = extract<63:56>(v2818)
  t292 = extract<55:48>(v2818)
  t293 = extract<47:40>(v2818)
  t294 = extract<39:32>(v2818)
  t295 = extract<31:24>(v2818)
  t296 = extract<23:16>(v2818)
  t297 = extract<15:8>(v2818)
  t298 = extract<31:0>(v2054)
  t299 = extract<63:56>(v2951)
  t300 = extract<55:48>(v2951)
  t301 = extract<47:40>(v2951)
  t302 = extract<39:32>(v2951)
  t303 = extract<31:24>(v2951)
  t304 = extract<23:16>(v2951)
  t305 = extract<15:8>(v2951)
  t306 = extract<63:56>(v2977)
  t307 = extract<55:48>(v2977)
  t308 = extract<47:40>(v2977)
  t309 = extract<39:32>(v2977)
  t310 = extract<31:24>(v2977)
  t311 = extract<23:16>(v2977)
  t312 = extract<15:8>(v2977)
  t313 = extract<63:56>(v2990)
  t314 = extract<55:48>(v2990)
  t315 = extract<47:40>(v2990)
  t316 = extract<39:32>(v2990)
  t317 = extract<31:24>(v2990)
  t318 = extract<23:16>(v2990)
  t319 = extract<15:8>(v2990)
  t320 = extract<63:56>(v3003)
  t321 = extract<55:48>(v3003)
  t322 = extract<47:40>(v3003)
  t323 = extract<39:32>(v3003)
  t324 = extract<31:24>(v3003)
  t325 = extract<23:16>(v3003)
  t326 = extract<15:8>(v3003)
  t327 = extract<63:56>(v3029)
  t328 = extract<55:48>(v3029)
  t329 = extract<47:40>(v3029)
  t330 = extract<39:32>(v3029)
  t331 = extract<31:24>(v3029)
  t332 = extract<23:16>(v3029)
  t333 = extract<15:8>(v3029)
  t334 = extract<63:56>(v3042)
  t335 = extract<55:48>(v3042)
  t336 = extract<47:40>(v3042)
  t337 = extract<39:32>(v3042)
  t338 = extract<31:24>(v3042)
  t339 = extract<23:16>(v3042)
  t340 = extract<15:8>(v3042)
  t341 = extract<63:56>(v3081)
  t342 = extract<55:48>(v3081)
  t343 = extract<47:40>(v3081)
  t344 = extract<39:32>(v3081)
  t345 = extract<31:24>(v3081)
  t346 = extract<23:16>(v3081)
  t347 = extract<15:8>(v3081)
  t348 = extract<63:56>(v2941)
  t349 = extract<55:48>(v2941)
  t350 = extract<47:40>(v2941)
  t351 = extract<39:32>(v2941)
  t352 = extract<31:24>(v2941)
  t353 = extract<23:16>(v2941)
  t354 = extract<15:8>(v2941)
  t355 = (v2844 >> 0x1f)
  t356 = extract<63:56>(v3425)
  t357 = extract<55:48>(v3425)
  t358 = extract<47:40>(v3425)
  t359 = extract<39:32>(v3425)
  t360 = extract<31:24>(v3425)
  t361 = extract<23:16>(v3425)
  t362 = extract<15:8>(v3425)
  t363 = extract<63:56>(v3377)
  t364 = extract<55:48>(v3377)
  t365 = extract<47:40>(v3377)
  t366 = extract<39:32>(v3377)
  t367 = extract<31:24>(v3330)
  t368 = extract<23:16>(v3330)
  t369 = extract<15:8>(v3330)
  t370 = extract<63:56>(v3514)
  t371 = extract<55:48>(v3514)
  t372 = extract<47:40>(v3514)
  t373 = extract<39:32>(v3514)
  t374 = extract<31:24>(v3514)
  t375 = extract<23:16>(v3514)
  t376 = extract<15:8>(v3514)
  t377 = extract<63:56>(v3796)
  t378 = extract<55:48>(v3796)
  t379 = extract<47:40>(v3796)
  t380 = extract<39:32>(v3796)
  t381 = extract<31:24>(v3796)
  t382 = extract<23:16>(v3796)
  t383 = extract<15:8>(v3796)
  t384 = extract<63:56>(v3908)
  t385 = extract<55:48>(v3908)
  t386 = extract<47:40>(v3908)
  t387 = extract<39:32>(v3908)
  t388 = extract<31:24>(v3908)
  t389 = extract<23:16>(v3908)
  t390 = extract<15:8>(v3908)
  t391 = extract<63:56>(v4261)
  t392 = extract<55:48>(v4261)
  t393 = extract<47:40>(v4261)
  t394 = extract<39:32>(v4261)
  t395 = extract<31:24>(v4261)
  t396 = extract<23:16>(v4261)
  t397 = extract<15:8>(v4261)
  t398 = extract<63:56>(v4502)
  t399 = extract<55:48>(v4502)
  t400 = extract<47:40>(v4502)
  t401 = extract<39:32>(v4502)
  t402 = extract<31:24>(v4502)
  t403 = extract<23:16>(v4502)
  t404 = extract<15:8>(v4502)
  t405 = (v4535 - v4542)
  t406 = extract<63:56>(v4885)
  t407 = extract<55:48>(v4885)
  t408 = extract<47:40>(v4885)
  t409 = extract<39:32>(v4885)
  t410 = extract<31:24>(v4885)
  t411 = extract<23:16>(v4885)
  t412 = extract<15:8>(v4885)
  t413 = extract<63:56>(v5618)
  t414 = extract<55:48>(v5618)
  t415 = extract<47:40>(v5618)
  t416 = extract<39:32>(v5618)
  t417 = extract<31:24>(v5618)
  t418 = extract<23:16>(v5618)
  t419 = extract<15:8>(v5618)
  t420 = extract<63:56>(v5839)
  t421 = extract<55:48>(v5839)
  t422 = extract<47:40>(v5839)
  t423 = extract<39:32>(v5839)
  t424 = extract<31:24>(v5839)
  t425 = extract<23:16>(v5839)
  t426 = extract<15:8>(v5839)
  t427 = extract<63:56>(v5961)
  t428 = extract<55:48>(v5961)
  t429 = extract<47:40>(v5961)
  t430 = extract<39:32>(v5961)
  t431 = extract<31:24>(v5961)
  t432 = extract<23:16>(v5961)
  t433 = extract<15:8>(v5961)
  t434 = extract<63:56>(v6310)
  t435 = extract<55:48>(v6310)
  t436 = extract<47:40>(v6310)
  t437 = extract<39:32>(v6310)
  t438 = extract<31:24>(v6310)
  t439 = extract<23:16>(v6310)
  t440 = extract<15:8>(v6310)
  t441 = (extract<7:0>(v3330) ^ 0x1)
  t442 = zext<?>(v6510)
  t443 = extract<63:56>(v6617)
  t444 = extract<55:48>(v6617)
  t445 = extract<47:40>(v6617)
  t446 = extract<39:32>(v6617)
  t447 = extract<31:24>(v6617)
  t448 = extract<23:16>(v6617)
  t449 = extract<15:8>(v6617)
  t450 = extract<63:56>(v6849)
  t451 = extract<55:48>(v6849)
  t452 = extract<47:40>(v6849)
  t453 = extract<39:32>(v6849)
  t454 = extract<31:24>(v6849)
  t455 = extract<23:16>(v6849)
  t456 = extract<15:8>(v6849)
  t457 = extract<63:56>(v6952)
  t458 = extract<55:48>(v6952)
  t459 = extract<47:40>(v6952)
  t460 = extract<39:32>(v6952)
  t461 = extract<31:24>(v6952)
  t462 = extract<23:16>(v6952)
  t463 = extract<15:8>(v6952)
  t464 = extract<63:56>(v7080)
  t465 = extract<55:48>(v7080)
  t466 = extract<47:40>(v7080)
  t467 = extract<39:32>(v7080)
  t468 = extract<31:24>(v7080)
  t469 = extract<23:16>(v7080)
  t470 = extract<15:8>(v7080)
  t471 = extract<63:56>(v7132)
  t472 = extract<55:48>(v7132)
  t473 = extract<47:40>(v7132)
  t474 = extract<39:32>(v7132)
  t475 = extract<31:24>(v7132)
  t476 = extract<23:16>(v7132)
  t477 = extract<15:8>(v7132)
  t478 = extract<63:56>(v7168)
  t479 = extract<55:48>(v7168)
  t480 = extract<47:40>(v7168)
  t481 = extract<39:32>(v7168)
  t482 = extract<31:24>(v7168)
  t483 = extract<23:16>(v7168)
  t484 = extract<15:8>(v7168)
  t485 = extract<31:0>(v7189)
  t486 = (v7191 & 0x3fffff)
  t487 = (v7202 & 0x14fdc2)
  t488 = (v7205 + v7205)
  t489 = extract<31:0>((0x34fdc2 + v7189))
  t490 = (v7222 & 0x3fffff)
  t491 = -(v7213)
  t492 = extract<31:0>((v7189 + v7234))
  t493 = (v7242 + 0x34fdc2)
  t494 = (v7245 & 0x3fffff)
  t495 = extract<31:0>(v7264)
  t496 = (v7271 & 0x3fffff)
  t497 = (extract<31:0>(v7284) & 0x1e2913)
  t498 = (v7254 - v7225)
  t499 = (v7225 - v7194)
  t500 = ((extract<31:0>(v7264) + 0xf1489) + zext<?>(v7318))
  t501 = (v7324 - v7291)
  t502 = (v7335 - extract<31:0>(v7314))
  t503 = (v7344 & 0x3fffff)
  t504 = (v7324 & 0x3fffff)
  t505 = (extract<31:0>(v7394) & 0xc542a)
  t506 = (v7369 - v7377)
  t507 = (v7291 + extract<31:0>(v7314))
  t508 = -(v7443)
  t509 = (v7452 & 0x3fffff)
  t510 = (extract<31:0>(v7475) & extract<31:0>(v7314))
  t511 = (v7477 | extract<31:0>(v7424))
  t512 = (v7485 | v7401)
  t513 = (v7377 - v7274)
  t514 = extract<63:56>(v7511)
  t515 = extract<55:48>(v7511)
  t516 = extract<47:40>(v7511)
  t517 = extract<39:32>(v7511)
  t518 = extract<31:24>(v7511)
  t519 = extract<23:16>(v7511)
  t520 = extract<15:8>(v7511)
  t521 = extract<63:56>(v7524)
  t522 = extract<55:48>(v7524)
  t523 = extract<47:40>(v7524)
  t524 = extract<39:32>(v7524)
  t525 = extract<31:24>(v7524)
  t526 = extract<23:16>(v7524)
  t527 = extract<15:8>(v7524)
  t528 = extract<63:56>(v7537)
  t529 = extract<55:48>(v7537)
  t530 = extract<47:40>(v7537)
  t531 = extract<39:32>(v7537)
  t532 = extract<31:24>(v7537)
  t533 = extract<23:16>(v7537)
  t534 = extract<15:8>(v7537)
  t535 = extract<63:56>(v7550)
  t536 = extract<55:48>(v7550)
  t537 = extract<47:40>(v7550)
  t538 = extract<39:32>(v7550)
  t539 = extract<31:24>(v7550)
  t540 = extract<23:16>(v7550)
  t541 = extract<15:8>(v7550)
  t542 = extract<63:56>(v7576)
  t543 = extract<55:48>(v7576)
  t544 = extract<47:40>(v7576)
  t545 = extract<39:32>(v7576)
  t546 = extract<31:24>(v7576)
  t547 = extract<23:16>(v7576)
  t548 = extract<15:8>(v7576)
  t549 = extract<63:56>(v6757)
  t550 = extract<55:48>(v6757)
  t551 = extract<47:40>(v6757)
  t552 = extract<39:32>(v6757)
  t553 = extract<31:24>(v6757)
  t554 = extract<23:16>(v6757)
  t555 = extract<15:8>(v6757)
  t556 = extract<63:56>(v7600)
  t557 = extract<55:48>(v7600)
  t558 = extract<47:40>(v7600)
  t559 = extract<39:32>(v7600)
  t560 = extract<31:24>(v7600)
  t561 = extract<23:16>(v7600)
  t562 = extract<15:8>(v7600)
  t563 = extract<63:56>(v7613)
  t564 = extract<55:48>(v7613)
  t565 = extract<47:40>(v7613)
  t566 = extract<39:32>(v7613)
  t567 = extract<31:24>(v7613)
  t568 = extract<23:16>(v7613)
  t569 = extract<15:8>(v7613)
  t570 = (extract<31:0>(v7387) + zext<?>(v7503))
  t571 = (v7650 - v7493)
  t572 = (v7659 + 0xe2a15)
  t573 = extract<63:56>(v7776)
  t574 = extract<55:48>(v7776)
  t575 = extract<47:40>(v7776)
  t576 = extract<39:32>(v7776)
  t577 = extract<31:24>(v7776)
  t578 = extract<23:16>(v7776)
  t579 = extract<15:8>(v7776)
  t580 = extract<63:56>(v8128)
  t581 = extract<55:48>(v8128)
  t582 = extract<47:40>(v8128)
  t583 = extract<39:32>(v8128)
  t584 = extract<31:24>(v8128)
  t585 = extract<23:16>(v8128)
  t586 = extract<15:8>(v8128)
  t587 = extract<63:56>(v8136)
  t588 = extract<55:48>(v8136)
  t589 = extract<47:40>(v8136)
  t590 = extract<39:32>(v8136)
  t591 = extract<31:24>(v8136)
  t592 = extract<23:16>(v8136)
  t593 = extract<15:8>(v8136)
  t594 = extract<63:56>(v8168)
  t595 = extract<55:48>(v8168)
  t596 = extract<47:40>(v8168)
  t597 = extract<39:32>(v8168)
  t598 = extract<31:24>(v8168)
  t599 = extract<23:16>(v8168)
  t600 = extract<15:8>(v8168)
  t601 = extract<63:56>(v8166)
  t602 = extract<55:48>(v8166)
  t603 = extract<47:40>(v8166)
  t604 = extract<39:32>(v8166)
  t605 = extract<31:24>(v8166)
  t606 = extract<23:16>(v8166)
  t607 = extract<15:8>(v8166)
  t608 = extract<7:0>(v8314)
  t609 = (0x2 * extract<7:0>(v8314))
  t610 = (0x3 * extract<7:0>(v8314))
  t611 = (0x4 * extract<7:0>(v8314))
  t612 = (0x5 * extract<7:0>(v8314))
  t613 = (0x6 * extract<7:0>(v8314))
  t614 = (0x7 * extract<7:0>(v8314))
  t615 = (0x8 * extract<7:0>(v8314))
  t616 = (0x9 * extract<7:0>(v8314))
  t617 = (0xa * extract<7:0>(v8314))
  t618 = (0xb * extract<7:0>(v8314))
  t619 = (0xc * extract<7:0>(v8314))
  t620 = (0xd * extract<7:0>(v8314))
  t621 = (0xe * extract<7:0>(v8314))
  t622 = (0xf * extract<7:0>(v8314))
  t623 = (0x10 * extract<7:0>(v8314))
  t624 = (0x11 * extract<7:0>(v8314))
  t625 = (0x12 * extract<7:0>(v8314))
  t626 = (0x13 * extract<7:0>(v8314))
  t627 = (0x14 * extract<7:0>(v8314))
  t628 = (0x15 * extract<7:0>(v8314))
  t629 = (0x16 * extract<7:0>(v8314))
  t630 = (0x17 * extract<7:0>(v8314))
  t631 = (0x18 * extract<7:0>(v8314))
  t632 = (0x19 * extract<7:0>(v8314))
  t633 = (0x1a * extract<7:0>(v8314))
  t634 = (0x1b * extract<7:0>(v8314))
  t635 = (0x1c * extract<7:0>(v8314))
  t636 = (0x1d * extract<7:0>(v8314))
  t637 = (0x1e * extract<7:0>(v8314))
  t638 = (0x1f * extract<7:0>(v8314))
  t639 = (0x20 * extract<7:0>(v8314))
  t640 = (0x21 * extract<7:0>(v8314))
  t641 = (0x22 * extract<7:0>(v8314))
  t642 = (0x23 * extract<7:0>(v8314))
  t643 = (0x24 * extract<7:0>(v8314))
  t644 = (0x25 * extract<7:0>(v8314))
  t645 = (0x26 * extract<7:0>(v8314))
  t646 = (0x27 * extract<7:0>(v8314))
  t647 = (0x28 * extract<7:0>(v8314))
  t648 = (0x29 * extract<7:0>(v8314))
  t649 = (0x2a * extract<7:0>(v8314))
  t650 = (0x2b * extract<7:0>(v8314))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dfc5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4d8f0: mov rbp, rsp
    rbp = v2770;

    // 0x141e4d8fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e4d905: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e4d90e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e4d923: mov r9d, dword ptr [r12 + 0x50]
    r9 = t1;

    // 0x141e4d928: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141e4d942: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141e4d95e: mov rsi, r8
    rsi = v2868;

    // 0x141e4d961: mov r14, r8
    r14 = v2868;

    // 0x141e4d998: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141e4d9a4: mov r15, rcx
    r15 = v2866;

    // 0x141e4d9a7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141e4d9af: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e4d9be: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e4d9ca: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141e4d9d9: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141e4d9e8: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141e4da03: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141e4da0f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e4da39: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e4da6c: mov r8, rsi
    r8 = v3131;

    // 0x141e4da6f: mov rdx, rax
    rdx = v2879;

    // 0x141e4da72: mov rcx, r14
    rcx = v2883;

    // 0x141e4da90: mov r14, r8
    r14 = v3133;

    // 0x141e4daa3: sub rdx, rsi
    rdx = v3191;

    // 0x141e4dab3: mov rdx, r11
    rdx = v3107;

    // 0x141e4dab9: add rdx, rsi
    rdx = v3219;

    // 0x141e4dac0: mov r11, r15
    r11 = v2947;

    // 0x141e4dac7: add rdx, r8
    rdx = v3227;

    // 0x141e4dadb: mov rsi, r10
    rsi = v2949;

    // 0x141e4dade: sub rsi, rbx
    rsi = t2;

    // 0x141e4dae1: mov r15, rbx
    r15 = v2941;

    // 0x141e4daeb: add rsi, rdx
    rsi = t3;

    // 0x141e4daf8: add rcx, rsi
    rcx = t4;

    // 0x141e4db08: shr r9d, 0x1f
    r9 = t5;

    // 0x141e4db1a: mov r13, rsi
    r13 = v3338;

    // 0x141e4db31: imul r8, r9
    r8 = t6;

    // 0x141e4db35: mov r12, r9
    r12 = v3331;

    // 0x141e4db3e: sub rdx, r8
    rdx = t7;

    // 0x141e4db44: mov r9, r10
    r9 = v2949;

    // 0x141e4db47: add rbx, r8
    rbx = t8;

    // 0x141e4db4e: add rbx, rdx
    rbx = v3413;

    // 0x141e4db72: imul r13, r12
    r13 = t9;

    // 0x141e4db7a: add r13, rdx
    r13 = t10;

    // 0x141e4db7d: sub rax, r13
    rax = t11;

    // 0x141e4db80: add rax, r8
    rax = t12;

    // 0x141e4db87: add rcx, r15
    rcx = v3290;

    // 0x141e4db8e: mov rdx, rax
    rdx = v3502;

    // 0x141e4db95: mov r11, r14
    r11 = v3180;

    // 0x141e4dbca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2883;

    // 0x141e4dbe1: imul rbx, r12
    rbx = t13;

    // 0x141e4dbe5: add rbx, r8
    rbx = t14;

    // 0x141e4dc02: sub rsi, rbx
    rsi = t15;

    // 0x141e4dc12: sub r8, rbx
    r8 = t16;

    // 0x141e4dc22: sub r15, rbx
    r15 = t17;

    // 0x141e4dc25: add rbx, rcx
    rbx = t18;

    // 0x141e4dc28: sub rcx, r13
    rcx = t19;

    // 0x141e4dc2b: sub rcx, r9
    rcx = t20;

    // 0x141e4dc2e: add rcx, r10
    rcx = t21;

    // 0x141e4dc31: sub rcx, rdx
    rcx = v3707;

    // 0x141e4dc3e: add r10, rcx
    r10 = t22;

    // 0x141e4dc41: sub rax, rdx
    rax = v3502;

    // 0x141e4dc44: add r13, r9
    r13 = t23;

    // 0x141e4dc4e: add r13, rdx
    r13 = v3741;

    // 0x141e4dc51: mov r12, r14
    r12 = v3572;

    // 0x141e4dc58: sub rax, r10
    rax = v3733;

    // 0x141e4dc5b: add r13, r10
    r13 = v3760;

    // 0x141e4dc5e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2947;

    // 0x141e4dc66: add r13, rax
    r13 = v3782;

    // 0x141e4dc7a: add rax, rsi
    rax = t24;

    // 0x141e4dc81: sub r8, rax
    r8 = v3658;

    // 0x141e4dc8e: add rcx, r8
    rcx = t25;

    // 0x141e4dc99: sub r15, rax
    r15 = v3675;

    // 0x141e4dc9c: sub r15, rcx
    r15 = v3862;

    // 0x141e4dca9: add rdx, r15
    rdx = t26;

    // 0x141e4dcac: add rbx, rax
    rbx = v3683;

    // 0x141e4dcaf: add rbx, rcx
    rbx = v3888;

    // 0x141e4dcb6: add rbx, rdx
    rbx = v3896;

    // 0x141e4dcee: mov r15, r11
    r15 = v3539;

    // 0x141e4dcf1: add rax, rcx
    rax = v3929;

    // 0x141e4dd18: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3029;

    // 0x141e4dd1c: sub rcx, rax
    rcx = t27;

    // 0x141e4dd1f: sub rcx, rsi
    rcx = v4018;

    // 0x141e4dd2c: add r10, rcx
    r10 = t28;

    // 0x141e4dd2f: add rax, rsi
    rax = v4008;

    // 0x141e4dd3f: mov rax, rcx
    rax = v4054;

    // 0x141e4dd50: mov r9, qword ptr [rbp - 0x50]
    r9 = v3042;

    // 0x141e4dd54: mov r8, r9
    r8 = v4070;

    // 0x141e4dd57: xor r8, rsi
    r8 = t29;

    // 0x141e4dd5a: imul r8, rsi
    r8 = t30;

    // 0x141e4dd5e: mov rcx, r8
    rcx = v4081;

    // 0x141e4dd61: shr rcx, 0x3c
    rcx = t31;

    // 0x141e4dd65: mov rdx, r8
    rdx = v4081;

    // 0x141e4dd68: shr rdx, 0x20
    rdx = t32;

    // 0x141e4dd6c: shr rdx, cl
    rdx = t33;

    // 0x141e4dd6f: add rax, r10
    rax = v4062;

    // 0x141e4dd79: xor rdx, r8
    rdx = t34;

    // 0x141e4dd7c: imul rdx, rsi
    rdx = t35;

    // 0x141e4dd8a: mov rsi, r9
    rsi = v4070;

    // 0x141e4dd8d: xor rsi, rax
    rsi = t36;

    // 0x141e4dd90: imul rsi, rax
    rsi = t37;

    // 0x141e4dd94: mov rcx, rsi
    rcx = v4151;

    // 0x141e4dd97: shr rcx, 0x3c
    rcx = t38;

    // 0x141e4dd9b: mov r8, rsi
    r8 = v4151;

    // 0x141e4dd9e: shr r8, 0x20
    r8 = t39;

    // 0x141e4dda2: shr r8, cl
    r8 = t40;

    // 0x141e4dda5: xor r8, rsi
    r8 = t41;

    // 0x141e4dda8: imul r8, rax
    r8 = t42;

    // 0x141e4ddb2: mov r12, rdi
    r12 = v2847;

    // 0x141e4ddc3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3377;

    // 0x141e4ddc7: mov rdi, rbx
    rdi = v4215;

    // 0x141e4ddca: imul rdi, rax
    rdi = t43;

    // 0x141e4ddd8: add rsi, rdi
    rsi = t44;

    // 0x141e4dded: sub rdi, rsi
    rdi = v4219;

    // 0x141e4ddf4: xor r8, rdx
    r8 = t45;

    // 0x141e4de01: add rax, rdi
    rax = t46;

    // 0x141e4de04: add rax, r8
    rax = t47;

    // 0x141e4de07: mov r10, rax
    r10 = v4297;

    // 0x141e4de14: mov rsi, r9
    rsi = v4070;

    // 0x141e4de17: xor rsi, rax
    rsi = t48;

    // 0x141e4de1a: imul rsi, rax
    rsi = t49;

    // 0x141e4de1e: mov rcx, rsi
    rcx = v4318;

    // 0x141e4de21: shr rcx, 0x3c
    rcx = t50;

    // 0x141e4de25: mov r8, rsi
    r8 = v4318;

    // 0x141e4de28: shr r8, 0x20
    r8 = t51;

    // 0x141e4de2c: shr r8, cl
    r8 = t52;

    // 0x141e4de2f: xor r8, rsi
    r8 = t53;

    // 0x141e4de32: imul r8, rax
    r8 = t54;

    // 0x141e4de36: xor r8, rdx
    r8 = t55;

    // 0x141e4de43: xor rax, r8
    rax = t56;

    // 0x141e4de50: mov r8, r9
    r8 = v4070;

    // 0x141e4de53: xor r8, rsi
    r8 = t57;

    // 0x141e4de56: imul r8, rsi
    r8 = t58;

    // 0x141e4de5a: mov rcx, r8
    rcx = v4385;

    // 0x141e4de5d: shr rcx, 0x3c
    rcx = t59;

    // 0x141e4de61: mov r14, r8
    r14 = v4385;

    // 0x141e4de64: shr r14, 0x20
    r14 = t60;

    // 0x141e4de68: shr r14, cl
    r14 = t61;

    // 0x141e4de6b: xor r14, r8
    r14 = t62;

    // 0x141e4de6e: imul r14, rsi
    r14 = t63;

    // 0x141e4de72: xor r14, rdx
    r14 = t64;

    // 0x141e4de7f: xor rcx, r14
    rcx = t65;

    // 0x141e4de96: imul r13, rbx
    r13 = t66;

    // 0x141e4de9a: or rcx, rax
    rcx = t67;

    // 0x141e4de9d: sete bl
    rbx = t68;

    // 0x141e4deaa: mov rax, r9
    rax = v4070;

    // 0x141e4dead: xor rax, rsi
    rax = t69;

    // 0x141e4deb0: imul rax, rsi
    rax = t70;

    // 0x141e4deb4: mov rcx, rax
    rcx = v4471;

    // 0x141e4deb7: shr rcx, 0x3c
    rcx = t71;

    // 0x141e4debb: mov r14, rax
    r14 = v4471;

    // 0x141e4debe: shr r14, 0x20
    r14 = t72;

    // 0x141e4dec2: shr r14, cl
    r14 = t73;

    // 0x141e4decf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3514;

    // 0x141e4ded3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3252;

    // 0x141e4dedb: and bl, r15b
    rbx = t74;

    // 0x141e4dede: xor r14, rax
    r14 = t75;

    // 0x141e4dee1: imul r14, rsi
    r14 = t76;

    // 0x141e4dee5: xor r14, rdx
    r14 = t77;

    // 0x141e4defa: sete cl
    rcx = t78;

    // 0x141e4df02: mov r8, rcx
    r8 = v4558;

    // 0x141e4df16: mov r15, qword ptr [rbp - 0x60]
    r15 = v2831;

    // 0x141e4df1a: mov rsi, r15
    rsi = v4580;

    // 0x141e4df24: mov rcx, rsi
    rcx = v4591;

    // 0x141e4df2b: mov rax, rsi
    rax = v4591;

    // 0x141e4df42: mov r11, r15
    r11 = v4580;

    // 0x141e4df4c: mov rcx, r11
    rcx = v4638;

    // 0x141e4df53: mov rsi, r11
    rsi = v4638;

    // 0x141e4df75: mov rdi, r15
    rdi = v4580;

    // 0x141e4df7f: mov rcx, rdi
    rcx = v4700;

    // 0x141e4df86: mov r11, rdi
    r11 = v4700;

    // 0x141e4dfc1: mov rdi, r15
    rdi = v4580;

    // 0x141e4dfcb: mov rcx, rdi
    rcx = v4783;

    // 0x141e4dfd2: mov r11, rdi
    r11 = v4783;

    // 0x141e4dffe: mov r9, qword ptr [rbp - 0x18]
    r9 = v3768;

    // 0x141e4e008: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4261;

    // 0x141e4e00c: sub rsi, r10
    rsi = v4865;

    // 0x141e4e019: add r11, rsi
    r11 = t79;

    // 0x141e4e01c: mov r10, rsi
    r10 = v4867;

    // 0x141e4e033: mov rdi, rsi
    rdi = v4918;

    // 0x141e4e040: mov rsi, r15
    rsi = v4580;

    // 0x141e4e04a: mov rcx, rsi
    rcx = v4933;

    // 0x141e4e051: mov r8, rsi
    r8 = v4933;

    // 0x141e4e073: mov rbx, r10
    rbx = v4885;

    // 0x141e4e07a: lea rax, [r10 + r8]
    rax = t80;

    // 0x141e4e07e: sub rax, r11
    rax = v5022;

    // 0x141e4e08b: add r9, rax
    r9 = t81;

    // 0x141e4e09d: sub rbx, rax
    rbx = v5009;

    // 0x141e4e0aa: mov rax, r15
    rax = v4580;

    // 0x141e4e0b4: mov rcx, rax
    rcx = v5078;

    // 0x141e4e0bb: mov rdx, rax
    rdx = v5078;

    // 0x141e4e0cf: add rdi, rbx
    rdi = t82;

    // 0x141e4e0e3: mov r14, r15
    r14 = v4580;

    // 0x141e4e0ed: mov rcx, r14
    rcx = v5139;

    // 0x141e4e0f4: mov rbx, r14
    rbx = v5139;

    // 0x141e4e112: mov rax, r15
    rax = v4580;

    // 0x141e4e11c: mov rcx, rax
    rcx = v5197;

    // 0x141e4e123: mov r14, rax
    r14 = v5197;

    // 0x141e4e15e: mov rsi, r15
    rsi = v4580;

    // 0x141e4e168: mov rcx, rsi
    rcx = v5280;

    // 0x141e4e16f: mov r14, rsi
    r14 = v5280;

    // 0x141e4e176: shr r14, cl
    r14 = v5295;

    // 0x141e4e190: mov r12, qword ptr [rbp - 0x30]
    r12 = v2947;

    // 0x141e4e197: mov r8, qword ptr [rbp - 0x40]
    r8 = v2847;

    // 0x141e4e1b9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3425;

    // 0x141e4e1dd: mov rcx, r15
    rcx = v5404;

    // 0x141e4e1e4: mov r14, r15
    r14 = v5404;

    // 0x141e4e1e7: mov rsi, r15
    rsi = v5404;

    // 0x141e4e1fb: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3796;

    // 0x141e4e214: add r14, qword ptr [rbp - 0x10]
    r14 = t83;

    // 0x141e4e218: sub r14, r11
    r14 = v5470;

    // 0x141e4e21b: sub r14, r9
    r14 = v5478;

    // 0x141e4e21e: sub r14, rdi
    r14 = v5486;

    // 0x141e4e22b: add rsi, r14
    rsi = t84;

    // 0x141e4e22e: add r13, qword ptr [rbp - 0xc8]
    r13 = t85;

    // 0x141e4e235: add r13, qword ptr [rbp - 0xe0]
    r13 = v5512;

    // 0x141e4e23c: add r13, qword ptr [rbp - 0xd8]
    r13 = v5520;

    // 0x141e4e243: add r13, qword ptr [rbp - 0xd0]
    r13 = v5528;

    // 0x141e4e24a: add r13, rdi
    r13 = v5536;

    // 0x141e4e257: add rax, r13
    rax = t86;

    // 0x141e4e25a: mov rdx, rax
    rdx = v5554;

    // 0x141e4e263: mov rdi, rax
    rdi = v5566;

    // 0x141e4e26f: mov rax, rbx
    rax = v5384;

    // 0x141e4e279: mov r12, rdi
    r12 = v5573;

    // 0x141e4e280: add rdx, rsi
    rdx = v5562;

    // 0x141e4e287: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2805;

    // 0x141e4e28b: sub rdi, rax
    rdi = v5637;

    // 0x141e4e28e: mov rdx, rdi
    rdx = v5639;

    // 0x141e4e291: mov r9, qword ptr [rbp - 0x80]
    r9 = v3377;

    // 0x141e4e295: imul rdx, r9
    rdx = t87;

    // 0x141e4e299: add rax, rdx
    rax = v5651;

    // 0x141e4e29c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2941;

    // 0x141e4e2a3: sub rcx, rax
    rcx = t88;

    // 0x141e4e2a6: mov r10, qword ptr [rbp - 0x28]
    r10 = v4233;

    // 0x141e4e2ae: add rdx, rcx
    rdx = v5651;

    // 0x141e4e2b1: sub rdi, rdx
    rdi = t89;

    // 0x141e4e2b4: mov rsi, rdi
    rsi = v5687;

    // 0x141e4e2b7: mov r14, rdi
    r14 = v5687;

    // 0x141e4e2ba: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4558;

    // 0x141e4e2c5: mov rdi, r15
    rdi = v5439;

    // 0x141e4e2c8: sub rdi, rax
    rdi = t90;

    // 0x141e4e2cb: sub rdi, rcx
    rdi = v5707;

    // 0x141e4e2ce: sub rdi, rsi
    rdi = v5715;

    // 0x141e4e2d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v4887;

    // 0x141e4e2d9: lea rdx, [rax + rcx]
    rdx = v5655;

    // 0x141e4e2e1: add rdx, r8
    rdx = v5737;

    // 0x141e4e2e4: sub r14, r8
    r14 = v5697;

    // 0x141e4e2e7: mov r8, qword ptr [rbp - 0x88]
    r8 = v2922;

    // 0x141e4e2ee: sub r8, rax
    r8 = t91;

    // 0x141e4e2f1: sub r8, rcx
    r8 = v5759;

    // 0x141e4e2f4: sub r8, rsi
    r8 = v5767;

    // 0x141e4e2f7: sub r8, rdi
    r8 = v5775;

    // 0x141e4e2fa: mov r15, qword ptr [rbp - 0x38]
    r15 = v4962;

    // 0x141e4e302: add rdx, r14
    rdx = v5741;

    // 0x141e4e305: sub r8, r14
    r8 = v5783;

    // 0x141e4e308: mov rax, r12
    rax = v5605;

    // 0x141e4e30b: or rax, qword ptr [rbp - 0x18]
    rax = v5349;

    // 0x141e4e313: mov rdi, rax
    rdi = v5815;

    // 0x141e4e31a: add r8, rdx
    r8 = v5797;

    // 0x141e4e324: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2818;

    // 0x141e4e32b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2977;

    // 0x141e4e332: sub rsi, rcx
    rsi = t92;

    // 0x141e4e335: mov rax, rsi
    rax = v5862;

    // 0x141e4e338: imul rax, r9
    rax = t93;

    // 0x141e4e33c: mov r12, r9
    r12 = v5649;

    // 0x141e4e33f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2990;

    // 0x141e4e346: sub rdx, rcx
    rdx = t94;

    // 0x141e4e349: add rcx, rax
    rcx = t95;

    // 0x141e4e34c: sub rdx, rax
    rdx = t96;

    // 0x141e4e34f: sub rsi, rax
    rsi = t97;

    // 0x141e4e356: add rcx, rdx
    rcx = v5888;

    // 0x141e4e359: sub rsi, rdx
    rsi = v5904;

    // 0x141e4e35c: or r15, r13
    r15 = v5731;

    // 0x141e4e35f: mov rdx, r15
    rdx = v5932;

    // 0x141e4e362: or rdx, rdi
    rdx = v5826;

    // 0x141e4e365: or rdx, r11
    rdx = v5699;

    // 0x141e4e368: mov r13, r11
    r13 = v5699;

    // 0x141e4e36f: add rsi, rcx
    rsi = v5916;

    // 0x141e4e385: mov r9, rbx
    r9 = v5384;

    // 0x141e4e3d0: or rbx, r14
    rbx = v6096;

    // 0x141e4e419: or rcx, rax
    rcx = v6218;

    // 0x141e4e41c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2951;

    // 0x141e4e423: sub r8, rcx
    r8 = v6232;

    // 0x141e4e426: mov rax, r8
    rax = v6234;

    // 0x141e4e429: imul rax, r12
    rax = t98;

    // 0x141e4e42d: mov r10, qword ptr [rbp - 0x98]
    r10 = v3003;

    // 0x141e4e434: mov rsi, r10
    rsi = v6248;

    // 0x141e4e437: sub rsi, rcx
    rsi = v6250;

    // 0x141e4e43a: add rcx, rax
    rcx = v6244;

    // 0x141e4e43d: sub rsi, rax
    rsi = t99;

    // 0x141e4e440: sub r8, rax
    r8 = t100;

    // 0x141e4e443: mov r14, qword ptr [rbp - 0x28]
    r14 = v4233;

    // 0x141e4e44b: add rcx, rsi
    rcx = v6260;

    // 0x141e4e44e: sub r8, rsi
    r8 = v6276;

    // 0x141e4e455: add r8, rcx
    r8 = v6290;

    // 0x141e4e469: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2847;

    // 0x141e4e470: mov rax, qword ptr [rbp - 0x70]
    rax = v2964;

    // 0x141e4e491: or rax, qword ptr [rbp - 0x38]
    rax = v6373;

    // 0x141e4e495: imul rax, rdx
    rax = v6352;

    // 0x141e4e4a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5349;

    // 0x141e4e4c1: sub rdx, rcx
    rdx = v6424;

    // 0x141e4e4d1: add rcx, rax
    rcx = v6391;

    // 0x141e4e4e1: mov r9, qword ptr [rbp - 0x10]
    r9 = v5573;

    // 0x141e4e4e9: add rax, rsi
    rax = v6470;

    // 0x141e4e4fe: imul rsi, r10
    rsi = t101;

    // 0x141e4e502: mov eax, r12d
    rax = t5;

    // 0x141e4e505: xor al, 1
    rax = t102;

    // 0x141e4e507: movzx edx, al
    rdx = t103;

    // 0x141e4e50a: or rdx, r14
    rdx = v6512;

    // 0x141e4e50d: or rdx, r13
    rdx = v6514;

    // 0x141e4e510: or rdx, r15
    rdx = v6521;

    // 0x141e4e513: mov r8, rdx
    r8 = v6528;

    // 0x141e4e516: imul r8, r10
    r8 = t104;

    // 0x141e4e524: mov rax, r8
    rax = v6537;

    // 0x141e4e527: imul rax, rdi
    rax = t105;

    // 0x141e4e52b: add rax, rsi
    rax = t106;

    // 0x141e4e52e: imul r8, rcx
    r8 = t107;

    // 0x141e4e53c: imul rcx, r10
    rcx = t108;

    // 0x141e4e540: imul r10, rdi
    r10 = t109;

    // 0x141e4e544: add rcx, r8
    rcx = t110;

    // 0x141e4e547: add r10, r8
    r10 = t111;

    // 0x141e4e54e: mov rdi, r11
    rdi = v6409;

    // 0x141e4e551: add rax, rcx
    rax = v6549;

    // 0x141e4e554: mov rsi, r10
    rsi = v6579;

    // 0x141e4e557: sub rsi, rcx
    rsi = v6601;

    // 0x141e4e55a: mov r10, r9
    r10 = v6468;

    // 0x141e4e561: add rsi, rax
    rsi = v6593;

    // 0x141e4e571: mov r8, qword ptr [rbp - 0x78]
    r8 = v3016;

    // 0x141e4e575: mov rcx, r8
    rcx = v6653;

    // 0x141e4e582: or rsi, rcx
    rsi = v6664;

    // 0x141e4e58f: imul rax, rsi
    rax = v6673;

    // 0x141e4e59d: imul rcx, rsi
    rcx = v6679;

    // 0x141e4e5af: lea r9, [rcx + r8]
    r9 = v6681;

    // 0x141e4e5b3: add rsi, rcx
    rsi = v6681;

    // 0x141e4e5b6: mov rcx, rdx
    rcx = v6528;

    // 0x141e4e5b9: imul rcx, r9
    rcx = t112;

    // 0x141e4e5bd: add rax, rcx
    rax = t113;

    // 0x141e4e5c0: sub rsi, rcx
    rsi = t114;

    // 0x141e4e5c3: sub r9, rcx
    r9 = t115;

    // 0x141e4e5ca: add rax, rsi
    rax = v6707;

    // 0x141e4e5cd: sub r9, rsi
    r9 = v6723;

    // 0x141e4e5d0: mov r8, r10
    r8 = v6611;

    // 0x141e4e5d7: add r9, rax
    r9 = v6735;

    // 0x141e4e5e7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3029;

    // 0x141e4e5eb: mov rcx, r10
    rcx = v6774;

    // 0x141e4e5ee: sub rcx, rax
    rcx = t116;

    // 0x141e4e5fb: add rsi, rcx
    rsi = t117;

    // 0x141e4e5fe: mov rcx, r12
    rcx = v5876;

    // 0x141e4e601: or rcx, r14
    rcx = v6796;

    // 0x141e4e604: or rcx, r11
    rcx = v6798;

    // 0x141e4e607: or rcx, r8
    rcx = v6805;

    // 0x141e4e60a: mov r11, r8
    r11 = v6751;

    // 0x141e4e60d: or rcx, r15
    rcx = v6812;

    // 0x141e4e610: or rcx, r13
    rcx = v6821;

    // 0x141e4e613: imul rcx, rsi
    rcx = t118;

    // 0x141e4e624: add rsi, rcx
    rsi = t119;

    // 0x141e4e639: mov r8, qword ptr [rbp - 0x50]
    r8 = v3042;

    // 0x141e4e63d: imul rsi, r8
    rsi = t120;

    // 0x141e4e641: imul rdx, r8
    rdx = t121;

    // 0x141e4e64f: mov rax, rdx
    rax = v6878;

    // 0x141e4e652: imul rax, r15
    rax = t122;

    // 0x141e4e656: add rax, rsi
    rax = t123;

    // 0x141e4e659: imul rdx, rcx
    rdx = t124;

    // 0x141e4e667: imul rcx, r8
    rcx = t125;

    // 0x141e4e66b: imul r8, r15
    r8 = t126;

    // 0x141e4e66f: add rcx, rdx
    rcx = t127;

    // 0x141e4e672: add r8, rdx
    r8 = t128;

    // 0x141e4e679: add rax, rcx
    rax = v6890;

    // 0x141e4e67c: sub r8, rcx
    r8 = v6920;

    // 0x141e4e683: add r8, rax
    r8 = v6932;

    // 0x141e4e697: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3068;

    // 0x141e4e69e: sub rax, rsi
    rax = v6973;

    // 0x141e4e6ab: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3055;

    // 0x141e4e6b2: sbb rcx, rdx
    rcx = v6990;

    // 0x141e4e6cf: mov rax, rbx
    rax = v6331;

    // 0x141e4e6e3: add r8, rsi
    r8 = v6980;

    // 0x141e4e6e9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3081;

    // 0x141e4e6f0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5439;

    // 0x141e4e6f4: sub rcx, rsi
    rcx = v7062;

    // 0x141e4e6f7: mov rax, rcx
    rax = v7066;

    // 0x141e4e6fa: imul rax, r12
    rax = t129;

    // 0x141e4e6fe: add rsi, rax
    rsi = v7076;

    // 0x141e4e701: mov rdx, r10
    rdx = v6774;

    // 0x141e4e704: sub rdx, rsi
    rdx = t130;

    // 0x141e4e713: add rax, rdx
    rax = v7076;

    // 0x141e4e716: sub rcx, rax
    rcx = t131;

    // 0x141e4e728: lea rax, [rsi + rdx]
    rax = v7080;

    // 0x141e4e72c: add rax, rcx
    rax = v7166;

    // 0x141e4e738: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2941;

    // 0x141e4e73f: mov eax, edx
    rax = t132;

    // 0x141e4e741: and eax, esi
    rax = t133;

    // 0x141e4e743: mov ecx, edx
    rcx = t134;

    // 0x141e4e745: and ecx, 0x14fdc2
    rcx = t135;

    // 0x141e4e74b: add ecx, ecx
    rcx = t136;

    // 0x141e4e74d: lea r12d, [rdx + 0x34fdc2]
    r12 = t137;

    // 0x141e4e754: and r12d, esi
    r12 = t138;

    // 0x141e4e757: neg ecx
    rcx = t139;

    // 0x141e4e759: lea ebx, [rdx + rcx]
    rbx = t140;

    // 0x141e4e75c: add ebx, 0x34fdc2
    rbx = t141;

    // 0x141e4e762: and ebx, esi
    rbx = t142;

    // 0x141e4e764: mov r15, rdx
    r15 = v7189;

    // 0x141e4e767: shr r15, 0x16
    r15 = t143;

    // 0x141e4e76b: mov r13d, r15d
    r13 = t144;

    // 0x141e4e76e: and r13d, esi
    r13 = t145;

    // 0x141e4e771: mov rcx, rdx
    rcx = v7189;

    // 0x141e4e774: shr rcx, 0x15
    rcx = t146;

    // 0x141e4e778: and ecx, 0x1e2913
    rcx = t147;

    // 0x141e4e783: seta dil
    rdi = t148;

    // 0x141e4e78a: adc r15d, 0xf1489
    r15 = t149;

    // 0x141e4e791: mov eax, r15d
    rax = t149;

    // 0x141e4e794: sub eax, ecx
    rax = t150;

    // 0x141e4e796: sub eax, edi
    rax = t151;

    // 0x141e4e798: mov r12d, eax
    r12 = t151;

    // 0x141e4e79b: shl rax, 0x16
    rax = t152;

    // 0x141e4e79f: or rbx, rax
    rbx = t153;

    // 0x141e4e7a2: and r12d, esi
    r12 = t154;

    // 0x141e4e7a5: and r15d, esi
    r15 = t155;

    // 0x141e4e7a8: mov rax, rdx
    rax = v7189;

    // 0x141e4e7ab: shr rax, 0x2c
    rax = t156;

    // 0x141e4e7af: shr rdx, 0x2b
    rdx = t157;

    // 0x141e4e7b3: and edx, 0xc542a
    rdx = t158;

    // 0x141e4e7be: seta sil
    rsi = t159;

    // 0x141e4e7cc: mov r14, qword ptr [rbp - 0x110]
    r14 = v3908;

    // 0x141e4e7d3: mov r10, qword ptr [rbp - 0x108]
    r10 = v4110;

    // 0x141e4e7de: add ecx, edi
    rcx = t160;

    // 0x141e4e7e0: neg ecx
    rcx = t161;

    // 0x141e4e7eb: sete r12b
    r12 = t162;

    // 0x141e4e7ef: and r12d, edi
    r12 = t163;

    // 0x141e4e7f2: or r12d, esi
    r12 = t164;

    // 0x141e4e7f5: or r12d, edx
    r12 = t165;

    // 0x141e4e7fb: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2673;

    // 0x141e4e802: mov r14, qword ptr [rbp - 0x60]
    r14 = v5618;

    // 0x141e4e809: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5839;

    // 0x141e4e814: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5961;

    // 0x141e4e81f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6310;

    // 0x141e4e82d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6474;

    // 0x141e4e838: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6617;

    // 0x141e4e84d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6849;

    // 0x141e4e858: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6952;

    // 0x141e4e871: mov r11, rcx
    r11 = v7509;

    // 0x141e4e874: adc eax, 0
    rax = t166;

    // 0x141e4e877: sub eax, r12d
    rax = t167;

    // 0x141e4e884: and rcx, rbx
    rcx = t168;

    // 0x141e4e887: sub rcx, qword ptr [rbp - 0x20]
    rcx = t169;

    // 0x141e4e88b: add eax, 0xe2a15
    rax = t170;

    // 0x141e4e890: shl rax, 0x2c
    rax = t171;

    // 0x141e4e894: add rcx, rax
    rcx = t172;

    // 0x141e4e897: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7701;

    // 0x141e4e89b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7151;

    // 0x141e4e89f: sub rcx, rdx
    rcx = v7709;

    // 0x141e4e8a2: mov rax, qword ptr [rbp - 0xa8]
    rax = v7132;

    // 0x141e4e8a9: sub rax, rdx
    rax = v7727;

    // 0x141e4e8ac: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4887;

    // 0x141e4e8b4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7168;

    // 0x141e4e8b8: add rdx, rcx
    rdx = v7743;

    // 0x141e4e8bb: sub rax, rcx
    rax = v7729;

    // 0x141e4e8be: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4962;

    // 0x141e4e8c2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5815;

    // 0x141e4e8c6: or rcx, rdi
    rcx = v7761;

    // 0x141e4e8cd: add rax, rdx
    rax = v7745;

    // 0x141e4e8f6: sub rcx, rax
    rcx = v7809;

    // 0x141e4e8f9: add rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x141e4e90d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5349;

    // 0x141e4e915: add rdx, rcx
    rdx = v7829;

    // 0x141e4e931: mov r8, qword ptr [rbp - 0x80]
    r8 = v3377;

    // 0x141e4e935: imul r10, r8
    r10 = t173;

    // 0x141e4e943: imul r8, rax
    r8 = t174;

    // 0x141e4e951: add rax, r8
    rax = t175;

    // 0x141e4e959: sub r8, rax
    r8 = v7882;

    // 0x141e4e966: add rcx, r8
    rcx = t176;

    // 0x141e4e971: sub r8, rcx
    r8 = v7900;

    // 0x141e4e97e: add rdx, r8
    rdx = t177;

    // 0x141e4e985: sub r8, rdx
    r8 = v7922;

    // 0x141e4e992: add rsi, r8
    rsi = t178;

    // 0x141e4e999: sub r8, rsi
    r8 = v7944;

    // 0x141e4e9a6: add rdi, r8
    rdi = t179;

    // 0x141e4e9ad: sub r8, rdi
    r8 = v7966;

    // 0x141e4e9b0: mov r9, r8
    r9 = v7988;

    // 0x141e4e9bd: add r8, r9
    r8 = t180;

    // 0x141e4e9c5: mov r9, r10
    r9 = v7876;

    // 0x141e4e9c8: add r9, qword ptr [rbp - 0x118]
    r9 = t181;

    // 0x141e4e9cf: add r9, rax
    r9 = v8014;

    // 0x141e4e9d2: add r9, rcx
    r9 = v8022;

    // 0x141e4e9d5: add r9, rdx
    r9 = v8030;

    // 0x141e4e9d8: add r9, rsi
    r9 = v8038;

    // 0x141e4e9db: add r9, rdi
    r9 = v8046;

    // 0x141e4e9de: add r9, r8
    r9 = v8054;

    // 0x141e4e9eb: add rax, r9
    rax = t182;

    // 0x141e4e9ee: add rax, r14
    rax = t183;

    // 0x141e4e9f1: mov r12, r11
    r12 = v7648;

    // 0x141e4e9fb: pop rbp
    rbp = v2057;

    // 0x14040ce1c: mov rsp, r12
    rsp = v8088;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7524;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7537;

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
    r9 = v7550;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7563;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7576;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6757;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7600;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7613;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7776;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8122;

    // 0x14014ff7b: mov rax, rcx
    rax = v8116;

    // 0x14014ff88: mov r10, rsi
    r10 = v8250;

    // 0x14014ff8b: imul r10, r8
    r10 = t184;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8258;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t185;

    // 0x14014ff96: mov rcx, r10
    rcx = v8258;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t186;

    // 0x14014ff9d: shr rbx, cl
    rbx = t187;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8172;

    // 0x14014ffa3: xor rbx, r10
    rbx = t188;

    // 0x14014ffa6: imul rbx, r8
    rbx = t189;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t190;

    // 0x14014ffad: shl rax, 0x30
    rax = t191;

    // 0x14014ffb1: or rax, r9
    rax = t192;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t193;

    // 0x14014ffc9: neg rcx
    rcx = t194;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t195;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t196;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t197;

    // 0x14014fff8: imul rdx, rbx
    rdx = t198;

    // 0x140150003: sub r9, rdx
    r9 = t199;

    // 0x140150006: mov rdx, rax
    rdx = v8314;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403d6ce8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dfc6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dfc80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e4d8ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4d8fe: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf5;
    *(uint8_t*)0x7fff001fed6e = 0xcf;
    *(uint8_t*)0x7fff001fed6d = 0x1e;
    *(uint8_t*)0x7fff001fed6c = 0x4f;
    *(uint8_t*)0x7fff001fed6b = 0x23;
    *(uint8_t*)0x7fff001fed6a = 0xf2;
    *(uint8_t*)0x7fff001fed69 = 0x5a;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141e4d90a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t284;
    *(uint8_t*)0x7fff001fedce = t285;
    *(uint8_t*)0x7fff001fedcd = t286;
    *(uint8_t*)0x7fff001fedcc = t287;
    *(uint8_t*)0x7fff001fedcb = t288;
    *(uint8_t*)0x7fff001fedca = t289;
    *(uint8_t*)0x7fff001fedc9 = t290;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x141e4d913: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t291;
    *(uint8_t*)0x7fff001feda6 = t292;
    *(uint8_t*)0x7fff001feda5 = t293;
    *(uint8_t*)0x7fff001feda4 = t294;
    *(uint8_t*)0x7fff001feda3 = t295;
    *(uint8_t*)0x7fff001feda2 = t296;
    *(uint8_t*)0x7fff001feda1 = t297;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x141e4d91f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141e4d923: mov r9d, dword ptr [r12 + 0x50]
    *(bytes<0>*)<sym> = t298;

    // 0x141e4d93c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa5bed185d15e5586;

    // 0x141e4d991: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2922;

    // 0x141e4d9b7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v2951;

    // 0x141e4d9c6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2964;

    // 0x141e4d9d2: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t306;
    *(uint8_t*)0x7fff001fed3e = t307;
    *(uint8_t*)0x7fff001fed3d = t308;
    *(uint8_t*)0x7fff001fed3c = t309;
    *(uint8_t*)0x7fff001fed3b = t310;
    *(uint8_t*)0x7fff001fed3a = t311;
    *(uint8_t*)0x7fff001fed39 = t312;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x141e4d9e1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t313;
    *(uint8_t*)0x7fff001fed36 = t314;
    *(uint8_t*)0x7fff001fed35 = t315;
    *(uint8_t*)0x7fff001fed34 = t316;
    *(uint8_t*)0x7fff001fed33 = t317;
    *(uint8_t*)0x7fff001fed32 = t318;
    *(uint8_t*)0x7fff001fed31 = t319;
    *(uint64_t*)0x7fff001fed30 = v2990;

    // 0x141e4d9f0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t320;
    *(uint8_t*)0x7fff001fed9e = t321;
    *(uint8_t*)0x7fff001fed9d = t322;
    *(uint8_t*)0x7fff001fed9c = t323;
    *(uint8_t*)0x7fff001fed9b = t324;
    *(uint8_t*)0x7fff001fed9a = t325;
    *(uint8_t*)0x7fff001fed99 = t326;
    *(uint64_t*)0x7fff001fed98 = v3003;

    // 0x141e4d9ff: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x141e4da0b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t327;
    *(uint8_t*)0x7fff001fedde = t328;
    *(uint8_t*)0x7fff001feddd = t329;
    *(uint8_t*)0x7fff001feddc = t330;
    *(uint8_t*)0x7fff001feddb = t331;
    *(uint8_t*)0x7fff001fedda = t332;
    *(uint8_t*)0x7fff001fedd9 = t333;
    *(uint64_t*)0x7fff001fedd8 = v3029;

    // 0x141e4da17: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t334;
    *(uint8_t*)0x7fff001fede6 = t335;
    *(uint8_t*)0x7fff001fede5 = t336;
    *(uint8_t*)0x7fff001fede4 = t337;
    *(uint8_t*)0x7fff001fede3 = t338;
    *(uint8_t*)0x7fff001fede2 = t339;
    *(uint8_t*)0x7fff001fede1 = t340;
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x141e4da23: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3055;

    // 0x141e4da32: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3068;

    // 0x141e4da41: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t341;
    *(uint8_t*)0x7fff001fed8e = t342;
    *(uint8_t*)0x7fff001fed8d = t343;
    *(uint8_t*)0x7fff001fed8c = t344;
    *(uint8_t*)0x7fff001fed8b = t345;
    *(uint8_t*)0x7fff001fed8a = t346;
    *(uint8_t*)0x7fff001fed89 = t347;
    *(uint64_t*)0x7fff001fed88 = v3081;

    // 0x141e4da48: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fecf7 = 0x6c;
    *(uint8_t*)0x7fff001fecf6 = 0xe7;
    *(uint8_t*)0x7fff001fecf5 = 0xcb;
    *(uint8_t*)0x7fff001fecf4 = 0xe7;
    *(uint8_t*)0x7fff001fecf3 = 0x51;
    *(uint8_t*)0x7fff001fecf2 = 0x32;
    *(uint8_t*)0x7fff001fecf1 = 0x9c;
    *(uint64_t*)0x7fff001fecf0 = v2922;

    // 0x141e4da65: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf7006b0ecc107cf6;

    // 0x141e4da75: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x141e4dac3: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x141e4daca: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3252;

    // 0x141e4dae4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t348;
    *(uint8_t*)0x7fff001fed76 = t349;
    *(uint8_t*)0x7fff001fed75 = t350;
    *(uint8_t*)0x7fff001fed74 = t351;
    *(uint8_t*)0x7fff001fed73 = t352;
    *(uint8_t*)0x7fff001fed72 = t353;
    *(uint8_t*)0x7fff001fed71 = t354;
    *(uint64_t*)0x7fff001fed70 = v2941;

    // 0x141e4db08: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t355;

    // 0x141e4db13: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141e4db51: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x141e4db76: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t363;
    *(uint8_t*)0x7fff001fedb6 = t364;
    *(uint8_t*)0x7fff001fedb5 = t365;
    *(uint8_t*)0x7fff001fedb4 = t366;
    *(uint8_t*)0x7fff001fedb3 = t367;
    *(uint8_t*)0x7fff001fedb2 = t368;
    *(uint8_t*)0x7fff001fedb1 = t369;
    *(uint64_t*)0x7fff001fedb0 = v3377;

    // 0x141e4db8a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v3514;

    // 0x141e4dba2: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xde5da838933c7437;

    // 0x141e4dba5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e4dbb6: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xde5da838933c7438;

    // 0x141e4dc47: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x141e4dc69: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v3796;

    // 0x141e4dc95: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3768;

    // 0x141e4dcb9: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t384;
    *(uint8_t*)0x7fff001fed26 = t385;
    *(uint8_t*)0x7fff001fed25 = t386;
    *(uint8_t*)0x7fff001fed24 = t387;
    *(uint8_t*)0x7fff001fed23 = t388;
    *(uint8_t*)0x7fff001fed22 = t389;
    *(uint8_t*)0x7fff001fed21 = t390;
    *(uint64_t*)0x7fff001fed20 = v3908;

    // 0x141e4dd72: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4110;

    // 0x141e4ddb5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2847;

    // 0x141e4ddde: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4233;

    // 0x141e4dde6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4246;

    // 0x141e4ddf0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v4261;

    // 0x141e4ded7: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff06f = t398;
    *(uint8_t*)0x7fff001ff06e = t399;
    *(uint8_t*)0x7fff001ff06d = t400;
    *(uint8_t*)0x7fff001ff06c = t401;
    *(uint8_t*)0x7fff001ff06b = t402;
    *(uint8_t*)0x7fff001ff06a = t403;
    *(uint8_t*)0x7fff001ff069 = t404;
    *(uint64_t*)0x7fff001ff068 = v4502;

    // 0x141e4def2: cmp r14, rax
    *(bytes<0>*)<sym> = t405;

    // 0x141e4df05: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4558;

    // 0x141e4dff7: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4839;

    // 0x141e4e022: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4887;

    // 0x141e4e05e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4962;

    // 0x141e4e06c: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x50;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0xfd;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0x89;
    *(uint8_t*)0x7fff001fed41 = 0x32;
    *(uint64_t*)0x7fff001fed40 = v4991;

    // 0x141e4e076: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
    *(uint64_t*)0x7fff001fee20 = v4885;

    // 0x141e4e096: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5046;

    // 0x141e4e1a1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5349;

    // 0x141e4e1c5: mov dword ptr [rbp - 0xac], r10d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x141e4e206: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5439;

    // 0x141e4e27c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5573;

    // 0x141e4e283: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t413;
    *(uint8_t*)0x7fff001fedd6 = t414;
    *(uint8_t*)0x7fff001fedd5 = t415;
    *(uint8_t*)0x7fff001fedd4 = t416;
    *(uint8_t*)0x7fff001fedd3 = t417;
    *(uint8_t*)0x7fff001fedd2 = t418;
    *(uint8_t*)0x7fff001fedd1 = t419;
    *(uint64_t*)0x7fff001fedd0 = v5618;

    // 0x141e4e316: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5815;

    // 0x141e4e31d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t420;
    *(uint8_t*)0x7fff001fedae = t421;
    *(uint8_t*)0x7fff001fedad = t422;
    *(uint8_t*)0x7fff001fedac = t423;
    *(uint8_t*)0x7fff001fedab = t424;
    *(uint8_t*)0x7fff001fedaa = t425;
    *(uint8_t*)0x7fff001feda9 = t426;
    *(uint64_t*)0x7fff001feda8 = v5839;

    // 0x141e4e372: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
    *(uint64_t*)0x7fff001feda0 = v5961;

    // 0x141e4e3a1: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4e3aa: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141e4e3d3: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4e3da: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e4e3ef: test eax, 0x7ffe0001
    *(bytes<0>*)<sym> = 0x7ffe0001;

    // 0x141e4e3f9: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141e4e458: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v6310;

    // 0x141e4e4ec: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6474;

    // 0x141e4e507: movzx edx, al
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x141e4e564: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t443;
    *(uint8_t*)0x7fff001fed9e = t444;
    *(uint8_t*)0x7fff001fed9d = t445;
    *(uint8_t*)0x7fff001fed9c = t446;
    *(uint8_t*)0x7fff001fed9b = t447;
    *(uint8_t*)0x7fff001fed9a = t448;
    *(uint8_t*)0x7fff001fed99 = t449;
    *(uint64_t*)0x7fff001fed98 = v6617;

    // 0x141e4e627: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t450;
    *(uint8_t*)0x7fff001fedbe = t451;
    *(uint8_t*)0x7fff001fedbd = t452;
    *(uint8_t*)0x7fff001fedbc = t453;
    *(uint8_t*)0x7fff001fedbb = t454;
    *(uint8_t*)0x7fff001fedba = t455;
    *(uint8_t*)0x7fff001fedb9 = t456;
    *(uint64_t*)0x7fff001fedb8 = v6849;

    // 0x141e4e686: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v6952;

    // 0x141e4e707: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
    *(uint64_t*)0x7fff001fee10 = v7080;

    // 0x141e4e70f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7109;

    // 0x141e4e719: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t471;
    *(uint8_t*)0x7fff001fed8e = t472;
    *(uint8_t*)0x7fff001fed8d = t473;
    *(uint8_t*)0x7fff001fed8c = t474;
    *(uint8_t*)0x7fff001fed8b = t475;
    *(uint8_t*)0x7fff001fed8a = t476;
    *(uint8_t*)0x7fff001fed89 = t477;
    *(uint64_t*)0x7fff001fed88 = v7132;

    // 0x141e4e724: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7151;

    // 0x141e4e72f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v7168;

    // 0x141e4e73f: mov eax, edx
    *(bytes<0>*)<sym> = t485;

    // 0x141e4e741: and eax, esi
    *(bytes<0>*)<sym> = t486;

    // 0x141e4e743: mov ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x141e4e745: and ecx, 0x14fdc2
    *(bytes<0>*)<sym> = t487;

    // 0x141e4e74b: add ecx, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x141e4e74d: lea r12d, [rdx + 0x34fdc2]
    *(bytes<0>*)<sym> = t489;

    // 0x141e4e754: and r12d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x141e4e757: neg ecx
    *(bytes<0>*)<sym> = t491;

    // 0x141e4e759: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t492;

    // 0x141e4e75c: add ebx, 0x34fdc2
    *(bytes<0>*)<sym> = t493;

    // 0x141e4e762: and ebx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x141e4e76b: mov r13d, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x141e4e76e: and r13d, esi
    *(bytes<0>*)<sym> = t496;

    // 0x141e4e778: and ecx, 0x1e2913
    *(bytes<0>*)<sym> = t497;

    // 0x141e4e780: cmp ebx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x141e4e787: cmp r12d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141e4e78a: adc r15d, 0xf1489
    *(bytes<0>*)<sym> = t500;

    // 0x141e4e794: sub eax, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x141e4e796: sub eax, edi
    *(bytes<0>*)<sym> = t502;

    // 0x141e4e7a2: and r12d, esi
    *(bytes<0>*)<sym> = t503;

    // 0x141e4e7a5: and r15d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x141e4e7b3: and edx, 0xc542a
    *(bytes<0>*)<sym> = t505;

    // 0x141e4e7bb: cmp r12d, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x141e4e7da: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7430;

    // 0x141e4e7de: add ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141e4e7e0: neg ecx
    *(bytes<0>*)<sym> = t508;

    // 0x141e4e7e5: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t509;

    // 0x141e4e7ef: and r12d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x141e4e7f2: or r12d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x141e4e7f5: or r12d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141e4e7f8: cmp r15d, r13d
    *(bytes<0>*)<sym> = t513;

    // 0x141e4e806: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v7511;

    // 0x141e4e810: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v7524;

    // 0x141e4e81b: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v7537;

    // 0x141e4e826: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v7550;

    // 0x141e4e831: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7563;

    // 0x141e4e83f: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v7576;

    // 0x141e4e846: mov qword ptr [rcx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = t549;
    *(uint8_t*)0x7fff001fef6e = t550;
    *(uint8_t*)0x7fff001fef6d = t551;
    *(uint8_t*)0x7fff001fef6c = t552;
    *(uint8_t*)0x7fff001fef6b = t553;
    *(uint8_t*)0x7fff001fef6a = t554;
    *(uint8_t*)0x7fff001fef69 = t555;
    *(uint64_t*)0x7fff001fef68 = v6757;

    // 0x141e4e851: mov qword ptr [rcx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t556;
    *(uint8_t*)0x7fff001fef96 = t557;
    *(uint8_t*)0x7fff001fef95 = t558;
    *(uint8_t*)0x7fff001fef94 = t559;
    *(uint8_t*)0x7fff001fef93 = t560;
    *(uint8_t*)0x7fff001fef92 = t561;
    *(uint8_t*)0x7fff001fef91 = t562;
    *(uint64_t*)0x7fff001fef90 = v7600;

    // 0x141e4e85c: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t563;
    *(uint8_t*)0x7fff001fef9e = t564;
    *(uint8_t*)0x7fff001fef9d = t565;
    *(uint8_t*)0x7fff001fef9c = t566;
    *(uint8_t*)0x7fff001fef9b = t567;
    *(uint8_t*)0x7fff001fef9a = t568;
    *(uint8_t*)0x7fff001fef99 = t569;
    *(uint64_t*)0x7fff001fef98 = v7613;

    // 0x141e4e863: mov qword ptr [rcx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7046;

    // 0x141e4e86a: mov qword ptr [rcx + 0x168], r11
    *(uint64_t*)0x7fff001fefa8 = v7054;

    // 0x141e4e874: adc eax, 0
    *(bytes<0>*)<sym> = t570;

    // 0x141e4e877: sub eax, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x141e4e88b: add eax, 0xe2a15
    *(bytes<0>*)<sym> = t572;

    // 0x141e4e8d0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
    *(uint64_t*)0x7fff001fefb0 = v7776;

    // 0x141e4e918: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7843;

    // 0x14040ce1f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x14040ce24;

    // 0x14040ce2c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x14040ce30;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t580;
    *(uint8_t*)0x7fff001feff6 = t581;
    *(uint8_t*)0x7fff001feff5 = t582;
    *(uint8_t*)0x7fff001feff4 = t583;
    *(uint8_t*)0x7fff001feff3 = t584;
    *(uint8_t*)0x7fff001feff2 = t585;
    *(uint8_t*)0x7fff001feff1 = t586;
    *(uint64_t*)0x7fff001feff0 = v8128;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t587;
    *(uint8_t*)0x7fff001fefee = t588;
    *(uint8_t*)0x7fff001fefed = t589;
    *(uint8_t*)0x7fff001fefec = t590;
    *(uint8_t*)0x7fff001fefeb = t591;
    *(uint8_t*)0x7fff001fefea = t592;
    *(uint8_t*)0x7fff001fefe9 = t593;
    *(uint64_t*)0x7fff001fefe8 = v8136;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v8168;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v8166;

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
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;
```

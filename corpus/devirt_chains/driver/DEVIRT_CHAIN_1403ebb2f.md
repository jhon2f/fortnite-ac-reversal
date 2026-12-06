# Devirtualized pseudocode — chain driver_1403ebb2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ebb2f` |
| seed | `0xe89439bf8dd50ea4` |
| insns_emulated | `3736` |
| expected_insns | `1157` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4a0b3a8c3921228e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1123 |
| raw mem_writes | 6303 |
| stmts after lifting | 2549 |
| constant-only writes before fold | 1258 |
| constant-only writes after fold  | 1258 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x75000afe055d46b1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x4a0b3a8c39212290
```

## CSE common sub-expressions

```
    t1 = (v3274 * v2805)
    t2 = (v3293 & v3289)
    t3 = (v3315 & v3317)
    t4 = (v3335 >> 0x25)
    t5 = zext<?>(v3363)
    t6 = (v3364 << 0x25)
    t7 = (v3372 | v3319)
    t8 = (v3441 * v3276)
    t9 = (v3449 ^ v3447)
   t10 = (v3451 * v3447)
   t11 = (v3462 >> 0x3c)
   t12 = (v3471 >> 0x20)
   t13 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t14 = (v3489 ^ v3487)
   t15 = (v3491 * v3487)
   t16 = (v3502 >> 0x3c)
   t17 = (v3511 >> 0x20)
   t18 = (v3513 >> (zext<64>(extract<7:0>(v3504)) & 0x3f))
   t19 = (v3480 ^ v3458)
   t20 = (v3527 * v3447)
   t21 = (v3520 ^ v3498)
   t22 = (v3538 * v3487)
   t23 = (v3534 ^ v3545)
   t24 = (v3558 ^ v3549)
   t25 = (v3569 ^ v3567)
   t26 = (v3582 * v3567)
   t27 = (v3593 >> 0x3c)
   t28 = (v3602 >> 0x20)
   t29 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t30 = (v3611 ^ v3589)
   t31 = (v3618 * v3567)
   t32 = (v3625 ^ v3556)
   t33 = (v3647 ^ v3629)
   t34 = (v3665 - v3379)
   t35 = (v3698 * v3700)
   t36 = (v3706 * v3700)
   t37 = (v3708 + v3712)
   t38 = (v3649 | v3560)
   t39 = concat(0x0, ((v3734 == 1) ? 0x1 : 0x0))
   t40 = (v3443 ^ v3738)
   t41 = (v3740 * v3738)
   t42 = (v3751 >> 0x3c)
   t43 = (v3760 >> 0x20)
   t44 = (v3762 >> (zext<64>(extract<7:0>(v3753)) & 0x3f))
   t45 = (v3769 ^ v3747)
   t46 = (v3776 * v3738)
   t47 = (v3783 ^ v3556)
   t48 = concat(0x0, ((v3802 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3810)
   t50 = (v3833 + v3702)
   t51 = (v3714 * v3818)
   t52 = (v3841 + v3849)
   t53 = (v3869 + v3861)
   t54 = (v3922 & v3930)
   t55 = zext<?>(v3954)
   t56 = (v3955 << 0x25)
   t57 = (v3963 | v3932)
   t58 = (v3977 - v3970)
   t59 = (v4002 * v3059)
   t60 = zext<?>(v4017)
   t61 = zext<?>(v4040)
   t62 = zext<?>(v4054)
   t63 = zext<?>(v4062)
   t64 = zext<?>(v4070)
   t65 = zext<?>(v4085)
   t66 = zext<?>(v4088)
   t67 = concat(extract<63:16>(v4089), extract<15:0>(v4088))
   t68 = zext<?>(v4135)
   t69 = zext<?>(v4144)
   t70 = zext<?>(v4152)
   t71 = (v4242 * v2805)
   t72 = (v4250 ^ v4248)
   t73 = (v4252 * v4248)
   t74 = (v4263 >> 0x3c)
   t75 = (v4272 >> 0x20)
   t76 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t77 = (v4281 ^ v4259)
   t78 = (v4297 ^ v4295)
   t79 = (v4299 * v4295)
   t80 = (v4310 >> 0x3c)
   t81 = (v4319 >> 0x20)
   t82 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t83 = (v4288 * v4248)
   t84 = (v4328 ^ v4306)
   t85 = (v4339 * v4295)
   t86 = (v4335 ^ v4346)
   t87 = (v4359 ^ v4357)
   t88 = (v4372 * v4357)
   t89 = (v4383 >> 0x3c)
   t90 = (v4392 >> 0x20)
   t91 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t92 = (v4408 ^ v4350)
   t93 = (v4401 ^ v4379)
   t94 = (v4417 * v4357)
   t95 = (v4424 ^ v4346)
   t96 = (v4448 ^ v4428)
   t97 = (v4469 * v4471)
   t98 = (v4473 + v4461)
   t99 = (v4450 | v4410)
  t100 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
  t101 = (v4244 ^ v4505)
  t102 = (v4507 * v4505)
  t103 = (v4518 >> 0x3c)
  t104 = (v4527 >> 0x20)
  t105 = (v4529 >> (zext<64>(extract<7:0>(v4520)) & 0x3f))
  t106 = (v4536 ^ v4514)
  t107 = (v4567 * v4505)
  t108 = (v4574 ^ v4435)
  t109 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4599)
  t111 = (v4234 * v4607)
  t112 = (v4640 + v4461)
  t113 = (v4632 * v4471)
  t114 = (v4665 + v4461)
  t115 = (v4838 * v4644)
  t116 = (v4879 + v4855)
  t117 = (v4933 * v4935)
  t118 = (v4925 + v4937)
  t119 = (v4951 * v4935)
  t120 = (v4958 + v4861)
  t121 = (v4941 * v4471)
  t122 = (v4962 - v4848)
  t123 = (v4976 + v4970)
  t124 = (v5057 + v4935)
  t125 = (v5098 * v4974)
  t126 = (v5126 + v5114)
  t127 = (v5195 ^ v5191)
  t128 = (v5197 * v5191)
  t129 = (v5208 >> 0x3c)
  t130 = (v5217 >> 0x20)
  t131 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t132 = (v5226 ^ v5204)
  t133 = (v5244 ^ v5242)
  t134 = (v5246 * v5242)
  t135 = (v5257 >> 0x3c)
  t136 = (v5266 >> 0x20)
  t137 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t138 = (v5240 * v5191)
  t139 = (v5275 ^ v5253)
  t140 = (v5286 * v5242)
  t141 = (v5299 ^ v5297)
  t142 = (v5301 * v5297)
  t143 = (v5312 >> 0x3c)
  t144 = (v5321 >> 0x20)
  t145 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
  t146 = (v5330 ^ v5308)
  t147 = (v5337 * v5297)
  t148 = (v5344 ^ v5293)
  t149 = (v5355 ^ v5348)
  t150 = (v5366 ^ v5364)
  t151 = (v5370 * v5364)
  t152 = (v5381 >> 0x3c)
  t153 = (v5390 >> 0x20)
  t154 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
  t155 = (v5399 ^ v5377)
  t156 = (v5406 * v5364)
  t157 = (v5413 ^ v5293)
  t158 = (v5424 ^ v5417)
  t159 = (v5282 ^ v5293)
  t160 = (v5468 + v5450)
  t161 = (v5426 | v5357)
  t162 = concat(0x0, ((v5490 == 1) ? 0x1 : 0x0))
  t163 = (v5496 ^ v5494)
  t164 = (v5498 * v5494)
  t165 = (v5509 >> 0x3c)
  t166 = (v5518 >> 0x20)
  t167 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t168 = (v5527 ^ v5505)
  t169 = (v5534 * v5494)
  t170 = (v5541 ^ v5293)
  t171 = concat(0x0, ((v5567 == 1) ? 0x1 : 0x0))
  t172 = (v5573 ^ v5571)
  t173 = (v5575 * v5571)
  t174 = (v5586 >> 0x3c)
  t175 = (v5595 >> 0x20)
  t176 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t177 = zext<?>(v5611)
  t178 = (v5604 ^ v5582)
  t179 = (v5630 * v5571)
  t180 = (v5637 ^ v4346)
  t181 = (v5470 * v5612)
  t182 = (v5689 - v5661)
  t183 = (v5711 - v5703)
  t184 = (v5721 + v5713)
  t185 = (v6126 - v6133)
  t186 = (v6149 + v6141)
  t187 = (v5687 - v6133)
  t188 = (v6590 - v6133)
  t189 = (v6620 ^ v6616)
  t190 = (v6622 * v6616)
  t191 = (v6633 >> 0x3c)
  t192 = (v6642 >> 0x20)
  t193 = (v6644 >> (zext<64>(extract<7:0>(v6635)) & 0x3f))
  t194 = (v6658 + v6608)
  t195 = (v6651 ^ v6629)
  t196 = (v6688 * v6616)
  t197 = (v6695 ^ v3556)
  t198 = (v6699 - v6133)
  t199 = (v6742 + v6734)
  t200 = (v6133 + v2792)
  t201 = (v6834 * v6836)
  t202 = (v6826 - v6838)
  t203 = (v6858 + v6850)
  t204 = (v6878 - v6842)
  t205 = (v6903 + v6895)
  t206 = (v6947 + v6939)
  t207 = (v6965 - v6842)
  t208 = (v6975 - v6842)
  t209 = (v6977 + v4173)
  t210 = (v7117 ^ v7125)
  t211 = (v7134 * v7136)
  t212 = (v7136 - v7127)
  t213 = (v7142 * v7166)
  t214 = (v7138 - v7127)
  t215 = (v7127 + v7173)
  t216 = (v7177 - v7173)
  t217 = (v7235 ^ v7237)
  t218 = (v7239 - v7237)
  t219 = (v7365 * v7369)
  t220 = (0xffffffffffff264e + (v7631 + v6816))
  t221 = (v7753 * v7744)
  t222 = (v7892 - v7894)
  t223 = (v7918 - v7910)
  t224 = (v7928 + v7920)
  t225 = (v7950 - v7942)
  t226 = (v7974 - v7966)
  t227 = (v7984 + v7976)
  t228 = (v7994 * v7996)
  t229 = (v7998 + v7631)
  t230 = (v8027 + v8019)
  t231 = (v8049 + v8041)
  t232 = (v8065 * v7996)
  t233 = (v7996 * v8105)
  t234 = (v7631 + v8111)
  t235 = (v8105 + v8142)
  t236 = (v8248 * v8252)
  t237 = zext<?>(v8319)
  t238 = zext<?>(v8324)
  t239 = zext<?>(v8333)
  t240 = zext<?>(v8342)
  t241 = (v8347 * v8343)
  t242 = (v8349 - v8355)
  t243 = (v8317 - v8355)
  t244 = (v8405 - v8397)
  t245 = (v8429 - v8383)
  t246 = (v7966 + v2792)
  t247 = (v8516 + v8508)
  t248 = (v8553 + v8545)
  t249 = (v8107 + v2870)
  t250 = (v8623 + v8615)
  t251 = (v8625 + v7633)
  t252 = (v8807 * v8805)
  t253 = (v8813 >> 0x20)
  t254 = (v8822 >> 0x3c)
  t255 = (v8815 >> (zext<64>(extract<7:0>(v8824)) & 0x3f))
  t256 = (v8831 ^ v8809)
  t257 = (v8840 * v8805)
  t258 = (v8847 ^ v8801)
  t259 = (v8803 << 0x30)
  t260 = (v8858 | v8697)
  t261 = (v8872 * v8851)
  t262 = -(v8874)
  t263 = (v8890 * v8851)
  t264 = (v8896 ^ v8801)
  t265 = (v8898 ^ v8892)
  t266 = (v8912 * v8851)
  t267 = (v8918 - v8914)
  t268 = extract<63:56>(v2048)
  t269 = extract<55:48>(v2048)
  t270 = extract<47:40>(v2048)
  t271 = extract<39:32>(v2048)
  t272 = extract<31:24>(v2048)
  t273 = extract<23:16>(v2048)
  t274 = extract<15:8>(v2048)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2056)
  t297 = extract<55:48>(v2056)
  t298 = extract<47:40>(v2056)
  t299 = extract<39:32>(v2056)
  t300 = extract<31:24>(v2056)
  t301 = extract<23:16>(v2056)
  t302 = extract<15:8>(v2056)
  t303 = extract<63:56>(v2051)
  t304 = extract<55:48>(v2051)
  t305 = extract<47:40>(v2051)
  t306 = extract<39:32>(v2051)
  t307 = extract<31:24>(v2051)
  t308 = extract<23:16>(v2051)
  t309 = extract<15:8>(v2051)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2055)
  t318 = extract<55:48>(v2055)
  t319 = extract<47:40>(v2055)
  t320 = extract<39:32>(v2055)
  t321 = extract<31:24>(v2055)
  t322 = extract<23:16>(v2055)
  t323 = extract<15:8>(v2055)
  t324 = extract<63:56>(v2057)
  t325 = extract<55:48>(v2057)
  t326 = extract<47:40>(v2057)
  t327 = extract<39:32>(v2057)
  t328 = extract<31:24>(v2057)
  t329 = extract<23:16>(v2057)
  t330 = extract<15:8>(v2057)
  t331 = extract<63:56>(v2403)
  t332 = extract<55:48>(v2403)
  t333 = extract<47:40>(v2403)
  t334 = extract<39:32>(v2403)
  t335 = extract<31:24>(v2403)
  t336 = extract<23:16>(v2403)
  t337 = extract<15:8>(v2403)
  t338 = extract<63:56>(v2059)
  t339 = extract<55:48>(v2059)
  t340 = extract<47:40>(v2059)
  t341 = extract<39:32>(v2059)
  t342 = extract<31:24>(v2059)
  t343 = extract<23:16>(v2059)
  t344 = extract<15:8>(v2059)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2807)
  t353 = extract<55:48>(v2807)
  t354 = extract<47:40>(v2807)
  t355 = extract<39:32>(v2807)
  t356 = extract<31:24>(v2807)
  t357 = extract<23:16>(v2807)
  t358 = extract<15:8>(v2807)
  t359 = extract<63:56>(v2900)
  t360 = extract<55:48>(v2900)
  t361 = extract<47:40>(v2900)
  t362 = extract<39:32>(v2900)
  t363 = extract<31:24>(v2900)
  t364 = extract<23:16>(v2900)
  t365 = extract<15:8>(v2900)
  t366 = extract<63:56>(v2955)
  t367 = extract<55:48>(v2955)
  t368 = extract<47:40>(v2955)
  t369 = extract<39:32>(v2955)
  t370 = extract<31:24>(v2955)
  t371 = extract<23:16>(v2955)
  t372 = extract<15:8>(v2955)
  t373 = extract<63:56>(v2994)
  t374 = extract<55:48>(v2994)
  t375 = extract<47:40>(v2994)
  t376 = extract<39:32>(v2994)
  t377 = extract<31:24>(v2994)
  t378 = extract<23:16>(v2994)
  t379 = extract<15:8>(v2994)
  t380 = extract<63:56>(v3020)
  t381 = extract<55:48>(v3020)
  t382 = extract<47:40>(v3020)
  t383 = extract<39:32>(v3020)
  t384 = extract<31:24>(v3020)
  t385 = extract<23:16>(v3020)
  t386 = extract<15:8>(v3020)
  t387 = extract<63:56>(v3033)
  t388 = extract<55:48>(v3033)
  t389 = extract<47:40>(v3033)
  t390 = extract<39:32>(v3033)
  t391 = extract<31:24>(v3033)
  t392 = extract<23:16>(v3033)
  t393 = extract<15:8>(v3033)
  t394 = extract<63:56>(v3046)
  t395 = extract<55:48>(v3046)
  t396 = extract<47:40>(v3046)
  t397 = extract<39:32>(v3046)
  t398 = extract<31:24>(v3046)
  t399 = extract<23:16>(v3046)
  t400 = extract<15:8>(v3046)
  t401 = extract<63:56>(v3059)
  t402 = extract<55:48>(v3059)
  t403 = extract<47:40>(v3059)
  t404 = extract<39:32>(v3059)
  t405 = extract<31:24>(v3059)
  t406 = extract<23:16>(v3059)
  t407 = extract<15:8>(v3059)
  t408 = extract<63:56>(v2805)
  t409 = extract<55:48>(v2805)
  t410 = extract<47:40>(v2805)
  t411 = extract<39:32>(v2805)
  t412 = extract<31:24>(v2805)
  t413 = extract<23:16>(v2805)
  t414 = extract<15:8>(v2805)
  t415 = extract<63:56>(v3295)
  t416 = extract<55:48>(v3295)
  t417 = extract<47:40>(v3295)
  t418 = extract<39:32>(v3295)
  t419 = extract<31:24>(v3295)
  t420 = extract<23:16>(v3295)
  t421 = extract<15:8>(v3295)
  t422 = extract<63:56>(v3337)
  t423 = extract<55:48>(v3337)
  t424 = extract<47:40>(v3337)
  t425 = extract<39:32>(v3337)
  t426 = extract<31:24>(v3337)
  t427 = extract<23:16>(v3337)
  t428 = extract<15:8>(v3337)
  t429 = (v3319 - v3302)
  t430 = (extract<31:0>(v3337) + zext<?>(v3357))
  t431 = extract<63:56>(v3443)
  t432 = extract<55:48>(v3443)
  t433 = extract<47:40>(v3443)
  t434 = extract<39:32>(v3443)
  t435 = extract<31:24>(v3443)
  t436 = extract<23:16>(v3443)
  t437 = extract<15:8>(v3443)
  t438 = extract<63:56>(v3556)
  t439 = extract<55:48>(v3556)
  t440 = extract<47:40>(v3556)
  t441 = extract<39:32>(v3556)
  t442 = extract<31:24>(v3556)
  t443 = extract<23:16>(v3556)
  t444 = extract<15:8>(v3556)
  t445 = (v3787 - v3794)
  t446 = (extract<31:0>(v3808) & extract<31:0>(v3736))
  t447 = extract<63:56>(v3811)
  t448 = extract<55:48>(v3811)
  t449 = extract<47:40>(v3811)
  t450 = extract<39:32>(v3811)
  t451 = extract<31:24>(v3810)
  t452 = extract<23:16>(v3810)
  t453 = extract<15:8>(v3810)
  t454 = (v3932 - v3295)
  t455 = (extract<31:0>(v3337) + zext<?>(v3948))
  t456 = extract<63:56>(v3987)
  t457 = extract<55:48>(v3987)
  t458 = extract<47:40>(v3987)
  t459 = extract<39:32>(v3987)
  t460 = extract<31:24>(v3987)
  t461 = extract<23:16>(v3987)
  t462 = extract<15:8>(v3987)
  t463 = extract<31:0>(v4004)
  t464 = extract<63:56>(v4004)
  t465 = extract<55:48>(v4004)
  t466 = extract<47:40>(v4004)
  t467 = extract<39:32>(v4004)
  t468 = extract<31:24>(v4004)
  t469 = extract<23:16>(v4004)
  t470 = extract<15:8>(v4004)
  t471 = (v4040 & 0x1ffff)
  t472 = (v4017 & 0x1ffff)
  t473 = (v4085 >> 0x11)
  t474 = extract<31:0>(v4127)
  t475 = (v4135 << 0x11)
  t476 = (v4144 | v4070)
  t477 = extract<63:56>(v4244)
  t478 = extract<55:48>(v4244)
  t479 = extract<47:40>(v4244)
  t480 = extract<39:32>(v4244)
  t481 = extract<31:24>(v4244)
  t482 = extract<23:16>(v4244)
  t483 = extract<15:8>(v4244)
  t484 = extract<63:56>(v4346)
  t485 = extract<55:48>(v4346)
  t486 = extract<47:40>(v4346)
  t487 = extract<39:32>(v4346)
  t488 = extract<31:24>(v4346)
  t489 = extract<23:16>(v4346)
  t490 = extract<15:8>(v4346)
  t491 = extract<31:24>(v4152)
  t492 = extract<23:16>(v4152)
  t493 = extract<15:8>(v4152)
  t494 = extract<63:56>(v4554)
  t495 = extract<55:48>(v4554)
  t496 = extract<47:40>(v4554)
  t497 = extract<39:32>(v4554)
  t498 = extract<31:24>(v4554)
  t499 = extract<23:16>(v4554)
  t500 = extract<15:8>(v4554)
  t501 = (v4578 - v4585)
  t502 = (extract<31:0>(v4597) & extract<31:0>(v4503))
  t503 = extract<63:56>(v4607)
  t504 = extract<55:48>(v4607)
  t505 = extract<47:40>(v4607)
  t506 = extract<39:32>(v4607)
  t507 = extract<31:24>(v4599)
  t508 = extract<23:16>(v4599)
  t509 = extract<15:8>(v4599)
  t510 = extract<63:56>(v4700)
  t511 = extract<55:48>(v4700)
  t512 = extract<47:40>(v4700)
  t513 = extract<39:32>(v4700)
  t514 = extract<31:24>(v4700)
  t515 = extract<23:16>(v4700)
  t516 = extract<15:8>(v4700)
  t517 = extract<63:56>(v5450)
  t518 = extract<55:48>(v5450)
  t519 = extract<47:40>(v5450)
  t520 = extract<39:32>(v5450)
  t521 = extract<31:24>(v5450)
  t522 = extract<23:16>(v5450)
  t523 = extract<15:8>(v5450)
  t524 = (v5545 - v5552)
  t525 = (extract<31:0>(v5569) & extract<31:0>(v5492))
  t526 = extract<63:56>(v5612)
  t527 = extract<55:48>(v5612)
  t528 = extract<47:40>(v5612)
  t529 = extract<39:32>(v5612)
  t530 = extract<31:24>(v5611)
  t531 = extract<23:16>(v5611)
  t532 = extract<15:8>(v5611)
  t533 = extract<63:56>(v5641)
  t534 = extract<55:48>(v5641)
  t535 = extract<47:40>(v5641)
  t536 = extract<39:32>(v5641)
  t537 = extract<31:24>(v5641)
  t538 = extract<23:16>(v5641)
  t539 = extract<15:8>(v5641)
  t540 = extract<63:56>(v7085)
  t541 = extract<55:48>(v7085)
  t542 = extract<47:40>(v7085)
  t543 = extract<39:32>(v7085)
  t544 = extract<31:24>(v7085)
  t545 = extract<23:16>(v7085)
  t546 = extract<15:8>(v7085)
  t547 = extract<63:56>(v7239)
  t548 = extract<55:48>(v7239)
  t549 = extract<47:40>(v7239)
  t550 = extract<39:32>(v7239)
  t551 = extract<31:24>(v7239)
  t552 = extract<23:16>(v7239)
  t553 = extract<15:8>(v7239)
  t554 = extract<63:56>(v7387)
  t555 = extract<55:48>(v7387)
  t556 = extract<47:40>(v7387)
  t557 = extract<39:32>(v7387)
  t558 = extract<31:24>(v7387)
  t559 = extract<23:16>(v7387)
  t560 = extract<15:8>(v7387)
  t561 = extract<63:56>(v7633)
  t562 = extract<55:48>(v7633)
  t563 = extract<47:40>(v7633)
  t564 = extract<39:32>(v7633)
  t565 = extract<31:24>(v7633)
  t566 = extract<23:16>(v7633)
  t567 = extract<15:8>(v7633)
  t568 = extract<63:56>(v7659)
  t569 = extract<55:48>(v7659)
  t570 = extract<47:40>(v7659)
  t571 = extract<39:32>(v7659)
  t572 = extract<31:24>(v7659)
  t573 = extract<23:16>(v7659)
  t574 = extract<15:8>(v7659)
  t575 = extract<63:56>(v7227)
  t576 = extract<55:48>(v7227)
  t577 = extract<47:40>(v7227)
  t578 = extract<39:32>(v7227)
  t579 = extract<31:24>(v7227)
  t580 = extract<23:16>(v7227)
  t581 = extract<15:8>(v7227)
  t582 = extract<63:56>(v7269)
  t583 = extract<55:48>(v7269)
  t584 = extract<47:40>(v7269)
  t585 = extract<39:32>(v7269)
  t586 = extract<31:24>(v7269)
  t587 = extract<23:16>(v7269)
  t588 = extract<15:8>(v7269)
  t589 = extract<63:56>(v7694)
  t590 = extract<55:48>(v7694)
  t591 = extract<47:40>(v7694)
  t592 = extract<39:32>(v7694)
  t593 = extract<31:24>(v7694)
  t594 = extract<23:16>(v7694)
  t595 = extract<15:8>(v7694)
  t596 = extract<63:56>(v7765)
  t597 = extract<55:48>(v7765)
  t598 = extract<47:40>(v7765)
  t599 = extract<39:32>(v7765)
  t600 = extract<31:24>(v7765)
  t601 = extract<23:16>(v7765)
  t602 = extract<15:8>(v7765)
  t603 = extract<63:56>(v8065)
  t604 = extract<55:48>(v8065)
  t605 = extract<47:40>(v8065)
  t606 = extract<39:32>(v8065)
  t607 = extract<31:24>(v8065)
  t608 = extract<23:16>(v8065)
  t609 = extract<15:8>(v8065)
  t610 = extract<63:56>(v8270)
  t611 = extract<55:48>(v8270)
  t612 = extract<47:40>(v8270)
  t613 = extract<39:32>(v8270)
  t614 = extract<31:24>(v8270)
  t615 = extract<23:16>(v8270)
  t616 = extract<15:8>(v8270)
  t617 = (0x58989403 * extract<31:0>(v8317))
  t618 = (0x2f6c850c + v8319)
  t619 = (v8324 + 0xa4fb49ad)
  t620 = extract<63:56>(v8487)
  t621 = extract<55:48>(v8487)
  t622 = extract<47:40>(v8487)
  t623 = extract<39:32>(v8487)
  t624 = extract<31:24>(v8487)
  t625 = extract<23:16>(v8487)
  t626 = extract<15:8>(v8487)
  t627 = extract<63:56>(v8526)
  t628 = extract<55:48>(v8526)
  t629 = extract<47:40>(v8526)
  t630 = extract<39:32>(v8526)
  t631 = extract<31:24>(v8526)
  t632 = extract<23:16>(v8526)
  t633 = extract<15:8>(v8526)
  t634 = extract<63:56>(v8679)
  t635 = extract<55:48>(v8679)
  t636 = extract<47:40>(v8679)
  t637 = extract<39:32>(v8679)
  t638 = extract<31:24>(v8679)
  t639 = extract<23:16>(v8679)
  t640 = extract<15:8>(v8679)
  t641 = extract<63:56>(v8687)
  t642 = extract<55:48>(v8687)
  t643 = extract<47:40>(v8687)
  t644 = extract<39:32>(v8687)
  t645 = extract<31:24>(v8687)
  t646 = extract<23:16>(v8687)
  t647 = extract<15:8>(v8687)
  t648 = extract<63:56>(v8719)
  t649 = extract<55:48>(v8719)
  t650 = extract<47:40>(v8719)
  t651 = extract<39:32>(v8719)
  t652 = extract<31:24>(v8719)
  t653 = extract<23:16>(v8719)
  t654 = extract<15:8>(v8719)
  t655 = extract<63:56>(v8717)
  t656 = extract<55:48>(v8717)
  t657 = extract<47:40>(v8717)
  t658 = extract<39:32>(v8717)
  t659 = extract<31:24>(v8717)
  t660 = extract<23:16>(v8717)
  t661 = extract<15:8>(v8717)
  t662 = extract<7:0>(v8865)
  t663 = (0x2 * extract<7:0>(v8865))
  t664 = (0x3 * extract<7:0>(v8865))
  t665 = (0x4 * extract<7:0>(v8865))
  t666 = (0x5 * extract<7:0>(v8865))
  t667 = (0x6 * extract<7:0>(v8865))
  t668 = (0x7 * extract<7:0>(v8865))
  t669 = (0x8 * extract<7:0>(v8865))
  t670 = (0x9 * extract<7:0>(v8865))
  t671 = (0xa * extract<7:0>(v8865))
  t672 = (0xb * extract<7:0>(v8865))
  t673 = (0xc * extract<7:0>(v8865))
  t674 = (0xd * extract<7:0>(v8865))
  t675 = (0xe * extract<7:0>(v8865))
  t676 = (0xf * extract<7:0>(v8865))
  t677 = (0x10 * extract<7:0>(v8865))
  t678 = (0x11 * extract<7:0>(v8865))
  t679 = (0x12 * extract<7:0>(v8865))
  t680 = (0x13 * extract<7:0>(v8865))
  t681 = (0x14 * extract<7:0>(v8865))
  t682 = (0x15 * extract<7:0>(v8865))
  t683 = (0x16 * extract<7:0>(v8865))
  t684 = (0x17 * extract<7:0>(v8865))
  t685 = (0x18 * extract<7:0>(v8865))
  t686 = (0x19 * extract<7:0>(v8865))
  t687 = (0x1a * extract<7:0>(v8865))
  t688 = (0x1b * extract<7:0>(v8865))
  t689 = (0x1c * extract<7:0>(v8865))
  t690 = (0x1d * extract<7:0>(v8865))
  t691 = (0x1e * extract<7:0>(v8865))
  t692 = (0x1f * extract<7:0>(v8865))
  t693 = (0x20 * extract<7:0>(v8865))
  t694 = (0x21 * extract<7:0>(v8865))
  t695 = (0x22 * extract<7:0>(v8865))
  t696 = (0x23 * extract<7:0>(v8865))
  t697 = (0x24 * extract<7:0>(v8865))
  t698 = (0x25 * extract<7:0>(v8865))
  t699 = (0x26 * extract<7:0>(v8865))
  t700 = (0x27 * extract<7:0>(v8865))
  t701 = (0x28 * extract<7:0>(v8865))
  t702 = (0x29 * extract<7:0>(v8865))
  t703 = (0x2a * extract<7:0>(v8865))
  t704 = (0x2b * extract<7:0>(v8865))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018a46a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ed08a8: mov rbp, rsp
    rbp = v2770;

    // 0x141ed08b2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ed08bd: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x141ed08c2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ed08ce: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141ed08d6: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ed0910: mov r11, r8
    r11 = v2864;

    // 0x141ed091a: mov r8, rdx
    r8 = v2820;

    // 0x141ed0920: mov rdx, rax
    rdx = v2872;

    // 0x141ed0933: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141ed094a: add rcx, rsi
    rcx = v2928;

    // 0x141ed0954: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141ed096f: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141ed097b: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141ed098a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141ed0999: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141ed09a5: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141ed09b4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ed09c3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141ed09f7: mov rcx, rbx
    rcx = v2981;

    // 0x141ed0a10: mov rsi, r8
    rsi = v2870;

    // 0x141ed0a3c: sub rax, rdi
    rax = v3194;

    // 0x141ed0a4f: add rdx, rdi
    rdx = v3220;

    // 0x141ed0a5a: add rdx, rsi
    rdx = v3228;

    // 0x141ed0a79: mov rsi, r10
    rsi = v2805;

    // 0x141ed0a80: imul rbx, r10
    rbx = t1;

    // 0x141ed0a8e: and rax, rbx
    rax = t2;

    // 0x141ed0a91: mov rdi, rax
    rdi = v3295;

    // 0x141ed0a98: lea rax, [rdx + rbx]
    rax = v3289;

    // 0x141ed0aa6: and rax, r8
    rax = t3;

    // 0x141ed0aa9: mov r10, rdx
    r10 = v3261;

    // 0x141ed0ab0: mov rdx, rbx
    rdx = v3289;

    // 0x141ed0ab3: shr rdx, 0x25
    rdx = t4;

    // 0x141ed0abe: adc r10d, edx
    r10 = t5;

    // 0x141ed0ac1: shl r10, 0x25
    r10 = t6;

    // 0x141ed0ac5: or r10, rax
    r10 = t7;

    // 0x141ed0b03: imul r14, rsi
    r14 = t8;

    // 0x141ed0b11: mov rsi, r14
    rsi = v3443;

    // 0x141ed0b14: xor rsi, rdx
    rsi = t9;

    // 0x141ed0b17: imul rsi, rdx
    rsi = t10;

    // 0x141ed0b1b: mov rcx, rsi
    rcx = v3458;

    // 0x141ed0b1e: shr rcx, 0x3c
    rcx = t11;

    // 0x141ed0b22: mov rax, rsi
    rax = v3458;

    // 0x141ed0b25: shr rax, 0x20
    rax = t12;

    // 0x141ed0b29: shr rax, cl
    rax = t13;

    // 0x141ed0b36: mov r11, r14
    r11 = v3443;

    // 0x141ed0b39: xor r11, r8
    r11 = t14;

    // 0x141ed0b3c: imul r11, r8
    r11 = t15;

    // 0x141ed0b40: mov rcx, r11
    rcx = v3498;

    // 0x141ed0b43: shr rcx, 0x3c
    rcx = t16;

    // 0x141ed0b47: mov r9, r11
    r9 = v3498;

    // 0x141ed0b4a: shr r9, 0x20
    r9 = t17;

    // 0x141ed0b4e: shr r9, cl
    r9 = t18;

    // 0x141ed0b51: xor rax, rsi
    rax = t19;

    // 0x141ed0b54: imul rax, rdx
    rax = t20;

    // 0x141ed0b58: xor r9, r11
    r9 = t21;

    // 0x141ed0b5b: imul r9, r8
    r9 = t22;

    // 0x141ed0b5f: xor rax, r9
    rax = t23;

    // 0x141ed0b62: mov r11, r9
    r11 = v3545;

    // 0x141ed0b6f: xor r9, rax
    r9 = t24;

    // 0x141ed0b7c: mov rdx, r14
    rdx = v3443;

    // 0x141ed0b86: xor rdx, rax
    rdx = t25;

    // 0x141ed0b89: imul rdx, rax
    rdx = t26;

    // 0x141ed0b8d: mov rcx, rdx
    rcx = v3589;

    // 0x141ed0b90: shr rcx, 0x3c
    rcx = t27;

    // 0x141ed0b94: mov r8, rdx
    r8 = v3589;

    // 0x141ed0b97: shr r8, 0x20
    r8 = t28;

    // 0x141ed0b9b: shr r8, cl
    r8 = t29;

    // 0x141ed0b9e: xor r8, rdx
    r8 = t30;

    // 0x141ed0ba1: imul r8, rax
    r8 = t31;

    // 0x141ed0ba5: xor r8, r11
    r8 = t32;

    // 0x141ed0bb9: xor rcx, r8
    rcx = t33;

    // 0x141ed0bc9: sub rsi, r10
    rsi = t34;

    // 0x141ed0bd3: imul rsi, rax
    rsi = v3667;

    // 0x141ed0bea: mov rax, qword ptr [rbp - 0x28]
    rax = v2955;

    // 0x141ed0bee: imul r8, rax
    r8 = t35;

    // 0x141ed0bfc: imul r12, rax
    r12 = t36;

    // 0x141ed0c07: add r12, rax
    r12 = t37;

    // 0x141ed0c0c: or rcx, r9
    rcx = t38;

    // 0x141ed0c0f: sete dil
    rdi = t39;

    // 0x141ed0c1d: xor r14, r9
    r14 = t40;

    // 0x141ed0c20: imul r14, r9
    r14 = t41;

    // 0x141ed0c24: mov rcx, r14
    rcx = v3747;

    // 0x141ed0c27: shr rcx, 0x3c
    rcx = t42;

    // 0x141ed0c2b: mov rax, r14
    rax = v3747;

    // 0x141ed0c2e: shr rax, 0x20
    rax = t43;

    // 0x141ed0c32: shr rax, cl
    rax = t44;

    // 0x141ed0c35: xor rax, r14
    rax = t45;

    // 0x141ed0c38: imul rax, r9
    rax = t46;

    // 0x141ed0c3c: xor rax, r11
    rax = t47;

    // 0x141ed0c55: sete al
    rax = t48;

    // 0x141ed0c58: and eax, edi
    rax = t49;

    // 0x141ed0c5a: mov rdx, rax
    rdx = v3811;

    // 0x141ed0c61: mov rax, qword ptr [rbp - 0x48]
    rax = v3152;

    // 0x141ed0c68: add rax, r8
    rax = t50;

    // 0x141ed0c6b: imul r12, rdx
    r12 = t51;

    // 0x141ed0c6f: add rax, r12
    rax = t52;

    // 0x141ed0c72: sub rax, r13
    rax = v3853;

    // 0x141ed0c7f: add rdx, rax
    rdx = t53;

    // 0x141ed0c89: add r15, r13
    r15 = v3879;

    // 0x141ed0c91: add r15, rdx
    r15 = v3887;

    // 0x141ed0ca6: add rbx, rdx
    rbx = v3289;

    // 0x141ed0cb3: and rbx, rax
    rbx = t54;

    // 0x141ed0cbe: adc edx, dword ptr [rbp - 0x40]
    rdx = t55;

    // 0x141ed0cc1: shl rdx, 0x25
    rdx = t56;

    // 0x141ed0cc5: or rdx, rbx
    rdx = t57;

    // 0x141ed0ccf: sub rax, rdx
    rax = t58;

    // 0x141ed0cd2: imul rax, qword ptr [rbp - 0x38]
    rax = v3979;

    // 0x141ed0ce5: imul rdi, qword ptr [rbp - 0x78]
    rdi = t59;

    // 0x141ed0cf0: lea eax, [rcx + rdi]
    rax = t60;

    // 0x141ed0cf3: mov ebx, eax
    rbx = t60;

    // 0x141ed0cf5: sub eax, r8d
    rax = t60;

    // 0x141ed0cf8: sub eax, r8d
    rax = t60;

    // 0x141ed0d00: mov r9d, edi
    r9 = t61;

    // 0x141ed0d0a: and r9d, esi
    r9 = t62;

    // 0x141ed0d0d: and ebx, esi
    rbx = t63;

    // 0x141ed0d0f: and eax, esi
    rax = t64;

    // 0x141ed0d14: mov esi, edi
    rsi = t65;

    // 0x141ed0d16: shr esi, 0x11
    rsi = t66;

    // 0x141ed0d27: adc si, cx
    rsi = t67;

    // 0x141ed0d2a: sub esi, r8d
    rsi = t68;

    // 0x141ed0d2d: shl esi, 0x11
    rsi = t69;

    // 0x141ed0d30: or esi, eax
    rsi = t70;

    // 0x141ed0d3c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2822;

    // 0x141ed0d57: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2981;

    // 0x141ed0d93: imul r8, qword ptr [rbp - 0x68]
    r8 = t71;

    // 0x141ed0da2: mov rax, r8
    rax = v4244;

    // 0x141ed0da5: xor rax, r9
    rax = t72;

    // 0x141ed0da8: imul rax, r9
    rax = t73;

    // 0x141ed0dac: mov rcx, rax
    rcx = v4259;

    // 0x141ed0daf: shr rcx, 0x3c
    rcx = t74;

    // 0x141ed0db3: mov r11, rax
    r11 = v4259;

    // 0x141ed0db6: shr r11, 0x20
    r11 = t75;

    // 0x141ed0dba: shr r11, cl
    r11 = t76;

    // 0x141ed0dbd: xor r11, rax
    r11 = t77;

    // 0x141ed0dca: mov r14, r8
    r14 = v4244;

    // 0x141ed0dcd: xor r14, r10
    r14 = t78;

    // 0x141ed0dd0: imul r14, r10
    r14 = t79;

    // 0x141ed0dd4: mov rcx, r14
    rcx = v4306;

    // 0x141ed0dd7: shr rcx, 0x3c
    rcx = t80;

    // 0x141ed0ddb: mov rax, r14
    rax = v4306;

    // 0x141ed0dde: shr rax, 0x20
    rax = t81;

    // 0x141ed0de2: shr rax, cl
    rax = t82;

    // 0x141ed0de5: imul r11, r9
    r11 = t83;

    // 0x141ed0de9: xor rax, r14
    rax = t84;

    // 0x141ed0dec: imul rax, r10
    rax = t85;

    // 0x141ed0df0: xor r11, rax
    r11 = t86;

    // 0x141ed0dfd: mov r10, r8
    r10 = v4244;

    // 0x141ed0e04: xor r10, r9
    r10 = t87;

    // 0x141ed0e07: imul r10, r9
    r10 = t88;

    // 0x141ed0e0b: mov rcx, r10
    rcx = v4379;

    // 0x141ed0e0e: shr rcx, 0x3c
    rcx = t89;

    // 0x141ed0e12: mov r14, r10
    r14 = v4379;

    // 0x141ed0e15: shr r14, 0x20
    r14 = t90;

    // 0x141ed0e19: shr r14, cl
    r14 = t91;

    // 0x141ed0e26: xor rcx, r11
    rcx = t92;

    // 0x141ed0e29: xor r14, r10
    r14 = t93;

    // 0x141ed0e2c: imul r14, r9
    r14 = t94;

    // 0x141ed0e30: xor r14, rax
    r14 = t95;

    // 0x141ed0e33: mov rdi, rax
    rdi = v4346;

    // 0x141ed0e47: xor r10, r14
    r10 = t96;

    // 0x141ed0e4a: mov r11, r13
    r11 = v4194;

    // 0x141ed0e5b: mov r13, qword ptr [rbp - 0x10]
    r13 = v3811;

    // 0x141ed0e5f: imul r14, r13
    r14 = t97;

    // 0x141ed0e63: add r14, r11
    r14 = t98;

    // 0x141ed0e6e: or r10, rcx
    r10 = t99;

    // 0x141ed0e71: sete r9b
    r9 = t100;

    // 0x141ed0e7f: xor r8, r10
    r8 = t101;

    // 0x141ed0e82: imul r8, r10
    r8 = t102;

    // 0x141ed0e86: mov rcx, r8
    rcx = v4514;

    // 0x141ed0e89: shr rcx, 0x3c
    rcx = t103;

    // 0x141ed0e8d: mov r12, r8
    r12 = v4514;

    // 0x141ed0e90: shr r12, 0x20
    r12 = t104;

    // 0x141ed0e94: shr r12, cl
    r12 = t105;

    // 0x141ed0e97: mov rcx, qword ptr [rbp - 8]
    rcx = v3987;

    // 0x141ed0e9e: mov rsi, rax
    rsi = v4459;

    // 0x141ed0ea1: mov rax, qword ptr [rbp - 0x20]
    rax = v3020;

    // 0x141ed0ea9: xor r12, r8
    r12 = t106;

    // 0x141ed0eac: imul r12, r10
    r12 = t107;

    // 0x141ed0eb0: xor r12, rdi
    r12 = t108;

    // 0x141ed0ec5: sete al
    rax = t109;

    // 0x141ed0ec8: and eax, r9d
    rax = t110;

    // 0x141ed0ecb: mov rdx, rax
    rdx = v4600;

    // 0x141ed0ed8: mov r8, qword ptr [rbp - 0x58]
    r8 = v2822;

    // 0x141ed0edf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4196;

    // 0x141ed0ef6: imul r15, rdx
    r15 = t111;

    // 0x141ed0efa: mov r14, rdx
    r14 = v4607;

    // 0x141ed0f01: add r15, r11
    r15 = t112;

    // 0x141ed0f04: imul rax, r13
    rax = t113;

    // 0x141ed0f08: add rax, r11
    rax = t114;

    // 0x141ed0f10: add rsi, r15
    rsi = v4552;

    // 0x141ed0f17: sub rax, r15
    rax = v4669;

    // 0x141ed0f28: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3007;

    // 0x141ed0f40: mov rdx, r8
    rdx = v4611;

    // 0x141ed0f54: mov r12, qword ptr [rbp - 0x30]
    r12 = v2981;

    // 0x141ed0f65: add rax, rcx
    rax = v4772;

    // 0x141ed0f76: mov r11, qword ptr [rbp - 0x50]
    r11 = v3192;

    // 0x141ed0f7e: add rax, rcx
    rax = v4790;

    // 0x141ed0fb2: imul rsi, r14
    rsi = t115;

    // 0x141ed0fd0: add rdi, rsi
    rdi = t116;

    // 0x141ed1001: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3046;

    // 0x141ed1008: imul rsi, r14
    rsi = t117;

    // 0x141ed100c: add r9, rsi
    r9 = t118;

    // 0x141ed101c: imul rsi, r14
    rsi = t119;

    // 0x141ed1020: add rsi, rcx
    rsi = t120;

    // 0x141ed1023: imul r9, r13
    r9 = t121;

    // 0x141ed1027: mov rax, r13
    rax = v4471;

    // 0x141ed102a: sub rsi, r8
    rsi = t122;

    // 0x141ed102d: add rsi, r9
    rsi = t123;

    // 0x141ed1030: mov r15, qword ptr [rbp - 0x18]
    r15 = v2866;

    // 0x141ed1038: sub rsi, rdi
    rsi = v4984;

    // 0x141ed103e: add r8, rdi
    r8 = v5006;

    // 0x141ed1045: mov r13, r11
    r13 = v4794;

    // 0x141ed1048: add r8, rsi
    r8 = v5014;

    // 0x141ed1058: mov r9, qword ptr [rbp - 0x48]
    r9 = v3152;

    // 0x141ed1079: mov r12, rdx
    r12 = v4736;

    // 0x141ed107c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2870;

    // 0x141ed1086: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3909;

    // 0x141ed108a: sub r9, rdx
    r9 = v5078;

    // 0x141ed109a: lea r9, [rsi + r14]
    r9 = t124;

    // 0x141ed10a2: mov rdi, r15
    rdi = v4992;

    // 0x141ed10a5: imul r10, rax
    r10 = t125;

    // 0x141ed10a9: add rsi, rdx
    rsi = v5057;

    // 0x141ed10ac: sub rsi, r9
    rsi = v5118;

    // 0x141ed10af: add rsi, r10
    rsi = t126;

    // 0x141ed10b5: add rcx, r9
    rcx = v5142;

    // 0x141ed10c9: add rax, rsi
    rax = v5160;

    // 0x141ed10da: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2955;

    // 0x141ed10de: mov rsi, rbx
    rsi = v5193;

    // 0x141ed10e1: xor rsi, r9
    rsi = t127;

    // 0x141ed10e4: imul rsi, r9
    rsi = t128;

    // 0x141ed10e8: mov rcx, rsi
    rcx = v5204;

    // 0x141ed10eb: shr rcx, 0x3c
    rcx = t129;

    // 0x141ed10ef: mov r10, rsi
    r10 = v5204;

    // 0x141ed10f2: shr r10, 0x20
    r10 = t130;

    // 0x141ed10f6: shr r10, cl
    r10 = t131;

    // 0x141ed10f9: xor r10, rsi
    r10 = t132;

    // 0x141ed10fc: mov r14, r10
    r14 = v5233;

    // 0x141ed1109: mov r11, rbx
    r11 = v5193;

    // 0x141ed110c: xor r11, r10
    r11 = t133;

    // 0x141ed110f: imul r11, r10
    r11 = t134;

    // 0x141ed1113: mov rcx, r11
    rcx = v5253;

    // 0x141ed1116: shr rcx, 0x3c
    rcx = t135;

    // 0x141ed111a: mov rsi, r11
    rsi = v5253;

    // 0x141ed111d: shr rsi, 0x20
    rsi = t136;

    // 0x141ed1121: shr rsi, cl
    rsi = t137;

    // 0x141ed1124: imul r14, r9
    r14 = t138;

    // 0x141ed1128: xor rsi, r11
    rsi = t139;

    // 0x141ed112b: imul rsi, r10
    rsi = t140;

    // 0x141ed1139: mov r10, rbx
    r10 = v5193;

    // 0x141ed113c: xor r10, r9
    r10 = t141;

    // 0x141ed113f: imul r10, r9
    r10 = t142;

    // 0x141ed1143: mov rcx, r10
    rcx = v5308;

    // 0x141ed1146: shr rcx, 0x3c
    rcx = t143;

    // 0x141ed114a: mov r11, r10
    r11 = v5308;

    // 0x141ed114d: shr r11, 0x20
    r11 = t144;

    // 0x141ed1151: shr r11, cl
    r11 = t145;

    // 0x141ed1154: xor r11, r10
    r11 = t146;

    // 0x141ed1157: imul r11, r9
    r11 = t147;

    // 0x141ed115b: xor r11, rsi
    r11 = t148;

    // 0x141ed1168: xor r10, r11
    r10 = t149;

    // 0x141ed1175: mov r11, rbx
    r11 = v5193;

    // 0x141ed1178: mov r15, rbx
    r15 = v5193;

    // 0x141ed117b: xor r11, r9
    r11 = t150;

    // 0x141ed117e: imul r11, r9
    r11 = t151;

    // 0x141ed1182: mov rcx, r11
    rcx = v5377;

    // 0x141ed1185: shr rcx, 0x3c
    rcx = t152;

    // 0x141ed1189: mov rbx, r11
    rbx = v5377;

    // 0x141ed118c: shr rbx, 0x20
    rbx = t153;

    // 0x141ed1190: shr rbx, cl
    rbx = t154;

    // 0x141ed1193: xor rbx, r11
    rbx = t155;

    // 0x141ed1196: imul rbx, r9
    rbx = t156;

    // 0x141ed119a: xor rbx, rsi
    rbx = t157;

    // 0x141ed11a7: xor rcx, rbx
    rcx = t158;

    // 0x141ed11aa: mov rax, qword ptr [rbp - 8]
    rax = v4700;

    // 0x141ed11b6: xor r14, rsi
    r14 = t159;

    // 0x141ed11ca: add r9, r14
    r9 = t160;

    // 0x141ed11d0: or rcx, r10
    rcx = t161;

    // 0x141ed11d3: sete r11b
    r11 = t162;

    // 0x141ed11e1: mov rbx, r15
    rbx = v5368;

    // 0x141ed11e4: xor rbx, r10
    rbx = t163;

    // 0x141ed11e7: imul rbx, r10
    rbx = t164;

    // 0x141ed11eb: mov rcx, rbx
    rcx = v5505;

    // 0x141ed11ee: shr rcx, 0x3c
    rcx = t165;

    // 0x141ed11f2: mov r14, rbx
    r14 = v5505;

    // 0x141ed11f5: shr r14, 0x20
    r14 = t166;

    // 0x141ed11f9: shr r14, cl
    r14 = t167;

    // 0x141ed11fc: xor r14, rbx
    r14 = t168;

    // 0x141ed11ff: imul r14, r10
    r14 = t169;

    // 0x141ed1203: xor r14, rsi
    r14 = t170;

    // 0x141ed1216: sete r10b
    r10 = t171;

    // 0x141ed1224: mov rax, qword ptr [rbp - 0x40]
    rax = v4244;

    // 0x141ed1228: xor rax, rsi
    rax = t172;

    // 0x141ed122b: imul rax, rsi
    rax = t173;

    // 0x141ed122f: mov rcx, rax
    rcx = v5582;

    // 0x141ed1232: shr rcx, 0x3c
    rcx = t174;

    // 0x141ed1236: mov rbx, rax
    rbx = v5582;

    // 0x141ed1239: shr rbx, 0x20
    rbx = t175;

    // 0x141ed123d: shr rbx, cl
    rbx = t176;

    // 0x141ed1240: and r10d, r11d
    r10 = t177;

    // 0x141ed1247: xor rbx, rax
    rbx = t178;

    // 0x141ed124a: imul rbx, rsi
    rbx = t179;

    // 0x141ed124e: xor rbx, qword ptr [rbp - 0x88]
    rbx = t180;

    // 0x141ed1255: mov rsi, rbx
    rsi = v5641;

    // 0x141ed125f: imul r9, r10
    r9 = t181;

    // 0x141ed1266: mov r14, rdi
    r14 = v5112;

    // 0x141ed127a: mov rax, rbx
    rax = v5687;

    // 0x141ed127d: sub rax, r9
    rax = t182;

    // 0x141ed1284: add rax, r9
    rax = v5661;

    // 0x141ed1287: mov rcx, rsi
    rcx = v5648;

    // 0x141ed128a: sub rcx, rax
    rcx = t183;

    // 0x141ed1297: add r12, rcx
    r12 = t184;

    // 0x141ed12a4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3261;

    // 0x141ed12a8: mov r15, rsi
    r15 = v5733;

    // 0x141ed12ab: xor r15, r11
    r15 = v5731;

    // 0x141ed12b2: mov rcx, r15
    rcx = v5744;

    // 0x141ed12b9: mov r10, r15
    r10 = v5744;

    // 0x141ed12cd: mov r13, rsi
    r13 = v5733;

    // 0x141ed12d0: xor r13, rdi
    r13 = v5773;

    // 0x141ed12d7: mov rcx, r13
    rcx = v5784;

    // 0x141ed12de: mov r9, r13
    r9 = v5784;

    // 0x141ed1310: mov rdx, rsi
    rdx = v5733;

    // 0x141ed1313: mov r11, rsi
    r11 = v5733;

    // 0x141ed1316: xor r11, r10
    r11 = v5851;

    // 0x141ed131d: mov rcx, r11
    rcx = v5864;

    // 0x141ed1324: mov r15, r11
    r15 = v5864;

    // 0x141ed1345: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4607;

    // 0x141ed1349: mov r13, r14
    r13 = v5667;

    // 0x141ed1368: mov r11, rdx
    r11 = v5853;

    // 0x141ed136b: mov r14, rdx
    r14 = v5853;

    // 0x141ed136e: xor r11, r10
    r11 = v5955;

    // 0x141ed1375: mov rcx, r11
    rcx = v5968;

    // 0x141ed137c: mov r15, r11
    r15 = v5968;

    // 0x141ed1386: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4681;

    // 0x141ed138a: mov rdx, qword ptr [rbp - 8]
    rdx = v5435;

    // 0x141ed138e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4800;

    // 0x141ed13a0: mov rdx, r13
    rdx = v5922;

    // 0x141ed13d2: mov rdi, r14
    rdi = v5959;

    // 0x141ed13d5: xor rdi, rdx
    rdi = v6075;

    // 0x141ed13dc: mov rcx, rdi
    rcx = v6086;

    // 0x141ed13e3: mov r10, rdi
    r10 = v6086;

    // 0x141ed13ea: shr r10, cl
    r10 = v6101;

    // 0x141ed13f7: add r12, rax
    r12 = v5703;

    // 0x141ed13fa: sub r10, r12
    r10 = t185;

    // 0x141ed1407: add rdx, r10
    rdx = t186;

    // 0x141ed1418: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3909;

    // 0x141ed141c: mov r9, rsi
    r9 = v6165;

    // 0x141ed141f: xor r9, rdi
    r9 = v6163;

    // 0x141ed1426: mov rcx, r9
    rcx = v6176;

    // 0x141ed142d: mov rax, r9
    rax = v6176;

    // 0x141ed1437: sub rbx, r12
    rbx = t187;

    // 0x141ed143a: sub rbx, rdx
    rbx = v6205;

    // 0x141ed144e: mov r10, rsi
    r10 = v6165;

    // 0x141ed1451: xor r10, r9
    r10 = v6232;

    // 0x141ed1458: mov rcx, r10
    rcx = v6243;

    // 0x141ed145f: mov rdi, r10
    rdi = v6243;

    // 0x141ed147d: mov r10, rsi
    r10 = v6165;

    // 0x141ed1480: mov r14, rsi
    r14 = v6165;

    // 0x141ed1483: xor r10, r9
    r10 = v6290;

    // 0x141ed148a: mov rcx, r10
    rcx = v6303;

    // 0x141ed1491: mov r11, r10
    r11 = v6303;

    // 0x141ed14bf: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2822;

    // 0x141ed14c6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3192;

    // 0x141ed14ea: mov r10, r14
    r10 = v6294;

    // 0x141ed14ed: xor r10, r9
    r10 = v6407;

    // 0x141ed14f4: mov rcx, r10
    rcx = v6418;

    // 0x141ed14fb: mov r11, r10
    r11 = v6418;

    // 0x141ed150f: mov r15, qword ptr [rbp - 0x80]
    r15 = v5172;

    // 0x141ed154e: mov r9, r14
    r9 = v6294;

    // 0x141ed1551: xor r9, r8
    r9 = v6521;

    // 0x141ed1558: mov rcx, r9
    rcx = v6532;

    // 0x141ed155f: mov rdi, r9
    rdi = v6532;

    // 0x141ed1577: mov r8, rdi
    r8 = v6572;

    // 0x141ed157a: sub r8, r12
    r8 = t188;

    // 0x141ed157d: sub r8, rdx
    r8 = v6592;

    // 0x141ed1580: sub r8, rbx
    r8 = v6600;

    // 0x141ed158d: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3443;

    // 0x141ed1594: mov r10, r14
    r10 = v6618;

    // 0x141ed1597: xor r10, r9
    r10 = t189;

    // 0x141ed159a: imul r10, r9
    r10 = t190;

    // 0x141ed159e: mov rcx, r10
    rcx = v6629;

    // 0x141ed15a1: shr rcx, 0x3c
    rcx = t191;

    // 0x141ed15a5: mov r11, r10
    r11 = v6629;

    // 0x141ed15a8: shr r11, 0x20
    r11 = t192;

    // 0x141ed15ac: shr r11, cl
    r11 = t193;

    // 0x141ed15b9: add rax, r8
    rax = t194;

    // 0x141ed15bc: mov r15, qword ptr [rbp - 0x10]
    r15 = v3811;

    // 0x141ed15c7: xor r11, r10
    r11 = t195;

    // 0x141ed15ca: imul r11, r9
    r11 = t196;

    // 0x141ed15ce: xor r11, qword ptr [rbp - 0x100]
    r11 = t197;

    // 0x141ed15d9: sub r11, r12
    r11 = t198;

    // 0x141ed15dc: sub r11, rdx
    r11 = v6710;

    // 0x141ed15df: sub r11, rbx
    r11 = v6718;

    // 0x141ed15e2: sub r11, rax
    r11 = v6726;

    // 0x141ed15ef: add r8, r11
    r8 = t199;

    // 0x141ed15f2: add r12, qword ptr [rbp - 0xd0]
    r12 = t200;

    // 0x141ed15f9: add r12, rdx
    r12 = v6752;

    // 0x141ed15fc: add r12, rbx
    r12 = v6760;

    // 0x141ed15ff: add r12, rax
    r12 = v6768;

    // 0x141ed1602: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2822;

    // 0x141ed160e: mov rax, qword ptr [rbp - 0x60]
    rax = v3261;

    // 0x141ed1619: add r12, r8
    r12 = v6776;

    // 0x141ed161c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x141ed1620: sub rdx, rax
    rdx = v6824;

    // 0x141ed1623: mov rcx, rdx
    rcx = v6826;

    // 0x141ed1626: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5612;

    // 0x141ed162a: imul rcx, rbx
    rcx = t201;

    // 0x141ed162e: add rax, rcx
    rax = v6838;

    // 0x141ed1631: sub rdx, rcx
    rdx = t202;

    // 0x141ed163e: add rcx, rdx
    rcx = t203;

    // 0x141ed1641: mov rsi, rdx
    rsi = v6850;

    // 0x141ed1644: mov r15, qword ptr [rbp - 0x48]
    r15 = v5669;

    // 0x141ed1659: mov r11, rdi
    r11 = v6784;

    // 0x141ed165c: sub rdx, rax
    rdx = t204;

    // 0x141ed165f: sub rdx, rcx
    rdx = v6887;

    // 0x141ed166c: add r8, rdx
    r8 = t205;

    // 0x141ed166f: mov r10, qword ptr [rbp - 0x18]
    r10 = v6057;

    // 0x141ed1673: or r10, qword ptr [rbp - 0x20]
    r10 = v5924;

    // 0x141ed1683: sub rsi, rdx
    rsi = v6868;

    // 0x141ed1690: add r9, rsi
    r9 = t206;

    // 0x141ed1693: add rdx, rax
    rdx = v6842;

    // 0x141ed1696: mov rdi, r14
    rdi = v6618;

    // 0x141ed1699: sub rdi, rax
    rdi = t207;

    // 0x141ed169c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2981;

    // 0x141ed16a0: sub rsi, rax
    rsi = t208;

    // 0x141ed16a3: add rsi, qword ptr [rbp - 0xf0]
    rsi = t209;

    // 0x141ed16aa: mov rax, rdi
    rax = v6967;

    // 0x141ed16ad: sub rax, rcx
    rax = v6993;

    // 0x141ed16b0: sub rsi, rcx
    rsi = v6985;

    // 0x141ed16b3: sub rax, r8
    rax = v6995;

    // 0x141ed16b6: sub rsi, r8
    rsi = v7003;

    // 0x141ed16b9: mov r13, qword ptr [rbp - 0x38]
    r13 = v6381;

    // 0x141ed16c1: add rdx, r9
    rdx = v6957;

    // 0x141ed16c4: sub rax, r9
    rax = v7011;

    // 0x141ed16c7: sub rsi, r9
    rsi = v7019;

    // 0x141ed16ca: mov r9, qword ptr [rbp - 8]
    r9 = v6503;

    // 0x141ed16d2: add rdx, rax
    rdx = v7033;

    // 0x141ed16d5: sub rsi, rax
    rsi = v7049;

    // 0x141ed16d8: mov r14, qword ptr [rbp - 0x10]
    r14 = v6670;

    // 0x141ed16e0: add rsi, rdx
    rsi = v7063;

    // 0x141ed16f1: mov rsi, r11
    rsi = v6885;

    // 0x141ed1704: mov rax, qword ptr [rbp - 0xa8]
    rax = v3033;

    // 0x141ed170b: xor rcx, rax
    rcx = t210;

    // 0x141ed1718: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2807;

    // 0x141ed171f: imul r11, rdx
    r11 = t211;

    // 0x141ed1723: sub rdx, rcx
    rdx = t212;

    // 0x141ed1726: mov r8, r13
    r8 = v7027;

    // 0x141ed1729: or r8, r15
    r8 = v6870;

    // 0x141ed172c: or r8, rbx
    r8 = v6836;

    // 0x141ed172f: or r8, r10
    r8 = v7159;

    // 0x141ed1732: imul rdx, r8
    rdx = t213;

    // 0x141ed1736: sub r11, rcx
    r11 = t214;

    // 0x141ed1739: add rcx, rdx
    rcx = t215;

    // 0x141ed173c: sub r11, rdx
    r11 = t216;

    // 0x141ed173f: mov rdx, r14
    rdx = v7079;

    // 0x141ed1742: or r9, r14
    r9 = v7079;

    // 0x141ed1749: mov rdi, r9
    rdi = v7203;

    // 0x141ed1753: add r11, rcx
    r11 = v7185;

    // 0x141ed1756: mov r14, rax
    r14 = v7125;

    // 0x141ed1759: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2900;

    // 0x141ed1760: xor r14, rcx
    r14 = t217;

    // 0x141ed176a: sub r14, rcx
    r14 = t218;

    // 0x141ed1771: add r14, rcx
    r14 = v7237;

    // 0x141ed1781: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4897;

    // 0x141ed1798: mov rax, qword ptr [rbp - 0x120]
    rax = v2968;

    // 0x141ed17a9: add rsi, rcx
    rsi = v7286;

    // 0x141ed17cf: mov rax, qword ptr [rbp - 0x28]
    rax = v2955;

    // 0x141ed17d3: lea rdx, [r9 + rax]
    rdx = v7365;

    // 0x141ed17e1: imul rax, rcx
    rax = t219;

    // 0x141ed17e5: sub rax, r9
    rax = v7371;

    // 0x141ed17ec: add rax, rdx
    rax = v7367;

    // 0x141ed17f3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3261;

    // 0x141ed17f7: mov r9, rsi
    r9 = v7406;

    // 0x141ed181f: or rdi, r10
    rdi = v7438;

    // 0x141ed188a: lea rdx, [rbx + r12 - 0xd9b2]
    rdx = t220;

    // 0x141ed1896: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x141ed18a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7085;

    // 0x141ed18b0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7387;

    // 0x141ed18bb: mov rdx, rcx
    rdx = v7646;

    // 0x141ed18ca: btr rdi, 0x3f
    rdi = v7454;

    // 0x141ed18cf: or rdi, rax
    rdi = v7720;

    // 0x141ed18d2: or r8, qword ptr [rbp - 0x10]
    r8 = v7166;

    // 0x141ed18d6: or r8, qword ptr [rbp - 8]
    r8 = v7737;

    // 0x141ed18da: mov rax, qword ptr [rbp - 0x130]
    rax = v2994;

    // 0x141ed18e1: sub rax, rdi
    rax = v7751;

    // 0x141ed18e4: imul rax, r8
    rax = t221;

    // 0x141ed18e8: add rax, rdi
    rax = v7761;

    // 0x141ed18fc: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3007;

    // 0x141ed1903: sub rax, rsi
    rax = v7784;

    // 0x141ed1906: mov r9, qword ptr [rbp - 0x20]
    r9 = v5924;

    // 0x141ed1920: sub rcx, rdi
    rcx = v7804;

    // 0x141ed1930: mov r15, qword ptr [rbp - 0x108]
    r15 = v4753;

    // 0x141ed1937: sub r15, rsi
    r15 = v7831;

    // 0x141ed1941: mov r12, qword ptr [rbp - 0x18]
    r12 = v6057;

    // 0x141ed1949: add rdi, rdx
    rdi = v7851;

    // 0x141ed1950: sub r15, rax
    r15 = v7841;

    // 0x141ed1957: sub r15, rdx
    r15 = v7874;

    // 0x141ed1964: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5450;

    // 0x141ed196b: sub rax, rcx
    rax = t222;

    // 0x141ed196e: mov r10, qword ptr [rbp - 0x48]
    r10 = v5669;

    // 0x141ed1976: add rax, rcx
    rax = v7894;

    // 0x141ed1979: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5641;

    // 0x141ed1980: sub rsi, rax
    rsi = t223;

    // 0x141ed198d: add rcx, rsi
    rcx = t224;

    // 0x141ed1994: add rcx, rax
    rcx = v7910;

    // 0x141ed19a1: sub r8, rcx
    r8 = t225;

    // 0x141ed19a4: mov r11, qword ptr [rbp - 0x38]
    r11 = v6381;

    // 0x141ed19ac: add r8, rcx
    r8 = v7942;

    // 0x141ed19af: mov rax, qword ptr [rbp - 0x80]
    rax = v6572;

    // 0x141ed19b3: sub rax, r8
    rax = t226;

    // 0x141ed19c0: add rcx, rax
    rcx = t227;

    // 0x141ed19cd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5612;

    // 0x141ed19d1: imul rdi, rdx
    rdi = t228;

    // 0x141ed19d5: lea rax, [rdi + rbx]
    rax = t229;

    // 0x141ed19e1: sub rdi, rax
    rdi = v7998;

    // 0x141ed19ee: add r14, rdi
    r14 = t230;

    // 0x141ed19f5: sub rdi, r14
    rdi = v8019;

    // 0x141ed1a02: add r10, rdi
    r10 = t231;

    // 0x141ed1a09: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3059;

    // 0x141ed1a0d: sub rsi, qword ptr [rbp - 0x70]
    rsi = v8063;

    // 0x141ed1a15: imul rsi, rdx
    rsi = t232;

    // 0x141ed1a19: mov r12, qword ptr [rbp - 8]
    r12 = v6503;

    // 0x141ed1a2f: imul rdx, r9
    rdx = t233;

    // 0x141ed1a33: sub rdi, r10
    rdi = v8041;

    // 0x141ed1a36: add rbx, rdi
    rbx = t234;

    // 0x141ed1a41: sub rdi, rbx
    rdi = v8111;

    // 0x141ed1a44: add r9, rdi
    r9 = t235;

    // 0x141ed1a4b: or r12, r11
    r12 = v7960;

    // 0x141ed1a4e: mov rbx, r11
    rbx = v7960;

    // 0x141ed1a58: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7855;

    // 0x141ed1a5c: add rcx, r13
    rcx = v8179;

    // 0x141ed1a5f: mov rax, r15
    rax = v7884;

    // 0x141ed1a62: sub rax, r13
    rax = v8193;

    // 0x141ed1a6a: add rax, rcx
    rax = v8185;

    // 0x141ed1a6d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x141ed1a9b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3046;

    // 0x141ed1aa2: lea r11, [r15 + r13]
    r11 = v8248;

    // 0x141ed1ab0: imul r13, rax
    r13 = t236;

    // 0x141ed1ab4: sub r13, r15
    r13 = v8254;

    // 0x141ed1abf: add r13, r11
    r13 = v8250;

    // 0x141ed1ac9: mov rbx, rcx
    rbx = v8215;

    // 0x141ed1acc: mov r15, qword ptr [rbp - 0x58]
    r15 = v2822;

    // 0x141ed1ae8: mov rax, qword ptr [rbp - 0x128]
    rax = v4004;

    // 0x141ed1aef: imul r15d, eax
    r15 = t237;

    // 0x141ed1af3: add r11d, r15d
    r11 = t238;

    // 0x141ed1af6: add r11d, 0xa4fb49ad
    r11 = t239;

    // 0x141ed1afd: rol r11d, 1
    r11 = t240;

    // 0x141ed1b0a: imul r15, r11
    r15 = t241;

    // 0x141ed1b0e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3909;

    // 0x141ed1b12: add r11, rsi
    r11 = v8084;

    // 0x141ed1b15: sub r15, r11
    r15 = t242;

    // 0x141ed1b1d: sub rax, r11
    rax = t243;

    // 0x141ed1b20: mov r13, r11
    r13 = v8355;

    // 0x141ed1b23: sub rax, r15
    rax = v8375;

    // 0x141ed1b2b: add rsi, r15
    rsi = v8084;

    // 0x141ed1b2e: mov r11, qword ptr [rbp - 0x78]
    r11 = v8065;

    // 0x141ed1b32: sub r11, rsi
    r11 = t244;

    // 0x141ed1b35: sub r11, rax
    r11 = v8407;

    // 0x141ed1b3c: mov r12, r11
    r12 = v8423;

    // 0x141ed1b3f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7239;

    // 0x141ed1b46: sub r11, r13
    r11 = t245;

    // 0x141ed1b49: lea rcx, [r15 + r13]
    rcx = v8383;

    // 0x141ed1b4d: sub r11, r15
    r11 = v8431;

    // 0x141ed1b50: add rcx, rax
    rcx = v8439;

    // 0x141ed1b53: sub r11, rax
    r11 = v8441;

    // 0x141ed1b56: add rcx, r12
    rcx = v8449;

    // 0x141ed1b59: sub r11, r12
    r11 = v8457;

    // 0x141ed1b5c: mov rax, qword ptr [rbp - 0x10]
    rax = v6670;

    // 0x141ed1b64: add r11, rcx
    r11 = v8465;

    // 0x141ed1b67: mov r12, rbx
    r12 = v8289;

    // 0x141ed1b71: add r8, qword ptr [rbp - 0xd0]
    r8 = t246;

    // 0x141ed1b82: add rcx, r8
    rcx = t247;

    // 0x141ed1b85: add rcx, qword ptr [rbp - 0x18]
    rcx = v8518;

    // 0x141ed1b90: sub rdi, r9
    rdi = v8142;

    // 0x141ed1b9d: add rcx, rdi
    rcx = t248;

    // 0x141ed1ba4: add rdx, qword ptr [rbp - 0xa0]
    rdx = t249;

    // 0x141ed1bab: add rdx, qword ptr [rbp - 0x28]
    rdx = v8567;

    // 0x141ed1baf: add rdx, r14
    rdx = v8575;

    // 0x141ed1bb2: add rdx, r10
    rdx = v8583;

    // 0x141ed1bb5: add rdx, qword ptr [rbp - 0x20]
    rdx = v8591;

    // 0x141ed1bb9: add rdx, r9
    rdx = v8599;

    // 0x141ed1bbc: add rdx, rcx
    rdx = v8607;

    // 0x141ed1bc9: add rcx, rdx
    rcx = t250;

    // 0x141ed1bcc: add rcx, qword ptr [rbp - 0x60]
    rcx = t251;

    // 0x141ed1bd7: pop rbp
    rbp = v2057;

    // 0x140438fa7: mov rsp, r12
    rsp = v8495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7659;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7227;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7269;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7694;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7765;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8207;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8270;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8487;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8673;

    // 0x14014ff7b: mov rax, rcx
    rax = v8667;

    // 0x14014ff88: mov r10, rsi
    r10 = v8801;

    // 0x14014ff8b: imul r10, r8
    r10 = t252;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8809;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t253;

    // 0x14014ff96: mov rcx, r10
    rcx = v8809;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t254;

    // 0x14014ff9d: shr rbx, cl
    rbx = t255;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8723;

    // 0x14014ffa3: xor rbx, r10
    rbx = t256;

    // 0x14014ffa6: imul rbx, r8
    rbx = t257;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t258;

    // 0x14014ffad: shl rax, 0x30
    rax = t259;

    // 0x14014ffb1: or rax, r9
    rax = t260;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t261;

    // 0x14014ffc9: neg rcx
    rcx = t262;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t263;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t264;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t265;

    // 0x14014fff8: imul rdx, rbx
    rdx = t266;

    // 0x140150003: sub r9, rdx
    r9 = t267;

    // 0x140150006: mov rdx, rax
    rdx = v8865;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee77 = t275;
    *(uint8_t*)0x7fff001fee76 = t276;
    *(uint8_t*)0x7fff001fee75 = t277;
    *(uint8_t*)0x7fff001fee74 = t278;
    *(uint8_t*)0x7fff001fee73 = t279;
    *(uint8_t*)0x7fff001fee72 = t280;
    *(uint8_t*)0x7fff001fee71 = t281;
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
    *(uint8_t*)0x7fff001fee97 = t282;
    *(uint8_t*)0x7fff001fee96 = t283;
    *(uint8_t*)0x7fff001fee95 = t284;
    *(uint8_t*)0x7fff001fee94 = t285;
    *(uint8_t*)0x7fff001fee93 = t286;
    *(uint8_t*)0x7fff001fee92 = t287;
    *(uint8_t*)0x7fff001fee91 = t288;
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
    *(uint8_t*)0x7fff001feecf = t289;
    *(uint8_t*)0x7fff001feece = t290;
    *(uint8_t*)0x7fff001feecd = t291;
    *(uint8_t*)0x7fff001feecc = t292;
    *(uint8_t*)0x7fff001feecb = t293;
    *(uint8_t*)0x7fff001feeca = t294;
    *(uint8_t*)0x7fff001feec9 = t295;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t296;
    *(uint8_t*)0x7fff001fee26 = t297;
    *(uint8_t*)0x7fff001fee25 = t298;
    *(uint8_t*)0x7fff001fee24 = t299;
    *(uint8_t*)0x7fff001fee23 = t300;
    *(uint8_t*)0x7fff001fee22 = t301;
    *(uint8_t*)0x7fff001fee21 = t302;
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
    *(uint8_t*)0x7fff001fef2f = t303;
    *(uint8_t*)0x7fff001fef2e = t304;
    *(uint8_t*)0x7fff001fef2d = t305;
    *(uint8_t*)0x7fff001fef2c = t306;
    *(uint8_t*)0x7fff001fef2b = t307;
    *(uint8_t*)0x7fff001fef2a = t308;
    *(uint8_t*)0x7fff001fef29 = t309;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t310;
    *(uint8_t*)0x7fff001fef3e = t311;
    *(uint8_t*)0x7fff001fef3d = t312;
    *(uint8_t*)0x7fff001fef3c = t313;
    *(uint8_t*)0x7fff001fef3b = t314;
    *(uint8_t*)0x7fff001fef3a = t315;
    *(uint8_t*)0x7fff001fef39 = t316;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t338;
    *(uint8_t*)0x7fff001fef9e = t339;
    *(uint8_t*)0x7fff001fef9d = t340;
    *(uint8_t*)0x7fff001fef9c = t341;
    *(uint8_t*)0x7fff001fef9b = t342;
    *(uint8_t*)0x7fff001fef9a = t343;
    *(uint8_t*)0x7fff001fef99 = t344;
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
    *(uint8_t*)0x7fff001fefb7 = t345;
    *(uint8_t*)0x7fff001fefb6 = t346;
    *(uint8_t*)0x7fff001fefb5 = t347;
    *(uint8_t*)0x7fff001fefb4 = t348;
    *(uint8_t*)0x7fff001fefb3 = t349;
    *(uint8_t*)0x7fff001fefb2 = t350;
    *(uint8_t*)0x7fff001fefb1 = t351;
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

    // 0x1403ebb46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018a47b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018a48c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ed08a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t324;
    *(uint8_t*)0x7fff001fee36 = t325;
    *(uint8_t*)0x7fff001fee35 = t326;
    *(uint8_t*)0x7fff001fee34 = t327;
    *(uint8_t*)0x7fff001fee33 = t328;
    *(uint8_t*)0x7fff001fee32 = t329;
    *(uint8_t*)0x7fff001fee31 = t330;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ed08b6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x3;
    *(uint8_t*)0x7fff001fed66 = 0x89;
    *(uint8_t*)0x7fff001fed65 = 0x75;
    *(uint8_t*)0x7fff001fed64 = 0xb8;
    *(uint8_t*)0x7fff001fed63 = 0x96;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0x5c;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141ed08c7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t352;
    *(uint8_t*)0x7fff001fed9e = t353;
    *(uint8_t*)0x7fff001fed9d = t354;
    *(uint8_t*)0x7fff001fed9c = t355;
    *(uint8_t*)0x7fff001fed9b = t356;
    *(uint8_t*)0x7fff001fed9a = t357;
    *(uint8_t*)0x7fff001fed99 = t358;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x141ed08f5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5adee055cc7f885;

    // 0x141ed0909: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5adee055cc7f886;

    // 0x141ed0938: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t359;
    *(uint8_t*)0x7fff001fed1e = t360;
    *(uint8_t*)0x7fff001fed1d = t361;
    *(uint8_t*)0x7fff001fed1c = t362;
    *(uint8_t*)0x7fff001fed1b = t363;
    *(uint8_t*)0x7fff001fed1a = t364;
    *(uint8_t*)0x7fff001fed19 = t365;
    *(uint64_t*)0x7fff001fed18 = v2900;

    // 0x141ed0943: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x141ed094d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141ed095c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t366;
    *(uint8_t*)0x7fff001fee0e = t367;
    *(uint8_t*)0x7fff001fee0d = t368;
    *(uint8_t*)0x7fff001fee0c = t369;
    *(uint8_t*)0x7fff001fee0b = t370;
    *(uint8_t*)0x7fff001fee0a = t371;
    *(uint8_t*)0x7fff001fee09 = t372;
    *(uint64_t*)0x7fff001fee08 = v2955;

    // 0x141ed0968: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2968;

    // 0x141ed0977: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x141ed0983: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t373;
    *(uint8_t*)0x7fff001fed06 = t374;
    *(uint8_t*)0x7fff001fed05 = t375;
    *(uint8_t*)0x7fff001fed04 = t376;
    *(uint8_t*)0x7fff001fed03 = t377;
    *(uint8_t*)0x7fff001fed02 = t378;
    *(uint8_t*)0x7fff001fed01 = t379;
    *(uint64_t*)0x7fff001fed00 = v2994;

    // 0x141ed0992: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3007;

    // 0x141ed09a1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x141ed09ad: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t387;
    *(uint8_t*)0x7fff001fed8e = t388;
    *(uint8_t*)0x7fff001fed8d = t389;
    *(uint8_t*)0x7fff001fed8c = t390;
    *(uint8_t*)0x7fff001fed8b = t391;
    *(uint8_t*)0x7fff001fed8a = t392;
    *(uint8_t*)0x7fff001fed89 = t393;
    *(uint64_t*)0x7fff001fed88 = v3033;

    // 0x141ed09bc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t394;
    *(uint8_t*)0x7fff001fed76 = t395;
    *(uint8_t*)0x7fff001fed75 = t396;
    *(uint8_t*)0x7fff001fed74 = t397;
    *(uint8_t*)0x7fff001fed73 = t398;
    *(uint8_t*)0x7fff001fed72 = t399;
    *(uint8_t*)0x7fff001fed71 = t400;
    *(uint64_t*)0x7fff001fed70 = v3046;

    // 0x141ed09cb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t401;
    *(uint8_t*)0x7fff001fedbe = t402;
    *(uint8_t*)0x7fff001fedbd = t403;
    *(uint8_t*)0x7fff001fedbc = t404;
    *(uint8_t*)0x7fff001fedbb = t405;
    *(uint8_t*)0x7fff001fedba = t406;
    *(uint8_t*)0x7fff001fedb9 = t407;
    *(uint64_t*)0x7fff001fedb8 = v3059;

    // 0x141ed09d9: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x14032d54f = t380;
    *(uint8_t*)0x14032d54e = t381;
    *(uint8_t*)0x14032d54d = t382;
    *(uint8_t*)0x14032d54c = t383;
    *(uint8_t*)0x14032d54b = t384;
    *(uint8_t*)0x14032d54a = t385;
    *(uint8_t*)0x14032d549 = t386;
    *(uint64_t*)0x14032d548 = v3020;

    // 0x141ed0a13: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2870;

    // 0x141ed0a1d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3152;

    // 0x141ed0a32: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xa70c69c94422c48c;

    // 0x141ed0a56: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3192;

    // 0x141ed0a6b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3261;

    // 0x141ed0a7c: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t408;
    *(uint8_t*)0x7fff001fedce = t409;
    *(uint8_t*)0x7fff001fedcd = t410;
    *(uint8_t*)0x7fff001fedcc = t411;
    *(uint8_t*)0x7fff001fedcb = t412;
    *(uint8_t*)0x7fff001fedca = t413;
    *(uint8_t*)0x7fff001fedc9 = t414;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x141ed0a94: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v3295;

    // 0x141ed0ab7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t426;
    *(uint8_t*)0x7fff001fedf2 = t427;
    *(uint8_t*)0x7fff001fedf1 = t428;
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x141ed0abb: cmp rax, rdi
    *(bytes<0>*)<sym> = t429;

    // 0x141ed0abe: adc r10d, edx
    *(bytes<0>*)<sym> = t430;

    // 0x141ed0ad2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x61;
    *(uint8_t*)0x7fff001fedde = 0xb4;
    *(uint8_t*)0x7fff001feddd = 0x6a;
    *(uint8_t*)0x7fff001feddc = 0x49;
    *(uint8_t*)0x7fff001feddb = 0x7c;
    *(uint8_t*)0x7fff001fedda = 0x79;
    *(uint8_t*)0x7fff001fedd9 = 0x10;
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x141ed0b7f: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t431;
    *(uint8_t*)0x7fff001fed3e = t432;
    *(uint8_t*)0x7fff001fed3d = t433;
    *(uint8_t*)0x7fff001fed3c = t434;
    *(uint8_t*)0x7fff001fed3b = t435;
    *(uint8_t*)0x7fff001fed3a = t436;
    *(uint8_t*)0x7fff001fed39 = t437;
    *(uint64_t*)0x7fff001fed38 = v3443;

    // 0x141ed0ba8: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t438;
    *(uint8_t*)0x7fff001fed36 = t439;
    *(uint8_t*)0x7fff001fed35 = t440;
    *(uint8_t*)0x7fff001fed34 = t441;
    *(uint8_t*)0x7fff001fed33 = t442;
    *(uint8_t*)0x7fff001fed32 = t443;
    *(uint8_t*)0x7fff001fed31 = t444;
    *(uint64_t*)0x7fff001fed30 = v3556;

    // 0x141ed0bcf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3675;

    // 0x141ed0c49: cmp rax, rcx
    *(bytes<0>*)<sym> = t445;

    // 0x141ed0c58: and eax, edi
    *(bytes<0>*)<sym> = t446;

    // 0x141ed0c5d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t447;
    *(uint8_t*)0x7fff001fee26 = t448;
    *(uint8_t*)0x7fff001fee25 = t449;
    *(uint8_t*)0x7fff001fee24 = t450;
    *(uint8_t*)0x7fff001fee23 = t451;
    *(uint8_t*)0x7fff001fee22 = t452;
    *(uint8_t*)0x7fff001fee21 = t453;
    *(uint64_t*)0x7fff001fee20 = v3811;

    // 0x141ed0ca2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3909;

    // 0x141ed0cba: cmp rbx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t454;

    // 0x141ed0cbe: adc edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t455;

    // 0x141ed0cd7: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v3987;

    // 0x141ed0cf0: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t463;

    // 0x141ed0d00: mov r9d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x141ed0d03: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t464;
    *(uint8_t*)0x7fff001fed0e = t465;
    *(uint8_t*)0x7fff001fed0d = t466;
    *(uint8_t*)0x7fff001fed0c = t467;
    *(uint8_t*)0x7fff001fed0b = t468;
    *(uint8_t*)0x7fff001fed0a = t469;
    *(uint8_t*)0x7fff001fed09 = t470;
    *(uint64_t*)0x7fff001fed08 = v4004;

    // 0x141ed0d0a: and r9d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x141ed0d0d: and ebx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x141ed0d0f: and eax, esi
    *(bytes<0>*)<sym> = t472;

    // 0x141ed0d14: mov esi, edi
    *(bytes<0>*)<sym> = t463;

    // 0x141ed0d16: shr esi, 0x11
    *(bytes<0>*)<sym> = t473;

    // 0x141ed0d1d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed0d24: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed0d2a: sub esi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x141ed0d2d: shl esi, 0x11
    *(bytes<0>*)<sym> = t475;

    // 0x141ed0d30: or esi, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141ed0d50: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x83;
    *(uint8_t*)0x7fff001fed46 = 0xd8;
    *(uint8_t*)0x7fff001fed45 = 0x8f;
    *(uint8_t*)0x7fff001fed44 = 0x2b;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0x5;
    *(uint8_t*)0x7fff001fed41 = 0xf;
    *(uint64_t*)0x7fff001fed40 = v4173;

    // 0x141ed0d75: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4196;

    // 0x141ed0e00: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v4244;

    // 0x141ed0e36: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t484;
    *(uint8_t*)0x7fff001fedae = t485;
    *(uint8_t*)0x7fff001fedad = t486;
    *(uint8_t*)0x7fff001fedac = t487;
    *(uint8_t*)0x7fff001fedab = t488;
    *(uint8_t*)0x7fff001fedaa = t489;
    *(uint8_t*)0x7fff001feda9 = t490;
    *(uint64_t*)0x7fff001feda8 = v4346;

    // 0x141ed0e9b: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x7fff001fed83 = t491;
    *(uint8_t*)0x7fff001fed82 = t492;
    *(uint8_t*)0x7fff001fed81 = t493;
    *(uint32_t*)0x7fff001fed80 = v4152;

    // 0x141ed0ea5: mov qword ptr [r14 + rsi], rax
    *(uint8_t*)0x7fff001fed87 = t494;
    *(uint8_t*)0x7fff001fed86 = t495;
    *(uint8_t*)0x7fff001fed85 = t496;
    *(uint8_t*)0x7fff001fed84 = t497;
    *(uint8_t*)0x7fff001fed83 = t498;
    *(uint8_t*)0x7fff001fed82 = t499;
    *(uint8_t*)0x7fff001fed81 = t500;
    *(uint64_t*)0x7fff001fed80 = v4554;

    // 0x141ed0ebd: cmp r12, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x141ed0ec8: and eax, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x141ed0efd: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t503;
    *(uint8_t*)0x7fff001fee16 = t504;
    *(uint8_t*)0x7fff001fee15 = t505;
    *(uint8_t*)0x7fff001fee14 = t506;
    *(uint8_t*)0x7fff001fee13 = t507;
    *(uint8_t*)0x7fff001fee12 = t508;
    *(uint8_t*)0x7fff001fee11 = t509;
    *(uint64_t*)0x7fff001fee10 = v4607;

    // 0x141ed0f13: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4681;

    // 0x141ed0f1a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t510;
    *(uint8_t*)0x7fff001fee2e = t511;
    *(uint8_t*)0x7fff001fee2d = t512;
    *(uint8_t*)0x7fff001fee2c = t513;
    *(uint8_t*)0x7fff001fee2b = t514;
    *(uint8_t*)0x7fff001fee2a = t515;
    *(uint8_t*)0x7fff001fee29 = t516;
    *(uint64_t*)0x7fff001fee28 = v4700;

    // 0x141ed0f43: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf4;
    *(uint8_t*)0x7fff001fed26 = 0x72;
    *(uint8_t*)0x7fff001fed25 = 0x2;
    *(uint8_t*)0x7fff001fed24 = 0x68;
    *(uint8_t*)0x7fff001fed23 = 0x2e;
    *(uint8_t*)0x7fff001fed22 = 0x52;
    *(uint8_t*)0x7fff001fed21 = 0x76;
    *(uint64_t*)0x7fff001fed20 = v4729;

    // 0x141ed0f5b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x94;
    *(uint8_t*)0x7fff001fed2e = 0x75;
    *(uint8_t*)0x7fff001fed2d = 0xec;
    *(uint8_t*)0x7fff001fed2c = 0xa7;
    *(uint8_t*)0x7fff001fed2b = 0xa2;
    *(uint8_t*)0x7fff001fed2a = 0xca;
    *(uint8_t*)0x7fff001fed29 = 0x8c;
    *(uint64_t*)0x7fff001fed28 = v4753;

    // 0x141ed0f81: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4800;

    // 0x141ed0fe0: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x45;
    *(uint8_t*)0x7fff001fed4e = 0x12;
    *(uint8_t*)0x7fff001fed4d = 0x9c;
    *(uint8_t*)0x7fff001fed4c = 0xfc;
    *(uint8_t*)0x7fff001fed4b = 0xcf;
    *(uint8_t*)0x7fff001fed4a = 0x38;
    *(uint8_t*)0x7fff001fed49 = 0x53;
    *(uint64_t*)0x7fff001fed48 = v4897;

    // 0x141ed10cc: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5172;

    // 0x141ed11b2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5435;

    // 0x141ed11b9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t517;
    *(uint8_t*)0x7fff001feda6 = t518;
    *(uint8_t*)0x7fff001feda5 = t519;
    *(uint8_t*)0x7fff001feda4 = t520;
    *(uint8_t*)0x7fff001feda3 = t521;
    *(uint8_t*)0x7fff001feda2 = t522;
    *(uint8_t*)0x7fff001feda1 = t523;
    *(uint64_t*)0x7fff001feda0 = v5450;

    // 0x141ed1213: cmp r14, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x141ed1240: and r10d, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x141ed1243: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v5612;

    // 0x141ed1258: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t533;
    *(uint8_t*)0x7fff001fedae = t534;
    *(uint8_t*)0x7fff001fedad = t535;
    *(uint8_t*)0x7fff001fedac = t536;
    *(uint8_t*)0x7fff001fedab = t537;
    *(uint8_t*)0x7fff001fedaa = t538;
    *(uint8_t*)0x7fff001feda9 = t539;
    *(uint64_t*)0x7fff001feda8 = v5641;

    // 0x141ed126c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5669;

    // 0x141ed134f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5924;

    // 0x141ed1395: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6001;

    // 0x141ed13b3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6323280df1d60899;

    // 0x141ed13c4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6057;

    // 0x141ed14d1: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6381;

    // 0x141ed1513: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6449;

    // 0x141ed152e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19613eaa2f6d9c5a;

    // 0x141ed1540: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6503;

    // 0x141ed1573: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x16;
    *(uint8_t*)0x7fff001fedb6 = 0x85;
    *(uint8_t*)0x7fff001fedb5 = 0xfe;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0xd0;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0x6b;
    *(uint64_t*)0x7fff001fedb0 = v6572;

    // 0x141ed15c3: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6670;

    // 0x141ed167b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6915;

    // 0x141ed16e3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v7085;

    // 0x141ed174c: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7203;

    // 0x141ed1763: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t547;
    *(uint8_t*)0x7fff001fed8e = t548;
    *(uint8_t*)0x7fff001fed8d = t549;
    *(uint8_t*)0x7fff001fed8c = t550;
    *(uint8_t*)0x7fff001fed8b = t551;
    *(uint8_t*)0x7fff001fed8a = t552;
    *(uint8_t*)0x7fff001fed89 = t553;
    *(uint64_t*)0x7fff001fed88 = v7239;

    // 0x141ed17ac: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x45;
    *(uint8_t*)0x7fff001fedce = 0x12;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0xfc;
    *(uint8_t*)0x7fff001fedcb = 0xcf;
    *(uint8_t*)0x7fff001fedca = 0x38;
    *(uint8_t*)0x7fff001fedc9 = 0x53;
    *(uint64_t*)0x7fff001fedc8 = v7326;

    // 0x141ed17ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v7387;

    // 0x141ed183e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ed1854: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ed1868: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141ed1870: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x3f;

    // 0x141ed187d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141ed1892: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v7633;

    // 0x141ed189d: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v7633;

    // 0x141ed18a4: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v7659;

    // 0x141ed18a8: mov qword ptr [rcx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v7227;

    // 0x141ed18ac: mov qword ptr [rcx + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t582;
    *(uint8_t*)0x7fff001fee96 = t583;
    *(uint8_t*)0x7fff001fee95 = t584;
    *(uint8_t*)0x7fff001fee94 = t585;
    *(uint8_t*)0x7fff001fee93 = t586;
    *(uint8_t*)0x7fff001fee92 = t587;
    *(uint8_t*)0x7fff001fee91 = t588;
    *(uint64_t*)0x7fff001fee90 = v7269;

    // 0x141ed18b4: mov qword ptr [rcx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t589;
    *(uint8_t*)0x7fff001feece = t590;
    *(uint8_t*)0x7fff001feecd = t591;
    *(uint8_t*)0x7fff001feecc = t592;
    *(uint8_t*)0x7fff001feecb = t593;
    *(uint8_t*)0x7fff001feeca = t594;
    *(uint8_t*)0x7fff001feec9 = t595;
    *(uint64_t*)0x7fff001feec8 = v7694;

    // 0x141ed18eb: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t596;
    *(uint8_t*)0x7fff001fef2e = t597;
    *(uint8_t*)0x7fff001fef2d = t598;
    *(uint8_t*)0x7fff001fef2c = t599;
    *(uint8_t*)0x7fff001fef2b = t600;
    *(uint8_t*)0x7fff001fef2a = t601;
    *(uint8_t*)0x7fff001fef29 = t602;
    *(uint64_t*)0x7fff001fef28 = v7765;

    // 0x141ed194c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7855;

    // 0x141ed19dd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8004;

    // 0x141ed1a11: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v8065;

    // 0x141ed1a21: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8090;

    // 0x141ed1a3d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8127;

    // 0x141ed1a74: mov qword ptr [rcx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8207;

    // 0x141ed1ac2: mov qword ptr [rcx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t610;
    *(uint8_t*)0x7fff001fef9e = t611;
    *(uint8_t*)0x7fff001fef9d = t612;
    *(uint8_t*)0x7fff001fef9c = t613;
    *(uint8_t*)0x7fff001fef9b = t614;
    *(uint8_t*)0x7fff001fef9a = t615;
    *(uint8_t*)0x7fff001fef99 = t616;
    *(uint64_t*)0x7fff001fef98 = v8270;

    // 0x141ed1aef: imul r15d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x141ed1af3: add r11d, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x141ed1af6: add r11d, 0xa4fb49ad
    *(bytes<0>*)<sym> = t619;

    // 0x141ed1b6a: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t620;
    *(uint8_t*)0x7fff001fefb6 = t621;
    *(uint8_t*)0x7fff001fefb5 = t622;
    *(uint8_t*)0x7fff001fefb4 = t623;
    *(uint8_t*)0x7fff001fefb3 = t624;
    *(uint8_t*)0x7fff001fefb2 = t625;
    *(uint8_t*)0x7fff001fefb1 = t626;
    *(uint64_t*)0x7fff001fefb0 = v8487;

    // 0x141ed1b89: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v8526;

    // 0x140438faa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140438faf;

    // 0x140438fb7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140438fbb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v8679;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v8687;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t648;
    *(uint8_t*)0x7fff001fefe6 = t649;
    *(uint8_t*)0x7fff001fefe5 = t650;
    *(uint8_t*)0x7fff001fefe4 = t651;
    *(uint8_t*)0x7fff001fefe3 = t652;
    *(uint8_t*)0x7fff001fefe2 = t653;
    *(uint8_t*)0x7fff001fefe1 = t654;
    *(uint64_t*)0x7fff001fefe0 = v8719;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v8717;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x4a0b3a8c39210f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x4a0b3a8c39210f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x4a0b3a8c39210f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x4a0b3a8c39210f34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x4a0b3a8c39210f36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x4a0b3a8c39210f38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x4a0b3a8c39210f3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x4a0b3a8c39210f3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x4a0b3a8c39210f3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x4a0b3a8c39210f40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x4a0b3a8c39210f42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x4a0b3a8c39210f44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x4a0b3a8c39210f46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x4a0b3a8c39210f48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x4a0b3a8c39210f4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x4a0b3a8c39210f4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x4a0b3a8c39210f4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x4a0b3a8c39210f50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x4a0b3a8c39210f52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x4a0b3a8c39210f54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x4a0b3a8c39210f56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x4a0b3a8c39210f58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x4a0b3a8c39210f5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x4a0b3a8c39210f5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x4a0b3a8c39210f5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x4a0b3a8c39210f60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x4a0b3a8c39210f62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x4a0b3a8c39210f64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x4a0b3a8c39210f66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x4a0b3a8c39210f68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x4a0b3a8c39210f6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x4a0b3a8c39210f6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x4a0b3a8c39210f6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x4a0b3a8c39210f70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x4a0b3a8c39210f72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x4a0b3a8c39210f74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x4a0b3a8c39210f76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x4a0b3a8c39210f78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x4a0b3a8c39210f7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x4a0b3a8c39210f7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x4a0b3a8c39210f7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x4a0b3a8c39210f80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x4a0b3a8c39210f82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;
```

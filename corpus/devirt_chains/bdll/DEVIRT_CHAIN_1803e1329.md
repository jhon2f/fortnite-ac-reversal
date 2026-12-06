# Devirtualized pseudocode — chain bdll_1803e1329

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e1329` |
| seed | `0x9efbc7e4cec226c2` |
| insns_emulated | `1307` |
| expected_insns | `1246` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803b58e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1137 |
| raw mem_writes | 1598 |
| stmts after lifting | 2735 |
| constant-only writes before fold | 1298 |
| constant-only writes after fold  | 1298 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 925 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2968 ^ v2966)
    t2 = (v2970 * v2966)
    t3 = (v2981 >> 0x3c)
    t4 = (v2990 >> 0x20)
    t5 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
    t6 = (v2999 ^ v2977)
    t7 = (v3016 * v2966)
    t8 = (v3029 ^ v3027)
    t9 = (v3031 * v3027)
   t10 = (v3042 >> 0x3c)
   t11 = (v3051 >> 0x20)
   t12 = (v3053 >> (zext<64>(extract<7:0>(v3044)) & 0x3f))
   t13 = (v3060 ^ v3038)
   t14 = (v3067 * v3027)
   t15 = (v3074 ^ v3023)
   t16 = (v3085 + v3078)
   t17 = (v3097 ^ v3095)
   t18 = (v3099 * v3095)
   t19 = (v3110 >> 0x3c)
   t20 = (v3119 >> 0x20)
   t21 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t22 = (v3128 ^ v3106)
   t23 = (v3135 * v3095)
   t24 = (v3142 ^ v3023)
   t25 = (v3155 ^ v3153)
   t26 = (v3157 * v3153)
   t27 = (v3168 >> 0x3c)
   t28 = (v3177 >> 0x20)
   t29 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t30 = (v3193 ^ v3146)
   t31 = (v3186 ^ v3164)
   t32 = (v3202 * v3153)
   t33 = (v3209 ^ v3023)
   t34 = (v3220 ^ v3213)
   t35 = (v3222 | v3195)
   t36 = concat(0x0, ((v3292 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3296)
   t38 = (v3298 * v3296)
   t39 = (v3309 >> 0x3c)
   t40 = (v3318 >> 0x20)
   t41 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
   t42 = (v3327 ^ v3305)
   t43 = (v3334 * v3296)
   t44 = (v3341 ^ v3023)
   t45 = concat(0x0, ((v3367 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3375)
   t47 = (v3376 * v3087)
   t48 = (v3410 ^ v3408)
   t49 = (v3412 * v3408)
   t50 = (v3423 >> 0x3c)
   t51 = (v3432 >> 0x20)
   t52 = (v3434 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t53 = (v3441 ^ v3419)
   t54 = (v3556 * v3408)
   t55 = (v3569 ^ v3567)
   t56 = (v3571 * v3567)
   t57 = (v3582 >> 0x3c)
   t58 = (v3591 >> 0x20)
   t59 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t60 = (v3600 ^ v3578)
   t61 = (v3607 * v3567)
   t62 = (v3563 ^ v3614)
   t63 = (v3627 ^ v3625)
   t64 = (v3629 * v3625)
   t65 = (v3640 >> 0x3c)
   t66 = (v3649 >> 0x20)
   t67 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t68 = (v3665 ^ v3618)
   t69 = (v3658 ^ v3636)
   t70 = (v3674 * v3625)
   t71 = (v3681 ^ v3614)
   t72 = (v3692 ^ v3685)
   t73 = (v3723 - v3383)
   t74 = (v3694 | v3667)
   t75 = concat(extract<63:8>(v3737), ((v3742 == 1) ? 0x1 : 0x0))
   t76 = (v3748 ^ v3746)
   t77 = (v3750 * v3746)
   t78 = (v3761 >> 0x3c)
   t79 = (v3770 >> 0x20)
   t80 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t81 = (v3779 ^ v3757)
   t82 = (v3786 * v3746)
   t83 = concat(0x0, (0x1 & ((v3742 == 1) ? 0x1 : 0x0)))
   t84 = (v3793 ^ v3614)
   t85 = concat(0x0, ((v3826 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3833)
   t87 = (v3838 ^ v3836)
   t88 = (v3840 * v3836)
   t89 = (v3851 >> 0x3c)
   t90 = (v3860 >> 0x20)
   t91 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t92 = zext<?>(v3876)
   t93 = (v3869 ^ v3847)
   t94 = (v3895 * v3836)
   t95 = (v3902 ^ v3614)
   t96 = (v3733 + v3383)
   t97 = (v3932 - v3924)
   t98 = (v3942 + v3934)
   t99 = (v3944 * v3877)
  t100 = concat(extract<63:8>(v3614), 0x1)
  t101 = (v3952 + v3924)
  t102 = (v4172 - v3968)
  t103 = (v4395 - v3968)
  t104 = (v4397 - v4199)
  t105 = (v4424 + v4405)
  t106 = (v4436 ^ v4434)
  t107 = (v4438 * v4434)
  t108 = (v4449 >> 0x3c)
  t109 = (v4458 >> 0x20)
  t110 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
  t111 = (v4467 ^ v4445)
  t112 = (v4483 ^ v4481)
  t113 = (v4485 * v4481)
  t114 = (v4496 >> 0x3c)
  t115 = (v4505 >> 0x20)
  t116 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
  t117 = (v4474 * v4434)
  t118 = (v4514 ^ v4492)
  t119 = (v4525 * v4481)
  t120 = (v4532 ^ v4521)
  t121 = (v4545 ^ v4543)
  t122 = (v4547 * v4543)
  t123 = (v4558 >> 0x3c)
  t124 = (v4567 >> 0x20)
  t125 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
  t126 = (v4583 ^ v4536)
  t127 = (v4576 ^ v4554)
  t128 = (v4592 * v4543)
  t129 = (v4599 ^ v4521)
  t130 = (v4610 ^ v4603)
  t131 = (v4634 + v3968)
  t132 = (v4644 - v4636)
  t133 = (v4612 | v4585)
  t134 = concat(extract<63:8>(v4671), ((v4676 == 1) ? 0x1 : 0x0))
  t135 = concat(extract<63:8>(v4671), 0x0)
  t136 = (v4689 ^ v4687)
  t137 = (v4691 * v4687)
  t138 = (v4702 >> 0x3c)
  t139 = (v4711 >> 0x20)
  t140 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t141 = (v4720 ^ v4698)
  t142 = (v4727 * v4687)
  t143 = (v4734 ^ v4521)
  t144 = concat(0x0, ((v4760 == 1) ? 0x1 : 0x0))
  t145 = (v4775 ^ v4773)
  t146 = (v4777 * v4773)
  t147 = (v4788 >> 0x3c)
  t148 = (v4797 >> 0x20)
  t149 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
  t150 = (v4815 - v3371)
  t151 = (v4806 ^ v4784)
  t152 = (v4846 * v4773)
  t153 = (v4853 ^ v4521)
  t154 = (v4879 + v4857)
  t155 = (v4857 - v3968)
  t156 = (v4895 - v4199)
  t157 = (v4927 + v4919)
  t158 = (v4636 + v4875)
  t159 = (v4967 - v4974)
  t160 = (v4984 + v4976)
  t161 = (v4994 + v4957)
  t162 = (v4996 + 0xb863)
  t163 = (v5042 - v4813)
  t164 = (v5181 + v3906)
  t165 = (v5183 * v5191)
  t166 = (v5197 - v5193)
  t167 = (v4388 - v5193)
  t168 = (v5213 - v5209)
  t169 = (v5229 + v5221)
  t170 = (v4887 - v5252)
  t171 = (v5264 + v5256)
  t172 = (v5319 + v5193)
  t173 = (v5327 + v5209)
  t174 = (v5345 + v5343)
  t175 = (v5374 | v3710)
  t176 = (v5383 * v5376)
  t177 = (v5391 * v5376)
  t178 = (v5403 + v5399)
  t179 = (v5399 - v5413)
  t180 = (v5425 + v5417)
  t181 = (v5439 + v4994)
  t182 = (v5385 + v5315)
  t183 = (v5459 + v5413)
  t184 = (v5491 + v5483)
  t185 = (v5493 + v4998)
  t186 = zext<?>(v5609)
  t187 = zext<?>(v5730)
  t188 = zext<?>(v5761)
  t189 = zext<?>(v5852)
  t190 = zext<?>(v5943)
  t191 = zext<?>(v5974)
  t192 = zext<?>(v6005)
  t193 = zext<?>(v6066)
  t194 = zext<?>(v6097)
  t195 = zext<?>(v6218)
  t196 = zext<?>(v6309)
  t197 = (v6362 + v6360)
  t198 = (v6383 + v6360)
  t199 = (v6364 + 0x17fffb669)
  t200 = (v6412 + v6404)
  t201 = concat(0x0, (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t202 = (v6492 ^ v6450)
  t203 = (v6494 + v6484)
  t204 = (v6509 + v6501)
  t205 = (v6519 ^ v6450)
  t206 = (v6521 + v6484)
  t207 = (v6536 + v6528)
  t208 = (v6546 ^ v6450)
  t209 = (v6555 + v6548)
  t210 = (v6576 ^ v6450)
  t211 = (v6578 + v6484)
  t212 = (v6593 + v6585)
  t213 = (v6603 ^ v6450)
  t214 = (v6605 + v6484)
  t215 = (v6622 ^ v6620)
  t216 = (v6624 * v6620)
  t217 = (v6635 >> 0x3c)
  t218 = (v6644 >> 0x20)
  t219 = (v6646 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
  t220 = (v6660 + v6612)
  t221 = (v6653 ^ v6631)
  t222 = (v6670 * v6620)
  t223 = (v6683 ^ v6681)
  t224 = (v6685 * v6681)
  t225 = (v6696 >> 0x3c)
  t226 = (v6705 >> 0x20)
  t227 = (v6707 >> (zext<64>(extract<7:0>(v6698)) & 0x3f))
  t228 = (v6714 ^ v6692)
  t229 = (v6721 * v6681)
  t230 = (v6728 ^ v6677)
  t231 = (v6739 + v6732)
  t232 = (v6751 ^ v6749)
  t233 = (v6753 * v6749)
  t234 = (v6764 >> 0x3c)
  t235 = (v6773 >> 0x20)
  t236 = (v6775 >> (zext<64>(extract<7:0>(v6766)) & 0x3f))
  t237 = (v6782 ^ v6760)
  t238 = (v6789 * v6749)
  t239 = (v6796 ^ v6677)
  t240 = (v6809 ^ v6807)
  t241 = (v6811 * v6807)
  t242 = (v6822 >> 0x3c)
  t243 = (v6831 >> 0x20)
  t244 = (v6833 >> (zext<64>(extract<7:0>(v6824)) & 0x3f))
  t245 = (v6847 ^ v6800)
  t246 = (v6840 ^ v6818)
  t247 = (v6856 * v6807)
  t248 = (v6863 ^ v6677)
  t249 = (v6874 ^ v6867)
  t250 = (v6894 * v6480)
  t251 = (v6538 * v6480)
  t252 = (v6595 * v6480)
  t253 = (v6662 * v6480)
  t254 = (v6876 | v6849)
  t255 = concat(0x0, ((v6946 == 1) ? 0x1 : 0x0))
  t256 = (v6448 ^ v6950)
  t257 = (v6952 * v6950)
  t258 = (v6963 >> 0x3c)
  t259 = (v6972 >> 0x20)
  t260 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t261 = (v6981 ^ v6959)
  t262 = (v6988 * v6950)
  t263 = (v6995 ^ v6677)
  t264 = concat(0x0, ((v7021 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7029)
  t266 = (v7030 * v6741)
  t267 = concat(0x0, (((~(v7054) & ~(v7058)) == 1) ? 0x1 : 0x0))
  t268 = (v7064 ^ v7062)
  t269 = (v7066 * v7062)
  t270 = (v7077 >> 0x3c)
  t271 = (v7086 >> 0x20)
  t272 = (v7088 >> (zext<64>(extract<7:0>(v7079)) & 0x3f))
  t273 = (v7095 ^ v7073)
  t274 = (v7210 * v7062)
  t275 = (v7223 ^ v7221)
  t276 = (v7225 * v7221)
  t277 = (v7236 >> 0x3c)
  t278 = (v7245 >> 0x20)
  t279 = (v7247 >> (zext<64>(extract<7:0>(v7238)) & 0x3f))
  t280 = (v7254 ^ v7232)
  t281 = (v7261 * v7221)
  t282 = (v7217 ^ v7268)
  t283 = (v7281 ^ v7279)
  t284 = (v7283 * v7279)
  t285 = (v7294 >> 0x3c)
  t286 = (v7303 >> 0x20)
  t287 = (v7305 >> (zext<64>(extract<7:0>(v7296)) & 0x3f))
  t288 = (v7319 ^ v7272)
  t289 = (v7312 ^ v7290)
  t290 = (v7328 * v7279)
  t291 = (v7335 ^ v7268)
  t292 = (v7346 ^ v7339)
  t293 = zext<?>(v7355)
  t294 = zext<?>(v7358)
  t295 = zext<?>(v7367)
  t296 = (v7381 - v7037)
  t297 = (v7383 * v7368)
  t298 = (v7348 | v7321)
  t299 = concat(extract<63:8>(v7395), ((v7400 == 1) ? 0x1 : 0x0))
  t300 = (v7406 ^ v7404)
  t301 = (v7408 * v7404)
  t302 = (v7419 >> 0x3c)
  t303 = (v7428 >> 0x20)
  t304 = (v7430 >> (zext<64>(extract<7:0>(v7421)) & 0x3f))
  t305 = (v7437 ^ v7415)
  t306 = (v7444 * v7404)
  t307 = concat(0x0, ((((~(v7054) & ~(v7058)) == 1) ? 0x1 : 0x0) & ((v7400 == 1) ? 0x1 : 0x0)))
  t308 = (v7451 ^ v7268)
  t309 = concat(0x0, ((v7484 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v7491)
  t311 = (v7496 ^ v7494)
  t312 = (v7498 * v7494)
  t313 = (v7509 >> 0x3c)
  t314 = (v7518 >> 0x20)
  t315 = (v7520 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
  t316 = zext<?>(v7534)
  t317 = (v7527 ^ v7505)
  t318 = (v7553 * v7494)
  t319 = (v7560 ^ v7268)
  t320 = (v7391 + v7037)
  t321 = (v7590 - v7582)
  t322 = (v7600 + v7592)
  t323 = (v7602 * v7535)
  t324 = concat(extract<63:8>(v7268), (((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0))
  t325 = (v7610 + v7582)
  t326 = zext<?>(v7821)
  t327 = concat(extract<63:8>(v7822), (extract<7:0>(v7050) & (((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0)))
  t328 = (v7831 - v7626)
  t329 = zext<?>(v7842)
  t330 = (v7833 * v7843)
  t331 = (v8056 - v7626)
  t332 = (v8058 - v7860)
  t333 = (v8085 + v8066)
  t334 = (v8097 ^ v8095)
  t335 = (v8099 * v8095)
  t336 = (v8110 >> 0x3c)
  t337 = (v8119 >> 0x20)
  t338 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t339 = (v8128 ^ v8106)
  t340 = (v8144 ^ v8142)
  t341 = (v8146 * v8142)
  t342 = (v8157 >> 0x3c)
  t343 = (v8166 >> 0x20)
  t344 = (v8168 >> (zext<64>(extract<7:0>(v8159)) & 0x3f))
  t345 = (v8135 * v8095)
  t346 = (v8175 ^ v8153)
  t347 = (v8186 * v8142)
  t348 = (v8193 ^ v8182)
  t349 = (v8206 ^ v8204)
  t350 = (v8208 * v8204)
  t351 = (v8219 >> 0x3c)
  t352 = (v8228 >> 0x20)
  t353 = (v8230 >> (zext<64>(extract<7:0>(v8221)) & 0x3f))
  t354 = (v8244 ^ v8197)
  t355 = (v8237 ^ v8215)
  t356 = (v8253 * v8204)
  t357 = (v8260 ^ v8182)
  t358 = (v8271 ^ v8264)
  t359 = zext<?>(v8284)
  t360 = concat(extract<63:8>(v8285), (extract<7:0>(v7050) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0)))
  t361 = (v8296 + v7626)
  t362 = (v8306 - v8298)
  t363 = zext<?>(v8317)
  t364 = (v8308 * v8318)
  t365 = (v8273 | v8246)
  t366 = concat(extract<63:8>(v8335), ((v8340 == 1) ? 0x1 : 0x0))
  t367 = concat(extract<63:8>(v8335), (((v8340 == 1) ? 0x1 : 0x0) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0)))
  t368 = (v8353 ^ v8351)
  t369 = (v8355 * v8351)
  t370 = (v8366 >> 0x3c)
  t371 = (v8375 >> 0x20)
  t372 = (v8377 >> (zext<64>(extract<7:0>(v8368)) & 0x3f))
  t373 = (v8384 ^ v8362)
  t374 = (v8391 * v8351)
  t375 = (v8398 ^ v8182)
  t376 = concat(0x0, ((v8424 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v8429)
  t378 = zext<?>(v8432)
  t379 = (v8442 ^ v8440)
  t380 = (v8444 * v8440)
  t381 = (v8455 >> 0x3c)
  t382 = (v8464 >> 0x20)
  t383 = (v8466 >> (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t384 = (v8482 - v7025)
  t385 = (v8492 | v8318)
  t386 = (v8484 * v8494)
  t387 = (v8501 + v7025)
  t388 = (v8473 ^ v8451)
  t389 = (v8513 * v8440)
  t390 = (v8520 ^ v8182)
  t391 = (v8531 ^ v8533)
  t392 = (v8544 - v8535)
  t393 = (v8546 + v8524)
  t394 = (v8524 - v7626)
  t395 = (v8562 - v7860)
  t396 = (v8578 - v8331)
  t397 = (v8594 + v8586)
  t398 = (v8298 + v8542)
  t399 = (v8604 + v8331)
  t400 = (v8596 * v8433)
  t401 = (v8612 + v8620)
  t402 = (v8632 ^ v8533)
  t403 = (v8634 - v8641)
  t404 = (v8651 + v8643)
  t405 = (v8661 + v8624)
  t406 = (v8663 + 0xb863)
  t407 = (v8653 * v8494)
  t408 = (v8686 + v8641)
  t409 = (v8709 - v8480)
  t410 = (v8711 * v8494)
  t411 = (v8719 + v8480)
  t412 = (v8755 * v8494)
  t413 = (v8790 * v8494)
  t414 = (v8821 ^ v8533)
  t415 = (v8823 - v8535)
  t416 = (v8838 + v8830)
  t417 = (v8848 + v7564)
  t418 = (v8850 * v8858)
  t419 = (v8864 - v8860)
  t420 = (v8866 * v8874)
  t421 = (v8049 - v8860)
  t422 = (v8880 - v8876)
  t423 = (v8896 + v8888)
  t424 = (v8840 * v8912)
  t425 = (v8554 - v8919)
  t426 = (v8931 + v8923)
  t427 = (v8919 + v8535)
  t428 = (v8949 + v8941)
  t429 = (v8933 * v8433)
  t430 = (v8951 + v8959)
  t431 = (v8984 + v8982)
  t432 = (v8986 + v8860)
  t433 = (v8994 + v8876)
  t434 = (v9012 + v9010)
  t435 = (v9041 | v7368)
  t436 = (v9050 * v9043)
  t437 = (v9058 * v9043)
  t438 = (v9070 + v9066)
  t439 = (v9072 * v8912)
  t440 = (v9066 - v9080)
  t441 = (v9092 + v9084)
  t442 = (v9094 * v8318)
  t443 = (v9084 - v9102)
  t444 = (v9106 + v8661)
  t445 = (v9114 * v8433)
  t446 = (v9052 + v8982)
  t447 = (v9126 + v9080)
  t448 = (v9134 + v9102)
  t449 = (v9142 + v9122)
  t450 = (v9158 + v9150)
  t451 = (v9160 + v8665)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2051)
  t502 = extract<55:48>(v2051)
  t503 = extract<47:40>(v2051)
  t504 = extract<39:32>(v2051)
  t505 = extract<31:24>(v2051)
  t506 = extract<23:16>(v2051)
  t507 = extract<15:8>(v2051)
  t508 = extract<63:56>(v2247)
  t509 = extract<55:48>(v2247)
  t510 = extract<47:40>(v2247)
  t511 = extract<39:32>(v2247)
  t512 = extract<31:24>(v2247)
  t513 = extract<23:16>(v2247)
  t514 = extract<15:8>(v2247)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = (v3345 - v3352)
  t537 = (extract<31:0>(v3373) & extract<31:0>(v3294))
  t538 = extract<63:56>(v3472)
  t539 = extract<55:48>(v3472)
  t540 = extract<47:40>(v3472)
  t541 = extract<39:32>(v3472)
  t542 = extract<31:24>(v3472)
  t543 = extract<23:16>(v3472)
  t544 = extract<15:8>(v3472)
  t545 = extract<63:56>(v3498)
  t546 = extract<55:48>(v3498)
  t547 = extract<47:40>(v3498)
  t548 = extract<39:32>(v3498)
  t549 = extract<31:24>(v3498)
  t550 = extract<23:16>(v3498)
  t551 = extract<15:8>(v3498)
  t552 = (v3804 - v3811)
  t553 = (0x1 & ((v3742 == 1) ? 0x1 : 0x0))
  t554 = zext<?>(v3832)
  t555 = (extract<31:0>(v3830) & v3833)
  t556 = extract<63:56>(v3877)
  t557 = extract<55:48>(v3877)
  t558 = extract<47:40>(v3877)
  t559 = extract<39:32>(v3877)
  t560 = extract<31:24>(v3876)
  t561 = extract<23:16>(v3876)
  t562 = extract<15:8>(v3876)
  t563 = extract<63:56>(v3906)
  t564 = extract<55:48>(v3906)
  t565 = extract<47:40>(v3906)
  t566 = extract<39:32>(v3906)
  t567 = extract<31:24>(v3906)
  t568 = extract<23:16>(v3906)
  t569 = extract<15:8>(v3906)
  t570 = extract<63:56>(v3371)
  t571 = extract<55:48>(v3371)
  t572 = extract<47:40>(v3371)
  t573 = extract<39:32>(v3371)
  t574 = extract<31:24>(v3371)
  t575 = extract<23:16>(v3371)
  t576 = extract<15:8>(v3371)
  t577 = extract<63:56>(v4199)
  t578 = extract<55:48>(v4199)
  t579 = extract<47:40>(v4199)
  t580 = extract<39:32>(v4199)
  t581 = extract<31:24>(v4199)
  t582 = extract<23:16>(v4199)
  t583 = extract<15:8>(v4199)
  t584 = (v4738 - v4745)
  t585 = extract<63:56>(v4998)
  t586 = extract<55:48>(v4998)
  t587 = extract<47:40>(v4998)
  t588 = extract<39:32>(v4998)
  t589 = extract<31:24>(v4998)
  t590 = extract<23:16>(v4998)
  t591 = extract<15:8>(v4998)
  t592 = extract<63:56>(v5023)
  t593 = extract<55:48>(v5023)
  t594 = extract<47:40>(v5023)
  t595 = extract<39:32>(v5023)
  t596 = extract<31:24>(v5023)
  t597 = extract<23:16>(v5023)
  t598 = extract<15:8>(v5023)
  t599 = extract<63:56>(v5056)
  t600 = extract<55:48>(v5056)
  t601 = extract<47:40>(v5056)
  t602 = extract<39:32>(v5056)
  t603 = extract<31:24>(v5056)
  t604 = extract<23:16>(v5056)
  t605 = extract<15:8>(v5056)
  t606 = extract<63:56>(v4838)
  t607 = extract<55:48>(v4838)
  t608 = extract<47:40>(v4838)
  t609 = extract<39:32>(v4838)
  t610 = extract<31:24>(v4838)
  t611 = extract<23:16>(v4838)
  t612 = extract<15:8>(v4838)
  t613 = extract<63:56>(v5355)
  t614 = extract<55:48>(v5355)
  t615 = extract<47:40>(v5355)
  t616 = extract<39:32>(v5355)
  t617 = extract<31:24>(v5355)
  t618 = extract<23:16>(v5355)
  t619 = extract<15:8>(v5355)
  t620 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5109, v5110, v5111, v5112, v5113, v5114, v5115, v5116)
  t621 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t622 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t623 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t624 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t625 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t626 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t627 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5076, v5077, v5078, v5079, v5080, v5081, v5082, v5083)
  t628 = concat(v5065, v5066, v5067, v5068, v5069, v5070, v5071, v5072, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t629 = concat(v5032, v5033, v5034, v5035, v5036, v5037, v5038, v5039, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t630 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5009, v5010, v5011, v5012, v5013, v5014, v5015, v5016)
  t631 = extract<63:56>(v6364)
  t632 = extract<55:48>(v6364)
  t633 = extract<47:40>(v6364)
  t634 = extract<39:32>(v6364)
  t635 = extract<31:24>(v6364)
  t636 = extract<23:16>(v6364)
  t637 = extract<15:8>(v6364)
  t638 = extract<63:56>(v6385)
  t639 = extract<55:48>(v6385)
  t640 = extract<47:40>(v6385)
  t641 = extract<39:32>(v6385)
  t642 = extract<31:24>(v6385)
  t643 = extract<23:16>(v6385)
  t644 = extract<15:8>(v6385)
  t645 = extract<63:56>(v5519)
  t646 = extract<55:48>(v5519)
  t647 = extract<47:40>(v5519)
  t648 = extract<39:32>(v5519)
  t649 = extract<31:24>(v5519)
  t650 = extract<23:16>(v5519)
  t651 = extract<15:8>(v5519)
  t652 = extract<63:56>(v6450)
  t653 = extract<55:48>(v6450)
  t654 = extract<47:40>(v6450)
  t655 = extract<39:32>(v6450)
  t656 = extract<31:24>(v6450)
  t657 = extract<23:16>(v6450)
  t658 = extract<15:8>(v6450)
  t659 = (v6450 - v6463)
  t660 = extract<63:56>(v6557)
  t661 = extract<55:48>(v6557)
  t662 = extract<47:40>(v6557)
  t663 = extract<39:32>(v6557)
  t664 = extract<31:24>(v6557)
  t665 = extract<23:16>(v6557)
  t666 = extract<15:8>(v6557)
  t667 = extract<63:56>(v6904)
  t668 = extract<55:48>(v6904)
  t669 = extract<47:40>(v6904)
  t670 = extract<39:32>(v6904)
  t671 = extract<31:24>(v6904)
  t672 = extract<23:16>(v6904)
  t673 = extract<15:8>(v6904)
  t674 = extract<63:56>(v6919)
  t675 = extract<55:48>(v6919)
  t676 = extract<47:40>(v6919)
  t677 = extract<39:32>(v6919)
  t678 = extract<31:24>(v6919)
  t679 = extract<23:16>(v6919)
  t680 = extract<15:8>(v6919)
  t681 = (v6999 - v7006)
  t682 = (extract<31:0>(v7027) & extract<31:0>(v6948))
  t683 = (v7050 - v7041)
  t684 = extract<63:56>(v7113)
  t685 = extract<55:48>(v7113)
  t686 = extract<47:40>(v7113)
  t687 = extract<39:32>(v7113)
  t688 = extract<31:24>(v7113)
  t689 = extract<23:16>(v7113)
  t690 = extract<15:8>(v7113)
  t691 = extract<63:56>(v7126)
  t692 = extract<55:48>(v7126)
  t693 = extract<47:40>(v7126)
  t694 = extract<39:32>(v7126)
  t695 = extract<31:24>(v7126)
  t696 = extract<23:16>(v7126)
  t697 = extract<15:8>(v7126)
  t698 = extract<63:56>(v7152)
  t699 = extract<55:48>(v7152)
  t700 = extract<47:40>(v7152)
  t701 = extract<39:32>(v7152)
  t702 = extract<31:24>(v7152)
  t703 = extract<23:16>(v7152)
  t704 = extract<15:8>(v7152)
  t705 = extract<63:56>(v7195)
  t706 = extract<55:48>(v7195)
  t707 = extract<47:40>(v7195)
  t708 = extract<39:32>(v7195)
  t709 = extract<31:24>(v7195)
  t710 = extract<23:16>(v7195)
  t711 = extract<15:8>(v7195)
  t712 = extract<31:0>(v7050)
  t713 = (v7355 & extract<31:0>(v7060))
  t714 = extract<7:0>(v7358)
  t715 = zext<?>(v7366)
  t716 = extract<63:56>(v7368)
  t717 = extract<55:48>(v7368)
  t718 = extract<47:40>(v7368)
  t719 = extract<39:32>(v7368)
  t720 = extract<31:24>(v7367)
  t721 = extract<23:16>(v7367)
  t722 = extract<15:8>(v7367)
  t723 = (v7462 - v7469)
  t724 = ((((~(v7054) & ~(v7058)) == 1) ? 0x1 : 0x0) & ((v7400 == 1) ? 0x1 : 0x0))
  t725 = zext<?>(v7490)
  t726 = (extract<31:0>(v7488) & v7491)
  t727 = extract<63:56>(v7535)
  t728 = extract<55:48>(v7535)
  t729 = extract<47:40>(v7535)
  t730 = extract<39:32>(v7535)
  t731 = extract<31:24>(v7534)
  t732 = extract<23:16>(v7534)
  t733 = extract<15:8>(v7534)
  t734 = extract<63:56>(v7564)
  t735 = extract<55:48>(v7564)
  t736 = extract<47:40>(v7564)
  t737 = extract<39:32>(v7564)
  t738 = extract<31:24>(v7564)
  t739 = extract<23:16>(v7564)
  t740 = extract<15:8>(v7564)
  t741 = (v7050 - v7614)
  t742 = (extract<7:0>(v7050) & (((~(v7618) & ~(v7622)) == 1) ? 0x1 : 0x0))
  t743 = zext<?>(v7841)
  t744 = extract<63:56>(v7843)
  t745 = extract<55:48>(v7843)
  t746 = extract<47:40>(v7843)
  t747 = extract<39:32>(v7843)
  t748 = extract<31:24>(v7842)
  t749 = extract<23:16>(v7842)
  t750 = extract<15:8>(v7842)
  t751 = extract<63:56>(v7025)
  t752 = extract<55:48>(v7025)
  t753 = extract<47:40>(v7025)
  t754 = extract<39:32>(v7025)
  t755 = extract<31:24>(v7025)
  t756 = extract<23:16>(v7025)
  t757 = extract<15:8>(v7025)
  t758 = extract<63:56>(v7860)
  t759 = extract<55:48>(v7860)
  t760 = extract<47:40>(v7860)
  t761 = extract<39:32>(v7860)
  t762 = extract<31:24>(v7860)
  t763 = extract<23:16>(v7860)
  t764 = extract<15:8>(v7860)
  t765 = (extract<7:0>(v7050) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v8316)
  t767 = extract<63:56>(v8318)
  t768 = extract<55:48>(v8318)
  t769 = extract<47:40>(v8318)
  t770 = extract<39:32>(v8318)
  t771 = extract<31:24>(v8317)
  t772 = extract<23:16>(v8317)
  t773 = extract<15:8>(v8317)
  t774 = (v8402 - v8409)
  t775 = (((v8340 == 1) ? 0x1 : 0x0) & (((~(v6474) & ~(v6478)) == 1) ? 0x1 : 0x0))
  t776 = zext<?>(v8428)
  t777 = (extract<31:0>(v8426) & v8429)
  t778 = extract<63:56>(v8665)
  t779 = extract<55:48>(v8665)
  t780 = extract<47:40>(v8665)
  t781 = extract<39:32>(v8665)
  t782 = extract<31:24>(v8665)
  t783 = extract<23:16>(v8665)
  t784 = extract<15:8>(v8665)
  t785 = extract<63:56>(v8690)
  t786 = extract<55:48>(v8690)
  t787 = extract<47:40>(v8690)
  t788 = extract<39:32>(v8690)
  t789 = extract<31:24>(v8690)
  t790 = extract<23:16>(v8690)
  t791 = extract<15:8>(v8690)
  t792 = extract<63:56>(v8723)
  t793 = extract<55:48>(v8723)
  t794 = extract<47:40>(v8723)
  t795 = extract<39:32>(v8723)
  t796 = extract<31:24>(v8723)
  t797 = extract<23:16>(v8723)
  t798 = extract<15:8>(v8723)
  t799 = extract<63:56>(v8505)
  t800 = extract<55:48>(v8505)
  t801 = extract<47:40>(v8505)
  t802 = extract<39:32>(v8505)
  t803 = extract<31:24>(v8505)
  t804 = extract<23:16>(v8505)
  t805 = extract<15:8>(v8505)
  t806 = extract<63:56>(v8767)
  t807 = extract<55:48>(v8767)
  t808 = extract<47:40>(v8767)
  t809 = extract<39:32>(v8767)
  t810 = extract<31:24>(v8767)
  t811 = extract<23:16>(v8767)
  t812 = extract<15:8>(v8767)
  t813 = extract<63:56>(v8802)
  t814 = extract<55:48>(v8802)
  t815 = extract<47:40>(v8802)
  t816 = extract<39:32>(v8802)
  t817 = extract<31:24>(v8802)
  t818 = extract<23:16>(v8802)
  t819 = extract<15:8>(v8802)
  t820 = extract<63:56>(v8963)
  t821 = extract<55:48>(v8963)
  t822 = extract<47:40>(v8963)
  t823 = extract<39:32>(v8963)
  t824 = extract<31:24>(v8963)
  t825 = extract<23:16>(v8963)
  t826 = extract<15:8>(v8963)
  t827 = extract<63:56>(v9022)
  t828 = extract<55:48>(v9022)
  t829 = extract<47:40>(v9022)
  t830 = extract<39:32>(v9022)
  t831 = extract<31:24>(v9022)
  t832 = extract<23:16>(v9022)
  t833 = extract<15:8>(v9022)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180054119: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807c6a9a: mov rbp, rsp
    rbp = v2770;

    // 0x1807c6aa4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1807c6aac: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1807c6ab4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1807c6b6c: mov rbx, r8
    rbx = v2794;

    // 0x1807c6b6f: xor rbx, r11
    rbx = t1;

    // 0x1807c6b72: imul rbx, r11
    rbx = t2;

    // 0x1807c6b76: mov rcx, rbx
    rcx = v2977;

    // 0x1807c6b79: shr rcx, 0x3c
    rcx = t3;

    // 0x1807c6b7d: mov r9, rbx
    r9 = v2977;

    // 0x1807c6b80: shr r9, 0x20
    r9 = t4;

    // 0x1807c6b84: shr r9, cl
    r9 = t5;

    // 0x1807c6b94: xor r9, rbx
    r9 = t6;

    // 0x1807c6b97: imul r9, r11
    r9 = t7;

    // 0x1807c6ba5: mov r11, r8
    r11 = v2794;

    // 0x1807c6ba8: xor r11, r10
    r11 = t8;

    // 0x1807c6bab: imul r11, r10
    r11 = t9;

    // 0x1807c6baf: mov rcx, r11
    rcx = v3038;

    // 0x1807c6bb2: shr rcx, 0x3c
    rcx = t10;

    // 0x1807c6bb6: mov rbx, r11
    rbx = v3038;

    // 0x1807c6bb9: shr rbx, 0x20
    rbx = t11;

    // 0x1807c6bbd: shr rbx, cl
    rbx = t12;

    // 0x1807c6bc0: xor rbx, r11
    rbx = t13;

    // 0x1807c6bc3: imul rbx, r10
    rbx = t14;

    // 0x1807c6bc7: xor rbx, r9
    rbx = t15;

    // 0x1807c6bd4: add r10, rbx
    r10 = t16;

    // 0x1807c6be1: mov r14, r8
    r14 = v2794;

    // 0x1807c6be4: xor r14, rbx
    r14 = t17;

    // 0x1807c6be7: imul r14, rbx
    r14 = t18;

    // 0x1807c6beb: mov rcx, r14
    rcx = v3106;

    // 0x1807c6bee: shr rcx, 0x3c
    rcx = t19;

    // 0x1807c6bf2: mov r11, r14
    r11 = v3106;

    // 0x1807c6bf5: shr r11, 0x20
    r11 = t20;

    // 0x1807c6bf9: shr r11, cl
    r11 = t21;

    // 0x1807c6bfc: xor r11, r14
    r11 = t22;

    // 0x1807c6bff: imul r11, rbx
    r11 = t23;

    // 0x1807c6c03: xor r11, r9
    r11 = t24;

    // 0x1807c6c10: mov r14, r8
    r14 = v2794;

    // 0x1807c6c13: xor r14, rbx
    r14 = t25;

    // 0x1807c6c16: imul r14, rbx
    r14 = t26;

    // 0x1807c6c1a: mov rcx, r14
    rcx = v3164;

    // 0x1807c6c1d: shr rcx, 0x3c
    rcx = t27;

    // 0x1807c6c21: mov r15, r14
    r15 = v3164;

    // 0x1807c6c24: shr r15, 0x20
    r15 = t28;

    // 0x1807c6c28: shr r15, cl
    r15 = t29;

    // 0x1807c6c35: xor rcx, r11
    rcx = t30;

    // 0x1807c6c38: xor r15, r14
    r15 = t31;

    // 0x1807c6c3b: imul r15, rbx
    r15 = t32;

    // 0x1807c6c3f: xor r15, r9
    r15 = t33;

    // 0x1807c6c4c: xor r11, r15
    r11 = t34;

    // 0x1807c6c53: mov r15, r13
    r15 = v2857;

    // 0x1807c6c70: or r11, rcx
    r11 = t35;

    // 0x1807c6c73: sete bl
    rbx = t36;

    // 0x1807c6c80: xor r8, r11
    r8 = t37;

    // 0x1807c6c83: imul r8, r11
    r8 = t38;

    // 0x1807c6c87: mov rcx, r8
    rcx = v3305;

    // 0x1807c6c8a: shr rcx, 0x3c
    rcx = t39;

    // 0x1807c6c8e: mov r14, r8
    r14 = v3305;

    // 0x1807c6c91: shr r14, 0x20
    r14 = t40;

    // 0x1807c6c95: shr r14, cl
    r14 = t41;

    // 0x1807c6c98: xor r14, r8
    r14 = t42;

    // 0x1807c6c9b: imul r14, r11
    r14 = t43;

    // 0x1807c6c9f: xor r14, r9
    r14 = t44;

    // 0x1807c6cb2: mov r14, r12
    r14 = v2673;

    // 0x1807c6cb5: mov r12, qword ptr [r12 + 0x80]
    r12 = v2049;

    // 0x1807c6cbd: sete r9b
    r9 = t45;

    // 0x1807c6cc1: and r9d, ebx
    r9 = t46;

    // 0x1807c6cc4: imul r9, r10
    r9 = t47;

    // 0x1807c6cd4: mov r13, qword ptr [rbp - 0x20]
    r13 = v2796;

    // 0x1807c6ce8: mov r11, r12
    r11 = v3371;

    // 0x1807c6ceb: xor r11, r10
    r11 = t48;

    // 0x1807c6cee: imul r11, r10
    r11 = t49;

    // 0x1807c6cf2: mov rcx, r11
    rcx = v3419;

    // 0x1807c6cf5: shr rcx, 0x3c
    rcx = t50;

    // 0x1807c6cf9: mov r8, r11
    r8 = v3419;

    // 0x1807c6cfc: shr r8, 0x20
    r8 = t51;

    // 0x1807c6d00: shr r8, cl
    r8 = t52;

    // 0x1807c6d07: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x1807c6d0e: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x1807c6d16: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x1807c6d1e: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x1807c6d26: mov rax, qword ptr [r14 + 0x170]
    rax = v2411;

    // 0x1807c6d47: mov rax, qword ptr [rbp - 0x18]
    rax = v2903;

    // 0x1807c6d4f: mov rax, rcx
    rax = v3537;

    // 0x1807c6d52: xor r8, r11
    r8 = t53;

    // 0x1807c6d55: imul r8, r10
    r8 = t54;

    // 0x1807c6d63: mov r10, r12
    r10 = v3371;

    // 0x1807c6d66: xor r10, rdi
    r10 = t55;

    // 0x1807c6d69: imul r10, rdi
    r10 = t56;

    // 0x1807c6d6d: mov rcx, r10
    rcx = v3578;

    // 0x1807c6d70: shr rcx, 0x3c
    rcx = t57;

    // 0x1807c6d74: mov rsi, r10
    rsi = v3578;

    // 0x1807c6d77: shr rsi, 0x20
    rsi = t58;

    // 0x1807c6d7b: shr rsi, cl
    rsi = t59;

    // 0x1807c6d7e: xor rsi, r10
    rsi = t60;

    // 0x1807c6d81: imul rsi, rdi
    rsi = t61;

    // 0x1807c6d85: xor r8, rsi
    r8 = t62;

    // 0x1807c6d92: mov r10, r12
    r10 = v3371;

    // 0x1807c6d95: xor r10, rdi
    r10 = t63;

    // 0x1807c6d98: imul r10, rdi
    r10 = t64;

    // 0x1807c6d9c: mov rcx, r10
    rcx = v3636;

    // 0x1807c6d9f: shr rcx, 0x3c
    rcx = t65;

    // 0x1807c6da3: mov r11, r10
    r11 = v3636;

    // 0x1807c6da6: shr r11, 0x20
    r11 = t66;

    // 0x1807c6daa: shr r11, cl
    r11 = t67;

    // 0x1807c6db7: xor rcx, r8
    rcx = t68;

    // 0x1807c6dba: xor r11, r10
    r11 = t69;

    // 0x1807c6dbd: imul r11, rdi
    r11 = t70;

    // 0x1807c6dc1: xor r11, rsi
    r11 = t71;

    // 0x1807c6dce: xor r8, r11
    r8 = t72;

    // 0x1807c6de8: sub rdi, r9
    rdi = t73;

    // 0x1807c6deb: imul rdi, r10
    rdi = v3725;

    // 0x1807c6def: or r8, rcx
    r8 = t74;

    // 0x1807c6df2: sete r8b
    r8 = t75;

    // 0x1807c6e00: mov r14, r12
    r14 = v3371;

    // 0x1807c6e03: xor r14, r10
    r14 = t76;

    // 0x1807c6e06: imul r14, r10
    r14 = t77;

    // 0x1807c6e0a: mov rcx, r14
    rcx = v3757;

    // 0x1807c6e0d: shr rcx, 0x3c
    rcx = t78;

    // 0x1807c6e11: mov r15, r14
    r15 = v3757;

    // 0x1807c6e14: shr r15, 0x20
    r15 = t79;

    // 0x1807c6e18: shr r15, cl
    r15 = t80;

    // 0x1807c6e1b: xor r15, r14
    r15 = t81;

    // 0x1807c6e1e: imul r15, r10
    r15 = t82;

    // 0x1807c6e22: and bl, r8b
    rbx = t83;

    // 0x1807c6e25: xor r15, rsi
    r15 = t84;

    // 0x1807c6e38: sete r8b
    r8 = t85;

    // 0x1807c6e3c: mov r11, r8
    r11 = v3828;

    // 0x1807c6e3f: movzx r8d, bl
    r8 = t86;

    // 0x1807c6e4d: mov r14, r12
    r14 = v3371;

    // 0x1807c6e50: xor r14, r10
    r14 = t87;

    // 0x1807c6e53: imul r14, r10
    r14 = t88;

    // 0x1807c6e57: mov rcx, r14
    rcx = v3847;

    // 0x1807c6e5a: shr rcx, 0x3c
    rcx = t89;

    // 0x1807c6e5e: mov rbx, r14
    rbx = v3847;

    // 0x1807c6e61: shr rbx, 0x20
    rbx = t90;

    // 0x1807c6e65: shr rbx, cl
    rbx = t91;

    // 0x1807c6e68: and r11d, r8d
    r11 = t92;

    // 0x1807c6e6f: xor rbx, r14
    rbx = t93;

    // 0x1807c6e72: imul rbx, r10
    rbx = t94;

    // 0x1807c6e76: xor rbx, rsi
    rbx = t95;

    // 0x1807c6e7d: add rdi, r9
    rdi = t96;

    // 0x1807c6e80: mov rcx, rbx
    rcx = v3906;

    // 0x1807c6e83: sub rcx, rdi
    rcx = t97;

    // 0x1807c6e90: add r14, rcx
    r14 = t98;

    // 0x1807c6e93: imul r14, r11
    r14 = t99;

    // 0x1807c6ea4: seta sil
    rsi = t100;

    // 0x1807c6ea8: add r14, rdi
    r14 = t101;

    // 0x1807c6eb5: mov r11, qword ptr [rbp - 0x28]
    r11 = v3511;

    // 0x1807c6eb9: mov rdi, r11
    rdi = v3978;

    // 0x1807c6ebc: xor rdi, r9
    rdi = v3976;

    // 0x1807c6ec3: mov rcx, rdi
    rcx = v3989;

    // 0x1807c6eca: mov r8, rdi
    r8 = v3989;

    // 0x1807c6ee1: mov r15, r11
    r15 = v3978;

    // 0x1807c6ee4: xor r15, r10
    r15 = v4025;

    // 0x1807c6eeb: mov rcx, r15
    rcx = v4036;

    // 0x1807c6ef2: mov rdi, r15
    rdi = v4036;

    // 0x1807c6f14: mov r10, r11
    r10 = v3978;

    // 0x1807c6f17: xor r10, r9
    r10 = v4087;

    // 0x1807c6f1e: mov rcx, r10
    rcx = v4098;

    // 0x1807c6f25: mov r15, r10
    r15 = v4098;

    // 0x1807c6f63: sub r10, r14
    r10 = t102;

    // 0x1807c6f6e: imul r10, r9
    r10 = v4174;

    // 0x1807c6f72: mov rbx, r10
    rbx = v4195;

    // 0x1807c6f78: mov rcx, qword ptr [rbp - 8]
    rcx = v3250;

    // 0x1807c6f8e: mov r10, r11
    r10 = v3978;

    // 0x1807c6f91: xor r10, r9
    r10 = v4223;

    // 0x1807c6f98: mov rcx, r10
    rcx = v4234;

    // 0x1807c6f9f: mov r15, r10
    r15 = v4234;

    // 0x1807c6fa9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3265;

    // 0x1807c6fd9: mov r10, rcx
    r10 = v4317;

    // 0x1807c6fea: mov rdx, r11
    rdx = v3978;

    // 0x1807c6fed: xor rdx, rax
    rdx = v4337;

    // 0x1807c6ff4: mov rcx, rdx
    rcx = v4348;

    // 0x1807c6ffb: mov r8, rdx
    r8 = v4348;

    // 0x1807c700f: mov rax, r8
    rax = v4388;

    // 0x1807c7012: sub rax, r14
    rax = t103;

    // 0x1807c7015: sub rax, rbx
    rax = t104;

    // 0x1807c7026: add r15, rax
    r15 = t105;

    // 0x1807c7033: mov rsi, r12
    rsi = v3371;

    // 0x1807c7036: xor rsi, rax
    rsi = t106;

    // 0x1807c7039: imul rsi, rax
    rsi = t107;

    // 0x1807c703d: mov rcx, rsi
    rcx = v4445;

    // 0x1807c7040: shr rcx, 0x3c
    rcx = t108;

    // 0x1807c7044: mov rdx, rsi
    rdx = v4445;

    // 0x1807c7047: shr rdx, 0x20
    rdx = t109;

    // 0x1807c704b: shr rdx, cl
    rdx = t110;

    // 0x1807c704e: xor rdx, rsi
    rdx = t111;

    // 0x1807c705b: mov r9, r12
    r9 = v3371;

    // 0x1807c705e: xor r9, rdi
    r9 = t112;

    // 0x1807c7061: imul r9, rdi
    r9 = t113;

    // 0x1807c7065: mov rcx, r9
    rcx = v4492;

    // 0x1807c7068: shr rcx, 0x3c
    rcx = t114;

    // 0x1807c706c: mov rsi, r9
    rsi = v4492;

    // 0x1807c706f: shr rsi, 0x20
    rsi = t115;

    // 0x1807c7073: shr rsi, cl
    rsi = t116;

    // 0x1807c7076: imul rdx, rax
    rdx = t117;

    // 0x1807c707a: xor rsi, r9
    rsi = t118;

    // 0x1807c707d: imul rsi, rdi
    rsi = t119;

    // 0x1807c7081: xor rsi, rdx
    rsi = t120;

    // 0x1807c708e: mov rdi, r12
    rdi = v3371;

    // 0x1807c7091: xor rdi, rax
    rdi = t121;

    // 0x1807c7094: imul rdi, rax
    rdi = t122;

    // 0x1807c7098: mov rcx, rdi
    rcx = v4554;

    // 0x1807c709b: shr rcx, 0x3c
    rcx = t123;

    // 0x1807c709f: mov r9, rdi
    r9 = v4554;

    // 0x1807c70a2: shr r9, 0x20
    r9 = t124;

    // 0x1807c70a6: shr r9, cl
    r9 = t125;

    // 0x1807c70b3: xor rcx, rsi
    rcx = t126;

    // 0x1807c70b6: xor r9, rdi
    r9 = t127;

    // 0x1807c70b9: imul r9, rax
    r9 = t128;

    // 0x1807c70bd: xor r9, rdx
    r9 = t129;

    // 0x1807c70ca: xor rax, r9
    rax = t130;

    // 0x1807c70d4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2826;

    // 0x1807c70db: lea rsi, [rbx + r15]
    rsi = v4199;

    // 0x1807c70df: add rsi, r14
    rsi = t131;

    // 0x1807c70ec: sub r11, rsi
    r11 = t132;

    // 0x1807c70fb: or rax, rcx
    rax = t133;

    // 0x1807c70fe: sete al
    rax = t134;

    // 0x1807c7101: and al, dil
    rax = t135;

    // 0x1807c710e: mov r10, r12
    r10 = v3371;

    // 0x1807c7111: xor r10, r9
    r10 = t136;

    // 0x1807c7114: imul r10, r9
    r10 = t137;

    // 0x1807c7118: mov rcx, r10
    rcx = v4698;

    // 0x1807c711b: shr rcx, 0x3c
    rcx = t138;

    // 0x1807c711f: mov r13, r10
    r13 = v4698;

    // 0x1807c7122: shr r13, 0x20
    r13 = t139;

    // 0x1807c7126: shr r13, cl
    r13 = t140;

    // 0x1807c7129: xor r13, r10
    r13 = t141;

    // 0x1807c712c: imul r13, r9
    r13 = t142;

    // 0x1807c7130: xor r13, rdx
    r13 = t143;

    // 0x1807c7143: sete r10b
    r10 = t144;

    // 0x1807c7157: mov r13, r12
    r13 = v3371;

    // 0x1807c715a: xor r13, rdi
    r13 = t145;

    // 0x1807c715d: imul r13, rdi
    r13 = t146;

    // 0x1807c7161: mov rcx, r13
    rcx = v4784;

    // 0x1807c7164: shr rcx, 0x3c
    rcx = t147;

    // 0x1807c7168: mov rax, r13
    rax = v4784;

    // 0x1807c716b: shr rax, 0x20
    rax = t148;

    // 0x1807c716f: shr rax, cl
    rax = t149;

    // 0x1807c7172: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3498;

    // 0x1807c7176: mov rcx, rbx
    rcx = v4813;

    // 0x1807c7179: sub rcx, r12
    rcx = t150;

    // 0x1807c717c: mov r9, r10
    r9 = v4766;

    // 0x1807c717f: or r9, qword ptr [rbp - 8]
    r9 = v4654;

    // 0x1807c7187: add rcx, r12
    rcx = v3371;

    // 0x1807c718a: xor rax, r13
    rax = t151;

    // 0x1807c718d: imul rax, rdi
    rax = t152;

    // 0x1807c7191: xor rax, rdx
    rax = t153;

    // 0x1807c719e: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x1807c71a5: mov r13, qword ptr [rbp - 0x30]
    r13 = v3459;

    // 0x1807c71a9: mov rdx, r13
    rdx = v4875;

    // 0x1807c71af: add rdx, rax
    rdx = t154;

    // 0x1807c71b2: sub rax, r14
    rax = t155;

    // 0x1807c71b5: sub rax, qword ptr [rbp - 0x38]
    rax = t156;

    // 0x1807c71b9: sub rax, r15
    rax = v4903;

    // 0x1807c71bc: sub rax, r11
    rax = v4911;

    // 0x1807c71c9: add r14, rax
    r14 = t157;

    // 0x1807c71cc: add rsi, r13
    rsi = t158;

    // 0x1807c71cf: add rsi, r11
    rsi = v4937;

    // 0x1807c71d6: add rsi, r14
    rsi = v4945;

    // 0x1807c71e6: mov r13, qword ptr [rbp - 0x68]
    r13 = v3472;

    // 0x1807c71ea: sub rax, r13
    rax = t159;

    // 0x1807c71f7: add r14, rax
    r14 = t160;

    // 0x1807c7204: lea rax, [r11 + rsi]
    rax = t161;

    // 0x1807c7208: add rax, 0xb863
    rax = t162;

    // 0x1807c720e: mov r15, qword ptr [rbp - 0x70]
    r15 = v3369;

    // 0x1807c7219: add r14, r13
    r14 = v4974;

    // 0x1807c7220: mov rsi, r13
    rsi = v4974;

    // 0x1807c7223: sub rsi, rbx
    rsi = t163;

    // 0x1807c722a: add rsi, rbx
    rsi = v4813;

    // 0x1807c7238: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3511;

    // 0x1807c723c: sub rbx, rcx
    rbx = v4813;

    // 0x1807c7243: add rbx, rcx
    rbx = v5086;

    // 0x1807c724d: mov rcx, r13
    rcx = v4974;

    // 0x1807c7250: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3524;

    // 0x1807c7254: sub rcx, rsi
    rcx = v5119;

    // 0x1807c725b: add rcx, rsi
    rcx = v5121;

    // 0x1807c728c: add r9, qword ptr [rbp - 0x58]
    r9 = t164;

    // 0x1807c7290: mov r12, qword ptr [rbp - 0x50]
    r12 = v3877;

    // 0x1807c7294: imul r9, r12
    r9 = t165;

    // 0x1807c729f: sub rbx, r9
    rbx = t166;

    // 0x1807c72a2: mov r13, qword ptr [rbp - 0x40]
    r13 = v4182;

    // 0x1807c72a6: imul rbx, r13
    rbx = v5199;

    // 0x1807c72aa: sub r8, r9
    r8 = t167;

    // 0x1807c72ad: sub r8, rbx
    r8 = t168;

    // 0x1807c72ba: add r14, r8
    r14 = t169;

    // 0x1807c72bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4317;

    // 0x1807c72c5: or rsi, r13
    rsi = v5207;

    // 0x1807c72c8: imul rcx, rsi
    rcx = v5173;

    // 0x1807c72cc: sub rdx, rcx
    rdx = t170;

    // 0x1807c72d9: add r8, rdx
    r8 = t171;

    // 0x1807c72f0: add rdx, r8
    rdx = v5284;

    // 0x1807c72fa: mov r8, qword ptr [rbp - 0x80]
    r8 = v3485;

    // 0x1807c72fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3459;

    // 0x1807c7305: add rcx, r9
    rcx = t172;

    // 0x1807c7308: add rcx, rbx
    rcx = t173;

    // 0x1807c730b: mov rdx, rcx
    rdx = v5335;

    // 0x1807c7318: add rcx, rdx
    rcx = t174;

    // 0x1807c731b: add rcx, r14
    rcx = v5347;

    // 0x1807c7325: mov rdx, r12
    rdx = v5191;

    // 0x1807c7328: or rdx, qword ptr [rbp - 0x18]
    rdx = t175;

    // 0x1807c7336: imul rcx, rdx
    rcx = t176;

    // 0x1807c734b: imul rdi, rdx
    rdi = t177;

    // 0x1807c7359: add rdx, rdi
    rdx = t178;

    // 0x1807c735c: imul rdx, rsi
    rdx = v5405;

    // 0x1807c7360: sub rdi, rdx
    rdi = t179;

    // 0x1807c736d: add rsi, rdi
    rsi = t180;

    // 0x1807c7375: sub rdi, rsi
    rdi = v5417;

    // 0x1807c7378: add rdi, r11
    rdi = t181;

    // 0x1807c737f: add rcx, r8
    rcx = t182;

    // 0x1807c7382: add rcx, rdx
    rcx = t183;

    // 0x1807c7385: add rcx, rsi
    rcx = v5467;

    // 0x1807c7388: add rcx, rdi
    rcx = v5475;

    // 0x1807c7395: add rdx, rcx
    rdx = t184;

    // 0x1807c7398: add rdx, rax
    rdx = t185;

    // 0x1807c739b: mov r12, r15
    r12 = v5006;

    // 0x1807c73a5: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5296;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5355;

    // 0x18039059f: mov rsp, r12
    rsp = v5509;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;

    // 0x1803905d6: mov r12, rsp
    r12 = v6332;

    // 0x1809003c4: mov rax, qword ptr [r12]
    rax = v4998;

    // 0x1809003d2: add rcx, rax
    rcx = t197;

    // 0x1809003e3: add rdx, rax
    rdx = t198;

    // 0x1809003ee: add rcx, qword ptr [r12 + 0x50]
    rcx = t199;

    // 0x1809003fd: add rax, rcx
    rax = t200;

    // 0x1807c6a9a: mov rbp, rsp
    rbp = v6424;

    // 0x1807c6aac: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1807c6ab4: mov r9, qword ptr [r12 + 0x198]
    r9 = v6385;

    // 0x1807c6acf: seta dil
    rdi = t201;

    // 0x1807c6ae7: xor rcx, r9
    rcx = t202;

    // 0x1807c6aea: add rcx, rax
    rcx = t203;

    // 0x1807c6af7: add r13, rcx
    r13 = t204;

    // 0x1807c6b04: xor rcx, r9
    rcx = t205;

    // 0x1807c6b07: add rcx, rax
    rcx = t206;

    // 0x1807c6b14: add rsi, rcx
    rsi = t207;

    // 0x1807c6b21: xor rcx, r9
    rcx = t208;

    // 0x1807c6b2e: add rdx, rcx
    rdx = t209;

    // 0x1807c6b3f: xor rcx, r9
    rcx = t210;

    // 0x1807c6b42: add rcx, rax
    rcx = t211;

    // 0x1807c6b4f: add rdx, rcx
    rdx = t212;

    // 0x1807c6b5c: xor r10, r9
    r10 = t213;

    // 0x1807c6b5f: add r10, rax
    r10 = t214;

    // 0x1807c6b6c: mov rbx, r8
    rbx = v6448;

    // 0x1807c6b6f: xor rbx, r11
    rbx = t215;

    // 0x1807c6b72: imul rbx, r11
    rbx = t216;

    // 0x1807c6b76: mov rcx, rbx
    rcx = v6631;

    // 0x1807c6b79: shr rcx, 0x3c
    rcx = t217;

    // 0x1807c6b7d: mov r9, rbx
    r9 = v6631;

    // 0x1807c6b80: shr r9, 0x20
    r9 = t218;

    // 0x1807c6b84: shr r9, cl
    r9 = t219;

    // 0x1807c6b91: add rax, r10
    rax = t220;

    // 0x1807c6b94: xor r9, rbx
    r9 = t221;

    // 0x1807c6b97: imul r9, r11
    r9 = t222;

    // 0x1807c6ba5: mov r11, r8
    r11 = v6448;

    // 0x1807c6ba8: xor r11, r10
    r11 = t223;

    // 0x1807c6bab: imul r11, r10
    r11 = t224;

    // 0x1807c6baf: mov rcx, r11
    rcx = v6692;

    // 0x1807c6bb2: shr rcx, 0x3c
    rcx = t225;

    // 0x1807c6bb6: mov rbx, r11
    rbx = v6692;

    // 0x1807c6bb9: shr rbx, 0x20
    rbx = t226;

    // 0x1807c6bbd: shr rbx, cl
    rbx = t227;

    // 0x1807c6bc0: xor rbx, r11
    rbx = t228;

    // 0x1807c6bc3: imul rbx, r10
    rbx = t229;

    // 0x1807c6bc7: xor rbx, r9
    rbx = t230;

    // 0x1807c6bd4: add r10, rbx
    r10 = t231;

    // 0x1807c6be1: mov r14, r8
    r14 = v6448;

    // 0x1807c6be4: xor r14, rbx
    r14 = t232;

    // 0x1807c6be7: imul r14, rbx
    r14 = t233;

    // 0x1807c6beb: mov rcx, r14
    rcx = v6760;

    // 0x1807c6bee: shr rcx, 0x3c
    rcx = t234;

    // 0x1807c6bf2: mov r11, r14
    r11 = v6760;

    // 0x1807c6bf5: shr r11, 0x20
    r11 = t235;

    // 0x1807c6bf9: shr r11, cl
    r11 = t236;

    // 0x1807c6bfc: xor r11, r14
    r11 = t237;

    // 0x1807c6bff: imul r11, rbx
    r11 = t238;

    // 0x1807c6c03: xor r11, r9
    r11 = t239;

    // 0x1807c6c10: mov r14, r8
    r14 = v6448;

    // 0x1807c6c13: xor r14, rbx
    r14 = t240;

    // 0x1807c6c16: imul r14, rbx
    r14 = t241;

    // 0x1807c6c1a: mov rcx, r14
    rcx = v6818;

    // 0x1807c6c1d: shr rcx, 0x3c
    rcx = t242;

    // 0x1807c6c21: mov r15, r14
    r15 = v6818;

    // 0x1807c6c24: shr r15, 0x20
    r15 = t243;

    // 0x1807c6c28: shr r15, cl
    r15 = t244;

    // 0x1807c6c35: xor rcx, r11
    rcx = t245;

    // 0x1807c6c38: xor r15, r14
    r15 = t246;

    // 0x1807c6c3b: imul r15, rbx
    r15 = t247;

    // 0x1807c6c3f: xor r15, r9
    r15 = t248;

    // 0x1807c6c4c: xor r11, r15
    r11 = t249;

    // 0x1807c6c53: mov r15, r13
    r15 = v6511;

    // 0x1807c6c56: imul r15, rdi
    r15 = t250;

    // 0x1807c6c5a: imul rsi, rdi
    rsi = t251;

    // 0x1807c6c5e: imul rdx, rdi
    rdx = t252;

    // 0x1807c6c66: imul rax, rdi
    rax = t253;

    // 0x1807c6c70: or r11, rcx
    r11 = t254;

    // 0x1807c6c73: sete bl
    rbx = t255;

    // 0x1807c6c80: xor r8, r11
    r8 = t256;

    // 0x1807c6c83: imul r8, r11
    r8 = t257;

    // 0x1807c6c87: mov rcx, r8
    rcx = v6959;

    // 0x1807c6c8a: shr rcx, 0x3c
    rcx = t258;

    // 0x1807c6c8e: mov r14, r8
    r14 = v6959;

    // 0x1807c6c91: shr r14, 0x20
    r14 = t259;

    // 0x1807c6c95: shr r14, cl
    r14 = t260;

    // 0x1807c6c98: xor r14, r8
    r14 = t261;

    // 0x1807c6c9b: imul r14, r11
    r14 = t262;

    // 0x1807c6c9f: xor r14, r9
    r14 = t263;

    // 0x1807c6cb2: mov r14, r12
    r14 = v6341;

    // 0x1807c6cb5: mov r12, qword ptr [r12 + 0x80]
    r12 = v4838;

    // 0x1807c6cbd: sete r9b
    r9 = t264;

    // 0x1807c6cc1: and r9d, ebx
    r9 = t265;

    // 0x1807c6cc4: imul r9, r10
    r9 = t266;

    // 0x1807c6cd4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6450;

    // 0x1807c6cdb: seta bl
    rbx = t267;

    // 0x1807c6ce8: mov r11, r12
    r11 = v7025;

    // 0x1807c6ceb: xor r11, r10
    r11 = t268;

    // 0x1807c6cee: imul r11, r10
    r11 = t269;

    // 0x1807c6cf2: mov rcx, r11
    rcx = v7073;

    // 0x1807c6cf5: shr rcx, 0x3c
    rcx = t270;

    // 0x1807c6cf9: mov r8, r11
    r8 = v7073;

    // 0x1807c6cfc: shr r8, 0x20
    r8 = t271;

    // 0x1807c6d00: shr r8, cl
    r8 = t272;

    // 0x1807c6d07: mov rcx, qword ptr [r14]
    rcx = v6364;

    // 0x1807c6d0e: mov rcx, qword ptr [r14 + 0x38]
    rcx = v5023;

    // 0x1807c6d1e: mov rcx, qword ptr [r14 + 0x78]
    rcx = v5056;

    // 0x1807c6d43: mov rdx, qword ptr [r15 + rcx]
    rdx = v2826;

    // 0x1807c6d47: mov rax, qword ptr [rbp - 0x18]
    rax = v6557;

    // 0x1807c6d4f: mov rax, rcx
    rax = v7191;

    // 0x1807c6d52: xor r8, r11
    r8 = t273;

    // 0x1807c6d55: imul r8, r10
    r8 = t274;

    // 0x1807c6d63: mov r10, r12
    r10 = v7025;

    // 0x1807c6d66: xor r10, rdi
    r10 = t275;

    // 0x1807c6d69: imul r10, rdi
    r10 = t276;

    // 0x1807c6d6d: mov rcx, r10
    rcx = v7232;

    // 0x1807c6d70: shr rcx, 0x3c
    rcx = t277;

    // 0x1807c6d74: mov rsi, r10
    rsi = v7232;

    // 0x1807c6d77: shr rsi, 0x20
    rsi = t278;

    // 0x1807c6d7b: shr rsi, cl
    rsi = t279;

    // 0x1807c6d7e: xor rsi, r10
    rsi = t280;

    // 0x1807c6d81: imul rsi, rdi
    rsi = t281;

    // 0x1807c6d85: xor r8, rsi
    r8 = t282;

    // 0x1807c6d92: mov r10, r12
    r10 = v7025;

    // 0x1807c6d95: xor r10, rdi
    r10 = t283;

    // 0x1807c6d98: imul r10, rdi
    r10 = t284;

    // 0x1807c6d9c: mov rcx, r10
    rcx = v7290;

    // 0x1807c6d9f: shr rcx, 0x3c
    rcx = t285;

    // 0x1807c6da3: mov r11, r10
    r11 = v7290;

    // 0x1807c6da6: shr r11, 0x20
    r11 = t286;

    // 0x1807c6daa: shr r11, cl
    r11 = t287;

    // 0x1807c6db7: xor rcx, r8
    rcx = t288;

    // 0x1807c6dba: xor r11, r10
    r11 = t289;

    // 0x1807c6dbd: imul r11, rdi
    r11 = t290;

    // 0x1807c6dc1: xor r11, rsi
    r11 = t291;

    // 0x1807c6dce: xor r8, r11
    r8 = t292;

    // 0x1807c6dd1: mov edi, r13d
    rdi = t293;

    // 0x1807c6dd4: and edi, ebx
    rdi = t294;

    // 0x1807c6dd6: movzx r10d, dil
    r10 = t295;

    // 0x1807c6de8: sub rdi, r9
    rdi = t296;

    // 0x1807c6deb: imul rdi, r10
    rdi = t297;

    // 0x1807c6def: or r8, rcx
    r8 = t298;

    // 0x1807c6df2: sete r8b
    r8 = t299;

    // 0x1807c6e00: mov r14, r12
    r14 = v7025;

    // 0x1807c6e03: xor r14, r10
    r14 = t300;

    // 0x1807c6e06: imul r14, r10
    r14 = t301;

    // 0x1807c6e0a: mov rcx, r14
    rcx = v7415;

    // 0x1807c6e0d: shr rcx, 0x3c
    rcx = t302;

    // 0x1807c6e11: mov r15, r14
    r15 = v7415;

    // 0x1807c6e14: shr r15, 0x20
    r15 = t303;

    // 0x1807c6e18: shr r15, cl
    r15 = t304;

    // 0x1807c6e1b: xor r15, r14
    r15 = t305;

    // 0x1807c6e1e: imul r15, r10
    r15 = t306;

    // 0x1807c6e22: and bl, r8b
    rbx = t307;

    // 0x1807c6e25: xor r15, rsi
    r15 = t308;

    // 0x1807c6e38: sete r8b
    r8 = t309;

    // 0x1807c6e3c: mov r11, r8
    r11 = v7486;

    // 0x1807c6e3f: movzx r8d, bl
    r8 = t310;

    // 0x1807c6e4d: mov r14, r12
    r14 = v7025;

    // 0x1807c6e50: xor r14, r10
    r14 = t311;

    // 0x1807c6e53: imul r14, r10
    r14 = t312;

    // 0x1807c6e57: mov rcx, r14
    rcx = v7505;

    // 0x1807c6e5a: shr rcx, 0x3c
    rcx = t313;

    // 0x1807c6e5e: mov rbx, r14
    rbx = v7505;

    // 0x1807c6e61: shr rbx, 0x20
    rbx = t314;

    // 0x1807c6e65: shr rbx, cl
    rbx = t315;

    // 0x1807c6e68: and r11d, r8d
    r11 = t316;

    // 0x1807c6e6f: xor rbx, r14
    rbx = t317;

    // 0x1807c6e72: imul rbx, r10
    rbx = t318;

    // 0x1807c6e76: xor rbx, rsi
    rbx = t319;

    // 0x1807c6e7d: add rdi, r9
    rdi = t320;

    // 0x1807c6e80: mov rcx, rbx
    rcx = v7564;

    // 0x1807c6e83: sub rcx, rdi
    rcx = t321;

    // 0x1807c6e90: add r14, rcx
    r14 = t322;

    // 0x1807c6e93: imul r14, r11
    r14 = t323;

    // 0x1807c6ea4: seta sil
    rsi = t324;

    // 0x1807c6ea8: add r14, rdi
    r14 = t325;

    // 0x1807c6eb5: mov r11, qword ptr [rbp - 0x28]
    r11 = v7165;

    // 0x1807c6eb9: mov rdi, r11
    rdi = v7636;

    // 0x1807c6ebc: xor rdi, r9
    rdi = v7634;

    // 0x1807c6ec3: mov rcx, rdi
    rcx = v7647;

    // 0x1807c6eca: mov r8, rdi
    r8 = v7647;

    // 0x1807c6ee1: mov r15, r11
    r15 = v7636;

    // 0x1807c6ee4: xor r15, r10
    r15 = v7683;

    // 0x1807c6eeb: mov rcx, r15
    rcx = v7694;

    // 0x1807c6ef2: mov rdi, r15
    rdi = v7694;

    // 0x1807c6f14: mov r10, r11
    r10 = v7636;

    // 0x1807c6f17: xor r10, r9
    r10 = v7745;

    // 0x1807c6f1e: mov rcx, r10
    rcx = v7756;

    // 0x1807c6f25: mov r15, r10
    r15 = v7756;

    // 0x1807c6f53: mov r9d, r13d
    r9 = t326;

    // 0x1807c6f56: and r9b, sil
    r9 = t327;

    // 0x1807c6f63: sub r10, r14
    r10 = t328;

    // 0x1807c6f66: movzx r9d, r9b
    r9 = t329;

    // 0x1807c6f6e: imul r10, r9
    r10 = t330;

    // 0x1807c6f72: mov rbx, r10
    rbx = v7856;

    // 0x1807c6f78: mov rcx, qword ptr [rbp - 8]
    rcx = v6904;

    // 0x1807c6f8e: mov r10, r11
    r10 = v7636;

    // 0x1807c6f91: xor r10, r9
    r10 = v7884;

    // 0x1807c6f98: mov rcx, r10
    rcx = v7895;

    // 0x1807c6f9f: mov r15, r10
    r15 = v7895;

    // 0x1807c6fa9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6919;

    // 0x1807c6fd9: mov r10, rcx
    r10 = v7978;

    // 0x1807c6fea: mov rdx, r11
    rdx = v7636;

    // 0x1807c6fed: xor rdx, rax
    rdx = v7998;

    // 0x1807c6ff4: mov rcx, rdx
    rcx = v8009;

    // 0x1807c6ffb: mov r8, rdx
    r8 = v8009;

    // 0x1807c700f: mov rax, r8
    rax = v8049;

    // 0x1807c7012: sub rax, r14
    rax = t331;

    // 0x1807c7015: sub rax, rbx
    rax = t332;

    // 0x1807c7026: add r15, rax
    r15 = t333;

    // 0x1807c7033: mov rsi, r12
    rsi = v7025;

    // 0x1807c7036: xor rsi, rax
    rsi = t334;

    // 0x1807c7039: imul rsi, rax
    rsi = t335;

    // 0x1807c703d: mov rcx, rsi
    rcx = v8106;

    // 0x1807c7040: shr rcx, 0x3c
    rcx = t336;

    // 0x1807c7044: mov rdx, rsi
    rdx = v8106;

    // 0x1807c7047: shr rdx, 0x20
    rdx = t337;

    // 0x1807c704b: shr rdx, cl
    rdx = t338;

    // 0x1807c704e: xor rdx, rsi
    rdx = t339;

    // 0x1807c705b: mov r9, r12
    r9 = v7025;

    // 0x1807c705e: xor r9, rdi
    r9 = t340;

    // 0x1807c7061: imul r9, rdi
    r9 = t341;

    // 0x1807c7065: mov rcx, r9
    rcx = v8153;

    // 0x1807c7068: shr rcx, 0x3c
    rcx = t342;

    // 0x1807c706c: mov rsi, r9
    rsi = v8153;

    // 0x1807c706f: shr rsi, 0x20
    rsi = t343;

    // 0x1807c7073: shr rsi, cl
    rsi = t344;

    // 0x1807c7076: imul rdx, rax
    rdx = t345;

    // 0x1807c707a: xor rsi, r9
    rsi = t346;

    // 0x1807c707d: imul rsi, rdi
    rsi = t347;

    // 0x1807c7081: xor rsi, rdx
    rsi = t348;

    // 0x1807c708e: mov rdi, r12
    rdi = v7025;

    // 0x1807c7091: xor rdi, rax
    rdi = t349;

    // 0x1807c7094: imul rdi, rax
    rdi = t350;

    // 0x1807c7098: mov rcx, rdi
    rcx = v8215;

    // 0x1807c709b: shr rcx, 0x3c
    rcx = t351;

    // 0x1807c709f: mov r9, rdi
    r9 = v8215;

    // 0x1807c70a2: shr r9, 0x20
    r9 = t352;

    // 0x1807c70a6: shr r9, cl
    r9 = t353;

    // 0x1807c70b3: xor rcx, rsi
    rcx = t354;

    // 0x1807c70b6: xor r9, rdi
    r9 = t355;

    // 0x1807c70b9: imul r9, rax
    r9 = t356;

    // 0x1807c70bd: xor r9, rdx
    r9 = t357;

    // 0x1807c70ca: xor rax, r9
    rax = t358;

    // 0x1807c70d1: mov r9d, r13d
    r9 = t359;

    // 0x1807c70d4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6480;

    // 0x1807c70d8: and r9b, dil
    r9 = t360;

    // 0x1807c70db: lea rsi, [rbx + r15]
    rsi = v7860;

    // 0x1807c70df: add rsi, r14
    rsi = t361;

    // 0x1807c70ec: sub r11, rsi
    r11 = t362;

    // 0x1807c70ef: movzx r9d, r9b
    r9 = t363;

    // 0x1807c70f7: imul r11, r9
    r11 = t364;

    // 0x1807c70fb: or rax, rcx
    rax = t365;

    // 0x1807c70fe: sete al
    rax = t366;

    // 0x1807c7101: and al, dil
    rax = t367;

    // 0x1807c710e: mov r10, r12
    r10 = v7025;

    // 0x1807c7111: xor r10, r9
    r10 = t368;

    // 0x1807c7114: imul r10, r9
    r10 = t369;

    // 0x1807c7118: mov rcx, r10
    rcx = v8362;

    // 0x1807c711b: shr rcx, 0x3c
    rcx = t370;

    // 0x1807c711f: mov r13, r10
    r13 = v8362;

    // 0x1807c7122: shr r13, 0x20
    r13 = t371;

    // 0x1807c7126: shr r13, cl
    r13 = t372;

    // 0x1807c7129: xor r13, r10
    r13 = t373;

    // 0x1807c712c: imul r13, r9
    r13 = t374;

    // 0x1807c7130: xor r13, rdx
    r13 = t375;

    // 0x1807c7143: sete r10b
    r10 = t376;

    // 0x1807c7147: movzx eax, al
    rax = t377;

    // 0x1807c714a: and r10d, eax
    r10 = t378;

    // 0x1807c7157: mov r13, r12
    r13 = v7025;

    // 0x1807c715a: xor r13, rdi
    r13 = t379;

    // 0x1807c715d: imul r13, rdi
    r13 = t380;

    // 0x1807c7161: mov rcx, r13
    rcx = v8451;

    // 0x1807c7164: shr rcx, 0x3c
    rcx = t381;

    // 0x1807c7168: mov rax, r13
    rax = v8451;

    // 0x1807c716b: shr rax, 0x20
    rax = t382;

    // 0x1807c716f: shr rax, cl
    rax = t383;

    // 0x1807c7172: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7152;

    // 0x1807c7176: mov rcx, rbx
    rcx = v8480;

    // 0x1807c7179: sub rcx, r12
    rcx = t384;

    // 0x1807c717c: mov r9, r10
    r9 = v8433;

    // 0x1807c717f: or r9, qword ptr [rbp - 8]
    r9 = t385;

    // 0x1807c7183: imul rcx, r9
    rcx = t386;

    // 0x1807c7187: add rcx, r12
    rcx = t387;

    // 0x1807c718a: xor rax, r13
    rax = t388;

    // 0x1807c718d: imul rax, rdi
    rax = t389;

    // 0x1807c7191: xor rax, rdx
    rax = t390;

    // 0x1807c719e: mov r12, qword ptr [rbp - 0x20]
    r12 = v6450;

    // 0x1807c71a2: xor rdi, r12
    rdi = t391;

    // 0x1807c71a5: mov r13, qword ptr [rbp - 0x30]
    r13 = v7113;

    // 0x1807c71a9: mov rdx, r13
    rdx = v8542;

    // 0x1807c71ac: sub rdx, rdi
    rdx = t392;

    // 0x1807c71af: add rdx, rax
    rdx = t393;

    // 0x1807c71b2: sub rax, r14
    rax = t394;

    // 0x1807c71b5: sub rax, qword ptr [rbp - 0x38]
    rax = t395;

    // 0x1807c71b9: sub rax, r15
    rax = v8570;

    // 0x1807c71bc: sub rax, r11
    rax = t396;

    // 0x1807c71c9: add r14, rax
    r14 = t397;

    // 0x1807c71cc: add rsi, r13
    rsi = t398;

    // 0x1807c71cf: add rsi, r11
    rsi = t399;

    // 0x1807c71d2: imul r14, r10
    r14 = t400;

    // 0x1807c71d6: add rsi, r14
    rsi = t401;

    // 0x1807c71e3: xor rax, r12
    rax = t402;

    // 0x1807c71e6: mov r13, qword ptr [rbp - 0x68]
    r13 = v7126;

    // 0x1807c71ea: sub rax, r13
    rax = t403;

    // 0x1807c71f7: add r14, rax
    r14 = t404;

    // 0x1807c7204: lea rax, [r11 + rsi]
    rax = t405;

    // 0x1807c7208: add rax, 0xb863
    rax = t406;

    // 0x1807c720e: mov r15, qword ptr [rbp - 0x70]
    r15 = v7023;

    // 0x1807c7215: imul r14, r9
    r14 = t407;

    // 0x1807c7219: add r14, r13
    r14 = t408;

    // 0x1807c7220: mov rsi, r13
    rsi = v8641;

    // 0x1807c7223: sub rsi, rbx
    rsi = t409;

    // 0x1807c7226: imul rsi, r9
    rsi = t410;

    // 0x1807c722a: add rsi, rbx
    rsi = t411;

    // 0x1807c7238: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7165;

    // 0x1807c723c: sub rbx, rcx
    rbx = v8480;

    // 0x1807c723f: imul rbx, r9
    rbx = t412;

    // 0x1807c7243: add rbx, rcx
    rbx = v8763;

    // 0x1807c724d: mov rcx, r13
    rcx = v8641;

    // 0x1807c7250: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7178;

    // 0x1807c7254: sub rcx, rsi
    rcx = v8786;

    // 0x1807c7257: imul rcx, r9
    rcx = t413;

    // 0x1807c725b: add rcx, rsi
    rcx = v8798;

    // 0x1807c726f: xor rsi, r12
    rsi = t414;

    // 0x1807c7272: sub rsi, rdi
    rsi = t415;

    // 0x1807c727f: add rcx, rsi
    rcx = t416;

    // 0x1807c728c: add r9, qword ptr [rbp - 0x58]
    r9 = t417;

    // 0x1807c7290: mov r12, qword ptr [rbp - 0x50]
    r12 = v7535;

    // 0x1807c7294: imul r9, r12
    r9 = t418;

    // 0x1807c729f: sub rbx, r9
    rbx = t419;

    // 0x1807c72a2: mov r13, qword ptr [rbp - 0x40]
    r13 = v7843;

    // 0x1807c72a6: imul rbx, r13
    rbx = t420;

    // 0x1807c72aa: sub r8, r9
    r8 = t421;

    // 0x1807c72ad: sub r8, rbx
    r8 = t422;

    // 0x1807c72ba: add r14, r8
    r14 = t423;

    // 0x1807c72bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7978;

    // 0x1807c72c5: or rsi, r13
    rsi = v8874;

    // 0x1807c72c8: imul rcx, rsi
    rcx = t424;

    // 0x1807c72cc: sub rdx, rcx
    rdx = t425;

    // 0x1807c72d9: add r8, rdx
    r8 = t426;

    // 0x1807c72dc: add rcx, rdi
    rcx = t427;

    // 0x1807c72e9: add rdx, rcx
    rdx = t428;

    // 0x1807c72ec: imul r8, r10
    r8 = t429;

    // 0x1807c72f0: add rdx, r8
    rdx = t430;

    // 0x1807c72fa: mov r8, qword ptr [rbp - 0x80]
    r8 = v7139;

    // 0x1807c72fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7113;

    // 0x1807c7302: add rcx, r8
    rcx = t431;

    // 0x1807c7305: add rcx, r9
    rcx = t432;

    // 0x1807c7308: add rcx, rbx
    rcx = t433;

    // 0x1807c730b: mov rdx, rcx
    rdx = v9002;

    // 0x1807c7318: add rcx, rdx
    rcx = t434;

    // 0x1807c731b: add rcx, r14
    rcx = v9014;

    // 0x1807c7325: mov rdx, r12
    rdx = v8858;

    // 0x1807c7328: or rdx, qword ptr [rbp - 0x18]
    rdx = t435;

    // 0x1807c7336: imul rcx, rdx
    rcx = t436;

    // 0x1807c734b: imul rdi, rdx
    rdi = t437;

    // 0x1807c7359: add rdx, rdi
    rdx = t438;

    // 0x1807c735c: imul rdx, rsi
    rdx = t439;

    // 0x1807c7360: sub rdi, rdx
    rdi = t440;

    // 0x1807c736d: add rsi, rdi
    rsi = t441;

    // 0x1807c7370: imul rsi, qword ptr [rbp - 8]
    rsi = t442;

    // 0x1807c7375: sub rdi, rsi
    rdi = t443;

    // 0x1807c7378: add rdi, r11
    rdi = t444;

    // 0x1807c737b: imul rdi, r10
    rdi = t445;

    // 0x1807c737f: add rcx, r8
    rcx = t446;

    // 0x1807c7382: add rcx, rdx
    rcx = t447;

    // 0x1807c7385: add rcx, rsi
    rcx = t448;

    // 0x1807c7388: add rcx, rdi
    rcx = t449;

    // 0x1807c7395: add rdx, rcx
    rdx = t450;

    // 0x1807c7398: add rdx, rax
    rdx = t451;

    // 0x1807c739b: mov r12, r15
    r12 = v8673;

    // 0x1807c73a5: pop rbp
    rbp = v5519;

    // 0x1803b58d2: mov rsp, r12
    rsp = v9176;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8690;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8723;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8505;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8767;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8802;

    // 0x1803b58e2: ret
    rsp = 0x7fff001ff050;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t487;
    *(uint8_t*)0x7fff001feee6 = t488;
    *(uint8_t*)0x7fff001feee5 = t489;
    *(uint8_t*)0x7fff001feee4 = t490;
    *(uint8_t*)0x7fff001feee3 = t491;
    *(uint8_t*)0x7fff001feee2 = t492;
    *(uint8_t*)0x7fff001feee1 = t493;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t494;
    *(uint8_t*)0x7fff001feefe = t495;
    *(uint8_t*)0x7fff001feefd = t496;
    *(uint8_t*)0x7fff001feefc = t497;
    *(uint8_t*)0x7fff001feefb = t498;
    *(uint8_t*)0x7fff001feefa = t499;
    *(uint8_t*)0x7fff001feef9 = t500;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e1340: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005412a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005413b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807c6a99: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807c6abc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x1807c6acc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf990bc5252f8c380;

    // 0x1807c6b31: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x1807c6c4f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x1807c6c62: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3250;

    // 0x1807c6c6a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x1807c6caf: cmp r14, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x1807c6cc1: and r9d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1807c6cd8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2e33cc2f5b5241f6;

    // 0x1807c6d03: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3369;

    // 0x1807c6d0a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3459;

    // 0x1807c6d12: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t538;
    *(uint8_t*)0x7fff001fedce = t539;
    *(uint8_t*)0x7fff001fedcd = t540;
    *(uint8_t*)0x7fff001fedcc = t541;
    *(uint8_t*)0x7fff001fedcb = t542;
    *(uint8_t*)0x7fff001fedca = t543;
    *(uint8_t*)0x7fff001fedc9 = t544;
    *(uint64_t*)0x7fff001fedc8 = v3472;

    // 0x1807c6d1a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3485;

    // 0x1807c6d22: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t545;
    *(uint8_t*)0x7fff001fedd6 = t546;
    *(uint8_t*)0x7fff001fedd5 = t547;
    *(uint8_t*)0x7fff001fedd4 = t548;
    *(uint8_t*)0x7fff001fedd3 = t549;
    *(uint8_t*)0x7fff001fedd2 = t550;
    *(uint8_t*)0x7fff001fedd1 = t551;
    *(uint64_t*)0x7fff001fedd0 = v3498;

    // 0x1807c6d2d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3511;

    // 0x1807c6d38: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3524;

    // 0x1807c6d4b: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001feda8 = v3541;

    // 0x1807c6dda: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3710;

    // 0x1807c6e35: cmp r15, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x1807c6e3f: movzx r8d, bl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x1807c6e68: and r11d, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x1807c6e6b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v3877;

    // 0x1807c6e79: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t563;
    *(uint8_t*)0x7fff001fedde = t564;
    *(uint8_t*)0x7fff001feddd = t565;
    *(uint8_t*)0x7fff001feddc = t566;
    *(uint8_t*)0x7fff001feddb = t567;
    *(uint8_t*)0x7fff001fedda = t568;
    *(uint8_t*)0x7fff001fedd9 = t569;
    *(uint64_t*)0x7fff001fedd8 = v3906;

    // 0x1807c6ea1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x14e966a6d1ae2624;

    // 0x1807c6f6a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4182;

    // 0x1807c6f7c: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v3371;

    // 0x1807c6fad: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3539;

    // 0x1807c6fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda9a96f6fe33224c;

    // 0x1807c6fdc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4317;

    // 0x1807c7018: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t577;
    *(uint8_t*)0x7fff001fedfe = t578;
    *(uint8_t*)0x7fff001fedfd = t579;
    *(uint8_t*)0x7fff001fedfc = t580;
    *(uint8_t*)0x7fff001fedfb = t581;
    *(uint8_t*)0x7fff001fedfa = t582;
    *(uint8_t*)0x7fff001fedf9 = t583;
    *(uint64_t*)0x7fff001fedf8 = v4199;

    // 0x1807c70f3: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4654;

    // 0x1807c7140: cmp r13, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x1807c7212: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v4998;

    // 0x1807c721c: mov qword ptr [r15 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t592;
    *(uint8_t*)0x7fff001fee7e = t593;
    *(uint8_t*)0x7fff001fee7d = t594;
    *(uint8_t*)0x7fff001fee7c = t595;
    *(uint8_t*)0x7fff001fee7b = t596;
    *(uint8_t*)0x7fff001fee7a = t597;
    *(uint8_t*)0x7fff001fee79 = t598;
    *(uint64_t*)0x7fff001fee78 = v5023;

    // 0x1807c722d: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t599;
    *(uint8_t*)0x7fff001feebe = t600;
    *(uint8_t*)0x7fff001feebd = t601;
    *(uint8_t*)0x7fff001feebc = t602;
    *(uint8_t*)0x7fff001feebb = t603;
    *(uint8_t*)0x7fff001feeba = t604;
    *(uint8_t*)0x7fff001feeb9 = t605;
    *(uint64_t*)0x7fff001feeb8 = v5056;

    // 0x1807c7231: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t606;
    *(uint8_t*)0x7fff001feec6 = t607;
    *(uint8_t*)0x7fff001feec5 = t608;
    *(uint8_t*)0x7fff001feec4 = t609;
    *(uint8_t*)0x7fff001feec3 = t610;
    *(uint8_t*)0x7fff001feec2 = t611;
    *(uint8_t*)0x7fff001feec1 = t612;
    *(uint64_t*)0x7fff001feec0 = v4838;

    // 0x1807c7246: mov qword ptr [r15 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v5100;

    // 0x1807c725e: mov qword ptr [r15 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v5135;

    // 0x1807c72f3: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5296;

    // 0x1807c731e: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v5355;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5523;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t620;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2633;
    *(uint8_t*)0x7fff001ff006 = v2634;
    *(uint8_t*)0x7fff001ff005 = v2635;
    *(uint8_t*)0x7fff001ff004 = v2636;
    *(uint8_t*)0x7fff001ff003 = v2637;
    *(uint8_t*)0x7fff001ff002 = v2638;
    *(uint8_t*)0x7fff001ff001 = v2639;
    *(uint8_t*)0x7fff001ff000 = v2640;
    *(uint8_t*)0x7fff001fefff = v5109;
    *(uint8_t*)0x7fff001feffe = v5110;
    *(uint8_t*)0x7fff001feffd = v5111;
    *(uint8_t*)0x7fff001feffc = v5112;
    *(uint8_t*)0x7fff001feffb = v5113;
    *(uint8_t*)0x7fff001feffa = v5114;
    *(uint8_t*)0x7fff001feff9 = v5115;
    *(uint128_t*)0x7fff001feff8 = v5609;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t621;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2554;
    *(uint8_t*)0x7fff001fefc6 = v2555;
    *(uint8_t*)0x7fff001fefc5 = v2556;
    *(uint8_t*)0x7fff001fefc4 = v2557;
    *(uint8_t*)0x7fff001fefc3 = v2558;
    *(uint8_t*)0x7fff001fefc2 = v2559;
    *(uint8_t*)0x7fff001fefc1 = v2560;
    *(uint8_t*)0x7fff001fefbf = v2535;
    *(uint8_t*)0x7fff001fefbe = v2536;
    *(uint8_t*)0x7fff001fefbd = v2537;
    *(uint8_t*)0x7fff001fefbc = v2538;
    *(uint8_t*)0x7fff001fefbb = v2539;
    *(uint8_t*)0x7fff001fefba = v2540;
    *(uint8_t*)0x7fff001fefb9 = v2541;
    *(uint128_t*)0x7fff001fefb8 = v5730;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2543;
    *(uint8_t*)0x7fff001fefb6 = v2544;
    *(uint8_t*)0x7fff001fefb5 = v2545;
    *(uint8_t*)0x7fff001fefb4 = v2546;
    *(uint8_t*)0x7fff001fefb3 = v2547;
    *(uint8_t*)0x7fff001fefb2 = v2548;
    *(uint8_t*)0x7fff001fefb1 = v2549;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v5761;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2475;
    *(uint8_t*)0x7fff001fef86 = v2476;
    *(uint8_t*)0x7fff001fef85 = v2477;
    *(uint8_t*)0x7fff001fef84 = v2478;
    *(uint8_t*)0x7fff001fef83 = v2479;
    *(uint8_t*)0x7fff001fef82 = v2480;
    *(uint8_t*)0x7fff001fef81 = v2481;
    *(uint8_t*)0x7fff001fef7f = v2464;
    *(uint8_t*)0x7fff001fef7e = v2465;
    *(uint8_t*)0x7fff001fef7d = v2466;
    *(uint8_t*)0x7fff001fef7c = v2467;
    *(uint8_t*)0x7fff001fef7b = v2468;
    *(uint8_t*)0x7fff001fef7a = v2469;
    *(uint8_t*)0x7fff001fef79 = v2470;
    *(uint128_t*)0x7fff001fef78 = v5852;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2415;
    *(uint8_t*)0x7fff001fef56 = v2416;
    *(uint8_t*)0x7fff001fef55 = v2417;
    *(uint8_t*)0x7fff001fef54 = v2418;
    *(uint8_t*)0x7fff001fef53 = v2419;
    *(uint8_t*)0x7fff001fef52 = v2420;
    *(uint8_t*)0x7fff001fef51 = v2421;
    *(uint8_t*)0x7fff001fef4f = v2401;
    *(uint8_t*)0x7fff001fef4e = v2402;
    *(uint8_t*)0x7fff001fef4d = v2403;
    *(uint8_t*)0x7fff001fef4c = v2404;
    *(uint8_t*)0x7fff001fef4b = v2405;
    *(uint8_t*)0x7fff001fef4a = v2406;
    *(uint8_t*)0x7fff001fef49 = v2407;
    *(uint128_t*)0x7fff001fef48 = v5943;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t625;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2376;
    *(uint8_t*)0x7fff001fef46 = v2377;
    *(uint8_t*)0x7fff001fef45 = v2378;
    *(uint8_t*)0x7fff001fef44 = v2379;
    *(uint8_t*)0x7fff001fef43 = v2380;
    *(uint8_t*)0x7fff001fef42 = v2381;
    *(uint8_t*)0x7fff001fef41 = v2382;
    *(uint8_t*)0x7fff001fef3f = v2357;
    *(uint8_t*)0x7fff001fef3e = v2358;
    *(uint8_t*)0x7fff001fef3d = v2359;
    *(uint8_t*)0x7fff001fef3c = v2360;
    *(uint8_t*)0x7fff001fef3b = v2361;
    *(uint8_t*)0x7fff001fef3a = v2362;
    *(uint8_t*)0x7fff001fef39 = v2363;
    *(uint128_t*)0x7fff001fef38 = v5974;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t626;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2365;
    *(uint8_t*)0x7fff001fef36 = v2366;
    *(uint8_t*)0x7fff001fef35 = v2367;
    *(uint8_t*)0x7fff001fef34 = v2368;
    *(uint8_t*)0x7fff001fef33 = v2369;
    *(uint8_t*)0x7fff001fef32 = v2370;
    *(uint8_t*)0x7fff001fef31 = v2371;
    *(uint8_t*)0x7fff001fef2f = v2346;
    *(uint8_t*)0x7fff001fef2e = v2347;
    *(uint8_t*)0x7fff001fef2d = v2348;
    *(uint8_t*)0x7fff001fef2c = v2349;
    *(uint8_t*)0x7fff001fef2b = v2350;
    *(uint8_t*)0x7fff001fef2a = v2351;
    *(uint8_t*)0x7fff001fef29 = v2352;
    *(uint128_t*)0x7fff001fef28 = v6005;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t627;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2316;
    *(uint8_t*)0x7fff001fef16 = v2317;
    *(uint8_t*)0x7fff001fef15 = v2318;
    *(uint8_t*)0x7fff001fef14 = v2319;
    *(uint8_t*)0x7fff001fef13 = v2320;
    *(uint8_t*)0x7fff001fef12 = v2321;
    *(uint8_t*)0x7fff001fef11 = v2322;
    *(uint8_t*)0x7fff001fef0f = v5076;
    *(uint8_t*)0x7fff001fef0e = v5077;
    *(uint8_t*)0x7fff001fef0d = v5078;
    *(uint8_t*)0x7fff001fef0c = v5079;
    *(uint8_t*)0x7fff001fef0b = v5080;
    *(uint8_t*)0x7fff001fef0a = v5081;
    *(uint8_t*)0x7fff001fef09 = v5082;
    *(uint128_t*)0x7fff001fef08 = v6066;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v5065;
    *(uint8_t*)0x7fff001fef06 = v5066;
    *(uint8_t*)0x7fff001fef05 = v5067;
    *(uint8_t*)0x7fff001fef04 = v5068;
    *(uint8_t*)0x7fff001fef03 = v5069;
    *(uint8_t*)0x7fff001fef02 = v5070;
    *(uint8_t*)0x7fff001fef01 = v5071;
    *(uint8_t*)0x7fff001feeff = v2275;
    *(uint8_t*)0x7fff001feefe = v2276;
    *(uint8_t*)0x7fff001feefd = v2277;
    *(uint8_t*)0x7fff001feefc = v2278;
    *(uint8_t*)0x7fff001feefb = v2279;
    *(uint8_t*)0x7fff001feefa = v2280;
    *(uint8_t*)0x7fff001feef9 = v2281;
    *(uint128_t*)0x7fff001feef8 = v6097;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint128_t*)0x7fff001feed8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t629;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v5032;
    *(uint8_t*)0x7fff001feec6 = v5033;
    *(uint8_t*)0x7fff001feec5 = v5034;
    *(uint8_t*)0x7fff001feec4 = v5035;
    *(uint8_t*)0x7fff001feec3 = v5036;
    *(uint8_t*)0x7fff001feec2 = v5037;
    *(uint8_t*)0x7fff001feec1 = v5038;
    *(uint8_t*)0x7fff001feebf = v2146;
    *(uint8_t*)0x7fff001feebe = v2147;
    *(uint8_t*)0x7fff001feebd = v2148;
    *(uint8_t*)0x7fff001feebc = v2149;
    *(uint8_t*)0x7fff001feebb = v2150;
    *(uint8_t*)0x7fff001feeba = v2151;
    *(uint8_t*)0x7fff001feeb9 = v2152;
    *(uint128_t*)0x7fff001feeb8 = v6218;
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
    *(uint128_t*)0x7fff001fee98 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v5009;
    *(uint8_t*)0x7fff001fee8e = v5010;
    *(uint8_t*)0x7fff001fee8d = v5011;
    *(uint8_t*)0x7fff001fee8c = v5012;
    *(uint8_t*)0x7fff001fee8b = v5013;
    *(uint8_t*)0x7fff001fee8a = v5014;
    *(uint8_t*)0x7fff001fee89 = v5015;
    *(uint128_t*)0x7fff001fee88 = v6309;

    // 0x1809003d5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t631;
    *(uint8_t*)0x7fff001fee8e = t632;
    *(uint8_t*)0x7fff001fee8d = t633;
    *(uint8_t*)0x7fff001fee8c = t634;
    *(uint8_t*)0x7fff001fee8b = t635;
    *(uint8_t*)0x7fff001fee8a = t636;
    *(uint8_t*)0x7fff001fee89 = t637;
    *(uint64_t*)0x7fff001fee88 = v6364;

    // 0x1809003e6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t638;
    *(uint8_t*)0x7fff001ff026 = t639;
    *(uint8_t*)0x7fff001ff025 = t640;
    *(uint8_t*)0x7fff001ff024 = t641;
    *(uint8_t*)0x7fff001ff023 = t642;
    *(uint8_t*)0x7fff001ff022 = t643;
    *(uint8_t*)0x7fff001ff021 = t644;
    *(uint64_t*)0x7fff001ff020 = v6385;

    // 0x1807c6a99: push rbp
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v5519;

    // 0x1807c6abc: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee57 = t652;
    *(uint8_t*)0x7fff001fee56 = t653;
    *(uint8_t*)0x7fff001fee55 = t654;
    *(uint8_t*)0x7fff001fee54 = t655;
    *(uint8_t*)0x7fff001fee53 = t656;
    *(uint8_t*)0x7fff001fee52 = t657;
    *(uint8_t*)0x7fff001fee51 = t658;
    *(uint64_t*)0x7fff001fee50 = v6450;

    // 0x1807c6acc: cmp r9, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x1807c6b31: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = t660;
    *(uint8_t*)0x7fff001fee5e = t661;
    *(uint8_t*)0x7fff001fee5d = t662;
    *(uint8_t*)0x7fff001fee5c = t663;
    *(uint8_t*)0x7fff001fee5b = t664;
    *(uint8_t*)0x7fff001fee5a = t665;
    *(uint8_t*)0x7fff001fee59 = t666;
    *(uint64_t*)0x7fff001fee58 = v6557;

    // 0x1807c6c4f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6480;

    // 0x1807c6c62: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee6f = t667;
    *(uint8_t*)0x7fff001fee6e = t668;
    *(uint8_t*)0x7fff001fee6d = t669;
    *(uint8_t*)0x7fff001fee6c = t670;
    *(uint8_t*)0x7fff001fee6b = t671;
    *(uint8_t*)0x7fff001fee6a = t672;
    *(uint8_t*)0x7fff001fee69 = t673;
    *(uint64_t*)0x7fff001fee68 = v6904;

    // 0x1807c6c6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee67 = t674;
    *(uint8_t*)0x7fff001fee66 = t675;
    *(uint8_t*)0x7fff001fee65 = t676;
    *(uint8_t*)0x7fff001fee64 = t677;
    *(uint8_t*)0x7fff001fee63 = t678;
    *(uint8_t*)0x7fff001fee62 = t679;
    *(uint8_t*)0x7fff001fee61 = t680;
    *(uint64_t*)0x7fff001fee60 = v6919;

    // 0x1807c6caf: cmp r14, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x1807c6cc1: and r9d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x1807c6cd8: cmp r13, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x1807c6d03: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v7023;

    // 0x1807c6d0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v7113;

    // 0x1807c6d12: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v7126;

    // 0x1807c6d1a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v7139;

    // 0x1807c6d22: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee17 = t698;
    *(uint8_t*)0x7fff001fee16 = t699;
    *(uint8_t*)0x7fff001fee15 = t700;
    *(uint8_t*)0x7fff001fee14 = t701;
    *(uint8_t*)0x7fff001fee13 = t702;
    *(uint8_t*)0x7fff001fee12 = t703;
    *(uint8_t*)0x7fff001fee11 = t704;
    *(uint64_t*)0x7fff001fee10 = v7152;

    // 0x1807c6d2d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7165;

    // 0x1807c6d38: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7178;

    // 0x1807c6d4b: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fedef = t705;
    *(uint8_t*)0x7fff001fedee = t706;
    *(uint8_t*)0x7fff001feded = t707;
    *(uint8_t*)0x7fff001fedec = t708;
    *(uint8_t*)0x7fff001fedeb = t709;
    *(uint8_t*)0x7fff001fedea = t710;
    *(uint8_t*)0x7fff001fede9 = t711;
    *(uint64_t*)0x7fff001fede8 = v7195;

    // 0x1807c6dd1: mov edi, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c6dd4: and edi, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1807c6dd6: movzx r10d, dil
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x1807c6dda: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee5f = t716;
    *(uint8_t*)0x7fff001fee5e = t717;
    *(uint8_t*)0x7fff001fee5d = t718;
    *(uint8_t*)0x7fff001fee5c = t719;
    *(uint8_t*)0x7fff001fee5b = t720;
    *(uint8_t*)0x7fff001fee5a = t721;
    *(uint8_t*)0x7fff001fee59 = t722;
    *(uint64_t*)0x7fff001fee58 = v7368;

    // 0x1807c6e35: cmp r15, rcx
    *(bytes<0>*)<sym> = t723;

    // 0x1807c6e3f: movzx r8d, bl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x1807c6e68: and r11d, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x1807c6e6b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee27 = t727;
    *(uint8_t*)0x7fff001fee26 = t728;
    *(uint8_t*)0x7fff001fee25 = t729;
    *(uint8_t*)0x7fff001fee24 = t730;
    *(uint8_t*)0x7fff001fee23 = t731;
    *(uint8_t*)0x7fff001fee22 = t732;
    *(uint8_t*)0x7fff001fee21 = t733;
    *(uint64_t*)0x7fff001fee20 = v7535;

    // 0x1807c6e79: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001fee1f = t734;
    *(uint8_t*)0x7fff001fee1e = t735;
    *(uint8_t*)0x7fff001fee1d = t736;
    *(uint8_t*)0x7fff001fee1c = t737;
    *(uint8_t*)0x7fff001fee1b = t738;
    *(uint8_t*)0x7fff001fee1a = t739;
    *(uint8_t*)0x7fff001fee19 = t740;
    *(uint64_t*)0x7fff001fee18 = v7564;

    // 0x1807c6ea1: cmp r13, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x1807c6f53: mov r9d, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c6f66: movzx r9d, r9b
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x1807c6f6a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee37 = t744;
    *(uint8_t*)0x7fff001fee36 = t745;
    *(uint8_t*)0x7fff001fee35 = t746;
    *(uint8_t*)0x7fff001fee34 = t747;
    *(uint8_t*)0x7fff001fee33 = t748;
    *(uint8_t*)0x7fff001fee32 = t749;
    *(uint8_t*)0x7fff001fee31 = t750;
    *(uint64_t*)0x7fff001fee30 = v7843;

    // 0x1807c6f7c: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001fedef = t751;
    *(uint8_t*)0x7fff001fedee = t752;
    *(uint8_t*)0x7fff001feded = t753;
    *(uint8_t*)0x7fff001fedec = t754;
    *(uint8_t*)0x7fff001fedeb = t755;
    *(uint8_t*)0x7fff001fedea = t756;
    *(uint8_t*)0x7fff001fede9 = t757;
    *(uint64_t*)0x7fff001fede8 = v7025;

    // 0x1807c6fad: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7193;

    // 0x1807c6fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda9a96f6fe33224c;

    // 0x1807c6fdc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7978;

    // 0x1807c7018: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fee3f = t758;
    *(uint8_t*)0x7fff001fee3e = t759;
    *(uint8_t*)0x7fff001fee3d = t760;
    *(uint8_t*)0x7fff001fee3c = t761;
    *(uint8_t*)0x7fff001fee3b = t762;
    *(uint8_t*)0x7fff001fee3a = t763;
    *(uint8_t*)0x7fff001fee39 = t764;
    *(uint64_t*)0x7fff001fee38 = v7860;

    // 0x1807c70d1: mov r9d, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c70ef: movzx r9d, r9b
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x1807c70f3: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee6f = t767;
    *(uint8_t*)0x7fff001fee6e = t768;
    *(uint8_t*)0x7fff001fee6d = t769;
    *(uint8_t*)0x7fff001fee6c = t770;
    *(uint8_t*)0x7fff001fee6b = t771;
    *(uint8_t*)0x7fff001fee6a = t772;
    *(uint8_t*)0x7fff001fee69 = t773;
    *(uint64_t*)0x7fff001fee68 = v8318;

    // 0x1807c7140: cmp r13, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x1807c7147: movzx eax, al
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x1807c714a: and r10d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1807c7212: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee8f = t778;
    *(uint8_t*)0x7fff001fee8e = t779;
    *(uint8_t*)0x7fff001fee8d = t780;
    *(uint8_t*)0x7fff001fee8c = t781;
    *(uint8_t*)0x7fff001fee8b = t782;
    *(uint8_t*)0x7fff001fee8a = t783;
    *(uint8_t*)0x7fff001fee89 = t784;
    *(uint64_t*)0x7fff001fee88 = v8665;

    // 0x1807c721c: mov qword ptr [r15 + 0x38], r14
    *(uint8_t*)0x7fff001feec7 = t785;
    *(uint8_t*)0x7fff001feec6 = t786;
    *(uint8_t*)0x7fff001feec5 = t787;
    *(uint8_t*)0x7fff001feec4 = t788;
    *(uint8_t*)0x7fff001feec3 = t789;
    *(uint8_t*)0x7fff001feec2 = t790;
    *(uint8_t*)0x7fff001feec1 = t791;
    *(uint64_t*)0x7fff001feec0 = v8690;

    // 0x1807c722d: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001fef07 = t792;
    *(uint8_t*)0x7fff001fef06 = t793;
    *(uint8_t*)0x7fff001fef05 = t794;
    *(uint8_t*)0x7fff001fef04 = t795;
    *(uint8_t*)0x7fff001fef03 = t796;
    *(uint8_t*)0x7fff001fef02 = t797;
    *(uint8_t*)0x7fff001fef01 = t798;
    *(uint64_t*)0x7fff001fef00 = v8723;

    // 0x1807c7231: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001fef0f = t799;
    *(uint8_t*)0x7fff001fef0e = t800;
    *(uint8_t*)0x7fff001fef0d = t801;
    *(uint8_t*)0x7fff001fef0c = t802;
    *(uint8_t*)0x7fff001fef0b = t803;
    *(uint8_t*)0x7fff001fef0a = t804;
    *(uint8_t*)0x7fff001fef09 = t805;
    *(uint64_t*)0x7fff001fef08 = v8505;

    // 0x1807c7246: mov qword ptr [r15 + 0x170], rbx
    *(uint8_t*)0x7fff001fefff = t806;
    *(uint8_t*)0x7fff001feffe = t807;
    *(uint8_t*)0x7fff001feffd = t808;
    *(uint8_t*)0x7fff001feffc = t809;
    *(uint8_t*)0x7fff001feffb = t810;
    *(uint8_t*)0x7fff001feffa = t811;
    *(uint8_t*)0x7fff001feff9 = t812;
    *(uint64_t*)0x7fff001feff8 = v8767;

    // 0x1807c725e: mov qword ptr [r15 + 0x190], rcx
    *(uint8_t*)0x7fff001ff01f = t813;
    *(uint8_t*)0x7fff001ff01e = t814;
    *(uint8_t*)0x7fff001ff01d = t815;
    *(uint8_t*)0x7fff001ff01c = t816;
    *(uint8_t*)0x7fff001ff01b = t817;
    *(uint8_t*)0x7fff001ff01a = t818;
    *(uint8_t*)0x7fff001ff019 = t819;
    *(uint64_t*)0x7fff001ff018 = v8802;

    // 0x1807c72f3: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t820;
    *(uint8_t*)0x7fff001ff026 = t821;
    *(uint8_t*)0x7fff001ff025 = t822;
    *(uint8_t*)0x7fff001ff024 = t823;
    *(uint8_t*)0x7fff001ff023 = t824;
    *(uint8_t*)0x7fff001ff022 = t825;
    *(uint8_t*)0x7fff001ff021 = t826;
    *(uint64_t*)0x7fff001ff020 = v8963;

    // 0x1807c731e: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff02f = t827;
    *(uint8_t*)0x7fff001ff02e = t828;
    *(uint8_t*)0x7fff001ff02d = t829;
    *(uint8_t*)0x7fff001ff02c = t830;
    *(uint8_t*)0x7fff001ff02b = t831;
    *(uint8_t*)0x7fff001ff02a = t832;
    *(uint8_t*)0x7fff001ff029 = t833;
    *(uint64_t*)0x7fff001ff028 = v9022;

    // 0x1803b58d5: call 0x180390039
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x3b;
    *(uint8_t*)0x7fff001fee81 = 0x58;
    *(uint64_t*)0x7fff001fee80 = 0x1803b58da;
```

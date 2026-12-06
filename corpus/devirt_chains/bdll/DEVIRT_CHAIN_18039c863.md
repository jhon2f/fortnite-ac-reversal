# Devirtualized pseudocode — chain bdll_18039c863

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c863` |
| seed | `0xefe9e27382f27944` |
| insns_emulated | `3657` |
| expected_insns | `1272` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbd01158ce3b59ed5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1183 |
| raw mem_writes | 6277 |
| stmts after lifting | 2994 |
| constant-only writes before fold | 1389 |
| constant-only writes after fold  | 1389 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 974 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x9e916862b2caca05
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea20
   rip = 0xbd01158ce3b59ed7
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
  t100 = concat(extract<63:8>(v3614), 0x0)
  t101 = (v3952 + v3924)
  t102 = (v4172 - v3968)
  t103 = (v4395 - v3968)
  t104 = (v4424 + v4405)
  t105 = (v4436 ^ v4434)
  t106 = (v4438 * v4434)
  t107 = (v4449 >> 0x3c)
  t108 = (v4458 >> 0x20)
  t109 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
  t110 = (v4467 ^ v4445)
  t111 = (v4483 ^ v4481)
  t112 = (v4485 * v4481)
  t113 = (v4496 >> 0x3c)
  t114 = (v4505 >> 0x20)
  t115 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
  t116 = (v4474 * v4434)
  t117 = (v4514 ^ v4492)
  t118 = (v4525 * v4481)
  t119 = (v4532 ^ v4521)
  t120 = (v4545 ^ v4543)
  t121 = (v4547 * v4543)
  t122 = (v4558 >> 0x3c)
  t123 = (v4567 >> 0x20)
  t124 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
  t125 = (v4583 ^ v4536)
  t126 = (v4576 ^ v4554)
  t127 = (v4592 * v4543)
  t128 = (v4599 ^ v4521)
  t129 = (v4610 ^ v4603)
  t130 = (v4644 - v4636)
  t131 = (v4612 | v4585)
  t132 = concat(extract<63:8>(v4671), ((v4676 == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v4671), 0x0)
  t134 = (v4689 ^ v4687)
  t135 = (v4691 * v4687)
  t136 = (v4702 >> 0x3c)
  t137 = (v4711 >> 0x20)
  t138 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
  t139 = (v4720 ^ v4698)
  t140 = (v4727 * v4687)
  t141 = (v4734 ^ v4521)
  t142 = concat(0x0, ((v4760 == 1) ? 0x1 : 0x0))
  t143 = (v4775 ^ v4773)
  t144 = (v4777 * v4773)
  t145 = (v4788 >> 0x3c)
  t146 = (v4797 >> 0x20)
  t147 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
  t148 = (v4815 - v3371)
  t149 = (v4806 ^ v4784)
  t150 = (v4846 * v4773)
  t151 = (v4853 ^ v4521)
  t152 = (v4879 + v4857)
  t153 = (v4857 - v3968)
  t154 = (v4927 + v4919)
  t155 = (v4636 + v4875)
  t156 = (v4967 - v4974)
  t157 = (v4984 + v4976)
  t158 = (v4994 + v4957)
  t159 = (v4996 + 0xb863)
  t160 = (v5042 - v4813)
  t161 = (v5181 + v3906)
  t162 = (v5183 * v5191)
  t163 = (v5197 - v5193)
  t164 = (v4388 - v5193)
  t165 = (v5229 + v5221)
  t166 = (v5264 + v5256)
  t167 = (v5319 + v5193)
  t168 = (v5345 + v5343)
  t169 = (v5374 | v3710)
  t170 = (v5383 * v5376)
  t171 = (v5391 * v5376)
  t172 = (v5403 + v5399)
  t173 = (v5425 + v5417)
  t174 = (v5439 + v4994)
  t175 = (v5385 + v5315)
  t176 = (v5491 + v5483)
  t177 = (v5493 + v4998)
  t178 = zext<?>(v5556)
  t179 = zext<?>(v5671)
  t180 = zext<?>(v5824)
  t181 = zext<?>(v5863)
  t182 = zext<?>(v5940)
  t183 = zext<?>(v5979)
  t184 = zext<?>(v6018)
  t185 = zext<?>(v6133)
  t186 = zext<?>(v6248)
  t187 = zext<?>(v6287)
  t188 = zext<?>(v6440)
  t189 = (v6576 + v6574)
  t190 = (v6597 + v6574)
  t191 = (v6578 + 0x17fffb669)
  t192 = (v6626 + v6618)
  t193 = concat(0x0, (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0))
  t194 = (v6706 ^ v6664)
  t195 = (v6708 + v6698)
  t196 = (v6723 + v6715)
  t197 = (v6733 ^ v6664)
  t198 = (v6735 + v6698)
  t199 = (v6750 + v6742)
  t200 = (v6760 ^ v6664)
  t201 = (v6769 + v6762)
  t202 = (v6790 ^ v6664)
  t203 = (v6792 + v6698)
  t204 = (v6807 + v6799)
  t205 = (v6817 ^ v6664)
  t206 = (v6819 + v6698)
  t207 = (v6836 ^ v6834)
  t208 = (v6838 * v6834)
  t209 = (v6849 >> 0x3c)
  t210 = (v6858 >> 0x20)
  t211 = (v6860 >> (zext<64>(extract<7:0>(v6851)) & 0x3f))
  t212 = (v6874 + v6826)
  t213 = (v6867 ^ v6845)
  t214 = (v6884 * v6834)
  t215 = (v6897 ^ v6895)
  t216 = (v6899 * v6895)
  t217 = (v6910 >> 0x3c)
  t218 = (v6919 >> 0x20)
  t219 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t220 = (v6928 ^ v6906)
  t221 = (v6935 * v6895)
  t222 = (v6942 ^ v6891)
  t223 = (v6953 + v6946)
  t224 = (v6965 ^ v6963)
  t225 = (v6967 * v6963)
  t226 = (v6978 >> 0x3c)
  t227 = (v6987 >> 0x20)
  t228 = (v6989 >> (zext<64>(extract<7:0>(v6980)) & 0x3f))
  t229 = (v6996 ^ v6974)
  t230 = (v7003 * v6963)
  t231 = (v7010 ^ v6891)
  t232 = (v7023 ^ v7021)
  t233 = (v7025 * v7021)
  t234 = (v7036 >> 0x3c)
  t235 = (v7045 >> 0x20)
  t236 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t237 = (v7061 ^ v7014)
  t238 = (v7054 ^ v7032)
  t239 = (v7070 * v7021)
  t240 = (v7077 ^ v6891)
  t241 = (v7088 ^ v7081)
  t242 = (v7108 * v6694)
  t243 = (v6752 * v6694)
  t244 = (v6809 * v6694)
  t245 = (v6876 * v6694)
  t246 = (v7090 | v7063)
  t247 = concat(0x0, ((v7160 == 1) ? 0x1 : 0x0))
  t248 = (v6662 ^ v7164)
  t249 = (v7166 * v7164)
  t250 = (v7177 >> 0x3c)
  t251 = (v7186 >> 0x20)
  t252 = (v7188 >> (zext<64>(extract<7:0>(v7179)) & 0x3f))
  t253 = (v7195 ^ v7173)
  t254 = (v7202 * v7164)
  t255 = (v7209 ^ v6891)
  t256 = concat(0x0, ((v7235 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v7243)
  t258 = (v7244 * v6955)
  t259 = concat(0x0, (((~(v7268) & ~(v7272)) == 1) ? 0x1 : 0x0))
  t260 = (v7278 ^ v7276)
  t261 = (v7280 * v7276)
  t262 = (v7291 >> 0x3c)
  t263 = (v7300 >> 0x20)
  t264 = (v7302 >> (zext<64>(extract<7:0>(v7293)) & 0x3f))
  t265 = (v7309 ^ v7287)
  t266 = (v7424 * v7276)
  t267 = (v7437 ^ v7435)
  t268 = (v7439 * v7435)
  t269 = (v7450 >> 0x3c)
  t270 = (v7459 >> 0x20)
  t271 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
  t272 = (v7468 ^ v7446)
  t273 = (v7475 * v7435)
  t274 = (v7431 ^ v7482)
  t275 = (v7495 ^ v7493)
  t276 = (v7497 * v7493)
  t277 = (v7508 >> 0x3c)
  t278 = (v7517 >> 0x20)
  t279 = (v7519 >> (zext<64>(extract<7:0>(v7510)) & 0x3f))
  t280 = (v7533 ^ v7486)
  t281 = (v7526 ^ v7504)
  t282 = (v7542 * v7493)
  t283 = (v7549 ^ v7482)
  t284 = (v7560 ^ v7553)
  t285 = zext<?>(v7569)
  t286 = zext<?>(v7572)
  t287 = zext<?>(v7581)
  t288 = (v7595 - v7251)
  t289 = (v7597 * v7582)
  t290 = (v7562 | v7535)
  t291 = concat(extract<63:8>(v7609), ((v7614 == 1) ? 0x1 : 0x0))
  t292 = (v7620 ^ v7618)
  t293 = (v7622 * v7618)
  t294 = (v7633 >> 0x3c)
  t295 = (v7642 >> 0x20)
  t296 = (v7644 >> (zext<64>(extract<7:0>(v7635)) & 0x3f))
  t297 = (v7651 ^ v7629)
  t298 = (v7658 * v7618)
  t299 = concat(0x0, ((((~(v7268) & ~(v7272)) == 1) ? 0x1 : 0x0) & ((v7614 == 1) ? 0x1 : 0x0)))
  t300 = (v7665 ^ v7482)
  t301 = concat(0x0, ((v7698 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7705)
  t303 = (v7710 ^ v7708)
  t304 = (v7712 * v7708)
  t305 = (v7723 >> 0x3c)
  t306 = (v7732 >> 0x20)
  t307 = (v7734 >> (zext<64>(extract<7:0>(v7725)) & 0x3f))
  t308 = zext<?>(v7748)
  t309 = (v7741 ^ v7719)
  t310 = (v7767 * v7708)
  t311 = (v7774 ^ v7482)
  t312 = (v7605 + v7251)
  t313 = (v7804 - v7796)
  t314 = (v7814 + v7806)
  t315 = (v7816 * v7749)
  t316 = concat(extract<63:8>(v7482), (((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0))
  t317 = (v7824 + v7796)
  t318 = zext<?>(v8035)
  t319 = concat(extract<63:8>(v8036), (extract<7:0>(v7264) & (((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0)))
  t320 = (v8045 - v7840)
  t321 = zext<?>(v8056)
  t322 = (v8047 * v8057)
  t323 = (v8270 - v7840)
  t324 = (v8272 - v8074)
  t325 = (v8299 + v8280)
  t326 = (v8311 ^ v8309)
  t327 = (v8313 * v8309)
  t328 = (v8324 >> 0x3c)
  t329 = (v8333 >> 0x20)
  t330 = (v8335 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t331 = (v8342 ^ v8320)
  t332 = (v8358 ^ v8356)
  t333 = (v8360 * v8356)
  t334 = (v8371 >> 0x3c)
  t335 = (v8380 >> 0x20)
  t336 = (v8382 >> (zext<64>(extract<7:0>(v8373)) & 0x3f))
  t337 = (v8349 * v8309)
  t338 = (v8389 ^ v8367)
  t339 = (v8400 * v8356)
  t340 = (v8407 ^ v8396)
  t341 = (v8420 ^ v8418)
  t342 = (v8422 * v8418)
  t343 = (v8433 >> 0x3c)
  t344 = (v8442 >> 0x20)
  t345 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t346 = (v8458 ^ v8411)
  t347 = (v8451 ^ v8429)
  t348 = (v8467 * v8418)
  t349 = (v8474 ^ v8396)
  t350 = (v8485 ^ v8478)
  t351 = zext<?>(v8498)
  t352 = concat(extract<63:8>(v8499), (extract<7:0>(v7264) & (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)))
  t353 = (v8510 + v7840)
  t354 = (v8520 - v8512)
  t355 = zext<?>(v8531)
  t356 = (v8522 * v8532)
  t357 = (v8487 | v8460)
  t358 = concat(extract<63:8>(v8549), ((v8554 == 1) ? 0x1 : 0x0))
  t359 = concat(extract<63:8>(v8549), (((v8554 == 1) ? 0x1 : 0x0) & (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)))
  t360 = (v8567 ^ v8565)
  t361 = (v8569 * v8565)
  t362 = (v8580 >> 0x3c)
  t363 = (v8589 >> 0x20)
  t364 = (v8591 >> (zext<64>(extract<7:0>(v8582)) & 0x3f))
  t365 = (v8598 ^ v8576)
  t366 = (v8605 * v8565)
  t367 = (v8612 ^ v8396)
  t368 = concat(0x0, ((v8638 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v8643)
  t370 = zext<?>(v8646)
  t371 = (v8656 ^ v8654)
  t372 = (v8658 * v8654)
  t373 = (v8669 >> 0x3c)
  t374 = (v8678 >> 0x20)
  t375 = (v8680 >> (zext<64>(extract<7:0>(v8671)) & 0x3f))
  t376 = (v8696 - v7239)
  t377 = (v8706 | v8532)
  t378 = (v8698 * v8708)
  t379 = (v8715 + v7239)
  t380 = (v8687 ^ v8665)
  t381 = (v8727 * v8654)
  t382 = (v8734 ^ v8396)
  t383 = (v8745 ^ v8747)
  t384 = (v8758 - v8749)
  t385 = (v8760 + v8738)
  t386 = (v8738 - v7840)
  t387 = (v8776 - v8074)
  t388 = (v8792 - v8545)
  t389 = (v8808 + v8800)
  t390 = (v8512 + v8756)
  t391 = (v8818 + v8545)
  t392 = (v8810 * v8647)
  t393 = (v8826 + v8834)
  t394 = (v8846 ^ v8747)
  t395 = (v8848 - v8855)
  t396 = (v8865 + v8857)
  t397 = (v8875 + v8838)
  t398 = (v8877 + 0xb863)
  t399 = (v8867 * v8708)
  t400 = (v8900 + v8855)
  t401 = (v8923 - v8694)
  t402 = (v8925 * v8708)
  t403 = (v8933 + v8694)
  t404 = (v8969 * v8708)
  t405 = (v9004 * v8708)
  t406 = (v9035 ^ v8747)
  t407 = (v9037 - v8749)
  t408 = (v9052 + v9044)
  t409 = (v9062 + v7778)
  t410 = (v9064 * v9072)
  t411 = (v9078 - v9074)
  t412 = (v9080 * v9088)
  t413 = (v8263 - v9074)
  t414 = (v9094 - v9090)
  t415 = (v9110 + v9102)
  t416 = (v9054 * v9126)
  t417 = (v8768 - v9133)
  t418 = (v9145 + v9137)
  t419 = (v9133 + v8749)
  t420 = (v9163 + v9155)
  t421 = (v9147 * v8647)
  t422 = (v9165 + v9173)
  t423 = (v9198 + v9196)
  t424 = (v9200 + v9074)
  t425 = (v9208 + v9090)
  t426 = (v9226 + v9224)
  t427 = (v9255 | v7582)
  t428 = (v9264 * v9257)
  t429 = (v9272 * v9257)
  t430 = (v9284 + v9280)
  t431 = (v9286 * v9126)
  t432 = (v9280 - v9294)
  t433 = (v9306 + v9298)
  t434 = (v9308 * v8532)
  t435 = (v9298 - v9316)
  t436 = (v9320 + v8875)
  t437 = (v9328 * v8647)
  t438 = (v9266 + v9196)
  t439 = (v9340 + v9294)
  t440 = (v9348 + v9316)
  t441 = (v9356 + v9336)
  t442 = (v9372 + v9364)
  t443 = (v9374 + v8879)
  t444 = zext<?>(v9600)
  t445 = (v9615 * v9613)
  t446 = (v9621 >> 0x20)
  t447 = (v9630 >> 0x3c)
  t448 = (v9623 >> (zext<64>(extract<7:0>(v9632)) & 0x3f))
  t449 = (v9639 ^ v9617)
  t450 = (v9646 * v9613)
  t451 = (v9653 ^ v9603)
  t452 = (v9672 * v9657)
  t453 = -(v9674)
  t454 = (v9688 * v9657)
  t455 = (v9701 ^ v9694)
  t456 = (v9710 * v9657)
  t457 = (v9716 ^ v9712)
  t458 = (v9718 * v9703)
  t459 = extract<63:56>(v2059)
  t460 = extract<55:48>(v2059)
  t461 = extract<47:40>(v2059)
  t462 = extract<39:32>(v2059)
  t463 = extract<31:24>(v2059)
  t464 = extract<23:16>(v2059)
  t465 = extract<15:8>(v2059)
  t466 = extract<63:56>(v2050)
  t467 = extract<55:48>(v2050)
  t468 = extract<47:40>(v2050)
  t469 = extract<39:32>(v2050)
  t470 = extract<31:24>(v2050)
  t471 = extract<23:16>(v2050)
  t472 = extract<15:8>(v2050)
  t473 = extract<63:56>(v2056)
  t474 = extract<55:48>(v2056)
  t475 = extract<47:40>(v2056)
  t476 = extract<39:32>(v2056)
  t477 = extract<31:24>(v2056)
  t478 = extract<23:16>(v2056)
  t479 = extract<15:8>(v2056)
  t480 = extract<63:56>(v2048)
  t481 = extract<55:48>(v2048)
  t482 = extract<47:40>(v2048)
  t483 = extract<39:32>(v2048)
  t484 = extract<31:24>(v2048)
  t485 = extract<23:16>(v2048)
  t486 = extract<15:8>(v2048)
  t487 = extract<63:56>(v2049)
  t488 = extract<55:48>(v2049)
  t489 = extract<47:40>(v2049)
  t490 = extract<39:32>(v2049)
  t491 = extract<31:24>(v2049)
  t492 = extract<23:16>(v2049)
  t493 = extract<15:8>(v2049)
  t494 = extract<63:56>(v2055)
  t495 = extract<55:48>(v2055)
  t496 = extract<47:40>(v2055)
  t497 = extract<39:32>(v2055)
  t498 = extract<31:24>(v2055)
  t499 = extract<23:16>(v2055)
  t500 = extract<15:8>(v2055)
  t501 = extract<63:56>(v2054)
  t502 = extract<55:48>(v2054)
  t503 = extract<47:40>(v2054)
  t504 = extract<39:32>(v2054)
  t505 = extract<31:24>(v2054)
  t506 = extract<23:16>(v2054)
  t507 = extract<15:8>(v2054)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2247)
  t516 = extract<55:48>(v2247)
  t517 = extract<47:40>(v2247)
  t518 = extract<39:32>(v2247)
  t519 = extract<31:24>(v2247)
  t520 = extract<23:16>(v2247)
  t521 = extract<15:8>(v2247)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2053)
  t530 = extract<55:48>(v2053)
  t531 = extract<47:40>(v2053)
  t532 = extract<39:32>(v2053)
  t533 = extract<31:24>(v2053)
  t534 = extract<23:16>(v2053)
  t535 = extract<15:8>(v2053)
  t536 = extract<63:56>(v2057)
  t537 = extract<55:48>(v2057)
  t538 = extract<47:40>(v2057)
  t539 = extract<39:32>(v2057)
  t540 = extract<31:24>(v2057)
  t541 = extract<23:16>(v2057)
  t542 = extract<15:8>(v2057)
  t543 = (v3345 - v3352)
  t544 = (extract<31:0>(v3373) & extract<31:0>(v3294))
  t545 = extract<63:56>(v3472)
  t546 = extract<55:48>(v3472)
  t547 = extract<47:40>(v3472)
  t548 = extract<39:32>(v3472)
  t549 = extract<31:24>(v3472)
  t550 = extract<23:16>(v3472)
  t551 = extract<15:8>(v3472)
  t552 = extract<63:56>(v3498)
  t553 = extract<55:48>(v3498)
  t554 = extract<47:40>(v3498)
  t555 = extract<39:32>(v3498)
  t556 = extract<31:24>(v3498)
  t557 = extract<23:16>(v3498)
  t558 = extract<15:8>(v3498)
  t559 = (v3804 - v3811)
  t560 = (0x1 & ((v3742 == 1) ? 0x1 : 0x0))
  t561 = zext<?>(v3832)
  t562 = (extract<31:0>(v3830) & v3833)
  t563 = extract<63:56>(v3877)
  t564 = extract<55:48>(v3877)
  t565 = extract<47:40>(v3877)
  t566 = extract<39:32>(v3877)
  t567 = extract<31:24>(v3876)
  t568 = extract<23:16>(v3876)
  t569 = extract<15:8>(v3876)
  t570 = extract<63:56>(v3906)
  t571 = extract<55:48>(v3906)
  t572 = extract<47:40>(v3906)
  t573 = extract<39:32>(v3906)
  t574 = extract<31:24>(v3906)
  t575 = extract<23:16>(v3906)
  t576 = extract<15:8>(v3906)
  t577 = extract<63:56>(v3371)
  t578 = extract<55:48>(v3371)
  t579 = extract<47:40>(v3371)
  t580 = extract<39:32>(v3371)
  t581 = extract<31:24>(v3371)
  t582 = extract<23:16>(v3371)
  t583 = extract<15:8>(v3371)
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
  t620 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5009, v5010, v5011, v5012, v5013, v5014, v5015, v5016)
  t621 = concat(v5032, v5033, v5034, v5035, v5036, v5037, v5038, v5039, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t622 = concat(v5065, v5066, v5067, v5068, v5069, v5070, v5071, v5072, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t623 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5076, v5077, v5078, v5079, v5080, v5081, v5082, v5083)
  t624 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t625 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t626 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t627 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t628 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t629 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t630 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5109, v5110, v5111, v5112, v5113, v5114, v5115, v5116)
  t631 = extract<63:56>(v6578)
  t632 = extract<55:48>(v6578)
  t633 = extract<47:40>(v6578)
  t634 = extract<39:32>(v6578)
  t635 = extract<31:24>(v6578)
  t636 = extract<23:16>(v6578)
  t637 = extract<15:8>(v6578)
  t638 = extract<63:56>(v6599)
  t639 = extract<55:48>(v6599)
  t640 = extract<47:40>(v6599)
  t641 = extract<39:32>(v6599)
  t642 = extract<31:24>(v6599)
  t643 = extract<23:16>(v6599)
  t644 = extract<15:8>(v6599)
  t645 = extract<63:56>(v5519)
  t646 = extract<55:48>(v5519)
  t647 = extract<47:40>(v5519)
  t648 = extract<39:32>(v5519)
  t649 = extract<31:24>(v5519)
  t650 = extract<23:16>(v5519)
  t651 = extract<15:8>(v5519)
  t652 = extract<63:56>(v6664)
  t653 = extract<55:48>(v6664)
  t654 = extract<47:40>(v6664)
  t655 = extract<39:32>(v6664)
  t656 = extract<31:24>(v6664)
  t657 = extract<23:16>(v6664)
  t658 = extract<15:8>(v6664)
  t659 = (v6664 - v6677)
  t660 = extract<63:56>(v6771)
  t661 = extract<55:48>(v6771)
  t662 = extract<47:40>(v6771)
  t663 = extract<39:32>(v6771)
  t664 = extract<31:24>(v6771)
  t665 = extract<23:16>(v6771)
  t666 = extract<15:8>(v6771)
  t667 = extract<63:56>(v7118)
  t668 = extract<55:48>(v7118)
  t669 = extract<47:40>(v7118)
  t670 = extract<39:32>(v7118)
  t671 = extract<31:24>(v7118)
  t672 = extract<23:16>(v7118)
  t673 = extract<15:8>(v7118)
  t674 = extract<63:56>(v7133)
  t675 = extract<55:48>(v7133)
  t676 = extract<47:40>(v7133)
  t677 = extract<39:32>(v7133)
  t678 = extract<31:24>(v7133)
  t679 = extract<23:16>(v7133)
  t680 = extract<15:8>(v7133)
  t681 = (v7213 - v7220)
  t682 = (extract<31:0>(v7241) & extract<31:0>(v7162))
  t683 = (v7264 - v7255)
  t684 = extract<63:56>(v7327)
  t685 = extract<55:48>(v7327)
  t686 = extract<47:40>(v7327)
  t687 = extract<39:32>(v7327)
  t688 = extract<31:24>(v7327)
  t689 = extract<23:16>(v7327)
  t690 = extract<15:8>(v7327)
  t691 = extract<63:56>(v7340)
  t692 = extract<55:48>(v7340)
  t693 = extract<47:40>(v7340)
  t694 = extract<39:32>(v7340)
  t695 = extract<31:24>(v7340)
  t696 = extract<23:16>(v7340)
  t697 = extract<15:8>(v7340)
  t698 = extract<63:56>(v7366)
  t699 = extract<55:48>(v7366)
  t700 = extract<47:40>(v7366)
  t701 = extract<39:32>(v7366)
  t702 = extract<31:24>(v7366)
  t703 = extract<23:16>(v7366)
  t704 = extract<15:8>(v7366)
  t705 = extract<63:56>(v7409)
  t706 = extract<55:48>(v7409)
  t707 = extract<47:40>(v7409)
  t708 = extract<39:32>(v7409)
  t709 = extract<31:24>(v7409)
  t710 = extract<23:16>(v7409)
  t711 = extract<15:8>(v7409)
  t712 = extract<31:0>(v7264)
  t713 = (v7569 & extract<31:0>(v7274))
  t714 = extract<7:0>(v7572)
  t715 = zext<?>(v7580)
  t716 = extract<63:56>(v7582)
  t717 = extract<55:48>(v7582)
  t718 = extract<47:40>(v7582)
  t719 = extract<39:32>(v7582)
  t720 = extract<31:24>(v7581)
  t721 = extract<23:16>(v7581)
  t722 = extract<15:8>(v7581)
  t723 = (v7676 - v7683)
  t724 = ((((~(v7268) & ~(v7272)) == 1) ? 0x1 : 0x0) & ((v7614 == 1) ? 0x1 : 0x0))
  t725 = zext<?>(v7704)
  t726 = (extract<31:0>(v7702) & v7705)
  t727 = extract<63:56>(v7749)
  t728 = extract<55:48>(v7749)
  t729 = extract<47:40>(v7749)
  t730 = extract<39:32>(v7749)
  t731 = extract<31:24>(v7748)
  t732 = extract<23:16>(v7748)
  t733 = extract<15:8>(v7748)
  t734 = extract<63:56>(v7778)
  t735 = extract<55:48>(v7778)
  t736 = extract<47:40>(v7778)
  t737 = extract<39:32>(v7778)
  t738 = extract<31:24>(v7778)
  t739 = extract<23:16>(v7778)
  t740 = extract<15:8>(v7778)
  t741 = (v7264 - v7828)
  t742 = (extract<7:0>(v7264) & (((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0))
  t743 = zext<?>(v8055)
  t744 = extract<63:56>(v8057)
  t745 = extract<55:48>(v8057)
  t746 = extract<47:40>(v8057)
  t747 = extract<39:32>(v8057)
  t748 = extract<31:24>(v8056)
  t749 = extract<23:16>(v8056)
  t750 = extract<15:8>(v8056)
  t751 = extract<63:56>(v7239)
  t752 = extract<55:48>(v7239)
  t753 = extract<47:40>(v7239)
  t754 = extract<39:32>(v7239)
  t755 = extract<31:24>(v7239)
  t756 = extract<23:16>(v7239)
  t757 = extract<15:8>(v7239)
  t758 = extract<63:56>(v8074)
  t759 = extract<55:48>(v8074)
  t760 = extract<47:40>(v8074)
  t761 = extract<39:32>(v8074)
  t762 = extract<31:24>(v8074)
  t763 = extract<23:16>(v8074)
  t764 = extract<15:8>(v8074)
  t765 = (extract<7:0>(v7264) & (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v8530)
  t767 = extract<63:56>(v8532)
  t768 = extract<55:48>(v8532)
  t769 = extract<47:40>(v8532)
  t770 = extract<39:32>(v8532)
  t771 = extract<31:24>(v8531)
  t772 = extract<23:16>(v8531)
  t773 = extract<15:8>(v8531)
  t774 = (v8616 - v8623)
  t775 = (((v8554 == 1) ? 0x1 : 0x0) & (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0))
  t776 = zext<?>(v8642)
  t777 = (extract<31:0>(v8640) & v8643)
  t778 = extract<63:56>(v8879)
  t779 = extract<55:48>(v8879)
  t780 = extract<47:40>(v8879)
  t781 = extract<39:32>(v8879)
  t782 = extract<31:24>(v8879)
  t783 = extract<23:16>(v8879)
  t784 = extract<15:8>(v8879)
  t785 = extract<63:56>(v8904)
  t786 = extract<55:48>(v8904)
  t787 = extract<47:40>(v8904)
  t788 = extract<39:32>(v8904)
  t789 = extract<31:24>(v8904)
  t790 = extract<23:16>(v8904)
  t791 = extract<15:8>(v8904)
  t792 = extract<63:56>(v8937)
  t793 = extract<55:48>(v8937)
  t794 = extract<47:40>(v8937)
  t795 = extract<39:32>(v8937)
  t796 = extract<31:24>(v8937)
  t797 = extract<23:16>(v8937)
  t798 = extract<15:8>(v8937)
  t799 = extract<63:56>(v8719)
  t800 = extract<55:48>(v8719)
  t801 = extract<47:40>(v8719)
  t802 = extract<39:32>(v8719)
  t803 = extract<31:24>(v8719)
  t804 = extract<23:16>(v8719)
  t805 = extract<15:8>(v8719)
  t806 = extract<63:56>(v8981)
  t807 = extract<55:48>(v8981)
  t808 = extract<47:40>(v8981)
  t809 = extract<39:32>(v8981)
  t810 = extract<31:24>(v8981)
  t811 = extract<23:16>(v8981)
  t812 = extract<15:8>(v8981)
  t813 = extract<63:56>(v9016)
  t814 = extract<55:48>(v9016)
  t815 = extract<47:40>(v9016)
  t816 = extract<39:32>(v9016)
  t817 = extract<31:24>(v9016)
  t818 = extract<23:16>(v9016)
  t819 = extract<15:8>(v9016)
  t820 = extract<63:56>(v9177)
  t821 = extract<55:48>(v9177)
  t822 = extract<47:40>(v9177)
  t823 = extract<39:32>(v9177)
  t824 = extract<31:24>(v9177)
  t825 = extract<23:16>(v9177)
  t826 = extract<15:8>(v9177)
  t827 = extract<63:56>(v9236)
  t828 = extract<55:48>(v9236)
  t829 = extract<47:40>(v9236)
  t830 = extract<39:32>(v9236)
  t831 = extract<31:24>(v9236)
  t832 = extract<23:16>(v9236)
  t833 = extract<15:8>(v9236)
  t834 = extract<63:56>(v9440)
  t835 = extract<55:48>(v9440)
  t836 = extract<47:40>(v9440)
  t837 = extract<39:32>(v9440)
  t838 = extract<31:24>(v9440)
  t839 = extract<23:16>(v9440)
  t840 = extract<15:8>(v9440)
  t841 = extract<63:56>(v9444)
  t842 = extract<55:48>(v9444)
  t843 = extract<47:40>(v9444)
  t844 = extract<39:32>(v9444)
  t845 = extract<31:24>(v9444)
  t846 = extract<23:16>(v9444)
  t847 = extract<15:8>(v9444)
  t848 = extract<63:56>(v9464)
  t849 = extract<55:48>(v9464)
  t850 = extract<47:40>(v9464)
  t851 = extract<39:32>(v9464)
  t852 = extract<31:24>(v9464)
  t853 = extract<23:16>(v9464)
  t854 = extract<15:8>(v9464)
  t855 = extract<63:56>(v9460)
  t856 = extract<55:48>(v9460)
  t857 = extract<47:40>(v9460)
  t858 = extract<39:32>(v9460)
  t859 = extract<31:24>(v9460)
  t860 = extract<23:16>(v9460)
  t861 = extract<15:8>(v9460)
  t862 = extract<63:56>(v9418)
  t863 = extract<55:48>(v9418)
  t864 = extract<47:40>(v9418)
  t865 = extract<39:32>(v9418)
  t866 = extract<31:24>(v9418)
  t867 = extract<23:16>(v9418)
  t868 = extract<15:8>(v9418)
  t869 = extract<63:56>(v9474)
  t870 = extract<55:48>(v9474)
  t871 = extract<47:40>(v9474)
  t872 = extract<39:32>(v9474)
  t873 = extract<31:24>(v9474)
  t874 = extract<23:16>(v9474)
  t875 = extract<15:8>(v9474)
  t876 = extract<63:56>(v9452)
  t877 = extract<55:48>(v9452)
  t878 = extract<47:40>(v9452)
  t879 = extract<39:32>(v9452)
  t880 = extract<31:24>(v9452)
  t881 = extract<23:16>(v9452)
  t882 = extract<15:8>(v9452)
  t883 = extract<31:0>(v9446)
  t884 = extract<7:0>(v9703)
  t885 = (0x2 * extract<7:0>(v9703))
  t886 = (0x3 * extract<7:0>(v9703))
  t887 = (0x4 * extract<7:0>(v9703))
  t888 = (0x5 * extract<7:0>(v9703))
  t889 = (0x6 * extract<7:0>(v9703))
  t890 = (0x7 * extract<7:0>(v9703))
  t891 = (0x8 * extract<7:0>(v9703))
  t892 = (0x9 * extract<7:0>(v9703))
  t893 = (0xa * extract<7:0>(v9703))
  t894 = (0xb * extract<7:0>(v9703))
  t895 = (0xc * extract<7:0>(v9703))
  t896 = (0xd * extract<7:0>(v9703))
  t897 = (0xe * extract<7:0>(v9703))
  t898 = (0xf * extract<7:0>(v9703))
  t899 = (0x10 * extract<7:0>(v9703))
  t900 = (0x11 * extract<7:0>(v9703))
  t901 = (0x12 * extract<7:0>(v9703))
  t902 = (0x13 * extract<7:0>(v9703))
  t903 = (0x14 * extract<7:0>(v9703))
  t904 = (0x15 * extract<7:0>(v9703))
  t905 = (0x16 * extract<7:0>(v9703))
  t906 = (0x17 * extract<7:0>(v9703))
  t907 = (0x18 * extract<7:0>(v9703))
  t908 = (0x19 * extract<7:0>(v9703))
  t909 = (0x1a * extract<7:0>(v9703))
  t910 = (0x1b * extract<7:0>(v9703))
  t911 = (0x1c * extract<7:0>(v9703))
  t912 = (0x1d * extract<7:0>(v9703))
  t913 = (0x1e * extract<7:0>(v9703))
  t914 = (0x1f * extract<7:0>(v9703))
  t915 = (0x20 * extract<7:0>(v9703))
  t916 = (0x21 * extract<7:0>(v9703))
  t917 = (0x22 * extract<7:0>(v9703))
  t918 = (0x23 * extract<7:0>(v9703))
  t919 = (0x24 * extract<7:0>(v9703))
  t920 = (0x25 * extract<7:0>(v9703))
  t921 = (0x26 * extract<7:0>(v9703))
  t922 = (0x27 * extract<7:0>(v9703))
  t923 = (0x28 * extract<7:0>(v9703))
  t924 = (0x29 * extract<7:0>(v9703))
  t925 = (0x2a * extract<7:0>(v9703))
  t926 = (0x2b * extract<7:0>(v9703))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011f945: mov rax, qword ptr [r12]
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
    rax = v4397;

    // 0x1807c7026: add r15, rax
    r15 = t104;

    // 0x1807c7033: mov rsi, r12
    rsi = v3371;

    // 0x1807c7036: xor rsi, rax
    rsi = t105;

    // 0x1807c7039: imul rsi, rax
    rsi = t106;

    // 0x1807c703d: mov rcx, rsi
    rcx = v4445;

    // 0x1807c7040: shr rcx, 0x3c
    rcx = t107;

    // 0x1807c7044: mov rdx, rsi
    rdx = v4445;

    // 0x1807c7047: shr rdx, 0x20
    rdx = t108;

    // 0x1807c704b: shr rdx, cl
    rdx = t109;

    // 0x1807c704e: xor rdx, rsi
    rdx = t110;

    // 0x1807c705b: mov r9, r12
    r9 = v3371;

    // 0x1807c705e: xor r9, rdi
    r9 = t111;

    // 0x1807c7061: imul r9, rdi
    r9 = t112;

    // 0x1807c7065: mov rcx, r9
    rcx = v4492;

    // 0x1807c7068: shr rcx, 0x3c
    rcx = t113;

    // 0x1807c706c: mov rsi, r9
    rsi = v4492;

    // 0x1807c706f: shr rsi, 0x20
    rsi = t114;

    // 0x1807c7073: shr rsi, cl
    rsi = t115;

    // 0x1807c7076: imul rdx, rax
    rdx = t116;

    // 0x1807c707a: xor rsi, r9
    rsi = t117;

    // 0x1807c707d: imul rsi, rdi
    rsi = t118;

    // 0x1807c7081: xor rsi, rdx
    rsi = t119;

    // 0x1807c708e: mov rdi, r12
    rdi = v3371;

    // 0x1807c7091: xor rdi, rax
    rdi = t120;

    // 0x1807c7094: imul rdi, rax
    rdi = t121;

    // 0x1807c7098: mov rcx, rdi
    rcx = v4554;

    // 0x1807c709b: shr rcx, 0x3c
    rcx = t122;

    // 0x1807c709f: mov r9, rdi
    r9 = v4554;

    // 0x1807c70a2: shr r9, 0x20
    r9 = t123;

    // 0x1807c70a6: shr r9, cl
    r9 = t124;

    // 0x1807c70b3: xor rcx, rsi
    rcx = t125;

    // 0x1807c70b6: xor r9, rdi
    r9 = t126;

    // 0x1807c70b9: imul r9, rax
    r9 = t127;

    // 0x1807c70bd: xor r9, rdx
    r9 = t128;

    // 0x1807c70ca: xor rax, r9
    rax = t129;

    // 0x1807c70d4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2826;

    // 0x1807c70df: add rsi, r14
    rsi = v3968;

    // 0x1807c70ec: sub r11, rsi
    r11 = t130;

    // 0x1807c70fb: or rax, rcx
    rax = t131;

    // 0x1807c70fe: sete al
    rax = t132;

    // 0x1807c7101: and al, dil
    rax = t133;

    // 0x1807c710e: mov r10, r12
    r10 = v3371;

    // 0x1807c7111: xor r10, r9
    r10 = t134;

    // 0x1807c7114: imul r10, r9
    r10 = t135;

    // 0x1807c7118: mov rcx, r10
    rcx = v4698;

    // 0x1807c711b: shr rcx, 0x3c
    rcx = t136;

    // 0x1807c711f: mov r13, r10
    r13 = v4698;

    // 0x1807c7122: shr r13, 0x20
    r13 = t137;

    // 0x1807c7126: shr r13, cl
    r13 = t138;

    // 0x1807c7129: xor r13, r10
    r13 = t139;

    // 0x1807c712c: imul r13, r9
    r13 = t140;

    // 0x1807c7130: xor r13, rdx
    r13 = t141;

    // 0x1807c7143: sete r10b
    r10 = t142;

    // 0x1807c7157: mov r13, r12
    r13 = v3371;

    // 0x1807c715a: xor r13, rdi
    r13 = t143;

    // 0x1807c715d: imul r13, rdi
    r13 = t144;

    // 0x1807c7161: mov rcx, r13
    rcx = v4784;

    // 0x1807c7164: shr rcx, 0x3c
    rcx = t145;

    // 0x1807c7168: mov rax, r13
    rax = v4784;

    // 0x1807c716b: shr rax, 0x20
    rax = t146;

    // 0x1807c716f: shr rax, cl
    rax = t147;

    // 0x1807c7172: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3498;

    // 0x1807c7176: mov rcx, rbx
    rcx = v4813;

    // 0x1807c7179: sub rcx, r12
    rcx = t148;

    // 0x1807c717c: mov r9, r10
    r9 = v4766;

    // 0x1807c717f: or r9, qword ptr [rbp - 8]
    r9 = v4654;

    // 0x1807c7187: add rcx, r12
    rcx = v3371;

    // 0x1807c718a: xor rax, r13
    rax = t149;

    // 0x1807c718d: imul rax, rdi
    rax = t150;

    // 0x1807c7191: xor rax, rdx
    rax = t151;

    // 0x1807c719e: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x1807c71a5: mov r13, qword ptr [rbp - 0x30]
    r13 = v3459;

    // 0x1807c71a9: mov rdx, r13
    rdx = v4875;

    // 0x1807c71af: add rdx, rax
    rdx = t152;

    // 0x1807c71b2: sub rax, r14
    rax = t153;

    // 0x1807c71b5: sub rax, qword ptr [rbp - 0x38]
    rax = v4895;

    // 0x1807c71b9: sub rax, r15
    rax = v4903;

    // 0x1807c71bc: sub rax, r11
    rax = v4911;

    // 0x1807c71c9: add r14, rax
    r14 = t154;

    // 0x1807c71cc: add rsi, r13
    rsi = t155;

    // 0x1807c71cf: add rsi, r11
    rsi = v4937;

    // 0x1807c71d6: add rsi, r14
    rsi = v4945;

    // 0x1807c71e6: mov r13, qword ptr [rbp - 0x68]
    r13 = v3472;

    // 0x1807c71ea: sub rax, r13
    rax = t156;

    // 0x1807c71f7: add r14, rax
    r14 = t157;

    // 0x1807c7204: lea rax, [r11 + rsi]
    rax = t158;

    // 0x1807c7208: add rax, 0xb863
    rax = t159;

    // 0x1807c720e: mov r15, qword ptr [rbp - 0x70]
    r15 = v3369;

    // 0x1807c7219: add r14, r13
    r14 = v4974;

    // 0x1807c7220: mov rsi, r13
    rsi = v4974;

    // 0x1807c7223: sub rsi, rbx
    rsi = t160;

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
    r9 = t161;

    // 0x1807c7290: mov r12, qword ptr [rbp - 0x50]
    r12 = v3877;

    // 0x1807c7294: imul r9, r12
    r9 = t162;

    // 0x1807c729f: sub rbx, r9
    rbx = t163;

    // 0x1807c72a2: mov r13, qword ptr [rbp - 0x40]
    r13 = v4182;

    // 0x1807c72aa: sub r8, r9
    r8 = t164;

    // 0x1807c72ad: sub r8, rbx
    r8 = v5213;

    // 0x1807c72ba: add r14, r8
    r14 = t165;

    // 0x1807c72bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4317;

    // 0x1807c72c5: or rsi, r13
    rsi = v5207;

    // 0x1807c72cc: sub rdx, rcx
    rdx = v4887;

    // 0x1807c72d9: add r8, rdx
    r8 = t166;

    // 0x1807c72dc: add rcx, rdi
    rcx = v4868;

    // 0x1807c72f0: add rdx, r8
    rdx = v5284;

    // 0x1807c72fa: mov r8, qword ptr [rbp - 0x80]
    r8 = v3485;

    // 0x1807c72fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3459;

    // 0x1807c7305: add rcx, r9
    rcx = t167;

    // 0x1807c7308: add rcx, rbx
    rcx = v5327;

    // 0x1807c730b: mov rdx, rcx
    rdx = v5335;

    // 0x1807c7318: add rcx, rdx
    rcx = t168;

    // 0x1807c731b: add rcx, r14
    rcx = v5347;

    // 0x1807c7325: mov rdx, r12
    rdx = v5191;

    // 0x1807c7328: or rdx, qword ptr [rbp - 0x18]
    rdx = t169;

    // 0x1807c7336: imul rcx, rdx
    rcx = t170;

    // 0x1807c734b: imul rdi, rdx
    rdi = t171;

    // 0x1807c7359: add rdx, rdi
    rdx = t172;

    // 0x1807c7360: sub rdi, rdx
    rdi = v5399;

    // 0x1807c736d: add rsi, rdi
    rsi = t173;

    // 0x1807c7375: sub rdi, rsi
    rdi = v5417;

    // 0x1807c7378: add rdi, r11
    rdi = t174;

    // 0x1807c737f: add rcx, r8
    rcx = t175;

    // 0x1807c7382: add rcx, rdx
    rcx = v5459;

    // 0x1807c7385: add rcx, rsi
    rcx = v5467;

    // 0x1807c7388: add rcx, rdi
    rcx = v5475;

    // 0x1807c7395: add rdx, rcx
    rdx = t176;

    // 0x1807c7398: add rdx, rax
    rdx = t177;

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

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;

    // 0x1803905d6: mov r12, rsp
    r12 = v5541;

    // 0x1814a6ff0: mov rax, qword ptr [r12]
    rax = v4998;

    // 0x1814a6ffe: add rcx, rax
    rcx = t189;

    // 0x1814a700f: add rdx, rax
    rdx = t190;

    // 0x1814a701a: add rcx, qword ptr [r12 + 0x50]
    rcx = t191;

    // 0x1814a7029: add rax, rcx
    rax = t192;

    // 0x1807c6a9a: mov rbp, rsp
    rbp = v6638;

    // 0x1807c6aac: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1807c6ab4: mov r9, qword ptr [r12 + 0x198]
    r9 = v6599;

    // 0x1807c6acf: seta dil
    rdi = t193;

    // 0x1807c6ae7: xor rcx, r9
    rcx = t194;

    // 0x1807c6aea: add rcx, rax
    rcx = t195;

    // 0x1807c6af7: add r13, rcx
    r13 = t196;

    // 0x1807c6b04: xor rcx, r9
    rcx = t197;

    // 0x1807c6b07: add rcx, rax
    rcx = t198;

    // 0x1807c6b14: add rsi, rcx
    rsi = t199;

    // 0x1807c6b21: xor rcx, r9
    rcx = t200;

    // 0x1807c6b2e: add rdx, rcx
    rdx = t201;

    // 0x1807c6b3f: xor rcx, r9
    rcx = t202;

    // 0x1807c6b42: add rcx, rax
    rcx = t203;

    // 0x1807c6b4f: add rdx, rcx
    rdx = t204;

    // 0x1807c6b5c: xor r10, r9
    r10 = t205;

    // 0x1807c6b5f: add r10, rax
    r10 = t206;

    // 0x1807c6b6c: mov rbx, r8
    rbx = v6662;

    // 0x1807c6b6f: xor rbx, r11
    rbx = t207;

    // 0x1807c6b72: imul rbx, r11
    rbx = t208;

    // 0x1807c6b76: mov rcx, rbx
    rcx = v6845;

    // 0x1807c6b79: shr rcx, 0x3c
    rcx = t209;

    // 0x1807c6b7d: mov r9, rbx
    r9 = v6845;

    // 0x1807c6b80: shr r9, 0x20
    r9 = t210;

    // 0x1807c6b84: shr r9, cl
    r9 = t211;

    // 0x1807c6b91: add rax, r10
    rax = t212;

    // 0x1807c6b94: xor r9, rbx
    r9 = t213;

    // 0x1807c6b97: imul r9, r11
    r9 = t214;

    // 0x1807c6ba5: mov r11, r8
    r11 = v6662;

    // 0x1807c6ba8: xor r11, r10
    r11 = t215;

    // 0x1807c6bab: imul r11, r10
    r11 = t216;

    // 0x1807c6baf: mov rcx, r11
    rcx = v6906;

    // 0x1807c6bb2: shr rcx, 0x3c
    rcx = t217;

    // 0x1807c6bb6: mov rbx, r11
    rbx = v6906;

    // 0x1807c6bb9: shr rbx, 0x20
    rbx = t218;

    // 0x1807c6bbd: shr rbx, cl
    rbx = t219;

    // 0x1807c6bc0: xor rbx, r11
    rbx = t220;

    // 0x1807c6bc3: imul rbx, r10
    rbx = t221;

    // 0x1807c6bc7: xor rbx, r9
    rbx = t222;

    // 0x1807c6bd4: add r10, rbx
    r10 = t223;

    // 0x1807c6be1: mov r14, r8
    r14 = v6662;

    // 0x1807c6be4: xor r14, rbx
    r14 = t224;

    // 0x1807c6be7: imul r14, rbx
    r14 = t225;

    // 0x1807c6beb: mov rcx, r14
    rcx = v6974;

    // 0x1807c6bee: shr rcx, 0x3c
    rcx = t226;

    // 0x1807c6bf2: mov r11, r14
    r11 = v6974;

    // 0x1807c6bf5: shr r11, 0x20
    r11 = t227;

    // 0x1807c6bf9: shr r11, cl
    r11 = t228;

    // 0x1807c6bfc: xor r11, r14
    r11 = t229;

    // 0x1807c6bff: imul r11, rbx
    r11 = t230;

    // 0x1807c6c03: xor r11, r9
    r11 = t231;

    // 0x1807c6c10: mov r14, r8
    r14 = v6662;

    // 0x1807c6c13: xor r14, rbx
    r14 = t232;

    // 0x1807c6c16: imul r14, rbx
    r14 = t233;

    // 0x1807c6c1a: mov rcx, r14
    rcx = v7032;

    // 0x1807c6c1d: shr rcx, 0x3c
    rcx = t234;

    // 0x1807c6c21: mov r15, r14
    r15 = v7032;

    // 0x1807c6c24: shr r15, 0x20
    r15 = t235;

    // 0x1807c6c28: shr r15, cl
    r15 = t236;

    // 0x1807c6c35: xor rcx, r11
    rcx = t237;

    // 0x1807c6c38: xor r15, r14
    r15 = t238;

    // 0x1807c6c3b: imul r15, rbx
    r15 = t239;

    // 0x1807c6c3f: xor r15, r9
    r15 = t240;

    // 0x1807c6c4c: xor r11, r15
    r11 = t241;

    // 0x1807c6c53: mov r15, r13
    r15 = v6725;

    // 0x1807c6c56: imul r15, rdi
    r15 = t242;

    // 0x1807c6c5a: imul rsi, rdi
    rsi = t243;

    // 0x1807c6c5e: imul rdx, rdi
    rdx = t244;

    // 0x1807c6c66: imul rax, rdi
    rax = t245;

    // 0x1807c6c70: or r11, rcx
    r11 = t246;

    // 0x1807c6c73: sete bl
    rbx = t247;

    // 0x1807c6c80: xor r8, r11
    r8 = t248;

    // 0x1807c6c83: imul r8, r11
    r8 = t249;

    // 0x1807c6c87: mov rcx, r8
    rcx = v7173;

    // 0x1807c6c8a: shr rcx, 0x3c
    rcx = t250;

    // 0x1807c6c8e: mov r14, r8
    r14 = v7173;

    // 0x1807c6c91: shr r14, 0x20
    r14 = t251;

    // 0x1807c6c95: shr r14, cl
    r14 = t252;

    // 0x1807c6c98: xor r14, r8
    r14 = t253;

    // 0x1807c6c9b: imul r14, r11
    r14 = t254;

    // 0x1807c6c9f: xor r14, r9
    r14 = t255;

    // 0x1807c6cb2: mov r14, r12
    r14 = v6555;

    // 0x1807c6cb5: mov r12, qword ptr [r12 + 0x80]
    r12 = v4838;

    // 0x1807c6cbd: sete r9b
    r9 = t256;

    // 0x1807c6cc1: and r9d, ebx
    r9 = t257;

    // 0x1807c6cc4: imul r9, r10
    r9 = t258;

    // 0x1807c6cd4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6664;

    // 0x1807c6cdb: seta bl
    rbx = t259;

    // 0x1807c6ce8: mov r11, r12
    r11 = v7239;

    // 0x1807c6ceb: xor r11, r10
    r11 = t260;

    // 0x1807c6cee: imul r11, r10
    r11 = t261;

    // 0x1807c6cf2: mov rcx, r11
    rcx = v7287;

    // 0x1807c6cf5: shr rcx, 0x3c
    rcx = t262;

    // 0x1807c6cf9: mov r8, r11
    r8 = v7287;

    // 0x1807c6cfc: shr r8, 0x20
    r8 = t263;

    // 0x1807c6d00: shr r8, cl
    r8 = t264;

    // 0x1807c6d07: mov rcx, qword ptr [r14]
    rcx = v6578;

    // 0x1807c6d0e: mov rcx, qword ptr [r14 + 0x38]
    rcx = v5023;

    // 0x1807c6d1e: mov rcx, qword ptr [r14 + 0x78]
    rcx = v5056;

    // 0x1807c6d47: mov rax, qword ptr [rbp - 0x18]
    rax = v6771;

    // 0x1807c6d4f: mov rax, rcx
    rax = v7405;

    // 0x1807c6d52: xor r8, r11
    r8 = t265;

    // 0x1807c6d55: imul r8, r10
    r8 = t266;

    // 0x1807c6d63: mov r10, r12
    r10 = v7239;

    // 0x1807c6d66: xor r10, rdi
    r10 = t267;

    // 0x1807c6d69: imul r10, rdi
    r10 = t268;

    // 0x1807c6d6d: mov rcx, r10
    rcx = v7446;

    // 0x1807c6d70: shr rcx, 0x3c
    rcx = t269;

    // 0x1807c6d74: mov rsi, r10
    rsi = v7446;

    // 0x1807c6d77: shr rsi, 0x20
    rsi = t270;

    // 0x1807c6d7b: shr rsi, cl
    rsi = t271;

    // 0x1807c6d7e: xor rsi, r10
    rsi = t272;

    // 0x1807c6d81: imul rsi, rdi
    rsi = t273;

    // 0x1807c6d85: xor r8, rsi
    r8 = t274;

    // 0x1807c6d92: mov r10, r12
    r10 = v7239;

    // 0x1807c6d95: xor r10, rdi
    r10 = t275;

    // 0x1807c6d98: imul r10, rdi
    r10 = t276;

    // 0x1807c6d9c: mov rcx, r10
    rcx = v7504;

    // 0x1807c6d9f: shr rcx, 0x3c
    rcx = t277;

    // 0x1807c6da3: mov r11, r10
    r11 = v7504;

    // 0x1807c6da6: shr r11, 0x20
    r11 = t278;

    // 0x1807c6daa: shr r11, cl
    r11 = t279;

    // 0x1807c6db7: xor rcx, r8
    rcx = t280;

    // 0x1807c6dba: xor r11, r10
    r11 = t281;

    // 0x1807c6dbd: imul r11, rdi
    r11 = t282;

    // 0x1807c6dc1: xor r11, rsi
    r11 = t283;

    // 0x1807c6dce: xor r8, r11
    r8 = t284;

    // 0x1807c6dd1: mov edi, r13d
    rdi = t285;

    // 0x1807c6dd4: and edi, ebx
    rdi = t286;

    // 0x1807c6dd6: movzx r10d, dil
    r10 = t287;

    // 0x1807c6de8: sub rdi, r9
    rdi = t288;

    // 0x1807c6deb: imul rdi, r10
    rdi = t289;

    // 0x1807c6def: or r8, rcx
    r8 = t290;

    // 0x1807c6df2: sete r8b
    r8 = t291;

    // 0x1807c6e00: mov r14, r12
    r14 = v7239;

    // 0x1807c6e03: xor r14, r10
    r14 = t292;

    // 0x1807c6e06: imul r14, r10
    r14 = t293;

    // 0x1807c6e0a: mov rcx, r14
    rcx = v7629;

    // 0x1807c6e0d: shr rcx, 0x3c
    rcx = t294;

    // 0x1807c6e11: mov r15, r14
    r15 = v7629;

    // 0x1807c6e14: shr r15, 0x20
    r15 = t295;

    // 0x1807c6e18: shr r15, cl
    r15 = t296;

    // 0x1807c6e1b: xor r15, r14
    r15 = t297;

    // 0x1807c6e1e: imul r15, r10
    r15 = t298;

    // 0x1807c6e22: and bl, r8b
    rbx = t299;

    // 0x1807c6e25: xor r15, rsi
    r15 = t300;

    // 0x1807c6e38: sete r8b
    r8 = t301;

    // 0x1807c6e3c: mov r11, r8
    r11 = v7700;

    // 0x1807c6e3f: movzx r8d, bl
    r8 = t302;

    // 0x1807c6e4d: mov r14, r12
    r14 = v7239;

    // 0x1807c6e50: xor r14, r10
    r14 = t303;

    // 0x1807c6e53: imul r14, r10
    r14 = t304;

    // 0x1807c6e57: mov rcx, r14
    rcx = v7719;

    // 0x1807c6e5a: shr rcx, 0x3c
    rcx = t305;

    // 0x1807c6e5e: mov rbx, r14
    rbx = v7719;

    // 0x1807c6e61: shr rbx, 0x20
    rbx = t306;

    // 0x1807c6e65: shr rbx, cl
    rbx = t307;

    // 0x1807c6e68: and r11d, r8d
    r11 = t308;

    // 0x1807c6e6f: xor rbx, r14
    rbx = t309;

    // 0x1807c6e72: imul rbx, r10
    rbx = t310;

    // 0x1807c6e76: xor rbx, rsi
    rbx = t311;

    // 0x1807c6e7d: add rdi, r9
    rdi = t312;

    // 0x1807c6e80: mov rcx, rbx
    rcx = v7778;

    // 0x1807c6e83: sub rcx, rdi
    rcx = t313;

    // 0x1807c6e90: add r14, rcx
    r14 = t314;

    // 0x1807c6e93: imul r14, r11
    r14 = t315;

    // 0x1807c6ea4: seta sil
    rsi = t316;

    // 0x1807c6ea8: add r14, rdi
    r14 = t317;

    // 0x1807c6eb5: mov r11, qword ptr [rbp - 0x28]
    r11 = v7379;

    // 0x1807c6eb9: mov rdi, r11
    rdi = v7850;

    // 0x1807c6ebc: xor rdi, r9
    rdi = v7848;

    // 0x1807c6ec3: mov rcx, rdi
    rcx = v7861;

    // 0x1807c6eca: mov r8, rdi
    r8 = v7861;

    // 0x1807c6ee1: mov r15, r11
    r15 = v7850;

    // 0x1807c6ee4: xor r15, r10
    r15 = v7897;

    // 0x1807c6eeb: mov rcx, r15
    rcx = v7908;

    // 0x1807c6ef2: mov rdi, r15
    rdi = v7908;

    // 0x1807c6f14: mov r10, r11
    r10 = v7850;

    // 0x1807c6f17: xor r10, r9
    r10 = v7959;

    // 0x1807c6f1e: mov rcx, r10
    rcx = v7970;

    // 0x1807c6f25: mov r15, r10
    r15 = v7970;

    // 0x1807c6f53: mov r9d, r13d
    r9 = t318;

    // 0x1807c6f56: and r9b, sil
    r9 = t319;

    // 0x1807c6f63: sub r10, r14
    r10 = t320;

    // 0x1807c6f66: movzx r9d, r9b
    r9 = t321;

    // 0x1807c6f6e: imul r10, r9
    r10 = t322;

    // 0x1807c6f72: mov rbx, r10
    rbx = v8070;

    // 0x1807c6f78: mov rcx, qword ptr [rbp - 8]
    rcx = v7118;

    // 0x1807c6f8e: mov r10, r11
    r10 = v7850;

    // 0x1807c6f91: xor r10, r9
    r10 = v8098;

    // 0x1807c6f98: mov rcx, r10
    rcx = v8109;

    // 0x1807c6f9f: mov r15, r10
    r15 = v8109;

    // 0x1807c6fa9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7133;

    // 0x1807c6fd9: mov r10, rcx
    r10 = v8192;

    // 0x1807c6fea: mov rdx, r11
    rdx = v7850;

    // 0x1807c6fed: xor rdx, rax
    rdx = v8212;

    // 0x1807c6ff4: mov rcx, rdx
    rcx = v8223;

    // 0x1807c6ffb: mov r8, rdx
    r8 = v8223;

    // 0x1807c700f: mov rax, r8
    rax = v8263;

    // 0x1807c7012: sub rax, r14
    rax = t323;

    // 0x1807c7015: sub rax, rbx
    rax = t324;

    // 0x1807c7026: add r15, rax
    r15 = t325;

    // 0x1807c7033: mov rsi, r12
    rsi = v7239;

    // 0x1807c7036: xor rsi, rax
    rsi = t326;

    // 0x1807c7039: imul rsi, rax
    rsi = t327;

    // 0x1807c703d: mov rcx, rsi
    rcx = v8320;

    // 0x1807c7040: shr rcx, 0x3c
    rcx = t328;

    // 0x1807c7044: mov rdx, rsi
    rdx = v8320;

    // 0x1807c7047: shr rdx, 0x20
    rdx = t329;

    // 0x1807c704b: shr rdx, cl
    rdx = t330;

    // 0x1807c704e: xor rdx, rsi
    rdx = t331;

    // 0x1807c705b: mov r9, r12
    r9 = v7239;

    // 0x1807c705e: xor r9, rdi
    r9 = t332;

    // 0x1807c7061: imul r9, rdi
    r9 = t333;

    // 0x1807c7065: mov rcx, r9
    rcx = v8367;

    // 0x1807c7068: shr rcx, 0x3c
    rcx = t334;

    // 0x1807c706c: mov rsi, r9
    rsi = v8367;

    // 0x1807c706f: shr rsi, 0x20
    rsi = t335;

    // 0x1807c7073: shr rsi, cl
    rsi = t336;

    // 0x1807c7076: imul rdx, rax
    rdx = t337;

    // 0x1807c707a: xor rsi, r9
    rsi = t338;

    // 0x1807c707d: imul rsi, rdi
    rsi = t339;

    // 0x1807c7081: xor rsi, rdx
    rsi = t340;

    // 0x1807c708e: mov rdi, r12
    rdi = v7239;

    // 0x1807c7091: xor rdi, rax
    rdi = t341;

    // 0x1807c7094: imul rdi, rax
    rdi = t342;

    // 0x1807c7098: mov rcx, rdi
    rcx = v8429;

    // 0x1807c709b: shr rcx, 0x3c
    rcx = t343;

    // 0x1807c709f: mov r9, rdi
    r9 = v8429;

    // 0x1807c70a2: shr r9, 0x20
    r9 = t344;

    // 0x1807c70a6: shr r9, cl
    r9 = t345;

    // 0x1807c70b3: xor rcx, rsi
    rcx = t346;

    // 0x1807c70b6: xor r9, rdi
    r9 = t347;

    // 0x1807c70b9: imul r9, rax
    r9 = t348;

    // 0x1807c70bd: xor r9, rdx
    r9 = t349;

    // 0x1807c70ca: xor rax, r9
    rax = t350;

    // 0x1807c70d1: mov r9d, r13d
    r9 = t351;

    // 0x1807c70d4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6694;

    // 0x1807c70d8: and r9b, dil
    r9 = t352;

    // 0x1807c70db: lea rsi, [rbx + r15]
    rsi = v8074;

    // 0x1807c70df: add rsi, r14
    rsi = t353;

    // 0x1807c70ec: sub r11, rsi
    r11 = t354;

    // 0x1807c70ef: movzx r9d, r9b
    r9 = t355;

    // 0x1807c70f7: imul r11, r9
    r11 = t356;

    // 0x1807c70fb: or rax, rcx
    rax = t357;

    // 0x1807c70fe: sete al
    rax = t358;

    // 0x1807c7101: and al, dil
    rax = t359;

    // 0x1807c710e: mov r10, r12
    r10 = v7239;

    // 0x1807c7111: xor r10, r9
    r10 = t360;

    // 0x1807c7114: imul r10, r9
    r10 = t361;

    // 0x1807c7118: mov rcx, r10
    rcx = v8576;

    // 0x1807c711b: shr rcx, 0x3c
    rcx = t362;

    // 0x1807c711f: mov r13, r10
    r13 = v8576;

    // 0x1807c7122: shr r13, 0x20
    r13 = t363;

    // 0x1807c7126: shr r13, cl
    r13 = t364;

    // 0x1807c7129: xor r13, r10
    r13 = t365;

    // 0x1807c712c: imul r13, r9
    r13 = t366;

    // 0x1807c7130: xor r13, rdx
    r13 = t367;

    // 0x1807c7143: sete r10b
    r10 = t368;

    // 0x1807c7147: movzx eax, al
    rax = t369;

    // 0x1807c714a: and r10d, eax
    r10 = t370;

    // 0x1807c7157: mov r13, r12
    r13 = v7239;

    // 0x1807c715a: xor r13, rdi
    r13 = t371;

    // 0x1807c715d: imul r13, rdi
    r13 = t372;

    // 0x1807c7161: mov rcx, r13
    rcx = v8665;

    // 0x1807c7164: shr rcx, 0x3c
    rcx = t373;

    // 0x1807c7168: mov rax, r13
    rax = v8665;

    // 0x1807c716b: shr rax, 0x20
    rax = t374;

    // 0x1807c716f: shr rax, cl
    rax = t375;

    // 0x1807c7172: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7366;

    // 0x1807c7176: mov rcx, rbx
    rcx = v8694;

    // 0x1807c7179: sub rcx, r12
    rcx = t376;

    // 0x1807c717c: mov r9, r10
    r9 = v8647;

    // 0x1807c717f: or r9, qword ptr [rbp - 8]
    r9 = t377;

    // 0x1807c7183: imul rcx, r9
    rcx = t378;

    // 0x1807c7187: add rcx, r12
    rcx = t379;

    // 0x1807c718a: xor rax, r13
    rax = t380;

    // 0x1807c718d: imul rax, rdi
    rax = t381;

    // 0x1807c7191: xor rax, rdx
    rax = t382;

    // 0x1807c719e: mov r12, qword ptr [rbp - 0x20]
    r12 = v6664;

    // 0x1807c71a2: xor rdi, r12
    rdi = t383;

    // 0x1807c71a5: mov r13, qword ptr [rbp - 0x30]
    r13 = v7327;

    // 0x1807c71a9: mov rdx, r13
    rdx = v8756;

    // 0x1807c71ac: sub rdx, rdi
    rdx = t384;

    // 0x1807c71af: add rdx, rax
    rdx = t385;

    // 0x1807c71b2: sub rax, r14
    rax = t386;

    // 0x1807c71b5: sub rax, qword ptr [rbp - 0x38]
    rax = t387;

    // 0x1807c71b9: sub rax, r15
    rax = v8784;

    // 0x1807c71bc: sub rax, r11
    rax = t388;

    // 0x1807c71c9: add r14, rax
    r14 = t389;

    // 0x1807c71cc: add rsi, r13
    rsi = t390;

    // 0x1807c71cf: add rsi, r11
    rsi = t391;

    // 0x1807c71d2: imul r14, r10
    r14 = t392;

    // 0x1807c71d6: add rsi, r14
    rsi = t393;

    // 0x1807c71e3: xor rax, r12
    rax = t394;

    // 0x1807c71e6: mov r13, qword ptr [rbp - 0x68]
    r13 = v7340;

    // 0x1807c71ea: sub rax, r13
    rax = t395;

    // 0x1807c71f7: add r14, rax
    r14 = t396;

    // 0x1807c7204: lea rax, [r11 + rsi]
    rax = t397;

    // 0x1807c7208: add rax, 0xb863
    rax = t398;

    // 0x1807c720e: mov r15, qword ptr [rbp - 0x70]
    r15 = v7237;

    // 0x1807c7215: imul r14, r9
    r14 = t399;

    // 0x1807c7219: add r14, r13
    r14 = t400;

    // 0x1807c7220: mov rsi, r13
    rsi = v8855;

    // 0x1807c7223: sub rsi, rbx
    rsi = t401;

    // 0x1807c7226: imul rsi, r9
    rsi = t402;

    // 0x1807c722a: add rsi, rbx
    rsi = t403;

    // 0x1807c7238: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7379;

    // 0x1807c723c: sub rbx, rcx
    rbx = v8694;

    // 0x1807c723f: imul rbx, r9
    rbx = t404;

    // 0x1807c7243: add rbx, rcx
    rbx = v8977;

    // 0x1807c724d: mov rcx, r13
    rcx = v8855;

    // 0x1807c7250: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7392;

    // 0x1807c7254: sub rcx, rsi
    rcx = v9000;

    // 0x1807c7257: imul rcx, r9
    rcx = t405;

    // 0x1807c725b: add rcx, rsi
    rcx = v9012;

    // 0x1807c726f: xor rsi, r12
    rsi = t406;

    // 0x1807c7272: sub rsi, rdi
    rsi = t407;

    // 0x1807c727f: add rcx, rsi
    rcx = t408;

    // 0x1807c728c: add r9, qword ptr [rbp - 0x58]
    r9 = t409;

    // 0x1807c7290: mov r12, qword ptr [rbp - 0x50]
    r12 = v7749;

    // 0x1807c7294: imul r9, r12
    r9 = t410;

    // 0x1807c729f: sub rbx, r9
    rbx = t411;

    // 0x1807c72a2: mov r13, qword ptr [rbp - 0x40]
    r13 = v8057;

    // 0x1807c72a6: imul rbx, r13
    rbx = t412;

    // 0x1807c72aa: sub r8, r9
    r8 = t413;

    // 0x1807c72ad: sub r8, rbx
    r8 = t414;

    // 0x1807c72ba: add r14, r8
    r14 = t415;

    // 0x1807c72bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8192;

    // 0x1807c72c5: or rsi, r13
    rsi = v9088;

    // 0x1807c72c8: imul rcx, rsi
    rcx = t416;

    // 0x1807c72cc: sub rdx, rcx
    rdx = t417;

    // 0x1807c72d9: add r8, rdx
    r8 = t418;

    // 0x1807c72dc: add rcx, rdi
    rcx = t419;

    // 0x1807c72e9: add rdx, rcx
    rdx = t420;

    // 0x1807c72ec: imul r8, r10
    r8 = t421;

    // 0x1807c72f0: add rdx, r8
    rdx = t422;

    // 0x1807c72fa: mov r8, qword ptr [rbp - 0x80]
    r8 = v7353;

    // 0x1807c72fe: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7327;

    // 0x1807c7302: add rcx, r8
    rcx = t423;

    // 0x1807c7305: add rcx, r9
    rcx = t424;

    // 0x1807c7308: add rcx, rbx
    rcx = t425;

    // 0x1807c730b: mov rdx, rcx
    rdx = v9216;

    // 0x1807c7318: add rcx, rdx
    rcx = t426;

    // 0x1807c731b: add rcx, r14
    rcx = v9228;

    // 0x1807c7325: mov rdx, r12
    rdx = v9072;

    // 0x1807c7328: or rdx, qword ptr [rbp - 0x18]
    rdx = t427;

    // 0x1807c7336: imul rcx, rdx
    rcx = t428;

    // 0x1807c734b: imul rdi, rdx
    rdi = t429;

    // 0x1807c7359: add rdx, rdi
    rdx = t430;

    // 0x1807c735c: imul rdx, rsi
    rdx = t431;

    // 0x1807c7360: sub rdi, rdx
    rdi = t432;

    // 0x1807c736d: add rsi, rdi
    rsi = t433;

    // 0x1807c7370: imul rsi, qword ptr [rbp - 8]
    rsi = t434;

    // 0x1807c7375: sub rdi, rsi
    rdi = t435;

    // 0x1807c7378: add rdi, r11
    rdi = t436;

    // 0x1807c737b: imul rdi, r10
    rdi = t437;

    // 0x1807c737f: add rcx, r8
    rcx = t438;

    // 0x1807c7382: add rcx, rdx
    rcx = t439;

    // 0x1807c7385: add rcx, rsi
    rcx = t440;

    // 0x1807c7388: add rcx, rdi
    rcx = t441;

    // 0x1807c7395: add rdx, rcx
    rdx = t442;

    // 0x1807c7398: add rdx, rax
    rdx = t443;

    // 0x1807c739b: mov r12, r15
    r12 = v8887;

    // 0x1807c73a5: pop rbp
    rbp = v5519;

    // 0x1803e1314: mov rsp, r12
    rsp = v9390;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8904;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8937;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8719;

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
    rax = v8981;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9016;

    // 0x1802131cc: mov r14d, r9d
    r14 = t444;

    // 0x1802131cf: mov r15, r8
    r15 = v9424;

    // 0x1802131d2: mov rbx, rdx
    rbx = v9434;

    // 0x1802131d5: mov r13, rcx
    r13 = v9432;

    // 0x1802131d8: mov r12, qword ptr [rsp + 0x5b8]
    r12 = v7239;

    // 0x1802131e0: mov r8, qword ptr [rsp + 0x5b0]
    r8 = v7407;

    // 0x1802131f2: mov rdx, r15
    rdx = v9603;

    // 0x1802131f5: imul rdx, rax
    rdx = t445;

    // 0x1802131f9: mov rsi, rdx
    rsi = v9617;

    // 0x1802131fc: shr rsi, 0x20
    rsi = t446;

    // 0x180213200: mov rcx, rdx
    rcx = v9617;

    // 0x180213203: shr rcx, 0x3c
    rcx = t447;

    // 0x180213207: shr rsi, cl
    rsi = t448;

    // 0x18021320a: xor rsi, rdx
    rsi = t449;

    // 0x18021320d: imul rsi, rax
    rsi = t450;

    // 0x180213211: xor rsi, r15
    rsi = t451;

    // 0x1802136aa: imul rax, rsi
    rax = t452;

    // 0x1802136b5: neg rax
    rax = t453;

    // 0x1802136c2: imul rdx, rsi
    rdx = t454;

    // 0x1802136c6: xor rdx, qword ptr [rcx + rax]
    rdx = v9690;

    // 0x1802136d4: xor rax, rdx
    rax = t455;

    // 0x1802136e1: imul rcx, rsi
    rcx = t456;

    // 0x1802136ef: xor r10, rcx
    r10 = t457;

    // 0x1802136f2: imul r10, rax
    r10 = t458;

    // 0x1802136fb: mov rcx, rbx
    rcx = v9605;

    // 0x1802136fe: mov rdx, r12
    rdx = v9609;

    // 0x180213701: mov r8, r13
    r8 = v9607;

    // 0x180213704: mov r9d, r14d
    r9 = t444;

    // 0x180213707: call r10
    rsp = 0x7fff001fea20;

    // 0x18039c86b: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x18039c870;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t466;
    *(uint8_t*)0x7fff001fee7e = t467;
    *(uint8_t*)0x7fff001fee7d = t468;
    *(uint8_t*)0x7fff001fee7c = t469;
    *(uint8_t*)0x7fff001fee7b = t470;
    *(uint8_t*)0x7fff001fee7a = t471;
    *(uint8_t*)0x7fff001fee79 = t472;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t480;
    *(uint8_t*)0x7fff001feebe = t481;
    *(uint8_t*)0x7fff001feebd = t482;
    *(uint8_t*)0x7fff001feebc = t483;
    *(uint8_t*)0x7fff001feebb = t484;
    *(uint8_t*)0x7fff001feeba = t485;
    *(uint8_t*)0x7fff001feeb9 = t486;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t487;
    *(uint8_t*)0x7fff001feec6 = t488;
    *(uint8_t*)0x7fff001feec5 = t489;
    *(uint8_t*)0x7fff001feec4 = t490;
    *(uint8_t*)0x7fff001feec3 = t491;
    *(uint8_t*)0x7fff001feec2 = t492;
    *(uint8_t*)0x7fff001feec1 = t493;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t494;
    *(uint8_t*)0x7fff001feee6 = t495;
    *(uint8_t*)0x7fff001feee5 = t496;
    *(uint8_t*)0x7fff001feee4 = t497;
    *(uint8_t*)0x7fff001feee3 = t498;
    *(uint8_t*)0x7fff001feee2 = t499;
    *(uint8_t*)0x7fff001feee1 = t500;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t501;
    *(uint8_t*)0x7fff001feefe = t502;
    *(uint8_t*)0x7fff001feefd = t503;
    *(uint8_t*)0x7fff001feefc = t504;
    *(uint8_t*)0x7fff001feefb = t505;
    *(uint8_t*)0x7fff001feefa = t506;
    *(uint8_t*)0x7fff001feef9 = t507;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t508;
    *(uint8_t*)0x7fff001fef0e = t509;
    *(uint8_t*)0x7fff001fef0d = t510;
    *(uint8_t*)0x7fff001fef0c = t511;
    *(uint8_t*)0x7fff001fef0b = t512;
    *(uint8_t*)0x7fff001fef0a = t513;
    *(uint8_t*)0x7fff001fef09 = t514;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t515;
    *(uint8_t*)0x7fff001fef36 = t516;
    *(uint8_t*)0x7fff001fef35 = t517;
    *(uint8_t*)0x7fff001fef34 = t518;
    *(uint8_t*)0x7fff001fef33 = t519;
    *(uint8_t*)0x7fff001fef32 = t520;
    *(uint8_t*)0x7fff001fef31 = t521;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t522;
    *(uint8_t*)0x7fff001fef66 = t523;
    *(uint8_t*)0x7fff001fef65 = t524;
    *(uint8_t*)0x7fff001fef64 = t525;
    *(uint8_t*)0x7fff001fef63 = t526;
    *(uint8_t*)0x7fff001fef62 = t527;
    *(uint8_t*)0x7fff001fef61 = t528;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t529;
    *(uint8_t*)0x7fff001fef7e = t530;
    *(uint8_t*)0x7fff001fef7d = t531;
    *(uint8_t*)0x7fff001fef7c = t532;
    *(uint8_t*)0x7fff001fef7b = t533;
    *(uint8_t*)0x7fff001fef7a = t534;
    *(uint8_t*)0x7fff001fef79 = t535;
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
    *(uint8_t*)0x7fff001fefbf = t536;
    *(uint8_t*)0x7fff001fefbe = t537;
    *(uint8_t*)0x7fff001fefbd = t538;
    *(uint8_t*)0x7fff001fefbc = t539;
    *(uint8_t*)0x7fff001fefbb = t540;
    *(uint8_t*)0x7fff001fefba = t541;
    *(uint8_t*)0x7fff001fefb9 = t542;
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

    // 0x18039c87a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011f956: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011f967: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807c6a99: push rbp
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807c6abc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x1807c6acc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7637ffd0f1880ea;

    // 0x1807c6b31: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x1807c6c4f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x1807c6c62: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3250;

    // 0x1807c6c6a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3265;

    // 0x1807c6caf: cmp r14, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x1807c6cc1: and r9d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1807c6cd8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc068fda1771ff60;

    // 0x1807c6d03: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3369;

    // 0x1807c6d0a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3459;

    // 0x1807c6d12: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t545;
    *(uint8_t*)0x7fff001fedce = t546;
    *(uint8_t*)0x7fff001fedcd = t547;
    *(uint8_t*)0x7fff001fedcc = t548;
    *(uint8_t*)0x7fff001fedcb = t549;
    *(uint8_t*)0x7fff001fedca = t550;
    *(uint8_t*)0x7fff001fedc9 = t551;
    *(uint64_t*)0x7fff001fedc8 = v3472;

    // 0x1807c6d1a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3485;

    // 0x1807c6d22: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t552;
    *(uint8_t*)0x7fff001fedd6 = t553;
    *(uint8_t*)0x7fff001fedd5 = t554;
    *(uint8_t*)0x7fff001fedd4 = t555;
    *(uint8_t*)0x7fff001fedd3 = t556;
    *(uint8_t*)0x7fff001fedd2 = t557;
    *(uint8_t*)0x7fff001fedd1 = t558;
    *(uint64_t*)0x7fff001fedd0 = v3498;

    // 0x1807c6d2d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3511;

    // 0x1807c6d38: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3524;

    // 0x1807c6d4b: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001feda8 = v3541;

    // 0x1807c6dda: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3710;

    // 0x1807c6e35: cmp r15, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x1807c6e3f: movzx r8d, bl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x1807c6e68: and r11d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1807c6e6b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v3877;

    // 0x1807c6e79: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v3906;

    // 0x1807c6ea1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf2bc2a518dcde38e;

    // 0x1807c6f6a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4182;

    // 0x1807c6f7c: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001fedaf = t577;
    *(uint8_t*)0x7fff001fedae = t578;
    *(uint8_t*)0x7fff001fedad = t579;
    *(uint8_t*)0x7fff001fedac = t580;
    *(uint8_t*)0x7fff001fedab = t581;
    *(uint8_t*)0x7fff001fedaa = t582;
    *(uint8_t*)0x7fff001feda9 = t583;
    *(uint64_t*)0x7fff001feda8 = v3371;

    // 0x1807c6fad: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001feda8 = v3539;

    // 0x1807c6fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda9a96f6fe33224c;

    // 0x1807c6fdc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4317;

    // 0x1807c7018: mov qword ptr [rbp - 0x38], rbx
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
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

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t620;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = v2075;
    *(uint8_t*)0x7fff001fee06 = v2076;
    *(uint8_t*)0x7fff001fee05 = v2077;
    *(uint8_t*)0x7fff001fee04 = v2078;
    *(uint8_t*)0x7fff001fee03 = v2079;
    *(uint8_t*)0x7fff001fee02 = v2080;
    *(uint8_t*)0x7fff001fee01 = v2081;
    *(uint8_t*)0x7fff001fedff = v5009;
    *(uint8_t*)0x7fff001fedfe = v5010;
    *(uint8_t*)0x7fff001fedfd = v5011;
    *(uint8_t*)0x7fff001fedfc = v5012;
    *(uint8_t*)0x7fff001fedfb = v5013;
    *(uint8_t*)0x7fff001fedfa = v5014;
    *(uint8_t*)0x7fff001fedf9 = v5015;
    *(uint128_t*)0x7fff001fedf8 = v5556;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t621;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v5032;
    *(uint8_t*)0x7fff001fee36 = v5033;
    *(uint8_t*)0x7fff001fee35 = v5034;
    *(uint8_t*)0x7fff001fee34 = v5035;
    *(uint8_t*)0x7fff001fee33 = v5036;
    *(uint8_t*)0x7fff001fee32 = v5037;
    *(uint8_t*)0x7fff001fee31 = v5038;
    *(uint8_t*)0x7fff001fee2f = v2146;
    *(uint8_t*)0x7fff001fee2e = v2147;
    *(uint8_t*)0x7fff001fee2d = v2148;
    *(uint8_t*)0x7fff001fee2c = v2149;
    *(uint8_t*)0x7fff001fee2b = v2150;
    *(uint8_t*)0x7fff001fee2a = v2151;
    *(uint8_t*)0x7fff001fee29 = v2152;
    *(uint128_t*)0x7fff001fee28 = v5671;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x7f;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xb6;
    *(uint128_t*)0x7fff001fee48 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t622;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v5065;
    *(uint8_t*)0x7fff001fee76 = v5066;
    *(uint8_t*)0x7fff001fee75 = v5067;
    *(uint8_t*)0x7fff001fee74 = v5068;
    *(uint8_t*)0x7fff001fee73 = v5069;
    *(uint8_t*)0x7fff001fee72 = v5070;
    *(uint8_t*)0x7fff001fee71 = v5071;
    *(uint8_t*)0x7fff001fee6f = v2275;
    *(uint8_t*)0x7fff001fee6e = v2276;
    *(uint8_t*)0x7fff001fee6d = v2277;
    *(uint8_t*)0x7fff001fee6c = v2278;
    *(uint8_t*)0x7fff001fee6b = v2279;
    *(uint8_t*)0x7fff001fee6a = v2280;
    *(uint8_t*)0x7fff001fee69 = v2281;
    *(uint128_t*)0x7fff001fee68 = v5824;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t623;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v2316;
    *(uint8_t*)0x7fff001fee86 = v2317;
    *(uint8_t*)0x7fff001fee85 = v2318;
    *(uint8_t*)0x7fff001fee84 = v2319;
    *(uint8_t*)0x7fff001fee83 = v2320;
    *(uint8_t*)0x7fff001fee82 = v2321;
    *(uint8_t*)0x7fff001fee81 = v2322;
    *(uint8_t*)0x7fff001fee7f = v5076;
    *(uint8_t*)0x7fff001fee7e = v5077;
    *(uint8_t*)0x7fff001fee7d = v5078;
    *(uint8_t*)0x7fff001fee7c = v5079;
    *(uint8_t*)0x7fff001fee7b = v5080;
    *(uint8_t*)0x7fff001fee7a = v5081;
    *(uint8_t*)0x7fff001fee79 = v5082;
    *(uint128_t*)0x7fff001fee78 = v5863;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t624;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = v2365;
    *(uint8_t*)0x7fff001feea6 = v2366;
    *(uint8_t*)0x7fff001feea5 = v2367;
    *(uint8_t*)0x7fff001feea4 = v2368;
    *(uint8_t*)0x7fff001feea3 = v2369;
    *(uint8_t*)0x7fff001feea2 = v2370;
    *(uint8_t*)0x7fff001feea1 = v2371;
    *(uint8_t*)0x7fff001feea0 = v2372;
    *(uint8_t*)0x7fff001fee9f = v2346;
    *(uint8_t*)0x7fff001fee9e = v2347;
    *(uint8_t*)0x7fff001fee9d = v2348;
    *(uint8_t*)0x7fff001fee9c = v2349;
    *(uint8_t*)0x7fff001fee9b = v2350;
    *(uint8_t*)0x7fff001fee9a = v2351;
    *(uint8_t*)0x7fff001fee99 = v2352;
    *(uint128_t*)0x7fff001fee98 = v5940;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t625;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2376;
    *(uint8_t*)0x7fff001feeb6 = v2377;
    *(uint8_t*)0x7fff001feeb5 = v2378;
    *(uint8_t*)0x7fff001feeb4 = v2379;
    *(uint8_t*)0x7fff001feeb3 = v2380;
    *(uint8_t*)0x7fff001feeb2 = v2381;
    *(uint8_t*)0x7fff001feeb1 = v2382;
    *(uint8_t*)0x7fff001feeb0 = v2383;
    *(uint8_t*)0x7fff001feeaf = v2357;
    *(uint8_t*)0x7fff001feeae = v2358;
    *(uint8_t*)0x7fff001feead = v2359;
    *(uint8_t*)0x7fff001feeac = v2360;
    *(uint8_t*)0x7fff001feeab = v2361;
    *(uint8_t*)0x7fff001feeaa = v2362;
    *(uint8_t*)0x7fff001feea9 = v2363;
    *(uint128_t*)0x7fff001feea8 = v5979;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2415;
    *(uint8_t*)0x7fff001feec6 = v2416;
    *(uint8_t*)0x7fff001feec5 = v2417;
    *(uint8_t*)0x7fff001feec4 = v2418;
    *(uint8_t*)0x7fff001feec3 = v2419;
    *(uint8_t*)0x7fff001feec2 = v2420;
    *(uint8_t*)0x7fff001feec1 = v2421;
    *(uint8_t*)0x7fff001feebf = v2401;
    *(uint8_t*)0x7fff001feebe = v2402;
    *(uint8_t*)0x7fff001feebd = v2403;
    *(uint8_t*)0x7fff001feebc = v2404;
    *(uint8_t*)0x7fff001feebb = v2405;
    *(uint8_t*)0x7fff001feeba = v2406;
    *(uint8_t*)0x7fff001feeb9 = v2407;
    *(uint128_t*)0x7fff001feeb8 = v6018;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t627;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v2475;
    *(uint8_t*)0x7fff001feef6 = v2476;
    *(uint8_t*)0x7fff001feef5 = v2477;
    *(uint8_t*)0x7fff001feef4 = v2478;
    *(uint8_t*)0x7fff001feef3 = v2479;
    *(uint8_t*)0x7fff001feef2 = v2480;
    *(uint8_t*)0x7fff001feef1 = v2481;
    *(uint8_t*)0x7fff001feef0 = v2482;
    *(uint8_t*)0x7fff001feeef = v2464;
    *(uint8_t*)0x7fff001feeee = v2465;
    *(uint8_t*)0x7fff001feeed = v2466;
    *(uint8_t*)0x7fff001feeec = v2467;
    *(uint8_t*)0x7fff001feeeb = v2468;
    *(uint8_t*)0x7fff001feeea = v2469;
    *(uint8_t*)0x7fff001feee9 = v2470;
    *(uint128_t*)0x7fff001feee8 = v6133;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t628;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v2543;
    *(uint8_t*)0x7fff001fef26 = v2544;
    *(uint8_t*)0x7fff001fef25 = v2545;
    *(uint8_t*)0x7fff001fef24 = v2546;
    *(uint8_t*)0x7fff001fef23 = v2547;
    *(uint8_t*)0x7fff001fef22 = v2548;
    *(uint8_t*)0x7fff001fef21 = v2549;
    *(uint8_t*)0x7fff001fef1f = v2524;
    *(uint8_t*)0x7fff001fef1e = v2525;
    *(uint8_t*)0x7fff001fef1d = v2526;
    *(uint8_t*)0x7fff001fef1c = v2527;
    *(uint8_t*)0x7fff001fef1b = v2528;
    *(uint8_t*)0x7fff001fef1a = v2529;
    *(uint8_t*)0x7fff001fef19 = v2530;
    *(uint128_t*)0x7fff001fef18 = v6248;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t629;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v2554;
    *(uint8_t*)0x7fff001fef36 = v2555;
    *(uint8_t*)0x7fff001fef35 = v2556;
    *(uint8_t*)0x7fff001fef34 = v2557;
    *(uint8_t*)0x7fff001fef33 = v2558;
    *(uint8_t*)0x7fff001fef32 = v2559;
    *(uint8_t*)0x7fff001fef31 = v2560;
    *(uint8_t*)0x7fff001fef2f = v2535;
    *(uint8_t*)0x7fff001fef2e = v2536;
    *(uint8_t*)0x7fff001fef2d = v2537;
    *(uint8_t*)0x7fff001fef2c = v2538;
    *(uint8_t*)0x7fff001fef2b = v2539;
    *(uint8_t*)0x7fff001fef2a = v2540;
    *(uint8_t*)0x7fff001fef29 = v2541;
    *(uint128_t*)0x7fff001fef28 = v6287;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t630;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v2633;
    *(uint8_t*)0x7fff001fef76 = v2634;
    *(uint8_t*)0x7fff001fef75 = v2635;
    *(uint8_t*)0x7fff001fef74 = v2636;
    *(uint8_t*)0x7fff001fef73 = v2637;
    *(uint8_t*)0x7fff001fef72 = v2638;
    *(uint8_t*)0x7fff001fef71 = v2639;
    *(uint8_t*)0x7fff001fef6f = v5109;
    *(uint8_t*)0x7fff001fef6e = v5110;
    *(uint8_t*)0x7fff001fef6d = v5111;
    *(uint8_t*)0x7fff001fef6c = v5112;
    *(uint8_t*)0x7fff001fef6b = v5113;
    *(uint8_t*)0x7fff001fef6a = v5114;
    *(uint8_t*)0x7fff001fef69 = v5115;
    *(uint128_t*)0x7fff001fef68 = v6440;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef88 = 0xffffffffffffffb80000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7001: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedff = t631;
    *(uint8_t*)0x7fff001fedfe = t632;
    *(uint8_t*)0x7fff001fedfd = t633;
    *(uint8_t*)0x7fff001fedfc = t634;
    *(uint8_t*)0x7fff001fedfb = t635;
    *(uint8_t*)0x7fff001fedfa = t636;
    *(uint8_t*)0x7fff001fedf9 = t637;
    *(uint64_t*)0x7fff001fedf8 = v6578;

    // 0x1814a7012: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef97 = t638;
    *(uint8_t*)0x7fff001fef96 = t639;
    *(uint8_t*)0x7fff001fef95 = t640;
    *(uint8_t*)0x7fff001fef94 = t641;
    *(uint8_t*)0x7fff001fef93 = t642;
    *(uint8_t*)0x7fff001fef92 = t643;
    *(uint8_t*)0x7fff001fef91 = t644;
    *(uint64_t*)0x7fff001fef90 = v6599;

    // 0x1807c6a99: push rbp
    *(uint8_t*)0x7fff001fede7 = t645;
    *(uint8_t*)0x7fff001fede6 = t646;
    *(uint8_t*)0x7fff001fede5 = t647;
    *(uint8_t*)0x7fff001fede4 = t648;
    *(uint8_t*)0x7fff001fede3 = t649;
    *(uint8_t*)0x7fff001fede2 = t650;
    *(uint8_t*)0x7fff001fede1 = t651;
    *(uint64_t*)0x7fff001fede0 = v5519;

    // 0x1807c6abc: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v6664;

    // 0x1807c6acc: cmp r9, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x1807c6b31: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fedcf = t660;
    *(uint8_t*)0x7fff001fedce = t661;
    *(uint8_t*)0x7fff001fedcd = t662;
    *(uint8_t*)0x7fff001fedcc = t663;
    *(uint8_t*)0x7fff001fedcb = t664;
    *(uint8_t*)0x7fff001fedca = t665;
    *(uint8_t*)0x7fff001fedc9 = t666;
    *(uint64_t*)0x7fff001fedc8 = v6771;

    // 0x1807c6c4f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6694;

    // 0x1807c6c62: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001feddf = t667;
    *(uint8_t*)0x7fff001fedde = t668;
    *(uint8_t*)0x7fff001feddd = t669;
    *(uint8_t*)0x7fff001feddc = t670;
    *(uint8_t*)0x7fff001feddb = t671;
    *(uint8_t*)0x7fff001fedda = t672;
    *(uint8_t*)0x7fff001fedd9 = t673;
    *(uint64_t*)0x7fff001fedd8 = v7118;

    // 0x1807c6c6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fedd7 = t674;
    *(uint8_t*)0x7fff001fedd6 = t675;
    *(uint8_t*)0x7fff001fedd5 = t676;
    *(uint8_t*)0x7fff001fedd4 = t677;
    *(uint8_t*)0x7fff001fedd3 = t678;
    *(uint8_t*)0x7fff001fedd2 = t679;
    *(uint8_t*)0x7fff001fedd1 = t680;
    *(uint64_t*)0x7fff001fedd0 = v7133;

    // 0x1807c6caf: cmp r14, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x1807c6cc1: and r9d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x1807c6cd8: cmp r13, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x1807c6d03: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v7237;

    // 0x1807c6d0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fedb7 = t684;
    *(uint8_t*)0x7fff001fedb6 = t685;
    *(uint8_t*)0x7fff001fedb5 = t686;
    *(uint8_t*)0x7fff001fedb4 = t687;
    *(uint8_t*)0x7fff001fedb3 = t688;
    *(uint8_t*)0x7fff001fedb2 = t689;
    *(uint8_t*)0x7fff001fedb1 = t690;
    *(uint64_t*)0x7fff001fedb0 = v7327;

    // 0x1807c6d12: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed7f = t691;
    *(uint8_t*)0x7fff001fed7e = t692;
    *(uint8_t*)0x7fff001fed7d = t693;
    *(uint8_t*)0x7fff001fed7c = t694;
    *(uint8_t*)0x7fff001fed7b = t695;
    *(uint8_t*)0x7fff001fed7a = t696;
    *(uint8_t*)0x7fff001fed79 = t697;
    *(uint64_t*)0x7fff001fed78 = v7340;

    // 0x1807c6d1a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v7353;

    // 0x1807c6d22: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fed87 = t698;
    *(uint8_t*)0x7fff001fed86 = t699;
    *(uint8_t*)0x7fff001fed85 = t700;
    *(uint8_t*)0x7fff001fed84 = t701;
    *(uint8_t*)0x7fff001fed83 = t702;
    *(uint8_t*)0x7fff001fed82 = t703;
    *(uint8_t*)0x7fff001fed81 = t704;
    *(uint64_t*)0x7fff001fed80 = v7366;

    // 0x1807c6d2d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7379;

    // 0x1807c6d38: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7392;

    // 0x1807c6d4b: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fefff = t705;
    *(uint8_t*)0x7fff001feffe = t706;
    *(uint8_t*)0x7fff001feffd = t707;
    *(uint8_t*)0x7fff001feffc = t708;
    *(uint8_t*)0x7fff001feffb = t709;
    *(uint8_t*)0x7fff001feffa = t710;
    *(uint8_t*)0x7fff001feff9 = t711;
    *(uint64_t*)0x7fff001feff8 = v7409;

    // 0x1807c6dd1: mov edi, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c6dd4: and edi, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1807c6dd6: movzx r10d, dil
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x1807c6dda: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fedcf = t716;
    *(uint8_t*)0x7fff001fedce = t717;
    *(uint8_t*)0x7fff001fedcd = t718;
    *(uint8_t*)0x7fff001fedcc = t719;
    *(uint8_t*)0x7fff001fedcb = t720;
    *(uint8_t*)0x7fff001fedca = t721;
    *(uint8_t*)0x7fff001fedc9 = t722;
    *(uint64_t*)0x7fff001fedc8 = v7582;

    // 0x1807c6e35: cmp r15, rcx
    *(bytes<0>*)<sym> = t723;

    // 0x1807c6e3f: movzx r8d, bl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x1807c6e68: and r11d, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x1807c6e6b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fed97 = t727;
    *(uint8_t*)0x7fff001fed96 = t728;
    *(uint8_t*)0x7fff001fed95 = t729;
    *(uint8_t*)0x7fff001fed94 = t730;
    *(uint8_t*)0x7fff001fed93 = t731;
    *(uint8_t*)0x7fff001fed92 = t732;
    *(uint8_t*)0x7fff001fed91 = t733;
    *(uint64_t*)0x7fff001fed90 = v7749;

    // 0x1807c6e79: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001fed8f = t734;
    *(uint8_t*)0x7fff001fed8e = t735;
    *(uint8_t*)0x7fff001fed8d = t736;
    *(uint8_t*)0x7fff001fed8c = t737;
    *(uint8_t*)0x7fff001fed8b = t738;
    *(uint8_t*)0x7fff001fed8a = t739;
    *(uint8_t*)0x7fff001fed89 = t740;
    *(uint64_t*)0x7fff001fed88 = v7778;

    // 0x1807c6ea1: cmp r13, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x1807c6f53: mov r9d, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c6f66: movzx r9d, r9b
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x1807c6f6a: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001feda7 = t744;
    *(uint8_t*)0x7fff001feda6 = t745;
    *(uint8_t*)0x7fff001feda5 = t746;
    *(uint8_t*)0x7fff001feda4 = t747;
    *(uint8_t*)0x7fff001feda3 = t748;
    *(uint8_t*)0x7fff001feda2 = t749;
    *(uint8_t*)0x7fff001feda1 = t750;
    *(uint64_t*)0x7fff001feda0 = v8057;

    // 0x1807c6f7c: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v7239;

    // 0x1807c6fad: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7407;

    // 0x1807c6fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda9a96f6fe33224c;

    // 0x1807c6fdc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8192;

    // 0x1807c7018: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedaf = t758;
    *(uint8_t*)0x7fff001fedae = t759;
    *(uint8_t*)0x7fff001fedad = t760;
    *(uint8_t*)0x7fff001fedac = t761;
    *(uint8_t*)0x7fff001fedab = t762;
    *(uint8_t*)0x7fff001fedaa = t763;
    *(uint8_t*)0x7fff001feda9 = t764;
    *(uint64_t*)0x7fff001feda8 = v8074;

    // 0x1807c70d1: mov r9d, r13d
    *(bytes<0>*)<sym> = t712;

    // 0x1807c70ef: movzx r9d, r9b
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x1807c70f3: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001feddf = t767;
    *(uint8_t*)0x7fff001fedde = t768;
    *(uint8_t*)0x7fff001feddd = t769;
    *(uint8_t*)0x7fff001feddc = t770;
    *(uint8_t*)0x7fff001feddb = t771;
    *(uint8_t*)0x7fff001fedda = t772;
    *(uint8_t*)0x7fff001fedd9 = t773;
    *(uint64_t*)0x7fff001fedd8 = v8532;

    // 0x1807c7140: cmp r13, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x1807c7147: movzx eax, al
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x1807c714a: and r10d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1807c7212: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fedff = t778;
    *(uint8_t*)0x7fff001fedfe = t779;
    *(uint8_t*)0x7fff001fedfd = t780;
    *(uint8_t*)0x7fff001fedfc = t781;
    *(uint8_t*)0x7fff001fedfb = t782;
    *(uint8_t*)0x7fff001fedfa = t783;
    *(uint8_t*)0x7fff001fedf9 = t784;
    *(uint64_t*)0x7fff001fedf8 = v8879;

    // 0x1807c721c: mov qword ptr [r15 + 0x38], r14
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v8904;

    // 0x1807c722d: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v8937;

    // 0x1807c7231: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001fee7f = t799;
    *(uint8_t*)0x7fff001fee7e = t800;
    *(uint8_t*)0x7fff001fee7d = t801;
    *(uint8_t*)0x7fff001fee7c = t802;
    *(uint8_t*)0x7fff001fee7b = t803;
    *(uint8_t*)0x7fff001fee7a = t804;
    *(uint8_t*)0x7fff001fee79 = t805;
    *(uint64_t*)0x7fff001fee78 = v8719;

    // 0x1807c7246: mov qword ptr [r15 + 0x170], rbx
    *(uint8_t*)0x7fff001fef6f = t806;
    *(uint8_t*)0x7fff001fef6e = t807;
    *(uint8_t*)0x7fff001fef6d = t808;
    *(uint8_t*)0x7fff001fef6c = t809;
    *(uint8_t*)0x7fff001fef6b = t810;
    *(uint8_t*)0x7fff001fef6a = t811;
    *(uint8_t*)0x7fff001fef69 = t812;
    *(uint64_t*)0x7fff001fef68 = v8981;

    // 0x1807c725e: mov qword ptr [r15 + 0x190], rcx
    *(uint8_t*)0x7fff001fef8f = t813;
    *(uint8_t*)0x7fff001fef8e = t814;
    *(uint8_t*)0x7fff001fef8d = t815;
    *(uint8_t*)0x7fff001fef8c = t816;
    *(uint8_t*)0x7fff001fef8b = t817;
    *(uint8_t*)0x7fff001fef8a = t818;
    *(uint8_t*)0x7fff001fef89 = t819;
    *(uint64_t*)0x7fff001fef88 = v9016;

    // 0x1807c72f3: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fef97 = t820;
    *(uint8_t*)0x7fff001fef96 = t821;
    *(uint8_t*)0x7fff001fef95 = t822;
    *(uint8_t*)0x7fff001fef94 = t823;
    *(uint8_t*)0x7fff001fef93 = t824;
    *(uint8_t*)0x7fff001fef92 = t825;
    *(uint8_t*)0x7fff001fef91 = t826;
    *(uint64_t*)0x7fff001fef90 = v9177;

    // 0x1807c731e: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fef9f = t827;
    *(uint8_t*)0x7fff001fef9e = t828;
    *(uint8_t*)0x7fff001fef9d = t829;
    *(uint8_t*)0x7fff001fef9c = t830;
    *(uint8_t*)0x7fff001fef9b = t831;
    *(uint8_t*)0x7fff001fef9a = t832;
    *(uint8_t*)0x7fff001fef99 = t833;
    *(uint64_t*)0x7fff001fef98 = v9236;

    // 0x1803e1317: call 0x180390039
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x3e;
    *(uint8_t*)0x7fff001fedf1 = 0x13;
    *(uint64_t*)0x7fff001fedf0 = 0x1803e131c;

    // 0x1803e1324: call 0x1802131b9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0x3e;
    *(uint8_t*)0x7fff001fefb1 = 0x13;
    *(uint64_t*)0x7fff001fefb0 = 0x1803e1329;

    // 0x1802131b9: push r15
    *(uint8_t*)0x7fff001fefaf = t834;
    *(uint8_t*)0x7fff001fefae = t835;
    *(uint8_t*)0x7fff001fefad = t836;
    *(uint8_t*)0x7fff001fefac = t837;
    *(uint8_t*)0x7fff001fefab = t838;
    *(uint8_t*)0x7fff001fefaa = t839;
    *(uint8_t*)0x7fff001fefa9 = t840;
    *(uint64_t*)0x7fff001fefa8 = v9440;

    // 0x1802131bb: push r14
    *(uint8_t*)0x7fff001fefa7 = t841;
    *(uint8_t*)0x7fff001fefa6 = t842;
    *(uint8_t*)0x7fff001fefa5 = t843;
    *(uint8_t*)0x7fff001fefa4 = t844;
    *(uint8_t*)0x7fff001fefa3 = t845;
    *(uint8_t*)0x7fff001fefa2 = t846;
    *(uint8_t*)0x7fff001fefa1 = t847;
    *(uint64_t*)0x7fff001fefa0 = v9444;

    // 0x1802131bd: push r13
    *(uint8_t*)0x7fff001fef9f = t848;
    *(uint8_t*)0x7fff001fef9e = t849;
    *(uint8_t*)0x7fff001fef9d = t850;
    *(uint8_t*)0x7fff001fef9c = t851;
    *(uint8_t*)0x7fff001fef9b = t852;
    *(uint8_t*)0x7fff001fef9a = t853;
    *(uint8_t*)0x7fff001fef99 = t854;
    *(uint64_t*)0x7fff001fef98 = v9464;

    // 0x1802131bf: push r12
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x60;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x4;
    *(uint64_t*)0x7fff001fef90 = v9454;

    // 0x1802131c1: push rsi
    *(uint8_t*)0x7fff001fef8f = t855;
    *(uint8_t*)0x7fff001fef8e = t856;
    *(uint8_t*)0x7fff001fef8d = t857;
    *(uint8_t*)0x7fff001fef8c = t858;
    *(uint8_t*)0x7fff001fef8b = t859;
    *(uint8_t*)0x7fff001fef8a = t860;
    *(uint8_t*)0x7fff001fef89 = t861;
    *(uint64_t*)0x7fff001fef88 = v9460;

    // 0x1802131c2: push rdi
    *(uint8_t*)0x7fff001fef87 = t862;
    *(uint8_t*)0x7fff001fef86 = t863;
    *(uint8_t*)0x7fff001fef85 = t864;
    *(uint8_t*)0x7fff001fef84 = t865;
    *(uint8_t*)0x7fff001fef83 = t866;
    *(uint8_t*)0x7fff001fef82 = t867;
    *(uint8_t*)0x7fff001fef81 = t868;
    *(uint64_t*)0x7fff001fef80 = v9418;

    // 0x1802131c3: push rbp
    *(uint8_t*)0x7fff001fef7f = t869;
    *(uint8_t*)0x7fff001fef7e = t870;
    *(uint8_t*)0x7fff001fef7d = t871;
    *(uint8_t*)0x7fff001fef7c = t872;
    *(uint8_t*)0x7fff001fef7b = t873;
    *(uint8_t*)0x7fff001fef7a = t874;
    *(uint8_t*)0x7fff001fef79 = t875;
    *(uint64_t*)0x7fff001fef78 = v9474;

    // 0x1802131c4: push rbx
    *(uint8_t*)0x7fff001fef77 = t876;
    *(uint8_t*)0x7fff001fef76 = t877;
    *(uint8_t*)0x7fff001fef75 = t878;
    *(uint8_t*)0x7fff001fef74 = t879;
    *(uint8_t*)0x7fff001fef73 = t880;
    *(uint8_t*)0x7fff001fef72 = t881;
    *(uint8_t*)0x7fff001fef71 = t882;
    *(uint64_t*)0x7fff001fef70 = v9452;

    // 0x1802131cc: mov r14d, r9d
    *(bytes<0>*)<sym> = t883;

    // 0x180213214: test r12, r12
    *(bytes<0>*)<sym> = v9609;

    // 0x1802136f6: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v9611;

    // 0x180213707: call r10
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x1;
    *(uint8_t*)0x7fff001fea23 = 0x80;
    *(uint8_t*)0x7fff001fea22 = 0x21;
    *(uint8_t*)0x7fff001fea21 = 0x37;
    *(uint64_t*)0x7fff001fea20 = 0x18021370a;

    // 0xbd01158ce3b58d0f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t884;
    *(uint8_t*)0x9e916862b2caca05 = t884;

    // 0xbd01158ce3b58d11: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t885;
    *(uint8_t*)0x9e916862b2caca05 = t885;

    // 0xbd01158ce3b58d13: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t886;
    *(uint8_t*)0x9e916862b2caca05 = t886;

    // 0xbd01158ce3b58d15: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t887;
    *(uint8_t*)0x9e916862b2caca05 = t887;

    // 0xbd01158ce3b58d17: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t888;
    *(uint8_t*)0x9e916862b2caca05 = t888;

    // 0xbd01158ce3b58d19: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t889;
    *(uint8_t*)0x9e916862b2caca05 = t889;

    // 0xbd01158ce3b58d1b: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t890;
    *(uint8_t*)0x9e916862b2caca05 = t890;

    // 0xbd01158ce3b58d1d: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t891;
    *(uint8_t*)0x9e916862b2caca05 = t891;

    // 0xbd01158ce3b58d1f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t892;
    *(uint8_t*)0x9e916862b2caca05 = t892;

    // 0xbd01158ce3b58d21: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t893;
    *(uint8_t*)0x9e916862b2caca05 = t893;

    // 0xbd01158ce3b58d23: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t894;
    *(uint8_t*)0x9e916862b2caca05 = t894;

    // 0xbd01158ce3b58d25: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t895;
    *(uint8_t*)0x9e916862b2caca05 = t895;

    // 0xbd01158ce3b58d27: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t896;
    *(uint8_t*)0x9e916862b2caca05 = t896;

    // 0xbd01158ce3b58d29: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t897;
    *(uint8_t*)0x9e916862b2caca05 = t897;

    // 0xbd01158ce3b58d2b: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t898;
    *(uint8_t*)0x9e916862b2caca05 = t898;

    // 0xbd01158ce3b58d2d: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t899;
    *(uint8_t*)0x9e916862b2caca05 = t899;

    // 0xbd01158ce3b58d2f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t900;
    *(uint8_t*)0x9e916862b2caca05 = t900;

    // 0xbd01158ce3b58d31: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t901;
    *(uint8_t*)0x9e916862b2caca05 = t901;

    // 0xbd01158ce3b58d33: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t902;
    *(uint8_t*)0x9e916862b2caca05 = t902;

    // 0xbd01158ce3b58d35: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t903;
    *(uint8_t*)0x9e916862b2caca05 = t903;

    // 0xbd01158ce3b58d37: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t904;
    *(uint8_t*)0x9e916862b2caca05 = t904;

    // 0xbd01158ce3b58d39: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t905;
    *(uint8_t*)0x9e916862b2caca05 = t905;

    // 0xbd01158ce3b58d3b: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t906;
    *(uint8_t*)0x9e916862b2caca05 = t906;

    // 0xbd01158ce3b58d3d: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t907;
    *(uint8_t*)0x9e916862b2caca05 = t907;

    // 0xbd01158ce3b58d3f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t908;
    *(uint8_t*)0x9e916862b2caca05 = t908;

    // 0xbd01158ce3b58d41: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t909;
    *(uint8_t*)0x9e916862b2caca05 = t909;

    // 0xbd01158ce3b58d43: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t910;
    *(uint8_t*)0x9e916862b2caca05 = t910;

    // 0xbd01158ce3b58d45: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t911;
    *(uint8_t*)0x9e916862b2caca05 = t911;

    // 0xbd01158ce3b58d47: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t912;
    *(uint8_t*)0x9e916862b2caca05 = t912;

    // 0xbd01158ce3b58d49: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t913;
    *(uint8_t*)0x9e916862b2caca05 = t913;

    // 0xbd01158ce3b58d4b: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t914;
    *(uint8_t*)0x9e916862b2caca05 = t914;

    // 0xbd01158ce3b58d4d: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t915;
    *(uint8_t*)0x9e916862b2caca05 = t915;

    // 0xbd01158ce3b58d4f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t916;
    *(uint8_t*)0x9e916862b2caca05 = t916;

    // 0xbd01158ce3b58d51: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t917;
    *(uint8_t*)0x9e916862b2caca05 = t917;

    // 0xbd01158ce3b58d53: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t918;
    *(uint8_t*)0x9e916862b2caca05 = t918;

    // 0xbd01158ce3b58d55: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t919;
    *(uint8_t*)0x9e916862b2caca05 = t919;

    // 0xbd01158ce3b58d57: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t920;
    *(uint8_t*)0x9e916862b2caca05 = t920;

    // 0xbd01158ce3b58d59: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t921;
    *(uint8_t*)0x9e916862b2caca05 = t921;

    // 0xbd01158ce3b58d5b: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t922;
    *(uint8_t*)0x9e916862b2caca05 = t922;

    // 0xbd01158ce3b58d5d: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t923;
    *(uint8_t*)0x9e916862b2caca05 = t923;

    // 0xbd01158ce3b58d5f: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t924;
    *(uint8_t*)0x9e916862b2caca05 = t924;

    // 0xbd01158ce3b58d61: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t925;
    *(uint8_t*)0x9e916862b2caca05 = t925;

    // 0xbd01158ce3b58d63: add byte ptr [rax], al
    *(uint8_t*)0x9e916862b2caca05 = t926;
    *(uint8_t*)0x9e916862b2caca05 = t926;
```

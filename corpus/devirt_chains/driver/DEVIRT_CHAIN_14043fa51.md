# Devirtualized pseudocode — chain driver_14043fa51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fa51` |
| seed | `0x6e60c8ee2cc4edb7` |
| insns_emulated | `1415` |
| expected_insns | `1354` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a9a50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 1716 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 966 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v3164 ^ v3162)
    t3 = (v3166 * v3162)
    t4 = (v3177 >> 0x3c)
    t5 = (v3186 >> 0x20)
    t6 = (v3188 >> (zext<64>(extract<7:0>(v3179)) & 0x3f))
    t7 = (v3195 ^ v3173)
    t8 = (v3221 * v3162)
    t9 = (v3234 ^ v3232)
   t10 = (v3236 * v3232)
   t11 = (v3247 >> 0x3c)
   t12 = (v3256 >> 0x20)
   t13 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t14 = (v3265 ^ v3243)
   t15 = (v3272 * v3232)
   t16 = (v3279 ^ v3228)
   t17 = (v3290 + v3283)
   t18 = (v3302 ^ v3300)
   t19 = (v3304 * v3300)
   t20 = (v3315 >> 0x3c)
   t21 = (v3324 >> 0x20)
   t22 = (v3326 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
   t23 = (v3333 ^ v3311)
   t24 = (v3340 * v3300)
   t25 = (v3347 ^ v3228)
   t26 = (v3360 ^ v3358)
   t27 = (v3362 * v3358)
   t28 = (v3373 >> 0x3c)
   t29 = (v3382 >> 0x20)
   t30 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t31 = (v3398 ^ v3351)
   t32 = (v3391 ^ v3369)
   t33 = (v3407 * v3358)
   t34 = (v3414 ^ v3228)
   t35 = (v3425 ^ v3418)
   t36 = (v3427 | v3400)
   t37 = concat(0x0, ((v3489 == 1) ? 0x1 : 0x0))
   t38 = (v3006 ^ v3493)
   t39 = (v3495 * v3493)
   t40 = (v3506 >> 0x3c)
   t41 = (v3515 >> 0x20)
   t42 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t43 = (v3524 ^ v3502)
   t44 = (v3544 * v3493)
   t45 = (v3551 ^ v3228)
   t46 = concat(0x0, ((v3570 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3576)
   t48 = (v3577 * v3292)
   t49 = (v3594 ^ v3590)
   t50 = (v3596 * v3590)
   t51 = (v3607 >> 0x3c)
   t52 = (v3616 >> 0x20)
   t53 = (v3618 >> (zext<64>(extract<7:0>(v3609)) & 0x3f))
   t54 = (v3625 ^ v3603)
   t55 = (v3641 ^ v3639)
   t56 = (v3643 * v3639)
   t57 = (v3654 >> 0x3c)
   t58 = (v3663 >> 0x20)
   t59 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t60 = (v3632 * v3590)
   t61 = (v3672 ^ v3650)
   t62 = (v3683 * v3639)
   t63 = (v3690 ^ v3679)
   t64 = (v3703 ^ v3701)
   t65 = (v3705 * v3701)
   t66 = (v3716 >> 0x3c)
   t67 = (v3725 >> 0x20)
   t68 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t69 = (v3741 ^ v3694)
   t70 = (v3734 ^ v3712)
   t71 = (v3750 * v3701)
   t72 = (v3757 ^ v3679)
   t73 = (v3768 ^ v3761)
   t74 = (v3797 - v3588)
   t75 = (v3799 + 0xb2520)
   t76 = (v3770 | v3743)
   t77 = concat(0x0, ((v3848 == 1) ? 0x1 : 0x0))
   t78 = (v3865 ^ v3852)
   t79 = (v3867 * v3852)
   t80 = (v3878 >> 0x3c)
   t81 = (v3887 >> 0x20)
   t82 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t83 = (v3896 ^ v3874)
   t84 = (v3903 * v3852)
   t85 = (v3910 ^ v3679)
   t86 = concat(0x0, ((v3943 == 1) ? 0x1 : 0x0))
   t87 = (v3951 ^ v3949)
   t88 = (v3953 * v3949)
   t89 = (v3964 >> 0x3c)
   t90 = (v3973 >> 0x20)
   t91 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t92 = (v3982 ^ v3960)
   t93 = (v4011 * v3949)
   t94 = (v4018 ^ v3679)
   t95 = (v4042 - v4040)
   t96 = (v4105 + v4044)
   t97 = (v4296 - v4288)
   t98 = (v4489 - v4288)
   t99 = (v4512 + v4504)
  t100 = concat(extract<63:8>(v4504), 0x0)
  t101 = (v4563 ^ v4559)
  t102 = (v4565 * v4559)
  t103 = (v4576 >> 0x3c)
  t104 = (v4585 >> 0x20)
  t105 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
  t106 = (v4601 - v4551)
  t107 = (v4594 ^ v4572)
  t108 = (v4611 * v4559)
  t109 = (v4624 ^ v4622)
  t110 = (v4628 * v4622)
  t111 = (v4639 >> 0x3c)
  t112 = (v4648 >> 0x20)
  t113 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t114 = (v4657 ^ v4635)
  t115 = (v4664 * v4622)
  t116 = (v4618 ^ v4671)
  t117 = (v4684 ^ v4682)
  t118 = (v4688 * v4682)
  t119 = (v4699 >> 0x3c)
  t120 = (v4708 >> 0x20)
  t121 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
  t122 = (v4724 ^ v4675)
  t123 = (v4717 ^ v4695)
  t124 = (v4733 * v4682)
  t125 = (v4740 ^ v4671)
  t126 = (v4751 ^ v4744)
  t127 = (v4753 | v4726)
  t128 = concat(0x0, ((v4793 == 1) ? 0x1 : 0x0))
  t129 = (v4799 ^ v4797)
  t130 = (v4803 * v4797)
  t131 = (v4814 >> 0x3c)
  t132 = (v4823 >> 0x20)
  t133 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
  t134 = (v4832 ^ v4810)
  t135 = (v4856 * v4797)
  t136 = (v4863 ^ v4671)
  t137 = concat(0x0, ((v4896 == 1) ? 0x1 : 0x0))
  t138 = (v4911 ^ v4909)
  t139 = (v4913 * v4909)
  t140 = (v4924 >> 0x3c)
  t141 = (v4933 >> 0x20)
  t142 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
  t143 = (v4942 ^ v4920)
  t144 = (v4949 * v4909)
  t145 = (v4956 ^ v4671)
  t146 = (v4960 - v4977)
  t147 = (v5021 + v5013)
  t148 = (v5031 + v4977)
  t149 = (v5070 + v5082)
  t150 = (v5113 >> 0x22)
  t151 = zext<?>(v5124)
  t152 = zext<?>(v5127)
  t153 = zext<?>(v5135)
  t154 = zext<?>(v5144)
  t155 = (v5145 << 0x22)
  t156 = (v5160 & v5111)
  t157 = (v5162 | v5153)
  t158 = (v5198 - v4977)
  t159 = (v5222 + v5214)
  t160 = (v4801 - v5273)
  t161 = (v5283 + v5273)
  t162 = (v5273 - v5297)
  t163 = (v5307 + v5297)
  t164 = (v5297 - v5169)
  t165 = (v5327 + v5169)
  t166 = (v5389 >> 0x34)
  t167 = (v5409 - v5391)
  t168 = (v5419 + v5391)
  t169 = (v5509 + v2792)
  t170 = (v5511 - v5343)
  t171 = (v5527 + v5519)
  t172 = (v5610 + v5608)
  t173 = (v5630 + v5628)
  t174 = (v5784 + v5092)
  t175 = zext<?>(v5900)
  t176 = zext<?>(v5961)
  t177 = zext<?>(v6052)
  t178 = zext<?>(v6113)
  t179 = zext<?>(v6144)
  t180 = zext<?>(v6175)
  t181 = zext<?>(v6356)
  t182 = zext<?>(v6447)
  t183 = zext<?>(v6508)
  t184 = zext<?>(v6599)
  t185 = (v6652 + v6650)
  t186 = (v6673 + v6650)
  t187 = (v6654 + 0x140003dc3)
  t188 = (v6702 + v6694)
  t189 = (v6766 ^ v6764)
  t190 = concat(0x0, (((~(v6779) & ~(v6783)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (((~(v6798) & ~(v6802)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((v6810 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((v6810 == 1) ? 0x1 : 0x0) | (((~(v6779) & ~(v6783)) == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v6839)
  t195 = (v6852 - v6768)
  t196 = (v6862 + v6854)
  t197 = (v6864 * v6840)
  t198 = (v6768 + v6762)
  t199 = (v6876 + v6872)
  t200 = (v6892 ^ v6764)
  t201 = (v6901 + v6894)
  t202 = (v6980 ^ v6764)
  t203 = (v6989 - v6982)
  t204 = (v6999 + v6991)
  t205 = (v7001 * v6840)
  t206 = (v6982 + v6762)
  t207 = (v7013 + v7009)
  t208 = (v7029 ^ v6764)
  t209 = (v6844 - v7031)
  t210 = (v7046 + v7038)
  t211 = (v7048 * v6840)
  t212 = (v7031 + v6762)
  t213 = (v7060 + v7056)
  t214 = (v7087 ^ v6764)
  t215 = (v7110 ^ v7108)
  t216 = (v7112 * v7108)
  t217 = (v7123 >> 0x3c)
  t218 = (v7132 >> 0x20)
  t219 = (v7134 >> (zext<64>(extract<7:0>(v7125)) & 0x3f))
  t220 = (v7106 + v7089)
  t221 = (v7141 ^ v7119)
  t222 = (v7167 * v7108)
  t223 = (v7180 ^ v7178)
  t224 = (v7182 * v7178)
  t225 = (v7193 >> 0x3c)
  t226 = (v7202 >> 0x20)
  t227 = (v7204 >> (zext<64>(extract<7:0>(v7195)) & 0x3f))
  t228 = (v7211 ^ v7189)
  t229 = (v7218 * v7178)
  t230 = (v7225 ^ v7174)
  t231 = (v7236 + v7229)
  t232 = (v7248 ^ v7246)
  t233 = (v7250 * v7246)
  t234 = (v7261 >> 0x3c)
  t235 = (v7270 >> 0x20)
  t236 = (v7272 >> (zext<64>(extract<7:0>(v7263)) & 0x3f))
  t237 = (v7279 ^ v7257)
  t238 = (v7286 * v7246)
  t239 = (v7293 ^ v7174)
  t240 = (v7306 ^ v7304)
  t241 = (v7308 * v7304)
  t242 = (v7319 >> 0x3c)
  t243 = (v7328 >> 0x20)
  t244 = (v7330 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
  t245 = (v7344 ^ v7297)
  t246 = (v7337 ^ v7315)
  t247 = (v7353 * v7304)
  t248 = (v7360 ^ v7174)
  t249 = (v7371 ^ v7364)
  t250 = (v7380 ^ v6764)
  t251 = (v7400 + v7382)
  t252 = (v7373 | v7346)
  t253 = concat(0x0, ((v7435 == 1) ? 0x1 : 0x0))
  t254 = (v6952 ^ v7439)
  t255 = (v7441 * v7439)
  t256 = (v7452 >> 0x3c)
  t257 = (v7461 >> 0x20)
  t258 = (v7463 >> (zext<64>(extract<7:0>(v7454)) & 0x3f))
  t259 = (v7470 ^ v7448)
  t260 = (v7490 * v7439)
  t261 = (v7497 ^ v7174)
  t262 = concat(0x0, ((v7516 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v7522)
  t264 = (v7523 * v7238)
  t265 = (v7540 ^ v7536)
  t266 = (v7542 * v7536)
  t267 = (v7553 >> 0x3c)
  t268 = (v7562 >> 0x20)
  t269 = (v7564 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t270 = (v7571 ^ v7549)
  t271 = (v7587 ^ v7585)
  t272 = (v7589 * v7585)
  t273 = (v7600 >> 0x3c)
  t274 = (v7609 >> 0x20)
  t275 = (v7611 >> (zext<64>(extract<7:0>(v7602)) & 0x3f))
  t276 = (v7578 * v7536)
  t277 = (v7618 ^ v7596)
  t278 = (v7629 * v7585)
  t279 = (v7636 ^ v7625)
  t280 = (v7649 ^ v7647)
  t281 = (v7651 * v7647)
  t282 = (v7662 >> 0x3c)
  t283 = (v7671 >> 0x20)
  t284 = (v7673 >> (zext<64>(extract<7:0>(v7664)) & 0x3f))
  t285 = (v7687 ^ v7640)
  t286 = (v7680 ^ v7658)
  t287 = (v7696 * v7647)
  t288 = (v7703 ^ v7625)
  t289 = (v7714 ^ v7707)
  t290 = zext<?>(v7723)
  t291 = zext<?>(v7726)
  t292 = (v7745 - v7534)
  t293 = (v7747 + 0xb2520)
  t294 = (v7766 * v7727)
  t295 = (v7716 | v7689)
  t296 = concat(0x0, ((v7796 == 1) ? 0x1 : 0x0))
  t297 = (v7813 ^ v7800)
  t298 = (v7815 * v7800)
  t299 = (v7826 >> 0x3c)
  t300 = (v7835 >> 0x20)
  t301 = (v7837 >> (zext<64>(extract<7:0>(v7828)) & 0x3f))
  t302 = (v7844 ^ v7822)
  t303 = (v7851 * v7800)
  t304 = concat(0x0, ((((~(v6798) & ~(v6802)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)))
  t305 = (v7858 ^ v7625)
  t306 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t307 = (v7899 ^ v7897)
  t308 = (v7901 * v7897)
  t309 = (v7912 >> 0x3c)
  t310 = (v7921 >> 0x20)
  t311 = (v7923 >> (zext<64>(extract<7:0>(v7914)) & 0x3f))
  t312 = zext<?>(v7938)
  t313 = zext<?>(v7941)
  t314 = (v7930 ^ v7908)
  t315 = (v7962 * v7897)
  t316 = (v7969 ^ v7625)
  t317 = (v7534 + v7778)
  t318 = (v7993 - v7991)
  t319 = (v8056 + v7995)
  t320 = (v8058 * v7949)
  t321 = zext<?>(v8230)
  t322 = concat(extract<63:8>(v8231), (extract<7:0>(v8228) & (((~(v6779) & ~(v6783)) == 1) ? 0x1 : 0x0)))
  t323 = (v7991 + v8213)
  t324 = (v8248 - v8240)
  t325 = zext<?>(v8259)
  t326 = (v8250 * v8260)
  t327 = (v8443 - v8240)
  t328 = (v8450 - v8273)
  t329 = (v8466 + v8458)
  t330 = concat(extract<63:8>(v8458), (((~(v8484) & ~(v8488)) == 1) ? 0x1 : 0x0))
  t331 = (v8240 + v8492)
  t332 = (v8517 ^ v8513)
  t333 = (v8519 * v8513)
  t334 = (v8530 >> 0x3c)
  t335 = (v8539 >> 0x20)
  t336 = (v8541 >> (zext<64>(extract<7:0>(v8532)) & 0x3f))
  t337 = (v8555 - v8505)
  t338 = (v8548 ^ v8526)
  t339 = (v8565 * v8513)
  t340 = (v8578 ^ v8576)
  t341 = (v8582 * v8576)
  t342 = (v8593 >> 0x3c)
  t343 = (v8602 >> 0x20)
  t344 = (v8604 >> (zext<64>(extract<7:0>(v8595)) & 0x3f))
  t345 = (v8611 ^ v8589)
  t346 = (v8618 * v8576)
  t347 = (v8572 ^ v8625)
  t348 = (v8638 ^ v8636)
  t349 = (v8642 * v8636)
  t350 = (v8653 >> 0x3c)
  t351 = (v8662 >> 0x20)
  t352 = (v8664 >> (zext<64>(extract<7:0>(v8655)) & 0x3f))
  t353 = (v8678 ^ v8629)
  t354 = (v8671 ^ v8649)
  t355 = (v8687 * v8636)
  t356 = (v8694 ^ v8625)
  t357 = (v8705 ^ v8698)
  t358 = zext<?>(v8714)
  t359 = concat(extract<63:8>(v8715), (extract<7:0>(v8228) & (((~(v8484) & ~(v8488)) == 1) ? 0x1 : 0x0)))
  t360 = zext<?>(v8727)
  t361 = (v8557 * v8728)
  t362 = (v8707 | v8680)
  t363 = concat(extract<63:8>(v8728), ((v8750 == 1) ? 0x1 : 0x0))
  t364 = (v8756 ^ v8754)
  t365 = (v8760 * v8754)
  t366 = (v8771 >> 0x3c)
  t367 = (v8780 >> 0x20)
  t368 = (v8782 >> (zext<64>(extract<7:0>(v8773)) & 0x3f))
  t369 = (v8789 ^ v8767)
  t370 = (v8813 * v8754)
  t371 = concat(extract<63:8>(v8728), (((v8750 == 1) ? 0x1 : 0x0) & (((~(v8484) & ~(v8488)) == 1) ? 0x1 : 0x0)))
  t372 = (v8820 ^ v8625)
  t373 = concat(0x0, ((v8853 == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v8858)
  t375 = zext<?>(v8861)
  t376 = (v8871 ^ v8869)
  t377 = (v8873 * v8869)
  t378 = (v8884 >> 0x3c)
  t379 = (v8893 >> 0x20)
  t380 = (v8895 >> (zext<64>(extract<7:0>(v8886)) & 0x3f))
  t381 = (v8902 ^ v8880)
  t382 = (v8909 * v8869)
  t383 = (v8916 ^ v8625)
  t384 = (v8927 + v7774)
  t385 = (v8920 - v8937)
  t386 = (v8947 - v8929)
  t387 = (v8949 - v8273)
  t388 = (v8965 - v8741)
  t389 = (v8981 + v8973)
  t390 = (v8991 + v8937)
  t391 = (v9012 + v8993)
  t392 = (v9014 + v8492)
  t393 = (v9022 + v8741)
  t394 = (v8983 * v8862)
  t395 = (v9030 + v9042)
  t396 = (v9044 + v9038)
  t397 = (v9073 >> 0x22)
  t398 = zext<?>(v9084)
  t399 = zext<?>(v9087)
  t400 = zext<?>(v9095)
  t401 = zext<?>(v9104)
  t402 = (v9105 << 0x22)
  t403 = (v9120 & v9071)
  t404 = (v9122 | v9113)
  t405 = zext<?>(v9138)
  t406 = concat(extract<63:8>(v9139), ~(extract<7:0>(v9136)))
  t407 = zext<?>(v9144)
  t408 = zext<?>(v9147)
  t409 = (v9148 | v6818)
  t410 = (v9162 - v8937)
  t411 = (v9164 * v9172)
  t412 = (v8939 - v9174)
  t413 = (v9186 + v9178)
  t414 = (v9188 * v8862)
  t415 = (v8862 | v9172)
  t416 = (v9155 | v8260)
  t417 = (v9207 | v9214)
  t418 = (v9216 | v9200)
  t419 = (v8758 - v9237)
  t420 = (v9239 * v9230)
  t421 = (v9247 + v9237)
  t422 = (v9237 - v9261)
  t423 = (v9263 * v9230)
  t424 = (v9271 + v9261)
  t425 = (v9261 - v9129)
  t426 = (v9283 * v9230)
  t427 = (v9291 + v9129)
  t428 = (v9303 ^ v9136)
  t429 = (v9314 ^ v9136)
  t430 = concat(extract<63:8>(v9305), (extract<7:0>(v9305) ^ 0xb8))
  t431 = concat(extract<63:8>(v9305), ((extract<7:0>(v9305) ^ 0xb8) + 0xbb))
  t432 = (v9353 >> (zext<64>(((extract<7:0>(v9305) ^ 0xb8) + 0xbb)) & 0x3f))
  t433 = (v9373 - v9355)
  t434 = (v9375 * v9230)
  t435 = (v9383 + v9355)
  t436 = -(v7382)
  t437 = (v9427 + v9419)
  t438 = (v9429 * v9230)
  t439 = (v9437 + v7402)
  t440 = (v9473 + v6736)
  t441 = (v9475 - v9307)
  t442 = (v9491 + v9483)
  t443 = (v9493 * v9214)
  t444 = (v9316 - v9307)
  t445 = (v9505 - v9501)
  t446 = (v9521 + v9513)
  t447 = (v9501 + v9307)
  t448 = (v9539 + v9531)
  t449 = (v9523 * v9200)
  t450 = (v9541 + v9549)
  t451 = (v9574 + v9572)
  t452 = (v9576 + v9174)
  t453 = (v9594 + v9592)
  t454 = (v9596 + v9196)
  t455 = (v9623 * v9625)
  t456 = (v9625 * v9631)
  t457 = (v9637 + v9633)
  t458 = (v9639 + 0xdf5f4)
  t459 = (v9647 * v9214)
  t460 = (v9633 - v9655)
  t461 = (v9676 + v9668)
  t462 = (v9678 * v9661)
  t463 = (v9668 - v9686)
  t464 = (v9700 + v9698)
  t465 = (v9702 * v9200)
  t466 = (v9627 + v9572)
  t467 = (v9714 + v9655)
  t468 = (v9722 + v9686)
  t469 = (v9730 + v9710)
  t470 = (v9746 + v9738)
  t471 = (v9748 + v9052)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v2805)
  t557 = extract<55:48>(v2805)
  t558 = extract<47:40>(v2805)
  t559 = extract<39:32>(v2805)
  t560 = extract<31:24>(v2805)
  t561 = extract<23:16>(v2805)
  t562 = extract<15:8>(v2805)
  t563 = extract<63:56>(v2980)
  t564 = extract<55:48>(v2980)
  t565 = extract<47:40>(v2980)
  t566 = extract<39:32>(v2980)
  t567 = extract<31:24>(v2980)
  t568 = extract<23:16>(v2980)
  t569 = extract<15:8>(v2980)
  t570 = extract<63:56>(v3008)
  t571 = extract<55:48>(v3008)
  t572 = extract<47:40>(v3008)
  t573 = extract<39:32>(v3008)
  t574 = extract<31:24>(v3008)
  t575 = extract<23:16>(v3008)
  t576 = extract<15:8>(v3008)
  t577 = (v3555 - v3562)
  t578 = (extract<31:0>(v3574) & extract<31:0>(v3491))
  t579 = extract<63:56>(v3588)
  t580 = extract<55:48>(v3588)
  t581 = extract<47:40>(v3588)
  t582 = extract<39:32>(v3588)
  t583 = extract<31:24>(v3588)
  t584 = extract<23:16>(v3588)
  t585 = extract<15:8>(v3588)
  t586 = extract<63:56>(v3592)
  t587 = extract<55:48>(v3592)
  t588 = extract<47:40>(v3592)
  t589 = extract<39:32>(v3592)
  t590 = extract<31:24>(v3592)
  t591 = extract<23:16>(v3592)
  t592 = extract<15:8>(v3592)
  t593 = (v3921 - v3928)
  t594 = extract<63:56>(v4022)
  t595 = extract<55:48>(v4022)
  t596 = extract<47:40>(v4022)
  t597 = extract<39:32>(v4022)
  t598 = extract<31:24>(v4022)
  t599 = extract<23:16>(v4022)
  t600 = extract<15:8>(v4022)
  t601 = (v4874 - v4881)
  t602 = extract<63:56>(v5033)
  t603 = extract<55:48>(v5033)
  t604 = extract<47:40>(v5033)
  t605 = extract<39:32>(v5033)
  t606 = extract<31:24>(v5033)
  t607 = extract<23:16>(v5033)
  t608 = extract<15:8>(v5033)
  t609 = extract<63:56>(v5092)
  t610 = extract<55:48>(v5092)
  t611 = extract<47:40>(v5092)
  t612 = extract<39:32>(v5092)
  t613 = extract<31:24>(v5092)
  t614 = extract<23:16>(v5092)
  t615 = extract<15:8>(v5092)
  t616 = extract<31:0>(v5115)
  t617 = (v5124 | 0xfffffff)
  t618 = (extract<31:0>(v5115) - v5127)
  t619 = (v5135 + 0xfffffff)
  t620 = extract<63:56>(v5361)
  t621 = extract<55:48>(v5361)
  t622 = extract<47:40>(v5361)
  t623 = extract<39:32>(v5361)
  t624 = extract<31:24>(v5361)
  t625 = extract<23:16>(v5361)
  t626 = extract<15:8>(v5361)
  t627 = extract<63:56>(v5331)
  t628 = extract<55:48>(v5331)
  t629 = extract<47:40>(v5331)
  t630 = extract<39:32>(v5331)
  t631 = extract<31:24>(v5331)
  t632 = extract<23:16>(v5331)
  t633 = extract<15:8>(v5331)
  t634 = extract<63:56>(v5423)
  t635 = extract<55:48>(v5423)
  t636 = extract<47:40>(v5423)
  t637 = extract<39:32>(v5423)
  t638 = extract<31:24>(v5423)
  t639 = extract<23:16>(v5423)
  t640 = extract<15:8>(v5423)
  t641 = extract<63:56>(v5295)
  t642 = extract<55:48>(v5295)
  t643 = extract<47:40>(v5295)
  t644 = extract<39:32>(v5295)
  t645 = extract<31:24>(v5295)
  t646 = extract<23:16>(v5295)
  t647 = extract<15:8>(v5295)
  t648 = extract<63:56>(v5311)
  t649 = extract<55:48>(v5311)
  t650 = extract<47:40>(v5311)
  t651 = extract<39:32>(v5311)
  t652 = extract<31:24>(v5311)
  t653 = extract<23:16>(v5311)
  t654 = extract<15:8>(v5311)
  t655 = extract<63:56>(v5640)
  t656 = extract<55:48>(v5640)
  t657 = extract<47:40>(v5640)
  t658 = extract<39:32>(v5640)
  t659 = extract<31:24>(v5640)
  t660 = extract<23:16>(v5640)
  t661 = extract<15:8>(v5640)
  t662 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5497, v5498, v5499, v5500, v5501, v5502, v5503, v5504)
  t663 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t664 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t665 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t666 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5486, v5487, v5488, v5489, v5490, v5491, v5492, v5493)
  t667 = concat(v5443, v5444, v5445, v5446, v5447, v5448, v5449, v5450, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t668 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t669 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t670 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5432, v5433, v5434, v5435, v5436, v5437, v5438, v5439)
  t671 = concat(v5399, v5400, v5401, v5402, v5403, v5404, v5405, v5406, v5364, v5365, v5366, v5367, v5368, v5369, v5370, v5371)
  t672 = extract<63:56>(v6654)
  t673 = extract<55:48>(v6654)
  t674 = extract<47:40>(v6654)
  t675 = extract<39:32>(v6654)
  t676 = extract<31:24>(v6654)
  t677 = extract<23:16>(v6654)
  t678 = extract<15:8>(v6654)
  t679 = extract<63:56>(v6675)
  t680 = extract<55:48>(v6675)
  t681 = extract<47:40>(v6675)
  t682 = extract<39:32>(v6675)
  t683 = extract<31:24>(v6675)
  t684 = extract<23:16>(v6675)
  t685 = extract<15:8>(v6675)
  t686 = extract<63:56>(v5810)
  t687 = extract<55:48>(v5810)
  t688 = extract<47:40>(v5810)
  t689 = extract<39:32>(v5810)
  t690 = extract<31:24>(v5810)
  t691 = extract<23:16>(v5810)
  t692 = extract<15:8>(v5810)
  t693 = extract<63:56>(v6736)
  t694 = extract<55:48>(v6736)
  t695 = extract<47:40>(v6736)
  t696 = extract<39:32>(v6736)
  t697 = extract<31:24>(v6736)
  t698 = extract<23:16>(v6736)
  t699 = extract<15:8>(v6736)
  t700 = extract<63:56>(v6749)
  t701 = extract<55:48>(v6749)
  t702 = extract<47:40>(v6749)
  t703 = extract<39:32>(v6749)
  t704 = extract<31:24>(v6749)
  t705 = extract<23:16>(v6749)
  t706 = extract<15:8>(v6749)
  t707 = (v6764 - v6775)
  t708 = (v6764 - v6787)
  t709 = (v6764 - v6806)
  t710 = (((v6810 == 1) ? 0x1 : 0x0) | (((~(v6779) & ~(v6783)) == 1) ? 0x1 : 0x0))
  t711 = zext<?>(v6838)
  t712 = extract<63:56>(v6926)
  t713 = extract<55:48>(v6926)
  t714 = extract<47:40>(v6926)
  t715 = extract<39:32>(v6926)
  t716 = extract<31:24>(v6926)
  t717 = extract<23:16>(v6926)
  t718 = extract<15:8>(v6926)
  t719 = extract<63:56>(v6954)
  t720 = extract<55:48>(v6954)
  t721 = extract<47:40>(v6954)
  t722 = extract<39:32>(v6954)
  t723 = extract<31:24>(v6954)
  t724 = extract<23:16>(v6954)
  t725 = extract<15:8>(v6954)
  t726 = extract<63:56>(v6903)
  t727 = extract<55:48>(v6903)
  t728 = extract<47:40>(v6903)
  t729 = extract<39:32>(v6903)
  t730 = extract<31:24>(v6903)
  t731 = extract<23:16>(v6903)
  t732 = extract<15:8>(v6903)
  t733 = extract<63:56>(v7068)
  t734 = extract<55:48>(v7068)
  t735 = extract<47:40>(v7068)
  t736 = extract<39:32>(v7068)
  t737 = extract<31:24>(v7068)
  t738 = extract<23:16>(v7068)
  t739 = extract<15:8>(v7068)
  t740 = extract<63:56>(v7148)
  t741 = extract<55:48>(v7148)
  t742 = extract<47:40>(v7148)
  t743 = extract<39:32>(v7148)
  t744 = extract<31:24>(v7148)
  t745 = extract<23:16>(v7148)
  t746 = extract<15:8>(v7148)
  t747 = extract<63:56>(v7382)
  t748 = extract<55:48>(v7382)
  t749 = extract<47:40>(v7382)
  t750 = extract<39:32>(v7382)
  t751 = extract<31:24>(v7382)
  t752 = extract<23:16>(v7382)
  t753 = extract<15:8>(v7382)
  t754 = extract<63:56>(v7402)
  t755 = extract<55:48>(v7402)
  t756 = extract<47:40>(v7402)
  t757 = extract<39:32>(v7402)
  t758 = extract<31:24>(v7402)
  t759 = extract<23:16>(v7402)
  t760 = extract<15:8>(v7402)
  t761 = extract<63:56>(v7410)
  t762 = extract<55:48>(v7410)
  t763 = extract<47:40>(v7410)
  t764 = extract<39:32>(v7410)
  t765 = extract<31:24>(v7410)
  t766 = extract<23:16>(v7410)
  t767 = extract<15:8>(v7410)
  t768 = (v7501 - v7508)
  t769 = (extract<31:0>(v7520) & extract<31:0>(v7437))
  t770 = extract<31:0>(v6764)
  t771 = (v7723 & extract<31:0>(v6804))
  t772 = extract<63:56>(v7727)
  t773 = extract<55:48>(v7727)
  t774 = extract<47:40>(v7727)
  t775 = extract<39:32>(v7727)
  t776 = extract<31:24>(v7726)
  t777 = extract<23:16>(v7726)
  t778 = extract<15:8>(v7726)
  t779 = extract<63:56>(v7534)
  t780 = extract<55:48>(v7534)
  t781 = extract<47:40>(v7534)
  t782 = extract<39:32>(v7534)
  t783 = extract<31:24>(v7534)
  t784 = extract<23:16>(v7534)
  t785 = extract<15:8>(v7534)
  t786 = extract<63:56>(v7774)
  t787 = extract<55:48>(v7774)
  t788 = extract<47:40>(v7774)
  t789 = extract<39:32>(v7774)
  t790 = extract<31:24>(v7774)
  t791 = extract<23:16>(v7774)
  t792 = extract<15:8>(v7774)
  t793 = extract<63:56>(v7538)
  t794 = extract<55:48>(v7538)
  t795 = extract<47:40>(v7538)
  t796 = extract<39:32>(v7538)
  t797 = extract<31:24>(v7538)
  t798 = extract<23:16>(v7538)
  t799 = extract<15:8>(v7538)
  t800 = (v7869 - v7876)
  t801 = ((((~(v6798) & ~(v6802)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0))
  t802 = zext<?>(v7937)
  t803 = (extract<31:0>(v7895) & v7938)
  t804 = extract<63:56>(v7942)
  t805 = extract<55:48>(v7942)
  t806 = extract<47:40>(v7942)
  t807 = extract<39:32>(v7942)
  t808 = extract<31:24>(v7941)
  t809 = extract<23:16>(v7941)
  t810 = extract<15:8>(v7941)
  t811 = extract<63:56>(v7973)
  t812 = extract<55:48>(v7973)
  t813 = extract<47:40>(v7973)
  t814 = extract<39:32>(v7973)
  t815 = extract<31:24>(v7973)
  t816 = extract<23:16>(v7973)
  t817 = extract<15:8>(v7973)
  t818 = extract<63:56>(v8213)
  t819 = extract<55:48>(v8213)
  t820 = extract<47:40>(v8213)
  t821 = extract<39:32>(v8213)
  t822 = extract<31:24>(v8213)
  t823 = extract<23:16>(v8213)
  t824 = extract<15:8>(v8213)
  t825 = extract<31:0>(v8228)
  t826 = (extract<7:0>(v8228) & (((~(v6779) & ~(v6783)) == 1) ? 0x1 : 0x0))
  t827 = zext<?>(v8258)
  t828 = extract<63:56>(v8260)
  t829 = extract<55:48>(v8260)
  t830 = extract<47:40>(v8260)
  t831 = extract<39:32>(v8260)
  t832 = extract<31:24>(v8259)
  t833 = extract<23:16>(v8259)
  t834 = extract<15:8>(v8259)
  t835 = (v8228 - v8480)
  t836 = extract<63:56>(v8492)
  t837 = extract<55:48>(v8492)
  t838 = extract<47:40>(v8492)
  t839 = extract<39:32>(v8492)
  t840 = extract<31:24>(v8492)
  t841 = extract<23:16>(v8492)
  t842 = extract<15:8>(v8492)
  t843 = (extract<7:0>(v8228) & (((~(v8484) & ~(v8488)) == 1) ? 0x1 : 0x0))
  t844 = zext<?>(v8726)
  t845 = extract<63:56>(v8728)
  t846 = extract<55:48>(v8728)
  t847 = extract<47:40>(v8728)
  t848 = extract<39:32>(v8728)
  t849 = extract<31:24>(v8727)
  t850 = extract<23:16>(v8727)
  t851 = extract<15:8>(v8727)
  t852 = extract<63:56>(v8798)
  t853 = extract<55:48>(v8798)
  t854 = extract<47:40>(v8798)
  t855 = extract<39:32>(v8798)
  t856 = extract<31:24>(v8798)
  t857 = extract<23:16>(v8798)
  t858 = extract<15:8>(v8798)
  t859 = (v8831 - v8838)
  t860 = (((v8750 == 1) ? 0x1 : 0x0) & (((~(v8484) & ~(v8488)) == 1) ? 0x1 : 0x0))
  t861 = zext<?>(v8857)
  t862 = (extract<31:0>(v8855) & v8858)
  t863 = extract<63:56>(v8993)
  t864 = extract<55:48>(v8993)
  t865 = extract<47:40>(v8993)
  t866 = extract<39:32>(v8993)
  t867 = extract<31:24>(v8993)
  t868 = extract<23:16>(v8993)
  t869 = extract<15:8>(v8993)
  t870 = extract<63:56>(v9052)
  t871 = extract<55:48>(v9052)
  t872 = extract<47:40>(v9052)
  t873 = extract<39:32>(v9052)
  t874 = extract<31:24>(v9052)
  t875 = extract<23:16>(v9052)
  t876 = extract<15:8>(v9052)
  t877 = extract<31:0>(v9075)
  t878 = (v9084 | 0xfffffff)
  t879 = (extract<31:0>(v9075) - v9087)
  t880 = (v9095 + 0xfffffff)
  t881 = extract<31:0>(v9136)
  t882 = ~(extract<7:0>(v9136))
  t883 = zext<?>(v9143)
  t884 = (v9144 & 0x1)
  t885 = extract<63:56>(v9325)
  t886 = extract<55:48>(v9325)
  t887 = extract<47:40>(v9325)
  t888 = extract<39:32>(v9325)
  t889 = extract<31:24>(v9325)
  t890 = extract<23:16>(v9325)
  t891 = extract<15:8>(v9325)
  t892 = extract<63:56>(v9295)
  t893 = extract<55:48>(v9295)
  t894 = extract<47:40>(v9295)
  t895 = extract<39:32>(v9295)
  t896 = extract<31:24>(v9295)
  t897 = extract<23:16>(v9295)
  t898 = extract<15:8>(v9295)
  t899 = extract<63:56>(v9387)
  t900 = extract<55:48>(v9387)
  t901 = extract<47:40>(v9387)
  t902 = extract<39:32>(v9387)
  t903 = extract<31:24>(v9387)
  t904 = extract<23:16>(v9387)
  t905 = extract<15:8>(v9387)
  t906 = extract<63:56>(v9259)
  t907 = extract<55:48>(v9259)
  t908 = extract<47:40>(v9259)
  t909 = extract<39:32>(v9259)
  t910 = extract<31:24>(v9259)
  t911 = extract<23:16>(v9259)
  t912 = extract<15:8>(v9259)
  t913 = extract<63:56>(v9441)
  t914 = extract<55:48>(v9441)
  t915 = extract<47:40>(v9441)
  t916 = extract<39:32>(v9441)
  t917 = extract<31:24>(v9441)
  t918 = extract<23:16>(v9441)
  t919 = extract<15:8>(v9441)
  t920 = extract<63:56>(v9275)
  t921 = extract<55:48>(v9275)
  t922 = extract<47:40>(v9275)
  t923 = extract<39:32>(v9275)
  t924 = extract<31:24>(v9275)
  t925 = extract<23:16>(v9275)
  t926 = extract<15:8>(v9275)
  t927 = extract<63:56>(v9553)
  t928 = extract<55:48>(v9553)
  t929 = extract<47:40>(v9553)
  t930 = extract<39:32>(v9553)
  t931 = extract<31:24>(v9553)
  t932 = extract<23:16>(v9553)
  t933 = extract<15:8>(v9553)
  t934 = extract<63:56>(v9604)
  t935 = extract<55:48>(v9604)
  t936 = extract<47:40>(v9604)
  t937 = extract<39:32>(v9604)
  t938 = extract<31:24>(v9604)
  t939 = extract<23:16>(v9604)
  t940 = extract<15:8>(v9604)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141998833: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424adfab: mov rbp, rsp
    rbp = v2770;

    // 0x1424adfb5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424adfbd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424adfc9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1424adfd1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1424adff3: seta r15b
    r15 = t1;

    // 0x1424ae035: mov rdx, r8
    rdx = v2898;

    // 0x1424ae048: imul r9, rdi
    r9 = v2918;

    // 0x1424ae06c: mov r13, qword ptr [r12 + 0x30]
    r13 = v2050;

    // 0x1424ae071: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1424ae080: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1424ae08c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1424ae098: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1424ae0a0: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1424ae0ca: mov r9, r8
    r9 = v2898;

    // 0x1424ae0dd: imul r10, rdi
    r10 = v3055;

    // 0x1424ae104: imul r9, rdi
    r9 = v3102;

    // 0x1424ae12c: mov r11, rcx
    r11 = v3152;

    // 0x1424ae139: mov r10, rdx
    r10 = v3006;

    // 0x1424ae13c: xor r10, r9
    r10 = t2;

    // 0x1424ae13f: imul r10, r9
    r10 = t3;

    // 0x1424ae143: mov rcx, r10
    rcx = v3173;

    // 0x1424ae146: shr rcx, 0x3c
    rcx = t4;

    // 0x1424ae14a: mov rdi, r10
    rdi = v3173;

    // 0x1424ae14d: shr rdi, 0x20
    rdi = t5;

    // 0x1424ae151: shr rdi, cl
    rdi = t6;

    // 0x1424ae15b: xor rdi, r10
    rdi = t7;

    // 0x1424ae15e: imul rdi, r9
    rdi = t8;

    // 0x1424ae16c: mov r9, rdx
    r9 = v3006;

    // 0x1424ae16f: xor r9, r8
    r9 = t9;

    // 0x1424ae172: imul r9, r8
    r9 = t10;

    // 0x1424ae176: mov rcx, r9
    rcx = v3243;

    // 0x1424ae179: shr rcx, 0x3c
    rcx = t11;

    // 0x1424ae17d: mov r10, r9
    r10 = v3243;

    // 0x1424ae180: shr r10, 0x20
    r10 = t12;

    // 0x1424ae184: shr r10, cl
    r10 = t13;

    // 0x1424ae187: xor r10, r9
    r10 = t14;

    // 0x1424ae18a: imul r10, r8
    r10 = t15;

    // 0x1424ae18e: xor r10, rdi
    r10 = t16;

    // 0x1424ae19b: add r8, r10
    r8 = t17;

    // 0x1424ae1a8: mov r11, rdx
    r11 = v3006;

    // 0x1424ae1ab: xor r11, r10
    r11 = t18;

    // 0x1424ae1ae: imul r11, r10
    r11 = t19;

    // 0x1424ae1b2: mov rcx, r11
    rcx = v3311;

    // 0x1424ae1b5: shr rcx, 0x3c
    rcx = t20;

    // 0x1424ae1b9: mov r9, r11
    r9 = v3311;

    // 0x1424ae1bc: shr r9, 0x20
    r9 = t21;

    // 0x1424ae1c0: shr r9, cl
    r9 = t22;

    // 0x1424ae1c3: xor r9, r11
    r9 = t23;

    // 0x1424ae1c6: imul r9, r10
    r9 = t24;

    // 0x1424ae1ca: xor r9, rdi
    r9 = t25;

    // 0x1424ae1d7: mov r11, rdx
    r11 = v3006;

    // 0x1424ae1da: xor r11, r10
    r11 = t26;

    // 0x1424ae1dd: imul r11, r10
    r11 = t27;

    // 0x1424ae1e1: mov rcx, r11
    rcx = v3369;

    // 0x1424ae1e4: shr rcx, 0x3c
    rcx = t28;

    // 0x1424ae1e8: mov rbx, r11
    rbx = v3369;

    // 0x1424ae1eb: shr rbx, 0x20
    rbx = t29;

    // 0x1424ae1ef: shr rbx, cl
    rbx = t30;

    // 0x1424ae1fc: xor rcx, r9
    rcx = t31;

    // 0x1424ae1ff: xor rbx, r11
    rbx = t32;

    // 0x1424ae202: imul rbx, r10
    rbx = t33;

    // 0x1424ae206: xor rbx, rdi
    rbx = t34;

    // 0x1424ae213: xor r9, rbx
    r9 = t35;

    // 0x1424ae237: mov r11, r10
    r11 = v3456;

    // 0x1424ae243: or r9, rcx
    r9 = t36;

    // 0x1424ae246: sete bl
    rbx = t37;

    // 0x1424ae253: xor rdx, r9
    rdx = t38;

    // 0x1424ae256: imul rdx, r9
    rdx = t39;

    // 0x1424ae25a: mov rcx, rdx
    rcx = v3502;

    // 0x1424ae25d: shr rcx, 0x3c
    rcx = t40;

    // 0x1424ae261: mov r10, rdx
    r10 = v3502;

    // 0x1424ae264: shr r10, 0x20
    r10 = t41;

    // 0x1424ae268: shr r10, cl
    r10 = t42;

    // 0x1424ae279: xor r10, rdx
    r10 = t43;

    // 0x1424ae27c: imul r10, r9
    r10 = t44;

    // 0x1424ae280: xor r10, rdi
    r10 = t45;

    // 0x1424ae295: sete cl
    rcx = t46;

    // 0x1424ae298: and ecx, ebx
    rcx = t47;

    // 0x1424ae29a: imul rcx, r8
    rcx = t48;

    // 0x1424ae29e: mov r11, rcx
    r11 = v3584;

    // 0x1424ae2ab: mov r10, r13
    r10 = v2965;

    // 0x1424ae2ae: mov rdi, r13
    rdi = v2965;

    // 0x1424ae2b1: xor rdi, rsi
    rdi = t49;

    // 0x1424ae2b4: imul rdi, rsi
    rdi = t50;

    // 0x1424ae2b8: mov rcx, rdi
    rcx = v3603;

    // 0x1424ae2bb: shr rcx, 0x3c
    rcx = t51;

    // 0x1424ae2bf: mov rdx, rdi
    rdx = v3603;

    // 0x1424ae2c2: shr rdx, 0x20
    rdx = t52;

    // 0x1424ae2c6: shr rdx, cl
    rdx = t53;

    // 0x1424ae2c9: xor rdx, rdi
    rdx = t54;

    // 0x1424ae2d6: mov r9, r13
    r9 = v2965;

    // 0x1424ae2d9: xor r9, r8
    r9 = t55;

    // 0x1424ae2dc: imul r9, r8
    r9 = t56;

    // 0x1424ae2e0: mov rcx, r9
    rcx = v3650;

    // 0x1424ae2e3: shr rcx, 0x3c
    rcx = t57;

    // 0x1424ae2e7: mov rdi, r9
    rdi = v3650;

    // 0x1424ae2ea: shr rdi, 0x20
    rdi = t58;

    // 0x1424ae2ee: shr rdi, cl
    rdi = t59;

    // 0x1424ae2f1: imul rdx, rsi
    rdx = t60;

    // 0x1424ae2f5: xor rdi, r9
    rdi = t61;

    // 0x1424ae2f8: imul rdi, r8
    rdi = t62;

    // 0x1424ae2fc: xor rdi, rdx
    rdi = t63;

    // 0x1424ae309: mov r8, r13
    r8 = v2965;

    // 0x1424ae30c: xor r8, rsi
    r8 = t64;

    // 0x1424ae30f: imul r8, rsi
    r8 = t65;

    // 0x1424ae313: mov rcx, r8
    rcx = v3712;

    // 0x1424ae316: shr rcx, 0x3c
    rcx = t66;

    // 0x1424ae31a: mov r9, r8
    r9 = v3712;

    // 0x1424ae31d: shr r9, 0x20
    r9 = t67;

    // 0x1424ae321: shr r9, cl
    r9 = t68;

    // 0x1424ae32e: xor rcx, rdi
    rcx = t69;

    // 0x1424ae331: xor r9, r8
    r9 = t70;

    // 0x1424ae334: imul r9, rsi
    r9 = t71;

    // 0x1424ae338: xor r9, rdx
    r9 = t72;

    // 0x1424ae345: xor rsi, r9
    rsi = t73;

    // 0x1424ae35f: sub rdi, r11
    rdi = t74;

    // 0x1424ae366: add rdi, 0xb2520
    rdi = t75;

    // 0x1424ae371: mov r13, rdi
    r13 = v3826;

    // 0x1424ae378: or rsi, rcx
    rsi = t76;

    // 0x1424ae37b: sete bl
    rbx = t77;

    // 0x1424ae38c: mov rdi, r10
    rdi = v3592;

    // 0x1424ae38f: xor rdi, rsi
    rdi = t78;

    // 0x1424ae392: imul rdi, rsi
    rdi = t79;

    // 0x1424ae396: mov rcx, rdi
    rcx = v3874;

    // 0x1424ae399: shr rcx, 0x3c
    rcx = t80;

    // 0x1424ae39d: mov r8, rdi
    r8 = v3874;

    // 0x1424ae3a0: shr r8, 0x20
    r8 = t81;

    // 0x1424ae3a4: shr r8, cl
    r8 = t82;

    // 0x1424ae3a7: xor r8, rdi
    r8 = t83;

    // 0x1424ae3aa: imul r8, rsi
    r8 = t84;

    // 0x1424ae3b0: xor r8, rdx
    r8 = t85;

    // 0x1424ae3c2: sete sil
    rsi = t86;

    // 0x1424ae3c6: mov r8, rsi
    r8 = v3945;

    // 0x1424ae3d3: mov rdi, r10
    rdi = v3592;

    // 0x1424ae3d6: xor rdi, rsi
    rdi = t87;

    // 0x1424ae3d9: imul rdi, rsi
    rdi = t88;

    // 0x1424ae3dd: mov rcx, rdi
    rcx = v3960;

    // 0x1424ae3e0: shr rcx, 0x3c
    rcx = t89;

    // 0x1424ae3e4: mov r9, rdi
    r9 = v3960;

    // 0x1424ae3e7: shr r9, 0x20
    r9 = t90;

    // 0x1424ae3eb: shr r9, cl
    r9 = t91;

    // 0x1424ae3f4: mov r10, r8
    r10 = v3991;

    // 0x1424ae3fb: xor r9, rdi
    r9 = t92;

    // 0x1424ae3fe: imul r9, rsi
    r9 = t93;

    // 0x1424ae402: xor r9, rdx
    r9 = t94;

    // 0x1424ae409: lea rbx, [r11 + r13]
    rbx = v3588;

    // 0x1424ae40d: mov rax, r9
    rax = v4022;

    // 0x1424ae410: sub rax, rbx
    rax = t95;

    // 0x1424ae41d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2993;

    // 0x1424ae421: mov rdi, r8
    rdi = v4054;

    // 0x1424ae424: xor rdi, rsi
    rdi = v4052;

    // 0x1424ae42b: mov rcx, rdi
    rcx = v4065;

    // 0x1424ae432: mov rdx, rdi
    rdx = v4065;

    // 0x1424ae44a: add r11, rax
    r11 = t96;

    // 0x1424ae45e: mov rdi, r8
    rdi = v4054;

    // 0x1424ae461: mov r12, r8
    r12 = v4054;

    // 0x1424ae464: xor rdi, rsi
    rdi = v4126;

    // 0x1424ae46b: mov rcx, rdi
    rcx = v4139;

    // 0x1424ae472: mov rax, rdi
    rax = v4139;

    // 0x1424ae490: mov rdi, r8
    rdi = v4054;

    // 0x1424ae493: xor rdi, rsi
    rdi = v4186;

    // 0x1424ae49a: mov rcx, rdi
    rcx = v4197;

    // 0x1424ae4a1: mov r9, rdi
    r9 = v4197;

    // 0x1424ae4d7: mov r8, r14
    r8 = v2820;

    // 0x1424ae4e0: add rbx, r11
    rbx = v4040;

    // 0x1424ae4ed: sub r13, rbx
    r13 = t97;

    // 0x1424ae50c: mov rdi, r12
    rdi = v4130;

    // 0x1424ae50f: xor rdi, rsi
    rdi = v4332;

    // 0x1424ae516: mov rcx, rdi
    rcx = v4343;

    // 0x1424ae51d: mov r14, rdi
    r14 = v4343;

    // 0x1424ae547: mov r9, rsi
    r9 = v4414;

    // 0x1424ae554: mov rdi, r12
    rdi = v4130;

    // 0x1424ae557: xor rdi, rsi
    rdi = v4418;

    // 0x1424ae55e: mov rcx, rdi
    rcx = v4429;

    // 0x1424ae565: mov r14, rdi
    r14 = v4429;

    // 0x1424ae583: sub r14, rbx
    r14 = t98;

    // 0x1424ae586: sub r14, r13
    r14 = v4496;

    // 0x1424ae593: add r11, r14
    r11 = t99;

    // 0x1424ae5a7: seta r14b
    r14 = t100;

    // 0x1424ae5b3: add rbx, rax
    rbx = v4288;

    // 0x1424ae5c0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2980;

    // 0x1424ae5c4: mov rax, rdi
    rax = v4561;

    // 0x1424ae5c7: xor rax, rsi
    rax = t101;

    // 0x1424ae5ca: imul rax, rsi
    rax = t102;

    // 0x1424ae5ce: mov rcx, rax
    rcx = v4572;

    // 0x1424ae5d1: shr rcx, 0x3c
    rcx = t103;

    // 0x1424ae5d5: mov rdx, rax
    rdx = v4572;

    // 0x1424ae5d8: shr rdx, 0x20
    rdx = t104;

    // 0x1424ae5dc: shr rdx, cl
    rdx = t105;

    // 0x1424ae5e9: sub r10, rbx
    r10 = t106;

    // 0x1424ae5ec: xor rdx, rax
    rdx = t107;

    // 0x1424ae5ef: imul rdx, rsi
    rdx = t108;

    // 0x1424ae5fd: mov rbx, rdi
    rbx = v4561;

    // 0x1424ae600: mov r12, rdi
    r12 = v4561;

    // 0x1424ae603: xor rbx, rax
    rbx = t109;

    // 0x1424ae606: imul rbx, rax
    rbx = t110;

    // 0x1424ae60a: mov rcx, rbx
    rcx = v4635;

    // 0x1424ae60d: shr rcx, 0x3c
    rcx = t111;

    // 0x1424ae611: mov rsi, rbx
    rsi = v4635;

    // 0x1424ae614: shr rsi, 0x20
    rsi = t112;

    // 0x1424ae618: shr rsi, cl
    rsi = t113;

    // 0x1424ae61b: xor rsi, rbx
    rsi = t114;

    // 0x1424ae61e: imul rsi, rax
    rsi = t115;

    // 0x1424ae622: xor rdx, rsi
    rdx = t116;

    // 0x1424ae62f: mov rax, r12
    rax = v4626;

    // 0x1424ae632: mov r15, r12
    r15 = v4626;

    // 0x1424ae635: xor rax, rdi
    rax = t117;

    // 0x1424ae638: imul rax, rdi
    rax = t118;

    // 0x1424ae63c: mov rcx, rax
    rcx = v4695;

    // 0x1424ae63f: shr rcx, 0x3c
    rcx = t119;

    // 0x1424ae643: mov rbx, rax
    rbx = v4695;

    // 0x1424ae646: shr rbx, 0x20
    rbx = t120;

    // 0x1424ae64a: shr rbx, cl
    rbx = t121;

    // 0x1424ae657: xor rcx, rdx
    rcx = t122;

    // 0x1424ae65a: xor rbx, rax
    rbx = t123;

    // 0x1424ae65d: imul rbx, rdi
    rbx = t124;

    // 0x1424ae661: xor rbx, rsi
    rbx = t125;

    // 0x1424ae66e: xor rax, rbx
    rax = t126;

    // 0x1424ae674: mov r12, r8
    r12 = v4277;

    // 0x1424ae685: or rax, rcx
    rax = t127;

    // 0x1424ae688: sete dl
    rdx = t128;

    // 0x1424ae695: mov rax, r15
    rax = v4686;

    // 0x1424ae698: mov r8, r15
    r8 = v4686;

    // 0x1424ae69b: xor rax, r9
    rax = t129;

    // 0x1424ae69e: imul rax, r9
    rax = t130;

    // 0x1424ae6a2: mov rcx, rax
    rcx = v4810;

    // 0x1424ae6a5: shr rcx, 0x3c
    rcx = t131;

    // 0x1424ae6a9: mov rdi, rax
    rdi = v4810;

    // 0x1424ae6ac: shr rdi, 0x20
    rdi = t132;

    // 0x1424ae6b0: shr rdi, cl
    rdi = t133;

    // 0x1424ae6bd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3202;

    // 0x1424ae6c1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3122;

    // 0x1424ae6c9: xor rdi, rax
    rdi = t134;

    // 0x1424ae6cc: imul rdi, r9
    rdi = t135;

    // 0x1424ae6d3: xor rdi, rsi
    rdi = t136;

    // 0x1424ae6e6: sete r15b
    r15 = t137;

    // 0x1424ae6fa: mov rdx, r8
    rdx = v4801;

    // 0x1424ae6fd: xor rdx, rax
    rdx = t138;

    // 0x1424ae700: imul rdx, rax
    rdx = t139;

    // 0x1424ae704: mov rcx, rdx
    rcx = v4920;

    // 0x1424ae707: shr rcx, 0x3c
    rcx = t140;

    // 0x1424ae70b: mov r14, rdx
    r14 = v4920;

    // 0x1424ae70e: shr r14, 0x20
    r14 = t141;

    // 0x1424ae712: shr r14, cl
    r14 = t142;

    // 0x1424ae715: xor r14, rdx
    r14 = t143;

    // 0x1424ae718: imul r14, rax
    r14 = t144;

    // 0x1424ae71c: xor r14, rsi
    r14 = t145;

    // 0x1424ae71f: mov rsi, qword ptr [rbp - 8]
    rsi = v4262;

    // 0x1424ae723: add rsi, qword ptr [rbp - 0x48]
    rsi = v3826;

    // 0x1424ae727: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3588;

    // 0x1424ae72b: sub r14, rdx
    r14 = t146;

    // 0x1424ae72e: mov rax, r14
    rax = v4979;

    // 0x1424ae731: sub rax, rsi
    rax = v4987;

    // 0x1424ae734: sub rax, r13
    rax = v4989;

    // 0x1424ae737: sub rax, r11
    rax = v4997;

    // 0x1424ae73a: sub rax, r10
    rax = v5005;

    // 0x1424ae747: add rcx, rax
    rcx = t147;

    // 0x1424ae74a: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1424ae74e: add rax, rdx
    rax = t148;

    // 0x1424ae755: mov r13, rsi
    r13 = v4969;

    // 0x1424ae758: add r13, rax
    r13 = v5033;

    // 0x1424ae75b: add r13, qword ptr [rbp - 0x38]
    r13 = v5054;

    // 0x1424ae75f: add r13, r10
    r13 = v5062;

    // 0x1424ae770: add r13, rax
    r13 = t149;

    // 0x1424ae773: add r13, rcx
    r13 = v5084;

    // 0x1424ae77a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3592;

    // 0x1424ae77e: mov rax, rdi
    rax = v5111;

    // 0x1424ae781: shr rax, 0x22
    rax = t150;

    // 0x1424ae78a: mov esi, eax
    rsi = t151;

    // 0x1424ae78c: or esi, ecx
    rsi = t152;

    // 0x1424ae78e: sub eax, esi
    rax = t153;

    // 0x1424ae790: add eax, ecx
    rax = t154;

    // 0x1424ae792: shl rax, 0x22
    rax = t155;

    // 0x1424ae7a0: and rcx, rdi
    rcx = t156;

    // 0x1424ae7a3: or rcx, rax
    rcx = t157;

    // 0x1424ae7a6: mov r10, r12
    r10 = v4762;

    // 0x1424ae7b6: or r9, qword ptr [rbp - 0xa0]
    r9 = v2874;

    // 0x1424ae7c2: sub rsi, rdx
    rsi = t158;

    // 0x1424ae7c5: mov rax, qword ptr [rbp - 0x40]
    rax = v4771;

    // 0x1424ae7cd: sub r14, rsi
    r14 = v4979;

    // 0x1424ae7da: add r11, r14
    r11 = t159;

    // 0x1424ae7e1: or r15, rax
    r15 = v5208;

    // 0x1424ae7e4: or r9, qword ptr [rbp - 0x28]
    r9 = v5191;

    // 0x1424ae7e8: mov r14, qword ptr [rbp - 0x60]
    r14 = v3991;

    // 0x1424ae7ec: or r9, r14
    r9 = v5243;

    // 0x1424ae7ef: or r9, r15
    r9 = v5252;

    // 0x1424ae7f2: or r9, qword ptr [rbp - 0x18]
    r9 = v5259;

    // 0x1424ae7f6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3008;

    // 0x1424ae7fd: sub r8, r13
    r8 = t160;

    // 0x1424ae800: imul r8, r9
    r8 = v5275;

    // 0x1424ae804: add r8, r13
    r8 = t161;

    // 0x1424ae807: mov r12, r8
    r12 = v5287;

    // 0x1424ae80a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2805;

    // 0x1424ae811: sub r13, r8
    r13 = t162;

    // 0x1424ae814: imul r13, r9
    r13 = v5299;

    // 0x1424ae818: add r13, r8
    r13 = t163;

    // 0x1424ae81b: sub r8, rcx
    r8 = t164;

    // 0x1424ae81e: imul r8, r9
    r8 = v5319;

    // 0x1424ae822: add r8, rcx
    r8 = t165;

    // 0x1424ae82f: mov rcx, r10
    rcx = v5176;

    // 0x1424ae842: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1424ae846: mov r10, qword ptr [rbp - 8]
    r10 = v5092;

    // 0x1424ae853: mov r10, rdi
    r10 = v5111;

    // 0x1424ae856: shr r10, cl
    r10 = t166;

    // 0x1424ae85d: mov rcx, rdi
    rcx = v5111;

    // 0x1424ae860: sub rcx, r10
    rcx = t167;

    // 0x1424ae863: imul rcx, r9
    rcx = v5411;

    // 0x1424ae867: add rcx, r10
    rcx = t168;

    // 0x1424ae875: mov r8, qword ptr [rbp - 0x20]
    r8 = v2993;

    // 0x1424ae88d: imul rcx, r9
    rcx = v5465;

    // 0x1424ae8a6: mov r9, rax
    r9 = v5359;

    // 0x1424ae8a9: mov rax, qword ptr [rbp - 0x70]
    rax = v4022;

    // 0x1424ae8ad: add rax, qword ptr [rbp - 0x30]
    rax = t169;

    // 0x1424ae8b1: sub rax, rdx
    rax = t170;

    // 0x1424ae8be: add rcx, rax
    rcx = t171;

    // 0x1424ae8c8: sub rbx, rcx
    rbx = v5541;

    // 0x1424ae8d8: add rcx, rdx
    rcx = v5343;

    // 0x1424ae8ec: add rax, r8
    rax = v5577;

    // 0x1424ae8f6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2967;

    // 0x1424ae8fd: mov rax, qword ptr [rbp - 0x10]
    rax = v5033;

    // 0x1424ae901: add rax, rdi
    rax = t172;

    // 0x1424ae904: add rax, rsi
    rax = v5612;

    // 0x1424ae907: mov rcx, rax
    rcx = v5620;

    // 0x1424ae914: add rax, rcx
    rax = t173;

    // 0x1424ae917: add rax, r11
    rax = v5632;

    // 0x1424ae92b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3779;

    // 0x1424ae94e: add rcx, rsi
    rcx = v5673;

    // 0x1424ae95c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4460;

    // 0x1424ae960: or r8, qword ptr [rbp - 0x28]
    r8 = v4306;

    // 0x1424ae964: sub rsi, rcx
    rsi = v5669;

    // 0x1424ae971: add rdx, rsi
    rdx = v5712;

    // 0x1424ae978: sub rsi, rdx
    rsi = v5704;

    // 0x1424ae97b: mov r8, rsi
    r8 = v5726;

    // 0x1424ae988: add rsi, r8
    rsi = v5736;

    // 0x1424ae98f: add rax, rdi
    rax = v5608;

    // 0x1424ae992: add rax, rcx
    rax = v5750;

    // 0x1424ae995: add rax, rdx
    rax = v5758;

    // 0x1424ae998: add rax, rsi
    rax = v5766;

    // 0x1424ae9a8: add rcx, qword ptr [rbp - 8]
    rcx = t174;

    // 0x1424ae9ac: mov r12, r9
    r12 = v5507;

    // 0x1424ae9b6: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5589;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5640;

    // 0x14038d534: mov rsp, r12
    rsp = v5800;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;

    // 0x14038d56b: mov r12, rsp
    r12 = v6622;

    // 0x14013395e: mov rax, qword ptr [r12]
    rax = v5361;

    // 0x14013396c: add rcx, rax
    rcx = t185;

    // 0x14013397d: add rdx, rax
    rdx = t186;

    // 0x140133988: add rcx, qword ptr [r12 + 0xc0]
    rcx = t187;

    // 0x14013399a: add rax, rcx
    rax = t188;

    // 0x1424adfab: mov rbp, rsp
    rbp = v6714;

    // 0x1424adfb5: mov rax, qword ptr [r12]
    rax = v6654;

    // 0x1424adfbd: mov rax, qword ptr [r12 + 8]
    rax = v5331;

    // 0x1424adfd1: mov r14, qword ptr [r12 + 0x198]
    r14 = v6675;

    // 0x1424adfe3: xor rsi, r14
    rsi = t189;

    // 0x1424adff3: seta r15b
    r15 = t190;

    // 0x1424ae006: seta al
    rax = t191;

    // 0x1424ae01b: setb dl
    rdx = t192;

    // 0x1424ae025: or dl, r15b
    rdx = t193;

    // 0x1424ae028: movzx edi, dl
    rdi = t194;

    // 0x1424ae035: mov rdx, r8
    rdx = v6844;

    // 0x1424ae038: sub rdx, rsi
    rdx = t195;

    // 0x1424ae045: add r9, rdx
    r9 = t196;

    // 0x1424ae048: imul r9, rdi
    r9 = t197;

    // 0x1424ae04c: add rsi, rcx
    rsi = t198;

    // 0x1424ae04f: add rsi, r9
    rsi = t199;

    // 0x1424ae05c: xor rdx, r14
    rdx = t200;

    // 0x1424ae069: add r9, rdx
    r9 = t201;

    // 0x1424ae06c: mov r13, qword ptr [r12 + 0x30]
    r13 = v5423;

    // 0x1424ae080: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v5295;

    // 0x1424ae098: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1424ae0a0: mov r10, qword ptr [r12 + 0x170]
    r10 = v5311;

    // 0x1424ae0c7: xor rsi, r14
    rsi = t202;

    // 0x1424ae0ca: mov r9, r8
    r9 = v6844;

    // 0x1424ae0cd: sub r9, rsi
    r9 = t203;

    // 0x1424ae0da: add r10, r9
    r10 = t204;

    // 0x1424ae0dd: imul r10, rdi
    r10 = t205;

    // 0x1424ae0e1: add rsi, rcx
    rsi = t206;

    // 0x1424ae0e4: add rsi, r10
    rsi = t207;

    // 0x1424ae0f1: xor r10, r14
    r10 = t208;

    // 0x1424ae0f4: sub r8, r10
    r8 = t209;

    // 0x1424ae101: add r9, r8
    r9 = t210;

    // 0x1424ae104: imul r9, rdi
    r9 = t211;

    // 0x1424ae108: add r10, rcx
    r10 = t212;

    // 0x1424ae10b: add r10, r9
    r10 = t213;

    // 0x1424ae11c: xor r8, r14
    r8 = t214;

    // 0x1424ae12c: mov r11, rcx
    r11 = v7098;

    // 0x1424ae139: mov r10, rdx
    r10 = v6952;

    // 0x1424ae13c: xor r10, r9
    r10 = t215;

    // 0x1424ae13f: imul r10, r9
    r10 = t216;

    // 0x1424ae143: mov rcx, r10
    rcx = v7119;

    // 0x1424ae146: shr rcx, 0x3c
    rcx = t217;

    // 0x1424ae14a: mov rdi, r10
    rdi = v7119;

    // 0x1424ae14d: shr rdi, 0x20
    rdi = t218;

    // 0x1424ae151: shr rdi, cl
    rdi = t219;

    // 0x1424ae154: add r11, r8
    r11 = t220;

    // 0x1424ae15b: xor rdi, r10
    rdi = t221;

    // 0x1424ae15e: imul rdi, r9
    rdi = t222;

    // 0x1424ae16c: mov r9, rdx
    r9 = v6952;

    // 0x1424ae16f: xor r9, r8
    r9 = t223;

    // 0x1424ae172: imul r9, r8
    r9 = t224;

    // 0x1424ae176: mov rcx, r9
    rcx = v7189;

    // 0x1424ae179: shr rcx, 0x3c
    rcx = t225;

    // 0x1424ae17d: mov r10, r9
    r10 = v7189;

    // 0x1424ae180: shr r10, 0x20
    r10 = t226;

    // 0x1424ae184: shr r10, cl
    r10 = t227;

    // 0x1424ae187: xor r10, r9
    r10 = t228;

    // 0x1424ae18a: imul r10, r8
    r10 = t229;

    // 0x1424ae18e: xor r10, rdi
    r10 = t230;

    // 0x1424ae19b: add r8, r10
    r8 = t231;

    // 0x1424ae1a8: mov r11, rdx
    r11 = v6952;

    // 0x1424ae1ab: xor r11, r10
    r11 = t232;

    // 0x1424ae1ae: imul r11, r10
    r11 = t233;

    // 0x1424ae1b2: mov rcx, r11
    rcx = v7257;

    // 0x1424ae1b5: shr rcx, 0x3c
    rcx = t234;

    // 0x1424ae1b9: mov r9, r11
    r9 = v7257;

    // 0x1424ae1bc: shr r9, 0x20
    r9 = t235;

    // 0x1424ae1c0: shr r9, cl
    r9 = t236;

    // 0x1424ae1c3: xor r9, r11
    r9 = t237;

    // 0x1424ae1c6: imul r9, r10
    r9 = t238;

    // 0x1424ae1ca: xor r9, rdi
    r9 = t239;

    // 0x1424ae1d7: mov r11, rdx
    r11 = v6952;

    // 0x1424ae1da: xor r11, r10
    r11 = t240;

    // 0x1424ae1dd: imul r11, r10
    r11 = t241;

    // 0x1424ae1e1: mov rcx, r11
    rcx = v7315;

    // 0x1424ae1e4: shr rcx, 0x3c
    rcx = t242;

    // 0x1424ae1e8: mov rbx, r11
    rbx = v7315;

    // 0x1424ae1eb: shr rbx, 0x20
    rbx = t243;

    // 0x1424ae1ef: shr rbx, cl
    rbx = t244;

    // 0x1424ae1fc: xor rcx, r9
    rcx = t245;

    // 0x1424ae1ff: xor rbx, r11
    rbx = t246;

    // 0x1424ae202: imul rbx, r10
    rbx = t247;

    // 0x1424ae206: xor rbx, rdi
    rbx = t248;

    // 0x1424ae213: xor r9, rbx
    r9 = t249;

    // 0x1424ae220: xor r11, r14
    r11 = t250;

    // 0x1424ae234: add r10, r11
    r10 = t251;

    // 0x1424ae237: mov r11, r10
    r11 = v7402;

    // 0x1424ae243: or r9, rcx
    r9 = t252;

    // 0x1424ae246: sete bl
    rbx = t253;

    // 0x1424ae253: xor rdx, r9
    rdx = t254;

    // 0x1424ae256: imul rdx, r9
    rdx = t255;

    // 0x1424ae25a: mov rcx, rdx
    rcx = v7448;

    // 0x1424ae25d: shr rcx, 0x3c
    rcx = t256;

    // 0x1424ae261: mov r10, rdx
    r10 = v7448;

    // 0x1424ae264: shr r10, 0x20
    r10 = t257;

    // 0x1424ae268: shr r10, cl
    r10 = t258;

    // 0x1424ae279: xor r10, rdx
    r10 = t259;

    // 0x1424ae27c: imul r10, r9
    r10 = t260;

    // 0x1424ae280: xor r10, rdi
    r10 = t261;

    // 0x1424ae295: sete cl
    rcx = t262;

    // 0x1424ae298: and ecx, ebx
    rcx = t263;

    // 0x1424ae29a: imul rcx, r8
    rcx = t264;

    // 0x1424ae29e: mov r11, rcx
    r11 = v7530;

    // 0x1424ae2ab: mov r10, r13
    r10 = v6911;

    // 0x1424ae2ae: mov rdi, r13
    rdi = v6911;

    // 0x1424ae2b1: xor rdi, rsi
    rdi = t265;

    // 0x1424ae2b4: imul rdi, rsi
    rdi = t266;

    // 0x1424ae2b8: mov rcx, rdi
    rcx = v7549;

    // 0x1424ae2bb: shr rcx, 0x3c
    rcx = t267;

    // 0x1424ae2bf: mov rdx, rdi
    rdx = v7549;

    // 0x1424ae2c2: shr rdx, 0x20
    rdx = t268;

    // 0x1424ae2c6: shr rdx, cl
    rdx = t269;

    // 0x1424ae2c9: xor rdx, rdi
    rdx = t270;

    // 0x1424ae2d6: mov r9, r13
    r9 = v6911;

    // 0x1424ae2d9: xor r9, r8
    r9 = t271;

    // 0x1424ae2dc: imul r9, r8
    r9 = t272;

    // 0x1424ae2e0: mov rcx, r9
    rcx = v7596;

    // 0x1424ae2e3: shr rcx, 0x3c
    rcx = t273;

    // 0x1424ae2e7: mov rdi, r9
    rdi = v7596;

    // 0x1424ae2ea: shr rdi, 0x20
    rdi = t274;

    // 0x1424ae2ee: shr rdi, cl
    rdi = t275;

    // 0x1424ae2f1: imul rdx, rsi
    rdx = t276;

    // 0x1424ae2f5: xor rdi, r9
    rdi = t277;

    // 0x1424ae2f8: imul rdi, r8
    rdi = t278;

    // 0x1424ae2fc: xor rdi, rdx
    rdi = t279;

    // 0x1424ae309: mov r8, r13
    r8 = v6911;

    // 0x1424ae30c: xor r8, rsi
    r8 = t280;

    // 0x1424ae30f: imul r8, rsi
    r8 = t281;

    // 0x1424ae313: mov rcx, r8
    rcx = v7658;

    // 0x1424ae316: shr rcx, 0x3c
    rcx = t282;

    // 0x1424ae31a: mov r9, r8
    r9 = v7658;

    // 0x1424ae31d: shr r9, 0x20
    r9 = t283;

    // 0x1424ae321: shr r9, cl
    r9 = t284;

    // 0x1424ae32e: xor rcx, rdi
    rcx = t285;

    // 0x1424ae331: xor r9, r8
    r9 = t286;

    // 0x1424ae334: imul r9, rsi
    r9 = t287;

    // 0x1424ae338: xor r9, rdx
    r9 = t288;

    // 0x1424ae345: xor rsi, r9
    rsi = t289;

    // 0x1424ae348: mov r8d, r14d
    r8 = t290;

    // 0x1424ae34b: and r8d, eax
    r8 = t291;

    // 0x1424ae35f: sub rdi, r11
    rdi = t292;

    // 0x1424ae366: add rdi, 0xb2520
    rdi = t293;

    // 0x1424ae36d: imul rdi, r8
    rdi = t294;

    // 0x1424ae371: mov r13, rdi
    r13 = v7774;

    // 0x1424ae378: or rsi, rcx
    rsi = t295;

    // 0x1424ae37b: sete bl
    rbx = t296;

    // 0x1424ae38c: mov rdi, r10
    rdi = v7538;

    // 0x1424ae38f: xor rdi, rsi
    rdi = t297;

    // 0x1424ae392: imul rdi, rsi
    rdi = t298;

    // 0x1424ae396: mov rcx, rdi
    rcx = v7822;

    // 0x1424ae399: shr rcx, 0x3c
    rcx = t299;

    // 0x1424ae39d: mov r8, rdi
    r8 = v7822;

    // 0x1424ae3a0: shr r8, 0x20
    r8 = t300;

    // 0x1424ae3a4: shr r8, cl
    r8 = t301;

    // 0x1424ae3a7: xor r8, rdi
    r8 = t302;

    // 0x1424ae3aa: imul r8, rsi
    r8 = t303;

    // 0x1424ae3ae: and al, bl
    rax = t304;

    // 0x1424ae3b0: xor r8, rdx
    r8 = t305;

    // 0x1424ae3c2: sete sil
    rsi = t306;

    // 0x1424ae3c6: mov r8, rsi
    r8 = v7893;

    // 0x1424ae3d3: mov rdi, r10
    rdi = v7538;

    // 0x1424ae3d6: xor rdi, rsi
    rdi = t307;

    // 0x1424ae3d9: imul rdi, rsi
    rdi = t308;

    // 0x1424ae3dd: mov rcx, rdi
    rcx = v7908;

    // 0x1424ae3e0: shr rcx, 0x3c
    rcx = t309;

    // 0x1424ae3e4: mov r9, rdi
    r9 = v7908;

    // 0x1424ae3e7: shr r9, 0x20
    r9 = t310;

    // 0x1424ae3eb: shr r9, cl
    r9 = t311;

    // 0x1424ae3ee: movzx eax, al
    rax = t312;

    // 0x1424ae3f1: and r8d, eax
    r8 = t313;

    // 0x1424ae3f4: mov r10, r8
    r10 = v7942;

    // 0x1424ae3fb: xor r9, rdi
    r9 = t314;

    // 0x1424ae3fe: imul r9, rsi
    r9 = t315;

    // 0x1424ae402: xor r9, rdx
    r9 = t316;

    // 0x1424ae409: lea rbx, [r11 + r13]
    rbx = t317;

    // 0x1424ae40d: mov rax, r9
    rax = v7973;

    // 0x1424ae410: sub rax, rbx
    rax = t318;

    // 0x1424ae41d: mov r8, qword ptr [rbp - 0x20]
    r8 = v6939;

    // 0x1424ae421: mov rdi, r8
    rdi = v8005;

    // 0x1424ae424: xor rdi, rsi
    rdi = v8003;

    // 0x1424ae42b: mov rcx, rdi
    rcx = v8016;

    // 0x1424ae432: mov rdx, rdi
    rdx = v8016;

    // 0x1424ae44a: add r11, rax
    r11 = t319;

    // 0x1424ae45e: mov rdi, r8
    rdi = v8005;

    // 0x1424ae461: mov r12, r8
    r12 = v8005;

    // 0x1424ae464: xor rdi, rsi
    rdi = v8077;

    // 0x1424ae46b: mov rcx, rdi
    rcx = v8090;

    // 0x1424ae472: mov rax, rdi
    rax = v8090;

    // 0x1424ae490: mov rdi, r8
    rdi = v8005;

    // 0x1424ae493: xor rdi, rsi
    rdi = v8137;

    // 0x1424ae49a: mov rcx, rdi
    rcx = v8148;

    // 0x1424ae4a1: mov r9, rdi
    r9 = v8148;

    // 0x1424ae4cf: imul r11, r10
    r11 = t320;

    // 0x1424ae4d7: mov r8, r14
    r8 = v6764;

    // 0x1424ae4da: mov esi, r8d
    rsi = t321;

    // 0x1424ae4dd: and sil, r15b
    rsi = t322;

    // 0x1424ae4e0: add rbx, r11
    rbx = t323;

    // 0x1424ae4ed: sub r13, rbx
    r13 = t324;

    // 0x1424ae4f0: movzx esi, sil
    rsi = t325;

    // 0x1424ae4f8: imul r13, rsi
    r13 = t326;

    // 0x1424ae50c: mov rdi, r12
    rdi = v8081;

    // 0x1424ae50f: xor rdi, rsi
    rdi = v8286;

    // 0x1424ae516: mov rcx, rdi
    rcx = v8297;

    // 0x1424ae51d: mov r14, rdi
    r14 = v8297;

    // 0x1424ae547: mov r9, rsi
    r9 = v8368;

    // 0x1424ae554: mov rdi, r12
    rdi = v8081;

    // 0x1424ae557: xor rdi, rsi
    rdi = v8372;

    // 0x1424ae55e: mov rcx, rdi
    rcx = v8383;

    // 0x1424ae565: mov r14, rdi
    r14 = v8383;

    // 0x1424ae583: sub r14, rbx
    r14 = t327;

    // 0x1424ae586: sub r14, r13
    r14 = t328;

    // 0x1424ae593: add r11, r14
    r11 = t329;

    // 0x1424ae5a7: seta r14b
    r14 = t330;

    // 0x1424ae5ab: lea rax, [r11 + r13]
    rax = v8273;

    // 0x1424ae5b3: add rbx, rax
    rbx = t331;

    // 0x1424ae5c0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6926;

    // 0x1424ae5c4: mov rax, rdi
    rax = v8515;

    // 0x1424ae5c7: xor rax, rsi
    rax = t332;

    // 0x1424ae5ca: imul rax, rsi
    rax = t333;

    // 0x1424ae5ce: mov rcx, rax
    rcx = v8526;

    // 0x1424ae5d1: shr rcx, 0x3c
    rcx = t334;

    // 0x1424ae5d5: mov rdx, rax
    rdx = v8526;

    // 0x1424ae5d8: shr rdx, 0x20
    rdx = t335;

    // 0x1424ae5dc: shr rdx, cl
    rdx = t336;

    // 0x1424ae5e9: sub r10, rbx
    r10 = t337;

    // 0x1424ae5ec: xor rdx, rax
    rdx = t338;

    // 0x1424ae5ef: imul rdx, rsi
    rdx = t339;

    // 0x1424ae5fd: mov rbx, rdi
    rbx = v8515;

    // 0x1424ae600: mov r12, rdi
    r12 = v8515;

    // 0x1424ae603: xor rbx, rax
    rbx = t340;

    // 0x1424ae606: imul rbx, rax
    rbx = t341;

    // 0x1424ae60a: mov rcx, rbx
    rcx = v8589;

    // 0x1424ae60d: shr rcx, 0x3c
    rcx = t342;

    // 0x1424ae611: mov rsi, rbx
    rsi = v8589;

    // 0x1424ae614: shr rsi, 0x20
    rsi = t343;

    // 0x1424ae618: shr rsi, cl
    rsi = t344;

    // 0x1424ae61b: xor rsi, rbx
    rsi = t345;

    // 0x1424ae61e: imul rsi, rax
    rsi = t346;

    // 0x1424ae622: xor rdx, rsi
    rdx = t347;

    // 0x1424ae62f: mov rax, r12
    rax = v8580;

    // 0x1424ae632: mov r15, r12
    r15 = v8580;

    // 0x1424ae635: xor rax, rdi
    rax = t348;

    // 0x1424ae638: imul rax, rdi
    rax = t349;

    // 0x1424ae63c: mov rcx, rax
    rcx = v8649;

    // 0x1424ae63f: shr rcx, 0x3c
    rcx = t350;

    // 0x1424ae643: mov rbx, rax
    rbx = v8649;

    // 0x1424ae646: shr rbx, 0x20
    rbx = t351;

    // 0x1424ae64a: shr rbx, cl
    rbx = t352;

    // 0x1424ae657: xor rcx, rdx
    rcx = t353;

    // 0x1424ae65a: xor rbx, rax
    rbx = t354;

    // 0x1424ae65d: imul rbx, rdi
    rbx = t355;

    // 0x1424ae661: xor rbx, rsi
    rbx = t356;

    // 0x1424ae66e: xor rax, rbx
    rax = t357;

    // 0x1424ae671: mov edx, r8d
    rdx = t358;

    // 0x1424ae674: mov r12, r8
    r12 = v8228;

    // 0x1424ae677: and dl, r14b
    rdx = t359;

    // 0x1424ae67a: movzx edx, dl
    rdx = t360;

    // 0x1424ae681: imul r10, rdx
    r10 = t361;

    // 0x1424ae685: or rax, rcx
    rax = t362;

    // 0x1424ae688: sete dl
    rdx = t363;

    // 0x1424ae695: mov rax, r15
    rax = v8640;

    // 0x1424ae698: mov r8, r15
    r8 = v8640;

    // 0x1424ae69b: xor rax, r9
    rax = t364;

    // 0x1424ae69e: imul rax, r9
    rax = t365;

    // 0x1424ae6a2: mov rcx, rax
    rcx = v8767;

    // 0x1424ae6a5: shr rcx, 0x3c
    rcx = t366;

    // 0x1424ae6a9: mov rdi, rax
    rdi = v8767;

    // 0x1424ae6ac: shr rdi, 0x20
    rdi = t367;

    // 0x1424ae6b0: shr rdi, cl
    rdi = t368;

    // 0x1424ae6bd: mov r15, qword ptr [rbp - 0x10]
    r15 = v7148;

    // 0x1424ae6c1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7068;

    // 0x1424ae6c9: xor rdi, rax
    rdi = t369;

    // 0x1424ae6cc: imul rdi, r9
    rdi = t370;

    // 0x1424ae6d0: and dl, r14b
    rdx = t371;

    // 0x1424ae6d3: xor rdi, rsi
    rdi = t372;

    // 0x1424ae6e6: sete r15b
    r15 = t373;

    // 0x1424ae6ea: movzx eax, dl
    rax = t374;

    // 0x1424ae6ed: and r15d, eax
    r15 = t375;

    // 0x1424ae6fa: mov rdx, r8
    rdx = v8758;

    // 0x1424ae6fd: xor rdx, rax
    rdx = t376;

    // 0x1424ae700: imul rdx, rax
    rdx = t377;

    // 0x1424ae704: mov rcx, rdx
    rcx = v8880;

    // 0x1424ae707: shr rcx, 0x3c
    rcx = t378;

    // 0x1424ae70b: mov r14, rdx
    r14 = v8880;

    // 0x1424ae70e: shr r14, 0x20
    r14 = t379;

    // 0x1424ae712: shr r14, cl
    r14 = t380;

    // 0x1424ae715: xor r14, rdx
    r14 = t381;

    // 0x1424ae718: imul r14, rax
    r14 = t382;

    // 0x1424ae71c: xor r14, rsi
    r14 = t383;

    // 0x1424ae71f: mov rsi, qword ptr [rbp - 8]
    rsi = v8213;

    // 0x1424ae723: add rsi, qword ptr [rbp - 0x48]
    rsi = t384;

    // 0x1424ae727: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7534;

    // 0x1424ae72b: sub r14, rdx
    r14 = t385;

    // 0x1424ae72e: mov rax, r14
    rax = v8939;

    // 0x1424ae731: sub rax, rsi
    rax = t386;

    // 0x1424ae734: sub rax, r13
    rax = t387;

    // 0x1424ae737: sub rax, r11
    rax = v8957;

    // 0x1424ae73a: sub rax, r10
    rax = t388;

    // 0x1424ae747: add rcx, rax
    rcx = t389;

    // 0x1424ae74a: mov rax, qword ptr [rbp - 0x30]
    rax = v6736;

    // 0x1424ae74e: add rax, rdx
    rax = t390;

    // 0x1424ae755: mov r13, rsi
    r13 = v8929;

    // 0x1424ae758: add r13, rax
    r13 = t391;

    // 0x1424ae75b: add r13, qword ptr [rbp - 0x38]
    r13 = t392;

    // 0x1424ae75f: add r13, r10
    r13 = t393;

    // 0x1424ae762: imul rcx, r15
    rcx = t394;

    // 0x1424ae770: add r13, rax
    r13 = t395;

    // 0x1424ae773: add r13, rcx
    r13 = t396;

    // 0x1424ae77a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7538;

    // 0x1424ae77e: mov rax, rdi
    rax = v9071;

    // 0x1424ae781: shr rax, 0x22
    rax = t397;

    // 0x1424ae78a: mov esi, eax
    rsi = t398;

    // 0x1424ae78c: or esi, ecx
    rsi = t399;

    // 0x1424ae78e: sub eax, esi
    rax = t400;

    // 0x1424ae790: add eax, ecx
    rax = t401;

    // 0x1424ae792: shl rax, 0x22
    rax = t402;

    // 0x1424ae7a0: and rcx, rdi
    rcx = t403;

    // 0x1424ae7a3: or rcx, rax
    rcx = t404;

    // 0x1424ae7a6: mov r10, r12
    r10 = v8717;

    // 0x1424ae7a9: mov eax, r10d
    rax = t405;

    // 0x1424ae7ac: not al
    rax = t406;

    // 0x1424ae7ae: movzx r9d, al
    r9 = t407;

    // 0x1424ae7b2: and r9d, 1
    r9 = t408;

    // 0x1424ae7b6: or r9, qword ptr [rbp - 0xa0]
    r9 = t409;

    // 0x1424ae7c2: sub rsi, rdx
    rsi = t410;

    // 0x1424ae7c5: mov rax, qword ptr [rbp - 0x40]
    rax = v8728;

    // 0x1424ae7c9: imul rsi, rax
    rsi = t411;

    // 0x1424ae7cd: sub r14, rsi
    r14 = t412;

    // 0x1424ae7da: add r11, r14
    r11 = t413;

    // 0x1424ae7dd: imul r11, r15
    r11 = t414;

    // 0x1424ae7e1: or r15, rax
    r15 = t415;

    // 0x1424ae7e4: or r9, qword ptr [rbp - 0x28]
    r9 = t416;

    // 0x1424ae7e8: mov r14, qword ptr [rbp - 0x60]
    r14 = v7942;

    // 0x1424ae7ec: or r9, r14
    r9 = t417;

    // 0x1424ae7ef: or r9, r15
    r9 = t418;

    // 0x1424ae7f2: or r9, qword ptr [rbp - 0x18]
    r9 = v9223;

    // 0x1424ae7f6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6954;

    // 0x1424ae7fd: sub r8, r13
    r8 = t419;

    // 0x1424ae800: imul r8, r9
    r8 = t420;

    // 0x1424ae804: add r8, r13
    r8 = t421;

    // 0x1424ae807: mov r12, r8
    r12 = v9251;

    // 0x1424ae80a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6749;

    // 0x1424ae811: sub r13, r8
    r13 = t422;

    // 0x1424ae814: imul r13, r9
    r13 = t423;

    // 0x1424ae818: add r13, r8
    r13 = t424;

    // 0x1424ae81b: sub r8, rcx
    r8 = t425;

    // 0x1424ae81e: imul r8, r9
    r8 = t426;

    // 0x1424ae822: add r8, rcx
    r8 = t427;

    // 0x1424ae82f: mov rcx, r10
    rcx = v9136;

    // 0x1424ae832: xor rdx, r10
    rdx = t428;

    // 0x1424ae83f: xor rbx, r10
    rbx = t429;

    // 0x1424ae842: mov rax, qword ptr [rbp - 0x68]
    rax = v6631;

    // 0x1424ae846: mov r10, qword ptr [rbp - 8]
    r10 = v9052;

    // 0x1424ae84d: xor cl, 0xb8
    rcx = t430;

    // 0x1424ae850: add cl, 0xbb
    rcx = t431;

    // 0x1424ae853: mov r10, rdi
    r10 = v9071;

    // 0x1424ae856: shr r10, cl
    r10 = t432;

    // 0x1424ae85d: mov rcx, rdi
    rcx = v9071;

    // 0x1424ae860: sub rcx, r10
    rcx = t433;

    // 0x1424ae863: imul rcx, r9
    rcx = t434;

    // 0x1424ae867: add rcx, r10
    rcx = t435;

    // 0x1424ae875: mov r8, qword ptr [rbp - 0x20]
    r8 = v6939;

    // 0x1424ae879: sub r8, qword ptr [rbp - 0x98]
    r8 = t436;

    // 0x1424ae88a: add rcx, r8
    rcx = t437;

    // 0x1424ae88d: imul rcx, r9
    rcx = t438;

    // 0x1424ae891: add rcx, qword ptr [rbp - 0x90]
    rcx = t439;

    // 0x1424ae8a6: mov r9, rax
    r9 = v9323;

    // 0x1424ae8a9: mov rax, qword ptr [rbp - 0x70]
    rax = v7973;

    // 0x1424ae8ad: add rax, qword ptr [rbp - 0x30]
    rax = t440;

    // 0x1424ae8b1: sub rax, rdx
    rax = t441;

    // 0x1424ae8be: add rcx, rax
    rcx = t442;

    // 0x1424ae8c1: imul rcx, r14
    rcx = t443;

    // 0x1424ae8c5: sub rbx, rdx
    rbx = t444;

    // 0x1424ae8c8: sub rbx, rcx
    rbx = t445;

    // 0x1424ae8d5: add r8, rbx
    r8 = t446;

    // 0x1424ae8d8: add rcx, rdx
    rcx = t447;

    // 0x1424ae8e5: add rax, rcx
    rax = t448;

    // 0x1424ae8e8: imul r8, r15
    r8 = t449;

    // 0x1424ae8ec: add rax, r8
    rax = t450;

    // 0x1424ae8f6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6913;

    // 0x1424ae8fd: mov rax, qword ptr [rbp - 0x10]
    rax = v8993;

    // 0x1424ae901: add rax, rdi
    rax = t451;

    // 0x1424ae904: add rax, rsi
    rax = t452;

    // 0x1424ae907: mov rcx, rax
    rcx = v9584;

    // 0x1424ae914: add rax, rcx
    rax = t453;

    // 0x1424ae917: add rax, r11
    rax = t454;

    // 0x1424ae92b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7727;

    // 0x1424ae932: imul rax, rsi
    rax = t455;

    // 0x1424ae940: imul rsi, rcx
    rsi = t456;

    // 0x1424ae94e: add rcx, rsi
    rcx = t457;

    // 0x1424ae951: add rcx, 0xdf5f4
    rcx = t458;

    // 0x1424ae958: imul rcx, r14
    rcx = t459;

    // 0x1424ae95c: mov r8, qword ptr [rbp - 0x18]
    r8 = v8414;

    // 0x1424ae960: or r8, qword ptr [rbp - 0x28]
    r8 = v8260;

    // 0x1424ae964: sub rsi, rcx
    rsi = t460;

    // 0x1424ae971: add rdx, rsi
    rdx = t461;

    // 0x1424ae974: imul rdx, r8
    rdx = t462;

    // 0x1424ae978: sub rsi, rdx
    rsi = t463;

    // 0x1424ae97b: mov r8, rsi
    r8 = v9690;

    // 0x1424ae988: add rsi, r8
    rsi = t464;

    // 0x1424ae98b: imul rsi, r15
    rsi = t465;

    // 0x1424ae98f: add rax, rdi
    rax = t466;

    // 0x1424ae992: add rax, rcx
    rax = t467;

    // 0x1424ae995: add rax, rdx
    rax = t468;

    // 0x1424ae998: add rax, rsi
    rax = t469;

    // 0x1424ae9a5: add rcx, rax
    rcx = t470;

    // 0x1424ae9a8: add rcx, qword ptr [rbp - 8]
    rcx = t471;

    // 0x1424ae9ac: mov r12, r9
    r12 = v9471;

    // 0x1424ae9b6: pop rbp
    rbp = v5810;

    // 0x1403a9a40: mov rsp, r12
    rsp = v9764;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9295;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9387;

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
    r9 = v9259;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9441;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9275;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a9a50: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14043fa68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141998844: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141998855: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424adfaa: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424adfb9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1424adfc2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t556;
    *(uint8_t*)0x7fff001fed7e = t557;
    *(uint8_t*)0x7fff001fed7d = t558;
    *(uint8_t*)0x7fff001fed7c = t559;
    *(uint8_t*)0x7fff001fed7b = t560;
    *(uint8_t*)0x7fff001fed7a = t561;
    *(uint8_t*)0x7fff001fed79 = t562;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1424adff0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x84cb3a66ec92e5d6;

    // 0x1424ae003: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xed9c7c73e459a0ee;

    // 0x1424ae013: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xed9c7c73e459a0ed;

    // 0x1424ae01e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2874;

    // 0x1424ae079: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2967;

    // 0x1424ae088: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t563;
    *(uint8_t*)0x7fff001fedbe = t564;
    *(uint8_t*)0x7fff001fedbd = t565;
    *(uint8_t*)0x7fff001fedbc = t566;
    *(uint8_t*)0x7fff001fedbb = t567;
    *(uint8_t*)0x7fff001fedba = t568;
    *(uint8_t*)0x7fff001fedb9 = t569;
    *(uint64_t*)0x7fff001fedb8 = v2980;

    // 0x1424ae094: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x1424ae0a8: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t570;
    *(uint8_t*)0x7fff001fed8e = t571;
    *(uint8_t*)0x7fff001fed8d = t572;
    *(uint8_t*)0x7fff001fed8c = t573;
    *(uint8_t*)0x7fff001fed8b = t574;
    *(uint8_t*)0x7fff001fed8a = t575;
    *(uint8_t*)0x7fff001fed89 = t576;
    *(uint64_t*)0x7fff001fed88 = v3008;

    // 0x1424ae0b9: mov qword ptr [r10 + rsi], r9
    *(uint64_t*)0x7fff001fed70 = v2957;

    // 0x1424ae10e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3122;

    // 0x1424ae157: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x1424ae223: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x99;
    *(uint8_t*)0x7fff001fed9e = 0x4a;
    *(uint8_t*)0x7fff001fed9d = 0xd;
    *(uint8_t*)0x7fff001fed9c = 0x3a;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0xf2;
    *(uint8_t*)0x7fff001fed99 = 0x79;
    *(uint64_t*)0x7fff001fed98 = v3436;

    // 0x1424ae23a: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3456;

    // 0x1424ae275: mov qword ptr [rcx + rsi], r11
    *(uint64_t*)0x7fff001fed70 = v3464;

    // 0x1424ae28d: cmp r10, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x1424ae298: and ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1424ae34e: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3779;

    // 0x1424ae362: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t579;
    *(uint8_t*)0x7fff001fede6 = t580;
    *(uint8_t*)0x7fff001fede5 = t581;
    *(uint8_t*)0x7fff001fede4 = t582;
    *(uint8_t*)0x7fff001fede3 = t583;
    *(uint8_t*)0x7fff001fede2 = t584;
    *(uint8_t*)0x7fff001fede1 = t585;
    *(uint64_t*)0x7fff001fede0 = v3588;

    // 0x1424ae374: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3826;

    // 0x1424ae388: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t586;
    *(uint8_t*)0x7fff001fedde = t587;
    *(uint8_t*)0x7fff001feddd = t588;
    *(uint8_t*)0x7fff001feddc = t589;
    *(uint8_t*)0x7fff001feddb = t590;
    *(uint8_t*)0x7fff001fedda = t591;
    *(uint8_t*)0x7fff001fedd9 = t592;
    *(uint64_t*)0x7fff001fedd8 = v3592;

    // 0x1424ae3bf: cmp r8, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x1424ae3f7: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3991;

    // 0x1424ae405: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t594;
    *(uint8_t*)0x7fff001fedc6 = t595;
    *(uint8_t*)0x7fff001fedc5 = t596;
    *(uint8_t*)0x7fff001fedc4 = t597;
    *(uint8_t*)0x7fff001fedc3 = t598;
    *(uint8_t*)0x7fff001fedc2 = t599;
    *(uint8_t*)0x7fff001fedc1 = t600;
    *(uint64_t*)0x7fff001fedc0 = v4022;

    // 0x1424ae43c: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1424ae4d3: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4262;

    // 0x1424ae4f4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4306;

    // 0x1424ae540: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa0921edeadbbbb8c;

    // 0x1424ae575: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4460;

    // 0x1424ae5a4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5856ced35280d55e;

    // 0x1424ae5af: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4538;

    // 0x1424ae67d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4771;

    // 0x1424ae6c5: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001fed77 = 0xcf;
    *(uint8_t*)0x7fff001fed76 = 0x2d;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0x3e;
    *(uint8_t*)0x7fff001fed73 = 0xfa;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0xfd;
    *(uint64_t*)0x7fff001fed70 = v4841;

    // 0x1424ae6e3: cmp rdi, rax
    *(bytes<0>*)<sym> = t601;

    // 0x1424ae751: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t606;
    *(uint8_t*)0x7fff001fee22 = t607;
    *(uint8_t*)0x7fff001fee21 = t608;
    *(uint64_t*)0x7fff001fee20 = v5033;

    // 0x1424ae776: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t609;
    *(uint8_t*)0x7fff001fee2e = t610;
    *(uint8_t*)0x7fff001fee2d = t611;
    *(uint8_t*)0x7fff001fee2c = t612;
    *(uint8_t*)0x7fff001fee2b = t613;
    *(uint8_t*)0x7fff001fee2a = t614;
    *(uint8_t*)0x7fff001fee29 = t615;
    *(uint64_t*)0x7fff001fee28 = v5092;

    // 0x1424ae78a: mov esi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1424ae78c: or esi, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1424ae78e: sub eax, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1424ae790: add eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1424ae84a: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v5361;

    // 0x1424ae859: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v5331;

    // 0x1424ae86a: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v5423;

    // 0x1424ae86e: mov qword ptr [rax + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t641;
    *(uint8_t*)0x7fff001fef2e = t642;
    *(uint8_t*)0x7fff001fef2d = t643;
    *(uint8_t*)0x7fff001fef2c = t644;
    *(uint8_t*)0x7fff001fef2b = t645;
    *(uint8_t*)0x7fff001fef2a = t646;
    *(uint8_t*)0x7fff001fef29 = t647;
    *(uint64_t*)0x7fff001fef28 = v5295;

    // 0x1424ae898: mov qword ptr [rax + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5477;

    // 0x1424ae89f: mov qword ptr [rax + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v5311;

    // 0x1424ae8ef: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5589;

    // 0x1424ae91a: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t655;
    *(uint8_t*)0x7fff001fefe6 = t656;
    *(uint8_t*)0x7fff001fefe5 = t657;
    *(uint8_t*)0x7fff001fefe4 = t658;
    *(uint8_t*)0x7fff001fefe3 = t659;
    *(uint8_t*)0x7fff001fefe2 = t660;
    *(uint8_t*)0x7fff001fefe1 = t661;
    *(uint64_t*)0x7fff001fefe0 = v5640;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5814;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5497;
    *(uint8_t*)0x7fff001fefee = v5498;
    *(uint8_t*)0x7fff001fefed = v5499;
    *(uint8_t*)0x7fff001fefec = v5500;
    *(uint8_t*)0x7fff001fefeb = v5501;
    *(uint8_t*)0x7fff001fefea = v5502;
    *(uint8_t*)0x7fff001fefe9 = v5503;
    *(uint128_t*)0x7fff001fefe8 = v5900;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t663;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5961;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v6052;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t665;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v6113;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5486;
    *(uint8_t*)0x7fff001fef6e = v5487;
    *(uint8_t*)0x7fff001fef6d = v5488;
    *(uint8_t*)0x7fff001fef6c = v5489;
    *(uint8_t*)0x7fff001fef6b = v5490;
    *(uint8_t*)0x7fff001fef6a = v5491;
    *(uint8_t*)0x7fff001fef69 = v5492;
    *(uint128_t*)0x7fff001fef68 = v6144;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5443;
    *(uint8_t*)0x7fff001fef66 = v5444;
    *(uint8_t*)0x7fff001fef65 = v5445;
    *(uint8_t*)0x7fff001fef64 = v5446;
    *(uint8_t*)0x7fff001fef63 = v5447;
    *(uint8_t*)0x7fff001fef62 = v5448;
    *(uint8_t*)0x7fff001fef61 = v5449;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6175;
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
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6356;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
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
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6447;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5432;
    *(uint8_t*)0x7fff001feeae = v5433;
    *(uint8_t*)0x7fff001feead = v5434;
    *(uint8_t*)0x7fff001feeac = v5435;
    *(uint8_t*)0x7fff001feeab = v5436;
    *(uint8_t*)0x7fff001feeaa = v5437;
    *(uint8_t*)0x7fff001feea9 = v5438;
    *(uint128_t*)0x7fff001feea8 = v6508;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5399;
    *(uint8_t*)0x7fff001fee86 = v5400;
    *(uint8_t*)0x7fff001fee85 = v5401;
    *(uint8_t*)0x7fff001fee84 = v5402;
    *(uint8_t*)0x7fff001fee83 = v5403;
    *(uint8_t*)0x7fff001fee82 = v5404;
    *(uint8_t*)0x7fff001fee81 = v5405;
    *(uint8_t*)0x7fff001fee7f = v5364;
    *(uint8_t*)0x7fff001fee7e = v5365;
    *(uint8_t*)0x7fff001fee7d = v5366;
    *(uint8_t*)0x7fff001fee7c = v5367;
    *(uint8_t*)0x7fff001fee7b = v5368;
    *(uint8_t*)0x7fff001fee7a = v5369;
    *(uint8_t*)0x7fff001fee79 = v5370;
    *(uint128_t*)0x7fff001fee78 = v6599;

    // 0x14013396f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t672;
    *(uint8_t*)0x7fff001fee7e = t673;
    *(uint8_t*)0x7fff001fee7d = t674;
    *(uint8_t*)0x7fff001fee7c = t675;
    *(uint8_t*)0x7fff001fee7b = t676;
    *(uint8_t*)0x7fff001fee7a = t677;
    *(uint8_t*)0x7fff001fee79 = t678;
    *(uint64_t*)0x7fff001fee78 = v6654;

    // 0x140133980: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t679;
    *(uint8_t*)0x7fff001ff016 = t680;
    *(uint8_t*)0x7fff001ff015 = t681;
    *(uint8_t*)0x7fff001ff014 = t682;
    *(uint8_t*)0x7fff001ff013 = t683;
    *(uint8_t*)0x7fff001ff012 = t684;
    *(uint8_t*)0x7fff001ff011 = t685;
    *(uint64_t*)0x7fff001ff010 = v6675;

    // 0x1424adfaa: push rbp
    *(uint8_t*)0x7fff001fee67 = t686;
    *(uint8_t*)0x7fff001fee66 = t687;
    *(uint8_t*)0x7fff001fee65 = t688;
    *(uint8_t*)0x7fff001fee64 = t689;
    *(uint8_t*)0x7fff001fee63 = t690;
    *(uint8_t*)0x7fff001fee62 = t691;
    *(uint8_t*)0x7fff001fee61 = t692;
    *(uint64_t*)0x7fff001fee60 = v5810;

    // 0x1424adfb9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee37 = t693;
    *(uint8_t*)0x7fff001fee36 = t694;
    *(uint8_t*)0x7fff001fee35 = t695;
    *(uint8_t*)0x7fff001fee34 = t696;
    *(uint8_t*)0x7fff001fee33 = t697;
    *(uint8_t*)0x7fff001fee32 = t698;
    *(uint8_t*)0x7fff001fee31 = t699;
    *(uint64_t*)0x7fff001fee30 = v6736;

    // 0x1424adfc2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedaf = t700;
    *(uint8_t*)0x7fff001fedae = t701;
    *(uint8_t*)0x7fff001fedad = t702;
    *(uint8_t*)0x7fff001fedac = t703;
    *(uint8_t*)0x7fff001fedab = t704;
    *(uint8_t*)0x7fff001fedaa = t705;
    *(uint8_t*)0x7fff001feda9 = t706;
    *(uint64_t*)0x7fff001feda8 = v6749;

    // 0x1424adff0: cmp r14, rax
    *(bytes<0>*)<sym> = t707;

    // 0x1424ae003: cmp r14, rdx
    *(bytes<0>*)<sym> = t708;

    // 0x1424ae013: cmp r14, rdx
    *(bytes<0>*)<sym> = t709;

    // 0x1424ae01e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6818;

    // 0x1424ae028: movzx edi, dl
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x1424ae079: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v6913;

    // 0x1424ae088: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedef = t712;
    *(uint8_t*)0x7fff001fedee = t713;
    *(uint8_t*)0x7fff001feded = t714;
    *(uint8_t*)0x7fff001fedec = t715;
    *(uint8_t*)0x7fff001fedeb = t716;
    *(uint8_t*)0x7fff001fedea = t717;
    *(uint8_t*)0x7fff001fede9 = t718;
    *(uint64_t*)0x7fff001fede8 = v6926;

    // 0x1424ae094: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6939;

    // 0x1424ae0a8: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fedbf = t719;
    *(uint8_t*)0x7fff001fedbe = t720;
    *(uint8_t*)0x7fff001fedbd = t721;
    *(uint8_t*)0x7fff001fedbc = t722;
    *(uint8_t*)0x7fff001fedbb = t723;
    *(uint8_t*)0x7fff001fedba = t724;
    *(uint8_t*)0x7fff001fedb9 = t725;
    *(uint64_t*)0x7fff001fedb8 = v6954;

    // 0x1424ae0b9: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001feda7 = t726;
    *(uint8_t*)0x7fff001feda6 = t727;
    *(uint8_t*)0x7fff001feda5 = t728;
    *(uint8_t*)0x7fff001feda4 = t729;
    *(uint8_t*)0x7fff001feda3 = t730;
    *(uint8_t*)0x7fff001feda2 = t731;
    *(uint8_t*)0x7fff001feda1 = t732;
    *(uint64_t*)0x7fff001feda0 = v6903;

    // 0x1424ae10e: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fede7 = t733;
    *(uint8_t*)0x7fff001fede6 = t734;
    *(uint8_t*)0x7fff001fede5 = t735;
    *(uint8_t*)0x7fff001fede4 = t736;
    *(uint8_t*)0x7fff001fede3 = t737;
    *(uint8_t*)0x7fff001fede2 = t738;
    *(uint8_t*)0x7fff001fede1 = t739;
    *(uint64_t*)0x7fff001fede0 = v7068;

    // 0x1424ae157: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee57 = t740;
    *(uint8_t*)0x7fff001fee56 = t741;
    *(uint8_t*)0x7fff001fee55 = t742;
    *(uint8_t*)0x7fff001fee54 = t743;
    *(uint8_t*)0x7fff001fee53 = t744;
    *(uint8_t*)0x7fff001fee52 = t745;
    *(uint8_t*)0x7fff001fee51 = t746;
    *(uint64_t*)0x7fff001fee50 = v7148;

    // 0x1424ae223: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedcf = t747;
    *(uint8_t*)0x7fff001fedce = t748;
    *(uint8_t*)0x7fff001fedcd = t749;
    *(uint8_t*)0x7fff001fedcc = t750;
    *(uint8_t*)0x7fff001fedcb = t751;
    *(uint8_t*)0x7fff001fedca = t752;
    *(uint8_t*)0x7fff001fedc9 = t753;
    *(uint64_t*)0x7fff001fedc8 = v7382;

    // 0x1424ae23a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fedd7 = t754;
    *(uint8_t*)0x7fff001fedd6 = t755;
    *(uint8_t*)0x7fff001fedd5 = t756;
    *(uint8_t*)0x7fff001fedd4 = t757;
    *(uint8_t*)0x7fff001fedd3 = t758;
    *(uint8_t*)0x7fff001fedd2 = t759;
    *(uint8_t*)0x7fff001fedd1 = t760;
    *(uint64_t*)0x7fff001fedd0 = v7402;

    // 0x1424ae275: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001feda7 = t761;
    *(uint8_t*)0x7fff001feda6 = t762;
    *(uint8_t*)0x7fff001feda5 = t763;
    *(uint8_t*)0x7fff001feda4 = t764;
    *(uint8_t*)0x7fff001feda3 = t765;
    *(uint8_t*)0x7fff001feda2 = t766;
    *(uint8_t*)0x7fff001feda1 = t767;
    *(uint64_t*)0x7fff001feda0 = v7410;

    // 0x1424ae28d: cmp r10, rcx
    *(bytes<0>*)<sym> = t768;

    // 0x1424ae298: and ecx, ebx
    *(bytes<0>*)<sym> = t769;

    // 0x1424ae348: mov r8d, r14d
    *(bytes<0>*)<sym> = t770;

    // 0x1424ae34b: and r8d, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1424ae34e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001feddf = t772;
    *(uint8_t*)0x7fff001fedde = t773;
    *(uint8_t*)0x7fff001feddd = t774;
    *(uint8_t*)0x7fff001feddc = t775;
    *(uint8_t*)0x7fff001feddb = t776;
    *(uint8_t*)0x7fff001fedda = t777;
    *(uint8_t*)0x7fff001fedd9 = t778;
    *(uint64_t*)0x7fff001fedd8 = v7727;

    // 0x1424ae362: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee17 = t779;
    *(uint8_t*)0x7fff001fee16 = t780;
    *(uint8_t*)0x7fff001fee15 = t781;
    *(uint8_t*)0x7fff001fee14 = t782;
    *(uint8_t*)0x7fff001fee13 = t783;
    *(uint8_t*)0x7fff001fee12 = t784;
    *(uint8_t*)0x7fff001fee11 = t785;
    *(uint64_t*)0x7fff001fee10 = v7534;

    // 0x1424ae374: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee1f = t786;
    *(uint8_t*)0x7fff001fee1e = t787;
    *(uint8_t*)0x7fff001fee1d = t788;
    *(uint8_t*)0x7fff001fee1c = t789;
    *(uint8_t*)0x7fff001fee1b = t790;
    *(uint8_t*)0x7fff001fee1a = t791;
    *(uint8_t*)0x7fff001fee19 = t792;
    *(uint64_t*)0x7fff001fee18 = v7774;

    // 0x1424ae388: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fee0f = t793;
    *(uint8_t*)0x7fff001fee0e = t794;
    *(uint8_t*)0x7fff001fee0d = t795;
    *(uint8_t*)0x7fff001fee0c = t796;
    *(uint8_t*)0x7fff001fee0b = t797;
    *(uint8_t*)0x7fff001fee0a = t798;
    *(uint8_t*)0x7fff001fee09 = t799;
    *(uint64_t*)0x7fff001fee08 = v7538;

    // 0x1424ae3bf: cmp r8, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x1424ae3ee: movzx eax, al
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x1424ae3f1: and r8d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1424ae3f7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fee07 = t804;
    *(uint8_t*)0x7fff001fee06 = t805;
    *(uint8_t*)0x7fff001fee05 = t806;
    *(uint8_t*)0x7fff001fee04 = t807;
    *(uint8_t*)0x7fff001fee03 = t808;
    *(uint8_t*)0x7fff001fee02 = t809;
    *(uint8_t*)0x7fff001fee01 = t810;
    *(uint64_t*)0x7fff001fee00 = v7942;

    // 0x1424ae405: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedf7 = t811;
    *(uint8_t*)0x7fff001fedf6 = t812;
    *(uint8_t*)0x7fff001fedf5 = t813;
    *(uint8_t*)0x7fff001fedf4 = t814;
    *(uint8_t*)0x7fff001fedf3 = t815;
    *(uint8_t*)0x7fff001fedf2 = t816;
    *(uint8_t*)0x7fff001fedf1 = t817;
    *(uint64_t*)0x7fff001fedf0 = v7973;

    // 0x1424ae43c: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v6631;

    // 0x1424ae4d3: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee5f = t818;
    *(uint8_t*)0x7fff001fee5e = t819;
    *(uint8_t*)0x7fff001fee5d = t820;
    *(uint8_t*)0x7fff001fee5c = t821;
    *(uint8_t*)0x7fff001fee5b = t822;
    *(uint8_t*)0x7fff001fee5a = t823;
    *(uint8_t*)0x7fff001fee59 = t824;
    *(uint64_t*)0x7fff001fee58 = v8213;

    // 0x1424ae4da: mov esi, r8d
    *(bytes<0>*)<sym> = t825;

    // 0x1424ae4f0: movzx esi, sil
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x1424ae4f4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = t828;
    *(uint8_t*)0x7fff001fee3e = t829;
    *(uint8_t*)0x7fff001fee3d = t830;
    *(uint8_t*)0x7fff001fee3c = t831;
    *(uint8_t*)0x7fff001fee3b = t832;
    *(uint8_t*)0x7fff001fee3a = t833;
    *(uint8_t*)0x7fff001fee39 = t834;
    *(uint64_t*)0x7fff001fee38 = v8260;

    // 0x1424ae540: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa0921edeadbbbb8c;

    // 0x1424ae575: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8414;

    // 0x1424ae5a4: cmp r8, rax
    *(bytes<0>*)<sym> = t835;

    // 0x1424ae5af: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee2f = t836;
    *(uint8_t*)0x7fff001fee2e = t837;
    *(uint8_t*)0x7fff001fee2d = t838;
    *(uint8_t*)0x7fff001fee2c = t839;
    *(uint8_t*)0x7fff001fee2b = t840;
    *(uint8_t*)0x7fff001fee2a = t841;
    *(uint8_t*)0x7fff001fee29 = t842;
    *(uint64_t*)0x7fff001fee28 = v8492;

    // 0x1424ae671: mov edx, r8d
    *(bytes<0>*)<sym> = t825;

    // 0x1424ae67a: movzx edx, dl
    *(bytes<0>*)<sym> = t843;
    *(bytes<0>*)<sym> = t844;

    // 0x1424ae67d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee27 = t845;
    *(uint8_t*)0x7fff001fee26 = t846;
    *(uint8_t*)0x7fff001fee25 = t847;
    *(uint8_t*)0x7fff001fee24 = t848;
    *(uint8_t*)0x7fff001fee23 = t849;
    *(uint8_t*)0x7fff001fee22 = t850;
    *(uint8_t*)0x7fff001fee21 = t851;
    *(uint64_t*)0x7fff001fee20 = v8728;

    // 0x1424ae6c5: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001feda7 = t852;
    *(uint8_t*)0x7fff001feda6 = t853;
    *(uint8_t*)0x7fff001feda5 = t854;
    *(uint8_t*)0x7fff001feda4 = t855;
    *(uint8_t*)0x7fff001feda3 = t856;
    *(uint8_t*)0x7fff001feda2 = t857;
    *(uint8_t*)0x7fff001feda1 = t858;
    *(uint64_t*)0x7fff001feda0 = v8798;

    // 0x1424ae6e3: cmp rdi, rax
    *(bytes<0>*)<sym> = t859;

    // 0x1424ae6ea: movzx eax, dl
    *(bytes<0>*)<sym> = t860;
    *(bytes<0>*)<sym> = t861;

    // 0x1424ae6ed: and r15d, eax
    *(bytes<0>*)<sym> = t862;

    // 0x1424ae751: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t863;
    *(uint8_t*)0x7fff001fee56 = t864;
    *(uint8_t*)0x7fff001fee55 = t865;
    *(uint8_t*)0x7fff001fee54 = t866;
    *(uint8_t*)0x7fff001fee53 = t867;
    *(uint8_t*)0x7fff001fee52 = t868;
    *(uint8_t*)0x7fff001fee51 = t869;
    *(uint64_t*)0x7fff001fee50 = v8993;

    // 0x1424ae776: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee5f = t870;
    *(uint8_t*)0x7fff001fee5e = t871;
    *(uint8_t*)0x7fff001fee5d = t872;
    *(uint8_t*)0x7fff001fee5c = t873;
    *(uint8_t*)0x7fff001fee5b = t874;
    *(uint8_t*)0x7fff001fee5a = t875;
    *(uint8_t*)0x7fff001fee59 = t876;
    *(uint64_t*)0x7fff001fee58 = v9052;

    // 0x1424ae78a: mov esi, eax
    *(bytes<0>*)<sym> = t877;

    // 0x1424ae78c: or esi, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x1424ae78e: sub eax, esi
    *(bytes<0>*)<sym> = t879;

    // 0x1424ae790: add eax, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x1424ae7a9: mov eax, r10d
    *(bytes<0>*)<sym> = t881;

    // 0x1424ae7ae: movzx r9d, al
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x1424ae7b2: and r9d, 1
    *(bytes<0>*)<sym> = t884;

    // 0x1424ae84a: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee7f = t885;
    *(uint8_t*)0x7fff001fee7e = t886;
    *(uint8_t*)0x7fff001fee7d = t887;
    *(uint8_t*)0x7fff001fee7c = t888;
    *(uint8_t*)0x7fff001fee7b = t889;
    *(uint8_t*)0x7fff001fee7a = t890;
    *(uint8_t*)0x7fff001fee79 = t891;
    *(uint64_t*)0x7fff001fee78 = v9325;

    // 0x1424ae859: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee87 = t892;
    *(uint8_t*)0x7fff001fee86 = t893;
    *(uint8_t*)0x7fff001fee85 = t894;
    *(uint8_t*)0x7fff001fee84 = t895;
    *(uint8_t*)0x7fff001fee83 = t896;
    *(uint8_t*)0x7fff001fee82 = t897;
    *(uint8_t*)0x7fff001fee81 = t898;
    *(uint64_t*)0x7fff001fee80 = v9295;

    // 0x1424ae86a: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001feeaf = t899;
    *(uint8_t*)0x7fff001feeae = t900;
    *(uint8_t*)0x7fff001feead = t901;
    *(uint8_t*)0x7fff001feeac = t902;
    *(uint8_t*)0x7fff001feeab = t903;
    *(uint8_t*)0x7fff001feeaa = t904;
    *(uint8_t*)0x7fff001feea9 = t905;
    *(uint64_t*)0x7fff001feea8 = v9387;

    // 0x1424ae86e: mov qword ptr [rax + 0xe8], r12
    *(uint8_t*)0x7fff001fef67 = t906;
    *(uint8_t*)0x7fff001fef66 = t907;
    *(uint8_t*)0x7fff001fef65 = t908;
    *(uint8_t*)0x7fff001fef64 = t909;
    *(uint8_t*)0x7fff001fef63 = t910;
    *(uint8_t*)0x7fff001fef62 = t911;
    *(uint8_t*)0x7fff001fef61 = t912;
    *(uint64_t*)0x7fff001fef60 = v9259;

    // 0x1424ae898: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef6f = t913;
    *(uint8_t*)0x7fff001fef6e = t914;
    *(uint8_t*)0x7fff001fef6d = t915;
    *(uint8_t*)0x7fff001fef6c = t916;
    *(uint8_t*)0x7fff001fef6b = t917;
    *(uint8_t*)0x7fff001fef6a = t918;
    *(uint8_t*)0x7fff001fef69 = t919;
    *(uint64_t*)0x7fff001fef68 = v9441;

    // 0x1424ae89f: mov qword ptr [rax + 0x170], r13
    *(uint8_t*)0x7fff001fefef = t920;
    *(uint8_t*)0x7fff001fefee = t921;
    *(uint8_t*)0x7fff001fefed = t922;
    *(uint8_t*)0x7fff001fefec = t923;
    *(uint8_t*)0x7fff001fefeb = t924;
    *(uint8_t*)0x7fff001fefea = t925;
    *(uint8_t*)0x7fff001fefe9 = t926;
    *(uint64_t*)0x7fff001fefe8 = v9275;

    // 0x1424ae8ef: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = t927;
    *(uint8_t*)0x7fff001ff016 = t928;
    *(uint8_t*)0x7fff001ff015 = t929;
    *(uint8_t*)0x7fff001ff014 = t930;
    *(uint8_t*)0x7fff001ff013 = t931;
    *(uint8_t*)0x7fff001ff012 = t932;
    *(uint8_t*)0x7fff001ff011 = t933;
    *(uint64_t*)0x7fff001ff010 = v9553;

    // 0x1424ae91a: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t934;
    *(uint8_t*)0x7fff001ff01e = t935;
    *(uint8_t*)0x7fff001ff01d = t936;
    *(uint8_t*)0x7fff001ff01c = t937;
    *(uint8_t*)0x7fff001ff01b = t938;
    *(uint8_t*)0x7fff001ff01a = t939;
    *(uint8_t*)0x7fff001ff019 = t940;
    *(uint64_t*)0x7fff001ff018 = v9604;

    // 0x1403a9a43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x3a;
    *(uint8_t*)0x7fff001fee71 = 0x9a;
    *(uint64_t*)0x7fff001fee70 = 0x1403a9a48;
```

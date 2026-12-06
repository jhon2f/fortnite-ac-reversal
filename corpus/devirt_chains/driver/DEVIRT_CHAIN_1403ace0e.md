# Devirtualized pseudocode — chain driver_1403ace0e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ace0e` |
| seed | `0xfbea9959aee993af` |
| insns_emulated | `1375` |
| expected_insns | `1314` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403f3548` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1191 |
| raw mem_writes | 1708 |
| stmts after lifting | 2899 |
| constant-only writes before fold | 1200 |
| constant-only writes after fold  | 1200 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 847 |
| CSE duplicate RHS avoided | 24 |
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
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2050), 0x1)
    t2 = (v3163 ^ v3161)
    t3 = (v3165 * v3161)
    t4 = (v3176 >> 0x3c)
    t5 = (v3185 >> 0x20)
    t6 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
    t7 = (v3203 ^ v3201)
    t8 = (v3205 * v3201)
    t9 = (v3216 >> 0x3c)
   t10 = (v3225 >> 0x20)
   t11 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t12 = (v3194 ^ v3172)
   t13 = (v3241 * v3161)
   t14 = (v3234 ^ v3212)
   t15 = (v3252 * v3201)
   t16 = (v3259 ^ v3248)
   t17 = (v3270 + v3263)
   t18 = (v3282 ^ v3280)
   t19 = (v3284 * v3280)
   t20 = (v3295 >> 0x3c)
   t21 = (v3304 >> 0x20)
   t22 = (v3306 >> (zext<64>(extract<7:0>(v3297)) & 0x3f))
   t23 = (v3313 ^ v3291)
   t24 = (v3320 * v3280)
   t25 = (v3327 ^ v3248)
   t26 = (v3338 ^ v3331)
   t27 = (v3349 ^ v3347)
   t28 = (v3351 * v3347)
   t29 = (v3362 >> 0x3c)
   t30 = (v3371 >> 0x20)
   t31 = (v3373 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t32 = (v3380 ^ v3358)
   t33 = (v3387 * v3347)
   t34 = (v3394 ^ v3248)
   t35 = (v3405 ^ v3398)
   t36 = (v3407 | v3340)
   t37 = concat(0x0, ((v3426 == 1) ? 0x1 : 0x0))
   t38 = (v3432 ^ v3430)
   t39 = (v3434 * v3430)
   t40 = (v3445 >> 0x3c)
   t41 = (v3454 >> 0x20)
   t42 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t43 = (v3463 ^ v3441)
   t44 = (v3470 * v3430)
   t45 = (v3477 ^ v3248)
   t46 = concat(0x0, ((v3496 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3502)
   t48 = (v3514 ^ v3512)
   t49 = (v3516 * v3512)
   t50 = (v3527 >> 0x3c)
   t51 = (v3536 >> 0x20)
   t52 = (v3538 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t53 = (v3510 * v3272)
   t54 = (v3545 ^ v3523)
   t55 = (v3558 * v3512)
   t56 = (v3571 ^ v3569)
   t57 = (v3573 * v3569)
   t58 = (v3584 >> 0x3c)
   t59 = (v3593 >> 0x20)
   t60 = (v3595 >> (zext<64>(extract<7:0>(v3586)) & 0x3f))
   t61 = (v3602 ^ v3580)
   t62 = (v3609 * v3569)
   t63 = (v3616 ^ v3565)
   t64 = (v3627 ^ v3620)
   t65 = (v3651 ^ v3649)
   t66 = (v3655 * v3649)
   t67 = (v3666 >> 0x3c)
   t68 = (v3675 >> 0x20)
   t69 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t70 = (v3684 ^ v3662)
   t71 = (v3691 * v3649)
   t72 = (v3698 ^ v3565)
   t73 = (v3709 ^ v3702)
   t74 = (v3753 - v3556)
   t75 = (v3766 + 0x1f8dd)
   t76 = (v3812 | v3711)
   t77 = concat(extract<63:8>(v3556), ((v3819 == 1) ? 0x1 : 0x0))
   t78 = (v3825 ^ v3823)
   t79 = (v3838 * v3823)
   t80 = (v3849 >> 0x3c)
   t81 = (v3858 >> 0x20)
   t82 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t83 = (v3867 ^ v3845)
   t84 = (v3874 * v3823)
   t85 = concat(0x0, (0x1 & ((v3819 == 1) ? 0x1 : 0x0)))
   t86 = (v3881 ^ v3565)
   t87 = (v3899 ^ v3892)
   t88 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t89 = (v3932 ^ v3930)
   t90 = (v3934 * v3930)
   t91 = (v3945 >> 0x3c)
   t92 = (v3954 >> 0x20)
   t93 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t94 = zext<?>(v3971)
   t95 = zext<?>(v3974)
   t96 = (v3963 ^ v3941)
   t97 = (v3993 * v3930)
   t98 = (v4000 ^ v3565)
   t99 = (v3774 + v3799)
  t100 = (v4024 - v4022)
  t101 = (v4074 + v4026)
  t102 = (v4076 * v3975)
  t103 = (v4022 + v4229)
  t104 = (v4254 - v4246)
  t105 = (v4447 - v4246)
  t106 = (v4454 - v4277)
  t107 = (v4470 + v4462)
  t108 = (v4246 + v4507)
  t109 = (v4568 - v4520)
  t110 = (v4229 + v3795)
  t111 = (v4927 - v4942)
  t112 = (v4952 - v4934)
  t113 = (v4954 - v4277)
  t114 = (v4970 - v4745)
  t115 = (v4986 + v4978)
  t116 = (v4996 + v4942)
  t117 = (v4934 + v4998)
  t118 = (v5017 + v4507)
  t119 = (v5025 + v4745)
  t120 = (v5033 + v5058)
  t121 = (v5087 | v3711)
  t122 = (v5102 - v3653)
  t123 = (v5089 | v3629)
  t124 = concat(0x0, ((v5126 == 0) ? 0x1 : 0x0))
  t125 = (v5139 - v4942)
  t126 = concat(0x0, (((v5126 == 0) ? 0x1 : 0x0) & 0x20))
  t127 = (v5192 * v5200)
  t128 = (v5159 - v5202)
  t129 = (v5214 + v5206)
  t130 = zext<?>(v5236)
  t131 = (v5228 | v5237)
  t132 = (v5261 * v5239)
  t133 = (v5263 + v5267)
  t134 = zext<?>(v5290)
  t135 = (v5267 - v5291)
  t136 = (v5293 * v5239)
  t137 = (v5301 + v5291)
  t138 = -(v5291)
  t139 = (v5326 * v5239)
  t140 = (v5334 + v5291)
  t141 = (v5288 - v5361)
  t142 = (v5378 + v5376)
  t143 = (v5380 * v5239)
  t144 = (v5394 + v5388)
  t145 = (v5442 + v4004)
  t146 = (v5450 * v5200)
  t147 = (v5471 - v5458)
  t148 = (v5487 + v5479)
  t149 = (v5458 + v5423)
  t150 = (v5505 + v5497)
  t151 = (v5507 + v5515)
  t152 = (v4944 - v5179)
  t153 = (v5546 + v5538)
  t154 = (v5562 + v5560)
  t155 = (v5564 + v5179)
  t156 = (v5582 + v5580)
  t157 = (v5206 - v5224)
  t158 = (v5619 + v5611)
  t159 = (v5633 + v5202)
  t160 = (v5641 + v5224)
  t161 = (v5649 + v5629)
  t162 = (v5665 + v5657)
  t163 = (v5667 + v5068)
  t164 = (v5683 + v5697)
  t165 = zext<?>(v5723)
  t166 = zext<?>(v5784)
  t167 = zext<?>(v5845)
  t168 = zext<?>(v5936)
  t169 = zext<?>(v5997)
  t170 = zext<?>(v6028)
  t171 = zext<?>(v6059)
  t172 = zext<?>(v6240)
  t173 = zext<?>(v6331)
  t174 = zext<?>(v6392)
  t175 = zext<?>(v6483)
  t176 = (v5703 + v5697)
  t177 = (v6506 & 0xfffffffffffffff0)
  t178 = (v6517 - 0x8)
  t179 = (v6536 + v6534)
  t180 = (v6557 + v6534)
  t181 = (v6538 + 0x140003dc3)
  t182 = (v6586 + v6578)
  t183 = (v6524 - 0x8)
  t184 = (v6598 - 0xc8)
  t185 = (v6663 ^ v6661)
  t186 = concat(extract<63:8>(v5479), (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x4d25d9603ec8a9, ((v6711 == 1) ? 0x1 : 0x0))
  t189 = concat(0x4d25d9603ec8a9, (((v6711 == 1) ? 0x1 : 0x0) | (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t190 = zext<?>(v6731)
  t191 = (0xffffffffffffff38 + v6610)
  t192 = (v6734 - v6646)
  t193 = (v6744 - v6665)
  t194 = (v6754 + v6746)
  t195 = (v6756 * v6732)
  t196 = (v6665 + v6646)
  t197 = (v6768 + v6764)
  t198 = (v6784 ^ v6661)
  t199 = (v6793 + v6786)
  t200 = (v6833 ^ v6661)
  t201 = (v6842 - v6835)
  t202 = (v6852 + v6844)
  t203 = (v6854 * v6732)
  t204 = (v6835 + v6646)
  t205 = (v6866 + v6862)
  t206 = (v6895 ^ v6661)
  t207 = (v6736 - v6897)
  t208 = (v6912 + v6904)
  t209 = (v6914 * v6732)
  t210 = (v6897 + v6646)
  t211 = (v6926 + v6922)
  t212 = (v6953 ^ v6661)
  t213 = (v6964 + v6955)
  t214 = (v6993 ^ v6991)
  t215 = (v6995 * v6991)
  t216 = (v7006 >> 0x3c)
  t217 = (v7015 >> 0x20)
  t218 = (v7017 >> (zext<64>(extract<7:0>(v7008)) & 0x3f))
  t219 = (v7033 ^ v7031)
  t220 = (v7035 * v7031)
  t221 = (v7046 >> 0x3c)
  t222 = (v7055 >> 0x20)
  t223 = (v7057 >> (zext<64>(extract<7:0>(v7048)) & 0x3f))
  t224 = (v7024 ^ v7002)
  t225 = (v7071 * v6991)
  t226 = (v7064 ^ v7042)
  t227 = (v7082 * v7031)
  t228 = (v7089 ^ v7078)
  t229 = (v7100 + v7093)
  t230 = (v7112 ^ v7110)
  t231 = (v7114 * v7110)
  t232 = (v7125 >> 0x3c)
  t233 = (v7134 >> 0x20)
  t234 = (v7136 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
  t235 = (v7143 ^ v7121)
  t236 = (v7150 * v7110)
  t237 = (v7157 ^ v7078)
  t238 = (v7168 ^ v7161)
  t239 = (v7179 ^ v7177)
  t240 = (v7181 * v7177)
  t241 = (v7192 >> 0x3c)
  t242 = (v7201 >> 0x20)
  t243 = (v7203 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
  t244 = (v7210 ^ v7188)
  t245 = (v7217 * v7177)
  t246 = (v7224 ^ v7078)
  t247 = (v7235 ^ v7228)
  t248 = (v7237 | v7170)
  t249 = concat(0x0, ((v7256 == 1) ? 0x1 : 0x0))
  t250 = (v7262 ^ v7260)
  t251 = (v7264 * v7260)
  t252 = (v7275 >> 0x3c)
  t253 = (v7284 >> 0x20)
  t254 = (v7286 >> (zext<64>(extract<7:0>(v7277)) & 0x3f))
  t255 = (v7293 ^ v7271)
  t256 = (v7300 * v7260)
  t257 = (v7307 ^ v7078)
  t258 = concat(0x0, ((v7326 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7332)
  t260 = (v7344 ^ v7342)
  t261 = (v7346 * v7342)
  t262 = (v7357 >> 0x3c)
  t263 = (v7366 >> 0x20)
  t264 = (v7368 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
  t265 = (v7340 * v7102)
  t266 = (v7375 ^ v7353)
  t267 = (v7388 * v7342)
  t268 = (v7401 ^ v7399)
  t269 = (v7403 * v7399)
  t270 = (v7414 >> 0x3c)
  t271 = (v7423 >> 0x20)
  t272 = (v7425 >> (zext<64>(extract<7:0>(v7416)) & 0x3f))
  t273 = (v7432 ^ v7410)
  t274 = (v7439 * v7399)
  t275 = (v7446 ^ v7395)
  t276 = (v7457 ^ v7450)
  t277 = (v7481 ^ v7479)
  t278 = (v7485 * v7479)
  t279 = (v7496 >> 0x3c)
  t280 = (v7505 >> 0x20)
  t281 = (v7507 >> (zext<64>(extract<7:0>(v7498)) & 0x3f))
  t282 = (v7514 ^ v7492)
  t283 = (v7521 * v7479)
  t284 = (v7528 ^ v7395)
  t285 = (v7539 ^ v7532)
  t286 = zext<?>(v7561)
  t287 = zext<?>(v7564)
  t288 = zext<?>(v7573)
  t289 = (v7587 - v7386)
  t290 = (v7600 + 0x1f8dd)
  t291 = (v7621 * v7574)
  t292 = (v7646 | v7541)
  t293 = concat(extract<63:8>(v7386), ((v7653 == 1) ? 0x1 : 0x0))
  t294 = (v7659 ^ v7657)
  t295 = (v7672 * v7657)
  t296 = (v7683 >> 0x3c)
  t297 = (v7692 >> 0x20)
  t298 = (v7694 >> (zext<64>(extract<7:0>(v7685)) & 0x3f))
  t299 = (v7701 ^ v7679)
  t300 = (v7708 * v7657)
  t301 = concat(0x0, ((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v7653 == 1) ? 0x1 : 0x0)))
  t302 = (v7715 ^ v7395)
  t303 = (v7733 ^ v7726)
  t304 = concat(0x0, ((v7747 == 1) ? 0x1 : 0x0))
  t305 = (v7766 ^ v7764)
  t306 = (v7768 * v7764)
  t307 = (v7779 >> 0x3c)
  t308 = (v7788 >> 0x20)
  t309 = (v7790 >> (zext<64>(extract<7:0>(v7781)) & 0x3f))
  t310 = zext<?>(v7805)
  t311 = zext<?>(v7808)
  t312 = (v7797 ^ v7775)
  t313 = (v7827 * v7764)
  t314 = (v7834 ^ v7395)
  t315 = (v7608 + v7633)
  t316 = (v7858 - v7856)
  t317 = (v7870 ^ v7868)
  t318 = (v7872 * v7868)
  t319 = (v7883 >> 0x3c)
  t320 = (v7892 >> 0x20)
  t321 = (v7894 >> (zext<64>(extract<7:0>(v7885)) & 0x3f))
  t322 = (v7908 + v7860)
  t323 = (v7901 ^ v7879)
  t324 = (v7918 * v7868)
  t325 = (v7931 ^ v7929)
  t326 = (v7933 * v7929)
  t327 = (v7944 >> 0x3c)
  t328 = (v7953 >> 0x20)
  t329 = (v7955 >> (zext<64>(extract<7:0>(v7946)) & 0x3f))
  t330 = (v7962 ^ v7940)
  t331 = (v7969 * v7929)
  t332 = (v7925 ^ v7976)
  t333 = (v7989 ^ v7987)
  t334 = (v7991 * v7987)
  t335 = (v8002 >> 0x3c)
  t336 = (v8011 >> 0x20)
  t337 = (v8013 >> (zext<64>(extract<7:0>(v8004)) & 0x3f))
  t338 = (v8027 ^ v7980)
  t339 = (v8020 ^ v7998)
  t340 = (v8036 * v7987)
  t341 = (v8043 ^ v7976)
  t342 = (v8054 ^ v8047)
  t343 = (v7910 * v7809)
  t344 = zext<?>(v8069)
  t345 = concat(0x140003d, (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t346 = concat(extract<63:8>(v8070), (extract<7:0>(v8067) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t347 = (v7856 + v8063)
  t348 = (v8089 - v8081)
  t349 = zext<?>(v8100)
  t350 = (v8091 * v8101)
  t351 = (v8056 | v8029)
  t352 = concat(extract<63:8>(v8101), ((v8123 == 1) ? 0x1 : 0x0))
  t353 = (v8129 ^ v8127)
  t354 = (v8131 * v8127)
  t355 = (v8142 >> 0x3c)
  t356 = (v8151 >> 0x20)
  t357 = (v8153 >> (zext<64>(extract<7:0>(v8144)) & 0x3f))
  t358 = (v8160 ^ v8138)
  t359 = (v8167 * v8127)
  t360 = concat(extract<63:8>(v8101), (((v8123 == 1) ? 0x1 : 0x0) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0)))
  t361 = (v8174 ^ v7976)
  t362 = concat(0x0, ((v8207 == 1) ? 0x1 : 0x0))
  t363 = (v8215 ^ v8213)
  t364 = (v8217 * v8213)
  t365 = (v8228 >> 0x3c)
  t366 = (v8237 >> 0x20)
  t367 = (v8239 >> (zext<64>(extract<7:0>(v8230)) & 0x3f))
  t368 = zext<?>(v8254)
  t369 = zext<?>(v8257)
  t370 = (v8246 ^ v8224)
  t371 = (v8276 * v8213)
  t372 = (v8283 ^ v7976)
  t373 = (v8287 - v8081)
  t374 = (v8294 - v8114)
  t375 = (v8310 + v8302)
  t376 = (v8312 * v8258)
  t377 = concat(0x26b5a267234a76, (((~(v8328) & ~(v8332)) == 1) ? 0x1 : 0x0))
  t378 = (v8114 + v8320)
  t379 = (v8081 + v8347)
  t380 = (v8370 ^ v8368)
  t381 = (v8372 * v8368)
  t382 = (v8383 >> 0x3c)
  t383 = (v8392 >> 0x20)
  t384 = (v8394 >> (zext<64>(extract<7:0>(v8385)) & 0x3f))
  t385 = (v8408 - v8360)
  t386 = (v8401 ^ v8379)
  t387 = (v8418 * v8368)
  t388 = (v8431 ^ v8429)
  t389 = (v8433 * v8429)
  t390 = (v8444 >> 0x3c)
  t391 = (v8453 >> 0x20)
  t392 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t393 = (v8462 ^ v8440)
  t394 = (v8469 * v8429)
  t395 = (v8425 ^ v8476)
  t396 = (v8489 ^ v8487)
  t397 = (v8491 * v8487)
  t398 = (v8502 >> 0x3c)
  t399 = (v8511 >> 0x20)
  t400 = (v8513 >> (zext<64>(extract<7:0>(v8504)) & 0x3f))
  t401 = (v8527 ^ v8480)
  t402 = (v8520 ^ v8498)
  t403 = (v8536 * v8487)
  t404 = (v8543 ^ v8476)
  t405 = (v8554 ^ v8547)
  t406 = zext<?>(v8563)
  t407 = concat(extract<63:8>(v8564), (extract<7:0>(v8067) & (((~(v8328) & ~(v8332)) == 1) ? 0x1 : 0x0)))
  t408 = zext<?>(v8574)
  t409 = (v8410 * v8575)
  t410 = (v8556 | v8529)
  t411 = concat(extract<63:8>(v8592), ((v8597 == 1) ? 0x1 : 0x0))
  t412 = (v8603 ^ v8601)
  t413 = (v8618 * v8601)
  t414 = (v8629 >> 0x3c)
  t415 = (v8638 >> 0x20)
  t416 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
  t417 = (v8647 ^ v8625)
  t418 = (v8671 * v8601)
  t419 = concat(extract<63:8>(v8592), (((v8597 == 1) ? 0x1 : 0x0) & (((~(v8328) & ~(v8332)) == 1) ? 0x1 : 0x0)))
  t420 = (v8678 ^ v8476)
  t421 = concat(0x0, ((v8704 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v8711)
  t423 = zext<?>(v8714)
  t424 = (v8605 ^ v8724)
  t425 = (v8726 * v8724)
  t426 = (v8737 >> 0x3c)
  t427 = (v8746 >> 0x20)
  t428 = (v8748 >> (zext<64>(extract<7:0>(v8739)) & 0x3f))
  t429 = (v8755 ^ v8733)
  t430 = (v8762 * v8724)
  t431 = (v8769 ^ v8476)
  t432 = (v8063 + v7629)
  t433 = (v8773 - v8788)
  t434 = (v8798 - v8780)
  t435 = (v8800 - v8114)
  t436 = (v8808 - v8320)
  t437 = (v8816 - v8588)
  t438 = (v8832 + v8824)
  t439 = (v8842 + v8788)
  t440 = (v8780 + v8844)
  t441 = (v8863 + v8347)
  t442 = (v8871 + v8588)
  t443 = (v8834 * v8722)
  t444 = (v8879 + v8904)
  t445 = (v8906 + v8887)
  t446 = (v8933 | v7541)
  t447 = zext<?>(v8944)
  t448 = concat(extract<63:8>(v8945), ~(extract<7:0>(v8942)))
  t449 = (v8949 - v7483)
  t450 = concat(extract<63:8>(v8887), ((v6711 == 1) ? 0x1 : 0x0))
  t451 = concat(extract<63:8>(v8945), (~(extract<7:0>(v8942)) | ((v6711 == 1) ? 0x1 : 0x0)))
  t452 = (v8935 | v7459)
  t453 = concat(extract<63:8>(v8722), ((v8973 == 0) ? 0x1 : 0x0))
  t454 = (v8977 | v8101)
  t455 = (v8986 - v8788)
  t456 = (v8996 * v8998)
  t457 = (v8998 * v9004)
  t458 = concat(extract<63:8>(v8722), (((v8973 == 0) ? 0x1 : 0x0) | ((v6711 == 1) ? 0x1 : 0x0)))
  t459 = concat(extract<63:8>(v8722), ((((v8973 == 0) ? 0x1 : 0x0) | ((v6711 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8942)) | ((v6711 == 1) ? 0x1 : 0x0))))
  t460 = (v8988 * v9024)
  t461 = (v9024 | v8891)
  t462 = (v9006 + v8904)
  t463 = (v9037 + 0x8af5e)
  t464 = (v9039 * v9047)
  t465 = (v9006 - v9049)
  t466 = (v9061 + v9053)
  t467 = (v9063 * v8979)
  t468 = (v8979 | v9030)
  t469 = zext<?>(v9083)
  t470 = (v9075 | v9084)
  t471 = (v9108 * v9086)
  t472 = (v9110 + v9114)
  t473 = zext<?>(v9137)
  t474 = (v9114 - v9138)
  t475 = (v9140 * v9086)
  t476 = (v9148 + v9138)
  t477 = (v9171 - v9138)
  t478 = (v9173 * v9086)
  t479 = (v9181 + v9138)
  t480 = (v9204 ^ v9206)
  t481 = (v9135 - v9208)
  t482 = (v9225 + v9223)
  t483 = (v9227 * v9086)
  t484 = (v9239 + v9208)
  t485 = (v9241 + v9235)
  t486 = (v9268 ^ v9206)
  t487 = (v9277 - v9270)
  t488 = (v9287 + v9279)
  t489 = (v9289 + v7838)
  t490 = (v9297 * v9047)
  t491 = (v9309 ^ v9206)
  t492 = (v9311 - v9270)
  t493 = (v9318 - v9305)
  t494 = (v9334 + v9326)
  t495 = (v9305 + v9270)
  t496 = (v9352 + v9344)
  t497 = (v9336 * v9030)
  t498 = (v9354 + v9362)
  t499 = (v8790 - v9026)
  t500 = (v9393 + v9385)
  t501 = (v9395 * v8722)
  t502 = (v9409 + v9407)
  t503 = (v9411 + v9026)
  t504 = (v9429 + v9427)
  t505 = (v9431 + v9403)
  t506 = (v9053 - v9071)
  t507 = (v9466 + v9458)
  t508 = (v9468 * v9030)
  t509 = (v9000 + v9407)
  t510 = (v9480 + v9049)
  t511 = (v9488 + v9071)
  t512 = (v9496 + v9476)
  t513 = (v9512 + v9504)
  t514 = (v9514 + v8914)
  t515 = (v6612 + 0xc8)
  t516 = (v9532 + 0x8)
  t517 = (v9544 - 0x8)
  t518 = (v9546 + 0x8)
  t519 = (0x1c0 + v9621)
  t520 = (v9622 + 0x8)
  t521 = extract<63:56>(v2048)
  t522 = extract<55:48>(v2048)
  t523 = extract<47:40>(v2048)
  t524 = extract<39:32>(v2048)
  t525 = extract<31:24>(v2048)
  t526 = extract<23:16>(v2048)
  t527 = extract<15:8>(v2048)
  t528 = extract<63:56>(v2050)
  t529 = extract<55:48>(v2050)
  t530 = extract<47:40>(v2050)
  t531 = extract<39:32>(v2050)
  t532 = extract<31:24>(v2050)
  t533 = extract<23:16>(v2050)
  t534 = extract<15:8>(v2050)
  t535 = extract<63:56>(v2054)
  t536 = extract<55:48>(v2054)
  t537 = extract<47:40>(v2054)
  t538 = extract<39:32>(v2054)
  t539 = extract<31:24>(v2054)
  t540 = extract<23:16>(v2054)
  t541 = extract<15:8>(v2054)
  t542 = extract<63:56>(v2058)
  t543 = extract<55:48>(v2058)
  t544 = extract<47:40>(v2058)
  t545 = extract<39:32>(v2058)
  t546 = extract<31:24>(v2058)
  t547 = extract<23:16>(v2058)
  t548 = extract<15:8>(v2058)
  t549 = extract<63:56>(v2056)
  t550 = extract<55:48>(v2056)
  t551 = extract<47:40>(v2056)
  t552 = extract<39:32>(v2056)
  t553 = extract<31:24>(v2056)
  t554 = extract<23:16>(v2056)
  t555 = extract<15:8>(v2056)
  t556 = extract<63:56>(v2051)
  t557 = extract<55:48>(v2051)
  t558 = extract<47:40>(v2051)
  t559 = extract<39:32>(v2051)
  t560 = extract<31:24>(v2051)
  t561 = extract<23:16>(v2051)
  t562 = extract<15:8>(v2051)
  t563 = extract<63:56>(v2053)
  t564 = extract<55:48>(v2053)
  t565 = extract<47:40>(v2053)
  t566 = extract<39:32>(v2053)
  t567 = extract<31:24>(v2053)
  t568 = extract<23:16>(v2053)
  t569 = extract<15:8>(v2053)
  t570 = extract<63:56>(v2055)
  t571 = extract<55:48>(v2055)
  t572 = extract<47:40>(v2055)
  t573 = extract<39:32>(v2055)
  t574 = extract<31:24>(v2055)
  t575 = extract<23:16>(v2055)
  t576 = extract<15:8>(v2055)
  t577 = extract<63:56>(v2057)
  t578 = extract<55:48>(v2057)
  t579 = extract<47:40>(v2057)
  t580 = extract<39:32>(v2057)
  t581 = extract<31:24>(v2057)
  t582 = extract<23:16>(v2057)
  t583 = extract<15:8>(v2057)
  t584 = extract<63:56>(v2403)
  t585 = extract<55:48>(v2403)
  t586 = extract<47:40>(v2403)
  t587 = extract<39:32>(v2403)
  t588 = extract<31:24>(v2403)
  t589 = extract<23:16>(v2403)
  t590 = extract<15:8>(v2403)
  t591 = extract<63:56>(v2059)
  t592 = extract<55:48>(v2059)
  t593 = extract<47:40>(v2059)
  t594 = extract<39:32>(v2059)
  t595 = extract<31:24>(v2059)
  t596 = extract<23:16>(v2059)
  t597 = extract<15:8>(v2059)
  t598 = extract<63:56>(v2049)
  t599 = extract<55:48>(v2049)
  t600 = extract<47:40>(v2049)
  t601 = extract<39:32>(v2049)
  t602 = extract<31:24>(v2049)
  t603 = extract<23:16>(v2049)
  t604 = extract<15:8>(v2049)
  t605 = extract<63:56>(v2805)
  t606 = extract<55:48>(v2805)
  t607 = extract<47:40>(v2805)
  t608 = extract<39:32>(v2805)
  t609 = extract<31:24>(v2805)
  t610 = extract<23:16>(v2805)
  t611 = extract<15:8>(v2805)
  t612 = extract<63:56>(v2977)
  t613 = extract<55:48>(v2977)
  t614 = extract<47:40>(v2977)
  t615 = extract<39:32>(v2977)
  t616 = extract<31:24>(v2977)
  t617 = extract<23:16>(v2977)
  t618 = extract<15:8>(v2977)
  t619 = (v3481 - v3488)
  t620 = (extract<31:0>(v3500) & extract<31:0>(v3428))
  t621 = extract<63:56>(v3629)
  t622 = extract<55:48>(v3629)
  t623 = extract<47:40>(v3629)
  t624 = extract<39:32>(v3629)
  t625 = extract<31:24>(v3629)
  t626 = extract<23:16>(v3629)
  t627 = extract<15:8>(v3629)
  t628 = extract<63:56>(v3711)
  t629 = extract<55:48>(v3711)
  t630 = extract<47:40>(v3711)
  t631 = extract<39:32>(v3711)
  t632 = extract<31:24>(v3711)
  t633 = extract<23:16>(v3711)
  t634 = extract<15:8>(v3711)
  t635 = extract<63:56>(v3556)
  t636 = extract<55:48>(v3556)
  t637 = extract<47:40>(v3556)
  t638 = extract<39:32>(v3556)
  t639 = extract<31:24>(v3556)
  t640 = extract<23:16>(v3556)
  t641 = extract<15:8>(v3556)
  t642 = extract<63:56>(v3795)
  t643 = extract<55:48>(v3795)
  t644 = extract<47:40>(v3795)
  t645 = extract<39:32>(v3795)
  t646 = extract<31:24>(v3795)
  t647 = extract<23:16>(v3795)
  t648 = extract<15:8>(v3795)
  t649 = extract<63:56>(v3653)
  t650 = extract<55:48>(v3653)
  t651 = extract<47:40>(v3653)
  t652 = extract<39:32>(v3653)
  t653 = extract<31:24>(v3653)
  t654 = extract<23:16>(v3653)
  t655 = extract<15:8>(v3653)
  t656 = extract<63:56>(v3908)
  t657 = extract<55:48>(v3908)
  t658 = extract<47:40>(v3908)
  t659 = extract<39:32>(v3908)
  t660 = extract<31:24>(v3908)
  t661 = extract<23:16>(v3908)
  t662 = extract<15:8>(v3908)
  t663 = (0x1 & ((v3819 == 1) ? 0x1 : 0x0))
  t664 = zext<?>(v3970)
  t665 = (extract<31:0>(v3928) & v3971)
  t666 = extract<63:56>(v3975)
  t667 = extract<55:48>(v3975)
  t668 = extract<47:40>(v3975)
  t669 = extract<39:32>(v3975)
  t670 = extract<31:24>(v3974)
  t671 = extract<23:16>(v3974)
  t672 = extract<15:8>(v3974)
  t673 = extract<63:56>(v4004)
  t674 = extract<55:48>(v4004)
  t675 = extract<47:40>(v4004)
  t676 = extract<39:32>(v4004)
  t677 = extract<31:24>(v4004)
  t678 = extract<23:16>(v4004)
  t679 = extract<15:8>(v4004)
  t680 = extract<63:56>(v4507)
  t681 = extract<55:48>(v4507)
  t682 = extract<47:40>(v4507)
  t683 = extract<39:32>(v4507)
  t684 = extract<31:24>(v4507)
  t685 = extract<23:16>(v4507)
  t686 = extract<15:8>(v4507)
  t687 = extract<63:56>(v4998)
  t688 = extract<55:48>(v4998)
  t689 = extract<47:40>(v4998)
  t690 = extract<39:32>(v4998)
  t691 = extract<31:24>(v4998)
  t692 = extract<23:16>(v4998)
  t693 = extract<15:8>(v4998)
  t694 = extract<63:56>(v5068)
  t695 = extract<55:48>(v5068)
  t696 = extract<47:40>(v5068)
  t697 = extract<39:32>(v5068)
  t698 = extract<31:24>(v5068)
  t699 = extract<23:16>(v5068)
  t700 = extract<15:8>(v5068)
  t701 = (((v5126 == 0) ? 0x1 : 0x0) & 0x20)
  t702 = zext<?>(v5235)
  t703 = extract<63:56>(v5248)
  t704 = extract<55:48>(v5248)
  t705 = extract<47:40>(v5248)
  t706 = extract<39:32>(v5248)
  t707 = extract<31:24>(v5248)
  t708 = extract<23:16>(v5248)
  t709 = extract<15:8>(v5248)
  t710 = extract<63:56>(v5269)
  t711 = extract<55:48>(v5269)
  t712 = extract<47:40>(v5269)
  t713 = extract<39:32>(v5269)
  t714 = extract<31:24>(v5269)
  t715 = extract<23:16>(v5269)
  t716 = extract<15:8>(v5269)
  t717 = extract<31:0>(v5288)
  t718 = extract<63:56>(v5305)
  t719 = extract<55:48>(v5305)
  t720 = extract<47:40>(v5305)
  t721 = extract<39:32>(v5305)
  t722 = extract<31:24>(v5305)
  t723 = extract<23:16>(v5305)
  t724 = extract<15:8>(v5305)
  t725 = extract<63:56>(v5338)
  t726 = extract<55:48>(v5338)
  t727 = extract<47:40>(v5338)
  t728 = extract<39:32>(v5338)
  t729 = extract<31:24>(v5338)
  t730 = extract<23:16>(v5338)
  t731 = extract<15:8>(v5338)
  t732 = extract<63:56>(v5402)
  t733 = extract<55:48>(v5402)
  t734 = extract<47:40>(v5402)
  t735 = extract<39:32>(v5402)
  t736 = extract<31:24>(v5402)
  t737 = extract<23:16>(v5402)
  t738 = extract<15:8>(v5402)
  t739 = extract<63:56>(v5519)
  t740 = extract<55:48>(v5519)
  t741 = extract<47:40>(v5519)
  t742 = extract<39:32>(v5519)
  t743 = extract<31:24>(v5519)
  t744 = extract<23:16>(v5519)
  t745 = extract<15:8>(v5519)
  t746 = extract<63:56>(v5592)
  t747 = extract<55:48>(v5592)
  t748 = extract<47:40>(v5592)
  t749 = extract<39:32>(v5592)
  t750 = extract<31:24>(v5592)
  t751 = extract<23:16>(v5592)
  t752 = extract<15:8>(v5592)
  t753 = concat(v5528, v5529, v5530, v5531, v5532, v5533, v5534, v5535, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t754 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5411, v5412, v5413, v5414, v5415, v5416, v5417, v5418)
  t755 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t756 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t757 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t758 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5347, v5348, v5349, v5350, v5351, v5352, v5353, v5354)
  t759 = concat(v5314, v5315, v5316, v5317, v5318, v5319, v5320, v5321, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t760 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t761 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t762 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5278, v5279, v5280, v5281, v5282, v5283, v5284, v5285)
  t763 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5251, v5252, v5253, v5254, v5255, v5256, v5257, v5258)
  t764 = extract<63:56>(v6538)
  t765 = extract<55:48>(v6538)
  t766 = extract<47:40>(v6538)
  t767 = extract<39:32>(v6538)
  t768 = extract<31:24>(v6538)
  t769 = extract<23:16>(v6538)
  t770 = extract<15:8>(v6538)
  t771 = extract<63:56>(v6559)
  t772 = extract<55:48>(v6559)
  t773 = extract<47:40>(v6559)
  t774 = extract<39:32>(v6559)
  t775 = extract<31:24>(v6559)
  t776 = extract<23:16>(v6559)
  t777 = extract<15:8>(v6559)
  t778 = extract<63:56>(v5693)
  t779 = extract<55:48>(v5693)
  t780 = extract<47:40>(v5693)
  t781 = extract<39:32>(v5693)
  t782 = extract<31:24>(v5693)
  t783 = extract<23:16>(v5693)
  t784 = extract<15:8>(v5693)
  t785 = extract<63:56>(v6620)
  t786 = extract<55:48>(v6620)
  t787 = extract<47:40>(v6620)
  t788 = extract<39:32>(v6620)
  t789 = extract<31:24>(v6620)
  t790 = extract<23:16>(v6620)
  t791 = extract<15:8>(v6620)
  t792 = extract<63:56>(v6633)
  t793 = extract<55:48>(v6633)
  t794 = extract<47:40>(v6633)
  t795 = extract<39:32>(v6633)
  t796 = extract<31:24>(v6633)
  t797 = extract<23:16>(v6633)
  t798 = extract<15:8>(v6633)
  t799 = (v6661 - v6672)
  t800 = (v6661 - v6688)
  t801 = (v6661 - v6707)
  t802 = ((v6711 == 1) ? 0x1 : 0x0)
  t803 = (((v6711 == 1) ? 0x1 : 0x0) | (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t804 = zext<?>(v6730)
  t805 = extract<63:56>(v6807)
  t806 = extract<55:48>(v6807)
  t807 = extract<47:40>(v6807)
  t808 = extract<39:32>(v6807)
  t809 = extract<31:24>(v6807)
  t810 = extract<23:16>(v6807)
  t811 = extract<15:8>(v6807)
  t812 = extract<63:56>(v6795)
  t813 = extract<55:48>(v6795)
  t814 = extract<47:40>(v6795)
  t815 = extract<39:32>(v6795)
  t816 = extract<31:24>(v6795)
  t817 = extract<23:16>(v6795)
  t818 = extract<15:8>(v6795)
  t819 = extract<63:56>(v6934)
  t820 = extract<55:48>(v6934)
  t821 = extract<47:40>(v6934)
  t822 = extract<39:32>(v6934)
  t823 = extract<31:24>(v6934)
  t824 = extract<23:16>(v6934)
  t825 = extract<15:8>(v6934)
  t826 = extract<63:56>(v6972)
  t827 = extract<55:48>(v6972)
  t828 = extract<47:40>(v6972)
  t829 = extract<39:32>(v6972)
  t830 = extract<31:24>(v6972)
  t831 = extract<23:16>(v6972)
  t832 = extract<15:8>(v6972)
  t833 = (v7311 - v7318)
  t834 = (extract<31:0>(v7330) & extract<31:0>(v7258))
  t835 = extract<63:56>(v7459)
  t836 = extract<55:48>(v7459)
  t837 = extract<47:40>(v7459)
  t838 = extract<39:32>(v7459)
  t839 = extract<31:24>(v7459)
  t840 = extract<23:16>(v7459)
  t841 = extract<15:8>(v7459)
  t842 = extract<63:56>(v7541)
  t843 = extract<55:48>(v7541)
  t844 = extract<47:40>(v7541)
  t845 = extract<39:32>(v7541)
  t846 = extract<31:24>(v7541)
  t847 = extract<23:16>(v7541)
  t848 = extract<15:8>(v7541)
  t849 = extract<31:0>(v7559)
  t850 = (v7561 & extract<31:0>(v6705))
  t851 = extract<7:0>(v7564)
  t852 = zext<?>(v7572)
  t853 = extract<63:56>(v7574)
  t854 = extract<55:48>(v7574)
  t855 = extract<47:40>(v7574)
  t856 = extract<39:32>(v7574)
  t857 = extract<31:24>(v7573)
  t858 = extract<23:16>(v7573)
  t859 = extract<15:8>(v7573)
  t860 = extract<63:56>(v6515)
  t861 = extract<55:48>(v6515)
  t862 = extract<47:40>(v6515)
  t863 = extract<39:32>(v6515)
  t864 = extract<31:24>(v6515)
  t865 = extract<23:16>(v6515)
  t866 = extract<15:8>(v6515)
  t867 = extract<63:56>(v7386)
  t868 = extract<55:48>(v7386)
  t869 = extract<47:40>(v7386)
  t870 = extract<39:32>(v7386)
  t871 = extract<31:24>(v7386)
  t872 = extract<23:16>(v7386)
  t873 = extract<15:8>(v7386)
  t874 = extract<63:56>(v7629)
  t875 = extract<55:48>(v7629)
  t876 = extract<47:40>(v7629)
  t877 = extract<39:32>(v7629)
  t878 = extract<31:24>(v7629)
  t879 = extract<23:16>(v7629)
  t880 = extract<15:8>(v7629)
  t881 = extract<63:56>(v7483)
  t882 = extract<55:48>(v7483)
  t883 = extract<47:40>(v7483)
  t884 = extract<39:32>(v7483)
  t885 = extract<31:24>(v7483)
  t886 = extract<23:16>(v7483)
  t887 = extract<15:8>(v7483)
  t888 = extract<63:56>(v7742)
  t889 = extract<55:48>(v7742)
  t890 = extract<47:40>(v7742)
  t891 = extract<39:32>(v7742)
  t892 = extract<31:24>(v7742)
  t893 = extract<23:16>(v7742)
  t894 = extract<15:8>(v7742)
  t895 = ((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v7653 == 1) ? 0x1 : 0x0))
  t896 = zext<?>(v7804)
  t897 = (extract<31:0>(v7762) & v7805)
  t898 = extract<63:56>(v7809)
  t899 = extract<55:48>(v7809)
  t900 = extract<47:40>(v7809)
  t901 = extract<39:32>(v7809)
  t902 = extract<31:24>(v7808)
  t903 = extract<23:16>(v7808)
  t904 = extract<15:8>(v7808)
  t905 = extract<63:56>(v7838)
  t906 = extract<55:48>(v7838)
  t907 = extract<47:40>(v7838)
  t908 = extract<39:32>(v7838)
  t909 = extract<31:24>(v7838)
  t910 = extract<23:16>(v7838)
  t911 = extract<15:8>(v7838)
  t912 = extract<31:0>(v8067)
  t913 = (extract<7:0>(v8067) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v8099)
  t915 = extract<63:56>(v8101)
  t916 = extract<55:48>(v8101)
  t917 = extract<47:40>(v8101)
  t918 = extract<39:32>(v8101)
  t919 = extract<31:24>(v8100)
  t920 = extract<23:16>(v8100)
  t921 = extract<15:8>(v8100)
  t922 = (v8185 - v8192)
  t923 = (((v8123 == 1) ? 0x1 : 0x0) & (((~(v6676) & ~(v6680)) == 1) ? 0x1 : 0x0))
  t924 = zext<?>(v8253)
  t925 = (extract<31:0>(v8211) & v8254)
  t926 = extract<63:56>(v8258)
  t927 = extract<55:48>(v8258)
  t928 = extract<47:40>(v8258)
  t929 = extract<39:32>(v8258)
  t930 = extract<31:24>(v8257)
  t931 = extract<23:16>(v8257)
  t932 = extract<15:8>(v8257)
  t933 = (v8067 - v8324)
  t934 = extract<63:56>(v8067)
  t935 = extract<55:48>(v8067)
  t936 = extract<47:40>(v8067)
  t937 = extract<39:32>(v8067)
  t938 = extract<31:24>(v8067)
  t939 = extract<23:16>(v8067)
  t940 = extract<15:8>(v8067)
  t941 = extract<63:56>(v8347)
  t942 = extract<55:48>(v8347)
  t943 = extract<47:40>(v8347)
  t944 = extract<39:32>(v8347)
  t945 = extract<31:24>(v8347)
  t946 = extract<23:16>(v8347)
  t947 = extract<15:8>(v8347)
  t948 = (extract<7:0>(v8067) & (((~(v8328) & ~(v8332)) == 1) ? 0x1 : 0x0))
  t949 = zext<?>(v8573)
  t950 = extract<63:56>(v8575)
  t951 = extract<55:48>(v8575)
  t952 = extract<47:40>(v8575)
  t953 = extract<39:32>(v8575)
  t954 = extract<31:24>(v8574)
  t955 = extract<23:16>(v8574)
  t956 = extract<15:8>(v8574)
  t957 = extract<63:56>(v6805)
  t958 = extract<55:48>(v6805)
  t959 = extract<47:40>(v6805)
  t960 = extract<39:32>(v6805)
  t961 = extract<31:24>(v6805)
  t962 = extract<23:16>(v6805)
  t963 = extract<15:8>(v6805)
  t964 = extract<63:56>(v8658)
  t965 = extract<55:48>(v8658)
  t966 = extract<47:40>(v8658)
  t967 = extract<39:32>(v8658)
  t968 = extract<31:24>(v8658)
  t969 = extract<23:16>(v8658)
  t970 = extract<15:8>(v8658)
  t971 = (v8689 - v8696)
  t972 = (((v8597 == 1) ? 0x1 : 0x0) & (((~(v8328) & ~(v8332)) == 1) ? 0x1 : 0x0))
  t973 = zext<?>(v8710)
  t974 = (extract<31:0>(v8708) & v8711)
  t975 = extract<63:56>(v8844)
  t976 = extract<55:48>(v8844)
  t977 = extract<47:40>(v8844)
  t978 = extract<39:32>(v8844)
  t979 = extract<31:24>(v8844)
  t980 = extract<23:16>(v8844)
  t981 = extract<15:8>(v8844)
  t982 = extract<63:56>(v8722)
  t983 = extract<55:48>(v8722)
  t984 = extract<47:40>(v8722)
  t985 = extract<39:32>(v8722)
  t986 = extract<31:24>(v8714)
  t987 = extract<23:16>(v8714)
  t988 = extract<15:8>(v8714)
  t989 = extract<63:56>(v8914)
  t990 = extract<55:48>(v8914)
  t991 = extract<47:40>(v8914)
  t992 = extract<39:32>(v8914)
  t993 = extract<31:24>(v8914)
  t994 = extract<23:16>(v8914)
  t995 = extract<15:8>(v8914)
  t996 = extract<31:0>(v8942)
  t997 = ((((v8973 == 0) ? 0x1 : 0x0) | ((v6711 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8942)) | ((v6711 == 1) ? 0x1 : 0x0)))
  t998 = zext<?>(v9082)
  t999 = extract<63:56>(v9095)
  t1000 = extract<55:48>(v9095)
  t1001 = extract<47:40>(v9095)
  t1002 = extract<39:32>(v9095)
  t1003 = extract<31:24>(v9095)
  t1004 = extract<23:16>(v9095)
  t1005 = extract<15:8>(v9095)
  t1006 = extract<63:56>(v9116)
  t1007 = extract<55:48>(v9116)
  t1008 = extract<47:40>(v9116)
  t1009 = extract<39:32>(v9116)
  t1010 = extract<31:24>(v9116)
  t1011 = extract<23:16>(v9116)
  t1012 = extract<15:8>(v9116)
  t1013 = extract<31:0>(v9135)
  t1014 = extract<63:56>(v9152)
  t1015 = extract<55:48>(v9152)
  t1016 = extract<47:40>(v9152)
  t1017 = extract<39:32>(v9152)
  t1018 = extract<31:24>(v9152)
  t1019 = extract<23:16>(v9152)
  t1020 = extract<15:8>(v9152)
  t1021 = extract<63:56>(v9185)
  t1022 = extract<55:48>(v9185)
  t1023 = extract<47:40>(v9185)
  t1024 = extract<39:32>(v9185)
  t1025 = extract<31:24>(v9185)
  t1026 = extract<23:16>(v9185)
  t1027 = extract<15:8>(v9185)
  t1028 = extract<63:56>(v9249)
  t1029 = extract<55:48>(v9249)
  t1030 = extract<47:40>(v9249)
  t1031 = extract<39:32>(v9249)
  t1032 = extract<31:24>(v9249)
  t1033 = extract<23:16>(v9249)
  t1034 = extract<15:8>(v9249)
  t1035 = extract<63:56>(v9366)
  t1036 = extract<55:48>(v9366)
  t1037 = extract<47:40>(v9366)
  t1038 = extract<39:32>(v9366)
  t1039 = extract<31:24>(v9366)
  t1040 = extract<23:16>(v9366)
  t1041 = extract<15:8>(v9366)
  t1042 = extract<63:56>(v9439)
  t1043 = extract<55:48>(v9439)
  t1044 = extract<47:40>(v9439)
  t1045 = extract<39:32>(v9439)
  t1046 = extract<31:24>(v9439)
  t1047 = extract<23:16>(v9439)
  t1048 = extract<15:8>(v9439)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14144b776: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141764fb8: mov rbp, rsp
    rbp = v2770;

    // 0x141764fc2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141764fca: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x141764fd6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141764fde: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141764fed: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14176500f: seta r8b
    r8 = t1;

    // 0x14176504c: mov r8, rsi
    r8 = v2906;

    // 0x14176505f: imul r9, rdx
    r9 = v2926;

    // 0x141765083: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x14176508b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141765093: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1417650bd: mov r8, rsi
    r8 = v2906;

    // 0x1417650d0: imul r9, rdx
    r9 = v3024;

    // 0x141765105: imul rdi, rdx
    rdi = v3084;

    // 0x14176513e: mov rdi, r13
    rdi = v2973;

    // 0x141765141: xor rdi, rsi
    rdi = t2;

    // 0x141765144: imul rdi, rsi
    rdi = t3;

    // 0x141765148: mov rcx, rdi
    rcx = v3172;

    // 0x14176514b: shr rcx, 0x3c
    rcx = t4;

    // 0x14176514f: mov rdx, rdi
    rdx = v3172;

    // 0x141765152: shr rdx, 0x20
    rdx = t5;

    // 0x141765156: shr rdx, cl
    rdx = t6;

    // 0x141765163: mov r9, r13
    r9 = v2973;

    // 0x141765166: xor r9, r8
    r9 = t7;

    // 0x141765169: imul r9, r8
    r9 = t8;

    // 0x14176516d: mov rcx, r9
    rcx = v3212;

    // 0x141765170: shr rcx, 0x3c
    rcx = t9;

    // 0x141765174: mov r11, r9
    r11 = v3212;

    // 0x141765177: shr r11, 0x20
    r11 = t10;

    // 0x14176517b: shr r11, cl
    r11 = t11;

    // 0x14176517e: xor rdx, rdi
    rdx = t12;

    // 0x141765181: imul rdx, rsi
    rdx = t13;

    // 0x141765185: xor r11, r9
    r11 = t14;

    // 0x141765188: imul r11, r8
    r11 = t15;

    // 0x14176518c: xor r11, rdx
    r11 = t16;

    // 0x141765199: add rsi, r11
    rsi = t17;

    // 0x1417651a6: mov r8, r13
    r8 = v2973;

    // 0x1417651a9: xor r8, rdi
    r8 = t18;

    // 0x1417651ac: imul r8, rdi
    r8 = t19;

    // 0x1417651b0: mov rcx, r8
    rcx = v3291;

    // 0x1417651b3: shr rcx, 0x3c
    rcx = t20;

    // 0x1417651b7: mov r9, r8
    r9 = v3291;

    // 0x1417651ba: shr r9, 0x20
    r9 = t21;

    // 0x1417651be: shr r9, cl
    r9 = t22;

    // 0x1417651c1: xor r9, r8
    r9 = t23;

    // 0x1417651c4: imul r9, rdi
    r9 = t24;

    // 0x1417651c8: xor r9, rdx
    r9 = t25;

    // 0x1417651d5: xor r8, r9
    r8 = t26;

    // 0x1417651e2: mov r9, r13
    r9 = v2973;

    // 0x1417651e5: xor r9, rdi
    r9 = t27;

    // 0x1417651e8: imul r9, rdi
    r9 = t28;

    // 0x1417651ec: mov rcx, r9
    rcx = v3358;

    // 0x1417651ef: shr rcx, 0x3c
    rcx = t29;

    // 0x1417651f3: mov r11, r9
    r11 = v3358;

    // 0x1417651f6: shr r11, 0x20
    r11 = t30;

    // 0x1417651fa: shr r11, cl
    r11 = t31;

    // 0x1417651fd: xor r11, r9
    r11 = t32;

    // 0x141765200: imul r11, rdi
    r11 = t33;

    // 0x141765204: xor r11, rdx
    r11 = t34;

    // 0x141765211: xor rcx, r11
    rcx = t35;

    // 0x141765216: or rcx, r8
    rcx = t36;

    // 0x141765219: sete dil
    rdi = t37;

    // 0x141765227: mov r9, r13
    r9 = v2973;

    // 0x14176522a: xor r9, r8
    r9 = t38;

    // 0x14176522d: imul r9, r8
    r9 = t39;

    // 0x141765231: mov rcx, r9
    rcx = v3441;

    // 0x141765234: shr rcx, 0x3c
    rcx = t40;

    // 0x141765238: mov r11, r9
    r11 = v3441;

    // 0x14176523b: shr r11, 0x20
    r11 = t41;

    // 0x14176523f: shr r11, cl
    r11 = t42;

    // 0x141765242: xor r11, r9
    r11 = t43;

    // 0x141765245: imul r11, r8
    r11 = t44;

    // 0x141765249: xor r11, rdx
    r11 = t45;

    // 0x14176525e: sete cl
    rcx = t46;

    // 0x141765261: and ecx, edi
    rcx = t47;

    // 0x141765263: mov r9, rcx
    r9 = v3503;

    // 0x141765270: mov r8, r13
    r8 = v2973;

    // 0x141765273: xor r8, rdi
    r8 = t48;

    // 0x141765276: imul r8, rdi
    r8 = t49;

    // 0x14176527a: mov rcx, r8
    rcx = v3523;

    // 0x14176527d: shr rcx, 0x3c
    rcx = t50;

    // 0x141765281: mov rdx, r8
    rdx = v3523;

    // 0x141765284: shr rdx, 0x20
    rdx = t51;

    // 0x141765288: shr rdx, cl
    rdx = t52;

    // 0x14176528b: imul r9, rsi
    r9 = t53;

    // 0x14176528f: mov rbx, r9
    rbx = v3552;

    // 0x141765292: xor rdx, r8
    rdx = t54;

    // 0x141765295: imul rdx, rdi
    rdx = t55;

    // 0x1417652a3: mov rdi, r13
    rdi = v2973;

    // 0x1417652a6: xor rdi, rsi
    rdi = t56;

    // 0x1417652a9: imul rdi, rsi
    rdi = t57;

    // 0x1417652ad: mov rcx, rdi
    rcx = v3580;

    // 0x1417652b0: shr rcx, 0x3c
    rcx = t58;

    // 0x1417652b4: mov r8, rdi
    r8 = v3580;

    // 0x1417652b7: shr r8, 0x20
    r8 = t59;

    // 0x1417652bb: shr r8, cl
    r8 = t60;

    // 0x1417652be: xor r8, rdi
    r8 = t61;

    // 0x1417652c1: imul r8, rsi
    r8 = t62;

    // 0x1417652c5: xor r8, rdx
    r8 = t63;

    // 0x1417652d2: xor rcx, r8
    rcx = t64;

    // 0x1417652d5: mov r11, rcx
    r11 = v3629;

    // 0x1417652e9: mov rdi, r13
    rdi = v2973;

    // 0x1417652ec: mov r9, r13
    r9 = v2973;

    // 0x1417652ef: xor rdi, rsi
    rdi = t65;

    // 0x1417652f2: imul rdi, rsi
    rdi = t66;

    // 0x1417652f6: mov rcx, rdi
    rcx = v3662;

    // 0x1417652f9: shr rcx, 0x3c
    rcx = t67;

    // 0x1417652fd: mov r8, rdi
    r8 = v3662;

    // 0x141765300: shr r8, 0x20
    r8 = t68;

    // 0x141765304: shr r8, cl
    r8 = t69;

    // 0x141765307: xor r8, rdi
    r8 = t70;

    // 0x14176530a: imul r8, rsi
    r8 = t71;

    // 0x14176530e: xor r8, rdx
    r8 = t72;

    // 0x14176531b: xor rdi, r8
    rdi = t73;

    // 0x141765325: mov r13, r14
    r13 = v2833;

    // 0x141765348: sub rcx, rbx
    rcx = t74;

    // 0x14176534b: mov r14, rbx
    r14 = v3556;

    // 0x141765352: add rcx, 0x1f8dd
    rcx = t75;

    // 0x141765359: imul rcx, rsi
    rcx = v3787;

    // 0x14176535d: mov r12, rcx
    r12 = v3795;

    // 0x141765364: mov rcx, r11
    rcx = v3636;

    // 0x141765367: or rcx, rdi
    rcx = t76;

    // 0x14176536a: sete bl
    rbx = t77;

    // 0x141765377: mov rdi, r9
    rdi = v3653;

    // 0x14176537e: xor rdi, rsi
    rdi = t78;

    // 0x141765381: imul rdi, rsi
    rdi = t79;

    // 0x141765385: mov rcx, rdi
    rcx = v3845;

    // 0x141765388: shr rcx, 0x3c
    rcx = t80;

    // 0x14176538c: mov r8, rdi
    r8 = v3845;

    // 0x14176538f: shr r8, 0x20
    r8 = t81;

    // 0x141765393: shr r8, cl
    r8 = t82;

    // 0x141765396: xor r8, rdi
    r8 = t83;

    // 0x141765399: imul r8, rsi
    r8 = t84;

    // 0x14176539d: and al, bl
    rax = t85;

    // 0x14176539f: xor r8, rdx
    r8 = t86;

    // 0x1417653ae: xor rsi, r8
    rsi = t87;

    // 0x1417653b5: sete cl
    rcx = t88;

    // 0x1417653b8: mov r8, rcx
    r8 = v3926;

    // 0x1417653c5: mov rdi, r9
    rdi = v3653;

    // 0x1417653c8: xor rdi, rsi
    rdi = t89;

    // 0x1417653cb: imul rdi, rsi
    rdi = t90;

    // 0x1417653cf: mov rcx, rdi
    rcx = v3941;

    // 0x1417653d2: shr rcx, 0x3c
    rcx = t91;

    // 0x1417653d6: mov r9, rdi
    r9 = v3941;

    // 0x1417653d9: shr r9, 0x20
    r9 = t92;

    // 0x1417653dd: shr r9, cl
    r9 = t93;

    // 0x1417653e0: movzx eax, al
    rax = t94;

    // 0x1417653e3: and r8d, eax
    r8 = t95;

    // 0x1417653ea: xor r9, rdi
    r9 = t96;

    // 0x1417653ed: imul r9, rsi
    r9 = t97;

    // 0x1417653f1: xor r9, rdx
    r9 = t98;

    // 0x1417653fb: lea rsi, [r14 + r12]
    rsi = t99;

    // 0x1417653ff: mov rax, r9
    rax = v4004;

    // 0x141765402: sub rax, rsi
    rax = t100;

    // 0x14176540f: mov r9, r15
    r9 = v2975;

    // 0x141765412: xor r9, rdx
    r9 = v4034;

    // 0x141765419: mov rcx, r9
    rcx = v4045;

    // 0x141765420: mov rdi, r9
    rdi = v4045;

    // 0x141765434: add r12, rax
    r12 = t101;

    // 0x141765448: mov r9, r15
    r9 = v2975;

    // 0x14176544b: xor r9, rax
    r9 = v4095;

    // 0x141765452: mov rcx, r9
    rcx = v4106;

    // 0x141765459: mov rdx, r9
    rdx = v4106;

    // 0x141765477: mov r9, r15
    r9 = v2975;

    // 0x14176547a: xor r9, rax
    r9 = v4153;

    // 0x141765481: mov rcx, r9
    rcx = v4164;

    // 0x141765488: mov rbx, r9
    rbx = v4164;

    // 0x14176548f: shr rbx, cl
    rbx = v4179;

    // 0x1417654b6: imul r12, r8
    r12 = t102;

    // 0x1417654ba: mov r8, r13
    r8 = v3729;

    // 0x1417654c7: add rsi, r12
    rsi = t103;

    // 0x1417654d4: sub r14, rsi
    r14 = t104;

    // 0x1417654de: imul r14, rdi
    r14 = v4256;

    // 0x1417654f3: mov rbx, r15
    rbx = v2975;

    // 0x1417654f6: xor rbx, r9
    rbx = v4290;

    // 0x1417654fd: mov rcx, rbx
    rcx = v4301;

    // 0x141765504: mov r13, rbx
    r13 = v4301;

    // 0x14176552d: mov r9, rax
    r9 = v4372;

    // 0x14176553a: mov rax, r15
    rax = v2975;

    // 0x14176553d: xor rax, rbx
    rax = v4376;

    // 0x141765544: mov rcx, rax
    rcx = v4387;

    // 0x14176554b: mov r13, rax
    r13 = v4387;

    // 0x14176556a: sub r13, rsi
    r13 = t105;

    // 0x14176556d: sub r13, r14
    r13 = t106;

    // 0x14176557a: add r11, r13
    r11 = t107;

    // 0x141765595: lea rax, [r14 + r11]
    rax = v4277;

    // 0x14176559d: add rsi, rax
    rsi = t108;

    // 0x1417655aa: mov rax, r15
    rax = v2975;

    // 0x1417655ad: xor rax, r13
    rax = v4528;

    // 0x1417655b4: mov rcx, rax
    rcx = v4539;

    // 0x1417655bb: mov rdx, rax
    rdx = v4539;

    // 0x1417655cf: sub r9, rsi
    r9 = t109;

    // 0x1417655e3: mov r13, r15
    r13 = v2975;

    // 0x1417655e6: xor r13, rax
    r13 = v4589;

    // 0x1417655ed: mov rcx, r13
    rcx = v4600;

    // 0x1417655f4: mov rsi, r13
    rsi = v4600;

    // 0x141765612: mov rax, r15
    rax = v2975;

    // 0x141765615: xor rax, rdi
    rax = v4647;

    // 0x14176561c: mov rcx, rax
    rcx = v4658;

    // 0x141765623: mov r13, rax
    r13 = v4658;

    // 0x14176565d: imul r9, rdx
    r9 = v4570;

    // 0x141765671: mov rdi, r15
    rdi = v2975;

    // 0x141765674: mov r8, r15
    r8 = v2975;

    // 0x14176567b: xor rdi, rdx
    rdi = v4758;

    // 0x141765682: mov rcx, rdi
    rcx = v4782;

    // 0x141765689: mov r13, rdi
    r13 = v4782;

    // 0x14176569d: mov r10, qword ptr [rbp - 0x10]
    r10 = v3104;

    // 0x1417656a1: mov r15, qword ptr [rbp - 0x20]
    r15 = v3142;

    // 0x1417656cf: mov rdi, rcx
    rdi = v4869;

    // 0x1417656dc: xor r8, rax
    r8 = v4878;

    // 0x1417656e3: mov rcx, r8
    rcx = v4887;

    // 0x1417656ea: mov rbx, r8
    rbx = v4887;

    // 0x1417656fe: add r12, qword ptr [rbp - 0x60]
    r12 = t110;

    // 0x141765702: mov r10, qword ptr [rbp - 0x70]
    r10 = v3556;

    // 0x141765706: sub rbx, r10
    rbx = t111;

    // 0x141765709: mov rax, rbx
    rax = v4944;

    // 0x14176570c: sub rax, r12
    rax = t112;

    // 0x14176570f: sub rax, r14
    rax = t113;

    // 0x141765712: sub rax, r11
    rax = v4962;

    // 0x141765715: sub rax, r9
    rax = t114;

    // 0x141765722: add rsi, rax
    rsi = t115;

    // 0x141765725: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x141765729: add rax, r10
    rax = t116;

    // 0x141765730: add r12, rax
    r12 = t117;

    // 0x141765733: add r12, qword ptr [rbp - 0x48]
    r12 = t118;

    // 0x141765737: add r12, r9
    r12 = t119;

    // 0x14176573e: mov r9, rdi
    r9 = v4876;

    // 0x14176574f: add r12, rcx
    r12 = t120;

    // 0x141765752: add r12, rsi
    r12 = v5060;

    // 0x141765759: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3908;

    // 0x14176575d: or rdx, qword ptr [rbp - 0x88]
    rdx = t121;

    // 0x141765764: mov rax, qword ptr [rbp - 0x28]
    rax = v4233;

    // 0x14176576e: mov rax, qword ptr [rbp - 0xb0]
    rax = v2805;

    // 0x141765775: sub rax, qword ptr [rbp - 0x30]
    rax = t122;

    // 0x141765780: or rdx, qword ptr [rbp - 0x90]
    rdx = t123;

    // 0x141765787: setne dil
    rdi = t124;

    // 0x14176578b: mov r14, qword ptr [rbp - 0x50]
    r14 = v4418;

    // 0x14176578f: or r14, qword ptr [rbp - 0x68]
    r14 = v4264;

    // 0x141765798: sub rdx, r10
    rdx = t125;

    // 0x1417657a5: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3740;

    // 0x1417657ac: imul r12, r15
    r12 = v5149;

    // 0x1417657ba: imul r15, r8
    r15 = v5157;

    // 0x1417657be: or dil, sil
    rdi = t124;

    // 0x1417657c1: and dil, r11b
    rdi = t126;

    // 0x1417657c4: mov r11, qword ptr [rbp - 0x18]
    r11 = v4732;

    // 0x1417657c8: imul rdx, r11
    rdx = v5141;

    // 0x1417657cc: or r11, r9
    r11 = v5177;

    // 0x1417657da: mov r9, qword ptr [rbp - 0x80]
    r9 = v3975;

    // 0x1417657de: imul r10, r9
    r10 = t127;

    // 0x1417657e2: sub r15, r10
    r15 = t128;

    // 0x1417657ef: add r13, r15
    r13 = t129;

    // 0x1417657f2: imul r13, r14
    r13 = v5216;

    // 0x1417657f9: movzx esi, dil
    rsi = t130;

    // 0x1417657fd: or r14, rsi
    r14 = t131;

    // 0x141765800: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141765807: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5068;

    // 0x14176580e: mov rsi, rax
    rsi = v5104;

    // 0x141765811: imul rsi, r14
    rsi = t132;

    // 0x141765815: mov r8, qword ptr [rbp - 0x30]
    r8 = v3653;

    // 0x141765819: add rsi, r8
    rsi = t133;

    // 0x141765820: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2977;

    // 0x141765827: mov esi, edi
    rsi = t134;

    // 0x141765829: sub r8, rsi
    r8 = t135;

    // 0x14176582c: imul r8, r14
    r8 = t136;

    // 0x141765830: add r8, rsi
    r8 = t137;

    // 0x14176583a: mov r8, qword ptr [rbp - 0x58]
    r8 = v2975;

    // 0x14176583e: sub r8, rsi
    r8 = t138;

    // 0x141765841: imul r8, r14
    r8 = t139;

    // 0x141765845: add r8, rsi
    r8 = t140;

    // 0x141765859: mov rax, qword ptr [rbp - 0x28]
    rax = v4233;

    // 0x141765860: sub rdi, rsi
    rdi = t141;

    // 0x141765863: mov r8, rdi
    r8 = v5368;

    // 0x141765870: add rdi, r8
    rdi = t142;

    // 0x141765873: imul rdi, r14
    rdi = t143;

    // 0x141765884: add r8, rdi
    r8 = t144;

    // 0x14176589b: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x1417658af: add rdi, qword ptr [rbp - 0x98]
    rdi = t145;

    // 0x1417658b6: imul rdi, r9
    rdi = t146;

    // 0x1417658ca: sub r8, rdi
    r8 = t147;

    // 0x1417658d7: add r9, r8
    r9 = t148;

    // 0x1417658da: add rdi, rsi
    rdi = t149;

    // 0x1417658e7: add rsi, rdi
    rsi = t150;

    // 0x1417658ea: imul r9, r11
    r9 = v5489;

    // 0x1417658ee: add rsi, r9
    rsi = t151;

    // 0x1417658f8: sub rbx, rdx
    rbx = t152;

    // 0x141765905: add rsi, rbx
    rsi = t153;

    // 0x14176590d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2820;

    // 0x141765914: mov rax, qword ptr [rbp - 0x20]
    rax = v4998;

    // 0x141765918: add rax, rdi
    rax = t154;

    // 0x14176591b: add rax, rdx
    rax = t155;

    // 0x14176591e: mov rdx, rax
    rdx = v5572;

    // 0x14176592b: add rax, rdx
    rax = t156;

    // 0x14176592e: add rax, rsi
    rax = v5584;

    // 0x141765938: sub r15, r13
    r15 = t157;

    // 0x141765945: add rax, r15
    rax = t158;

    // 0x141765948: imul rax, r11
    rax = v5621;

    // 0x14176594f: add r12, r10
    r12 = t159;

    // 0x141765952: add r12, r13
    r12 = t160;

    // 0x141765955: add r12, rax
    r12 = t161;

    // 0x141765962: add rax, r12
    rax = t162;

    // 0x141765965: add rax, qword ptr [rbp - 0x10]
    rax = t163;

    // 0x141765969: mov r12, rcx
    r12 = v5246;

    // 0x141765973: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5519;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5592;

    // 0x14038d534: mov rsp, r12
    rsp = v5683;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t164;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;

    // 0x14038d54f: add rsp, rax
    rsp = t176;

    // 0x14038d56b: mov r12, rsp
    r12 = v6506;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t177;

    // 0x14038d572: sub rsp, 8
    rsp = t178;

    // 0x140174a23: mov rax, qword ptr [r12]
    rax = v5248;

    // 0x140174a31: add rcx, rax
    rcx = t179;

    // 0x140174a42: add rdx, rax
    rdx = t180;

    // 0x140174a4d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t181;

    // 0x140174a5f: add rax, rcx
    rax = t182;

    // 0x141764fb7: push rbp
    rsp = t183;

    // 0x141764fb8: mov rbp, rsp
    rbp = v6598;

    // 0x141764fbb: sub rsp, 0xc8
    rsp = t184;

    // 0x141764fc2: mov rax, qword ptr [r12]
    rax = v6538;

    // 0x141764fca: mov rbx, qword ptr [r12 + 0x30]
    rbx = v5269;

    // 0x141764fed: mov r14, qword ptr [r12 + 0x198]
    r14 = v6559;

    // 0x141764fff: xor rdi, r14
    rdi = t185;

    // 0x14176500f: seta r8b
    r8 = t186;

    // 0x141765026: seta al
    rax = t187;

    // 0x141765036: setb dl
    rdx = t188;

    // 0x14176503c: or dl, r8b
    rdx = t189;

    // 0x14176503f: movzx edx, dl
    rdx = t190;

    // 0x141765042: lea rsi, [rbp - 0xc8]
    rsi = t191;

    // 0x141765049: sub rsi, rcx
    rsi = t192;

    // 0x14176504c: mov r8, rsi
    r8 = v6736;

    // 0x14176504f: sub r8, rdi
    r8 = t193;

    // 0x14176505c: add r9, r8
    r9 = t194;

    // 0x14176505f: imul r9, rdx
    r9 = t195;

    // 0x141765063: add rdi, rcx
    rdi = t196;

    // 0x141765066: add rdi, r9
    rdi = t197;

    // 0x141765073: xor r8, r14
    r8 = t198;

    // 0x141765080: add r9, r8
    r9 = t199;

    // 0x141765083: mov r13, qword ptr [r12 + 0xe8]
    r13 = v5305;

    // 0x14176508b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v5338;

    // 0x141765093: mov r8, qword ptr [r12 + 0x170]
    r8 = v5402;

    // 0x1417650ba: xor rdi, r14
    rdi = t200;

    // 0x1417650bd: mov r8, rsi
    r8 = v6736;

    // 0x1417650c0: sub r8, rdi
    r8 = t201;

    // 0x1417650cd: add r9, r8
    r9 = t202;

    // 0x1417650d0: imul r9, rdx
    r9 = t203;

    // 0x1417650d4: add rdi, rcx
    rdi = t204;

    // 0x1417650d7: add rdi, r9
    rdi = t205;

    // 0x1417650f2: xor r8, r14
    r8 = t206;

    // 0x1417650f5: sub rsi, r8
    rsi = t207;

    // 0x141765102: add rdi, rsi
    rdi = t208;

    // 0x141765105: imul rdi, rdx
    rdi = t209;

    // 0x141765109: add r8, rcx
    r8 = t210;

    // 0x14176510c: add r8, rdi
    r8 = t211;

    // 0x14176511d: xor rcx, r14
    rcx = t212;

    // 0x14176512d: add rdx, rcx
    rdx = t213;

    // 0x14176513e: mov rdi, r13
    rdi = v6803;

    // 0x141765141: xor rdi, rsi
    rdi = t214;

    // 0x141765144: imul rdi, rsi
    rdi = t215;

    // 0x141765148: mov rcx, rdi
    rcx = v7002;

    // 0x14176514b: shr rcx, 0x3c
    rcx = t216;

    // 0x14176514f: mov rdx, rdi
    rdx = v7002;

    // 0x141765152: shr rdx, 0x20
    rdx = t217;

    // 0x141765156: shr rdx, cl
    rdx = t218;

    // 0x141765163: mov r9, r13
    r9 = v6803;

    // 0x141765166: xor r9, r8
    r9 = t219;

    // 0x141765169: imul r9, r8
    r9 = t220;

    // 0x14176516d: mov rcx, r9
    rcx = v7042;

    // 0x141765170: shr rcx, 0x3c
    rcx = t221;

    // 0x141765174: mov r11, r9
    r11 = v7042;

    // 0x141765177: shr r11, 0x20
    r11 = t222;

    // 0x14176517b: shr r11, cl
    r11 = t223;

    // 0x14176517e: xor rdx, rdi
    rdx = t224;

    // 0x141765181: imul rdx, rsi
    rdx = t225;

    // 0x141765185: xor r11, r9
    r11 = t226;

    // 0x141765188: imul r11, r8
    r11 = t227;

    // 0x14176518c: xor r11, rdx
    r11 = t228;

    // 0x141765199: add rsi, r11
    rsi = t229;

    // 0x1417651a6: mov r8, r13
    r8 = v6803;

    // 0x1417651a9: xor r8, rdi
    r8 = t230;

    // 0x1417651ac: imul r8, rdi
    r8 = t231;

    // 0x1417651b0: mov rcx, r8
    rcx = v7121;

    // 0x1417651b3: shr rcx, 0x3c
    rcx = t232;

    // 0x1417651b7: mov r9, r8
    r9 = v7121;

    // 0x1417651ba: shr r9, 0x20
    r9 = t233;

    // 0x1417651be: shr r9, cl
    r9 = t234;

    // 0x1417651c1: xor r9, r8
    r9 = t235;

    // 0x1417651c4: imul r9, rdi
    r9 = t236;

    // 0x1417651c8: xor r9, rdx
    r9 = t237;

    // 0x1417651d5: xor r8, r9
    r8 = t238;

    // 0x1417651e2: mov r9, r13
    r9 = v6803;

    // 0x1417651e5: xor r9, rdi
    r9 = t239;

    // 0x1417651e8: imul r9, rdi
    r9 = t240;

    // 0x1417651ec: mov rcx, r9
    rcx = v7188;

    // 0x1417651ef: shr rcx, 0x3c
    rcx = t241;

    // 0x1417651f3: mov r11, r9
    r11 = v7188;

    // 0x1417651f6: shr r11, 0x20
    r11 = t242;

    // 0x1417651fa: shr r11, cl
    r11 = t243;

    // 0x1417651fd: xor r11, r9
    r11 = t244;

    // 0x141765200: imul r11, rdi
    r11 = t245;

    // 0x141765204: xor r11, rdx
    r11 = t246;

    // 0x141765211: xor rcx, r11
    rcx = t247;

    // 0x141765216: or rcx, r8
    rcx = t248;

    // 0x141765219: sete dil
    rdi = t249;

    // 0x141765227: mov r9, r13
    r9 = v6803;

    // 0x14176522a: xor r9, r8
    r9 = t250;

    // 0x14176522d: imul r9, r8
    r9 = t251;

    // 0x141765231: mov rcx, r9
    rcx = v7271;

    // 0x141765234: shr rcx, 0x3c
    rcx = t252;

    // 0x141765238: mov r11, r9
    r11 = v7271;

    // 0x14176523b: shr r11, 0x20
    r11 = t253;

    // 0x14176523f: shr r11, cl
    r11 = t254;

    // 0x141765242: xor r11, r9
    r11 = t255;

    // 0x141765245: imul r11, r8
    r11 = t256;

    // 0x141765249: xor r11, rdx
    r11 = t257;

    // 0x14176525e: sete cl
    rcx = t258;

    // 0x141765261: and ecx, edi
    rcx = t259;

    // 0x141765263: mov r9, rcx
    r9 = v7333;

    // 0x141765270: mov r8, r13
    r8 = v6803;

    // 0x141765273: xor r8, rdi
    r8 = t260;

    // 0x141765276: imul r8, rdi
    r8 = t261;

    // 0x14176527a: mov rcx, r8
    rcx = v7353;

    // 0x14176527d: shr rcx, 0x3c
    rcx = t262;

    // 0x141765281: mov rdx, r8
    rdx = v7353;

    // 0x141765284: shr rdx, 0x20
    rdx = t263;

    // 0x141765288: shr rdx, cl
    rdx = t264;

    // 0x14176528b: imul r9, rsi
    r9 = t265;

    // 0x14176528f: mov rbx, r9
    rbx = v7382;

    // 0x141765292: xor rdx, r8
    rdx = t266;

    // 0x141765295: imul rdx, rdi
    rdx = t267;

    // 0x1417652a3: mov rdi, r13
    rdi = v6803;

    // 0x1417652a6: xor rdi, rsi
    rdi = t268;

    // 0x1417652a9: imul rdi, rsi
    rdi = t269;

    // 0x1417652ad: mov rcx, rdi
    rcx = v7410;

    // 0x1417652b0: shr rcx, 0x3c
    rcx = t270;

    // 0x1417652b4: mov r8, rdi
    r8 = v7410;

    // 0x1417652b7: shr r8, 0x20
    r8 = t271;

    // 0x1417652bb: shr r8, cl
    r8 = t272;

    // 0x1417652be: xor r8, rdi
    r8 = t273;

    // 0x1417652c1: imul r8, rsi
    r8 = t274;

    // 0x1417652c5: xor r8, rdx
    r8 = t275;

    // 0x1417652d2: xor rcx, r8
    rcx = t276;

    // 0x1417652d5: mov r11, rcx
    r11 = v7459;

    // 0x1417652e9: mov rdi, r13
    rdi = v6803;

    // 0x1417652ec: mov r9, r13
    r9 = v6803;

    // 0x1417652ef: xor rdi, rsi
    rdi = t277;

    // 0x1417652f2: imul rdi, rsi
    rdi = t278;

    // 0x1417652f6: mov rcx, rdi
    rcx = v7492;

    // 0x1417652f9: shr rcx, 0x3c
    rcx = t279;

    // 0x1417652fd: mov r8, rdi
    r8 = v7492;

    // 0x141765300: shr r8, 0x20
    r8 = t280;

    // 0x141765304: shr r8, cl
    r8 = t281;

    // 0x141765307: xor r8, rdi
    r8 = t282;

    // 0x14176530a: imul r8, rsi
    r8 = t283;

    // 0x14176530e: xor r8, rdx
    r8 = t284;

    // 0x14176531b: xor rdi, r8
    rdi = t285;

    // 0x141765325: mov r13, r14
    r13 = v6661;

    // 0x141765328: mov ecx, r13d
    rcx = t286;

    // 0x14176532b: and ecx, eax
    rcx = t287;

    // 0x14176532d: movzx esi, cl
    rsi = t288;

    // 0x141765348: sub rcx, rbx
    rcx = t289;

    // 0x14176534b: mov r14, rbx
    r14 = v7386;

    // 0x141765352: add rcx, 0x1f8dd
    rcx = t290;

    // 0x141765359: imul rcx, rsi
    rcx = t291;

    // 0x14176535d: mov r12, rcx
    r12 = v7629;

    // 0x141765364: mov rcx, r11
    rcx = v7466;

    // 0x141765367: or rcx, rdi
    rcx = t292;

    // 0x14176536a: sete bl
    rbx = t293;

    // 0x141765377: mov rdi, r9
    rdi = v7483;

    // 0x14176537e: xor rdi, rsi
    rdi = t294;

    // 0x141765381: imul rdi, rsi
    rdi = t295;

    // 0x141765385: mov rcx, rdi
    rcx = v7679;

    // 0x141765388: shr rcx, 0x3c
    rcx = t296;

    // 0x14176538c: mov r8, rdi
    r8 = v7679;

    // 0x14176538f: shr r8, 0x20
    r8 = t297;

    // 0x141765393: shr r8, cl
    r8 = t298;

    // 0x141765396: xor r8, rdi
    r8 = t299;

    // 0x141765399: imul r8, rsi
    r8 = t300;

    // 0x14176539d: and al, bl
    rax = t301;

    // 0x14176539f: xor r8, rdx
    r8 = t302;

    // 0x1417653ae: xor rsi, r8
    rsi = t303;

    // 0x1417653b5: sete cl
    rcx = t304;

    // 0x1417653b8: mov r8, rcx
    r8 = v7760;

    // 0x1417653c5: mov rdi, r9
    rdi = v7483;

    // 0x1417653c8: xor rdi, rsi
    rdi = t305;

    // 0x1417653cb: imul rdi, rsi
    rdi = t306;

    // 0x1417653cf: mov rcx, rdi
    rcx = v7775;

    // 0x1417653d2: shr rcx, 0x3c
    rcx = t307;

    // 0x1417653d6: mov r9, rdi
    r9 = v7775;

    // 0x1417653d9: shr r9, 0x20
    r9 = t308;

    // 0x1417653dd: shr r9, cl
    r9 = t309;

    // 0x1417653e0: movzx eax, al
    rax = t310;

    // 0x1417653e3: and r8d, eax
    r8 = t311;

    // 0x1417653ea: xor r9, rdi
    r9 = t312;

    // 0x1417653ed: imul r9, rsi
    r9 = t313;

    // 0x1417653f1: xor r9, rdx
    r9 = t314;

    // 0x1417653fb: lea rsi, [r14 + r12]
    rsi = t315;

    // 0x1417653ff: mov rax, r9
    rax = v7838;

    // 0x141765402: sub rax, rsi
    rax = t316;

    // 0x14176540f: mov r9, r15
    r9 = v6805;

    // 0x141765412: xor r9, rdx
    r9 = t317;

    // 0x141765415: imul r9, rdx
    r9 = t318;

    // 0x141765419: mov rcx, r9
    rcx = v7879;

    // 0x14176541c: shr rcx, 0x3c
    rcx = t319;

    // 0x141765420: mov rdi, r9
    rdi = v7879;

    // 0x141765423: shr rdi, 0x20
    rdi = t320;

    // 0x141765427: shr rdi, cl
    rdi = t321;

    // 0x141765434: add r12, rax
    r12 = t322;

    // 0x141765437: xor rdi, r9
    rdi = t323;

    // 0x14176543a: imul rdi, rdx
    rdi = t324;

    // 0x141765448: mov r9, r15
    r9 = v6805;

    // 0x14176544b: xor r9, rax
    r9 = t325;

    // 0x14176544e: imul r9, rax
    r9 = t326;

    // 0x141765452: mov rcx, r9
    rcx = v7940;

    // 0x141765455: shr rcx, 0x3c
    rcx = t327;

    // 0x141765459: mov rdx, r9
    rdx = v7940;

    // 0x14176545c: shr rdx, 0x20
    rdx = t328;

    // 0x141765460: shr rdx, cl
    rdx = t329;

    // 0x141765463: xor rdx, r9
    rdx = t330;

    // 0x141765466: imul rdx, rax
    rdx = t331;

    // 0x14176546a: xor rdi, rdx
    rdi = t332;

    // 0x141765477: mov r9, r15
    r9 = v6805;

    // 0x14176547a: xor r9, rax
    r9 = t333;

    // 0x14176547d: imul r9, rax
    r9 = t334;

    // 0x141765481: mov rcx, r9
    rcx = v7998;

    // 0x141765484: shr rcx, 0x3c
    rcx = t335;

    // 0x141765488: mov rbx, r9
    rbx = v7998;

    // 0x14176548b: shr rbx, 0x20
    rbx = t336;

    // 0x14176548f: shr rbx, cl
    rbx = t337;

    // 0x14176549c: xor rcx, rdi
    rcx = t338;

    // 0x14176549f: xor rbx, r9
    rbx = t339;

    // 0x1417654a2: imul rbx, rax
    rbx = t340;

    // 0x1417654a6: xor rbx, rdx
    rbx = t341;

    // 0x1417654b3: xor rax, rbx
    rax = t342;

    // 0x1417654b6: imul r12, r8
    r12 = t343;

    // 0x1417654ba: mov r8, r13
    r8 = v7559;

    // 0x1417654bd: mov ebx, r8d
    rbx = t344;

    // 0x1417654c0: mov r10b, byte ptr [rbp - 0x18]
    r10 = t345;

    // 0x1417654c4: and bl, r10b
    rbx = t346;

    // 0x1417654c7: add rsi, r12
    rsi = t347;

    // 0x1417654d4: sub r14, rsi
    r14 = t348;

    // 0x1417654d7: movzx edi, bl
    rdi = t349;

    // 0x1417654de: imul r14, rdi
    r14 = t350;

    // 0x1417654e2: or rax, rcx
    rax = t351;

    // 0x1417654e5: sete dil
    rdi = t352;

    // 0x1417654f3: mov rbx, r15
    rbx = v6805;

    // 0x1417654f6: xor rbx, r9
    rbx = t353;

    // 0x1417654f9: imul rbx, r9
    rbx = t354;

    // 0x1417654fd: mov rcx, rbx
    rcx = v8138;

    // 0x141765500: shr rcx, 0x3c
    rcx = t355;

    // 0x141765504: mov r13, rbx
    r13 = v8138;

    // 0x141765507: shr r13, 0x20
    r13 = t356;

    // 0x14176550b: shr r13, cl
    r13 = t357;

    // 0x14176550e: xor r13, rbx
    r13 = t358;

    // 0x141765511: imul r13, r9
    r13 = t359;

    // 0x141765515: and dil, r10b
    rdi = t360;

    // 0x141765518: xor r13, rdx
    r13 = t361;

    // 0x14176552a: sete al
    rax = t362;

    // 0x14176552d: mov r9, rax
    r9 = v8209;

    // 0x14176553a: mov rax, r15
    rax = v6805;

    // 0x14176553d: xor rax, rbx
    rax = t363;

    // 0x141765540: imul rax, rbx
    rax = t364;

    // 0x141765544: mov rcx, rax
    rcx = v8224;

    // 0x141765547: shr rcx, 0x3c
    rcx = t365;

    // 0x14176554b: mov r13, rax
    r13 = v8224;

    // 0x14176554e: shr r13, 0x20
    r13 = t366;

    // 0x141765552: shr r13, cl
    r13 = t367;

    // 0x141765555: movzx ecx, dil
    rcx = t368;

    // 0x141765559: and r9d, ecx
    r9 = t369;

    // 0x141765560: xor r13, rax
    r13 = t370;

    // 0x141765563: imul r13, rbx
    r13 = t371;

    // 0x141765567: xor r13, rdx
    r13 = t372;

    // 0x14176556a: sub r13, rsi
    r13 = t373;

    // 0x14176556d: sub r13, r14
    r13 = t374;

    // 0x14176557a: add r11, r13
    r11 = t375;

    // 0x14176557d: imul r11, r9
    r11 = t376;

    // 0x141765592: seta bl
    rbx = t377;

    // 0x141765595: lea rax, [r14 + r11]
    rax = t378;

    // 0x14176559d: add rsi, rax
    rsi = t379;

    // 0x1417655aa: mov rax, r15
    rax = v6805;

    // 0x1417655ad: xor rax, r13
    rax = t380;

    // 0x1417655b0: imul rax, r13
    rax = t381;

    // 0x1417655b4: mov rcx, rax
    rcx = v8379;

    // 0x1417655b7: shr rcx, 0x3c
    rcx = t382;

    // 0x1417655bb: mov rdx, rax
    rdx = v8379;

    // 0x1417655be: shr rdx, 0x20
    rdx = t383;

    // 0x1417655c2: shr rdx, cl
    rdx = t384;

    // 0x1417655cf: sub r9, rsi
    r9 = t385;

    // 0x1417655d2: xor rdx, rax
    rdx = t386;

    // 0x1417655d5: imul rdx, r13
    rdx = t387;

    // 0x1417655e3: mov r13, r15
    r13 = v6805;

    // 0x1417655e6: xor r13, rax
    r13 = t388;

    // 0x1417655e9: imul r13, rax
    r13 = t389;

    // 0x1417655ed: mov rcx, r13
    rcx = v8440;

    // 0x1417655f0: shr rcx, 0x3c
    rcx = t390;

    // 0x1417655f4: mov rsi, r13
    rsi = v8440;

    // 0x1417655f7: shr rsi, 0x20
    rsi = t391;

    // 0x1417655fb: shr rsi, cl
    rsi = t392;

    // 0x1417655fe: xor rsi, r13
    rsi = t393;

    // 0x141765601: imul rsi, rax
    rsi = t394;

    // 0x141765605: xor rdx, rsi
    rdx = t395;

    // 0x141765612: mov rax, r15
    rax = v6805;

    // 0x141765615: xor rax, rdi
    rax = t396;

    // 0x141765618: imul rax, rdi
    rax = t397;

    // 0x14176561c: mov rcx, rax
    rcx = v8498;

    // 0x14176561f: shr rcx, 0x3c
    rcx = t398;

    // 0x141765623: mov r13, rax
    r13 = v8498;

    // 0x141765626: shr r13, 0x20
    r13 = t399;

    // 0x14176562a: shr r13, cl
    r13 = t400;

    // 0x141765637: xor rcx, rdx
    rcx = t401;

    // 0x14176563a: xor r13, rax
    r13 = t402;

    // 0x14176563d: imul r13, rdi
    r13 = t403;

    // 0x141765641: xor r13, rsi
    r13 = t404;

    // 0x14176564e: xor rax, r13
    rax = t405;

    // 0x141765651: mov edx, r8d
    rdx = t406;

    // 0x141765654: and dl, bl
    rdx = t407;

    // 0x141765656: movzx edx, dl
    rdx = t408;

    // 0x14176565d: imul r9, rdx
    r9 = t409;

    // 0x141765661: or rax, rcx
    rax = t410;

    // 0x141765664: sete al
    rax = t411;

    // 0x141765671: mov rdi, r15
    rdi = v6805;

    // 0x141765674: mov r8, r15
    r8 = v6805;

    // 0x14176567b: xor rdi, rdx
    rdi = t412;

    // 0x14176567e: imul rdi, rdx
    rdi = t413;

    // 0x141765682: mov rcx, rdi
    rcx = v8625;

    // 0x141765685: shr rcx, 0x3c
    rcx = t414;

    // 0x141765689: mov r13, rdi
    r13 = v8625;

    // 0x14176568c: shr r13, 0x20
    r13 = t415;

    // 0x141765690: shr r13, cl
    r13 = t416;

    // 0x14176569d: mov r10, qword ptr [rbp - 0x10]
    r10 = v6934;

    // 0x1417656a1: mov r15, qword ptr [rbp - 0x20]
    r15 = v6972;

    // 0x1417656a9: xor r13, rdi
    r13 = t417;

    // 0x1417656ac: imul r13, rdx
    r13 = t418;

    // 0x1417656b0: and al, bl
    rax = t419;

    // 0x1417656b2: xor r13, rsi
    r13 = t420;

    // 0x1417656c7: sete cl
    rcx = t421;

    // 0x1417656ca: movzx eax, al
    rax = t422;

    // 0x1417656cd: and ecx, eax
    rcx = t423;

    // 0x1417656cf: mov rdi, rcx
    rdi = v8715;

    // 0x1417656dc: xor r8, rax
    r8 = t424;

    // 0x1417656df: imul r8, rax
    r8 = t425;

    // 0x1417656e3: mov rcx, r8
    rcx = v8733;

    // 0x1417656e6: shr rcx, 0x3c
    rcx = t426;

    // 0x1417656ea: mov rbx, r8
    rbx = v8733;

    // 0x1417656ed: shr rbx, 0x20
    rbx = t427;

    // 0x1417656f1: shr rbx, cl
    rbx = t428;

    // 0x1417656f4: xor rbx, r8
    rbx = t429;

    // 0x1417656f7: imul rbx, rax
    rbx = t430;

    // 0x1417656fb: xor rbx, rsi
    rbx = t431;

    // 0x1417656fe: add r12, qword ptr [rbp - 0x60]
    r12 = t432;

    // 0x141765702: mov r10, qword ptr [rbp - 0x70]
    r10 = v7386;

    // 0x141765706: sub rbx, r10
    rbx = t433;

    // 0x141765709: mov rax, rbx
    rax = v8790;

    // 0x14176570c: sub rax, r12
    rax = t434;

    // 0x14176570f: sub rax, r14
    rax = t435;

    // 0x141765712: sub rax, r11
    rax = t436;

    // 0x141765715: sub rax, r9
    rax = t437;

    // 0x141765722: add rsi, rax
    rsi = t438;

    // 0x141765725: mov rax, qword ptr [rbp - 0x38]
    rax = v6620;

    // 0x141765729: add rax, r10
    rax = t439;

    // 0x141765730: add r12, rax
    r12 = t440;

    // 0x141765733: add r12, qword ptr [rbp - 0x48]
    r12 = t441;

    // 0x141765737: add r12, r9
    r12 = t442;

    // 0x14176573a: imul rsi, rdi
    rsi = t443;

    // 0x14176573e: mov r9, rdi
    r9 = v8722;

    // 0x14176574f: add r12, rcx
    r12 = t444;

    // 0x141765752: add r12, rsi
    r12 = t445;

    // 0x141765759: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7742;

    // 0x14176575d: or rdx, qword ptr [rbp - 0x88]
    rdx = t446;

    // 0x141765764: mov rax, qword ptr [rbp - 0x28]
    rax = v8067;

    // 0x141765768: mov r11d, eax
    r11 = t447;

    // 0x14176576b: not r11b
    r11 = t448;

    // 0x14176576e: mov rax, qword ptr [rbp - 0xb0]
    rax = v6633;

    // 0x141765775: sub rax, qword ptr [rbp - 0x30]
    rax = t449;

    // 0x141765779: mov sil, byte ptr [rbp - 1]
    rsi = t450;

    // 0x14176577d: or r11b, sil
    r11 = t451;

    // 0x141765780: or rdx, qword ptr [rbp - 0x90]
    rdx = t452;

    // 0x141765787: setne dil
    rdi = t453;

    // 0x14176578b: mov r14, qword ptr [rbp - 0x50]
    r14 = v8258;

    // 0x14176578f: or r14, qword ptr [rbp - 0x68]
    r14 = t454;

    // 0x141765798: sub rdx, r10
    rdx = t455;

    // 0x1417657a5: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7574;

    // 0x1417657ac: imul r12, r15
    r12 = t456;

    // 0x1417657ba: imul r15, r8
    r15 = t457;

    // 0x1417657be: or dil, sil
    rdi = t458;

    // 0x1417657c1: and dil, r11b
    rdi = t459;

    // 0x1417657c4: mov r11, qword ptr [rbp - 0x18]
    r11 = v8575;

    // 0x1417657c8: imul rdx, r11
    rdx = t460;

    // 0x1417657cc: or r11, r9
    r11 = t461;

    // 0x1417657cf: lea r10, [r15 + rcx]
    r10 = t462;

    // 0x1417657d3: add r10, 0x8af5e
    r10 = t463;

    // 0x1417657da: mov r9, qword ptr [rbp - 0x80]
    r9 = v7809;

    // 0x1417657de: imul r10, r9
    r10 = t464;

    // 0x1417657e2: sub r15, r10
    r15 = t465;

    // 0x1417657ef: add r13, r15
    r13 = t466;

    // 0x1417657f2: imul r13, r14
    r13 = t467;

    // 0x1417657f6: or r14, r11
    r14 = t468;

    // 0x1417657f9: movzx esi, dil
    rsi = t469;

    // 0x1417657fd: or r14, rsi
    r14 = t470;

    // 0x141765800: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6515;

    // 0x141765807: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8914;

    // 0x14176580e: mov rsi, rax
    rsi = v8951;

    // 0x141765811: imul rsi, r14
    rsi = t471;

    // 0x141765815: mov r8, qword ptr [rbp - 0x30]
    r8 = v7483;

    // 0x141765819: add rsi, r8
    rsi = t472;

    // 0x141765820: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6807;

    // 0x141765827: mov esi, edi
    rsi = t473;

    // 0x141765829: sub r8, rsi
    r8 = t474;

    // 0x14176582c: imul r8, r14
    r8 = t475;

    // 0x141765830: add r8, rsi
    r8 = t476;

    // 0x14176583a: mov r8, qword ptr [rbp - 0x58]
    r8 = v6805;

    // 0x14176583e: sub r8, rsi
    r8 = t477;

    // 0x141765841: imul r8, r14
    r8 = t478;

    // 0x141765845: add r8, rsi
    r8 = t479;

    // 0x141765859: mov rax, qword ptr [rbp - 0x28]
    rax = v8067;

    // 0x14176585d: xor rsi, rax
    rsi = t480;

    // 0x141765860: sub rdi, rsi
    rdi = t481;

    // 0x141765863: mov r8, rdi
    r8 = v9215;

    // 0x141765870: add rdi, r8
    rdi = t482;

    // 0x141765873: imul rdi, r14
    rdi = t483;

    // 0x141765881: add r8, rsi
    r8 = t484;

    // 0x141765884: add r8, rdi
    r8 = t485;

    // 0x141765898: xor rsi, rax
    rsi = t486;

    // 0x14176589b: mov r8, qword ptr [rbp - 0x38]
    r8 = v6620;

    // 0x14176589f: sub r8, rsi
    r8 = t487;

    // 0x1417658ac: add rdi, r8
    rdi = t488;

    // 0x1417658af: add rdi, qword ptr [rbp - 0x98]
    rdi = t489;

    // 0x1417658b6: imul rdi, r9
    rdi = t490;

    // 0x1417658c4: xor r8, rax
    r8 = t491;

    // 0x1417658c7: sub r8, rsi
    r8 = t492;

    // 0x1417658ca: sub r8, rdi
    r8 = t493;

    // 0x1417658d7: add r9, r8
    r9 = t494;

    // 0x1417658da: add rdi, rsi
    rdi = t495;

    // 0x1417658e7: add rsi, rdi
    rsi = t496;

    // 0x1417658ea: imul r9, r11
    r9 = t497;

    // 0x1417658ee: add rsi, r9
    rsi = t498;

    // 0x1417658f8: sub rbx, rdx
    rbx = t499;

    // 0x141765905: add rsi, rbx
    rsi = t500;

    // 0x141765908: imul rsi, qword ptr [rbp - 0x40]
    rsi = t501;

    // 0x14176590d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6648;

    // 0x141765914: mov rax, qword ptr [rbp - 0x20]
    rax = v8844;

    // 0x141765918: add rax, rdi
    rax = t502;

    // 0x14176591b: add rax, rdx
    rax = t503;

    // 0x14176591e: mov rdx, rax
    rdx = v9419;

    // 0x14176592b: add rax, rdx
    rax = t504;

    // 0x14176592e: add rax, rsi
    rax = t505;

    // 0x141765938: sub r15, r13
    r15 = t506;

    // 0x141765945: add rax, r15
    rax = t507;

    // 0x141765948: imul rax, r11
    rax = t508;

    // 0x14176594c: add r12, rdi
    r12 = t509;

    // 0x14176594f: add r12, r10
    r12 = t510;

    // 0x141765952: add r12, r13
    r12 = t511;

    // 0x141765955: add r12, rax
    r12 = t512;

    // 0x141765962: add rax, r12
    rax = t513;

    // 0x141765965: add rax, qword ptr [rbp - 0x10]
    rax = t514;

    // 0x141765969: mov r12, rcx
    r12 = v9093;

    // 0x14176596c: add rsp, 0xc8
    rsp = t515;

    // 0x141765973: pop rbp
    rbp = v5693;
    rsp = t516;

    // 0x1403f3538: mov rsp, r12
    rsp = v9530;

    // 0x1403f353b: call 0x14038d18e
    rsp = t517;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9116;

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
    r9 = v9152;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9185;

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
    rdx = v9249;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t518;

    // 0x1403f3540: lea rsp, [rsp + 0x1c0]
    rsp = t519;

    // 0x1403f3548: ret
    rsp = t520;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t535;
    *(uint8_t*)0x7fff001fee96 = t536;
    *(uint8_t*)0x7fff001fee95 = t537;
    *(uint8_t*)0x7fff001fee94 = t538;
    *(uint8_t*)0x7fff001fee93 = t539;
    *(uint8_t*)0x7fff001fee92 = t540;
    *(uint8_t*)0x7fff001fee91 = t541;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t542;
    *(uint8_t*)0x7fff001feece = t543;
    *(uint8_t*)0x7fff001feecd = t544;
    *(uint8_t*)0x7fff001feecc = t545;
    *(uint8_t*)0x7fff001feecb = t546;
    *(uint8_t*)0x7fff001feeca = t547;
    *(uint8_t*)0x7fff001feec9 = t548;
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
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t556;
    *(uint8_t*)0x7fff001fef2e = t557;
    *(uint8_t*)0x7fff001fef2d = t558;
    *(uint8_t*)0x7fff001fef2c = t559;
    *(uint8_t*)0x7fff001fef2b = t560;
    *(uint8_t*)0x7fff001fef2a = t561;
    *(uint8_t*)0x7fff001fef29 = t562;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t563;
    *(uint8_t*)0x7fff001fef3e = t564;
    *(uint8_t*)0x7fff001fef3d = t565;
    *(uint8_t*)0x7fff001fef3c = t566;
    *(uint8_t*)0x7fff001fef3b = t567;
    *(uint8_t*)0x7fff001fef3a = t568;
    *(uint8_t*)0x7fff001fef39 = t569;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t570;
    *(uint8_t*)0x7fff001fef46 = t571;
    *(uint8_t*)0x7fff001fef45 = t572;
    *(uint8_t*)0x7fff001fef44 = t573;
    *(uint8_t*)0x7fff001fef43 = t574;
    *(uint8_t*)0x7fff001fef42 = t575;
    *(uint8_t*)0x7fff001fef41 = t576;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t584;
    *(uint8_t*)0x7fff001fef96 = t585;
    *(uint8_t*)0x7fff001fef95 = t586;
    *(uint8_t*)0x7fff001fef94 = t587;
    *(uint8_t*)0x7fff001fef93 = t588;
    *(uint8_t*)0x7fff001fef92 = t589;
    *(uint8_t*)0x7fff001fef91 = t590;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t591;
    *(uint8_t*)0x7fff001fef9e = t592;
    *(uint8_t*)0x7fff001fef9d = t593;
    *(uint8_t*)0x7fff001fef9c = t594;
    *(uint8_t*)0x7fff001fef9b = t595;
    *(uint8_t*)0x7fff001fef9a = t596;
    *(uint8_t*)0x7fff001fef99 = t597;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ace25: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14144b787: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14144b798: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141764fb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141764fc6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141764fcf: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t605;
    *(uint8_t*)0x7fff001fed86 = t606;
    *(uint8_t*)0x7fff001fed85 = t607;
    *(uint8_t*)0x7fff001fed84 = t608;
    *(uint8_t*)0x7fff001fed83 = t609;
    *(uint8_t*)0x7fff001fed82 = t610;
    *(uint8_t*)0x7fff001fed81 = t611;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141764fe6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x14176500c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6e632120ff340224;

    // 0x141765023: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x93756917402c446a;

    // 0x141765033: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x93756917402c4469;

    // 0x14176509b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t612;
    *(uint8_t*)0x7fff001fed7e = t613;
    *(uint8_t*)0x7fff001fed7d = t614;
    *(uint8_t*)0x7fff001fed7c = t615;
    *(uint8_t*)0x7fff001fed7b = t616;
    *(uint8_t*)0x7fff001fed7a = t617;
    *(uint8_t*)0x7fff001fed79 = t618;
    *(uint64_t*)0x7fff001fed78 = v2977;

    // 0x1417650ac: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed68 = v2965;

    // 0x1417650e4: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fed6f = t605;
    *(uint8_t*)0x7fff001fed6e = t606;
    *(uint8_t*)0x7fff001fed6d = t607;
    *(uint8_t*)0x7fff001fed6c = t608;
    *(uint8_t*)0x7fff001fed6b = t609;
    *(uint8_t*)0x7fff001fed6a = t610;
    *(uint8_t*)0x7fff001fed69 = t611;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14176510f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x141765130: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3142;

    // 0x141765256: cmp r11, rcx
    *(bytes<0>*)<sym> = t619;

    // 0x141765261: and ecx, edi
    *(bytes<0>*)<sym> = t620;

    // 0x1417652d8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t621;
    *(uint8_t*)0x7fff001feda6 = t622;
    *(uint8_t*)0x7fff001feda5 = t623;
    *(uint8_t*)0x7fff001feda4 = t624;
    *(uint8_t*)0x7fff001feda3 = t625;
    *(uint8_t*)0x7fff001feda2 = t626;
    *(uint8_t*)0x7fff001feda1 = t627;
    *(uint64_t*)0x7fff001feda0 = v3629;

    // 0x14176531e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v3711;

    // 0x141765330: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3740;

    // 0x141765341: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14176534e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t635;
    *(uint8_t*)0x7fff001fedc6 = t636;
    *(uint8_t*)0x7fff001fedc5 = t637;
    *(uint8_t*)0x7fff001fedc4 = t638;
    *(uint8_t*)0x7fff001fedc3 = t639;
    *(uint8_t*)0x7fff001fedc2 = t640;
    *(uint8_t*)0x7fff001fedc1 = t641;
    *(uint64_t*)0x7fff001fedc0 = v3556;

    // 0x141765360: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t642;
    *(uint8_t*)0x7fff001fedd6 = t643;
    *(uint8_t*)0x7fff001fedd5 = t644;
    *(uint8_t*)0x7fff001fedd4 = t645;
    *(uint8_t*)0x7fff001fedd3 = t646;
    *(uint8_t*)0x7fff001fedd2 = t647;
    *(uint8_t*)0x7fff001fedd1 = t648;
    *(uint64_t*)0x7fff001fedd0 = v3795;

    // 0x14176537a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t649;
    *(uint8_t*)0x7fff001fee06 = t650;
    *(uint8_t*)0x7fff001fee05 = t651;
    *(uint8_t*)0x7fff001fee04 = t652;
    *(uint8_t*)0x7fff001fee03 = t653;
    *(uint8_t*)0x7fff001fee02 = t654;
    *(uint8_t*)0x7fff001fee01 = t655;
    *(uint64_t*)0x7fff001fee00 = v3653;

    // 0x1417653b1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t656;
    *(uint8_t*)0x7fff001fedbe = t657;
    *(uint8_t*)0x7fff001fedbd = t658;
    *(uint8_t*)0x7fff001fedbc = t659;
    *(uint8_t*)0x7fff001fedbb = t660;
    *(uint8_t*)0x7fff001fedba = t661;
    *(uint8_t*)0x7fff001fedb9 = t662;
    *(uint64_t*)0x7fff001fedb8 = v3908;

    // 0x1417653e0: movzx eax, al
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x1417653e3: and r8d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x1417653e6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t666;
    *(uint8_t*)0x7fff001fedb6 = t667;
    *(uint8_t*)0x7fff001fedb5 = t668;
    *(uint8_t*)0x7fff001fedb4 = t669;
    *(uint8_t*)0x7fff001fedb3 = t670;
    *(uint8_t*)0x7fff001fedb2 = t671;
    *(uint8_t*)0x7fff001fedb1 = t672;
    *(uint64_t*)0x7fff001fedb0 = v3975;

    // 0x1417653f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t673;
    *(uint8_t*)0x7fff001fed9e = t674;
    *(uint8_t*)0x7fff001fed9d = t675;
    *(uint8_t*)0x7fff001fed9c = t676;
    *(uint8_t*)0x7fff001fed9b = t677;
    *(uint8_t*)0x7fff001fed9a = t678;
    *(uint8_t*)0x7fff001fed99 = t679;
    *(uint64_t*)0x7fff001fed98 = v4004;

    // 0x1417654da: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4264;

    // 0x141765527: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf72169ab4089ff79;

    // 0x14176555c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4418;

    // 0x14176558b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xad540e8a849c880;

    // 0x14176558e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4233;

    // 0x141765599: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t680;
    *(uint8_t*)0x7fff001fedee = t681;
    *(uint8_t*)0x7fff001feded = t682;
    *(uint8_t*)0x7fff001fedec = t683;
    *(uint8_t*)0x7fff001fedeb = t684;
    *(uint8_t*)0x7fff001fedea = t685;
    *(uint8_t*)0x7fff001fede9 = t686;
    *(uint64_t*)0x7fff001fede8 = v4507;

    // 0x141765659: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4732;

    // 0x141765677: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2975;

    // 0x1417656a5: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0xc1;
    *(uint8_t*)0x7fff001fed6d = 0xe9;
    *(uint8_t*)0x7fff001fed6c = 0x54;
    *(uint8_t*)0x7fff001fed6b = 0x75;
    *(uint8_t*)0x7fff001fed6a = 0x3;
    *(uint8_t*)0x7fff001fed69 = 0x70;
    *(uint64_t*)0x7fff001fed68 = v4815;

    // 0x1417656bf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x294c9e37ecea8ade;

    // 0x14176572c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t687;
    *(uint8_t*)0x7fff001fee16 = t688;
    *(uint8_t*)0x7fff001fee15 = t689;
    *(uint8_t*)0x7fff001fee14 = t690;
    *(uint8_t*)0x7fff001fee13 = t691;
    *(uint8_t*)0x7fff001fee12 = t692;
    *(uint8_t*)0x7fff001fee11 = t693;
    *(uint64_t*)0x7fff001fee10 = v4998;

    // 0x141765741: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4876;

    // 0x141765755: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v5068;

    // 0x1417657f9: movzx esi, dil
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x14176580b: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v5248;

    // 0x14176581c: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t710;
    *(uint8_t*)0x7fff001fee76 = t711;
    *(uint8_t*)0x7fff001fee75 = t712;
    *(uint8_t*)0x7fff001fee74 = t713;
    *(uint8_t*)0x7fff001fee73 = t714;
    *(uint8_t*)0x7fff001fee72 = t715;
    *(uint8_t*)0x7fff001fee71 = t716;
    *(uint64_t*)0x7fff001fee70 = v5269;

    // 0x141765827: mov esi, edi
    *(bytes<0>*)<sym> = t717;

    // 0x141765833: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v5305;

    // 0x141765848: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v5338;

    // 0x141765887: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v5402;

    // 0x1417658f1: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v5519;

    // 0x141765931: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t746;
    *(uint8_t*)0x7fff001fefe6 = t747;
    *(uint8_t*)0x7fff001fefe5 = t748;
    *(uint8_t*)0x7fff001fefe4 = t749;
    *(uint8_t*)0x7fff001fefe3 = t750;
    *(uint8_t*)0x7fff001fefe2 = t751;
    *(uint8_t*)0x7fff001fefe1 = t752;
    *(uint64_t*)0x7fff001fefe0 = v5592;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5697;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5528;
    *(uint8_t*)0x7fff001ff016 = v5529;
    *(uint8_t*)0x7fff001ff015 = v5530;
    *(uint8_t*)0x7fff001ff014 = v5531;
    *(uint8_t*)0x7fff001ff013 = v5532;
    *(uint8_t*)0x7fff001ff012 = v5533;
    *(uint8_t*)0x7fff001ff011 = v5534;
    *(uint8_t*)0x7fff001ff00f = v2655;
    *(uint8_t*)0x7fff001ff00e = v2656;
    *(uint8_t*)0x7fff001ff00d = v2657;
    *(uint8_t*)0x7fff001ff00c = v2658;
    *(uint8_t*)0x7fff001ff00b = v2659;
    *(uint8_t*)0x7fff001ff00a = v2660;
    *(uint8_t*)0x7fff001ff009 = v2661;
    *(uint128_t*)0x7fff001ff008 = v5723;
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
    *(bytes<0>*)<sym> = t754;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5411;
    *(uint8_t*)0x7fff001fefee = v5412;
    *(uint8_t*)0x7fff001fefed = v5413;
    *(uint8_t*)0x7fff001fefec = v5414;
    *(uint8_t*)0x7fff001fefeb = v5415;
    *(uint8_t*)0x7fff001fefea = v5416;
    *(uint8_t*)0x7fff001fefe9 = v5417;
    *(uint128_t*)0x7fff001fefe8 = v5784;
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
    *(bytes<0>*)<sym> = t755;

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
    *(uint128_t*)0x7fff001fefc8 = v5845;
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
    *(bytes<0>*)<sym> = t756;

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
    *(uint128_t*)0x7fff001fef98 = v5936;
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
    *(bytes<0>*)<sym> = t757;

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
    *(uint128_t*)0x7fff001fef78 = v5997;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t758;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5347;
    *(uint8_t*)0x7fff001fef6e = v5348;
    *(uint8_t*)0x7fff001fef6d = v5349;
    *(uint8_t*)0x7fff001fef6c = v5350;
    *(uint8_t*)0x7fff001fef6b = v5351;
    *(uint8_t*)0x7fff001fef6a = v5352;
    *(uint8_t*)0x7fff001fef69 = v5353;
    *(uint128_t*)0x7fff001fef68 = v6028;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5314;
    *(uint8_t*)0x7fff001fef66 = v5315;
    *(uint8_t*)0x7fff001fef65 = v5316;
    *(uint8_t*)0x7fff001fef64 = v5317;
    *(uint8_t*)0x7fff001fef63 = v5318;
    *(uint8_t*)0x7fff001fef62 = v5319;
    *(uint8_t*)0x7fff001fef61 = v5320;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6059;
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
    *(bytes<0>*)<sym> = t760;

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
    *(uint128_t*)0x7fff001feef8 = v6240;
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
    *(bytes<0>*)<sym> = t761;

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
    *(uint128_t*)0x7fff001feec8 = v6331;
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
    *(bytes<0>*)<sym> = t762;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5278;
    *(uint8_t*)0x7fff001feeae = v5279;
    *(uint8_t*)0x7fff001feead = v5280;
    *(uint8_t*)0x7fff001feeac = v5281;
    *(uint8_t*)0x7fff001feeab = v5282;
    *(uint8_t*)0x7fff001feeaa = v5283;
    *(uint8_t*)0x7fff001feea9 = v5284;
    *(uint128_t*)0x7fff001feea8 = v6392;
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
    *(bytes<0>*)<sym> = t763;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee80 = v2082;
    *(uint8_t*)0x7fff001fee7f = v5251;
    *(uint8_t*)0x7fff001fee7e = v5252;
    *(uint8_t*)0x7fff001fee7d = v5253;
    *(uint8_t*)0x7fff001fee7c = v5254;
    *(uint8_t*)0x7fff001fee7b = v5255;
    *(uint8_t*)0x7fff001fee7a = v5256;
    *(uint8_t*)0x7fff001fee79 = v5257;
    *(uint128_t*)0x7fff001fee78 = v6483;

    // 0x140174a34: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t764;
    *(uint8_t*)0x7fff001fee7e = t765;
    *(uint8_t*)0x7fff001fee7d = t766;
    *(uint8_t*)0x7fff001fee7c = t767;
    *(uint8_t*)0x7fff001fee7b = t768;
    *(uint8_t*)0x7fff001fee7a = t769;
    *(uint8_t*)0x7fff001fee79 = t770;
    *(uint64_t*)0x7fff001fee78 = v6538;

    // 0x140174a45: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t771;
    *(uint8_t*)0x7fff001ff016 = t772;
    *(uint8_t*)0x7fff001ff015 = t773;
    *(uint8_t*)0x7fff001ff014 = t774;
    *(uint8_t*)0x7fff001ff013 = t775;
    *(uint8_t*)0x7fff001ff012 = t776;
    *(uint8_t*)0x7fff001ff011 = t777;
    *(uint64_t*)0x7fff001ff010 = v6559;

    // 0x141764fb7: push rbp
    *(uint8_t*)0x7fff001fee67 = t778;
    *(uint8_t*)0x7fff001fee66 = t779;
    *(uint8_t*)0x7fff001fee65 = t780;
    *(uint8_t*)0x7fff001fee64 = t781;
    *(uint8_t*)0x7fff001fee63 = t782;
    *(uint8_t*)0x7fff001fee62 = t783;
    *(uint8_t*)0x7fff001fee61 = t784;
    *(uint64_t*)0x7fff001fee60 = v5693;

    // 0x141764fc6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee2f = t785;
    *(uint8_t*)0x7fff001fee2e = t786;
    *(uint8_t*)0x7fff001fee2d = t787;
    *(uint8_t*)0x7fff001fee2c = t788;
    *(uint8_t*)0x7fff001fee2b = t789;
    *(uint8_t*)0x7fff001fee2a = t790;
    *(uint8_t*)0x7fff001fee29 = t791;
    *(uint64_t*)0x7fff001fee28 = v6620;

    // 0x141764fcf: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fedb7 = t792;
    *(uint8_t*)0x7fff001fedb6 = t793;
    *(uint8_t*)0x7fff001fedb5 = t794;
    *(uint8_t*)0x7fff001fedb4 = t795;
    *(uint8_t*)0x7fff001fedb3 = t796;
    *(uint8_t*)0x7fff001fedb2 = t797;
    *(uint8_t*)0x7fff001fedb1 = t798;
    *(uint64_t*)0x7fff001fedb0 = v6633;

    // 0x141764fe6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v6648;

    // 0x14176500c: cmp r14, rax
    *(bytes<0>*)<sym> = t799;

    // 0x141765023: cmp r14, rdx
    *(bytes<0>*)<sym> = t800;

    // 0x141765033: cmp r14, rdx
    *(bytes<0>*)<sym> = t801;

    // 0x141765039: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee5f = t802;
    *(uint8_t*)0x7fff001fee5f = t802;

    // 0x14176503f: movzx edx, dl
    *(bytes<0>*)<sym> = t803;
    *(bytes<0>*)<sym> = t804;

    // 0x14176509b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fedaf = t805;
    *(uint8_t*)0x7fff001fedae = t806;
    *(uint8_t*)0x7fff001fedad = t807;
    *(uint8_t*)0x7fff001fedac = t808;
    *(uint8_t*)0x7fff001fedab = t809;
    *(uint8_t*)0x7fff001fedaa = t810;
    *(uint8_t*)0x7fff001feda9 = t811;
    *(uint64_t*)0x7fff001feda8 = v6807;

    // 0x1417650ac: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed9f = t812;
    *(uint8_t*)0x7fff001fed9e = t813;
    *(uint8_t*)0x7fff001fed9d = t814;
    *(uint8_t*)0x7fff001fed9c = t815;
    *(uint8_t*)0x7fff001fed9b = t816;
    *(uint8_t*)0x7fff001fed9a = t817;
    *(uint8_t*)0x7fff001fed99 = t818;
    *(uint64_t*)0x7fff001fed98 = v6795;

    // 0x1417650e4: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fed9f = t792;
    *(uint8_t*)0x7fff001fed9e = t793;
    *(uint8_t*)0x7fff001fed9d = t794;
    *(uint8_t*)0x7fff001fed9c = t795;
    *(uint8_t*)0x7fff001fed9b = t796;
    *(uint8_t*)0x7fff001fed9a = t797;
    *(uint8_t*)0x7fff001fed99 = t798;
    *(uint64_t*)0x7fff001fed98 = v6633;

    // 0x14176510f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee57 = t819;
    *(uint8_t*)0x7fff001fee56 = t820;
    *(uint8_t*)0x7fff001fee55 = t821;
    *(uint8_t*)0x7fff001fee54 = t822;
    *(uint8_t*)0x7fff001fee53 = t823;
    *(uint8_t*)0x7fff001fee52 = t824;
    *(uint8_t*)0x7fff001fee51 = t825;
    *(uint64_t*)0x7fff001fee50 = v6934;

    // 0x141765130: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee47 = t826;
    *(uint8_t*)0x7fff001fee46 = t827;
    *(uint8_t*)0x7fff001fee45 = t828;
    *(uint8_t*)0x7fff001fee44 = t829;
    *(uint8_t*)0x7fff001fee43 = t830;
    *(uint8_t*)0x7fff001fee42 = t831;
    *(uint8_t*)0x7fff001fee41 = t832;
    *(uint64_t*)0x7fff001fee40 = v6972;

    // 0x141765256: cmp r11, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x141765261: and ecx, edi
    *(bytes<0>*)<sym> = t834;

    // 0x1417652d8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = t835;
    *(uint8_t*)0x7fff001fedd6 = t836;
    *(uint8_t*)0x7fff001fedd5 = t837;
    *(uint8_t*)0x7fff001fedd4 = t838;
    *(uint8_t*)0x7fff001fedd3 = t839;
    *(uint8_t*)0x7fff001fedd2 = t840;
    *(uint8_t*)0x7fff001fedd1 = t841;
    *(uint64_t*)0x7fff001fedd0 = v7459;

    // 0x14176531e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001feddf = t842;
    *(uint8_t*)0x7fff001fedde = t843;
    *(uint8_t*)0x7fff001feddd = t844;
    *(uint8_t*)0x7fff001feddc = t845;
    *(uint8_t*)0x7fff001feddb = t846;
    *(uint8_t*)0x7fff001fedda = t847;
    *(uint8_t*)0x7fff001fedd9 = t848;
    *(uint64_t*)0x7fff001fedd8 = v7541;

    // 0x141765328: mov ecx, r13d
    *(bytes<0>*)<sym> = t849;

    // 0x14176532b: and ecx, eax
    *(bytes<0>*)<sym> = t850;

    // 0x14176532d: movzx esi, cl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x141765330: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fedc7 = t853;
    *(uint8_t*)0x7fff001fedc6 = t854;
    *(uint8_t*)0x7fff001fedc5 = t855;
    *(uint8_t*)0x7fff001fedc4 = t856;
    *(uint8_t*)0x7fff001fedc3 = t857;
    *(uint8_t*)0x7fff001fedc2 = t858;
    *(uint8_t*)0x7fff001fedc1 = t859;
    *(uint64_t*)0x7fff001fedc0 = v7574;

    // 0x141765341: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fedbf = t860;
    *(uint8_t*)0x7fff001fedbe = t861;
    *(uint8_t*)0x7fff001fedbd = t862;
    *(uint8_t*)0x7fff001fedbc = t863;
    *(uint8_t*)0x7fff001fedbb = t864;
    *(uint8_t*)0x7fff001fedba = t865;
    *(uint8_t*)0x7fff001fedb9 = t866;
    *(uint64_t*)0x7fff001fedb8 = v6515;

    // 0x14176534e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedf7 = t867;
    *(uint8_t*)0x7fff001fedf6 = t868;
    *(uint8_t*)0x7fff001fedf5 = t869;
    *(uint8_t*)0x7fff001fedf4 = t870;
    *(uint8_t*)0x7fff001fedf3 = t871;
    *(uint8_t*)0x7fff001fedf2 = t872;
    *(uint8_t*)0x7fff001fedf1 = t873;
    *(uint64_t*)0x7fff001fedf0 = v7386;

    // 0x141765360: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t874;
    *(uint8_t*)0x7fff001fee06 = t875;
    *(uint8_t*)0x7fff001fee05 = t876;
    *(uint8_t*)0x7fff001fee04 = t877;
    *(uint8_t*)0x7fff001fee03 = t878;
    *(uint8_t*)0x7fff001fee02 = t879;
    *(uint8_t*)0x7fff001fee01 = t880;
    *(uint64_t*)0x7fff001fee00 = v7629;

    // 0x14176537a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee37 = t881;
    *(uint8_t*)0x7fff001fee36 = t882;
    *(uint8_t*)0x7fff001fee35 = t883;
    *(uint8_t*)0x7fff001fee34 = t884;
    *(uint8_t*)0x7fff001fee33 = t885;
    *(uint8_t*)0x7fff001fee32 = t886;
    *(uint8_t*)0x7fff001fee31 = t887;
    *(uint64_t*)0x7fff001fee30 = v7483;

    // 0x1417653b1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedef = t888;
    *(uint8_t*)0x7fff001fedee = t889;
    *(uint8_t*)0x7fff001feded = t890;
    *(uint8_t*)0x7fff001fedec = t891;
    *(uint8_t*)0x7fff001fedeb = t892;
    *(uint8_t*)0x7fff001fedea = t893;
    *(uint8_t*)0x7fff001fede9 = t894;
    *(uint64_t*)0x7fff001fede8 = v7742;

    // 0x1417653e0: movzx eax, al
    *(bytes<0>*)<sym> = t895;
    *(bytes<0>*)<sym> = t896;

    // 0x1417653e3: and r8d, eax
    *(bytes<0>*)<sym> = t897;

    // 0x1417653e6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fede7 = t898;
    *(uint8_t*)0x7fff001fede6 = t899;
    *(uint8_t*)0x7fff001fede5 = t900;
    *(uint8_t*)0x7fff001fede4 = t901;
    *(uint8_t*)0x7fff001fede3 = t902;
    *(uint8_t*)0x7fff001fede2 = t903;
    *(uint8_t*)0x7fff001fede1 = t904;
    *(uint64_t*)0x7fff001fede0 = v7809;

    // 0x1417653f4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fedcf = t905;
    *(uint8_t*)0x7fff001fedce = t906;
    *(uint8_t*)0x7fff001fedcd = t907;
    *(uint8_t*)0x7fff001fedcc = t908;
    *(uint8_t*)0x7fff001fedcb = t909;
    *(uint8_t*)0x7fff001fedca = t910;
    *(uint8_t*)0x7fff001fedc9 = t911;
    *(uint64_t*)0x7fff001fedc8 = v7838;

    // 0x1417654bd: mov ebx, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x1417654d7: movzx edi, bl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x1417654da: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedff = t915;
    *(uint8_t*)0x7fff001fedfe = t916;
    *(uint8_t*)0x7fff001fedfd = t917;
    *(uint8_t*)0x7fff001fedfc = t918;
    *(uint8_t*)0x7fff001fedfb = t919;
    *(uint8_t*)0x7fff001fedfa = t920;
    *(uint8_t*)0x7fff001fedf9 = t921;
    *(uint64_t*)0x7fff001fedf8 = v8101;

    // 0x141765527: cmp r13, rcx
    *(bytes<0>*)<sym> = t922;

    // 0x141765555: movzx ecx, dil
    *(bytes<0>*)<sym> = t923;
    *(bytes<0>*)<sym> = t924;

    // 0x141765559: and r9d, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x14176555c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fee17 = t926;
    *(uint8_t*)0x7fff001fee16 = t927;
    *(uint8_t*)0x7fff001fee15 = t928;
    *(uint8_t*)0x7fff001fee14 = t929;
    *(uint8_t*)0x7fff001fee13 = t930;
    *(uint8_t*)0x7fff001fee12 = t931;
    *(uint8_t*)0x7fff001fee11 = t932;
    *(uint64_t*)0x7fff001fee10 = v8258;

    // 0x14176558b: cmp r8, rax
    *(bytes<0>*)<sym> = t933;

    // 0x14176558e: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee3f = t934;
    *(uint8_t*)0x7fff001fee3e = t935;
    *(uint8_t*)0x7fff001fee3d = t936;
    *(uint8_t*)0x7fff001fee3c = t937;
    *(uint8_t*)0x7fff001fee3b = t938;
    *(uint8_t*)0x7fff001fee3a = t939;
    *(uint8_t*)0x7fff001fee39 = t940;
    *(uint64_t*)0x7fff001fee38 = v8067;

    // 0x141765599: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee1f = t941;
    *(uint8_t*)0x7fff001fee1e = t942;
    *(uint8_t*)0x7fff001fee1d = t943;
    *(uint8_t*)0x7fff001fee1c = t944;
    *(uint8_t*)0x7fff001fee1b = t945;
    *(uint8_t*)0x7fff001fee1a = t946;
    *(uint8_t*)0x7fff001fee19 = t947;
    *(uint64_t*)0x7fff001fee18 = v8347;

    // 0x141765651: mov edx, r8d
    *(bytes<0>*)<sym> = t912;

    // 0x141765656: movzx edx, dl
    *(bytes<0>*)<sym> = t948;
    *(bytes<0>*)<sym> = t949;

    // 0x141765659: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t950;
    *(uint8_t*)0x7fff001fee4e = t951;
    *(uint8_t*)0x7fff001fee4d = t952;
    *(uint8_t*)0x7fff001fee4c = t953;
    *(uint8_t*)0x7fff001fee4b = t954;
    *(uint8_t*)0x7fff001fee4a = t955;
    *(uint8_t*)0x7fff001fee49 = t956;
    *(uint64_t*)0x7fff001fee48 = v8575;

    // 0x141765677: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fee0f = t957;
    *(uint8_t*)0x7fff001fee0e = t958;
    *(uint8_t*)0x7fff001fee0d = t959;
    *(uint8_t*)0x7fff001fee0c = t960;
    *(uint8_t*)0x7fff001fee0b = t961;
    *(uint8_t*)0x7fff001fee0a = t962;
    *(uint8_t*)0x7fff001fee09 = t963;
    *(uint64_t*)0x7fff001fee08 = v6805;

    // 0x1417656a5: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fed9f = t964;
    *(uint8_t*)0x7fff001fed9e = t965;
    *(uint8_t*)0x7fff001fed9d = t966;
    *(uint8_t*)0x7fff001fed9c = t967;
    *(uint8_t*)0x7fff001fed9b = t968;
    *(uint8_t*)0x7fff001fed9a = t969;
    *(uint8_t*)0x7fff001fed99 = t970;
    *(uint64_t*)0x7fff001fed98 = v8658;

    // 0x1417656bf: cmp r13, rcx
    *(bytes<0>*)<sym> = t971;

    // 0x1417656ca: movzx eax, al
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x1417656cd: and ecx, eax
    *(bytes<0>*)<sym> = t974;

    // 0x14176572c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee47 = t975;
    *(uint8_t*)0x7fff001fee46 = t976;
    *(uint8_t*)0x7fff001fee45 = t977;
    *(uint8_t*)0x7fff001fee44 = t978;
    *(uint8_t*)0x7fff001fee43 = t979;
    *(uint8_t*)0x7fff001fee42 = t980;
    *(uint8_t*)0x7fff001fee41 = t981;
    *(uint64_t*)0x7fff001fee40 = v8844;

    // 0x141765741: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fee27 = t982;
    *(uint8_t*)0x7fff001fee26 = t983;
    *(uint8_t*)0x7fff001fee25 = t984;
    *(uint8_t*)0x7fff001fee24 = t985;
    *(uint8_t*)0x7fff001fee23 = t986;
    *(uint8_t*)0x7fff001fee22 = t987;
    *(uint8_t*)0x7fff001fee21 = t988;
    *(uint64_t*)0x7fff001fee20 = v8722;

    // 0x141765755: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee57 = t989;
    *(uint8_t*)0x7fff001fee56 = t990;
    *(uint8_t*)0x7fff001fee55 = t991;
    *(uint8_t*)0x7fff001fee54 = t992;
    *(uint8_t*)0x7fff001fee53 = t993;
    *(uint8_t*)0x7fff001fee52 = t994;
    *(uint8_t*)0x7fff001fee51 = t995;
    *(uint64_t*)0x7fff001fee50 = v8914;

    // 0x141765768: mov r11d, eax
    *(bytes<0>*)<sym> = t996;

    // 0x1417657f9: movzx esi, dil
    *(bytes<0>*)<sym> = t997;
    *(bytes<0>*)<sym> = t998;

    // 0x14176580b: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee7f = t999;
    *(uint8_t*)0x7fff001fee7e = t1000;
    *(uint8_t*)0x7fff001fee7d = t1001;
    *(uint8_t*)0x7fff001fee7c = t1002;
    *(uint8_t*)0x7fff001fee7b = t1003;
    *(uint8_t*)0x7fff001fee7a = t1004;
    *(uint8_t*)0x7fff001fee79 = t1005;
    *(uint64_t*)0x7fff001fee78 = v9095;

    // 0x14176581c: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001feeaf = t1006;
    *(uint8_t*)0x7fff001feeae = t1007;
    *(uint8_t*)0x7fff001feead = t1008;
    *(uint8_t*)0x7fff001feeac = t1009;
    *(uint8_t*)0x7fff001feeab = t1010;
    *(uint8_t*)0x7fff001feeaa = t1011;
    *(uint8_t*)0x7fff001feea9 = t1012;
    *(uint64_t*)0x7fff001feea8 = v9116;

    // 0x141765827: mov esi, edi
    *(bytes<0>*)<sym> = t1013;

    // 0x141765833: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef67 = t1014;
    *(uint8_t*)0x7fff001fef66 = t1015;
    *(uint8_t*)0x7fff001fef65 = t1016;
    *(uint8_t*)0x7fff001fef64 = t1017;
    *(uint8_t*)0x7fff001fef63 = t1018;
    *(uint8_t*)0x7fff001fef62 = t1019;
    *(uint8_t*)0x7fff001fef61 = t1020;
    *(uint64_t*)0x7fff001fef60 = v9152;

    // 0x141765848: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef6f = t1021;
    *(uint8_t*)0x7fff001fef6e = t1022;
    *(uint8_t*)0x7fff001fef6d = t1023;
    *(uint8_t*)0x7fff001fef6c = t1024;
    *(uint8_t*)0x7fff001fef6b = t1025;
    *(uint8_t*)0x7fff001fef6a = t1026;
    *(uint8_t*)0x7fff001fef69 = t1027;
    *(uint64_t*)0x7fff001fef68 = v9185;

    // 0x141765887: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefef = t1028;
    *(uint8_t*)0x7fff001fefee = t1029;
    *(uint8_t*)0x7fff001fefed = t1030;
    *(uint8_t*)0x7fff001fefec = t1031;
    *(uint8_t*)0x7fff001fefeb = t1032;
    *(uint8_t*)0x7fff001fefea = t1033;
    *(uint8_t*)0x7fff001fefe9 = t1034;
    *(uint64_t*)0x7fff001fefe8 = v9249;

    // 0x1417658f1: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001ff017 = t1035;
    *(uint8_t*)0x7fff001ff016 = t1036;
    *(uint8_t*)0x7fff001ff015 = t1037;
    *(uint8_t*)0x7fff001ff014 = t1038;
    *(uint8_t*)0x7fff001ff013 = t1039;
    *(uint8_t*)0x7fff001ff012 = t1040;
    *(uint8_t*)0x7fff001ff011 = t1041;
    *(uint64_t*)0x7fff001ff010 = v9366;

    // 0x141765931: mov qword ptr [rcx + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t1042;
    *(uint8_t*)0x7fff001ff01e = t1043;
    *(uint8_t*)0x7fff001ff01d = t1044;
    *(uint8_t*)0x7fff001ff01c = t1045;
    *(uint8_t*)0x7fff001ff01b = t1046;
    *(uint8_t*)0x7fff001ff01a = t1047;
    *(uint8_t*)0x7fff001ff019 = t1048;
    *(uint64_t*)0x7fff001ff018 = v9439;

    // 0x1403f353b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x3f;
    *(uint8_t*)0x7fff001fee71 = 0x35;
    *(uint64_t*)0x7fff001fee70 = 0x1403f3540;
```

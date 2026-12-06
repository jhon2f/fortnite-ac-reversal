# Devirtualized pseudocode — chain driver_14046a7a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046a7a2` |
| seed | `0xdfbbf4bd1d621c79` |
| insns_emulated | `1411` |
| expected_insns | `1350` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14048a546` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 1695 |
| stmts after lifting | 2922 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 922 |
| CSE duplicate RHS avoided | 14 |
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
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3263 ^ v3259)
    t2 = (v3265 * v3259)
    t3 = (v3276 >> 0x3c)
    t4 = (v3285 >> 0x20)
    t5 = (v3287 >> (zext<64>(extract<7:0>(v3278)) & 0x3f))
    t6 = (v3294 ^ v3272)
    t7 = (v3310 ^ v3308)
    t8 = (v3312 * v3308)
    t9 = (v3323 >> 0x3c)
   t10 = (v3332 >> 0x20)
   t11 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t12 = (v3301 * v3259)
   t13 = (v3341 ^ v3319)
   t14 = (v3352 * v3308)
   t15 = (v3359 ^ v3348)
   t16 = (v3372 ^ v3370)
   t17 = (v3374 * v3370)
   t18 = (v3385 >> 0x3c)
   t19 = (v3394 >> 0x20)
   t20 = (v3396 >> (zext<64>(extract<7:0>(v3387)) & 0x3f))
   t21 = (v3410 + v3363)
   t22 = (v3403 ^ v3381)
   t23 = (v3420 * v3370)
   t24 = (v3427 ^ v3348)
   t25 = (v3438 ^ v3431)
   t26 = (v3449 ^ v3447)
   t27 = (v3462 * v3447)
   t28 = (v3473 >> 0x3c)
   t29 = (v3482 >> 0x20)
   t30 = (v3484 >> (zext<64>(extract<7:0>(v3475)) & 0x3f))
   t31 = (v3491 ^ v3469)
   t32 = (v3498 * v3447)
   t33 = (v3505 ^ v3348)
   t34 = (v3516 ^ v3509)
   t35 = (v3518 | v3440)
   t36 = concat(0x0, ((v3537 == 1) ? 0x1 : 0x0))
   t37 = (v3261 ^ v3541)
   t38 = (v3543 * v3541)
   t39 = (v3554 >> 0x3c)
   t40 = (v3563 >> 0x20)
   t41 = (v3565 >> (zext<64>(extract<7:0>(v3556)) & 0x3f))
   t42 = (v3572 ^ v3550)
   t43 = (v3588 * v3541)
   t44 = (v3595 ^ v3348)
   t45 = concat(0x0, ((v3621 == 1) ? 0x1 : 0x0))
   t46 = (v3627 ^ v3625)
   t47 = (v3629 * v3625)
   t48 = (v3640 >> 0x3c)
   t49 = (v3649 >> 0x20)
   t50 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t51 = zext<?>(v3665)
   t52 = (v3658 ^ v3636)
   t53 = (v3684 * v3625)
   t54 = (v3697 ^ v3695)
   t55 = (v3699 * v3695)
   t56 = (v3710 >> 0x3c)
   t57 = (v3719 >> 0x20)
   t58 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t59 = (v3728 ^ v3706)
   t60 = (v3735 * v3695)
   t61 = (v3742 ^ v3691)
   t62 = (v3753 ^ v3746)
   t63 = (v3764 ^ v3762)
   t64 = (v3766 * v3762)
   t65 = (v3777 >> 0x3c)
   t66 = (v3786 >> 0x20)
   t67 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t68 = (v3795 ^ v3773)
   t69 = (v3802 * v3762)
   t70 = (v3809 ^ v3691)
   t71 = (v3820 ^ v3813)
   t72 = (v3412 * v3666)
   t73 = (v3842 - v3829)
   t74 = (v3822 | v3755)
   t75 = concat(extract<63:8>(v3755), ((v3874 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v3755), (((v3874 == 1) ? 0x1 : 0x0) & 0x1))
   t77 = (v3887 ^ v3885)
   t78 = (v3900 * v3885)
   t79 = (v3911 >> 0x3c)
   t80 = (v3920 >> 0x20)
   t81 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t82 = (v3929 ^ v3907)
   t83 = (v3936 * v3885)
   t84 = (v3943 ^ v3691)
   t85 = concat(0x0, ((v3969 == 1) ? 0x1 : 0x0))
   t86 = (v3977 ^ v3975)
   t87 = (v3979 * v3975)
   t88 = (v3990 >> 0x3c)
   t89 = (v4010 >> 0x20)
   t90 = (v4012 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t91 = zext<?>(v4027)
   t92 = zext<?>(v4030)
   t93 = (v4019 ^ v3986)
   t94 = (v4049 * v3975)
   t95 = (v4056 ^ v3691)
   t96 = (v3865 + v3829)
   t97 = (v4086 - v4078)
   t98 = (v4096 + v4088)
   t99 = (v4098 * v4031)
  t100 = concat(extract<63:8>(v3829), 0x1)
  t101 = (v4106 + v4078)
  t102 = (v4328 - v4122)
  t103 = (v4533 - v4122)
  t104 = (v4540 - v4355)
  t105 = (v4569 + v4561)
  t106 = concat(extract<63:8>(v4060), 0x1)
  t107 = (v4819 + v4122)
  t108 = (v4829 - v4821)
  t109 = (v5031 - v4122)
  t110 = (v5033 - v4355)
  t111 = (v5049 - v4852)
  t112 = (v5065 + v5057)
  t113 = (v4821 + v2792)
  t114 = (v5075 + v4852)
  t115 = (v5091 + v5083)
  t116 = (v5128 >> 0x26)
  t117 = zext<?>(v5139)
  t118 = zext<?>(v5142)
  t119 = (0xffffffffffffffff + v5126)
  t120 = (v5150 & v5152)
  t121 = concat(0x0, ((v5174 == 0) ? 0x1 : 0x0))
  t122 = zext<?>(v5178)
  t123 = (v5152 & v5126)
  t124 = zext<?>(v5202)
  t125 = zext<?>(v5211)
  t126 = (v5212 << 0x26)
  t127 = (v5220 | v5187)
  t128 = (v5234 + v4060)
  t129 = (v5236 * v5244)
  t130 = (v5250 - v5246)
  t131 = (v5024 - v5246)
  t132 = (v5266 - v5262)
  t133 = (v5282 + v5274)
  t134 = (v5307 | v3666)
  t135 = (v5321 - v5227)
  t136 = (v5331 | v5298)
  t137 = (v5338 | v5244)
  t138 = (v5323 * v5345)
  t139 = (v5352 + v5227)
  t140 = (v5126 >> 0xb)
  t141 = (v5439 - v5441)
  t142 = (v5443 * v5345)
  t143 = (v5451 + v5441)
  t144 = -(v5441)
  t145 = (v5467 * v5345)
  t146 = (v5475 + v5441)
  t147 = (v5487 - v5432)
  t148 = (v5489 * v5345)
  t149 = (v5497 + v5432)
  t150 = (v5542 - v5392)
  t151 = (v5552 + v5544)
  t152 = (v5554 * v5345)
  t153 = (v5568 + v5562)
  t154 = (v5650 + v5246)
  t155 = (v5658 + v5262)
  t156 = (v5676 + v5674)
  t157 = (v5705 | v3852)
  t158 = (v5723 * v5707)
  t159 = (v5731 * v5707)
  t160 = (v5743 + v5739)
  t161 = (v5739 - v5753)
  t162 = (v5765 + v5757)
  t163 = (v5725 + v5646)
  t164 = (v5779 + v5753)
  t165 = (v5787 + v5775)
  t166 = (v5803 + v5795)
  t167 = (v5805 + v5105)
  t168 = zext<?>(v5921)
  t169 = zext<?>(v5982)
  t170 = zext<?>(v6073)
  t171 = zext<?>(v6134)
  t172 = zext<?>(v6165)
  t173 = zext<?>(v6196)
  t174 = zext<?>(v6377)
  t175 = zext<?>(v6468)
  t176 = zext<?>(v6529)
  t177 = zext<?>(v6620)
  t178 = (v6673 + v6671)
  t179 = (v6694 + v6671)
  t180 = (v6675 + 0x140003dc3)
  t181 = (v6723 + v6715)
  t182 = (v6815 ^ v6813)
  t183 = concat(0x0, (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0))
  t184 = (v6853 - v6817)
  t185 = (v6863 + v6855)
  t186 = (v6865 * v6841)
  t187 = (v6817 + v6796)
  t188 = (v6877 + v6873)
  t189 = (v6893 ^ v6813)
  t190 = (v6902 + v6895)
  t191 = (v6940 ^ v6813)
  t192 = (v6949 - v6942)
  t193 = (v6959 + v6951)
  t194 = (v6961 * v6841)
  t195 = (v6942 + v6796)
  t196 = (v6973 + v6969)
  t197 = (v6989 ^ v6813)
  t198 = (v6998 - v6991)
  t199 = (v7008 + v7000)
  t200 = (v7010 * v6841)
  t201 = (v6991 + v6796)
  t202 = (v7022 + v7018)
  t203 = (v7038 ^ v6813)
  t204 = (v7047 - v7040)
  t205 = (v7057 + v7049)
  t206 = (v7059 * v6841)
  t207 = (v7040 + v6796)
  t208 = (v7071 + v7067)
  t209 = (v7098 ^ v6813)
  t210 = (v7107 + v7100)
  t211 = (v7128 ^ v6813)
  t212 = (v6845 - v7130)
  t213 = (v7145 + v7137)
  t214 = (v7130 + v6796)
  t215 = (v7147 * v6841)
  t216 = (v7155 + v7163)
  t217 = (v7186 ^ v6813)
  t218 = (v7197 + v7188)
  t219 = (v7228 ^ v7224)
  t220 = (v7230 * v7224)
  t221 = (v7241 >> 0x3c)
  t222 = (v7250 >> 0x20)
  t223 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t224 = (v7259 ^ v7237)
  t225 = (v7275 ^ v7273)
  t226 = (v7277 * v7273)
  t227 = (v7288 >> 0x3c)
  t228 = (v7297 >> 0x20)
  t229 = (v7299 >> (zext<64>(extract<7:0>(v7290)) & 0x3f))
  t230 = (v7266 * v7224)
  t231 = (v7306 ^ v7284)
  t232 = (v7317 * v7273)
  t233 = (v7324 ^ v7313)
  t234 = (v7337 ^ v7335)
  t235 = (v7339 * v7335)
  t236 = (v7350 >> 0x3c)
  t237 = (v7359 >> 0x20)
  t238 = (v7361 >> (zext<64>(extract<7:0>(v7352)) & 0x3f))
  t239 = (v7375 + v7328)
  t240 = (v7368 ^ v7346)
  t241 = (v7385 * v7335)
  t242 = (v7392 ^ v7313)
  t243 = (v7403 ^ v7396)
  t244 = (v7414 ^ v7412)
  t245 = (v7427 * v7412)
  t246 = (v7438 >> 0x3c)
  t247 = (v7447 >> 0x20)
  t248 = (v7449 >> (zext<64>(extract<7:0>(v7440)) & 0x3f))
  t249 = (v7456 ^ v7434)
  t250 = (v7463 * v7412)
  t251 = (v7470 ^ v7313)
  t252 = (v7481 ^ v7474)
  t253 = (v7483 | v7405)
  t254 = concat(0x0, ((v7502 == 1) ? 0x1 : 0x0))
  t255 = (v7226 ^ v7506)
  t256 = (v7508 * v7506)
  t257 = (v7519 >> 0x3c)
  t258 = (v7528 >> 0x20)
  t259 = (v7530 >> (zext<64>(extract<7:0>(v7521)) & 0x3f))
  t260 = (v7537 ^ v7515)
  t261 = (v7553 * v7506)
  t262 = (v7560 ^ v7313)
  t263 = concat(0x0, ((v7586 == 1) ? 0x1 : 0x0))
  t264 = (v7592 ^ v7590)
  t265 = (v7594 * v7590)
  t266 = (v7605 >> 0x3c)
  t267 = (v7614 >> 0x20)
  t268 = (v7616 >> (zext<64>(extract<7:0>(v7607)) & 0x3f))
  t269 = zext<?>(v7630)
  t270 = (v7623 ^ v7601)
  t271 = (v7649 * v7590)
  t272 = (v7662 ^ v7660)
  t273 = (v7664 * v7660)
  t274 = (v7675 >> 0x3c)
  t275 = (v7684 >> 0x20)
  t276 = (v7686 >> (zext<64>(extract<7:0>(v7677)) & 0x3f))
  t277 = (v7693 ^ v7671)
  t278 = (v7700 * v7660)
  t279 = (v7707 ^ v7656)
  t280 = (v7718 ^ v7711)
  t281 = (v7729 ^ v7727)
  t282 = (v7731 * v7727)
  t283 = (v7742 >> 0x3c)
  t284 = (v7751 >> 0x20)
  t285 = (v7753 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
  t286 = (v7760 ^ v7738)
  t287 = (v7767 * v7727)
  t288 = (v7774 ^ v7656)
  t289 = (v7785 ^ v7778)
  t290 = (v7377 * v7631)
  t291 = zext<?>(v7798)
  t292 = concat(extract<63:8>(v7799), ((((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6813)))
  t293 = (v7808 - v7794)
  t294 = zext<?>(v7819)
  t295 = (v7810 * v7820)
  t296 = (v7787 | v7720)
  t297 = concat(extract<63:8>(v7720), ((v7842 == 1) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v7720), (((v7842 == 1) ? 0x1 : 0x0) & (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0)))
  t299 = (v7855 ^ v7853)
  t300 = (v7868 * v7853)
  t301 = (v7879 >> 0x3c)
  t302 = (v7888 >> 0x20)
  t303 = (v7890 >> (zext<64>(extract<7:0>(v7881)) & 0x3f))
  t304 = (v7897 ^ v7875)
  t305 = (v7904 * v7853)
  t306 = (v7911 ^ v7656)
  t307 = concat(0x0, ((v7937 == 1) ? 0x1 : 0x0))
  t308 = (v7945 ^ v7943)
  t309 = (v7947 * v7943)
  t310 = (v7958 >> 0x3c)
  t311 = (v7978 >> 0x20)
  t312 = (v7980 >> (zext<64>(extract<7:0>(v7960)) & 0x3f))
  t313 = zext<?>(v7995)
  t314 = zext<?>(v7998)
  t315 = (v7987 ^ v7954)
  t316 = (v8017 * v7943)
  t317 = (v8024 ^ v7656)
  t318 = (v7833 + v7794)
  t319 = (v8054 - v8046)
  t320 = (v8064 + v8056)
  t321 = (v8066 * v7999)
  t322 = concat(extract<63:8>(v7794), (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0))
  t323 = (v8074 + v8046)
  t324 = (v8102 ^ v8098)
  t325 = (v8104 * v8098)
  t326 = (v8115 >> 0x3c)
  t327 = (v8124 >> 0x20)
  t328 = (v8126 >> (zext<64>(extract<7:0>(v8117)) & 0x3f))
  t329 = (v8133 ^ v8111)
  t330 = (v8149 ^ v8147)
  t331 = (v8153 * v8147)
  t332 = (v8164 >> 0x3c)
  t333 = (v8173 >> 0x20)
  t334 = (v8175 >> (zext<64>(extract<7:0>(v8166)) & 0x3f))
  t335 = (v8140 * v8098)
  t336 = (v8182 ^ v8160)
  t337 = (v8193 * v8147)
  t338 = (v8200 ^ v8189)
  t339 = (v8213 ^ v8211)
  t340 = (v8215 * v8211)
  t341 = (v8226 >> 0x3c)
  t342 = (v8235 >> 0x20)
  t343 = (v8237 >> (zext<64>(extract<7:0>(v8228)) & 0x3f))
  t344 = (v8251 ^ v8204)
  t345 = (v8244 ^ v8222)
  t346 = (v8260 * v8211)
  t347 = (v8267 ^ v8189)
  t348 = (v8278 ^ v8271)
  t349 = zext<?>(v8287)
  t350 = concat(extract<63:8>(v8288), (extract<7:0>(v6813) & (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0)))
  t351 = (v8297 - v8090)
  t352 = zext<?>(v8308)
  t353 = (v8299 * v8309)
  t354 = (v8280 | v8253)
  t355 = concat(extract<63:8>(v8328), ((v8333 == 1) ? 0x1 : 0x0))
  t356 = (v8339 ^ v8337)
  t357 = (v8341 * v8337)
  t358 = (v8352 >> 0x3c)
  t359 = (v8361 >> 0x20)
  t360 = (v8363 >> (zext<64>(extract<7:0>(v8354)) & 0x3f))
  t361 = (v8370 ^ v8348)
  t362 = (v8392 * v8337)
  t363 = concat(extract<63:8>(v8328), (((v8333 == 1) ? 0x1 : 0x0) & (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0)))
  t364 = (v8399 ^ v8189)
  t365 = concat(0x0, ((v8425 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v8432)
  t367 = zext<?>(v8435)
  t368 = (v8458 ^ v8456)
  t369 = (v8460 * v8456)
  t370 = (v8471 >> 0x3c)
  t371 = (v8480 >> 0x20)
  t372 = (v8482 >> (zext<64>(extract<7:0>(v8473)) & 0x3f))
  t373 = (v8489 ^ v8467)
  t374 = (v8496 * v8456)
  t375 = (v8503 ^ v8189)
  t376 = (v8507 - v8090)
  t377 = (v8514 - v8326)
  t378 = (v8543 + v8535)
  t379 = (v8545 * v8443)
  t380 = concat(extract<63:8>(v8028), (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0))
  t381 = (v8582 ^ v8580)
  t382 = (v8584 * v8580)
  t383 = (v8595 >> 0x3c)
  t384 = (v8604 >> 0x20)
  t385 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
  t386 = (v8613 ^ v8591)
  t387 = (v8637 * v8580)
  t388 = (v8652 ^ v8648)
  t389 = (v8654 * v8648)
  t390 = (v8665 >> 0x3c)
  t391 = (v8674 >> 0x20)
  t392 = (v8676 >> (zext<64>(extract<7:0>(v8667)) & 0x3f))
  t393 = (v8683 ^ v8661)
  t394 = (v8690 * v8648)
  t395 = (v8697 ^ v8644)
  t396 = (v8708 ^ v8701)
  t397 = (v8719 ^ v8717)
  t398 = (v8721 * v8717)
  t399 = (v8732 >> 0x3c)
  t400 = (v8741 >> 0x20)
  t401 = (v8743 >> (zext<64>(extract<7:0>(v8734)) & 0x3f))
  t402 = (v8750 ^ v8728)
  t403 = (v8757 * v8717)
  t404 = (v8764 ^ v8644)
  t405 = (v8775 ^ v8768)
  t406 = zext<?>(v8784)
  t407 = concat(extract<63:8>(v8785), (extract<7:0>(v6813) & (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0)))
  t408 = (v8522 + v8553)
  t409 = (v8794 + v8090)
  t410 = (v8804 - v8796)
  t411 = zext<?>(v8815)
  t412 = (v8806 * v8816)
  t413 = (v8777 | v8710)
  t414 = concat(extract<63:8>(v8710), ((v8838 == 1) ? 0x1 : 0x0))
  t415 = (v8844 ^ v8842)
  t416 = (v8846 * v8842)
  t417 = (v8857 >> 0x3c)
  t418 = (v8866 >> 0x20)
  t419 = (v8868 >> (zext<64>(extract<7:0>(v8859)) & 0x3f))
  t420 = (v8875 ^ v8853)
  t421 = (v8899 * v8842)
  t422 = concat(extract<63:8>(v8710), (((v8838 == 1) ? 0x1 : 0x0) & (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0)))
  t423 = (v8906 ^ v8644)
  t424 = concat(0x0, ((v8939 == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v8944)
  t426 = zext<?>(v8947)
  t427 = (v8650 ^ v8955)
  t428 = (v8957 * v8955)
  t429 = (v8968 >> 0x3c)
  t430 = (v8977 >> 0x20)
  t431 = (v8979 >> (zext<64>(extract<7:0>(v8970)) & 0x3f))
  t432 = (v8986 ^ v8964)
  t433 = (v8993 * v8955)
  t434 = (v9000 ^ v8644)
  t435 = (v9011 - v8090)
  t436 = (v9013 - v8326)
  t437 = (v9021 - v8553)
  t438 = (v9029 - v8829)
  t439 = (v9045 + v9037)
  t440 = (v8796 + v6757)
  t441 = (v9055 + v8829)
  t442 = (v9071 + v9063)
  t443 = (v9047 * v8948)
  t444 = (v9073 + v9081)
  t445 = (v9108 >> 0x26)
  t446 = zext<?>(v9119)
  t447 = zext<?>(v9122)
  t448 = (0xffffffffffffffff + v9106)
  t449 = (v9130 & v9132)
  t450 = concat(0x0, ((v9154 == 0) ? 0x1 : 0x0))
  t451 = zext<?>(v9158)
  t452 = (v9132 & v9106)
  t453 = zext<?>(v9182)
  t454 = zext<?>(v9191)
  t455 = (v9192 << 0x26)
  t456 = (v9200 | v9167)
  t457 = (v9214 + v8028)
  t458 = (v9216 * v9224)
  t459 = (v9230 - v9226)
  t460 = (v9232 * v9240)
  t461 = (v9004 - v9226)
  t462 = (v9246 - v9242)
  t463 = (v9262 + v9254)
  t464 = (v9264 * v8948)
  t465 = (v9276 | v9240)
  t466 = (v9285 | v8309)
  t467 = (v9287 | v7631)
  t468 = (v9301 - v9207)
  t469 = (v9294 | v8436)
  t470 = (v9311 | v9278)
  t471 = (v9318 | v9224)
  t472 = (v9303 * v9325)
  t473 = (v9332 + v9207)
  t474 = (v9368 ^ v9370)
  t475 = (v9379 ^ v9370)
  t476 = (v9388 ^ v9370)
  t477 = concat(extract<63:8>(v9370), (extract<7:0>(v9370) ^ 0x74))
  t478 = concat(extract<63:8>(v9370), ((extract<7:0>(v9370) ^ 0x74) + 0xc6))
  t479 = (v9106 >> (zext<64>(((extract<7:0>(v9370) ^ 0x74) + 0xc6)) & 0x3f))
  t480 = (v9419 - v9421)
  t481 = (v9423 * v9325)
  t482 = (v9431 + v9421)
  t483 = (v9445 - v9421)
  t484 = (v9447 * v9325)
  t485 = (v9455 + v9421)
  t486 = (v9467 - v9412)
  t487 = (v9469 * v9325)
  t488 = (v9477 + v9412)
  t489 = (v9522 - v9372)
  t490 = (v9532 + v9524)
  t491 = (v9534 * v9325)
  t492 = (v9546 + v9372)
  t493 = (v9548 + v9542)
  t494 = (v9390 - v9381)
  t495 = (v9583 + v9575)
  t496 = (v9593 + v9381)
  t497 = (v9585 * v9278)
  t498 = (v9595 + v9603)
  t499 = (v9628 + v9626)
  t500 = (v9630 + v9226)
  t501 = (v9638 + v9242)
  t502 = (v9656 + v9654)
  t503 = (v9658 + v9272)
  t504 = (v9685 | v7820)
  t505 = (v9694 | v8309)
  t506 = (v9703 * v9687)
  t507 = (v9711 * v9687)
  t508 = (v9723 + v9719)
  t509 = (v9725 * v9696)
  t510 = (v9719 - v9733)
  t511 = (v9745 + v9737)
  t512 = (v9747 * v9278)
  t513 = (v9705 + v9626)
  t514 = (v9759 + v9733)
  t515 = (v9767 + v9755)
  t516 = (v9783 + v9775)
  t517 = (v9785 + v9085)
  t518 = extract<63:56>(v2048)
  t519 = extract<55:48>(v2048)
  t520 = extract<47:40>(v2048)
  t521 = extract<39:32>(v2048)
  t522 = extract<31:24>(v2048)
  t523 = extract<23:16>(v2048)
  t524 = extract<15:8>(v2048)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2054)
  t533 = extract<55:48>(v2054)
  t534 = extract<47:40>(v2054)
  t535 = extract<39:32>(v2054)
  t536 = extract<31:24>(v2054)
  t537 = extract<23:16>(v2054)
  t538 = extract<15:8>(v2054)
  t539 = extract<63:56>(v2058)
  t540 = extract<55:48>(v2058)
  t541 = extract<47:40>(v2058)
  t542 = extract<39:32>(v2058)
  t543 = extract<31:24>(v2058)
  t544 = extract<23:16>(v2058)
  t545 = extract<15:8>(v2058)
  t546 = extract<63:56>(v2056)
  t547 = extract<55:48>(v2056)
  t548 = extract<47:40>(v2056)
  t549 = extract<39:32>(v2056)
  t550 = extract<31:24>(v2056)
  t551 = extract<23:16>(v2056)
  t552 = extract<15:8>(v2056)
  t553 = extract<63:56>(v2051)
  t554 = extract<55:48>(v2051)
  t555 = extract<47:40>(v2051)
  t556 = extract<39:32>(v2051)
  t557 = extract<31:24>(v2051)
  t558 = extract<23:16>(v2051)
  t559 = extract<15:8>(v2051)
  t560 = extract<63:56>(v2053)
  t561 = extract<55:48>(v2053)
  t562 = extract<47:40>(v2053)
  t563 = extract<39:32>(v2053)
  t564 = extract<31:24>(v2053)
  t565 = extract<23:16>(v2053)
  t566 = extract<15:8>(v2053)
  t567 = extract<63:56>(v2055)
  t568 = extract<55:48>(v2055)
  t569 = extract<47:40>(v2055)
  t570 = extract<39:32>(v2055)
  t571 = extract<31:24>(v2055)
  t572 = extract<23:16>(v2055)
  t573 = extract<15:8>(v2055)
  t574 = extract<63:56>(v2057)
  t575 = extract<55:48>(v2057)
  t576 = extract<47:40>(v2057)
  t577 = extract<39:32>(v2057)
  t578 = extract<31:24>(v2057)
  t579 = extract<23:16>(v2057)
  t580 = extract<15:8>(v2057)
  t581 = extract<63:56>(v2403)
  t582 = extract<55:48>(v2403)
  t583 = extract<47:40>(v2403)
  t584 = extract<39:32>(v2403)
  t585 = extract<31:24>(v2403)
  t586 = extract<23:16>(v2403)
  t587 = extract<15:8>(v2403)
  t588 = extract<63:56>(v2059)
  t589 = extract<55:48>(v2059)
  t590 = extract<47:40>(v2059)
  t591 = extract<39:32>(v2059)
  t592 = extract<31:24>(v2059)
  t593 = extract<23:16>(v2059)
  t594 = extract<15:8>(v2059)
  t595 = extract<63:56>(v2049)
  t596 = extract<55:48>(v2049)
  t597 = extract<47:40>(v2049)
  t598 = extract<39:32>(v2049)
  t599 = extract<31:24>(v2049)
  t600 = extract<23:16>(v2049)
  t601 = extract<15:8>(v2049)
  t602 = extract<63:56>(v2805)
  t603 = extract<55:48>(v2805)
  t604 = extract<47:40>(v2805)
  t605 = extract<39:32>(v2805)
  t606 = extract<31:24>(v2805)
  t607 = extract<23:16>(v2805)
  t608 = extract<15:8>(v2805)
  t609 = extract<63:56>(v2818)
  t610 = extract<55:48>(v2818)
  t611 = extract<47:40>(v2818)
  t612 = extract<39:32>(v2818)
  t613 = extract<31:24>(v2818)
  t614 = extract<23:16>(v2818)
  t615 = extract<15:8>(v2818)
  t616 = extract<63:56>(v3261)
  t617 = extract<55:48>(v3261)
  t618 = extract<47:40>(v3261)
  t619 = extract<39:32>(v3261)
  t620 = extract<31:24>(v3261)
  t621 = extract<23:16>(v3261)
  t622 = extract<15:8>(v3261)
  t623 = extract<31:24>(v2960)
  t624 = extract<23:16>(v2960)
  t625 = extract<15:8>(v2960)
  t626 = extract<31:0>(v2960)
  t627 = (v3599 - v3606)
  t628 = (extract<31:0>(v3623) & extract<31:0>(v3539))
  t629 = extract<63:56>(v3666)
  t630 = extract<55:48>(v3666)
  t631 = extract<47:40>(v3666)
  t632 = extract<39:32>(v3666)
  t633 = extract<31:24>(v3665)
  t634 = extract<23:16>(v3665)
  t635 = extract<15:8>(v3665)
  t636 = extract<63:56>(v2960)
  t637 = extract<55:48>(v2960)
  t638 = extract<47:40>(v2960)
  t639 = extract<39:32>(v2960)
  t640 = (v3947 - v3954)
  t641 = (((v3874 == 1) ? 0x1 : 0x0) & 0x1)
  t642 = zext<?>(v4026)
  t643 = (extract<31:0>(v3973) & v4027)
  t644 = extract<63:56>(v4031)
  t645 = extract<55:48>(v4031)
  t646 = extract<47:40>(v4031)
  t647 = extract<39:32>(v4031)
  t648 = extract<31:24>(v4030)
  t649 = extract<23:16>(v4030)
  t650 = extract<15:8>(v4030)
  t651 = extract<63:56>(v4060)
  t652 = extract<55:48>(v4060)
  t653 = extract<47:40>(v4060)
  t654 = extract<39:32>(v4060)
  t655 = extract<31:24>(v4060)
  t656 = extract<23:16>(v4060)
  t657 = extract<15:8>(v4060)
  t658 = extract<63:56>(v4408)
  t659 = extract<55:48>(v4408)
  t660 = extract<47:40>(v4408)
  t661 = extract<39:32>(v4408)
  t662 = extract<31:24>(v4408)
  t663 = extract<23:16>(v4408)
  t664 = extract<15:8>(v4408)
  t665 = extract<63:56>(v4355)
  t666 = extract<55:48>(v4355)
  t667 = extract<47:40>(v4355)
  t668 = extract<39:32>(v4355)
  t669 = extract<31:24>(v4355)
  t670 = extract<23:16>(v4355)
  t671 = extract<15:8>(v4355)
  t672 = extract<63:56>(v5105)
  t673 = extract<55:48>(v5105)
  t674 = extract<47:40>(v5105)
  t675 = extract<39:32>(v5105)
  t676 = extract<31:24>(v5105)
  t677 = extract<23:16>(v5105)
  t678 = extract<15:8>(v5105)
  t679 = extract<31:0>(v5130)
  t680 = (v5139 | 0x7fffff)
  t681 = (v5154 - v5152)
  t682 = (extract<31:0>(v5176) + extract<31:0>(v5130))
  t683 = (v5154 - v5187)
  t684 = (v5178 - (v5142 + zext<?>(v5196)))
  t685 = (v5202 + 0x7fffff)
  t686 = extract<63:56>(v5113)
  t687 = extract<55:48>(v5113)
  t688 = extract<47:40>(v5113)
  t689 = extract<39:32>(v5113)
  t690 = extract<31:24>(v5113)
  t691 = extract<23:16>(v5113)
  t692 = extract<15:8>(v5113)
  t693 = extract<63:56>(v5356)
  t694 = extract<55:48>(v5356)
  t695 = extract<47:40>(v5356)
  t696 = extract<39:32>(v5356)
  t697 = extract<31:24>(v5356)
  t698 = extract<23:16>(v5356)
  t699 = extract<15:8>(v5356)
  t700 = extract<63:56>(v5501)
  t701 = extract<55:48>(v5501)
  t702 = extract<47:40>(v5501)
  t703 = extract<39:32>(v5501)
  t704 = extract<31:24>(v5501)
  t705 = extract<23:16>(v5501)
  t706 = extract<15:8>(v5501)
  t707 = extract<63:56>(v5463)
  t708 = extract<55:48>(v5463)
  t709 = extract<47:40>(v5463)
  t710 = extract<39:32>(v5463)
  t711 = extract<31:24>(v5463)
  t712 = extract<23:16>(v5463)
  t713 = extract<15:8>(v5463)
  t714 = extract<63:56>(v5479)
  t715 = extract<55:48>(v5479)
  t716 = extract<47:40>(v5479)
  t717 = extract<39:32>(v5479)
  t718 = extract<31:24>(v5479)
  t719 = extract<23:16>(v5479)
  t720 = extract<15:8>(v5479)
  t721 = extract<63:56>(v5576)
  t722 = extract<55:48>(v5576)
  t723 = extract<47:40>(v5576)
  t724 = extract<39:32>(v5576)
  t725 = extract<31:24>(v5576)
  t726 = extract<23:16>(v5576)
  t727 = extract<15:8>(v5576)
  t728 = extract<63:56>(v5686)
  t729 = extract<55:48>(v5686)
  t730 = extract<47:40>(v5686)
  t731 = extract<39:32>(v5686)
  t732 = extract<31:24>(v5686)
  t733 = extract<23:16>(v5686)
  t734 = extract<15:8>(v5686)
  t735 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5585, v5586, v5587, v5588, v5589, v5590, v5591, v5592)
  t736 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t737 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t738 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t739 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5532, v5533, v5534, v5535, v5536, v5537, v5538, v5539)
  t740 = concat(v5521, v5522, v5523, v5524, v5525, v5526, v5527, v5528, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t741 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t742 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t743 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5510, v5511, v5512, v5513, v5514, v5515, v5516, v5517)
  t744 = concat(v5378, v5379, v5380, v5381, v5382, v5383, v5384, v5385, v5367, v5368, v5369, v5370, v5371, v5372, v5373, v5374)
  t745 = extract<63:56>(v6675)
  t746 = extract<55:48>(v6675)
  t747 = extract<47:40>(v6675)
  t748 = extract<39:32>(v6675)
  t749 = extract<31:24>(v6675)
  t750 = extract<23:16>(v6675)
  t751 = extract<15:8>(v6675)
  t752 = extract<63:56>(v6696)
  t753 = extract<55:48>(v6696)
  t754 = extract<47:40>(v6696)
  t755 = extract<39:32>(v6696)
  t756 = extract<31:24>(v6696)
  t757 = extract<23:16>(v6696)
  t758 = extract<15:8>(v6696)
  t759 = extract<63:56>(v5831)
  t760 = extract<55:48>(v5831)
  t761 = extract<47:40>(v5831)
  t762 = extract<39:32>(v5831)
  t763 = extract<31:24>(v5831)
  t764 = extract<23:16>(v5831)
  t765 = extract<15:8>(v5831)
  t766 = extract<63:56>(v6757)
  t767 = extract<55:48>(v6757)
  t768 = extract<47:40>(v6757)
  t769 = extract<39:32>(v6757)
  t770 = extract<31:24>(v6757)
  t771 = extract<23:16>(v6757)
  t772 = extract<15:8>(v6757)
  t773 = extract<63:56>(v6770)
  t774 = extract<55:48>(v6770)
  t775 = extract<47:40>(v6770)
  t776 = extract<39:32>(v6770)
  t777 = extract<31:24>(v6770)
  t778 = extract<23:16>(v6770)
  t779 = extract<15:8>(v6770)
  t780 = extract<63:56>(v6783)
  t781 = extract<55:48>(v6783)
  t782 = extract<47:40>(v6783)
  t783 = extract<39:32>(v6783)
  t784 = extract<31:24>(v6783)
  t785 = extract<23:16>(v6783)
  t786 = extract<15:8>(v6783)
  t787 = (v6813 - v6824)
  t788 = extract<63:56>(v6912)
  t789 = extract<55:48>(v6912)
  t790 = extract<47:40>(v6912)
  t791 = extract<39:32>(v6912)
  t792 = extract<31:24>(v6912)
  t793 = extract<23:16>(v6912)
  t794 = extract<15:8>(v6912)
  t795 = extract<63:56>(v6904)
  t796 = extract<55:48>(v6904)
  t797 = extract<47:40>(v6904)
  t798 = extract<39:32>(v6904)
  t799 = extract<31:24>(v6904)
  t800 = extract<23:16>(v6904)
  t801 = extract<15:8>(v6904)
  t802 = extract<63:56>(v7079)
  t803 = extract<55:48>(v7079)
  t804 = extract<47:40>(v7079)
  t805 = extract<39:32>(v7079)
  t806 = extract<31:24>(v7079)
  t807 = extract<23:16>(v7079)
  t808 = extract<15:8>(v7079)
  t809 = extract<63:56>(v7109)
  t810 = extract<55:48>(v7109)
  t811 = extract<47:40>(v7109)
  t812 = extract<39:32>(v7109)
  t813 = extract<31:24>(v7109)
  t814 = extract<23:16>(v7109)
  t815 = extract<15:8>(v7109)
  t816 = extract<63:56>(v7167)
  t817 = extract<55:48>(v7167)
  t818 = extract<47:40>(v7167)
  t819 = extract<39:32>(v7167)
  t820 = extract<31:24>(v7167)
  t821 = extract<23:16>(v7167)
  t822 = extract<15:8>(v7167)
  t823 = extract<63:56>(v7205)
  t824 = extract<55:48>(v7205)
  t825 = extract<47:40>(v7205)
  t826 = extract<39:32>(v7205)
  t827 = extract<31:24>(v7205)
  t828 = extract<23:16>(v7205)
  t829 = extract<15:8>(v7205)
  t830 = extract<63:56>(v7226)
  t831 = extract<55:48>(v7226)
  t832 = extract<47:40>(v7226)
  t833 = extract<39:32>(v7226)
  t834 = extract<31:24>(v7226)
  t835 = extract<23:16>(v7226)
  t836 = extract<15:8>(v7226)
  t837 = extract<31:24>(v6925)
  t838 = extract<23:16>(v6925)
  t839 = extract<15:8>(v6925)
  t840 = extract<31:0>(v6925)
  t841 = (v7564 - v7571)
  t842 = (extract<31:0>(v7588) & extract<31:0>(v7504))
  t843 = extract<63:56>(v7631)
  t844 = extract<55:48>(v7631)
  t845 = extract<47:40>(v7631)
  t846 = extract<39:32>(v7631)
  t847 = extract<31:24>(v7630)
  t848 = extract<23:16>(v7630)
  t849 = extract<15:8>(v7630)
  t850 = extract<31:0>(v6841)
  t851 = ((((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6813))
  t852 = zext<?>(v7818)
  t853 = extract<63:56>(v7820)
  t854 = extract<55:48>(v7820)
  t855 = extract<47:40>(v7820)
  t856 = extract<39:32>(v7820)
  t857 = extract<31:24>(v7819)
  t858 = extract<23:16>(v7819)
  t859 = extract<15:8>(v7819)
  t860 = extract<63:56>(v6925)
  t861 = extract<55:48>(v6925)
  t862 = extract<47:40>(v6925)
  t863 = extract<39:32>(v6925)
  t864 = (v7915 - v7922)
  t865 = (((v7842 == 1) ? 0x1 : 0x0) & (((~(v6835) & ~(v6839)) == 1) ? 0x1 : 0x0))
  t866 = zext<?>(v7994)
  t867 = (extract<31:0>(v7941) & v7995)
  t868 = extract<63:56>(v7999)
  t869 = extract<55:48>(v7999)
  t870 = extract<47:40>(v7999)
  t871 = extract<39:32>(v7999)
  t872 = extract<31:24>(v7998)
  t873 = extract<23:16>(v7998)
  t874 = extract<15:8>(v7998)
  t875 = extract<63:56>(v8028)
  t876 = extract<55:48>(v8028)
  t877 = extract<47:40>(v8028)
  t878 = extract<39:32>(v8028)
  t879 = extract<31:24>(v8028)
  t880 = extract<23:16>(v8028)
  t881 = extract<15:8>(v8028)
  t882 = (v6813 - v8078)
  t883 = extract<31:0>(v6813)
  t884 = (extract<7:0>(v6813) & (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0))
  t885 = zext<?>(v8307)
  t886 = extract<63:56>(v8309)
  t887 = extract<55:48>(v8309)
  t888 = extract<47:40>(v8309)
  t889 = extract<39:32>(v8309)
  t890 = extract<31:24>(v8308)
  t891 = extract<23:16>(v8308)
  t892 = extract<15:8>(v8308)
  t893 = extract<63:56>(v8379)
  t894 = extract<55:48>(v8379)
  t895 = extract<47:40>(v8379)
  t896 = extract<39:32>(v8379)
  t897 = extract<31:24>(v8379)
  t898 = extract<23:16>(v8379)
  t899 = extract<15:8>(v8379)
  t900 = (v8410 - v8417)
  t901 = (((v8333 == 1) ? 0x1 : 0x0) & (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0))
  t902 = zext<?>(v8431)
  t903 = (extract<31:0>(v8429) & v8432)
  t904 = extract<63:56>(v8436)
  t905 = extract<55:48>(v8436)
  t906 = extract<47:40>(v8436)
  t907 = extract<39:32>(v8436)
  t908 = extract<31:24>(v8435)
  t909 = extract<23:16>(v8435)
  t910 = extract<15:8>(v8435)
  t911 = extract<63:56>(v8326)
  t912 = extract<55:48>(v8326)
  t913 = extract<47:40>(v8326)
  t914 = extract<39:32>(v8326)
  t915 = extract<31:24>(v8326)
  t916 = extract<23:16>(v8326)
  t917 = extract<15:8>(v8326)
  t918 = extract<63:56>(v6813)
  t919 = extract<55:48>(v6813)
  t920 = extract<47:40>(v6813)
  t921 = extract<39:32>(v6813)
  t922 = extract<31:24>(v6813)
  t923 = extract<23:16>(v6813)
  t924 = extract<15:8>(v6813)
  t925 = (v6813 - v8557)
  t926 = extract<63:56>(v8624)
  t927 = extract<55:48>(v8624)
  t928 = extract<47:40>(v8624)
  t929 = extract<39:32>(v8624)
  t930 = extract<31:24>(v8624)
  t931 = extract<23:16>(v8624)
  t932 = extract<15:8>(v8624)
  t933 = (extract<7:0>(v6813) & (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0))
  t934 = zext<?>(v8814)
  t935 = extract<63:56>(v8816)
  t936 = extract<55:48>(v8816)
  t937 = extract<47:40>(v8816)
  t938 = extract<39:32>(v8816)
  t939 = extract<31:24>(v8815)
  t940 = extract<23:16>(v8815)
  t941 = extract<15:8>(v8815)
  t942 = extract<63:56>(v8886)
  t943 = extract<55:48>(v8886)
  t944 = extract<47:40>(v8886)
  t945 = extract<39:32>(v8886)
  t946 = extract<31:24>(v8886)
  t947 = extract<23:16>(v8886)
  t948 = extract<15:8>(v8886)
  t949 = (v8917 - v8924)
  t950 = (((v8838 == 1) ? 0x1 : 0x0) & (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0))
  t951 = zext<?>(v8943)
  t952 = (extract<31:0>(v8941) & v8944)
  t953 = extract<63:56>(v9085)
  t954 = extract<55:48>(v9085)
  t955 = extract<47:40>(v9085)
  t956 = extract<39:32>(v9085)
  t957 = extract<31:24>(v9085)
  t958 = extract<23:16>(v9085)
  t959 = extract<15:8>(v9085)
  t960 = extract<31:0>(v9110)
  t961 = (v9119 | 0x7fffff)
  t962 = (v9134 - v9132)
  t963 = (extract<31:0>(v9156) + extract<31:0>(v9110))
  t964 = (v9134 - v9167)
  t965 = (v9158 - (v9122 + zext<?>(v9176)))
  t966 = (v9182 + 0x7fffff)
  t967 = extract<63:56>(v9093)
  t968 = extract<55:48>(v9093)
  t969 = extract<47:40>(v9093)
  t970 = extract<39:32>(v9093)
  t971 = extract<31:24>(v9093)
  t972 = extract<23:16>(v9093)
  t973 = extract<15:8>(v9093)
  t974 = extract<63:56>(v9336)
  t975 = extract<55:48>(v9336)
  t976 = extract<47:40>(v9336)
  t977 = extract<39:32>(v9336)
  t978 = extract<31:24>(v9336)
  t979 = extract<23:16>(v9336)
  t980 = extract<15:8>(v9336)
  t981 = extract<63:56>(v9481)
  t982 = extract<55:48>(v9481)
  t983 = extract<47:40>(v9481)
  t984 = extract<39:32>(v9481)
  t985 = extract<31:24>(v9481)
  t986 = extract<23:16>(v9481)
  t987 = extract<15:8>(v9481)
  t988 = extract<63:56>(v9443)
  t989 = extract<55:48>(v9443)
  t990 = extract<47:40>(v9443)
  t991 = extract<39:32>(v9443)
  t992 = extract<31:24>(v9443)
  t993 = extract<23:16>(v9443)
  t994 = extract<15:8>(v9443)
  t995 = extract<63:56>(v9459)
  t996 = extract<55:48>(v9459)
  t997 = extract<47:40>(v9459)
  t998 = extract<39:32>(v9459)
  t999 = extract<31:24>(v9459)
  t1000 = extract<23:16>(v9459)
  t1001 = extract<15:8>(v9459)
  t1002 = extract<63:56>(v9556)
  t1003 = extract<55:48>(v9556)
  t1004 = extract<47:40>(v9556)
  t1005 = extract<39:32>(v9556)
  t1006 = extract<31:24>(v9556)
  t1007 = extract<23:16>(v9556)
  t1008 = extract<15:8>(v9556)
  t1009 = extract<63:56>(v9607)
  t1010 = extract<55:48>(v9607)
  t1011 = extract<47:40>(v9607)
  t1012 = extract<39:32>(v9607)
  t1013 = extract<31:24>(v9607)
  t1014 = extract<23:16>(v9607)
  t1015 = extract<15:8>(v9607)
  t1016 = extract<63:56>(v9666)
  t1017 = extract<55:48>(v9666)
  t1018 = extract<47:40>(v9666)
  t1019 = extract<39:32>(v9666)
  t1020 = extract<31:24>(v9666)
  t1021 = extract<23:16>(v9666)
  t1022 = extract<15:8>(v9666)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140183975: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c0ed2e: mov rbp, rsp
    rbp = v2770;

    // 0x140c0ed38: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c0ed40: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c0ed4c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c0ed58: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c0ed60: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140c0ed6f: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x140c0ed77: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c0eda8: mov rdi, rdx
    rdi = v2880;

    // 0x140c0edbb: imul r8, rbx
    r8 = v2900;

    // 0x140c0eddf: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c0edeb: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x140c0ee0e: mov rdi, rdx
    rdi = v2880;

    // 0x140c0ee21: imul r8, rbx
    r8 = v2996;

    // 0x140c0ee38: mov rdi, rdx
    rdi = v2880;

    // 0x140c0ee4b: imul r9, rbx
    r9 = v3045;

    // 0x140c0ee62: mov rdi, rdx
    rdi = v2880;

    // 0x140c0ee75: imul r9, rbx
    r9 = v3094;

    // 0x140c0eec1: imul rdi, rbx
    rdi = v3182;

    // 0x140c0eefa: mov rax, r14
    rax = v2846;

    // 0x140c0eefd: mov r9, r14
    r9 = v2846;

    // 0x140c0ef00: xor r9, rdx
    r9 = t1;

    // 0x140c0ef03: imul r9, rdx
    r9 = t2;

    // 0x140c0ef07: mov rcx, r9
    rcx = v3272;

    // 0x140c0ef0a: shr rcx, 0x3c
    rcx = t3;

    // 0x140c0ef0e: mov rdi, r9
    rdi = v3272;

    // 0x140c0ef11: shr rdi, 0x20
    rdi = t4;

    // 0x140c0ef15: shr rdi, cl
    rdi = t5;

    // 0x140c0ef18: xor rdi, r9
    rdi = t6;

    // 0x140c0ef25: mov r11, r14
    r11 = v2846;

    // 0x140c0ef28: xor r11, r10
    r11 = t7;

    // 0x140c0ef2b: imul r11, r10
    r11 = t8;

    // 0x140c0ef2f: mov rcx, r11
    rcx = v3319;

    // 0x140c0ef32: shr rcx, 0x3c
    rcx = t9;

    // 0x140c0ef36: mov r9, r11
    r9 = v3319;

    // 0x140c0ef39: shr r9, 0x20
    r9 = t10;

    // 0x140c0ef3d: shr r9, cl
    r9 = t11;

    // 0x140c0ef40: imul rdi, rdx
    rdi = t12;

    // 0x140c0ef44: xor r9, r11
    r9 = t13;

    // 0x140c0ef47: imul r9, r10
    r9 = t14;

    // 0x140c0ef4b: xor r9, rdi
    r9 = t15;

    // 0x140c0ef58: mov r11, r14
    r11 = v2846;

    // 0x140c0ef5b: xor r11, r10
    r11 = t16;

    // 0x140c0ef5e: imul r11, r10
    r11 = t17;

    // 0x140c0ef62: mov rcx, r11
    rcx = v3381;

    // 0x140c0ef65: shr rcx, 0x3c
    rcx = t18;

    // 0x140c0ef69: mov r14, r11
    r14 = v3381;

    // 0x140c0ef6c: shr r14, 0x20
    r14 = t19;

    // 0x140c0ef70: shr r14, cl
    r14 = t20;

    // 0x140c0ef7d: add rdx, r9
    rdx = t21;

    // 0x140c0ef80: xor r14, r11
    r14 = t22;

    // 0x140c0ef83: imul r14, r10
    r14 = t23;

    // 0x140c0ef87: xor r14, rdi
    r14 = t24;

    // 0x140c0ef94: xor r10, r14
    r10 = t25;

    // 0x140c0efa1: mov r11, rax
    r11 = v3261;

    // 0x140c0efa8: xor r11, r9
    r11 = t26;

    // 0x140c0efab: imul r11, r9
    r11 = t27;

    // 0x140c0efaf: mov rcx, r11
    rcx = v3469;

    // 0x140c0efb2: shr rcx, 0x3c
    rcx = t28;

    // 0x140c0efb6: mov r14, r11
    r14 = v3469;

    // 0x140c0efb9: shr r14, 0x20
    r14 = t29;

    // 0x140c0efbd: shr r14, cl
    r14 = t30;

    // 0x140c0efc0: xor r14, r11
    r14 = t31;

    // 0x140c0efc3: imul r14, r9
    r14 = t32;

    // 0x140c0efc7: xor r14, rdi
    r14 = t33;

    // 0x140c0efd4: xor rcx, r14
    rcx = t34;

    // 0x140c0efda: or rcx, r10
    rcx = t35;

    // 0x140c0efdd: sete r9b
    r9 = t36;

    // 0x140c0efeb: xor rax, r10
    rax = t37;

    // 0x140c0efee: imul rax, r10
    rax = t38;

    // 0x140c0eff2: mov rcx, rax
    rcx = v3550;

    // 0x140c0eff5: shr rcx, 0x3c
    rcx = t39;

    // 0x140c0eff9: mov r14, rax
    r14 = v3550;

    // 0x140c0effc: shr r14, 0x20
    r14 = t40;

    // 0x140c0f000: shr r14, cl
    r14 = t41;

    // 0x140c0f011: xor r14, rax
    r14 = t42;

    // 0x140c0f014: imul r14, r10
    r14 = t43;

    // 0x140c0f018: xor r14, rdi
    r14 = t44;

    // 0x140c0f02a: sete al
    rax = t45;

    // 0x140c0f037: mov r10, r15
    r10 = v2960;

    // 0x140c0f03a: xor r10, rdi
    r10 = t46;

    // 0x140c0f03d: imul r10, rdi
    r10 = t47;

    // 0x140c0f041: mov rcx, r10
    rcx = v3636;

    // 0x140c0f044: shr rcx, 0x3c
    rcx = t48;

    // 0x140c0f048: mov rsi, r10
    rsi = v3636;

    // 0x140c0f04b: shr rsi, 0x20
    rsi = t49;

    // 0x140c0f04f: shr rsi, cl
    rsi = t50;

    // 0x140c0f052: and eax, r9d
    rax = t51;

    // 0x140c0f059: xor rsi, r10
    rsi = t52;

    // 0x140c0f05c: imul rsi, rdi
    rsi = t53;

    // 0x140c0f06a: mov r9, r15
    r9 = v2960;

    // 0x140c0f06d: xor r9, rdi
    r9 = t54;

    // 0x140c0f070: imul r9, rdi
    r9 = t55;

    // 0x140c0f074: mov rcx, r9
    rcx = v3706;

    // 0x140c0f077: shr rcx, 0x3c
    rcx = t56;

    // 0x140c0f07b: mov r10, r9
    r10 = v3706;

    // 0x140c0f07e: shr r10, 0x20
    r10 = t57;

    // 0x140c0f082: shr r10, cl
    r10 = t58;

    // 0x140c0f085: xor r10, r9
    r10 = t59;

    // 0x140c0f088: imul r10, rdi
    r10 = t60;

    // 0x140c0f08c: xor r10, rsi
    r10 = t61;

    // 0x140c0f099: xor r9, r10
    r9 = t62;

    // 0x140c0f0a6: mov r10, r15
    r10 = v2960;

    // 0x140c0f0a9: xor r10, rdi
    r10 = t63;

    // 0x140c0f0ac: imul r10, rdi
    r10 = t64;

    // 0x140c0f0b0: mov rcx, r10
    rcx = v3773;

    // 0x140c0f0b3: shr rcx, 0x3c
    rcx = t65;

    // 0x140c0f0b7: mov r11, r10
    r11 = v3773;

    // 0x140c0f0ba: shr r11, 0x20
    r11 = t66;

    // 0x140c0f0be: shr r11, cl
    r11 = t67;

    // 0x140c0f0c1: xor r11, r10
    r11 = t68;

    // 0x140c0f0c4: imul r11, rdi
    r11 = t69;

    // 0x140c0f0c8: xor r11, rsi
    r11 = t70;

    // 0x140c0f0d5: xor rcx, r11
    rcx = t71;

    // 0x140c0f0d8: imul rdx, rax
    rdx = t72;

    // 0x140c0f0ec: sub rdi, rdx
    rdi = t73;

    // 0x140c0f0f7: imul rdi, rax
    rdi = v3844;

    // 0x140c0f0fb: or rcx, r9
    rcx = t74;

    // 0x140c0f0fe: sete r9b
    r9 = t75;

    // 0x140c0f102: and r9b, bl
    r9 = t76;

    // 0x140c0f10f: mov r10, r15
    r10 = v2960;

    // 0x140c0f116: xor r10, rax
    r10 = t77;

    // 0x140c0f119: imul r10, rax
    r10 = t78;

    // 0x140c0f11d: mov rcx, r10
    rcx = v3907;

    // 0x140c0f120: shr rcx, 0x3c
    rcx = t79;

    // 0x140c0f124: mov r11, r10
    r11 = v3907;

    // 0x140c0f127: shr r11, 0x20
    r11 = t80;

    // 0x140c0f12b: shr r11, cl
    r11 = t81;

    // 0x140c0f12e: xor r11, r10
    r11 = t82;

    // 0x140c0f131: imul r11, rax
    r11 = t83;

    // 0x140c0f135: xor r11, rsi
    r11 = t84;

    // 0x140c0f147: sete cl
    rcx = t85;

    // 0x140c0f14a: mov rbx, rcx
    rbx = v3971;

    // 0x140c0f157: mov r10, r15
    r10 = v2960;

    // 0x140c0f15a: xor r10, rax
    r10 = t86;

    // 0x140c0f15d: imul r10, rax
    r10 = t87;

    // 0x140c0f161: mov rcx, r10
    rcx = v3986;

    // 0x140c0f164: shr rcx, 0x3c
    rcx = t88;

    // 0x140c0f16c: mov r11, r10
    r11 = v3986;

    // 0x140c0f16f: shr r11, 0x20
    r11 = t89;

    // 0x140c0f173: shr r11, cl
    r11 = t90;

    // 0x140c0f176: movzx ecx, r9b
    rcx = t91;

    // 0x140c0f17a: and ebx, ecx
    rbx = t92;

    // 0x140c0f180: xor r11, r10
    r11 = t93;

    // 0x140c0f183: imul r11, rax
    r11 = t94;

    // 0x140c0f187: xor r11, rsi
    r11 = t95;

    // 0x140c0f18e: add rdi, rdx
    rdi = t96;

    // 0x140c0f191: mov rax, r11
    rax = v4060;

    // 0x140c0f194: sub rax, rdi
    rax = t97;

    // 0x140c0f1a1: add r12, rax
    r12 = t98;

    // 0x140c0f1a4: imul r12, rbx
    r12 = t99;

    // 0x140c0f1b5: seta dl
    rdx = t100;

    // 0x140c0f1b8: add r12, rdi
    r12 = t101;

    // 0x140c0f1c5: mov r9, qword ptr [rbp - 0x18]
    r9 = v2947;

    // 0x140c0f1c9: mov rdi, r9
    rdi = v4132;

    // 0x140c0f1cc: xor rdi, rsi
    rdi = v4130;

    // 0x140c0f1d3: mov rcx, rdi
    rcx = v4143;

    // 0x140c0f1da: mov rax, rdi
    rax = v4143;

    // 0x140c0f1f1: mov r14, r9
    r14 = v4132;

    // 0x140c0f1f4: mov rbx, r9
    rbx = v4132;

    // 0x140c0f1f7: xor r14, r10
    r14 = v4179;

    // 0x140c0f1fe: mov rcx, r14
    rcx = v4192;

    // 0x140c0f205: mov rdi, r14
    rdi = v4192;

    // 0x140c0f227: mov r10, r9
    r10 = v4132;

    // 0x140c0f22a: xor r10, rsi
    r10 = v4243;

    // 0x140c0f231: mov rcx, r10
    rcx = v4254;

    // 0x140c0f238: mov r14, r10
    r14 = v4254;

    // 0x140c0f276: sub r9, r12
    r9 = t102;

    // 0x140c0f281: imul r9, rdi
    r9 = v4330;

    // 0x140c0f285: mov r10, r9
    r10 = v4351;

    // 0x140c0f299: mov r14, rbx
    r14 = v4183;

    // 0x140c0f29c: xor r14, rdi
    r14 = v4366;

    // 0x140c0f2a3: mov rcx, r14
    rcx = v4377;

    // 0x140c0f2aa: mov r15, r14
    r15 = v4377;

    // 0x140c0f2be: mov r9, qword ptr [rbp - 0x40]
    r9 = v3261;

    // 0x140c0f2ee: mov r8, rdx
    r8 = v4462;

    // 0x140c0f2ff: mov rsi, rbx
    rsi = v4183;

    // 0x140c0f302: xor rsi, rdx
    rsi = v4482;

    // 0x140c0f309: mov rcx, rsi
    rcx = v4493;

    // 0x140c0f310: mov rdi, rsi
    rdi = v4493;

    // 0x140c0f324: sub rdi, r12
    rdi = t103;

    // 0x140c0f327: mov r15, r10
    r15 = v4355;

    // 0x140c0f32e: sub rdi, r10
    rdi = t104;

    // 0x140c0f33b: add r10, rdi
    r10 = t105;

    // 0x140c0f353: seta r11b
    r11 = t106;

    // 0x140c0f361: mov rsi, rbx
    rsi = v4183;

    // 0x140c0f364: xor rsi, rax
    rsi = v4606;

    // 0x140c0f36b: mov rcx, rsi
    rcx = v4617;

    // 0x140c0f372: mov rdx, rsi
    rdx = v4617;

    // 0x140c0f386: mov rdi, qword ptr [rbp - 8]
    rdi = v3114;

    // 0x140c0f38a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3144;

    // 0x140c0f3a3: mov r8, rbx
    r8 = v4183;

    // 0x140c0f3a6: mov rsi, rbx
    rsi = v4183;

    // 0x140c0f3a9: xor rsi, rax
    rsi = v4674;

    // 0x140c0f3b0: mov rcx, rsi
    rcx = v4687;

    // 0x140c0f3b7: mov rdi, rsi
    rdi = v4687;

    // 0x140c0f3e2: mov rsi, r8
    rsi = v4676;

    // 0x140c0f3e5: xor rsi, rax
    rsi = v4743;

    // 0x140c0f3ec: mov rcx, rsi
    rcx = v4754;

    // 0x140c0f3f3: mov rdi, rsi
    rdi = v4754;

    // 0x140c0f41a: lea rsi, [r15 + r10]
    rsi = v4548;

    // 0x140c0f41e: add rsi, r12
    rsi = t107;

    // 0x140c0f42b: sub rdi, rsi
    rdi = t108;

    // 0x140c0f435: imul rdi, rcx
    rdi = v4831;

    // 0x140c0f449: mov rax, r8
    rax = v4676;

    // 0x140c0f44c: xor rax, r9
    rax = v4865;

    // 0x140c0f453: mov rcx, rax
    rcx = v4876;

    // 0x140c0f45a: mov r13, rax
    r13 = v4876;

    // 0x140c0f46e: mov r14, qword ptr [rbp - 0x10]
    r14 = v3202;

    // 0x140c0f472: mov r15, qword ptr [rbp - 0x88]
    r15 = v3240;

    // 0x140c0f4ae: xor r8, r9
    r8 = v4975;

    // 0x140c0f4b5: mov rcx, r8
    rcx = v4984;

    // 0x140c0f4bc: mov rax, r8
    rax = v4984;

    // 0x140c0f4d0: mov rcx, rax
    rcx = v5024;

    // 0x140c0f4d3: sub rcx, r12
    rcx = t109;

    // 0x140c0f4d6: sub rcx, qword ptr [rbp - 0x50]
    rcx = t110;

    // 0x140c0f4da: sub rcx, r10
    rcx = v5041;

    // 0x140c0f4dd: sub rcx, rdi
    rcx = t111;

    // 0x140c0f4ea: add r8, rcx
    r8 = t112;

    // 0x140c0f4ed: add rsi, qword ptr [rbp - 0x48]
    rsi = t113;

    // 0x140c0f4f1: add rsi, rdi
    rsi = t114;

    // 0x140c0f4fe: add rcx, rsi
    rcx = t115;

    // 0x140c0f505: add rcx, r8
    rcx = v5093;

    // 0x140c0f508: mov r10, rcx
    r10 = v5105;

    // 0x140c0f50f: mov r13, qword ptr [rbp - 0x90]
    r13 = v2805;

    // 0x140c0f516: mov rsi, r13
    rsi = v5126;

    // 0x140c0f519: shr rsi, 0x26
    rsi = t116;

    // 0x140c0f522: mov ebx, esi
    rbx = t117;

    // 0x140c0f524: or ebx, edi
    rbx = t118;

    // 0x140c0f526: lea r8, [r13 - 1]
    r8 = t119;

    // 0x140c0f534: and r8, r9
    r8 = t120;

    // 0x140c0f53c: setne cl
    rcx = t121;

    // 0x140c0f53f: add ecx, esi
    rcx = t122;

    // 0x140c0f541: and r9, r13
    r9 = t123;

    // 0x140c0f547: sbb ecx, ebx
    rcx = t124;

    // 0x140c0f549: add ecx, edi
    rcx = t125;

    // 0x140c0f54b: shl rcx, 0x26
    rcx = t126;

    // 0x140c0f54f: or rcx, r9
    rcx = t127;

    // 0x140c0f55c: add rsi, qword ptr [rbp - 0x58]
    rsi = t128;

    // 0x140c0f560: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4031;

    // 0x140c0f564: imul rsi, rdx
    rsi = t129;

    // 0x140c0f56d: sub rdi, rsi
    rdi = t130;

    // 0x140c0f570: mov r9, qword ptr [rbp - 8]
    r9 = v4839;

    // 0x140c0f574: imul rdi, r9
    rdi = v5252;

    // 0x140c0f578: sub rax, rsi
    rax = t131;

    // 0x140c0f57b: sub rax, rdi
    rax = t132;

    // 0x140c0f588: add r8, rax
    r8 = t133;

    // 0x140c0f58f: mov rbx, r15
    rbx = v4968;

    // 0x140c0f592: or rbx, r9
    rbx = v5260;

    // 0x140c0f595: mov rax, qword ptr [rbp - 0x38]
    rax = v3852;

    // 0x140c0f59d: or rax, qword ptr [rbp - 0x80]
    rax = t134;

    // 0x140c0f5a1: mov r9, r13
    r9 = v5126;

    // 0x140c0f5a4: sub r9, rcx
    r9 = t135;

    // 0x140c0f5a7: or rax, qword ptr [rbp - 0x20]
    rax = v5314;

    // 0x140c0f5ab: or rax, rbx
    rax = t136;

    // 0x140c0f5ae: or rax, rdx
    rax = t137;

    // 0x140c0f5b1: imul r9, rax
    r9 = t138;

    // 0x140c0f5b5: add r9, rcx
    r9 = t139;

    // 0x140c0f5b8: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x140c0f5cd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2848;

    // 0x140c0f5f4: shr r13, cl
    r13 = t140;

    // 0x140c0f5f7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3261;

    // 0x140c0f5fb: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2818;

    // 0x140c0f602: sub rcx, r12
    rcx = t141;

    // 0x140c0f605: imul rcx, rax
    rcx = t142;

    // 0x140c0f609: add rcx, r12
    rcx = t143;

    // 0x140c0f60c: mov r15, rcx
    r15 = v5455;

    // 0x140c0f60f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2947;

    // 0x140c0f613: sub rdx, r12
    rdx = t144;

    // 0x140c0f616: imul rdx, rax
    rdx = t145;

    // 0x140c0f61a: add rdx, r12
    rdx = t146;

    // 0x140c0f61d: mov rcx, r12
    rcx = v5441;

    // 0x140c0f620: sub rcx, r13
    rcx = t147;

    // 0x140c0f623: imul rcx, rax
    rcx = t148;

    // 0x140c0f627: add rcx, r13
    rcx = t149;

    // 0x140c0f63c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2960;

    // 0x140c0f640: sub rdx, r11
    rdx = t150;

    // 0x140c0f64d: add rcx, rdx
    rcx = t151;

    // 0x140c0f650: imul rcx, rax
    rcx = t152;

    // 0x140c0f661: add rax, rcx
    rax = t153;

    // 0x140c0f688: imul rax, rbx
    rax = v5605;

    // 0x140c0f696: mov r9, qword ptr [rbp - 0x98]
    r9 = v2833;

    // 0x140c0f69d: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x140c0f6a4: add rax, rsi
    rax = t154;

    // 0x140c0f6a7: add rax, rdi
    rax = t155;

    // 0x140c0f6aa: mov rcx, rax
    rcx = v5666;

    // 0x140c0f6b7: add rax, rcx
    rax = t156;

    // 0x140c0f6ba: add rax, r8
    rax = v5678;

    // 0x140c0f6c4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4031;

    // 0x140c0f6c8: or rcx, qword ptr [rbp - 0x38]
    rcx = t157;

    // 0x140c0f6cc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4462;

    // 0x140c0f6d0: or rsi, qword ptr [rbp - 0x30]
    rsi = v4338;

    // 0x140c0f6de: imul rax, rcx
    rax = t158;

    // 0x140c0f6f3: imul rdx, rcx
    rdx = t159;

    // 0x140c0f701: add rcx, rdx
    rcx = t160;

    // 0x140c0f704: imul rcx, rsi
    rcx = v5745;

    // 0x140c0f708: sub rdx, rcx
    rdx = t161;

    // 0x140c0f715: add rsi, rdx
    rsi = t162;

    // 0x140c0f718: imul rsi, rbx
    rsi = v5767;

    // 0x140c0f71c: add rax, r9
    rax = t163;

    // 0x140c0f71f: add rax, rcx
    rax = t164;

    // 0x140c0f722: add rax, rsi
    rax = t165;

    // 0x140c0f72f: add rcx, rax
    rcx = t166;

    // 0x140c0f732: add rcx, qword ptr [rbp - 0x10]
    rcx = t167;

    // 0x140c0f736: mov r12, r14
    r12 = v5364;

    // 0x140c0f740: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5627;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5686;

    // 0x14038d534: mov rsp, r12
    rsp = v5821;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;

    // 0x14038d56b: mov r12, rsp
    r12 = v6643;

    // 0x1427dde1d: mov rax, qword ptr [r12]
    rax = v5113;

    // 0x1427dde2b: add rcx, rax
    rcx = t178;

    // 0x1427dde3c: add rdx, rax
    rdx = t179;

    // 0x1427dde47: add rcx, qword ptr [r12 + 0xc0]
    rcx = t180;

    // 0x1427dde59: add rax, rcx
    rax = t181;

    // 0x140c0ed2e: mov rbp, rsp
    rbp = v6735;

    // 0x140c0ed38: mov rax, qword ptr [r12]
    rax = v6675;

    // 0x140c0ed40: mov rax, qword ptr [r12 + 8]
    rax = v5356;

    // 0x140c0ed4c: mov rax, qword ptr [r12 + 0x30]
    rax = v5501;

    // 0x140c0ed6f: mov r14, qword ptr [r12 + 0xe8]
    r14 = v5463;

    // 0x140c0ed77: mov r13, qword ptr [r12 + 0x198]
    r13 = v6696;

    // 0x140c0ed89: xor rsi, r13
    rsi = t182;

    // 0x140c0ed9b: seta bl
    rbx = t183;

    // 0x140c0eda8: mov rdi, rdx
    rdi = v6845;

    // 0x140c0edab: sub rdi, rsi
    rdi = t184;

    // 0x140c0edb8: add r8, rdi
    r8 = t185;

    // 0x140c0edbb: imul r8, rbx
    r8 = t186;

    // 0x140c0edbf: add rsi, rcx
    rsi = t187;

    // 0x140c0edc2: add rsi, r8
    rsi = t188;

    // 0x140c0edcf: xor rdi, r13
    rdi = t189;

    // 0x140c0eddc: add r8, rdi
    r8 = t190;

    // 0x140c0eddf: mov rax, qword ptr [r12 + 0xf0]
    rax = v5479;

    // 0x140c0edeb: mov r15, qword ptr [r12 + 0x170]
    r15 = v5576;

    // 0x140c0ee0b: xor rsi, r13
    rsi = t191;

    // 0x140c0ee0e: mov rdi, rdx
    rdi = v6845;

    // 0x140c0ee11: sub rdi, rsi
    rdi = t192;

    // 0x140c0ee1e: add r8, rdi
    r8 = t193;

    // 0x140c0ee21: imul r8, rbx
    r8 = t194;

    // 0x140c0ee25: add rsi, rcx
    rsi = t195;

    // 0x140c0ee28: add rsi, r8
    rsi = t196;

    // 0x140c0ee35: xor r8, r13
    r8 = t197;

    // 0x140c0ee38: mov rdi, rdx
    rdi = v6845;

    // 0x140c0ee3b: sub rdi, r8
    rdi = t198;

    // 0x140c0ee48: add r9, rdi
    r9 = t199;

    // 0x140c0ee4b: imul r9, rbx
    r9 = t200;

    // 0x140c0ee4f: add r8, rcx
    r8 = t201;

    // 0x140c0ee52: add r8, r9
    r8 = t202;

    // 0x140c0ee5f: xor rax, r13
    rax = t203;

    // 0x140c0ee62: mov rdi, rdx
    rdi = v6845;

    // 0x140c0ee65: sub rdi, rax
    rdi = t204;

    // 0x140c0ee72: add r9, rdi
    r9 = t205;

    // 0x140c0ee75: imul r9, rbx
    r9 = t206;

    // 0x140c0ee79: add rax, rcx
    rax = t207;

    // 0x140c0ee7c: add rax, r9
    rax = t208;

    // 0x140c0ee8d: xor rdi, r13
    rdi = t209;

    // 0x140c0ee9a: add rax, rdi
    rax = t210;

    // 0x140c0eeab: xor rax, r13
    rax = t211;

    // 0x140c0eeae: sub rdx, rax
    rdx = t212;

    // 0x140c0eebb: add rdi, rdx
    rdi = t213;

    // 0x140c0eebe: add rax, rcx
    rax = t214;

    // 0x140c0eec1: imul rdi, rbx
    rdi = t215;

    // 0x140c0eec5: add rax, rdi
    rax = t216;

    // 0x140c0eed6: xor rcx, r13
    rcx = t217;

    // 0x140c0eee6: add rax, rcx
    rax = t218;

    // 0x140c0eefa: mov rax, r14
    rax = v6811;

    // 0x140c0eefd: mov r9, r14
    r9 = v6811;

    // 0x140c0ef00: xor r9, rdx
    r9 = t219;

    // 0x140c0ef03: imul r9, rdx
    r9 = t220;

    // 0x140c0ef07: mov rcx, r9
    rcx = v7237;

    // 0x140c0ef0a: shr rcx, 0x3c
    rcx = t221;

    // 0x140c0ef0e: mov rdi, r9
    rdi = v7237;

    // 0x140c0ef11: shr rdi, 0x20
    rdi = t222;

    // 0x140c0ef15: shr rdi, cl
    rdi = t223;

    // 0x140c0ef18: xor rdi, r9
    rdi = t224;

    // 0x140c0ef25: mov r11, r14
    r11 = v6811;

    // 0x140c0ef28: xor r11, r10
    r11 = t225;

    // 0x140c0ef2b: imul r11, r10
    r11 = t226;

    // 0x140c0ef2f: mov rcx, r11
    rcx = v7284;

    // 0x140c0ef32: shr rcx, 0x3c
    rcx = t227;

    // 0x140c0ef36: mov r9, r11
    r9 = v7284;

    // 0x140c0ef39: shr r9, 0x20
    r9 = t228;

    // 0x140c0ef3d: shr r9, cl
    r9 = t229;

    // 0x140c0ef40: imul rdi, rdx
    rdi = t230;

    // 0x140c0ef44: xor r9, r11
    r9 = t231;

    // 0x140c0ef47: imul r9, r10
    r9 = t232;

    // 0x140c0ef4b: xor r9, rdi
    r9 = t233;

    // 0x140c0ef58: mov r11, r14
    r11 = v6811;

    // 0x140c0ef5b: xor r11, r10
    r11 = t234;

    // 0x140c0ef5e: imul r11, r10
    r11 = t235;

    // 0x140c0ef62: mov rcx, r11
    rcx = v7346;

    // 0x140c0ef65: shr rcx, 0x3c
    rcx = t236;

    // 0x140c0ef69: mov r14, r11
    r14 = v7346;

    // 0x140c0ef6c: shr r14, 0x20
    r14 = t237;

    // 0x140c0ef70: shr r14, cl
    r14 = t238;

    // 0x140c0ef7d: add rdx, r9
    rdx = t239;

    // 0x140c0ef80: xor r14, r11
    r14 = t240;

    // 0x140c0ef83: imul r14, r10
    r14 = t241;

    // 0x140c0ef87: xor r14, rdi
    r14 = t242;

    // 0x140c0ef94: xor r10, r14
    r10 = t243;

    // 0x140c0efa1: mov r11, rax
    r11 = v7226;

    // 0x140c0efa8: xor r11, r9
    r11 = t244;

    // 0x140c0efab: imul r11, r9
    r11 = t245;

    // 0x140c0efaf: mov rcx, r11
    rcx = v7434;

    // 0x140c0efb2: shr rcx, 0x3c
    rcx = t246;

    // 0x140c0efb6: mov r14, r11
    r14 = v7434;

    // 0x140c0efb9: shr r14, 0x20
    r14 = t247;

    // 0x140c0efbd: shr r14, cl
    r14 = t248;

    // 0x140c0efc0: xor r14, r11
    r14 = t249;

    // 0x140c0efc3: imul r14, r9
    r14 = t250;

    // 0x140c0efc7: xor r14, rdi
    r14 = t251;

    // 0x140c0efd4: xor rcx, r14
    rcx = t252;

    // 0x140c0efda: or rcx, r10
    rcx = t253;

    // 0x140c0efdd: sete r9b
    r9 = t254;

    // 0x140c0efeb: xor rax, r10
    rax = t255;

    // 0x140c0efee: imul rax, r10
    rax = t256;

    // 0x140c0eff2: mov rcx, rax
    rcx = v7515;

    // 0x140c0eff5: shr rcx, 0x3c
    rcx = t257;

    // 0x140c0eff9: mov r14, rax
    r14 = v7515;

    // 0x140c0effc: shr r14, 0x20
    r14 = t258;

    // 0x140c0f000: shr r14, cl
    r14 = t259;

    // 0x140c0f011: xor r14, rax
    r14 = t260;

    // 0x140c0f014: imul r14, r10
    r14 = t261;

    // 0x140c0f018: xor r14, rdi
    r14 = t262;

    // 0x140c0f02a: sete al
    rax = t263;

    // 0x140c0f037: mov r10, r15
    r10 = v6925;

    // 0x140c0f03a: xor r10, rdi
    r10 = t264;

    // 0x140c0f03d: imul r10, rdi
    r10 = t265;

    // 0x140c0f041: mov rcx, r10
    rcx = v7601;

    // 0x140c0f044: shr rcx, 0x3c
    rcx = t266;

    // 0x140c0f048: mov rsi, r10
    rsi = v7601;

    // 0x140c0f04b: shr rsi, 0x20
    rsi = t267;

    // 0x140c0f04f: shr rsi, cl
    rsi = t268;

    // 0x140c0f052: and eax, r9d
    rax = t269;

    // 0x140c0f059: xor rsi, r10
    rsi = t270;

    // 0x140c0f05c: imul rsi, rdi
    rsi = t271;

    // 0x140c0f06a: mov r9, r15
    r9 = v6925;

    // 0x140c0f06d: xor r9, rdi
    r9 = t272;

    // 0x140c0f070: imul r9, rdi
    r9 = t273;

    // 0x140c0f074: mov rcx, r9
    rcx = v7671;

    // 0x140c0f077: shr rcx, 0x3c
    rcx = t274;

    // 0x140c0f07b: mov r10, r9
    r10 = v7671;

    // 0x140c0f07e: shr r10, 0x20
    r10 = t275;

    // 0x140c0f082: shr r10, cl
    r10 = t276;

    // 0x140c0f085: xor r10, r9
    r10 = t277;

    // 0x140c0f088: imul r10, rdi
    r10 = t278;

    // 0x140c0f08c: xor r10, rsi
    r10 = t279;

    // 0x140c0f099: xor r9, r10
    r9 = t280;

    // 0x140c0f0a6: mov r10, r15
    r10 = v6925;

    // 0x140c0f0a9: xor r10, rdi
    r10 = t281;

    // 0x140c0f0ac: imul r10, rdi
    r10 = t282;

    // 0x140c0f0b0: mov rcx, r10
    rcx = v7738;

    // 0x140c0f0b3: shr rcx, 0x3c
    rcx = t283;

    // 0x140c0f0b7: mov r11, r10
    r11 = v7738;

    // 0x140c0f0ba: shr r11, 0x20
    r11 = t284;

    // 0x140c0f0be: shr r11, cl
    r11 = t285;

    // 0x140c0f0c1: xor r11, r10
    r11 = t286;

    // 0x140c0f0c4: imul r11, rdi
    r11 = t287;

    // 0x140c0f0c8: xor r11, rsi
    r11 = t288;

    // 0x140c0f0d5: xor rcx, r11
    rcx = t289;

    // 0x140c0f0d8: imul rdx, rax
    rdx = t290;

    // 0x140c0f0dc: mov r10d, ebx
    r10 = t291;

    // 0x140c0f0df: and r10b, r13b
    r10 = t292;

    // 0x140c0f0ec: sub rdi, rdx
    rdi = t293;

    // 0x140c0f0ef: movzx eax, r10b
    rax = t294;

    // 0x140c0f0f7: imul rdi, rax
    rdi = t295;

    // 0x140c0f0fb: or rcx, r9
    rcx = t296;

    // 0x140c0f0fe: sete r9b
    r9 = t297;

    // 0x140c0f102: and r9b, bl
    r9 = t298;

    // 0x140c0f10f: mov r10, r15
    r10 = v6925;

    // 0x140c0f116: xor r10, rax
    r10 = t299;

    // 0x140c0f119: imul r10, rax
    r10 = t300;

    // 0x140c0f11d: mov rcx, r10
    rcx = v7875;

    // 0x140c0f120: shr rcx, 0x3c
    rcx = t301;

    // 0x140c0f124: mov r11, r10
    r11 = v7875;

    // 0x140c0f127: shr r11, 0x20
    r11 = t302;

    // 0x140c0f12b: shr r11, cl
    r11 = t303;

    // 0x140c0f12e: xor r11, r10
    r11 = t304;

    // 0x140c0f131: imul r11, rax
    r11 = t305;

    // 0x140c0f135: xor r11, rsi
    r11 = t306;

    // 0x140c0f147: sete cl
    rcx = t307;

    // 0x140c0f14a: mov rbx, rcx
    rbx = v7939;

    // 0x140c0f157: mov r10, r15
    r10 = v6925;

    // 0x140c0f15a: xor r10, rax
    r10 = t308;

    // 0x140c0f15d: imul r10, rax
    r10 = t309;

    // 0x140c0f161: mov rcx, r10
    rcx = v7954;

    // 0x140c0f164: shr rcx, 0x3c
    rcx = t310;

    // 0x140c0f16c: mov r11, r10
    r11 = v7954;

    // 0x140c0f16f: shr r11, 0x20
    r11 = t311;

    // 0x140c0f173: shr r11, cl
    r11 = t312;

    // 0x140c0f176: movzx ecx, r9b
    rcx = t313;

    // 0x140c0f17a: and ebx, ecx
    rbx = t314;

    // 0x140c0f180: xor r11, r10
    r11 = t315;

    // 0x140c0f183: imul r11, rax
    r11 = t316;

    // 0x140c0f187: xor r11, rsi
    r11 = t317;

    // 0x140c0f18e: add rdi, rdx
    rdi = t318;

    // 0x140c0f191: mov rax, r11
    rax = v8028;

    // 0x140c0f194: sub rax, rdi
    rax = t319;

    // 0x140c0f1a1: add r12, rax
    r12 = t320;

    // 0x140c0f1a4: imul r12, rbx
    r12 = t321;

    // 0x140c0f1b5: seta dl
    rdx = t322;

    // 0x140c0f1b8: add r12, rdi
    r12 = t323;

    // 0x140c0f1c5: mov r9, qword ptr [rbp - 0x18]
    r9 = v6912;

    // 0x140c0f1c9: mov rdi, r9
    rdi = v8100;

    // 0x140c0f1cc: xor rdi, rsi
    rdi = t324;

    // 0x140c0f1cf: imul rdi, rsi
    rdi = t325;

    // 0x140c0f1d3: mov rcx, rdi
    rcx = v8111;

    // 0x140c0f1d6: shr rcx, 0x3c
    rcx = t326;

    // 0x140c0f1da: mov rax, rdi
    rax = v8111;

    // 0x140c0f1dd: shr rax, 0x20
    rax = t327;

    // 0x140c0f1e1: shr rax, cl
    rax = t328;

    // 0x140c0f1e4: xor rax, rdi
    rax = t329;

    // 0x140c0f1f1: mov r14, r9
    r14 = v8100;

    // 0x140c0f1f4: mov rbx, r9
    rbx = v8100;

    // 0x140c0f1f7: xor r14, r10
    r14 = t330;

    // 0x140c0f1fa: imul r14, r10
    r14 = t331;

    // 0x140c0f1fe: mov rcx, r14
    rcx = v8160;

    // 0x140c0f201: shr rcx, 0x3c
    rcx = t332;

    // 0x140c0f205: mov rdi, r14
    rdi = v8160;

    // 0x140c0f208: shr rdi, 0x20
    rdi = t333;

    // 0x140c0f20c: shr rdi, cl
    rdi = t334;

    // 0x140c0f20f: imul rax, rsi
    rax = t335;

    // 0x140c0f213: xor rdi, r14
    rdi = t336;

    // 0x140c0f216: imul rdi, r10
    rdi = t337;

    // 0x140c0f21a: xor rdi, rax
    rdi = t338;

    // 0x140c0f227: mov r10, r9
    r10 = v8100;

    // 0x140c0f22a: xor r10, rsi
    r10 = t339;

    // 0x140c0f22d: imul r10, rsi
    r10 = t340;

    // 0x140c0f231: mov rcx, r10
    rcx = v8222;

    // 0x140c0f234: shr rcx, 0x3c
    rcx = t341;

    // 0x140c0f238: mov r14, r10
    r14 = v8222;

    // 0x140c0f23b: shr r14, 0x20
    r14 = t342;

    // 0x140c0f23f: shr r14, cl
    r14 = t343;

    // 0x140c0f24c: xor rcx, rdi
    rcx = t344;

    // 0x140c0f24f: xor r14, r10
    r14 = t345;

    // 0x140c0f252: imul r14, rsi
    r14 = t346;

    // 0x140c0f256: xor r14, rax
    r14 = t347;

    // 0x140c0f263: xor rsi, r14
    rsi = t348;

    // 0x140c0f266: mov edi, r13d
    rdi = t349;

    // 0x140c0f269: and dil, dl
    rdi = t350;

    // 0x140c0f276: sub r9, r12
    r9 = t351;

    // 0x140c0f279: movzx edi, dil
    rdi = t352;

    // 0x140c0f281: imul r9, rdi
    r9 = t353;

    // 0x140c0f285: mov r10, r9
    r10 = v8322;

    // 0x140c0f288: or rsi, rcx
    rsi = t354;

    // 0x140c0f28b: sete sil
    rsi = t355;

    // 0x140c0f299: mov r14, rbx
    r14 = v8151;

    // 0x140c0f29c: xor r14, rdi
    r14 = t356;

    // 0x140c0f29f: imul r14, rdi
    r14 = t357;

    // 0x140c0f2a3: mov rcx, r14
    rcx = v8348;

    // 0x140c0f2a6: shr rcx, 0x3c
    rcx = t358;

    // 0x140c0f2aa: mov r15, r14
    r15 = v8348;

    // 0x140c0f2ad: shr r15, 0x20
    r15 = t359;

    // 0x140c0f2b1: shr r15, cl
    r15 = t360;

    // 0x140c0f2be: mov r9, qword ptr [rbp - 0x40]
    r9 = v7226;

    // 0x140c0f2c6: xor r15, r14
    r15 = t361;

    // 0x140c0f2c9: imul r15, rdi
    r15 = t362;

    // 0x140c0f2cd: and sil, dl
    rsi = t363;

    // 0x140c0f2d0: xor r15, rax
    r15 = t364;

    // 0x140c0f2e5: sete dl
    rdx = t365;

    // 0x140c0f2e8: movzx ecx, sil
    rcx = t366;

    // 0x140c0f2ec: and edx, ecx
    rdx = t367;

    // 0x140c0f2ee: mov r8, rdx
    r8 = v8436;

    // 0x140c0f2ff: mov rsi, rbx
    rsi = v8151;

    // 0x140c0f302: xor rsi, rdx
    rsi = t368;

    // 0x140c0f305: imul rsi, rdx
    rsi = t369;

    // 0x140c0f309: mov rcx, rsi
    rcx = v8467;

    // 0x140c0f30c: shr rcx, 0x3c
    rcx = t370;

    // 0x140c0f310: mov rdi, rsi
    rdi = v8467;

    // 0x140c0f313: shr rdi, 0x20
    rdi = t371;

    // 0x140c0f317: shr rdi, cl
    rdi = t372;

    // 0x140c0f31a: xor rdi, rsi
    rdi = t373;

    // 0x140c0f31d: imul rdi, rdx
    rdi = t374;

    // 0x140c0f321: xor rdi, rax
    rdi = t375;

    // 0x140c0f324: sub rdi, r12
    rdi = t376;

    // 0x140c0f327: mov r15, r10
    r15 = v8326;

    // 0x140c0f32e: sub rdi, r10
    rdi = t377;

    // 0x140c0f33b: add r10, rdi
    r10 = t378;

    // 0x140c0f33e: imul r10, r8
    r10 = t379;

    // 0x140c0f353: seta r11b
    r11 = t380;

    // 0x140c0f361: mov rsi, rbx
    rsi = v8151;

    // 0x140c0f364: xor rsi, rax
    rsi = t381;

    // 0x140c0f367: imul rsi, rax
    rsi = t382;

    // 0x140c0f36b: mov rcx, rsi
    rcx = v8591;

    // 0x140c0f36e: shr rcx, 0x3c
    rcx = t383;

    // 0x140c0f372: mov rdx, rsi
    rdx = v8591;

    // 0x140c0f375: shr rdx, 0x20
    rdx = t384;

    // 0x140c0f379: shr rdx, cl
    rdx = t385;

    // 0x140c0f386: mov rdi, qword ptr [rbp - 8]
    rdi = v7079;

    // 0x140c0f38a: mov r8, qword ptr [rbp - 0x68]
    r8 = v7109;

    // 0x140c0f392: xor rdx, rsi
    rdx = t386;

    // 0x140c0f395: imul rdx, rax
    rdx = t387;

    // 0x140c0f3a3: mov r8, rbx
    r8 = v8151;

    // 0x140c0f3a6: mov rsi, rbx
    rsi = v8151;

    // 0x140c0f3a9: xor rsi, rax
    rsi = t388;

    // 0x140c0f3ac: imul rsi, rax
    rsi = t389;

    // 0x140c0f3b0: mov rcx, rsi
    rcx = v8661;

    // 0x140c0f3b3: shr rcx, 0x3c
    rcx = t390;

    // 0x140c0f3b7: mov rdi, rsi
    rdi = v8661;

    // 0x140c0f3ba: shr rdi, 0x20
    rdi = t391;

    // 0x140c0f3be: shr rdi, cl
    rdi = t392;

    // 0x140c0f3c1: xor rdi, rsi
    rdi = t393;

    // 0x140c0f3c4: imul rdi, rax
    rdi = t394;

    // 0x140c0f3c8: xor rdi, rdx
    rdi = t395;

    // 0x140c0f3d5: xor rbx, rdi
    rbx = t396;

    // 0x140c0f3e2: mov rsi, r8
    rsi = v8650;

    // 0x140c0f3e5: xor rsi, rax
    rsi = t397;

    // 0x140c0f3e8: imul rsi, rax
    rsi = t398;

    // 0x140c0f3ec: mov rcx, rsi
    rcx = v8728;

    // 0x140c0f3ef: shr rcx, 0x3c
    rcx = t399;

    // 0x140c0f3f3: mov rdi, rsi
    rdi = v8728;

    // 0x140c0f3f6: shr rdi, 0x20
    rdi = t400;

    // 0x140c0f3fa: shr rdi, cl
    rdi = t401;

    // 0x140c0f3fd: xor rdi, rsi
    rdi = t402;

    // 0x140c0f400: imul rdi, rax
    rdi = t403;

    // 0x140c0f404: xor rdi, rdx
    rdi = t404;

    // 0x140c0f411: xor rax, rdi
    rax = t405;

    // 0x140c0f414: mov ecx, r13d
    rcx = t406;

    // 0x140c0f417: and cl, r11b
    rcx = t407;

    // 0x140c0f41a: lea rsi, [r15 + r10]
    rsi = t408;

    // 0x140c0f41e: add rsi, r12
    rsi = t409;

    // 0x140c0f42b: sub rdi, rsi
    rdi = t410;

    // 0x140c0f42e: movzx ecx, cl
    rcx = t411;

    // 0x140c0f435: imul rdi, rcx
    rdi = t412;

    // 0x140c0f439: or rax, rbx
    rax = t413;

    // 0x140c0f43c: sete bl
    rbx = t414;

    // 0x140c0f449: mov rax, r8
    rax = v8650;

    // 0x140c0f44c: xor rax, r9
    rax = t415;

    // 0x140c0f44f: imul rax, r9
    rax = t416;

    // 0x140c0f453: mov rcx, rax
    rcx = v8853;

    // 0x140c0f456: shr rcx, 0x3c
    rcx = t417;

    // 0x140c0f45a: mov r13, rax
    r13 = v8853;

    // 0x140c0f45d: shr r13, 0x20
    r13 = t418;

    // 0x140c0f461: shr r13, cl
    r13 = t419;

    // 0x140c0f46e: mov r14, qword ptr [rbp - 0x10]
    r14 = v7167;

    // 0x140c0f472: mov r15, qword ptr [rbp - 0x88]
    r15 = v7205;

    // 0x140c0f47d: xor r13, rax
    r13 = t420;

    // 0x140c0f480: imul r13, r9
    r13 = t421;

    // 0x140c0f484: and bl, r11b
    rbx = t422;

    // 0x140c0f487: xor r13, rdx
    r13 = t423;

    // 0x140c0f49a: sete r15b
    r15 = t424;

    // 0x140c0f49e: movzx eax, bl
    rax = t425;

    // 0x140c0f4a1: and r15d, eax
    r15 = t426;

    // 0x140c0f4ae: xor r8, r9
    r8 = t427;

    // 0x140c0f4b1: imul r8, r9
    r8 = t428;

    // 0x140c0f4b5: mov rcx, r8
    rcx = v8964;

    // 0x140c0f4b8: shr rcx, 0x3c
    rcx = t429;

    // 0x140c0f4bc: mov rax, r8
    rax = v8964;

    // 0x140c0f4bf: shr rax, 0x20
    rax = t430;

    // 0x140c0f4c3: shr rax, cl
    rax = t431;

    // 0x140c0f4c6: xor rax, r8
    rax = t432;

    // 0x140c0f4c9: imul rax, r9
    rax = t433;

    // 0x140c0f4cd: xor rax, rdx
    rax = t434;

    // 0x140c0f4d0: mov rcx, rax
    rcx = v9004;

    // 0x140c0f4d3: sub rcx, r12
    rcx = t435;

    // 0x140c0f4d6: sub rcx, qword ptr [rbp - 0x50]
    rcx = t436;

    // 0x140c0f4da: sub rcx, r10
    rcx = t437;

    // 0x140c0f4dd: sub rcx, rdi
    rcx = t438;

    // 0x140c0f4ea: add r8, rcx
    r8 = t439;

    // 0x140c0f4ed: add rsi, qword ptr [rbp - 0x48]
    rsi = t440;

    // 0x140c0f4f1: add rsi, rdi
    rsi = t441;

    // 0x140c0f4fe: add rcx, rsi
    rcx = t442;

    // 0x140c0f501: imul r8, r15
    r8 = t443;

    // 0x140c0f505: add rcx, r8
    rcx = t444;

    // 0x140c0f508: mov r10, rcx
    r10 = v9085;

    // 0x140c0f50f: mov r13, qword ptr [rbp - 0x90]
    r13 = v6770;

    // 0x140c0f516: mov rsi, r13
    rsi = v9106;

    // 0x140c0f519: shr rsi, 0x26
    rsi = t445;

    // 0x140c0f522: mov ebx, esi
    rbx = t446;

    // 0x140c0f524: or ebx, edi
    rbx = t447;

    // 0x140c0f526: lea r8, [r13 - 1]
    r8 = t448;

    // 0x140c0f534: and r8, r9
    r8 = t449;

    // 0x140c0f53c: setne cl
    rcx = t450;

    // 0x140c0f53f: add ecx, esi
    rcx = t451;

    // 0x140c0f541: and r9, r13
    r9 = t452;

    // 0x140c0f547: sbb ecx, ebx
    rcx = t453;

    // 0x140c0f549: add ecx, edi
    rcx = t454;

    // 0x140c0f54b: shl rcx, 0x26
    rcx = t455;

    // 0x140c0f54f: or rcx, r9
    rcx = t456;

    // 0x140c0f55c: add rsi, qword ptr [rbp - 0x58]
    rsi = t457;

    // 0x140c0f560: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7999;

    // 0x140c0f564: imul rsi, rdx
    rsi = t458;

    // 0x140c0f56d: sub rdi, rsi
    rdi = t459;

    // 0x140c0f570: mov r9, qword ptr [rbp - 8]
    r9 = v8816;

    // 0x140c0f574: imul rdi, r9
    rdi = t460;

    // 0x140c0f578: sub rax, rsi
    rax = t461;

    // 0x140c0f57b: sub rax, rdi
    rax = t462;

    // 0x140c0f588: add r8, rax
    r8 = t463;

    // 0x140c0f58b: imul r8, r15
    r8 = t464;

    // 0x140c0f58f: mov rbx, r15
    rbx = v8948;

    // 0x140c0f592: or rbx, r9
    rbx = t465;

    // 0x140c0f595: mov rax, qword ptr [rbp - 0x38]
    rax = v7820;

    // 0x140c0f599: or rax, qword ptr [rbp - 0x30]
    rax = t466;

    // 0x140c0f59d: or rax, qword ptr [rbp - 0x80]
    rax = t467;

    // 0x140c0f5a1: mov r9, r13
    r9 = v9106;

    // 0x140c0f5a4: sub r9, rcx
    r9 = t468;

    // 0x140c0f5a7: or rax, qword ptr [rbp - 0x20]
    rax = t469;

    // 0x140c0f5ab: or rax, rbx
    rax = t470;

    // 0x140c0f5ae: or rax, rdx
    rax = t471;

    // 0x140c0f5b1: imul r9, rax
    r9 = t472;

    // 0x140c0f5b5: add r9, rcx
    r9 = t473;

    // 0x140c0f5b8: mov r14, qword ptr [rbp - 0x70]
    r14 = v6652;

    // 0x140c0f5cd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6813;

    // 0x140c0f5d1: xor r11, rcx
    r11 = t474;

    // 0x140c0f5de: xor r9, rcx
    r9 = t475;

    // 0x140c0f5eb: xor r10, rcx
    r10 = t476;

    // 0x140c0f5ee: xor cl, 0x74
    rcx = t477;

    // 0x140c0f5f1: add cl, 0xc6
    rcx = t478;

    // 0x140c0f5f4: shr r13, cl
    r13 = t479;

    // 0x140c0f5f7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7226;

    // 0x140c0f5fb: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6783;

    // 0x140c0f602: sub rcx, r12
    rcx = t480;

    // 0x140c0f605: imul rcx, rax
    rcx = t481;

    // 0x140c0f609: add rcx, r12
    rcx = t482;

    // 0x140c0f60c: mov r15, rcx
    r15 = v9435;

    // 0x140c0f60f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6912;

    // 0x140c0f613: sub rdx, r12
    rdx = t483;

    // 0x140c0f616: imul rdx, rax
    rdx = t484;

    // 0x140c0f61a: add rdx, r12
    rdx = t485;

    // 0x140c0f61d: mov rcx, r12
    rcx = v9421;

    // 0x140c0f620: sub rcx, r13
    rcx = t486;

    // 0x140c0f623: imul rcx, rax
    rcx = t487;

    // 0x140c0f627: add rcx, r13
    rcx = t488;

    // 0x140c0f63c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6925;

    // 0x140c0f640: sub rdx, r11
    rdx = t489;

    // 0x140c0f64d: add rcx, rdx
    rcx = t490;

    // 0x140c0f650: imul rcx, rax
    rcx = t491;

    // 0x140c0f65e: add rax, r11
    rax = t492;

    // 0x140c0f661: add rax, rcx
    rax = t493;

    // 0x140c0f66b: sub r10, r9
    r10 = t494;

    // 0x140c0f678: add rax, r10
    rax = t495;

    // 0x140c0f685: add rcx, r9
    rcx = t496;

    // 0x140c0f688: imul rax, rbx
    rax = t497;

    // 0x140c0f68c: add rcx, rax
    rcx = t498;

    // 0x140c0f696: mov r9, qword ptr [rbp - 0x98]
    r9 = v6798;

    // 0x140c0f69d: mov rax, qword ptr [rbp - 0x48]
    rax = v6757;

    // 0x140c0f6a1: add rax, r9
    rax = t499;

    // 0x140c0f6a4: add rax, rsi
    rax = t500;

    // 0x140c0f6a7: add rax, rdi
    rax = t501;

    // 0x140c0f6aa: mov rcx, rax
    rcx = v9646;

    // 0x140c0f6b7: add rax, rcx
    rax = t502;

    // 0x140c0f6ba: add rax, r8
    rax = t503;

    // 0x140c0f6c4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7999;

    // 0x140c0f6c8: or rcx, qword ptr [rbp - 0x38]
    rcx = t504;

    // 0x140c0f6cc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8436;

    // 0x140c0f6d0: or rsi, qword ptr [rbp - 0x30]
    rsi = t505;

    // 0x140c0f6de: imul rax, rcx
    rax = t506;

    // 0x140c0f6f3: imul rdx, rcx
    rdx = t507;

    // 0x140c0f701: add rcx, rdx
    rcx = t508;

    // 0x140c0f704: imul rcx, rsi
    rcx = t509;

    // 0x140c0f708: sub rdx, rcx
    rdx = t510;

    // 0x140c0f715: add rsi, rdx
    rsi = t511;

    // 0x140c0f718: imul rsi, rbx
    rsi = t512;

    // 0x140c0f71c: add rax, r9
    rax = t513;

    // 0x140c0f71f: add rax, rcx
    rax = t514;

    // 0x140c0f722: add rax, rsi
    rax = t515;

    // 0x140c0f72f: add rcx, rax
    rcx = t516;

    // 0x140c0f732: add rcx, qword ptr [rbp - 0x10]
    rcx = t517;

    // 0x140c0f736: mov r12, r14
    r12 = v9344;

    // 0x140c0f740: pop rbp
    rbp = v5831;

    // 0x14048a536: mov rsp, r12
    rsp = v9801;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9336;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9481;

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
    r9 = v9443;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9459;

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
    rdx = v9556;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048a546: ret
    rsp = 0x7fff001ff050;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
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
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t567;
    *(uint8_t*)0x7fff001fef46 = t568;
    *(uint8_t*)0x7fff001fef45 = t569;
    *(uint8_t*)0x7fff001fef44 = t570;
    *(uint8_t*)0x7fff001fef43 = t571;
    *(uint8_t*)0x7fff001fef42 = t572;
    *(uint8_t*)0x7fff001fef41 = t573;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t588;
    *(uint8_t*)0x7fff001fef9e = t589;
    *(uint8_t*)0x7fff001fef9d = t590;
    *(uint8_t*)0x7fff001fef9c = t591;
    *(uint8_t*)0x7fff001fef9b = t592;
    *(uint8_t*)0x7fff001fef9a = t593;
    *(uint8_t*)0x7fff001fef99 = t594;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14046a7b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140183986: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140183997: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c0ed2d: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0ed3c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140c0ed45: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t602;
    *(uint8_t*)0x7fff001feda6 = t603;
    *(uint8_t*)0x7fff001feda5 = t604;
    *(uint8_t*)0x7fff001feda4 = t605;
    *(uint8_t*)0x7fff001feda3 = t606;
    *(uint8_t*)0x7fff001feda2 = t607;
    *(uint8_t*)0x7fff001feda1 = t608;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x140c0ed51: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t609;
    *(uint8_t*)0x7fff001fed96 = t610;
    *(uint8_t*)0x7fff001fed95 = t611;
    *(uint8_t*)0x7fff001fed94 = t612;
    *(uint8_t*)0x7fff001fed93 = t613;
    *(uint8_t*)0x7fff001fed92 = t614;
    *(uint8_t*)0x7fff001fed91 = t615;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140c0ed68: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x140c0ed98: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x87de29ea87371a9c;

    // 0x140c0ede7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2947;

    // 0x140c0edfd: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed88 = v2939;

    // 0x140c0ee7f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3114;

    // 0x140c0ee9d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3144;

    // 0x140c0eec8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x140c0eee9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x72;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0xf2;
    *(uint8_t*)0x7fff001fedab = 0x7;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0xfc;
    *(uint64_t*)0x7fff001feda8 = v3240;

    // 0x140c0efa4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t616;
    *(uint8_t*)0x7fff001fedf6 = t617;
    *(uint8_t*)0x7fff001fedf5 = t618;
    *(uint8_t*)0x7fff001fedf4 = t619;
    *(uint8_t*)0x7fff001fedf3 = t620;
    *(uint8_t*)0x7fff001fedf2 = t621;
    *(uint8_t*)0x7fff001fedf1 = t622;
    *(uint64_t*)0x7fff001fedf0 = v3261;

    // 0x140c0f00d: mov dword ptr [rcx + rsi], r15d
    *(uint8_t*)0x7fff001fed8b = t623;
    *(uint8_t*)0x7fff001fed8a = t624;
    *(uint8_t*)0x7fff001fed89 = t625;
    *(uint32_t*)0x7fff001fed88 = t626;

    // 0x140c0f027: cmp r14, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x140c0f052: and eax, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x140c0f055: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t629;
    *(uint8_t*)0x7fff001fedb6 = t630;
    *(uint8_t*)0x7fff001fedb5 = t631;
    *(uint8_t*)0x7fff001fedb4 = t632;
    *(uint8_t*)0x7fff001fedb3 = t633;
    *(uint8_t*)0x7fff001fedb2 = t634;
    *(uint8_t*)0x7fff001fedb1 = t635;
    *(uint64_t*)0x7fff001fedb0 = v3666;

    // 0x140c0f0f3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3852;

    // 0x140c0f112: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t636;
    *(uint8_t*)0x7fff001fedbe = t637;
    *(uint8_t*)0x7fff001fedbd = t638;
    *(uint8_t*)0x7fff001fedbc = t639;
    *(uint8_t*)0x7fff001fedbb = t623;
    *(uint8_t*)0x7fff001fedba = t624;
    *(uint8_t*)0x7fff001fedb9 = t625;
    *(uint64_t*)0x7fff001fedb8 = v2960;

    // 0x140c0f144: cmp r11, rax
    *(bytes<0>*)<sym> = t640;

    // 0x140c0f168: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140c0f176: movzx ecx, r9b
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x140c0f17a: and ebx, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x140c0f17c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t644;
    *(uint8_t*)0x7fff001fee0e = t645;
    *(uint8_t*)0x7fff001fee0d = t646;
    *(uint8_t*)0x7fff001fee0c = t647;
    *(uint8_t*)0x7fff001fee0b = t648;
    *(uint8_t*)0x7fff001fee0a = t649;
    *(uint8_t*)0x7fff001fee09 = t650;
    *(uint64_t*)0x7fff001fee08 = v4031;

    // 0x140c0f18a: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t651;
    *(uint8_t*)0x7fff001fedde = t652;
    *(uint8_t*)0x7fff001feddd = t653;
    *(uint8_t*)0x7fff001feddc = t654;
    *(uint8_t*)0x7fff001feddb = t655;
    *(uint8_t*)0x7fff001fedda = t656;
    *(uint8_t*)0x7fff001fedd9 = t657;
    *(uint64_t*)0x7fff001fedd8 = v4060;

    // 0x140c0f1b2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4883e836a9f3e400;

    // 0x140c0f27d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4338;

    // 0x140c0f2c2: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fed8f = t658;
    *(uint8_t*)0x7fff001fed8e = t659;
    *(uint8_t*)0x7fff001fed8d = t660;
    *(uint8_t*)0x7fff001fed8c = t661;
    *(uint8_t*)0x7fff001fed8b = t662;
    *(uint8_t*)0x7fff001fed8a = t663;
    *(uint8_t*)0x7fff001fed89 = t664;
    *(uint64_t*)0x7fff001fed88 = v4408;

    // 0x140c0f2dd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2029e59392c261b7;

    // 0x140c0f2f1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4462;

    // 0x140c0f32a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t665;
    *(uint8_t*)0x7fff001fede6 = t666;
    *(uint8_t*)0x7fff001fede5 = t667;
    *(uint8_t*)0x7fff001fede4 = t668;
    *(uint8_t*)0x7fff001fede3 = t669;
    *(uint8_t*)0x7fff001fede2 = t670;
    *(uint8_t*)0x7fff001fede1 = t671;
    *(uint64_t*)0x7fff001fede0 = v4355;

    // 0x140c0f34c: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x140c0f350: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbf9b769930ad69a;

    // 0x140c0f38e: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fed88 = v4650;

    // 0x140c0f431: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4839;

    // 0x140c0f479: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001fed8f = 0x72;
    *(uint8_t*)0x7fff001fed8e = 0xf9;
    *(uint8_t*)0x7fff001fed8d = 0xbd;
    *(uint8_t*)0x7fff001fed8c = 0xf2;
    *(uint8_t*)0x7fff001fed8b = 0x7;
    *(uint8_t*)0x7fff001fed8a = 0xc6;
    *(uint8_t*)0x7fff001fed89 = 0xfc;
    *(uint64_t*)0x7fff001fed88 = v4909;

    // 0x140c0f497: cmp r13, rax
    *(bytes<0>*)<sym> = 0x48d3b714730b6050;

    // 0x140c0f50b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t672;
    *(uint8_t*)0x7fff001fee26 = t673;
    *(uint8_t*)0x7fff001fee25 = t674;
    *(uint8_t*)0x7fff001fee24 = t675;
    *(uint8_t*)0x7fff001fee23 = t676;
    *(uint8_t*)0x7fff001fee22 = t677;
    *(uint8_t*)0x7fff001fee21 = t678;
    *(uint64_t*)0x7fff001fee20 = v5105;

    // 0x140c0f522: mov ebx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x140c0f524: or ebx, edi
    *(bytes<0>*)<sym> = t680;

    // 0x140c0f539: cmp r8, r9
    *(bytes<0>*)<sym> = t681;

    // 0x140c0f53f: add ecx, esi
    *(bytes<0>*)<sym> = t682;

    // 0x140c0f544: cmp r8, r9
    *(bytes<0>*)<sym> = t683;

    // 0x140c0f547: sbb ecx, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x140c0f549: add ecx, edi
    *(bytes<0>*)<sym> = t685;

    // 0x140c0f5bc: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = t686;
    *(uint8_t*)0x7fff001fee46 = t687;
    *(uint8_t*)0x7fff001fee45 = t688;
    *(uint8_t*)0x7fff001fee44 = t689;
    *(uint8_t*)0x7fff001fee43 = t690;
    *(uint8_t*)0x7fff001fee42 = t691;
    *(uint8_t*)0x7fff001fee41 = t692;
    *(uint64_t*)0x7fff001fee40 = v5113;

    // 0x140c0f5bf: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t693;
    *(uint8_t*)0x7fff001fee4e = t694;
    *(uint8_t*)0x7fff001fee4d = t695;
    *(uint8_t*)0x7fff001fee4c = t696;
    *(uint8_t*)0x7fff001fee4b = t697;
    *(uint8_t*)0x7fff001fee4a = t698;
    *(uint8_t*)0x7fff001fee49 = t699;
    *(uint64_t*)0x7fff001fee48 = v5356;

    // 0x140c0f62a: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t700;
    *(uint8_t*)0x7fff001fee76 = t701;
    *(uint8_t*)0x7fff001fee75 = t702;
    *(uint8_t*)0x7fff001fee74 = t703;
    *(uint8_t*)0x7fff001fee73 = t704;
    *(uint8_t*)0x7fff001fee72 = t705;
    *(uint8_t*)0x7fff001fee71 = t706;
    *(uint64_t*)0x7fff001fee70 = v5501;

    // 0x140c0f62e: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t707;
    *(uint8_t*)0x7fff001fef2e = t708;
    *(uint8_t*)0x7fff001fef2d = t709;
    *(uint8_t*)0x7fff001fef2c = t710;
    *(uint8_t*)0x7fff001fef2b = t711;
    *(uint8_t*)0x7fff001fef2a = t712;
    *(uint8_t*)0x7fff001fef29 = t713;
    *(uint64_t*)0x7fff001fef28 = v5463;

    // 0x140c0f635: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t714;
    *(uint8_t*)0x7fff001fef36 = t715;
    *(uint8_t*)0x7fff001fef35 = t716;
    *(uint8_t*)0x7fff001fef34 = t717;
    *(uint8_t*)0x7fff001fef33 = t718;
    *(uint8_t*)0x7fff001fef32 = t719;
    *(uint8_t*)0x7fff001fef31 = t720;
    *(uint64_t*)0x7fff001fef30 = v5479;

    // 0x140c0f664: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v5576;

    // 0x140c0f68f: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5627;

    // 0x140c0f6bd: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t728;
    *(uint8_t*)0x7fff001fefe6 = t729;
    *(uint8_t*)0x7fff001fefe5 = t730;
    *(uint8_t*)0x7fff001fefe4 = t731;
    *(uint8_t*)0x7fff001fefe3 = t732;
    *(uint8_t*)0x7fff001fefe2 = t733;
    *(uint8_t*)0x7fff001fefe1 = t734;
    *(uint64_t*)0x7fff001fefe0 = v5686;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5835;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t735;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v5585;
    *(uint8_t*)0x7fff001feffe = v5586;
    *(uint8_t*)0x7fff001feffd = v5587;
    *(uint8_t*)0x7fff001feffc = v5588;
    *(uint8_t*)0x7fff001feffb = v5589;
    *(uint8_t*)0x7fff001feffa = v5590;
    *(uint8_t*)0x7fff001feff9 = v5591;
    *(uint128_t*)0x7fff001feff8 = v5921;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v5982;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t737;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v6073;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t738;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v6134;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t739;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v5532;
    *(uint8_t*)0x7fff001fef7e = v5533;
    *(uint8_t*)0x7fff001fef7d = v5534;
    *(uint8_t*)0x7fff001fef7c = v5535;
    *(uint8_t*)0x7fff001fef7b = v5536;
    *(uint8_t*)0x7fff001fef7a = v5537;
    *(uint8_t*)0x7fff001fef79 = v5538;
    *(uint128_t*)0x7fff001fef78 = v6165;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v5521;
    *(uint8_t*)0x7fff001fef76 = v5522;
    *(uint8_t*)0x7fff001fef75 = v5523;
    *(uint8_t*)0x7fff001fef74 = v5524;
    *(uint8_t*)0x7fff001fef73 = v5525;
    *(uint8_t*)0x7fff001fef72 = v5526;
    *(uint8_t*)0x7fff001fef71 = v5527;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v6196;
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
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t741;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v6377;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t742;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v6468;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t743;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v5510;
    *(uint8_t*)0x7fff001feebe = v5511;
    *(uint8_t*)0x7fff001feebd = v5512;
    *(uint8_t*)0x7fff001feebc = v5513;
    *(uint8_t*)0x7fff001feebb = v5514;
    *(uint8_t*)0x7fff001feeba = v5515;
    *(uint8_t*)0x7fff001feeb9 = v5516;
    *(uint128_t*)0x7fff001feeb8 = v6529;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t744;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v5378;
    *(uint8_t*)0x7fff001fee96 = v5379;
    *(uint8_t*)0x7fff001fee95 = v5380;
    *(uint8_t*)0x7fff001fee94 = v5381;
    *(uint8_t*)0x7fff001fee93 = v5382;
    *(uint8_t*)0x7fff001fee92 = v5383;
    *(uint8_t*)0x7fff001fee91 = v5384;
    *(uint8_t*)0x7fff001fee8f = v5367;
    *(uint8_t*)0x7fff001fee8e = v5368;
    *(uint8_t*)0x7fff001fee8d = v5369;
    *(uint8_t*)0x7fff001fee8c = v5370;
    *(uint8_t*)0x7fff001fee8b = v5371;
    *(uint8_t*)0x7fff001fee8a = v5372;
    *(uint8_t*)0x7fff001fee89 = v5373;
    *(uint128_t*)0x7fff001fee88 = v6620;

    // 0x1427dde2e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t745;
    *(uint8_t*)0x7fff001fee8e = t746;
    *(uint8_t*)0x7fff001fee8d = t747;
    *(uint8_t*)0x7fff001fee8c = t748;
    *(uint8_t*)0x7fff001fee8b = t749;
    *(uint8_t*)0x7fff001fee8a = t750;
    *(uint8_t*)0x7fff001fee89 = t751;
    *(uint64_t*)0x7fff001fee88 = v6675;

    // 0x1427dde3f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t752;
    *(uint8_t*)0x7fff001ff026 = t753;
    *(uint8_t*)0x7fff001ff025 = t754;
    *(uint8_t*)0x7fff001ff024 = t755;
    *(uint8_t*)0x7fff001ff023 = t756;
    *(uint8_t*)0x7fff001ff022 = t757;
    *(uint8_t*)0x7fff001ff021 = t758;
    *(uint64_t*)0x7fff001ff020 = v6696;

    // 0x140c0ed2d: push rbp
    *(uint8_t*)0x7fff001fee77 = t759;
    *(uint8_t*)0x7fff001fee76 = t760;
    *(uint8_t*)0x7fff001fee75 = t761;
    *(uint8_t*)0x7fff001fee74 = t762;
    *(uint8_t*)0x7fff001fee73 = t763;
    *(uint8_t*)0x7fff001fee72 = t764;
    *(uint8_t*)0x7fff001fee71 = t765;
    *(uint64_t*)0x7fff001fee70 = v5831;

    // 0x140c0ed3c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee2f = t766;
    *(uint8_t*)0x7fff001fee2e = t767;
    *(uint8_t*)0x7fff001fee2d = t768;
    *(uint8_t*)0x7fff001fee2c = t769;
    *(uint8_t*)0x7fff001fee2b = t770;
    *(uint8_t*)0x7fff001fee2a = t771;
    *(uint8_t*)0x7fff001fee29 = t772;
    *(uint64_t*)0x7fff001fee28 = v6757;

    // 0x140c0ed45: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fede7 = t773;
    *(uint8_t*)0x7fff001fede6 = t774;
    *(uint8_t*)0x7fff001fede5 = t775;
    *(uint8_t*)0x7fff001fede4 = t776;
    *(uint8_t*)0x7fff001fede3 = t777;
    *(uint8_t*)0x7fff001fede2 = t778;
    *(uint8_t*)0x7fff001fede1 = t779;
    *(uint64_t*)0x7fff001fede0 = v6770;

    // 0x140c0ed51: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedd7 = t780;
    *(uint8_t*)0x7fff001fedd6 = t781;
    *(uint8_t*)0x7fff001fedd5 = t782;
    *(uint8_t*)0x7fff001fedd4 = t783;
    *(uint8_t*)0x7fff001fedd3 = t784;
    *(uint8_t*)0x7fff001fedd2 = t785;
    *(uint8_t*)0x7fff001fedd1 = t786;
    *(uint64_t*)0x7fff001fedd0 = v6783;

    // 0x140c0ed68: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v6798;

    // 0x140c0ed98: cmp r13, rdx
    *(bytes<0>*)<sym> = t787;

    // 0x140c0ede7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t788;
    *(uint8_t*)0x7fff001fee5e = t789;
    *(uint8_t*)0x7fff001fee5d = t790;
    *(uint8_t*)0x7fff001fee5c = t791;
    *(uint8_t*)0x7fff001fee5b = t792;
    *(uint8_t*)0x7fff001fee5a = t793;
    *(uint8_t*)0x7fff001fee59 = t794;
    *(uint64_t*)0x7fff001fee58 = v6912;

    // 0x140c0edfd: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fedcf = t795;
    *(uint8_t*)0x7fff001fedce = t796;
    *(uint8_t*)0x7fff001fedcd = t797;
    *(uint8_t*)0x7fff001fedcc = t798;
    *(uint8_t*)0x7fff001fedcb = t799;
    *(uint8_t*)0x7fff001fedca = t800;
    *(uint8_t*)0x7fff001fedc9 = t801;
    *(uint64_t*)0x7fff001fedc8 = v6904;

    // 0x140c0ee7f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee6f = t802;
    *(uint8_t*)0x7fff001fee6e = t803;
    *(uint8_t*)0x7fff001fee6d = t804;
    *(uint8_t*)0x7fff001fee6c = t805;
    *(uint8_t*)0x7fff001fee6b = t806;
    *(uint8_t*)0x7fff001fee6a = t807;
    *(uint8_t*)0x7fff001fee69 = t808;
    *(uint64_t*)0x7fff001fee68 = v7079;

    // 0x140c0ee9d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee0f = t809;
    *(uint8_t*)0x7fff001fee0e = t810;
    *(uint8_t*)0x7fff001fee0d = t811;
    *(uint8_t*)0x7fff001fee0c = t812;
    *(uint8_t*)0x7fff001fee0b = t813;
    *(uint8_t*)0x7fff001fee0a = t814;
    *(uint8_t*)0x7fff001fee09 = t815;
    *(uint64_t*)0x7fff001fee08 = v7109;

    // 0x140c0eec8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee67 = t816;
    *(uint8_t*)0x7fff001fee66 = t817;
    *(uint8_t*)0x7fff001fee65 = t818;
    *(uint8_t*)0x7fff001fee64 = t819;
    *(uint8_t*)0x7fff001fee63 = t820;
    *(uint8_t*)0x7fff001fee62 = t821;
    *(uint8_t*)0x7fff001fee61 = t822;
    *(uint64_t*)0x7fff001fee60 = v7167;

    // 0x140c0eee9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedef = t823;
    *(uint8_t*)0x7fff001fedee = t824;
    *(uint8_t*)0x7fff001feded = t825;
    *(uint8_t*)0x7fff001fedec = t826;
    *(uint8_t*)0x7fff001fedeb = t827;
    *(uint8_t*)0x7fff001fedea = t828;
    *(uint8_t*)0x7fff001fede9 = t829;
    *(uint64_t*)0x7fff001fede8 = v7205;

    // 0x140c0efa4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee37 = t830;
    *(uint8_t*)0x7fff001fee36 = t831;
    *(uint8_t*)0x7fff001fee35 = t832;
    *(uint8_t*)0x7fff001fee34 = t833;
    *(uint8_t*)0x7fff001fee33 = t834;
    *(uint8_t*)0x7fff001fee32 = t835;
    *(uint8_t*)0x7fff001fee31 = t836;
    *(uint64_t*)0x7fff001fee30 = v7226;

    // 0x140c0f00d: mov dword ptr [rcx + rsi], r15d
    *(uint8_t*)0x7fff001fedcb = t837;
    *(uint8_t*)0x7fff001fedca = t838;
    *(uint8_t*)0x7fff001fedc9 = t839;
    *(uint32_t*)0x7fff001fedc8 = t840;

    // 0x140c0f027: cmp r14, rcx
    *(bytes<0>*)<sym> = t841;

    // 0x140c0f052: and eax, r9d
    *(bytes<0>*)<sym> = t842;

    // 0x140c0f055: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedf7 = t843;
    *(uint8_t*)0x7fff001fedf6 = t844;
    *(uint8_t*)0x7fff001fedf5 = t845;
    *(uint8_t*)0x7fff001fedf4 = t846;
    *(uint8_t*)0x7fff001fedf3 = t847;
    *(uint8_t*)0x7fff001fedf2 = t848;
    *(uint8_t*)0x7fff001fedf1 = t849;
    *(uint64_t*)0x7fff001fedf0 = v7631;

    // 0x140c0f0dc: mov r10d, ebx
    *(bytes<0>*)<sym> = t850;

    // 0x140c0f0ef: movzx eax, r10b
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x140c0f0f3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee3f = t853;
    *(uint8_t*)0x7fff001fee3e = t854;
    *(uint8_t*)0x7fff001fee3d = t855;
    *(uint8_t*)0x7fff001fee3c = t856;
    *(uint8_t*)0x7fff001fee3b = t857;
    *(uint8_t*)0x7fff001fee3a = t858;
    *(uint8_t*)0x7fff001fee39 = t859;
    *(uint64_t*)0x7fff001fee38 = v7820;

    // 0x140c0f112: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedff = t860;
    *(uint8_t*)0x7fff001fedfe = t861;
    *(uint8_t*)0x7fff001fedfd = t862;
    *(uint8_t*)0x7fff001fedfc = t863;
    *(uint8_t*)0x7fff001fedfb = t837;
    *(uint8_t*)0x7fff001fedfa = t838;
    *(uint8_t*)0x7fff001fedf9 = t839;
    *(uint64_t*)0x7fff001fedf8 = v6925;

    // 0x140c0f144: cmp r11, rax
    *(bytes<0>*)<sym> = t864;

    // 0x140c0f168: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v6652;

    // 0x140c0f176: movzx ecx, r9b
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x140c0f17a: and ebx, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x140c0f17c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee4f = t868;
    *(uint8_t*)0x7fff001fee4e = t869;
    *(uint8_t*)0x7fff001fee4d = t870;
    *(uint8_t*)0x7fff001fee4c = t871;
    *(uint8_t*)0x7fff001fee4b = t872;
    *(uint8_t*)0x7fff001fee4a = t873;
    *(uint8_t*)0x7fff001fee49 = t874;
    *(uint64_t*)0x7fff001fee48 = v7999;

    // 0x140c0f18a: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee1f = t875;
    *(uint8_t*)0x7fff001fee1e = t876;
    *(uint8_t*)0x7fff001fee1d = t877;
    *(uint8_t*)0x7fff001fee1c = t878;
    *(uint8_t*)0x7fff001fee1b = t879;
    *(uint8_t*)0x7fff001fee1a = t880;
    *(uint8_t*)0x7fff001fee19 = t881;
    *(uint64_t*)0x7fff001fee18 = v8028;

    // 0x140c0f1b2: cmp r13, rax
    *(bytes<0>*)<sym> = t882;

    // 0x140c0f266: mov edi, r13d
    *(bytes<0>*)<sym> = t883;

    // 0x140c0f279: movzx edi, dil
    *(bytes<0>*)<sym> = t884;
    *(bytes<0>*)<sym> = t885;

    // 0x140c0f27d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee47 = t886;
    *(uint8_t*)0x7fff001fee46 = t887;
    *(uint8_t*)0x7fff001fee45 = t888;
    *(uint8_t*)0x7fff001fee44 = t889;
    *(uint8_t*)0x7fff001fee43 = t890;
    *(uint8_t*)0x7fff001fee42 = t891;
    *(uint8_t*)0x7fff001fee41 = t892;
    *(uint64_t*)0x7fff001fee40 = v8309;

    // 0x140c0f2c2: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001fedcf = t893;
    *(uint8_t*)0x7fff001fedce = t894;
    *(uint8_t*)0x7fff001fedcd = t895;
    *(uint8_t*)0x7fff001fedcc = t896;
    *(uint8_t*)0x7fff001fedcb = t897;
    *(uint8_t*)0x7fff001fedca = t898;
    *(uint8_t*)0x7fff001fedc9 = t899;
    *(uint64_t*)0x7fff001fedc8 = v8379;

    // 0x140c0f2dd: cmp r15, rcx
    *(bytes<0>*)<sym> = t900;

    // 0x140c0f2e8: movzx ecx, sil
    *(bytes<0>*)<sym> = t901;
    *(bytes<0>*)<sym> = t902;

    // 0x140c0f2ec: and edx, ecx
    *(bytes<0>*)<sym> = t903;

    // 0x140c0f2f1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee57 = t904;
    *(uint8_t*)0x7fff001fee56 = t905;
    *(uint8_t*)0x7fff001fee55 = t906;
    *(uint8_t*)0x7fff001fee54 = t907;
    *(uint8_t*)0x7fff001fee53 = t908;
    *(uint8_t*)0x7fff001fee52 = t909;
    *(uint8_t*)0x7fff001fee51 = t910;
    *(uint64_t*)0x7fff001fee50 = v8436;

    // 0x140c0f32a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee27 = t911;
    *(uint8_t*)0x7fff001fee26 = t912;
    *(uint8_t*)0x7fff001fee25 = t913;
    *(uint8_t*)0x7fff001fee24 = t914;
    *(uint8_t*)0x7fff001fee23 = t915;
    *(uint8_t*)0x7fff001fee22 = t916;
    *(uint8_t*)0x7fff001fee21 = t917;
    *(uint64_t*)0x7fff001fee20 = v8326;

    // 0x140c0f34c: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee17 = t918;
    *(uint8_t*)0x7fff001fee16 = t919;
    *(uint8_t*)0x7fff001fee15 = t920;
    *(uint8_t*)0x7fff001fee14 = t921;
    *(uint8_t*)0x7fff001fee13 = t922;
    *(uint8_t*)0x7fff001fee12 = t923;
    *(uint8_t*)0x7fff001fee11 = t924;
    *(uint64_t*)0x7fff001fee10 = v6813;

    // 0x140c0f350: cmp r13, rax
    *(bytes<0>*)<sym> = t925;

    // 0x140c0f38e: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fedcf = t926;
    *(uint8_t*)0x7fff001fedce = t927;
    *(uint8_t*)0x7fff001fedcd = t928;
    *(uint8_t*)0x7fff001fedcc = t929;
    *(uint8_t*)0x7fff001fedcb = t930;
    *(uint8_t*)0x7fff001fedca = t931;
    *(uint8_t*)0x7fff001fedc9 = t932;
    *(uint64_t*)0x7fff001fedc8 = v8624;

    // 0x140c0f414: mov ecx, r13d
    *(bytes<0>*)<sym> = t883;

    // 0x140c0f42e: movzx ecx, cl
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x140c0f431: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee6f = t935;
    *(uint8_t*)0x7fff001fee6e = t936;
    *(uint8_t*)0x7fff001fee6d = t937;
    *(uint8_t*)0x7fff001fee6c = t938;
    *(uint8_t*)0x7fff001fee6b = t939;
    *(uint8_t*)0x7fff001fee6a = t940;
    *(uint8_t*)0x7fff001fee69 = t941;
    *(uint64_t*)0x7fff001fee68 = v8816;

    // 0x140c0f479: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001fedcf = t942;
    *(uint8_t*)0x7fff001fedce = t943;
    *(uint8_t*)0x7fff001fedcd = t944;
    *(uint8_t*)0x7fff001fedcc = t945;
    *(uint8_t*)0x7fff001fedcb = t946;
    *(uint8_t*)0x7fff001fedca = t947;
    *(uint8_t*)0x7fff001fedc9 = t948;
    *(uint64_t*)0x7fff001fedc8 = v8886;

    // 0x140c0f497: cmp r13, rax
    *(bytes<0>*)<sym> = t949;

    // 0x140c0f49e: movzx eax, bl
    *(bytes<0>*)<sym> = t950;
    *(bytes<0>*)<sym> = t951;

    // 0x140c0f4a1: and r15d, eax
    *(bytes<0>*)<sym> = t952;

    // 0x140c0f50b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee67 = t953;
    *(uint8_t*)0x7fff001fee66 = t954;
    *(uint8_t*)0x7fff001fee65 = t955;
    *(uint8_t*)0x7fff001fee64 = t956;
    *(uint8_t*)0x7fff001fee63 = t957;
    *(uint8_t*)0x7fff001fee62 = t958;
    *(uint8_t*)0x7fff001fee61 = t959;
    *(uint64_t*)0x7fff001fee60 = v9085;

    // 0x140c0f522: mov ebx, esi
    *(bytes<0>*)<sym> = t960;

    // 0x140c0f524: or ebx, edi
    *(bytes<0>*)<sym> = t961;

    // 0x140c0f539: cmp r8, r9
    *(bytes<0>*)<sym> = t962;

    // 0x140c0f53f: add ecx, esi
    *(bytes<0>*)<sym> = t963;

    // 0x140c0f544: cmp r8, r9
    *(bytes<0>*)<sym> = t964;

    // 0x140c0f547: sbb ecx, ebx
    *(bytes<0>*)<sym> = t965;

    // 0x140c0f549: add ecx, edi
    *(bytes<0>*)<sym> = t966;

    // 0x140c0f5bc: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee8f = t967;
    *(uint8_t*)0x7fff001fee8e = t968;
    *(uint8_t*)0x7fff001fee8d = t969;
    *(uint8_t*)0x7fff001fee8c = t970;
    *(uint8_t*)0x7fff001fee8b = t971;
    *(uint8_t*)0x7fff001fee8a = t972;
    *(uint8_t*)0x7fff001fee89 = t973;
    *(uint64_t*)0x7fff001fee88 = v9093;

    // 0x140c0f5bf: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee97 = t974;
    *(uint8_t*)0x7fff001fee96 = t975;
    *(uint8_t*)0x7fff001fee95 = t976;
    *(uint8_t*)0x7fff001fee94 = t977;
    *(uint8_t*)0x7fff001fee93 = t978;
    *(uint8_t*)0x7fff001fee92 = t979;
    *(uint8_t*)0x7fff001fee91 = t980;
    *(uint64_t*)0x7fff001fee90 = v9336;

    // 0x140c0f62a: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001feebf = t981;
    *(uint8_t*)0x7fff001feebe = t982;
    *(uint8_t*)0x7fff001feebd = t983;
    *(uint8_t*)0x7fff001feebc = t984;
    *(uint8_t*)0x7fff001feebb = t985;
    *(uint8_t*)0x7fff001feeba = t986;
    *(uint8_t*)0x7fff001feeb9 = t987;
    *(uint64_t*)0x7fff001feeb8 = v9481;

    // 0x140c0f62e: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef77 = t988;
    *(uint8_t*)0x7fff001fef76 = t989;
    *(uint8_t*)0x7fff001fef75 = t990;
    *(uint8_t*)0x7fff001fef74 = t991;
    *(uint8_t*)0x7fff001fef73 = t992;
    *(uint8_t*)0x7fff001fef72 = t993;
    *(uint8_t*)0x7fff001fef71 = t994;
    *(uint64_t*)0x7fff001fef70 = v9443;

    // 0x140c0f635: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef7f = t995;
    *(uint8_t*)0x7fff001fef7e = t996;
    *(uint8_t*)0x7fff001fef7d = t997;
    *(uint8_t*)0x7fff001fef7c = t998;
    *(uint8_t*)0x7fff001fef7b = t999;
    *(uint8_t*)0x7fff001fef7a = t1000;
    *(uint8_t*)0x7fff001fef79 = t1001;
    *(uint64_t*)0x7fff001fef78 = v9459;

    // 0x140c0f664: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefff = t1002;
    *(uint8_t*)0x7fff001feffe = t1003;
    *(uint8_t*)0x7fff001feffd = t1004;
    *(uint8_t*)0x7fff001feffc = t1005;
    *(uint8_t*)0x7fff001feffb = t1006;
    *(uint8_t*)0x7fff001feffa = t1007;
    *(uint8_t*)0x7fff001feff9 = t1008;
    *(uint64_t*)0x7fff001feff8 = v9556;

    // 0x140c0f68f: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001ff027 = t1009;
    *(uint8_t*)0x7fff001ff026 = t1010;
    *(uint8_t*)0x7fff001ff025 = t1011;
    *(uint8_t*)0x7fff001ff024 = t1012;
    *(uint8_t*)0x7fff001ff023 = t1013;
    *(uint8_t*)0x7fff001ff022 = t1014;
    *(uint8_t*)0x7fff001ff021 = t1015;
    *(uint64_t*)0x7fff001ff020 = v9607;

    // 0x140c0f6bd: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t1016;
    *(uint8_t*)0x7fff001ff02e = t1017;
    *(uint8_t*)0x7fff001ff02d = t1018;
    *(uint8_t*)0x7fff001ff02c = t1019;
    *(uint8_t*)0x7fff001ff02b = t1020;
    *(uint8_t*)0x7fff001ff02a = t1021;
    *(uint8_t*)0x7fff001ff029 = t1022;
    *(uint64_t*)0x7fff001ff028 = v9666;

    // 0x14048a539: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x48;
    *(uint8_t*)0x7fff001fee81 = 0xa5;
    *(uint64_t*)0x7fff001fee80 = 0x14048a53e;
```

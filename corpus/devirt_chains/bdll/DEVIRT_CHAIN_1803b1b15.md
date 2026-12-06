# Devirtualized pseudocode — chain bdll_1803b1b15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1b15` |
| seed | `0xd5748c6dace96e11` |
| insns_emulated | `1387` |
| expected_insns | `1326` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ef1aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 1643 |
| stmts after lifting | 2850 |
| constant-only writes before fold | 1495 |
| constant-only writes after fold  | 1495 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 1011 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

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
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3420 ^ v3418)
    t3 = (v3422 * v3418)
    t4 = (v3433 >> 0x3c)
    t5 = (v3442 >> 0x20)
    t6 = (v3444 >> (zext<64>(extract<7:0>(v3435)) & 0x3f))
    t7 = (v3451 ^ v3429)
    t8 = (v3458 * v3418)
    t9 = (v3471 ^ v3469)
   t10 = (v3473 * v3469)
   t11 = (v3484 >> 0x3c)
   t12 = (v3493 >> 0x20)
   t13 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t14 = (v3502 ^ v3480)
   t15 = (v3509 * v3469)
   t16 = (v3465 ^ v3516)
   t17 = (v3529 ^ v3527)
   t18 = (v3531 * v3527)
   t19 = (v3542 >> 0x3c)
   t20 = (v3551 >> 0x20)
   t21 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
   t22 = (v3567 ^ v3520)
   t23 = (v3560 ^ v3538)
   t24 = (v3576 * v3527)
   t25 = (v3583 ^ v3516)
   t26 = (v3594 ^ v3587)
   t27 = (v3596 | v3569)
   t28 = concat(0x0, ((v3687 == 1) ? 0x1 : 0x0))
   t29 = (v3693 ^ v3691)
   t30 = (v3695 * v3691)
   t31 = (v3706 >> 0x3c)
   t32 = (v3715 >> 0x20)
   t33 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t34 = (v3724 ^ v3702)
   t35 = (v3731 * v3691)
   t36 = (v3738 ^ v3516)
   t37 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t38 = (v3414 ^ v3779)
   t39 = (v3781 * v3779)
   t40 = (v3792 >> 0x3c)
   t41 = (v3801 >> 0x20)
   t42 = (v3803 >> (zext<64>(extract<7:0>(v3794)) & 0x3f))
   t43 = (v3810 ^ v3788)
   t44 = (v3837 * v3779)
   t45 = (v3844 ^ v3516)
   t46 = (v3869 ^ v3867)
   t47 = (v3873 * v3867)
   t48 = (v3884 >> 0x3c)
   t49 = (v3893 >> 0x20)
   t50 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t51 = (v3909 + v3857)
   t52 = (v3902 ^ v3880)
   t53 = (v3919 * v3867)
   t54 = (v3932 ^ v3930)
   t55 = (v3934 * v3930)
   t56 = (v3945 >> 0x3c)
   t57 = (v3954 >> 0x20)
   t58 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t59 = (v3963 ^ v3941)
   t60 = (v3970 * v3930)
   t61 = (v3926 ^ v3977)
   t62 = (v3988 ^ v3981)
   t63 = (v4012 ^ v4010)
   t64 = (v4014 * v4010)
   t65 = (v4025 >> 0x3c)
   t66 = (v4034 >> 0x20)
   t67 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t68 = (v4043 ^ v4021)
   t69 = (v4050 * v4010)
   t70 = (v4057 ^ v3977)
   t71 = (v4068 ^ v4061)
   t72 = (v4149 | v4070)
   t73 = concat(extract<63:8>(v4070), ((v4156 == 1) ? 0x1 : 0x0))
   t74 = (v4164 ^ v4160)
   t75 = (v4179 * v4160)
   t76 = (v4190 >> 0x3c)
   t77 = (v4199 >> 0x20)
   t78 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t79 = (v4208 ^ v4186)
   t80 = (v4280 * v4160)
   t81 = concat(extract<63:8>(v4070), 0x0)
   t82 = (v4287 ^ v3977)
   t83 = (v4305 ^ v4298)
   t84 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t85 = (v4353 ^ v4351)
   t86 = (v4355 * v4351)
   t87 = (v4366 >> 0x3c)
   t88 = (v4375 >> 0x20)
   t89 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t90 = (v4384 ^ v4362)
   t91 = (v4391 * v4351)
   t92 = (v4398 ^ v3977)
   t93 = (v4429 + v4421)
   t94 = (v4466 ^ v4464)
   t95 = (v4468 * v4464)
   t96 = (v4479 >> 0x3c)
   t97 = (v4488 >> 0x20)
   t98 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
   t99 = (v4497 ^ v4475)
  t100 = (v4514 * v4464)
  t101 = (v4527 ^ v4525)
  t102 = (v4529 * v4525)
  t103 = (v4540 >> 0x3c)
  t104 = (v4549 >> 0x20)
  t105 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
  t106 = (v4558 ^ v4536)
  t107 = (v4565 * v4525)
  t108 = (v4521 ^ v4572)
  t109 = (v4583 ^ v4576)
  t110 = (v4594 ^ v4592)
  t111 = (v4596 * v4592)
  t112 = (v4607 >> 0x3c)
  t113 = (v4616 >> 0x20)
  t114 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
  t115 = (v4625 ^ v4603)
  t116 = (v4632 * v4592)
  t117 = (v4639 ^ v4572)
  t118 = (v4650 ^ v4643)
  t119 = concat(extract<63:8>(v4362), 0x0)
  t120 = zext<?>(v4661)
  t121 = concat(extract<63:8>(v4662), 0x0)
  t122 = (v4652 | v4585)
  t123 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
  t124 = (v4699 ^ v4697)
  t125 = (v4701 * v4697)
  t126 = (v4712 >> 0x3c)
  t127 = (v4721 >> 0x20)
  t128 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t129 = (v4730 ^ v4708)
  t130 = (v4754 * v4697)
  t131 = (v4761 ^ v4572)
  t132 = concat(0x0, ((v4794 == 1) ? 0x1 : 0x0))
  t133 = (v4809 ^ v4807)
  t134 = (v4811 * v4807)
  t135 = (v4822 >> 0x3c)
  t136 = (v4831 >> 0x20)
  t137 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
  t138 = (v4840 ^ v4818)
  t139 = (v4847 * v4807)
  t140 = (v4854 ^ v4572)
  t141 = (v4917 + v4909)
  t142 = (v4239 - v4987)
  t143 = (v5002 + v4994)
  t144 = (v5012 | v3990)
  t145 = concat(extract<63:8>(v4994), 0x1)
  t146 = (v5014 | v4070)
  t147 = concat(extract<63:8>(v5056), ((v5061 == 0) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5056), (((v5061 == 0) ? 0x1 : 0x0) | 0x1))
  t149 = concat(extract<63:8>(v5056), ((((v5061 == 0) ? 0x1 : 0x0) | 0x1) & 0x6b))
  t150 = zext<?>(v5090)
  t151 = (v5004 * v5093)
  t152 = (v5067 + v5100)
  t153 = (v5182 >> 0x12)
  t154 = (v5191 - v5184)
  t155 = (v5193 * v5093)
  t156 = (v5201 + v5184)
  t157 = (v5224 & v5180)
  t158 = (v5233 >> 0x21)
  t159 = zext<?>(v5244)
  t160 = zext<?>(v5247)
  t161 = zext<?>(v5255)
  t162 = zext<?>(v5264)
  t163 = (v5265 << 0x21)
  t164 = (v5226 | v5273)
  t165 = (v5287 - v5280)
  t166 = (v5289 * v5093)
  t167 = (v5297 + v5280)
  t168 = (v5344 * v5093)
  t169 = (v5366 + v5352)
  t170 = (v5405 + v4402)
  t171 = (v5518 + v5510)
  t172 = zext<?>(v5816)
  t173 = zext<?>(v5937)
  t174 = zext<?>(v5968)
  t175 = zext<?>(v6059)
  t176 = zext<?>(v6150)
  t177 = zext<?>(v6181)
  t178 = zext<?>(v6212)
  t179 = zext<?>(v6273)
  t180 = zext<?>(v6304)
  t181 = zext<?>(v6425)
  t182 = zext<?>(v6516)
  t183 = (v6895 ^ v6893)
  t184 = (v6897 * v6893)
  t185 = (v6908 >> 0x3c)
  t186 = (v6917 >> 0x20)
  t187 = (v6919 >> (zext<64>(extract<7:0>(v6910)) & 0x3f))
  t188 = (v6935 ^ v6933)
  t189 = (v6937 * v6933)
  t190 = (v6948 >> 0x3c)
  t191 = (v6957 >> 0x20)
  t192 = (v6959 >> (zext<64>(extract<7:0>(v6950)) & 0x3f))
  t193 = (v6926 ^ v6904)
  t194 = (v6973 * v6893)
  t195 = (v6966 ^ v6944)
  t196 = (v6984 * v6933)
  t197 = (v6991 ^ v6980)
  t198 = (v7002 + v6995)
  t199 = (v7014 ^ v7012)
  t200 = (v7016 * v7012)
  t201 = (v7027 >> 0x3c)
  t202 = (v7036 >> 0x20)
  t203 = (v7038 >> (zext<64>(extract<7:0>(v7029)) & 0x3f))
  t204 = (v7045 ^ v7023)
  t205 = (v7052 * v7012)
  t206 = (v7059 ^ v6980)
  t207 = (v7070 ^ v7063)
  t208 = (v7081 ^ v7079)
  t209 = (v7094 * v7079)
  t210 = (v7105 >> 0x3c)
  t211 = (v7114 >> 0x20)
  t212 = (v7116 >> (zext<64>(extract<7:0>(v7107)) & 0x3f))
  t213 = (v7123 ^ v7101)
  t214 = (v7130 * v7079)
  t215 = (v7137 ^ v6980)
  t216 = (v7148 ^ v7141)
  t217 = (v7150 | v7072)
  t218 = concat(0x0, ((v7169 == 1) ? 0x1 : 0x0))
  t219 = (v7175 ^ v7173)
  t220 = (v7177 * v7173)
  t221 = (v7188 >> 0x3c)
  t222 = (v7197 >> 0x20)
  t223 = (v7199 >> (zext<64>(extract<7:0>(v7190)) & 0x3f))
  t224 = (v7206 ^ v7184)
  t225 = (v7213 * v7173)
  t226 = (v7220 ^ v6980)
  t227 = concat(0x0, ((v7239 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7245)
  t229 = (v7246 * v7004)
  t230 = (v7282 ^ v7280)
  t231 = (v7284 * v7280)
  t232 = (v7295 >> 0x3c)
  t233 = (v7304 >> 0x20)
  t234 = (v7306 >> (zext<64>(extract<7:0>(v7297)) & 0x3f))
  t235 = (v7313 ^ v7291)
  t236 = (v7320 * v7280)
  t237 = (v7333 ^ v7331)
  t238 = (v7335 * v7331)
  t239 = (v7346 >> 0x3c)
  t240 = (v7355 >> 0x20)
  t241 = (v7357 >> (zext<64>(extract<7:0>(v7348)) & 0x3f))
  t242 = (v7364 ^ v7342)
  t243 = (v7371 * v7331)
  t244 = (v7327 ^ v7378)
  t245 = (v7391 ^ v7389)
  t246 = (v7393 * v7389)
  t247 = (v7404 >> 0x3c)
  t248 = (v7413 >> 0x20)
  t249 = (v7415 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
  t250 = (v7429 ^ v7382)
  t251 = (v7422 ^ v7400)
  t252 = (v7438 * v7389)
  t253 = (v7445 ^ v7378)
  t254 = (v7456 ^ v7449)
  t255 = (v7498 - v7257)
  t256 = (v7500 + 0x5ec12)
  t257 = (v7458 | v7431)
  t258 = concat(0x0, ((v7549 == 1) ? 0x1 : 0x0))
  t259 = (v7555 ^ v7553)
  t260 = (v7557 * v7553)
  t261 = (v7568 >> 0x3c)
  t262 = (v7577 >> 0x20)
  t263 = (v7579 >> (zext<64>(extract<7:0>(v7570)) & 0x3f))
  t264 = (v7586 ^ v7564)
  t265 = (v7593 * v7553)
  t266 = concat(0x0, (0x1 & ((v7549 == 1) ? 0x1 : 0x0)))
  t267 = (v7600 ^ v7378)
  t268 = concat(0x0, ((v7633 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v7640)
  t270 = (v7276 ^ v7643)
  t271 = (v7645 * v7643)
  t272 = (v7656 >> 0x3c)
  t273 = (v7665 >> 0x20)
  t274 = (v7667 >> (zext<64>(extract<7:0>(v7658)) & 0x3f))
  t275 = zext<?>(v7681)
  t276 = (v7674 ^ v7652)
  t277 = (v7702 * v7643)
  t278 = (v7709 ^ v7378)
  t279 = (v7257 + v7531)
  t280 = (v7713 - v7720)
  t281 = (v7734 ^ v7732)
  t282 = (v7738 * v7732)
  t283 = (v7749 >> 0x3c)
  t284 = (v7758 >> 0x20)
  t285 = (v7760 >> (zext<64>(extract<7:0>(v7751)) & 0x3f))
  t286 = (v7774 + v7722)
  t287 = (v7767 ^ v7745)
  t288 = (v7784 * v7732)
  t289 = (v7797 ^ v7795)
  t290 = (v7799 * v7795)
  t291 = (v7810 >> 0x3c)
  t292 = (v7819 >> 0x20)
  t293 = (v7821 >> (zext<64>(extract<7:0>(v7812)) & 0x3f))
  t294 = (v7828 ^ v7806)
  t295 = (v7835 * v7795)
  t296 = (v7791 ^ v7842)
  t297 = (v7853 ^ v7846)
  t298 = (v7877 ^ v7875)
  t299 = (v7879 * v7875)
  t300 = (v7890 >> 0x3c)
  t301 = (v7899 >> 0x20)
  t302 = (v7901 >> (zext<64>(extract<7:0>(v7892)) & 0x3f))
  t303 = (v7908 ^ v7886)
  t304 = (v7915 * v7875)
  t305 = (v7922 ^ v7842)
  t306 = (v7933 ^ v7926)
  t307 = (v7776 * v7689)
  t308 = concat(extract<63:8>(v7689), 0x0)
  t309 = (v7720 + v7953)
  t310 = (v7976 - v7968)
  t311 = (v8014 | v7935)
  t312 = concat(extract<63:8>(v7935), ((v8021 == 1) ? 0x1 : 0x0))
  t313 = (v8029 ^ v8025)
  t314 = (v8044 * v8025)
  t315 = (v8055 >> 0x3c)
  t316 = (v8064 >> 0x20)
  t317 = (v8066 >> (zext<64>(extract<7:0>(v8057)) & 0x3f))
  t318 = (v8073 ^ v8051)
  t319 = (v8145 * v8025)
  t320 = concat(extract<63:8>(v7935), 0x0)
  t321 = (v8152 ^ v7842)
  t322 = (v8170 ^ v8163)
  t323 = concat(0x0, ((v8177 == 1) ? 0x1 : 0x0))
  t324 = (v8218 ^ v8216)
  t325 = (v8220 * v8216)
  t326 = (v8231 >> 0x3c)
  t327 = (v8240 >> 0x20)
  t328 = (v8242 >> (zext<64>(extract<7:0>(v8233)) & 0x3f))
  t329 = (v8249 ^ v8227)
  t330 = (v8256 * v8216)
  t331 = (v8263 ^ v7842)
  t332 = (v8274 - v7968)
  t333 = (v8294 + v8286)
  t334 = (v8331 ^ v8329)
  t335 = (v8333 * v8329)
  t336 = (v8344 >> 0x3c)
  t337 = (v8353 >> 0x20)
  t338 = (v8355 >> (zext<64>(extract<7:0>(v8346)) & 0x3f))
  t339 = (v8369 - v8321)
  t340 = (v8362 ^ v8340)
  t341 = (v8379 * v8329)
  t342 = (v8392 ^ v8390)
  t343 = (v8394 * v8390)
  t344 = (v8405 >> 0x3c)
  t345 = (v8414 >> 0x20)
  t346 = (v8416 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t347 = (v8423 ^ v8401)
  t348 = (v8430 * v8390)
  t349 = (v8386 ^ v8437)
  t350 = (v8448 ^ v8441)
  t351 = (v8459 ^ v8457)
  t352 = (v8461 * v8457)
  t353 = (v8472 >> 0x3c)
  t354 = (v8481 >> 0x20)
  t355 = (v8483 >> (zext<64>(extract<7:0>(v8474)) & 0x3f))
  t356 = (v8490 ^ v8468)
  t357 = (v8497 * v8457)
  t358 = (v8504 ^ v8437)
  t359 = (v8515 ^ v8508)
  t360 = concat(extract<63:8>(v8227), 0x0)
  t361 = zext<?>(v8526)
  t362 = concat(extract<63:8>(v8527), 0x0)
  t363 = (v8517 | v8450)
  t364 = concat(0x0, ((v8558 == 1) ? 0x1 : 0x0))
  t365 = (v8564 ^ v8562)
  t366 = (v8566 * v8562)
  t367 = (v8577 >> 0x3c)
  t368 = (v8586 >> 0x20)
  t369 = (v8588 >> (zext<64>(extract<7:0>(v8579)) & 0x3f))
  t370 = (v8595 ^ v8573)
  t371 = (v8619 * v8562)
  t372 = (v8626 ^ v8437)
  t373 = concat(0x0, ((v8659 == 1) ? 0x1 : 0x0))
  t374 = (v8674 ^ v8672)
  t375 = (v8676 * v8672)
  t376 = (v8687 >> 0x3c)
  t377 = (v8696 >> 0x20)
  t378 = (v8698 >> (zext<64>(extract<7:0>(v8689)) & 0x3f))
  t379 = (v8705 ^ v8683)
  t380 = (v8712 * v8672)
  t381 = (v8719 ^ v8437)
  t382 = (v7953 + v7527)
  t383 = (v8723 - v8738)
  t384 = (v8748 - v8730)
  t385 = (v8782 + v8774)
  t386 = (v8792 + v8738)
  t387 = (v8730 + v8794)
  t388 = (v8818 + v8830)
  t389 = (v8104 - v8852)
  t390 = (v8867 + v8859)
  t391 = (v8877 | v7855)
  t392 = concat(extract<63:8>(v8859), 0x1)
  t393 = (v8879 | v7935)
  t394 = concat(extract<63:8>(v8921), ((v8926 == 0) ? 0x1 : 0x0))
  t395 = concat(extract<63:8>(v8921), (((v8926 == 0) ? 0x1 : 0x0) | 0x1))
  t396 = concat(extract<63:8>(v8921), ((((v8926 == 0) ? 0x1 : 0x0) | 0x1) & 0x57))
  t397 = zext<?>(v8955)
  t398 = (v8869 * v8958)
  t399 = (v8932 + v8965)
  t400 = (v9047 >> 0x6)
  t401 = (v9056 - v9049)
  t402 = (v9058 * v8958)
  t403 = (v9066 + v9049)
  t404 = (v9089 & v9045)
  t405 = (v9098 >> 0x21)
  t406 = zext<?>(v9109)
  t407 = zext<?>(v9112)
  t408 = zext<?>(v9120)
  t409 = zext<?>(v9129)
  t410 = (v9130 << 0x21)
  t411 = (v9091 | v9138)
  t412 = (v9152 - v9145)
  t413 = (v9154 * v8958)
  t414 = (v9162 + v9145)
  t415 = (v9187 - v9185)
  t416 = (v9189 - v9003)
  t417 = (v9207 + v9205)
  t418 = (v9209 * v8958)
  t419 = (v9231 + v9217)
  t420 = (v9270 + v8267)
  t421 = (v9361 - v7257)
  t422 = (v9383 + v9375)
  t423 = (v8794 + v9397)
  t424 = (v9415 + v9407)
  t425 = (v9444 | v7485)
  t426 = (v9453 * v9446)
  t427 = (v9446 * v9459)
  t428 = (v9465 + v9461)
  t429 = (v9487 + v9479)
  t430 = (v9489 + 0x5e6e7)
  t431 = (v9519 + v9517)
  t432 = (v9455 + v9397)
  t433 = (v9565 + v9557)
  t434 = (v9567 + v8840)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2050)
  t443 = extract<55:48>(v2050)
  t444 = extract<47:40>(v2050)
  t445 = extract<39:32>(v2050)
  t446 = extract<31:24>(v2050)
  t447 = extract<23:16>(v2050)
  t448 = extract<15:8>(v2050)
  t449 = extract<63:56>(v2056)
  t450 = extract<55:48>(v2056)
  t451 = extract<47:40>(v2056)
  t452 = extract<39:32>(v2056)
  t453 = extract<31:24>(v2056)
  t454 = extract<23:16>(v2056)
  t455 = extract<15:8>(v2056)
  t456 = extract<63:56>(v2048)
  t457 = extract<55:48>(v2048)
  t458 = extract<47:40>(v2048)
  t459 = extract<39:32>(v2048)
  t460 = extract<31:24>(v2048)
  t461 = extract<23:16>(v2048)
  t462 = extract<15:8>(v2048)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v2055)
  t471 = extract<55:48>(v2055)
  t472 = extract<47:40>(v2055)
  t473 = extract<39:32>(v2055)
  t474 = extract<31:24>(v2055)
  t475 = extract<23:16>(v2055)
  t476 = extract<15:8>(v2055)
  t477 = extract<63:56>(v2054)
  t478 = extract<55:48>(v2054)
  t479 = extract<47:40>(v2054)
  t480 = extract<39:32>(v2054)
  t481 = extract<31:24>(v2054)
  t482 = extract<23:16>(v2054)
  t483 = extract<15:8>(v2054)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2247)
  t492 = extract<55:48>(v2247)
  t493 = extract<47:40>(v2247)
  t494 = extract<39:32>(v2247)
  t495 = extract<31:24>(v2247)
  t496 = extract<23:16>(v2247)
  t497 = extract<15:8>(v2247)
  t498 = extract<63:56>(v2058)
  t499 = extract<55:48>(v2058)
  t500 = extract<47:40>(v2058)
  t501 = extract<39:32>(v2058)
  t502 = extract<31:24>(v2058)
  t503 = extract<23:16>(v2058)
  t504 = extract<15:8>(v2058)
  t505 = extract<63:56>(v2053)
  t506 = extract<55:48>(v2053)
  t507 = extract<47:40>(v2053)
  t508 = extract<39:32>(v2053)
  t509 = extract<31:24>(v2053)
  t510 = extract<23:16>(v2053)
  t511 = extract<15:8>(v2053)
  t512 = extract<63:56>(v2057)
  t513 = extract<55:48>(v2057)
  t514 = extract<47:40>(v2057)
  t515 = extract<39:32>(v2057)
  t516 = extract<31:24>(v2057)
  t517 = extract<23:16>(v2057)
  t518 = extract<15:8>(v2057)
  t519 = (v3749 - v3756)
  t520 = extract<63:56>(v3990)
  t521 = extract<55:48>(v3990)
  t522 = extract<47:40>(v3990)
  t523 = extract<39:32>(v3990)
  t524 = extract<31:24>(v3990)
  t525 = extract<23:16>(v3990)
  t526 = extract<15:8>(v3990)
  t527 = extract<63:56>(v4070)
  t528 = extract<55:48>(v4070)
  t529 = extract<47:40>(v4070)
  t530 = extract<39:32>(v4070)
  t531 = extract<31:24>(v4070)
  t532 = extract<23:16>(v4070)
  t533 = extract<15:8>(v4070)
  t534 = extract<63:56>(v3871)
  t535 = extract<55:48>(v3871)
  t536 = extract<47:40>(v3871)
  t537 = extract<39:32>(v3871)
  t538 = extract<31:24>(v3871)
  t539 = extract<23:16>(v3871)
  t540 = extract<15:8>(v3871)
  t541 = extract<63:56>(v4254)
  t542 = extract<55:48>(v4254)
  t543 = extract<47:40>(v4254)
  t544 = extract<39:32>(v4254)
  t545 = extract<31:24>(v4254)
  t546 = extract<23:16>(v4254)
  t547 = extract<15:8>(v4254)
  t548 = extract<63:56>(v4307)
  t549 = extract<55:48>(v4307)
  t550 = extract<47:40>(v4307)
  t551 = extract<39:32>(v4307)
  t552 = extract<31:24>(v4307)
  t553 = extract<23:16>(v4307)
  t554 = extract<15:8>(v4307)
  t555 = extract<31:0>(v4659)
  t556 = (v4772 - v4779)
  t557 = ((((v5061 == 0) ? 0x1 : 0x0) | 0x1) & 0x6b)
  t558 = zext<?>(v5089)
  t559 = extract<63:56>(v5104)
  t560 = extract<55:48>(v5104)
  t561 = extract<47:40>(v5104)
  t562 = extract<39:32>(v5104)
  t563 = extract<31:24>(v5104)
  t564 = extract<23:16>(v5104)
  t565 = extract<15:8>(v5104)
  t566 = extract<63:56>(v5205)
  t567 = extract<55:48>(v5205)
  t568 = extract<47:40>(v5205)
  t569 = extract<39:32>(v5205)
  t570 = extract<31:24>(v5205)
  t571 = extract<23:16>(v5205)
  t572 = extract<15:8>(v5205)
  t573 = extract<31:0>(v5235)
  t574 = (v5244 | 0x1ffff)
  t575 = (extract<31:0>(v5235) - v5247)
  t576 = (v5255 + 0x1ffff)
  t577 = extract<63:56>(v5301)
  t578 = extract<55:48>(v5301)
  t579 = extract<47:40>(v5301)
  t580 = extract<39:32>(v5301)
  t581 = extract<31:24>(v5301)
  t582 = extract<23:16>(v5301)
  t583 = extract<15:8>(v5301)
  t584 = extract<63:56>(v5374)
  t585 = extract<55:48>(v5374)
  t586 = extract<47:40>(v5374)
  t587 = extract<39:32>(v5374)
  t588 = extract<31:24>(v5374)
  t589 = extract<23:16>(v5374)
  t590 = extract<15:8>(v5374)
  t591 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5383, v5384, v5385, v5386, v5387, v5388, v5389, v5390)
  t592 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t593 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t594 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t595 = concat(v5310, v5311, v5312, v5313, v5314, v5315, v5316, v5317, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t596 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t597 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t598 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5214, v5215, v5216, v5217, v5218, v5219, v5220, v5221)
  t599 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t600 = concat(v5126, v5127, v5128, v5129, v5130, v5131, v5132, v5133, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t601 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5115, v5116, v5117, v5118, v5119, v5120, v5121, v5122)
  t602 = extract<63:56>(v5726)
  t603 = extract<55:48>(v5726)
  t604 = extract<47:40>(v5726)
  t605 = extract<39:32>(v5726)
  t606 = extract<31:24>(v5726)
  t607 = extract<23:16>(v5726)
  t608 = extract<15:8>(v5726)
  t609 = extract<63:56>(v6696)
  t610 = extract<55:48>(v6696)
  t611 = extract<47:40>(v6696)
  t612 = extract<39:32>(v6696)
  t613 = extract<31:24>(v6696)
  t614 = extract<23:16>(v6696)
  t615 = extract<15:8>(v6696)
  t616 = (v7224 - v7231)
  t617 = (extract<31:0>(v7243) & extract<31:0>(v7171))
  t618 = extract<63:56>(v7257)
  t619 = extract<55:48>(v7257)
  t620 = extract<47:40>(v7257)
  t621 = extract<39:32>(v7257)
  t622 = extract<31:24>(v7257)
  t623 = extract<23:16>(v7257)
  t624 = extract<15:8>(v7257)
  t625 = extract<63:56>(v7527)
  t626 = extract<55:48>(v7527)
  t627 = extract<47:40>(v7527)
  t628 = extract<39:32>(v7527)
  t629 = extract<31:24>(v7527)
  t630 = extract<23:16>(v7527)
  t631 = extract<15:8>(v7527)
  t632 = (v7611 - v7618)
  t633 = (0x1 & ((v7549 == 1) ? 0x1 : 0x0))
  t634 = zext<?>(v7639)
  t635 = (extract<31:0>(v7637) & v7640)
  t636 = extract<63:56>(v7682)
  t637 = extract<55:48>(v7682)
  t638 = extract<47:40>(v7682)
  t639 = extract<39:32>(v7682)
  t640 = extract<31:24>(v7681)
  t641 = extract<23:16>(v7681)
  t642 = extract<15:8>(v7681)
  t643 = extract<63:56>(v7855)
  t644 = extract<55:48>(v7855)
  t645 = extract<47:40>(v7855)
  t646 = extract<39:32>(v7855)
  t647 = extract<31:24>(v7855)
  t648 = extract<23:16>(v7855)
  t649 = extract<15:8>(v7855)
  t650 = extract<63:56>(v7935)
  t651 = extract<55:48>(v7935)
  t652 = extract<47:40>(v7935)
  t653 = extract<39:32>(v7935)
  t654 = extract<31:24>(v7935)
  t655 = extract<23:16>(v7935)
  t656 = extract<15:8>(v7935)
  t657 = extract<63:56>(v7736)
  t658 = extract<55:48>(v7736)
  t659 = extract<47:40>(v7736)
  t660 = extract<39:32>(v7736)
  t661 = extract<31:24>(v7736)
  t662 = extract<23:16>(v7736)
  t663 = extract<15:8>(v7736)
  t664 = extract<63:56>(v8119)
  t665 = extract<55:48>(v8119)
  t666 = extract<47:40>(v8119)
  t667 = extract<39:32>(v8119)
  t668 = extract<31:24>(v8119)
  t669 = extract<23:16>(v8119)
  t670 = extract<15:8>(v8119)
  t671 = extract<63:56>(v8172)
  t672 = extract<55:48>(v8172)
  t673 = extract<47:40>(v8172)
  t674 = extract<39:32>(v8172)
  t675 = extract<31:24>(v8172)
  t676 = extract<23:16>(v8172)
  t677 = extract<15:8>(v8172)
  t678 = extract<31:0>(v8524)
  t679 = (v8637 - v8644)
  t680 = ((((v8926 == 0) ? 0x1 : 0x0) | 0x1) & 0x57)
  t681 = zext<?>(v8954)
  t682 = extract<63:56>(v8840)
  t683 = extract<55:48>(v8840)
  t684 = extract<47:40>(v8840)
  t685 = extract<39:32>(v8840)
  t686 = extract<31:24>(v8840)
  t687 = extract<23:16>(v8840)
  t688 = extract<15:8>(v8840)
  t689 = extract<63:56>(v8969)
  t690 = extract<55:48>(v8969)
  t691 = extract<47:40>(v8969)
  t692 = extract<39:32>(v8969)
  t693 = extract<31:24>(v8969)
  t694 = extract<23:16>(v8969)
  t695 = extract<15:8>(v8969)
  t696 = extract<63:56>(v9070)
  t697 = extract<55:48>(v9070)
  t698 = extract<47:40>(v9070)
  t699 = extract<39:32>(v9070)
  t700 = extract<31:24>(v9070)
  t701 = extract<23:16>(v9070)
  t702 = extract<15:8>(v9070)
  t703 = extract<31:0>(v9100)
  t704 = (v9109 | 0x1ffff)
  t705 = (extract<31:0>(v9100) - v9112)
  t706 = (v9120 + 0x1ffff)
  t707 = extract<63:56>(v9166)
  t708 = extract<55:48>(v9166)
  t709 = extract<47:40>(v9166)
  t710 = extract<39:32>(v9166)
  t711 = extract<31:24>(v9166)
  t712 = extract<23:16>(v9166)
  t713 = extract<15:8>(v9166)
  t714 = extract<63:56>(v9239)
  t715 = extract<55:48>(v9239)
  t716 = extract<47:40>(v9239)
  t717 = extract<39:32>(v9239)
  t718 = extract<31:24>(v9239)
  t719 = extract<23:16>(v9239)
  t720 = extract<15:8>(v9239)
  t721 = extract<63:56>(v9425)
  t722 = extract<55:48>(v9425)
  t723 = extract<47:40>(v9425)
  t724 = extract<39:32>(v9425)
  t725 = extract<31:24>(v9425)
  t726 = extract<23:16>(v9425)
  t727 = extract<15:8>(v9425)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180189dd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812d6ffa: mov rbp, rsp
    rbp = v2770;

    // 0x1812d7004: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1812d700c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1812d702e: seta bl
    rbx = t1;

    // 0x1812d7045: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1812d706f: mov rsi, rcx
    rsi = v2864;

    // 0x1812d7082: imul rdi, rax
    rdi = v2884;

    // 0x1812d70ca: imul rsi, rax
    rsi = v2961;

    // 0x1812d70e8: mov rbx, r9
    rbx = v2794;

    // 0x1812d7109: mov rdi, r11
    rdi = v2835;

    // 0x1812d710c: xor rdi, rsi
    rdi = v3032;

    // 0x1812d7113: mov rcx, rdi
    rcx = v3043;

    // 0x1812d711a: mov rax, rdi
    rax = v3043;

    // 0x1812d712e: mov r9, r11
    r9 = v2835;

    // 0x1812d7131: xor r9, r8
    r9 = v3072;

    // 0x1812d7138: mov rcx, r9
    rcx = v3083;

    // 0x1812d713f: mov r10, r9
    r10 = v3083;

    // 0x1812d7171: mov r8, r11
    r8 = v2835;

    // 0x1812d7174: xor r8, rdi
    r8 = v3151;

    // 0x1812d717b: mov rcx, r8
    rcx = v3162;

    // 0x1812d7182: mov r9, r8
    r9 = v3162;

    // 0x1812d71ad: mov r9, r11
    r9 = v2835;

    // 0x1812d71b7: xor r9, rdi
    r9 = v3218;

    // 0x1812d71be: mov rcx, r9
    rcx = v3240;

    // 0x1812d71c5: mov r10, r9
    r10 = v3240;

    // 0x1812d71f9: mov r9, r11
    r9 = v2835;

    // 0x1812d71fc: xor r9, r8
    r9 = v3312;

    // 0x1812d7203: mov rcx, r9
    rcx = v3323;

    // 0x1812d720a: mov r10, r9
    r10 = v3323;

    // 0x1812d7239: mov r14, rax
    r14 = v3391;

    // 0x1812d724b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1812d7261: mov r9, rax
    r9 = v3414;

    // 0x1812d7264: xor r9, rdi
    r9 = t2;

    // 0x1812d7267: imul r9, rdi
    r9 = t3;

    // 0x1812d726b: mov rcx, r9
    rcx = v3429;

    // 0x1812d726e: shr rcx, 0x3c
    rcx = t4;

    // 0x1812d7272: mov r8, r9
    r8 = v3429;

    // 0x1812d7275: shr r8, 0x20
    r8 = t5;

    // 0x1812d7279: shr r8, cl
    r8 = t6;

    // 0x1812d727c: xor r8, r9
    r8 = t7;

    // 0x1812d727f: imul r8, rdi
    r8 = t8;

    // 0x1812d728d: mov r10, rax
    r10 = v3414;

    // 0x1812d7290: xor r10, r9
    r10 = t9;

    // 0x1812d7293: imul r10, r9
    r10 = t10;

    // 0x1812d7297: mov rcx, r10
    rcx = v3480;

    // 0x1812d729a: shr rcx, 0x3c
    rcx = t11;

    // 0x1812d729e: mov rdi, r10
    rdi = v3480;

    // 0x1812d72a1: shr rdi, 0x20
    rdi = t12;

    // 0x1812d72a5: shr rdi, cl
    rdi = t13;

    // 0x1812d72a8: xor rdi, r10
    rdi = t14;

    // 0x1812d72ab: imul rdi, r9
    rdi = t15;

    // 0x1812d72af: xor r8, rdi
    r8 = t16;

    // 0x1812d72bc: mov r10, rax
    r10 = v3414;

    // 0x1812d72bf: xor r10, r9
    r10 = t17;

    // 0x1812d72c2: imul r10, r9
    r10 = t18;

    // 0x1812d72c6: mov rcx, r10
    rcx = v3538;

    // 0x1812d72c9: shr rcx, 0x3c
    rcx = t19;

    // 0x1812d72cd: mov r11, r10
    r11 = v3538;

    // 0x1812d72d0: shr r11, 0x20
    r11 = t20;

    // 0x1812d72d4: shr r11, cl
    r11 = t21;

    // 0x1812d72e1: xor rcx, r8
    rcx = t22;

    // 0x1812d72e4: xor r11, r10
    r11 = t23;

    // 0x1812d72e7: imul r11, r9
    r11 = t24;

    // 0x1812d72eb: xor r11, rdi
    r11 = t25;

    // 0x1812d72f8: xor r8, r11
    r8 = t26;

    // 0x1812d72fb: mov r11, rbx
    r11 = v3009;

    // 0x1812d7319: sub r9, r14
    r9 = v3636;

    // 0x1812d732b: mov r13, r9
    r13 = v3665;

    // 0x1812d7332: or r8, rcx
    r8 = t27;

    // 0x1812d7335: sete bl
    rbx = t28;

    // 0x1812d7342: mov r9, rax
    r9 = v3414;

    // 0x1812d7345: xor r9, r8
    r9 = t29;

    // 0x1812d7348: imul r9, r8
    r9 = t30;

    // 0x1812d734c: mov rcx, r9
    rcx = v3702;

    // 0x1812d734f: shr rcx, 0x3c
    rcx = t31;

    // 0x1812d7353: mov r10, r9
    r10 = v3702;

    // 0x1812d7356: shr r10, 0x20
    r10 = t32;

    // 0x1812d735a: shr r10, cl
    r10 = t33;

    // 0x1812d735d: xor r10, r9
    r10 = t34;

    // 0x1812d7360: imul r10, r8
    r10 = t35;

    // 0x1812d7367: xor r10, rdi
    r10 = t36;

    // 0x1812d737a: sete r8b
    r8 = t37;

    // 0x1812d737e: mov r9, r8
    r9 = v3773;

    // 0x1812d738f: xor rax, r8
    rax = t38;

    // 0x1812d7392: imul rax, r8
    rax = t39;

    // 0x1812d7396: mov rcx, rax
    rcx = v3788;

    // 0x1812d7399: shr rcx, 0x3c
    rcx = t40;

    // 0x1812d739d: mov rsi, rax
    rsi = v3788;

    // 0x1812d73a0: shr rsi, 0x20
    rsi = t41;

    // 0x1812d73a4: shr rsi, cl
    rsi = t42;

    // 0x1812d73aa: mov r10, r9
    r10 = v3817;

    // 0x1812d73b4: xor rsi, rax
    rsi = t43;

    // 0x1812d73b7: imul rsi, r8
    rsi = t44;

    // 0x1812d73bb: xor rsi, rdi
    rsi = t45;

    // 0x1812d73c2: sub rsi, rax
    rsi = v3848;

    // 0x1812d73c5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1812d73d7: mov r9, rcx
    r9 = v3865;

    // 0x1812d73da: mov rbx, rcx
    rbx = v3865;

    // 0x1812d73dd: xor r9, r8
    r9 = t46;

    // 0x1812d73e0: imul r9, r8
    r9 = t47;

    // 0x1812d73e4: mov rcx, r9
    rcx = v3880;

    // 0x1812d73e7: shr rcx, 0x3c
    rcx = t48;

    // 0x1812d73eb: mov rdi, r9
    rdi = v3880;

    // 0x1812d73ee: shr rdi, 0x20
    rdi = t49;

    // 0x1812d73f2: shr rdi, cl
    rdi = t50;

    // 0x1812d73ff: add r13, rsi
    r13 = t51;

    // 0x1812d7402: xor rdi, r9
    rdi = t52;

    // 0x1812d7405: imul rdi, r8
    rdi = t53;

    // 0x1812d7413: mov r9, rbx
    r9 = v3871;

    // 0x1812d7416: xor r9, r8
    r9 = t54;

    // 0x1812d7419: imul r9, r8
    r9 = t55;

    // 0x1812d741d: mov rcx, r9
    rcx = v3941;

    // 0x1812d7420: shr rcx, 0x3c
    rcx = t56;

    // 0x1812d7424: mov rsi, r9
    rsi = v3941;

    // 0x1812d7427: shr rsi, 0x20
    rsi = t57;

    // 0x1812d742b: shr rsi, cl
    rsi = t58;

    // 0x1812d742e: xor rsi, r9
    rsi = t59;

    // 0x1812d7431: imul rsi, r8
    rsi = t60;

    // 0x1812d7435: xor rdi, rsi
    rdi = t61;

    // 0x1812d7442: xor rcx, rdi
    rcx = t62;

    // 0x1812d7445: mov r14, rcx
    r14 = v3990;

    // 0x1812d7456: mov r8, rbx
    r8 = v3871;

    // 0x1812d7459: xor r8, rdi
    r8 = t63;

    // 0x1812d745c: imul r8, rdi
    r8 = t64;

    // 0x1812d7460: mov rcx, r8
    rcx = v4021;

    // 0x1812d7463: shr rcx, 0x3c
    rcx = t65;

    // 0x1812d7467: mov r9, r8
    r9 = v4021;

    // 0x1812d746a: shr r9, 0x20
    r9 = t66;

    // 0x1812d746e: shr r9, cl
    r9 = t67;

    // 0x1812d7471: xor r9, r8
    r9 = t68;

    // 0x1812d7474: imul r9, rdi
    r9 = t69;

    // 0x1812d7478: xor r9, rsi
    r9 = t70;

    // 0x1812d7485: xor rdi, r9
    rdi = t71;

    // 0x1812d749a: add rax, r13
    rax = v4088;

    // 0x1812d74a7: sub r8, rax
    r8 = v4111;

    // 0x1812d74bc: mov rcx, r14
    rcx = v3997;

    // 0x1812d74bf: or rcx, rdi
    rcx = t72;

    // 0x1812d74c2: sete dil
    rdi = t73;

    // 0x1812d74d0: mov r9, r12
    r9 = v2673;

    // 0x1812d74d3: mov r12, rbx
    r12 = v3871;

    // 0x1812d74d6: mov r14, rbx
    r14 = v3871;

    // 0x1812d74dd: xor r12, r8
    r12 = t74;

    // 0x1812d74e0: imul r12, r8
    r12 = t75;

    // 0x1812d74e4: mov rcx, r12
    rcx = v4186;

    // 0x1812d74e7: shr rcx, 0x3c
    rcx = t76;

    // 0x1812d74eb: mov rbx, r12
    rbx = v4186;

    // 0x1812d74ee: shr rbx, 0x20
    rbx = t77;

    // 0x1812d74f2: shr rbx, cl
    rbx = t78;

    // 0x1812d74f9: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1812d7500: mov r11, qword ptr [r9 + 0x38]
    r11 = v2050;

    // 0x1812d7504: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x1812d750c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1812d7525: xor rbx, r12
    rbx = t79;

    // 0x1812d7528: imul rbx, r8
    rbx = t80;

    // 0x1812d752c: and dil, r10b
    rdi = t81;

    // 0x1812d752f: xor rbx, rsi
    rbx = t82;

    // 0x1812d753c: xor rcx, rbx
    rcx = t83;

    // 0x1812d7548: sete dl
    rdx = t84;

    // 0x1812d7551: mov r8, rdx
    r8 = v4331;

    // 0x1812d7562: mov rdi, r14
    rdi = v4166;

    // 0x1812d7565: xor rdi, rdx
    rdi = t85;

    // 0x1812d7568: imul rdi, rdx
    rdi = t86;

    // 0x1812d756c: mov rcx, rdi
    rcx = v4362;

    // 0x1812d756f: shr rcx, 0x3c
    rcx = t87;

    // 0x1812d7573: mov r15, rdi
    r15 = v4362;

    // 0x1812d7576: shr r15, 0x20
    r15 = t88;

    // 0x1812d757a: shr r15, cl
    r15 = t89;

    // 0x1812d757d: xor r15, rdi
    r15 = t90;

    // 0x1812d7580: imul r15, rdx
    r15 = t91;

    // 0x1812d7584: xor r15, rsi
    r15 = t92;

    // 0x1812d7587: mov rcx, r15
    rcx = v4402;

    // 0x1812d758a: sub rcx, rax
    rcx = v4409;

    // 0x1812d758d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4134;

    // 0x1812d7591: sub rcx, rdx
    rcx = v4411;

    // 0x1812d759e: add r10, rcx
    r10 = t93;

    // 0x1812d75ad: add rax, rcx
    rax = v4443;

    // 0x1812d75ba: mov rbx, r11
    rbx = v4239;

    // 0x1812d75bd: xor rbx, rsi
    rbx = t94;

    // 0x1812d75c0: imul rbx, rsi
    rbx = t95;

    // 0x1812d75c4: mov rcx, rbx
    rcx = v4475;

    // 0x1812d75c7: shr rcx, 0x3c
    rcx = t96;

    // 0x1812d75cb: mov rdx, rbx
    rdx = v4475;

    // 0x1812d75ce: shr rdx, 0x20
    rdx = t97;

    // 0x1812d75d2: shr rdx, cl
    rdx = t98;

    // 0x1812d75df: sub r8, rax
    r8 = v4504;

    // 0x1812d75e2: xor rdx, rbx
    rdx = t99;

    // 0x1812d75e5: imul rdx, rsi
    rdx = t100;

    // 0x1812d75f3: mov rbx, r11
    rbx = v4239;

    // 0x1812d75f6: xor rbx, rsi
    rbx = t101;

    // 0x1812d75f9: imul rbx, rsi
    rbx = t102;

    // 0x1812d75fd: mov rcx, rbx
    rcx = v4536;

    // 0x1812d7600: shr rcx, 0x3c
    rcx = t103;

    // 0x1812d7604: mov rax, rbx
    rax = v4536;

    // 0x1812d7607: shr rax, 0x20
    rax = t104;

    // 0x1812d760b: shr rax, cl
    rax = t105;

    // 0x1812d760e: xor rax, rbx
    rax = t106;

    // 0x1812d7611: imul rax, rsi
    rax = t107;

    // 0x1812d7615: xor rdx, rax
    rdx = t108;

    // 0x1812d7622: xor rsi, rdx
    rsi = t109;

    // 0x1812d762f: mov r9, r11
    r9 = v4239;

    // 0x1812d7632: xor r9, rdx
    r9 = t110;

    // 0x1812d7635: imul r9, rdx
    r9 = t111;

    // 0x1812d7639: mov rcx, r9
    rcx = v4603;

    // 0x1812d763c: shr rcx, 0x3c
    rcx = t112;

    // 0x1812d7640: mov rbx, r9
    rbx = v4603;

    // 0x1812d7643: shr rbx, 0x20
    rbx = t113;

    // 0x1812d7647: shr rbx, cl
    rbx = t114;

    // 0x1812d764a: xor rbx, r9
    rbx = t115;

    // 0x1812d764d: imul rbx, rdx
    rbx = t116;

    // 0x1812d7651: xor rbx, rax
    rbx = t117;

    // 0x1812d765e: xor rcx, rbx
    rcx = t118;

    // 0x1812d7661: mov dil, byte ptr [rbp - 1]
    rdi = t119;

    // 0x1812d7665: mov edx, edi
    rdx = t120;

    // 0x1812d7667: and dl, byte ptr [rbp - 0x20]
    rdx = t121;

    // 0x1812d7675: or rcx, rsi
    rcx = t122;

    // 0x1812d7678: sete dl
    rdx = t123;

    // 0x1812d7685: mov rbx, r11
    rbx = v4239;

    // 0x1812d7688: xor rbx, rsi
    rbx = t124;

    // 0x1812d768b: imul rbx, rsi
    rbx = t125;

    // 0x1812d768f: mov rcx, rbx
    rcx = v4708;

    // 0x1812d7692: shr rcx, 0x3c
    rcx = t126;

    // 0x1812d7696: mov r9, rbx
    r9 = v4708;

    // 0x1812d7699: shr r9, 0x20
    r9 = t127;

    // 0x1812d769d: shr r9, cl
    r9 = t128;

    // 0x1812d76aa: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2981;

    // 0x1812d76b1: mov r14, qword ptr [rbp - 0x98]
    r14 = v3013;

    // 0x1812d76bc: xor r9, rbx
    r9 = t129;

    // 0x1812d76bf: imul r9, rsi
    r9 = t130;

    // 0x1812d76c6: xor r9, rax
    r9 = t131;

    // 0x1812d76d8: sete bl
    rbx = t132;

    // 0x1812d76ea: mov r9, r11
    r9 = v4239;

    // 0x1812d76ed: xor r9, rsi
    r9 = t133;

    // 0x1812d76f0: imul r9, rsi
    r9 = t134;

    // 0x1812d76f4: mov rcx, r9
    rcx = v4818;

    // 0x1812d76f7: shr rcx, 0x3c
    rcx = t135;

    // 0x1812d76fb: mov rdx, r9
    rdx = v4818;

    // 0x1812d76fe: shr rdx, 0x20
    rdx = t136;

    // 0x1812d7702: shr rdx, cl
    rdx = t137;

    // 0x1812d7705: xor rdx, r9
    rdx = t138;

    // 0x1812d7708: imul rdx, rsi
    rdx = t139;

    // 0x1812d770c: xor rdx, rax
    rdx = t140;

    // 0x1812d770f: add r13, qword ptr [rbp - 0x60]
    r13 = v3665;

    // 0x1812d7713: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3395;

    // 0x1812d7717: sub rdx, rsi
    rdx = v4858;

    // 0x1812d771a: mov rax, rdx
    rax = v4875;

    // 0x1812d771d: sub rax, r13
    rax = v4883;

    // 0x1812d7720: sub rax, qword ptr [rbp - 0x10]
    rax = v4885;

    // 0x1812d7724: sub rax, r10
    rax = v4893;

    // 0x1812d7727: sub rax, r8
    rax = v4901;

    // 0x1812d7734: add rcx, rax
    rcx = t141;

    // 0x1812d7737: mov rax, qword ptr [rbp - 0x30]
    rax = v4226;

    // 0x1812d773b: add rax, rsi
    rax = v4927;

    // 0x1812d773e: add r13, rax
    r13 = v4929;

    // 0x1812d7741: add r13, qword ptr [rbp - 0x38]
    r13 = v4937;

    // 0x1812d7745: add r13, r8
    r13 = v4945;

    // 0x1812d7759: add r13, rcx
    r13 = v4967;

    // 0x1812d7766: mov r9, qword ptr [rbp - 0x20]
    r9 = v3009;

    // 0x1812d776d: sub r11, rsi
    r11 = t142;

    // 0x1812d777a: add rcx, r11
    rcx = t143;

    // 0x1812d777d: mov r8, qword ptr [rbp - 0x40]
    r8 = v4307;

    // 0x1812d7781: or r8, qword ptr [rbp - 0x48]
    r8 = t144;

    // 0x1812d778b: mov r10, rbx
    r10 = v4800;

    // 0x1812d778e: or r10, qword ptr [rbp - 0x18]
    r10 = v4671;

    // 0x1812d7792: mov r14, r10
    r14 = v5027;

    // 0x1812d7799: mov r11b, byte ptr [rbp - 2]
    r11 = t145;

    // 0x1812d77a0: or r8, qword ptr [rbp - 0x50]
    r8 = t146;

    // 0x1812d77a4: setne r8b
    r8 = t147;

    // 0x1812d77b5: or r8b, r11b
    r8 = t148;

    // 0x1812d77b8: and r8b, dil
    r8 = t149;

    // 0x1812d77bb: movzx esi, r8b
    rsi = t150;

    // 0x1812d77bf: or rsi, r14
    rsi = v5091;

    // 0x1812d77c2: imul rcx, rsi
    rcx = t151;

    // 0x1812d77c6: add r10, rcx
    r10 = t152;

    // 0x1812d77c9: mov r12, qword ptr [rbp - 0x58]
    r12 = v4162;

    // 0x1812d7806: mov r9, qword ptr [rbp - 0x78]
    r9 = v4254;

    // 0x1812d780a: mov r11, r9
    r11 = v5180;

    // 0x1812d780d: shr r11, cl
    r11 = t153;

    // 0x1812d7810: mov rcx, r9
    rcx = v5180;

    // 0x1812d7813: sub rcx, r11
    rcx = t154;

    // 0x1812d7816: imul rcx, rsi
    rcx = t155;

    // 0x1812d781a: add rcx, r11
    rcx = t156;

    // 0x1812d782f: and rcx, r9
    rcx = t157;

    // 0x1812d7832: mov r11, r9
    r11 = v5180;

    // 0x1812d7835: shr r11, 0x21
    r11 = t158;

    // 0x1812d783f: mov r9d, r11d
    r9 = t159;

    // 0x1812d7842: or r9d, r14d
    r9 = t160;

    // 0x1812d7845: sub r11d, r9d
    r11 = t161;

    // 0x1812d7848: add r11d, r14d
    r11 = t162;

    // 0x1812d784b: shl r11, 0x21
    r11 = t163;

    // 0x1812d784f: or rcx, r11
    rcx = t164;

    // 0x1812d7852: mov r9, qword ptr [rbp - 0x70]
    r9 = v3871;

    // 0x1812d7856: sub r9, rcx
    r9 = t165;

    // 0x1812d7859: imul r9, rsi
    r9 = t166;

    // 0x1812d785d: add r9, rcx
    r9 = t167;

    // 0x1812d7868: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2792;

    // 0x1812d786f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2835;

    // 0x1812d787c: mov r11, rcx
    r11 = v5332;

    // 0x1812d788c: imul rcx, rsi
    rcx = t168;

    // 0x1812d78a0: add rsi, rcx
    rsi = t169;

    // 0x1812d78ab: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4226;

    // 0x1812d78bf: add rcx, r15
    rcx = t170;

    // 0x1812d78c2: mov r9, qword ptr [rbp - 0x68]
    r9 = v4331;

    // 0x1812d78cd: sub r10, rcx
    r10 = v5427;

    // 0x1812d78dd: add rcx, r8
    rcx = v5147;

    // 0x1812d78ed: mov r10, qword ptr [rbp - 0x10]
    r10 = v5027;

    // 0x1812d78f5: add rdi, rsi
    rdi = v5463;

    // 0x1812d7905: sub rcx, qword ptr [rbp - 0x28]
    rcx = v5496;

    // 0x1812d790e: sub rdx, rcx
    rdx = v4875;

    // 0x1812d791b: add rsi, rdx
    rsi = t171;

    // 0x1812d7922: mov r8, qword ptr [rbp - 0x80]
    r8 = v4241;

    // 0x1812d7929: add rax, rcx
    rax = v5534;

    // 0x1812d7939: add rcx, rsi
    rcx = v5552;

    // 0x1812d7944: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3817;

    // 0x1812d794b: or rsi, qword ptr [rbp - 0xa8]
    rsi = v3623;

    // 0x1812d7978: add rax, rsi
    rax = v5600;

    // 0x1812d7983: sub rsi, rax
    rsi = v5596;

    // 0x1812d7990: add rdx, rsi
    rdx = v5622;

    // 0x1812d799e: sub rsi, rdx
    rsi = v5614;

    // 0x1812d79a1: mov rdi, rsi
    rdi = v5644;

    // 0x1812d79ae: add rsi, rdi
    rsi = v5654;

    // 0x1812d79b5: add rcx, r8
    rcx = v5532;

    // 0x1812d79b8: add rcx, rax
    rcx = v5668;

    // 0x1812d79bb: add rcx, rdx
    rcx = v5676;

    // 0x1812d79be: add rcx, rsi
    rcx = v5684;

    // 0x1812d79d8: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5477;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5560;

    // 0x18039059f: mov rsp, r12
    rsp = v5112;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;
    zmm0 = t178;
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;

    // 0x1803905d6: mov r12, rsp
    r12 = v6539;

    // 0x1812d6ffa: mov rbp, rsp
    rbp = v6631;

    // 0x1812d700c: mov r9, qword ptr [r12 + 0x198]
    r9 = v6592;

    // 0x1812d7045: mov r11, qword ptr [r12 + 0x170]
    r11 = v5374;

    // 0x1812d706f: mov rsi, rcx
    rsi = v6725;

    // 0x1812d7082: imul rdi, rax
    rdi = v6745;

    // 0x1812d70ca: imul rsi, rax
    rsi = v6822;

    // 0x1812d70e8: mov rbx, r9
    rbx = v6655;

    // 0x1812d7109: mov rdi, r11
    rdi = v6696;

    // 0x1812d710c: xor rdi, rsi
    rdi = t183;

    // 0x1812d710f: imul rdi, rsi
    rdi = t184;

    // 0x1812d7113: mov rcx, rdi
    rcx = v6904;

    // 0x1812d7116: shr rcx, 0x3c
    rcx = t185;

    // 0x1812d711a: mov rax, rdi
    rax = v6904;

    // 0x1812d711d: shr rax, 0x20
    rax = t186;

    // 0x1812d7121: shr rax, cl
    rax = t187;

    // 0x1812d712e: mov r9, r11
    r9 = v6696;

    // 0x1812d7131: xor r9, r8
    r9 = t188;

    // 0x1812d7134: imul r9, r8
    r9 = t189;

    // 0x1812d7138: mov rcx, r9
    rcx = v6944;

    // 0x1812d713b: shr rcx, 0x3c
    rcx = t190;

    // 0x1812d713f: mov r10, r9
    r10 = v6944;

    // 0x1812d7142: shr r10, 0x20
    r10 = t191;

    // 0x1812d7146: shr r10, cl
    r10 = t192;

    // 0x1812d7149: xor rax, rdi
    rax = t193;

    // 0x1812d714c: imul rax, rsi
    rax = t194;

    // 0x1812d7150: xor r10, r9
    r10 = t195;

    // 0x1812d7153: imul r10, r8
    r10 = t196;

    // 0x1812d7157: xor r10, rax
    r10 = t197;

    // 0x1812d7164: add rsi, r10
    rsi = t198;

    // 0x1812d7171: mov r8, r11
    r8 = v6696;

    // 0x1812d7174: xor r8, rdi
    r8 = t199;

    // 0x1812d7177: imul r8, rdi
    r8 = t200;

    // 0x1812d717b: mov rcx, r8
    rcx = v7023;

    // 0x1812d717e: shr rcx, 0x3c
    rcx = t201;

    // 0x1812d7182: mov r9, r8
    r9 = v7023;

    // 0x1812d7185: shr r9, 0x20
    r9 = t202;

    // 0x1812d7189: shr r9, cl
    r9 = t203;

    // 0x1812d718c: xor r9, r8
    r9 = t204;

    // 0x1812d718f: imul r9, rdi
    r9 = t205;

    // 0x1812d7193: xor r9, rax
    r9 = t206;

    // 0x1812d71a0: xor r8, r9
    r8 = t207;

    // 0x1812d71ad: mov r9, r11
    r9 = v6696;

    // 0x1812d71b7: xor r9, rdi
    r9 = t208;

    // 0x1812d71ba: imul r9, rdi
    r9 = t209;

    // 0x1812d71be: mov rcx, r9
    rcx = v7101;

    // 0x1812d71c1: shr rcx, 0x3c
    rcx = t210;

    // 0x1812d71c5: mov r10, r9
    r10 = v7101;

    // 0x1812d71c8: shr r10, 0x20
    r10 = t211;

    // 0x1812d71cc: shr r10, cl
    r10 = t212;

    // 0x1812d71cf: xor r10, r9
    r10 = t213;

    // 0x1812d71d2: imul r10, rdi
    r10 = t214;

    // 0x1812d71d6: xor r10, rax
    r10 = t215;

    // 0x1812d71e3: xor rcx, r10
    rcx = t216;

    // 0x1812d71e8: or rcx, r8
    rcx = t217;

    // 0x1812d71eb: sete dil
    rdi = t218;

    // 0x1812d71f9: mov r9, r11
    r9 = v6696;

    // 0x1812d71fc: xor r9, r8
    r9 = t219;

    // 0x1812d71ff: imul r9, r8
    r9 = t220;

    // 0x1812d7203: mov rcx, r9
    rcx = v7184;

    // 0x1812d7206: shr rcx, 0x3c
    rcx = t221;

    // 0x1812d720a: mov r10, r9
    r10 = v7184;

    // 0x1812d720d: shr r10, 0x20
    r10 = t222;

    // 0x1812d7211: shr r10, cl
    r10 = t223;

    // 0x1812d7214: xor r10, r9
    r10 = t224;

    // 0x1812d7217: imul r10, r8
    r10 = t225;

    // 0x1812d721b: xor r10, rax
    r10 = t226;

    // 0x1812d7230: sete al
    rax = t227;

    // 0x1812d7233: and eax, edi
    rax = t228;

    // 0x1812d7235: imul rax, rsi
    rax = t229;

    // 0x1812d7239: mov r14, rax
    r14 = v7253;

    // 0x1812d724b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1812d7261: mov r9, rax
    r9 = v7276;

    // 0x1812d7264: xor r9, rdi
    r9 = t230;

    // 0x1812d7267: imul r9, rdi
    r9 = t231;

    // 0x1812d726b: mov rcx, r9
    rcx = v7291;

    // 0x1812d726e: shr rcx, 0x3c
    rcx = t232;

    // 0x1812d7272: mov r8, r9
    r8 = v7291;

    // 0x1812d7275: shr r8, 0x20
    r8 = t233;

    // 0x1812d7279: shr r8, cl
    r8 = t234;

    // 0x1812d727c: xor r8, r9
    r8 = t235;

    // 0x1812d727f: imul r8, rdi
    r8 = t236;

    // 0x1812d728d: mov r10, rax
    r10 = v7276;

    // 0x1812d7290: xor r10, r9
    r10 = t237;

    // 0x1812d7293: imul r10, r9
    r10 = t238;

    // 0x1812d7297: mov rcx, r10
    rcx = v7342;

    // 0x1812d729a: shr rcx, 0x3c
    rcx = t239;

    // 0x1812d729e: mov rdi, r10
    rdi = v7342;

    // 0x1812d72a1: shr rdi, 0x20
    rdi = t240;

    // 0x1812d72a5: shr rdi, cl
    rdi = t241;

    // 0x1812d72a8: xor rdi, r10
    rdi = t242;

    // 0x1812d72ab: imul rdi, r9
    rdi = t243;

    // 0x1812d72af: xor r8, rdi
    r8 = t244;

    // 0x1812d72bc: mov r10, rax
    r10 = v7276;

    // 0x1812d72bf: xor r10, r9
    r10 = t245;

    // 0x1812d72c2: imul r10, r9
    r10 = t246;

    // 0x1812d72c6: mov rcx, r10
    rcx = v7400;

    // 0x1812d72c9: shr rcx, 0x3c
    rcx = t247;

    // 0x1812d72cd: mov r11, r10
    r11 = v7400;

    // 0x1812d72d0: shr r11, 0x20
    r11 = t248;

    // 0x1812d72d4: shr r11, cl
    r11 = t249;

    // 0x1812d72e1: xor rcx, r8
    rcx = t250;

    // 0x1812d72e4: xor r11, r10
    r11 = t251;

    // 0x1812d72e7: imul r11, r9
    r11 = t252;

    // 0x1812d72eb: xor r11, rdi
    r11 = t253;

    // 0x1812d72f8: xor r8, r11
    r8 = t254;

    // 0x1812d72fb: mov r11, rbx
    r11 = v6870;

    // 0x1812d7319: sub r9, r14
    r9 = t255;

    // 0x1812d7320: add r9, 0x5ec12
    r9 = t256;

    // 0x1812d7327: imul r9, r10
    r9 = v7519;

    // 0x1812d732b: mov r13, r9
    r13 = v7527;

    // 0x1812d7332: or r8, rcx
    r8 = t257;

    // 0x1812d7335: sete bl
    rbx = t258;

    // 0x1812d7342: mov r9, rax
    r9 = v7276;

    // 0x1812d7345: xor r9, r8
    r9 = t259;

    // 0x1812d7348: imul r9, r8
    r9 = t260;

    // 0x1812d734c: mov rcx, r9
    rcx = v7564;

    // 0x1812d734f: shr rcx, 0x3c
    rcx = t261;

    // 0x1812d7353: mov r10, r9
    r10 = v7564;

    // 0x1812d7356: shr r10, 0x20
    r10 = t262;

    // 0x1812d735a: shr r10, cl
    r10 = t263;

    // 0x1812d735d: xor r10, r9
    r10 = t264;

    // 0x1812d7360: imul r10, r8
    r10 = t265;

    // 0x1812d7364: and sil, bl
    rsi = t266;

    // 0x1812d7367: xor r10, rdi
    r10 = t267;

    // 0x1812d737a: sete r8b
    r8 = t268;

    // 0x1812d737e: mov r9, r8
    r9 = v7635;

    // 0x1812d7381: movzx ebx, sil
    rbx = t269;

    // 0x1812d738f: xor rax, r8
    rax = t270;

    // 0x1812d7392: imul rax, r8
    rax = t271;

    // 0x1812d7396: mov rcx, rax
    rcx = v7652;

    // 0x1812d7399: shr rcx, 0x3c
    rcx = t272;

    // 0x1812d739d: mov rsi, rax
    rsi = v7652;

    // 0x1812d73a0: shr rsi, 0x20
    rsi = t273;

    // 0x1812d73a4: shr rsi, cl
    rsi = t274;

    // 0x1812d73a7: and r9d, ebx
    r9 = t275;

    // 0x1812d73aa: mov r10, r9
    r10 = v7682;

    // 0x1812d73b4: xor rsi, rax
    rsi = t276;

    // 0x1812d73b7: imul rsi, r8
    rsi = t277;

    // 0x1812d73bb: xor rsi, rdi
    rsi = t278;

    // 0x1812d73be: lea rax, [r14 + r13]
    rax = t279;

    // 0x1812d73c2: sub rsi, rax
    rsi = t280;

    // 0x1812d73c5: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v5301;

    // 0x1812d73d7: mov r9, rcx
    r9 = v7730;

    // 0x1812d73da: mov rbx, rcx
    rbx = v7730;

    // 0x1812d73dd: xor r9, r8
    r9 = t281;

    // 0x1812d73e0: imul r9, r8
    r9 = t282;

    // 0x1812d73e4: mov rcx, r9
    rcx = v7745;

    // 0x1812d73e7: shr rcx, 0x3c
    rcx = t283;

    // 0x1812d73eb: mov rdi, r9
    rdi = v7745;

    // 0x1812d73ee: shr rdi, 0x20
    rdi = t284;

    // 0x1812d73f2: shr rdi, cl
    rdi = t285;

    // 0x1812d73ff: add r13, rsi
    r13 = t286;

    // 0x1812d7402: xor rdi, r9
    rdi = t287;

    // 0x1812d7405: imul rdi, r8
    rdi = t288;

    // 0x1812d7413: mov r9, rbx
    r9 = v7736;

    // 0x1812d7416: xor r9, r8
    r9 = t289;

    // 0x1812d7419: imul r9, r8
    r9 = t290;

    // 0x1812d741d: mov rcx, r9
    rcx = v7806;

    // 0x1812d7420: shr rcx, 0x3c
    rcx = t291;

    // 0x1812d7424: mov rsi, r9
    rsi = v7806;

    // 0x1812d7427: shr rsi, 0x20
    rsi = t292;

    // 0x1812d742b: shr rsi, cl
    rsi = t293;

    // 0x1812d742e: xor rsi, r9
    rsi = t294;

    // 0x1812d7431: imul rsi, r8
    rsi = t295;

    // 0x1812d7435: xor rdi, rsi
    rdi = t296;

    // 0x1812d7442: xor rcx, rdi
    rcx = t297;

    // 0x1812d7445: mov r14, rcx
    r14 = v7855;

    // 0x1812d7456: mov r8, rbx
    r8 = v7736;

    // 0x1812d7459: xor r8, rdi
    r8 = t298;

    // 0x1812d745c: imul r8, rdi
    r8 = t299;

    // 0x1812d7460: mov rcx, r8
    rcx = v7886;

    // 0x1812d7463: shr rcx, 0x3c
    rcx = t300;

    // 0x1812d7467: mov r9, r8
    r9 = v7886;

    // 0x1812d746a: shr r9, 0x20
    r9 = t301;

    // 0x1812d746e: shr r9, cl
    r9 = t302;

    // 0x1812d7471: xor r9, r8
    r9 = t303;

    // 0x1812d7474: imul r9, rdi
    r9 = t304;

    // 0x1812d7478: xor r9, rsi
    r9 = t305;

    // 0x1812d7485: xor rdi, r9
    rdi = t306;

    // 0x1812d748c: imul r13, r10
    r13 = t307;

    // 0x1812d7493: mov r10b, byte ptr [rbp - 0x18]
    r10 = t308;

    // 0x1812d749a: add rax, r13
    rax = t309;

    // 0x1812d74a7: sub r8, rax
    r8 = t310;

    // 0x1812d74bc: mov rcx, r14
    rcx = v7862;

    // 0x1812d74bf: or rcx, rdi
    rcx = t311;

    // 0x1812d74c2: sete dil
    rdi = t312;

    // 0x1812d74d0: mov r9, r12
    r9 = v6548;

    // 0x1812d74d3: mov r12, rbx
    r12 = v7736;

    // 0x1812d74d6: mov r14, rbx
    r14 = v7736;

    // 0x1812d74dd: xor r12, r8
    r12 = t313;

    // 0x1812d74e0: imul r12, r8
    r12 = t314;

    // 0x1812d74e4: mov rcx, r12
    rcx = v8051;

    // 0x1812d74e7: shr rcx, 0x3c
    rcx = t315;

    // 0x1812d74eb: mov rbx, r12
    rbx = v8051;

    // 0x1812d74ee: shr rbx, 0x20
    rbx = t316;

    // 0x1812d74f2: shr rbx, cl
    rbx = t317;

    // 0x1812d74f9: mov rcx, qword ptr [r9]
    rcx = v6571;

    // 0x1812d7500: mov r11, qword ptr [r9 + 0x38]
    r11 = v5104;

    // 0x1812d750c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v5205;

    // 0x1812d7525: xor rbx, r12
    rbx = t318;

    // 0x1812d7528: imul rbx, r8
    rbx = t319;

    // 0x1812d752c: and dil, r10b
    rdi = t320;

    // 0x1812d752f: xor rbx, rsi
    rbx = t321;

    // 0x1812d753c: xor rcx, rbx
    rcx = t322;

    // 0x1812d7548: sete dl
    rdx = t323;

    // 0x1812d7551: mov r8, rdx
    r8 = v8196;

    // 0x1812d7562: mov rdi, r14
    rdi = v8031;

    // 0x1812d7565: xor rdi, rdx
    rdi = t324;

    // 0x1812d7568: imul rdi, rdx
    rdi = t325;

    // 0x1812d756c: mov rcx, rdi
    rcx = v8227;

    // 0x1812d756f: shr rcx, 0x3c
    rcx = t326;

    // 0x1812d7573: mov r15, rdi
    r15 = v8227;

    // 0x1812d7576: shr r15, 0x20
    r15 = t327;

    // 0x1812d757a: shr r15, cl
    r15 = t328;

    // 0x1812d757d: xor r15, rdi
    r15 = t329;

    // 0x1812d7580: imul r15, rdx
    r15 = t330;

    // 0x1812d7584: xor r15, rsi
    r15 = t331;

    // 0x1812d7587: mov rcx, r15
    rcx = v8267;

    // 0x1812d758a: sub rcx, rax
    rcx = t332;

    // 0x1812d758d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7999;

    // 0x1812d7591: sub rcx, rdx
    rcx = v8276;

    // 0x1812d759e: add r10, rcx
    r10 = t333;

    // 0x1812d75ad: add rax, rcx
    rax = v7968;

    // 0x1812d75ba: mov rbx, r11
    rbx = v8104;

    // 0x1812d75bd: xor rbx, rsi
    rbx = t334;

    // 0x1812d75c0: imul rbx, rsi
    rbx = t335;

    // 0x1812d75c4: mov rcx, rbx
    rcx = v8340;

    // 0x1812d75c7: shr rcx, 0x3c
    rcx = t336;

    // 0x1812d75cb: mov rdx, rbx
    rdx = v8340;

    // 0x1812d75ce: shr rdx, 0x20
    rdx = t337;

    // 0x1812d75d2: shr rdx, cl
    rdx = t338;

    // 0x1812d75df: sub r8, rax
    r8 = t339;

    // 0x1812d75e2: xor rdx, rbx
    rdx = t340;

    // 0x1812d75e5: imul rdx, rsi
    rdx = t341;

    // 0x1812d75f3: mov rbx, r11
    rbx = v8104;

    // 0x1812d75f6: xor rbx, rsi
    rbx = t342;

    // 0x1812d75f9: imul rbx, rsi
    rbx = t343;

    // 0x1812d75fd: mov rcx, rbx
    rcx = v8401;

    // 0x1812d7600: shr rcx, 0x3c
    rcx = t344;

    // 0x1812d7604: mov rax, rbx
    rax = v8401;

    // 0x1812d7607: shr rax, 0x20
    rax = t345;

    // 0x1812d760b: shr rax, cl
    rax = t346;

    // 0x1812d760e: xor rax, rbx
    rax = t347;

    // 0x1812d7611: imul rax, rsi
    rax = t348;

    // 0x1812d7615: xor rdx, rax
    rdx = t349;

    // 0x1812d7622: xor rsi, rdx
    rsi = t350;

    // 0x1812d762f: mov r9, r11
    r9 = v8104;

    // 0x1812d7632: xor r9, rdx
    r9 = t351;

    // 0x1812d7635: imul r9, rdx
    r9 = t352;

    // 0x1812d7639: mov rcx, r9
    rcx = v8468;

    // 0x1812d763c: shr rcx, 0x3c
    rcx = t353;

    // 0x1812d7640: mov rbx, r9
    rbx = v8468;

    // 0x1812d7643: shr rbx, 0x20
    rbx = t354;

    // 0x1812d7647: shr rbx, cl
    rbx = t355;

    // 0x1812d764a: xor rbx, r9
    rbx = t356;

    // 0x1812d764d: imul rbx, rdx
    rbx = t357;

    // 0x1812d7651: xor rbx, rax
    rbx = t358;

    // 0x1812d765e: xor rcx, rbx
    rcx = t359;

    // 0x1812d7661: mov dil, byte ptr [rbp - 1]
    rdi = t360;

    // 0x1812d7665: mov edx, edi
    rdx = t361;

    // 0x1812d7667: and dl, byte ptr [rbp - 0x20]
    rdx = t362;

    // 0x1812d7675: or rcx, rsi
    rcx = t363;

    // 0x1812d7678: sete dl
    rdx = t364;

    // 0x1812d7685: mov rbx, r11
    rbx = v8104;

    // 0x1812d7688: xor rbx, rsi
    rbx = t365;

    // 0x1812d768b: imul rbx, rsi
    rbx = t366;

    // 0x1812d768f: mov rcx, rbx
    rcx = v8573;

    // 0x1812d7692: shr rcx, 0x3c
    rcx = t367;

    // 0x1812d7696: mov r9, rbx
    r9 = v8573;

    // 0x1812d7699: shr r9, 0x20
    r9 = t368;

    // 0x1812d769d: shr r9, cl
    r9 = t369;

    // 0x1812d76aa: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6842;

    // 0x1812d76b1: mov r14, qword ptr [rbp - 0x98]
    r14 = v6874;

    // 0x1812d76bc: xor r9, rbx
    r9 = t370;

    // 0x1812d76bf: imul r9, rsi
    r9 = t371;

    // 0x1812d76c6: xor r9, rax
    r9 = t372;

    // 0x1812d76d8: sete bl
    rbx = t373;

    // 0x1812d76ea: mov r9, r11
    r9 = v8104;

    // 0x1812d76ed: xor r9, rsi
    r9 = t374;

    // 0x1812d76f0: imul r9, rsi
    r9 = t375;

    // 0x1812d76f4: mov rcx, r9
    rcx = v8683;

    // 0x1812d76f7: shr rcx, 0x3c
    rcx = t376;

    // 0x1812d76fb: mov rdx, r9
    rdx = v8683;

    // 0x1812d76fe: shr rdx, 0x20
    rdx = t377;

    // 0x1812d7702: shr rdx, cl
    rdx = t378;

    // 0x1812d7705: xor rdx, r9
    rdx = t379;

    // 0x1812d7708: imul rdx, rsi
    rdx = t380;

    // 0x1812d770c: xor rdx, rax
    rdx = t381;

    // 0x1812d770f: add r13, qword ptr [rbp - 0x60]
    r13 = t382;

    // 0x1812d7713: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7257;

    // 0x1812d7717: sub rdx, rsi
    rdx = t383;

    // 0x1812d771a: mov rax, rdx
    rax = v8740;

    // 0x1812d771d: sub rax, r13
    rax = t384;

    // 0x1812d7720: sub rax, qword ptr [rbp - 0x10]
    rax = v8750;

    // 0x1812d7724: sub rax, r10
    rax = v8758;

    // 0x1812d7727: sub rax, r8
    rax = v8766;

    // 0x1812d7734: add rcx, rax
    rcx = t385;

    // 0x1812d7737: mov rax, qword ptr [rbp - 0x30]
    rax = v8091;

    // 0x1812d773b: add rax, rsi
    rax = t386;

    // 0x1812d773e: add r13, rax
    r13 = t387;

    // 0x1812d7741: add r13, qword ptr [rbp - 0x38]
    r13 = v8802;

    // 0x1812d7745: add r13, r8
    r13 = v8810;

    // 0x1812d7756: add r13, rsi
    r13 = t388;

    // 0x1812d7759: add r13, rcx
    r13 = v8832;

    // 0x1812d7766: mov r9, qword ptr [rbp - 0x20]
    r9 = v6870;

    // 0x1812d776d: sub r11, rsi
    r11 = t389;

    // 0x1812d777a: add rcx, r11
    rcx = t390;

    // 0x1812d777d: mov r8, qword ptr [rbp - 0x40]
    r8 = v8172;

    // 0x1812d7781: or r8, qword ptr [rbp - 0x48]
    r8 = t391;

    // 0x1812d778b: mov r10, rbx
    r10 = v8665;

    // 0x1812d778e: or r10, qword ptr [rbp - 0x18]
    r10 = v8536;

    // 0x1812d7792: mov r14, r10
    r14 = v8892;

    // 0x1812d7799: mov r11b, byte ptr [rbp - 2]
    r11 = t392;

    // 0x1812d77a0: or r8, qword ptr [rbp - 0x50]
    r8 = t393;

    // 0x1812d77a4: setne r8b
    r8 = t394;

    // 0x1812d77b5: or r8b, r11b
    r8 = t395;

    // 0x1812d77b8: and r8b, dil
    r8 = t396;

    // 0x1812d77bb: movzx esi, r8b
    rsi = t397;

    // 0x1812d77bf: or rsi, r14
    rsi = v8956;

    // 0x1812d77c2: imul rcx, rsi
    rcx = t398;

    // 0x1812d77c6: add r10, rcx
    r10 = t399;

    // 0x1812d77c9: mov r12, qword ptr [rbp - 0x58]
    r12 = v8027;

    // 0x1812d7806: mov r9, qword ptr [rbp - 0x78]
    r9 = v8119;

    // 0x1812d780a: mov r11, r9
    r11 = v9045;

    // 0x1812d780d: shr r11, cl
    r11 = t400;

    // 0x1812d7810: mov rcx, r9
    rcx = v9045;

    // 0x1812d7813: sub rcx, r11
    rcx = t401;

    // 0x1812d7816: imul rcx, rsi
    rcx = t402;

    // 0x1812d781a: add rcx, r11
    rcx = t403;

    // 0x1812d782f: and rcx, r9
    rcx = t404;

    // 0x1812d7832: mov r11, r9
    r11 = v9045;

    // 0x1812d7835: shr r11, 0x21
    r11 = t405;

    // 0x1812d783f: mov r9d, r11d
    r9 = t406;

    // 0x1812d7842: or r9d, r14d
    r9 = t407;

    // 0x1812d7845: sub r11d, r9d
    r11 = t408;

    // 0x1812d7848: add r11d, r14d
    r11 = t409;

    // 0x1812d784b: shl r11, 0x21
    r11 = t410;

    // 0x1812d784f: or rcx, r11
    rcx = t411;

    // 0x1812d7852: mov r9, qword ptr [rbp - 0x70]
    r9 = v7736;

    // 0x1812d7856: sub r9, rcx
    r9 = t412;

    // 0x1812d7859: imul r9, rsi
    r9 = t413;

    // 0x1812d785d: add r9, rcx
    r9 = t414;

    // 0x1812d7868: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6653;

    // 0x1812d786f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6696;

    // 0x1812d7876: sub rcx, r9
    rcx = t415;

    // 0x1812d7879: sub rcx, rdi
    rcx = t416;

    // 0x1812d787c: mov r11, rcx
    r11 = v9197;

    // 0x1812d7889: add rcx, r11
    rcx = t417;

    // 0x1812d788c: imul rcx, rsi
    rcx = t418;

    // 0x1812d78a0: add rsi, rcx
    rsi = t419;

    // 0x1812d78ab: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8091;

    // 0x1812d78bf: add rcx, r15
    rcx = t420;

    // 0x1812d78c2: mov r9, qword ptr [rbp - 0x68]
    r9 = v8196;

    // 0x1812d78cd: sub r10, rcx
    r10 = v9292;

    // 0x1812d78dd: add rcx, r8
    rcx = v9012;

    // 0x1812d78ed: mov r10, qword ptr [rbp - 0x10]
    r10 = v8892;

    // 0x1812d78f5: add rdi, rsi
    rdi = v9328;

    // 0x1812d7905: sub rcx, qword ptr [rbp - 0x28]
    rcx = t421;

    // 0x1812d790e: sub rdx, rcx
    rdx = v8740;

    // 0x1812d791b: add rsi, rdx
    rsi = t422;

    // 0x1812d7922: mov r8, qword ptr [rbp - 0x80]
    r8 = v8106;

    // 0x1812d7926: add rax, r8
    rax = t423;

    // 0x1812d7929: add rax, rcx
    rax = v9399;

    // 0x1812d7936: add rcx, rax
    rcx = t424;

    // 0x1812d7939: add rcx, rsi
    rcx = v9417;

    // 0x1812d7944: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7682;

    // 0x1812d794b: or rsi, qword ptr [rbp - 0xa8]
    rsi = t425;

    // 0x1812d795c: imul rcx, rsi
    rcx = t426;

    // 0x1812d796a: imul rsi, rax
    rsi = t427;

    // 0x1812d7978: add rax, rsi
    rax = t428;

    // 0x1812d7983: sub rsi, rax
    rsi = v9461;

    // 0x1812d7990: add rdx, rsi
    rdx = t429;

    // 0x1812d7993: add rdx, 0x5e6e7
    rdx = t430;

    // 0x1812d799e: sub rsi, rdx
    rsi = v9479;

    // 0x1812d79a1: mov rdi, rsi
    rdi = v9509;

    // 0x1812d79ae: add rsi, rdi
    rsi = t431;

    // 0x1812d79b5: add rcx, r8
    rcx = t432;

    // 0x1812d79b8: add rcx, rax
    rcx = v9533;

    // 0x1812d79bb: add rcx, rdx
    rcx = v9541;

    // 0x1812d79be: add rcx, rsi
    rcx = v9549;

    // 0x1812d79cb: add rax, rcx
    rax = t433;

    // 0x1812d79ce: add rax, r13
    rax = t434;

    // 0x1812d79d8: pop rbp
    rbp = v5726;

    // 0x1803ef19a: mov rsp, r12
    rsp = v8977;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8969;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9070;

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
    r9 = v9166;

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
    rax = v9239;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ef1aa: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t442;
    *(uint8_t*)0x7fff001fee7e = t443;
    *(uint8_t*)0x7fff001fee7d = t444;
    *(uint8_t*)0x7fff001fee7c = t445;
    *(uint8_t*)0x7fff001fee7b = t446;
    *(uint8_t*)0x7fff001fee7a = t447;
    *(uint8_t*)0x7fff001fee79 = t448;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t456;
    *(uint8_t*)0x7fff001feebe = t457;
    *(uint8_t*)0x7fff001feebd = t458;
    *(uint8_t*)0x7fff001feebc = t459;
    *(uint8_t*)0x7fff001feebb = t460;
    *(uint8_t*)0x7fff001feeba = t461;
    *(uint8_t*)0x7fff001feeb9 = t462;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t463;
    *(uint8_t*)0x7fff001feec6 = t464;
    *(uint8_t*)0x7fff001feec5 = t465;
    *(uint8_t*)0x7fff001feec4 = t466;
    *(uint8_t*)0x7fff001feec3 = t467;
    *(uint8_t*)0x7fff001feec2 = t468;
    *(uint8_t*)0x7fff001feec1 = t469;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t470;
    *(uint8_t*)0x7fff001feee6 = t471;
    *(uint8_t*)0x7fff001feee5 = t472;
    *(uint8_t*)0x7fff001feee4 = t473;
    *(uint8_t*)0x7fff001feee3 = t474;
    *(uint8_t*)0x7fff001feee2 = t475;
    *(uint8_t*)0x7fff001feee1 = t476;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t477;
    *(uint8_t*)0x7fff001feefe = t478;
    *(uint8_t*)0x7fff001feefd = t479;
    *(uint8_t*)0x7fff001feefc = t480;
    *(uint8_t*)0x7fff001feefb = t481;
    *(uint8_t*)0x7fff001feefa = t482;
    *(uint8_t*)0x7fff001feef9 = t483;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t484;
    *(uint8_t*)0x7fff001fef0e = t485;
    *(uint8_t*)0x7fff001fef0d = t486;
    *(uint8_t*)0x7fff001fef0c = t487;
    *(uint8_t*)0x7fff001fef0b = t488;
    *(uint8_t*)0x7fff001fef0a = t489;
    *(uint8_t*)0x7fff001fef09 = t490;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t491;
    *(uint8_t*)0x7fff001fef36 = t492;
    *(uint8_t*)0x7fff001fef35 = t493;
    *(uint8_t*)0x7fff001fef34 = t494;
    *(uint8_t*)0x7fff001fef33 = t495;
    *(uint8_t*)0x7fff001fef32 = t496;
    *(uint8_t*)0x7fff001fef31 = t497;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t505;
    *(uint8_t*)0x7fff001fef7e = t506;
    *(uint8_t*)0x7fff001fef7d = t507;
    *(uint8_t*)0x7fff001fef7c = t508;
    *(uint8_t*)0x7fff001fef7b = t509;
    *(uint8_t*)0x7fff001fef7a = t510;
    *(uint8_t*)0x7fff001fef79 = t511;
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
    *(uint8_t*)0x7fff001fefbf = t512;
    *(uint8_t*)0x7fff001fefbe = t513;
    *(uint8_t*)0x7fff001fefbd = t514;
    *(uint8_t*)0x7fff001fefbc = t515;
    *(uint8_t*)0x7fff001fefbb = t516;
    *(uint8_t*)0x7fff001fefba = t517;
    *(uint8_t*)0x7fff001fefb9 = t518;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b1b2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180189de2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180189df3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812d6ff9: push rbp
    *(uint8_t*)0x7fff001fee37 = t512;
    *(uint8_t*)0x7fff001fee36 = t513;
    *(uint8_t*)0x7fff001fee35 = t514;
    *(uint8_t*)0x7fff001fee34 = t515;
    *(uint8_t*)0x7fff001fee33 = t516;
    *(uint8_t*)0x7fff001fee32 = t517;
    *(uint8_t*)0x7fff001fee31 = t518;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812d702b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa9b30b04902eaeb0;

    // 0x1812d703e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcdc5af6f114063f6;

    // 0x1812d7057: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcdc5af6f114063f5;

    // 0x1812d7089: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1812d70d4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x61;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0x1c;
    *(uint8_t*)0x7fff001fed94 = 0xb3;
    *(uint8_t*)0x7fff001fed93 = 0x89;
    *(uint8_t*)0x7fff001fed92 = 0xc7;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v2981;

    // 0x1812d70f8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xca;
    *(uint8_t*)0x7fff001fed9e = 0xc2;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0xd9;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0x69;
    *(uint64_t*)0x7fff001fed98 = v3013;

    // 0x1812d71b0: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x1812d7228: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5a38f06ead0ab6ff;

    // 0x1812d7248: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfd88463e00fa9ab4;

    // 0x1812d72fe: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1812d7308: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3623;

    // 0x1812d731c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x1812d732e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3665;

    // 0x1812d7377: cmp r10, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1812d73ad: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3817;

    // 0x1812d7448: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t520;
    *(uint8_t*)0x7fff001fedee = t521;
    *(uint8_t*)0x7fff001feded = t522;
    *(uint8_t*)0x7fff001fedec = t523;
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint64_t*)0x7fff001fede8 = v3990;

    // 0x1812d7488: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t527;
    *(uint8_t*)0x7fff001fede6 = t528;
    *(uint8_t*)0x7fff001fede5 = t529;
    *(uint8_t*)0x7fff001fede4 = t530;
    *(uint8_t*)0x7fff001fede3 = t531;
    *(uint8_t*)0x7fff001fede2 = t532;
    *(uint8_t*)0x7fff001fede1 = t533;
    *(uint64_t*)0x7fff001fede0 = v4070;

    // 0x1812d74ad: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4121;

    // 0x1812d74b8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4134;

    // 0x1812d74d9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t534;
    *(uint8_t*)0x7fff001fedc6 = t535;
    *(uint8_t*)0x7fff001fedc5 = t536;
    *(uint8_t*)0x7fff001fedc4 = t537;
    *(uint8_t*)0x7fff001fedc3 = t538;
    *(uint8_t*)0x7fff001fedc2 = t539;
    *(uint8_t*)0x7fff001fedc1 = t540;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x1812d74f5: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4162;

    // 0x1812d74fc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4226;

    // 0x1812d7508: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4241;

    // 0x1812d7513: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t541;
    *(uint8_t*)0x7fff001fedbe = t542;
    *(uint8_t*)0x7fff001fedbd = t543;
    *(uint8_t*)0x7fff001fedbc = t544;
    *(uint8_t*)0x7fff001fedbb = t545;
    *(uint8_t*)0x7fff001fedba = t546;
    *(uint8_t*)0x7fff001fedb9 = t547;
    *(uint64_t*)0x7fff001fedb8 = v4254;

    // 0x1812d7521: mov qword ptr [rcx + rdx], r15
    *(uint64_t*)0x7fff001fed70 = v2934;

    // 0x1812d753f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t548;
    *(uint8_t*)0x7fff001fedf6 = t549;
    *(uint8_t*)0x7fff001fedf5 = t550;
    *(uint8_t*)0x7fff001fedf4 = t551;
    *(uint8_t*)0x7fff001fedf3 = t552;
    *(uint8_t*)0x7fff001fedf2 = t553;
    *(uint8_t*)0x7fff001fedf1 = t554;
    *(uint64_t*)0x7fff001fedf0 = v4307;

    // 0x1812d7554: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4331;

    // 0x1812d75a9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4443;

    // 0x1812d7665: mov edx, edi
    *(bytes<0>*)<sym> = t555;

    // 0x1812d766d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4671;

    // 0x1812d76b8: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001fed77 = 0xca;
    *(uint8_t*)0x7fff001fed76 = 0xc2;
    *(uint8_t*)0x7fff001fed75 = 0x73;
    *(uint8_t*)0x7fff001fed74 = 0xd9;
    *(uint8_t*)0x7fff001fed73 = 0x9c;
    *(uint8_t*)0x7fff001fed72 = 0xac;
    *(uint8_t*)0x7fff001fed71 = 0x69;
    *(uint64_t*)0x7fff001fed70 = v4741;

    // 0x1812d76d5: cmp r9, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x1812d7795: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5027;

    // 0x1812d77bb: movzx esi, r8b
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x1812d77cd: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v4975;

    // 0x1812d77d1: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t559;
    *(uint8_t*)0x7fff001fee7e = t560;
    *(uint8_t*)0x7fff001fee7d = t561;
    *(uint8_t*)0x7fff001fee7c = t562;
    *(uint8_t*)0x7fff001fee7b = t563;
    *(uint8_t*)0x7fff001fee7a = t564;
    *(uint8_t*)0x7fff001fee79 = t565;
    *(uint64_t*)0x7fff001fee78 = v5104;

    // 0x1812d781d: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t566;
    *(uint8_t*)0x7fff001feec6 = t567;
    *(uint8_t*)0x7fff001feec5 = t568;
    *(uint8_t*)0x7fff001feec4 = t569;
    *(uint8_t*)0x7fff001feec3 = t570;
    *(uint8_t*)0x7fff001feec2 = t571;
    *(uint8_t*)0x7fff001feec1 = t572;
    *(uint64_t*)0x7fff001feec0 = v5205;

    // 0x1812d783f: mov r9d, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x1812d7842: or r9d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1812d7845: sub r11d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x1812d7848: add r11d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x1812d7860: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t577;
    *(uint8_t*)0x7fff001fef0e = t578;
    *(uint8_t*)0x7fff001fef0d = t579;
    *(uint8_t*)0x7fff001fef0c = t580;
    *(uint8_t*)0x7fff001fef0b = t581;
    *(uint8_t*)0x7fff001fef0a = t582;
    *(uint8_t*)0x7fff001fef09 = t583;
    *(uint64_t*)0x7fff001fef08 = v5301;

    // 0x1812d78a3: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t584;
    *(uint8_t*)0x7fff001fefb6 = t585;
    *(uint8_t*)0x7fff001fefb5 = t586;
    *(uint8_t*)0x7fff001fefb4 = t587;
    *(uint8_t*)0x7fff001fefb3 = t588;
    *(uint8_t*)0x7fff001fefb2 = t589;
    *(uint8_t*)0x7fff001fefb1 = t590;
    *(uint64_t*)0x7fff001fefb0 = v5374;

    // 0x1812d78f8: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5477;

    // 0x1812d793c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5560;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5730;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5383;
    *(uint8_t*)0x7fff001fefee = v5384;
    *(uint8_t*)0x7fff001fefed = v5385;
    *(uint8_t*)0x7fff001fefec = v5386;
    *(uint8_t*)0x7fff001fefeb = v5387;
    *(uint8_t*)0x7fff001fefea = v5388;
    *(uint8_t*)0x7fff001fefe9 = v5389;
    *(uint128_t*)0x7fff001fefe8 = v5816;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t592;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5937;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t593;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5968;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v6059;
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
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5310;
    *(uint8_t*)0x7fff001fef46 = v5311;
    *(uint8_t*)0x7fff001fef45 = v5312;
    *(uint8_t*)0x7fff001fef44 = v5313;
    *(uint8_t*)0x7fff001fef43 = v5314;
    *(uint8_t*)0x7fff001fef42 = v5315;
    *(uint8_t*)0x7fff001fef41 = v5316;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6150;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v6181;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6212;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5214;
    *(uint8_t*)0x7fff001feefe = v5215;
    *(uint8_t*)0x7fff001feefd = v5216;
    *(uint8_t*)0x7fff001feefc = v5217;
    *(uint8_t*)0x7fff001feefb = v5218;
    *(uint8_t*)0x7fff001feefa = v5219;
    *(uint8_t*)0x7fff001feef9 = v5220;
    *(uint128_t*)0x7fff001feef8 = v6273;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2294;
    *(uint8_t*)0x7fff001feef6 = v2295;
    *(uint8_t*)0x7fff001feef5 = v2296;
    *(uint8_t*)0x7fff001feef4 = v2297;
    *(uint8_t*)0x7fff001feef3 = v2298;
    *(uint8_t*)0x7fff001feef2 = v2299;
    *(uint8_t*)0x7fff001feef1 = v2300;
    *(uint8_t*)0x7fff001feef0 = v2301;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6304;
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
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5126;
    *(uint8_t*)0x7fff001feeb6 = v5127;
    *(uint8_t*)0x7fff001feeb5 = v5128;
    *(uint8_t*)0x7fff001feeb4 = v5129;
    *(uint8_t*)0x7fff001feeb3 = v5130;
    *(uint8_t*)0x7fff001feeb2 = v5131;
    *(uint8_t*)0x7fff001feeb1 = v5132;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6425;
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
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5115;
    *(uint8_t*)0x7fff001fee7e = v5116;
    *(uint8_t*)0x7fff001fee7d = v5117;
    *(uint8_t*)0x7fff001fee7c = v5118;
    *(uint8_t*)0x7fff001fee7b = v5119;
    *(uint8_t*)0x7fff001fee7a = v5120;
    *(uint8_t*)0x7fff001fee79 = v5121;
    *(uint128_t*)0x7fff001fee78 = v6516;

    // 0x180013e36: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6571;

    // 0x180013e47: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6592;

    // 0x1812d6ff9: push rbp
    *(uint8_t*)0x7fff001fee67 = t602;
    *(uint8_t*)0x7fff001fee66 = t603;
    *(uint8_t*)0x7fff001fee65 = t604;
    *(uint8_t*)0x7fff001fee64 = t605;
    *(uint8_t*)0x7fff001fee63 = t606;
    *(uint8_t*)0x7fff001fee62 = t607;
    *(uint8_t*)0x7fff001fee61 = t608;
    *(uint64_t*)0x7fff001fee60 = v5726;

    // 0x1812d702b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc2dd3de0603b14c4;

    // 0x1812d7031: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee5f = 0x0;

    // 0x1812d703e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6efe24ae14cca0a;

    // 0x1812d7057: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6efe24ae14cca09;

    // 0x1812d705d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee5e = 0x1;

    // 0x1812d7089: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v6653;

    // 0x1812d70d4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x61;
    *(uint8_t*)0x7fff001fedc6 = 0x31;
    *(uint8_t*)0x7fff001fedc5 = 0x1c;
    *(uint8_t*)0x7fff001fedc4 = 0xb3;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0xc7;
    *(uint8_t*)0x7fff001fedc1 = 0xdf;
    *(uint64_t*)0x7fff001fedc0 = v6842;

    // 0x1812d70f8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedcf = 0xf5;
    *(uint8_t*)0x7fff001fedce = 0x9c;
    *(uint8_t*)0x7fff001fedcd = 0x1e;
    *(uint8_t*)0x7fff001fedcc = 0xf6;
    *(uint8_t*)0x7fff001fedcb = 0x6c;
    *(uint8_t*)0x7fff001fedca = 0xc7;
    *(uint8_t*)0x7fff001fedc9 = 0xef;
    *(uint64_t*)0x7fff001fedc8 = v6874;

    // 0x1812d71b0: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fedb7 = t609;
    *(uint8_t*)0x7fff001fedb6 = t610;
    *(uint8_t*)0x7fff001fedb5 = t611;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint8_t*)0x7fff001fedb3 = t613;
    *(uint8_t*)0x7fff001fedb2 = t614;
    *(uint8_t*)0x7fff001fedb1 = t615;
    *(uint64_t*)0x7fff001fedb0 = v6696;

    // 0x1812d7228: cmp r10, rax
    *(bytes<0>*)<sym> = t616;

    // 0x1812d7233: and eax, edi
    *(bytes<0>*)<sym> = t617;

    // 0x1812d7248: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x16b27919d10700c8;

    // 0x1812d72fe: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0x12;
    *(uint8_t*)0x7fff001fee43 = 0xf5;
    *(uint8_t*)0x7fff001fee42 = 0x95;
    *(uint8_t*)0x7fff001fee41 = 0x41;
    *(uint64_t*)0x7fff001fee40 = v6870;

    // 0x1812d7308: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7485;

    // 0x1812d731c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee3f = t618;
    *(uint8_t*)0x7fff001fee3e = t619;
    *(uint8_t*)0x7fff001fee3d = t620;
    *(uint8_t*)0x7fff001fee3c = t621;
    *(uint8_t*)0x7fff001fee3b = t622;
    *(uint8_t*)0x7fff001fee3a = t623;
    *(uint8_t*)0x7fff001fee39 = t624;
    *(uint64_t*)0x7fff001fee38 = v7257;

    // 0x1812d732e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee07 = t625;
    *(uint8_t*)0x7fff001fee06 = t626;
    *(uint8_t*)0x7fff001fee05 = t627;
    *(uint8_t*)0x7fff001fee04 = t628;
    *(uint8_t*)0x7fff001fee03 = t629;
    *(uint8_t*)0x7fff001fee02 = t630;
    *(uint8_t*)0x7fff001fee01 = t631;
    *(uint64_t*)0x7fff001fee00 = v7527;

    // 0x1812d7377: cmp r10, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x1812d7381: movzx ebx, sil
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x1812d73a7: and r9d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x1812d73ad: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001feddf = t636;
    *(uint8_t*)0x7fff001fedde = t637;
    *(uint8_t*)0x7fff001feddd = t638;
    *(uint8_t*)0x7fff001feddc = t639;
    *(uint8_t*)0x7fff001feddb = t640;
    *(uint8_t*)0x7fff001fedda = t641;
    *(uint8_t*)0x7fff001fedd9 = t642;
    *(uint64_t*)0x7fff001fedd8 = v7682;

    // 0x1812d7448: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v7855;

    // 0x1812d7488: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fee17 = t650;
    *(uint8_t*)0x7fff001fee16 = t651;
    *(uint8_t*)0x7fff001fee15 = t652;
    *(uint8_t*)0x7fff001fee14 = t653;
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint64_t*)0x7fff001fee10 = v7935;

    // 0x1812d74ad: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7986;

    // 0x1812d74b8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee50 = v7999;

    // 0x1812d74d9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedf7 = t657;
    *(uint8_t*)0x7fff001fedf6 = t658;
    *(uint8_t*)0x7fff001fedf5 = t659;
    *(uint8_t*)0x7fff001fedf4 = t660;
    *(uint8_t*)0x7fff001fedf3 = t661;
    *(uint8_t*)0x7fff001fedf2 = t662;
    *(uint8_t*)0x7fff001fedf1 = t663;
    *(uint64_t*)0x7fff001fedf0 = v7736;

    // 0x1812d74f5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v8027;

    // 0x1812d74fc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = 0xd2;
    *(uint8_t*)0x7fff001fee36 = 0x45;
    *(uint8_t*)0x7fff001fee35 = 0xe4;
    *(uint8_t*)0x7fff001fee34 = 0x47;
    *(uint8_t*)0x7fff001fee33 = 0xc0;
    *(uint8_t*)0x7fff001fee32 = 0x81;
    *(uint8_t*)0x7fff001fee31 = 0xf0;
    *(uint64_t*)0x7fff001fee30 = v8091;

    // 0x1812d7508: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v8106;

    // 0x1812d7513: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t664;
    *(uint8_t*)0x7fff001fedee = t665;
    *(uint8_t*)0x7fff001feded = t666;
    *(uint8_t*)0x7fff001fedec = t667;
    *(uint8_t*)0x7fff001fedeb = t668;
    *(uint8_t*)0x7fff001fedea = t669;
    *(uint8_t*)0x7fff001fede9 = t670;
    *(uint64_t*)0x7fff001fede8 = v8119;

    // 0x1812d7521: mov qword ptr [rcx + rdx], r15
    *(uint64_t*)0x7fff001feda0 = v6795;

    // 0x1812d753f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v8172;

    // 0x1812d7554: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8196;

    // 0x1812d75a9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8308;

    // 0x1812d7665: mov edx, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1812d766d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8536;

    // 0x1812d76b8: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001feda7 = 0xf5;
    *(uint8_t*)0x7fff001feda6 = 0x9c;
    *(uint8_t*)0x7fff001feda5 = 0x1e;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x6c;
    *(uint8_t*)0x7fff001feda2 = 0xc7;
    *(uint8_t*)0x7fff001feda1 = 0xef;
    *(uint64_t*)0x7fff001feda0 = v8606;

    // 0x1812d76d5: cmp r9, rcx
    *(bytes<0>*)<sym> = t679;

    // 0x1812d7795: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8892;

    // 0x1812d77bb: movzx esi, r8b
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1812d77cd: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee7f = t682;
    *(uint8_t*)0x7fff001fee7e = t683;
    *(uint8_t*)0x7fff001fee7d = t684;
    *(uint8_t*)0x7fff001fee7c = t685;
    *(uint8_t*)0x7fff001fee7b = t686;
    *(uint8_t*)0x7fff001fee7a = t687;
    *(uint8_t*)0x7fff001fee79 = t688;
    *(uint64_t*)0x7fff001fee78 = v8840;

    // 0x1812d77d1: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001feeb7 = t689;
    *(uint8_t*)0x7fff001feeb6 = t690;
    *(uint8_t*)0x7fff001feeb5 = t691;
    *(uint8_t*)0x7fff001feeb4 = t692;
    *(uint8_t*)0x7fff001feeb3 = t693;
    *(uint8_t*)0x7fff001feeb2 = t694;
    *(uint8_t*)0x7fff001feeb1 = t695;
    *(uint64_t*)0x7fff001feeb0 = v8969;

    // 0x1812d781d: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feeff = t696;
    *(uint8_t*)0x7fff001feefe = t697;
    *(uint8_t*)0x7fff001feefd = t698;
    *(uint8_t*)0x7fff001feefc = t699;
    *(uint8_t*)0x7fff001feefb = t700;
    *(uint8_t*)0x7fff001feefa = t701;
    *(uint8_t*)0x7fff001feef9 = t702;
    *(uint64_t*)0x7fff001feef8 = v9070;

    // 0x1812d783f: mov r9d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x1812d7842: or r9d, r14d
    *(bytes<0>*)<sym> = t704;

    // 0x1812d7845: sub r11d, r9d
    *(bytes<0>*)<sym> = t705;

    // 0x1812d7848: add r11d, r14d
    *(bytes<0>*)<sym> = t706;

    // 0x1812d7860: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef47 = t707;
    *(uint8_t*)0x7fff001fef46 = t708;
    *(uint8_t*)0x7fff001fef45 = t709;
    *(uint8_t*)0x7fff001fef44 = t710;
    *(uint8_t*)0x7fff001fef43 = t711;
    *(uint8_t*)0x7fff001fef42 = t712;
    *(uint8_t*)0x7fff001fef41 = t713;
    *(uint64_t*)0x7fff001fef40 = v9166;

    // 0x1812d78a3: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefef = t714;
    *(uint8_t*)0x7fff001fefee = t715;
    *(uint8_t*)0x7fff001fefed = t716;
    *(uint8_t*)0x7fff001fefec = t717;
    *(uint8_t*)0x7fff001fefeb = t718;
    *(uint8_t*)0x7fff001fefea = t719;
    *(uint8_t*)0x7fff001fefe9 = t720;
    *(uint64_t*)0x7fff001fefe8 = v9239;

    // 0x1812d78f8: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff017 = 0x1a;
    *(uint8_t*)0x7fff001ff016 = 0xa5;
    *(uint8_t*)0x7fff001ff015 = 0xd3;
    *(uint8_t*)0x7fff001ff014 = 0x1b;
    *(uint8_t*)0x7fff001ff013 = 0x2f;
    *(uint8_t*)0x7fff001ff012 = 0xe4;
    *(uint8_t*)0x7fff001ff011 = 0x76;
    *(uint64_t*)0x7fff001ff010 = v9342;

    // 0x1812d793c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff01f = t721;
    *(uint8_t*)0x7fff001ff01e = t722;
    *(uint8_t*)0x7fff001ff01d = t723;
    *(uint8_t*)0x7fff001ff01c = t724;
    *(uint8_t*)0x7fff001ff01b = t725;
    *(uint8_t*)0x7fff001ff01a = t726;
    *(uint8_t*)0x7fff001ff019 = t727;
    *(uint64_t*)0x7fff001ff018 = v9425;

    // 0x1803ef19d: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3e;
    *(uint8_t*)0x7fff001fee71 = 0xf1;
    *(uint64_t*)0x7fff001fee70 = 0x1803ef1a2;
```

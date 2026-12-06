# Devirtualized pseudocode — chain bdll_1803c1e92

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c1e92` |
| seed | `0xff17aa19acf7336a` |
| insns_emulated | `1495` |
| expected_insns | `1401` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 1443 |
| stmts after lifting | 2778 |
| constant-only writes before fold | 1228 |
| constant-only writes after fold  | 1228 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 701 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2796 ^ v2794)
    t2 = (v2798 * v2794)
    t3 = (v2809 >> 0x3c)
    t4 = (v2818 >> 0x20)
    t5 = (v2820 >> (zext<64>(extract<7:0>(v2811)) & 0x3f))
    t6 = (v2827 ^ v2805)
    t7 = (v2843 ^ v2841)
    t8 = (v2845 * v2841)
    t9 = (v2856 >> 0x3c)
   t10 = (v2865 >> 0x20)
   t11 = (v2867 >> (zext<64>(extract<7:0>(v2858)) & 0x3f))
   t12 = (v2834 * v2794)
   t13 = (v2874 ^ v2852)
   t14 = (v2885 * v2841)
   t15 = (v2892 ^ v2881)
   t16 = (v2905 ^ v2903)
   t17 = (v2907 * v2903)
   t18 = (v2918 >> 0x3c)
   t19 = (v2927 >> 0x20)
   t20 = (v2929 >> (zext<64>(extract<7:0>(v2920)) & 0x3f))
   t21 = (v2943 + v2896)
   t22 = (v2936 ^ v2914)
   t23 = (v2953 * v2903)
   t24 = (v2960 ^ v2881)
   t25 = (v2971 ^ v2964)
   t26 = (v2982 ^ v2980)
   t27 = (v2984 * v2980)
   t28 = (v2995 >> 0x3c)
   t29 = (v3004 >> 0x20)
   t30 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t31 = (v3013 ^ v2991)
   t32 = (v3020 * v2980)
   t33 = (v3027 ^ v2881)
   t34 = (v3038 ^ v3031)
   t35 = (v3040 | v2973)
   t36 = concat(0x0, ((v3059 == 1) ? 0x1 : 0x0))
   t37 = (v3065 ^ v3063)
   t38 = (v3067 * v3063)
   t39 = (v3078 >> 0x3c)
   t40 = (v3087 >> 0x20)
   t41 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t42 = (v3096 ^ v3074)
   t43 = (v3103 * v3063)
   t44 = (v3110 ^ v2881)
   t45 = concat(0x0, ((v3136 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3140)
   t47 = (v3141 * v2945)
   t48 = -(v3222)
   t49 = (v3262 ^ v3260)
   t50 = (v3264 * v3260)
   t51 = (v3275 >> 0x3c)
   t52 = (v3284 >> 0x20)
   t53 = (v3286 >> (zext<64>(extract<7:0>(v3277)) & 0x3f))
   t54 = (v3258 - v3148)
   t55 = (v3293 ^ v3271)
   t56 = (v3308 * v3260)
   t57 = (v3321 ^ v3319)
   t58 = (v3323 * v3319)
   t59 = (v3334 >> 0x3c)
   t60 = (v3343 >> 0x20)
   t61 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t62 = (v3352 ^ v3330)
   t63 = (v3359 * v3319)
   t64 = (v3366 ^ v3315)
   t65 = (v3377 ^ v3370)
   t66 = (v3388 ^ v3386)
   t67 = (v3390 * v3386)
   t68 = (v3401 >> 0x3c)
   t69 = (v3410 >> 0x20)
   t70 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t71 = (v3419 ^ v3397)
   t72 = (v3430 * v3386)
   t73 = (v3437 ^ v3315)
   t74 = (v3448 ^ v3441)
   t75 = (v3450 | v3379)
   t76 = concat(extract<63:8>(v3441), ((v3462 == 1) ? 0x1 : 0x0))
   t77 = (v3479 ^ v3477)
   t78 = (v3481 * v3477)
   t79 = (v3492 >> 0x3c)
   t80 = (v3501 >> 0x20)
   t81 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t82 = concat(0x0, (0x1 & ((v3462 == 1) ? 0x1 : 0x0)))
   t83 = (v3510 ^ v3488)
   t84 = (v3524 * v3477)
   t85 = (v3531 ^ v3315)
   t86 = (v3542 ^ v3535)
   t87 = concat(0x0, ((v3556 == 1) ? 0x1 : 0x0))
   t88 = (v3575 ^ v3573)
   t89 = (v3577 * v3573)
   t90 = (v3588 >> 0x3c)
   t91 = (v3597 >> 0x20)
   t92 = (v3599 >> (zext<64>(extract<7:0>(v3590)) & 0x3f))
   t93 = zext<?>(v3614)
   t94 = zext<?>(v3617)
   t95 = (v3606 ^ v3584)
   t96 = (v3636 * v3573)
   t97 = (v3643 ^ v3315)
   t98 = (v3654 - v3426)
   t99 = (v3664 + v3647)
  t100 = (v3666 + v3656)
  t101 = (v3674 * v3618)
  t102 = (v3656 - v3682)
  t103 = (v3777 + v3725)
  t104 = (v3682 + v3426)
  t105 = (v4111 - v3148)
  t106 = (v4134 - v4118)
  t107 = (v4136 - v3943)
  t108 = (v4152 + v4144)
  t109 = (v3148 + v4164)
  t110 = (v4118 + v4177)
  t111 = (v4196 + v3943)
  t112 = (v4224 - v4226)
  t113 = concat(extract<63:8>(v3943), 0x0)
  t114 = (v4256 | v3457)
  t115 = concat(extract<63:8>(v4258), ((v4263 == 0) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v4258), (((v4263 == 0) ? 0x1 : 0x0) & 0xde))
  t117 = zext<?>(v4282)
  t118 = (v4283 | v4238)
  t119 = (v4285 * v4228)
  t120 = (v4292 + v4226)
  t121 = (v4434 & v4444)
  t122 = (v2790 >> 0x27)
  t123 = zext<?>(v4484)
  t124 = (v4436 & v4444)
  t125 = (v4508 << 0x27)
  t126 = (v4493 | v4516)
  t127 = (v4530 & v4523)
  t128 = (v4516 >> 0x2a)
  t129 = zext<?>(v4546)
  t130 = (v4539 * v4551)
  t131 = extract<127:64>((zext<?>(v4539) * 0x4a422c0000000000))
  t132 = (v4564 * v4562)
  t133 = extract<127:64>((zext<?>(v4564) * 0x1a0bdc692392908b))
  t134 = zext<?>(v4571)
  t135 = (v4566 + v4558)
  t136 = zext<?>(v4588)
  t137 = (v4580 + v4597)
  t138 = (v4597 & v4580)
  t139 = (v4601 + v4601)
  t140 = (v4599 - v4608)
  t141 = zext<?>(v4626)
  t142 = (v4634 >> 0x27)
  t143 = zext<?>(v4643)
  t144 = (v4651 & v4444)
  t145 = (v4616 & v4444)
  t146 = (v4618 & v4444)
  t147 = (v4580 >> 0x26)
  t148 = zext<?>(v4681)
  t149 = concat(0x0, (((~(v4698) & ~(v4702)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v4706)
  t151 = (0x26aa7 + (v4722 + v4216))
  t152 = zext<?>(v4750)
  t153 = zext<?>(v4759)
  t154 = zext<?>(v4768)
  t155 = (v4769 << 0x27)
  t156 = (v4667 + v4786)
  t157 = (v4794 + v4777)
  t158 = (v3618 | v4313)
  t159 = (v4802 * v4818)
  t160 = (v4810 - v4820)
  t161 = (v4820 + v4306)
  t162 = (v4844 + v4836)
  t163 = (v4846 + v4832)
  t164 = concat(extract<63:8>(v4832), 0x0)
  t165 = concat(extract<63:8>(v4832), 0xde)
  t166 = (v4906 * v2057)
  t167 = (v4929 - v4931)
  t168 = (v4941 + v4933)
  t169 = (v4126 - v4953)
  t170 = (v4965 + v4957)
  t171 = (v4953 + v4177)
  t172 = (v4983 + v4975)
  t173 = (v5037 * v4818)
  t174 = (v5043 * v4818)
  t175 = (v5055 + v5051)
  t176 = (v5051 - v5065)
  t177 = (v5069 + v4722)
  t178 = (v5065 + v5039)
  t179 = (v5105 + v5097)
  t180 = (v4724 + v2234)
  t181 = (v5107 + v5115)
  t182 = zext<?>(v5746)
  t183 = zext<?>(v5749)
  t184 = (v5770 * v5750)
  t185 = (v5778 + v5739)
  t186 = (v5829 - v5782)
  t187 = (v5975 - v5782)
  t188 = (v5990 - v5850)
  t189 = (v6068 * v6076)
  t190 = (v6078 + v6059)
  t191 = (v6090 - v6082)
  t192 = (v6218 - v6082)
  t193 = (v6233 - v6122)
  t194 = (v6320 * v6076)
  t195 = (v6328 + v6311)
  t196 = (v6357 - v6340)
  t197 = (v6460 - v6340)
  t198 = (v6496 & v6492)
  t199 = (0x68 + v6494)
  t200 = (v6505 & v6492)
  t201 = (v6484 - v6378)
  t202 = (v6528 >> 0x26)
  t203 = zext<?>(v6545)
  t204 = (v6546 << 0x26)
  t205 = (v6554 | v6507)
  t206 = (v6570 ^ v6568)
  t207 = (v6572 * v6568)
  t208 = (v6583 >> 0x3c)
  t209 = (v6592 >> 0x20)
  t210 = (v6594 >> (zext<64>(extract<7:0>(v6585)) & 0x3f))
  t211 = (v6601 ^ v6579)
  t212 = (v6617 ^ v6615)
  t213 = (v6619 * v6615)
  t214 = (v6630 >> 0x3c)
  t215 = (v6639 >> 0x20)
  t216 = (v6641 >> (zext<64>(extract<7:0>(v6632)) & 0x3f))
  t217 = (v6608 * v6568)
  t218 = (v6648 ^ v6626)
  t219 = (v6659 * v6615)
  t220 = (v6655 ^ v6666)
  t221 = (v6679 ^ v6677)
  t222 = (v6681 * v6677)
  t223 = (v6692 >> 0x3c)
  t224 = (v6701 >> 0x20)
  t225 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
  t226 = (v6717 ^ v6670)
  t227 = (v6710 ^ v6688)
  t228 = (v6726 * v6677)
  t229 = (v6733 ^ v6666)
  t230 = (v6744 ^ v6737)
  t231 = (v6753 - v6561)
  t232 = (v6746 | v6719)
  t233 = concat(0x0, ((v6775 == 1) ? 0x1 : 0x0))
  t234 = (v6781 ^ v6779)
  t235 = (v6783 * v6779)
  t236 = (v6794 >> 0x3c)
  t237 = (v6803 >> 0x20)
  t238 = (v6805 >> (zext<64>(extract<7:0>(v6796)) & 0x3f))
  t239 = (v6812 ^ v6790)
  t240 = (v6819 * v6779)
  t241 = (v6826 ^ v6666)
  t242 = concat(0x0, ((v6845 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v6851)
  t244 = (v6755 * v6852)
  t245 = (v6909 - v6561)
  t246 = (v6911 - v6885)
  t247 = (v6494 ^ v7351)
  t248 = (v7353 * v7351)
  t249 = (v7364 >> 0x3c)
  t250 = (v7373 >> 0x20)
  t251 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t252 = (v7343 * v5750)
  t253 = (v7382 ^ v7360)
  t254 = (v7401 * v7351)
  t255 = (v7408 ^ v6666)
  t256 = (v7456 - v7393)
  t257 = (v7469 + 0x41e00)
  t258 = (v7419 - v7393)
  t259 = (v7489 - v7485)
  t260 = (v7509 ^ v7505)
  t261 = (v7511 * v7505)
  t262 = (v7522 >> 0x3c)
  t263 = (v7531 >> 0x20)
  t264 = (v7533 >> (zext<64>(extract<7:0>(v7524)) & 0x3f))
  t265 = (v7547 + v7497)
  t266 = (v7540 ^ v7518)
  t267 = (v7559 * v7505)
  t268 = (v7572 ^ v7570)
  t269 = (v7574 * v7570)
  t270 = (v7585 >> 0x3c)
  t271 = (v7594 >> 0x20)
  t272 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t273 = (v7603 ^ v7581)
  t274 = (v7610 * v7570)
  t275 = zext<?>(v7638)
  t276 = (v7557 * v7639)
  t277 = (v7617 ^ v7566)
  t278 = concat(0x0, ((v7694 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v7698)
  t280 = (v7708 ^ v7706)
  t281 = (v7710 * v7706)
  t282 = (v7721 >> 0x3c)
  t283 = (v7730 >> 0x20)
  t284 = (v7732 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t285 = (v7739 ^ v7717)
  t286 = (v7746 * v7706)
  t287 = (v7753 ^ v7566)
  t288 = (v7781 + v7783)
  t289 = (v7802 + v7804)
  t290 = (v7823 + v7825)
  t291 = concat(0x0, ((v7779 == 1) ? 0x1 : 0x0))
  t292 = (v7846 ^ v7844)
  t293 = (v7850 * v7844)
  t294 = (v7861 >> 0x3c)
  t295 = (v7870 >> 0x20)
  t296 = (v7872 >> (zext<64>(extract<7:0>(v7863)) & 0x3f))
  t297 = (v7886 + v6561)
  t298 = (v7879 ^ v7857)
  t299 = (v7905 * v7844)
  t300 = (v7912 ^ v7566)
  t301 = concat(0x0, ((v7931 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7937)
  t303 = zext<?>(v7945)
  t304 = (v7968 ^ v7966)
  t305 = (v7970 * v7966)
  t306 = (v7981 >> 0x3c)
  t307 = (v7990 >> 0x20)
  t308 = (v7992 >> (zext<64>(extract<7:0>(v7983)) & 0x3f))
  t309 = (v7999 ^ v7977)
  t310 = (v8006 * v7966)
  t311 = (v8013 ^ v7566)
  t312 = (v8024 - v7393)
  t313 = (v8026 - v7485)
  t314 = (v8034 - v8042)
  t315 = (v8052 + v8044)
  t316 = (v8054 * v7953)
  t317 = (v7485 + v8042)
  t318 = (v8264 + v8266)
  t319 = (v8268 + v8249)
  t320 = (v8284 - v8276)
  t321 = (v8484 - v8266)
  t322 = (v8486 - v7485)
  t323 = (v8494 - v7657)
  t324 = (v8502 - v8249)
  t325 = (v8510 - v8307)
  t326 = (v8526 + v8518)
  t327 = (v8276 + v8536)
  t328 = (v8538 + v8307)
  t329 = (v8546 + v8571)
  t330 = (v8602 - v8609)
  t331 = (v8619 + v8611)
  t332 = (v8633 ^ v8629)
  t333 = (v8635 * v8629)
  t334 = (v8646 >> 0x3c)
  t335 = (v8655 >> 0x20)
  t336 = (v8657 >> (zext<64>(extract<7:0>(v8648)) & 0x3f))
  t337 = (v8664 ^ v8642)
  t338 = (v8671 * v8629)
  t339 = (v8684 ^ v8682)
  t340 = (v8686 * v8682)
  t341 = (v8697 >> 0x3c)
  t342 = (v8693 >> 0x20)
  t343 = (v8708 >> (zext<64>(extract<7:0>(v8701)) & 0x3f))
  t344 = (v8715 ^ v8699)
  t345 = (v8722 * v8682)
  t346 = (v8729 ^ v8678)
  t347 = (v8740 ^ v8733)
  t348 = (v8749 * v8742)
  t349 = (v8759 + v8609)
  t350 = (v8751 - v8763)
  t351 = (v8784 + v8776)
  t352 = (v8536 + v8794)
  t353 = (v8809 - v8796)
  t354 = (v8811 * v8819)
  t355 = (v8794 + v8821)
  t356 = (v8833 - v8825)
  t357 = (v8849 - v8825)
  t358 = (v8851 - v8843)
  t359 = (v8893 + v8872)
  t360 = (v8895 * v8903)
  t361 = (v8017 - v8859)
  t362 = (v8920 - v8880)
  t363 = (v8928 - v8905)
  t364 = (v8944 + v8936)
  t365 = (v8786 * v8903)
  t366 = (v8759 + v8954)
  t367 = (v8621 - v8960)
  t368 = (v8968 * v8976)
  t369 = (v8946 * v8976)
  t370 = (v8976 | v8847)
  t371 = (v9024 - v9026)
  t372 = (v9042 | v9008)
  t373 = zext<?>(v9058)
  t374 = zext<?>(v9079)
  t375 = zext<?>(v9087)
  t376 = (v9028 * v9095)
  t377 = (v9102 + v9026)
  t378 = (v9144 * v9095)
  t379 = (v9179 * v9095)
  t380 = -(v8960)
  t381 = (v9218 - v5473)
  t382 = (v9228 - v8978)
  t383 = (v9008 | v8958)
  t384 = (v9275 * v9038)
  t385 = -(v9283)
  t386 = (v9306 + v9298)
  t387 = (v9308 * v9258)
  t388 = (v9298 - v9316)
  t389 = (v9339 + v9331)
  t390 = (v9049 | v9355)
  t391 = (v9362 | v8958)
  t392 = (v9369 * v9380)
  t393 = (v8954 + v8763)
  t394 = (v9210 - v9503)
  t395 = (v9495 + v9503)
  t396 = (v9505 - v9254)
  t397 = (v9513 + v9254)
  t398 = concat(extract<63:8>(v9562), (extract<7:0>(v5749) ^ 0x1))
  t399 = zext<?>(v9572)
  t400 = (v9573 | v9258)
  t401 = (v9584 * v9586)
  t402 = (v9575 * v9586)
  t403 = (v9596 * v9592)
  t404 = (v9598 + v9588)
  t405 = (v9610 * v9586)
  t406 = (v9592 * v9582)
  t407 = (v9616 + v9612)
  t408 = (v9628 + v9602)
  t409 = (v9651 - v8825)
  t410 = (v9653 - v9661)
  t411 = (v9663 - v9671)
  t412 = (v9673 - v9681)
  t413 = (v9693 + v9691)
  t414 = (v8821 + v8796)
  t415 = (v9703 + v9661)
  t416 = (v9711 + v9671)
  t417 = (v9719 + v9681)
  t418 = (v9735 + v9727)
  t419 = (v9768 + v5168)
  t420 = (v9331 - v9349)
  t421 = (v9795 + v9789)
  t422 = (v9815 + v9283)
  t423 = (v9823 + v9316)
  t424 = (v9831 + v9349)
  t425 = (v9855 + v9847)
  t426 = (v9857 + v8581)
  t427 = (v10021 * v10019)
  t428 = (v10027 >> 0x20)
  t429 = (v10036 >> 0x3c)
  t430 = (v10029 >> (zext<64>(extract<7:0>(v10038)) & 0x3f))
  t431 = (v10045 ^ v10023)
  t432 = (v10052 * v10019)
  t433 = (v10059 ^ v9907)
  t434 = (v10070 * v10063)
  t435 = (v10076 ^ v10072)
  t436 = (v10085 * v10063)
  t437 = (v10091 ^ v10087)
  t438 = (v10100 * v10063)
  t439 = (v10106 ^ v10102)
  t440 = (v10125 * v10017)
  t441 = extract<127:64>((zext<?>(v10125) * zext<?>(v10017)))
  t442 = extract<63:0>(bvudiv(concat(v10128, v10127), zext<?>(v10015)))
  t443 = extract<63:0>(bvurem(concat(v10128, v10127), zext<?>(v10015)))
  t444 = extract<63:56>(v2059)
  t445 = extract<55:48>(v2059)
  t446 = extract<47:40>(v2059)
  t447 = extract<39:32>(v2059)
  t448 = extract<31:24>(v2059)
  t449 = extract<23:16>(v2059)
  t450 = extract<15:8>(v2059)
  t451 = extract<63:56>(v2050)
  t452 = extract<55:48>(v2050)
  t453 = extract<47:40>(v2050)
  t454 = extract<39:32>(v2050)
  t455 = extract<31:24>(v2050)
  t456 = extract<23:16>(v2050)
  t457 = extract<15:8>(v2050)
  t458 = extract<63:56>(v2056)
  t459 = extract<55:48>(v2056)
  t460 = extract<47:40>(v2056)
  t461 = extract<39:32>(v2056)
  t462 = extract<31:24>(v2056)
  t463 = extract<23:16>(v2056)
  t464 = extract<15:8>(v2056)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2049)
  t473 = extract<55:48>(v2049)
  t474 = extract<47:40>(v2049)
  t475 = extract<39:32>(v2049)
  t476 = extract<31:24>(v2049)
  t477 = extract<23:16>(v2049)
  t478 = extract<15:8>(v2049)
  t479 = extract<63:56>(v2055)
  t480 = extract<55:48>(v2055)
  t481 = extract<47:40>(v2055)
  t482 = extract<39:32>(v2055)
  t483 = extract<31:24>(v2055)
  t484 = extract<23:16>(v2055)
  t485 = extract<15:8>(v2055)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2247)
  t501 = extract<55:48>(v2247)
  t502 = extract<47:40>(v2247)
  t503 = extract<39:32>(v2247)
  t504 = extract<31:24>(v2247)
  t505 = extract<23:16>(v2247)
  t506 = extract<15:8>(v2247)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = (v3114 - v3121)
  t529 = (extract<31:0>(v3138) & extract<31:0>(v3061))
  t530 = extract<63:56>(v3224)
  t531 = extract<55:48>(v3224)
  t532 = extract<47:40>(v3224)
  t533 = extract<39:32>(v3224)
  t534 = extract<31:24>(v3224)
  t535 = extract<23:16>(v3224)
  t536 = extract<15:8>(v3224)
  t537 = extract<63:56>(v3457)
  t538 = extract<55:48>(v3457)
  t539 = extract<47:40>(v3457)
  t540 = extract<39:32>(v3457)
  t541 = extract<31:24>(v3457)
  t542 = extract<23:16>(v3457)
  t543 = extract<15:8>(v3457)
  t544 = extract<63:56>(v3551)
  t545 = extract<55:48>(v3551)
  t546 = extract<47:40>(v3551)
  t547 = extract<39:32>(v3551)
  t548 = extract<31:24>(v3551)
  t549 = extract<23:16>(v3551)
  t550 = extract<15:8>(v3551)
  t551 = (0x1 & ((v3462 == 1) ? 0x1 : 0x0))
  t552 = zext<?>(v3613)
  t553 = (extract<31:0>(v3571) & v3614)
  t554 = extract<63:56>(v3618)
  t555 = extract<55:48>(v3618)
  t556 = extract<47:40>(v3618)
  t557 = extract<39:32>(v3618)
  t558 = extract<31:24>(v3617)
  t559 = extract<23:16>(v3617)
  t560 = extract<15:8>(v3617)
  t561 = extract<63:56>(v4177)
  t562 = extract<55:48>(v4177)
  t563 = extract<47:40>(v4177)
  t564 = extract<39:32>(v4177)
  t565 = extract<31:24>(v4177)
  t566 = extract<23:16>(v4177)
  t567 = extract<15:8>(v4177)
  t568 = (((v4263 == 0) ? 0x1 : 0x0) & 0xde)
  t569 = zext<?>(v4281)
  t570 = extract<63:56>((v3618 | v4313))
  t571 = extract<55:48>((v3618 | v4313))
  t572 = extract<47:40>((v3618 | v4313))
  t573 = extract<39:32>((v3618 | v4313))
  t574 = extract<31:24>((v3618 | v4313))
  t575 = extract<23:16>((v3618 | v4313))
  t576 = extract<15:8>((v3618 | v4313))
  t577 = (extract<31:0>(v4453) + zext<?>(v4478))
  t578 = (extract<31:0>(v4539) * 0x1a48e)
  t579 = (extract<95:64>((zext<?>(v4539) * 0x4a422c0000000000)) + v4546)
  t580 = ((extract<95:64>((zext<?>(v4564) * 0x1a0bdc692392908b)) + v4571) + zext<?>(v4582))
  t581 = (v4588 << 0x19)
  t582 = (extract<31:0>(v4636) | v4626)
  t583 = (extract<31:0>(v4674) & 0xdfb21e)
  t584 = (v4667 - v4660)
  t585 = (extract<31:0>(v4704) | v4681)
  t586 = (v4660 - v4653)
  t587 = extract<63:56>(v4724)
  t588 = extract<55:48>(v4724)
  t589 = extract<47:40>(v4724)
  t590 = extract<39:32>(v4724)
  t591 = extract<31:24>(v4724)
  t592 = extract<23:16>(v4724)
  t593 = extract<15:8>(v4724)
  t594 = extract<63:56>(v4296)
  t595 = extract<55:48>(v4296)
  t596 = extract<47:40>(v4296)
  t597 = extract<39:32>(v4296)
  t598 = extract<31:24>(v4296)
  t599 = extract<23:16>(v4296)
  t600 = extract<15:8>(v4296)
  t601 = (v4643 + zext<?>(v4716))
  t602 = (v4750 - v4706)
  t603 = (v4759 + 0x6fd90f)
  t604 = extract<63:56>(v4854)
  t605 = extract<55:48>(v4854)
  t606 = extract<47:40>(v4854)
  t607 = extract<39:32>(v4854)
  t608 = extract<31:24>(v4854)
  t609 = extract<23:16>(v4854)
  t610 = extract<15:8>(v4854)
  t611 = extract<63:56>(v4914)
  t612 = extract<55:48>(v4914)
  t613 = extract<47:40>(v4914)
  t614 = extract<39:32>(v4914)
  t615 = extract<31:24>(v4914)
  t616 = extract<23:16>(v4914)
  t617 = extract<15:8>(v4914)
  t618 = extract<63:56>(v4997)
  t619 = extract<55:48>(v4997)
  t620 = extract<47:40>(v4997)
  t621 = extract<39:32>(v4997)
  t622 = extract<31:24>(v4997)
  t623 = extract<23:16>(v4997)
  t624 = extract<15:8>(v4997)
  t625 = extract<63:56>(v5141)
  t626 = extract<55:48>(v5141)
  t627 = extract<47:40>(v5141)
  t628 = extract<39:32>(v5141)
  t629 = extract<31:24>(v5141)
  t630 = extract<23:16>(v5141)
  t631 = extract<15:8>(v5141)
  t632 = extract<63:56>(v5168)
  t633 = extract<55:48>(v5168)
  t634 = extract<47:40>(v5168)
  t635 = extract<39:32>(v5168)
  t636 = extract<31:24>(v5168)
  t637 = extract<23:16>(v5168)
  t638 = extract<15:8>(v5168)
  t639 = extract<63:56>(v5181)
  t640 = extract<55:48>(v5181)
  t641 = extract<47:40>(v5181)
  t642 = extract<39:32>(v5181)
  t643 = extract<31:24>(v5181)
  t644 = extract<23:16>(v5181)
  t645 = extract<15:8>(v5181)
  t646 = extract<63:56>(v5194)
  t647 = extract<55:48>(v5194)
  t648 = extract<47:40>(v5194)
  t649 = extract<39:32>(v5194)
  t650 = extract<31:24>(v5194)
  t651 = extract<23:16>(v5194)
  t652 = extract<15:8>(v5194)
  t653 = extract<63:56>(v5395)
  t654 = extract<55:48>(v5395)
  t655 = extract<47:40>(v5395)
  t656 = extract<39:32>(v5395)
  t657 = extract<31:24>(v5395)
  t658 = extract<23:16>(v5395)
  t659 = extract<15:8>(v5395)
  t660 = extract<63:56>(v5408)
  t661 = extract<55:48>(v5408)
  t662 = extract<47:40>(v5408)
  t663 = extract<39:32>(v5408)
  t664 = extract<31:24>(v5408)
  t665 = extract<23:16>(v5408)
  t666 = extract<15:8>(v5408)
  t667 = extract<63:56>(v5421)
  t668 = extract<55:48>(v5421)
  t669 = extract<47:40>(v5421)
  t670 = extract<39:32>(v5421)
  t671 = extract<31:24>(v5421)
  t672 = extract<23:16>(v5421)
  t673 = extract<15:8>(v5421)
  t674 = extract<63:56>(v5434)
  t675 = extract<55:48>(v5434)
  t676 = extract<47:40>(v5434)
  t677 = extract<39:32>(v5434)
  t678 = extract<31:24>(v5434)
  t679 = extract<23:16>(v5434)
  t680 = extract<15:8>(v5434)
  t681 = extract<63:56>(v5460)
  t682 = extract<55:48>(v5460)
  t683 = extract<47:40>(v5460)
  t684 = extract<39:32>(v5460)
  t685 = extract<31:24>(v5460)
  t686 = extract<23:16>(v5460)
  t687 = extract<15:8>(v5460)
  t688 = extract<63:56>(v5473)
  t689 = extract<55:48>(v5473)
  t690 = extract<47:40>(v5473)
  t691 = extract<39:32>(v5473)
  t692 = extract<31:24>(v5473)
  t693 = extract<23:16>(v5473)
  t694 = extract<15:8>(v5473)
  t695 = extract<63:56>(v5486)
  t696 = extract<55:48>(v5486)
  t697 = extract<47:40>(v5486)
  t698 = extract<39:32>(v5486)
  t699 = extract<31:24>(v5486)
  t700 = extract<23:16>(v5486)
  t701 = extract<15:8>(v5486)
  t702 = extract<63:56>(v5499)
  t703 = extract<55:48>(v5499)
  t704 = extract<47:40>(v5499)
  t705 = extract<39:32>(v5499)
  t706 = extract<31:24>(v5499)
  t707 = extract<23:16>(v5499)
  t708 = extract<15:8>(v5499)
  t709 = extract<31:0>(v5473)
  t710 = (v5746 >> 0x1f)
  t711 = extract<63:56>(v5750)
  t712 = extract<55:48>(v5750)
  t713 = extract<47:40>(v5750)
  t714 = extract<39:32>(v5750)
  t715 = extract<31:24>(v5749)
  t716 = extract<23:16>(v5749)
  t717 = extract<15:8>(v5749)
  t718 = extract<63:56>(v5782)
  t719 = extract<55:48>(v5782)
  t720 = extract<47:40>(v5782)
  t721 = extract<39:32>(v5782)
  t722 = extract<31:24>(v5782)
  t723 = extract<23:16>(v5782)
  t724 = extract<15:8>(v5782)
  t725 = extract<63:56>(v5850)
  t726 = extract<55:48>(v5850)
  t727 = extract<47:40>(v5850)
  t728 = extract<39:32>(v5850)
  t729 = extract<31:24>(v5850)
  t730 = extract<23:16>(v5850)
  t731 = extract<15:8>(v5850)
  t732 = extract<63:56>(v6006)
  t733 = extract<55:48>(v6006)
  t734 = extract<47:40>(v6006)
  t735 = extract<39:32>(v6006)
  t736 = extract<31:24>(v6006)
  t737 = extract<23:16>(v6006)
  t738 = extract<15:8>(v6006)
  t739 = extract<63:56>(v6082)
  t740 = extract<55:48>(v6082)
  t741 = extract<47:40>(v6082)
  t742 = extract<39:32>(v6082)
  t743 = extract<31:24>(v6082)
  t744 = extract<23:16>(v6082)
  t745 = extract<15:8>(v6082)
  t746 = extract<63:56>(v6122)
  t747 = extract<55:48>(v6122)
  t748 = extract<47:40>(v6122)
  t749 = extract<39:32>(v6122)
  t750 = extract<31:24>(v6122)
  t751 = extract<23:16>(v6122)
  t752 = extract<15:8>(v6122)
  t753 = extract<63:56>(v6273)
  t754 = extract<55:48>(v6273)
  t755 = extract<47:40>(v6273)
  t756 = extract<39:32>(v6273)
  t757 = extract<31:24>(v6273)
  t758 = extract<23:16>(v6273)
  t759 = extract<15:8>(v6273)
  t760 = extract<63:56>(v6340)
  t761 = extract<55:48>(v6340)
  t762 = extract<47:40>(v6340)
  t763 = extract<39:32>(v6340)
  t764 = extract<31:24>(v6340)
  t765 = extract<23:16>(v6340)
  t766 = extract<15:8>(v6340)
  t767 = extract<63:56>(v6378)
  t768 = extract<55:48>(v6378)
  t769 = extract<47:40>(v6378)
  t770 = extract<39:32>(v6378)
  t771 = extract<31:24>(v6378)
  t772 = extract<23:16>(v6378)
  t773 = extract<15:8>(v6378)
  t774 = (v6507 - v6498)
  t775 = (extract<31:0>(v6530) + zext<?>(v6539))
  t776 = (v6830 - v6837)
  t777 = (extract<31:0>(v6849) & extract<31:0>(v6777))
  t778 = extract<63:56>(v6852)
  t779 = extract<55:48>(v6852)
  t780 = extract<47:40>(v6852)
  t781 = extract<39:32>(v6852)
  t782 = extract<31:24>(v6851)
  t783 = extract<23:16>(v6851)
  t784 = extract<15:8>(v6851)
  t785 = extract<63:56>(v6885)
  t786 = extract<55:48>(v6885)
  t787 = extract<47:40>(v6885)
  t788 = extract<39:32>(v6885)
  t789 = extract<31:24>(v6885)
  t790 = extract<23:16>(v6885)
  t791 = extract<15:8>(v6885)
  t792 = extract<63:56>(v6973)
  t793 = extract<55:48>(v6973)
  t794 = extract<47:40>(v6973)
  t795 = extract<39:32>(v6973)
  t796 = extract<31:24>(v6973)
  t797 = extract<23:16>(v6973)
  t798 = extract<15:8>(v6973)
  t799 = extract<63:56>(v7412)
  t800 = extract<55:48>(v7412)
  t801 = extract<47:40>(v7412)
  t802 = extract<39:32>(v7412)
  t803 = extract<31:24>(v7412)
  t804 = extract<23:16>(v7412)
  t805 = extract<15:8>(v7412)
  t806 = extract<63:56>(v7393)
  t807 = extract<55:48>(v7393)
  t808 = extract<47:40>(v7393)
  t809 = extract<39:32>(v7393)
  t810 = extract<31:24>(v7393)
  t811 = extract<23:16>(v7393)
  t812 = extract<15:8>(v7393)
  t813 = (v6851 & 0x1)
  t814 = extract<63:56>(v7639)
  t815 = extract<55:48>(v7639)
  t816 = extract<47:40>(v7639)
  t817 = extract<39:32>(v7639)
  t818 = extract<31:24>(v7638)
  t819 = extract<23:16>(v7638)
  t820 = extract<15:8>(v7638)
  t821 = extract<63:56>(v7657)
  t822 = extract<55:48>(v7657)
  t823 = extract<47:40>(v7657)
  t824 = extract<39:32>(v7657)
  t825 = extract<31:24>(v7657)
  t826 = extract<23:16>(v7657)
  t827 = extract<15:8>(v7657)
  t828 = (v7672 - v7679)
  t829 = (extract<31:0>(v7696) & 0x1)
  t830 = (v7757 - v7764)
  t831 = (v7916 - v7923)
  t832 = (extract<31:0>(v7935) & extract<31:0>(v7842))
  t833 = (v7937 & v7698)
  t834 = extract<63:56>(v7946)
  t835 = extract<55:48>(v7946)
  t836 = extract<47:40>(v7946)
  t837 = extract<39:32>(v7946)
  t838 = extract<31:24>(v7945)
  t839 = extract<23:16>(v7945)
  t840 = extract<15:8>(v7945)
  t841 = extract<63:56>(v8581)
  t842 = extract<55:48>(v8581)
  t843 = extract<47:40>(v8581)
  t844 = extract<39:32>(v8581)
  t845 = extract<31:24>(v8581)
  t846 = extract<23:16>(v8581)
  t847 = extract<15:8>(v8581)
  t848 = extract<63:56>(v8763)
  t849 = extract<55:48>(v8763)
  t850 = extract<47:40>(v8763)
  t851 = extract<39:32>(v8763)
  t852 = extract<31:24>(v8763)
  t853 = extract<23:16>(v8763)
  t854 = extract<15:8>(v8763)
  t855 = extract<63:56>(v8796)
  t856 = extract<55:48>(v8796)
  t857 = extract<47:40>(v8796)
  t858 = extract<39:32>(v8796)
  t859 = extract<31:24>(v8796)
  t860 = extract<23:16>(v8796)
  t861 = extract<15:8>(v8796)
  t862 = extract<63:56>(v8825)
  t863 = extract<55:48>(v8825)
  t864 = extract<47:40>(v8825)
  t865 = extract<39:32>(v8825)
  t866 = extract<31:24>(v8825)
  t867 = extract<23:16>(v8825)
  t868 = extract<15:8>(v8825)
  t869 = extract<63:56>(v8843)
  t870 = extract<55:48>(v8843)
  t871 = extract<47:40>(v8843)
  t872 = extract<39:32>(v8843)
  t873 = extract<31:24>(v8843)
  t874 = extract<23:16>(v8843)
  t875 = extract<15:8>(v8843)
  t876 = extract<63:56>(v8905)
  t877 = extract<55:48>(v8905)
  t878 = extract<47:40>(v8905)
  t879 = extract<39:32>(v8905)
  t880 = extract<31:24>(v8905)
  t881 = extract<23:16>(v8905)
  t882 = extract<15:8>(v8905)
  t883 = extract<63:56>(v8978)
  t884 = extract<55:48>(v8978)
  t885 = extract<47:40>(v8978)
  t886 = extract<39:32>(v8978)
  t887 = extract<31:24>(v8978)
  t888 = extract<23:16>(v8978)
  t889 = extract<15:8>(v8978)
  t890 = extract<63:56>(v8993)
  t891 = extract<55:48>(v8993)
  t892 = extract<47:40>(v8993)
  t893 = extract<39:32>(v8993)
  t894 = extract<31:24>(v8993)
  t895 = extract<23:16>(v8993)
  t896 = extract<15:8>(v8993)
  t897 = (v7638 | extract<31:0>(v9049))
  t898 = (v9058 & 0x6e)
  t899 = (v9079 & 0x1)
  t900 = extract<63:56>(v9116)
  t901 = extract<55:48>(v9116)
  t902 = extract<47:40>(v9116)
  t903 = extract<39:32>(v9116)
  t904 = extract<31:24>(v9116)
  t905 = extract<23:16>(v9116)
  t906 = extract<15:8>(v9116)
  t907 = extract<63:56>(v9106)
  t908 = extract<55:48>(v9106)
  t909 = extract<47:40>(v9106)
  t910 = extract<39:32>(v9106)
  t911 = extract<31:24>(v9106)
  t912 = extract<23:16>(v9106)
  t913 = extract<15:8>(v9106)
  t914 = extract<63:56>(v9156)
  t915 = extract<55:48>(v9156)
  t916 = extract<47:40>(v9156)
  t917 = extract<39:32>(v9156)
  t918 = extract<31:24>(v9156)
  t919 = extract<23:16>(v9156)
  t920 = extract<15:8>(v9156)
  t921 = extract<63:56>(v9191)
  t922 = extract<55:48>(v9191)
  t923 = extract<47:40>(v9191)
  t924 = extract<39:32>(v9191)
  t925 = extract<31:24>(v9191)
  t926 = extract<23:16>(v9191)
  t927 = extract<15:8>(v9191)
  t928 = extract<63:56>(v9283)
  t929 = extract<55:48>(v9283)
  t930 = extract<47:40>(v9283)
  t931 = extract<39:32>(v9283)
  t932 = extract<31:24>(v9283)
  t933 = extract<23:16>(v9283)
  t934 = extract<15:8>(v9283)
  t935 = extract<63:56>(v9316)
  t936 = extract<55:48>(v9316)
  t937 = extract<47:40>(v9316)
  t938 = extract<39:32>(v9316)
  t939 = extract<31:24>(v9316)
  t940 = extract<23:16>(v9316)
  t941 = extract<15:8>(v9316)
  t942 = extract<63:56>(v9392)
  t943 = extract<55:48>(v9392)
  t944 = extract<47:40>(v9392)
  t945 = extract<39:32>(v9392)
  t946 = extract<31:24>(v9392)
  t947 = extract<23:16>(v9392)
  t948 = extract<15:8>(v9392)
  t949 = extract<63:56>(v9543)
  t950 = extract<55:48>(v9543)
  t951 = extract<47:40>(v9543)
  t952 = extract<39:32>(v9543)
  t953 = extract<31:24>(v9543)
  t954 = extract<23:16>(v9543)
  t955 = extract<15:8>(v9543)
  t956 = (extract<7:0>(v5749) ^ 0x1)
  t957 = zext<?>(v9571)
  t958 = extract<63:56>(v9632)
  t959 = extract<55:48>(v9632)
  t960 = extract<47:40>(v9632)
  t961 = extract<39:32>(v9632)
  t962 = extract<31:24>(v9632)
  t963 = extract<23:16>(v9632)
  t964 = extract<15:8>(v9632)
  t965 = extract<63:56>(v9749)
  t966 = extract<55:48>(v9749)
  t967 = extract<47:40>(v9749)
  t968 = extract<39:32>(v9749)
  t969 = extract<31:24>(v9749)
  t970 = extract<23:16>(v9749)
  t971 = extract<15:8>(v9749)
  t972 = extract<63:56>(v9770)
  t973 = extract<55:48>(v9770)
  t974 = extract<47:40>(v9770)
  t975 = extract<39:32>(v9770)
  t976 = extract<31:24>(v9770)
  t977 = extract<23:16>(v9770)
  t978 = extract<15:8>(v9770)
  t979 = extract<63:56>(v9901)
  t980 = extract<55:48>(v9901)
  t981 = extract<47:40>(v9901)
  t982 = extract<39:32>(v9901)
  t983 = extract<31:24>(v9901)
  t984 = extract<23:16>(v9901)
  t985 = extract<15:8>(v9901)
  t986 = extract<63:56>(v9935)
  t987 = extract<55:48>(v9935)
  t988 = extract<47:40>(v9935)
  t989 = extract<39:32>(v9935)
  t990 = extract<31:24>(v9935)
  t991 = extract<23:16>(v9935)
  t992 = extract<15:8>(v9935)
  t993 = (v10093 & v10078)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013edfb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810b4841: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1810b4846: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1810b4858: mov rdi, rdx
    rdi = v2790;

    // 0x1810b485b: xor rdi, rsi
    rdi = t1;

    // 0x1810b485e: imul rdi, rsi
    rdi = t2;

    // 0x1810b4862: mov rcx, rdi
    rcx = v2805;

    // 0x1810b4865: shr rcx, 0x3c
    rcx = t3;

    // 0x1810b4869: mov rax, rdi
    rax = v2805;

    // 0x1810b486c: shr rax, 0x20
    rax = t4;

    // 0x1810b4870: shr rax, cl
    rax = t5;

    // 0x1810b4873: xor rax, rdi
    rax = t6;

    // 0x1810b4880: mov r8, rdx
    r8 = v2790;

    // 0x1810b4883: xor r8, rdi
    r8 = t7;

    // 0x1810b4886: imul r8, rdi
    r8 = t8;

    // 0x1810b488a: mov rcx, r8
    rcx = v2852;

    // 0x1810b488d: shr rcx, 0x3c
    rcx = t9;

    // 0x1810b4891: mov r9, r8
    r9 = v2852;

    // 0x1810b4894: shr r9, 0x20
    r9 = t10;

    // 0x1810b4898: shr r9, cl
    r9 = t11;

    // 0x1810b489b: imul rax, rsi
    rax = t12;

    // 0x1810b489f: xor r9, r8
    r9 = t13;

    // 0x1810b48a2: imul r9, rdi
    r9 = t14;

    // 0x1810b48a6: xor r9, rax
    r9 = t15;

    // 0x1810b48b3: mov r8, rdx
    r8 = v2790;

    // 0x1810b48b6: xor r8, rdi
    r8 = t16;

    // 0x1810b48b9: imul r8, rdi
    r8 = t17;

    // 0x1810b48bd: mov rcx, r8
    rcx = v2914;

    // 0x1810b48c0: shr rcx, 0x3c
    rcx = t18;

    // 0x1810b48c4: mov r10, r8
    r10 = v2914;

    // 0x1810b48c7: shr r10, 0x20
    r10 = t19;

    // 0x1810b48cb: shr r10, cl
    r10 = t20;

    // 0x1810b48d8: add rsi, r9
    rsi = t21;

    // 0x1810b48db: xor r10, r8
    r10 = t22;

    // 0x1810b48de: imul r10, rdi
    r10 = t23;

    // 0x1810b48e2: xor r10, rax
    r10 = t24;

    // 0x1810b48ef: xor r8, r10
    r8 = t25;

    // 0x1810b48fc: mov r9, rdx
    r9 = v2790;

    // 0x1810b48ff: xor r9, rdi
    r9 = t26;

    // 0x1810b4902: imul r9, rdi
    r9 = t27;

    // 0x1810b4906: mov rcx, r9
    rcx = v2991;

    // 0x1810b4909: shr rcx, 0x3c
    rcx = t28;

    // 0x1810b490d: mov r10, r9
    r10 = v2991;

    // 0x1810b4910: shr r10, 0x20
    r10 = t29;

    // 0x1810b4914: shr r10, cl
    r10 = t30;

    // 0x1810b4917: xor r10, r9
    r10 = t31;

    // 0x1810b491a: imul r10, rdi
    r10 = t32;

    // 0x1810b491e: xor r10, rax
    r10 = t33;

    // 0x1810b492b: xor rcx, r10
    rcx = t34;

    // 0x1810b4930: or rcx, r8
    rcx = t35;

    // 0x1810b4933: sete dil
    rdi = t36;

    // 0x1810b4941: mov r9, rdx
    r9 = v2790;

    // 0x1810b4944: xor r9, r8
    r9 = t37;

    // 0x1810b4947: imul r9, r8
    r9 = t38;

    // 0x1810b494b: mov rcx, r9
    rcx = v3074;

    // 0x1810b494e: shr rcx, 0x3c
    rcx = t39;

    // 0x1810b4952: mov r10, r9
    r10 = v3074;

    // 0x1810b4955: shr r10, 0x20
    r10 = t40;

    // 0x1810b4959: shr r10, cl
    r10 = t41;

    // 0x1810b495c: xor r10, r9
    r10 = t42;

    // 0x1810b495f: imul r10, r8
    r10 = t43;

    // 0x1810b4963: xor r10, rax
    r10 = t44;

    // 0x1810b4976: sete r9b
    r9 = t45;

    // 0x1810b497a: and r9d, edi
    r9 = t46;

    // 0x1810b497d: imul r9, rsi
    r9 = t47;

    // 0x1810b49b2: mov rbp, r11
    rbp = v2792;

    // 0x1810b49b7: mov r14, rax
    r14 = v3202;

    // 0x1810b49bf: mov rax, r9
    rax = v3148;

    // 0x1810b49c2: neg rax
    rax = t48;

    // 0x1810b49c5: mov r15, rax
    r15 = v3224;

    // 0x1810b49dc: mov rax, r12
    rax = v3256;

    // 0x1810b49e9: mov r10, rdx
    r10 = v2790;

    // 0x1810b49ec: xor r10, rdi
    r10 = t49;

    // 0x1810b49ef: imul r10, rdi
    r10 = t50;

    // 0x1810b49f3: mov rcx, r10
    rcx = v3271;

    // 0x1810b49f6: shr rcx, 0x3c
    rcx = t51;

    // 0x1810b49fa: mov r8, r10
    r8 = v3271;

    // 0x1810b49fd: shr r8, 0x20
    r8 = t52;

    // 0x1810b4a01: shr r8, cl
    r8 = t53;

    // 0x1810b4a04: sub rax, r9
    rax = t54;

    // 0x1810b4a07: xor r8, r10
    r8 = t55;

    // 0x1810b4a0a: imul r8, rdi
    r8 = t56;

    // 0x1810b4a18: mov r10, rdx
    r10 = v2790;

    // 0x1810b4a1b: xor r10, rdi
    r10 = t57;

    // 0x1810b4a1e: imul r10, rdi
    r10 = t58;

    // 0x1810b4a22: mov rcx, r10
    rcx = v3330;

    // 0x1810b4a25: shr rcx, 0x3c
    rcx = t59;

    // 0x1810b4a29: mov r11, r10
    r11 = v3330;

    // 0x1810b4a2c: shr r11, 0x20
    r11 = t60;

    // 0x1810b4a30: shr r11, cl
    r11 = t61;

    // 0x1810b4a33: xor r11, r10
    r11 = t62;

    // 0x1810b4a36: imul r11, rdi
    r11 = t63;

    // 0x1810b4a3a: xor r11, r8
    r11 = t64;

    // 0x1810b4a47: xor r10, r11
    r10 = t65;

    // 0x1810b4a54: mov r11, rdx
    r11 = v2790;

    // 0x1810b4a57: xor r11, rdi
    r11 = t66;

    // 0x1810b4a5a: imul r11, rdi
    r11 = t67;

    // 0x1810b4a5e: mov rcx, r11
    rcx = v3397;

    // 0x1810b4a61: shr rcx, 0x3c
    rcx = t68;

    // 0x1810b4a65: mov rbx, r11
    rbx = v3397;

    // 0x1810b4a68: shr rbx, 0x20
    rbx = t69;

    // 0x1810b4a6c: shr rbx, cl
    rbx = t70;

    // 0x1810b4a6f: imul rax, r14
    rax = v3300;

    // 0x1810b4a73: xor rbx, r11
    rbx = t71;

    // 0x1810b4a76: imul rbx, rdi
    rbx = t72;

    // 0x1810b4a7a: xor rbx, r8
    rbx = t73;

    // 0x1810b4a87: xor rcx, rbx
    rcx = t74;

    // 0x1810b4a8a: or rcx, r10
    rcx = t75;

    // 0x1810b4a92: sete bl
    rbx = t76;

    // 0x1810b4a9f: mov r11, rdx
    r11 = v2790;

    // 0x1810b4aa2: xor r11, r10
    r11 = t77;

    // 0x1810b4aa5: imul r11, r10
    r11 = t78;

    // 0x1810b4aa9: mov rcx, r11
    rcx = v3488;

    // 0x1810b4aac: shr rcx, 0x3c
    rcx = t79;

    // 0x1810b4ab0: mov r14, r11
    r14 = v3488;

    // 0x1810b4ab3: shr r14, 0x20
    r14 = t80;

    // 0x1810b4ab7: shr r14, cl
    r14 = t81;

    // 0x1810b4aba: and sil, bl
    rsi = t82;

    // 0x1810b4abd: xor r14, r11
    r14 = t83;

    // 0x1810b4ac0: imul r14, r10
    r14 = t84;

    // 0x1810b4ac4: xor r14, r8
    r14 = t85;

    // 0x1810b4ad3: xor rdi, r14
    rdi = t86;

    // 0x1810b4adb: sete cl
    rcx = t87;

    // 0x1810b4ade: mov rbx, rcx
    rbx = v3569;

    // 0x1810b4aeb: mov r11, rdx
    r11 = v2790;

    // 0x1810b4aee: xor r11, r10
    r11 = t88;

    // 0x1810b4af1: imul r11, r10
    r11 = t89;

    // 0x1810b4af5: mov rcx, r11
    rcx = v3584;

    // 0x1810b4af8: shr rcx, 0x3c
    rcx = t90;

    // 0x1810b4afc: mov r14, r11
    r14 = v3584;

    // 0x1810b4aff: shr r14, 0x20
    r14 = t91;

    // 0x1810b4b03: shr r14, cl
    r14 = t92;

    // 0x1810b4b06: movzx ecx, sil
    rcx = t93;

    // 0x1810b4b0a: and ebx, ecx
    rbx = t94;

    // 0x1810b4b11: xor r14, r11
    r14 = t95;

    // 0x1810b4b14: imul r14, r10
    r14 = t96;

    // 0x1810b4b18: xor r14, r8
    r14 = t97;

    // 0x1810b4b1b: mov r10, r15
    r10 = v3232;

    // 0x1810b4b1e: sub r10, rax
    r10 = t98;

    // 0x1810b4b2b: add r13, r14
    r13 = t99;

    // 0x1810b4b2e: add r13, r10
    r13 = t100;

    // 0x1810b4b31: imul r13, rbx
    r13 = t101;

    // 0x1810b4b54: mov rdi, rbp
    rdi = v3200;

    // 0x1810b4b60: sub r10, r13
    r10 = t102;

    // 0x1810b4b63: mov rcx, qword ptr [rsp + 8]
    rcx = v2673;

    // 0x1810b4b68: mov r15, qword ptr [rcx + 0x170]
    r15 = v2411;

    // 0x1810b4b79: mov r14, r15
    r14 = v3735;

    // 0x1810b4b7c: xor r14, rbp
    r14 = v3737;

    // 0x1810b4b83: mov rcx, r14
    rcx = v3748;

    // 0x1810b4b8a: mov r11, r14
    r11 = v3748;

    // 0x1810b4b9e: add r8, r10
    r8 = t103;

    // 0x1810b4bb2: mov r14, r15
    r14 = v3735;

    // 0x1810b4bb5: xor r14, r10
    r14 = v3798;

    // 0x1810b4bbc: mov rcx, r14
    rcx = v3809;

    // 0x1810b4bc3: mov rbp, r14
    rbp = v3809;

    // 0x1810b4bca: shr rbp, cl
    rbp = v3824;

    // 0x1810b4be1: mov rbx, r15
    rbx = v3735;

    // 0x1810b4be4: xor rbx, r10
    rbx = v3856;

    // 0x1810b4beb: mov rcx, rbx
    rcx = v3867;

    // 0x1810b4bf2: mov r14, rbx
    r14 = v3867;

    // 0x1810b4c28: imul r8, rdi
    r8 = v3779;

    // 0x1810b4c41: mov rbp, r15
    rbp = v3735;

    // 0x1810b4c44: xor rbp, r10
    rbp = v3967;

    // 0x1810b4c4b: mov rcx, rbp
    rcx = v3978;

    // 0x1810b4c52: mov r14, rbp
    r14 = v3978;

    // 0x1810b4c8b: mov rbx, r15
    rbx = v3735;

    // 0x1810b4c8e: xor rbx, r10
    rbx = v4060;

    // 0x1810b4c95: mov rcx, rbx
    rcx = v4071;

    // 0x1810b4c9c: mov rsi, rbx
    rsi = v4071;

    // 0x1810b4cb0: add r13, rax
    r13 = t104;

    // 0x1810b4cb3: sub rsi, r9
    rsi = t105;

    // 0x1810b4cb6: mov rax, rsi
    rax = v4126;

    // 0x1810b4cb9: sub rax, r13
    rax = t106;

    // 0x1810b4cbc: sub rax, r8
    rax = t107;

    // 0x1810b4cc9: add rcx, rax
    rcx = t108;

    // 0x1810b4ccc: mov r10, qword ptr [rsp + 8]
    r10 = v2673;

    // 0x1810b4cd1: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1810b4cd9: add r9, rax
    r9 = t109;

    // 0x1810b4ce1: add r13, r9
    r13 = t110;

    // 0x1810b4ce4: add r13, r8
    r13 = t111;

    // 0x1810b4ceb: add r13, rcx
    r13 = v4204;

    // 0x1810b4cee: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x1810b4cf2: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2058;

    // 0x1810b4cf9: sub rax, rcx
    rax = t112;

    // 0x1810b4cfc: mov r11, rbp
    r11 = v4053;

    // 0x1810b4cff: or r11, rdi
    r11 = v3941;

    // 0x1810b4d06: mov r8b, byte ptr [rsp + 6]
    r8 = t113;

    // 0x1810b4d0e: mov rdi, qword ptr [rsp + 0x20]
    rdi = v3551;

    // 0x1810b4d13: or rdi, qword ptr [rsp + 0x38]
    rdi = t114;

    // 0x1810b4d18: setne dil
    rdi = t115;

    // 0x1810b4d1c: or dil, r8b
    rdi = t115;

    // 0x1810b4d1f: and dil, bl
    rdi = t116;

    // 0x1810b4d22: movzx r8d, dil
    r8 = t117;

    // 0x1810b4d26: or r8, r11
    r8 = t118;

    // 0x1810b4d29: imul r8, rax
    r8 = t119;

    // 0x1810b4d2d: add r8, rcx
    r8 = t120;

    // 0x1810b4d3f: mov rax, qword ptr [rsp + 0x48]
    rax = v3202;

    // 0x1810b4d49: mov rcx, r15
    rcx = v3735;

    // 0x1810b4d6f: or rdi, rcx
    rdi = v4349;

    // 0x1810b4d72: or rax, rdi
    rax = v4372;

    // 0x1810b4d83: or rcx, rdi
    rcx = v4386;

    // 0x1810b4d93: lea rdi, [rcx + rdx]
    rdi = v2790;

    // 0x1810b4d9a: mov rbx, rdi
    rbx = v4425;

    // 0x1810b4d9d: sub rdi, rcx
    rdi = v4425;

    // 0x1810b4daa: and rbx, r10
    rbx = t121;

    // 0x1810b4dad: shr rdx, 0x27
    rdx = t122;

    // 0x1810b4dbb: adc eax, edx
    rax = t123;

    // 0x1810b4dbd: and rdi, r10
    rdi = t124;

    // 0x1810b4dc3: sbb eax, ecx
    rax = t123;

    // 0x1810b4dc5: shl rax, 0x27
    rax = t125;

    // 0x1810b4dc9: or rdi, rax
    rdi = t126;

    // 0x1810b4dd6: and rcx, rdi
    rcx = t127;

    // 0x1810b4dd9: shr rax, 0x2a
    rax = t128;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    rbx = t129;

    // 0x1810b4ded: mul rdx
    rax = t130;
    rdx = t131;

    // 0x1810b4df0: mov r9, rax
    r9 = v4553;

    // 0x1810b4df3: mov rdi, rdx
    rdi = v4554;

    // 0x1810b4e00: mov rax, rcx
    rax = v4532;

    // 0x1810b4e03: mul rdx
    rax = t132;
    rdx = t133;

    // 0x1810b4e06: add edi, ebx
    rdi = t134;

    // 0x1810b4e08: add rax, r9
    rax = t135;

    // 0x1810b4e0b: adc edx, edi
    rdx = t136;

    // 0x1810b4e17: lea rdi, [rax + rcx]
    rdi = t137;

    // 0x1810b4e1b: and rcx, rax
    rcx = t138;

    // 0x1810b4e1e: add rcx, rcx
    rcx = t139;

    // 0x1810b4e21: mov rbx, rdi
    rbx = v4599;

    // 0x1810b4e24: sub rdi, rcx
    rdi = t140;

    // 0x1810b4e27: shl edx, 0x19
    rdx = t141;

    // 0x1810b4e2a: mov r9, rax
    r9 = v4580;

    // 0x1810b4e2d: shr r9, 0x27
    r9 = t142;

    // 0x1810b4e31: or r9d, edx
    r9 = t143;

    // 0x1810b4e34: mov rcx, rax
    rcx = v4580;

    // 0x1810b4e37: and rcx, r10
    rcx = t144;

    // 0x1810b4e3a: and rbx, r10
    rbx = t145;

    // 0x1810b4e3d: and rdi, r10
    rdi = t146;

    // 0x1810b4e40: shr rax, 0x26
    rax = t147;

    // 0x1810b4e44: and eax, 0xdfb21e
    rax = t148;

    // 0x1810b4e4e: seta dl
    rdx = t149;

    // 0x1810b4e51: or edx, eax
    rdx = t150;

    // 0x1810b4e60: lea rax, [rcx + r13 + 0x26aa7]
    rax = t151;

    // 0x1810b4e68: mov r10, qword ptr [rsp + 8]
    r10 = v2673;

    // 0x1810b4e74: adc r9d, 0
    r9 = t152;

    // 0x1810b4e78: sub r9d, edx
    r9 = t153;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    r9 = t154;

    // 0x1810b4e82: shl r9, 0x27
    r9 = t155;

    // 0x1810b4e93: add rdi, rdx
    rdi = t156;

    // 0x1810b4e96: add rdi, r9
    rdi = t157;

    // 0x1810b4e99: add rdx, r15
    rdx = v4786;

    // 0x1810b4e9c: mov r9, qword ptr [rsp + 0x10]
    r9 = t158;

    // 0x1810b4ea1: imul rdi, r9
    rdi = t159;

    // 0x1810b4ea5: sub rdx, rdi
    rdx = t160;

    // 0x1810b4ea8: imul rdx, r11
    rdx = v4824;

    // 0x1810b4eac: add rdi, r14
    rdi = t161;

    // 0x1810b4eb9: add r8, rdi
    r8 = t162;

    // 0x1810b4ebc: add r8, rdx
    r8 = t163;

    // 0x1810b4ec6: mov dl, byte ptr [rsp + 7]
    rdx = t164;

    // 0x1810b4eca: or dl, byte ptr [rsp + 5]
    rdx = t165;

    // 0x1810b4ed4: or rdx, rbp
    rdx = v4053;

    // 0x1810b4eef: add rdx, rdi
    rdx = v4904;

    // 0x1810b4ef2: imul rdx, qword ptr [r10 + 0x178]
    rdx = t166;

    // 0x1810b4f01: mov rdi, qword ptr [rsp + 0x50]
    rdi = v3224;

    // 0x1810b4f06: mov r11, qword ptr [rsp + 0x30]
    r11 = v4164;

    // 0x1810b4f0b: sub rdi, r11
    rdi = t167;

    // 0x1810b4f18: add rdx, rdi
    rdx = t168;

    // 0x1810b4f1b: mov r8, qword ptr [rsp + 0x28]
    r8 = v3941;

    // 0x1810b4f20: imul rdx, r8
    rdx = v4943;

    // 0x1810b4f24: sub rsi, rdx
    rsi = t169;

    // 0x1810b4f31: add rdi, rsi
    rdi = t170;

    // 0x1810b4f34: add rdx, qword ptr [rsp + 0x40]
    rdx = t171;

    // 0x1810b4f43: add rsi, rdx
    rsi = t172;

    // 0x1810b4f4a: add rsi, rdi
    rsi = v4985;

    // 0x1810b4f72: imul rdx, r9
    rdx = t173;

    // 0x1810b4f7d: imul r12, r9
    r12 = t174;

    // 0x1810b4f8b: add rsi, r12
    rsi = t175;

    // 0x1810b4f8e: imul rsi, r8
    rsi = v5057;

    // 0x1810b4f92: sub r12, rsi
    r12 = t176;

    // 0x1810b4f95: add r12, rcx
    r12 = t177;

    // 0x1810b4f9c: add rsi, rdx
    rsi = t178;

    // 0x1810b4f9f: add rsi, r12
    rsi = v5089;

    // 0x1810b4fac: add rcx, rsi
    rcx = t179;

    // 0x1810b4faf: add rax, qword ptr [r10 + 0x50]
    rax = t180;

    // 0x1810b4fb3: add rcx, rax
    rcx = t181;

    // 0x1810b4fb6: mov r12, r10
    r12 = v4726;

    // 0x1810b4fbd: pop rbp
    rbp = v2057;

    // 0x18133af16: mov rbp, rsp
    rbp = v5146;

    // 0x18133af20: mov rax, qword ptr [r12]
    rax = v4724;

    // 0x18133af2b: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18133af37: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18133af43: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18133af4b: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v5018;

    // 0x18133af87: mov rcx, rdx
    rcx = v5207;

    // 0x18133af8a: mov r8, rdx
    r8 = v5207;

    // 0x18133afa2: mov rsi, rcx
    rsi = v5296;

    // 0x18133afac: mov rsi, r8
    rsi = v5259;

    // 0x18133afdf: add rax, rdx
    rax = v5373;

    // 0x18133afe2: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18133afe7: imul rax, r13
    rax = v5381;

    // 0x18133afeb: mov rdx, qword ptr [r12 + 0x78]
    rdx = v4296;

    // 0x18133aff7: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18133b006: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18133b015: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18133b030: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18133b03f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v4854;

    // 0x18133b04b: mov rsi, qword ptr [r12 + 0x178]
    rsi = v4914;

    // 0x18133b05a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v4997;

    // 0x18133b06a: mov rcx, r8
    rcx = v5371;

    // 0x18133b072: mov rax, rsi
    rax = v5512;

    // 0x18133b075: mov r10, rsi
    r10 = v5512;

    // 0x18133b08e: mov r8, rax
    r8 = v5564;

    // 0x18133b095: or rdi, r8
    rdi = v5518;

    // 0x18133b098: mov r8, r10
    r8 = v5527;

    // 0x18133b0b8: mov rbx, r11
    rbx = v5362;

    // 0x18133b0be: mov r15, rcx
    r15 = v5514;

    // 0x18133b0c1: add rdi, rax
    rdi = v5639;

    // 0x18133b0c4: imul rdi, r13
    rdi = v5649;

    // 0x18133b0da: mov r10, r9
    r10 = v5389;

    // 0x18133b0dd: mov r11, r9
    r11 = v5389;

    // 0x18133b0ed: mov rcx, r9
    rcx = v5389;

    // 0x18133b102: or r8, rsi
    r8 = v5698;

    // 0x18133b105: mov eax, edx
    rax = t182;

    // 0x18133b107: shr eax, 0x1f
    rax = t183;

    // 0x18133b118: imul rdx, rax
    rdx = t184;

    // 0x18133b11c: add rdx, r8
    rdx = t185;

    // 0x18133b14b: mov rdi, r15
    rdi = v5647;

    // 0x18133b14e: sub rdi, rdx
    rdi = t186;

    // 0x18133b158: imul rdi, r9
    rdi = v5831;

    // 0x18133b172: mov r15, r10
    r15 = v5685;

    // 0x18133b186: mov r14, rsi
    r14 = v5904;

    // 0x18133b197: mov r12, r10
    r12 = v5685;

    // 0x18133b1b9: sub rax, rdx
    rax = t187;

    // 0x18133b1bc: add rax, rsi
    rax = v5982;

    // 0x18133b1bf: sub rax, rdi
    rax = t188;

    // 0x18133b1c2: imul rax, r13
    rax = v5998;

    // 0x18133b1ec: or rsi, r8
    rsi = v6027;

    // 0x18133b1f9: mov r8, qword ptr [rbp - 0x48]
    r8 = v5750;

    // 0x18133b1fd: imul rax, r8
    rax = t189;

    // 0x18133b201: add rax, rsi
    rax = t190;

    // 0x18133b20b: sub rdx, rax
    rdx = t191;

    // 0x18133b219: imul rdx, r9
    rdx = v6092;

    // 0x18133b240: mov r13, rsi
    r13 = v6167;

    // 0x18133b265: sub rdi, rax
    rdi = t192;

    // 0x18133b268: add rdi, rsi
    rdi = v6225;

    // 0x18133b286: sub rdi, rdx
    rdi = t193;

    // 0x18133b289: mov r14, qword ptr [rbp - 0x28]
    r14 = v5242;

    // 0x18133b28d: imul rdi, r14
    rdi = v6263;

    // 0x18133b29f: or rcx, rsi
    rcx = v6256;

    // 0x18133b2ac: imul rax, r8
    rax = t194;

    // 0x18133b2b0: add rax, rcx
    rax = t195;

    // 0x18133b2b3: mov rcx, rax
    rcx = v6332;

    // 0x18133b2ce: mov rdx, r8
    rdx = v6355;

    // 0x18133b2d1: sub rdx, rcx
    rdx = t196;

    // 0x18133b2d8: imul rdx, r9
    rdx = v6359;

    // 0x18133b2ee: mov rax, r15
    rax = v6410;

    // 0x18133b31b: sub r13, rcx
    r13 = t197;

    // 0x18133b31e: add r13, rax
    r13 = v6476;

    // 0x18133b32b: mov r10, qword ptr [rbp - 0x40]
    r10 = v5499;

    // 0x18133b32f: mov rcx, r10
    rcx = v6494;

    // 0x18133b332: and rcx, rax
    rcx = t198;

    // 0x18133b335: lea r11, [r10 + 0x68]
    r11 = t199;

    // 0x18133b339: and r11, rax
    r11 = t200;

    // 0x18133b33c: sub r13, rdx
    r13 = t201;

    // 0x18133b33f: imul r13, r14
    r13 = v6514;

    // 0x18133b343: mov rdi, r14
    rdi = v6271;

    // 0x18133b346: mov r15, r10
    r15 = v6494;

    // 0x18133b349: shr r15, 0x26
    r15 = t202;

    // 0x18133b350: adc r15d, 0
    r15 = t203;

    // 0x18133b354: shl r15, 0x26
    r15 = t204;

    // 0x18133b358: or r15, r11
    r15 = t205;

    // 0x18133b365: mov r11, r10
    r11 = v6494;

    // 0x18133b368: xor r11, rbx
    r11 = t206;

    // 0x18133b36b: imul r11, rbx
    r11 = t207;

    // 0x18133b36f: mov rcx, r11
    rcx = v6579;

    // 0x18133b372: shr rcx, 0x3c
    rcx = t208;

    // 0x18133b376: mov rax, r11
    rax = v6579;

    // 0x18133b379: shr rax, 0x20
    rax = t209;

    // 0x18133b37d: shr rax, cl
    rax = t210;

    // 0x18133b380: xor rax, r11
    rax = t211;

    // 0x18133b38d: mov r12, r10
    r12 = v6494;

    // 0x18133b390: xor r12, r14
    r12 = t212;

    // 0x18133b393: imul r12, r14
    r12 = t213;

    // 0x18133b397: mov rcx, r12
    rcx = v6626;

    // 0x18133b39a: shr rcx, 0x3c
    rcx = t214;

    // 0x18133b39e: mov r11, r12
    r11 = v6626;

    // 0x18133b3a1: shr r11, 0x20
    r11 = t215;

    // 0x18133b3a5: shr r11, cl
    r11 = t216;

    // 0x18133b3a8: imul rax, rbx
    rax = t217;

    // 0x18133b3ac: xor r11, r12
    r11 = t218;

    // 0x18133b3af: imul r11, r14
    r11 = t219;

    // 0x18133b3b3: xor rax, r11
    rax = t220;

    // 0x18133b3c0: mov r14, r10
    r14 = v6494;

    // 0x18133b3c3: xor r14, rbx
    r14 = t221;

    // 0x18133b3c6: imul r14, rbx
    r14 = t222;

    // 0x18133b3ca: mov rcx, r14
    rcx = v6688;

    // 0x18133b3cd: shr rcx, 0x3c
    rcx = t223;

    // 0x18133b3d1: mov r12, r14
    r12 = v6688;

    // 0x18133b3d4: shr r12, 0x20
    r12 = t224;

    // 0x18133b3d8: shr r12, cl
    r12 = t225;

    // 0x18133b3e5: xor rcx, rax
    rcx = t226;

    // 0x18133b3e8: xor r12, r14
    r12 = t227;

    // 0x18133b3eb: imul r12, rbx
    r12 = t228;

    // 0x18133b3ef: xor r12, r11
    r12 = t229;

    // 0x18133b3fc: xor rbx, r12
    rbx = t230;

    // 0x18133b406: sub rdx, r15
    rdx = t231;

    // 0x18133b40b: or rbx, rcx
    rbx = t232;

    // 0x18133b40e: sete al
    rax = t233;

    // 0x18133b41b: mov r14, r10
    r14 = v6494;

    // 0x18133b41e: xor r14, rbx
    r14 = t234;

    // 0x18133b421: imul r14, rbx
    r14 = t235;

    // 0x18133b425: mov rcx, r14
    rcx = v6790;

    // 0x18133b428: shr rcx, 0x3c
    rcx = t236;

    // 0x18133b42c: mov r12, r14
    r12 = v6790;

    // 0x18133b42f: shr r12, 0x20
    r12 = t237;

    // 0x18133b433: shr r12, cl
    r12 = t238;

    // 0x18133b436: xor r12, r14
    r12 = t239;

    // 0x18133b439: imul r12, rbx
    r12 = t240;

    // 0x18133b43d: xor r12, r11
    r12 = t241;

    // 0x18133b452: sete cl
    rcx = t242;

    // 0x18133b455: and ecx, eax
    rcx = t243;

    // 0x18133b45e: mov rax, qword ptr [rbp - 0x38]
    rax = v5657;

    // 0x18133b46d: imul rdx, rcx
    rdx = t244;

    // 0x18133b47f: mov rax, r8
    rax = v6355;

    // 0x18133b482: sub rax, r15
    rax = t245;

    // 0x18133b485: sub rax, rdx
    rax = t246;

    // 0x18133b488: mov rdx, rax
    rdx = v6919;

    // 0x18133b495: mov r8, qword ptr [rbp - 0x18]
    r8 = v5447;

    // 0x18133b499: mov rbx, r8
    rbx = v6931;

    // 0x18133b4a3: mov rcx, rbx
    rcx = v6942;

    // 0x18133b4aa: mov rax, rbx
    rax = v6942;

    // 0x18133b4b8: imul rdx, rcx
    rdx = v6927;

    // 0x18133b4d4: mov r9, r8
    r9 = v6931;

    // 0x18133b4de: mov rcx, r9
    rcx = v7010;

    // 0x18133b4e5: mov rdx, r9
    rdx = v7010;

    // 0x18133b4f9: mov r14, r8
    r14 = v6931;

    // 0x18133b503: mov rcx, r14
    rcx = v7050;

    // 0x18133b50a: mov r12, r14
    r12 = v7050;

    // 0x18133b53c: mov rbx, r8
    rbx = v6931;

    // 0x18133b546: mov rcx, rbx
    rcx = v7128;

    // 0x18133b54d: mov r14, rbx
    r14 = v7128;

    // 0x18133b56e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5209;

    // 0x18133b5a8: mov rdx, r8
    rdx = v6931;

    // 0x18133b5b2: mov rcx, rdx
    rcx = v7258;

    // 0x18133b5b9: mov r12, rdx
    r12 = v7258;

    // 0x18133b5fa: sub r8, r9
    r8 = v7341;

    // 0x18133b607: xor r10, rax
    r10 = t247;

    // 0x18133b60a: imul r10, rax
    r10 = t248;

    // 0x18133b60e: mov rcx, r10
    rcx = v7360;

    // 0x18133b611: shr rcx, 0x3c
    rcx = t249;

    // 0x18133b615: mov rdi, r10
    rdi = v7360;

    // 0x18133b618: shr rdi, 0x20
    rdi = t250;

    // 0x18133b61c: shr rdi, cl
    rdi = t251;

    // 0x18133b61f: imul r8, qword ptr [rbp - 0x48]
    r8 = t252;

    // 0x18133b624: add r8, r9
    r8 = v7389;

    // 0x18133b627: xor rdi, r10
    rdi = t253;

    // 0x18133b62a: imul rdi, rax
    rdi = t254;

    // 0x18133b62e: xor rdi, r11
    rdi = t255;

    // 0x18133b631: mov rdx, rdi
    rdx = v7412;

    // 0x18133b63a: mov r14, rsi
    r14 = v7184;

    // 0x18133b63d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5827;

    // 0x18133b65c: sub r12, r8
    r12 = t256;

    // 0x18133b65f: add r12, 0x41e00
    r12 = t257;

    // 0x18133b666: imul r12, rax
    r12 = v7477;

    // 0x18133b66a: sub rdx, r8
    rdx = t258;

    // 0x18133b66d: sub rdx, r12
    rdx = t259;

    // 0x18133b67a: mov r8, qword ptr [rbp - 0x30]
    r8 = v5473;

    // 0x18133b67e: mov rax, r8
    rax = v7507;

    // 0x18133b681: xor rax, r9
    rax = t260;

    // 0x18133b684: imul rax, r9
    rax = t261;

    // 0x18133b688: mov rcx, rax
    rcx = v7518;

    // 0x18133b68b: shr rcx, 0x3c
    rcx = t262;

    // 0x18133b68f: mov rsi, rax
    rsi = v7518;

    // 0x18133b692: shr rsi, 0x20
    rsi = t263;

    // 0x18133b696: shr rsi, cl
    rsi = t264;

    // 0x18133b6a3: add rcx, rdx
    rcx = t265;

    // 0x18133b6a6: mov r11, rcx
    r11 = v7549;

    // 0x18133b6a9: xor rsi, rax
    rsi = t266;

    // 0x18133b6ac: imul rsi, r9
    rsi = t267;

    // 0x18133b6ba: mov r9, r8
    r9 = v7507;

    // 0x18133b6bd: xor r9, rax
    r9 = t268;

    // 0x18133b6c0: imul r9, rax
    r9 = t269;

    // 0x18133b6c4: mov rcx, r9
    rcx = v7581;

    // 0x18133b6c7: shr rcx, 0x3c
    rcx = t270;

    // 0x18133b6cb: mov rdx, r9
    rdx = v7581;

    // 0x18133b6ce: shr rdx, 0x20
    rdx = t271;

    // 0x18133b6d2: shr rdx, cl
    rdx = t272;

    // 0x18133b6d5: xor rdx, r9
    rdx = t273;

    // 0x18133b6d8: imul rdx, rax
    rdx = t274;

    // 0x18133b6e4: mov rax, qword ptr [rbp - 0xa8]
    rax = v6852;

    // 0x18133b6eb: mov rcx, r10
    rcx = v7436;

    // 0x18133b6ee: and eax, ecx
    rax = t275;

    // 0x18133b6f7: imul r11, rax
    r11 = t276;

    // 0x18133b6ff: xor rdx, rsi
    rdx = t277;

    // 0x18133b712: sete r9b
    r9 = t278;

    // 0x18133b716: and r9d, ecx
    r9 = t279;

    // 0x18133b723: mov rax, r8
    rax = v7507;

    // 0x18133b726: xor rax, rdi
    rax = t280;

    // 0x18133b729: imul rax, rdi
    rax = t281;

    // 0x18133b72d: mov rcx, rax
    rcx = v7717;

    // 0x18133b730: shr rcx, 0x3c
    rcx = t282;

    // 0x18133b734: mov rdx, rax
    rdx = v7717;

    // 0x18133b737: shr rdx, 0x20
    rdx = t283;

    // 0x18133b73b: shr rdx, cl
    rdx = t284;

    // 0x18133b73e: xor rdx, rax
    rdx = t285;

    // 0x18133b741: imul rdx, rdi
    rdx = t286;

    // 0x18133b745: xor rdx, rsi
    rdx = t287;

    // 0x18133b757: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5782;

    // 0x18133b75e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5850;

    // 0x18133b762: lea rcx, [rcx + rdx]
    rcx = t288;

    // 0x18133b766: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6006;

    // 0x18133b772: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6082;

    // 0x18133b776: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6122;

    // 0x18133b77a: lea rcx, [rcx + rdx]
    rcx = t289;

    // 0x18133b77e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6273;

    // 0x18133b78d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6340;

    // 0x18133b791: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6378;

    // 0x18133b798: lea rcx, [rcx + rdx]
    rcx = t290;

    // 0x18133b7a5: sete al
    rax = t291;

    // 0x18133b7b2: mov rdi, r8
    rdi = v7507;

    // 0x18133b7b5: mov r10, r8
    r10 = v7507;

    // 0x18133b7b8: xor rdi, rdx
    rdi = t292;

    // 0x18133b7bb: imul rdi, rdx
    rdi = t293;

    // 0x18133b7bf: mov rcx, rdi
    rcx = v7857;

    // 0x18133b7c2: shr rcx, 0x3c
    rcx = t294;

    // 0x18133b7c6: mov r8, rdi
    r8 = v7857;

    // 0x18133b7c9: shr r8, 0x20
    r8 = t295;

    // 0x18133b7cd: shr r8, cl
    r8 = t296;

    // 0x18133b7d0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6885;

    // 0x18133b7d7: add rcx, r15
    rcx = t297;

    // 0x18133b7da: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6973;

    // 0x18133b7e5: xor r8, rdi
    r8 = t298;

    // 0x18133b7e8: imul r8, rdx
    r8 = t299;

    // 0x18133b7ec: xor r8, rsi
    r8 = t300;

    // 0x18133b802: sete r14b
    r14 = t301;

    // 0x18133b806: and r14d, eax
    r14 = t302;

    // 0x18133b809: and r14d, r9d
    r14 = t303;

    // 0x18133b80c: mov rbx, r14
    rbx = v7946;

    // 0x18133b81d: mov rdx, r10
    rdx = v7848;

    // 0x18133b820: xor rdx, rax
    rdx = t304;

    // 0x18133b823: imul rdx, rax
    rdx = t305;

    // 0x18133b827: mov rcx, rdx
    rcx = v7977;

    // 0x18133b82a: shr rcx, 0x3c
    rcx = t306;

    // 0x18133b82e: mov r13, rdx
    r13 = v7977;

    // 0x18133b831: shr r13, 0x20
    r13 = t307;

    // 0x18133b835: shr r13, cl
    r13 = t308;

    // 0x18133b838: xor r13, rdx
    r13 = t309;

    // 0x18133b83b: imul r13, rax
    r13 = t310;

    // 0x18133b83f: xor r13, rsi
    r13 = t311;

    // 0x18133b842: mov rcx, r13
    rcx = v8017;

    // 0x18133b845: sub rcx, qword ptr [rbp - 0x18]
    rcx = t312;

    // 0x18133b849: sub rcx, r12
    rcx = t313;

    // 0x18133b84c: mov r14, qword ptr [rbp - 0x10]
    r14 = v7657;

    // 0x18133b850: sub rcx, r14
    rcx = t314;

    // 0x18133b85d: add r11, rcx
    r11 = t315;

    // 0x18133b86a: mov r15, qword ptr [rbp - 0x90]
    r15 = v5207;

    // 0x18133b871: mov r9, r15
    r9 = v8064;

    // 0x18133b87b: mov rcx, r9
    rcx = v8075;

    // 0x18133b882: mov r8, r9
    r8 = v8075;

    // 0x18133b896: mov r10, r15
    r10 = v8064;

    // 0x18133b8a0: mov rcx, r10
    rcx = v8115;

    // 0x18133b8a7: mov rdx, r10
    rdx = v8115;

    // 0x18133b8d9: mov r8, r15
    r8 = v8064;

    // 0x18133b8e3: mov rcx, r8
    rcx = v8193;

    // 0x18133b8ea: mov r9, r8
    r9 = v8193;

    // 0x18133b90b: imul r11, rbx
    r11 = t316;

    // 0x18133b90f: mov r10, qword ptr [rbp - 0x28]
    r10 = v5242;

    // 0x18133b919: lea rsi, [r12 + r14]
    rsi = t317;

    // 0x18133b91d: mov r14, qword ptr [rbp - 0x18]
    r14 = v7393;

    // 0x18133b921: add rsi, r14
    rsi = t318;

    // 0x18133b924: add rsi, r11
    rsi = t319;

    // 0x18133b931: sub r8, rsi
    r8 = t320;

    // 0x18133b93b: imul r8, rdi
    r8 = v8286;

    // 0x18133b94f: mov rdi, r15
    rdi = v8064;

    // 0x18133b959: mov rcx, rdi
    rcx = v8331;

    // 0x18133b960: mov r9, rdi
    r9 = v8331;

    // 0x18133b989: mov r9, rax
    r9 = v8402;

    // 0x18133b996: mov rdi, r15
    rdi = v8064;

    // 0x18133b9a0: mov rcx, rdi
    rcx = v8417;

    // 0x18133b9a7: mov r10, rdi
    r10 = v8417;

    // 0x18133b9c8: mov rcx, r10
    rcx = v8466;

    // 0x18133b9cb: sub rcx, r14
    rcx = t321;

    // 0x18133b9ce: sub rcx, r12
    rcx = t322;

    // 0x18133b9d1: sub rcx, qword ptr [rbp - 0x10]
    rcx = t323;

    // 0x18133b9d5: sub rcx, r11
    rcx = t324;

    // 0x18133b9d8: sub rcx, r8
    rcx = t325;

    // 0x18133b9e5: add rax, rcx
    rax = t326;

    // 0x18133b9e8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5168;

    // 0x18133b9ef: add rsi, rdi
    rsi = t327;

    // 0x18133b9f2: add rsi, r8
    rsi = t328;

    // 0x18133b9f9: mov r15, r9
    r15 = v8448;

    // 0x18133ba0a: add rsi, rcx
    rsi = t329;

    // 0x18133ba0d: add rsi, rax
    rsi = v8573;

    // 0x18133ba22: mov r9, qword ptr [rbp - 0x30]
    r9 = v5473;

    // 0x18133ba26: sub rax, r9
    rax = t330;

    // 0x18133ba33: add r14, rax
    r14 = t331;

    // 0x18133ba40: mov r8, qword ptr [rbp - 0x40]
    r8 = v5499;

    // 0x18133ba44: mov rdx, r8
    rdx = v8631;

    // 0x18133ba47: xor rdx, rax
    rdx = t332;

    // 0x18133ba4a: imul rdx, rax
    rdx = t333;

    // 0x18133ba4e: mov rcx, rdx
    rcx = v8642;

    // 0x18133ba51: shr rcx, 0x3c
    rcx = t334;

    // 0x18133ba55: mov rsi, rdx
    rsi = v8642;

    // 0x18133ba58: shr rsi, 0x20
    rsi = t335;

    // 0x18133ba5c: shr rsi, cl
    rsi = t336;

    // 0x18133ba5f: xor rsi, rdx
    rsi = t337;

    // 0x18133ba62: imul rsi, rax
    rsi = t338;

    // 0x18133ba70: mov rdx, r8
    rdx = v8631;

    // 0x18133ba73: xor rdx, rax
    rdx = t339;

    // 0x18133ba76: imul rdx, rax
    rdx = t340;

    // 0x18133ba7a: mov rcx, rdx
    rcx = v8693;

    // 0x18133ba7d: mov r8, rdx
    r8 = v8693;

    // 0x18133ba80: shr rcx, 0x3c
    rcx = t341;

    // 0x18133ba84: shr rdx, 0x20
    rdx = t342;

    // 0x18133ba88: shr rdx, cl
    rdx = t343;

    // 0x18133ba8b: xor rdx, r8
    rdx = t344;

    // 0x18133ba8e: imul rdx, rax
    rdx = t345;

    // 0x18133ba92: xor rdx, rsi
    rdx = t346;

    // 0x18133ba9f: xor rax, rdx
    rax = t347;

    // 0x18133baac: imul rcx, rax
    rcx = t348;

    // 0x18133bab0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7438;

    // 0x18133bab7: mov r10, rdx
    r10 = v8755;

    // 0x18133baba: imul r10, r14
    r10 = v8621;

    // 0x18133babe: lea rax, [r10 + r9]
    rax = t349;

    // 0x18133bac6: sub rcx, rax
    rcx = t350;

    // 0x18133bad3: add r11, rcx
    r11 = t351;

    // 0x18133bad6: mov rax, qword ptr [rbp - 0x38]
    rax = v7203;

    // 0x18133bada: lea rcx, [rdi + rax]
    rcx = t352;

    // 0x18133baec: sub rbx, rcx
    rbx = t353;

    // 0x18133baef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5750;

    // 0x18133baf3: imul rbx, rcx
    rbx = t354;

    // 0x18133baf7: add rax, rbx
    rax = t355;

    // 0x18133bb04: sub rdi, rax
    rdi = t356;

    // 0x18133bb07: imul rdi, rdx
    rdi = v8835;

    // 0x18133bb0b: mov rsi, rdx
    rsi = v8755;

    // 0x18133bb0e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7412;

    // 0x18133bb12: sub rdx, rax
    rdx = t357;

    // 0x18133bb15: mov r8, rax
    r8 = v8825;

    // 0x18133bb1c: sub rdx, rdi
    rdx = t358;

    // 0x18133bb1f: mov r9, rdi
    r9 = v8843;

    // 0x18133bb30: add rdi, rdx
    rdi = t359;

    // 0x18133bb33: mov rax, qword ptr [rbp - 0xa8]
    rax = v7639;

    // 0x18133bb3a: imul rdi, rax
    rdi = t360;

    // 0x18133bb42: sub r13, r8
    r13 = t361;

    // 0x18133bb45: sub r13, r9
    r13 = t362;

    // 0x18133bb48: sub r13, rdi
    r13 = t363;

    // 0x18133bb55: add rdx, r13
    rdx = t364;

    // 0x18133bb58: imul r11, rax
    r11 = t365;

    // 0x18133bb5c: mov r13, rax
    r13 = v8903;

    // 0x18133bb5f: add r10, r11
    r10 = t366;

    // 0x18133bb62: sub r14, r10
    r14 = t367;

    // 0x18133bb65: mov r12, qword ptr [rbp - 0x60]
    r12 = v7946;

    // 0x18133bb69: imul r14, r12
    r14 = t368;

    // 0x18133bb71: imul rdx, r12
    rdx = t369;

    // 0x18133bb79: or r12, rsi
    r12 = t370;

    // 0x18133bb84: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5194;

    // 0x18133bb8b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5181;

    // 0x18133bb92: sub rdx, rdi
    rdx = t371;

    // 0x18133bb95: mov rax, rcx
    rax = v8819;

    // 0x18133bb98: mov r14, rcx
    r14 = v8819;

    // 0x18133bb9b: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7319;

    // 0x18133bba2: or rax, r9
    rax = v9036;

    // 0x18133bba5: or rax, r12
    rax = t372;

    // 0x18133bba8: mov ecx, r13d
    rcx = t275;

    // 0x18133bbab: or ecx, eax
    rcx = t373;

    // 0x18133bbb8: and ecx, esi
    rcx = t374;

    // 0x18133bbba: and ecx, 1
    rcx = t375;

    // 0x18133bbbd: or ecx, r15d
    rcx = t375;

    // 0x18133bbc0: imul rdx, rcx
    rdx = t376;

    // 0x18133bbc4: add rdx, rdi
    rdx = t377;

    // 0x18133bbc7: mov r15, qword ptr [rbp - 0x100]
    r15 = v5131;

    // 0x18133bbce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8581;

    // 0x18133bbd9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5395;

    // 0x18133bbe0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7789;

    // 0x18133bbe4: sub rdx, rsi
    rdx = v9140;

    // 0x18133bbe7: imul rdx, rcx
    rdx = t378;

    // 0x18133bbeb: add rdx, rsi
    rdx = v9152;

    // 0x18133bbf2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5408;

    // 0x18133bbf9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7829;

    // 0x18133bbfd: sub rdx, rsi
    rdx = v9175;

    // 0x18133bc00: imul rdx, rcx
    rdx = t379;

    // 0x18133bc04: add rdx, rsi
    rdx = v9187;

    // 0x18133bc0e: neg r10
    r10 = t380;

    // 0x18133bc11: mov rsi, r10
    rsi = v9210;

    // 0x18133bc14: sub rsi, qword ptr [rbp - 0x30]
    rsi = t381;

    // 0x18133bc18: add rsi, qword ptr [rbp - 0x110]
    rsi = v9220;

    // 0x18133bc1f: mov rdi, r9
    rdi = v9040;

    // 0x18133bc30: sub rsi, qword ptr [rbp - 0x20]
    rsi = t382;

    // 0x18133bc34: mov r8, qword ptr [rbp - 0x68]
    r8 = v8294;

    // 0x18133bc38: imul rsi, r8
    rsi = v9244;

    // 0x18133bc3c: or r12, r13
    r12 = t383;

    // 0x18133bc49: add rdx, r9
    rdx = v9265;

    // 0x18133bc53: imul rdx, r14
    rdx = t384;

    // 0x18133bc5b: sub r9, rdx
    r9 = t385;

    // 0x18133bc68: add rdx, r9
    rdx = t386;

    // 0x18133bc6b: imul rdx, r12
    rdx = t387;

    // 0x18133bc76: sub r9, rdx
    r9 = t388;

    // 0x18133bc83: add r14, r9
    r14 = t389;

    // 0x18133bc86: imul r14, r8
    r14 = v9341;

    // 0x18133bc8a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8448;

    // 0x18133bc8e: or r8, rdx
    r8 = v9252;

    // 0x18133bc91: or rax, r8
    rax = t390;

    // 0x18133bc94: or rax, r13
    rax = t391;

    // 0x18133bc97: mov r13, qword ptr [rbp - 0x128]
    r13 = v5421;

    // 0x18133bc9e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7810;

    // 0x18133bca5: sub r13, rcx
    r13 = v9376;

    // 0x18133bca8: imul rax, r13
    rax = t392;

    // 0x18133bcac: add rax, rcx
    rax = v9388;

    // 0x18133bcb6: mov rax, qword ptr [rbp - 0x98]
    rax = v9066;

    // 0x18133bcc0: mov r13, qword ptr [rbp - 0x130]
    r13 = v5434;

    // 0x18133bcc7: sub r13, rcx
    r13 = v9420;

    // 0x18133bcca: or rax, rdx
    rax = v9353;

    // 0x18133bcd1: add r13, rcx
    r13 = v9378;

    // 0x18133bcdb: mov r13, qword ptr [rbp - 0x138]
    r13 = v5460;

    // 0x18133bce2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6872;

    // 0x18133bce9: sub r13, rcx
    r13 = v9460;

    // 0x18133bcf0: add r13, rcx
    r13 = v9462;

    // 0x18133bcfa: add r11, qword ptr [rbp - 0x40]
    r11 = t393;

    // 0x18133bcfe: mov rax, qword ptr [rbp - 0x20]
    rax = v8978;

    // 0x18133bd02: sub r10, rax
    r10 = t394;

    // 0x18133bd05: add r11, rax
    r11 = t395;

    // 0x18133bd08: sub r10, rsi
    r10 = t396;

    // 0x18133bd0b: add r11, rsi
    r11 = t397;

    // 0x18133bd12: mov r13, rdx
    r13 = v9353;

    // 0x18133bd15: add r11, r10
    r11 = v9529;

    // 0x18133bd1f: mov rax, qword ptr [rbp - 0x48]
    rax = v5750;

    // 0x18133bd23: xor al, 1
    rax = t398;

    // 0x18133bd25: movzx eax, al
    rax = t399;

    // 0x18133bd28: or rax, r12
    rax = t400;

    // 0x18133bd39: mov r12, qword ptr [rbp - 0x140]
    r12 = v5486;

    // 0x18133bd40: imul rsi, r12
    rsi = t401;

    // 0x18133bd44: imul rax, r12
    rax = t402;

    // 0x18133bd52: imul r11, rax
    r11 = t403;

    // 0x18133bd56: add r11, rsi
    r11 = t404;

    // 0x18133bd63: imul rsi, r12
    rsi = t405;

    // 0x18133bd67: imul rax, rcx
    rax = t406;

    // 0x18133bd6b: add rax, rsi
    rax = t407;

    // 0x18133bd6e: imul rax, r8
    rax = v9620;

    // 0x18133bd72: add rax, r11
    rax = t408;

    // 0x18133bd7c: mov rax, qword ptr [rbp - 0x90]
    rax = v8466;

    // 0x18133bd83: sub rax, qword ptr [rbp - 0x38]
    rax = t409;

    // 0x18133bd87: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8843;

    // 0x18133bd8b: sub rax, rdx
    rax = t410;

    // 0x18133bd8e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8905;

    // 0x18133bd92: sub rax, rsi
    rax = t411;

    // 0x18133bd95: mov r8, qword ptr [rbp - 0x58]
    r8 = v8993;

    // 0x18133bd99: sub rax, r8
    rax = t412;

    // 0x18133bd9c: mov rcx, rax
    rcx = v9683;

    // 0x18133bda9: add rax, rcx
    rax = t413;

    // 0x18133bdac: add rbx, qword ptr [rbp - 0x18]
    rbx = t414;

    // 0x18133bdb0: add rbx, rdx
    rbx = t415;

    // 0x18133bdb3: add rbx, rsi
    rbx = t416;

    // 0x18133bdb6: add rbx, r8
    rbx = t417;

    // 0x18133bdc3: add rcx, rbx
    rcx = t418;

    // 0x18133bdca: add rcx, rax
    rcx = v9737;

    // 0x18133bdde: add rax, qword ptr [rbp - 0xb8]
    rax = t419;

    // 0x18133bdfa: sub r9, r14
    r9 = t420;

    // 0x18133bdfd: add r9, rax
    r9 = t421;

    // 0x18133be04: add rdi, qword ptr [rbp - 0x108]
    rdi = v5685;

    // 0x18133be0b: add rdi, qword ptr [rbp - 0x30]
    rdi = t422;

    // 0x18133be0f: add rdi, qword ptr [rbp - 0xa0]
    rdi = t423;

    // 0x18133be16: add rdi, r14
    rdi = t424;

    // 0x18133be19: add rdi, r9
    rdi = v9839;

    // 0x18133be26: add rax, rdi
    rax = t425;

    // 0x18133be29: add rax, qword ptr [rbp - 0x28]
    rax = t426;

    // 0x18133be2d: mov r12, r15
    r12 = v9114;

    // 0x18133be37: pop rbp
    rbp = v5141;

    // 0x1803ace21: mov rsp, r12
    rsp = v9873;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9106;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9156;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9191;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9392;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9441;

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
    rsi = v9476;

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
    rax = v9543;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9632;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v9917;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9915;

    // 0x18000fb89: mov rdx, r8
    rdx = v9907;

    // 0x18000fb8c: imul rdx, rax
    rdx = t427;

    // 0x18000fb90: mov r10, rdx
    r10 = v10023;

    // 0x18000fb93: shr r10, 0x20
    r10 = t428;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10023;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t429;

    // 0x18000fb9e: shr r10, cl
    r10 = t430;

    // 0x18000fba1: xor r10, rdx
    r10 = t431;

    // 0x18000fba4: imul r10, rax
    r10 = t432;

    // 0x18000fba8: xor r10, r8
    r10 = t433;

    // 0x18000fbb5: imul rax, r10
    rax = t434;

    // 0x18000fbc3: xor rcx, rax
    rcx = t435;

    // 0x18000fbd0: imul rax, r10
    rax = t436;

    // 0x18000fbde: xor r8, rax
    r8 = t437;

    // 0x18000fbeb: imul rax, r10
    rax = t438;

    // 0x18000fbf9: xor rsi, rax
    rsi = t439;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10078;

    // 0x18000fc04: mov rax, r10
    rax = v10115;

    // 0x18000fc07: mul r9
    rax = t440;
    rdx = t441;

    // 0x18000fc0a: div r11
    rax = t442;
    rdx = t443;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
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
    *(uint8_t*)0x7fff001fee7f = t451;
    *(uint8_t*)0x7fff001fee7e = t452;
    *(uint8_t*)0x7fff001fee7d = t453;
    *(uint8_t*)0x7fff001fee7c = t454;
    *(uint8_t*)0x7fff001fee7b = t455;
    *(uint8_t*)0x7fff001fee7a = t456;
    *(uint8_t*)0x7fff001fee79 = t457;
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
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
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
    *(uint8_t*)0x7fff001feebf = t465;
    *(uint8_t*)0x7fff001feebe = t466;
    *(uint8_t*)0x7fff001feebd = t467;
    *(uint8_t*)0x7fff001feebc = t468;
    *(uint8_t*)0x7fff001feebb = t469;
    *(uint8_t*)0x7fff001feeba = t470;
    *(uint8_t*)0x7fff001feeb9 = t471;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t472;
    *(uint8_t*)0x7fff001feec6 = t473;
    *(uint8_t*)0x7fff001feec5 = t474;
    *(uint8_t*)0x7fff001feec4 = t475;
    *(uint8_t*)0x7fff001feec3 = t476;
    *(uint8_t*)0x7fff001feec2 = t477;
    *(uint8_t*)0x7fff001feec1 = t478;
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
    *(uint8_t*)0x7fff001feee7 = t479;
    *(uint8_t*)0x7fff001feee6 = t480;
    *(uint8_t*)0x7fff001feee5 = t481;
    *(uint8_t*)0x7fff001feee4 = t482;
    *(uint8_t*)0x7fff001feee3 = t483;
    *(uint8_t*)0x7fff001feee2 = t484;
    *(uint8_t*)0x7fff001feee1 = t485;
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
    *(uint8_t*)0x7fff001feeff = t486;
    *(uint8_t*)0x7fff001feefe = t487;
    *(uint8_t*)0x7fff001feefd = t488;
    *(uint8_t*)0x7fff001feefc = t489;
    *(uint8_t*)0x7fff001feefb = t490;
    *(uint8_t*)0x7fff001feefa = t491;
    *(uint8_t*)0x7fff001feef9 = t492;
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
    *(uint8_t*)0x7fff001fef0f = t493;
    *(uint8_t*)0x7fff001fef0e = t494;
    *(uint8_t*)0x7fff001fef0d = t495;
    *(uint8_t*)0x7fff001fef0c = t496;
    *(uint8_t*)0x7fff001fef0b = t497;
    *(uint8_t*)0x7fff001fef0a = t498;
    *(uint8_t*)0x7fff001fef09 = t499;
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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t500;
    *(uint8_t*)0x7fff001fef36 = t501;
    *(uint8_t*)0x7fff001fef35 = t502;
    *(uint8_t*)0x7fff001fef34 = t503;
    *(uint8_t*)0x7fff001fef33 = t504;
    *(uint8_t*)0x7fff001fef32 = t505;
    *(uint8_t*)0x7fff001fef31 = t506;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t507;
    *(uint8_t*)0x7fff001fef66 = t508;
    *(uint8_t*)0x7fff001fef65 = t509;
    *(uint8_t*)0x7fff001fef64 = t510;
    *(uint8_t*)0x7fff001fef63 = t511;
    *(uint8_t*)0x7fff001fef62 = t512;
    *(uint8_t*)0x7fff001fef61 = t513;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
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

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t514;
    *(uint8_t*)0x7fff001fef7e = t515;
    *(uint8_t*)0x7fff001fef7d = t516;
    *(uint8_t*)0x7fff001fef7c = t517;
    *(uint8_t*)0x7fff001fef7b = t518;
    *(uint8_t*)0x7fff001fef7a = t519;
    *(uint8_t*)0x7fff001fef79 = t520;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t521;
    *(uint8_t*)0x7fff001fefbe = t522;
    *(uint8_t*)0x7fff001fefbd = t523;
    *(uint8_t*)0x7fff001fefbc = t524;
    *(uint8_t*)0x7fff001fefbb = t525;
    *(uint8_t*)0x7fff001fefba = t526;
    *(uint8_t*)0x7fff001fefb9 = t527;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c1ea9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013ee0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013ee1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810b483c: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810b4973: cmp r10, rax
    *(bytes<0>*)<sym> = t528;

    // 0x1810b497a: and r9d, edi
    *(bytes<0>*)<sym> = t529;

    // 0x1810b498b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x51164d8b27281239;

    // 0x1810b499f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x51164d8b2728123a;

    // 0x1810b49ba: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fee20 = v3202;

    // 0x1810b49c8: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fee2f = t530;
    *(uint8_t*)0x7fff001fee2e = t531;
    *(uint8_t*)0x7fff001fee2d = t532;
    *(uint8_t*)0x7fff001fee2c = t533;
    *(uint8_t*)0x7fff001fee2b = t534;
    *(uint8_t*)0x7fff001fee2a = t535;
    *(uint8_t*)0x7fff001fee29 = t536;
    *(uint64_t*)0x7fff001fee28 = v3224;

    // 0x1810b49cd: mov qword ptr [rsp + 8], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1810b4a8d: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v3457;

    // 0x1810b4ad6: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fedff = t544;
    *(uint8_t*)0x7fff001fedfe = t545;
    *(uint8_t*)0x7fff001fedfd = t546;
    *(uint8_t*)0x7fff001fedfc = t547;
    *(uint8_t*)0x7fff001fedfb = t548;
    *(uint8_t*)0x7fff001fedfa = t549;
    *(uint8_t*)0x7fff001fedf9 = t550;
    *(uint64_t*)0x7fff001fedf8 = v3551;

    // 0x1810b4b06: movzx ecx, sil
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1810b4b0a: and ebx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x1810b4b0c: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fedef = t554;
    *(uint8_t*)0x7fff001fedee = t555;
    *(uint8_t*)0x7fff001feded = t556;
    *(uint8_t*)0x7fff001fedec = t557;
    *(uint8_t*)0x7fff001fedeb = t558;
    *(uint8_t*)0x7fff001fedea = t559;
    *(uint8_t*)0x7fff001fede9 = t560;
    *(uint64_t*)0x7fff001fede8 = v3618;

    // 0x1810b4b3f: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xfe49d27fd2e6f5d;

    // 0x1810b4b51: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xfe49d27fd2e6f5e;

    // 0x1810b4b57: mov qword ptr [rsp + 0x18], rbp
    *(uint64_t*)0x7fff001fedf0 = v3200;

    // 0x1810b4c2c: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001fee00 = v3941;

    // 0x1810b4c75: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf93248b185662c23;

    // 0x1810b4cd4: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fee08 = v4164;

    // 0x1810b4cdc: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fee1f = t561;
    *(uint8_t*)0x7fff001fee1e = t562;
    *(uint8_t*)0x7fff001fee1d = t563;
    *(uint8_t*)0x7fff001fee1c = t564;
    *(uint8_t*)0x7fff001fee1b = t565;
    *(uint8_t*)0x7fff001fee1a = t566;
    *(uint8_t*)0x7fff001fee19 = t567;
    *(uint64_t*)0x7fff001fee18 = v4177;

    // 0x1810b4d22: movzx r8d, dil
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x1810b4d44: or qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = t158;

    // 0x1810b4db8: cmp rbx, r9
    *(bytes<0>*)<sym> = v4446;

    // 0x1810b4dbb: adc eax, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1810b4dc0: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810b4ddd: imul ebx, eax, 0x1a48e
    *(bytes<0>*)<sym> = t578;

    // 0x1810b4e06: add edi, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x1810b4e0b: adc edx, edi
    *(bytes<0>*)<sym> = t580;

    // 0x1810b4e27: shl edx, 0x19
    *(bytes<0>*)<sym> = t581;

    // 0x1810b4e31: or r9d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x1810b4e44: and eax, 0xdfb21e
    *(bytes<0>*)<sym> = t583;

    // 0x1810b4e4b: cmp rdi, rbx
    *(bytes<0>*)<sym> = t584;

    // 0x1810b4e51: or edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1810b4e53: cmp rbx, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x1810b4e6d: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v4724;

    // 0x1810b4e70: mov qword ptr [r10 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v4296;

    // 0x1810b4e74: adc r9d, 0
    *(bytes<0>*)<sym> = t601;

    // 0x1810b4e78: sub r9d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1810b4e7b: add r9d, 0x6fd90f
    *(bytes<0>*)<sym> = t603;

    // 0x1810b4ebf: mov qword ptr [r10 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v4854;

    // 0x1810b4efa: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t611;
    *(uint8_t*)0x7fff001fefbe = t612;
    *(uint8_t*)0x7fff001fefbd = t613;
    *(uint8_t*)0x7fff001fefbc = t614;
    *(uint8_t*)0x7fff001fefbb = t615;
    *(uint8_t*)0x7fff001fefba = t616;
    *(uint8_t*)0x7fff001fefb9 = t617;
    *(uint64_t*)0x7fff001fefb8 = v4914;

    // 0x1810b4f4d: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t618;
    *(uint8_t*)0x7fff001fefde = t619;
    *(uint8_t*)0x7fff001fefdd = t620;
    *(uint8_t*)0x7fff001fefdc = t621;
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint64_t*)0x7fff001fefd8 = v4997;

    // 0x1810b4f61: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5018;

    // 0x18133af15: push rbp
    *(uint8_t*)0x7fff001fee37 = t625;
    *(uint8_t*)0x7fff001fee36 = t626;
    *(uint8_t*)0x7fff001fee35 = t627;
    *(uint8_t*)0x7fff001fee34 = t628;
    *(uint8_t*)0x7fff001fee33 = t629;
    *(uint8_t*)0x7fff001fee32 = t630;
    *(uint8_t*)0x7fff001fee31 = t631;
    *(uint64_t*)0x7fff001fee30 = v5141;

    // 0x18133af24: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t632;
    *(uint8_t*)0x7fff001fed7e = t633;
    *(uint8_t*)0x7fff001fed7d = t634;
    *(uint8_t*)0x7fff001fed7c = t635;
    *(uint8_t*)0x7fff001fed7b = t636;
    *(uint8_t*)0x7fff001fed7a = t637;
    *(uint8_t*)0x7fff001fed79 = t638;
    *(uint64_t*)0x7fff001fed78 = v5168;

    // 0x18133af30: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t639;
    *(uint8_t*)0x7fff001fed96 = t640;
    *(uint8_t*)0x7fff001fed95 = t641;
    *(uint8_t*)0x7fff001fed94 = t642;
    *(uint8_t*)0x7fff001fed93 = t643;
    *(uint8_t*)0x7fff001fed92 = t644;
    *(uint8_t*)0x7fff001fed91 = t645;
    *(uint64_t*)0x7fff001fed90 = v5181;

    // 0x18133af3c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t646;
    *(uint8_t*)0x7fff001fed9e = t647;
    *(uint8_t*)0x7fff001fed9d = t648;
    *(uint8_t*)0x7fff001fed9c = t649;
    *(uint8_t*)0x7fff001fed9b = t650;
    *(uint8_t*)0x7fff001fed9a = t651;
    *(uint8_t*)0x7fff001fed99 = t652;
    *(uint64_t*)0x7fff001fed98 = v5194;

    // 0x18133af5d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6d58c77984b751;

    // 0x18133af60: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18133af71: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6d58c77984b752;

    // 0x18133af8d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5207;

    // 0x18133af9a: cmp eax, 0x28
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x18133afb3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x18133aff0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t653;
    *(uint8_t*)0x7fff001fed1e = t654;
    *(uint8_t*)0x7fff001fed1d = t655;
    *(uint8_t*)0x7fff001fed1c = t656;
    *(uint8_t*)0x7fff001fed1b = t657;
    *(uint8_t*)0x7fff001fed1a = t658;
    *(uint8_t*)0x7fff001fed19 = t659;
    *(uint64_t*)0x7fff001fed18 = v5395;

    // 0x18133afff: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t660;
    *(uint8_t*)0x7fff001fed16 = t661;
    *(uint8_t*)0x7fff001fed15 = t662;
    *(uint8_t*)0x7fff001fed14 = t663;
    *(uint8_t*)0x7fff001fed13 = t664;
    *(uint8_t*)0x7fff001fed12 = t665;
    *(uint8_t*)0x7fff001fed11 = t666;
    *(uint64_t*)0x7fff001fed10 = v5408;

    // 0x18133b00e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t667;
    *(uint8_t*)0x7fff001fed0e = t668;
    *(uint8_t*)0x7fff001fed0d = t669;
    *(uint8_t*)0x7fff001fed0c = t670;
    *(uint8_t*)0x7fff001fed0b = t671;
    *(uint8_t*)0x7fff001fed0a = t672;
    *(uint8_t*)0x7fff001fed09 = t673;
    *(uint64_t*)0x7fff001fed08 = v5421;

    // 0x18133b01d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t674;
    *(uint8_t*)0x7fff001fed06 = t675;
    *(uint8_t*)0x7fff001fed05 = t676;
    *(uint8_t*)0x7fff001fed04 = t677;
    *(uint8_t*)0x7fff001fed03 = t678;
    *(uint8_t*)0x7fff001fed02 = t679;
    *(uint8_t*)0x7fff001fed01 = t680;
    *(uint64_t*)0x7fff001fed00 = v5434;

    // 0x18133b02c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5447;

    // 0x18133b038: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t681;
    *(uint8_t*)0x7fff001fecfe = t682;
    *(uint8_t*)0x7fff001fecfd = t683;
    *(uint8_t*)0x7fff001fecfc = t684;
    *(uint8_t*)0x7fff001fecfb = t685;
    *(uint8_t*)0x7fff001fecfa = t686;
    *(uint8_t*)0x7fff001fecf9 = t687;
    *(uint64_t*)0x7fff001fecf8 = v5460;

    // 0x18133b047: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t688;
    *(uint8_t*)0x7fff001fee06 = t689;
    *(uint8_t*)0x7fff001fee05 = t690;
    *(uint8_t*)0x7fff001fee04 = t691;
    *(uint8_t*)0x7fff001fee03 = t692;
    *(uint8_t*)0x7fff001fee02 = t693;
    *(uint8_t*)0x7fff001fee01 = t694;
    *(uint64_t*)0x7fff001fee00 = v5473;

    // 0x18133b053: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t695;
    *(uint8_t*)0x7fff001fecf6 = t696;
    *(uint8_t*)0x7fff001fecf5 = t697;
    *(uint8_t*)0x7fff001fecf4 = t698;
    *(uint8_t*)0x7fff001fecf3 = t699;
    *(uint8_t*)0x7fff001fecf2 = t700;
    *(uint8_t*)0x7fff001fecf1 = t701;
    *(uint64_t*)0x7fff001fecf0 = v5486;

    // 0x18133b062: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t702;
    *(uint8_t*)0x7fff001fedf6 = t703;
    *(uint8_t*)0x7fff001fedf5 = t704;
    *(uint8_t*)0x7fff001fedf4 = t705;
    *(uint8_t*)0x7fff001fedf3 = t706;
    *(uint8_t*)0x7fff001fedf2 = t707;
    *(uint8_t*)0x7fff001fedf1 = t708;
    *(uint64_t*)0x7fff001fedf0 = v5499;

    // 0x18133b078: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5512;

    // 0x18133b085: cmp edi, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b09f: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133b0c8: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5242;

    // 0x18133b0cc: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5657;

    // 0x18133b0f4: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x32529f;

    // 0x18133b105: mov eax, edx
    *(bytes<0>*)<sym> = t709;

    // 0x18133b107: shr eax, 0x1f
    *(bytes<0>*)<sym> = t710;

    // 0x18133b10a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t711;
    *(uint8_t*)0x7fff001fedee = t712;
    *(uint8_t*)0x7fff001feded = t713;
    *(uint8_t*)0x7fff001fedec = t714;
    *(uint8_t*)0x7fff001fedeb = t715;
    *(uint8_t*)0x7fff001fedea = t716;
    *(uint8_t*)0x7fff001fede9 = t717;
    *(uint64_t*)0x7fff001fede8 = v5750;

    // 0x18133b129: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5209;

    // 0x18133b12d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x5937deec6b6d49cf;

    // 0x18133b13e: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x5937deec6b6d49d0;

    // 0x18133b151: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t718;
    *(uint8_t*)0x7fff001fedae = t719;
    *(uint8_t*)0x7fff001fedad = t720;
    *(uint8_t*)0x7fff001fedac = t721;
    *(uint8_t*)0x7fff001fedab = t722;
    *(uint8_t*)0x7fff001fedaa = t723;
    *(uint8_t*)0x7fff001feda9 = t724;
    *(uint64_t*)0x7fff001feda8 = v5782;

    // 0x18133b15c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t725;
    *(uint8_t*)0x7fff001fedb6 = t726;
    *(uint8_t*)0x7fff001fedb5 = t727;
    *(uint8_t*)0x7fff001fedb4 = t728;
    *(uint8_t*)0x7fff001fedb3 = t729;
    *(uint8_t*)0x7fff001fedb2 = t730;
    *(uint8_t*)0x7fff001fedb1 = t731;
    *(uint64_t*)0x7fff001fedb0 = v5850;

    // 0x18133b17c: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b190: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v5131;

    // 0x18133b19e: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b1c6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t732;
    *(uint8_t*)0x7fff001fedbe = t733;
    *(uint8_t*)0x7fff001fedbd = t734;
    *(uint8_t*)0x7fff001fedbc = t735;
    *(uint8_t*)0x7fff001fedbb = t736;
    *(uint8_t*)0x7fff001fedba = t737;
    *(uint8_t*)0x7fff001fedb9 = t738;
    *(uint64_t*)0x7fff001fedb8 = v6006;

    // 0x18133b1e0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x18133b20e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t739;
    *(uint8_t*)0x7fff001fedce = t740;
    *(uint8_t*)0x7fff001fedcd = t741;
    *(uint8_t*)0x7fff001fedcc = t742;
    *(uint8_t*)0x7fff001fedcb = t743;
    *(uint8_t*)0x7fff001fedca = t744;
    *(uint8_t*)0x7fff001fedc9 = t745;
    *(uint64_t*)0x7fff001fedc8 = v6082;

    // 0x18133b212: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5827;

    // 0x18133b21d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t746;
    *(uint8_t*)0x7fff001fedd6 = t747;
    *(uint8_t*)0x7fff001fedd5 = t748;
    *(uint8_t*)0x7fff001fedd4 = t749;
    *(uint8_t*)0x7fff001fedd3 = t750;
    *(uint8_t*)0x7fff001fedd2 = t751;
    *(uint8_t*)0x7fff001fedd1 = t752;
    *(uint64_t*)0x7fff001fedd0 = v6122;

    // 0x18133b236: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b24a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b26b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v5685;

    // 0x18133b291: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t753;
    *(uint8_t*)0x7fff001fedde = t754;
    *(uint8_t*)0x7fff001feddd = t755;
    *(uint8_t*)0x7fff001feddc = t756;
    *(uint8_t*)0x7fff001feddb = t757;
    *(uint8_t*)0x7fff001fedda = t758;
    *(uint8_t*)0x7fff001fedd9 = t759;
    *(uint64_t*)0x7fff001fedd8 = v6273;

    // 0x18133b295: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x18133b2d4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t760;
    *(uint8_t*)0x7fff001fede6 = t761;
    *(uint8_t*)0x7fff001fede5 = t762;
    *(uint8_t*)0x7fff001fede4 = t763;
    *(uint8_t*)0x7fff001fede3 = t764;
    *(uint8_t*)0x7fff001fede2 = t765;
    *(uint8_t*)0x7fff001fede1 = t766;
    *(uint64_t*)0x7fff001fede0 = v6340;

    // 0x18133b2dc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t767;
    *(uint8_t*)0x7fff001fed56 = t768;
    *(uint8_t*)0x7fff001fed55 = t769;
    *(uint8_t*)0x7fff001fed54 = t770;
    *(uint8_t*)0x7fff001fed53 = t771;
    *(uint8_t*)0x7fff001fed52 = t772;
    *(uint8_t*)0x7fff001fed51 = t773;
    *(uint64_t*)0x7fff001fed50 = v6378;

    // 0x18133b2e5: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18133b2f8: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x18133b34d: cmp r11, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x18133b350: adc r15d, 0
    *(bytes<0>*)<sym> = t775;

    // 0x18133b44a: cmp r12, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x18133b455: and ecx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x18133b457: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t778;
    *(uint8_t*)0x7fff001fed8e = t779;
    *(uint8_t*)0x7fff001fed8d = t780;
    *(uint8_t*)0x7fff001fed8c = t781;
    *(uint8_t*)0x7fff001fed8b = t782;
    *(uint8_t*)0x7fff001fed8a = t783;
    *(uint8_t*)0x7fff001fed89 = t784;
    *(uint64_t*)0x7fff001fed88 = v6852;

    // 0x18133b466: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6872;

    // 0x18133b471: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t785;
    *(uint8_t*)0x7fff001fed66 = t786;
    *(uint8_t*)0x7fff001fed65 = t787;
    *(uint8_t*)0x7fff001fed64 = t788;
    *(uint8_t*)0x7fff001fed63 = t789;
    *(uint8_t*)0x7fff001fed62 = t790;
    *(uint8_t*)0x7fff001fed61 = t791;
    *(uint64_t*)0x7fff001fed60 = v6885;

    // 0x18133b4bc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t792;
    *(uint8_t*)0x7fff001fed6e = t793;
    *(uint8_t*)0x7fff001fed6d = t794;
    *(uint8_t*)0x7fff001fed6c = t795;
    *(uint8_t*)0x7fff001fed6b = t796;
    *(uint8_t*)0x7fff001fed6a = t797;
    *(uint8_t*)0x7fff001fed69 = t798;
    *(uint64_t*)0x7fff001fed68 = v6973;

    // 0x18133b583: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7203;

    // 0x18133b5d7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa7316f4f0d630b4d;

    // 0x18133b5e5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7319;

    // 0x18133b634: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t799;
    *(uint8_t*)0x7fff001fedc6 = t800;
    *(uint8_t*)0x7fff001fedc5 = t801;
    *(uint8_t*)0x7fff001fedc4 = t802;
    *(uint8_t*)0x7fff001fedc3 = t803;
    *(uint8_t*)0x7fff001fedc2 = t804;
    *(uint8_t*)0x7fff001fedc1 = t805;
    *(uint64_t*)0x7fff001fedc0 = v7412;

    // 0x18133b647: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7438;

    // 0x18133b658: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t806;
    *(uint8_t*)0x7fff001fee1e = t807;
    *(uint8_t*)0x7fff001fee1d = t808;
    *(uint8_t*)0x7fff001fee1c = t809;
    *(uint8_t*)0x7fff001fee1b = t810;
    *(uint8_t*)0x7fff001fee1a = t811;
    *(uint8_t*)0x7fff001fee19 = t812;
    *(uint64_t*)0x7fff001fee18 = v7393;

    // 0x18133b6e1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x6e;

    // 0x18133b6ee: and eax, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x18133b6f0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t814;
    *(uint8_t*)0x7fff001fed8e = t815;
    *(uint8_t*)0x7fff001fed8d = t816;
    *(uint8_t*)0x7fff001fed8c = t817;
    *(uint8_t*)0x7fff001fed8b = t818;
    *(uint8_t*)0x7fff001fed8a = t819;
    *(uint8_t*)0x7fff001fed89 = t820;
    *(uint64_t*)0x7fff001fed88 = v7639;

    // 0x18133b6fb: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t821;
    *(uint8_t*)0x7fff001fee26 = t822;
    *(uint8_t*)0x7fff001fee25 = t823;
    *(uint8_t*)0x7fff001fee24 = t824;
    *(uint8_t*)0x7fff001fee23 = t825;
    *(uint8_t*)0x7fff001fee22 = t826;
    *(uint8_t*)0x7fff001fee21 = t827;
    *(uint64_t*)0x7fff001fee20 = v7657;

    // 0x18133b70f: cmp rdx, rax
    *(bytes<0>*)<sym> = t828;

    // 0x18133b716: and r9d, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x18133b754: cmp rdx, rcx
    *(bytes<0>*)<sym> = t830;

    // 0x18133b76e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7789;

    // 0x18133b786: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7810;

    // 0x18133b7a1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7829;

    // 0x18133b7e1: mov dword ptr [r11 + rcx], ebx
    *(uint8_t*)0x7fff001fed73 = 0x60;
    *(uint8_t*)0x7fff001fed72 = 0x5c;
    *(uint8_t*)0x7fff001fed71 = 0xfd;
    *(uint8_t*)0x7fff001fed70 = 0xe7;
    *(uint32_t*)0x7fff001fed70 = 0x605cfde7;

    // 0x18133b7f9: cmp r8, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x18133b806: and r14d, eax
    *(bytes<0>*)<sym> = t832;

    // 0x18133b809: and r14d, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x18133b80f: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t834;
    *(uint8_t*)0x7fff001fedd6 = t835;
    *(uint8_t*)0x7fff001fedd5 = t836;
    *(uint8_t*)0x7fff001fedd4 = t837;
    *(uint8_t*)0x7fff001fedd3 = t838;
    *(uint8_t*)0x7fff001fedd2 = t839;
    *(uint8_t*)0x7fff001fedd1 = t840;
    *(uint64_t*)0x7fff001fedd0 = v7946;

    // 0x18133b937: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8294;

    // 0x18133b983: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x30d160d795c6bc1e;

    // 0x18133b9c1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x4e;
    *(uint8_t*)0x7fff001feda6 = 0xda;
    *(uint8_t*)0x7fff001feda5 = 0xe6;
    *(uint8_t*)0x7fff001feda4 = 0x9d;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v8466;

    // 0x18133b9fc: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8448;

    // 0x18133ba10: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t841;
    *(uint8_t*)0x7fff001fee0e = t842;
    *(uint8_t*)0x7fff001fee0d = t843;
    *(uint8_t*)0x7fff001fee0c = t844;
    *(uint8_t*)0x7fff001fee0b = t845;
    *(uint8_t*)0x7fff001fee0a = t846;
    *(uint8_t*)0x7fff001fee09 = t847;
    *(uint64_t*)0x7fff001fee08 = v8581;

    // 0x18133bac2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t848;
    *(uint8_t*)0x7fff001fedf6 = t849;
    *(uint8_t*)0x7fff001fedf5 = t850;
    *(uint8_t*)0x7fff001fedf4 = t851;
    *(uint8_t*)0x7fff001fedf3 = t852;
    *(uint8_t*)0x7fff001fedf2 = t853;
    *(uint8_t*)0x7fff001fedf1 = t854;
    *(uint64_t*)0x7fff001fedf0 = v8763;

    // 0x18133bade: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t855;
    *(uint8_t*)0x7fff001fee1e = t856;
    *(uint8_t*)0x7fff001fee1d = t857;
    *(uint8_t*)0x7fff001fee1c = t858;
    *(uint8_t*)0x7fff001fee1b = t859;
    *(uint8_t*)0x7fff001fee1a = t860;
    *(uint8_t*)0x7fff001fee19 = t861;
    *(uint64_t*)0x7fff001fee18 = v8796;

    // 0x18133bb18: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t862;
    *(uint8_t*)0x7fff001fedfe = t863;
    *(uint8_t*)0x7fff001fedfd = t864;
    *(uint8_t*)0x7fff001fedfc = t865;
    *(uint8_t*)0x7fff001fedfb = t866;
    *(uint8_t*)0x7fff001fedfa = t867;
    *(uint8_t*)0x7fff001fedf9 = t868;
    *(uint64_t*)0x7fff001fedf8 = v8825;

    // 0x18133bb22: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t869;
    *(uint8_t*)0x7fff001fee26 = t870;
    *(uint8_t*)0x7fff001fee25 = t871;
    *(uint8_t*)0x7fff001fee24 = t872;
    *(uint8_t*)0x7fff001fee23 = t873;
    *(uint8_t*)0x7fff001fee22 = t874;
    *(uint8_t*)0x7fff001fee21 = t875;
    *(uint64_t*)0x7fff001fee20 = v8843;

    // 0x18133bb3e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t876;
    *(uint8_t*)0x7fff001fedc6 = t877;
    *(uint8_t*)0x7fff001fedc5 = t878;
    *(uint8_t*)0x7fff001fedc4 = t879;
    *(uint8_t*)0x7fff001fedc3 = t880;
    *(uint8_t*)0x7fff001fedc2 = t881;
    *(uint8_t*)0x7fff001fedc1 = t882;
    *(uint64_t*)0x7fff001fedc0 = v8905;

    // 0x18133bb6d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t883;
    *(uint8_t*)0x7fff001fee16 = t884;
    *(uint8_t*)0x7fff001fee15 = t885;
    *(uint8_t*)0x7fff001fee14 = t886;
    *(uint8_t*)0x7fff001fee13 = t887;
    *(uint8_t*)0x7fff001fee12 = t888;
    *(uint8_t*)0x7fff001fee11 = t889;
    *(uint64_t*)0x7fff001fee10 = v8978;

    // 0x18133bb75: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t890;
    *(uint8_t*)0x7fff001fedde = t891;
    *(uint8_t*)0x7fff001feddd = t892;
    *(uint8_t*)0x7fff001feddc = t893;
    *(uint8_t*)0x7fff001feddb = t894;
    *(uint8_t*)0x7fff001fedda = t895;
    *(uint8_t*)0x7fff001fedd9 = t896;
    *(uint64_t*)0x7fff001fedd8 = v8993;

    // 0x18133bbab: or ecx, eax
    *(bytes<0>*)<sym> = t897;

    // 0x18133bbb1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9066;

    // 0x18133bbb8: and ecx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x18133bbba: and ecx, 1
    *(bytes<0>*)<sym> = t899;

    // 0x18133bbd2: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t900;
    *(uint8_t*)0x7fff001fee46 = t901;
    *(uint8_t*)0x7fff001fee45 = t902;
    *(uint8_t*)0x7fff001fee44 = t903;
    *(uint8_t*)0x7fff001fee43 = t904;
    *(uint8_t*)0x7fff001fee42 = t905;
    *(uint8_t*)0x7fff001fee41 = t906;
    *(uint64_t*)0x7fff001fee40 = v9116;

    // 0x18133bbd5: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t907;
    *(uint8_t*)0x7fff001fee7e = t908;
    *(uint8_t*)0x7fff001fee7d = t909;
    *(uint8_t*)0x7fff001fee7c = t910;
    *(uint8_t*)0x7fff001fee7b = t911;
    *(uint8_t*)0x7fff001fee7a = t912;
    *(uint8_t*)0x7fff001fee79 = t913;
    *(uint64_t*)0x7fff001fee78 = v9106;

    // 0x18133bbee: mov qword ptr [r15 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t914;
    *(uint8_t*)0x7fff001feebe = t915;
    *(uint8_t*)0x7fff001feebd = t916;
    *(uint8_t*)0x7fff001feebc = t917;
    *(uint8_t*)0x7fff001feebb = t918;
    *(uint8_t*)0x7fff001feeba = t919;
    *(uint8_t*)0x7fff001feeb9 = t920;
    *(uint64_t*)0x7fff001feeb8 = v9156;

    // 0x18133bc07: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t921;
    *(uint8_t*)0x7fff001feec6 = t922;
    *(uint8_t*)0x7fff001feec5 = t923;
    *(uint8_t*)0x7fff001feec4 = t924;
    *(uint8_t*)0x7fff001feec3 = t925;
    *(uint8_t*)0x7fff001feec2 = t926;
    *(uint8_t*)0x7fff001feec1 = t927;
    *(uint64_t*)0x7fff001feec0 = v9191;

    // 0x18133bc57: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t928;
    *(uint8_t*)0x7fff001fee06 = t929;
    *(uint8_t*)0x7fff001fee05 = t930;
    *(uint8_t*)0x7fff001fee04 = t931;
    *(uint8_t*)0x7fff001fee03 = t932;
    *(uint8_t*)0x7fff001fee02 = t933;
    *(uint8_t*)0x7fff001fee01 = t934;
    *(uint64_t*)0x7fff001fee00 = v9283;

    // 0x18133bc6f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t935;
    *(uint8_t*)0x7fff001fed96 = t936;
    *(uint8_t*)0x7fff001fed95 = t937;
    *(uint8_t*)0x7fff001fed94 = t938;
    *(uint8_t*)0x7fff001fed93 = t939;
    *(uint8_t*)0x7fff001fed92 = t940;
    *(uint8_t*)0x7fff001fed91 = t941;
    *(uint64_t*)0x7fff001fed90 = v9316;

    // 0x18133bcaf: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t942;
    *(uint8_t*)0x7fff001feee6 = t943;
    *(uint8_t*)0x7fff001feee5 = t944;
    *(uint8_t*)0x7fff001feee4 = t945;
    *(uint8_t*)0x7fff001feee3 = t946;
    *(uint8_t*)0x7fff001feee2 = t947;
    *(uint8_t*)0x7fff001feee1 = t948;
    *(uint64_t*)0x7fff001feee0 = v9392;

    // 0x18133bcd4: mov qword ptr [r15 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9441;

    // 0x18133bcf3: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9476;

    // 0x18133bd18: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t949;
    *(uint8_t*)0x7fff001fefb6 = t950;
    *(uint8_t*)0x7fff001fefb5 = t951;
    *(uint8_t*)0x7fff001fefb4 = t952;
    *(uint8_t*)0x7fff001fefb3 = t953;
    *(uint8_t*)0x7fff001fefb2 = t954;
    *(uint8_t*)0x7fff001fefb1 = t955;
    *(uint64_t*)0x7fff001fefb0 = v9543;

    // 0x18133bd25: movzx eax, al
    *(bytes<0>*)<sym> = t956;
    *(bytes<0>*)<sym> = t957;

    // 0x18133bd75: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t958;
    *(uint8_t*)0x7fff001fefbe = t959;
    *(uint8_t*)0x7fff001fefbd = t960;
    *(uint8_t*)0x7fff001fefbc = t961;
    *(uint8_t*)0x7fff001fefbb = t962;
    *(uint8_t*)0x7fff001fefba = t963;
    *(uint8_t*)0x7fff001fefb9 = t964;
    *(uint64_t*)0x7fff001fefb8 = v9632;

    // 0x18133bdcd: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t965;
    *(uint8_t*)0x7fff001fefde = t966;
    *(uint8_t*)0x7fff001fefdd = t967;
    *(uint8_t*)0x7fff001fefdc = t968;
    *(uint8_t*)0x7fff001fefdb = t969;
    *(uint8_t*)0x7fff001fefda = t970;
    *(uint8_t*)0x7fff001fefd9 = t971;
    *(uint64_t*)0x7fff001fefd8 = v9749;

    // 0x18133bde5: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t972;
    *(uint8_t*)0x7fff001fefe6 = t973;
    *(uint8_t*)0x7fff001fefe5 = t974;
    *(uint8_t*)0x7fff001fefe4 = t975;
    *(uint8_t*)0x7fff001fefe3 = t976;
    *(uint8_t*)0x7fff001fefe2 = t977;
    *(uint8_t*)0x7fff001fefe1 = t978;
    *(uint64_t*)0x7fff001fefe0 = v9770;

    // 0x1803ace24: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1803ace29;

    // 0x1803ace31: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1803ace36;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9943;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t979;
    *(uint8_t*)0x7fff001fefee = t980;
    *(uint8_t*)0x7fff001fefed = t981;
    *(uint8_t*)0x7fff001fefec = t982;
    *(uint8_t*)0x7fff001fefeb = t983;
    *(uint8_t*)0x7fff001fefea = t984;
    *(uint8_t*)0x7fff001fefe9 = t985;
    *(uint64_t*)0x7fff001fefe8 = v9901;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t986;
    *(uint8_t*)0x7fff001fefe6 = t987;
    *(uint8_t*)0x7fff001fefe5 = t988;
    *(uint8_t*)0x7fff001fefe4 = t989;
    *(uint8_t*)0x7fff001fefe3 = t990;
    *(uint8_t*)0x7fff001fefe2 = t991;
    *(uint8_t*)0x7fff001fefe1 = t992;
    *(uint64_t*)0x7fff001fefe0 = v9935;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t993;
```

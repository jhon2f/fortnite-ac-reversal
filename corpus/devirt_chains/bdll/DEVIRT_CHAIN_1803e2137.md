# Devirtualized pseudocode — chain bdll_1803e2137

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2137` |
| seed | `0x8ff96d42afae012a` |
| insns_emulated | `4000` |
| expected_insns | `1219` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x153e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1153 |
| raw mem_writes | 6681 |
| stmts after lifting | 7834 |
| constant-only writes before fold | 6448 |
| constant-only writes after fold  | 6448 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 6016 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1540
```

## CSE common sub-expressions

```
    t1 = (v3046 - v3044)
    t2 = (v3090 + v2977)
    t3 = (v3094 + v3129)
    t4 = (v3246 ^ v3244)
    t5 = (v3250 * v3244)
    t6 = (v3261 >> 0x3c)
    t7 = (v3270 >> 0x20)
    t8 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
    t9 = (v3288 ^ v3286)
   t10 = (v3290 * v3286)
   t11 = (v3301 >> 0x3c)
   t12 = (v3310 >> 0x20)
   t13 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t14 = (v3279 ^ v3257)
   t15 = (v3326 * v3244)
   t16 = (v3319 ^ v3297)
   t17 = (v3337 * v3286)
   t18 = (v3333 ^ v3344)
   t19 = (v3355 + v3348)
   t20 = (v3367 ^ v3365)
   t21 = (v3369 * v3365)
   t22 = (v3380 >> 0x3c)
   t23 = (v3389 >> 0x20)
   t24 = (v3391 >> (zext<64>(extract<7:0>(v3382)) & 0x3f))
   t25 = (v3398 ^ v3376)
   t26 = (v3405 * v3365)
   t27 = (v3412 ^ v3344)
   t28 = (v3423 ^ v3416)
   t29 = (v3434 ^ v3432)
   t30 = (v3447 * v3432)
   t31 = (v3458 >> 0x3c)
   t32 = (v3467 >> 0x20)
   t33 = (v3469 >> (zext<64>(extract<7:0>(v3460)) & 0x3f))
   t34 = (v3476 ^ v3454)
   t35 = (v3483 * v3432)
   t36 = (v3490 ^ v3344)
   t37 = (v3501 ^ v3494)
   t38 = (v3503 | v3425)
   t39 = concat(0x0, ((v3522 == 1) ? 0x1 : 0x0))
   t40 = (v3528 ^ v3526)
   t41 = (v3530 * v3526)
   t42 = (v3541 >> 0x3c)
   t43 = (v3550 >> 0x20)
   t44 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t45 = (v3559 ^ v3537)
   t46 = (v3566 * v3526)
   t47 = (v3573 ^ v3344)
   t48 = concat(0x0, ((v3592 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3598)
   t50 = (v3630 * v3042)
   t51 = (v3638 + v3642)
   t52 = (v3665 ^ v3663)
   t53 = (v3667 * v3663)
   t54 = (v3678 >> 0x3c)
   t55 = (v3687 >> 0x20)
   t56 = (v3689 >> (zext<64>(extract<7:0>(v3680)) & 0x3f))
   t57 = (v3705 ^ v3703)
   t58 = (v3707 * v3703)
   t59 = (v3718 >> 0x3c)
   t60 = (v3727 >> 0x20)
   t61 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t62 = (v3696 ^ v3674)
   t63 = (v3743 * v3663)
   t64 = (v3736 ^ v3714)
   t65 = (v3754 * v3703)
   t66 = (v3761 ^ v3750)
   t67 = (v3772 ^ v3765)
   t68 = (v3783 ^ v3781)
   t69 = (v3785 * v3781)
   t70 = (v3796 >> 0x3c)
   t71 = (v3805 >> 0x20)
   t72 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t73 = (v3814 ^ v3792)
   t74 = (v3821 * v3781)
   t75 = (v3828 ^ v3750)
   t76 = (v3839 ^ v3832)
   t77 = (v3357 * v3606)
   t78 = (v3872 - v3848)
   t79 = (v3841 | v3774)
   t80 = concat(extract<63:8>(v3774), ((v3891 == 1) ? 0x1 : 0x0))
   t81 = (v3897 ^ v3895)
   t82 = (v3899 * v3895)
   t83 = (v3910 >> 0x3c)
   t84 = (v3919 >> 0x20)
   t85 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t86 = (v3928 ^ v3906)
   t87 = (v3935 * v3895)
   t88 = concat(0x0, (0x1 & ((v3891 == 1) ? 0x1 : 0x0)))
   t89 = (v3942 ^ v3750)
   t90 = concat(0x0, ((v3975 == 1) ? 0x1 : 0x0))
   t91 = (v3655 ^ v3981)
   t92 = (v3983 * v3981)
   t93 = (v3994 >> 0x3c)
   t94 = (v4003 >> 0x20)
   t95 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t96 = zext<?>(v4020)
   t97 = zext<?>(v4023)
   t98 = (v4012 ^ v3990)
   t99 = (v4042 * v3981)
  t100 = (v4049 ^ v3750)
  t101 = (v3882 + v3848)
  t102 = (v4079 - v4071)
  t103 = (v4089 + v4081)
  t104 = (v4091 * v4024)
  t105 = (v4099 + v4071)
  t106 = (v4131 - v4103)
  t107 = (v4180 - v4178)
  t108 = (v4246 - v4194)
  t109 = (v4577 - v4103)
  t110 = (v4616 + v4608)
  t111 = (v4103 + v4628)
  t112 = (v4673 + v4665)
  t113 = (v4719 & v4721)
  t114 = (v4723 + v4723)
  t115 = (v4721 + v4738)
  t116 = (v4740 - v4730)
  t117 = (v4742 & v4752)
  t118 = (v4761 >> 0x26)
  t119 = (v4770 >> 0x25)
  t120 = zext<?>(v4779)
  t121 = zext<?>(v4795)
  t122 = (v4744 & v4752)
  t123 = zext<?>(v4819)
  t124 = zext<?>(v4864)
  t125 = (v4865 << 0x26)
  t126 = (v4873 | v4804)
  t127 = (v4839 - v4880)
  t128 = (v4937 | v4955)
  t129 = (v4957 * v4887)
  t130 = (v4964 + v4880)
  t131 = (v4986 | v4955)
  t132 = (v4976 * v5004)
  t133 = (v5034 - v5026)
  t134 = zext<?>(v5061)
  t135 = zext<?>(v5064)
  t136 = zext<?>(v5072)
  t137 = zext<?>(v5081)
  t138 = zext<?>(v5086)
  t139 = zext<?>(v5094)
  t140 = zext<?>(v5103)
  t141 = zext<?>(v5106)
  t142 = zext<?>(v5115)
  t143 = (v5123 >> 0x16)
  t144 = (v5132 >> 0x15)
  t145 = zext<?>(v5141)
  t146 = concat(0x0, ((v5158 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v5175) & ~(v5179)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5183)
  t149 = zext<?>(v5194)
  t150 = zext<?>(v5201)
  t151 = zext<?>(v5209)
  t152 = zext<?>(v5218)
  t153 = zext<?>(v5227)
  t154 = (v5219 << 0x16)
  t155 = (v5116 | v5235)
  t156 = (v5249 >> 0x2c)
  t157 = (v4721 >> 0x2b)
  t158 = zext<?>(v5265)
  t159 = concat(0x0, ((v5285 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v5289)
  t161 = concat(0x0, ((v5306 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5314)
  t163 = concat(0x0, (((~(v5331) & ~(v5335)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5377)
  t165 = zext<?>(v5385)
  t166 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5410)
  t168 = zext<?>(v5418)
  t169 = zext<?>(v5426)
  t170 = zext<?>(v5435)
  t171 = zext<?>(v5444)
  t172 = (v5453 & v5242)
  t173 = zext<?>(v5462)
  t174 = (v5463 << 0x2c)
  t175 = (v5455 - v5026)
  t176 = (v5488 + v5471)
  t177 = (v5537 * v5004)
  t178 = (v5557 - v5549)
  t179 = (v5573 - v5549)
  t180 = (v5622 * v5624)
  t181 = (v5638 + v5630)
  t182 = (v5654 - v5650)
  t183 = (v5662 * v4937)
  t184 = (v5670 + v5650)
  t185 = (v5763 + v4053)
  t186 = (v5765 * v4024)
  t187 = (v5777 - v5773)
  t188 = (v5773 + v4628)
  t189 = (v5799 + v5791)
  t190 = (v5828 * v5830)
  t191 = (v5836 * v5830)
  t192 = (v5842 + v5838)
  t193 = (v5838 - v5852)
  t194 = (v5864 + v5856)
  t195 = (v5866 * v4986)
  t196 = (v5856 - v5874)
  t197 = (v5886 + v5878)
  t198 = (v5908 + v5900)
  t199 = (v5930 + v5922)
  t200 = (v5832 + v2807)
  t201 = (v5944 + v5852)
  t202 = (v5952 + v5874)
  t203 = (v5992 + v5984)
  t204 = (v5994 + v4700)
  t205 = (v6103 ^ v6101)
  t206 = concat(extract<63:8>(v5583), ((v6116 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v6139) & ~(v6143)) == 1) ? 0x1 : 0x0))
  t208 = (v6105 + v2398)
  t209 = (v6157 - v6147)
  t210 = (v6169 + v6161)
  t211 = (v6171 * v6145)
  t212 = (v6179 + v6147)
  t213 = (v6191 ^ v6101)
  t214 = (v6200 + v6193)
  t215 = (v6255 * v6225)
  t216 = (v6287 * v6285)
  t217 = (v6289 + v6159)
  t218 = concat(0x5f2ba76790a347, (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v6317)
  t220 = concat(extract<63:8>(v6318), (((v6116 == 1) ? 0x1 : 0x0) | (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0)))
  t221 = zext<?>(v6328)
  t222 = (v6293 * v6329)
  t223 = (v6358 ^ v6356)
  t224 = (v6360 * v6356)
  t225 = (v6371 >> 0x3c)
  t226 = (v6380 >> 0x20)
  t227 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
  t228 = (v6348 * v6329)
  t229 = (v6389 ^ v6367)
  t230 = (v6411 * v6356)
  t231 = (v6424 ^ v6422)
  t232 = (v6426 * v6422)
  t233 = (v6437 >> 0x3c)
  t234 = (v6446 >> 0x20)
  t235 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
  t236 = (v6455 ^ v6433)
  t237 = (v6462 * v6422)
  t238 = (v6418 ^ v6469)
  t239 = (v6480 + v6473)
  t240 = (v6492 ^ v6490)
  t241 = (v6494 * v6490)
  t242 = (v6505 >> 0x3c)
  t243 = (v6514 >> 0x20)
  t244 = (v6516 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
  t245 = (v6523 ^ v6501)
  t246 = (v6530 * v6490)
  t247 = (v6537 ^ v6469)
  t248 = (v6550 ^ v6548)
  t249 = (v6552 * v6548)
  t250 = (v6563 >> 0x3c)
  t251 = (v6572 >> 0x20)
  t252 = (v6574 >> (zext<64>(extract<7:0>(v6565)) & 0x3f))
  t253 = (v6588 ^ v6541)
  t254 = (v6581 ^ v6559)
  t255 = (v6597 * v6548)
  t256 = (v6604 ^ v6469)
  t257 = (v6615 ^ v6608)
  t258 = (v6617 | v6590)
  t259 = concat(0x0, ((v6636 == 1) ? 0x1 : 0x0))
  t260 = (v6060 ^ v6640)
  t261 = (v6642 * v6640)
  t262 = (v6653 >> 0x3c)
  t263 = (v6662 >> 0x20)
  t264 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t265 = (v6671 ^ v6649)
  t266 = (v6678 * v6640)
  t267 = (v6685 ^ v6469)
  t268 = concat(0x0, ((v6711 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v6715)
  t270 = (v6716 * v6482)
  t271 = (v6729 ^ v6727)
  t272 = (v6731 * v6727)
  t273 = (v6742 >> 0x3c)
  t274 = (v6751 >> 0x20)
  t275 = (v6753 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t276 = (v6760 ^ v6738)
  t277 = (v6776 ^ v6774)
  t278 = (v6778 * v6774)
  t279 = (v6789 >> 0x3c)
  t280 = (v6798 >> 0x20)
  t281 = (v6800 >> (zext<64>(extract<7:0>(v6791)) & 0x3f))
  t282 = (v6767 * v6727)
  t283 = (v6807 ^ v6785)
  t284 = (v6818 * v6774)
  t285 = (v6825 ^ v6814)
  t286 = (v6838 ^ v6836)
  t287 = (v6840 * v6836)
  t288 = (v6851 >> 0x3c)
  t289 = (v6860 >> 0x20)
  t290 = (v6862 >> (zext<64>(extract<7:0>(v6853)) & 0x3f))
  t291 = (v6876 ^ v6829)
  t292 = (v6869 ^ v6847)
  t293 = (v6885 * v6836)
  t294 = (v6892 ^ v6814)
  t295 = (v6903 ^ v6896)
  t296 = zext<?>(v6912)
  t297 = zext<?>(v6915)
  t298 = (v6934 - v6723)
  t299 = (v6936 + 0x31994)
  t300 = (v6944 * v6916)
  t301 = (v6905 | v6878)
  t302 = concat(extract<63:8>(v6916), ((v6961 == 1) ? 0x1 : 0x0))
  t303 = (v6978 ^ v6976)
  t304 = (v6980 * v6976)
  t305 = (v6991 >> 0x3c)
  t306 = (v7000 >> 0x20)
  t307 = (v7002 >> (zext<64>(extract<7:0>(v6993)) & 0x3f))
  t308 = (v7009 ^ v6987)
  t309 = (v7016 * v6976)
  t310 = concat(0x0, ((((~(v6139) & ~(v6143)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0)))
  t311 = (v7023 ^ v6814)
  t312 = (v7041 ^ v7034)
  t313 = concat(0x0, ((v7055 == 1) ? 0x1 : 0x0))
  t314 = (v6210 ^ v7072)
  t315 = (v7074 * v7072)
  t316 = (v7085 >> 0x3c)
  t317 = (v7105 >> 0x20)
  t318 = (v7107 >> (zext<64>(extract<7:0>(v7087)) & 0x3f))
  t319 = zext<?>(v7122)
  t320 = zext<?>(v7125)
  t321 = (v7114 ^ v7081)
  t322 = (v7144 * v7072)
  t323 = (v7151 ^ v6814)
  t324 = (v6952 + v6723)
  t325 = (v7181 - v7173)
  t326 = (v7191 + v7183)
  t327 = (v7193 * v7126)
  t328 = (v7201 + v7173)
  t329 = (v7215 ^ v7213)
  t330 = (v7217 * v7213)
  t331 = (v7228 >> 0x3c)
  t332 = (v7237 >> 0x20)
  t333 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t334 = (v7255 ^ v7253)
  t335 = (v7257 * v7253)
  t336 = (v7268 >> 0x3c)
  t337 = (v7277 >> 0x20)
  t338 = (v7279 >> (zext<64>(extract<7:0>(v7270)) & 0x3f))
  t339 = (v7246 ^ v7224)
  t340 = (v7293 * v7213)
  t341 = (v7286 ^ v7264)
  t342 = (v7304 * v7253)
  t343 = (v7311 ^ v7300)
  t344 = (v7322 ^ v7315)
  t345 = (v7333 ^ v7331)
  t346 = (v7335 * v7331)
  t347 = (v7346 >> 0x3c)
  t348 = (v7355 >> 0x20)
  t349 = (v7357 >> (zext<64>(extract<7:0>(v7348)) & 0x3f))
  t350 = (v7364 ^ v7342)
  t351 = (v7371 * v7331)
  t352 = (v7378 ^ v7300)
  t353 = (v7389 ^ v7382)
  t354 = concat(extract<63:8>(v7126), (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v7400)
  t356 = concat(extract<63:8>(v7401), ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7403)))
  t357 = (v7412 - v7205)
  t358 = zext<?>(v7423)
  t359 = (v7414 * v7424)
  t360 = (v7391 | v7324)
  t361 = concat(extract<63:8>(v7401), ((v7459 == 1) ? 0x1 : 0x0))
  t362 = (v7465 ^ v7463)
  t363 = (v7467 * v7463)
  t364 = (v7478 >> 0x3c)
  t365 = (v7487 >> 0x20)
  t366 = (v7489 >> (zext<64>(extract<7:0>(v7480)) & 0x3f))
  t367 = (v7496 ^ v7474)
  t368 = (v7503 * v7463)
  t369 = concat(extract<63:8>(v7401), (((v7459 == 1) ? 0x1 : 0x0) & (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0)))
  t370 = (v7510 ^ v7300)
  t371 = concat(0x0, ((v7536 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v7543)
  t373 = zext<?>(v7546)
  t374 = (v6227 ^ v7567)
  t375 = (v7569 * v7567)
  t376 = (v7580 >> 0x3c)
  t377 = (v7589 >> 0x20)
  t378 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t379 = (v7598 ^ v7576)
  t380 = (v7605 * v7567)
  t381 = (v7612 ^ v7300)
  t382 = (v7623 - v7205)
  t383 = (v7625 - v7441)
  t384 = (v7641 + v7633)
  t385 = (v7643 * v7554)
  t386 = concat(extract<63:8>(v5251), (((~(v7659) & ~(v7663)) == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v7865)
  t388 = concat(extract<63:8>(v7866), (extract<7:0>(v7403) & (((~(v7659) & ~(v7663)) == 1) ? 0x1 : 0x0)))
  t389 = (v7875 + v7651)
  t390 = (v7877 + v7205)
  t391 = (v7887 - v7879)
  t392 = zext<?>(v7898)
  t393 = (v7889 * v7899)
  t394 = (v8080 - v7205)
  t395 = (v8082 - v7437)
  t396 = (v8090 - v7651)
  t397 = (v8098 - v7912)
  t398 = (v8114 + v8106)
  t399 = (v7879 + v6047)
  t400 = (v8124 + v7912)
  t401 = (v8140 + v8132)
  t402 = (v8173 * v8175)
  t403 = (v8175 - v8181)
  t404 = (v8183 * v8191)
  t405 = (v8177 - v8181)
  t406 = (v8197 - v8193)
  t407 = (v8205 * v8213)
  t408 = (v8215 + v8193)
  t409 = (v8181 + v8219)
  t410 = (v8235 | v7424)
  t411 = (v8264 | v8246)
  t412 = -(v8219)
  t413 = (v8273 * v8266)
  t414 = (v8281 + v8227)
  t415 = -(v8303)
  t416 = (v8305 * v8191)
  t417 = (v8317 - v8313)
  t418 = (v8325 * v8213)
  t419 = (v8333 + v8313)
  t420 = (v8303 + v8339)
  t421 = -(v8339)
  t422 = (v8355 * v8266)
  t423 = (v8363 + v8347)
  t424 = zext<?>(v8377)
  t425 = concat(extract<63:8>(v8378), ~(extract<7:0>(v8375)))
  t426 = concat(extract<63:8>(v8347), ((v6116 == 1) ? 0x1 : 0x0))
  t427 = concat(extract<63:8>(v8378), (~(extract<7:0>(v8375)) | ((v6116 == 1) ? 0x1 : 0x0)))
  t428 = (v8391 | v6956)
  t429 = concat(extract<63:8>(v8285), ((v8398 == 0) ? 0x1 : 0x0))
  t430 = (v8443 * v6225)
  t431 = concat(extract<63:8>(v8285), (((v8398 == 0) ? 0x1 : 0x0) | ((v6116 == 1) ? 0x1 : 0x0)))
  t432 = concat(extract<63:8>(v8285), ((((v8398 == 0) ? 0x1 : 0x0) | ((v6116 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8375)) | ((v6116 == 1) ? 0x1 : 0x0))))
  t433 = zext<?>(v8469)
  t434 = (v8470 | v8266)
  t435 = (v8450 * v8472)
  t436 = (v8479 + v6268)
  t437 = (v8591 ^ v8375)
  t438 = (v8600 + v8593)
  t439 = (v8602 * v8237)
  t440 = (v8614 - v8610)
  t441 = (v8624 + v8610)
  t442 = (v8616 * v8634)
  t443 = (v8626 + v8636)
  t444 = (v8661 - v8663)
  t445 = (v8673 + v8665)
  t446 = (v8675 * v7424)
  t447 = (v8683 + v8663)
  t448 = (v8695 + v7616)
  t449 = (v8705 * v8518)
  t450 = (v8709 + v8659)
  t451 = (v8659 - v8687)
  t452 = (v8697 + v8721)
  t453 = (v8729 * v7547)
  t454 = (v8741 - v8687)
  t455 = (v8743 - v8737)
  t456 = (v8751 * v7899)
  t457 = (v8073 - v8687)
  t458 = (v8763 - v8737)
  t459 = (v8771 - v8759)
  t460 = (v8787 + v8779)
  t461 = (v8687 + v6047)
  t462 = (v8801 + v8737)
  t463 = (v8809 + v8759)
  t464 = (v8825 + v8817)
  t465 = (v8707 * v8854)
  t466 = (v8860 + v8856)
  t467 = (v8862 * v8337)
  t468 = (v8856 - v8870)
  t469 = (v8882 + v8874)
  t470 = (v8884 * v8237)
  t471 = (v8874 - v8892)
  t472 = (v8904 + v8896)
  t473 = (v8906 * v8634)
  t474 = (v8713 + v8870)
  t475 = (v8918 + v8892)
  t476 = (v8926 + v8914)
  t477 = (v8942 + v8934)
  t478 = (v8944 + v8165)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2050)
  t487 = extract<55:48>(v2050)
  t488 = extract<47:40>(v2050)
  t489 = extract<39:32>(v2050)
  t490 = extract<31:24>(v2050)
  t491 = extract<23:16>(v2050)
  t492 = extract<15:8>(v2050)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2054)
  t522 = extract<55:48>(v2054)
  t523 = extract<47:40>(v2054)
  t524 = extract<39:32>(v2054)
  t525 = extract<31:24>(v2054)
  t526 = extract<23:16>(v2054)
  t527 = extract<15:8>(v2054)
  t528 = extract<63:56>(v2051)
  t529 = extract<55:48>(v2051)
  t530 = extract<47:40>(v2051)
  t531 = extract<39:32>(v2051)
  t532 = extract<31:24>(v2051)
  t533 = extract<23:16>(v2051)
  t534 = extract<15:8>(v2051)
  t535 = extract<63:56>(v2247)
  t536 = extract<55:48>(v2247)
  t537 = extract<47:40>(v2247)
  t538 = extract<39:32>(v2247)
  t539 = extract<31:24>(v2247)
  t540 = extract<23:16>(v2247)
  t541 = extract<15:8>(v2247)
  t542 = extract<63:56>(v2058)
  t543 = extract<55:48>(v2058)
  t544 = extract<47:40>(v2058)
  t545 = extract<39:32>(v2058)
  t546 = extract<31:24>(v2058)
  t547 = extract<23:16>(v2058)
  t548 = extract<15:8>(v2058)
  t549 = extract<63:56>(v2053)
  t550 = extract<55:48>(v2053)
  t551 = extract<47:40>(v2053)
  t552 = extract<39:32>(v2053)
  t553 = extract<31:24>(v2053)
  t554 = extract<23:16>(v2053)
  t555 = extract<15:8>(v2053)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v3042)
  t564 = extract<55:48>(v3042)
  t565 = extract<47:40>(v3042)
  t566 = extract<39:32>(v3042)
  t567 = extract<31:24>(v3042)
  t568 = extract<23:16>(v3042)
  t569 = extract<15:8>(v3042)
  t570 = extract<63:56>(v3248)
  t571 = extract<55:48>(v3248)
  t572 = extract<47:40>(v3248)
  t573 = extract<39:32>(v3248)
  t574 = extract<31:24>(v3248)
  t575 = extract<23:16>(v3248)
  t576 = extract<15:8>(v3248)
  t577 = (v3577 - v3584)
  t578 = (extract<31:0>(v3596) & extract<31:0>(v3524))
  t579 = extract<63:56>(v3599)
  t580 = extract<55:48>(v3599)
  t581 = extract<47:40>(v3599)
  t582 = extract<39:32>(v3599)
  t583 = extract<31:24>(v3598)
  t584 = extract<23:16>(v3598)
  t585 = extract<15:8>(v3598)
  t586 = extract<63:56>(v3642)
  t587 = extract<55:48>(v3642)
  t588 = extract<47:40>(v3642)
  t589 = extract<39:32>(v3642)
  t590 = extract<31:24>(v3642)
  t591 = extract<23:16>(v3642)
  t592 = extract<15:8>(v3642)
  t593 = (v3953 - v3960)
  t594 = (0x1 & ((v3891 == 1) ? 0x1 : 0x0))
  t595 = zext<?>(v4019)
  t596 = (extract<31:0>(v3979) & v4020)
  t597 = extract<63:56>(v4024)
  t598 = extract<55:48>(v4024)
  t599 = extract<47:40>(v4024)
  t600 = extract<39:32>(v4024)
  t601 = extract<31:24>(v4023)
  t602 = extract<23:16>(v4023)
  t603 = extract<15:8>(v4023)
  t604 = extract<63:56>(v4053)
  t605 = extract<55:48>(v4053)
  t606 = extract<47:40>(v4053)
  t607 = extract<39:32>(v4053)
  t608 = extract<31:24>(v4053)
  t609 = extract<23:16>(v4053)
  t610 = extract<15:8>(v4053)
  t611 = extract<63:56>(v4700)
  t612 = extract<55:48>(v4700)
  t613 = extract<47:40>(v4700)
  t614 = extract<39:32>(v4700)
  t615 = extract<31:24>(v4700)
  t616 = extract<23:16>(v4700)
  t617 = extract<15:8>(v4700)
  t618 = (extract<31:0>(v4772) & 0x39f0249)
  t619 = (v4754 - v4738)
  t620 = (extract<31:0>(v4763) + zext<?>(v4789))
  t621 = (v4754 - v4804)
  t622 = (v4795 - (v4779 + zext<?>(v4813)))
  t623 = extract<63:56>(v4845)
  t624 = extract<55:48>(v4845)
  t625 = extract<47:40>(v4845)
  t626 = extract<39:32>(v4845)
  t627 = extract<31:24>(v4845)
  t628 = extract<23:16>(v4845)
  t629 = extract<15:8>(v4845)
  t630 = (v4819 + 0x3cf8124)
  t631 = extract<63:56>(v4937)
  t632 = extract<55:48>(v4937)
  t633 = extract<47:40>(v4937)
  t634 = extract<39:32>(v4937)
  t635 = extract<63:56>(v4986)
  t636 = extract<55:48>(v4986)
  t637 = extract<47:40>(v4986)
  t638 = extract<39:32>(v4986)
  t639 = extract<63:56>(v5004)
  t640 = extract<55:48>(v5004)
  t641 = extract<47:40>(v5004)
  t642 = extract<39:32>(v5004)
  t643 = extract<31:24>(v5004)
  t644 = extract<23:16>(v5004)
  t645 = extract<15:8>(v5004)
  t646 = extract<31:0>(v4721)
  t647 = (v5061 & 0x18626a)
  t648 = (v5064 + v5064)
  t649 = extract<31:0>((v4721 + v5059))
  t650 = (v5081 & 0x3fffff)
  t651 = -(v5072)
  t652 = extract<31:0>((v4721 + v5095))
  t653 = (v5103 + 0x18626a)
  t654 = (v5106 & 0x3fffff)
  t655 = (extract<31:0>(v5134) & 0x2fb314)
  t656 = (v5086 - 0x18626a)
  t657 = (v5115 - v5086)
  t658 = (extract<31:0>(v5125) + extract<31:0>(v5164))
  t659 = extract<31:0>((v5184 + v5192))
  t660 = (v5194 & 0x3fffff)
  t661 = (v5194 - v5141)
  t662 = (v5209 - extract<31:0>(v5181))
  t663 = (0x3fffff & v5218)
  t664 = (extract<31:0>(v5258) & 0xeee79)
  t665 = (v5183 & 0x3fffff)
  t666 = (extract<31:0>(v5287) & extract<31:0>(v5164))
  t667 = (v5201 - 0x37d98a)
  t668 = (extract<31:0>(v5312) | v5289)
  t669 = (v5227 - v5201)
  t670 = extract<63:56>(v5349)
  t671 = extract<55:48>(v5349)
  t672 = extract<47:40>(v5349)
  t673 = extract<39:32>(v5349)
  t674 = extract<31:24>(v5349)
  t675 = extract<23:16>(v5349)
  t676 = extract<15:8>(v5349)
  t677 = extract<63:56>(v4968)
  t678 = extract<55:48>(v4968)
  t679 = extract<47:40>(v4968)
  t680 = extract<39:32>(v4968)
  t681 = extract<31:24>(v4968)
  t682 = extract<23:16>(v4968)
  t683 = extract<15:8>(v4968)
  t684 = (v5141 | extract<31:0>(v5181))
  t685 = -(v5377)
  t686 = (v5385 & 0x3fffff)
  t687 = (extract<31:0>(v5408) & extract<31:0>(v5181))
  t688 = (v5410 | extract<31:0>(v5375))
  t689 = (v5418 + v5265)
  t690 = (v5314 + extract<31:0>(v5251))
  t691 = (v5435 - v5426)
  t692 = (v5444 + 0x7773c)
  t693 = extract<63:56>(v5518)
  t694 = extract<55:48>(v5518)
  t695 = extract<47:40>(v5518)
  t696 = extract<39:32>(v5518)
  t697 = extract<31:24>(v5518)
  t698 = extract<23:16>(v5518)
  t699 = extract<15:8>(v5518)
  t700 = extract<63:56>(v5603)
  t701 = extract<55:48>(v5603)
  t702 = extract<47:40>(v5603)
  t703 = extract<39:32>(v5603)
  t704 = extract<31:24>(v5603)
  t705 = extract<23:16>(v5603)
  t706 = extract<15:8>(v5603)
  t707 = extract<63:56>(v5682)
  t708 = extract<55:48>(v5682)
  t709 = extract<47:40>(v5682)
  t710 = extract<39:32>(v5682)
  t711 = extract<31:24>(v5682)
  t712 = extract<23:16>(v5682)
  t713 = extract<15:8>(v5682)
  t714 = extract<63:56>(v5809)
  t715 = extract<55:48>(v5809)
  t716 = extract<47:40>(v5809)
  t717 = extract<39:32>(v5809)
  t718 = extract<31:24>(v5809)
  t719 = extract<23:16>(v5809)
  t720 = extract<15:8>(v5809)
  t721 = extract<63:56>(v6020)
  t722 = extract<55:48>(v6020)
  t723 = extract<47:40>(v6020)
  t724 = extract<39:32>(v6020)
  t725 = extract<31:24>(v6020)
  t726 = extract<23:16>(v6020)
  t727 = extract<15:8>(v6020)
  t728 = extract<63:56>(v6047)
  t729 = extract<55:48>(v6047)
  t730 = extract<47:40>(v6047)
  t731 = extract<39:32>(v6047)
  t732 = extract<31:24>(v6047)
  t733 = extract<23:16>(v6047)
  t734 = extract<15:8>(v6047)
  t735 = extract<63:56>(v6075)
  t736 = extract<55:48>(v6075)
  t737 = extract<47:40>(v6075)
  t738 = extract<39:32>(v6075)
  t739 = extract<31:24>(v6075)
  t740 = extract<23:16>(v6075)
  t741 = extract<15:8>(v6075)
  t742 = extract<63:56>(v6088)
  t743 = extract<55:48>(v6088)
  t744 = extract<47:40>(v6088)
  t745 = extract<39:32>(v6088)
  t746 = extract<31:24>(v6088)
  t747 = extract<23:16>(v6088)
  t748 = extract<15:8>(v6088)
  t749 = (v6101 - v6112)
  t750 = ((v6116 == 1) ? 0x1 : 0x0)
  t751 = (v6101 - v6128)
  t752 = extract<63:56>(v6212)
  t753 = extract<55:48>(v6212)
  t754 = extract<47:40>(v6212)
  t755 = extract<39:32>(v6212)
  t756 = extract<31:24>(v6212)
  t757 = extract<23:16>(v6212)
  t758 = extract<15:8>(v6212)
  t759 = extract<63:56>(v6202)
  t760 = extract<55:48>(v6202)
  t761 = extract<47:40>(v6202)
  t762 = extract<39:32>(v6202)
  t763 = extract<31:24>(v6202)
  t764 = extract<23:16>(v6202)
  t765 = extract<15:8>(v6202)
  t766 = extract<63:56>(v6225)
  t767 = extract<55:48>(v6225)
  t768 = extract<47:40>(v6225)
  t769 = extract<39:32>(v6225)
  t770 = extract<31:24>(v6225)
  t771 = extract<23:16>(v6225)
  t772 = extract<15:8>(v6225)
  t773 = extract<63:56>(v6268)
  t774 = extract<55:48>(v6268)
  t775 = extract<47:40>(v6268)
  t776 = extract<39:32>(v6268)
  t777 = extract<31:24>(v6268)
  t778 = extract<23:16>(v6268)
  t779 = extract<15:8>(v6268)
  t780 = (v6101 - v6301)
  t781 = extract<31:0>(v6122)
  t782 = (((v6116 == 1) ? 0x1 : 0x0) | (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0))
  t783 = zext<?>(v6327)
  t784 = extract<63:56>(v6396)
  t785 = extract<55:48>(v6396)
  t786 = extract<47:40>(v6396)
  t787 = extract<39:32>(v6396)
  t788 = extract<31:24>(v6396)
  t789 = extract<23:16>(v6396)
  t790 = extract<15:8>(v6396)
  t791 = (v6689 - v6696)
  t792 = (extract<31:0>(v6713) & extract<31:0>(v6638))
  t793 = extract<31:0>(v6101)
  t794 = (v6912 & extract<31:0>(v6145))
  t795 = extract<63:56>(v6916)
  t796 = extract<55:48>(v6916)
  t797 = extract<47:40>(v6916)
  t798 = extract<39:32>(v6916)
  t799 = extract<31:24>(v6915)
  t800 = extract<23:16>(v6915)
  t801 = extract<15:8>(v6915)
  t802 = extract<63:56>(v6956)
  t803 = extract<55:48>(v6956)
  t804 = extract<47:40>(v6956)
  t805 = extract<39:32>(v6956)
  t806 = extract<31:24>(v6956)
  t807 = extract<23:16>(v6956)
  t808 = extract<15:8>(v6956)
  t809 = extract<63:56>(v7050)
  t810 = extract<55:48>(v7050)
  t811 = extract<47:40>(v7050)
  t812 = extract<39:32>(v7050)
  t813 = extract<31:24>(v7050)
  t814 = extract<23:16>(v7050)
  t815 = extract<15:8>(v7050)
  t816 = ((((~(v6139) & ~(v6143)) == 1) ? 0x1 : 0x0) & ((v6961 == 1) ? 0x1 : 0x0))
  t817 = zext<?>(v7121)
  t818 = (extract<31:0>(v7070) & v7122)
  t819 = extract<63:56>(v7126)
  t820 = extract<55:48>(v7126)
  t821 = extract<47:40>(v7126)
  t822 = extract<39:32>(v7126)
  t823 = extract<31:24>(v7125)
  t824 = extract<23:16>(v7125)
  t825 = extract<15:8>(v7125)
  t826 = extract<63:56>(v7155)
  t827 = extract<55:48>(v7155)
  t828 = extract<47:40>(v7155)
  t829 = extract<39:32>(v7155)
  t830 = extract<31:24>(v7155)
  t831 = extract<23:16>(v7155)
  t832 = extract<15:8>(v7155)
  t833 = extract<31:0>(v7398)
  t834 = ((((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7403))
  t835 = zext<?>(v7422)
  t836 = extract<63:56>(v7424)
  t837 = extract<55:48>(v7424)
  t838 = extract<47:40>(v7424)
  t839 = extract<39:32>(v7424)
  t840 = extract<31:24>(v7423)
  t841 = extract<23:16>(v7423)
  t842 = extract<15:8>(v7423)
  t843 = extract<63:56>(v7437)
  t844 = extract<55:48>(v7437)
  t845 = extract<47:40>(v7437)
  t846 = extract<39:32>(v7437)
  t847 = extract<31:24>(v7437)
  t848 = extract<23:16>(v7437)
  t849 = extract<15:8>(v7437)
  t850 = (v7521 - v7528)
  t851 = (((v7459 == 1) ? 0x1 : 0x0) & (((~(v6305) & ~(v6309)) == 1) ? 0x1 : 0x0))
  t852 = zext<?>(v7542)
  t853 = (extract<31:0>(v7540) & v7543)
  t854 = extract<63:56>(v7547)
  t855 = extract<55:48>(v7547)
  t856 = extract<47:40>(v7547)
  t857 = extract<39:32>(v7547)
  t858 = extract<31:24>(v7546)
  t859 = extract<23:16>(v7546)
  t860 = extract<15:8>(v7546)
  t861 = (v7403 - v7655)
  t862 = extract<63:56>(v7403)
  t863 = extract<55:48>(v7403)
  t864 = extract<47:40>(v7403)
  t865 = extract<39:32>(v7403)
  t866 = extract<31:24>(v7403)
  t867 = extract<23:16>(v7403)
  t868 = extract<15:8>(v7403)
  t869 = extract<31:0>(v7403)
  t870 = (extract<7:0>(v7403) & (((~(v7659) & ~(v7663)) == 1) ? 0x1 : 0x0))
  t871 = zext<?>(v7897)
  t872 = extract<63:56>(v7899)
  t873 = extract<55:48>(v7899)
  t874 = extract<47:40>(v7899)
  t875 = extract<39:32>(v7899)
  t876 = extract<31:24>(v7898)
  t877 = extract<23:16>(v7898)
  t878 = extract<15:8>(v7898)
  t879 = extract<63:56>(v8246)
  t880 = extract<55:48>(v8246)
  t881 = extract<47:40>(v8246)
  t882 = extract<39:32>(v8246)
  t883 = extract<31:0>(v8375)
  t884 = extract<63:56>(v8165)
  t885 = extract<55:48>(v8165)
  t886 = extract<47:40>(v8165)
  t887 = extract<39:32>(v8165)
  t888 = extract<31:24>(v8165)
  t889 = extract<23:16>(v8165)
  t890 = extract<15:8>(v8165)
  t891 = extract<63:56>(v8285)
  t892 = extract<55:48>(v8285)
  t893 = extract<47:40>(v8285)
  t894 = extract<39:32>(v8285)
  t895 = extract<31:24>(v8285)
  t896 = extract<23:16>(v8285)
  t897 = extract<15:8>(v8285)
  t898 = extract<63:56>(v8367)
  t899 = extract<55:48>(v8367)
  t900 = extract<47:40>(v8367)
  t901 = extract<39:32>(v8367)
  t902 = extract<31:24>(v8367)
  t903 = extract<23:16>(v8367)
  t904 = extract<15:8>(v8367)
  t905 = ((((v8398 == 0) ? 0x1 : 0x0) | ((v6116 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8375)) | ((v6116 == 1) ? 0x1 : 0x0)))
  t906 = zext<?>(v8468)
  t907 = extract<63:56>(v8483)
  t908 = extract<55:48>(v8483)
  t909 = extract<47:40>(v8483)
  t910 = extract<39:32>(v8483)
  t911 = extract<31:24>(v8483)
  t912 = extract<23:16>(v8483)
  t913 = extract<15:8>(v8483)
  t914 = extract<63:56>(v8640)
  t915 = extract<55:48>(v8640)
  t916 = extract<47:40>(v8640)
  t917 = extract<39:32>(v8640)
  t918 = extract<31:24>(v8640)
  t919 = extract<23:16>(v8640)
  t920 = extract<15:8>(v8640)
  t921 = extract<63:56>(v8835)
  t922 = extract<55:48>(v8835)
  t923 = extract<47:40>(v8835)
  t924 = extract<39:32>(v8835)
  t925 = extract<31:24>(v8835)
  t926 = extract<23:16>(v8835)
  t927 = extract<15:8>(v8835)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18009aa37: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180538f5f: mov rbp, rsp
    rbp = v2783;

    // 0x180538f69: mov r13, r12
    r13 = v2673;

    // 0x180538f6c: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180538f71: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x180538fa4: mov rcx, rax
    rcx = v2841;

    // 0x180538fb7: imul rdi, r10
    rdi = v2861;

    // 0x180538fd2: mov rcx, rax
    rcx = v2841;

    // 0x180538fe5: imul rdi, r10
    rdi = v2921;

    // 0x180539013: mov rcx, rax
    rcx = v2979;

    // 0x180539016: imul rcx, r10
    rcx = v2987;

    // 0x180539048: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x180539057: mov rbx, r15
    rbx = v3042;

    // 0x18053905e: sub rbx, r11
    rbx = t1;

    // 0x180539075: imul r8, rbx
    r8 = v3059;

    // 0x180539079: add r8, r9
    r8 = t2;

    // 0x18053908c: add r8, r11
    r8 = t3;

    // 0x1805390b4: sub rax, r8
    rax = v3179;

    // 0x1805390b7: add rdx, r8
    rdx = v3195;

    // 0x1805390be: add rdx, rax
    rdx = v3211;

    // 0x1805390c8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805390d7: mov r11, rcx
    r11 = v3242;

    // 0x1805390da: mov rdx, rcx
    rdx = v3242;

    // 0x1805390dd: xor r11, rax
    r11 = t4;

    // 0x1805390e0: imul r11, rax
    r11 = t5;

    // 0x1805390e4: mov rcx, r11
    rcx = v3257;

    // 0x1805390e7: shr rcx, 0x3c
    rcx = t6;

    // 0x1805390eb: mov r9, r11
    r9 = v3257;

    // 0x1805390ee: shr r9, 0x20
    r9 = t7;

    // 0x1805390f2: shr r9, cl
    r9 = t8;

    // 0x1805390ff: mov r14, rdx
    r14 = v3248;

    // 0x180539102: xor r14, rbx
    r14 = t9;

    // 0x180539105: imul r14, rbx
    r14 = t10;

    // 0x180539109: mov rcx, r14
    rcx = v3297;

    // 0x18053910c: shr rcx, 0x3c
    rcx = t11;

    // 0x180539110: mov r8, r14
    r8 = v3297;

    // 0x180539113: shr r8, 0x20
    r8 = t12;

    // 0x180539117: shr r8, cl
    r8 = t13;

    // 0x18053911a: xor r9, r11
    r9 = t14;

    // 0x18053911d: imul r9, rax
    r9 = t15;

    // 0x180539121: xor r8, r14
    r8 = t16;

    // 0x180539124: imul r8, rbx
    r8 = t17;

    // 0x180539128: xor r9, r8
    r9 = t18;

    // 0x180539135: add rax, r9
    rax = t19;

    // 0x180539142: mov r11, rdx
    r11 = v3248;

    // 0x180539145: xor r11, r9
    r11 = t20;

    // 0x180539148: imul r11, r9
    r11 = t21;

    // 0x18053914c: mov rcx, r11
    rcx = v3376;

    // 0x18053914f: shr rcx, 0x3c
    rcx = t22;

    // 0x180539153: mov rbx, r11
    rbx = v3376;

    // 0x180539156: shr rbx, 0x20
    rbx = t23;

    // 0x18053915a: shr rbx, cl
    rbx = t24;

    // 0x18053915d: xor rbx, r11
    rbx = t25;

    // 0x180539160: imul rbx, r9
    rbx = t26;

    // 0x180539164: xor rbx, r8
    rbx = t27;

    // 0x180539171: xor r9, rbx
    r9 = t28;

    // 0x18053917e: mov rbx, rdx
    rbx = v3248;

    // 0x180539185: xor rbx, r11
    rbx = t29;

    // 0x180539188: imul rbx, r11
    rbx = t30;

    // 0x18053918c: mov rcx, rbx
    rcx = v3454;

    // 0x18053918f: shr rcx, 0x3c
    rcx = t31;

    // 0x180539193: mov r14, rbx
    r14 = v3454;

    // 0x180539196: shr r14, 0x20
    r14 = t32;

    // 0x18053919a: shr r14, cl
    r14 = t33;

    // 0x18053919d: xor r14, rbx
    r14 = t34;

    // 0x1805391a0: imul r14, r11
    r14 = t35;

    // 0x1805391a4: xor r14, r8
    r14 = t36;

    // 0x1805391b1: xor rcx, r14
    rcx = t37;

    // 0x1805391b6: or rcx, r9
    rcx = t38;

    // 0x1805391b9: sete bl
    rbx = t39;

    // 0x1805391c6: mov r11, rdx
    r11 = v3248;

    // 0x1805391c9: xor r11, r9
    r11 = t40;

    // 0x1805391cc: imul r11, r9
    r11 = t41;

    // 0x1805391d0: mov rcx, r11
    rcx = v3537;

    // 0x1805391d3: shr rcx, 0x3c
    rcx = t42;

    // 0x1805391d7: mov r14, r11
    r14 = v3537;

    // 0x1805391da: shr r14, 0x20
    r14 = t43;

    // 0x1805391de: shr r14, cl
    r14 = t44;

    // 0x1805391e1: xor r14, r11
    r14 = t45;

    // 0x1805391e4: imul r14, r9
    r14 = t46;

    // 0x1805391e8: xor r14, r8
    r14 = t47;

    // 0x1805391fd: sete cl
    rcx = t48;

    // 0x180539200: and ecx, ebx
    rcx = t49;

    // 0x180539202: mov rdx, rcx
    rdx = v3599;

    // 0x180539226: imul r9, r15
    r9 = t50;

    // 0x18053922a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180539239: add r9, rcx
    r9 = t51;

    // 0x180539246: mov r11, r9
    r11 = v3655;

    // 0x180539249: xor r11, r8
    r11 = t52;

    // 0x18053924c: imul r11, r8
    r11 = t53;

    // 0x180539250: mov rcx, r11
    rcx = v3674;

    // 0x180539253: shr rcx, 0x3c
    rcx = t54;

    // 0x180539257: mov rbx, r11
    rbx = v3674;

    // 0x18053925a: shr rbx, 0x20
    rbx = t55;

    // 0x18053925e: shr rbx, cl
    rbx = t56;

    // 0x18053926b: mov r15, r9
    r15 = v3655;

    // 0x18053926e: xor r15, r14
    r15 = t57;

    // 0x180539271: imul r15, r14
    r15 = t58;

    // 0x180539275: mov rcx, r15
    rcx = v3714;

    // 0x180539278: shr rcx, 0x3c
    rcx = t59;

    // 0x18053927c: mov r12, r15
    r12 = v3714;

    // 0x18053927f: shr r12, 0x20
    r12 = t60;

    // 0x180539283: shr r12, cl
    r12 = t61;

    // 0x180539286: xor rbx, r11
    rbx = t62;

    // 0x180539289: imul rbx, r8
    rbx = t63;

    // 0x18053928d: xor r12, r15
    r12 = t64;

    // 0x180539290: imul r12, r14
    r12 = t65;

    // 0x180539294: xor r12, rbx
    r12 = t66;

    // 0x1805392a1: xor r11, r12
    r11 = t67;

    // 0x1805392ae: mov r14, r9
    r14 = v3655;

    // 0x1805392b1: xor r14, r8
    r14 = t68;

    // 0x1805392b4: imul r14, r8
    r14 = t69;

    // 0x1805392b8: mov rcx, r14
    rcx = v3792;

    // 0x1805392bb: shr rcx, 0x3c
    rcx = t70;

    // 0x1805392bf: mov r15, r14
    r15 = v3792;

    // 0x1805392c2: shr r15, 0x20
    r15 = t71;

    // 0x1805392c6: shr r15, cl
    r15 = t72;

    // 0x1805392c9: xor r15, r14
    r15 = t73;

    // 0x1805392cc: imul r15, r8
    r15 = t74;

    // 0x1805392d0: xor r15, rbx
    r15 = t75;

    // 0x1805392dd: xor rcx, r15
    rcx = t76;

    // 0x1805392e0: imul rax, rdx
    rax = t77;

    // 0x1805392f7: sub r8, rax
    r8 = t78;

    // 0x1805392fa: imul r8, rdx
    r8 = v3874;

    // 0x1805392fe: or rcx, r11
    rcx = t79;

    // 0x180539301: sete r11b
    r11 = t80;

    // 0x18053930f: mov r15, r9
    r15 = v3655;

    // 0x180539312: xor r15, r14
    r15 = t81;

    // 0x180539315: imul r15, r14
    r15 = t82;

    // 0x180539319: mov rcx, r15
    rcx = v3906;

    // 0x18053931c: shr rcx, 0x3c
    rcx = t83;

    // 0x180539320: mov r12, r15
    r12 = v3906;

    // 0x180539323: shr r12, 0x20
    r12 = t84;

    // 0x180539327: shr r12, cl
    r12 = t85;

    // 0x18053932a: xor r12, r15
    r12 = t86;

    // 0x18053932d: imul r12, r14
    r12 = t87;

    // 0x180539331: and r10b, r11b
    r10 = t88;

    // 0x180539334: xor r12, rbx
    r12 = t89;

    // 0x180539346: sete dl
    rdx = t90;

    // 0x180539349: mov r14, rdx
    r14 = v3977;

    // 0x180539356: xor r9, r11
    r9 = t91;

    // 0x180539359: imul r9, r11
    r9 = t92;

    // 0x18053935d: mov rcx, r9
    rcx = v3990;

    // 0x180539360: shr rcx, 0x3c
    rcx = t93;

    // 0x180539364: mov rdx, r9
    rdx = v3990;

    // 0x180539367: shr rdx, 0x20
    rdx = t94;

    // 0x18053936b: shr rdx, cl
    rdx = t95;

    // 0x18053936e: movzx ecx, r10b
    rcx = t96;

    // 0x180539372: and r14d, ecx
    r14 = t97;

    // 0x180539379: xor rdx, r9
    rdx = t98;

    // 0x18053937c: imul rdx, r11
    rdx = t99;

    // 0x180539380: xor rdx, rbx
    rdx = t100;

    // 0x18053938a: add r8, rax
    r8 = t101;

    // 0x18053938d: mov rcx, rdx
    rcx = v4053;

    // 0x180539390: sub rcx, r8
    rcx = t102;

    // 0x18053939d: add rax, rcx
    rax = t103;

    // 0x1805393a0: imul rax, r14
    rax = t104;

    // 0x1805393a4: add rax, r8
    rax = t105;

    // 0x1805393a7: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x1805393c0: sub rdx, rax
    rdx = t106;

    // 0x1805393da: lea rdi, [rax + rdx]
    rdi = v4103;

    // 0x1805393e8: sub rsi, rdi
    rsi = t107;

    // 0x1805393ef: add rdi, rsi
    rdi = v4178;

    // 0x1805393f2: mov r10, qword ptr [r13 + 0x170]
    r10 = v2411;

    // 0x1805393f9: mov r12, r13
    r12 = v2805;

    // 0x180539406: mov r11, r10
    r11 = v4202;

    // 0x180539409: xor r11, r9
    r11 = v4206;

    // 0x180539410: mov rcx, r11
    rcx = v4217;

    // 0x180539417: mov r13, r11
    r13 = v4217;

    // 0x18053941e: shr r13, cl
    r13 = v4232;

    // 0x18053942b: sub rbx, rdi
    rbx = t108;

    // 0x18053943f: mov r11, r10
    r11 = v4202;

    // 0x180539442: xor r11, r9
    r11 = v4267;

    // 0x180539449: mov rcx, r11
    rcx = v4278;

    // 0x180539450: mov rdi, r11
    rdi = v4278;

    // 0x18053946e: mov r11, r10
    r11 = v4202;

    // 0x180539471: xor r11, r9
    r11 = v4325;

    // 0x180539478: mov rcx, r11
    rcx = v4336;

    // 0x18053947f: mov r14, r11
    r14 = v4336;

    // 0x1805394b5: mov r14, r8
    r14 = v4401;

    // 0x1805394d7: mov r9, r10
    r9 = v4202;

    // 0x1805394da: xor r9, r8
    r9 = v4436;

    // 0x1805394e1: mov rcx, r9
    rcx = v4458;

    // 0x1805394e8: mov r11, r9
    r11 = v4458;

    // 0x180539524: xor r10, rdi
    r10 = v4528;

    // 0x18053952b: mov rcx, r10
    rcx = v4537;

    // 0x180539532: mov r9, r10
    r9 = v4537;

    // 0x180539546: sub r9, rax
    r9 = t109;

    // 0x180539549: sub r9, rdx
    r9 = v4584;

    // 0x18053954c: sub r9, rsi
    r9 = v4592;

    // 0x18053954f: sub r9, rbx
    r9 = v4600;

    // 0x18053955c: add rcx, r9
    rcx = t110;

    // 0x18053955f: mov r15, r12
    r15 = v4204;

    // 0x180539562: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x18053956d: add rax, rdi
    rax = t111;

    // 0x180539570: add rax, rdx
    rax = v4641;

    // 0x180539573: add rax, rsi
    rax = v4649;

    // 0x180539576: add rax, rbx
    rax = v4657;

    // 0x180539583: add rdx, rax
    rdx = t112;

    // 0x180539586: mov r10, r8
    r10 = v4521;

    // 0x180539591: add rdx, rcx
    rdx = v4675;

    // 0x1805395a2: mov r12, qword ptr [rbp - 0x48]
    r12 = v3248;

    // 0x1805395a6: and rax, r12
    rax = t113;

    // 0x1805395a9: add rax, rax
    rax = t114;

    // 0x1805395b6: lea rcx, [r12 + rdx]
    rcx = t115;

    // 0x1805395ba: mov rsi, rcx
    rsi = v4740;

    // 0x1805395bd: sub rcx, rax
    rcx = t116;

    // 0x1805395ca: and rsi, rdi
    rsi = t117;

    // 0x1805395cd: mov rax, r12
    rax = v4721;

    // 0x1805395d0: shr rax, 0x26
    rax = t118;

    // 0x1805395d4: mov r8, r12
    r8 = v4721;

    // 0x1805395d7: shr r8, 0x25
    r8 = t119;

    // 0x1805395db: and r8d, 0x39f0249
    r8 = t120;

    // 0x1805395e5: adc eax, 0
    rax = t121;

    // 0x1805395e8: and rcx, rdi
    rcx = t122;

    // 0x1805395ee: sbb eax, r8d
    rax = t123;

    // 0x1805395f5: mov rdi, qword ptr [r15 + 0x38]
    rdi = v2050;

    // 0x1805395f9: mov rbx, qword ptr [r15 + 0x78]
    rbx = v2048;

    // 0x1805395fd: mov r11, qword ptr [r15 + 0x80]
    r11 = v2049;

    // 0x180539604: mov rsi, qword ptr [r15 + 0xf0]
    rsi = v2247;

    // 0x180539619: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2881;

    // 0x180539621: add eax, 0x3cf8124
    rax = t124;

    // 0x180539626: shl rax, 0x26
    rax = t125;

    // 0x18053962a: or rax, rcx
    rax = t126;

    // 0x18053962d: sub rdi, rax
    rdi = t127;

    // 0x180539630: mov rcx, r10
    rcx = v4683;

    // 0x180539633: or rcx, r14
    rcx = v4407;

    // 0x18053963a: mov r10, qword ptr [rbp - 0x28]
    r10 = v4165;

    // 0x18053963e: mov r8, r10
    r8 = v4915;

    // 0x180539641: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4141;

    // 0x180539645: or r8, rsi
    r8 = v4919;

    // 0x180539648: or r8, rcx
    r8 = v4897;

    // 0x18053964b: mov r14, qword ptr [rbp - 0x38]
    r14 = v4024;

    // 0x18053964f: or r8, r14
    r8 = v4935;

    // 0x180539656: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3854;

    // 0x18053965a: or r8, rcx
    r8 = t128;

    // 0x18053965d: imul r8, rdi
    r8 = t129;

    // 0x180539661: add r8, rax
    r8 = t130;

    // 0x180539664: sub rbx, rdx
    rbx = v4841;

    // 0x180539667: mov rax, r14
    rax = v4935;

    // 0x18053966a: or rax, rsi
    rax = v4984;

    // 0x180539671: or rax, rcx
    rax = t131;

    // 0x180539678: imul rbx, rax
    rbx = t132;

    // 0x18053967c: add rbx, rdx
    rbx = v5022;

    // 0x18053967f: mov rax, qword ptr [rbp - 0x20]
    rax = v3042;

    // 0x180539683: sub rax, rbx
    rax = t133;

    // 0x180539693: mov eax, r12d
    rax = t134;

    // 0x180539696: and eax, ecx
    rax = t135;

    // 0x180539698: add eax, eax
    rax = t136;

    // 0x18053969a: lea r15d, [r12 + rcx]
    r15 = t137;

    // 0x1805396a4: and r15d, r9d
    r15 = t138;

    // 0x1805396a7: neg eax
    rax = t139;

    // 0x1805396a9: lea edi, [r12 + rax]
    rdi = t140;

    // 0x1805396ad: add edi, 0x18626a
    rdi = t141;

    // 0x1805396b3: and edi, r9d
    rdi = t142;

    // 0x1805396b6: mov rax, r12
    rax = v4721;

    // 0x1805396b9: shr rax, 0x16
    rax = t143;

    // 0x1805396bd: mov r10, r12
    r10 = v4721;

    // 0x1805396c0: shr r10, 0x15
    r10 = t144;

    // 0x1805396c4: and r10d, 0x2fb314
    r10 = t145;

    // 0x1805396d1: setb r14b
    r14 = t146;

    // 0x1805396da: seta sil
    rsi = t147;

    // 0x1805396de: add eax, r14d
    rax = t148;

    // 0x1805396e6: lea r15d, [rax + rcx]
    r15 = t149;

    // 0x1805396f0: mov edx, r15d
    rdx = t149;

    // 0x1805396f3: and edx, r9d
    rdx = t150;

    // 0x1805396f6: sub r15d, r10d
    r15 = t151;

    // 0x1805396f9: sub r15d, esi
    r15 = t152;

    // 0x1805396fc: and r9d, r15d
    r9 = t153;

    // 0x1805396ff: shl r15, 0x16
    r15 = t154;

    // 0x180539703: or rdi, r15
    rdi = t155;

    // 0x180539706: mov r15, r12
    r15 = v4721;

    // 0x180539709: shr r15, 0x2c
    r15 = t156;

    // 0x18053970d: shr r12, 0x2b
    r12 = t157;

    // 0x180539711: and r12d, 0xeee79
    r12 = t158;

    // 0x18053971f: sete cl
    rcx = t159;

    // 0x180539722: and ecx, r14d
    rcx = t160;

    // 0x18053972a: setb al
    rax = t161;

    // 0x18053972d: or eax, ecx
    rax = t162;

    // 0x18053973e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2941;

    // 0x180539753: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3223;

    // 0x18053975e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4700;

    // 0x180539762: mov r13, qword ptr [rbp - 0x50]
    r13 = v4626;

    // 0x18053976e: seta cl
    rcx = t163;

    // 0x180539771: or r10d, esi
    r10 = t164;

    // 0x180539774: neg r10d
    r10 = t165;

    // 0x180539780: sete dl
    rdx = t166;

    // 0x180539783: and edx, esi
    rdx = t167;

    // 0x180539785: or edx, ecx
    rdx = t168;

    // 0x180539787: add edx, r12d
    rdx = t169;

    // 0x18053978a: add eax, r15d
    rax = t170;

    // 0x18053978d: sub eax, edx
    rax = t171;

    // 0x180539799: and rcx, rdi
    rcx = t172;

    // 0x18053979c: add eax, 0x7773c
    rax = t173;

    // 0x1805397a1: shl rax, 0x2c
    rax = t174;

    // 0x1805397a5: sub rcx, rbx
    rcx = t175;

    // 0x1805397a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5044;

    // 0x1805397ac: sub rcx, rdx
    rcx = v5478;

    // 0x1805397af: add rcx, rax
    rcx = t176;

    // 0x1805397b2: add rdx, rbx
    rdx = v5026;

    // 0x1805397b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4897;

    // 0x1805397bd: add rdx, rcx
    rdx = v5504;

    // 0x1805397c4: sub r11, r9
    r11 = v4843;

    // 0x1805397c7: imul r11, qword ptr [rbp - 0x58]
    r11 = t177;

    // 0x1805397cc: add r11, r9
    r11 = v5545;

    // 0x1805397cf: mov rax, qword ptr [rbp - 0x48]
    rax = v3248;

    // 0x1805397d3: sub rax, r11
    rax = t178;

    // 0x1805397d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4165;

    // 0x1805397de: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4845;

    // 0x1805397e2: sub rcx, r11
    rcx = t179;

    // 0x1805397e5: add r11, rax
    r11 = v5549;

    // 0x1805397e8: sub rcx, rax
    rcx = v5575;

    // 0x1805397ef: add rcx, r11
    rcx = v5583;

    // 0x180539803: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3642;

    // 0x18053980a: imul rax, rdx
    rax = t180;

    // 0x18053980e: sub rax, r14
    rax = v5626;

    // 0x18053981b: add rcx, rax
    rcx = t181;

    // 0x18053981e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3854;

    // 0x180539822: imul rcx, rsi
    rcx = v5640;

    // 0x180539826: sub rdx, r14
    rdx = v5624;

    // 0x180539829: sub rdx, rcx
    rdx = t182;

    // 0x18053982c: imul rdx, qword ptr [rbp - 0x70]
    rdx = t183;

    // 0x180539831: add rdx, rcx
    rdx = t184;

    // 0x180539834: add rdx, r14
    rdx = v5674;

    // 0x180539849: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3010;

    // 0x180539850: or rcx, rax
    rcx = v5714;

    // 0x180539853: or rcx, rdi
    rcx = v5716;

    // 0x180539856: mov rax, qword ptr [rbp - 0x90]
    rax = v4202;

    // 0x18053985d: sub rax, r9
    rax = v5730;

    // 0x180539864: add rcx, r9
    rcx = v5347;

    // 0x180539878: add rax, qword ptr [rbp - 0x98]
    rax = t185;

    // 0x18053987f: imul rax, qword ptr [rbp - 0x38]
    rax = t186;

    // 0x18053988e: sub rcx, rax
    rcx = t187;

    // 0x180539896: add rax, qword ptr [rbp - 0x88]
    rax = t188;

    // 0x1805398a7: add rdx, rax
    rdx = t189;

    // 0x1805398aa: add rdx, rcx
    rdx = v5801;

    // 0x1805398be: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3599;

    // 0x1805398c5: imul rax, rcx
    rax = t190;

    // 0x1805398d3: imul rdx, rcx
    rdx = t191;

    // 0x1805398e1: add rcx, rdx
    rcx = t192;

    // 0x1805398e4: imul rcx, rsi
    rcx = v5844;

    // 0x1805398e8: sub rdx, rcx
    rdx = t193;

    // 0x1805398f5: add rsi, rdx
    rsi = t194;

    // 0x1805398f8: imul rsi, qword ptr [rbp - 0x18]
    rsi = t195;

    // 0x1805398fd: sub rdx, rsi
    rdx = t196;

    // 0x18053990a: add rdi, rdx
    rdi = t197;

    // 0x180539911: sub rdx, rdi
    rdx = v5878;

    // 0x18053991e: add r8, rdx
    r8 = t198;

    // 0x180539926: sub rdx, r8
    rdx = v5900;

    // 0x180539933: add r9, rdx
    r9 = t199;

    // 0x18053993b: add rax, qword ptr [rbp - 0xc8]
    rax = t200;

    // 0x180539942: add rax, rcx
    rax = t201;

    // 0x180539945: add rax, rsi
    rax = t202;

    // 0x180539948: add rax, rdi
    rax = v5960;

    // 0x18053994b: add rax, r8
    rax = v5968;

    // 0x18053994e: add rax, r9
    rax = v5976;

    // 0x18053995b: add rcx, rax
    rcx = t203;

    // 0x18053995e: add rcx, qword ptr [rbp - 0x10]
    rcx = t204;

    // 0x180539962: mov r12, r13
    r12 = v5351;

    // 0x18053996c: pop rbp
    rbp = v2057;

    // 0x180958b77: mov rbp, rsp
    rbp = v6025;

    // 0x180958b81: mov rax, qword ptr [r12]
    rax = v5349;

    // 0x180958b89: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180958b8e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180958b9a: mov rax, qword ptr [r12 + 0x78]
    rax = v5518;

    // 0x180958ba6: mov rax, qword ptr [r12 + 0x80]
    rax = v5603;

    // 0x180958bb5: mov r13, qword ptr [r12 + 0x198]
    r13 = v5809;

    // 0x180958bc7: xor rax, r13
    rax = t205;

    // 0x180958bd7: setb r11b
    r11 = t206;

    // 0x180958bee: seta dil
    rdi = t207;

    // 0x180958bf2: add rax, qword ptr [r12 + 0xc0]
    rax = t208;

    // 0x180958c01: mov rcx, r8
    rcx = v6155;

    // 0x180958c04: mov r14, r8
    r14 = v6155;

    // 0x180958c07: sub rcx, rax
    rcx = t209;

    // 0x180958c14: add r8, rcx
    r8 = t210;

    // 0x180958c17: imul r8, rdi
    r8 = t211;

    // 0x180958c1b: add r8, rax
    r8 = t212;

    // 0x180958c28: xor rax, r13
    rax = t213;

    // 0x180958c35: add rcx, rax
    rcx = t214;

    // 0x180958c38: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180958c40: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180958c4c: mov rbx, qword ptr [r12 + 0x120]
    rbx = v5682;

    // 0x180958c54: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180958c5c: mov r9, qword ptr [r12 + 0x170]
    r9 = v5744;

    // 0x180958c87: imul rcx, rbx
    rcx = t215;

    // 0x180958c8b: mov r9, rcx
    r9 = v6268;

    // 0x180958c9f: mov rcx, rbx
    rcx = v6225;

    // 0x180958ca2: imul rcx, r8
    rcx = t216;

    // 0x180958ca6: add rcx, r14
    rcx = t217;

    // 0x180958cb6: seta r8b
    r8 = t218;

    // 0x180958cbe: mov ebx, r11d
    rbx = t219;

    // 0x180958cc1: or bl, r8b
    rbx = t220;

    // 0x180958cc4: movzx r8d, bl
    r8 = t221;

    // 0x180958cc8: imul rcx, r8
    rcx = t222;

    // 0x180958cd7: sub r14, rcx
    r14 = v6159;

    // 0x180958ce4: mov r11, rsi
    r11 = v6060;

    // 0x180958ce7: xor r11, r9
    r11 = t223;

    // 0x180958cea: imul r11, r9
    r11 = t224;

    // 0x180958cee: mov rcx, r11
    rcx = v6367;

    // 0x180958cf1: shr rcx, 0x3c
    rcx = t225;

    // 0x180958cf5: mov r10, r11
    r10 = v6367;

    // 0x180958cf8: shr r10, 0x20
    r10 = t226;

    // 0x180958cfc: shr r10, cl
    r10 = t227;

    // 0x180958cff: imul r14, r8
    r14 = t228;

    // 0x180958d0a: xor r10, r11
    r10 = t229;

    // 0x180958d0d: imul r10, r9
    r10 = t230;

    // 0x180958d1b: mov r11, rsi
    r11 = v6060;

    // 0x180958d1e: xor r11, r8
    r11 = t231;

    // 0x180958d21: imul r11, r8
    r11 = t232;

    // 0x180958d25: mov rcx, r11
    rcx = v6433;

    // 0x180958d28: shr rcx, 0x3c
    rcx = t233;

    // 0x180958d2c: mov r9, r11
    r9 = v6433;

    // 0x180958d2f: shr r9, 0x20
    r9 = t234;

    // 0x180958d33: shr r9, cl
    r9 = t235;

    // 0x180958d36: xor r9, r11
    r9 = t236;

    // 0x180958d39: imul r9, r8
    r9 = t237;

    // 0x180958d3d: xor r10, r9
    r10 = t238;

    // 0x180958d4a: add r8, r10
    r8 = t239;

    // 0x180958d57: mov rbx, rsi
    rbx = v6060;

    // 0x180958d5a: xor rbx, r11
    rbx = t240;

    // 0x180958d5d: imul rbx, r11
    rbx = t241;

    // 0x180958d61: mov rcx, rbx
    rcx = v6501;

    // 0x180958d64: shr rcx, 0x3c
    rcx = t242;

    // 0x180958d68: mov r10, rbx
    r10 = v6501;

    // 0x180958d6b: shr r10, 0x20
    r10 = t243;

    // 0x180958d6f: shr r10, cl
    r10 = t244;

    // 0x180958d72: xor r10, rbx
    r10 = t245;

    // 0x180958d75: imul r10, r11
    r10 = t246;

    // 0x180958d79: xor r10, r9
    r10 = t247;

    // 0x180958d86: mov rbx, rsi
    rbx = v6060;

    // 0x180958d89: xor rbx, r11
    rbx = t248;

    // 0x180958d8c: imul rbx, r11
    rbx = t249;

    // 0x180958d90: mov rcx, rbx
    rcx = v6559;

    // 0x180958d93: shr rcx, 0x3c
    rcx = t250;

    // 0x180958d97: mov r14, rbx
    r14 = v6559;

    // 0x180958d9a: shr r14, 0x20
    r14 = t251;

    // 0x180958d9e: shr r14, cl
    r14 = t252;

    // 0x180958dab: xor rcx, r10
    rcx = t253;

    // 0x180958dae: xor r14, rbx
    r14 = t254;

    // 0x180958db1: imul r14, r11
    r14 = t255;

    // 0x180958db5: xor r14, r9
    r14 = t256;

    // 0x180958dc2: xor r10, r14
    r10 = t257;

    // 0x180958dc7: or r10, rcx
    r10 = t258;

    // 0x180958dca: sete bl
    rbx = t259;

    // 0x180958dd7: xor rsi, r10
    rsi = t260;

    // 0x180958dda: imul rsi, r10
    rsi = t261;

    // 0x180958dde: mov rcx, rsi
    rcx = v6649;

    // 0x180958de1: shr rcx, 0x3c
    rcx = t262;

    // 0x180958de5: mov r11, rsi
    r11 = v6649;

    // 0x180958de8: shr r11, 0x20
    r11 = t263;

    // 0x180958dec: shr r11, cl
    r11 = t264;

    // 0x180958def: xor r11, rsi
    r11 = t265;

    // 0x180958df2: imul r11, r10
    r11 = t266;

    // 0x180958df6: xor r11, r9
    r11 = t267;

    // 0x180958e08: sete sil
    rsi = t268;

    // 0x180958e0c: and esi, ebx
    rsi = t269;

    // 0x180958e0e: imul rsi, r8
    rsi = t270;

    // 0x180958e1c: mov r9, rax
    r9 = v6210;

    // 0x180958e1f: xor r9, r8
    r9 = t271;

    // 0x180958e22: imul r9, r8
    r9 = t272;

    // 0x180958e26: mov rcx, r9
    rcx = v6738;

    // 0x180958e29: shr rcx, 0x3c
    rcx = t273;

    // 0x180958e2d: mov r10, r9
    r10 = v6738;

    // 0x180958e30: shr r10, 0x20
    r10 = t274;

    // 0x180958e34: shr r10, cl
    r10 = t275;

    // 0x180958e37: xor r10, r9
    r10 = t276;

    // 0x180958e44: mov rbx, rax
    rbx = v6210;

    // 0x180958e47: xor rbx, r11
    rbx = t277;

    // 0x180958e4a: imul rbx, r11
    rbx = t278;

    // 0x180958e4e: mov rcx, rbx
    rcx = v6785;

    // 0x180958e51: shr rcx, 0x3c
    rcx = t279;

    // 0x180958e55: mov r9, rbx
    r9 = v6785;

    // 0x180958e58: shr r9, 0x20
    r9 = t280;

    // 0x180958e5c: shr r9, cl
    r9 = t281;

    // 0x180958e5f: imul r10, r8
    r10 = t282;

    // 0x180958e63: xor r9, rbx
    r9 = t283;

    // 0x180958e66: imul r9, r11
    r9 = t284;

    // 0x180958e6a: xor r9, r10
    r9 = t285;

    // 0x180958e77: mov r11, rax
    r11 = v6210;

    // 0x180958e7a: xor r11, r8
    r11 = t286;

    // 0x180958e7d: imul r11, r8
    r11 = t287;

    // 0x180958e81: mov rcx, r11
    rcx = v6847;

    // 0x180958e84: shr rcx, 0x3c
    rcx = t288;

    // 0x180958e88: mov rbx, r11
    rbx = v6847;

    // 0x180958e8b: shr rbx, 0x20
    rbx = t289;

    // 0x180958e8f: shr rbx, cl
    rbx = t290;

    // 0x180958e9c: xor rcx, r9
    rcx = t291;

    // 0x180958e9f: xor rbx, r11
    rbx = t292;

    // 0x180958ea2: imul rbx, r8
    rbx = t293;

    // 0x180958ea6: xor rbx, r10
    rbx = t294;

    // 0x180958eb3: xor r9, rbx
    r9 = t295;

    // 0x180958eb6: mov r8d, r13d
    r8 = t296;

    // 0x180958eb9: and r8d, edi
    r8 = t297;

    // 0x180958eca: sub rbx, rsi
    rbx = t298;

    // 0x180958ecd: add rbx, 0x31994
    rbx = t299;

    // 0x180958ed4: imul rbx, r8
    rbx = t300;

    // 0x180958ed8: or r9, rcx
    r9 = t301;

    // 0x180958edf: sete r8b
    r8 = t302;

    // 0x180958eed: mov r11, rax
    r11 = v6210;

    // 0x180958ef0: xor r11, r9
    r11 = t303;

    // 0x180958ef3: imul r11, r9
    r11 = t304;

    // 0x180958ef7: mov rcx, r11
    rcx = v6987;

    // 0x180958efa: shr rcx, 0x3c
    rcx = t305;

    // 0x180958efe: mov r14, r11
    r14 = v6987;

    // 0x180958f01: shr r14, 0x20
    r14 = t306;

    // 0x180958f05: shr r14, cl
    r14 = t307;

    // 0x180958f08: xor r14, r11
    r14 = t308;

    // 0x180958f0b: imul r14, r9
    r14 = t309;

    // 0x180958f0f: and dil, r8b
    rdi = t310;

    // 0x180958f12: xor r14, r10
    r14 = t311;

    // 0x180958f21: xor r8, r14
    r8 = t312;

    // 0x180958f28: sete cl
    rcx = t313;

    // 0x180958f2b: mov r9, rcx
    r9 = v7068;

    // 0x180958f38: xor rax, r8
    rax = t314;

    // 0x180958f3b: imul rax, r8
    rax = t315;

    // 0x180958f3f: mov rcx, rax
    rcx = v7081;

    // 0x180958f42: shr rcx, 0x3c
    rcx = t316;

    // 0x180958f4a: mov r11, rax
    r11 = v7081;

    // 0x180958f4d: shr r11, 0x20
    r11 = t317;

    // 0x180958f51: shr r11, cl
    r11 = t318;

    // 0x180958f54: movzx ecx, dil
    rcx = t319;

    // 0x180958f58: and r9d, ecx
    r9 = t320;

    // 0x180958f5f: xor r11, rax
    r11 = t321;

    // 0x180958f62: imul r11, r8
    r11 = t322;

    // 0x180958f66: xor r11, r10
    r11 = t323;

    // 0x180958f6d: add rbx, rsi
    rbx = t324;

    // 0x180958f70: mov rax, r11
    rax = v7155;

    // 0x180958f73: sub rax, rbx
    rax = t325;

    // 0x180958f80: add r12, rax
    r12 = t326;

    // 0x180958f83: imul r12, r9
    r12 = t327;

    // 0x180958f87: add r12, rbx
    r12 = t328;

    // 0x180958f94: mov rdi, rdx
    rdi = v6227;

    // 0x180958f97: xor rdi, rsi
    rdi = t329;

    // 0x180958f9a: imul rdi, rsi
    rdi = t330;

    // 0x180958f9e: mov rcx, rdi
    rcx = v7224;

    // 0x180958fa1: shr rcx, 0x3c
    rcx = t331;

    // 0x180958fa5: mov rax, rdi
    rax = v7224;

    // 0x180958fa8: shr rax, 0x20
    rax = t332;

    // 0x180958fac: shr rax, cl
    rax = t333;

    // 0x180958fb9: mov r10, rdx
    r10 = v6227;

    // 0x180958fbc: xor r10, r8
    r10 = t334;

    // 0x180958fbf: imul r10, r8
    r10 = t335;

    // 0x180958fc3: mov rcx, r10
    rcx = v7264;

    // 0x180958fc6: shr rcx, 0x3c
    rcx = t336;

    // 0x180958fca: mov rbx, r10
    rbx = v7264;

    // 0x180958fcd: shr rbx, 0x20
    rbx = t337;

    // 0x180958fd1: shr rbx, cl
    rbx = t338;

    // 0x180958fd4: xor rax, rdi
    rax = t339;

    // 0x180958fd7: imul rax, rsi
    rax = t340;

    // 0x180958fdb: xor rbx, r10
    rbx = t341;

    // 0x180958fde: imul rbx, r8
    rbx = t342;

    // 0x180958fe2: xor rbx, rax
    rbx = t343;

    // 0x180958fef: xor rsi, rbx
    rsi = t344;

    // 0x180958ffc: mov r8, rdx
    r8 = v6227;

    // 0x180958fff: xor r8, rdi
    r8 = t345;

    // 0x180959002: imul r8, rdi
    r8 = t346;

    // 0x180959006: mov rcx, r8
    rcx = v7342;

    // 0x180959009: shr rcx, 0x3c
    rcx = t347;

    // 0x18095900d: mov r10, r8
    r10 = v7342;

    // 0x180959010: shr r10, 0x20
    r10 = t348;

    // 0x180959014: shr r10, cl
    r10 = t349;

    // 0x180959017: xor r10, r8
    r10 = t350;

    // 0x18095901a: imul r10, rdi
    r10 = t351;

    // 0x18095901e: xor r10, rax
    r10 = t352;

    // 0x18095902b: xor rcx, r10
    rcx = t353;

    // 0x18095902e: mov r9b, byte ptr [rbp - 0x18]
    r9 = t354;

    // 0x180959032: mov ebx, r9d
    rbx = t355;

    // 0x180959035: mov r10, r13
    r10 = v6101;

    // 0x180959038: and bl, r10b
    rbx = t356;

    // 0x180959045: sub r8, r12
    r8 = t357;

    // 0x180959048: movzx edi, bl
    rdi = t358;

    // 0x18095904f: imul r8, rdi
    r8 = t359;

    // 0x180959053: mov r11, r8
    r11 = v7437;

    // 0x18095905a: or rcx, rsi
    rcx = t360;

    // 0x18095905d: sete bl
    rbx = t361;

    // 0x18095906a: mov rdi, rdx
    rdi = v6227;

    // 0x18095906d: xor rdi, rsi
    rdi = t362;

    // 0x180959070: imul rdi, rsi
    rdi = t363;

    // 0x180959074: mov rcx, rdi
    rcx = v7474;

    // 0x180959077: shr rcx, 0x3c
    rcx = t364;

    // 0x18095907b: mov r8, rdi
    r8 = v7474;

    // 0x18095907e: shr r8, 0x20
    r8 = t365;

    // 0x180959082: shr r8, cl
    r8 = t366;

    // 0x180959085: xor r8, rdi
    r8 = t367;

    // 0x180959088: imul r8, rsi
    r8 = t368;

    // 0x18095908c: and bl, r9b
    rbx = t369;

    // 0x18095908f: xor r8, rax
    r8 = t370;

    // 0x1809590a4: sete sil
    rsi = t371;

    // 0x1809590a8: movzx ecx, bl
    rcx = t372;

    // 0x1809590ab: and esi, ecx
    rsi = t373;

    // 0x1809590ad: mov rdi, rsi
    rdi = v7547;

    // 0x1809590be: xor rdx, rsi
    rdx = t374;

    // 0x1809590c1: imul rdx, rsi
    rdx = t375;

    // 0x1809590c5: mov rcx, rdx
    rcx = v7576;

    // 0x1809590c8: shr rcx, 0x3c
    rcx = t376;

    // 0x1809590cc: mov r13, rdx
    r13 = v7576;

    // 0x1809590cf: shr r13, 0x20
    r13 = t377;

    // 0x1809590d3: shr r13, cl
    r13 = t378;

    // 0x1809590d6: xor r13, rdx
    r13 = t379;

    // 0x1809590d9: imul r13, rsi
    r13 = t380;

    // 0x1809590dd: xor r13, rax
    r13 = t381;

    // 0x1809590e0: mov rax, r13
    rax = v7616;

    // 0x1809590e3: sub rax, r12
    rax = t382;

    // 0x1809590e6: sub rax, r11
    rax = t383;

    // 0x1809590f3: add r11, rax
    r11 = t384;

    // 0x1809590f6: imul r11, rdi
    r11 = t385;

    // 0x18095910b: seta r15b
    r15 = t386;

    // 0x180959119: mov r9, qword ptr [rbp - 0x38]
    r9 = v6229;

    // 0x18095911d: mov rsi, r9
    rsi = v7680;

    // 0x180959120: xor rsi, rax
    rsi = v7678;

    // 0x180959127: mov rcx, rsi
    rcx = v7691;

    // 0x18095912e: mov rdi, rsi
    rdi = v7691;

    // 0x180959149: mov rsi, r9
    rsi = v7680;

    // 0x18095914c: xor rsi, rax
    rsi = v7731;

    // 0x180959153: mov rcx, rsi
    rcx = v7742;

    // 0x18095915a: mov r14, rsi
    r14 = v7742;

    // 0x180959185: mov rsi, r9
    rsi = v7680;

    // 0x180959188: xor rsi, rax
    rsi = v7798;

    // 0x18095918f: mov rcx, rsi
    rcx = v7809;

    // 0x180959196: mov r14, rsi
    r14 = v7809;

    // 0x1809591b7: mov r14d, r10d
    r14 = t387;

    // 0x1809591ba: and r14b, r15b
    r14 = t388;

    // 0x1809591bd: mov rax, qword ptr [rbp - 0x10]
    rax = v7437;

    // 0x1809591c1: lea rsi, [rax + r11]
    rsi = t389;

    // 0x1809591c5: add rsi, r12
    rsi = t390;

    // 0x1809591d2: sub r8, rsi
    r8 = t391;

    // 0x1809591d5: movzx eax, r14b
    rax = t392;

    // 0x1809591dd: imul r8, rax
    r8 = t393;

    // 0x1809591f1: mov rdx, r9
    rdx = v7680;

    // 0x1809591f4: mov r10, r9
    r10 = v7680;

    // 0x1809591f7: xor rdx, r14
    rdx = v7925;

    // 0x1809591fe: mov rcx, rdx
    rcx = v7938;

    // 0x180959205: mov rax, rdx
    rax = v7938;

    // 0x18095922e: mov r9, rdx
    r9 = v8009;

    // 0x18095923b: mov rdx, r10
    rdx = v7929;

    // 0x18095923e: xor rdx, rax
    rdx = v8013;

    // 0x180959245: mov rcx, rdx
    rcx = v8024;

    // 0x18095924c: mov r10, rdx
    r10 = v8024;

    // 0x180959266: mov rax, r10
    rax = v8073;

    // 0x180959269: sub rax, r12
    rax = t394;

    // 0x18095926c: sub rax, qword ptr [rbp - 0x10]
    rax = t395;

    // 0x180959270: sub rax, r11
    rax = t396;

    // 0x180959273: sub rax, r8
    rax = t397;

    // 0x180959280: add rdx, rax
    rdx = t398;

    // 0x180959283: add rsi, qword ptr [rbp - 0x40]
    rsi = t399;

    // 0x180959287: add rsi, r8
    rsi = t400;

    // 0x180959294: add r14, rsi
    r14 = t401;

    // 0x18095929f: add r14, rdx
    r14 = v8142;

    // 0x1809592ac: mov rax, qword ptr [rbp - 0x80]
    rax = v6212;

    // 0x1809592b0: imul rsi, rax
    rsi = t402;

    // 0x1809592b4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6075;

    // 0x1809592bb: sub rax, rdx
    rax = t403;

    // 0x1809592be: mov r8, qword ptr [rbp - 0x30]
    r8 = v6916;

    // 0x1809592c2: imul rax, r8
    rax = t404;

    // 0x1809592c6: sub rsi, rdx
    rsi = t405;

    // 0x1809592c9: sub rsi, rax
    rsi = t406;

    // 0x1809592cc: mov r12, qword ptr [rbp - 0x58]
    r12 = v7126;

    // 0x1809592d0: imul rsi, r12
    rsi = t407;

    // 0x1809592d4: add rsi, rax
    rsi = t408;

    // 0x1809592d7: add rdx, rsi
    rdx = t409;

    // 0x1809592da: mov r15, qword ptr [rbp - 0x18]
    r15 = v7547;

    // 0x1809592de: or r15, qword ptr [rbp - 0x28]
    r15 = t410;

    // 0x1809592e2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7899;

    // 0x1809592e6: or rcx, r9
    rcx = v8244;

    // 0x1809592ed: mov rax, r15
    rax = v8237;

    // 0x1809592f0: or rax, rcx
    rax = t411;

    // 0x1809592f3: neg rsi
    rsi = t412;

    // 0x1809592f6: imul rsi, rax
    rsi = t413;

    // 0x1809592fa: add rsi, rdx
    rsi = t414;

    // 0x180959307: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6335;

    // 0x180959312: mov rdi, rcx
    rdi = v8295;

    // 0x180959315: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6088;

    // 0x18095931c: sub rdi, r11
    rdi = t415;

    // 0x18095931f: imul rdi, r8
    rdi = t416;

    // 0x180959323: sub r9, r11
    r9 = t415;

    // 0x180959326: sub r9, rdi
    r9 = t417;

    // 0x180959329: imul r9, r12
    r9 = t418;

    // 0x18095932d: mov rdx, r12
    rdx = v8213;

    // 0x180959330: add r9, rdi
    r9 = t419;

    // 0x180959333: add r11, r9
    r11 = t420;

    // 0x180959336: neg r9
    r9 = t421;

    // 0x180959339: imul r9, rax
    r9 = t422;

    // 0x18095933d: add r9, r11
    r9 = t423;

    // 0x180959340: mov r8, qword ptr [rbp - 0x48]
    r8 = v7403;

    // 0x180959344: mov ebx, r8d
    rbx = t424;

    // 0x180959347: not bl
    rbx = t425;

    // 0x180959349: mov r11b, byte ptr [rbp - 1]
    r11 = t426;

    // 0x18095934d: or bl, r11b
    rbx = t427;

    // 0x180959350: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7050;

    // 0x180959354: or rdi, qword ptr [rbp - 0x70]
    rdi = t428;

    // 0x180959358: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6396;

    // 0x180959363: mov r12, qword ptr [rbp - 0x60]
    r12 = v6010;

    // 0x180959378: setne sil
    rsi = t429;

    // 0x180959389: imul r9, qword ptr [rbp - 0xa8]
    r9 = t430;

    // 0x180959391: or sil, r11b
    rsi = t431;

    // 0x180959394: and sil, bl
    rsi = t432;

    // 0x180959397: movzx esi, sil
    rsi = t433;

    // 0x18095939b: or rsi, rax
    rsi = t434;

    // 0x18095939e: imul r9, rsi
    r9 = t435;

    // 0x1809593a2: add r9, qword ptr [rbp - 0xa0]
    r9 = t436;

    // 0x1809593bf: mov r9, qword ptr [rbp - 0x38]
    r9 = v6229;

    // 0x1809593c3: sub rdi, r9
    rdi = v8402;

    // 0x1809593c6: mov r11, qword ptr [rbp - 0x30]
    r11 = v6916;

    // 0x1809593ce: sub rsi, r9
    rsi = v8504;

    // 0x1809593d1: sub rsi, rdi
    rsi = v8524;

    // 0x1809593d8: add rsi, rdi
    rsi = v8520;

    // 0x1809593db: add r9, rsi
    r9 = v8544;

    // 0x1809593e5: add rsi, r9
    rsi = v8552;

    // 0x1809593fa: xor rax, r8
    rax = t437;

    // 0x180959407: add rsi, rax
    rsi = t438;

    // 0x18095940a: imul rsi, r15
    rsi = t439;

    // 0x180959418: sub rax, rsi
    rax = t440;

    // 0x180959425: add rdi, rsi
    rdi = t441;

    // 0x180959428: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8246;

    // 0x18095942c: imul rax, rbx
    rax = t442;

    // 0x180959430: add rdi, rax
    rdi = t443;

    // 0x18095943b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6062;

    // 0x180959442: mov rsi, r9
    rsi = v8659;

    // 0x180959445: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7155;

    // 0x180959449: sub rsi, rcx
    rsi = t444;

    // 0x180959456: add rax, rsi
    rax = t445;

    // 0x180959459: imul rax, qword ptr [rbp - 0x28]
    rax = t446;

    // 0x18095945e: add rax, rcx
    rax = t447;

    // 0x18095946b: add rdi, r13
    rdi = t448;

    // 0x180959478: mov rcx, r11
    rcx = v8518;

    // 0x18095947b: imul rsi, r11
    rsi = t449;

    // 0x18095947f: add rsi, r9
    rsi = t450;

    // 0x180959482: sub r9, rax
    r9 = t451;

    // 0x180959485: add rdi, r9
    rdi = t452;

    // 0x180959488: imul rdi, qword ptr [rbp - 0x18]
    rdi = t453;

    // 0x180959497: sub r11, rax
    r11 = t454;

    // 0x18095949a: sub r11, rdi
    r11 = t455;

    // 0x18095949d: imul r11, qword ptr [rbp - 0x20]
    r11 = t456;

    // 0x1809594a2: sub r10, rax
    r10 = t457;

    // 0x1809594a5: sub r10, rdi
    r10 = t458;

    // 0x1809594a8: sub r10, r11
    r10 = t459;

    // 0x1809594b5: add r9, r10
    r9 = t460;

    // 0x1809594bd: add rax, qword ptr [rbp - 0x40]
    rax = t461;

    // 0x1809594c1: add rax, rdi
    rax = t462;

    // 0x1809594c4: add rax, r11
    rax = t463;

    // 0x1809594d1: add rdi, rax
    rdi = t464;

    // 0x1809594d4: add rdi, r9
    rdi = v8827;

    // 0x1809594e9: imul rcx, rax
    rcx = t465;

    // 0x1809594f7: add rax, rcx
    rax = t466;

    // 0x1809594fa: imul rax, rdx
    rax = t467;

    // 0x1809594fe: sub rcx, rax
    rcx = t468;

    // 0x18095950b: add rdi, rcx
    rdi = t469;

    // 0x18095950e: imul rdi, r15
    rdi = t470;

    // 0x180959512: sub rcx, rdi
    rcx = t471;

    // 0x18095951f: add rdx, rcx
    rdx = t472;

    // 0x180959522: imul rdx, rbx
    rdx = t473;

    // 0x180959526: add rsi, rax
    rsi = t474;

    // 0x180959529: add rsi, rdi
    rsi = t475;

    // 0x18095952c: add rsi, rdx
    rsi = t476;

    // 0x180959539: add rax, rsi
    rax = t477;

    // 0x18095953c: add rax, r14
    rax = t478;

    // 0x180959546: pop rbp
    rbp = v6020;

    // 0x1803e2124: mov rsp, r12
    rsp = v8404;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4968;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8285;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8367;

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
    rsi = v8483;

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
    rax = v8572;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e2134: call qword ptr [rax + 0x58]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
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
    *(uint8_t*)0x7fff001fee7f = t486;
    *(uint8_t*)0x7fff001fee7e = t487;
    *(uint8_t*)0x7fff001fee7d = t488;
    *(uint8_t*)0x7fff001fee7c = t489;
    *(uint8_t*)0x7fff001fee7b = t490;
    *(uint8_t*)0x7fff001fee7a = t491;
    *(uint8_t*)0x7fff001fee79 = t492;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001feebf = t500;
    *(uint8_t*)0x7fff001feebe = t501;
    *(uint8_t*)0x7fff001feebd = t502;
    *(uint8_t*)0x7fff001feebc = t503;
    *(uint8_t*)0x7fff001feebb = t504;
    *(uint8_t*)0x7fff001feeba = t505;
    *(uint8_t*)0x7fff001feeb9 = t506;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t507;
    *(uint8_t*)0x7fff001feec6 = t508;
    *(uint8_t*)0x7fff001feec5 = t509;
    *(uint8_t*)0x7fff001feec4 = t510;
    *(uint8_t*)0x7fff001feec3 = t511;
    *(uint8_t*)0x7fff001feec2 = t512;
    *(uint8_t*)0x7fff001feec1 = t513;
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
    *(uint8_t*)0x7fff001feee7 = t514;
    *(uint8_t*)0x7fff001feee6 = t515;
    *(uint8_t*)0x7fff001feee5 = t516;
    *(uint8_t*)0x7fff001feee4 = t517;
    *(uint8_t*)0x7fff001feee3 = t518;
    *(uint8_t*)0x7fff001feee2 = t519;
    *(uint8_t*)0x7fff001feee1 = t520;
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
    *(uint8_t*)0x7fff001feeff = t521;
    *(uint8_t*)0x7fff001feefe = t522;
    *(uint8_t*)0x7fff001feefd = t523;
    *(uint8_t*)0x7fff001feefc = t524;
    *(uint8_t*)0x7fff001feefb = t525;
    *(uint8_t*)0x7fff001feefa = t526;
    *(uint8_t*)0x7fff001feef9 = t527;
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
    *(uint8_t*)0x7fff001fef0f = t528;
    *(uint8_t*)0x7fff001fef0e = t529;
    *(uint8_t*)0x7fff001fef0d = t530;
    *(uint8_t*)0x7fff001fef0c = t531;
    *(uint8_t*)0x7fff001fef0b = t532;
    *(uint8_t*)0x7fff001fef0a = t533;
    *(uint8_t*)0x7fff001fef09 = t534;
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
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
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
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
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
    *(uint8_t*)0x7fff001fef7f = t549;
    *(uint8_t*)0x7fff001fef7e = t550;
    *(uint8_t*)0x7fff001fef7d = t551;
    *(uint8_t*)0x7fff001fef7c = t552;
    *(uint8_t*)0x7fff001fef7b = t553;
    *(uint8_t*)0x7fff001fef7a = t554;
    *(uint8_t*)0x7fff001fef79 = t555;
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
    *(uint8_t*)0x7fff001fefbf = t556;
    *(uint8_t*)0x7fff001fefbe = t557;
    *(uint8_t*)0x7fff001fefbd = t558;
    *(uint8_t*)0x7fff001fefbc = t559;
    *(uint8_t*)0x7fff001fefbb = t560;
    *(uint8_t*)0x7fff001fefba = t561;
    *(uint8_t*)0x7fff001fefb9 = t562;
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

    // 0x1803e214e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18009aa48: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18009aa56: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18009aa6b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180538f5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180538f93: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x12fd3dc61cd4433c;

    // 0x180538fc1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x180538fef: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v2941;

    // 0x180539027: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xea573a61f2a1fd85;

    // 0x18053902e: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3010;

    // 0x180539041: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xea573a61f2a1fd86;

    // 0x18053905a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t563;
    *(uint8_t*)0x7fff001fee16 = t564;
    *(uint8_t*)0x7fff001fee15 = t565;
    *(uint8_t*)0x7fff001fee14 = t566;
    *(uint8_t*)0x7fff001fee13 = t567;
    *(uint8_t*)0x7fff001fee12 = t568;
    *(uint8_t*)0x7fff001fee11 = t569;
    *(uint64_t*)0x7fff001fee10 = v3042;

    // 0x18053906d: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2e = 0x2c;
    *(uint8_t*)0x7fff001fee2d = 0x9a;
    *(uint8_t*)0x7fff001fee2c = 0x55;
    *(uint32_t*)0x7fff001fee2c = 0x32c9a55;

    // 0x18053907f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x1805390a0: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x8acd7b4df7c18448;

    // 0x1805390a7: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x1805390c1: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3223;

    // 0x180539181: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = v3248;

    // 0x1805391f5: cmp r14, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x180539200: and ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x180539205: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t579;
    *(uint8_t*)0x7fff001fed96 = t580;
    *(uint8_t*)0x7fff001fed95 = t581;
    *(uint8_t*)0x7fff001fed94 = t582;
    *(uint8_t*)0x7fff001fed93 = t583;
    *(uint8_t*)0x7fff001fed92 = t584;
    *(uint8_t*)0x7fff001fed91 = t585;
    *(uint64_t*)0x7fff001fed90 = v3599;

    // 0x180539232: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t586;
    *(uint8_t*)0x7fff001fed8e = t587;
    *(uint8_t*)0x7fff001fed8d = t588;
    *(uint8_t*)0x7fff001fed8c = t589;
    *(uint8_t*)0x7fff001fed8b = t590;
    *(uint8_t*)0x7fff001fed8a = t591;
    *(uint8_t*)0x7fff001fed89 = t592;
    *(uint64_t*)0x7fff001fed88 = v3642;

    // 0x1805392e9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x180539343: cmp r12, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x18053936e: movzx ecx, r10b
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x180539372: and r14d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x180539375: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t597;
    *(uint8_t*)0x7fff001fedfe = t598;
    *(uint8_t*)0x7fff001fedfd = t599;
    *(uint8_t*)0x7fff001fedfc = t600;
    *(uint8_t*)0x7fff001fedfb = t601;
    *(uint8_t*)0x7fff001fedfa = t602;
    *(uint8_t*)0x7fff001fedf9 = t603;
    *(uint64_t*)0x7fff001fedf8 = v4024;

    // 0x180539383: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t604;
    *(uint8_t*)0x7fff001fed9e = t605;
    *(uint8_t*)0x7fff001fed9d = t606;
    *(uint8_t*)0x7fff001fed9c = t607;
    *(uint8_t*)0x7fff001fed9b = t608;
    *(uint8_t*)0x7fff001fed9a = t609;
    *(uint8_t*)0x7fff001fed99 = t610;
    *(uint64_t*)0x7fff001fed98 = v4053;

    // 0x1805393c6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4141;

    // 0x1805393d6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4165;

    // 0x1805394b8: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4401;

    // 0x1805394d0: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4202;

    // 0x180539506: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbc4fc5b5208b06a;

    // 0x180539566: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4628;

    // 0x180539589: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4521;

    // 0x180539594: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v4700;

    // 0x1805395db: and r8d, 0x39f0249
    *(bytes<0>*)<sym> = t618;

    // 0x1805395e2: cmp rsi, rdx
    *(bytes<0>*)<sym> = t619;

    // 0x1805395e5: adc eax, 0
    *(bytes<0>*)<sym> = t620;

    // 0x1805395eb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x1805395ee: sbb eax, r8d
    *(bytes<0>*)<sym> = t622;

    // 0x1805395f1: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4626;

    // 0x18053960b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t623;
    *(uint8_t*)0x7fff001fedce = t624;
    *(uint8_t*)0x7fff001fedcd = t625;
    *(uint8_t*)0x7fff001fedcc = t626;
    *(uint8_t*)0x7fff001fedcb = t627;
    *(uint8_t*)0x7fff001fedca = t628;
    *(uint8_t*)0x7fff001fedc9 = t629;
    *(uint64_t*)0x7fff001fedc8 = v4845;

    // 0x180539621: add eax, 0x3cf8124
    *(bytes<0>*)<sym> = t630;

    // 0x180539636: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x180539652: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t631;
    *(uint8_t*)0x7fff001fedc6 = t632;
    *(uint8_t*)0x7fff001fedc5 = t633;
    *(uint8_t*)0x7fff001fedc4 = t634;
    *(uint8_t*)0x7fff001fedc3 = t601;
    *(uint8_t*)0x7fff001fedc2 = t602;
    *(uint8_t*)0x7fff001fedc1 = t603;
    *(uint64_t*)0x7fff001fedc0 = v4937;

    // 0x18053966d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t601;
    *(uint8_t*)0x7fff001fee1a = t602;
    *(uint8_t*)0x7fff001fee19 = t603;
    *(uint64_t*)0x7fff001fee18 = v4986;

    // 0x180539674: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t639;
    *(uint8_t*)0x7fff001fedde = t640;
    *(uint8_t*)0x7fff001feddd = t641;
    *(uint8_t*)0x7fff001feddc = t642;
    *(uint8_t*)0x7fff001feddb = t643;
    *(uint8_t*)0x7fff001fedda = t644;
    *(uint8_t*)0x7fff001fedd9 = t645;
    *(uint64_t*)0x7fff001fedd8 = v5004;

    // 0x18053968a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5044;

    // 0x180539693: mov eax, r12d
    *(bytes<0>*)<sym> = t646;

    // 0x180539696: and eax, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x180539698: add eax, eax
    *(bytes<0>*)<sym> = t648;

    // 0x18053969a: lea r15d, [r12 + rcx]
    *(bytes<0>*)<sym> = t649;

    // 0x1805396a4: and r15d, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x1805396a7: neg eax
    *(bytes<0>*)<sym> = t651;

    // 0x1805396a9: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t652;

    // 0x1805396ad: add edi, 0x18626a
    *(bytes<0>*)<sym> = t653;

    // 0x1805396b3: and edi, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x1805396c4: and r10d, 0x2fb314
    *(bytes<0>*)<sym> = t655;

    // 0x1805396ce: cmp r15d, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x1805396d7: cmp edi, r15d
    *(bytes<0>*)<sym> = t657;

    // 0x1805396de: add eax, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x1805396e6: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x1805396f3: and edx, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x1805396f6: sub r15d, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x1805396f9: sub r15d, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1805396fc: and r9d, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x180539711: and r12d, 0xeee79
    *(bytes<0>*)<sym> = t664;

    // 0x18053971a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t665;

    // 0x180539722: and ecx, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x180539727: cmp edx, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x18053972d: or eax, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x180539731: cmp r9d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x180539766: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v5349;

    // 0x18053976a: mov qword ptr [r13 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t677;
    *(uint8_t*)0x7fff001fee7e = t678;
    *(uint8_t*)0x7fff001fee7d = t679;
    *(uint8_t*)0x7fff001fee7c = t680;
    *(uint8_t*)0x7fff001fee7b = t681;
    *(uint8_t*)0x7fff001fee7a = t682;
    *(uint8_t*)0x7fff001fee79 = t683;
    *(uint64_t*)0x7fff001fee78 = v4968;

    // 0x180539771: or r10d, esi
    *(bytes<0>*)<sym> = t684;

    // 0x180539774: neg r10d
    *(bytes<0>*)<sym> = t685;

    // 0x180539779: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t686;

    // 0x180539783: and edx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x180539785: or edx, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x180539787: add edx, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x18053978a: add eax, r15d
    *(bytes<0>*)<sym> = t690;

    // 0x18053978d: sub eax, edx
    *(bytes<0>*)<sym> = t691;

    // 0x18053979c: add eax, 0x7773c
    *(bytes<0>*)<sym> = t692;

    // 0x1805397c0: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t693;
    *(uint8_t*)0x7fff001feebe = t694;
    *(uint8_t*)0x7fff001feebd = t695;
    *(uint8_t*)0x7fff001feebc = t696;
    *(uint8_t*)0x7fff001feebb = t697;
    *(uint8_t*)0x7fff001feeba = t698;
    *(uint8_t*)0x7fff001feeb9 = t699;
    *(uint64_t*)0x7fff001feeb8 = v5518;

    // 0x1805397f2: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t700;
    *(uint8_t*)0x7fff001feec6 = t701;
    *(uint8_t*)0x7fff001feec5 = t702;
    *(uint8_t*)0x7fff001feec4 = t703;
    *(uint8_t*)0x7fff001feec3 = t704;
    *(uint8_t*)0x7fff001feec2 = t705;
    *(uint8_t*)0x7fff001feec1 = t706;
    *(uint64_t*)0x7fff001feec0 = v5603;

    // 0x180539837: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t707;
    *(uint8_t*)0x7fff001fef66 = t708;
    *(uint8_t*)0x7fff001fef65 = t709;
    *(uint8_t*)0x7fff001fef64 = t710;
    *(uint8_t*)0x7fff001fef63 = t711;
    *(uint8_t*)0x7fff001fef62 = t712;
    *(uint8_t*)0x7fff001fef61 = t713;
    *(uint64_t*)0x7fff001fef60 = v5682;

    // 0x180539867: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5744;

    // 0x1805398ad: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t714;
    *(uint8_t*)0x7fff001fefde = t715;
    *(uint8_t*)0x7fff001fefdd = t716;
    *(uint8_t*)0x7fff001fefdc = t717;
    *(uint8_t*)0x7fff001fefdb = t718;
    *(uint8_t*)0x7fff001fefda = t719;
    *(uint8_t*)0x7fff001fefd9 = t720;
    *(uint64_t*)0x7fff001fefd8 = v5809;

    // 0x180958b76: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v6020;

    // 0x180958b85: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t728;
    *(uint8_t*)0x7fff001fedf6 = t729;
    *(uint8_t*)0x7fff001fedf5 = t730;
    *(uint8_t*)0x7fff001fedf4 = t731;
    *(uint8_t*)0x7fff001fedf3 = t732;
    *(uint8_t*)0x7fff001fedf2 = t733;
    *(uint8_t*)0x7fff001fedf1 = t734;
    *(uint64_t*)0x7fff001fedf0 = v6047;

    // 0x180958b93: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v6062;

    // 0x180958b9f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t735;
    *(uint8_t*)0x7fff001fed9e = t736;
    *(uint8_t*)0x7fff001fed9d = t737;
    *(uint8_t*)0x7fff001fed9c = t738;
    *(uint8_t*)0x7fff001fed9b = t739;
    *(uint8_t*)0x7fff001fed9a = t740;
    *(uint8_t*)0x7fff001fed99 = t741;
    *(uint64_t*)0x7fff001fed98 = v6075;

    // 0x180958bae: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t742;
    *(uint8_t*)0x7fff001fed86 = t743;
    *(uint8_t*)0x7fff001fed85 = t744;
    *(uint8_t*)0x7fff001fed84 = t745;
    *(uint8_t*)0x7fff001fed83 = t746;
    *(uint8_t*)0x7fff001fed82 = t747;
    *(uint8_t*)0x7fff001fed81 = t748;
    *(uint64_t*)0x7fff001fed80 = v6088;

    // 0x180958bd4: cmp r13, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x180958bdb: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t750;
    *(uint8_t*)0x7fff001fee2f = t750;

    // 0x180958beb: cmp r13, rcx
    *(bytes<0>*)<sym> = t751;

    // 0x180958c48: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t752;
    *(uint8_t*)0x7fff001fedb6 = t753;
    *(uint8_t*)0x7fff001fedb5 = t754;
    *(uint8_t*)0x7fff001fedb4 = t755;
    *(uint8_t*)0x7fff001fedb3 = t756;
    *(uint8_t*)0x7fff001fedb2 = t757;
    *(uint8_t*)0x7fff001fedb1 = t758;
    *(uint64_t*)0x7fff001fedb0 = v6212;

    // 0x180958c64: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6229;

    // 0x180958c72: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed77 = t759;
    *(uint8_t*)0x7fff001fed76 = t760;
    *(uint8_t*)0x7fff001fed75 = t761;
    *(uint8_t*)0x7fff001fed74 = t762;
    *(uint8_t*)0x7fff001fed73 = t763;
    *(uint8_t*)0x7fff001fed72 = t764;
    *(uint8_t*)0x7fff001fed71 = t765;
    *(uint64_t*)0x7fff001fed70 = v6202;

    // 0x180958c80: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t766;
    *(uint8_t*)0x7fff001fed8e = t767;
    *(uint8_t*)0x7fff001fed8d = t768;
    *(uint8_t*)0x7fff001fed8c = t769;
    *(uint8_t*)0x7fff001fed8b = t770;
    *(uint8_t*)0x7fff001fed8a = t771;
    *(uint8_t*)0x7fff001fed89 = t772;
    *(uint64_t*)0x7fff001fed88 = v6225;

    // 0x180958c8e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t773;
    *(uint8_t*)0x7fff001fed96 = t774;
    *(uint8_t*)0x7fff001fed95 = t775;
    *(uint8_t*)0x7fff001fed94 = t776;
    *(uint8_t*)0x7fff001fed93 = t777;
    *(uint8_t*)0x7fff001fed92 = t778;
    *(uint8_t*)0x7fff001fed91 = t779;
    *(uint64_t*)0x7fff001fed90 = v6268;

    // 0x180958cb3: cmp r13, r8
    *(bytes<0>*)<sym> = t780;

    // 0x180958cbe: mov ebx, r11d
    *(bytes<0>*)<sym> = t781;

    // 0x180958cc4: movzx r8d, bl
    *(bytes<0>*)<sym> = t782;
    *(bytes<0>*)<sym> = t783;

    // 0x180958cd0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6335;

    // 0x180958d03: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t784;
    *(uint8_t*)0x7fff001feda6 = t785;
    *(uint8_t*)0x7fff001feda5 = t786;
    *(uint8_t*)0x7fff001feda4 = t787;
    *(uint8_t*)0x7fff001feda3 = t788;
    *(uint8_t*)0x7fff001feda2 = t789;
    *(uint8_t*)0x7fff001feda1 = t790;
    *(uint64_t*)0x7fff001feda0 = v6396;

    // 0x180958e05: cmp r11, rcx
    *(bytes<0>*)<sym> = t791;

    // 0x180958e0c: and esi, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x180958eb6: mov r8d, r13d
    *(bytes<0>*)<sym> = t793;

    // 0x180958eb9: and r8d, edi
    *(bytes<0>*)<sym> = t794;

    // 0x180958ebc: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t795;
    *(uint8_t*)0x7fff001fee06 = t796;
    *(uint8_t*)0x7fff001fee05 = t797;
    *(uint8_t*)0x7fff001fee04 = t798;
    *(uint8_t*)0x7fff001fee03 = t799;
    *(uint8_t*)0x7fff001fee02 = t800;
    *(uint8_t*)0x7fff001fee01 = t801;
    *(uint64_t*)0x7fff001fee00 = v6916;

    // 0x180958edb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t802;
    *(uint8_t*)0x7fff001fedc6 = t803;
    *(uint8_t*)0x7fff001fedc5 = t804;
    *(uint8_t*)0x7fff001fedc4 = t805;
    *(uint8_t*)0x7fff001fedc3 = t806;
    *(uint8_t*)0x7fff001fedc2 = t807;
    *(uint8_t*)0x7fff001fedc1 = t808;
    *(uint64_t*)0x7fff001fedc0 = v6956;

    // 0x180958f24: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t809;
    *(uint8_t*)0x7fff001fedce = t810;
    *(uint8_t*)0x7fff001fedcd = t811;
    *(uint8_t*)0x7fff001fedcc = t812;
    *(uint8_t*)0x7fff001fedcb = t813;
    *(uint8_t*)0x7fff001fedca = t814;
    *(uint8_t*)0x7fff001fedc9 = t815;
    *(uint64_t*)0x7fff001fedc8 = v7050;

    // 0x180958f46: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6010;

    // 0x180958f54: movzx ecx, dil
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x180958f58: and r9d, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x180958f5b: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t819;
    *(uint8_t*)0x7fff001fedde = t820;
    *(uint8_t*)0x7fff001feddd = t821;
    *(uint8_t*)0x7fff001feddc = t822;
    *(uint8_t*)0x7fff001feddb = t823;
    *(uint8_t*)0x7fff001fedda = t824;
    *(uint8_t*)0x7fff001fedd9 = t825;
    *(uint64_t*)0x7fff001fedd8 = v7126;

    // 0x180958f69: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t826;
    *(uint8_t*)0x7fff001fedbe = t827;
    *(uint8_t*)0x7fff001fedbd = t828;
    *(uint8_t*)0x7fff001fedbc = t829;
    *(uint8_t*)0x7fff001fedbb = t830;
    *(uint8_t*)0x7fff001fedba = t831;
    *(uint8_t*)0x7fff001fedb9 = t832;
    *(uint64_t*)0x7fff001fedb8 = v7155;

    // 0x180959032: mov ebx, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x180959048: movzx edi, bl
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x18095904b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t836;
    *(uint8_t*)0x7fff001fee0e = t837;
    *(uint8_t*)0x7fff001fee0d = t838;
    *(uint8_t*)0x7fff001fee0c = t839;
    *(uint8_t*)0x7fff001fee0b = t840;
    *(uint8_t*)0x7fff001fee0a = t841;
    *(uint8_t*)0x7fff001fee09 = t842;
    *(uint64_t*)0x7fff001fee08 = v7424;

    // 0x180959056: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t843;
    *(uint8_t*)0x7fff001fee26 = t844;
    *(uint8_t*)0x7fff001fee25 = t845;
    *(uint8_t*)0x7fff001fee24 = t846;
    *(uint8_t*)0x7fff001fee23 = t847;
    *(uint8_t*)0x7fff001fee22 = t848;
    *(uint8_t*)0x7fff001fee21 = t849;
    *(uint64_t*)0x7fff001fee20 = v7437;

    // 0x18095909c: cmp r8, rcx
    *(bytes<0>*)<sym> = t850;

    // 0x1809590a8: movzx ecx, bl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x1809590ab: and esi, ecx
    *(bytes<0>*)<sym> = t853;

    // 0x1809590b0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t854;
    *(uint8_t*)0x7fff001fee1e = t855;
    *(uint8_t*)0x7fff001fee1d = t856;
    *(uint8_t*)0x7fff001fee1c = t857;
    *(uint8_t*)0x7fff001fee1b = t858;
    *(uint8_t*)0x7fff001fee1a = t859;
    *(uint8_t*)0x7fff001fee19 = t860;
    *(uint64_t*)0x7fff001fee18 = v7547;

    // 0x180959104: cmp r10, rax
    *(bytes<0>*)<sym> = t861;

    // 0x180959107: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t862;
    *(uint8_t*)0x7fff001fedee = t863;
    *(uint8_t*)0x7fff001feded = t864;
    *(uint8_t*)0x7fff001fedec = t865;
    *(uint8_t*)0x7fff001fedeb = t866;
    *(uint8_t*)0x7fff001fedea = t867;
    *(uint8_t*)0x7fff001fede9 = t868;
    *(uint64_t*)0x7fff001fede8 = v7403;

    // 0x1809591b7: mov r14d, r10d
    *(bytes<0>*)<sym> = t869;

    // 0x1809591d5: movzx eax, r14b
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x1809591d9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t872;
    *(uint8_t*)0x7fff001fee16 = t873;
    *(uint8_t*)0x7fff001fee15 = t874;
    *(uint8_t*)0x7fff001fee14 = t875;
    *(uint8_t*)0x7fff001fee13 = t876;
    *(uint8_t*)0x7fff001fee12 = t877;
    *(uint8_t*)0x7fff001fee11 = t878;
    *(uint64_t*)0x7fff001fee10 = v7899;

    // 0x180959228: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd4182b9020adcea8;

    // 0x18095929b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8055;

    // 0x1809592e9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t879;
    *(uint8_t*)0x7fff001fee26 = t880;
    *(uint8_t*)0x7fff001fee25 = t881;
    *(uint8_t*)0x7fff001fee24 = t882;
    *(uint8_t*)0x7fff001fee23 = t876;
    *(uint8_t*)0x7fff001fee22 = t877;
    *(uint8_t*)0x7fff001fee21 = t878;
    *(uint64_t*)0x7fff001fee20 = v8246;

    // 0x180959344: mov ebx, r8d
    *(bytes<0>*)<sym> = t883;

    // 0x180959367: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t884;
    *(uint8_t*)0x7fff001fee46 = t885;
    *(uint8_t*)0x7fff001fee45 = t886;
    *(uint8_t*)0x7fff001fee44 = t887;
    *(uint8_t*)0x7fff001fee43 = t888;
    *(uint8_t*)0x7fff001fee42 = t889;
    *(uint8_t*)0x7fff001fee41 = t890;
    *(uint64_t*)0x7fff001fee40 = v8165;

    // 0x18095936b: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t891;
    *(uint8_t*)0x7fff001feebe = t892;
    *(uint8_t*)0x7fff001feebd = t893;
    *(uint8_t*)0x7fff001feebc = t894;
    *(uint8_t*)0x7fff001feebb = t895;
    *(uint8_t*)0x7fff001feeba = t896;
    *(uint8_t*)0x7fff001feeb9 = t897;
    *(uint64_t*)0x7fff001feeb8 = v8285;

    // 0x180959370: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t898;
    *(uint8_t*)0x7fff001feec6 = t899;
    *(uint8_t*)0x7fff001feec5 = t900;
    *(uint8_t*)0x7fff001feec4 = t901;
    *(uint8_t*)0x7fff001feec3 = t902;
    *(uint8_t*)0x7fff001feec2 = t903;
    *(uint8_t*)0x7fff001feec1 = t904;
    *(uint64_t*)0x7fff001feec0 = v8367;

    // 0x180959397: movzx esi, sil
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x1809593a9: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t907;
    *(uint8_t*)0x7fff001fef66 = t908;
    *(uint8_t*)0x7fff001fef65 = t909;
    *(uint8_t*)0x7fff001fef64 = t910;
    *(uint8_t*)0x7fff001fef63 = t911;
    *(uint8_t*)0x7fff001fef62 = t912;
    *(uint8_t*)0x7fff001fef61 = t913;
    *(uint64_t*)0x7fff001fef60 = v8483;

    // 0x1809593e8: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8572;

    // 0x180959433: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t914;
    *(uint8_t*)0x7fff001fefde = t915;
    *(uint8_t*)0x7fff001fefdd = t916;
    *(uint8_t*)0x7fff001fefdc = t917;
    *(uint8_t*)0x7fff001fefdb = t918;
    *(uint8_t*)0x7fff001fefda = t919;
    *(uint8_t*)0x7fff001fefd9 = t920;
    *(uint64_t*)0x7fff001fefd8 = v8640;

    // 0x1809594d7: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t921;
    *(uint8_t*)0x7fff001fefe6 = t922;
    *(uint8_t*)0x7fff001fefe5 = t923;
    *(uint8_t*)0x7fff001fefe4 = t924;
    *(uint8_t*)0x7fff001fefe3 = t925;
    *(uint8_t*)0x7fff001fefe2 = t926;
    *(uint8_t*)0x7fff001fefe1 = t927;
    *(uint64_t*)0x7fff001fefe0 = v8835;

    // 0x1803e2127: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1803e212c;

    // 0x1803e2134: call qword ptr [rax + 0x58]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1803e2137;

    // 0x153e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

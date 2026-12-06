# Devirtualized pseudocode — chain bdll_1803f5729

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5729` |
| seed | `0xe5a8e89269e9f007` |
| insns_emulated | `3955` |
| expected_insns | `1240` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf32329dcba0a3414` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6864 |
| stmts after lifting | 2878 |
| constant-only writes before fold | 1249 |
| constant-only writes after fold  | 1249 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 871 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xa0ca21f23ca6e739
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0xf32329dcba0a3416
```

## CSE common sub-expressions

```
    t1 = (v2968 ^ v2964)
    t2 = (v2970 * v2964)
    t3 = (v2981 >> 0x3c)
    t4 = (v2990 >> 0x20)
    t5 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
    t6 = (v3008 ^ v3006)
    t7 = (v3012 * v3006)
    t8 = (v3023 >> 0x3c)
    t9 = (v3032 >> 0x20)
   t10 = (v3034 >> (zext<64>(extract<7:0>(v3025)) & 0x3f))
   t11 = (v2999 ^ v2977)
   t12 = (v3048 * v2964)
   t13 = (v3041 ^ v3019)
   t14 = (v3059 * v3006)
   t15 = (v3055 ^ v3066)
   t16 = (v3077 + v3070)
   t17 = (v3089 ^ v3087)
   t18 = (v3091 * v3087)
   t19 = (v3102 >> 0x3c)
   t20 = (v3111 >> 0x20)
   t21 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t22 = (v3120 ^ v3098)
   t23 = (v3127 * v3087)
   t24 = (v3134 ^ v3066)
   t25 = (v3145 ^ v3138)
   t26 = (v3156 ^ v3154)
   t27 = (v3169 * v3154)
   t28 = (v3180 >> 0x3c)
   t29 = (v3189 >> 0x20)
   t30 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t31 = (v3198 ^ v3176)
   t32 = (v3205 * v3154)
   t33 = (v3212 ^ v3066)
   t34 = (v3223 ^ v3216)
   t35 = (v3225 | v3147)
   t36 = concat(0x0, ((v3244 == 1) ? 0x1 : 0x0))
   t37 = (v3250 ^ v3248)
   t38 = (v3252 * v3248)
   t39 = (v3263 >> 0x3c)
   t40 = (v3272 >> 0x20)
   t41 = (v3274 >> (zext<64>(extract<7:0>(v3265)) & 0x3f))
   t42 = (v3281 ^ v3259)
   t43 = (v3288 * v3248)
   t44 = (v3297 ^ v3066)
   t45 = concat(0x0, ((v3316 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3322)
   t47 = (v3345 ^ v3343)
   t48 = (v3347 * v3343)
   t49 = (v3358 >> 0x3c)
   t50 = (v3367 >> 0x20)
   t51 = (v3369 >> (zext<64>(extract<7:0>(v3360)) & 0x3f))
   t52 = (v3376 ^ v3354)
   t53 = (v3392 ^ v3390)
   t54 = (v3394 * v3390)
   t55 = (v3405 >> 0x3c)
   t56 = (v3414 >> 0x20)
   t57 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t58 = (v3383 * v3343)
   t59 = (v3423 ^ v3401)
   t60 = (v3434 * v3390)
   t61 = (v3441 ^ v3430)
   t62 = (v3454 ^ v3452)
   t63 = (v3458 * v3452)
   t64 = (v3469 >> 0x3c)
   t65 = (v3478 >> 0x20)
   t66 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t67 = (v3494 ^ v3445)
   t68 = (v3487 ^ v3465)
   t69 = (v3503 * v3452)
   t70 = (v3510 ^ v3430)
   t71 = (v3521 ^ v3514)
   t72 = (v3079 * v3330)
   t73 = (v3554 - v3530)
   t74 = (v3523 | v3496)
   t75 = concat(extract<63:8>(v3295), ((v3573 == 1) ? 0x1 : 0x0))
   t76 = (v3579 ^ v3577)
   t77 = (v3592 * v3577)
   t78 = (v3603 >> 0x3c)
   t79 = (v3612 >> 0x20)
   t80 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t81 = (v3621 ^ v3599)
   t82 = (v3628 * v3577)
   t83 = concat(0x0, (0x1 & ((v3573 == 1) ? 0x1 : 0x0)))
   t84 = (v3635 ^ v3430)
   t85 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3668)
   t87 = zext<?>(v3671)
   t88 = (v3694 ^ v3692)
   t89 = (v3696 * v3692)
   t90 = (v3707 >> 0x3c)
   t91 = (v3716 >> 0x20)
   t92 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t93 = (v3725 ^ v3703)
   t94 = (v3732 * v3692)
   t95 = (v3739 ^ v3430)
   t96 = (v3564 + v3530)
   t97 = (v3769 - v3761)
   t98 = (v3779 + v3771)
   t99 = (v3781 * v3679)
  t100 = (v3793 + v3761)
  t101 = (v4033 - v3822)
  t102 = (v4221 - v3822)
  t103 = (v4257 + v4236)
  t104 = concat(extract<63:8>(v3330), 0x0)
  t105 = (v4565 - v4557)
  t106 = (v4765 - v3822)
  t107 = (v4799 + v4791)
  t108 = (v4557 + v4345)
  t109 = (v4825 + v4817)
  t110 = (v4880 - v4882)
  t111 = (v4892 | v4894)
  t112 = (v4905 | v4896)
  t113 = (v4884 * v4919)
  t114 = (v4926 + v4882)
  t115 = -(v4882)
  t116 = (v4951 * v4919)
  t117 = (v4959 + v4882)
  t118 = (v4949 - v4384)
  t119 = (v4971 * v4919)
  t120 = (v4979 + v4384)
  t121 = zext<?>(v5002)
  t122 = (v4384 - v5003)
  t123 = (v5005 * v4919)
  t124 = (v5013 + v5003)
  t125 = (v5047 - v5040)
  t126 = (v5057 + v5049)
  t127 = (v5059 * v4919)
  t128 = (v5073 + v5067)
  t129 = (v5147 + v3743)
  t130 = (v5149 * v4894)
  t131 = (v5161 - v5157)
  t132 = (v4758 - v5157)
  t133 = (v5191 + v5183)
  t134 = (v5249 + v5157)
  t135 = (v5275 + v5273)
  t136 = (v5313 * v4896)
  t137 = (v5321 * v4896)
  t138 = (v5333 + v5329)
  t139 = (v5357 + v5355)
  t140 = (v5315 + v5245)
  t141 = (v5395 + v5387)
  t142 = (v5397 + v4839)
  t143 = zext<?>(v5458)
  t144 = zext<?>(v5573)
  t145 = zext<?>(v5726)
  t146 = zext<?>(v5765)
  t147 = zext<?>(v5842)
  t148 = zext<?>(v5881)
  t149 = zext<?>(v5920)
  t150 = zext<?>(v6035)
  t151 = zext<?>(v6150)
  t152 = zext<?>(v6189)
  t153 = zext<?>(v6342)
  t154 = (v6478 + v6476)
  t155 = (v6499 + v6476)
  t156 = (v6480 + 0x17fffb669)
  t157 = (v6528 + v6520)
  t158 = (v6568 ^ v6566)
  t159 = concat(0x0, (((~(v6588) & ~(v6592)) == 1) ? 0x1 : 0x0))
  t160 = (v6606 - v6570)
  t161 = (v6616 + v6608)
  t162 = (v6618 * v6594)
  t163 = (v6570 + v6564)
  t164 = (v6630 + v6626)
  t165 = (v6646 ^ v6566)
  t166 = (v6655 + v6648)
  t167 = (v6676 ^ v6566)
  t168 = (v6598 - v6678)
  t169 = (v6693 + v6685)
  t170 = (v6695 * v6594)
  t171 = (v6678 + v6564)
  t172 = (v6707 + v6703)
  t173 = (v6738 ^ v6734)
  t174 = (v6740 * v6734)
  t175 = (v6751 >> 0x3c)
  t176 = (v6760 >> 0x20)
  t177 = (v6762 >> (zext<64>(extract<7:0>(v6753)) & 0x3f))
  t178 = (v6778 ^ v6776)
  t179 = (v6782 * v6776)
  t180 = (v6793 >> 0x3c)
  t181 = (v6802 >> 0x20)
  t182 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t183 = (v6769 ^ v6747)
  t184 = (v6818 * v6734)
  t185 = (v6811 ^ v6789)
  t186 = (v6829 * v6776)
  t187 = (v6825 ^ v6836)
  t188 = (v6847 + v6840)
  t189 = (v6859 ^ v6857)
  t190 = (v6861 * v6857)
  t191 = (v6872 >> 0x3c)
  t192 = (v6881 >> 0x20)
  t193 = (v6883 >> (zext<64>(extract<7:0>(v6874)) & 0x3f))
  t194 = (v6890 ^ v6868)
  t195 = (v6897 * v6857)
  t196 = (v6904 ^ v6836)
  t197 = (v6915 ^ v6908)
  t198 = (v6926 ^ v6924)
  t199 = (v6939 * v6924)
  t200 = (v6950 >> 0x3c)
  t201 = (v6959 >> 0x20)
  t202 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
  t203 = (v6968 ^ v6946)
  t204 = (v6975 * v6924)
  t205 = (v6982 ^ v6836)
  t206 = (v6993 ^ v6986)
  t207 = (v6995 | v6917)
  t208 = concat(0x0, ((v7014 == 1) ? 0x1 : 0x0))
  t209 = (v7020 ^ v7018)
  t210 = (v7022 * v7018)
  t211 = (v7033 >> 0x3c)
  t212 = (v7042 >> 0x20)
  t213 = (v7044 >> (zext<64>(extract<7:0>(v7035)) & 0x3f))
  t214 = (v7051 ^ v7029)
  t215 = (v7058 * v7018)
  t216 = (v7067 ^ v6836)
  t217 = concat(0x0, ((v7086 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7092)
  t219 = (v7115 ^ v7113)
  t220 = (v7117 * v7113)
  t221 = (v7128 >> 0x3c)
  t222 = (v7137 >> 0x20)
  t223 = (v7139 >> (zext<64>(extract<7:0>(v7130)) & 0x3f))
  t224 = (v7146 ^ v7124)
  t225 = (v7162 ^ v7160)
  t226 = (v7164 * v7160)
  t227 = (v7175 >> 0x3c)
  t228 = (v7184 >> 0x20)
  t229 = (v7186 >> (zext<64>(extract<7:0>(v7177)) & 0x3f))
  t230 = (v7153 * v7113)
  t231 = (v7193 ^ v7171)
  t232 = (v7204 * v7160)
  t233 = (v7211 ^ v7200)
  t234 = (v7224 ^ v7222)
  t235 = (v7228 * v7222)
  t236 = (v7239 >> 0x3c)
  t237 = (v7248 >> 0x20)
  t238 = (v7250 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t239 = (v7264 ^ v7215)
  t240 = (v7257 ^ v7235)
  t241 = (v7273 * v7222)
  t242 = (v7280 ^ v7200)
  t243 = (v7291 ^ v7284)
  t244 = (v6849 * v7100)
  t245 = zext<?>(v7304)
  t246 = zext<?>(v7307)
  t247 = (v7326 - v7300)
  t248 = (v7328 * v7308)
  t249 = (v7293 | v7266)
  t250 = concat(extract<63:8>(v7065), ((v7345 == 1) ? 0x1 : 0x0))
  t251 = (v7351 ^ v7349)
  t252 = (v7364 * v7349)
  t253 = (v7375 >> 0x3c)
  t254 = (v7384 >> 0x20)
  t255 = (v7386 >> (zext<64>(extract<7:0>(v7377)) & 0x3f))
  t256 = (v7393 ^ v7371)
  t257 = (v7400 * v7349)
  t258 = concat(0x0, ((((~(v6588) & ~(v6592)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0)))
  t259 = (v7407 ^ v7200)
  t260 = concat(0x0, ((v7433 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v7440)
  t262 = zext<?>(v7443)
  t263 = (v7466 ^ v7464)
  t264 = (v7468 * v7464)
  t265 = (v7479 >> 0x3c)
  t266 = (v7488 >> 0x20)
  t267 = (v7490 >> (zext<64>(extract<7:0>(v7481)) & 0x3f))
  t268 = (v7497 ^ v7475)
  t269 = (v7504 * v7464)
  t270 = (v7511 ^ v7200)
  t271 = (v7336 + v7300)
  t272 = (v7541 - v7533)
  t273 = (v7551 + v7543)
  t274 = (v7553 * v7451)
  t275 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t276 = (v7565 + v7533)
  t277 = (v7600 ^ v7598)
  t278 = (v7602 * v7598)
  t279 = (v7613 >> 0x3c)
  t280 = (v7622 >> 0x20)
  t281 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t282 = (v7640 ^ v7638)
  t283 = (v7642 * v7638)
  t284 = (v7653 >> 0x3c)
  t285 = (v7662 >> 0x20)
  t286 = (v7664 >> (zext<64>(extract<7:0>(v7655)) & 0x3f))
  t287 = (v7631 ^ v7609)
  t288 = (v7678 * v7598)
  t289 = (v7671 ^ v7649)
  t290 = (v7689 * v7638)
  t291 = (v7696 ^ v7685)
  t292 = (v7707 ^ v7700)
  t293 = (v7718 ^ v7716)
  t294 = (v7720 * v7716)
  t295 = (v7731 >> 0x3c)
  t296 = (v7740 >> 0x20)
  t297 = (v7742 >> (zext<64>(extract<7:0>(v7733)) & 0x3f))
  t298 = (v7749 ^ v7727)
  t299 = (v7756 * v7716)
  t300 = (v7763 ^ v7685)
  t301 = (v7774 ^ v7767)
  t302 = zext<?>(v7783)
  t303 = zext<?>(v7786)
  t304 = zext<?>(v7795)
  t305 = (v7809 - v7594)
  t306 = (v7811 * v7796)
  t307 = (v7776 | v7709)
  t308 = concat(extract<63:8>(v7709), ((v7841 == 1) ? 0x1 : 0x0))
  t309 = (v7847 ^ v7845)
  t310 = (v7849 * v7845)
  t311 = (v7860 >> 0x3c)
  t312 = (v7869 >> 0x20)
  t313 = (v7871 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t314 = (v7878 ^ v7856)
  t315 = (v7885 * v7845)
  t316 = concat(0x0, ((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)))
  t317 = (v7892 ^ v7685)
  t318 = concat(0x0, ((v7918 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v7925)
  t320 = zext<?>(v7928)
  t321 = (v7951 ^ v7949)
  t322 = (v7953 * v7949)
  t323 = (v7964 >> 0x3c)
  t324 = (v7973 >> 0x20)
  t325 = (v7975 >> (zext<64>(extract<7:0>(v7966)) & 0x3f))
  t326 = (v7982 ^ v7960)
  t327 = (v7989 * v7949)
  t328 = (v7996 ^ v7685)
  t329 = (v8000 - v7594)
  t330 = (v8007 - v7834)
  t331 = (v8036 + v8015)
  t332 = (v8038 * v7936)
  t333 = concat(extract<63:8>(v7100), (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0))
  t334 = (v8075 ^ v8073)
  t335 = (v8077 * v8073)
  t336 = (v8088 >> 0x3c)
  t337 = (v8097 >> 0x20)
  t338 = (v8099 >> (zext<64>(extract<7:0>(v8090)) & 0x3f))
  t339 = (v8106 ^ v8084)
  t340 = (v8180 * v8073)
  t341 = (v8193 ^ v8191)
  t342 = (v8195 * v8191)
  t343 = (v8206 >> 0x3c)
  t344 = (v8215 >> 0x20)
  t345 = (v8217 >> (zext<64>(extract<7:0>(v8208)) & 0x3f))
  t346 = (v8224 ^ v8202)
  t347 = (v8231 * v8191)
  t348 = (v8238 ^ v8187)
  t349 = (v8251 ^ v8249)
  t350 = (v8253 * v8249)
  t351 = (v8264 >> 0x3c)
  t352 = (v8273 >> 0x20)
  t353 = (v8275 >> (zext<64>(extract<7:0>(v8266)) & 0x3f))
  t354 = (v8289 ^ v8242)
  t355 = (v8282 ^ v8260)
  t356 = (v8298 * v8249)
  t357 = (v8305 ^ v8187)
  t358 = (v8316 ^ v8309)
  t359 = zext<?>(v8325)
  t360 = concat(extract<63:8>(v8326), (extract<7:0>(v6566) & (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0)))
  t361 = (v8023 + v8046)
  t362 = (v8335 + v7594)
  t363 = (v8345 - v8337)
  t364 = zext<?>(v8356)
  t365 = (v8347 * v8357)
  t366 = (v8318 | v8291)
  t367 = concat(extract<63:8>(v8374), ((v8379 == 1) ? 0x1 : 0x0))
  t368 = (v8385 ^ v8383)
  t369 = (v8387 * v8383)
  t370 = (v8398 >> 0x3c)
  t371 = (v8407 >> 0x20)
  t372 = (v8409 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t373 = (v8416 ^ v8394)
  t374 = (v8436 * v8383)
  t375 = concat(extract<63:8>(v8374), (((v8379 == 1) ? 0x1 : 0x0) & (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0)))
  t376 = (v8443 ^ v8187)
  t377 = concat(0x0, ((v8476 == 1) ? 0x1 : 0x0))
  t378 = zext<?>(v8481)
  t379 = zext<?>(v8484)
  t380 = (v8494 ^ v8492)
  t381 = (v8496 * v8492)
  t382 = (v8507 >> 0x3c)
  t383 = (v8516 >> 0x20)
  t384 = (v8518 >> (zext<64>(extract<7:0>(v8509)) & 0x3f))
  t385 = (v8525 ^ v8503)
  t386 = (v8532 * v8492)
  t387 = (v8539 ^ v8187)
  t388 = (v8550 - v7594)
  t389 = (v8552 - v7834)
  t390 = (v8560 - v8046)
  t391 = (v8568 - v8370)
  t392 = (v8584 + v8576)
  t393 = (v8337 + v8124)
  t394 = (v8594 + v8370)
  t395 = (v8610 + v8602)
  t396 = (v8586 * v8485)
  t397 = (v8612 + v8620)
  t398 = (v8632 | v8634)
  t399 = (v8636 | v7093)
  t400 = (v8665 - v8667)
  t401 = (v8677 | v8679)
  t402 = (v8643 | v8688)
  t403 = (v8690 | v8681)
  t404 = (v8697 | v8485)
  t405 = (v8669 * v8704)
  t406 = (v8711 + v8667)
  t407 = (v7596 - v8667)
  t408 = (v8736 * v8704)
  t409 = (v8744 + v8667)
  t410 = (v8734 - v8163)
  t411 = (v8756 * v8704)
  t412 = (v8764 + v8163)
  t413 = zext<?>(v8787)
  t414 = (v8163 - v8788)
  t415 = (v8790 * v8704)
  t416 = (v8798 + v8788)
  t417 = (v8821 ^ v8823)
  t418 = (v8832 - v8825)
  t419 = (v8842 + v8834)
  t420 = (v8844 * v8704)
  t421 = (v8856 + v8825)
  t422 = (v8858 + v8852)
  t423 = (v8896 ^ v8823)
  t424 = (v8905 ^ v8823)
  t425 = (v8907 - v8898)
  t426 = (v8922 + v8914)
  t427 = (v8932 + v7515)
  t428 = (v8934 * v8679)
  t429 = (v8946 - v8942)
  t430 = (v8948 * v8634)
  t431 = (v8543 - v8942)
  t432 = (v8960 - v8956)
  t433 = (v8976 + v8968)
  t434 = (v8978 * v8485)
  t435 = (v8485 | v8634)
  t436 = (v8997 + v8898)
  t437 = (v8924 * v8990)
  t438 = (v8999 + v9007)
  t439 = (v9032 + v9030)
  t440 = (v9034 + v8942)
  t441 = (v9042 + v8956)
  t442 = (v9060 + v9058)
  t443 = (v9062 + v8986)
  t444 = (v9089 | v7796)
  t445 = (v9098 * v8681)
  t446 = (v9106 * v8681)
  t447 = (v9118 + v9114)
  t448 = (v9120 * v9091)
  t449 = (v9114 - v9128)
  t450 = (v9142 + v9140)
  t451 = (v9144 * v8990)
  t452 = (v9100 + v9030)
  t453 = (v9156 + v9128)
  t454 = (v9164 + v9152)
  t455 = (v9180 + v9172)
  t456 = (v9182 + v8624)
  t457 = zext<?>(v9362)
  t458 = (v9369 * v9367)
  t459 = (v9375 >> 0x20)
  t460 = (v9384 >> 0x3c)
  t461 = (v9377 >> (zext<64>(extract<7:0>(v9386)) & 0x3f))
  t462 = zext<?>(v9400)
  t463 = (v9393 ^ v9371)
  t464 = (v9403 * v9367)
  t465 = (v9410 ^ v9358)
  t466 = (v9421 * v9414)
  t467 = -(v9423)
  t468 = (v9437 * v9414)
  t469 = (v9443 ^ v9439)
  t470 = (v9456 * v9414)
  t471 = (v9462 ^ v9458)
  t472 = (v9479 * v9414)
  t473 = (v9485 ^ v9481)
  t474 = (v9487 ^ v9471)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2050)
  t483 = extract<55:48>(v2050)
  t484 = extract<47:40>(v2050)
  t485 = extract<39:32>(v2050)
  t486 = extract<31:24>(v2050)
  t487 = extract<23:16>(v2050)
  t488 = extract<15:8>(v2050)
  t489 = extract<63:56>(v2056)
  t490 = extract<55:48>(v2056)
  t491 = extract<47:40>(v2056)
  t492 = extract<39:32>(v2056)
  t493 = extract<31:24>(v2056)
  t494 = extract<23:16>(v2056)
  t495 = extract<15:8>(v2056)
  t496 = extract<63:56>(v2048)
  t497 = extract<55:48>(v2048)
  t498 = extract<47:40>(v2048)
  t499 = extract<39:32>(v2048)
  t500 = extract<31:24>(v2048)
  t501 = extract<23:16>(v2048)
  t502 = extract<15:8>(v2048)
  t503 = extract<63:56>(v2049)
  t504 = extract<55:48>(v2049)
  t505 = extract<47:40>(v2049)
  t506 = extract<39:32>(v2049)
  t507 = extract<31:24>(v2049)
  t508 = extract<23:16>(v2049)
  t509 = extract<15:8>(v2049)
  t510 = extract<63:56>(v2055)
  t511 = extract<55:48>(v2055)
  t512 = extract<47:40>(v2055)
  t513 = extract<39:32>(v2055)
  t514 = extract<31:24>(v2055)
  t515 = extract<23:16>(v2055)
  t516 = extract<15:8>(v2055)
  t517 = extract<63:56>(v2054)
  t518 = extract<55:48>(v2054)
  t519 = extract<47:40>(v2054)
  t520 = extract<39:32>(v2054)
  t521 = extract<31:24>(v2054)
  t522 = extract<23:16>(v2054)
  t523 = extract<15:8>(v2054)
  t524 = extract<63:56>(v2051)
  t525 = extract<55:48>(v2051)
  t526 = extract<47:40>(v2051)
  t527 = extract<39:32>(v2051)
  t528 = extract<31:24>(v2051)
  t529 = extract<23:16>(v2051)
  t530 = extract<15:8>(v2051)
  t531 = extract<63:56>(v2247)
  t532 = extract<55:48>(v2247)
  t533 = extract<47:40>(v2247)
  t534 = extract<39:32>(v2247)
  t535 = extract<31:24>(v2247)
  t536 = extract<23:16>(v2247)
  t537 = extract<15:8>(v2247)
  t538 = extract<63:56>(v2058)
  t539 = extract<55:48>(v2058)
  t540 = extract<47:40>(v2058)
  t541 = extract<39:32>(v2058)
  t542 = extract<31:24>(v2058)
  t543 = extract<23:16>(v2058)
  t544 = extract<15:8>(v2058)
  t545 = extract<63:56>(v2053)
  t546 = extract<55:48>(v2053)
  t547 = extract<47:40>(v2053)
  t548 = extract<39:32>(v2053)
  t549 = extract<31:24>(v2053)
  t550 = extract<23:16>(v2053)
  t551 = extract<15:8>(v2053)
  t552 = extract<63:56>(v2057)
  t553 = extract<55:48>(v2057)
  t554 = extract<47:40>(v2057)
  t555 = extract<39:32>(v2057)
  t556 = extract<31:24>(v2057)
  t557 = extract<23:16>(v2057)
  t558 = extract<15:8>(v2057)
  t559 = extract<63:56>(v3010)
  t560 = extract<55:48>(v3010)
  t561 = extract<47:40>(v3010)
  t562 = extract<39:32>(v3010)
  t563 = extract<31:24>(v3010)
  t564 = extract<23:16>(v3010)
  t565 = extract<15:8>(v3010)
  t566 = (v3301 - v3308)
  t567 = (extract<31:0>(v3320) & extract<31:0>(v3246))
  t568 = extract<63:56>(v3323)
  t569 = extract<55:48>(v3323)
  t570 = extract<47:40>(v3323)
  t571 = extract<39:32>(v3323)
  t572 = extract<31:24>(v3322)
  t573 = extract<23:16>(v3322)
  t574 = extract<15:8>(v3322)
  t575 = extract<63:56>(v3456)
  t576 = extract<55:48>(v3456)
  t577 = extract<47:40>(v3456)
  t578 = extract<39:32>(v3456)
  t579 = extract<31:24>(v3456)
  t580 = extract<23:16>(v3456)
  t581 = extract<15:8>(v3456)
  t582 = (v3646 - v3653)
  t583 = (0x1 & ((v3573 == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v3667)
  t585 = (extract<31:0>(v3665) & v3668)
  t586 = extract<63:56>(v3672)
  t587 = extract<55:48>(v3672)
  t588 = extract<47:40>(v3672)
  t589 = extract<39:32>(v3672)
  t590 = extract<31:24>(v3671)
  t591 = extract<23:16>(v3671)
  t592 = extract<15:8>(v3671)
  t593 = extract<63:56>(v3743)
  t594 = extract<55:48>(v3743)
  t595 = extract<47:40>(v3743)
  t596 = extract<39:32>(v3743)
  t597 = extract<31:24>(v3743)
  t598 = extract<23:16>(v3743)
  t599 = extract<15:8>(v3743)
  t600 = extract<63:56>(v3822)
  t601 = extract<55:48>(v3822)
  t602 = extract<47:40>(v3822)
  t603 = extract<39:32>(v3822)
  t604 = extract<31:24>(v3822)
  t605 = extract<23:16>(v3822)
  t606 = extract<15:8>(v3822)
  t607 = extract<63:56>(v4358)
  t608 = extract<55:48>(v4358)
  t609 = extract<47:40>(v4358)
  t610 = extract<39:32>(v4358)
  t611 = extract<31:24>(v4358)
  t612 = extract<23:16>(v4358)
  t613 = extract<15:8>(v4358)
  t614 = extract<31:24>(v4645)
  t615 = extract<23:16>(v4645)
  t616 = extract<15:8>(v4645)
  t617 = extract<31:0>(v4645)
  t618 = extract<63:56>(v4839)
  t619 = extract<55:48>(v4839)
  t620 = extract<47:40>(v4839)
  t621 = extract<39:32>(v4839)
  t622 = extract<31:24>(v4839)
  t623 = extract<23:16>(v4839)
  t624 = extract<15:8>(v4839)
  t625 = extract<63:56>(v4930)
  t626 = extract<55:48>(v4930)
  t627 = extract<47:40>(v4930)
  t628 = extract<39:32>(v4930)
  t629 = extract<31:24>(v4930)
  t630 = extract<23:16>(v4930)
  t631 = extract<15:8>(v4930)
  t632 = extract<63:56>(v4983)
  t633 = extract<55:48>(v4983)
  t634 = extract<47:40>(v4983)
  t635 = extract<39:32>(v4983)
  t636 = extract<31:24>(v4983)
  t637 = extract<23:16>(v4983)
  t638 = extract<15:8>(v4983)
  t639 = extract<31:0>(v4878)
  t640 = extract<63:56>(v5017)
  t641 = extract<55:48>(v5017)
  t642 = extract<47:40>(v5017)
  t643 = extract<39:32>(v5017)
  t644 = extract<31:24>(v5017)
  t645 = extract<23:16>(v5017)
  t646 = extract<15:8>(v5017)
  t647 = extract<63:56>(v5081)
  t648 = extract<55:48>(v5081)
  t649 = extract<47:40>(v5081)
  t650 = extract<39:32>(v5081)
  t651 = extract<31:24>(v5081)
  t652 = extract<23:16>(v5081)
  t653 = extract<15:8>(v5081)
  t654 = extract<63:56>(v4963)
  t655 = extract<55:48>(v4963)
  t656 = extract<47:40>(v4963)
  t657 = extract<39:32>(v4963)
  t658 = extract<31:24>(v4963)
  t659 = extract<23:16>(v4963)
  t660 = extract<15:8>(v4963)
  t661 = extract<63:56>(v5285)
  t662 = extract<55:48>(v5285)
  t663 = extract<47:40>(v5285)
  t664 = extract<39:32>(v5285)
  t665 = extract<31:24>(v5285)
  t666 = extract<23:16>(v5285)
  t667 = extract<15:8>(v5285)
  t668 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4868, v4869, v4870, v4871, v4872, v4873, v4874, v4875)
  t669 = concat(v4939, v4940, v4941, v4942, v4943, v4944, v4945, v4946, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t670 = concat(v4992, v4993, v4994, v4995, v4996, v4997, v4998, v4999, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t671 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5026, v5027, v5028, v5029, v5030, v5031, v5032, v5033)
  t672 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t673 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t674 = concat(v5090, v5091, v5092, v5093, v5094, v5095, v5096, v5097, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t675 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t676 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t677 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t678 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5101, v5102, v5103, v5104, v5105, v5106, v5107, v5108)
  t679 = extract<63:56>(v6480)
  t680 = extract<55:48>(v6480)
  t681 = extract<47:40>(v6480)
  t682 = extract<39:32>(v6480)
  t683 = extract<31:24>(v6480)
  t684 = extract<23:16>(v6480)
  t685 = extract<15:8>(v6480)
  t686 = extract<63:56>(v6501)
  t687 = extract<55:48>(v6501)
  t688 = extract<47:40>(v6501)
  t689 = extract<39:32>(v6501)
  t690 = extract<31:24>(v6501)
  t691 = extract<23:16>(v6501)
  t692 = extract<15:8>(v6501)
  t693 = extract<63:56>(v5421)
  t694 = extract<55:48>(v5421)
  t695 = extract<47:40>(v5421)
  t696 = extract<39:32>(v5421)
  t697 = extract<31:24>(v5421)
  t698 = extract<23:16>(v5421)
  t699 = extract<15:8>(v5421)
  t700 = (v6566 - v6577)
  t701 = extract<63:56>(v6657)
  t702 = extract<55:48>(v6657)
  t703 = extract<47:40>(v6657)
  t704 = extract<39:32>(v6657)
  t705 = extract<31:24>(v6657)
  t706 = extract<23:16>(v6657)
  t707 = extract<15:8>(v6657)
  t708 = extract<63:56>(v6715)
  t709 = extract<55:48>(v6715)
  t710 = extract<47:40>(v6715)
  t711 = extract<39:32>(v6715)
  t712 = extract<31:24>(v6715)
  t713 = extract<23:16>(v6715)
  t714 = extract<15:8>(v6715)
  t715 = extract<63:56>(v6780)
  t716 = extract<55:48>(v6780)
  t717 = extract<47:40>(v6780)
  t718 = extract<39:32>(v6780)
  t719 = extract<31:24>(v6780)
  t720 = extract<23:16>(v6780)
  t721 = extract<15:8>(v6780)
  t722 = (v7071 - v7078)
  t723 = (extract<31:0>(v7090) & extract<31:0>(v7016))
  t724 = extract<63:56>(v7093)
  t725 = extract<55:48>(v7093)
  t726 = extract<47:40>(v7093)
  t727 = extract<39:32>(v7093)
  t728 = extract<31:24>(v7092)
  t729 = extract<23:16>(v7092)
  t730 = extract<15:8>(v7092)
  t731 = extract<31:0>(v6566)
  t732 = (v7304 & extract<31:0>(v6594))
  t733 = extract<63:56>(v7308)
  t734 = extract<55:48>(v7308)
  t735 = extract<47:40>(v7308)
  t736 = extract<39:32>(v7308)
  t737 = extract<31:24>(v7307)
  t738 = extract<23:16>(v7307)
  t739 = extract<15:8>(v7307)
  t740 = extract<63:56>(v7226)
  t741 = extract<55:48>(v7226)
  t742 = extract<47:40>(v7226)
  t743 = extract<39:32>(v7226)
  t744 = extract<31:24>(v7226)
  t745 = extract<23:16>(v7226)
  t746 = extract<15:8>(v7226)
  t747 = (v7418 - v7425)
  t748 = ((((~(v6588) & ~(v6592)) == 1) ? 0x1 : 0x0) & ((v7345 == 1) ? 0x1 : 0x0))
  t749 = zext<?>(v7439)
  t750 = (extract<31:0>(v7437) & v7440)
  t751 = extract<63:56>(v7444)
  t752 = extract<55:48>(v7444)
  t753 = extract<47:40>(v7444)
  t754 = extract<39:32>(v7444)
  t755 = extract<31:24>(v7443)
  t756 = extract<23:16>(v7443)
  t757 = extract<15:8>(v7443)
  t758 = extract<63:56>(v7515)
  t759 = extract<55:48>(v7515)
  t760 = extract<47:40>(v7515)
  t761 = extract<39:32>(v7515)
  t762 = extract<31:24>(v7515)
  t763 = extract<23:16>(v7515)
  t764 = extract<15:8>(v7515)
  t765 = (v6566 - v7567)
  t766 = (v7783 & extract<31:0>(v7584))
  t767 = extract<7:0>(v7786)
  t768 = zext<?>(v7794)
  t769 = extract<63:56>(v7796)
  t770 = extract<55:48>(v7796)
  t771 = extract<47:40>(v7796)
  t772 = extract<39:32>(v7796)
  t773 = extract<31:24>(v7795)
  t774 = extract<23:16>(v7795)
  t775 = extract<15:8>(v7795)
  t776 = extract<63:56>(v7594)
  t777 = extract<55:48>(v7594)
  t778 = extract<47:40>(v7594)
  t779 = extract<39:32>(v7594)
  t780 = extract<31:24>(v7594)
  t781 = extract<23:16>(v7594)
  t782 = extract<15:8>(v7594)
  t783 = (v7903 - v7910)
  t784 = ((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0))
  t785 = zext<?>(v7924)
  t786 = (extract<31:0>(v7922) & v7925)
  t787 = extract<63:56>(v7929)
  t788 = extract<55:48>(v7929)
  t789 = extract<47:40>(v7929)
  t790 = extract<39:32>(v7929)
  t791 = extract<31:24>(v7928)
  t792 = extract<23:16>(v7928)
  t793 = extract<15:8>(v7928)
  t794 = extract<63:56>(v7834)
  t795 = extract<55:48>(v7834)
  t796 = extract<47:40>(v7834)
  t797 = extract<39:32>(v7834)
  t798 = extract<31:24>(v7834)
  t799 = extract<23:16>(v7834)
  t800 = extract<15:8>(v7834)
  t801 = extract<63:56>(v6566)
  t802 = extract<55:48>(v6566)
  t803 = extract<47:40>(v6566)
  t804 = extract<39:32>(v6566)
  t805 = extract<31:24>(v6566)
  t806 = extract<23:16>(v6566)
  t807 = extract<15:8>(v6566)
  t808 = (v6566 - v8050)
  t809 = extract<63:56>(v8124)
  t810 = extract<55:48>(v8124)
  t811 = extract<47:40>(v8124)
  t812 = extract<39:32>(v8124)
  t813 = extract<31:24>(v8124)
  t814 = extract<23:16>(v8124)
  t815 = extract<15:8>(v8124)
  t816 = extract<63:56>(v8137)
  t817 = extract<55:48>(v8137)
  t818 = extract<47:40>(v8137)
  t819 = extract<39:32>(v8137)
  t820 = extract<31:24>(v8137)
  t821 = extract<23:16>(v8137)
  t822 = extract<15:8>(v8137)
  t823 = extract<63:56>(v8167)
  t824 = extract<55:48>(v8167)
  t825 = extract<47:40>(v8167)
  t826 = extract<39:32>(v8167)
  t827 = extract<31:24>(v8167)
  t828 = extract<23:16>(v8167)
  t829 = extract<15:8>(v8167)
  t830 = (extract<7:0>(v6566) & (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0))
  t831 = zext<?>(v8355)
  t832 = extract<63:56>(v8357)
  t833 = extract<55:48>(v8357)
  t834 = extract<47:40>(v8357)
  t835 = extract<39:32>(v8357)
  t836 = extract<31:24>(v8356)
  t837 = extract<23:16>(v8356)
  t838 = extract<15:8>(v8356)
  t839 = extract<31:24>(v8427)
  t840 = extract<23:16>(v8427)
  t841 = extract<15:8>(v8427)
  t842 = extract<7:0>(v8427)
  t843 = extract<31:0>(v8427)
  t844 = (v8454 - v8461)
  t845 = (((v8379 == 1) ? 0x1 : 0x0) & (((~(v8065) & ~(v8069)) == 1) ? 0x1 : 0x0))
  t846 = zext<?>(v8480)
  t847 = (extract<31:0>(v8478) & v8481)
  t848 = extract<63:56>(v8624)
  t849 = extract<55:48>(v8624)
  t850 = extract<47:40>(v8624)
  t851 = extract<39:32>(v8624)
  t852 = extract<31:24>(v8624)
  t853 = extract<23:16>(v8624)
  t854 = extract<15:8>(v8624)
  t855 = extract<63:56>(v8715)
  t856 = extract<55:48>(v8715)
  t857 = extract<47:40>(v8715)
  t858 = extract<39:32>(v8715)
  t859 = extract<31:24>(v8715)
  t860 = extract<23:16>(v8715)
  t861 = extract<15:8>(v8715)
  t862 = extract<63:56>(v8768)
  t863 = extract<55:48>(v8768)
  t864 = extract<47:40>(v8768)
  t865 = extract<39:32>(v8768)
  t866 = extract<31:24>(v8768)
  t867 = extract<23:16>(v8768)
  t868 = extract<15:8>(v8768)
  t869 = extract<31:0>(v8663)
  t870 = extract<63:56>(v8802)
  t871 = extract<55:48>(v8802)
  t872 = extract<47:40>(v8802)
  t873 = extract<39:32>(v8802)
  t874 = extract<31:24>(v8802)
  t875 = extract<23:16>(v8802)
  t876 = extract<15:8>(v8802)
  t877 = extract<63:56>(v8866)
  t878 = extract<55:48>(v8866)
  t879 = extract<47:40>(v8866)
  t880 = extract<39:32>(v8866)
  t881 = extract<31:24>(v8866)
  t882 = extract<23:16>(v8866)
  t883 = extract<15:8>(v8866)
  t884 = extract<63:56>(v8748)
  t885 = extract<55:48>(v8748)
  t886 = extract<47:40>(v8748)
  t887 = extract<39:32>(v8748)
  t888 = extract<31:24>(v8748)
  t889 = extract<23:16>(v8748)
  t890 = extract<15:8>(v8748)
  t891 = extract<63:56>(v9011)
  t892 = extract<55:48>(v9011)
  t893 = extract<47:40>(v9011)
  t894 = extract<39:32>(v9011)
  t895 = extract<31:24>(v9011)
  t896 = extract<23:16>(v9011)
  t897 = extract<15:8>(v9011)
  t898 = extract<63:56>(v9070)
  t899 = extract<55:48>(v9070)
  t900 = extract<47:40>(v9070)
  t901 = extract<39:32>(v9070)
  t902 = extract<31:24>(v9070)
  t903 = extract<23:16>(v9070)
  t904 = extract<15:8>(v9070)
  t905 = extract<63:56>(v9250)
  t906 = extract<55:48>(v9250)
  t907 = extract<47:40>(v9250)
  t908 = extract<39:32>(v9250)
  t909 = extract<31:24>(v9250)
  t910 = extract<23:16>(v9250)
  t911 = extract<15:8>(v9250)
  t912 = extract<63:56>(v9266)
  t913 = extract<55:48>(v9266)
  t914 = extract<47:40>(v9266)
  t915 = extract<39:32>(v9266)
  t916 = extract<31:24>(v9266)
  t917 = extract<23:16>(v9266)
  t918 = extract<15:8>(v9266)
  t919 = extract<63:56>(v9224)
  t920 = extract<55:48>(v9224)
  t921 = extract<47:40>(v9224)
  t922 = extract<39:32>(v9224)
  t923 = extract<31:24>(v9224)
  t924 = extract<23:16>(v9224)
  t925 = extract<15:8>(v9224)
  t926 = extract<63:56>(v9258)
  t927 = extract<55:48>(v9258)
  t928 = extract<47:40>(v9258)
  t929 = extract<39:32>(v9258)
  t930 = extract<31:24>(v9258)
  t931 = extract<23:16>(v9258)
  t932 = extract<15:8>(v9258)
  t933 = extract<31:0>(v9240)
  t934 = extract<7:0>(v9481)
  t935 = (0x2 * extract<7:0>(v9481))
  t936 = (0x3 * extract<7:0>(v9481))
  t937 = (0x4 * extract<7:0>(v9481))
  t938 = (0x5 * extract<7:0>(v9481))
  t939 = (0x6 * extract<7:0>(v9481))
  t940 = (0x7 * extract<7:0>(v9481))
  t941 = (0x8 * extract<7:0>(v9481))
  t942 = (0x9 * extract<7:0>(v9481))
  t943 = (0xa * extract<7:0>(v9481))
  t944 = (0xb * extract<7:0>(v9481))
  t945 = (0xc * extract<7:0>(v9481))
  t946 = (0xd * extract<7:0>(v9481))
  t947 = (0xe * extract<7:0>(v9481))
  t948 = (0xf * extract<7:0>(v9481))
  t949 = (0x10 * extract<7:0>(v9481))
  t950 = (0x11 * extract<7:0>(v9481))
  t951 = (0x12 * extract<7:0>(v9481))
  t952 = (0x13 * extract<7:0>(v9481))
  t953 = (0x14 * extract<7:0>(v9481))
  t954 = (0x15 * extract<7:0>(v9481))
  t955 = (0x16 * extract<7:0>(v9481))
  t956 = (0x17 * extract<7:0>(v9481))
  t957 = (0x18 * extract<7:0>(v9481))
  t958 = (0x19 * extract<7:0>(v9481))
  t959 = (0x1a * extract<7:0>(v9481))
  t960 = (0x1b * extract<7:0>(v9481))
  t961 = (0x1c * extract<7:0>(v9481))
  t962 = (0x1d * extract<7:0>(v9481))
  t963 = (0x1e * extract<7:0>(v9481))
  t964 = (0x1f * extract<7:0>(v9481))
  t965 = (0x20 * extract<7:0>(v9481))
  t966 = (0x21 * extract<7:0>(v9481))
  t967 = (0x22 * extract<7:0>(v9481))
  t968 = (0x23 * extract<7:0>(v9481))
  t969 = (0x24 * extract<7:0>(v9481))
  t970 = (0x25 * extract<7:0>(v9481))
  t971 = (0x26 * extract<7:0>(v9481))
  t972 = (0x27 * extract<7:0>(v9481))
  t973 = (0x28 * extract<7:0>(v9481))
  t974 = (0x29 * extract<7:0>(v9481))
  t975 = (0x2a * extract<7:0>(v9481))
  t976 = (0x2b * extract<7:0>(v9481))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813ed29f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c95e92: mov rbp, rsp
    rbp = v2770;

    // 0x180c95e9c: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180c95ea1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180c95ea9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180c95eda: mov rsi, rdx
    rsi = v2828;

    // 0x180c95eed: imul rdi, rax
    rdi = v2848;

    // 0x180c95f32: imul rsi, rax
    rsi = v2925;

    // 0x180c95f4d: mov rsi, r9
    rsi = v2792;

    // 0x180c95f50: mov r8, r9
    r8 = v2792;

    // 0x180c95f53: xor r8, rdx
    r8 = t1;

    // 0x180c95f56: imul r8, rdx
    r8 = t2;

    // 0x180c95f5a: mov rcx, r8
    rcx = v2977;

    // 0x180c95f5d: shr rcx, 0x3c
    rcx = t3;

    // 0x180c95f61: mov rdi, r8
    rdi = v2977;

    // 0x180c95f64: shr rdi, 0x20
    rdi = t4;

    // 0x180c95f68: shr rdi, cl
    rdi = t5;

    // 0x180c95f75: mov r10, rsi
    r10 = v2966;

    // 0x180c95f78: mov rbx, rsi
    rbx = v2966;

    // 0x180c95f7b: xor r10, r9
    r10 = t6;

    // 0x180c95f7e: imul r10, r9
    r10 = t7;

    // 0x180c95f82: mov rcx, r10
    rcx = v3019;

    // 0x180c95f85: shr rcx, 0x3c
    rcx = t8;

    // 0x180c95f89: mov rsi, r10
    rsi = v3019;

    // 0x180c95f8c: shr rsi, 0x20
    rsi = t9;

    // 0x180c95f90: shr rsi, cl
    rsi = t10;

    // 0x180c95f93: xor rdi, r8
    rdi = t11;

    // 0x180c95f96: imul rdi, rdx
    rdi = t12;

    // 0x180c95f9a: xor rsi, r10
    rsi = t13;

    // 0x180c95f9d: imul rsi, r9
    rsi = t14;

    // 0x180c95fa1: xor rdi, rsi
    rdi = t15;

    // 0x180c95fae: add rdx, rdi
    rdx = t16;

    // 0x180c95fbb: mov r8, rbx
    r8 = v3010;

    // 0x180c95fbe: xor r8, rdi
    r8 = t17;

    // 0x180c95fc1: imul r8, rdi
    r8 = t18;

    // 0x180c95fc5: mov rcx, r8
    rcx = v3098;

    // 0x180c95fc8: shr rcx, 0x3c
    rcx = t19;

    // 0x180c95fcc: mov r9, r8
    r9 = v3098;

    // 0x180c95fcf: shr r9, 0x20
    r9 = t20;

    // 0x180c95fd3: shr r9, cl
    r9 = t21;

    // 0x180c95fd6: xor r9, r8
    r9 = t22;

    // 0x180c95fd9: imul r9, rdi
    r9 = t23;

    // 0x180c95fdd: xor r9, rsi
    r9 = t24;

    // 0x180c95fea: xor r8, r9
    r8 = t25;

    // 0x180c95ff7: mov r9, rbx
    r9 = v3010;

    // 0x180c95ffe: xor r9, rdi
    r9 = t26;

    // 0x180c96001: imul r9, rdi
    r9 = t27;

    // 0x180c96005: mov rcx, r9
    rcx = v3176;

    // 0x180c96008: shr rcx, 0x3c
    rcx = t28;

    // 0x180c9600c: mov r10, r9
    r10 = v3176;

    // 0x180c9600f: shr r10, 0x20
    r10 = t29;

    // 0x180c96013: shr r10, cl
    r10 = t30;

    // 0x180c96016: xor r10, r9
    r10 = t31;

    // 0x180c96019: imul r10, rdi
    r10 = t32;

    // 0x180c9601d: xor r10, rsi
    r10 = t33;

    // 0x180c9602a: xor rcx, r10
    rcx = t34;

    // 0x180c9602f: or rcx, r8
    rcx = t35;

    // 0x180c96032: sete dil
    rdi = t36;

    // 0x180c96040: mov r9, rbx
    r9 = v3010;

    // 0x180c96043: xor r9, r8
    r9 = t37;

    // 0x180c96046: imul r9, r8
    r9 = t38;

    // 0x180c9604a: mov rcx, r9
    rcx = v3259;

    // 0x180c9604d: shr rcx, 0x3c
    rcx = t39;

    // 0x180c96051: mov r10, r9
    r10 = v3259;

    // 0x180c96054: shr r10, 0x20
    r10 = t40;

    // 0x180c96058: shr r10, cl
    r10 = t41;

    // 0x180c9605b: xor r10, r9
    r10 = t42;

    // 0x180c9605e: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x180c96066: imul r10, r8
    r10 = t43;

    // 0x180c9606a: xor r10, rsi
    r10 = t44;

    // 0x180c9607f: sete cl
    rcx = t45;

    // 0x180c96082: and ecx, edi
    rcx = t46;

    // 0x180c96084: mov r15, rcx
    r15 = v3323;

    // 0x180c96095: mov r8, rbx
    r8 = v3295;

    // 0x180c96098: xor r8, rdi
    r8 = t47;

    // 0x180c9609b: imul r8, rdi
    r8 = t48;

    // 0x180c9609f: mov rcx, r8
    rcx = v3354;

    // 0x180c960a2: shr rcx, 0x3c
    rcx = t49;

    // 0x180c960a6: mov rsi, r8
    rsi = v3354;

    // 0x180c960a9: shr rsi, 0x20
    rsi = t50;

    // 0x180c960ad: shr rsi, cl
    rsi = t51;

    // 0x180c960b0: xor rsi, r8
    rsi = t52;

    // 0x180c960bd: mov r10, rbx
    r10 = v3295;

    // 0x180c960c0: xor r10, r9
    r10 = t53;

    // 0x180c960c3: imul r10, r9
    r10 = t54;

    // 0x180c960c7: mov rcx, r10
    rcx = v3401;

    // 0x180c960ca: shr rcx, 0x3c
    rcx = t55;

    // 0x180c960ce: mov r8, r10
    r8 = v3401;

    // 0x180c960d1: shr r8, 0x20
    r8 = t56;

    // 0x180c960d5: shr r8, cl
    r8 = t57;

    // 0x180c960d8: imul rsi, rdi
    rsi = t58;

    // 0x180c960dc: xor r8, r10
    r8 = t59;

    // 0x180c960df: imul r8, r9
    r8 = t60;

    // 0x180c960e3: xor r8, rsi
    r8 = t61;

    // 0x180c960f0: mov r9, rbx
    r9 = v3295;

    // 0x180c960f3: mov r14, rbx
    r14 = v3295;

    // 0x180c960f6: xor r9, rdi
    r9 = t62;

    // 0x180c960f9: imul r9, rdi
    r9 = t63;

    // 0x180c960fd: mov rcx, r9
    rcx = v3465;

    // 0x180c96100: shr rcx, 0x3c
    rcx = t64;

    // 0x180c96104: mov r10, r9
    r10 = v3465;

    // 0x180c96107: shr r10, 0x20
    r10 = t65;

    // 0x180c9610b: shr r10, cl
    r10 = t66;

    // 0x180c96118: xor rcx, r8
    rcx = t67;

    // 0x180c9611b: xor r10, r9
    r10 = t68;

    // 0x180c9611e: imul r10, rdi
    r10 = t69;

    // 0x180c96122: xor r10, rsi
    r10 = t70;

    // 0x180c9612f: xor r8, r10
    r8 = t71;

    // 0x180c96132: imul rdx, r15
    rdx = t72;

    // 0x180c9614a: sub rdi, rdx
    rdi = t73;

    // 0x180c9614d: imul rdi, r9
    rdi = v3556;

    // 0x180c96151: or r8, rcx
    r8 = t74;

    // 0x180c96154: sete bl
    rbx = t75;

    // 0x180c96161: mov r9, r14
    r9 = v3456;

    // 0x180c96168: xor r9, r8
    r9 = t76;

    // 0x180c9616b: imul r9, r8
    r9 = t77;

    // 0x180c9616f: mov rcx, r9
    rcx = v3599;

    // 0x180c96172: shr rcx, 0x3c
    rcx = t78;

    // 0x180c96176: mov r10, r9
    r10 = v3599;

    // 0x180c96179: shr r10, 0x20
    r10 = t79;

    // 0x180c9617d: shr r10, cl
    r10 = t80;

    // 0x180c96180: xor r10, r9
    r10 = t81;

    // 0x180c96183: imul r10, r8
    r10 = t82;

    // 0x180c96187: and al, bl
    rax = t83;

    // 0x180c96189: xor r10, rsi
    r10 = t84;

    // 0x180c9619e: sete cl
    rcx = t85;

    // 0x180c961a1: movzx eax, al
    rax = t86;

    // 0x180c961a4: and ecx, eax
    rcx = t87;

    // 0x180c961a6: mov r9, rcx
    r9 = v3672;

    // 0x180c961b7: mov r8, r14
    r8 = v3456;

    // 0x180c961ba: xor r8, rax
    r8 = t88;

    // 0x180c961bd: imul r8, rax
    r8 = t89;

    // 0x180c961c1: mov rcx, r8
    rcx = v3703;

    // 0x180c961c4: shr rcx, 0x3c
    rcx = t90;

    // 0x180c961c8: mov r10, r8
    r10 = v3703;

    // 0x180c961cb: shr r10, 0x20
    r10 = t91;

    // 0x180c961cf: shr r10, cl
    r10 = t92;

    // 0x180c961d2: xor r10, r8
    r10 = t93;

    // 0x180c961d5: imul r10, rax
    r10 = t94;

    // 0x180c961d9: xor r10, rsi
    r10 = t95;

    // 0x180c961e0: add rdi, rdx
    rdi = t96;

    // 0x180c961e3: mov rax, r10
    rax = v3743;

    // 0x180c961e6: sub rax, rdi
    rax = t97;

    // 0x180c961f3: add rcx, rax
    rcx = t98;

    // 0x180c961f6: imul rcx, r9
    rcx = t99;

    // 0x180c961fa: mov rdx, rcx
    rdx = v3789;

    // 0x180c9620f: add rdx, rdi
    rdx = t100;

    // 0x180c96212: mov rbx, rdx
    rbx = v3814;

    // 0x180c96215: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180c96227: mov rdi, r14
    rdi = v3824;

    // 0x180c9622a: xor rdi, rsi
    rdi = v3826;

    // 0x180c96231: mov rcx, rdi
    rcx = v3837;

    // 0x180c96238: mov rdx, rdi
    rdx = v3837;

    // 0x180c9624c: mov r9, r14
    r9 = v3824;

    // 0x180c9624f: xor r9, r8
    r9 = v3866;

    // 0x180c96256: mov rcx, r9
    rcx = v3877;

    // 0x180c9625d: mov r10, r9
    r10 = v3877;

    // 0x180c9628f: mov r8, r14
    r8 = v3824;

    // 0x180c96292: xor r8, rdi
    r8 = v3944;

    // 0x180c96299: mov rcx, r8
    rcx = v3955;

    // 0x180c962a0: mov r9, r8
    r9 = v3955;

    // 0x180c962d8: sub r8, rbx
    r8 = t101;

    // 0x180c962e3: mov r10, r8
    r10 = v4054;

    // 0x180c962f7: mov r8, r14
    r8 = v3824;

    // 0x180c962fa: xor r8, rdi
    r8 = v4069;

    // 0x180c96301: mov rcx, r8
    rcx = v4080;

    // 0x180c96308: mov r9, r8
    r9 = v4080;

    // 0x180c96339: mov r8, rcx
    r8 = v4150;

    // 0x180c9634a: mov rsi, r14
    rsi = v3824;

    // 0x180c9634d: xor rsi, rax
    rsi = v4170;

    // 0x180c96354: mov rcx, rsi
    rcx = v4181;

    // 0x180c9635b: mov rdi, rsi
    rdi = v4181;

    // 0x180c9636f: sub rdi, rbx
    rdi = t102;

    // 0x180c96372: sub rdi, r10
    rdi = v4228;

    // 0x180c96375: mov rbx, r10
    rbx = v4058;

    // 0x180c96386: add r10, rdi
    r10 = t103;

    // 0x180c9639e: seta r15b
    r15 = t104;

    // 0x180c963ac: mov rsi, r14
    rsi = v3824;

    // 0x180c963af: xor rsi, rax
    rsi = v4294;

    // 0x180c963b6: mov rcx, rsi
    rcx = v4305;

    // 0x180c963bd: mov rdx, rsi
    rdx = v4305;

    // 0x180c963cb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c963d3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c963dc: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c963e5: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x180c963f7: mov rdi, qword ptr [rbp - 8]
    rdi = v2887;

    // 0x180c96410: mov rdi, r14
    rdi = v3824;

    // 0x180c96413: xor rdi, rax
    rdi = v4412;

    // 0x180c9641a: mov rcx, rdi
    rcx = v4423;

    // 0x180c96421: mov rsi, rdi
    rsi = v4423;

    // 0x180c9643f: mov r13, r14
    r13 = v3824;

    // 0x180c96442: xor r13, rax
    r13 = v4470;

    // 0x180c96449: mov rcx, r13
    rcx = v4481;

    // 0x180c96450: mov rdi, r13
    rdi = v4481;

    // 0x180c96488: add rsi, qword ptr [rbp - 0x10]
    rsi = v3822;

    // 0x180c96496: sub rdi, rsi
    rdi = t105;

    // 0x180c964b5: mov rbx, r14
    rbx = v3824;

    // 0x180c964b8: xor rbx, r13
    rbx = v4601;

    // 0x180c964bf: mov rcx, rbx
    rcx = v4612;

    // 0x180c964c6: mov r11, rbx
    r11 = v4612;

    // 0x180c964da: mov r8, qword ptr [rbp - 0x88]
    r8 = v2945;

    // 0x180c964e1: mov r12, qword ptr [rbp - 0x28]
    r12 = v3456;

    // 0x180c9651a: mov rbx, r14
    rbx = v3824;

    // 0x180c9651d: xor rbx, r11
    rbx = v4707;

    // 0x180c96524: mov rcx, rbx
    rcx = v4718;

    // 0x180c9652b: mov rax, rbx
    rax = v4718;

    // 0x180c9653f: mov rcx, rax
    rcx = v4758;

    // 0x180c96542: sub rcx, qword ptr [rbp - 0x10]
    rcx = t106;

    // 0x180c96546: sub rcx, qword ptr [rbp - 0x30]
    rcx = v4767;

    // 0x180c9654a: sub rcx, r10
    rcx = v4775;

    // 0x180c9654d: sub rcx, rdi
    rcx = v4783;

    // 0x180c9655a: add rdx, rcx
    rdx = t107;

    // 0x180c9655d: add rsi, qword ptr [rbp - 0x20]
    rsi = t108;

    // 0x180c96561: add rsi, rdi
    rsi = v4809;

    // 0x180c9656e: add rcx, rsi
    rcx = t109;

    // 0x180c96575: add rcx, rdx
    rcx = v4827;

    // 0x180c96578: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4020;

    // 0x180c9657c: mov r15, qword ptr [rbp - 8]
    r15 = v4575;

    // 0x180c96580: or rdx, r15
    rdx = v4849;

    // 0x180c96583: or rdx, qword ptr [rbp - 0x70]
    rdx = v3323;

    // 0x180c96587: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x180c9658f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4358;

    // 0x180c96593: mov rsi, r10
    rsi = v4878;

    // 0x180c96596: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3010;

    // 0x180c9659a: sub rsi, rdi
    rsi = t110;

    // 0x180c9659d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3536;

    // 0x180c965a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3672;

    // 0x180c965a5: or r11, rbx
    r11 = t111;

    // 0x180c965a8: mov r13, qword ptr [rbp - 0x50]
    r13 = v4150;

    // 0x180c965ac: or rdx, r13
    rdx = v4858;

    // 0x180c965af: or rdx, r11
    rdx = t112;

    // 0x180c965b2: or rdx, r8
    rdx = v4912;

    // 0x180c965b5: imul rsi, rdx
    rsi = t113;

    // 0x180c965b9: add rsi, rdi
    rsi = t114;

    // 0x180c965c1: mov rsi, rdi
    rsi = v4882;

    // 0x180c965c4: sub r14, rdi
    r14 = t115;

    // 0x180c965c7: imul r14, rdx
    r14 = t116;

    // 0x180c965cb: add r14, rdi
    r14 = t117;

    // 0x180c965ce: sub rsi, r9
    rsi = t118;

    // 0x180c965d1: imul rsi, rdx
    rsi = t119;

    // 0x180c965d5: add rsi, r9
    rsi = t120;

    // 0x180c965dd: mov esi, r10d
    rsi = t121;

    // 0x180c965e0: sub r9, rsi
    r9 = t122;

    // 0x180c965e3: imul r9, rdx
    r9 = t123;

    // 0x180c965e7: add r9, rsi
    r9 = t124;

    // 0x180c965fc: mov r9, qword ptr [rbp - 0x48]
    r9 = v2796;

    // 0x180c96603: mov r10, qword ptr [rbp - 0x28]
    r10 = v3456;

    // 0x180c96607: sub r10, rsi
    r10 = t125;

    // 0x180c96614: add rdi, r10
    rdi = t126;

    // 0x180c96617: imul rdi, rdx
    rdi = t127;

    // 0x180c96628: add rdx, rdi
    rdx = t128;

    // 0x180c9666f: add rdi, qword ptr [rbp - 0x78]
    rdi = t129;

    // 0x180c96673: imul rdi, rbx
    rdi = t130;

    // 0x180c9667d: sub r9, rdi
    r9 = t131;

    // 0x180c96684: sub rax, rdi
    rax = t132;

    // 0x180c96687: sub rax, r9
    rax = v5175;

    // 0x180c96694: add r10, rax
    r10 = t133;

    // 0x180c9669b: or r8, r15
    r8 = v4849;

    // 0x180c966af: add rax, rsi
    rax = v5214;

    // 0x180c966ba: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4371;

    // 0x180c966be: mov rax, qword ptr [rbp - 0x20]
    rax = v4345;

    // 0x180c966c5: add rax, rdi
    rax = t134;

    // 0x180c966c8: add rax, r9
    rax = v5257;

    // 0x180c966cb: mov rdx, rax
    rdx = v5265;

    // 0x180c966d8: add rax, rdx
    rax = t135;

    // 0x180c966db: add rax, r10
    rax = v5277;

    // 0x180c966e6: mov rdi, r13
    rdi = v4903;

    // 0x180c966e9: or rdi, qword ptr [rbp - 0x18]
    rdi = v4020;

    // 0x180c966f7: imul rax, r11
    rax = t136;

    // 0x180c9670c: imul rsi, r11
    rsi = t137;

    // 0x180c9671a: add rdx, rsi
    rdx = t138;

    // 0x180c96721: sub rsi, rdx
    rsi = v5329;

    // 0x180c96724: mov rdi, rsi
    rdi = v5347;

    // 0x180c96731: add rsi, rdi
    rsi = t139;

    // 0x180c96738: add rax, rbx
    rax = t140;

    // 0x180c9673b: add rax, rdx
    rax = v5371;

    // 0x180c9673e: add rax, rsi
    rax = v5379;

    // 0x180c9674b: add rdx, rax
    rdx = t141;

    // 0x180c9674e: add rdx, rcx
    rdx = t142;

    // 0x180c96758: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5226;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5285;

    // 0x18039059f: mov rsp, r12
    rsp = v4865;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;

    // 0x1803905d6: mov r12, rsp
    r12 = v5443;

    // 0x1810531cf: mov rax, qword ptr [r12]
    rax = v4839;

    // 0x1810531dd: add rcx, rax
    rcx = t154;

    // 0x1810531ee: add rdx, rax
    rdx = t155;

    // 0x1810531f9: add rcx, qword ptr [r12 + 0x50]
    rcx = t156;

    // 0x181053208: add rax, rcx
    rax = t157;

    // 0x180c95e92: mov rbp, rsp
    rbp = v6540;

    // 0x180c95e9c: mov r9, qword ptr [r12 + 0x78]
    r9 = v4983;

    // 0x180c95ea9: mov r11, qword ptr [r12 + 0x198]
    r11 = v6501;

    // 0x180c95ebb: xor r13, r11
    r13 = t158;

    // 0x180c95ecd: seta al
    rax = t159;

    // 0x180c95eda: mov rsi, rdx
    rsi = v6598;

    // 0x180c95edd: sub rsi, r13
    rsi = t160;

    // 0x180c95eea: add rdi, rsi
    rdi = t161;

    // 0x180c95eed: imul rdi, rax
    rdi = t162;

    // 0x180c95ef1: add r13, rcx
    r13 = t163;

    // 0x180c95ef4: add r13, rdi
    r13 = t164;

    // 0x180c95f01: xor rsi, r11
    rsi = t165;

    // 0x180c95f0e: add rdi, rsi
    rdi = t166;

    // 0x180c95f1f: xor rdi, r11
    rdi = t167;

    // 0x180c95f22: sub rdx, rdi
    rdx = t168;

    // 0x180c95f2f: add rsi, rdx
    rsi = t169;

    // 0x180c95f32: imul rsi, rax
    rsi = t170;

    // 0x180c95f36: add rdi, rcx
    rdi = t171;

    // 0x180c95f39: add rdi, rsi
    rdi = t172;

    // 0x180c95f4d: mov rsi, r9
    rsi = v6562;

    // 0x180c95f50: mov r8, r9
    r8 = v6562;

    // 0x180c95f53: xor r8, rdx
    r8 = t173;

    // 0x180c95f56: imul r8, rdx
    r8 = t174;

    // 0x180c95f5a: mov rcx, r8
    rcx = v6747;

    // 0x180c95f5d: shr rcx, 0x3c
    rcx = t175;

    // 0x180c95f61: mov rdi, r8
    rdi = v6747;

    // 0x180c95f64: shr rdi, 0x20
    rdi = t176;

    // 0x180c95f68: shr rdi, cl
    rdi = t177;

    // 0x180c95f75: mov r10, rsi
    r10 = v6736;

    // 0x180c95f78: mov rbx, rsi
    rbx = v6736;

    // 0x180c95f7b: xor r10, r9
    r10 = t178;

    // 0x180c95f7e: imul r10, r9
    r10 = t179;

    // 0x180c95f82: mov rcx, r10
    rcx = v6789;

    // 0x180c95f85: shr rcx, 0x3c
    rcx = t180;

    // 0x180c95f89: mov rsi, r10
    rsi = v6789;

    // 0x180c95f8c: shr rsi, 0x20
    rsi = t181;

    // 0x180c95f90: shr rsi, cl
    rsi = t182;

    // 0x180c95f93: xor rdi, r8
    rdi = t183;

    // 0x180c95f96: imul rdi, rdx
    rdi = t184;

    // 0x180c95f9a: xor rsi, r10
    rsi = t185;

    // 0x180c95f9d: imul rsi, r9
    rsi = t186;

    // 0x180c95fa1: xor rdi, rsi
    rdi = t187;

    // 0x180c95fae: add rdx, rdi
    rdx = t188;

    // 0x180c95fbb: mov r8, rbx
    r8 = v6780;

    // 0x180c95fbe: xor r8, rdi
    r8 = t189;

    // 0x180c95fc1: imul r8, rdi
    r8 = t190;

    // 0x180c95fc5: mov rcx, r8
    rcx = v6868;

    // 0x180c95fc8: shr rcx, 0x3c
    rcx = t191;

    // 0x180c95fcc: mov r9, r8
    r9 = v6868;

    // 0x180c95fcf: shr r9, 0x20
    r9 = t192;

    // 0x180c95fd3: shr r9, cl
    r9 = t193;

    // 0x180c95fd6: xor r9, r8
    r9 = t194;

    // 0x180c95fd9: imul r9, rdi
    r9 = t195;

    // 0x180c95fdd: xor r9, rsi
    r9 = t196;

    // 0x180c95fea: xor r8, r9
    r8 = t197;

    // 0x180c95ff7: mov r9, rbx
    r9 = v6780;

    // 0x180c95ffe: xor r9, rdi
    r9 = t198;

    // 0x180c96001: imul r9, rdi
    r9 = t199;

    // 0x180c96005: mov rcx, r9
    rcx = v6946;

    // 0x180c96008: shr rcx, 0x3c
    rcx = t200;

    // 0x180c9600c: mov r10, r9
    r10 = v6946;

    // 0x180c9600f: shr r10, 0x20
    r10 = t201;

    // 0x180c96013: shr r10, cl
    r10 = t202;

    // 0x180c96016: xor r10, r9
    r10 = t203;

    // 0x180c96019: imul r10, rdi
    r10 = t204;

    // 0x180c9601d: xor r10, rsi
    r10 = t205;

    // 0x180c9602a: xor rcx, r10
    rcx = t206;

    // 0x180c9602f: or rcx, r8
    rcx = t207;

    // 0x180c96032: sete dil
    rdi = t208;

    // 0x180c96040: mov r9, rbx
    r9 = v6780;

    // 0x180c96043: xor r9, r8
    r9 = t209;

    // 0x180c96046: imul r9, r8
    r9 = t210;

    // 0x180c9604a: mov rcx, r9
    rcx = v7029;

    // 0x180c9604d: shr rcx, 0x3c
    rcx = t211;

    // 0x180c96051: mov r10, r9
    r10 = v7029;

    // 0x180c96054: shr r10, 0x20
    r10 = t212;

    // 0x180c96058: shr r10, cl
    r10 = t213;

    // 0x180c9605b: xor r10, r9
    r10 = t214;

    // 0x180c9605e: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v5081;

    // 0x180c96066: imul r10, r8
    r10 = t215;

    // 0x180c9606a: xor r10, rsi
    r10 = t216;

    // 0x180c9607f: sete cl
    rcx = t217;

    // 0x180c96082: and ecx, edi
    rcx = t218;

    // 0x180c96084: mov r15, rcx
    r15 = v7093;

    // 0x180c96095: mov r8, rbx
    r8 = v7065;

    // 0x180c96098: xor r8, rdi
    r8 = t219;

    // 0x180c9609b: imul r8, rdi
    r8 = t220;

    // 0x180c9609f: mov rcx, r8
    rcx = v7124;

    // 0x180c960a2: shr rcx, 0x3c
    rcx = t221;

    // 0x180c960a6: mov rsi, r8
    rsi = v7124;

    // 0x180c960a9: shr rsi, 0x20
    rsi = t222;

    // 0x180c960ad: shr rsi, cl
    rsi = t223;

    // 0x180c960b0: xor rsi, r8
    rsi = t224;

    // 0x180c960bd: mov r10, rbx
    r10 = v7065;

    // 0x180c960c0: xor r10, r9
    r10 = t225;

    // 0x180c960c3: imul r10, r9
    r10 = t226;

    // 0x180c960c7: mov rcx, r10
    rcx = v7171;

    // 0x180c960ca: shr rcx, 0x3c
    rcx = t227;

    // 0x180c960ce: mov r8, r10
    r8 = v7171;

    // 0x180c960d1: shr r8, 0x20
    r8 = t228;

    // 0x180c960d5: shr r8, cl
    r8 = t229;

    // 0x180c960d8: imul rsi, rdi
    rsi = t230;

    // 0x180c960dc: xor r8, r10
    r8 = t231;

    // 0x180c960df: imul r8, r9
    r8 = t232;

    // 0x180c960e3: xor r8, rsi
    r8 = t233;

    // 0x180c960f0: mov r9, rbx
    r9 = v7065;

    // 0x180c960f3: mov r14, rbx
    r14 = v7065;

    // 0x180c960f6: xor r9, rdi
    r9 = t234;

    // 0x180c960f9: imul r9, rdi
    r9 = t235;

    // 0x180c960fd: mov rcx, r9
    rcx = v7235;

    // 0x180c96100: shr rcx, 0x3c
    rcx = t236;

    // 0x180c96104: mov r10, r9
    r10 = v7235;

    // 0x180c96107: shr r10, 0x20
    r10 = t237;

    // 0x180c9610b: shr r10, cl
    r10 = t238;

    // 0x180c96118: xor rcx, r8
    rcx = t239;

    // 0x180c9611b: xor r10, r9
    r10 = t240;

    // 0x180c9611e: imul r10, rdi
    r10 = t241;

    // 0x180c96122: xor r10, rsi
    r10 = t242;

    // 0x180c9612f: xor r8, r10
    r8 = t243;

    // 0x180c96132: imul rdx, r15
    rdx = t244;

    // 0x180c96136: mov r9d, r11d
    r9 = t245;

    // 0x180c96139: and r9d, eax
    r9 = t246;

    // 0x180c9614a: sub rdi, rdx
    rdi = t247;

    // 0x180c9614d: imul rdi, r9
    rdi = t248;

    // 0x180c96151: or r8, rcx
    r8 = t249;

    // 0x180c96154: sete bl
    rbx = t250;

    // 0x180c96161: mov r9, r14
    r9 = v7226;

    // 0x180c96168: xor r9, r8
    r9 = t251;

    // 0x180c9616b: imul r9, r8
    r9 = t252;

    // 0x180c9616f: mov rcx, r9
    rcx = v7371;

    // 0x180c96172: shr rcx, 0x3c
    rcx = t253;

    // 0x180c96176: mov r10, r9
    r10 = v7371;

    // 0x180c96179: shr r10, 0x20
    r10 = t254;

    // 0x180c9617d: shr r10, cl
    r10 = t255;

    // 0x180c96180: xor r10, r9
    r10 = t256;

    // 0x180c96183: imul r10, r8
    r10 = t257;

    // 0x180c96187: and al, bl
    rax = t258;

    // 0x180c96189: xor r10, rsi
    r10 = t259;

    // 0x180c9619e: sete cl
    rcx = t260;

    // 0x180c961a1: movzx eax, al
    rax = t261;

    // 0x180c961a4: and ecx, eax
    rcx = t262;

    // 0x180c961a6: mov r9, rcx
    r9 = v7444;

    // 0x180c961b7: mov r8, r14
    r8 = v7226;

    // 0x180c961ba: xor r8, rax
    r8 = t263;

    // 0x180c961bd: imul r8, rax
    r8 = t264;

    // 0x180c961c1: mov rcx, r8
    rcx = v7475;

    // 0x180c961c4: shr rcx, 0x3c
    rcx = t265;

    // 0x180c961c8: mov r10, r8
    r10 = v7475;

    // 0x180c961cb: shr r10, 0x20
    r10 = t266;

    // 0x180c961cf: shr r10, cl
    r10 = t267;

    // 0x180c961d2: xor r10, r8
    r10 = t268;

    // 0x180c961d5: imul r10, rax
    r10 = t269;

    // 0x180c961d9: xor r10, rsi
    r10 = t270;

    // 0x180c961e0: add rdi, rdx
    rdi = t271;

    // 0x180c961e3: mov rax, r10
    rax = v7515;

    // 0x180c961e6: sub rax, rdi
    rax = t272;

    // 0x180c961f3: add rcx, rax
    rcx = t273;

    // 0x180c961f6: imul rcx, r9
    rcx = t274;

    // 0x180c961fa: mov rdx, rcx
    rdx = v7561;

    // 0x180c9620c: seta al
    rax = t275;

    // 0x180c9620f: add rdx, rdi
    rdx = t276;

    // 0x180c96212: mov rbx, rdx
    rbx = v7586;

    // 0x180c96215: mov r14, qword ptr [r12 + 0x170]
    r14 = v4963;

    // 0x180c96227: mov rdi, r14
    rdi = v7596;

    // 0x180c9622a: xor rdi, rsi
    rdi = t277;

    // 0x180c9622d: imul rdi, rsi
    rdi = t278;

    // 0x180c96231: mov rcx, rdi
    rcx = v7609;

    // 0x180c96234: shr rcx, 0x3c
    rcx = t279;

    // 0x180c96238: mov rdx, rdi
    rdx = v7609;

    // 0x180c9623b: shr rdx, 0x20
    rdx = t280;

    // 0x180c9623f: shr rdx, cl
    rdx = t281;

    // 0x180c9624c: mov r9, r14
    r9 = v7596;

    // 0x180c9624f: xor r9, r8
    r9 = t282;

    // 0x180c96252: imul r9, r8
    r9 = t283;

    // 0x180c96256: mov rcx, r9
    rcx = v7649;

    // 0x180c96259: shr rcx, 0x3c
    rcx = t284;

    // 0x180c9625d: mov r10, r9
    r10 = v7649;

    // 0x180c96260: shr r10, 0x20
    r10 = t285;

    // 0x180c96264: shr r10, cl
    r10 = t286;

    // 0x180c96267: xor rdx, rdi
    rdx = t287;

    // 0x180c9626a: imul rdx, rsi
    rdx = t288;

    // 0x180c9626e: xor r10, r9
    r10 = t289;

    // 0x180c96271: imul r10, r8
    r10 = t290;

    // 0x180c96275: xor r10, rdx
    r10 = t291;

    // 0x180c96282: xor rsi, r10
    rsi = t292;

    // 0x180c9628f: mov r8, r14
    r8 = v7596;

    // 0x180c96292: xor r8, rdi
    r8 = t293;

    // 0x180c96295: imul r8, rdi
    r8 = t294;

    // 0x180c96299: mov rcx, r8
    rcx = v7727;

    // 0x180c9629c: shr rcx, 0x3c
    rcx = t295;

    // 0x180c962a0: mov r9, r8
    r9 = v7727;

    // 0x180c962a3: shr r9, 0x20
    r9 = t296;

    // 0x180c962a7: shr r9, cl
    r9 = t297;

    // 0x180c962aa: xor r9, r8
    r9 = t298;

    // 0x180c962ad: imul r9, rdi
    r9 = t299;

    // 0x180c962b1: xor r9, rdx
    r9 = t300;

    // 0x180c962be: xor rcx, r9
    rcx = t301;

    // 0x180c962c1: mov edi, r11d
    rdi = t302;

    // 0x180c962c4: and edi, eax
    rdi = t303;

    // 0x180c962c6: movzx edi, dil
    rdi = t304;

    // 0x180c962d8: sub r8, rbx
    r8 = t305;

    // 0x180c962df: imul r8, rdi
    r8 = t306;

    // 0x180c962e3: mov r10, r8
    r10 = v7830;

    // 0x180c962e6: or rcx, rsi
    rcx = t307;

    // 0x180c962e9: sete sil
    rsi = t308;

    // 0x180c962f7: mov r8, r14
    r8 = v7596;

    // 0x180c962fa: xor r8, rdi
    r8 = t309;

    // 0x180c962fd: imul r8, rdi
    r8 = t310;

    // 0x180c96301: mov rcx, r8
    rcx = v7856;

    // 0x180c96304: shr rcx, 0x3c
    rcx = t311;

    // 0x180c96308: mov r9, r8
    r9 = v7856;

    // 0x180c9630b: shr r9, 0x20
    r9 = t312;

    // 0x180c9630f: shr r9, cl
    r9 = t313;

    // 0x180c96312: xor r9, r8
    r9 = t314;

    // 0x180c96315: imul r9, rdi
    r9 = t315;

    // 0x180c96319: and al, sil
    rax = t316;

    // 0x180c9631c: xor r9, rdx
    r9 = t317;

    // 0x180c96331: sete cl
    rcx = t318;

    // 0x180c96334: movzx eax, al
    rax = t319;

    // 0x180c96337: and ecx, eax
    rcx = t320;

    // 0x180c96339: mov r8, rcx
    r8 = v7929;

    // 0x180c9634a: mov rsi, r14
    rsi = v7596;

    // 0x180c9634d: xor rsi, rax
    rsi = t321;

    // 0x180c96350: imul rsi, rax
    rsi = t322;

    // 0x180c96354: mov rcx, rsi
    rcx = v7960;

    // 0x180c96357: shr rcx, 0x3c
    rcx = t323;

    // 0x180c9635b: mov rdi, rsi
    rdi = v7960;

    // 0x180c9635e: shr rdi, 0x20
    rdi = t324;

    // 0x180c96362: shr rdi, cl
    rdi = t325;

    // 0x180c96365: xor rdi, rsi
    rdi = t326;

    // 0x180c96368: imul rdi, rax
    rdi = t327;

    // 0x180c9636c: xor rdi, rdx
    rdi = t328;

    // 0x180c9636f: sub rdi, rbx
    rdi = t329;

    // 0x180c96372: sub rdi, r10
    rdi = t330;

    // 0x180c96375: mov rbx, r10
    rbx = v7834;

    // 0x180c96386: add r10, rdi
    r10 = t331;

    // 0x180c96389: imul r10, r8
    r10 = t332;

    // 0x180c9639e: seta r15b
    r15 = t333;

    // 0x180c963ac: mov rsi, r14
    rsi = v7596;

    // 0x180c963af: xor rsi, rax
    rsi = t334;

    // 0x180c963b2: imul rsi, rax
    rsi = t335;

    // 0x180c963b6: mov rcx, rsi
    rcx = v8084;

    // 0x180c963b9: shr rcx, 0x3c
    rcx = t336;

    // 0x180c963bd: mov rdx, rsi
    rdx = v8084;

    // 0x180c963c0: shr rdx, 0x20
    rdx = t337;

    // 0x180c963c4: shr rdx, cl
    rdx = t338;

    // 0x180c963cb: mov rcx, qword ptr [r12]
    rcx = v6480;

    // 0x180c963d3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v4930;

    // 0x180c963e5: mov r9, qword ptr [r12 + 0x80]
    r9 = v5017;

    // 0x180c963f7: mov rdi, qword ptr [rbp - 8]
    rdi = v6657;

    // 0x180c963ff: xor rdx, rsi
    rdx = t339;

    // 0x180c96402: imul rdx, rax
    rdx = t340;

    // 0x180c96410: mov rdi, r14
    rdi = v7596;

    // 0x180c96413: xor rdi, rax
    rdi = t341;

    // 0x180c96416: imul rdi, rax
    rdi = t342;

    // 0x180c9641a: mov rcx, rdi
    rcx = v8202;

    // 0x180c9641d: shr rcx, 0x3c
    rcx = t343;

    // 0x180c96421: mov rsi, rdi
    rsi = v8202;

    // 0x180c96424: shr rsi, 0x20
    rsi = t344;

    // 0x180c96428: shr rsi, cl
    rsi = t345;

    // 0x180c9642b: xor rsi, rdi
    rsi = t346;

    // 0x180c9642e: imul rsi, rax
    rsi = t347;

    // 0x180c96432: xor rsi, rdx
    rsi = t348;

    // 0x180c9643f: mov r13, r14
    r13 = v7596;

    // 0x180c96442: xor r13, rax
    r13 = t349;

    // 0x180c96445: imul r13, rax
    r13 = t350;

    // 0x180c96449: mov rcx, r13
    rcx = v8260;

    // 0x180c9644c: shr rcx, 0x3c
    rcx = t351;

    // 0x180c96450: mov rdi, r13
    rdi = v8260;

    // 0x180c96453: shr rdi, 0x20
    rdi = t352;

    // 0x180c96457: shr rdi, cl
    rdi = t353;

    // 0x180c96464: xor rcx, rsi
    rcx = t354;

    // 0x180c96467: xor rdi, r13
    rdi = t355;

    // 0x180c9646a: imul rdi, rax
    rdi = t356;

    // 0x180c9646e: xor rdi, rdx
    rdi = t357;

    // 0x180c9647b: xor rax, rdi
    rax = t358;

    // 0x180c9647e: mov r13d, r11d
    r13 = t359;

    // 0x180c96481: and r13b, r15b
    r13 = t360;

    // 0x180c96484: lea rsi, [rbx + r10]
    rsi = t361;

    // 0x180c96488: add rsi, qword ptr [rbp - 0x10]
    rsi = t362;

    // 0x180c96496: sub rdi, rsi
    rdi = t363;

    // 0x180c96499: movzx r8d, r13b
    r8 = t364;

    // 0x180c964a1: imul rdi, r8
    rdi = t365;

    // 0x180c964a5: or rax, rcx
    rax = t366;

    // 0x180c964a8: sete al
    rax = t367;

    // 0x180c964b5: mov rbx, r14
    rbx = v7596;

    // 0x180c964b8: xor rbx, r13
    rbx = t368;

    // 0x180c964bb: imul rbx, r13
    rbx = t369;

    // 0x180c964bf: mov rcx, rbx
    rcx = v8394;

    // 0x180c964c2: shr rcx, 0x3c
    rcx = t370;

    // 0x180c964c6: mov r11, rbx
    r11 = v8394;

    // 0x180c964c9: shr r11, 0x20
    r11 = t371;

    // 0x180c964cd: shr r11, cl
    r11 = t372;

    // 0x180c964da: mov r8, qword ptr [rbp - 0x88]
    r8 = v6715;

    // 0x180c964e1: mov r12, qword ptr [rbp - 0x28]
    r12 = v7226;

    // 0x180c964e9: xor r11, rbx
    r11 = t373;

    // 0x180c964ec: imul r11, r13
    r11 = t374;

    // 0x180c964f0: and al, r15b
    rax = t375;

    // 0x180c964f3: xor r11, rdx
    r11 = t376;

    // 0x180c96506: sete r8b
    r8 = t377;

    // 0x180c9650a: movzx eax, al
    rax = t378;

    // 0x180c9650d: and r8d, eax
    r8 = t379;

    // 0x180c9651a: mov rbx, r14
    rbx = v7596;

    // 0x180c9651d: xor rbx, r11
    rbx = t380;

    // 0x180c96520: imul rbx, r11
    rbx = t381;

    // 0x180c96524: mov rcx, rbx
    rcx = v8503;

    // 0x180c96527: shr rcx, 0x3c
    rcx = t382;

    // 0x180c9652b: mov rax, rbx
    rax = v8503;

    // 0x180c9652e: shr rax, 0x20
    rax = t383;

    // 0x180c96532: shr rax, cl
    rax = t384;

    // 0x180c96535: xor rax, rbx
    rax = t385;

    // 0x180c96538: imul rax, r11
    rax = t386;

    // 0x180c9653c: xor rax, rdx
    rax = t387;

    // 0x180c9653f: mov rcx, rax
    rcx = v8543;

    // 0x180c96542: sub rcx, qword ptr [rbp - 0x10]
    rcx = t388;

    // 0x180c96546: sub rcx, qword ptr [rbp - 0x30]
    rcx = t389;

    // 0x180c9654a: sub rcx, r10
    rcx = t390;

    // 0x180c9654d: sub rcx, rdi
    rcx = t391;

    // 0x180c9655a: add rdx, rcx
    rdx = t392;

    // 0x180c9655d: add rsi, qword ptr [rbp - 0x20]
    rsi = t393;

    // 0x180c96561: add rsi, rdi
    rsi = t394;

    // 0x180c9656e: add rcx, rsi
    rcx = t395;

    // 0x180c96571: imul rdx, r8
    rdx = t396;

    // 0x180c96575: add rcx, rdx
    rcx = t397;

    // 0x180c96578: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7796;

    // 0x180c9657c: mov r15, qword ptr [rbp - 8]
    r15 = v8357;

    // 0x180c96580: or rdx, r15
    rdx = t398;

    // 0x180c96583: or rdx, qword ptr [rbp - 0x70]
    rdx = t399;

    // 0x180c96587: mov r12, qword ptr [rbp - 0x38]
    r12 = v6457;

    // 0x180c9658f: mov r10, qword ptr [rbp - 0x40]
    r10 = v8137;

    // 0x180c96593: mov rsi, r10
    rsi = v8663;

    // 0x180c96596: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6780;

    // 0x180c9659a: sub rsi, rdi
    rsi = t400;

    // 0x180c9659d: mov r11, qword ptr [rbp - 0x68]
    r11 = v7308;

    // 0x180c965a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7444;

    // 0x180c965a5: or r11, rbx
    r11 = t401;

    // 0x180c965a8: mov r13, qword ptr [rbp - 0x50]
    r13 = v7929;

    // 0x180c965ac: or rdx, r13
    rdx = t402;

    // 0x180c965af: or rdx, r11
    rdx = t403;

    // 0x180c965b2: or rdx, r8
    rdx = t404;

    // 0x180c965b5: imul rsi, rdx
    rsi = t405;

    // 0x180c965b9: add rsi, rdi
    rsi = t406;

    // 0x180c965c1: mov rsi, rdi
    rsi = v8667;

    // 0x180c965c4: sub r14, rdi
    r14 = t407;

    // 0x180c965c7: imul r14, rdx
    r14 = t408;

    // 0x180c965cb: add r14, rdi
    r14 = t409;

    // 0x180c965ce: sub rsi, r9
    rsi = t410;

    // 0x180c965d1: imul rsi, rdx
    rsi = t411;

    // 0x180c965d5: add rsi, r9
    rsi = t412;

    // 0x180c965dd: mov esi, r10d
    rsi = t413;

    // 0x180c965e0: sub r9, rsi
    r9 = t414;

    // 0x180c965e3: imul r9, rdx
    r9 = t415;

    // 0x180c965e7: add r9, rsi
    r9 = t416;

    // 0x180c965fc: mov r9, qword ptr [rbp - 0x48]
    r9 = v6566;

    // 0x180c96600: xor rsi, r9
    rsi = t417;

    // 0x180c96603: mov r10, qword ptr [rbp - 0x28]
    r10 = v7226;

    // 0x180c96607: sub r10, rsi
    r10 = t418;

    // 0x180c96614: add rdi, r10
    rdi = t419;

    // 0x180c96617: imul rdi, rdx
    rdi = t420;

    // 0x180c96625: add rdx, rsi
    rdx = t421;

    // 0x180c96628: add rdx, rdi
    rdx = t422;

    // 0x180c96645: xor rdx, r9
    rdx = t423;

    // 0x180c96652: xor rdi, r9
    rdi = t424;

    // 0x180c96655: sub rdi, rdx
    rdi = t425;

    // 0x180c96662: add rsi, rdi
    rsi = t426;

    // 0x180c9666f: add rdi, qword ptr [rbp - 0x78]
    rdi = t427;

    // 0x180c96673: imul rdi, rbx
    rdi = t428;

    // 0x180c9667d: sub r9, rdi
    r9 = t429;

    // 0x180c96680: imul r9, r15
    r9 = t430;

    // 0x180c96684: sub rax, rdi
    rax = t431;

    // 0x180c96687: sub rax, r9
    rax = t432;

    // 0x180c96694: add r10, rax
    r10 = t433;

    // 0x180c96697: imul r10, r8
    r10 = t434;

    // 0x180c9669b: or r8, r15
    r8 = t435;

    // 0x180c966a8: add rax, rdx
    rax = t436;

    // 0x180c966ab: imul rsi, r8
    rsi = t437;

    // 0x180c966af: add rax, rsi
    rax = t438;

    // 0x180c966ba: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8150;

    // 0x180c966be: mov rax, qword ptr [rbp - 0x20]
    rax = v8124;

    // 0x180c966c2: add rax, rbx
    rax = t439;

    // 0x180c966c5: add rax, rdi
    rax = t440;

    // 0x180c966c8: add rax, r9
    rax = t441;

    // 0x180c966cb: mov rdx, rax
    rdx = v9050;

    // 0x180c966d8: add rax, rdx
    rax = t442;

    // 0x180c966db: add rax, r10
    rax = t443;

    // 0x180c966e6: mov rdi, r13
    rdi = v8688;

    // 0x180c966e9: or rdi, qword ptr [rbp - 0x18]
    rdi = t444;

    // 0x180c966f7: imul rax, r11
    rax = t445;

    // 0x180c9670c: imul rsi, r11
    rsi = t446;

    // 0x180c9671a: add rdx, rsi
    rdx = t447;

    // 0x180c9671d: imul rdx, rdi
    rdx = t448;

    // 0x180c96721: sub rsi, rdx
    rsi = t449;

    // 0x180c96724: mov rdi, rsi
    rdi = v9132;

    // 0x180c96731: add rsi, rdi
    rsi = t450;

    // 0x180c96734: imul rsi, r8
    rsi = t451;

    // 0x180c96738: add rax, rbx
    rax = t452;

    // 0x180c9673b: add rax, rdx
    rax = t453;

    // 0x180c9673e: add rax, rsi
    rax = t454;

    // 0x180c9674b: add rdx, rax
    rdx = t455;

    // 0x180c9674e: add rdx, rcx
    rdx = t456;

    // 0x180c96758: pop rbp
    rbp = v5421;

    // 0x1803e58ce: mov rsp, r12
    rsp = v8650;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8715;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8768;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8802;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8866;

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
    rax = v8748;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180074d0d: mov rsi, r9
    rsi = v9252;

    // 0x180074d10: mov rdi, r8
    rdi = v9230;

    // 0x180074d13: mov r8d, edx
    r8 = t457;

    // 0x180074d16: mov rdx, rcx
    rdx = v9238;

    // 0x180074d23: mov r10, r9
    r10 = v9252;

    // 0x180074d26: imul r10, rax
    r10 = t458;

    // 0x180074d2a: mov r14, r10
    r14 = v9371;

    // 0x180074d2d: shr r14, 0x20
    r14 = t459;

    // 0x180074d31: mov rcx, r10
    rcx = v9371;

    // 0x180074d34: shr rcx, 0x3c
    rcx = t460;

    // 0x180074d38: shr r14, cl
    r14 = t461;

    // 0x180074d3b: mov r9d, dword ptr [rsp + 0x70]
    r9 = t462;

    // 0x180074d40: xor r14, r10
    r14 = t463;

    // 0x180074d43: imul r14, rax
    r14 = t464;

    // 0x180074d47: xor r14, rsi
    r14 = t465;

    // 0x180074d54: imul rax, r14
    rax = t466;

    // 0x180074d5f: neg rax
    rax = t467;

    // 0x180074d6c: imul r10, r14
    r10 = t468;

    // 0x180074d7a: xor r11, r10
    r11 = t469;

    // 0x180074d7d: imul r11, qword ptr [rcx + rax]
    r11 = 0x0;

    // 0x180074d8c: imul rax, r14
    rax = t470;

    // 0x180074d9a: xor rcx, rax
    rcx = t471;

    // 0x180074d9d: add rcx, r11
    rcx = v9464;

    // 0x180074daa: imul rax, r14
    rax = t472;

    // 0x180074db8: xor r10, rax
    r10 = t473;

    // 0x180074dbb: xor r10, rcx
    r10 = t474;

    // 0x180074dbe: mov rcx, rdi
    rcx = v9360;

    // 0x180074dc1: call r10
    rsp = 0x7fff001fef70;

    // 0x1803f5731: call 0x180390136
    *(uint64_t*)0x7fff001fee38 = 0x1803f5736;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t482;
    *(uint8_t*)0x7fff001fee7e = t483;
    *(uint8_t*)0x7fff001fee7d = t484;
    *(uint8_t*)0x7fff001fee7c = t485;
    *(uint8_t*)0x7fff001fee7b = t486;
    *(uint8_t*)0x7fff001fee7a = t487;
    *(uint8_t*)0x7fff001fee79 = t488;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t496;
    *(uint8_t*)0x7fff001feebe = t497;
    *(uint8_t*)0x7fff001feebd = t498;
    *(uint8_t*)0x7fff001feebc = t499;
    *(uint8_t*)0x7fff001feebb = t500;
    *(uint8_t*)0x7fff001feeba = t501;
    *(uint8_t*)0x7fff001feeb9 = t502;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t510;
    *(uint8_t*)0x7fff001feee6 = t511;
    *(uint8_t*)0x7fff001feee5 = t512;
    *(uint8_t*)0x7fff001feee4 = t513;
    *(uint8_t*)0x7fff001feee3 = t514;
    *(uint8_t*)0x7fff001feee2 = t515;
    *(uint8_t*)0x7fff001feee1 = t516;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t517;
    *(uint8_t*)0x7fff001feefe = t518;
    *(uint8_t*)0x7fff001feefd = t519;
    *(uint8_t*)0x7fff001feefc = t520;
    *(uint8_t*)0x7fff001feefb = t521;
    *(uint8_t*)0x7fff001feefa = t522;
    *(uint8_t*)0x7fff001feef9 = t523;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t538;
    *(uint8_t*)0x7fff001fef66 = t539;
    *(uint8_t*)0x7fff001fef65 = t540;
    *(uint8_t*)0x7fff001fef64 = t541;
    *(uint8_t*)0x7fff001fef63 = t542;
    *(uint8_t*)0x7fff001fef62 = t543;
    *(uint8_t*)0x7fff001fef61 = t544;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t545;
    *(uint8_t*)0x7fff001fef7e = t546;
    *(uint8_t*)0x7fff001fef7d = t547;
    *(uint8_t*)0x7fff001fef7c = t548;
    *(uint8_t*)0x7fff001fef7b = t549;
    *(uint8_t*)0x7fff001fef7a = t550;
    *(uint8_t*)0x7fff001fef79 = t551;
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
    *(uint8_t*)0x7fff001fefbf = t552;
    *(uint8_t*)0x7fff001fefbe = t553;
    *(uint8_t*)0x7fff001fefbd = t554;
    *(uint8_t*)0x7fff001fefbc = t555;
    *(uint8_t*)0x7fff001fefbb = t556;
    *(uint8_t*)0x7fff001fefba = t557;
    *(uint8_t*)0x7fff001fefb9 = t558;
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

    // 0x1803f5740: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813ed2b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813ed2c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c95e91: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c95eca: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x145b7910a9112d6a;

    // 0x180c95f11: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x180c95f3c: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2945;

    // 0x180c95ffa: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v3010;

    // 0x180c96077: cmp r10, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x180c96082: and ecx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x180c96087: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t568;
    *(uint8_t*)0x7fff001fedc6 = t569;
    *(uint8_t*)0x7fff001fedc5 = t570;
    *(uint8_t*)0x7fff001fedc4 = t571;
    *(uint8_t*)0x7fff001fedc3 = t572;
    *(uint8_t*)0x7fff001fedc2 = t573;
    *(uint8_t*)0x7fff001fedc1 = t574;
    *(uint64_t*)0x7fff001fedc0 = v3323;

    // 0x180c9613c: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3536;

    // 0x180c96164: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t575;
    *(uint8_t*)0x7fff001fee0e = t576;
    *(uint8_t*)0x7fff001fee0d = t577;
    *(uint8_t*)0x7fff001fee0c = t578;
    *(uint8_t*)0x7fff001fee0b = t579;
    *(uint8_t*)0x7fff001fee0a = t580;
    *(uint8_t*)0x7fff001fee09 = t581;
    *(uint64_t*)0x7fff001fee08 = v3456;

    // 0x180c96196: cmp r10, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x180c961a1: movzx eax, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x180c961a4: and ecx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x180c961a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t586;
    *(uint8_t*)0x7fff001fedd6 = t587;
    *(uint8_t*)0x7fff001fedd5 = t588;
    *(uint8_t*)0x7fff001fedd4 = t589;
    *(uint8_t*)0x7fff001fedd3 = t590;
    *(uint8_t*)0x7fff001fedd2 = t591;
    *(uint8_t*)0x7fff001fedd1 = t592;
    *(uint64_t*)0x7fff001fedd0 = v3672;

    // 0x180c961dc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t593;
    *(uint8_t*)0x7fff001fedbe = t594;
    *(uint8_t*)0x7fff001fedbd = t595;
    *(uint8_t*)0x7fff001fedbc = t596;
    *(uint8_t*)0x7fff001fedbb = t597;
    *(uint8_t*)0x7fff001fedba = t598;
    *(uint8_t*)0x7fff001fedb9 = t599;
    *(uint64_t*)0x7fff001fedb8 = v3743;

    // 0x180c96209: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf7b7cf485a5ba448;

    // 0x180c962ca: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4020;

    // 0x180c962db: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v3822;

    // 0x180c96329: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x14c4bff2aab1a8d0;

    // 0x180c9633c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4150;

    // 0x180c96378: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4058;

    // 0x180c96397: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x180c9639b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd830c3561d8a7f82;

    // 0x180c963c7: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180c963cf: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4345;

    // 0x180c963d8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t607;
    *(uint8_t*)0x7fff001fedf6 = t608;
    *(uint8_t*)0x7fff001fedf5 = t609;
    *(uint8_t*)0x7fff001fedf4 = t610;
    *(uint8_t*)0x7fff001fedf3 = t611;
    *(uint8_t*)0x7fff001fedf2 = t612;
    *(uint8_t*)0x7fff001fedf1 = t613;
    *(uint64_t*)0x7fff001fedf0 = v4358;

    // 0x180c963e1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4371;

    // 0x180c963fb: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001feda0 = v4388;

    // 0x180c9649d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4575;

    // 0x180c964e5: mov dword ptr [rcx + r8], r12d
    *(uint8_t*)0x7fff001feda3 = t614;
    *(uint8_t*)0x7fff001feda2 = t615;
    *(uint8_t*)0x7fff001feda1 = t616;
    *(uint32_t*)0x7fff001feda0 = t617;

    // 0x180c96503: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf04011e4a7e773ba;

    // 0x180c9658b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t618;
    *(uint8_t*)0x7fff001fee46 = t619;
    *(uint8_t*)0x7fff001fee45 = t620;
    *(uint8_t*)0x7fff001fee44 = t621;
    *(uint8_t*)0x7fff001fee43 = t622;
    *(uint8_t*)0x7fff001fee42 = t623;
    *(uint8_t*)0x7fff001fee41 = t624;
    *(uint64_t*)0x7fff001fee40 = v4839;

    // 0x180c965bc: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t625;
    *(uint8_t*)0x7fff001fee7e = t626;
    *(uint8_t*)0x7fff001fee7d = t627;
    *(uint8_t*)0x7fff001fee7c = t628;
    *(uint8_t*)0x7fff001fee7b = t629;
    *(uint8_t*)0x7fff001fee7a = t630;
    *(uint8_t*)0x7fff001fee79 = t631;
    *(uint64_t*)0x7fff001fee78 = v4930;

    // 0x180c965d8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v4983;

    // 0x180c965dd: mov esi, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x180c965ea: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t640;
    *(uint8_t*)0x7fff001feec6 = t641;
    *(uint8_t*)0x7fff001feec5 = t642;
    *(uint8_t*)0x7fff001feec4 = t643;
    *(uint8_t*)0x7fff001feec3 = t644;
    *(uint8_t*)0x7fff001feec2 = t645;
    *(uint8_t*)0x7fff001feec1 = t646;
    *(uint64_t*)0x7fff001feec0 = v5017;

    // 0x180c9662b: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t647;
    *(uint8_t*)0x7fff001fef0e = t648;
    *(uint8_t*)0x7fff001fef0d = t649;
    *(uint8_t*)0x7fff001fef0c = t650;
    *(uint8_t*)0x7fff001fef0b = t651;
    *(uint8_t*)0x7fff001fef0a = t652;
    *(uint8_t*)0x7fff001fef09 = t653;
    *(uint64_t*)0x7fff001fef08 = v5081;

    // 0x180c96633: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t654;
    *(uint8_t*)0x7fff001fefb6 = t655;
    *(uint8_t*)0x7fff001fefb5 = t656;
    *(uint8_t*)0x7fff001fefb4 = t657;
    *(uint8_t*)0x7fff001fefb3 = t658;
    *(uint8_t*)0x7fff001fefb2 = t659;
    *(uint8_t*)0x7fff001fefb1 = t660;
    *(uint64_t*)0x7fff001fefb0 = v4963;

    // 0x180c966b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v5226;

    // 0x180c966de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v5285;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5425;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2075;
    *(uint8_t*)0x7fff001fee16 = v2076;
    *(uint8_t*)0x7fff001fee15 = v2077;
    *(uint8_t*)0x7fff001fee14 = v2078;
    *(uint8_t*)0x7fff001fee13 = v2079;
    *(uint8_t*)0x7fff001fee12 = v2080;
    *(uint8_t*)0x7fff001fee11 = v2081;
    *(uint8_t*)0x7fff001fee0f = v4868;
    *(uint8_t*)0x7fff001fee0e = v4869;
    *(uint8_t*)0x7fff001fee0d = v4870;
    *(uint8_t*)0x7fff001fee0c = v4871;
    *(uint8_t*)0x7fff001fee0b = v4872;
    *(uint8_t*)0x7fff001fee0a = v4873;
    *(uint8_t*)0x7fff001fee09 = v4874;
    *(uint128_t*)0x7fff001fee08 = v5458;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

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
    *(uint128_t*)0x7fff001fee18 = 0x2;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t669;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = v4939;
    *(uint8_t*)0x7fff001fee46 = v4940;
    *(uint8_t*)0x7fff001fee45 = v4941;
    *(uint8_t*)0x7fff001fee44 = v4942;
    *(uint8_t*)0x7fff001fee43 = v4943;
    *(uint8_t*)0x7fff001fee42 = v4944;
    *(uint8_t*)0x7fff001fee41 = v4945;
    *(uint8_t*)0x7fff001fee3f = v2146;
    *(uint8_t*)0x7fff001fee3e = v2147;
    *(uint8_t*)0x7fff001fee3d = v2148;
    *(uint8_t*)0x7fff001fee3c = v2149;
    *(uint8_t*)0x7fff001fee3b = v2150;
    *(uint8_t*)0x7fff001fee3a = v2151;
    *(uint8_t*)0x7fff001fee39 = v2152;
    *(uint128_t*)0x7fff001fee38 = v5573;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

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
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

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
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x7f;
    *(uint8_t*)0x7fff001fee5a = 0xff;
    *(uint8_t*)0x7fff001fee59 = 0xb6;
    *(uint128_t*)0x7fff001fee58 = 0x17fffb669;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v4992;
    *(uint8_t*)0x7fff001fee86 = v4993;
    *(uint8_t*)0x7fff001fee85 = v4994;
    *(uint8_t*)0x7fff001fee84 = v4995;
    *(uint8_t*)0x7fff001fee83 = v4996;
    *(uint8_t*)0x7fff001fee82 = v4997;
    *(uint8_t*)0x7fff001fee81 = v4998;
    *(uint8_t*)0x7fff001fee7f = v2275;
    *(uint8_t*)0x7fff001fee7e = v2276;
    *(uint8_t*)0x7fff001fee7d = v2277;
    *(uint8_t*)0x7fff001fee7c = v2278;
    *(uint8_t*)0x7fff001fee7b = v2279;
    *(uint8_t*)0x7fff001fee7a = v2280;
    *(uint8_t*)0x7fff001fee79 = v2281;
    *(uint128_t*)0x7fff001fee78 = v5726;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t671;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v2316;
    *(uint8_t*)0x7fff001fee96 = v2317;
    *(uint8_t*)0x7fff001fee95 = v2318;
    *(uint8_t*)0x7fff001fee94 = v2319;
    *(uint8_t*)0x7fff001fee93 = v2320;
    *(uint8_t*)0x7fff001fee92 = v2321;
    *(uint8_t*)0x7fff001fee91 = v2322;
    *(uint8_t*)0x7fff001fee8f = v5026;
    *(uint8_t*)0x7fff001fee8e = v5027;
    *(uint8_t*)0x7fff001fee8d = v5028;
    *(uint8_t*)0x7fff001fee8c = v5029;
    *(uint8_t*)0x7fff001fee8b = v5030;
    *(uint8_t*)0x7fff001fee8a = v5031;
    *(uint8_t*)0x7fff001fee89 = v5032;
    *(uint128_t*)0x7fff001fee88 = v5765;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t672;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2365;
    *(uint8_t*)0x7fff001feeb6 = v2366;
    *(uint8_t*)0x7fff001feeb5 = v2367;
    *(uint8_t*)0x7fff001feeb4 = v2368;
    *(uint8_t*)0x7fff001feeb3 = v2369;
    *(uint8_t*)0x7fff001feeb2 = v2370;
    *(uint8_t*)0x7fff001feeb1 = v2371;
    *(uint8_t*)0x7fff001feeb0 = v2372;
    *(uint8_t*)0x7fff001feeaf = v2346;
    *(uint8_t*)0x7fff001feeae = v2347;
    *(uint8_t*)0x7fff001feead = v2348;
    *(uint8_t*)0x7fff001feeac = v2349;
    *(uint8_t*)0x7fff001feeab = v2350;
    *(uint8_t*)0x7fff001feeaa = v2351;
    *(uint8_t*)0x7fff001feea9 = v2352;
    *(uint128_t*)0x7fff001feea8 = v5842;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t673;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = v2376;
    *(uint8_t*)0x7fff001feec6 = v2377;
    *(uint8_t*)0x7fff001feec5 = v2378;
    *(uint8_t*)0x7fff001feec4 = v2379;
    *(uint8_t*)0x7fff001feec3 = v2380;
    *(uint8_t*)0x7fff001feec2 = v2381;
    *(uint8_t*)0x7fff001feec1 = v2382;
    *(uint8_t*)0x7fff001feebf = v2357;
    *(uint8_t*)0x7fff001feebe = v2358;
    *(uint8_t*)0x7fff001feebd = v2359;
    *(uint8_t*)0x7fff001feebc = v2360;
    *(uint8_t*)0x7fff001feebb = v2361;
    *(uint8_t*)0x7fff001feeba = v2362;
    *(uint8_t*)0x7fff001feeb9 = v2363;
    *(uint128_t*)0x7fff001feeb8 = v5881;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t674;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = v5090;
    *(uint8_t*)0x7fff001feed6 = v5091;
    *(uint8_t*)0x7fff001feed5 = v5092;
    *(uint8_t*)0x7fff001feed4 = v5093;
    *(uint8_t*)0x7fff001feed3 = v5094;
    *(uint8_t*)0x7fff001feed2 = v5095;
    *(uint8_t*)0x7fff001feed1 = v5096;
    *(uint8_t*)0x7fff001feecf = v2401;
    *(uint8_t*)0x7fff001feece = v2402;
    *(uint8_t*)0x7fff001feecd = v2403;
    *(uint8_t*)0x7fff001feecc = v2404;
    *(uint8_t*)0x7fff001feecb = v2405;
    *(uint8_t*)0x7fff001feeca = v2406;
    *(uint8_t*)0x7fff001feec9 = v2407;
    *(uint128_t*)0x7fff001feec8 = v5920;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t675;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2475;
    *(uint8_t*)0x7fff001fef06 = v2476;
    *(uint8_t*)0x7fff001fef05 = v2477;
    *(uint8_t*)0x7fff001fef04 = v2478;
    *(uint8_t*)0x7fff001fef03 = v2479;
    *(uint8_t*)0x7fff001fef02 = v2480;
    *(uint8_t*)0x7fff001fef01 = v2481;
    *(uint8_t*)0x7fff001feeff = v2464;
    *(uint8_t*)0x7fff001feefe = v2465;
    *(uint8_t*)0x7fff001feefd = v2466;
    *(uint8_t*)0x7fff001feefc = v2467;
    *(uint8_t*)0x7fff001feefb = v2468;
    *(uint8_t*)0x7fff001feefa = v2469;
    *(uint8_t*)0x7fff001feef9 = v2470;
    *(uint128_t*)0x7fff001feef8 = v6035;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t676;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = v2543;
    *(uint8_t*)0x7fff001fef36 = v2544;
    *(uint8_t*)0x7fff001fef35 = v2545;
    *(uint8_t*)0x7fff001fef34 = v2546;
    *(uint8_t*)0x7fff001fef33 = v2547;
    *(uint8_t*)0x7fff001fef32 = v2548;
    *(uint8_t*)0x7fff001fef31 = v2549;
    *(uint8_t*)0x7fff001fef2f = v2524;
    *(uint8_t*)0x7fff001fef2e = v2525;
    *(uint8_t*)0x7fff001fef2d = v2526;
    *(uint8_t*)0x7fff001fef2c = v2527;
    *(uint8_t*)0x7fff001fef2b = v2528;
    *(uint8_t*)0x7fff001fef2a = v2529;
    *(uint8_t*)0x7fff001fef29 = v2530;
    *(uint128_t*)0x7fff001fef28 = v6150;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t677;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = v2554;
    *(uint8_t*)0x7fff001fef46 = v2555;
    *(uint8_t*)0x7fff001fef45 = v2556;
    *(uint8_t*)0x7fff001fef44 = v2557;
    *(uint8_t*)0x7fff001fef43 = v2558;
    *(uint8_t*)0x7fff001fef42 = v2559;
    *(uint8_t*)0x7fff001fef41 = v2560;
    *(uint8_t*)0x7fff001fef3f = v2535;
    *(uint8_t*)0x7fff001fef3e = v2536;
    *(uint8_t*)0x7fff001fef3d = v2537;
    *(uint8_t*)0x7fff001fef3c = v2538;
    *(uint8_t*)0x7fff001fef3b = v2539;
    *(uint8_t*)0x7fff001fef3a = v2540;
    *(uint8_t*)0x7fff001fef39 = v2541;
    *(uint128_t*)0x7fff001fef38 = v6189;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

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
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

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
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x1803905c4: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t678;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = v2633;
    *(uint8_t*)0x7fff001fef86 = v2634;
    *(uint8_t*)0x7fff001fef85 = v2635;
    *(uint8_t*)0x7fff001fef84 = v2636;
    *(uint8_t*)0x7fff001fef83 = v2637;
    *(uint8_t*)0x7fff001fef82 = v2638;
    *(uint8_t*)0x7fff001fef81 = v2639;
    *(uint8_t*)0x7fff001fef7f = v5101;
    *(uint8_t*)0x7fff001fef7e = v5102;
    *(uint8_t*)0x7fff001fef7d = v5103;
    *(uint8_t*)0x7fff001fef7c = v5104;
    *(uint8_t*)0x7fff001fef7b = v5105;
    *(uint8_t*)0x7fff001fef7a = v5106;
    *(uint8_t*)0x7fff001fef79 = v5107;
    *(uint128_t*)0x7fff001fef78 = v6342;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x1803905c9: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0xffffffffffffffc80000000000000000;

    // 0x1803905d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810531e0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee0f = t679;
    *(uint8_t*)0x7fff001fee0e = t680;
    *(uint8_t*)0x7fff001fee0d = t681;
    *(uint8_t*)0x7fff001fee0c = t682;
    *(uint8_t*)0x7fff001fee0b = t683;
    *(uint8_t*)0x7fff001fee0a = t684;
    *(uint8_t*)0x7fff001fee09 = t685;
    *(uint64_t*)0x7fff001fee08 = v6480;

    // 0x1810531f1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefa7 = t686;
    *(uint8_t*)0x7fff001fefa6 = t687;
    *(uint8_t*)0x7fff001fefa5 = t688;
    *(uint8_t*)0x7fff001fefa4 = t689;
    *(uint8_t*)0x7fff001fefa3 = t690;
    *(uint8_t*)0x7fff001fefa2 = t691;
    *(uint8_t*)0x7fff001fefa1 = t692;
    *(uint64_t*)0x7fff001fefa0 = v6501;

    // 0x180c95e91: push rbp
    *(uint8_t*)0x7fff001fedf7 = t693;
    *(uint8_t*)0x7fff001fedf6 = t694;
    *(uint8_t*)0x7fff001fedf5 = t695;
    *(uint8_t*)0x7fff001fedf4 = t696;
    *(uint8_t*)0x7fff001fedf3 = t697;
    *(uint8_t*)0x7fff001fedf2 = t698;
    *(uint8_t*)0x7fff001fedf1 = t699;
    *(uint64_t*)0x7fff001fedf0 = v5421;

    // 0x180c95eca: cmp r11, rdx
    *(bytes<0>*)<sym> = t700;

    // 0x180c95f11: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fedef = t701;
    *(uint8_t*)0x7fff001fedee = t702;
    *(uint8_t*)0x7fff001feded = t703;
    *(uint8_t*)0x7fff001fedec = t704;
    *(uint8_t*)0x7fff001fedeb = t705;
    *(uint8_t*)0x7fff001fedea = t706;
    *(uint8_t*)0x7fff001fede9 = t707;
    *(uint64_t*)0x7fff001fede8 = v6657;

    // 0x180c95f3c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fed6f = t708;
    *(uint8_t*)0x7fff001fed6e = t709;
    *(uint8_t*)0x7fff001fed6d = t710;
    *(uint8_t*)0x7fff001fed6c = t711;
    *(uint8_t*)0x7fff001fed6b = t712;
    *(uint8_t*)0x7fff001fed6a = t713;
    *(uint8_t*)0x7fff001fed69 = t714;
    *(uint64_t*)0x7fff001fed68 = v6715;

    // 0x180c95ffa: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fed77 = t715;
    *(uint8_t*)0x7fff001fed76 = t716;
    *(uint8_t*)0x7fff001fed75 = t717;
    *(uint8_t*)0x7fff001fed74 = t718;
    *(uint8_t*)0x7fff001fed73 = t719;
    *(uint8_t*)0x7fff001fed72 = t720;
    *(uint8_t*)0x7fff001fed71 = t721;
    *(uint64_t*)0x7fff001fed70 = v6780;

    // 0x180c96077: cmp r10, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x180c96082: and ecx, edi
    *(bytes<0>*)<sym> = t723;

    // 0x180c96087: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fed87 = t724;
    *(uint8_t*)0x7fff001fed86 = t725;
    *(uint8_t*)0x7fff001fed85 = t726;
    *(uint8_t*)0x7fff001fed84 = t727;
    *(uint8_t*)0x7fff001fed83 = t728;
    *(uint8_t*)0x7fff001fed82 = t729;
    *(uint8_t*)0x7fff001fed81 = t730;
    *(uint64_t*)0x7fff001fed80 = v7093;

    // 0x180c96136: mov r9d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c96139: and r9d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x180c9613c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fed8f = t733;
    *(uint8_t*)0x7fff001fed8e = t734;
    *(uint8_t*)0x7fff001fed8d = t735;
    *(uint8_t*)0x7fff001fed8c = t736;
    *(uint8_t*)0x7fff001fed8b = t737;
    *(uint8_t*)0x7fff001fed8a = t738;
    *(uint8_t*)0x7fff001fed89 = t739;
    *(uint64_t*)0x7fff001fed88 = v7308;

    // 0x180c96164: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fedcf = t740;
    *(uint8_t*)0x7fff001fedce = t741;
    *(uint8_t*)0x7fff001fedcd = t742;
    *(uint8_t*)0x7fff001fedcc = t743;
    *(uint8_t*)0x7fff001fedcb = t744;
    *(uint8_t*)0x7fff001fedca = t745;
    *(uint8_t*)0x7fff001fedc9 = t746;
    *(uint64_t*)0x7fff001fedc8 = v7226;

    // 0x180c96196: cmp r10, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x180c961a1: movzx eax, al
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x180c961a4: and ecx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x180c961a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fed97 = t751;
    *(uint8_t*)0x7fff001fed96 = t752;
    *(uint8_t*)0x7fff001fed95 = t753;
    *(uint8_t*)0x7fff001fed94 = t754;
    *(uint8_t*)0x7fff001fed93 = t755;
    *(uint8_t*)0x7fff001fed92 = t756;
    *(uint8_t*)0x7fff001fed91 = t757;
    *(uint64_t*)0x7fff001fed90 = v7444;

    // 0x180c961dc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fed7f = t758;
    *(uint8_t*)0x7fff001fed7e = t759;
    *(uint8_t*)0x7fff001fed7d = t760;
    *(uint8_t*)0x7fff001fed7c = t761;
    *(uint8_t*)0x7fff001fed7b = t762;
    *(uint8_t*)0x7fff001fed7a = t763;
    *(uint8_t*)0x7fff001fed79 = t764;
    *(uint64_t*)0x7fff001fed78 = v7515;

    // 0x180c96209: cmp r11, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x180c962c1: mov edi, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c962c4: and edi, eax
    *(bytes<0>*)<sym> = t766;

    // 0x180c962c6: movzx edi, dil
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x180c962ca: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001feddf = t769;
    *(uint8_t*)0x7fff001fedde = t770;
    *(uint8_t*)0x7fff001feddd = t771;
    *(uint8_t*)0x7fff001feddc = t772;
    *(uint8_t*)0x7fff001feddb = t773;
    *(uint8_t*)0x7fff001fedda = t774;
    *(uint8_t*)0x7fff001fedd9 = t775;
    *(uint64_t*)0x7fff001fedd8 = v7796;

    // 0x180c962db: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fede7 = t776;
    *(uint8_t*)0x7fff001fede6 = t777;
    *(uint8_t*)0x7fff001fede5 = t778;
    *(uint8_t*)0x7fff001fede4 = t779;
    *(uint8_t*)0x7fff001fede3 = t780;
    *(uint8_t*)0x7fff001fede2 = t781;
    *(uint8_t*)0x7fff001fede1 = t782;
    *(uint64_t*)0x7fff001fede0 = v7594;

    // 0x180c96329: cmp r9, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x180c96334: movzx eax, al
    *(bytes<0>*)<sym> = t784;
    *(bytes<0>*)<sym> = t785;

    // 0x180c96337: and ecx, eax
    *(bytes<0>*)<sym> = t786;

    // 0x180c9633c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001feda7 = t787;
    *(uint8_t*)0x7fff001feda6 = t788;
    *(uint8_t*)0x7fff001feda5 = t789;
    *(uint8_t*)0x7fff001feda4 = t790;
    *(uint8_t*)0x7fff001feda3 = t791;
    *(uint8_t*)0x7fff001feda2 = t792;
    *(uint8_t*)0x7fff001feda1 = t793;
    *(uint64_t*)0x7fff001feda0 = v7929;

    // 0x180c96378: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fedc7 = t794;
    *(uint8_t*)0x7fff001fedc6 = t795;
    *(uint8_t*)0x7fff001fedc5 = t796;
    *(uint8_t*)0x7fff001fedc4 = t797;
    *(uint8_t*)0x7fff001fedc3 = t798;
    *(uint8_t*)0x7fff001fedc2 = t799;
    *(uint8_t*)0x7fff001fedc1 = t800;
    *(uint64_t*)0x7fff001fedc0 = v7834;

    // 0x180c96397: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedaf = t801;
    *(uint8_t*)0x7fff001fedae = t802;
    *(uint8_t*)0x7fff001fedad = t803;
    *(uint8_t*)0x7fff001fedac = t804;
    *(uint8_t*)0x7fff001fedab = t805;
    *(uint8_t*)0x7fff001fedaa = t806;
    *(uint8_t*)0x7fff001feda9 = t807;
    *(uint64_t*)0x7fff001feda8 = v6566;

    // 0x180c9639b: cmp r11, rax
    *(bytes<0>*)<sym> = t808;

    // 0x180c963c7: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6457;

    // 0x180c963cf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fedd7 = t809;
    *(uint8_t*)0x7fff001fedd6 = t810;
    *(uint8_t*)0x7fff001fedd5 = t811;
    *(uint8_t*)0x7fff001fedd4 = t812;
    *(uint8_t*)0x7fff001fedd3 = t813;
    *(uint8_t*)0x7fff001fedd2 = t814;
    *(uint8_t*)0x7fff001fedd1 = t815;
    *(uint64_t*)0x7fff001fedd0 = v8124;

    // 0x180c963d8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedb7 = t816;
    *(uint8_t*)0x7fff001fedb6 = t817;
    *(uint8_t*)0x7fff001fedb5 = t818;
    *(uint8_t*)0x7fff001fedb4 = t819;
    *(uint8_t*)0x7fff001fedb3 = t820;
    *(uint8_t*)0x7fff001fedb2 = t821;
    *(uint8_t*)0x7fff001fedb1 = t822;
    *(uint64_t*)0x7fff001fedb0 = v8137;

    // 0x180c963e1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v8150;

    // 0x180c963fb: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fefff = t823;
    *(uint8_t*)0x7fff001feffe = t824;
    *(uint8_t*)0x7fff001feffd = t825;
    *(uint8_t*)0x7fff001feffc = t826;
    *(uint8_t*)0x7fff001feffb = t827;
    *(uint8_t*)0x7fff001feffa = t828;
    *(uint8_t*)0x7fff001feff9 = t829;
    *(uint64_t*)0x7fff001feff8 = v8167;

    // 0x180c9647e: mov r13d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c96499: movzx r8d, r13b
    *(bytes<0>*)<sym> = t830;
    *(bytes<0>*)<sym> = t831;

    // 0x180c9649d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fedef = t832;
    *(uint8_t*)0x7fff001fedee = t833;
    *(uint8_t*)0x7fff001feded = t834;
    *(uint8_t*)0x7fff001fedec = t835;
    *(uint8_t*)0x7fff001fedeb = t836;
    *(uint8_t*)0x7fff001fedea = t837;
    *(uint8_t*)0x7fff001fede9 = t838;
    *(uint64_t*)0x7fff001fede8 = v8357;

    // 0x180c964e5: mov dword ptr [rcx + r8], r12d
    *(uint8_t*)0x7fff001fefeb = t839;
    *(uint8_t*)0x7fff001fefea = t840;
    *(uint8_t*)0x7fff001fefe9 = t841;
    *(uint8_t*)0x7fff001fefe8 = t842;
    *(uint32_t*)0x7fff001fefe8 = t843;

    // 0x180c96503: cmp r11, rcx
    *(bytes<0>*)<sym> = t844;

    // 0x180c9650a: movzx eax, al
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x180c9650d: and r8d, eax
    *(bytes<0>*)<sym> = t847;

    // 0x180c9658b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee0f = t848;
    *(uint8_t*)0x7fff001fee0e = t849;
    *(uint8_t*)0x7fff001fee0d = t850;
    *(uint8_t*)0x7fff001fee0c = t851;
    *(uint8_t*)0x7fff001fee0b = t852;
    *(uint8_t*)0x7fff001fee0a = t853;
    *(uint8_t*)0x7fff001fee09 = t854;
    *(uint64_t*)0x7fff001fee08 = v8624;

    // 0x180c965bc: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee47 = t855;
    *(uint8_t*)0x7fff001fee46 = t856;
    *(uint8_t*)0x7fff001fee45 = t857;
    *(uint8_t*)0x7fff001fee44 = t858;
    *(uint8_t*)0x7fff001fee43 = t859;
    *(uint8_t*)0x7fff001fee42 = t860;
    *(uint8_t*)0x7fff001fee41 = t861;
    *(uint64_t*)0x7fff001fee40 = v8715;

    // 0x180c965d8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001fee87 = t862;
    *(uint8_t*)0x7fff001fee86 = t863;
    *(uint8_t*)0x7fff001fee85 = t864;
    *(uint8_t*)0x7fff001fee84 = t865;
    *(uint8_t*)0x7fff001fee83 = t866;
    *(uint8_t*)0x7fff001fee82 = t867;
    *(uint8_t*)0x7fff001fee81 = t868;
    *(uint64_t*)0x7fff001fee80 = v8768;

    // 0x180c965dd: mov esi, r10d
    *(bytes<0>*)<sym> = t869;

    // 0x180c965ea: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee8f = t870;
    *(uint8_t*)0x7fff001fee8e = t871;
    *(uint8_t*)0x7fff001fee8d = t872;
    *(uint8_t*)0x7fff001fee8c = t873;
    *(uint8_t*)0x7fff001fee8b = t874;
    *(uint8_t*)0x7fff001fee8a = t875;
    *(uint8_t*)0x7fff001fee89 = t876;
    *(uint64_t*)0x7fff001fee88 = v8802;

    // 0x180c9662b: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001feed7 = t877;
    *(uint8_t*)0x7fff001feed6 = t878;
    *(uint8_t*)0x7fff001feed5 = t879;
    *(uint8_t*)0x7fff001feed4 = t880;
    *(uint8_t*)0x7fff001feed3 = t881;
    *(uint8_t*)0x7fff001feed2 = t882;
    *(uint8_t*)0x7fff001feed1 = t883;
    *(uint64_t*)0x7fff001feed0 = v8866;

    // 0x180c96633: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fef7f = t884;
    *(uint8_t*)0x7fff001fef7e = t885;
    *(uint8_t*)0x7fff001fef7d = t886;
    *(uint8_t*)0x7fff001fef7c = t887;
    *(uint8_t*)0x7fff001fef7b = t888;
    *(uint8_t*)0x7fff001fef7a = t889;
    *(uint8_t*)0x7fff001fef79 = t890;
    *(uint64_t*)0x7fff001fef78 = v8748;

    // 0x180c966b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefa7 = t891;
    *(uint8_t*)0x7fff001fefa6 = t892;
    *(uint8_t*)0x7fff001fefa5 = t893;
    *(uint8_t*)0x7fff001fefa4 = t894;
    *(uint8_t*)0x7fff001fefa3 = t895;
    *(uint8_t*)0x7fff001fefa2 = t896;
    *(uint8_t*)0x7fff001fefa1 = t897;
    *(uint64_t*)0x7fff001fefa0 = v9011;

    // 0x180c966de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefaf = t898;
    *(uint8_t*)0x7fff001fefae = t899;
    *(uint8_t*)0x7fff001fefad = t900;
    *(uint8_t*)0x7fff001fefac = t901;
    *(uint8_t*)0x7fff001fefab = t902;
    *(uint8_t*)0x7fff001fefaa = t903;
    *(uint8_t*)0x7fff001fefa9 = t904;
    *(uint64_t*)0x7fff001fefa8 = v9070;

    // 0x1803e58d1: call 0x180390039
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x80;
    *(uint8_t*)0x7fff001fee02 = 0x3e;
    *(uint8_t*)0x7fff001fee01 = 0x58;
    *(uint64_t*)0x7fff001fee00 = 0x1803e58d6;

    // 0x1803e58de: call 0x180074d04
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x1;
    *(uint8_t*)0x7fff001fefc3 = 0x80;
    *(uint8_t*)0x7fff001fefc2 = 0x3e;
    *(uint8_t*)0x7fff001fefc1 = 0x58;
    *(uint64_t*)0x7fff001fefc0 = 0x1803e58e3;

    // 0x180074d04: push r14
    *(uint8_t*)0x7fff001fefbf = t905;
    *(uint8_t*)0x7fff001fefbe = t906;
    *(uint8_t*)0x7fff001fefbd = t907;
    *(uint8_t*)0x7fff001fefbc = t908;
    *(uint8_t*)0x7fff001fefbb = t909;
    *(uint8_t*)0x7fff001fefba = t910;
    *(uint8_t*)0x7fff001fefb9 = t911;
    *(uint64_t*)0x7fff001fefb8 = v9250;

    // 0x180074d06: push rsi
    *(uint8_t*)0x7fff001fefb7 = t912;
    *(uint8_t*)0x7fff001fefb6 = t913;
    *(uint8_t*)0x7fff001fefb5 = t914;
    *(uint8_t*)0x7fff001fefb4 = t915;
    *(uint8_t*)0x7fff001fefb3 = t916;
    *(uint8_t*)0x7fff001fefb2 = t917;
    *(uint8_t*)0x7fff001fefb1 = t918;
    *(uint64_t*)0x7fff001fefb0 = v9266;

    // 0x180074d07: push rdi
    *(uint8_t*)0x7fff001fefaf = t919;
    *(uint8_t*)0x7fff001fefae = t920;
    *(uint8_t*)0x7fff001fefad = t921;
    *(uint8_t*)0x7fff001fefac = t922;
    *(uint8_t*)0x7fff001fefab = t923;
    *(uint8_t*)0x7fff001fefaa = t924;
    *(uint8_t*)0x7fff001fefa9 = t925;
    *(uint64_t*)0x7fff001fefa8 = v9224;

    // 0x180074d08: push rbx
    *(uint8_t*)0x7fff001fefa7 = t926;
    *(uint8_t*)0x7fff001fefa6 = t927;
    *(uint8_t*)0x7fff001fefa5 = t928;
    *(uint8_t*)0x7fff001fefa4 = t929;
    *(uint8_t*)0x7fff001fefa3 = t930;
    *(uint8_t*)0x7fff001fefa2 = t931;
    *(uint8_t*)0x7fff001fefa1 = t932;
    *(uint64_t*)0x7fff001fefa0 = v9258;

    // 0x180074d13: mov r8d, edx
    *(bytes<0>*)<sym> = t933;

    // 0x180074d3b: mov r9d, dword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t843;

    // 0x180074dc1: call r10
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x80;
    *(uint8_t*)0x7fff001fef72 = 0x7;
    *(uint8_t*)0x7fff001fef71 = 0x4d;
    *(uint64_t*)0x7fff001fef70 = 0x180074dc4;

    // 0xf32329dcba0a1fae: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t934;
    *(uint8_t*)0xa0ca21f23ca6e739 = t934;

    // 0xf32329dcba0a1fb0: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t935;
    *(uint8_t*)0xa0ca21f23ca6e739 = t935;

    // 0xf32329dcba0a1fb2: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t936;
    *(uint8_t*)0xa0ca21f23ca6e739 = t936;

    // 0xf32329dcba0a1fb4: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t937;
    *(uint8_t*)0xa0ca21f23ca6e739 = t937;

    // 0xf32329dcba0a1fb6: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t938;
    *(uint8_t*)0xa0ca21f23ca6e739 = t938;

    // 0xf32329dcba0a1fb8: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t939;
    *(uint8_t*)0xa0ca21f23ca6e739 = t939;

    // 0xf32329dcba0a1fba: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t940;
    *(uint8_t*)0xa0ca21f23ca6e739 = t940;

    // 0xf32329dcba0a1fbc: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t941;
    *(uint8_t*)0xa0ca21f23ca6e739 = t941;

    // 0xf32329dcba0a1fbe: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t942;
    *(uint8_t*)0xa0ca21f23ca6e739 = t942;

    // 0xf32329dcba0a1fc0: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t943;
    *(uint8_t*)0xa0ca21f23ca6e739 = t943;

    // 0xf32329dcba0a1fc2: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t944;
    *(uint8_t*)0xa0ca21f23ca6e739 = t944;

    // 0xf32329dcba0a1fc4: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t945;
    *(uint8_t*)0xa0ca21f23ca6e739 = t945;

    // 0xf32329dcba0a1fc6: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t946;
    *(uint8_t*)0xa0ca21f23ca6e739 = t946;

    // 0xf32329dcba0a1fc8: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t947;
    *(uint8_t*)0xa0ca21f23ca6e739 = t947;

    // 0xf32329dcba0a1fca: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t948;
    *(uint8_t*)0xa0ca21f23ca6e739 = t948;

    // 0xf32329dcba0a1fcc: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t949;
    *(uint8_t*)0xa0ca21f23ca6e739 = t949;

    // 0xf32329dcba0a1fce: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t950;
    *(uint8_t*)0xa0ca21f23ca6e739 = t950;

    // 0xf32329dcba0a1fd0: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t951;
    *(uint8_t*)0xa0ca21f23ca6e739 = t951;

    // 0xf32329dcba0a1fd2: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t952;
    *(uint8_t*)0xa0ca21f23ca6e739 = t952;

    // 0xf32329dcba0a1fd4: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t953;
    *(uint8_t*)0xa0ca21f23ca6e739 = t953;

    // 0xf32329dcba0a1fd6: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t954;
    *(uint8_t*)0xa0ca21f23ca6e739 = t954;

    // 0xf32329dcba0a1fd8: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t955;
    *(uint8_t*)0xa0ca21f23ca6e739 = t955;

    // 0xf32329dcba0a1fda: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t956;
    *(uint8_t*)0xa0ca21f23ca6e739 = t956;

    // 0xf32329dcba0a1fdc: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t957;
    *(uint8_t*)0xa0ca21f23ca6e739 = t957;

    // 0xf32329dcba0a1fde: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t958;
    *(uint8_t*)0xa0ca21f23ca6e739 = t958;

    // 0xf32329dcba0a1fe0: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t959;
    *(uint8_t*)0xa0ca21f23ca6e739 = t959;

    // 0xf32329dcba0a1fe2: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t960;
    *(uint8_t*)0xa0ca21f23ca6e739 = t960;

    // 0xf32329dcba0a1fe4: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t961;
    *(uint8_t*)0xa0ca21f23ca6e739 = t961;

    // 0xf32329dcba0a1fe6: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t962;
    *(uint8_t*)0xa0ca21f23ca6e739 = t962;

    // 0xf32329dcba0a1fe8: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t963;
    *(uint8_t*)0xa0ca21f23ca6e739 = t963;

    // 0xf32329dcba0a1fea: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t964;
    *(uint8_t*)0xa0ca21f23ca6e739 = t964;

    // 0xf32329dcba0a1fec: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t965;
    *(uint8_t*)0xa0ca21f23ca6e739 = t965;

    // 0xf32329dcba0a1fee: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t966;
    *(uint8_t*)0xa0ca21f23ca6e739 = t966;

    // 0xf32329dcba0a1ff0: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t967;
    *(uint8_t*)0xa0ca21f23ca6e739 = t967;

    // 0xf32329dcba0a1ff2: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t968;
    *(uint8_t*)0xa0ca21f23ca6e739 = t968;

    // 0xf32329dcba0a1ff4: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t969;
    *(uint8_t*)0xa0ca21f23ca6e739 = t969;

    // 0xf32329dcba0a1ff6: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t970;
    *(uint8_t*)0xa0ca21f23ca6e739 = t970;

    // 0xf32329dcba0a1ff8: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t971;
    *(uint8_t*)0xa0ca21f23ca6e739 = t971;

    // 0xf32329dcba0a1ffa: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t972;
    *(uint8_t*)0xa0ca21f23ca6e739 = t972;

    // 0xf32329dcba0a1ffc: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t973;
    *(uint8_t*)0xa0ca21f23ca6e739 = t973;

    // 0xf32329dcba0a1ffe: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t974;
    *(uint8_t*)0xa0ca21f23ca6e739 = t974;

    // 0xf32329dcba0a2000: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t975;
    *(uint8_t*)0xa0ca21f23ca6e739 = t975;

    // 0xf32329dcba0a2002: add byte ptr [rax], al
    *(uint8_t*)0xa0ca21f23ca6e739 = t976;
    *(uint8_t*)0xa0ca21f23ca6e739 = t976;
```

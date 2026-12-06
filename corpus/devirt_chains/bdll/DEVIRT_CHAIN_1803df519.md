# Devirtualized pseudocode — chain bdll_1803df519

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df519` |
| seed | `0xba7603c231f85c1c` |
| insns_emulated | `4000` |
| expected_insns | `1337` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681a9f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1294 |
| raw mem_writes | 6642 |
| stmts after lifting | 2956 |
| constant-only writes before fold | 1396 |
| constant-only writes after fold  | 1396 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 826 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681aa1
```

## CSE common sub-expressions

```
    t1 = (v2882 * v2792)
    t2 = (v2890 + v2818)
    t3 = (v2904 ^ v2902)
    t4 = (v2908 * v2902)
    t5 = (v2919 >> 0x3c)
    t6 = (v2928 >> 0x20)
    t7 = (v2930 >> (zext<64>(extract<7:0>(v2921)) & 0x3f))
    t8 = (v2939 ^ v2915)
    t9 = (v2954 * v2902)
   t10 = (v2967 ^ v2965)
   t11 = (v2971 * v2965)
   t12 = (v2982 >> 0x3c)
   t13 = (v2991 >> 0x20)
   t14 = (v2993 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
   t15 = (v3000 ^ v2978)
   t16 = (v3007 * v2965)
   t17 = (v3014 ^ v2961)
   t18 = (v3027 ^ v3018)
   t19 = (v3038 ^ v3036)
   t20 = (v3051 * v3036)
   t21 = (v3062 >> 0x3c)
   t22 = (v3071 >> 0x20)
   t23 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
   t24 = (v3080 ^ v3058)
   t25 = (v3087 * v3036)
   t26 = (v3094 ^ v3025)
   t27 = (v3116 ^ v3098)
   t28 = (v3118 | v3029)
   t29 = concat(0x0, ((v3137 == 1) ? 0x1 : 0x0))
   t30 = (v3154 ^ v3152)
   t31 = (v3156 * v3152)
   t32 = (v3167 >> 0x3c)
   t33 = (v3176 >> 0x20)
   t34 = (v3178 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
   t35 = (v3185 ^ v3163)
   t36 = (v3192 * v3152)
   t37 = (v3199 ^ v3025)
   t38 = (v3210 ^ v3203)
   t39 = concat(0x0, ((v3217 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3234)
   t41 = (v2946 * v3235)
   t42 = concat(extract<63:8>(v2969), 0x0)
   t43 = (v2833 + v3253)
   t44 = (v3309 - v3253)
   t45 = zext<?>(v3787)
   t46 = concat(extract<63:8>(v3788), 0x1)
   t47 = zext<?>(v4372)
   t48 = zext<?>(v4393)
   t49 = zext<?>(v4396)
   t50 = zext<?>(v4404)
   t51 = zext<?>(v4412)
   t52 = zext<?>(v4429)
   t53 = zext<?>(v4434)
   t54 = zext<?>(v4444)
   t55 = zext<?>(v4505)
   t56 = zext<?>(v4529)
   t57 = zext<?>(v4537)
   t58 = zext<?>(v4545)
   t59 = zext<?>(v4553)
   t60 = zext<?>(v4556)
   t61 = zext<?>(v4730)
   t62 = zext<?>(v4738)
   t63 = zext<?>(v4746)
   t64 = (v4775 * v3235)
   t65 = (v4802 + v2782)
   t66 = (v4806 + 0xfffffffffffffe70)
   t67 = (v4833 - v4814)
   t68 = (v4835 + v4824)
   t69 = (v4851 - v4814)
   t70 = (v4794 + v4853)
   t71 = (v4843 - v4871)
   t72 = (v4883 + v4875)
   t73 = (v4929 + v4853)
   t74 = (v4936 - v4871)
   t75 = (v4944 - v4895)
   t76 = (v4960 + v4952)
   t77 = (v4871 + v4814)
   t78 = (v4970 + v4895)
   t79 = (v5298 ^ v5296)
   t80 = (v5300 * v5296)
   t81 = (v5311 >> 0x3c)
   t82 = (v5320 >> 0x20)
   t83 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t84 = (v5329 ^ v5307)
   t85 = (v5343 * v5296)
   t86 = (v5387 ^ v3025)
   t87 = (v5592 + v5391)
   t88 = (v5594 * v5783)
   t89 = (v5978 - v5941)
   t90 = (v5988 + v5941)
   t91 = (v6182 - v6189)
   t92 = (v6205 + v6197)
   t93 = (v6231 ^ v6227)
   t94 = (v6233 * v6227)
   t95 = (v6244 >> 0x3c)
   t96 = (v6253 >> 0x20)
   t97 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t98 = (v6271 ^ v6269)
   t99 = (v6273 * v6269)
  t100 = (v6284 >> 0x3c)
  t101 = (v6293 >> 0x20)
  t102 = (v6295 >> (zext<64>(extract<7:0>(v6286)) & 0x3f))
  t103 = (v6262 ^ v6240)
  t104 = (v6309 * v6227)
  t105 = (v6302 ^ v6280)
  t106 = (v6320 * v6269)
  t107 = (v6327 ^ v6316)
  t108 = (v6338 ^ v6331)
  t109 = (v6349 ^ v6347)
  t110 = (v6351 * v6347)
  t111 = (v6362 >> 0x3c)
  t112 = (v6371 >> 0x20)
  t113 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t114 = (v6380 ^ v6358)
  t115 = (v6387 * v6347)
  t116 = (v6394 ^ v6316)
  t117 = (v6405 ^ v6398)
  t118 = (v6427 - v6219)
  t119 = (v6407 | v6340)
  t120 = concat(0x26f306, ((v6459 == 1) ? 0x1 : 0x0))
  t121 = (v6465 ^ v6463)
  t122 = (v6467 * v6463)
  t123 = (v6478 >> 0x3c)
  t124 = (v6487 >> 0x20)
  t125 = (v6489 >> (zext<64>(extract<7:0>(v6480)) & 0x3f))
  t126 = concat(0x26f306, (((v6459 == 1) ? 0x1 : 0x0) & 0x1))
  t127 = (v6496 ^ v6474)
  t128 = (v6510 * v6463)
  t129 = (v6517 ^ v6316)
  t130 = concat(0x0, ((v6543 == 1) ? 0x1 : 0x0))
  t131 = (v6551 ^ v6549)
  t132 = (v6553 * v6549)
  t133 = (v6564 >> 0x3c)
  t134 = (v6573 >> 0x20)
  t135 = (v6575 >> (zext<64>(extract<7:0>(v6566)) & 0x3f))
  t136 = zext<?>(v6590)
  t137 = zext<?>(v6593)
  t138 = (v6582 ^ v6560)
  t139 = (v6614 * v6549)
  t140 = (v6621 ^ v6316)
  t141 = (v6625 - v6219)
  t142 = (v6632 - v6450)
  t143 = (v6690 + v6640)
  t144 = (v6692 * v6601)
  t145 = (v6450 + v6847)
  t146 = (v6862 + v6219)
  t147 = (v6872 - v6864)
  t148 = (v7041 - v6219)
  t149 = (v7048 - v6450)
  t150 = (v7056 - v6847)
  t151 = (v7080 + v7072)
  t152 = (v6864 + v3337)
  t153 = (v7106 + v7098)
  t154 = (v7143 - v7145)
  t155 = (v7157 | v6437)
  t156 = (v7177 | v7179)
  t157 = (v7292 | v3132)
  t158 = concat(0x0, ((v7299 == 0) ? 0x1 : 0x0))
  t159 = zext<?>(v7305)
  t160 = (v7355 - v7353)
  t161 = (v7365 * v7357)
  t162 = (v7387 - v7353)
  t163 = (v7389 - v7383)
  t164 = (v7357 - v7383)
  t165 = (v7383 + v7353)
  t166 = (v7464 | v7313)
  t167 = (v7147 * v7466)
  t168 = (v7484 + v7145)
  t169 = (v7509 + v7353)
  t170 = (v7524 - v7516)
  t171 = (v7526 + v7547)
  t172 = (v7549 * v5776)
  t173 = zext<?>(v7577)
  t174 = zext<?>(v7580)
  t175 = zext<?>(v7588)
  t176 = zext<?>(v7599)
  t177 = zext<?>(v7604)
  t178 = zext<?>(v7612)
  t179 = zext<?>(v7621)
  t180 = zext<?>(v7624)
  t181 = zext<?>(v7635)
  t182 = (v7575 >> 0x1e)
  t183 = (v7650 >> 0x1d)
  t184 = zext<?>(v7659)
  t185 = concat(0x0, ((v7676 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7701)
  t188 = zext<?>(v7712)
  t189 = zext<?>(v7719)
  t190 = zext<?>(v7727)
  t191 = zext<?>(v7736)
  t192 = zext<?>(v7745)
  t193 = (v7737 << 0x1e)
  t194 = (v7636 | v7753)
  t195 = (v7767 >> 0x3c)
  t196 = (v7633 >> 0x3b)
  t197 = concat(extract<63:8>(v7776), (extract<7:0>(v7776) & 0x7))
  t198 = concat(0x332ba3, ((v7792 == 1) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v7702), ((v7805 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, (((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, ((((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)) | ((v7792 == 1) ? 0x1 : 0x0)))
  t202 = zext<?>(v7823)
  t203 = zext<?>(v7832)
  t204 = concat(extract<63:8>(v7702), ((v7846 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0)))
  t206 = concat(extract<63:8>(v7702), (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v7702), ((((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0) | ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0))))
  t208 = concat(extract<63:8>(v7702), (((((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0) | ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7776) & 0x7)))
  t209 = concat(0x0, (((((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)) | ((v7792 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7769)))
  t210 = (v7760 & v7890)
  t211 = concat(0x0, ((((((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)) | ((v7792 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7769)) - (((((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0) | ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7776) & 0x7))))
  t212 = concat(0x0, (((((((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)) | ((v7792 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7769)) - (((((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0) | ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7776) & 0x7))) + 0xb))
  t213 = zext<?>(v7916)
  t214 = (v7917 << 0x3c)
  t215 = (v7892 + v7919)
  t216 = (v7936 - v7551)
  t217 = (v7926 + v7938)
  t218 = (v7946 - v7545)
  t219 = -(v7545)
  t220 = (v7981 + v7938)
  t221 = (v7989 - v7973)
  t222 = (v7551 + v7973)
  t223 = (v8017 - v8009)
  t224 = (v8019 - v8005)
  t225 = (v8027 + v7934)
  t226 = (v8066 * v6594)
  t227 = (v8056 & v8072)
  t228 = (v8045 >> 0x21)
  t229 = zext<?>(v8106)
  t230 = zext<?>(v8122)
  t231 = zext<?>(v8146)
  t232 = (v8147 << 0x21)
  t233 = (v7938 - v8169)
  t234 = (v8171 + v8162)
  t235 = (v8179 - v7973)
  t236 = (v8009 + v8169)
  t237 = (v8187 - v8005)
  t238 = (v8195 + v8005)
  t239 = (v8203 - v8068)
  t240 = (v8035 - v8068)
  t241 = (v8211 + v8068)
  t242 = (v8265 + v8257)
  t243 = (v8289 - v8291)
  t244 = (v8301 * v8293)
  t245 = (v8291 + v8303)
  t246 = (v8311 - v8318)
  t247 = (v8334 + v8326)
  t248 = (v8344 - v8318)
  t249 = (v8346 + v5042)
  t250 = (v8303 + v8364)
  t251 = (v8293 - v8368)
  t252 = (v8386 - v8318)
  t253 = (v8318 + v8364)
  t254 = (v8354 - v8364)
  t255 = (v8393 - v8364)
  t256 = (v8401 + v8427)
  t257 = (v8376 - v8427)
  t258 = (v8417 - v8427)
  t259 = (v8455 * v8457)
  t260 = (v8447 - v8459)
  t261 = (v8471 + v8463)
  t262 = (v8431 + v8459)
  t263 = (v8489 - v8459)
  t264 = concat(extract<63:8>(v8505), 0x0)
  t265 = concat(extract<63:8>(v8281), 0x1)
  t266 = concat(extract<63:8>(v8281), 0x0)
  t267 = (v8674 * v8656)
  t268 = (v8680 + v8676)
  t269 = (v8705 | v7306)
  t270 = (v8714 - v8716)
  t271 = (v8733 * v8718)
  t272 = (v8162 - v8716)
  t273 = (v8739 - v8735)
  t274 = (v8718 - v8735)
  t275 = (v8735 + v8716)
  t276 = (v8803 - v5142)
  t277 = (v8813 + v8805)
  t278 = (v8825 * v8815)
  t279 = (v8832 + v5162)
  t280 = (v8855 - v8857)
  t281 = (v8857 + v8867)
  t282 = (v8879 - v8871)
  t283 = (v8867 + v8889)
  t284 = zext<?>(v8901)
  t285 = (v8904 * v8902)
  t286 = (v8910 * v8902)
  t287 = (v8902 - v8871)
  t288 = (v8916 - v8889)
  t289 = (v8889 + v8871)
  t290 = -(v8893)
  t291 = (v8948 * v8457)
  t292 = (v8924 - v8950)
  t293 = (v8940 - v8950)
  t294 = (v8932 + v8950)
  t295 = zext<?>(v9012)
  t296 = concat(extract<63:8>(v9013), (extract<7:0>(v9010) & 0x1))
  t297 = concat(extract<63:8>(v9013), (0x2 * (extract<7:0>(v9010) & 0x1)))
  t298 = zext<?>(v9030)
  t299 = concat(extract<63:8>(v9031), (extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))))
  t300 = (v8912 + v9010)
  t301 = (v8726 * v9043)
  t302 = (v8906 + v9045)
  t303 = zext<?>(v9057)
  t304 = concat(extract<63:8>(v9058), (extract<7:0>(v9010) & 0x7))
  t305 = concat(extract<63:8>(v9033), (extract<7:0>((0x1 + v9010)) & 0x7))
  t306 = zext<?>(v9074)
  t307 = zext<?>(v9077)
  t308 = concat(extract<63:8>(v9085), (extract<7:0>(v9077) & 0x7))
  t309 = concat(extract<63:8>(v9078), (extract<7:0>(v9077) + zext<?>(v9096)))
  t310 = zext<?>(v9121)
  t311 = concat(extract<63:8>(v9122), ((extract<7:0>(v9077) + zext<?>(v9096)) & 0x7))
  t312 = concat(extract<63:8>(v9031), ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7))
  t313 = concat(extract<63:8>(v9078), ((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)))
  t314 = zext<?>(v9154)
  t315 = concat(extract<63:8>(v9078), (((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) << 0x3))
  t316 = concat(extract<63:8>(v9078), ((((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) << 0x3) | ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7)))
  t317 = concat(extract<63:8>(v9155), (((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) & 0x7))
  t318 = zext<?>(v9178)
  t319 = concat(extract<63:8>(v9179), (extract<7:0>(v9010) >> 0x6))
  t320 = concat(extract<63:8>(v9179), ((extract<7:0>(v9010) >> 0x6) + zext<?>(v9190)))
  t321 = concat(extract<63:8>(v9179), (((extract<7:0>(v9010) >> 0x6) + zext<?>(v9190)) - zext<?>(v9219)))
  t322 = (v9010 & 0xffffffffffffff00)
  t323 = (v9244 + v8912)
  t324 = concat(extract<63:8>(v9179), ((((extract<7:0>(v9010) >> 0x6) + zext<?>(v9190)) - zext<?>(v9219)) << 0x6))
  t325 = concat(extract<63:8>(v9078), (((((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) << 0x3) | ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7)) & 0x3f))
  t326 = concat(extract<63:8>(v9078), ((((((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) << 0x3) | ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7)) & 0x3f) | ((((extract<7:0>(v9010) >> 0x6) + zext<?>(v9190)) - zext<?>(v9219)) << 0x6)))
  t327 = zext<?>(v9281)
  t328 = (v9251 + v9282)
  t329 = (v9284 - v9045)
  t330 = (v9043 - v9045)
  t331 = (v9372 - v9374)
  t332 = (v9384 * v9392)
  t333 = (v9364 - v9394)
  t334 = (v9398 * v7254)
  t335 = (v9355 + v9374)
  t336 = (v9410 + v9394)
  t337 = (v9426 + v9418)
  t338 = (v9428 + v9406)
  t339 = (v9459 * v9467)
  t340 = zext<?>(v9584)
  t341 = (v9587 * v9585)
  t342 = (v9593 * v9585)
  t343 = (v9595 + v3495)
  t344 = (v9599 * v9467)
  t345 = (v9607 + v9589)
  t346 = (v9630 * v8656)
  t347 = (v9636 + v9632)
  t348 = (v9663 + v5391)
  t349 = (v9690 * v9392)
  t350 = (v9696 * v9392)
  t351 = (v9702 + v9698)
  t352 = (v9698 - v9712)
  t353 = (v9724 + v9716)
  t354 = (v9746 + v9738)
  t355 = (v9738 - v9756)
  t356 = (v9768 + v9760)
  t357 = (v9770 * v6594)
  t358 = (v9760 - v9778)
  t359 = (v9790 + v9782)
  t360 = (v9692 + v3376)
  t361 = (v9804 + v9712)
  t362 = (v9820 + v9756)
  t363 = (v9828 + v9778)
  t364 = (v9852 + v9844)
  t365 = (v9854 + v7122)
  t366 = (v10088 * v10086)
  t367 = (v10094 >> 0x20)
  t368 = (v10103 >> 0x3c)
  t369 = (v10096 >> (zext<64>(extract<7:0>(v10105)) & 0x3f))
  t370 = (v10090 ^ v10112)
  t371 = (v10150 * v10086)
  t372 = (v10157 ^ v9924)
  t373 = (v10212 * v10161)
  t374 = (v10218 ^ v10214)
  t375 = zext<?>(v10240)
  t376 = (v10250 * v10161)
  t377 = (v10256 ^ v10252)
  t378 = (((~(v10305) & ~(v10309)) == 1) ? v10258 : v10301)
  t379 = (v10313 * v10161)
  t380 = (v10319 ^ v9924)
  t381 = (v10332 ^ v10315)
  t382 = (v10346 * v10161)
  t383 = (v10352 - v10348)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2050)
  t392 = extract<55:48>(v2050)
  t393 = extract<47:40>(v2050)
  t394 = extract<39:32>(v2050)
  t395 = extract<31:24>(v2050)
  t396 = extract<23:16>(v2050)
  t397 = extract<15:8>(v2050)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2054)
  t427 = extract<55:48>(v2054)
  t428 = extract<47:40>(v2054)
  t429 = extract<39:32>(v2054)
  t430 = extract<31:24>(v2054)
  t431 = extract<23:16>(v2054)
  t432 = extract<15:8>(v2054)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2247)
  t441 = extract<55:48>(v2247)
  t442 = extract<47:40>(v2247)
  t443 = extract<39:32>(v2247)
  t444 = extract<31:24>(v2247)
  t445 = extract<23:16>(v2247)
  t446 = extract<15:8>(v2247)
  t447 = extract<63:56>(v2058)
  t448 = extract<55:48>(v2058)
  t449 = extract<47:40>(v2058)
  t450 = extract<39:32>(v2058)
  t451 = extract<31:24>(v2058)
  t452 = extract<23:16>(v2058)
  t453 = extract<15:8>(v2058)
  t454 = extract<63:56>(v2053)
  t455 = extract<55:48>(v2053)
  t456 = extract<47:40>(v2053)
  t457 = extract<39:32>(v2053)
  t458 = extract<31:24>(v2053)
  t459 = extract<23:16>(v2053)
  t460 = extract<15:8>(v2053)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v2792)
  t469 = extract<55:48>(v2792)
  t470 = extract<47:40>(v2792)
  t471 = extract<39:32>(v2792)
  t472 = extract<31:24>(v2792)
  t473 = extract<23:16>(v2792)
  t474 = extract<15:8>(v2792)
  t475 = extract<63:56>(v2818)
  t476 = extract<55:48>(v2818)
  t477 = extract<47:40>(v2818)
  t478 = extract<39:32>(v2818)
  t479 = extract<31:24>(v2818)
  t480 = extract<23:16>(v2818)
  t481 = extract<15:8>(v2818)
  t482 = extract<63:56>(v2969)
  t483 = extract<55:48>(v2969)
  t484 = extract<47:40>(v2969)
  t485 = extract<39:32>(v2969)
  t486 = extract<31:24>(v2969)
  t487 = extract<23:16>(v2969)
  t488 = extract<15:8>(v2969)
  t489 = extract<63:56>(v3025)
  t490 = extract<55:48>(v3025)
  t491 = extract<47:40>(v3025)
  t492 = extract<39:32>(v3025)
  t493 = extract<31:24>(v3025)
  t494 = extract<23:16>(v3025)
  t495 = extract<15:8>(v3025)
  t496 = extract<63:56>(v3132)
  t497 = extract<55:48>(v3132)
  t498 = extract<47:40>(v3132)
  t499 = extract<39:32>(v3132)
  t500 = extract<31:24>(v3132)
  t501 = extract<23:16>(v3132)
  t502 = extract<15:8>(v3132)
  t503 = extract<63:56>(v3212)
  t504 = extract<55:48>(v3212)
  t505 = extract<47:40>(v3212)
  t506 = extract<39:32>(v3212)
  t507 = extract<31:24>(v3212)
  t508 = extract<23:16>(v3212)
  t509 = extract<15:8>(v3212)
  t510 = (extract<31:0>(v3232) & extract<31:0>(v3150))
  t511 = extract<63:56>(v3235)
  t512 = extract<55:48>(v3235)
  t513 = extract<47:40>(v3235)
  t514 = extract<39:32>(v3235)
  t515 = extract<31:24>(v3234)
  t516 = extract<23:16>(v3234)
  t517 = extract<15:8>(v3234)
  t518 = extract<63:56>(v3350)
  t519 = extract<55:48>(v3350)
  t520 = extract<47:40>(v3350)
  t521 = extract<39:32>(v3350)
  t522 = extract<31:24>(v3350)
  t523 = extract<23:16>(v3350)
  t524 = extract<15:8>(v3350)
  t525 = extract<63:56>(v3363)
  t526 = extract<55:48>(v3363)
  t527 = extract<47:40>(v3363)
  t528 = extract<39:32>(v3363)
  t529 = extract<31:24>(v3363)
  t530 = extract<23:16>(v3363)
  t531 = extract<15:8>(v3363)
  t532 = extract<63:56>(v3389)
  t533 = extract<55:48>(v3389)
  t534 = extract<47:40>(v3389)
  t535 = extract<39:32>(v3389)
  t536 = extract<31:24>(v3389)
  t537 = extract<23:16>(v3389)
  t538 = extract<15:8>(v3389)
  t539 = extract<63:56>(v3402)
  t540 = extract<55:48>(v3402)
  t541 = extract<47:40>(v3402)
  t542 = extract<39:32>(v3402)
  t543 = extract<31:24>(v3402)
  t544 = extract<23:16>(v3402)
  t545 = extract<15:8>(v3402)
  t546 = extract<63:56>(v3428)
  t547 = extract<55:48>(v3428)
  t548 = extract<47:40>(v3428)
  t549 = extract<39:32>(v3428)
  t550 = extract<31:24>(v3428)
  t551 = extract<23:16>(v3428)
  t552 = extract<15:8>(v3428)
  t553 = extract<63:56>(v3441)
  t554 = extract<55:48>(v3441)
  t555 = extract<47:40>(v3441)
  t556 = extract<39:32>(v3441)
  t557 = extract<31:24>(v3441)
  t558 = extract<23:16>(v3441)
  t559 = extract<15:8>(v3441)
  t560 = extract<63:56>(v3454)
  t561 = extract<55:48>(v3454)
  t562 = extract<47:40>(v3454)
  t563 = extract<39:32>(v3454)
  t564 = extract<31:24>(v3454)
  t565 = extract<23:16>(v3454)
  t566 = extract<15:8>(v3454)
  t567 = extract<63:56>(v3469)
  t568 = extract<55:48>(v3469)
  t569 = extract<47:40>(v3469)
  t570 = extract<39:32>(v3469)
  t571 = extract<31:24>(v3469)
  t572 = extract<23:16>(v3469)
  t573 = extract<15:8>(v3469)
  t574 = extract<63:56>(v3495)
  t575 = extract<55:48>(v3495)
  t576 = extract<47:40>(v3495)
  t577 = extract<39:32>(v3495)
  t578 = extract<31:24>(v3495)
  t579 = extract<23:16>(v3495)
  t580 = extract<15:8>(v3495)
  t581 = extract<31:0>(v3267)
  t582 = extract<31:0>(v4363)
  t583 = (v4393 & 0x7ff)
  t584 = (v4372 & 0x7ff)
  t585 = (v4429 >> 0xb)
  t586 = (v4434 & 0x7ff)
  t587 = (0x7ff & v4434)
  t588 = (v4434 << 0xb)
  t589 = (v4537 | v4412)
  t590 = extract<31:0>(v4432)
  t591 = (v4553 >> 0x16)
  t592 = (v4545 & 0x3fffff)
  t593 = (v4556 << 0x16)
  t594 = (v4730 | v4738)
  t595 = extract<31:24>(v4746)
  t596 = extract<23:16>(v4746)
  t597 = extract<15:8>(v4746)
  t598 = extract<7:0>(v4746)
  t599 = extract<63:56>(v5391)
  t600 = extract<55:48>(v5391)
  t601 = extract<47:40>(v5391)
  t602 = extract<39:32>(v5391)
  t603 = extract<31:24>(v5391)
  t604 = extract<23:16>(v5391)
  t605 = extract<15:8>(v5391)
  t606 = extract<63:56>(v5776)
  t607 = extract<55:48>(v5776)
  t608 = extract<47:40>(v5776)
  t609 = extract<39:32>(v5776)
  t610 = (v6521 - v6528)
  t611 = (((v6459 == 1) ? 0x1 : 0x0) & 0x1)
  t612 = zext<?>(v6589)
  t613 = (extract<31:0>(v6547) & v6590)
  t614 = extract<63:56>(v6594)
  t615 = extract<55:48>(v6594)
  t616 = extract<47:40>(v6594)
  t617 = extract<39:32>(v6594)
  t618 = extract<31:24>(v6593)
  t619 = extract<23:16>(v6593)
  t620 = extract<15:8>(v6593)
  t621 = extract<63:56>(v7122)
  t622 = extract<55:48>(v7122)
  t623 = extract<47:40>(v7122)
  t624 = extract<39:32>(v7122)
  t625 = extract<31:24>(v7122)
  t626 = extract<23:16>(v7122)
  t627 = extract<15:8>(v7122)
  t628 = extract<63:56>(v7159)
  t629 = extract<55:48>(v7159)
  t630 = extract<47:40>(v7159)
  t631 = extract<39:32>(v7159)
  t632 = extract<31:24>(v7159)
  t633 = extract<23:16>(v7159)
  t634 = extract<15:8>(v7159)
  t635 = extract<63:56>(v7181)
  t636 = extract<55:48>(v7181)
  t637 = extract<47:40>(v7181)
  t638 = extract<39:32>(v7181)
  t639 = extract<31:24>(v7181)
  t640 = extract<23:16>(v7181)
  t641 = extract<15:8>(v7181)
  t642 = extract<63:56>(v7254)
  t643 = extract<55:48>(v7254)
  t644 = extract<47:40>(v7254)
  t645 = extract<39:32>(v7254)
  t646 = extract<31:24>(v7254)
  t647 = extract<23:16>(v7254)
  t648 = extract<15:8>(v7254)
  t649 = (extract<31:0>(v7303) & 0x1)
  t650 = extract<63:56>(v7306)
  t651 = extract<55:48>(v7306)
  t652 = extract<47:40>(v7306)
  t653 = extract<39:32>(v7306)
  t654 = extract<31:24>(v7305)
  t655 = extract<23:16>(v7305)
  t656 = extract<15:8>(v7305)
  t657 = extract<63:56>(v7365)
  t658 = extract<55:48>(v7365)
  t659 = extract<47:40>(v7365)
  t660 = extract<39:32>(v7365)
  t661 = extract<63:56>(v7445)
  t662 = extract<55:48>(v7445)
  t663 = extract<47:40>(v7445)
  t664 = extract<39:32>(v7445)
  t665 = extract<31:24>(v7445)
  t666 = extract<23:16>(v7445)
  t667 = extract<15:8>(v7445)
  t668 = extract<63:56>(v7466)
  t669 = extract<55:48>(v7466)
  t670 = extract<47:40>(v7466)
  t671 = extract<39:32>(v7466)
  t672 = extract<31:24>(v7466)
  t673 = extract<23:16>(v7466)
  t674 = extract<15:8>(v7466)
  t675 = extract<63:56>(v7488)
  t676 = extract<55:48>(v7488)
  t677 = extract<47:40>(v7488)
  t678 = extract<39:32>(v7488)
  t679 = extract<31:24>(v7488)
  t680 = extract<23:16>(v7488)
  t681 = extract<15:8>(v7488)
  t682 = extract<63:56>(v7526)
  t683 = extract<55:48>(v7526)
  t684 = extract<47:40>(v7526)
  t685 = extract<39:32>(v7526)
  t686 = extract<31:24>(v7526)
  t687 = extract<23:16>(v7526)
  t688 = extract<15:8>(v7526)
  t689 = extract<31:0>(v7575)
  t690 = (v7577 & 0xbbd77ae)
  t691 = (v7580 + v7580)
  t692 = extract<31:0>((v7141 + v7597))
  t693 = (v7599 & 0x3fffffff)
  t694 = -(v7588)
  t695 = extract<31:0>((v7575 + v7613))
  t696 = (v7621 + 0x2bbd77ae)
  t697 = (v7624 & 0x3fffffff)
  t698 = (extract<31:0>(v7652) & 0x265746d9)
  t699 = (v7604 - 0x2bbd77ae)
  t700 = (v7635 - v7604)
  t701 = (extract<31:0>(v7643) + extract<31:0>(v7682))
  t702 = extract<31:0>((v7702 + v7710))
  t703 = (v7712 & 0x3fffffff)
  t704 = (v7712 - v7659)
  t705 = (v7727 - extract<31:0>(v7699))
  t706 = (0x3fffffff & v7736)
  t707 = (v7719 - 0x332ba36c)
  t708 = (v7701 & 0x3fffffff)
  t709 = (v7659 + extract<31:0>(v7699))
  t710 = -(v7823)
  t711 = (v7832 & 0x3fffffff)
  t712 = (v7745 - v7719)
  t713 = (((((((v7676 == 1) ? 0x1 : 0x0) & ((v7805 == 1) ? 0x1 : 0x0)) | ((v7792 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7769)) - (((((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0) | ((((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0) & ((v7846 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7776) & 0x7))) + 0xb)
  t714 = zext<?>(v7915)
  t715 = extract<63:56>(v7545)
  t716 = extract<55:48>(v7545)
  t717 = extract<47:40>(v7545)
  t718 = extract<39:32>(v7545)
  t719 = extract<31:24>(v7545)
  t720 = extract<23:16>(v7545)
  t721 = extract<15:8>(v7545)
  t722 = extract<31:0>(v8097)
  t723 = (extract<31:0>(v8097) + zext<?>(v8116))
  t724 = (v8122 - (v8106 + zext<?>(v8140)))
  t725 = extract<63:56>(v8555)
  t726 = extract<55:48>(v8555)
  t727 = extract<47:40>(v8555)
  t728 = extract<39:32>(v8555)
  t729 = extract<31:24>(v8555)
  t730 = extract<23:16>(v8555)
  t731 = extract<15:8>(v8555)
  t732 = extract<63:56>(v8568)
  t733 = extract<55:48>(v8568)
  t734 = extract<47:40>(v8568)
  t735 = extract<39:32>(v8568)
  t736 = extract<31:24>(v8568)
  t737 = extract<23:16>(v8568)
  t738 = extract<15:8>(v8568)
  t739 = extract<63:56>(v8581)
  t740 = extract<55:48>(v8581)
  t741 = extract<47:40>(v8581)
  t742 = extract<39:32>(v8581)
  t743 = extract<31:24>(v8581)
  t744 = extract<23:16>(v8581)
  t745 = extract<15:8>(v8581)
  t746 = extract<63:56>(v8281)
  t747 = extract<55:48>(v8281)
  t748 = extract<47:40>(v8281)
  t749 = extract<39:32>(v8281)
  t750 = extract<31:24>(v8281)
  t751 = extract<23:16>(v8281)
  t752 = extract<15:8>(v8281)
  t753 = extract<63:56>(v8525)
  t754 = extract<55:48>(v8525)
  t755 = extract<47:40>(v8525)
  t756 = extract<39:32>(v8525)
  t757 = extract<31:24>(v8525)
  t758 = extract<23:16>(v8525)
  t759 = extract<15:8>(v8525)
  t760 = extract<63:56>(v8656)
  t761 = extract<55:48>(v8656)
  t762 = extract<47:40>(v8656)
  t763 = extract<39:32>(v8656)
  t764 = extract<31:24>(v8656)
  t765 = extract<23:16>(v8656)
  t766 = extract<15:8>(v8656)
  t767 = extract<63:56>(v8836)
  t768 = extract<55:48>(v8836)
  t769 = extract<47:40>(v8836)
  t770 = extract<39:32>(v8836)
  t771 = extract<31:24>(v8836)
  t772 = extract<23:16>(v8836)
  t773 = extract<15:8>(v8836)
  t774 = extract<31:0>(v3495)
  t775 = extract<31:0>(v9010)
  t776 = extract<31:0>((0x1 + v9010))
  t777 = (v9074 >> 0x3)
  t778 = ((extract<7:0>((0x1 + v9010)) & 0x7) - (extract<7:0>(v9010) & 0x7))
  t779 = extract<63:56>(v8795)
  t780 = extract<55:48>(v8795)
  t781 = extract<47:40>(v8795)
  t782 = extract<39:32>(v8795)
  t783 = extract<31:24>(v8795)
  t784 = extract<23:16>(v8795)
  t785 = extract<15:8>(v8795)
  t786 = extract<31:0>(v9102)
  t787 = ((extract<7:0>((0x1 + v9010)) & 0x7) - ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7))
  t788 = extract<31:0>(v9146)
  t789 = (((extract<7:0>(v9077) + zext<?>(v9096)) & 0x7) - (extract<7:0>(v9077) & 0x7))
  t790 = extract<63:56>(v9204)
  t791 = extract<55:48>(v9204)
  t792 = extract<47:40>(v9204)
  t793 = extract<39:32>(v9204)
  t794 = extract<31:24>(v9204)
  t795 = extract<23:16>(v9204)
  t796 = extract<15:8>(v9204)
  t797 = (((extract<7:0>(v9077) + zext<?>(v9096)) & 0x7) - (((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) & 0x7))
  t798 = extract<63:56>(v9002)
  t799 = extract<55:48>(v9002)
  t800 = extract<47:40>(v9002)
  t801 = extract<39:32>(v9002)
  t802 = extract<31:24>(v9002)
  t803 = extract<23:16>(v9002)
  t804 = extract<15:8>(v9002)
  t805 = ((((((extract<7:0>(v9077) + zext<?>(v9096)) - zext<?>(v9140)) << 0x3) | ((extract<7:0>((0x1 + v9010)) - (0x2 * (extract<7:0>(v9010) & 0x1))) & 0x7)) & 0x3f) | ((((extract<7:0>(v9010) >> 0x6) + zext<?>(v9190)) - zext<?>(v9219)) << 0x6))
  t806 = zext<?>(v9280)
  t807 = extract<63:56>(v9334)
  t808 = extract<55:48>(v9334)
  t809 = extract<47:40>(v9334)
  t810 = extract<39:32>(v9334)
  t811 = extract<31:24>(v9334)
  t812 = extract<23:16>(v9334)
  t813 = extract<15:8>(v9334)
  t814 = extract<63:56>(v9436)
  t815 = extract<55:48>(v9436)
  t816 = extract<47:40>(v9436)
  t817 = extract<39:32>(v9436)
  t818 = extract<31:24>(v9436)
  t819 = extract<23:16>(v9436)
  t820 = extract<15:8>(v9436)
  t821 = extract<63:56>(v9473)
  t822 = extract<55:48>(v9473)
  t823 = extract<47:40>(v9473)
  t824 = extract<39:32>(v9473)
  t825 = extract<31:24>(v9473)
  t826 = extract<23:16>(v9473)
  t827 = extract<15:8>(v9473)
  t828 = extract<31:0>(v3428)
  t829 = extract<63:56>(v9611)
  t830 = extract<55:48>(v9611)
  t831 = extract<47:40>(v9611)
  t832 = extract<39:32>(v9611)
  t833 = extract<31:24>(v9611)
  t834 = extract<23:16>(v9611)
  t835 = extract<15:8>(v9611)
  t836 = extract<63:56>(v9671)
  t837 = extract<55:48>(v9671)
  t838 = extract<47:40>(v9671)
  t839 = extract<39:32>(v9671)
  t840 = extract<31:24>(v9671)
  t841 = extract<23:16>(v9671)
  t842 = extract<15:8>(v9671)
  t843 = extract<63:56>(v9918)
  t844 = extract<55:48>(v9918)
  t845 = extract<47:40>(v9918)
  t846 = extract<39:32>(v9918)
  t847 = extract<31:24>(v9918)
  t848 = extract<23:16>(v9918)
  t849 = extract<15:8>(v9918)
  t850 = extract<63:56>(v9922)
  t851 = extract<55:48>(v9922)
  t852 = extract<47:40>(v9922)
  t853 = extract<39:32>(v9922)
  t854 = extract<31:24>(v9922)
  t855 = extract<23:16>(v9922)
  t856 = extract<15:8>(v9922)
  t857 = extract<63:56>(v9942)
  t858 = extract<55:48>(v9942)
  t859 = extract<47:40>(v9942)
  t860 = extract<39:32>(v9942)
  t861 = extract<31:24>(v9942)
  t862 = extract<23:16>(v9942)
  t863 = extract<15:8>(v9942)
  t864 = extract<63:56>(v9938)
  t865 = extract<55:48>(v9938)
  t866 = extract<47:40>(v9938)
  t867 = extract<39:32>(v9938)
  t868 = extract<31:24>(v9938)
  t869 = extract<23:16>(v9938)
  t870 = extract<15:8>(v9938)
  t871 = extract<63:56>(v9896)
  t872 = extract<55:48>(v9896)
  t873 = extract<47:40>(v9896)
  t874 = extract<39:32>(v9896)
  t875 = extract<31:24>(v9896)
  t876 = extract<23:16>(v9896)
  t877 = extract<15:8>(v9896)
  t878 = extract<63:56>(v9952)
  t879 = extract<55:48>(v9952)
  t880 = extract<47:40>(v9952)
  t881 = extract<39:32>(v9952)
  t882 = extract<31:24>(v9952)
  t883 = extract<23:16>(v9952)
  t884 = extract<15:8>(v9952)
  t885 = extract<63:56>(v9930)
  t886 = extract<55:48>(v9930)
  t887 = extract<47:40>(v9930)
  t888 = extract<39:32>(v9930)
  t889 = extract<31:24>(v9930)
  t890 = extract<23:16>(v9930)
  t891 = extract<15:8>(v9930)
  t892 = extract<63:56>(v10078)
  t893 = extract<55:48>(v10078)
  t894 = extract<47:40>(v10078)
  t895 = extract<39:32>(v10078)
  t896 = extract<31:24>(v10078)
  t897 = extract<23:16>(v10078)
  t898 = extract<15:8>(v10078)
  t899 = extract<63:56>(v10080)
  t900 = extract<55:48>(v10080)
  t901 = extract<47:40>(v10080)
  t902 = extract<39:32>(v10080)
  t903 = extract<31:24>(v10080)
  t904 = extract<23:16>(v10080)
  t905 = extract<15:8>(v10080)
  t906 = extract<31:0>(v10220)
  t907 = -(v10267)
  t908 = extract<63:56>(v9924)
  t909 = extract<55:48>(v9924)
  t910 = extract<47:40>(v9924)
  t911 = extract<39:32>(v9924)
  t912 = extract<31:24>(v9924)
  t913 = extract<23:16>(v9924)
  t914 = extract<15:8>(v9924)
  t915 = extract<7:0>(v10348)
  t916 = (0x2 * extract<7:0>(v10348))
  t917 = (0x3 * extract<7:0>(v10348))
  t918 = (0x4 * extract<7:0>(v10348))
  t919 = (0x5 * extract<7:0>(v10348))
  t920 = (0x6 * extract<7:0>(v10348))
  t921 = (0x7 * extract<7:0>(v10348))
  t922 = (0x8 * extract<7:0>(v10348))
  t923 = (0x9 * extract<7:0>(v10348))
  t924 = (0xa * extract<7:0>(v10348))
  t925 = (0xb * extract<7:0>(v10348))
  t926 = (0xc * extract<7:0>(v10348))
  t927 = (0xd * extract<7:0>(v10348))
  t928 = (0xe * extract<7:0>(v10348))
  t929 = (0xf * extract<7:0>(v10348))
  t930 = (0x10 * extract<7:0>(v10348))
  t931 = (0x11 * extract<7:0>(v10348))
  t932 = (0x12 * extract<7:0>(v10348))
  t933 = (0x13 * extract<7:0>(v10348))
  t934 = (0x14 * extract<7:0>(v10348))
  t935 = (0x15 * extract<7:0>(v10348))
  t936 = (0x16 * extract<7:0>(v10348))
  t937 = (0x17 * extract<7:0>(v10348))
  t938 = (0x18 * extract<7:0>(v10348))
  t939 = (0x19 * extract<7:0>(v10348))
  t940 = (0x1a * extract<7:0>(v10348))
  t941 = (0x1b * extract<7:0>(v10348))
  t942 = (0x1c * extract<7:0>(v10348))
  t943 = (0x1d * extract<7:0>(v10348))
  t944 = (0x1e * extract<7:0>(v10348))
  t945 = (0x1f * extract<7:0>(v10348))
  t946 = (0x20 * extract<7:0>(v10348))
  t947 = (0x21 * extract<7:0>(v10348))
  t948 = (0x22 * extract<7:0>(v10348))
  t949 = (0x23 * extract<7:0>(v10348))
  t950 = (0x24 * extract<7:0>(v10348))
  t951 = (0x25 * extract<7:0>(v10348))
  t952 = (0x26 * extract<7:0>(v10348))
  t953 = (0x27 * extract<7:0>(v10348))
  t954 = (0x28 * extract<7:0>(v10348))
  t955 = (0x29 * extract<7:0>(v10348))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813ed223: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808b09da: mov rbp, rsp
    rbp = v2770;

    // 0x1808b09e4: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1808b09f3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1808b09ff: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1808b0a0e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1808b0a4e: imul r9, rdx
    r9 = t1;

    // 0x1808b0a52: add r9, rdi
    r9 = t2;

    // 0x1808b0a5f: mov r8, r9
    r8 = v2894;

    // 0x1808b0a62: mov r11, r9
    r11 = v2894;

    // 0x1808b0a65: xor r8, rdi
    r8 = t3;

    // 0x1808b0a68: imul r8, rdi
    r8 = t4;

    // 0x1808b0a6c: mov rcx, r8
    rcx = v2915;

    // 0x1808b0a6f: shr rcx, 0x3c
    rcx = t5;

    // 0x1808b0a73: mov r9, r8
    r9 = v2915;

    // 0x1808b0a76: shr r9, 0x20
    r9 = t6;

    // 0x1808b0a84: shr r9, cl
    r9 = t7;

    // 0x1808b0a8a: xor r9, r8
    r9 = t8;

    // 0x1808b0a8d: imul r9, rdi
    r9 = t9;

    // 0x1808b0a9b: mov rdi, r11
    rdi = v2906;

    // 0x1808b0a9e: mov rbx, r11
    rbx = v2906;

    // 0x1808b0aa1: xor rdi, rsi
    rdi = t10;

    // 0x1808b0aa4: imul rdi, rsi
    rdi = t11;

    // 0x1808b0aa8: mov rcx, rdi
    rcx = v2978;

    // 0x1808b0aab: shr rcx, 0x3c
    rcx = t12;

    // 0x1808b0aaf: mov r8, rdi
    r8 = v2978;

    // 0x1808b0ab2: shr r8, 0x20
    r8 = t13;

    // 0x1808b0ab6: shr r8, cl
    r8 = t14;

    // 0x1808b0ab9: xor r8, rdi
    r8 = t15;

    // 0x1808b0abc: imul r8, rsi
    r8 = t16;

    // 0x1808b0ac0: xor r8, r9
    r8 = t17;

    // 0x1808b0ac3: mov r11, r9
    r11 = v2961;

    // 0x1808b0ad0: xor rdi, r8
    rdi = t18;

    // 0x1808b0add: mov r8, rbx
    r8 = v2969;

    // 0x1808b0ae4: xor r8, rsi
    r8 = t19;

    // 0x1808b0ae7: imul r8, rsi
    r8 = t20;

    // 0x1808b0aeb: mov rcx, r8
    rcx = v3058;

    // 0x1808b0aee: shr rcx, 0x3c
    rcx = t21;

    // 0x1808b0af2: mov r9, r8
    r9 = v3058;

    // 0x1808b0af5: shr r9, 0x20
    r9 = t22;

    // 0x1808b0af9: shr r9, cl
    r9 = t23;

    // 0x1808b0afc: xor r9, r8
    r9 = t24;

    // 0x1808b0aff: imul r9, rsi
    r9 = t25;

    // 0x1808b0b03: xor r9, r11
    r9 = t26;

    // 0x1808b0b14: xor rcx, r9
    rcx = t27;

    // 0x1808b0b19: or rcx, rdi
    rcx = t28;

    // 0x1808b0b23: sete sil
    rsi = t29;

    // 0x1808b0b31: mov r8, rbx
    r8 = v2969;

    // 0x1808b0b34: xor r8, rdi
    r8 = t30;

    // 0x1808b0b37: imul r8, rdi
    r8 = t31;

    // 0x1808b0b3b: mov rcx, r8
    rcx = v3163;

    // 0x1808b0b3e: shr rcx, 0x3c
    rcx = t32;

    // 0x1808b0b42: mov r9, r8
    r9 = v3163;

    // 0x1808b0b45: shr r9, 0x20
    r9 = t33;

    // 0x1808b0b49: shr r9, cl
    r9 = t34;

    // 0x1808b0b4c: xor r9, r8
    r9 = t35;

    // 0x1808b0b4f: imul r9, rdi
    r9 = t36;

    // 0x1808b0b53: xor r9, r11
    r9 = t37;

    // 0x1808b0b60: xor rcx, r9
    rcx = t38;

    // 0x1808b0b6f: sete cl
    rcx = t39;

    // 0x1808b0b72: and ecx, esi
    rcx = t40;

    // 0x1808b0b78: imul rdx, rcx
    rdx = t41;

    // 0x1808b0b89: setb bl
    rbx = t42;

    // 0x1808b0bad: mov rcx, rdi
    rcx = v3303;

    // 0x1808b0bb0: mov r8, rdi
    r8 = v3303;

    // 0x1808b0bb6: add rax, rdx
    rax = t43;

    // 0x1808b0bb9: sub rcx, rdx
    rcx = t44;

    // 0x1808b0bbc: imul rcx, rsi
    rcx = v3325;

    // 0x1808b0bc0: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1808b0bcb: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1808b0bd7: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1808b0be0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1808b0bec: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1808b0bf5: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1808b0c13: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1808b0c22: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1808b0c31: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1808b0c48: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1808b0c57: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1808b0c66: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1808b0ca5: mov rcx, rsi
    rcx = v3467;

    // 0x1808b0cfc: or r14, rax
    r14 = v3702;

    // 0x1808b0d32: mov eax, ebx
    rax = t45;

    // 0x1808b0d34: or al, cl
    rax = t46;

    // 0x1808b0d43: imul r8, rax
    r8 = v3797;

    // 0x1808b0e32: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3467;

    // 0x1808b0e46: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3576;

    // 0x1808b0e4d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3818;

    // 0x1808b0e66: mov rax, qword ptr [rbp - 0x68]
    rax = v3655;

    // 0x1808b0e80: or rdi, rax
    rdi = v4331;

    // 0x1808b0e8d: imul rax, qword ptr [rbp - 0xc0]
    rax = v4347;

    // 0x1808b0e9a: mov r8, qword ptr [rbp - 0x108]
    r8 = v3441;

    // 0x1808b0ea4: lea r11d, [rsi + r8]
    r11 = t47;

    // 0x1808b0ea8: mov r12d, r11d
    r12 = t47;

    // 0x1808b0eab: sub r11d, ecx
    r11 = t47;

    // 0x1808b0eae: sub r11d, ecx
    r11 = t47;

    // 0x1808b0eb1: mov r9d, r8d
    r9 = t48;

    // 0x1808b0eb4: and r9d, r13d
    r9 = t49;

    // 0x1808b0eb7: and r12d, r13d
    r12 = t50;

    // 0x1808b0eba: and r11d, r13d
    r11 = t51;

    // 0x1808b0ec4: mov r15d, r8d
    r15 = t52;

    // 0x1808b0ec7: mov r14, r8
    r14 = v4363;

    // 0x1808b0eca: shr r15d, 0xb
    r15 = t53;

    // 0x1808b0ece: lea edx, [r10 + r15]
    rdx = t53;

    // 0x1808b0ed2: and r15d, r13d
    r15 = t54;

    // 0x1808b0ef0: add edx, ebx
    rdx = t53;

    // 0x1808b0ef2: mov r12d, edx
    r12 = t53;

    // 0x1808b0ef5: and r12d, r13d
    r12 = t55;

    // 0x1808b0ef8: sub edx, r8d
    rdx = t53;

    // 0x1808b0efb: sub edx, r9d
    rdx = t53;

    // 0x1808b0efe: and r13d, edx
    r13 = t56;

    // 0x1808b0f01: shl edx, 0xb
    rdx = t57;

    // 0x1808b0f04: or edx, r11d
    rdx = t58;

    // 0x1808b0f07: mov r11d, r14d
    r11 = t59;

    // 0x1808b0f0a: shr r11d, 0x16
    r11 = t60;

    // 0x1808b0f5c: add esi, r11d
    rsi = t60;

    // 0x1808b0f5f: add esi, r15d
    rsi = t60;

    // 0x1808b0f62: sub esi, r10d
    rsi = t60;

    // 0x1808b0f6a: and edx, ecx
    rdx = t61;

    // 0x1808b0f6c: shl esi, 0x16
    rsi = t62;

    // 0x1808b0f6f: or edx, esi
    rdx = t63;

    // 0x1808b0f7b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2831;

    // 0x1808b0fad: imul rsi, qword ptr [rbp - 0x18]
    rsi = t64;

    // 0x1808b0fb2: add rsi, rbp
    rsi = t65;

    // 0x1808b0fb5: add rsi, -0x190
    rsi = t66;

    // 0x1808b0fc9: mov r14, qword ptr [rbp - 0x78]
    r14 = v2805;

    // 0x1808b0fcd: mov r9, r14
    r9 = v4831;

    // 0x1808b0fd0: sub r9, rsi
    r9 = t67;

    // 0x1808b0fd3: add r9, r8
    r9 = t68;

    // 0x1808b0fd6: mov r10, qword ptr [rbp - 0x128]
    r10 = v3376;

    // 0x1808b0fdd: sub r10, rsi
    r10 = t69;

    // 0x1808b0fe0: add rcx, r10
    rcx = t70;

    // 0x1808b0fe3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3290;

    // 0x1808b0fe7: imul rcx, rbx
    rcx = v4861;

    // 0x1808b0feb: sub r9, rcx
    r9 = t71;

    // 0x1808b0ff8: add r8, r9
    r8 = t72;

    // 0x1808b0ffb: mov r15, qword ptr [rbp - 0x28]
    r15 = v3774;

    // 0x1808b0fff: imul r8, r15
    r8 = v4885;

    // 0x1808b1010: mov r9, r12
    r9 = v4756;

    // 0x1808b102a: add rax, r10
    rax = t73;

    // 0x1808b102d: sub rax, rcx
    rax = t74;

    // 0x1808b1030: sub rax, r8
    rax = t75;

    // 0x1808b103d: add rdx, rax
    rdx = t76;

    // 0x1808b1040: add rcx, rsi
    rcx = t77;

    // 0x1808b1043: add rcx, r8
    rcx = t78;

    // 0x1808b1055: mov r11, r14
    r11 = v4831;

    // 0x1808b1099: imul rcx, rbx
    rcx = v5023;

    // 0x1808b10ba: mov r10, r15
    r10 = v4893;

    // 0x1808b10bd: imul rdx, r15
    rdx = v5073;

    // 0x1808b1100: sub rdx, rdi
    rdx = v5162;

    // 0x1808b1109: mov r15, rdi
    r15 = v4990;

    // 0x1808b110f: imul rdx, r10
    rdx = v5192;

    // 0x1808b1113: sub r15, rdi
    r15 = v5211;

    // 0x1808b1120: add rdx, rdi
    rdx = v5218;

    // 0x1808b1127: add r15, rdx
    r15 = v5249;

    // 0x1808b1151: mov r10, qword ptr [rbp - 0x38]
    r10 = v2969;

    // 0x1808b1155: xor r10, rdx
    r10 = t79;

    // 0x1808b1158: imul r10, rdx
    r10 = t80;

    // 0x1808b115c: mov rcx, r10
    rcx = v5307;

    // 0x1808b115f: shr rcx, 0x3c
    rcx = t81;

    // 0x1808b1163: mov rsi, r10
    rsi = v5307;

    // 0x1808b1166: shr rsi, 0x20
    rsi = t82;

    // 0x1808b116a: shr rsi, cl
    rsi = t83;

    // 0x1808b116d: xor rsi, r10
    rsi = t84;

    // 0x1808b1170: mov r14, rsi
    r14 = v5336;

    // 0x1808b117d: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3521;

    // 0x1808b1184: mov r11, rbx
    r11 = v5347;

    // 0x1808b1187: xor r11, rsi
    r11 = v5345;

    // 0x1808b118e: mov rcx, r11
    rcx = v5358;

    // 0x1808b1195: mov r10, r11
    r10 = v5358;

    // 0x1808b119f: imul r14, rdx
    r14 = t85;

    // 0x1808b11a3: xor r14, qword ptr [rbp - 0x40]
    r14 = t86;

    // 0x1808b11bf: mov r11, rbx
    r11 = v5347;

    // 0x1808b11c2: xor r11, rsi
    r11 = v5420;

    // 0x1808b11c9: mov rcx, r11
    rcx = v5431;

    // 0x1808b11d0: mov rdx, r11
    rdx = v5431;

    // 0x1808b11ee: mov r11, rbx
    r11 = v5347;

    // 0x1808b11f1: mov r12, rbx
    r12 = v5347;

    // 0x1808b11f4: xor r11, rsi
    r11 = v5478;

    // 0x1808b11fb: mov rcx, r11
    rcx = v5491;

    // 0x1808b1202: mov rbx, r11
    rbx = v5491;

    // 0x1808b124f: add rsi, r14
    rsi = t87;

    // 0x1808b126b: mov r14, r12
    r14 = v5482;

    // 0x1808b126e: xor r14, r11
    r14 = v5629;

    // 0x1808b1275: mov rcx, r14
    rcx = v5640;

    // 0x1808b127c: mov r12, r14
    r12 = v5640;

    // 0x1808b12b9: mov r13, qword ptr [rbp - 0x30]
    r13 = v4990;

    // 0x1808b12bd: mov r11, r13
    r11 = v5729;

    // 0x1808b12c0: xor r11, r8
    r11 = v5727;

    // 0x1808b12c7: mov rcx, r11
    rcx = v5740;

    // 0x1808b12ce: mov r10, r11
    r10 = v5740;

    // 0x1808b12db: or r14d, dword ptr [rbp - 0x18]
    r14 = t40;

    // 0x1808b12df: mov r15, r14
    r15 = v5776;

    // 0x1808b12f7: mov rbx, r13
    rbx = v5729;

    // 0x1808b12fa: xor rbx, r11
    rbx = v5807;

    // 0x1808b1301: mov rcx, rbx
    rcx = v5818;

    // 0x1808b1308: mov r8, rbx
    r8 = v5818;

    // 0x1808b1326: mov rbx, r13
    rbx = v5729;

    // 0x1808b1329: xor rbx, r11
    rbx = v5865;

    // 0x1808b1330: mov rcx, rbx
    rcx = v5876;

    // 0x1808b1337: mov r14, rbx
    r14 = v5876;

    // 0x1808b133e: shr r14, cl
    r14 = v5891;

    // 0x1808b1365: imul rsi, r15
    rsi = t88;

    // 0x1808b1372: mov r12, qword ptr [rbp - 0x10]
    r12 = v3290;

    // 0x1808b1387: sub r10, rsi
    r10 = t89;

    // 0x1808b138a: imul r10, r9
    r10 = v5980;

    // 0x1808b13a5: mov r14, r13
    r14 = v5729;

    // 0x1808b13a8: xor r14, r11
    r14 = v6012;

    // 0x1808b13af: mov rcx, r14
    rcx = v6023;

    // 0x1808b13b6: mov r15, r14
    r15 = v6023;

    // 0x1808b13d1: mov rax, r12
    rax = v5958;

    // 0x1808b13fa: mov rax, rdx
    rax = v6111;

    // 0x1808b140b: mov rdi, r13
    rdi = v5729;

    // 0x1808b140e: xor rdi, rdx
    rdi = v6131;

    // 0x1808b1415: mov rcx, rdi
    rcx = v6142;

    // 0x1808b141c: mov r11, rdi
    r11 = v6142;

    // 0x1808b1430: add r10, rsi
    r10 = t90;

    // 0x1808b1433: sub r11, r10
    r11 = t91;

    // 0x1808b1440: add rdi, r11
    rdi = t92;

    // 0x1808b1447: add rdi, r10
    rdi = v6189;

    // 0x1808b1454: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2818;

    // 0x1808b145b: mov r8, r13
    r8 = v6229;

    // 0x1808b145e: xor r8, rsi
    r8 = t93;

    // 0x1808b1461: imul r8, rsi
    r8 = t94;

    // 0x1808b1465: mov rcx, r8
    rcx = v6240;

    // 0x1808b1468: shr rcx, 0x3c
    rcx = t95;

    // 0x1808b146c: mov rdx, r8
    rdx = v6240;

    // 0x1808b146f: shr rdx, 0x20
    rdx = t96;

    // 0x1808b1473: shr rdx, cl
    rdx = t97;

    // 0x1808b1480: mov r11, r13
    r11 = v6229;

    // 0x1808b1483: xor r11, r10
    r11 = t98;

    // 0x1808b1486: imul r11, r10
    r11 = t99;

    // 0x1808b148a: mov rcx, r11
    rcx = v6280;

    // 0x1808b148d: shr rcx, 0x3c
    rcx = t100;

    // 0x1808b1491: mov rbx, r11
    rbx = v6280;

    // 0x1808b1494: shr rbx, 0x20
    rbx = t101;

    // 0x1808b1498: shr rbx, cl
    rbx = t102;

    // 0x1808b149b: xor rdx, r8
    rdx = t103;

    // 0x1808b149e: imul rdx, rsi
    rdx = t104;

    // 0x1808b14a2: xor rbx, r11
    rbx = t105;

    // 0x1808b14a5: imul rbx, r10
    rbx = t106;

    // 0x1808b14a9: xor rbx, rdx
    rbx = t107;

    // 0x1808b14b6: xor rsi, rbx
    rsi = t108;

    // 0x1808b14c3: mov r10, r13
    r10 = v6229;

    // 0x1808b14c6: xor r10, r8
    r10 = t109;

    // 0x1808b14c9: imul r10, r8
    r10 = t110;

    // 0x1808b14cd: mov rcx, r10
    rcx = v6358;

    // 0x1808b14d0: shr rcx, 0x3c
    rcx = t111;

    // 0x1808b14d4: mov r11, r10
    r11 = v6358;

    // 0x1808b14d7: shr r11, 0x20
    r11 = t112;

    // 0x1808b14db: shr r11, cl
    r11 = t113;

    // 0x1808b14de: xor r11, r10
    r11 = t114;

    // 0x1808b14e1: imul r11, r8
    r11 = t115;

    // 0x1808b14e5: xor r11, rdx
    r11 = t116;

    // 0x1808b14f2: xor rcx, r11
    rcx = t117;

    // 0x1808b14f5: mov rax, qword ptr [rbp - 0x58]
    rax = v2831;

    // 0x1808b14fb: mov r14, qword ptr [rbp - 0x28]
    r14 = v3774;

    // 0x1808b150c: sub r8, rdi
    r8 = t118;

    // 0x1808b1517: imul r8, r9
    r8 = v6429;

    // 0x1808b151b: or rcx, rsi
    rcx = t119;

    // 0x1808b151e: sete bl
    rbx = t120;

    // 0x1808b152b: mov r10, r13
    r10 = v6229;

    // 0x1808b152e: xor r10, rsi
    r10 = t121;

    // 0x1808b1531: imul r10, rsi
    r10 = t122;

    // 0x1808b1535: mov rcx, r10
    rcx = v6474;

    // 0x1808b1538: shr rcx, 0x3c
    rcx = t123;

    // 0x1808b153c: mov r11, r10
    r11 = v6474;

    // 0x1808b153f: shr r11, 0x20
    r11 = t124;

    // 0x1808b1543: shr r11, cl
    r11 = t125;

    // 0x1808b1546: and bl, r14b
    rbx = t126;

    // 0x1808b1549: xor r11, r10
    r11 = t127;

    // 0x1808b154c: imul r11, rsi
    r11 = t128;

    // 0x1808b1550: xor r11, rdx
    r11 = t129;

    // 0x1808b1562: sete sil
    rsi = t130;

    // 0x1808b1566: mov r14, rsi
    r14 = v6545;

    // 0x1808b1573: mov r11, r13
    r11 = v6229;

    // 0x1808b1576: xor r11, rsi
    r11 = t131;

    // 0x1808b1579: imul r11, rsi
    r11 = t132;

    // 0x1808b157d: mov rcx, r11
    rcx = v6560;

    // 0x1808b1580: shr rcx, 0x3c
    rcx = t133;

    // 0x1808b1584: mov r10, r11
    r10 = v6560;

    // 0x1808b1587: shr r10, 0x20
    r10 = t134;

    // 0x1808b158b: shr r10, cl
    r10 = t135;

    // 0x1808b158e: movzx ecx, bl
    rcx = t136;

    // 0x1808b1591: and r14d, ecx
    r14 = t137;

    // 0x1808b1594: mov r9, r14
    r9 = v6594;

    // 0x1808b159b: xor r10, r11
    r10 = t138;

    // 0x1808b159e: imul r10, rsi
    r10 = t139;

    // 0x1808b15a2: xor r10, rdx
    r10 = t140;

    // 0x1808b15a5: sub r10, rdi
    r10 = t141;

    // 0x1808b15a8: sub r10, r8
    r10 = t142;

    // 0x1808b15b5: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3482;

    // 0x1808b15bc: mov rbx, r14
    rbx = v6650;

    // 0x1808b15bf: xor rbx, rdx
    rbx = v6648;

    // 0x1808b15c6: mov rcx, rbx
    rcx = v6661;

    // 0x1808b15cd: mov r11, rbx
    r11 = v6661;

    // 0x1808b15e1: add rsi, r10
    rsi = t143;

    // 0x1808b15f5: mov rbx, r14
    rbx = v6650;

    // 0x1808b15f8: xor rbx, rdx
    rbx = v6711;

    // 0x1808b15ff: mov rcx, rbx
    rcx = v6722;

    // 0x1808b1606: mov r10, rbx
    r10 = v6722;

    // 0x1808b1631: mov rbx, r14
    rbx = v6650;

    // 0x1808b1634: mov r12, r14
    r12 = v6650;

    // 0x1808b1637: xor rbx, r11
    rbx = v6778;

    // 0x1808b163e: mov rcx, rbx
    rcx = v6791;

    // 0x1808b1645: mov r14, rbx
    r14 = v6791;

    // 0x1808b1666: imul rsi, r9
    rsi = t144;

    // 0x1808b166d: mov r9, qword ptr [rbp - 0x20]
    r9 = v4918;

    // 0x1808b1674: lea r11, [r8 + rsi]
    r11 = t145;

    // 0x1808b1678: add r11, rdi
    r11 = t146;

    // 0x1808b1685: sub rbx, r11
    rbx = t147;

    // 0x1808b16a0: mov r15, r12
    r15 = v6782;

    // 0x1808b16a3: mov rax, r12
    rax = v6782;

    // 0x1808b16a6: xor r15, r14
    r15 = v6897;

    // 0x1808b16ad: mov rcx, r15
    rcx = v6910;

    // 0x1808b16b4: mov r12, r15
    r12 = v6910;

    // 0x1808b16e9: xor rax, r12
    rax = v6983;

    // 0x1808b16f0: mov rcx, rax
    rcx = v6992;

    // 0x1808b16f7: mov r15, rax
    r15 = v6992;

    // 0x1808b1711: sub r15, rdi
    r15 = t148;

    // 0x1808b1714: sub r15, r8
    r15 = t149;

    // 0x1808b1717: sub r15, rsi
    r15 = t150;

    // 0x1808b171a: sub r15, rbx
    r15 = v7064;

    // 0x1808b1727: add rcx, r15
    rcx = t151;

    // 0x1808b172a: add r11, qword ptr [rbp - 0x120]
    r11 = t152;

    // 0x1808b1731: add r11, rbx
    r11 = v7090;

    // 0x1808b173e: add rdx, r11
    rdx = t153;

    // 0x1808b1741: mov rdi, r9
    rdi = v7023;

    // 0x1808b1748: add rdx, rcx
    rdx = v7108;

    // 0x1808b174f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3350;

    // 0x1808b1756: mov r12, r9
    r12 = v7141;

    // 0x1808b1759: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3467;

    // 0x1808b1760: sub r12, rsi
    r12 = t154;

    // 0x1808b1763: mov r8, qword ptr [rbp - 0x10]
    r8 = v6594;

    // 0x1808b1767: mov rax, r8
    rax = v7155;

    // 0x1808b176a: or rax, qword ptr [rbp - 0x18]
    rax = t155;

    // 0x1808b1772: mov rcx, rax
    rcx = v7159;

    // 0x1808b1775: mov r10, qword ptr [rbp - 0x70]
    r10 = v5960;

    // 0x1808b1779: or rcx, r10
    rcx = t156;

    // 0x1808b1783: mov rbx, r13
    rbx = v6882;

    // 0x1808b178a: mov rax, r13
    rax = v6882;

    // 0x1808b178d: or rax, rdi
    rax = v7116;

    // 0x1808b1794: mov r13, rdi
    r13 = v7116;

    // 0x1808b179e: or rcx, rax
    rcx = v7181;

    // 0x1808b17a1: mov r15, qword ptr [rbp - 0x38]
    r15 = v6111;

    // 0x1808b17a5: or rcx, r15
    rcx = v7245;

    // 0x1808b17a8: mov r14, rcx
    r14 = v7254;

    // 0x1808b17b4: mov rax, qword ptr [rbp - 0x88]
    rax = v5707;

    // 0x1808b17c5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3212;

    // 0x1808b17cc: or rax, qword ptr [rbp - 0xb0]
    rax = t157;

    // 0x1808b17d8: setne al
    rax = t158;

    // 0x1808b17db: and eax, ecx
    rax = t159;

    // 0x1808b17dd: mov r11, rax
    r11 = v7306;

    // 0x1808b17f5: or rax, qword ptr [rbp - 0xa0]
    rax = v3744;

    // 0x1808b17fc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2818;

    // 0x1808b1803: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3363;

    // 0x1808b1807: sub rdi, rdx
    rdi = t160;

    // 0x1808b180a: or rax, r8
    rax = v7155;

    // 0x1808b1811: imul rax, rdi
    rax = t161;

    // 0x1808b1815: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3469;

    // 0x1808b181c: sub rcx, rdx
    rcx = t162;

    // 0x1808b181f: sub rcx, rax
    rcx = t163;

    // 0x1808b1822: sub rdi, rax
    rdi = t164;

    // 0x1808b1825: add rax, rdx
    rax = t165;

    // 0x1808b182c: add rax, rcx
    rax = v7413;

    // 0x1808b182f: sub rdi, rcx
    rdi = v7405;

    // 0x1808b1836: add rdi, rax
    rdi = v7425;

    // 0x1808b183d: mov rax, r14
    rax = v7261;

    // 0x1808b1840: or rax, r11
    rax = t166;

    // 0x1808b184a: imul r12, rax
    r12 = t167;

    // 0x1808b184e: add r12, rsi
    r12 = t168;

    // 0x1808b1866: add rax, rdx
    rax = t169;

    // 0x1808b1869: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3389;

    // 0x1808b186d: sub rcx, rax
    rcx = t170;

    // 0x1808b1874: mov rbx, rax
    rbx = v7516;

    // 0x1808b1881: lea r11, [rcx + rax]
    r11 = t171;

    // 0x1808b1885: imul r11, qword ptr [rbp - 0x40]
    r11 = t172;

    // 0x1808b188a: or r15, r10
    r15 = v7179;

    // 0x1808b188d: mov r8, r15
    r8 = v7555;

    // 0x1808b1897: mov rcx, r9
    rcx = v7141;

    // 0x1808b189a: mov eax, ecx
    rax = t173;

    // 0x1808b189c: and eax, 0xbbd77ae
    rax = t174;

    // 0x1808b18a1: add eax, eax
    rax = t175;

    // 0x1808b18a8: lea edx, [r9 + rsi]
    rdx = t176;

    // 0x1808b18b2: and edx, r9d
    rdx = t177;

    // 0x1808b18b5: neg eax
    rax = t178;

    // 0x1808b18b7: lea r15d, [rcx + rax]
    r15 = t179;

    // 0x1808b18bb: add r15d, 0x2bbd77ae
    r15 = t180;

    // 0x1808b18c2: mov rax, rcx
    rax = v7575;

    // 0x1808b18c5: and r15d, r9d
    r15 = t181;

    // 0x1808b18c8: shr rcx, 0x1e
    rcx = t182;

    // 0x1808b18cc: mov r14, rax
    r14 = v7633;

    // 0x1808b18cf: shr r14, 0x1d
    r14 = t183;

    // 0x1808b18d3: and r14d, 0x265746d9
    r14 = t184;

    // 0x1808b18df: setb r12b
    r12 = t185;

    // 0x1808b18e9: seta r13b
    r13 = t186;

    // 0x1808b18ed: add ecx, r12d
    rcx = t187;

    // 0x1808b18f6: lea edx, [rcx + r9]
    rdx = t188;

    // 0x1808b18fa: mov esi, edx
    rsi = t188;

    // 0x1808b1902: and esi, r10d
    rsi = t189;

    // 0x1808b1905: sub edx, r14d
    rdx = t190;

    // 0x1808b1908: sub edx, r13d
    rdx = t191;

    // 0x1808b190b: and r10d, edx
    r10 = t192;

    // 0x1808b190e: shl rdx, 0x1e
    rdx = t193;

    // 0x1808b1912: or r15, rdx
    r15 = t194;

    // 0x1808b1915: mov rdi, rax
    rdi = v7633;

    // 0x1808b1918: shr rdi, 0x3c
    rdi = t195;

    // 0x1808b191c: shr rax, 0x3b
    rax = t196;

    // 0x1808b1920: and al, 7
    rax = t197;

    // 0x1808b1925: setb r9b
    r9 = t198;

    // 0x1808b192f: sete cl
    rcx = t199;

    // 0x1808b1932: and r12b, cl
    r12 = t200;

    // 0x1808b1935: or r12b, r9b
    r12 = t201;

    // 0x1808b1938: add r14d, r13d
    r14 = t202;

    // 0x1808b193b: neg r14d
    r14 = t203;

    // 0x1808b1945: sete cl
    rcx = t204;

    // 0x1808b1948: and r13b, cl
    r13 = t205;

    // 0x1808b194e: seta cl
    rcx = t206;

    // 0x1808b1951: or cl, r13b
    rcx = t207;

    // 0x1808b1954: add cl, al
    rcx = t208;

    // 0x1808b1956: add r12b, dil
    r12 = t209;

    // 0x1808b1963: and r15, rax
    r15 = t210;

    // 0x1808b1966: sub r12b, cl
    r12 = t211;

    // 0x1808b1969: add r12b, 0xb
    r12 = t212;

    // 0x1808b196d: movzx eax, r12b
    rax = t213;

    // 0x1808b1971: shl rax, 0x3c
    rax = t214;

    // 0x1808b1975: add r15, rax
    r15 = t215;

    // 0x1808b1982: mov r13, rax
    r13 = v7934;

    // 0x1808b1985: sub r13, r11
    r13 = t216;

    // 0x1808b1988: add r15, r13
    r15 = t217;

    // 0x1808b198f: sub r15, rbx
    r15 = t218;

    // 0x1808b1992: imul r15, r8
    r15 = v7965;

    // 0x1808b1996: mov r10, qword ptr [rbp - 0x30]
    r10 = v4990;

    // 0x1808b199a: mov r12, r10
    r12 = v7977;

    // 0x1808b199d: sub r12, rbx
    r12 = t219;

    // 0x1808b19a0: add r12, r13
    r12 = t220;

    // 0x1808b19a3: sub r12, r15
    r12 = t221;

    // 0x1808b19a6: imul r12, qword ptr [rbp - 0x18]
    r12 = v7997;

    // 0x1808b19ab: add r11, r15
    r11 = t222;

    // 0x1808b19ae: mov r14, qword ptr [rbp - 0x50]
    r14 = v7526;

    // 0x1808b19b2: sub r14, r11
    r14 = t223;

    // 0x1808b19b5: sub r14, r12
    r14 = t224;

    // 0x1808b19b8: add r14, rax
    r14 = t225;

    // 0x1808b19bb: mov rcx, r10
    rcx = v7977;

    // 0x1808b19be: mov rax, qword ptr [rbp - 0xe0]
    rax = v3428;

    // 0x1808b19c5: or rcx, rax
    rcx = v8045;

    // 0x1808b19c8: lea rdx, [r10 + rax]
    rdx = v8045;

    // 0x1808b19cc: mov rsi, rdx
    rsi = v8054;

    // 0x1808b19d2: mov r8, r14
    r8 = v8035;

    // 0x1808b19d5: imul r8, qword ptr [rbp - 0x10]
    r8 = t226;

    // 0x1808b19e4: mov r9, r10
    r9 = v7977;

    // 0x1808b19ea: and rsi, rbx
    rsi = t227;

    // 0x1808b19f1: shr rax, 0x21
    rax = t228;

    // 0x1808b19f8: or ecx, eax
    rcx = t229;

    // 0x1808b19fd: adc r10d, eax
    r10 = t230;

    // 0x1808b1a06: sbb r10d, ecx
    r10 = t231;

    // 0x1808b1a09: shl r10, 0x21
    r10 = t232;

    // 0x1808b1a0d: or r10, rdx
    r10 = v8155;

    // 0x1808b1a10: mov rax, qword ptr [rbp - 0x80]
    rax = v7545;

    // 0x1808b1a14: sub r13, rax
    r13 = t233;

    // 0x1808b1a17: add r13, r10
    r13 = t234;

    // 0x1808b1a1a: sub r13, r15
    r13 = t235;

    // 0x1808b1a1d: add r11, rax
    r11 = t236;

    // 0x1808b1a20: sub r13, r12
    r13 = t237;

    // 0x1808b1a23: add r11, r12
    r11 = t238;

    // 0x1808b1a26: sub r13, r8
    r13 = t239;

    // 0x1808b1a29: sub r14, r8
    r14 = t240;

    // 0x1808b1a2c: add r11, r8
    r11 = t241;

    // 0x1808b1a2f: mov r15, qword ptr [rbp - 0x60]
    r15 = v6882;

    // 0x1808b1a37: sub r14, r13
    r14 = v8227;

    // 0x1808b1a3a: add r11, r13
    r11 = v8235;

    // 0x1808b1a47: add rax, r11
    rax = t242;

    // 0x1808b1a4a: mov r13, qword ptr [rbp - 0x130]
    r13 = v7116;

    // 0x1808b1a55: add rax, r14
    rax = v8267;

    // 0x1808b1a58: mov r9, qword ptr [rbp - 0x168]
    r9 = v3402;

    // 0x1808b1a5f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3350;

    // 0x1808b1a66: sub r9, rcx
    r9 = t243;

    // 0x1808b1a69: mov r8, qword ptr [rbp - 0x40]
    r8 = v5776;

    // 0x1808b1a6d: imul r8, r9
    r8 = t244;

    // 0x1808b1a7b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2831;

    // 0x1808b1a82: add rcx, r8
    rcx = t245;

    // 0x1808b1a85: sub rsi, rcx
    rsi = t246;

    // 0x1808b1a92: add rdx, rsi
    rdx = t247;

    // 0x1808b1a95: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3454;

    // 0x1808b1a9c: sub rdi, rcx
    rdi = t248;

    // 0x1808b1a9f: add rdi, qword ptr [rbp - 0x158]
    rdi = t249;

    // 0x1808b1aa6: mov r11, qword ptr [rbp - 0x88]
    r11 = v7555;

    // 0x1808b1aad: imul rdx, r11
    rdx = v8336;

    // 0x1808b1ab1: add r8, rdx
    r8 = t250;

    // 0x1808b1ab4: sub r9, r8
    r9 = t251;

    // 0x1808b1ac4: sub rsi, rcx
    rsi = t252;

    // 0x1808b1ac7: add rcx, rdx
    rcx = t253;

    // 0x1808b1aca: sub rdi, rdx
    rdi = t254;

    // 0x1808b1acd: sub rsi, rdx
    rsi = t255;

    // 0x1808b1ad0: mov r8, qword ptr [rbp - 0x18]
    r8 = v6437;

    // 0x1808b1ad4: imul rdi, r8
    rdi = v8409;

    // 0x1808b1ad8: add rcx, rdi
    rcx = t256;

    // 0x1808b1adb: sub r9, rdi
    r9 = t257;

    // 0x1808b1ade: sub rsi, rdi
    rsi = t258;

    // 0x1808b1ae1: mov rdx, r9
    rdx = v8439;

    // 0x1808b1ae4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6594;

    // 0x1808b1ae8: imul rdx, rbx
    rdx = t259;

    // 0x1808b1aec: sub rsi, rdx
    rsi = t260;

    // 0x1808b1af9: add rdi, rsi
    rdi = t261;

    // 0x1808b1afc: add rcx, rdx
    rcx = t262;

    // 0x1808b1aff: mov rsi, r9
    rsi = v8439;

    // 0x1808b1b02: sub rsi, rdx
    rsi = t263;

    // 0x1808b1b05: mov r14, r15
    r14 = v8243;

    // 0x1808b1b0c: add rcx, rdi
    rcx = v8481;

    // 0x1808b1b0f: sub rsi, rdi
    rsi = v8491;

    // 0x1808b1b16: add rsi, rcx
    rsi = v8505;

    // 0x1808b1b19: mov cl, byte ptr [rbp - 1]
    rcx = t264;

    // 0x1808b1b1c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7326;

    // 0x1808b1b26: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6087;

    // 0x1808b1b34: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1808b1b3b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7122;

    // 0x1808b1b43: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7488;

    // 0x1808b1b4f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7445;

    // 0x1808b1b65: setne al
    rax = t265;

    // 0x1808b1b68: or al, cl
    rax = t265;

    // 0x1808b1b6a: and al, dil
    rax = t266;

    // 0x1808b1b6d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7159;

    // 0x1808b1b71: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7214;

    // 0x1808b1b75: or rdx, rdi
    rdx = v8632;

    // 0x1808b1b7f: or rdx, rax
    rdx = v8636;

    // 0x1808b1b90: imul rcx, rdx
    rcx = t267;

    // 0x1808b1b9e: add rdx, rcx
    rdx = t268;

    // 0x1808b1bb1: mov r15, qword ptr [rbp - 0x138]
    r15 = v7181;

    // 0x1808b1bb8: or r15, qword ptr [rbp - 0xa8]
    r15 = t269;

    // 0x1808b1bbf: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3428;

    // 0x1808b1bc6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3469;

    // 0x1808b1bcd: sub rcx, rsi
    rcx = t270;

    // 0x1808b1bd0: or r15, qword ptr [rbp - 0x38]
    r15 = v8707;

    // 0x1808b1bd4: mov rdx, r15
    rdx = v8726;

    // 0x1808b1bd7: imul rdx, rcx
    rdx = t271;

    // 0x1808b1bdb: sub r10, rsi
    r10 = t272;

    // 0x1808b1bde: sub r10, rdx
    r10 = t273;

    // 0x1808b1be1: sub rcx, rdx
    rcx = t274;

    // 0x1808b1be4: add rdx, rsi
    rdx = t275;

    // 0x1808b1beb: add rdx, r10
    rdx = v8763;

    // 0x1808b1bee: sub rcx, r10
    rcx = v8755;

    // 0x1808b1bf5: add rcx, rdx
    rcx = v8775;

    // 0x1808b1bf8: mov rsi, qword ptr [rbp - 0x180]
    rsi = v2792;

    // 0x1808b1bff: sub rsi, qword ptr [rbp - 0x160]
    rsi = t276;

    // 0x1808b1c10: add rdx, rsi
    rdx = t277;

    // 0x1808b1c13: mov rax, qword ptr [rbp - 0x28]
    rax = v7365;

    // 0x1808b1c17: or rax, rdi
    rax = v8823;

    // 0x1808b1c1a: imul rax, rdx
    rax = t278;

    // 0x1808b1c1e: add rax, qword ptr [rbp - 0x98]
    rax = t279;

    // 0x1808b1c29: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3467;

    // 0x1808b1c30: mov r9, qword ptr [rbp - 0x108]
    r9 = v3441;

    // 0x1808b1c37: sub rdi, r9
    rdi = t280;

    // 0x1808b1c3a: imul rdi, r11
    rdi = v8859;

    // 0x1808b1c3e: add r9, rdi
    r9 = t281;

    // 0x1808b1c41: mov rax, qword ptr [rbp - 0xd8]
    rax = v3350;

    // 0x1808b1c48: sub rax, r9
    rax = t282;

    // 0x1808b1c4b: imul rax, r8
    rax = v8881;

    // 0x1808b1c4f: add rdi, rax
    rdi = t283;

    // 0x1808b1c52: mov edx, dword ptr [rbp - 0x118]
    rdx = t284;

    // 0x1808b1c62: imul rsi, rdx
    rsi = t285;

    // 0x1808b1c70: imul r8, rdx
    r8 = t286;

    // 0x1808b1c74: sub rdx, r9
    rdx = t287;

    // 0x1808b1c77: sub rdx, rax
    rdx = t288;

    // 0x1808b1c7a: add rax, r9
    rax = t289;

    // 0x1808b1c7d: neg rdi
    rdi = t290;

    // 0x1808b1c80: mov r9, rdi
    r9 = v8940;

    // 0x1808b1c83: imul r9, rbx
    r9 = t291;

    // 0x1808b1c87: sub rdx, r9
    rdx = t292;

    // 0x1808b1c8a: sub rdi, r9
    rdi = t293;

    // 0x1808b1c8d: add rax, r9
    rax = t294;

    // 0x1808b1c94: sub rdi, rdx
    rdi = v8962;

    // 0x1808b1c97: add rax, rdx
    rax = v8970;

    // 0x1808b1c9e: add rax, rdi
    rax = v8990;

    // 0x1808b1ca1: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3454;

    // 0x1808b1ca8: mov ebx, edi
    rbx = t295;

    // 0x1808b1caa: and bl, 1
    rbx = t296;

    // 0x1808b1cad: add bl, bl
    rbx = t297;

    // 0x1808b1caf: lea edx, [rdi + 1]
    rdx = t298;

    // 0x1808b1cb2: mov r9d, edx
    r9 = t298;

    // 0x1808b1cb5: sub dl, bl
    rdx = t299;

    // 0x1808b1cb7: lea rbx, [r8 + rdi]
    rbx = t300;

    // 0x1808b1cbb: imul r15, rbx
    r15 = t301;

    // 0x1808b1cbf: add rsi, r15
    rsi = t302;

    // 0x1808b1cc2: mov r10d, edi
    r10 = t303;

    // 0x1808b1cc5: and r10b, 7
    r10 = t304;

    // 0x1808b1cc9: and r9b, 7
    r9 = t305;

    // 0x1808b1ccd: mov r14d, edi
    r14 = t306;

    // 0x1808b1cd0: shr r14d, 3
    r14 = t307;

    // 0x1808b1cd4: mov r11d, r14d
    r11 = t307;

    // 0x1808b1cd7: and r11b, 7
    r11 = t308;

    // 0x1808b1cde: adc r14b, 0
    r14 = t309;

    // 0x1808b1cea: mov ecx, r14d
    rcx = t310;

    // 0x1808b1ced: and cl, 7
    rcx = t311;

    // 0x1808b1cf0: and dl, 7
    rdx = t312;

    // 0x1808b1cf6: sbb r14b, 0
    r14 = t313;

    // 0x1808b1cfa: mov r9d, r14d
    r9 = t314;

    // 0x1808b1cfd: shl r14b, 3
    r14 = t315;

    // 0x1808b1d01: or r14b, dl
    r14 = t316;

    // 0x1808b1d04: and r9b, 7
    r9 = t317;

    // 0x1808b1d08: mov edx, edi
    rdx = t318;

    // 0x1808b1d0a: shr dl, 6
    rdx = t319;

    // 0x1808b1d10: adc dl, 0
    rdx = t320;

    // 0x1808b1d13: mov r10, qword ptr [rbp - 0x28]
    r10 = v8836;

    // 0x1808b1d22: sbb dl, 0
    rdx = t321;

    // 0x1808b1d2d: and rdi, 0xffffffffffffff00
    rdi = t322;

    // 0x1808b1d34: add rdi, r8
    rdi = t323;

    // 0x1808b1d37: shl dl, 6
    rdx = t324;

    // 0x1808b1d3a: and r14b, 0x3f
    r14 = t325;

    // 0x1808b1d3e: or r14b, dl
    r14 = t326;

    // 0x1808b1d41: movzx ecx, r14b
    rcx = t327;

    // 0x1808b1d45: add rdi, rcx
    rdi = t328;

    // 0x1808b1d48: sub rdi, r15
    rdi = t329;

    // 0x1808b1d4b: sub rbx, r15
    rbx = t330;

    // 0x1808b1d4e: mov r10, qword ptr [rbp - 0x60]
    r10 = v6882;

    // 0x1808b1d56: add rsi, rdi
    rsi = v9049;

    // 0x1808b1d59: sub rbx, rdi
    rbx = v9300;

    // 0x1808b1d60: add rbx, rsi
    rbx = v9314;

    // 0x1808b1d86: mov rsi, rdx
    rsi = v9364;

    // 0x1808b1d89: mov rax, qword ptr [rbp - 0xc8]
    rax = v2818;

    // 0x1808b1d90: sub rsi, rax
    rsi = t331;

    // 0x1808b1d93: add rsi, qword ptr [rbp - 0x100]
    rsi = v9376;

    // 0x1808b1d9a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5776;

    // 0x1808b1d9e: imul rsi, rdi
    rsi = t332;

    // 0x1808b1da2: sub rdx, rsi
    rdx = t333;

    // 0x1808b1da5: imul rdx, qword ptr [rbp - 0x140]
    rdx = t334;

    // 0x1808b1dad: add rcx, rax
    rcx = t335;

    // 0x1808b1db0: add rcx, rsi
    rcx = t336;

    // 0x1808b1dbd: add rsi, rcx
    rsi = t337;

    // 0x1808b1dc0: add rsi, rdx
    rsi = t338;

    // 0x1808b1dcb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3469;

    // 0x1808b1dd2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4990;

    // 0x1808b1dd6: sub rcx, rdx
    rcx = v9455;

    // 0x1808b1dd9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7466;

    // 0x1808b1de0: imul rcx, r8
    rcx = t339;

    // 0x1808b1de4: add rcx, rdx
    rcx = v9469;

    // 0x1808b1def: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7159;

    // 0x1808b1df3: or rsi, qword ptr [rbp - 0x48]
    rsi = v9492;

    // 0x1808b1df7: mov rax, qword ptr [rbp - 0xf8]
    rax = v3482;

    // 0x1808b1dfe: sub rax, rdx
    rax = v9501;

    // 0x1808b1e05: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5222;

    // 0x1808b1e0c: sub rcx, rsi
    rcx = v9515;

    // 0x1808b1e13: add rdx, rsi
    rdx = v9511;

    // 0x1808b1e16: sub rax, rsi
    rax = v9503;

    // 0x1808b1e19: add rdx, rcx
    rdx = v9525;

    // 0x1808b1e1c: sub rax, rcx
    rax = v9537;

    // 0x1808b1e23: add rax, rdx
    rax = v9545;

    // 0x1808b1e2e: mov eax, dword ptr [rbp - 0xe0]
    rax = t340;

    // 0x1808b1e3e: imul rcx, rax
    rcx = t341;

    // 0x1808b1e4c: imul rdx, rax
    rdx = t342;

    // 0x1808b1e50: add rdx, qword ptr [rbp - 0x118]
    rdx = t343;

    // 0x1808b1e57: imul rdx, r8
    rdx = t344;

    // 0x1808b1e5b: add rdx, rcx
    rdx = t345;

    // 0x1808b1e70: imul rax, qword ptr [rbp - 0x50]
    rax = t346;

    // 0x1808b1e7f: add rcx, rax
    rcx = t347;

    // 0x1808b1ea3: add rax, qword ptr [rbp - 0xb8]
    rax = t348;

    // 0x1808b1ebc: imul rax, rdi
    rax = t349;

    // 0x1808b1eca: imul rdx, rdi
    rdx = t350;

    // 0x1808b1ed8: add rcx, rdx
    rcx = t351;

    // 0x1808b1edb: imul rcx, qword ptr [rbp - 0x70]
    rcx = v9704;

    // 0x1808b1ee0: sub rdx, rcx
    rdx = t352;

    // 0x1808b1eed: add rsi, rdx
    rsi = t353;

    // 0x1808b1ef5: sub rdx, rsi
    rdx = v9716;

    // 0x1808b1f02: add rdi, rdx
    rdi = t354;

    // 0x1808b1f05: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9748;

    // 0x1808b1f0a: sub rdx, rdi
    rdx = t355;

    // 0x1808b1f17: add r8, rdx
    r8 = t356;

    // 0x1808b1f1a: imul r8, qword ptr [rbp - 0x10]
    r8 = t357;

    // 0x1808b1f1f: sub rdx, r8
    rdx = t358;

    // 0x1808b1f2c: add r9, rdx
    r9 = t359;

    // 0x1808b1f34: add rax, qword ptr [rbp - 0x128]
    rax = t360;

    // 0x1808b1f3b: add rax, rcx
    rax = t361;

    // 0x1808b1f3e: add rax, rsi
    rax = v9812;

    // 0x1808b1f41: add rax, rdi
    rax = t362;

    // 0x1808b1f44: add rax, r8
    rax = t363;

    // 0x1808b1f47: add rax, r9
    rax = v9836;

    // 0x1808b1f54: add rcx, rax
    rcx = t364;

    // 0x1808b1f57: add rcx, qword ptr [rbp - 0x78]
    rcx = t365;

    // 0x1808b1f62: pop rbp
    rbp = v2057;

    // 0x1803b106f: mov rsp, r12
    rsp = v8553;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8568;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8581;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8281;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8525;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8690;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8795;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9204;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9002;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9334;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9436;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9473;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9565;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9611;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9646;

    // 0x180019c50: mov r15, r8
    r15 = v9902;

    // 0x180019c53: mov rbp, rdx
    rbp = v9912;

    // 0x180019c56: mov rsi, rcx
    rsi = v9910;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5261;

    // 0x180019c6b: mov rdi, r9
    rdi = v9924;

    // 0x180019c6e: imul rdi, rdx
    rdi = t366;

    // 0x180019c72: mov r8, rdi
    r8 = v10090;

    // 0x180019c75: shr r8, 0x20
    r8 = t367;

    // 0x180019c79: mov rcx, rdi
    rcx = v10090;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t368;

    // 0x180019c80: shr r8, cl
    r8 = t369;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10129;

    // 0x180019c97: sub rcx, r12
    rcx = v10131;

    // 0x180019ca3: xor rdi, r8
    rdi = t370;

    // 0x180019ca6: imul rdi, rdx
    rdi = t371;

    // 0x180019caa: xor rdi, r9
    rdi = t372;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10127;

    // 0x180019cb8: sub rcx, r13
    rcx = v10181;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v10084;

    // 0x180019cc4: sub rax, r13
    rax = v10129;

    // 0x180019cd1: imul rcx, rdi
    rcx = t373;

    // 0x180019cdf: xor r15, rcx
    r15 = t374;

    // 0x180019ce7: mov rbp, rax
    rbp = v10204;

    // 0x180019cea: mov ecx, r15d
    rcx = t375;

    // 0x180019cfa: imul rcx, rdi
    rcx = t376;

    // 0x180019d08: xor rdx, rcx
    rdx = t377;

    // 0x180019d0b: mov rcx, rdx
    rcx = v10258;

    // 0x180019d0e: xor rcx, rbp
    rcx = v10265;

    // 0x180019d11: add rbp, rax
    rbp = v10204;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v10202;

    // 0x180019d23: cmova rbp, rdx
    rbp = t378;

    // 0x180019d31: imul rax, rdi
    rax = t379;

    // 0x180019d44: xor rcx, r9
    rcx = t380;

    // 0x180019d47: xor rcx, rax
    rcx = t381;

    // 0x180019d54: imul rax, rdi
    rax = t382;

    // 0x180019d5f: sub r8, rax
    r8 = t383;

    // 0x180019d62: mov rdx, rbp
    rdx = v10311;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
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
    *(uint8_t*)0x7fff001fee7f = t391;
    *(uint8_t*)0x7fff001fee7e = t392;
    *(uint8_t*)0x7fff001fee7d = t393;
    *(uint8_t*)0x7fff001fee7c = t394;
    *(uint8_t*)0x7fff001fee7b = t395;
    *(uint8_t*)0x7fff001fee7a = t396;
    *(uint8_t*)0x7fff001fee79 = t397;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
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
    *(uint8_t*)0x7fff001feebf = t405;
    *(uint8_t*)0x7fff001feebe = t406;
    *(uint8_t*)0x7fff001feebd = t407;
    *(uint8_t*)0x7fff001feebc = t408;
    *(uint8_t*)0x7fff001feebb = t409;
    *(uint8_t*)0x7fff001feeba = t410;
    *(uint8_t*)0x7fff001feeb9 = t411;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t419;
    *(uint8_t*)0x7fff001feee6 = t420;
    *(uint8_t*)0x7fff001feee5 = t421;
    *(uint8_t*)0x7fff001feee4 = t422;
    *(uint8_t*)0x7fff001feee3 = t423;
    *(uint8_t*)0x7fff001feee2 = t424;
    *(uint8_t*)0x7fff001feee1 = t425;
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
    *(uint8_t*)0x7fff001feeff = t426;
    *(uint8_t*)0x7fff001feefe = t427;
    *(uint8_t*)0x7fff001feefd = t428;
    *(uint8_t*)0x7fff001feefc = t429;
    *(uint8_t*)0x7fff001feefb = t430;
    *(uint8_t*)0x7fff001feefa = t431;
    *(uint8_t*)0x7fff001feef9 = t432;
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
    *(uint8_t*)0x7fff001fef0f = t433;
    *(uint8_t*)0x7fff001fef0e = t434;
    *(uint8_t*)0x7fff001fef0d = t435;
    *(uint8_t*)0x7fff001fef0c = t436;
    *(uint8_t*)0x7fff001fef0b = t437;
    *(uint8_t*)0x7fff001fef0a = t438;
    *(uint8_t*)0x7fff001fef09 = t439;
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
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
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
    *(uint8_t*)0x7fff001fef7f = t454;
    *(uint8_t*)0x7fff001fef7e = t455;
    *(uint8_t*)0x7fff001fef7d = t456;
    *(uint8_t*)0x7fff001fef7c = t457;
    *(uint8_t*)0x7fff001fef7b = t458;
    *(uint8_t*)0x7fff001fef7a = t459;
    *(uint8_t*)0x7fff001fef79 = t460;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t461;
    *(uint8_t*)0x7fff001fefbe = t462;
    *(uint8_t*)0x7fff001fefbd = t463;
    *(uint8_t*)0x7fff001fefbc = t464;
    *(uint8_t*)0x7fff001fefbb = t465;
    *(uint8_t*)0x7fff001fefba = t466;
    *(uint8_t*)0x7fff001fefb9 = t467;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803df530: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813ed234: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813ed245: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808b09d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808b09ec: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t468;
    *(uint8_t*)0x7fff001fecb6 = t469;
    *(uint8_t*)0x7fff001fecb5 = t470;
    *(uint8_t*)0x7fff001fecb4 = t471;
    *(uint8_t*)0x7fff001fecb3 = t472;
    *(uint8_t*)0x7fff001fecb2 = t473;
    *(uint8_t*)0x7fff001fecb1 = t474;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x1808b09fb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1808b0a07: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t475;
    *(uint8_t*)0x7fff001fed6e = t476;
    *(uint8_t*)0x7fff001fed6d = t477;
    *(uint8_t*)0x7fff001fed6c = t478;
    *(uint8_t*)0x7fff001fed6b = t479;
    *(uint8_t*)0x7fff001fed6a = t480;
    *(uint8_t*)0x7fff001fed69 = t481;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x1808b0a20: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x1808b0ae0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t482;
    *(uint8_t*)0x7fff001fedfe = t483;
    *(uint8_t*)0x7fff001fedfd = t484;
    *(uint8_t*)0x7fff001fedfc = t485;
    *(uint8_t*)0x7fff001fedfb = t486;
    *(uint8_t*)0x7fff001fedfa = t487;
    *(uint8_t*)0x7fff001fedf9 = t488;
    *(uint64_t*)0x7fff001fedf8 = v2969;

    // 0x1808b0b06: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t489;
    *(uint8_t*)0x7fff001fedf6 = t490;
    *(uint8_t*)0x7fff001fedf5 = t491;
    *(uint8_t*)0x7fff001fedf4 = t492;
    *(uint8_t*)0x7fff001fedf3 = t493;
    *(uint8_t*)0x7fff001fedf2 = t494;
    *(uint8_t*)0x7fff001fedf1 = t495;
    *(uint64_t*)0x7fff001fedf0 = v3025;

    // 0x1808b0b1c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t496;
    *(uint8_t*)0x7fff001fed86 = t497;
    *(uint8_t*)0x7fff001fed85 = t498;
    *(uint8_t*)0x7fff001fed84 = t499;
    *(uint8_t*)0x7fff001fed83 = t500;
    *(uint8_t*)0x7fff001fed82 = t501;
    *(uint8_t*)0x7fff001fed81 = t502;
    *(uint64_t*)0x7fff001fed80 = v3132;

    // 0x1808b0b63: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t503;
    *(uint8_t*)0x7fff001fed8e = t504;
    *(uint8_t*)0x7fff001fed8d = t505;
    *(uint8_t*)0x7fff001fed8c = t506;
    *(uint8_t*)0x7fff001fed8b = t507;
    *(uint8_t*)0x7fff001fed8a = t508;
    *(uint8_t*)0x7fff001fed89 = t509;
    *(uint64_t*)0x7fff001fed88 = v3212;

    // 0x1808b0b72: and ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1808b0b74: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t511;
    *(uint8_t*)0x7fff001fee1e = t512;
    *(uint8_t*)0x7fff001fee1d = t513;
    *(uint8_t*)0x7fff001fee1c = t514;
    *(uint8_t*)0x7fff001fee1b = t515;
    *(uint8_t*)0x7fff001fee1a = t516;
    *(uint8_t*)0x7fff001fee19 = t517;
    *(uint64_t*)0x7fff001fee18 = v3235;

    // 0x1808b0b86: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38f691271434d4dd;

    // 0x1808b0b8c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808b0b9b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38f691271434d4de;

    // 0x1808b0ba2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3290;

    // 0x1808b0bc4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x6a;
    *(uint8_t*)0x7fff001fed16 = 0x7c;
    *(uint8_t*)0x7fff001fed15 = 0x3d;
    *(uint8_t*)0x7fff001fed14 = 0xd0;
    *(uint8_t*)0x7fff001fed13 = 0xe5;
    *(uint8_t*)0x7fff001fed12 = 0x47;
    *(uint8_t*)0x7fff001fed11 = 0x17;
    *(uint64_t*)0x7fff001fed10 = v3337;

    // 0x1808b0bd0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t518;
    *(uint8_t*)0x7fff001fed5e = t519;
    *(uint8_t*)0x7fff001fed5d = t520;
    *(uint8_t*)0x7fff001fed5c = t521;
    *(uint8_t*)0x7fff001fed5b = t522;
    *(uint8_t*)0x7fff001fed5a = t523;
    *(uint8_t*)0x7fff001fed59 = t524;
    *(uint64_t*)0x7fff001fed58 = v3350;

    // 0x1808b0bdc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t525;
    *(uint8_t*)0x7fff001fedee = t526;
    *(uint8_t*)0x7fff001feded = t527;
    *(uint8_t*)0x7fff001fedec = t528;
    *(uint8_t*)0x7fff001fedeb = t529;
    *(uint8_t*)0x7fff001fedea = t530;
    *(uint8_t*)0x7fff001fede9 = t531;
    *(uint64_t*)0x7fff001fede8 = v3363;

    // 0x1808b0be5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3376;

    // 0x1808b0bf1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t532;
    *(uint8_t*)0x7fff001fede6 = t533;
    *(uint8_t*)0x7fff001fede5 = t534;
    *(uint8_t*)0x7fff001fede4 = t535;
    *(uint8_t*)0x7fff001fede3 = t536;
    *(uint8_t*)0x7fff001fede2 = t537;
    *(uint8_t*)0x7fff001fede1 = t538;
    *(uint64_t*)0x7fff001fede0 = v3389;

    // 0x1808b0bfd: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t539;
    *(uint8_t*)0x7fff001fecce = t540;
    *(uint8_t*)0x7fff001feccd = t541;
    *(uint8_t*)0x7fff001feccc = t542;
    *(uint8_t*)0x7fff001feccb = t543;
    *(uint8_t*)0x7fff001fecca = t544;
    *(uint8_t*)0x7fff001fecc9 = t545;
    *(uint64_t*)0x7fff001fecc8 = v3402;

    // 0x1808b0c0c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3415;

    // 0x1808b0c1b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t546;
    *(uint8_t*)0x7fff001fed56 = t547;
    *(uint8_t*)0x7fff001fed55 = t548;
    *(uint8_t*)0x7fff001fed54 = t549;
    *(uint8_t*)0x7fff001fed53 = t550;
    *(uint8_t*)0x7fff001fed52 = t551;
    *(uint8_t*)0x7fff001fed51 = t552;
    *(uint64_t*)0x7fff001fed50 = v3428;

    // 0x1808b0c2a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t553;
    *(uint8_t*)0x7fff001fed2e = t554;
    *(uint8_t*)0x7fff001fed2d = t555;
    *(uint8_t*)0x7fff001fed2c = t556;
    *(uint8_t*)0x7fff001fed2b = t557;
    *(uint8_t*)0x7fff001fed2a = t558;
    *(uint8_t*)0x7fff001fed29 = t559;
    *(uint64_t*)0x7fff001fed28 = v3441;

    // 0x1808b0c39: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t560;
    *(uint8_t*)0x7fff001fed26 = t561;
    *(uint8_t*)0x7fff001fed25 = t562;
    *(uint8_t*)0x7fff001fed24 = t563;
    *(uint8_t*)0x7fff001fed23 = t564;
    *(uint8_t*)0x7fff001fed22 = t565;
    *(uint8_t*)0x7fff001fed21 = t566;
    *(uint64_t*)0x7fff001fed20 = v3454;

    // 0x1808b0c50: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t567;
    *(uint8_t*)0x7fff001fed4e = t568;
    *(uint8_t*)0x7fff001fed4d = t569;
    *(uint8_t*)0x7fff001fed4c = t570;
    *(uint8_t*)0x7fff001fed4b = t571;
    *(uint8_t*)0x7fff001fed4a = t572;
    *(uint8_t*)0x7fff001fed49 = t573;
    *(uint64_t*)0x7fff001fed48 = v3469;

    // 0x1808b0c5f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3482;

    // 0x1808b0c6e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t574;
    *(uint8_t*)0x7fff001fed1e = t575;
    *(uint8_t*)0x7fff001fed1d = t576;
    *(uint8_t*)0x7fff001fed1c = t577;
    *(uint8_t*)0x7fff001fed1b = t578;
    *(uint8_t*)0x7fff001fed1a = t579;
    *(uint8_t*)0x7fff001fed19 = t580;
    *(uint64_t*)0x7fff001fed18 = v3495;

    // 0x1808b0c7d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3508;

    // 0x1808b0c88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3521;

    // 0x1808b0c9b: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x400;

    // 0x1808b0ca8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3467;

    // 0x1808b0cb3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3576;

    // 0x1808b0cbe: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x18000;

    // 0x1808b0cc6: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1808b0cdd: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3655;

    // 0x1808b0ce1: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0d0b: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x56;
    *(uint8_t*)0x7fff001fedde = 0xb3;
    *(uint8_t*)0x7fff001feddd = 0x4a;
    *(uint8_t*)0x7fff001feddc = 0xb6;
    *(uint8_t*)0x7fff001feddb = 0x26;
    *(uint8_t*)0x7fff001fedda = 0xf3;
    *(uint8_t*)0x7fff001fedd9 = 0x6;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1808b0d0f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x111e48d493178e77;

    // 0x1808b0d15: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3744;

    // 0x1808b0d28: cmp r10, rax
    *(bytes<0>*)<sym> = 0x111e48d493178e78;

    // 0x1808b0d2e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3774;

    // 0x1808b0d32: mov eax, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1808b0d3c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3805;

    // 0x1808b0d47: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3818;

    // 0x1808b0d4e: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1808b0d8f: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1808b0da5: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0db0: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0dde: cmp word ptr [rbp - 0x98], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0def: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0dff: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0e0e: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0e43: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x20;

    // 0x1808b0e63: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0ea4: lea r11d, [rsi + r8]
    *(bytes<0>*)<sym> = t582;

    // 0x1808b0eb1: mov r9d, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1808b0eb4: and r9d, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x1808b0eb7: and r12d, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x1808b0eba: and r11d, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x1808b0ec4: mov r15d, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1808b0eca: shr r15d, 0xb
    *(bytes<0>*)<sym> = t585;

    // 0x1808b0ed2: and r15d, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x1808b0ede: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0ee8: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0ef5: and r12d, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x1808b0efe: and r13d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1808b0f01: shl edx, 0xb
    *(bytes<0>*)<sym> = t588;

    // 0x1808b0f04: or edx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1808b0f07: mov r11d, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x1808b0f0a: shr r11d, 0x16
    *(bytes<0>*)<sym> = t591;

    // 0x1808b0f17: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0f25: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0f38: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0f48: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b0f6a: and edx, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1808b0f6c: shl esi, 0x16
    *(bytes<0>*)<sym> = t593;

    // 0x1808b0f6f: or edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x1808b1013: cmp r12, r11
    *(bytes<0>*)<sym> = 0xf70363ad7f56f938;

    // 0x1808b101a: mov dword ptr [rax + rdi], edx
    *(uint8_t*)0x7fff001fed43 = t595;
    *(uint8_t*)0x7fff001fed42 = t596;
    *(uint8_t*)0x7fff001fed41 = t597;
    *(uint8_t*)0x7fff001fed40 = t598;
    *(uint32_t*)0x7fff001fed40 = v4746;

    // 0x1808b1092: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5042;

    // 0x1808b10e1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xc8;
    *(uint8_t*)0x7fff001fecd6 = 0x2e;
    *(uint8_t*)0x7fff001fecd5 = 0x68;
    *(uint8_t*)0x7fff001fecd4 = 0xbe;
    *(uint8_t*)0x7fff001fecd3 = 0x97;
    *(uint8_t*)0x7fff001fecd2 = 0x54;
    *(uint8_t*)0x7fff001fecd1 = 0xe5;
    *(uint64_t*)0x7fff001fecd0 = v5142;

    // 0x1808b10f5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5162;

    // 0x1808b10fc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4990;

    // 0x1808b1116: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5222;

    // 0x1808b11a7: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t599;
    *(uint8_t*)0x7fff001fed7e = t600;
    *(uint8_t*)0x7fff001fed7d = t601;
    *(uint8_t*)0x7fff001fed7c = t602;
    *(uint8_t*)0x7fff001fed7b = t603;
    *(uint8_t*)0x7fff001fed7a = t604;
    *(uint8_t*)0x7fff001fed79 = t605;
    *(uint64_t*)0x7fff001fed78 = v5391;

    // 0x1808b1230: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4918;

    // 0x1808b1257: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5609;

    // 0x1808b1286: mov qword ptr [r8 + rax], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5261;

    // 0x1808b12a4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5707;

    // 0x1808b12e2: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t606;
    *(uint8_t*)0x7fff001fedf6 = t607;
    *(uint8_t*)0x7fff001fedf5 = t608;
    *(uint8_t*)0x7fff001fedf4 = t609;
    *(uint8_t*)0x7fff001fedf3 = t515;
    *(uint8_t*)0x7fff001fedf2 = t516;
    *(uint8_t*)0x7fff001fedf1 = t517;
    *(uint64_t*)0x7fff001fedf0 = v5776;

    // 0x1808b1379: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5960;

    // 0x1808b1391: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x3b;
    *(uint8_t*)0x7fff001fece6 = 0x2f;
    *(uint8_t*)0x7fff001fece5 = 0xfb;
    *(uint8_t*)0x7fff001fece4 = 0xbe;
    *(uint8_t*)0x7fff001fece3 = 0xbb;
    *(uint8_t*)0x7fff001fece2 = 0x7f;
    *(uint8_t*)0x7fff001fece1 = 0xf7;
    *(uint64_t*)0x7fff001fece0 = v5992;

    // 0x1808b13c7: mov byte ptr [rdi + rax], dl
    *(uint8_t*)0x7fff001fed40 = 0x15;

    // 0x1808b13e6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xfe;
    *(uint8_t*)0x7fff001fecee = 0x2b;
    *(uint8_t*)0x7fff001feced = 0x79;
    *(uint8_t*)0x7fff001fecec = 0x16;
    *(uint8_t*)0x7fff001feceb = 0x6a;
    *(uint8_t*)0x7fff001fecea = 0xa2;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v6087;

    // 0x1808b13fd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6111;

    // 0x1808b1513: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6437;

    // 0x1808b155f: cmp r11, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1808b158e: movzx ecx, bl
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1808b1591: and r14d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1808b1597: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t614;
    *(uint8_t*)0x7fff001fee26 = t615;
    *(uint8_t*)0x7fff001fee25 = t616;
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint8_t*)0x7fff001fee23 = t618;
    *(uint8_t*)0x7fff001fee22 = t619;
    *(uint8_t*)0x7fff001fee21 = t620;
    *(uint64_t*)0x7fff001fee20 = v6594;

    // 0x1808b16d8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe7476b24251a63e4;

    // 0x1808b174b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t621;
    *(uint8_t*)0x7fff001fedbe = t622;
    *(uint8_t*)0x7fff001fedbd = t623;
    *(uint8_t*)0x7fff001fedbc = t624;
    *(uint8_t*)0x7fff001fedbb = t625;
    *(uint8_t*)0x7fff001fedba = t626;
    *(uint8_t*)0x7fff001fedb9 = t627;
    *(uint64_t*)0x7fff001fedb8 = v7122;

    // 0x1808b176e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t628;
    *(uint8_t*)0x7fff001fee16 = t629;
    *(uint8_t*)0x7fff001fee15 = t630;
    *(uint8_t*)0x7fff001fee14 = t631;
    *(uint8_t*)0x7fff001fee13 = t632;
    *(uint8_t*)0x7fff001fee12 = t633;
    *(uint8_t*)0x7fff001fee11 = t634;
    *(uint64_t*)0x7fff001fee10 = v7159;

    // 0x1808b177c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t635;
    *(uint8_t*)0x7fff001fecfe = t636;
    *(uint8_t*)0x7fff001fecfd = t637;
    *(uint8_t*)0x7fff001fecfc = t638;
    *(uint8_t*)0x7fff001fecfb = t639;
    *(uint8_t*)0x7fff001fecfa = t640;
    *(uint8_t*)0x7fff001fecf9 = t641;
    *(uint64_t*)0x7fff001fecf8 = v7181;

    // 0x1808b1786: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6882;

    // 0x1808b1790: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7214;

    // 0x1808b1797: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7116;

    // 0x1808b17ab: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t642;
    *(uint8_t*)0x7fff001fecf6 = t643;
    *(uint8_t*)0x7fff001fecf5 = t644;
    *(uint8_t*)0x7fff001fecf4 = t645;
    *(uint8_t*)0x7fff001fecf3 = t646;
    *(uint8_t*)0x7fff001fecf2 = t647;
    *(uint8_t*)0x7fff001fecf1 = t648;
    *(uint64_t*)0x7fff001fecf0 = v7254;

    // 0x1808b17db: and eax, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1808b17e0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t650;
    *(uint8_t*)0x7fff001fed8e = t651;
    *(uint8_t*)0x7fff001fed8d = t652;
    *(uint8_t*)0x7fff001fed8c = t653;
    *(uint8_t*)0x7fff001fed8b = t654;
    *(uint8_t*)0x7fff001fed8a = t655;
    *(uint8_t*)0x7fff001fed89 = t656;
    *(uint64_t*)0x7fff001fed88 = v7306;

    // 0x1808b17eb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7326;

    // 0x1808b180d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t657;
    *(uint8_t*)0x7fff001fee0e = t658;
    *(uint8_t*)0x7fff001fee0d = t659;
    *(uint8_t*)0x7fff001fee0c = t660;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v7365;

    // 0x1808b1839: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v7445;

    // 0x1808b1843: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t668;
    *(uint8_t*)0x7fff001fed86 = t669;
    *(uint8_t*)0x7fff001fed85 = t670;
    *(uint8_t*)0x7fff001fed84 = t671;
    *(uint8_t*)0x7fff001fed83 = t672;
    *(uint8_t*)0x7fff001fed82 = t673;
    *(uint8_t*)0x7fff001fed81 = t674;
    *(uint64_t*)0x7fff001fed80 = v7466;

    // 0x1808b1851: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t675;
    *(uint8_t*)0x7fff001fed96 = t676;
    *(uint8_t*)0x7fff001fed95 = t677;
    *(uint8_t*)0x7fff001fed94 = t678;
    *(uint8_t*)0x7fff001fed93 = t679;
    *(uint8_t*)0x7fff001fed92 = t680;
    *(uint8_t*)0x7fff001fed91 = t681;
    *(uint64_t*)0x7fff001fed90 = v7488;

    // 0x1808b1870: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t682;
    *(uint8_t*)0x7fff001fede6 = t683;
    *(uint8_t*)0x7fff001fede5 = t684;
    *(uint8_t*)0x7fff001fede4 = t685;
    *(uint8_t*)0x7fff001fede3 = t686;
    *(uint8_t*)0x7fff001fede2 = t687;
    *(uint8_t*)0x7fff001fede1 = t688;
    *(uint64_t*)0x7fff001fede0 = v7526;

    // 0x1808b1890: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7555;

    // 0x1808b189a: mov eax, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1808b189c: and eax, 0xbbd77ae
    *(bytes<0>*)<sym> = t690;

    // 0x1808b18a1: add eax, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1808b18a8: lea edx, [r9 + rsi]
    *(bytes<0>*)<sym> = t692;

    // 0x1808b18b2: and edx, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x1808b18b5: neg eax
    *(bytes<0>*)<sym> = t694;

    // 0x1808b18b7: lea r15d, [rcx + rax]
    *(bytes<0>*)<sym> = t695;

    // 0x1808b18bb: add r15d, 0x2bbd77ae
    *(bytes<0>*)<sym> = t696;

    // 0x1808b18c5: and r15d, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x1808b18d3: and r14d, 0x265746d9
    *(bytes<0>*)<sym> = t698;

    // 0x1808b18dd: cmp edx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x1808b18e6: cmp r15d, edx
    *(bytes<0>*)<sym> = t700;

    // 0x1808b18ed: add ecx, r12d
    *(bytes<0>*)<sym> = t701;

    // 0x1808b18f6: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t702;

    // 0x1808b1902: and esi, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x1808b1905: sub edx, r14d
    *(bytes<0>*)<sym> = t704;

    // 0x1808b1908: sub edx, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x1808b190b: and r10d, edx
    *(bytes<0>*)<sym> = t706;

    // 0x1808b1922: cmp esi, r9d
    *(bytes<0>*)<sym> = t707;

    // 0x1808b1929: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t708;

    // 0x1808b1938: add r14d, r13d
    *(bytes<0>*)<sym> = t709;

    // 0x1808b193b: neg r14d
    *(bytes<0>*)<sym> = t710;

    // 0x1808b193e: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t711;

    // 0x1808b194b: cmp r10d, esi
    *(bytes<0>*)<sym> = t712;

    // 0x1808b196d: movzx eax, r12b
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1808b198b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t715;
    *(uint8_t*)0x7fff001fedb6 = t716;
    *(uint8_t*)0x7fff001fedb5 = t717;
    *(uint8_t*)0x7fff001fedb4 = t718;
    *(uint8_t*)0x7fff001fedb3 = t719;
    *(uint8_t*)0x7fff001fedb2 = t720;
    *(uint8_t*)0x7fff001fedb1 = t721;
    *(uint64_t*)0x7fff001fedb0 = v7545;

    // 0x1808b19f8: or ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1808b19fa: cmp rsi, r9
    *(bytes<0>*)<sym> = v8083;

    // 0x1808b19fd: adc r10d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x1808b1a03: cmp rsi, rdx
    *(bytes<0>*)<sym> = v8083;

    // 0x1808b1a06: sbb r10d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x1808b1b3f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v8555;

    // 0x1808b1b4a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t732;
    *(uint8_t*)0x7fff001fee4e = t733;
    *(uint8_t*)0x7fff001fee4d = t734;
    *(uint8_t*)0x7fff001fee4c = t735;
    *(uint8_t*)0x7fff001fee4b = t736;
    *(uint8_t*)0x7fff001fee4a = t737;
    *(uint8_t*)0x7fff001fee49 = t738;
    *(uint64_t*)0x7fff001fee48 = v8568;

    // 0x1808b1b53: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t739;
    *(uint8_t*)0x7fff001fee7e = t740;
    *(uint8_t*)0x7fff001fee7d = t741;
    *(uint8_t*)0x7fff001fee7c = t742;
    *(uint8_t*)0x7fff001fee7b = t743;
    *(uint8_t*)0x7fff001fee7a = t744;
    *(uint8_t*)0x7fff001fee79 = t745;
    *(uint64_t*)0x7fff001fee78 = v8581;

    // 0x1808b1b58: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t746;
    *(uint8_t*)0x7fff001feebe = t747;
    *(uint8_t*)0x7fff001feebd = t748;
    *(uint8_t*)0x7fff001feebc = t749;
    *(uint8_t*)0x7fff001feebb = t750;
    *(uint8_t*)0x7fff001feeba = t751;
    *(uint8_t*)0x7fff001feeb9 = t752;
    *(uint64_t*)0x7fff001feeb8 = v8281;

    // 0x1808b1b5d: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t753;
    *(uint8_t*)0x7fff001feec6 = t754;
    *(uint8_t*)0x7fff001feec5 = t755;
    *(uint8_t*)0x7fff001feec4 = t756;
    *(uint8_t*)0x7fff001feec3 = t757;
    *(uint8_t*)0x7fff001feec2 = t758;
    *(uint8_t*)0x7fff001feec1 = t759;
    *(uint64_t*)0x7fff001feec0 = v8525;

    // 0x1808b1b7b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8643;

    // 0x1808b1b82: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t760;
    *(uint8_t*)0x7fff001fede6 = t761;
    *(uint8_t*)0x7fff001fede5 = t762;
    *(uint8_t*)0x7fff001fede4 = t763;
    *(uint8_t*)0x7fff001fede3 = t764;
    *(uint8_t*)0x7fff001fede2 = t765;
    *(uint8_t*)0x7fff001fede1 = t766;
    *(uint64_t*)0x7fff001fede0 = v8656;

    // 0x1808b1ba9: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8690;

    // 0x1808b1c25: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t767;
    *(uint8_t*)0x7fff001fee0e = t768;
    *(uint8_t*)0x7fff001fee0d = t769;
    *(uint8_t*)0x7fff001fee0c = t770;
    *(uint8_t*)0x7fff001fee0b = t771;
    *(uint8_t*)0x7fff001fee0a = t772;
    *(uint8_t*)0x7fff001fee09 = t773;
    *(uint64_t*)0x7fff001fee08 = v8836;

    // 0x1808b1c52: mov edx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t774;

    // 0x1808b1ca8: mov ebx, edi
    *(bytes<0>*)<sym> = t775;

    // 0x1808b1caf: lea edx, [rdi + 1]
    *(bytes<0>*)<sym> = t776;

    // 0x1808b1cc2: mov r10d, edi
    *(bytes<0>*)<sym> = t775;

    // 0x1808b1ccd: mov r14d, edi
    *(bytes<0>*)<sym> = t775;

    // 0x1808b1cd0: shr r14d, 3
    *(bytes<0>*)<sym> = t777;

    // 0x1808b1cdb: cmp r9b, r10b
    *(bytes<0>*)<sym> = t778;

    // 0x1808b1ce2: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t779;
    *(uint8_t*)0x7fff001feee6 = t780;
    *(uint8_t*)0x7fff001feee5 = t781;
    *(uint8_t*)0x7fff001feee4 = t782;
    *(uint8_t*)0x7fff001feee3 = t783;
    *(uint8_t*)0x7fff001feee2 = t784;
    *(uint8_t*)0x7fff001feee1 = t785;
    *(uint64_t*)0x7fff001feee0 = v8795;

    // 0x1808b1cea: mov ecx, r14d
    *(bytes<0>*)<sym> = t786;

    // 0x1808b1cf3: cmp r9b, dl
    *(bytes<0>*)<sym> = t787;

    // 0x1808b1cfa: mov r9d, r14d
    *(bytes<0>*)<sym> = t788;

    // 0x1808b1d08: mov edx, edi
    *(bytes<0>*)<sym> = t775;

    // 0x1808b1d0d: cmp cl, r11b
    *(bytes<0>*)<sym> = t789;

    // 0x1808b1d17: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t790;
    *(uint8_t*)0x7fff001feefe = t791;
    *(uint8_t*)0x7fff001feefd = t792;
    *(uint8_t*)0x7fff001feefc = t793;
    *(uint8_t*)0x7fff001feefb = t794;
    *(uint8_t*)0x7fff001feefa = t795;
    *(uint8_t*)0x7fff001feef9 = t796;
    *(uint64_t*)0x7fff001feef8 = v9204;

    // 0x1808b1d1f: cmp cl, r9b
    *(bytes<0>*)<sym> = t797;

    // 0x1808b1d25: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t798;
    *(uint8_t*)0x7fff001fef0e = t799;
    *(uint8_t*)0x7fff001fef0d = t800;
    *(uint8_t*)0x7fff001fef0c = t801;
    *(uint8_t*)0x7fff001fef0b = t802;
    *(uint8_t*)0x7fff001fef0a = t803;
    *(uint8_t*)0x7fff001fef09 = t804;
    *(uint64_t*)0x7fff001fef08 = v9002;

    // 0x1808b1d41: movzx ecx, r14b
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x1808b1d63: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t807;
    *(uint8_t*)0x7fff001fef36 = t808;
    *(uint8_t*)0x7fff001fef35 = t809;
    *(uint8_t*)0x7fff001fef34 = t810;
    *(uint8_t*)0x7fff001fef33 = t811;
    *(uint8_t*)0x7fff001fef32 = t812;
    *(uint8_t*)0x7fff001fef31 = t813;
    *(uint64_t*)0x7fff001fef30 = v9334;

    // 0x1808b1dc3: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t814;
    *(uint8_t*)0x7fff001fef66 = t815;
    *(uint8_t*)0x7fff001fef65 = t816;
    *(uint8_t*)0x7fff001fef64 = t817;
    *(uint8_t*)0x7fff001fef63 = t818;
    *(uint8_t*)0x7fff001fef62 = t819;
    *(uint8_t*)0x7fff001fef61 = t820;
    *(uint64_t*)0x7fff001fef60 = v9436;

    // 0x1808b1de7: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t821;
    *(uint8_t*)0x7fff001fef7e = t822;
    *(uint8_t*)0x7fff001fef7d = t823;
    *(uint8_t*)0x7fff001fef7c = t824;
    *(uint8_t*)0x7fff001fef7b = t825;
    *(uint8_t*)0x7fff001fef7a = t826;
    *(uint8_t*)0x7fff001fef79 = t827;
    *(uint64_t*)0x7fff001fef78 = v9473;

    // 0x1808b1e26: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v9565;

    // 0x1808b1e2e: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t828;

    // 0x1808b1e5e: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t829;
    *(uint8_t*)0x7fff001fefbe = t830;
    *(uint8_t*)0x7fff001fefbd = t831;
    *(uint8_t*)0x7fff001fefbc = t832;
    *(uint8_t*)0x7fff001fefbb = t833;
    *(uint8_t*)0x7fff001fefba = t834;
    *(uint8_t*)0x7fff001fefb9 = t835;
    *(uint64_t*)0x7fff001fefb8 = v9611;

    // 0x1808b1e8a: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9646;

    // 0x1808b1eaa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t836;
    *(uint8_t*)0x7fff001fefde = t837;
    *(uint8_t*)0x7fff001fefdd = t838;
    *(uint8_t*)0x7fff001fefdc = t839;
    *(uint8_t*)0x7fff001fefdb = t840;
    *(uint8_t*)0x7fff001fefda = t841;
    *(uint8_t*)0x7fff001fefd9 = t842;
    *(uint64_t*)0x7fff001fefd8 = v9671;

    // 0x1803b1072: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1077;

    // 0x1803b107f: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1803b1084;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t843;
    *(uint8_t*)0x7fff001feff6 = t844;
    *(uint8_t*)0x7fff001feff5 = t845;
    *(uint8_t*)0x7fff001feff4 = t846;
    *(uint8_t*)0x7fff001feff3 = t847;
    *(uint8_t*)0x7fff001feff2 = t848;
    *(uint8_t*)0x7fff001feff1 = t849;
    *(uint64_t*)0x7fff001feff0 = v9918;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t850;
    *(uint8_t*)0x7fff001fefee = t851;
    *(uint8_t*)0x7fff001fefed = t852;
    *(uint8_t*)0x7fff001fefec = t853;
    *(uint8_t*)0x7fff001fefeb = t854;
    *(uint8_t*)0x7fff001fefea = t855;
    *(uint8_t*)0x7fff001fefe9 = t856;
    *(uint64_t*)0x7fff001fefe8 = v9922;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t857;
    *(uint8_t*)0x7fff001fefe6 = t858;
    *(uint8_t*)0x7fff001fefe5 = t859;
    *(uint8_t*)0x7fff001fefe4 = t860;
    *(uint8_t*)0x7fff001fefe3 = t861;
    *(uint8_t*)0x7fff001fefe2 = t862;
    *(uint8_t*)0x7fff001fefe1 = t863;
    *(uint64_t*)0x7fff001fefe0 = v9942;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9932;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t864;
    *(uint8_t*)0x7fff001fefd6 = t865;
    *(uint8_t*)0x7fff001fefd5 = t866;
    *(uint8_t*)0x7fff001fefd4 = t867;
    *(uint8_t*)0x7fff001fefd3 = t868;
    *(uint8_t*)0x7fff001fefd2 = t869;
    *(uint8_t*)0x7fff001fefd1 = t870;
    *(uint64_t*)0x7fff001fefd0 = v9938;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t871;
    *(uint8_t*)0x7fff001fefce = t872;
    *(uint8_t*)0x7fff001fefcd = t873;
    *(uint8_t*)0x7fff001fefcc = t874;
    *(uint8_t*)0x7fff001fefcb = t875;
    *(uint8_t*)0x7fff001fefca = t876;
    *(uint8_t*)0x7fff001fefc9 = t877;
    *(uint64_t*)0x7fff001fefc8 = v9896;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t878;
    *(uint8_t*)0x7fff001fefc6 = t879;
    *(uint8_t*)0x7fff001fefc5 = t880;
    *(uint8_t*)0x7fff001fefc4 = t881;
    *(uint8_t*)0x7fff001fefc3 = t882;
    *(uint8_t*)0x7fff001fefc2 = t883;
    *(uint8_t*)0x7fff001fefc1 = t884;
    *(uint64_t*)0x7fff001fefc0 = v9952;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t885;
    *(uint8_t*)0x7fff001fefbe = t886;
    *(uint8_t*)0x7fff001fefbd = t887;
    *(uint8_t*)0x7fff001fefbc = t888;
    *(uint8_t*)0x7fff001fefbb = t889;
    *(uint8_t*)0x7fff001fefba = t890;
    *(uint8_t*)0x7fff001fefb9 = t891;
    *(uint64_t*)0x7fff001fefb8 = v9930;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10084;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10084;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t892;
    *(uint8_t*)0x7fff001fefb6 = t893;
    *(uint8_t*)0x7fff001fefb5 = t894;
    *(uint8_t*)0x7fff001fefb4 = t895;
    *(uint8_t*)0x7fff001fefb3 = t896;
    *(uint8_t*)0x7fff001fefb2 = t897;
    *(uint8_t*)0x7fff001fefb1 = t898;
    *(uint64_t*)0x7fff001fefb0 = v10078;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10183;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t899;
    *(uint8_t*)0x7fff001fef86 = t900;
    *(uint8_t*)0x7fff001fef85 = t901;
    *(uint8_t*)0x7fff001fef84 = t902;
    *(uint8_t*)0x7fff001fef83 = t903;
    *(uint8_t*)0x7fff001fef82 = t904;
    *(uint8_t*)0x7fff001fef81 = t905;
    *(uint64_t*)0x7fff001fef80 = v10080;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t906;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10202;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t907;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t908;
    *(uint8_t*)0x7fff001fefa6 = t909;
    *(uint8_t*)0x7fff001fefa5 = t910;
    *(uint8_t*)0x7fff001fefa4 = t911;
    *(uint8_t*)0x7fff001fefa3 = t912;
    *(uint8_t*)0x7fff001fefa2 = t913;
    *(uint8_t*)0x7fff001fefa1 = t914;
    *(uint64_t*)0x7fff001fefa0 = v9924;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;
```

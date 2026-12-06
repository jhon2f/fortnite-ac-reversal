# Devirtualized pseudocode — chain bdll_1803beb61

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803beb61` |
| seed | `0x257452a1979c84f7` |
| insns_emulated | `1343` |
| expected_insns | `1282` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18039c24c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1163 |
| raw mem_writes | 1662 |
| stmts after lifting | 2825 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 790 |
| CSE duplicate RHS avoided | 10 |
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
    t1 = (v2995 ^ v2993)
    t2 = (v2997 * v2993)
    t3 = (v3008 >> 0x3c)
    t4 = (v3017 >> 0x20)
    t5 = (v3019 >> (zext<64>(extract<7:0>(v3010)) & 0x3f))
    t6 = (v3026 ^ v3004)
    t7 = (v3052 * v2993)
    t8 = (v3065 ^ v3063)
    t9 = (v3067 * v3063)
   t10 = (v3078 >> 0x3c)
   t11 = (v3087 >> 0x20)
   t12 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t13 = (v3096 ^ v3074)
   t14 = (v3103 * v3063)
   t15 = (v3110 ^ v3059)
   t16 = (v3121 + v3114)
   t17 = (v3133 ^ v3131)
   t18 = (v3135 * v3131)
   t19 = (v3146 >> 0x3c)
   t20 = (v3155 >> 0x20)
   t21 = (v3157 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t22 = (v3164 ^ v3142)
   t23 = (v3171 * v3131)
   t24 = (v3178 ^ v3059)
   t25 = (v3191 ^ v3189)
   t26 = (v3193 * v3189)
   t27 = (v3204 >> 0x3c)
   t28 = (v3213 >> 0x20)
   t29 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t30 = (v3229 ^ v3182)
   t31 = (v3222 ^ v3200)
   t32 = (v3238 * v3189)
   t33 = (v3245 ^ v3059)
   t34 = (v3256 ^ v3249)
   t35 = (v3258 | v3231)
   t36 = concat(0x0, ((v3277 == 1) ? 0x1 : 0x0))
   t37 = (v2821 ^ v3281)
   t38 = (v3283 * v3281)
   t39 = (v3294 >> 0x3c)
   t40 = (v3303 >> 0x20)
   t41 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t42 = (v3312 ^ v3290)
   t43 = (v3319 * v3281)
   t44 = (v3328 ^ v3059)
   t45 = concat(0x0, ((v3354 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3358)
   t47 = (v3359 * v3123)
   t48 = (v3372 ^ v3370)
   t49 = (v3374 * v3370)
   t50 = (v3385 >> 0x3c)
   t51 = (v3394 >> 0x20)
   t52 = (v3396 >> (zext<64>(extract<7:0>(v3387)) & 0x3f))
   t53 = (v3403 ^ v3381)
   t54 = (v3419 ^ v3417)
   t55 = (v3421 * v3417)
   t56 = (v3432 >> 0x3c)
   t57 = (v3441 >> 0x20)
   t58 = (v3443 >> (zext<64>(extract<7:0>(v3434)) & 0x3f))
   t59 = (v3410 * v3370)
   t60 = (v3450 ^ v3428)
   t61 = (v3461 * v3417)
   t62 = (v3457 ^ v3468)
   t63 = (v3481 ^ v3479)
   t64 = (v3483 * v3479)
   t65 = (v3494 >> 0x3c)
   t66 = (v3503 >> 0x20)
   t67 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t68 = (v3519 ^ v3472)
   t69 = (v3512 ^ v3490)
   t70 = (v3539 * v3479)
   t71 = (v3546 ^ v3468)
   t72 = (v3557 ^ v3550)
   t73 = (v3592 ^ v3579)
   t74 = (v3594 * v3579)
   t75 = (v3605 >> 0x3c)
   t76 = (v3614 >> 0x20)
   t77 = (v3616 >> (zext<64>(extract<7:0>(v3607)) & 0x3f))
   t78 = (v3623 ^ v3601)
   t79 = (v3630 * v3579)
   t80 = (v3637 ^ v3468)
   t81 = (v3648 ^ v3641)
   t82 = (v3692 - v3366)
   t83 = (v3694 + 0x22910)
   t84 = (v3714 | v3521)
   t85 = (v3716 | v3657)
   t86 = concat(0x0, ((v3735 == 1) ? 0x1 : 0x0))
   t87 = (v3326 ^ v3741)
   t88 = (v3743 * v3741)
   t89 = (v3754 >> 0x3c)
   t90 = (v3763 >> 0x20)
   t91 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t92 = zext<?>(v3872)
   t93 = (v3772 ^ v3750)
   t94 = (v3891 * v3741)
   t95 = (v3898 ^ v3468)
   t96 = (v3710 + v3366)
   t97 = (v3902 - v3909)
   t98 = (v3925 + v3917)
   t99 = (v3927 * v3873)
  t100 = (v3935 + v3909)
  t101 = (v3951 ^ v3947)
  t102 = (v3953 * v3947)
  t103 = (v3964 >> 0x3c)
  t104 = (v3973 >> 0x20)
  t105 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
  t106 = (v3982 ^ v3960)
  t107 = (v3998 ^ v3996)
  t108 = (v4000 * v3996)
  t109 = (v4011 >> 0x3c)
  t110 = (v4020 >> 0x20)
  t111 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
  t112 = (v3989 * v3947)
  t113 = (v4029 ^ v4007)
  t114 = (v4040 * v3996)
  t115 = (v4047 ^ v4036)
  t116 = (v4060 ^ v4058)
  t117 = (v4062 * v4058)
  t118 = (v4073 >> 0x3c)
  t119 = (v4082 >> 0x20)
  t120 = (v4084 >> (zext<64>(extract<7:0>(v4075)) & 0x3f))
  t121 = (v4098 ^ v4051)
  t122 = (v4091 ^ v4069)
  t123 = (v4107 * v4058)
  t124 = (v4114 ^ v4036)
  t125 = (v4125 ^ v4118)
  t126 = concat(extract<63:8>(v3831), 0x1)
  t127 = zext<?>(v4136)
  t128 = concat(extract<63:8>(v4137), 0x1)
  t129 = (v4148 - v3939)
  t130 = (v4127 | v4100)
  t131 = concat(extract<63:8>(v4175), ((v4180 == 1) ? 0x1 : 0x0))
  t132 = (v4186 ^ v4184)
  t133 = (v4201 * v4184)
  t134 = (v4212 >> 0x3c)
  t135 = (v4221 >> 0x20)
  t136 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
  t137 = (v4230 ^ v4208)
  t138 = (v4237 * v4184)
  t139 = concat(extract<63:8>(v4175), (((v4180 == 1) ? 0x1 : 0x0) & 0x1))
  t140 = (v4244 ^ v4036)
  t141 = concat(0x0, ((v4277 == 1) ? 0x1 : 0x0))
  t142 = (v4285 ^ v4283)
  t143 = (v4287 * v4283)
  t144 = (v4298 >> 0x3c)
  t145 = (v4307 >> 0x20)
  t146 = (v4309 >> (zext<64>(extract<7:0>(v4300)) & 0x3f))
  t147 = zext<?>(v4324)
  t148 = zext<?>(v4327)
  t149 = (v4316 ^ v4294)
  t150 = (v4346 * v4283)
  t151 = (v4353 ^ v4036)
  t152 = (v4375 - v3939)
  t153 = (v4377 - v4171)
  t154 = (v4393 + v4385)
  t155 = (v4395 * v4328)
  t156 = (v4171 + v4403)
  t157 = (v4656 + v3939)
  t158 = (v4666 - v4658)
  t159 = (v4851 - v3939)
  t160 = (v4853 - v4171)
  t161 = (v4861 - v4403)
  t162 = (v4869 - v4676)
  t163 = (v4885 + v4877)
  t164 = (v4658 + v3779)
  t165 = (v4895 + v4676)
  t166 = (v4911 + v4903)
  t167 = (v4957 - v4950)
  t168 = (v4967 + v4959)
  t169 = (v4977 | v3559)
  t170 = (v4979 | v3521)
  t171 = concat(0x8d15a296ab5463, ((v5004 == 0) ? 0x1 : 0x0))
  t172 = (v5008 | v3674)
  t173 = (v5017 * v5010)
  t174 = (v5010 * v5023)
  t175 = concat(0x8d15a296ab5463, (((v5004 == 0) ? 0x1 : 0x0) & 0x42))
  t176 = (v5043 | v4328)
  t177 = (v5052 + v5025)
  t178 = (v5054 * v5045)
  t179 = (v5045 | v5066)
  t180 = zext<?>(v5076)
  t181 = (v5081 | v5068)
  t182 = (v4969 * v5088)
  t183 = (v5097 + v5105)
  t184 = (v5143 - v5145)
  t185 = (v5147 * v5088)
  t186 = (v5155 + v5145)
  t187 = -(v5145)
  t188 = (v5171 * v5088)
  t189 = (v5179 + v5145)
  t190 = (v5191 - v5193)
  t191 = (v5195 * v5088)
  t192 = (v5203 + v5193)
  t193 = (v5248 - v5241)
  t194 = (v5258 + v5250)
  t195 = (v5260 * v5088)
  t196 = (v5270 + v5278)
  t197 = -(v5193)
  t198 = (v5303 * v5088)
  t199 = (v5311 + v5193)
  t200 = (v5381 + v4357)
  t201 = (v5383 * v4328)
  t202 = (v5395 - v5391)
  t203 = (v4844 - v5391)
  t204 = (v5409 - v5405)
  t205 = (v5425 + v5417)
  t206 = (v5483 + v5391)
  t207 = (v5491 + v5405)
  t208 = (v5509 + v5507)
  t209 = (v5025 - v5062)
  t210 = (v5546 + v5538)
  t211 = (v5019 + v5479)
  t212 = (v5560 + v5062)
  t213 = (v5568 + v5556)
  t214 = (v5584 + v5576)
  t215 = (v5586 + v4927)
  t216 = zext<?>(v5642)
  t217 = zext<?>(v5703)
  t218 = zext<?>(v5824)
  t219 = zext<?>(v5855)
  t220 = zext<?>(v5946)
  t221 = zext<?>(v6037)
  t222 = zext<?>(v6068)
  t223 = zext<?>(v6099)
  t224 = zext<?>(v6160)
  t225 = zext<?>(v6191)
  t226 = zext<?>(v6312)
  t227 = zext<?>(v6403)
  t228 = (v6456 + v6454)
  t229 = (v6477 + v6454)
  t230 = (v6458 + 0x17fffb669)
  t231 = (v6506 + v6498)
  t232 = (v6544 ^ v6542)
  t233 = concat(extract<63:8>(v6508), (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((~(v6582) & ~(v6586)) == 1) ? 0x1 : 0x0))
  t235 = concat(0x848f69a2a5e318, ((v6601 == 1) ? 0x1 : 0x0))
  t236 = concat(0x848f69a2a5e318, (((v6601 == 1) ? 0x1 : 0x0) | (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0)))
  t237 = zext<?>(v6621)
  t238 = (v6634 - v6546)
  t239 = (v6644 + v6636)
  t240 = (v6646 * v6622)
  t241 = (v6546 + v6540)
  t242 = (v6658 + v6654)
  t243 = (v6674 ^ v6542)
  t244 = (v6694 + v6687)
  t245 = (v6704 ^ v6542)
  t246 = (v6626 - v6706)
  t247 = (v6721 + v6713)
  t248 = (v6723 * v6622)
  t249 = (v6706 + v6540)
  t250 = (v6745 ^ v6743)
  t251 = (v6747 * v6743)
  t252 = (v6758 >> 0x3c)
  t253 = (v6767 >> 0x20)
  t254 = (v6769 >> (zext<64>(extract<7:0>(v6760)) & 0x3f))
  t255 = (v6735 + v6731)
  t256 = (v6776 ^ v6754)
  t257 = (v6802 * v6743)
  t258 = (v6815 ^ v6813)
  t259 = (v6817 * v6813)
  t260 = (v6828 >> 0x3c)
  t261 = (v6837 >> 0x20)
  t262 = (v6839 >> (zext<64>(extract<7:0>(v6830)) & 0x3f))
  t263 = (v6846 ^ v6824)
  t264 = (v6853 * v6813)
  t265 = (v6860 ^ v6809)
  t266 = (v6871 + v6864)
  t267 = (v6883 ^ v6881)
  t268 = (v6885 * v6881)
  t269 = (v6896 >> 0x3c)
  t270 = (v6905 >> 0x20)
  t271 = (v6907 >> (zext<64>(extract<7:0>(v6898)) & 0x3f))
  t272 = (v6914 ^ v6892)
  t273 = (v6921 * v6881)
  t274 = (v6928 ^ v6809)
  t275 = (v6941 ^ v6939)
  t276 = (v6943 * v6939)
  t277 = (v6954 >> 0x3c)
  t278 = (v6963 >> 0x20)
  t279 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t280 = (v6979 ^ v6932)
  t281 = (v6972 ^ v6950)
  t282 = (v6988 * v6939)
  t283 = (v6995 ^ v6809)
  t284 = (v7006 ^ v6999)
  t285 = (v7008 | v6981)
  t286 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
  t287 = (v6569 ^ v7031)
  t288 = (v7033 * v7031)
  t289 = (v7044 >> 0x3c)
  t290 = (v7053 >> 0x20)
  t291 = (v7055 >> (zext<64>(extract<7:0>(v7046)) & 0x3f))
  t292 = (v7062 ^ v7040)
  t293 = (v7069 * v7031)
  t294 = (v7078 ^ v6809)
  t295 = concat(0x0, ((v7104 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v7108)
  t297 = (v7109 * v6873)
  t298 = (v7122 ^ v7120)
  t299 = (v7124 * v7120)
  t300 = (v7135 >> 0x3c)
  t301 = (v7144 >> 0x20)
  t302 = (v7146 >> (zext<64>(extract<7:0>(v7137)) & 0x3f))
  t303 = (v7153 ^ v7131)
  t304 = (v7169 ^ v7167)
  t305 = (v7171 * v7167)
  t306 = (v7182 >> 0x3c)
  t307 = (v7191 >> 0x20)
  t308 = (v7193 >> (zext<64>(extract<7:0>(v7184)) & 0x3f))
  t309 = (v7160 * v7120)
  t310 = (v7200 ^ v7178)
  t311 = (v7211 * v7167)
  t312 = (v7207 ^ v7218)
  t313 = (v7231 ^ v7229)
  t314 = (v7233 * v7229)
  t315 = (v7244 >> 0x3c)
  t316 = (v7253 >> 0x20)
  t317 = (v7255 >> (zext<64>(extract<7:0>(v7246)) & 0x3f))
  t318 = (v7269 ^ v7222)
  t319 = (v7262 ^ v7240)
  t320 = (v7289 * v7229)
  t321 = (v7296 ^ v7218)
  t322 = (v7307 ^ v7300)
  t323 = (v7342 ^ v7329)
  t324 = (v7344 * v7329)
  t325 = (v7355 >> 0x3c)
  t326 = (v7364 >> 0x20)
  t327 = (v7366 >> (zext<64>(extract<7:0>(v7357)) & 0x3f))
  t328 = (v7373 ^ v7351)
  t329 = (v7380 * v7329)
  t330 = (v7387 ^ v7218)
  t331 = (v7398 ^ v7391)
  t332 = zext<?>(v7422)
  t333 = zext<?>(v7425)
  t334 = (v7444 - v7116)
  t335 = (v7446 + 0x22910)
  t336 = (v7454 * v7426)
  t337 = (v7466 | v7271)
  t338 = (v7468 | v7407)
  t339 = concat(0x0, ((v7487 == 1) ? 0x1 : 0x0))
  t340 = (v7076 ^ v7493)
  t341 = (v7495 * v7493)
  t342 = (v7506 >> 0x3c)
  t343 = (v7515 >> 0x20)
  t344 = (v7517 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
  t345 = zext<?>(v7624)
  t346 = (v7524 ^ v7502)
  t347 = (v7643 * v7493)
  t348 = (v7650 ^ v7218)
  t349 = (v7462 + v7116)
  t350 = (v7654 - v7661)
  t351 = (v7677 + v7669)
  t352 = (v7679 * v7625)
  t353 = (v7687 + v7661)
  t354 = (v7703 ^ v7699)
  t355 = (v7705 * v7699)
  t356 = (v7716 >> 0x3c)
  t357 = (v7725 >> 0x20)
  t358 = (v7727 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
  t359 = (v7734 ^ v7712)
  t360 = (v7750 ^ v7748)
  t361 = (v7752 * v7748)
  t362 = (v7763 >> 0x3c)
  t363 = (v7772 >> 0x20)
  t364 = (v7774 >> (zext<64>(extract<7:0>(v7765)) & 0x3f))
  t365 = (v7741 * v7699)
  t366 = (v7781 ^ v7759)
  t367 = (v7792 * v7748)
  t368 = (v7799 ^ v7788)
  t369 = (v7812 ^ v7810)
  t370 = (v7814 * v7810)
  t371 = (v7825 >> 0x3c)
  t372 = (v7834 >> 0x20)
  t373 = (v7836 >> (zext<64>(extract<7:0>(v7827)) & 0x3f))
  t374 = (v7850 ^ v7803)
  t375 = (v7843 ^ v7821)
  t376 = (v7859 * v7810)
  t377 = (v7866 ^ v7788)
  t378 = (v7877 ^ v7870)
  t379 = concat(extract<63:8>(v7583), (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v7888)
  t381 = concat(extract<63:8>(v7889), ((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7891)))
  t382 = (v7900 - v7691)
  t383 = zext<?>(v7911)
  t384 = (v7902 * v7912)
  t385 = (v7879 | v7852)
  t386 = concat(extract<63:8>(v7929), ((v7934 == 1) ? 0x1 : 0x0))
  t387 = (v7940 ^ v7938)
  t388 = (v7955 * v7938)
  t389 = (v7966 >> 0x3c)
  t390 = (v7975 >> 0x20)
  t391 = (v7977 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
  t392 = (v7984 ^ v7962)
  t393 = (v7991 * v7938)
  t394 = concat(extract<63:8>(v7929), (((v7934 == 1) ? 0x1 : 0x0) & (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0)))
  t395 = (v7998 ^ v7788)
  t396 = concat(0x0, ((v8031 == 1) ? 0x1 : 0x0))
  t397 = (v8039 ^ v8037)
  t398 = (v8041 * v8037)
  t399 = (v8052 >> 0x3c)
  t400 = (v8061 >> 0x20)
  t401 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t402 = zext<?>(v8078)
  t403 = zext<?>(v8081)
  t404 = (v8070 ^ v8048)
  t405 = (v8100 * v8037)
  t406 = (v8107 ^ v7788)
  t407 = (v8129 - v7691)
  t408 = (v8131 - v7925)
  t409 = (v8147 + v8139)
  t410 = (v8149 * v8082)
  t411 = concat(0x0, (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))
  t412 = (v8186 ^ v8182)
  t413 = (v8188 * v8182)
  t414 = (v8199 >> 0x3c)
  t415 = (v8208 >> 0x20)
  t416 = (v8210 >> (zext<64>(extract<7:0>(v8201)) & 0x3f))
  t417 = (v8217 ^ v8195)
  t418 = (v8241 * v8182)
  t419 = (v8254 ^ v8252)
  t420 = (v8258 * v8252)
  t421 = (v8269 >> 0x3c)
  t422 = (v8278 >> 0x20)
  t423 = (v8280 >> (zext<64>(extract<7:0>(v8271)) & 0x3f))
  t424 = (v8287 ^ v8265)
  t425 = (v8294 * v8252)
  t426 = (v8301 ^ v8248)
  t427 = (v8312 ^ v8305)
  t428 = (v8323 ^ v8321)
  t429 = (v8325 * v8321)
  t430 = (v8336 >> 0x3c)
  t431 = (v8345 >> 0x20)
  t432 = (v8347 >> (zext<64>(extract<7:0>(v8338)) & 0x3f))
  t433 = (v8354 ^ v8332)
  t434 = (v8361 * v8321)
  t435 = (v8368 ^ v8248)
  t436 = (v8379 ^ v8372)
  t437 = zext<?>(v8388)
  t438 = zext<?>(v8391)
  t439 = zext<?>(v8400)
  t440 = (v7925 + v8157)
  t441 = (v8414 + v7691)
  t442 = (v8424 - v8416)
  t443 = (v8426 * v8401)
  t444 = (v8381 | v8314)
  t445 = concat(extract<63:8>(v8314), ((v8443 == 1) ? 0x1 : 0x0))
  t446 = (v8449 ^ v8447)
  t447 = (v8451 * v8447)
  t448 = (v8462 >> 0x3c)
  t449 = (v8482 >> 0x20)
  t450 = (v8484 >> (zext<64>(extract<7:0>(v8464)) & 0x3f))
  t451 = (v8491 ^ v8458)
  t452 = (v8498 * v8447)
  t453 = concat(0x0, ((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8443 == 1) ? 0x1 : 0x0)))
  t454 = (v8505 ^ v8248)
  t455 = concat(0x0, ((v8538 == 1) ? 0x1 : 0x0))
  t456 = zext<?>(v8545)
  t457 = (v8256 ^ v8548)
  t458 = (v8550 * v8548)
  t459 = (v8561 >> 0x3c)
  t460 = (v8570 >> 0x20)
  t461 = (v8572 >> (zext<64>(extract<7:0>(v8563)) & 0x3f))
  t462 = zext<?>(v8586)
  t463 = (v8579 ^ v8557)
  t464 = (v8594 * v8548)
  t465 = (v8601 ^ v8248)
  t466 = (v8612 - v7691)
  t467 = (v8614 - v7925)
  t468 = (v8622 - v8157)
  t469 = (v8630 - v8434)
  t470 = (v8646 + v8638)
  t471 = (v8416 + v7531)
  t472 = (v8656 + v8434)
  t473 = (v8672 + v8664)
  t474 = (v8648 * v8587)
  t475 = (v8674 + v8682)
  t476 = (v8707 ^ v8178)
  t477 = (v8718 - v8711)
  t478 = (v8728 + v8720)
  t479 = (v8738 | v7309)
  t480 = zext<?>(v8747)
  t481 = concat(extract<63:8>(v8748), ~(extract<7:0>(v8709)))
  t482 = concat(extract<63:8>(v8709), ((v6601 == 1) ? 0x1 : 0x0))
  t483 = concat(extract<63:8>(v8748), (~(extract<7:0>(v8709)) | ((v6601 == 1) ? 0x1 : 0x0)))
  t484 = (v8740 | v7271)
  t485 = concat(0x8d15a296ab5463, ((v8766 == 0) ? 0x1 : 0x0))
  t486 = (v8770 | v7426)
  t487 = (v8779 * v8772)
  t488 = (v8772 * v8785)
  t489 = concat(0x8d15a296ab5463, (((v8766 == 0) ? 0x1 : 0x0) | ((v6601 == 1) ? 0x1 : 0x0)))
  t490 = concat(0x8d15a296ab5463, ((((v8766 == 0) ? 0x1 : 0x0) | ((v6601 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8709)) | ((v6601 == 1) ? 0x1 : 0x0))))
  t491 = (v8805 | v8082)
  t492 = (v8814 + v8787)
  t493 = (v8816 * v8807)
  t494 = (v8807 | v8828)
  t495 = zext<?>(v8838)
  t496 = (v8839 | v8686)
  t497 = (v8843 | v8830)
  t498 = (v8857 + v8711)
  t499 = (v8730 * v8850)
  t500 = (v8859 + v8867)
  t501 = (v8905 - v8907)
  t502 = (v8909 * v8850)
  t503 = (v8917 + v8907)
  t504 = (v8931 - v8907)
  t505 = (v8933 * v8850)
  t506 = (v8941 + v8907)
  t507 = (v8953 - v8955)
  t508 = (v8957 * v8850)
  t509 = (v8965 + v8955)
  t510 = (v8999 ^ v9001)
  t511 = (v9010 - v9003)
  t512 = (v9020 + v9012)
  t513 = (v9030 + v9003)
  t514 = (v9022 * v8850)
  t515 = (v9032 + v9040)
  t516 = (v9063 - v8955)
  t517 = (v9065 * v8850)
  t518 = (v9073 + v8955)
  t519 = (v9107 ^ v9001)
  t520 = (v9116 ^ v9001)
  t521 = (v9118 - v9109)
  t522 = (v9133 + v9125)
  t523 = (v9143 + v8111)
  t524 = (v9145 * v8082)
  t525 = (v9157 - v9153)
  t526 = (v9159 * v8828)
  t527 = (v8605 - v9153)
  t528 = (v9171 - v9167)
  t529 = (v9187 + v9179)
  t530 = (v9189 * v8841)
  t531 = (v8841 | v8828)
  t532 = (v9208 + v9109)
  t533 = (v9135 * v9201)
  t534 = (v9210 + v9218)
  t535 = (v9243 + v9241)
  t536 = (v9245 + v9153)
  t537 = (v9253 + v9167)
  t538 = (v9271 + v9269)
  t539 = (v9273 + v9197)
  t540 = (v8787 - v8824)
  t541 = (v9308 + v9300)
  t542 = (v9310 * v9201)
  t543 = (v8781 + v9241)
  t544 = (v9322 + v8824)
  t545 = (v9330 + v9318)
  t546 = (v9346 + v9338)
  t547 = (v9348 + v8688)
  t548 = extract<63:56>(v2059)
  t549 = extract<55:48>(v2059)
  t550 = extract<47:40>(v2059)
  t551 = extract<39:32>(v2059)
  t552 = extract<31:24>(v2059)
  t553 = extract<23:16>(v2059)
  t554 = extract<15:8>(v2059)
  t555 = extract<63:56>(v2050)
  t556 = extract<55:48>(v2050)
  t557 = extract<47:40>(v2050)
  t558 = extract<39:32>(v2050)
  t559 = extract<31:24>(v2050)
  t560 = extract<23:16>(v2050)
  t561 = extract<15:8>(v2050)
  t562 = extract<63:56>(v2056)
  t563 = extract<55:48>(v2056)
  t564 = extract<47:40>(v2056)
  t565 = extract<39:32>(v2056)
  t566 = extract<31:24>(v2056)
  t567 = extract<23:16>(v2056)
  t568 = extract<15:8>(v2056)
  t569 = extract<63:56>(v2048)
  t570 = extract<55:48>(v2048)
  t571 = extract<47:40>(v2048)
  t572 = extract<39:32>(v2048)
  t573 = extract<31:24>(v2048)
  t574 = extract<23:16>(v2048)
  t575 = extract<15:8>(v2048)
  t576 = extract<63:56>(v2049)
  t577 = extract<55:48>(v2049)
  t578 = extract<47:40>(v2049)
  t579 = extract<39:32>(v2049)
  t580 = extract<31:24>(v2049)
  t581 = extract<23:16>(v2049)
  t582 = extract<15:8>(v2049)
  t583 = extract<63:56>(v2055)
  t584 = extract<55:48>(v2055)
  t585 = extract<47:40>(v2055)
  t586 = extract<39:32>(v2055)
  t587 = extract<31:24>(v2055)
  t588 = extract<23:16>(v2055)
  t589 = extract<15:8>(v2055)
  t590 = extract<63:56>(v2054)
  t591 = extract<55:48>(v2054)
  t592 = extract<47:40>(v2054)
  t593 = extract<39:32>(v2054)
  t594 = extract<31:24>(v2054)
  t595 = extract<23:16>(v2054)
  t596 = extract<15:8>(v2054)
  t597 = extract<63:56>(v2051)
  t598 = extract<55:48>(v2051)
  t599 = extract<47:40>(v2051)
  t600 = extract<39:32>(v2051)
  t601 = extract<31:24>(v2051)
  t602 = extract<23:16>(v2051)
  t603 = extract<15:8>(v2051)
  t604 = extract<63:56>(v2247)
  t605 = extract<55:48>(v2247)
  t606 = extract<47:40>(v2247)
  t607 = extract<39:32>(v2247)
  t608 = extract<31:24>(v2247)
  t609 = extract<23:16>(v2247)
  t610 = extract<15:8>(v2247)
  t611 = extract<63:56>(v2058)
  t612 = extract<55:48>(v2058)
  t613 = extract<47:40>(v2058)
  t614 = extract<39:32>(v2058)
  t615 = extract<31:24>(v2058)
  t616 = extract<23:16>(v2058)
  t617 = extract<15:8>(v2058)
  t618 = extract<63:56>(v2053)
  t619 = extract<55:48>(v2053)
  t620 = extract<47:40>(v2053)
  t621 = extract<39:32>(v2053)
  t622 = extract<31:24>(v2053)
  t623 = extract<23:16>(v2053)
  t624 = extract<15:8>(v2053)
  t625 = extract<63:56>(v2057)
  t626 = extract<55:48>(v2057)
  t627 = extract<47:40>(v2057)
  t628 = extract<39:32>(v2057)
  t629 = extract<31:24>(v2057)
  t630 = extract<23:16>(v2057)
  t631 = extract<15:8>(v2057)
  t632 = (v3332 - v3339)
  t633 = (extract<31:0>(v3356) & extract<31:0>(v3279))
  t634 = extract<63:56>(v3521)
  t635 = extract<55:48>(v3521)
  t636 = extract<47:40>(v3521)
  t637 = extract<39:32>(v3521)
  t638 = extract<31:24>(v3521)
  t639 = extract<23:16>(v3521)
  t640 = extract<15:8>(v3521)
  t641 = extract<63:56>(v3559)
  t642 = extract<55:48>(v3559)
  t643 = extract<47:40>(v3559)
  t644 = extract<39:32>(v3559)
  t645 = extract<31:24>(v3559)
  t646 = extract<23:16>(v3559)
  t647 = extract<15:8>(v3559)
  t648 = extract<63:56>(v3326)
  t649 = extract<55:48>(v3326)
  t650 = extract<47:40>(v3326)
  t651 = extract<39:32>(v3326)
  t652 = extract<31:24>(v3326)
  t653 = extract<23:16>(v3326)
  t654 = extract<15:8>(v3326)
  t655 = extract<63:56>(v3650)
  t656 = extract<55:48>(v3650)
  t657 = extract<47:40>(v3650)
  t658 = extract<39:32>(v3650)
  t659 = extract<31:24>(v3650)
  t660 = extract<23:16>(v3650)
  t661 = extract<15:8>(v3650)
  t662 = extract<63:56>(v3805)
  t663 = extract<55:48>(v3805)
  t664 = extract<47:40>(v3805)
  t665 = extract<39:32>(v3805)
  t666 = extract<31:24>(v3805)
  t667 = extract<23:16>(v3805)
  t668 = extract<15:8>(v3805)
  t669 = extract<63:56>(v3818)
  t670 = extract<55:48>(v3818)
  t671 = extract<47:40>(v3818)
  t672 = extract<39:32>(v3818)
  t673 = extract<31:24>(v3818)
  t674 = extract<23:16>(v3818)
  t675 = extract<15:8>(v3818)
  t676 = (extract<31:0>(v3739) & 0x1)
  t677 = extract<63:56>(v3873)
  t678 = extract<55:48>(v3873)
  t679 = extract<47:40>(v3873)
  t680 = extract<39:32>(v3873)
  t681 = extract<31:24>(v3872)
  t682 = extract<23:16>(v3872)
  t683 = extract<15:8>(v3872)
  t684 = extract<31:0>(v4134)
  t685 = extract<63:56>(v3949)
  t686 = extract<55:48>(v3949)
  t687 = extract<47:40>(v3949)
  t688 = extract<39:32>(v3949)
  t689 = extract<31:24>(v3949)
  t690 = extract<23:16>(v3949)
  t691 = extract<15:8>(v3949)
  t692 = (v4255 - v4262)
  t693 = (((v4180 == 1) ? 0x1 : 0x0) & 0x1)
  t694 = zext<?>(v4323)
  t695 = (extract<31:0>(v4281) & v4324)
  t696 = extract<63:56>(v4328)
  t697 = extract<55:48>(v4328)
  t698 = extract<47:40>(v4328)
  t699 = extract<39:32>(v4328)
  t700 = extract<31:24>(v4327)
  t701 = extract<23:16>(v4327)
  t702 = extract<15:8>(v4327)
  t703 = extract<63:56>(v4357)
  t704 = extract<55:48>(v4357)
  t705 = extract<47:40>(v4357)
  t706 = extract<39:32>(v4357)
  t707 = extract<31:24>(v4357)
  t708 = extract<23:16>(v4357)
  t709 = extract<15:8>(v4357)
  t710 = extract<63:56>(v4472)
  t711 = extract<55:48>(v4472)
  t712 = extract<47:40>(v4472)
  t713 = extract<39:32>(v4472)
  t714 = extract<31:24>(v4472)
  t715 = extract<23:16>(v4472)
  t716 = extract<15:8>(v4472)
  t717 = extract<63:56>(v4927)
  t718 = extract<55:48>(v4927)
  t719 = extract<47:40>(v4927)
  t720 = extract<39:32>(v4927)
  t721 = extract<31:24>(v4927)
  t722 = extract<23:16>(v4927)
  t723 = extract<15:8>(v4927)
  t724 = (((v5004 == 0) ? 0x1 : 0x0) & 0x42)
  t725 = zext<?>(v5075)
  t726 = extract<63:56>(v5117)
  t727 = extract<55:48>(v5117)
  t728 = extract<47:40>(v5117)
  t729 = extract<39:32>(v5117)
  t730 = extract<31:24>(v5117)
  t731 = extract<23:16>(v5117)
  t732 = extract<15:8>(v5117)
  t733 = extract<63:56>(v5109)
  t734 = extract<55:48>(v5109)
  t735 = extract<47:40>(v5109)
  t736 = extract<39:32>(v5109)
  t737 = extract<31:24>(v5109)
  t738 = extract<23:16>(v5109)
  t739 = extract<15:8>(v5109)
  t740 = extract<63:56>(v5207)
  t741 = extract<55:48>(v5207)
  t742 = extract<47:40>(v5207)
  t743 = extract<39:32>(v5207)
  t744 = extract<31:24>(v5207)
  t745 = extract<23:16>(v5207)
  t746 = extract<15:8>(v5207)
  t747 = extract<63:56>(v5167)
  t748 = extract<55:48>(v5167)
  t749 = extract<47:40>(v5167)
  t750 = extract<39:32>(v5167)
  t751 = extract<31:24>(v5167)
  t752 = extract<23:16>(v5167)
  t753 = extract<15:8>(v5167)
  t754 = extract<63:56>(v5282)
  t755 = extract<55:48>(v5282)
  t756 = extract<47:40>(v5282)
  t757 = extract<39:32>(v5282)
  t758 = extract<31:24>(v5282)
  t759 = extract<23:16>(v5282)
  t760 = extract<15:8>(v5282)
  t761 = extract<63:56>(v5315)
  t762 = extract<55:48>(v5315)
  t763 = extract<47:40>(v5315)
  t764 = extract<39:32>(v5315)
  t765 = extract<31:24>(v5315)
  t766 = extract<23:16>(v5315)
  t767 = extract<15:8>(v5315)
  t768 = extract<63:56>(v5183)
  t769 = extract<55:48>(v5183)
  t770 = extract<47:40>(v5183)
  t771 = extract<39:32>(v5183)
  t772 = extract<31:24>(v5183)
  t773 = extract<23:16>(v5183)
  t774 = extract<15:8>(v5183)
  t775 = extract<63:56>(v5519)
  t776 = extract<55:48>(v5519)
  t777 = extract<47:40>(v5519)
  t778 = extract<39:32>(v5519)
  t779 = extract<31:24>(v5519)
  t780 = extract<23:16>(v5519)
  t781 = extract<15:8>(v5519)
  t782 = concat(v5469, v5470, v5471, v5472, v5473, v5474, v5475, v5476, v5335, v5336, v5337, v5338, v5339, v5340, v5341, v5342)
  t783 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5324, v5325, v5326, v5327, v5328, v5329, v5330, v5331)
  t784 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t785 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t786 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t787 = concat(v5291, v5292, v5293, v5294, v5295, v5296, v5297, v5298, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t788 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t789 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t790 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5227, v5228, v5229, v5230, v5231, v5232, v5233, v5234)
  t791 = concat(v5216, v5217, v5218, v5219, v5220, v5221, v5222, v5223, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t792 = concat(v5133, v5134, v5135, v5136, v5137, v5138, v5139, v5140, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t793 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5122, v5123, v5124, v5125, v5126, v5127, v5128, v5129)
  t794 = extract<63:56>(v6458)
  t795 = extract<55:48>(v6458)
  t796 = extract<47:40>(v6458)
  t797 = extract<39:32>(v6458)
  t798 = extract<31:24>(v6458)
  t799 = extract<23:16>(v6458)
  t800 = extract<15:8>(v6458)
  t801 = extract<63:56>(v6479)
  t802 = extract<55:48>(v6479)
  t803 = extract<47:40>(v6479)
  t804 = extract<39:32>(v6479)
  t805 = extract<31:24>(v6479)
  t806 = extract<23:16>(v6479)
  t807 = extract<15:8>(v6479)
  t808 = extract<63:56>(v5612)
  t809 = extract<55:48>(v5612)
  t810 = extract<47:40>(v5612)
  t811 = extract<39:32>(v5612)
  t812 = extract<31:24>(v5612)
  t813 = extract<23:16>(v5612)
  t814 = extract<15:8>(v5612)
  t815 = (v6542 - v6553)
  t816 = (v6542 - v6571)
  t817 = extract<31:0>(v6588)
  t818 = (v6542 - v6597)
  t819 = ((v6601 == 1) ? 0x1 : 0x0)
  t820 = (((v6601 == 1) ? 0x1 : 0x0) | (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t821 = zext<?>(v6620)
  t822 = extract<63:56>(v6542)
  t823 = extract<55:48>(v6542)
  t824 = extract<47:40>(v6542)
  t825 = extract<39:32>(v6542)
  t826 = extract<31:24>(v6542)
  t827 = extract<23:16>(v6542)
  t828 = extract<15:8>(v6542)
  t829 = extract<63:56>(v6783)
  t830 = extract<55:48>(v6783)
  t831 = extract<47:40>(v6783)
  t832 = extract<39:32>(v6783)
  t833 = extract<31:24>(v6783)
  t834 = extract<23:16>(v6783)
  t835 = extract<15:8>(v6783)
  t836 = (v7082 - v7089)
  t837 = (extract<31:0>(v7106) & extract<31:0>(v7029))
  t838 = extract<63:56>(v7271)
  t839 = extract<55:48>(v7271)
  t840 = extract<47:40>(v7271)
  t841 = extract<39:32>(v7271)
  t842 = extract<31:24>(v7271)
  t843 = extract<23:16>(v7271)
  t844 = extract<15:8>(v7271)
  t845 = extract<63:56>(v7309)
  t846 = extract<55:48>(v7309)
  t847 = extract<47:40>(v7309)
  t848 = extract<39:32>(v7309)
  t849 = extract<31:24>(v7309)
  t850 = extract<23:16>(v7309)
  t851 = extract<15:8>(v7309)
  t852 = extract<63:56>(v7076)
  t853 = extract<55:48>(v7076)
  t854 = extract<47:40>(v7076)
  t855 = extract<39:32>(v7076)
  t856 = extract<31:24>(v7076)
  t857 = extract<23:16>(v7076)
  t858 = extract<15:8>(v7076)
  t859 = extract<63:56>(v7400)
  t860 = extract<55:48>(v7400)
  t861 = extract<47:40>(v7400)
  t862 = extract<39:32>(v7400)
  t863 = extract<31:24>(v7400)
  t864 = extract<23:16>(v7400)
  t865 = extract<15:8>(v7400)
  t866 = (extract<31:0>(v7420) & v7422)
  t867 = extract<63:56>(v7426)
  t868 = extract<55:48>(v7426)
  t869 = extract<47:40>(v7426)
  t870 = extract<39:32>(v7426)
  t871 = extract<31:24>(v7425)
  t872 = extract<23:16>(v7425)
  t873 = extract<15:8>(v7425)
  t874 = extract<63:56>(v7531)
  t875 = extract<55:48>(v7531)
  t876 = extract<47:40>(v7531)
  t877 = extract<39:32>(v7531)
  t878 = extract<31:24>(v7531)
  t879 = extract<23:16>(v7531)
  t880 = extract<15:8>(v7531)
  t881 = extract<63:56>(v7557)
  t882 = extract<55:48>(v7557)
  t883 = extract<47:40>(v7557)
  t884 = extract<39:32>(v7557)
  t885 = extract<31:24>(v7557)
  t886 = extract<23:16>(v7557)
  t887 = extract<15:8>(v7557)
  t888 = extract<63:56>(v7570)
  t889 = extract<55:48>(v7570)
  t890 = extract<47:40>(v7570)
  t891 = extract<39:32>(v7570)
  t892 = extract<31:24>(v7570)
  t893 = extract<23:16>(v7570)
  t894 = extract<15:8>(v7570)
  t895 = extract<63:56>(v7585)
  t896 = extract<55:48>(v7585)
  t897 = extract<47:40>(v7585)
  t898 = extract<39:32>(v7585)
  t899 = extract<31:24>(v7585)
  t900 = extract<23:16>(v7585)
  t901 = extract<15:8>(v7585)
  t902 = extract<63:56>(v7598)
  t903 = extract<55:48>(v7598)
  t904 = extract<47:40>(v7598)
  t905 = extract<39:32>(v7598)
  t906 = extract<31:24>(v7598)
  t907 = extract<23:16>(v7598)
  t908 = extract<15:8>(v7598)
  t909 = extract<63:56>(v6696)
  t910 = extract<55:48>(v6696)
  t911 = extract<47:40>(v6696)
  t912 = extract<39:32>(v6696)
  t913 = extract<31:24>(v6696)
  t914 = extract<23:16>(v6696)
  t915 = extract<15:8>(v6696)
  t916 = (extract<31:0>(v7491) & v7422)
  t917 = extract<63:56>(v7625)
  t918 = extract<55:48>(v7625)
  t919 = extract<47:40>(v7625)
  t920 = extract<39:32>(v7625)
  t921 = extract<31:24>(v7624)
  t922 = extract<23:16>(v7624)
  t923 = extract<15:8>(v7624)
  t924 = extract<31:0>(v7886)
  t925 = ((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7891))
  t926 = zext<?>(v7910)
  t927 = extract<63:56>(v7912)
  t928 = extract<55:48>(v7912)
  t929 = extract<47:40>(v7912)
  t930 = extract<39:32>(v7912)
  t931 = extract<31:24>(v7911)
  t932 = extract<23:16>(v7911)
  t933 = extract<15:8>(v7911)
  t934 = extract<63:56>(v7701)
  t935 = extract<55:48>(v7701)
  t936 = extract<47:40>(v7701)
  t937 = extract<39:32>(v7701)
  t938 = extract<31:24>(v7701)
  t939 = extract<23:16>(v7701)
  t940 = extract<15:8>(v7701)
  t941 = (v8009 - v8016)
  t942 = (((v7934 == 1) ? 0x1 : 0x0) & (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t943 = zext<?>(v8077)
  t944 = (extract<31:0>(v8035) & v8078)
  t945 = extract<63:56>(v8082)
  t946 = extract<55:48>(v8082)
  t947 = extract<47:40>(v8082)
  t948 = extract<39:32>(v8082)
  t949 = extract<31:24>(v8081)
  t950 = extract<23:16>(v8081)
  t951 = extract<15:8>(v8081)
  t952 = extract<63:56>(v8111)
  t953 = extract<55:48>(v8111)
  t954 = extract<47:40>(v8111)
  t955 = extract<39:32>(v8111)
  t956 = extract<31:24>(v8111)
  t957 = extract<23:16>(v8111)
  t958 = extract<15:8>(v8111)
  t959 = (v7891 - v8161)
  t960 = extract<63:56>(v8226)
  t961 = extract<55:48>(v8226)
  t962 = extract<47:40>(v8226)
  t963 = extract<39:32>(v8226)
  t964 = extract<31:24>(v8226)
  t965 = extract<23:16>(v8226)
  t966 = extract<15:8>(v8226)
  t967 = extract<31:0>(v8178)
  t968 = (v8388 & extract<31:0>(v8180))
  t969 = extract<7:0>(v8391)
  t970 = zext<?>(v8399)
  t971 = extract<63:56>(v8401)
  t972 = extract<55:48>(v8401)
  t973 = extract<47:40>(v8401)
  t974 = extract<39:32>(v8401)
  t975 = extract<31:24>(v8400)
  t976 = extract<23:16>(v8400)
  t977 = extract<15:8>(v8400)
  t978 = (v8516 - v8523)
  t979 = ((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8443 == 1) ? 0x1 : 0x0))
  t980 = zext<?>(v8544)
  t981 = (extract<31:0>(v8542) & v8545)
  t982 = extract<63:56>(v8688)
  t983 = extract<55:48>(v8688)
  t984 = extract<47:40>(v8688)
  t985 = extract<39:32>(v8688)
  t986 = extract<31:24>(v8688)
  t987 = extract<23:16>(v8688)
  t988 = extract<15:8>(v8688)
  t989 = extract<31:0>(v8709)
  t990 = ((((v8766 == 0) ? 0x1 : 0x0) | ((v6601 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v8709)) | ((v6601 == 1) ? 0x1 : 0x0)))
  t991 = zext<?>(v8837)
  t992 = extract<63:56>(v8879)
  t993 = extract<55:48>(v8879)
  t994 = extract<47:40>(v8879)
  t995 = extract<39:32>(v8879)
  t996 = extract<31:24>(v8879)
  t997 = extract<23:16>(v8879)
  t998 = extract<15:8>(v8879)
  t999 = extract<63:56>(v8871)
  t1000 = extract<55:48>(v8871)
  t1001 = extract<47:40>(v8871)
  t1002 = extract<39:32>(v8871)
  t1003 = extract<31:24>(v8871)
  t1004 = extract<23:16>(v8871)
  t1005 = extract<15:8>(v8871)
  t1006 = extract<63:56>(v8969)
  t1007 = extract<55:48>(v8969)
  t1008 = extract<47:40>(v8969)
  t1009 = extract<39:32>(v8969)
  t1010 = extract<31:24>(v8969)
  t1011 = extract<23:16>(v8969)
  t1012 = extract<15:8>(v8969)
  t1013 = extract<63:56>(v8929)
  t1014 = extract<55:48>(v8929)
  t1015 = extract<47:40>(v8929)
  t1016 = extract<39:32>(v8929)
  t1017 = extract<31:24>(v8929)
  t1018 = extract<23:16>(v8929)
  t1019 = extract<15:8>(v8929)
  t1020 = extract<63:56>(v9044)
  t1021 = extract<55:48>(v9044)
  t1022 = extract<47:40>(v9044)
  t1023 = extract<39:32>(v9044)
  t1024 = extract<31:24>(v9044)
  t1025 = extract<23:16>(v9044)
  t1026 = extract<15:8>(v9044)
  t1027 = extract<63:56>(v9077)
  t1028 = extract<55:48>(v9077)
  t1029 = extract<47:40>(v9077)
  t1030 = extract<39:32>(v9077)
  t1031 = extract<31:24>(v9077)
  t1032 = extract<23:16>(v9077)
  t1033 = extract<15:8>(v9077)
  t1034 = extract<63:56>(v8945)
  t1035 = extract<55:48>(v8945)
  t1036 = extract<47:40>(v8945)
  t1037 = extract<39:32>(v8945)
  t1038 = extract<31:24>(v8945)
  t1039 = extract<23:16>(v8945)
  t1040 = extract<15:8>(v8945)
  t1041 = extract<63:56>(v9222)
  t1042 = extract<55:48>(v9222)
  t1043 = extract<47:40>(v9222)
  t1044 = extract<39:32>(v9222)
  t1045 = extract<31:24>(v9222)
  t1046 = extract<23:16>(v9222)
  t1047 = extract<15:8>(v9222)
  t1048 = extract<63:56>(v9281)
  t1049 = extract<55:48>(v9281)
  t1050 = extract<47:40>(v9281)
  t1051 = extract<39:32>(v9281)
  t1052 = extract<31:24>(v9281)
  t1053 = extract<23:16>(v9281)
  t1054 = extract<15:8>(v9281)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18022aca9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b5eb55: mov rbp, rsp
    rbp = v2770;

    // 0x180b5eb5f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180b5eb67: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180b5eb8f: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180b5ebcf: mov rdx, r10
    rdx = v2876;

    // 0x180b5ebe2: imul r9, r8
    r9 = v2896;

    // 0x180b5ec27: imul r11, r8
    r11 = v2973;

    // 0x180b5ec38: mov rbx, rdi
    rbx = v2821;

    // 0x180b5ec3b: xor rbx, r10
    rbx = t1;

    // 0x180b5ec3e: imul rbx, r10
    rbx = t2;

    // 0x180b5ec42: mov rcx, rbx
    rcx = v3004;

    // 0x180b5ec45: shr rcx, 0x3c
    rcx = t3;

    // 0x180b5ec49: mov r8, rbx
    r8 = v3004;

    // 0x180b5ec4c: shr r8, 0x20
    r8 = t4;

    // 0x180b5ec50: shr r8, cl
    r8 = t5;

    // 0x180b5ec5a: xor r8, rbx
    r8 = t6;

    // 0x180b5ec5d: imul r8, r10
    r8 = t7;

    // 0x180b5ec6b: mov r11, rdi
    r11 = v2821;

    // 0x180b5ec6e: xor r11, r10
    r11 = t8;

    // 0x180b5ec71: imul r11, r10
    r11 = t9;

    // 0x180b5ec75: mov rcx, r11
    rcx = v3074;

    // 0x180b5ec78: shr rcx, 0x3c
    rcx = t10;

    // 0x180b5ec7c: mov rbx, r11
    rbx = v3074;

    // 0x180b5ec7f: shr rbx, 0x20
    rbx = t11;

    // 0x180b5ec83: shr rbx, cl
    rbx = t12;

    // 0x180b5ec86: xor rbx, r11
    rbx = t13;

    // 0x180b5ec89: imul rbx, r10
    rbx = t14;

    // 0x180b5ec8d: xor rbx, r8
    rbx = t15;

    // 0x180b5ec9a: add r10, rbx
    r10 = t16;

    // 0x180b5eca7: mov r14, rdi
    r14 = v2821;

    // 0x180b5ecaa: xor r14, rbx
    r14 = t17;

    // 0x180b5ecad: imul r14, rbx
    r14 = t18;

    // 0x180b5ecb1: mov rcx, r14
    rcx = v3142;

    // 0x180b5ecb4: shr rcx, 0x3c
    rcx = t19;

    // 0x180b5ecb8: mov r11, r14
    r11 = v3142;

    // 0x180b5ecbb: shr r11, 0x20
    r11 = t20;

    // 0x180b5ecbf: shr r11, cl
    r11 = t21;

    // 0x180b5ecc2: xor r11, r14
    r11 = t22;

    // 0x180b5ecc5: imul r11, rbx
    r11 = t23;

    // 0x180b5ecc9: xor r11, r8
    r11 = t24;

    // 0x180b5ecd6: mov r14, rdi
    r14 = v2821;

    // 0x180b5ecd9: xor r14, rbx
    r14 = t25;

    // 0x180b5ecdc: imul r14, rbx
    r14 = t26;

    // 0x180b5ece0: mov rcx, r14
    rcx = v3200;

    // 0x180b5ece3: shr rcx, 0x3c
    rcx = t27;

    // 0x180b5ece7: mov r15, r14
    r15 = v3200;

    // 0x180b5ecea: shr r15, 0x20
    r15 = t28;

    // 0x180b5ecee: shr r15, cl
    r15 = t29;

    // 0x180b5ecfb: xor rcx, r11
    rcx = t30;

    // 0x180b5ecfe: xor r15, r14
    r15 = t31;

    // 0x180b5ed01: imul r15, rbx
    r15 = t32;

    // 0x180b5ed05: xor r15, r8
    r15 = t33;

    // 0x180b5ed12: xor r11, r15
    r11 = t34;

    // 0x180b5ed17: or r11, rcx
    r11 = t35;

    // 0x180b5ed1a: sete bl
    rbx = t36;

    // 0x180b5ed27: xor rdi, r11
    rdi = t37;

    // 0x180b5ed2a: imul rdi, r11
    rdi = t38;

    // 0x180b5ed2e: mov rcx, rdi
    rcx = v3290;

    // 0x180b5ed31: shr rcx, 0x3c
    rcx = t39;

    // 0x180b5ed35: mov r14, rdi
    r14 = v3290;

    // 0x180b5ed38: shr r14, 0x20
    r14 = t40;

    // 0x180b5ed3c: shr r14, cl
    r14 = t41;

    // 0x180b5ed3f: xor r14, rdi
    r14 = t42;

    // 0x180b5ed42: mov r13, qword ptr [r12 + 0x38]
    r13 = v2050;

    // 0x180b5ed47: imul r14, r11
    r14 = t43;

    // 0x180b5ed4b: xor r14, r8
    r14 = t44;

    // 0x180b5ed5d: sete dil
    rdi = t45;

    // 0x180b5ed61: and edi, ebx
    rdi = t46;

    // 0x180b5ed63: imul rdi, r10
    rdi = t47;

    // 0x180b5ed71: mov r8, r13
    r8 = v3326;

    // 0x180b5ed74: xor r8, r11
    r8 = t48;

    // 0x180b5ed77: imul r8, r11
    r8 = t49;

    // 0x180b5ed7b: mov rcx, r8
    rcx = v3381;

    // 0x180b5ed7e: shr rcx, 0x3c
    rcx = t50;

    // 0x180b5ed82: mov r10, r8
    r10 = v3381;

    // 0x180b5ed85: shr r10, 0x20
    r10 = t51;

    // 0x180b5ed89: shr r10, cl
    r10 = t52;

    // 0x180b5ed8c: xor r10, r8
    r10 = t53;

    // 0x180b5ed99: mov r14, r13
    r14 = v3326;

    // 0x180b5ed9c: xor r14, rbx
    r14 = t54;

    // 0x180b5ed9f: imul r14, rbx
    r14 = t55;

    // 0x180b5eda3: mov rcx, r14
    rcx = v3428;

    // 0x180b5eda6: shr rcx, 0x3c
    rcx = t56;

    // 0x180b5edaa: mov r8, r14
    r8 = v3428;

    // 0x180b5edad: shr r8, 0x20
    r8 = t57;

    // 0x180b5edb1: shr r8, cl
    r8 = t58;

    // 0x180b5edb4: imul r10, r11
    r10 = t59;

    // 0x180b5edb8: xor r8, r14
    r8 = t60;

    // 0x180b5edbb: imul r8, rbx
    r8 = t61;

    // 0x180b5edbf: xor r10, r8
    r10 = t62;

    // 0x180b5edcc: mov rbx, r13
    rbx = v3326;

    // 0x180b5edcf: xor rbx, r11
    rbx = t63;

    // 0x180b5edd2: imul rbx, r11
    rbx = t64;

    // 0x180b5edd6: mov rcx, rbx
    rcx = v3490;

    // 0x180b5edd9: shr rcx, 0x3c
    rcx = t65;

    // 0x180b5eddd: mov r14, rbx
    r14 = v3490;

    // 0x180b5ede0: shr r14, 0x20
    r14 = t66;

    // 0x180b5ede4: shr r14, cl
    r14 = t67;

    // 0x180b5edf1: xor rdx, r10
    rdx = t68;

    // 0x180b5edf8: xor r14, rbx
    r14 = t69;

    // 0x180b5edfb: imul r14, r11
    r14 = t70;

    // 0x180b5edff: xor r14, r8
    r14 = t71;

    // 0x180b5ee0c: xor rcx, r14
    rcx = t72;

    // 0x180b5ee0f: mov rbx, rcx
    rbx = v3559;

    // 0x180b5ee24: mov r11, r13
    r11 = v3326;

    // 0x180b5ee27: xor r11, r10
    r11 = t73;

    // 0x180b5ee2a: imul r11, r10
    r11 = t74;

    // 0x180b5ee2e: mov rcx, r11
    rcx = v3601;

    // 0x180b5ee31: shr rcx, 0x3c
    rcx = t75;

    // 0x180b5ee35: mov r14, r11
    r14 = v3601;

    // 0x180b5ee38: shr r14, 0x20
    r14 = t76;

    // 0x180b5ee3c: shr r14, cl
    r14 = t77;

    // 0x180b5ee3f: xor r14, r11
    r14 = t78;

    // 0x180b5ee42: imul r14, r10
    r14 = t79;

    // 0x180b5ee46: xor r14, r8
    r14 = t80;

    // 0x180b5ee53: xor rcx, r14
    rcx = t81;

    // 0x180b5ee56: mov r14, rcx
    r14 = v3650;

    // 0x180b5ee5d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x180b5ee77: sub r10, rdi
    r10 = t82;

    // 0x180b5ee7a: add r10, 0x22910
    r10 = t83;

    // 0x180b5ee81: imul r10, rcx
    r10 = v3702;

    // 0x180b5ee85: mov rcx, rbx
    rcx = v3566;

    // 0x180b5ee88: or rcx, rdx
    rcx = t84;

    // 0x180b5ee8e: or rcx, r14
    rcx = t85;

    // 0x180b5ee91: sete r11b
    r11 = t86;

    // 0x180b5ee95: mov r15, r11
    r15 = v3737;

    // 0x180b5eea2: xor r13, r11
    r13 = t87;

    // 0x180b5eea5: imul r13, r11
    r13 = t88;

    // 0x180b5eea9: mov rcx, r13
    rcx = v3750;

    // 0x180b5eeac: shr rcx, 0x3c
    rcx = t89;

    // 0x180b5eeb0: mov r14, r13
    r14 = v3750;

    // 0x180b5eeb3: shr r14, 0x20
    r14 = t90;

    // 0x180b5eeb7: shr r14, cl
    r14 = t91;

    // 0x180b5eeba: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180b5eec2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180b5eece: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180b5eeda: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180b5eee6: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x180b5eeee: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180b5ef17: and r15d, eax
    r15 = t92;

    // 0x180b5ef1e: xor r14, r13
    r14 = t93;

    // 0x180b5ef21: imul r14, r11
    r14 = t94;

    // 0x180b5ef25: xor r14, r8
    r14 = t95;

    // 0x180b5ef28: add r10, rdi
    r10 = t96;

    // 0x180b5ef2b: sub r14, r10
    r14 = t97;

    // 0x180b5ef38: add r9, r14
    r9 = t98;

    // 0x180b5ef3b: imul r9, r15
    r9 = t99;

    // 0x180b5ef3f: add r9, r10
    r9 = t100;

    // 0x180b5ef4c: mov r11, rbx
    r11 = v3831;

    // 0x180b5ef4f: mov rdi, rbx
    rdi = v3831;

    // 0x180b5ef52: xor rdi, rsi
    rdi = t101;

    // 0x180b5ef55: imul rdi, rsi
    rdi = t102;

    // 0x180b5ef59: mov rcx, rdi
    rcx = v3960;

    // 0x180b5ef5c: shr rcx, 0x3c
    rcx = t103;

    // 0x180b5ef60: mov rax, rdi
    rax = v3960;

    // 0x180b5ef63: shr rax, 0x20
    rax = t104;

    // 0x180b5ef67: shr rax, cl
    rax = t105;

    // 0x180b5ef6a: xor rax, rdi
    rax = t106;

    // 0x180b5ef77: mov r10, rbx
    r10 = v3831;

    // 0x180b5ef7a: xor r10, r8
    r10 = t107;

    // 0x180b5ef7d: imul r10, r8
    r10 = t108;

    // 0x180b5ef81: mov rcx, r10
    rcx = v4007;

    // 0x180b5ef84: shr rcx, 0x3c
    rcx = t109;

    // 0x180b5ef88: mov rdi, r10
    rdi = v4007;

    // 0x180b5ef8b: shr rdi, 0x20
    rdi = t110;

    // 0x180b5ef8f: shr rdi, cl
    rdi = t111;

    // 0x180b5ef92: imul rax, rsi
    rax = t112;

    // 0x180b5ef96: xor rdi, r10
    rdi = t113;

    // 0x180b5ef99: imul rdi, r8
    rdi = t114;

    // 0x180b5ef9d: xor rdi, rax
    rdi = t115;

    // 0x180b5efaa: mov r8, rbx
    r8 = v3831;

    // 0x180b5efad: xor r8, rsi
    r8 = t116;

    // 0x180b5efb0: imul r8, rsi
    r8 = t117;

    // 0x180b5efb4: mov rcx, r8
    rcx = v4069;

    // 0x180b5efb7: shr rcx, 0x3c
    rcx = t118;

    // 0x180b5efbb: mov r10, r8
    r10 = v4069;

    // 0x180b5efbe: shr r10, 0x20
    r10 = t119;

    // 0x180b5efc2: shr r10, cl
    r10 = t120;

    // 0x180b5efcf: xor rcx, rdi
    rcx = t121;

    // 0x180b5efd2: xor r10, r8
    r10 = t122;

    // 0x180b5efd5: imul r10, rsi
    r10 = t123;

    // 0x180b5efd9: xor r10, rax
    r10 = t124;

    // 0x180b5efe6: xor rsi, r10
    rsi = t125;

    // 0x180b5efe9: mov bl, byte ptr [rbp - 0x18]
    rbx = t126;

    // 0x180b5efec: mov edi, ebx
    rdi = t127;

    // 0x180b5efee: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x180b5eff2: and dil, r14b
    rdi = t128;

    // 0x180b5efff: sub r10, r9
    r10 = t129;

    // 0x180b5f00d: imul r10, rdi
    r10 = v4150;

    // 0x180b5f011: or rsi, rcx
    rsi = t130;

    // 0x180b5f014: sete sil
    rsi = t131;

    // 0x180b5f022: mov r8, r11
    r8 = v3949;

    // 0x180b5f025: mov r15, r11
    r15 = v3949;

    // 0x180b5f02c: xor r8, rdi
    r8 = t132;

    // 0x180b5f02f: imul r8, rdi
    r8 = t133;

    // 0x180b5f033: mov rcx, r8
    rcx = v4208;

    // 0x180b5f036: shr rcx, 0x3c
    rcx = t134;

    // 0x180b5f03a: mov r11, r8
    r11 = v4208;

    // 0x180b5f03d: shr r11, 0x20
    r11 = t135;

    // 0x180b5f041: shr r11, cl
    r11 = t136;

    // 0x180b5f044: xor r11, r8
    r11 = t137;

    // 0x180b5f047: imul r11, rdi
    r11 = t138;

    // 0x180b5f04b: and sil, bl
    rsi = t139;

    // 0x180b5f04e: xor r11, rax
    r11 = t140;

    // 0x180b5f060: sete dil
    rdi = t141;

    // 0x180b5f064: mov rdx, rdi
    rdx = v4279;

    // 0x180b5f071: mov r8, r15
    r8 = v4188;

    // 0x180b5f074: xor r8, rdi
    r8 = t142;

    // 0x180b5f077: imul r8, rdi
    r8 = t143;

    // 0x180b5f07b: mov rcx, r8
    rcx = v4294;

    // 0x180b5f07e: shr rcx, 0x3c
    rcx = t144;

    // 0x180b5f082: mov r11, r8
    r11 = v4294;

    // 0x180b5f085: shr r11, 0x20
    r11 = t145;

    // 0x180b5f089: shr r11, cl
    r11 = t146;

    // 0x180b5f08c: movzx ecx, sil
    rcx = t147;

    // 0x180b5f090: and edx, ecx
    rdx = t148;

    // 0x180b5f096: xor r11, r8
    r11 = t149;

    // 0x180b5f099: imul r11, rdi
    r11 = t150;

    // 0x180b5f09d: xor r11, rax
    r11 = t151;

    // 0x180b5f0a4: mov rax, r11
    rax = v4357;

    // 0x180b5f0a7: sub rax, r9
    rax = t152;

    // 0x180b5f0aa: sub rax, r10
    rax = t153;

    // 0x180b5f0b7: add r8, rax
    r8 = t154;

    // 0x180b5f0ba: imul r8, rdx
    r8 = t155;

    // 0x180b5f0cd: mov r15, r14
    r15 = v4139;

    // 0x180b5f0dd: mov rax, qword ptr [rbp - 0x30]
    rax = v3833;

    // 0x180b5f0e1: mov r11, rax
    r11 = v4430;

    // 0x180b5f0e4: xor r11, rsi
    r11 = v4428;

    // 0x180b5f0eb: mov rcx, r11
    rcx = v4441;

    // 0x180b5f0f2: mov rdi, r11
    rdi = v4441;

    // 0x180b5f106: mov r14, qword ptr [rbp - 0x38]
    r14 = v3818;

    // 0x180b5f10a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3033;

    // 0x180b5f123: mov rsi, rax
    rsi = v4430;

    // 0x180b5f126: mov r14, rax
    r14 = v4430;

    // 0x180b5f129: xor rsi, rdx
    rsi = v4498;

    // 0x180b5f130: mov rcx, rsi
    rcx = v4511;

    // 0x180b5f137: mov r13, rsi
    r13 = v4511;

    // 0x180b5f162: mov rsi, rax
    rsi = v4430;

    // 0x180b5f165: xor rsi, rdx
    rsi = v4567;

    // 0x180b5f16c: mov rcx, rsi
    rcx = v4578;

    // 0x180b5f173: mov r13, rsi
    r13 = v4578;

    // 0x180b5f1a0: lea rdx, [r10 + r8]
    rdx = t156;

    // 0x180b5f1a4: add rdx, r9
    rdx = t157;

    // 0x180b5f1b1: sub rsi, rdx
    rsi = t158;

    // 0x180b5f1b4: imul rsi, rax
    rsi = v4668;

    // 0x180b5f1c9: mov rax, r14
    rax = v4502;

    // 0x180b5f1cc: xor rax, r13
    rax = v4689;

    // 0x180b5f1d3: mov rcx, rax
    rcx = v4700;

    // 0x180b5f1de: mov r12, rax
    r12 = v4700;

    // 0x180b5f207: mov r11, rcx
    r11 = v4782;

    // 0x180b5f217: xor r14, rbx
    r14 = v4788;

    // 0x180b5f21e: mov rcx, r14
    rcx = v4797;

    // 0x180b5f225: mov r12, r14
    r12 = v4797;

    // 0x180b5f23c: mov rax, r12
    rax = v4844;

    // 0x180b5f23f: sub rax, r9
    rax = t159;

    // 0x180b5f242: sub rax, r10
    rax = t160;

    // 0x180b5f245: sub rax, r8
    rax = t161;

    // 0x180b5f248: sub rax, rsi
    rax = t162;

    // 0x180b5f255: add rdi, rax
    rdi = t163;

    // 0x180b5f258: add rdx, qword ptr [rbp - 0x48]
    rdx = t164;

    // 0x180b5f25c: add rdx, rsi
    rdx = t165;

    // 0x180b5f269: add rax, rdx
    rax = t166;

    // 0x180b5f270: mov r10, r11
    r10 = v4826;

    // 0x180b5f273: add rax, rdi
    rax = v4913;

    // 0x180b5f284: mov rdi, r15
    rdi = v4424;

    // 0x180b5f28a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3326;

    // 0x180b5f28e: sub rsi, rax
    rsi = t167;

    // 0x180b5f29b: add rdx, rsi
    rdx = t168;

    // 0x180b5f29e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3650;

    // 0x180b5f2a2: or rcx, qword ptr [rbp - 0x78]
    rcx = t169;

    // 0x180b5f2b2: or rcx, qword ptr [rbp - 0x80]
    rcx = t170;

    // 0x180b5f2b6: setne bl
    rbx = t171;

    // 0x180b5f2b9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3873;

    // 0x180b5f2bd: or r13, qword ptr [rbp - 0xa0]
    r13 = t172;

    // 0x180b5f2ce: imul r8, r13
    r8 = t173;

    // 0x180b5f2dc: imul r13, rcx
    r13 = t174;

    // 0x180b5f2e0: or bl, dil
    rbx = t171;

    // 0x180b5f2e3: and bl, sil
    rbx = t175;

    // 0x180b5f2e6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4158;

    // 0x180b5f2ed: or rdi, qword ptr [rbp - 0x18]
    rdi = t176;

    // 0x180b5f2fb: add rsi, r13
    rsi = t177;

    // 0x180b5f2fe: imul rsi, rdi
    rsi = t178;

    // 0x180b5f302: mov r11, qword ptr [rbp - 0x58]
    r11 = v4643;

    // 0x180b5f306: or rdi, r11
    rdi = t179;

    // 0x180b5f309: movzx r9d, bl
    r9 = t180;

    // 0x180b5f30d: mov r15, r10
    r15 = v4925;

    // 0x180b5f310: or r9, r10
    r9 = v5077;

    // 0x180b5f313: or r9, rdi
    r9 = t181;

    // 0x180b5f323: imul rdx, r9
    rdx = t182;

    // 0x180b5f327: add rdi, rdx
    rdi = t183;

    // 0x180b5f32a: mov rax, qword ptr [rbp - 0x10]
    rax = v4927;

    // 0x180b5f32e: mov r14, qword ptr [rbp - 0x50]
    r14 = v2673;

    // 0x180b5f339: mov rax, qword ptr [rbp - 0x38]
    rax = v3818;

    // 0x180b5f33d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3805;

    // 0x180b5f344: sub rax, rdx
    rax = t184;

    // 0x180b5f347: imul rax, r9
    rax = t185;

    // 0x180b5f34b: add rax, rdx
    rax = t186;

    // 0x180b5f34e: mov rdi, rax
    rdi = v5159;

    // 0x180b5f351: mov r10, qword ptr [rbp - 0x90]
    r10 = v3846;

    // 0x180b5f358: sub r10, rdx
    r10 = t187;

    // 0x180b5f35b: imul r10, r9
    r10 = t188;

    // 0x180b5f35f: add r10, rdx
    r10 = t189;

    // 0x180b5f362: mov rax, rdx
    rax = v5145;

    // 0x180b5f365: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3326;

    // 0x180b5f369: sub rax, rbx
    rax = t190;

    // 0x180b5f36c: imul rax, r9
    rax = t191;

    // 0x180b5f370: add rax, rbx
    rax = t192;

    // 0x180b5f388: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x180b5f38f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3949;

    // 0x180b5f393: sub rdi, rax
    rdi = t193;

    // 0x180b5f3a0: add rdx, rdi
    rdx = t194;

    // 0x180b5f3b0: imul rdx, r9
    rdx = t195;

    // 0x180b5f3b4: add rdi, rdx
    rdi = t196;

    // 0x180b5f3be: mov rax, qword ptr [rbp - 0x30]
    rax = v3833;

    // 0x180b5f3c2: sub rax, rbx
    rax = t197;

    // 0x180b5f3c5: imul rax, r9
    rax = t198;

    // 0x180b5f3c9: add rax, rbx
    rax = t199;

    // 0x180b5f40e: add rdx, qword ptr [rbp - 0x60]
    rdx = t200;

    // 0x180b5f412: imul rdx, qword ptr [rbp - 0x18]
    rdx = t201;

    // 0x180b5f41d: sub r9, rdx
    r9 = t202;

    // 0x180b5f420: imul r9, r11
    r9 = v5397;

    // 0x180b5f424: sub r12, rdx
    r12 = t203;

    // 0x180b5f427: sub r12, r9
    r12 = t204;

    // 0x180b5f434: add r10, r12
    r10 = t205;

    // 0x180b5f43b: or r15, r11
    r15 = v5066;

    // 0x180b5f44b: imul rdi, r15
    rdi = v5373;

    // 0x180b5f459: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3792;

    // 0x180b5f460: mov rax, qword ptr [rbp - 0x48]
    rax = v3779;

    // 0x180b5f467: add rax, rdx
    rax = t206;

    // 0x180b5f46a: add rax, r9
    rax = t207;

    // 0x180b5f46d: mov rdx, rax
    rdx = v5499;

    // 0x180b5f47a: add rax, rdx
    rax = t208;

    // 0x180b5f47d: add rax, r10
    rax = v5511;

    // 0x180b5f487: sub r13, rsi
    r13 = t209;

    // 0x180b5f494: add rax, r13
    rax = t210;

    // 0x180b5f497: imul rax, r15
    rax = v5548;

    // 0x180b5f49b: add r8, rdi
    r8 = t211;

    // 0x180b5f49e: add r8, rsi
    r8 = t212;

    // 0x180b5f4a1: add r8, rax
    r8 = t213;

    // 0x180b5f4ae: add rax, r8
    rax = t214;

    // 0x180b5f4b1: add rax, qword ptr [rbp - 0x10]
    rax = t215;

    // 0x180b5f4b5: mov r12, r14
    r12 = v5119;

    // 0x180b5f4bf: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5460;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5519;

    // 0x18039059f: mov rsp, r12
    rsp = v5602;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;

    // 0x1803905d6: mov r12, rsp
    r12 = v6426;

    // 0x1810c5691: mov rax, qword ptr [r12]
    rax = v5117;

    // 0x1810c569f: add rcx, rax
    rcx = t228;

    // 0x1810c56b0: add rdx, rax
    rdx = t229;

    // 0x1810c56bb: add rcx, qword ptr [r12 + 0x50]
    rcx = t230;

    // 0x1810c56ca: add rax, rcx
    rax = t231;

    // 0x180b5eb55: mov rbp, rsp
    rbp = v6518;

    // 0x180b5eb67: mov r11, qword ptr [r12 + 0x198]
    r11 = v6479;

    // 0x180b5eb79: xor rsi, r11
    rsi = t232;

    // 0x180b5eb89: seta al
    rax = t233;

    // 0x180b5eb8f: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180b5eba6: seta bl
    rbx = t234;

    // 0x180b5ebb9: setb dl
    rdx = t235;

    // 0x180b5ebbf: or dl, al
    rdx = t236;

    // 0x180b5ebc1: movzx r8d, dl
    r8 = t237;

    // 0x180b5ebcf: mov rdx, r10
    rdx = v6626;

    // 0x180b5ebd2: sub rdx, rsi
    rdx = t238;

    // 0x180b5ebdf: add r9, rdx
    r9 = t239;

    // 0x180b5ebe2: imul r9, r8
    r9 = t240;

    // 0x180b5ebe6: add rsi, rcx
    rsi = t241;

    // 0x180b5ebe9: add rsi, r9
    rsi = t242;

    // 0x180b5ebfa: xor rdx, r11
    rdx = t243;

    // 0x180b5ec07: add r9, rdx
    r9 = t244;

    // 0x180b5ec14: xor rax, r11
    rax = t245;

    // 0x180b5ec17: sub r10, rax
    r10 = t246;

    // 0x180b5ec24: add r11, r10
    r11 = t247;

    // 0x180b5ec27: imul r11, r8
    r11 = t248;

    // 0x180b5ec2b: add rax, rcx
    rax = t249;

    // 0x180b5ec38: mov rbx, rdi
    rbx = v6569;

    // 0x180b5ec3b: xor rbx, r10
    rbx = t250;

    // 0x180b5ec3e: imul rbx, r10
    rbx = t251;

    // 0x180b5ec42: mov rcx, rbx
    rcx = v6754;

    // 0x180b5ec45: shr rcx, 0x3c
    rcx = t252;

    // 0x180b5ec49: mov r8, rbx
    r8 = v6754;

    // 0x180b5ec4c: shr r8, 0x20
    r8 = t253;

    // 0x180b5ec50: shr r8, cl
    r8 = t254;

    // 0x180b5ec53: add rax, r11
    rax = t255;

    // 0x180b5ec5a: xor r8, rbx
    r8 = t256;

    // 0x180b5ec5d: imul r8, r10
    r8 = t257;

    // 0x180b5ec6b: mov r11, rdi
    r11 = v6569;

    // 0x180b5ec6e: xor r11, r10
    r11 = t258;

    // 0x180b5ec71: imul r11, r10
    r11 = t259;

    // 0x180b5ec75: mov rcx, r11
    rcx = v6824;

    // 0x180b5ec78: shr rcx, 0x3c
    rcx = t260;

    // 0x180b5ec7c: mov rbx, r11
    rbx = v6824;

    // 0x180b5ec7f: shr rbx, 0x20
    rbx = t261;

    // 0x180b5ec83: shr rbx, cl
    rbx = t262;

    // 0x180b5ec86: xor rbx, r11
    rbx = t263;

    // 0x180b5ec89: imul rbx, r10
    rbx = t264;

    // 0x180b5ec8d: xor rbx, r8
    rbx = t265;

    // 0x180b5ec9a: add r10, rbx
    r10 = t266;

    // 0x180b5eca7: mov r14, rdi
    r14 = v6569;

    // 0x180b5ecaa: xor r14, rbx
    r14 = t267;

    // 0x180b5ecad: imul r14, rbx
    r14 = t268;

    // 0x180b5ecb1: mov rcx, r14
    rcx = v6892;

    // 0x180b5ecb4: shr rcx, 0x3c
    rcx = t269;

    // 0x180b5ecb8: mov r11, r14
    r11 = v6892;

    // 0x180b5ecbb: shr r11, 0x20
    r11 = t270;

    // 0x180b5ecbf: shr r11, cl
    r11 = t271;

    // 0x180b5ecc2: xor r11, r14
    r11 = t272;

    // 0x180b5ecc5: imul r11, rbx
    r11 = t273;

    // 0x180b5ecc9: xor r11, r8
    r11 = t274;

    // 0x180b5ecd6: mov r14, rdi
    r14 = v6569;

    // 0x180b5ecd9: xor r14, rbx
    r14 = t275;

    // 0x180b5ecdc: imul r14, rbx
    r14 = t276;

    // 0x180b5ece0: mov rcx, r14
    rcx = v6950;

    // 0x180b5ece3: shr rcx, 0x3c
    rcx = t277;

    // 0x180b5ece7: mov r15, r14
    r15 = v6950;

    // 0x180b5ecea: shr r15, 0x20
    r15 = t278;

    // 0x180b5ecee: shr r15, cl
    r15 = t279;

    // 0x180b5ecfb: xor rcx, r11
    rcx = t280;

    // 0x180b5ecfe: xor r15, r14
    r15 = t281;

    // 0x180b5ed01: imul r15, rbx
    r15 = t282;

    // 0x180b5ed05: xor r15, r8
    r15 = t283;

    // 0x180b5ed12: xor r11, r15
    r11 = t284;

    // 0x180b5ed17: or r11, rcx
    r11 = t285;

    // 0x180b5ed1a: sete bl
    rbx = t286;

    // 0x180b5ed27: xor rdi, r11
    rdi = t287;

    // 0x180b5ed2a: imul rdi, r11
    rdi = t288;

    // 0x180b5ed2e: mov rcx, rdi
    rcx = v7040;

    // 0x180b5ed31: shr rcx, 0x3c
    rcx = t289;

    // 0x180b5ed35: mov r14, rdi
    r14 = v7040;

    // 0x180b5ed38: shr r14, 0x20
    r14 = t290;

    // 0x180b5ed3c: shr r14, cl
    r14 = t291;

    // 0x180b5ed3f: xor r14, rdi
    r14 = t292;

    // 0x180b5ed42: mov r13, qword ptr [r12 + 0x38]
    r13 = v5109;

    // 0x180b5ed47: imul r14, r11
    r14 = t293;

    // 0x180b5ed4b: xor r14, r8
    r14 = t294;

    // 0x180b5ed5d: sete dil
    rdi = t295;

    // 0x180b5ed61: and edi, ebx
    rdi = t296;

    // 0x180b5ed63: imul rdi, r10
    rdi = t297;

    // 0x180b5ed71: mov r8, r13
    r8 = v7076;

    // 0x180b5ed74: xor r8, r11
    r8 = t298;

    // 0x180b5ed77: imul r8, r11
    r8 = t299;

    // 0x180b5ed7b: mov rcx, r8
    rcx = v7131;

    // 0x180b5ed7e: shr rcx, 0x3c
    rcx = t300;

    // 0x180b5ed82: mov r10, r8
    r10 = v7131;

    // 0x180b5ed85: shr r10, 0x20
    r10 = t301;

    // 0x180b5ed89: shr r10, cl
    r10 = t302;

    // 0x180b5ed8c: xor r10, r8
    r10 = t303;

    // 0x180b5ed99: mov r14, r13
    r14 = v7076;

    // 0x180b5ed9c: xor r14, rbx
    r14 = t304;

    // 0x180b5ed9f: imul r14, rbx
    r14 = t305;

    // 0x180b5eda3: mov rcx, r14
    rcx = v7178;

    // 0x180b5eda6: shr rcx, 0x3c
    rcx = t306;

    // 0x180b5edaa: mov r8, r14
    r8 = v7178;

    // 0x180b5edad: shr r8, 0x20
    r8 = t307;

    // 0x180b5edb1: shr r8, cl
    r8 = t308;

    // 0x180b5edb4: imul r10, r11
    r10 = t309;

    // 0x180b5edb8: xor r8, r14
    r8 = t310;

    // 0x180b5edbb: imul r8, rbx
    r8 = t311;

    // 0x180b5edbf: xor r10, r8
    r10 = t312;

    // 0x180b5edcc: mov rbx, r13
    rbx = v7076;

    // 0x180b5edcf: xor rbx, r11
    rbx = t313;

    // 0x180b5edd2: imul rbx, r11
    rbx = t314;

    // 0x180b5edd6: mov rcx, rbx
    rcx = v7240;

    // 0x180b5edd9: shr rcx, 0x3c
    rcx = t315;

    // 0x180b5eddd: mov r14, rbx
    r14 = v7240;

    // 0x180b5ede0: shr r14, 0x20
    r14 = t316;

    // 0x180b5ede4: shr r14, cl
    r14 = t317;

    // 0x180b5edf1: xor rdx, r10
    rdx = t318;

    // 0x180b5edf8: xor r14, rbx
    r14 = t319;

    // 0x180b5edfb: imul r14, r11
    r14 = t320;

    // 0x180b5edff: xor r14, r8
    r14 = t321;

    // 0x180b5ee0c: xor rcx, r14
    rcx = t322;

    // 0x180b5ee0f: mov rbx, rcx
    rbx = v7309;

    // 0x180b5ee24: mov r11, r13
    r11 = v7076;

    // 0x180b5ee27: xor r11, r10
    r11 = t323;

    // 0x180b5ee2a: imul r11, r10
    r11 = t324;

    // 0x180b5ee2e: mov rcx, r11
    rcx = v7351;

    // 0x180b5ee31: shr rcx, 0x3c
    rcx = t325;

    // 0x180b5ee35: mov r14, r11
    r14 = v7351;

    // 0x180b5ee38: shr r14, 0x20
    r14 = t326;

    // 0x180b5ee3c: shr r14, cl
    r14 = t327;

    // 0x180b5ee3f: xor r14, r11
    r14 = t328;

    // 0x180b5ee42: imul r14, r10
    r14 = t329;

    // 0x180b5ee46: xor r14, r8
    r14 = t330;

    // 0x180b5ee53: xor rcx, r14
    rcx = t331;

    // 0x180b5ee56: mov r14, rcx
    r14 = v7400;

    // 0x180b5ee5d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6542;

    // 0x180b5ee61: mov eax, dword ptr [rbp - 0x20]
    rax = t332;

    // 0x180b5ee64: and ecx, eax
    rcx = t333;

    // 0x180b5ee77: sub r10, rdi
    r10 = t334;

    // 0x180b5ee7a: add r10, 0x22910
    r10 = t335;

    // 0x180b5ee81: imul r10, rcx
    r10 = t336;

    // 0x180b5ee85: mov rcx, rbx
    rcx = v7316;

    // 0x180b5ee88: or rcx, rdx
    rcx = t337;

    // 0x180b5ee8e: or rcx, r14
    rcx = t338;

    // 0x180b5ee91: sete r11b
    r11 = t339;

    // 0x180b5ee95: mov r15, r11
    r15 = v7489;

    // 0x180b5eea2: xor r13, r11
    r13 = t340;

    // 0x180b5eea5: imul r13, r11
    r13 = t341;

    // 0x180b5eea9: mov rcx, r13
    rcx = v7502;

    // 0x180b5eeac: shr rcx, 0x3c
    rcx = t342;

    // 0x180b5eeb0: mov r14, r13
    r14 = v7502;

    // 0x180b5eeb3: shr r14, 0x20
    r14 = t343;

    // 0x180b5eeb7: shr r14, cl
    r14 = t344;

    // 0x180b5eeba: mov rcx, qword ptr [r12]
    rcx = v6458;

    // 0x180b5eece: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5207;

    // 0x180b5eeda: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5167;

    // 0x180b5eee6: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v5282;

    // 0x180b5eeee: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5315;

    // 0x180b5eefa: mov rcx, qword ptr [r12 + 0x190]
    rcx = v5183;

    // 0x180b5ef17: and r15d, eax
    r15 = t345;

    // 0x180b5ef1e: xor r14, r13
    r14 = t346;

    // 0x180b5ef21: imul r14, r11
    r14 = t347;

    // 0x180b5ef25: xor r14, r8
    r14 = t348;

    // 0x180b5ef28: add r10, rdi
    r10 = t349;

    // 0x180b5ef2b: sub r14, r10
    r14 = t350;

    // 0x180b5ef38: add r9, r14
    r9 = t351;

    // 0x180b5ef3b: imul r9, r15
    r9 = t352;

    // 0x180b5ef3f: add r9, r10
    r9 = t353;

    // 0x180b5ef4c: mov r11, rbx
    r11 = v7583;

    // 0x180b5ef4f: mov rdi, rbx
    rdi = v7583;

    // 0x180b5ef52: xor rdi, rsi
    rdi = t354;

    // 0x180b5ef55: imul rdi, rsi
    rdi = t355;

    // 0x180b5ef59: mov rcx, rdi
    rcx = v7712;

    // 0x180b5ef5c: shr rcx, 0x3c
    rcx = t356;

    // 0x180b5ef60: mov rax, rdi
    rax = v7712;

    // 0x180b5ef63: shr rax, 0x20
    rax = t357;

    // 0x180b5ef67: shr rax, cl
    rax = t358;

    // 0x180b5ef6a: xor rax, rdi
    rax = t359;

    // 0x180b5ef77: mov r10, rbx
    r10 = v7583;

    // 0x180b5ef7a: xor r10, r8
    r10 = t360;

    // 0x180b5ef7d: imul r10, r8
    r10 = t361;

    // 0x180b5ef81: mov rcx, r10
    rcx = v7759;

    // 0x180b5ef84: shr rcx, 0x3c
    rcx = t362;

    // 0x180b5ef88: mov rdi, r10
    rdi = v7759;

    // 0x180b5ef8b: shr rdi, 0x20
    rdi = t363;

    // 0x180b5ef8f: shr rdi, cl
    rdi = t364;

    // 0x180b5ef92: imul rax, rsi
    rax = t365;

    // 0x180b5ef96: xor rdi, r10
    rdi = t366;

    // 0x180b5ef99: imul rdi, r8
    rdi = t367;

    // 0x180b5ef9d: xor rdi, rax
    rdi = t368;

    // 0x180b5efaa: mov r8, rbx
    r8 = v7583;

    // 0x180b5efad: xor r8, rsi
    r8 = t369;

    // 0x180b5efb0: imul r8, rsi
    r8 = t370;

    // 0x180b5efb4: mov rcx, r8
    rcx = v7821;

    // 0x180b5efb7: shr rcx, 0x3c
    rcx = t371;

    // 0x180b5efbb: mov r10, r8
    r10 = v7821;

    // 0x180b5efbe: shr r10, 0x20
    r10 = t372;

    // 0x180b5efc2: shr r10, cl
    r10 = t373;

    // 0x180b5efcf: xor rcx, rdi
    rcx = t374;

    // 0x180b5efd2: xor r10, r8
    r10 = t375;

    // 0x180b5efd5: imul r10, rsi
    r10 = t376;

    // 0x180b5efd9: xor r10, rax
    r10 = t377;

    // 0x180b5efe6: xor rsi, r10
    rsi = t378;

    // 0x180b5efe9: mov bl, byte ptr [rbp - 0x18]
    rbx = t379;

    // 0x180b5efec: mov edi, ebx
    rdi = t380;

    // 0x180b5efee: mov r14, qword ptr [rbp - 0x28]
    r14 = v6542;

    // 0x180b5eff2: and dil, r14b
    rdi = t381;

    // 0x180b5efff: sub r10, r9
    r10 = t382;

    // 0x180b5f002: movzx edi, dil
    rdi = t383;

    // 0x180b5f00d: imul r10, rdi
    r10 = t384;

    // 0x180b5f011: or rsi, rcx
    rsi = t385;

    // 0x180b5f014: sete sil
    rsi = t386;

    // 0x180b5f022: mov r8, r11
    r8 = v7701;

    // 0x180b5f025: mov r15, r11
    r15 = v7701;

    // 0x180b5f02c: xor r8, rdi
    r8 = t387;

    // 0x180b5f02f: imul r8, rdi
    r8 = t388;

    // 0x180b5f033: mov rcx, r8
    rcx = v7962;

    // 0x180b5f036: shr rcx, 0x3c
    rcx = t389;

    // 0x180b5f03a: mov r11, r8
    r11 = v7962;

    // 0x180b5f03d: shr r11, 0x20
    r11 = t390;

    // 0x180b5f041: shr r11, cl
    r11 = t391;

    // 0x180b5f044: xor r11, r8
    r11 = t392;

    // 0x180b5f047: imul r11, rdi
    r11 = t393;

    // 0x180b5f04b: and sil, bl
    rsi = t394;

    // 0x180b5f04e: xor r11, rax
    r11 = t395;

    // 0x180b5f060: sete dil
    rdi = t396;

    // 0x180b5f064: mov rdx, rdi
    rdx = v8033;

    // 0x180b5f071: mov r8, r15
    r8 = v7942;

    // 0x180b5f074: xor r8, rdi
    r8 = t397;

    // 0x180b5f077: imul r8, rdi
    r8 = t398;

    // 0x180b5f07b: mov rcx, r8
    rcx = v8048;

    // 0x180b5f07e: shr rcx, 0x3c
    rcx = t399;

    // 0x180b5f082: mov r11, r8
    r11 = v8048;

    // 0x180b5f085: shr r11, 0x20
    r11 = t400;

    // 0x180b5f089: shr r11, cl
    r11 = t401;

    // 0x180b5f08c: movzx ecx, sil
    rcx = t402;

    // 0x180b5f090: and edx, ecx
    rdx = t403;

    // 0x180b5f096: xor r11, r8
    r11 = t404;

    // 0x180b5f099: imul r11, rdi
    r11 = t405;

    // 0x180b5f09d: xor r11, rax
    r11 = t406;

    // 0x180b5f0a4: mov rax, r11
    rax = v8111;

    // 0x180b5f0a7: sub rax, r9
    rax = t407;

    // 0x180b5f0aa: sub rax, r10
    rax = t408;

    // 0x180b5f0b7: add r8, rax
    r8 = t409;

    // 0x180b5f0ba: imul r8, rdx
    r8 = t410;

    // 0x180b5f0cd: mov r15, r14
    r15 = v7891;

    // 0x180b5f0d0: seta bl
    rbx = t411;

    // 0x180b5f0dd: mov rax, qword ptr [rbp - 0x30]
    rax = v7585;

    // 0x180b5f0e1: mov r11, rax
    r11 = v8184;

    // 0x180b5f0e4: xor r11, rsi
    r11 = t412;

    // 0x180b5f0e7: imul r11, rsi
    r11 = t413;

    // 0x180b5f0eb: mov rcx, r11
    rcx = v8195;

    // 0x180b5f0ee: shr rcx, 0x3c
    rcx = t414;

    // 0x180b5f0f2: mov rdi, r11
    rdi = v8195;

    // 0x180b5f0f5: shr rdi, 0x20
    rdi = t415;

    // 0x180b5f0f9: shr rdi, cl
    rdi = t416;

    // 0x180b5f106: mov r14, qword ptr [rbp - 0x38]
    r14 = v7570;

    // 0x180b5f10a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6783;

    // 0x180b5f112: xor rdi, r11
    rdi = t417;

    // 0x180b5f115: imul rdi, rsi
    rdi = t418;

    // 0x180b5f123: mov rsi, rax
    rsi = v8184;

    // 0x180b5f126: mov r14, rax
    r14 = v8184;

    // 0x180b5f129: xor rsi, rdx
    rsi = t419;

    // 0x180b5f12c: imul rsi, rdx
    rsi = t420;

    // 0x180b5f130: mov rcx, rsi
    rcx = v8265;

    // 0x180b5f133: shr rcx, 0x3c
    rcx = t421;

    // 0x180b5f137: mov r13, rsi
    r13 = v8265;

    // 0x180b5f13a: shr r13, 0x20
    r13 = t422;

    // 0x180b5f13e: shr r13, cl
    r13 = t423;

    // 0x180b5f141: xor r13, rsi
    r13 = t424;

    // 0x180b5f144: imul r13, rdx
    r13 = t425;

    // 0x180b5f148: xor r13, rdi
    r13 = t426;

    // 0x180b5f155: xor r11, r13
    r11 = t427;

    // 0x180b5f162: mov rsi, rax
    rsi = v8184;

    // 0x180b5f165: xor rsi, rdx
    rsi = t428;

    // 0x180b5f168: imul rsi, rdx
    rsi = t429;

    // 0x180b5f16c: mov rcx, rsi
    rcx = v8332;

    // 0x180b5f16f: shr rcx, 0x3c
    rcx = t430;

    // 0x180b5f173: mov r13, rsi
    r13 = v8332;

    // 0x180b5f176: shr r13, 0x20
    r13 = t431;

    // 0x180b5f17a: shr r13, cl
    r13 = t432;

    // 0x180b5f17d: xor r13, rsi
    r13 = t433;

    // 0x180b5f180: imul r13, rdx
    r13 = t434;

    // 0x180b5f184: xor r13, rdi
    r13 = t435;

    // 0x180b5f191: xor rcx, r13
    rcx = t436;

    // 0x180b5f194: mov edx, r15d
    rdx = t437;

    // 0x180b5f197: and edx, ebx
    rdx = t438;

    // 0x180b5f199: movzx eax, dl
    rax = t439;

    // 0x180b5f1a0: lea rdx, [r10 + r8]
    rdx = t440;

    // 0x180b5f1a4: add rdx, r9
    rdx = t441;

    // 0x180b5f1b1: sub rsi, rdx
    rsi = t442;

    // 0x180b5f1b4: imul rsi, rax
    rsi = t443;

    // 0x180b5f1b8: or rcx, r11
    rcx = t444;

    // 0x180b5f1bb: sete r11b
    r11 = t445;

    // 0x180b5f1c9: mov rax, r14
    rax = v8256;

    // 0x180b5f1cc: xor rax, r13
    rax = t446;

    // 0x180b5f1cf: imul rax, r13
    rax = t447;

    // 0x180b5f1d3: mov rcx, rax
    rcx = v8458;

    // 0x180b5f1d6: shr rcx, 0x3c
    rcx = t448;

    // 0x180b5f1de: mov r12, rax
    r12 = v8458;

    // 0x180b5f1e1: shr r12, 0x20
    r12 = t449;

    // 0x180b5f1e5: shr r12, cl
    r12 = t450;

    // 0x180b5f1e8: xor r12, rax
    r12 = t451;

    // 0x180b5f1eb: imul r12, r13
    r12 = t452;

    // 0x180b5f1ef: and bl, r11b
    rbx = t453;

    // 0x180b5f1f2: xor r12, rdi
    r12 = t454;

    // 0x180b5f204: sete cl
    rcx = t455;

    // 0x180b5f207: mov r11, rcx
    r11 = v8540;

    // 0x180b5f20a: movzx eax, bl
    rax = t456;

    // 0x180b5f217: xor r14, rbx
    r14 = t457;

    // 0x180b5f21a: imul r14, rbx
    r14 = t458;

    // 0x180b5f21e: mov rcx, r14
    rcx = v8557;

    // 0x180b5f221: shr rcx, 0x3c
    rcx = t459;

    // 0x180b5f225: mov r12, r14
    r12 = v8557;

    // 0x180b5f228: shr r12, 0x20
    r12 = t460;

    // 0x180b5f22c: shr r12, cl
    r12 = t461;

    // 0x180b5f22f: and r11d, eax
    r11 = t462;

    // 0x180b5f232: xor r12, r14
    r12 = t463;

    // 0x180b5f235: imul r12, rbx
    r12 = t464;

    // 0x180b5f239: xor r12, rdi
    r12 = t465;

    // 0x180b5f23c: mov rax, r12
    rax = v8605;

    // 0x180b5f23f: sub rax, r9
    rax = t466;

    // 0x180b5f242: sub rax, r10
    rax = t467;

    // 0x180b5f245: sub rax, r8
    rax = t468;

    // 0x180b5f248: sub rax, rsi
    rax = t469;

    // 0x180b5f255: add rdi, rax
    rdi = t470;

    // 0x180b5f258: add rdx, qword ptr [rbp - 0x48]
    rdx = t471;

    // 0x180b5f25c: add rdx, rsi
    rdx = t472;

    // 0x180b5f269: add rax, rdx
    rax = t473;

    // 0x180b5f26c: imul rdi, r11
    rdi = t474;

    // 0x180b5f270: mov r10, r11
    r10 = v8587;

    // 0x180b5f273: add rax, rdi
    rax = t475;

    // 0x180b5f284: mov rdi, r15
    rdi = v8178;

    // 0x180b5f287: xor rax, r15
    rax = t476;

    // 0x180b5f28a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7076;

    // 0x180b5f28e: sub rsi, rax
    rsi = t477;

    // 0x180b5f29b: add rdx, rsi
    rdx = t478;

    // 0x180b5f29e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7400;

    // 0x180b5f2a2: or rcx, qword ptr [rbp - 0x78]
    rcx = t479;

    // 0x180b5f2a6: mov esi, edi
    rsi = t480;

    // 0x180b5f2a8: not sil
    rsi = t481;

    // 0x180b5f2ab: mov dil, byte ptr [rbp - 1]
    rdi = t482;

    // 0x180b5f2af: or sil, dil
    rsi = t483;

    // 0x180b5f2b2: or rcx, qword ptr [rbp - 0x80]
    rcx = t484;

    // 0x180b5f2b6: setne bl
    rbx = t485;

    // 0x180b5f2b9: mov r13, qword ptr [rbp - 0x20]
    r13 = v7625;

    // 0x180b5f2bd: or r13, qword ptr [rbp - 0xa0]
    r13 = t486;

    // 0x180b5f2ce: imul r8, r13
    r8 = t487;

    // 0x180b5f2dc: imul r13, rcx
    r13 = t488;

    // 0x180b5f2e0: or bl, dil
    rbx = t489;

    // 0x180b5f2e3: and bl, sil
    rbx = t490;

    // 0x180b5f2e6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7912;

    // 0x180b5f2ed: or rdi, qword ptr [rbp - 0x18]
    rdi = t491;

    // 0x180b5f2fb: add rsi, r13
    rsi = t492;

    // 0x180b5f2fe: imul rsi, rdi
    rsi = t493;

    // 0x180b5f302: mov r11, qword ptr [rbp - 0x58]
    r11 = v8401;

    // 0x180b5f306: or rdi, r11
    rdi = t494;

    // 0x180b5f309: movzx r9d, bl
    r9 = t495;

    // 0x180b5f30d: mov r15, r10
    r15 = v8686;

    // 0x180b5f310: or r9, r10
    r9 = t496;

    // 0x180b5f313: or r9, rdi
    r9 = t497;

    // 0x180b5f320: add rdi, rax
    rdi = t498;

    // 0x180b5f323: imul rdx, r9
    rdx = t499;

    // 0x180b5f327: add rdi, rdx
    rdi = t500;

    // 0x180b5f32a: mov rax, qword ptr [rbp - 0x10]
    rax = v8688;

    // 0x180b5f32e: mov r14, qword ptr [rbp - 0x50]
    r14 = v6435;

    // 0x180b5f339: mov rax, qword ptr [rbp - 0x38]
    rax = v7570;

    // 0x180b5f33d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7557;

    // 0x180b5f344: sub rax, rdx
    rax = t501;

    // 0x180b5f347: imul rax, r9
    rax = t502;

    // 0x180b5f34b: add rax, rdx
    rax = t503;

    // 0x180b5f34e: mov rdi, rax
    rdi = v8921;

    // 0x180b5f351: mov r10, qword ptr [rbp - 0x90]
    r10 = v7598;

    // 0x180b5f358: sub r10, rdx
    r10 = t504;

    // 0x180b5f35b: imul r10, r9
    r10 = t505;

    // 0x180b5f35f: add r10, rdx
    r10 = t506;

    // 0x180b5f362: mov rax, rdx
    rax = v8907;

    // 0x180b5f365: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7076;

    // 0x180b5f369: sub rax, rbx
    rax = t507;

    // 0x180b5f36c: imul rax, r9
    rax = t508;

    // 0x180b5f370: add rax, rbx
    rax = t509;

    // 0x180b5f388: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6542;

    // 0x180b5f38c: xor rax, rcx
    rax = t510;

    // 0x180b5f38f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7701;

    // 0x180b5f393: sub rdi, rax
    rdi = t511;

    // 0x180b5f3a0: add rdx, rdi
    rdx = t512;

    // 0x180b5f3ad: add rdi, rax
    rdi = t513;

    // 0x180b5f3b0: imul rdx, r9
    rdx = t514;

    // 0x180b5f3b4: add rdi, rdx
    rdi = t515;

    // 0x180b5f3be: mov rax, qword ptr [rbp - 0x30]
    rax = v7585;

    // 0x180b5f3c2: sub rax, rbx
    rax = t516;

    // 0x180b5f3c5: imul rax, r9
    rax = t517;

    // 0x180b5f3c9: add rax, rbx
    rax = t518;

    // 0x180b5f3e4: xor rax, rcx
    rax = t519;

    // 0x180b5f3f1: xor rdx, rcx
    rdx = t520;

    // 0x180b5f3f4: sub rdx, rax
    rdx = t521;

    // 0x180b5f401: add rdi, rdx
    rdi = t522;

    // 0x180b5f40e: add rdx, qword ptr [rbp - 0x60]
    rdx = t523;

    // 0x180b5f412: imul rdx, qword ptr [rbp - 0x18]
    rdx = t524;

    // 0x180b5f41d: sub r9, rdx
    r9 = t525;

    // 0x180b5f420: imul r9, r11
    r9 = t526;

    // 0x180b5f424: sub r12, rdx
    r12 = t527;

    // 0x180b5f427: sub r12, r9
    r12 = t528;

    // 0x180b5f434: add r10, r12
    r10 = t529;

    // 0x180b5f437: imul r10, r15
    r10 = t530;

    // 0x180b5f43b: or r15, r11
    r15 = t531;

    // 0x180b5f448: add rbx, rax
    rbx = t532;

    // 0x180b5f44b: imul rdi, r15
    rdi = t533;

    // 0x180b5f44f: add rbx, rdi
    rbx = t534;

    // 0x180b5f459: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7544;

    // 0x180b5f460: mov rax, qword ptr [rbp - 0x48]
    rax = v7531;

    // 0x180b5f464: add rax, rdi
    rax = t535;

    // 0x180b5f467: add rax, rdx
    rax = t536;

    // 0x180b5f46a: add rax, r9
    rax = t537;

    // 0x180b5f46d: mov rdx, rax
    rdx = v9261;

    // 0x180b5f47a: add rax, rdx
    rax = t538;

    // 0x180b5f47d: add rax, r10
    rax = t539;

    // 0x180b5f487: sub r13, rsi
    r13 = t540;

    // 0x180b5f494: add rax, r13
    rax = t541;

    // 0x180b5f497: imul rax, r15
    rax = t542;

    // 0x180b5f49b: add r8, rdi
    r8 = t543;

    // 0x180b5f49e: add r8, rsi
    r8 = t544;

    // 0x180b5f4a1: add r8, rax
    r8 = t545;

    // 0x180b5f4ae: add rax, r8
    rax = t546;

    // 0x180b5f4b1: add rax, qword ptr [rbp - 0x10]
    rax = t547;

    // 0x180b5f4b5: mov r12, r14
    r12 = v8881;

    // 0x180b5f4bf: pop rbp
    rbp = v5612;

    // 0x18039c23c: mov rsp, r12
    rsp = v9364;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8871;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8969;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8929;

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
    r9 = v9044;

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
    rax = v9077;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8945;

    // 0x18039c24c: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee5e = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t555;
    *(uint8_t*)0x7fff001fee7e = t556;
    *(uint8_t*)0x7fff001fee7d = t557;
    *(uint8_t*)0x7fff001fee7c = t558;
    *(uint8_t*)0x7fff001fee7b = t559;
    *(uint8_t*)0x7fff001fee7a = t560;
    *(uint8_t*)0x7fff001fee79 = t561;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t562;
    *(uint8_t*)0x7fff001fee26 = t563;
    *(uint8_t*)0x7fff001fee25 = t564;
    *(uint8_t*)0x7fff001fee24 = t565;
    *(uint8_t*)0x7fff001fee23 = t566;
    *(uint8_t*)0x7fff001fee22 = t567;
    *(uint8_t*)0x7fff001fee21 = t568;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t569;
    *(uint8_t*)0x7fff001feebe = t570;
    *(uint8_t*)0x7fff001feebd = t571;
    *(uint8_t*)0x7fff001feebc = t572;
    *(uint8_t*)0x7fff001feebb = t573;
    *(uint8_t*)0x7fff001feeba = t574;
    *(uint8_t*)0x7fff001feeb9 = t575;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t576;
    *(uint8_t*)0x7fff001feec6 = t577;
    *(uint8_t*)0x7fff001feec5 = t578;
    *(uint8_t*)0x7fff001feec4 = t579;
    *(uint8_t*)0x7fff001feec3 = t580;
    *(uint8_t*)0x7fff001feec2 = t581;
    *(uint8_t*)0x7fff001feec1 = t582;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t583;
    *(uint8_t*)0x7fff001feee6 = t584;
    *(uint8_t*)0x7fff001feee5 = t585;
    *(uint8_t*)0x7fff001feee4 = t586;
    *(uint8_t*)0x7fff001feee3 = t587;
    *(uint8_t*)0x7fff001feee2 = t588;
    *(uint8_t*)0x7fff001feee1 = t589;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t590;
    *(uint8_t*)0x7fff001feefe = t591;
    *(uint8_t*)0x7fff001feefd = t592;
    *(uint8_t*)0x7fff001feefc = t593;
    *(uint8_t*)0x7fff001feefb = t594;
    *(uint8_t*)0x7fff001feefa = t595;
    *(uint8_t*)0x7fff001feef9 = t596;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t597;
    *(uint8_t*)0x7fff001fef0e = t598;
    *(uint8_t*)0x7fff001fef0d = t599;
    *(uint8_t*)0x7fff001fef0c = t600;
    *(uint8_t*)0x7fff001fef0b = t601;
    *(uint8_t*)0x7fff001fef0a = t602;
    *(uint8_t*)0x7fff001fef09 = t603;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t604;
    *(uint8_t*)0x7fff001fef36 = t605;
    *(uint8_t*)0x7fff001fef35 = t606;
    *(uint8_t*)0x7fff001fef34 = t607;
    *(uint8_t*)0x7fff001fef33 = t608;
    *(uint8_t*)0x7fff001fef32 = t609;
    *(uint8_t*)0x7fff001fef31 = t610;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t618;
    *(uint8_t*)0x7fff001fef7e = t619;
    *(uint8_t*)0x7fff001fef7d = t620;
    *(uint8_t*)0x7fff001fef7c = t621;
    *(uint8_t*)0x7fff001fef7b = t622;
    *(uint8_t*)0x7fff001fef7a = t623;
    *(uint8_t*)0x7fff001fef79 = t624;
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
    *(uint8_t*)0x7fff001fefbf = t625;
    *(uint8_t*)0x7fff001fefbe = t626;
    *(uint8_t*)0x7fff001fefbd = t627;
    *(uint8_t*)0x7fff001fefbc = t628;
    *(uint8_t*)0x7fff001fefbb = t629;
    *(uint8_t*)0x7fff001fefba = t630;
    *(uint8_t*)0x7fff001fefb9 = t631;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803beb78: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18022acba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18022accb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b5eb54: push rbp
    *(uint8_t*)0x7fff001fee37 = t625;
    *(uint8_t*)0x7fff001fee36 = t626;
    *(uint8_t*)0x7fff001fee35 = t627;
    *(uint8_t*)0x7fff001fee34 = t628;
    *(uint8_t*)0x7fff001fee33 = t629;
    *(uint8_t*)0x7fff001fee32 = t630;
    *(uint8_t*)0x7fff001fee31 = t631;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b5eb86: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x2aa85a1e932d0bd2;

    // 0x180b5eba3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4d913c8e3e835124;

    // 0x180b5eba9: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180b5ebb6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4d913c8e3e835123;

    // 0x180b5ebf6: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180b5ec56: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3033;

    // 0x180b5ed5a: cmp r14, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x180b5ed61: and edi, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x180b5edf4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v3521;

    // 0x180b5ee12: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t641;
    *(uint8_t*)0x7fff001fedbe = t642;
    *(uint8_t*)0x7fff001fedbd = t643;
    *(uint8_t*)0x7fff001fedbc = t644;
    *(uint8_t*)0x7fff001fedbb = t645;
    *(uint8_t*)0x7fff001fedba = t646;
    *(uint8_t*)0x7fff001fedb9 = t647;
    *(uint64_t*)0x7fff001fedb8 = v3559;

    // 0x180b5ee20: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t648;
    *(uint8_t*)0x7fff001fedf6 = t649;
    *(uint8_t*)0x7fff001fedf5 = t650;
    *(uint8_t*)0x7fff001fedf4 = t651;
    *(uint8_t*)0x7fff001fedf3 = t652;
    *(uint8_t*)0x7fff001fedf2 = t653;
    *(uint8_t*)0x7fff001fedf1 = t654;
    *(uint64_t*)0x7fff001fedf0 = v3326;

    // 0x180b5ee59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t655;
    *(uint8_t*)0x7fff001fedce = t656;
    *(uint8_t*)0x7fff001fedcd = t657;
    *(uint8_t*)0x7fff001fedcc = t658;
    *(uint8_t*)0x7fff001fedcb = t659;
    *(uint8_t*)0x7fff001fedca = t660;
    *(uint8_t*)0x7fff001fedc9 = t661;
    *(uint64_t*)0x7fff001fedc8 = v3650;

    // 0x180b5ee66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3674;

    // 0x180b5eebe: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3779;

    // 0x180b5eec7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3792;

    // 0x180b5eed3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t662;
    *(uint8_t*)0x7fff001fed9e = t663;
    *(uint8_t*)0x7fff001fed9d = t664;
    *(uint8_t*)0x7fff001fed9c = t665;
    *(uint8_t*)0x7fff001fed9b = t666;
    *(uint8_t*)0x7fff001fed9a = t667;
    *(uint8_t*)0x7fff001fed99 = t668;
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x180b5eee2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t669;
    *(uint8_t*)0x7fff001fedfe = t670;
    *(uint8_t*)0x7fff001fedfd = t671;
    *(uint8_t*)0x7fff001fedfc = t672;
    *(uint8_t*)0x7fff001fedfb = t673;
    *(uint8_t*)0x7fff001fedfa = t674;
    *(uint8_t*)0x7fff001fedf9 = t675;
    *(uint64_t*)0x7fff001fedf8 = v3818;

    // 0x180b5eef6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3833;

    // 0x180b5ef02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3846;

    // 0x180b5ef13: mov qword ptr [rcx + rsi], r9
    *(uint64_t*)0x7fff001fed80 = v2946;

    // 0x180b5ef17: and r15d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x180b5ef1a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t677;
    *(uint8_t*)0x7fff001fee16 = t678;
    *(uint8_t*)0x7fff001fee15 = t679;
    *(uint8_t*)0x7fff001fee14 = t680;
    *(uint8_t*)0x7fff001fee13 = t681;
    *(uint8_t*)0x7fff001fee12 = t682;
    *(uint8_t*)0x7fff001fee11 = t683;
    *(uint64_t*)0x7fff001fee10 = v3873;

    // 0x180b5efec: mov edi, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x180b5f006: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4158;

    // 0x180b5f028: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t685;
    *(uint8_t*)0x7fff001fedc6 = t686;
    *(uint8_t*)0x7fff001fedc5 = t687;
    *(uint8_t*)0x7fff001fedc4 = t688;
    *(uint8_t*)0x7fff001fedc3 = t689;
    *(uint8_t*)0x7fff001fedc2 = t690;
    *(uint8_t*)0x7fff001fedc1 = t691;
    *(uint64_t*)0x7fff001fedc0 = v3949;

    // 0x180b5f05d: cmp r11, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x180b5f08c: movzx ecx, sil
    *(bytes<0>*)<sym> = t693;
    *(bytes<0>*)<sym> = t694;

    // 0x180b5f090: and edx, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x180b5f092: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t696;
    *(uint8_t*)0x7fff001fee1e = t697;
    *(uint8_t*)0x7fff001fee1d = t698;
    *(uint8_t*)0x7fff001fee1c = t699;
    *(uint8_t*)0x7fff001fee1b = t700;
    *(uint8_t*)0x7fff001fee1a = t701;
    *(uint8_t*)0x7fff001fee19 = t702;
    *(uint64_t*)0x7fff001fee18 = v4328;

    // 0x180b5f0a0: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t703;
    *(uint8_t*)0x7fff001fedd6 = t704;
    *(uint8_t*)0x7fff001fedd5 = t705;
    *(uint8_t*)0x7fff001fedd4 = t706;
    *(uint8_t*)0x7fff001fedd3 = t707;
    *(uint8_t*)0x7fff001fedd2 = t708;
    *(uint8_t*)0x7fff001fedd1 = t709;
    *(uint64_t*)0x7fff001fedd0 = v4357;

    // 0x180b5f0ca: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1b6ed5a7024885b6;

    // 0x180b5f10e: mov qword ptr [rcx + rdx], r14
    *(uint8_t*)0x7fff001fed87 = t710;
    *(uint8_t*)0x7fff001fed86 = t711;
    *(uint8_t*)0x7fff001fed85 = t712;
    *(uint8_t*)0x7fff001fed84 = t713;
    *(uint8_t*)0x7fff001fed83 = t714;
    *(uint8_t*)0x7fff001fed82 = t715;
    *(uint8_t*)0x7fff001fed81 = t716;
    *(uint64_t*)0x7fff001fed80 = v4472;

    // 0x180b5f19c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4643;

    // 0x180b5f1da: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180b5f201: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdcbf1ca598e8eded;

    // 0x180b5f276: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t717;
    *(uint8_t*)0x7fff001fee26 = t718;
    *(uint8_t*)0x7fff001fee25 = t719;
    *(uint8_t*)0x7fff001fee24 = t720;
    *(uint8_t*)0x7fff001fee23 = t721;
    *(uint8_t*)0x7fff001fee22 = t722;
    *(uint8_t*)0x7fff001fee21 = t723;
    *(uint64_t*)0x7fff001fee20 = v4927;

    // 0x180b5f309: movzx r9d, bl
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x180b5f332: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t726;
    *(uint8_t*)0x7fff001fee46 = t727;
    *(uint8_t*)0x7fff001fee45 = t728;
    *(uint8_t*)0x7fff001fee44 = t729;
    *(uint8_t*)0x7fff001fee43 = t730;
    *(uint8_t*)0x7fff001fee42 = t731;
    *(uint8_t*)0x7fff001fee41 = t732;
    *(uint64_t*)0x7fff001fee40 = v5117;

    // 0x180b5f335: mov qword ptr [r14 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t733;
    *(uint8_t*)0x7fff001fee7e = t734;
    *(uint8_t*)0x7fff001fee7d = t735;
    *(uint8_t*)0x7fff001fee7c = t736;
    *(uint8_t*)0x7fff001fee7b = t737;
    *(uint8_t*)0x7fff001fee7a = t738;
    *(uint8_t*)0x7fff001fee79 = t739;
    *(uint64_t*)0x7fff001fee78 = v5109;

    // 0x180b5f373: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t740;
    *(uint8_t*)0x7fff001feebe = t741;
    *(uint8_t*)0x7fff001feebd = t742;
    *(uint8_t*)0x7fff001feebc = t743;
    *(uint8_t*)0x7fff001feebb = t744;
    *(uint8_t*)0x7fff001feeba = t745;
    *(uint8_t*)0x7fff001feeb9 = t746;
    *(uint64_t*)0x7fff001feeb8 = v5207;

    // 0x180b5f377: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t747;
    *(uint8_t*)0x7fff001feec6 = t748;
    *(uint8_t*)0x7fff001feec5 = t749;
    *(uint8_t*)0x7fff001feec4 = t750;
    *(uint8_t*)0x7fff001feec3 = t751;
    *(uint8_t*)0x7fff001feec2 = t752;
    *(uint8_t*)0x7fff001feec1 = t753;
    *(uint64_t*)0x7fff001feec0 = v5167;

    // 0x180b5f3b7: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t754;
    *(uint8_t*)0x7fff001fef0e = t755;
    *(uint8_t*)0x7fff001fef0d = t756;
    *(uint8_t*)0x7fff001fef0c = t757;
    *(uint8_t*)0x7fff001fef0b = t758;
    *(uint8_t*)0x7fff001fef0a = t759;
    *(uint8_t*)0x7fff001fef09 = t760;
    *(uint64_t*)0x7fff001fef08 = v5282;

    // 0x180b5f3cc: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t761;
    *(uint8_t*)0x7fff001fefb6 = t762;
    *(uint8_t*)0x7fff001fefb5 = t763;
    *(uint8_t*)0x7fff001fefb4 = t764;
    *(uint8_t*)0x7fff001fefb3 = t765;
    *(uint8_t*)0x7fff001fefb2 = t766;
    *(uint8_t*)0x7fff001fefb1 = t767;
    *(uint64_t*)0x7fff001fefb0 = v5315;

    // 0x180b5f3d3: mov qword ptr [r14 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = t768;
    *(uint8_t*)0x7fff001fefd6 = t769;
    *(uint8_t*)0x7fff001fefd5 = t770;
    *(uint8_t*)0x7fff001fefd4 = t771;
    *(uint8_t*)0x7fff001fefd3 = t772;
    *(uint8_t*)0x7fff001fefd2 = t773;
    *(uint8_t*)0x7fff001fefd1 = t774;
    *(uint64_t*)0x7fff001fefd0 = v5183;

    // 0x180b5f452: mov qword ptr [r14 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v5460;

    // 0x180b5f480: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t775;
    *(uint8_t*)0x7fff001fefe6 = t776;
    *(uint8_t*)0x7fff001fefe5 = t777;
    *(uint8_t*)0x7fff001fefe4 = t778;
    *(uint8_t*)0x7fff001fefe3 = t779;
    *(uint8_t*)0x7fff001fefe2 = t780;
    *(uint8_t*)0x7fff001fefe1 = t781;
    *(uint64_t*)0x7fff001fefe0 = v5519;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5616;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5469;
    *(uint8_t*)0x7fff001ff016 = v5470;
    *(uint8_t*)0x7fff001ff015 = v5471;
    *(uint8_t*)0x7fff001ff014 = v5472;
    *(uint8_t*)0x7fff001ff013 = v5473;
    *(uint8_t*)0x7fff001ff012 = v5474;
    *(uint8_t*)0x7fff001ff011 = v5475;
    *(uint8_t*)0x7fff001ff00f = v5335;
    *(uint8_t*)0x7fff001ff00e = v5336;
    *(uint8_t*)0x7fff001ff00d = v5337;
    *(uint8_t*)0x7fff001ff00c = v5338;
    *(uint8_t*)0x7fff001ff00b = v5339;
    *(uint8_t*)0x7fff001ff00a = v5340;
    *(uint8_t*)0x7fff001ff009 = v5341;
    *(uint128_t*)0x7fff001ff008 = v5642;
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
    *(bytes<0>*)<sym> = t783;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5324;
    *(uint8_t*)0x7fff001fefee = v5325;
    *(uint8_t*)0x7fff001fefed = v5326;
    *(uint8_t*)0x7fff001fefec = v5327;
    *(uint8_t*)0x7fff001fefeb = v5328;
    *(uint8_t*)0x7fff001fefea = v5329;
    *(uint8_t*)0x7fff001fefe9 = v5330;
    *(uint128_t*)0x7fff001fefe8 = v5703;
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
    *(bytes<0>*)<sym> = t784;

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
    *(uint128_t*)0x7fff001fefa8 = v5824;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t785;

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
    *(uint128_t*)0x7fff001fef98 = v5855;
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
    *(bytes<0>*)<sym> = t786;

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
    *(uint128_t*)0x7fff001fef68 = v5946;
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
    *(bytes<0>*)<sym> = t787;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5291;
    *(uint8_t*)0x7fff001fef46 = v5292;
    *(uint8_t*)0x7fff001fef45 = v5293;
    *(uint8_t*)0x7fff001fef44 = v5294;
    *(uint8_t*)0x7fff001fef43 = v5295;
    *(uint8_t*)0x7fff001fef42 = v5296;
    *(uint8_t*)0x7fff001fef41 = v5297;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6037;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t788;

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
    *(uint128_t*)0x7fff001fef28 = v6068;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t789;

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
    *(uint128_t*)0x7fff001fef18 = v6099;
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
    *(bytes<0>*)<sym> = t790;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5227;
    *(uint8_t*)0x7fff001feefe = v5228;
    *(uint8_t*)0x7fff001feefd = v5229;
    *(uint8_t*)0x7fff001feefc = v5230;
    *(uint8_t*)0x7fff001feefb = v5231;
    *(uint8_t*)0x7fff001feefa = v5232;
    *(uint8_t*)0x7fff001feef9 = v5233;
    *(uint128_t*)0x7fff001feef8 = v6160;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t791;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5216;
    *(uint8_t*)0x7fff001feef6 = v5217;
    *(uint8_t*)0x7fff001feef5 = v5218;
    *(uint8_t*)0x7fff001feef4 = v5219;
    *(uint8_t*)0x7fff001feef3 = v5220;
    *(uint8_t*)0x7fff001feef2 = v5221;
    *(uint8_t*)0x7fff001feef1 = v5222;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6191;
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
    *(bytes<0>*)<sym> = t792;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v5133;
    *(uint8_t*)0x7fff001feeb6 = v5134;
    *(uint8_t*)0x7fff001feeb5 = v5135;
    *(uint8_t*)0x7fff001feeb4 = v5136;
    *(uint8_t*)0x7fff001feeb3 = v5137;
    *(uint8_t*)0x7fff001feeb2 = v5138;
    *(uint8_t*)0x7fff001feeb1 = v5139;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6312;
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
    *(bytes<0>*)<sym> = t793;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5122;
    *(uint8_t*)0x7fff001fee7e = v5123;
    *(uint8_t*)0x7fff001fee7d = v5124;
    *(uint8_t*)0x7fff001fee7c = v5125;
    *(uint8_t*)0x7fff001fee7b = v5126;
    *(uint8_t*)0x7fff001fee7a = v5127;
    *(uint8_t*)0x7fff001fee79 = v5128;
    *(uint128_t*)0x7fff001fee78 = v6403;

    // 0x1810c56a2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t794;
    *(uint8_t*)0x7fff001fee7e = t795;
    *(uint8_t*)0x7fff001fee7d = t796;
    *(uint8_t*)0x7fff001fee7c = t797;
    *(uint8_t*)0x7fff001fee7b = t798;
    *(uint8_t*)0x7fff001fee7a = t799;
    *(uint8_t*)0x7fff001fee79 = t800;
    *(uint64_t*)0x7fff001fee78 = v6458;

    // 0x1810c56b3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t801;
    *(uint8_t*)0x7fff001ff016 = t802;
    *(uint8_t*)0x7fff001ff015 = t803;
    *(uint8_t*)0x7fff001ff014 = t804;
    *(uint8_t*)0x7fff001ff013 = t805;
    *(uint8_t*)0x7fff001ff012 = t806;
    *(uint8_t*)0x7fff001ff011 = t807;
    *(uint64_t*)0x7fff001ff010 = v6479;

    // 0x180b5eb54: push rbp
    *(uint8_t*)0x7fff001fee67 = t808;
    *(uint8_t*)0x7fff001fee66 = t809;
    *(uint8_t*)0x7fff001fee65 = t810;
    *(uint8_t*)0x7fff001fee64 = t811;
    *(uint8_t*)0x7fff001fee63 = t812;
    *(uint8_t*)0x7fff001fee62 = t813;
    *(uint8_t*)0x7fff001fee61 = t814;
    *(uint64_t*)0x7fff001fee60 = v5612;

    // 0x180b5eb86: cmp r11, rdx
    *(bytes<0>*)<sym> = t815;

    // 0x180b5eba3: cmp r11, rdx
    *(bytes<0>*)<sym> = t816;

    // 0x180b5eba9: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee40 = t817;

    // 0x180b5ebb6: cmp r11, rdx
    *(bytes<0>*)<sym> = t818;

    // 0x180b5ebbc: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee5f = t819;
    *(uint8_t*)0x7fff001fee5f = t819;

    // 0x180b5ebc1: movzx r8d, dl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x180b5ebf6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee3f = t822;
    *(uint8_t*)0x7fff001fee3e = t823;
    *(uint8_t*)0x7fff001fee3d = t824;
    *(uint8_t*)0x7fff001fee3c = t825;
    *(uint8_t*)0x7fff001fee3b = t826;
    *(uint8_t*)0x7fff001fee3a = t827;
    *(uint8_t*)0x7fff001fee39 = t828;
    *(uint64_t*)0x7fff001fee38 = v6542;

    // 0x180b5ec56: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t829;
    *(uint8_t*)0x7fff001fee56 = t830;
    *(uint8_t*)0x7fff001fee55 = t831;
    *(uint8_t*)0x7fff001fee54 = t832;
    *(uint8_t*)0x7fff001fee53 = t833;
    *(uint8_t*)0x7fff001fee52 = t834;
    *(uint8_t*)0x7fff001fee51 = t835;
    *(uint64_t*)0x7fff001fee50 = v6783;

    // 0x180b5ed5a: cmp r14, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x180b5ed61: and edi, ebx
    *(bytes<0>*)<sym> = t837;

    // 0x180b5edf4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fede7 = t838;
    *(uint8_t*)0x7fff001fede6 = t839;
    *(uint8_t*)0x7fff001fede5 = t840;
    *(uint8_t*)0x7fff001fede4 = t841;
    *(uint8_t*)0x7fff001fede3 = t842;
    *(uint8_t*)0x7fff001fede2 = t843;
    *(uint8_t*)0x7fff001fede1 = t844;
    *(uint64_t*)0x7fff001fede0 = v7271;

    // 0x180b5ee12: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t845;
    *(uint8_t*)0x7fff001fedee = t846;
    *(uint8_t*)0x7fff001feded = t847;
    *(uint8_t*)0x7fff001fedec = t848;
    *(uint8_t*)0x7fff001fedeb = t849;
    *(uint8_t*)0x7fff001fedea = t850;
    *(uint8_t*)0x7fff001fede9 = t851;
    *(uint64_t*)0x7fff001fede8 = v7309;

    // 0x180b5ee20: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fee27 = t852;
    *(uint8_t*)0x7fff001fee26 = t853;
    *(uint8_t*)0x7fff001fee25 = t854;
    *(uint8_t*)0x7fff001fee24 = t855;
    *(uint8_t*)0x7fff001fee23 = t856;
    *(uint8_t*)0x7fff001fee22 = t857;
    *(uint8_t*)0x7fff001fee21 = t858;
    *(uint64_t*)0x7fff001fee20 = v7076;

    // 0x180b5ee59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = t859;
    *(uint8_t*)0x7fff001fedfe = t860;
    *(uint8_t*)0x7fff001fedfd = t861;
    *(uint8_t*)0x7fff001fedfc = t862;
    *(uint8_t*)0x7fff001fedfb = t863;
    *(uint8_t*)0x7fff001fedfa = t864;
    *(uint8_t*)0x7fff001fedf9 = t865;
    *(uint64_t*)0x7fff001fedf8 = v7400;

    // 0x180b5ee61: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t817;

    // 0x180b5ee64: and ecx, eax
    *(bytes<0>*)<sym> = t866;

    // 0x180b5ee66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fedc7 = t867;
    *(uint8_t*)0x7fff001fedc6 = t868;
    *(uint8_t*)0x7fff001fedc5 = t869;
    *(uint8_t*)0x7fff001fedc4 = t870;
    *(uint8_t*)0x7fff001fedc3 = t871;
    *(uint8_t*)0x7fff001fedc2 = t872;
    *(uint8_t*)0x7fff001fedc1 = t873;
    *(uint64_t*)0x7fff001fedc0 = v7426;

    // 0x180b5eebe: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t874;
    *(uint8_t*)0x7fff001fee1e = t875;
    *(uint8_t*)0x7fff001fee1d = t876;
    *(uint8_t*)0x7fff001fee1c = t877;
    *(uint8_t*)0x7fff001fee1b = t878;
    *(uint8_t*)0x7fff001fee1a = t879;
    *(uint8_t*)0x7fff001fee19 = t880;
    *(uint64_t*)0x7fff001fee18 = v7531;

    // 0x180b5eec7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v7544;

    // 0x180b5eed3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedcf = t881;
    *(uint8_t*)0x7fff001fedce = t882;
    *(uint8_t*)0x7fff001fedcd = t883;
    *(uint8_t*)0x7fff001fedcc = t884;
    *(uint8_t*)0x7fff001fedcb = t885;
    *(uint8_t*)0x7fff001fedca = t886;
    *(uint8_t*)0x7fff001fedc9 = t887;
    *(uint64_t*)0x7fff001fedc8 = v7557;

    // 0x180b5eee2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee2f = t888;
    *(uint8_t*)0x7fff001fee2e = t889;
    *(uint8_t*)0x7fff001fee2d = t890;
    *(uint8_t*)0x7fff001fee2c = t891;
    *(uint8_t*)0x7fff001fee2b = t892;
    *(uint8_t*)0x7fff001fee2a = t893;
    *(uint8_t*)0x7fff001fee29 = t894;
    *(uint64_t*)0x7fff001fee28 = v7570;

    // 0x180b5eef6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = t895;
    *(uint8_t*)0x7fff001fee36 = t896;
    *(uint8_t*)0x7fff001fee35 = t897;
    *(uint8_t*)0x7fff001fee34 = t898;
    *(uint8_t*)0x7fff001fee33 = t899;
    *(uint8_t*)0x7fff001fee32 = t900;
    *(uint8_t*)0x7fff001fee31 = t901;
    *(uint64_t*)0x7fff001fee30 = v7585;

    // 0x180b5ef02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = t902;
    *(uint8_t*)0x7fff001fedd6 = t903;
    *(uint8_t*)0x7fff001fedd5 = t904;
    *(uint8_t*)0x7fff001fedd4 = t905;
    *(uint8_t*)0x7fff001fedd3 = t906;
    *(uint8_t*)0x7fff001fedd2 = t907;
    *(uint8_t*)0x7fff001fedd1 = t908;
    *(uint64_t*)0x7fff001fedd0 = v7598;

    // 0x180b5ef13: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001fedb7 = t909;
    *(uint8_t*)0x7fff001fedb6 = t910;
    *(uint8_t*)0x7fff001fedb5 = t911;
    *(uint8_t*)0x7fff001fedb4 = t912;
    *(uint8_t*)0x7fff001fedb3 = t913;
    *(uint8_t*)0x7fff001fedb2 = t914;
    *(uint8_t*)0x7fff001fedb1 = t915;
    *(uint64_t*)0x7fff001fedb0 = v6696;

    // 0x180b5ef17: and r15d, eax
    *(bytes<0>*)<sym> = t916;

    // 0x180b5ef1a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee47 = t917;
    *(uint8_t*)0x7fff001fee46 = t918;
    *(uint8_t*)0x7fff001fee45 = t919;
    *(uint8_t*)0x7fff001fee44 = t920;
    *(uint8_t*)0x7fff001fee43 = t921;
    *(uint8_t*)0x7fff001fee42 = t922;
    *(uint8_t*)0x7fff001fee41 = t923;
    *(uint64_t*)0x7fff001fee40 = v7625;

    // 0x180b5efec: mov edi, ebx
    *(bytes<0>*)<sym> = t924;

    // 0x180b5f002: movzx edi, dil
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x180b5f006: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001feddf = t927;
    *(uint8_t*)0x7fff001fedde = t928;
    *(uint8_t*)0x7fff001feddd = t929;
    *(uint8_t*)0x7fff001feddc = t930;
    *(uint8_t*)0x7fff001feddb = t931;
    *(uint8_t*)0x7fff001fedda = t932;
    *(uint8_t*)0x7fff001fedd9 = t933;
    *(uint64_t*)0x7fff001fedd8 = v7912;

    // 0x180b5f028: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedf7 = t934;
    *(uint8_t*)0x7fff001fedf6 = t935;
    *(uint8_t*)0x7fff001fedf5 = t936;
    *(uint8_t*)0x7fff001fedf4 = t937;
    *(uint8_t*)0x7fff001fedf3 = t938;
    *(uint8_t*)0x7fff001fedf2 = t939;
    *(uint8_t*)0x7fff001fedf1 = t940;
    *(uint64_t*)0x7fff001fedf0 = v7701;

    // 0x180b5f05d: cmp r11, rcx
    *(bytes<0>*)<sym> = t941;

    // 0x180b5f08c: movzx ecx, sil
    *(bytes<0>*)<sym> = t942;
    *(bytes<0>*)<sym> = t943;

    // 0x180b5f090: and edx, ecx
    *(bytes<0>*)<sym> = t944;

    // 0x180b5f092: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t945;
    *(uint8_t*)0x7fff001fee4e = t946;
    *(uint8_t*)0x7fff001fee4d = t947;
    *(uint8_t*)0x7fff001fee4c = t948;
    *(uint8_t*)0x7fff001fee4b = t949;
    *(uint8_t*)0x7fff001fee4a = t950;
    *(uint8_t*)0x7fff001fee49 = t951;
    *(uint64_t*)0x7fff001fee48 = v8082;

    // 0x180b5f0a0: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee07 = t952;
    *(uint8_t*)0x7fff001fee06 = t953;
    *(uint8_t*)0x7fff001fee05 = t954;
    *(uint8_t*)0x7fff001fee04 = t955;
    *(uint8_t*)0x7fff001fee03 = t956;
    *(uint8_t*)0x7fff001fee02 = t957;
    *(uint8_t*)0x7fff001fee01 = t958;
    *(uint64_t*)0x7fff001fee00 = v8111;

    // 0x180b5f0ca: cmp r14, rax
    *(bytes<0>*)<sym> = t959;

    // 0x180b5f10e: mov qword ptr [rcx + rdx], r14
    *(uint8_t*)0x7fff001fedb7 = t960;
    *(uint8_t*)0x7fff001fedb6 = t961;
    *(uint8_t*)0x7fff001fedb5 = t962;
    *(uint8_t*)0x7fff001fedb4 = t963;
    *(uint8_t*)0x7fff001fedb3 = t964;
    *(uint8_t*)0x7fff001fedb2 = t965;
    *(uint8_t*)0x7fff001fedb1 = t966;
    *(uint64_t*)0x7fff001fedb0 = v8226;

    // 0x180b5f194: mov edx, r15d
    *(bytes<0>*)<sym> = t967;

    // 0x180b5f197: and edx, ebx
    *(bytes<0>*)<sym> = t968;

    // 0x180b5f199: movzx eax, dl
    *(bytes<0>*)<sym> = t969;
    *(bytes<0>*)<sym> = t970;

    // 0x180b5f19c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee0f = t971;
    *(uint8_t*)0x7fff001fee0e = t972;
    *(uint8_t*)0x7fff001fee0d = t973;
    *(uint8_t*)0x7fff001fee0c = t974;
    *(uint8_t*)0x7fff001fee0b = t975;
    *(uint8_t*)0x7fff001fee0a = t976;
    *(uint8_t*)0x7fff001fee09 = t977;
    *(uint64_t*)0x7fff001fee08 = v8401;

    // 0x180b5f1da: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v6435;

    // 0x180b5f201: cmp r12, rax
    *(bytes<0>*)<sym> = t978;

    // 0x180b5f20a: movzx eax, bl
    *(bytes<0>*)<sym> = t979;
    *(bytes<0>*)<sym> = t980;

    // 0x180b5f22f: and r11d, eax
    *(bytes<0>*)<sym> = t981;

    // 0x180b5f276: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t982;
    *(uint8_t*)0x7fff001fee56 = t983;
    *(uint8_t*)0x7fff001fee55 = t984;
    *(uint8_t*)0x7fff001fee54 = t985;
    *(uint8_t*)0x7fff001fee53 = t986;
    *(uint8_t*)0x7fff001fee52 = t987;
    *(uint8_t*)0x7fff001fee51 = t988;
    *(uint64_t*)0x7fff001fee50 = v8688;

    // 0x180b5f2a6: mov esi, edi
    *(bytes<0>*)<sym> = t989;

    // 0x180b5f309: movzx r9d, bl
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t991;

    // 0x180b5f332: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee7f = t992;
    *(uint8_t*)0x7fff001fee7e = t993;
    *(uint8_t*)0x7fff001fee7d = t994;
    *(uint8_t*)0x7fff001fee7c = t995;
    *(uint8_t*)0x7fff001fee7b = t996;
    *(uint8_t*)0x7fff001fee7a = t997;
    *(uint8_t*)0x7fff001fee79 = t998;
    *(uint64_t*)0x7fff001fee78 = v8879;

    // 0x180b5f335: mov qword ptr [r14 + 0x38], rdi
    *(uint8_t*)0x7fff001feeb7 = t999;
    *(uint8_t*)0x7fff001feeb6 = t1000;
    *(uint8_t*)0x7fff001feeb5 = t1001;
    *(uint8_t*)0x7fff001feeb4 = t1002;
    *(uint8_t*)0x7fff001feeb3 = t1003;
    *(uint8_t*)0x7fff001feeb2 = t1004;
    *(uint8_t*)0x7fff001feeb1 = t1005;
    *(uint64_t*)0x7fff001feeb0 = v8871;

    // 0x180b5f373: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feef7 = t1006;
    *(uint8_t*)0x7fff001feef6 = t1007;
    *(uint8_t*)0x7fff001feef5 = t1008;
    *(uint8_t*)0x7fff001feef4 = t1009;
    *(uint8_t*)0x7fff001feef3 = t1010;
    *(uint8_t*)0x7fff001feef2 = t1011;
    *(uint8_t*)0x7fff001feef1 = t1012;
    *(uint64_t*)0x7fff001feef0 = v8969;

    // 0x180b5f377: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feeff = t1013;
    *(uint8_t*)0x7fff001feefe = t1014;
    *(uint8_t*)0x7fff001feefd = t1015;
    *(uint8_t*)0x7fff001feefc = t1016;
    *(uint8_t*)0x7fff001feefb = t1017;
    *(uint8_t*)0x7fff001feefa = t1018;
    *(uint8_t*)0x7fff001feef9 = t1019;
    *(uint64_t*)0x7fff001feef8 = v8929;

    // 0x180b5f3b7: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef47 = t1020;
    *(uint8_t*)0x7fff001fef46 = t1021;
    *(uint8_t*)0x7fff001fef45 = t1022;
    *(uint8_t*)0x7fff001fef44 = t1023;
    *(uint8_t*)0x7fff001fef43 = t1024;
    *(uint8_t*)0x7fff001fef42 = t1025;
    *(uint8_t*)0x7fff001fef41 = t1026;
    *(uint64_t*)0x7fff001fef40 = v9044;

    // 0x180b5f3cc: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefef = t1027;
    *(uint8_t*)0x7fff001fefee = t1028;
    *(uint8_t*)0x7fff001fefed = t1029;
    *(uint8_t*)0x7fff001fefec = t1030;
    *(uint8_t*)0x7fff001fefeb = t1031;
    *(uint8_t*)0x7fff001fefea = t1032;
    *(uint8_t*)0x7fff001fefe9 = t1033;
    *(uint64_t*)0x7fff001fefe8 = v9077;

    // 0x180b5f3d3: mov qword ptr [r14 + 0x190], r10
    *(uint8_t*)0x7fff001ff00f = t1034;
    *(uint8_t*)0x7fff001ff00e = t1035;
    *(uint8_t*)0x7fff001ff00d = t1036;
    *(uint8_t*)0x7fff001ff00c = t1037;
    *(uint8_t*)0x7fff001ff00b = t1038;
    *(uint8_t*)0x7fff001ff00a = t1039;
    *(uint8_t*)0x7fff001ff009 = t1040;
    *(uint64_t*)0x7fff001ff008 = v8945;

    // 0x180b5f452: mov qword ptr [r14 + 0x198], rbx
    *(uint8_t*)0x7fff001ff017 = t1041;
    *(uint8_t*)0x7fff001ff016 = t1042;
    *(uint8_t*)0x7fff001ff015 = t1043;
    *(uint8_t*)0x7fff001ff014 = t1044;
    *(uint8_t*)0x7fff001ff013 = t1045;
    *(uint8_t*)0x7fff001ff012 = t1046;
    *(uint8_t*)0x7fff001ff011 = t1047;
    *(uint64_t*)0x7fff001ff010 = v9222;

    // 0x180b5f480: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t1048;
    *(uint8_t*)0x7fff001ff01e = t1049;
    *(uint8_t*)0x7fff001ff01d = t1050;
    *(uint8_t*)0x7fff001ff01c = t1051;
    *(uint8_t*)0x7fff001ff01b = t1052;
    *(uint8_t*)0x7fff001ff01a = t1053;
    *(uint8_t*)0x7fff001ff019 = t1054;
    *(uint64_t*)0x7fff001ff018 = v9281;

    // 0x18039c23f: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x39;
    *(uint8_t*)0x7fff001fee71 = 0xc2;
    *(uint64_t*)0x7fff001fee70 = 0x18039c244;
```

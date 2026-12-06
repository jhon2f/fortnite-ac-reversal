# Devirtualized pseudocode — chain driver_140410f65

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410f65` |
| seed | `0xd942908e2b01c23a` |
| insns_emulated | `3861` |
| expected_insns | `1192` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1132 |
| raw mem_writes | 6504 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1016 |
| constant-only writes after fold  | 1016 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 520 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x10
   rdx = 0x7fff001ff318
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1460
```

## CSE common sub-expressions

```
    t1 = (v2844 * v2805)
    t2 = concat(0x0, extract<7:0>(v2792))
    t3 = zext<?>(v2860)
    t4 = zext<?>(v2863)
    t5 = zext<?>(v2871)
    t6 = zext<?>(v2874)
    t7 = zext<?>(v2882)
    t8 = (v2883 | v2875)
    t9 = zext<?>(v2909)
   t10 = (v2914 ^ v2912)
   t11 = (v2918 * v2912)
   t12 = (v2929 >> 0x3c)
   t13 = (v2938 >> 0x20)
   t14 = (v2940 >> (zext<64>(extract<7:0>(v2931)) & 0x3f))
   t15 = (v2947 ^ v2925)
   t16 = (v2965 ^ v2963)
   t17 = (v2969 * v2963)
   t18 = (v2980 >> 0x3c)
   t19 = (v2989 >> 0x20)
   t20 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
   t21 = (v2961 * v2912)
   t22 = (v2998 ^ v2976)
   t23 = (v3009 * v2963)
   t24 = (v3016 ^ v3005)
   t25 = (v3027 ^ v3020)
   t26 = (v3038 ^ v3036)
   t27 = (v3053 * v3036)
   t28 = (v3064 >> 0x3c)
   t29 = (v3073 >> 0x20)
   t30 = (v3075 >> (zext<64>(extract<7:0>(v3066)) & 0x3f))
   t31 = (v3084 ^ v3060)
   t32 = (v3091 * v3036)
   t33 = (v3111 ^ v3005)
   t34 = (v3135 ^ v3115)
   t35 = (v3137 | v3029)
   t36 = concat(0x0, ((v3196 == 1) ? 0x1 : 0x0))
   t37 = (v3202 ^ v3200)
   t38 = (v3204 * v3200)
   t39 = (v3215 >> 0x3c)
   t40 = (v3224 >> 0x20)
   t41 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t42 = (v3233 ^ v3211)
   t43 = (v3240 * v3200)
   t44 = (v3247 ^ v3122)
   t45 = concat(0x0, ((v3266 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3272)
   t47 = (v3295 ^ v3293)
   t48 = (v3297 * v3293)
   t49 = (v3308 >> 0x3c)
   t50 = (v3317 >> 0x20)
   t51 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
   t52 = (v3335 ^ v3333)
   t53 = (v3337 * v3333)
   t54 = (v3348 >> 0x3c)
   t55 = (v3357 >> 0x20)
   t56 = (v3359 >> (zext<64>(extract<7:0>(v3350)) & 0x3f))
   t57 = (v3326 ^ v3304)
   t58 = (v3373 * v3293)
   t59 = (v3366 ^ v3344)
   t60 = (v3384 * v3333)
   t61 = (v3391 ^ v3380)
   t62 = (v3402 ^ v3395)
   t63 = (v3413 ^ v3411)
   t64 = (v3415 * v3411)
   t65 = (v3426 >> 0x3c)
   t66 = (v3435 >> 0x20)
   t67 = (v3437 >> (zext<64>(extract<7:0>(v3428)) & 0x3f))
   t68 = (v3444 ^ v3422)
   t69 = (v3451 * v3411)
   t70 = (v3458 ^ v3380)
   t71 = (v3469 ^ v3462)
   t72 = (v3480 ^ v3478)
   t73 = (v3482 * v3478)
   t74 = (v3493 >> 0x3c)
   t75 = (v3502 >> 0x20)
   t76 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t77 = (v3471 | v3404)
   t78 = (v3511 ^ v3489)
   t79 = (v3525 * v3478)
   t80 = (v3532 ^ v3380)
   t81 = (v3543 ^ v3536)
   t82 = (v3552 | v3554)
   t83 = (v3556 * v3563)
   t84 = (v3545 | v3518)
   t85 = concat(extract<63:8>(v3536), ((v3574 == 0) ? 0x1 : 0x0))
   t86 = (v3578 >> 0x26)
   t87 = (v3602 & v3600)
   t88 = (v3622 + v3291)
   t89 = (v3624 & v3600)
   t90 = zext<?>(v3658)
   t91 = zext<?>(v3661)
   t92 = zext<?>(v3670)
   t93 = zext<?>(v3678)
   t94 = (v3291 >> 0x3f)
   t95 = zext<?>(v3693)
   t96 = concat(extract<63:8>(v3694), (extract<7:0>(v3686) ^ extract<7:0>(v3678)))
   t97 = concat(extract<63:8>(v3694), ((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)))
   t98 = concat(extract<63:8>(v3694), (((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678)))
   t99 = concat(extract<63:8>(v3694), ~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))))
  t100 = concat(extract<63:8>(v3694), (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0)))
  t101 = zext<?>(v3726)
  t102 = concat(extract<63:8>(v3727), (extract<7:0>(v3686) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0))))
  t103 = concat(extract<63:8>(v3727), ((extract<7:0>(v3686) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3686)))
  t104 = concat(extract<63:8>(v3727), (((extract<7:0>(v3686) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3686)) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0))))
  t105 = (v3563 * v3554)
  t106 = (v3750 - v3565)
  t107 = zext<?>(v3763)
  t108 = (v3754 * v3764)
  t109 = (v3834 - v3565)
  t110 = (v3850 + v3565)
  t111 = (v3842 - v3777)
  t112 = (v3858 + v3777)
  t113 = (v3874 + v3882)
  t114 = (v3898 ^ v3896)
  t115 = (v3902 * v3896)
  t116 = (v3913 >> 0x3c)
  t117 = (v3922 >> 0x20)
  t118 = (v3924 >> (zext<64>(extract<7:0>(v3915)) & 0x3f))
  t119 = (v3931 ^ v3909)
  t120 = (v3949 ^ v3947)
  t121 = (v3951 * v3947)
  t122 = (v3962 >> 0x3c)
  t123 = (v3971 >> 0x20)
  t124 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
  t125 = (v3945 * v3896)
  t126 = (v3980 ^ v3958)
  t127 = (v3991 * v3947)
  t128 = (v3998 ^ v3987)
  t129 = (v4022 ^ v4009)
  t130 = (v4024 * v4009)
  t131 = (v4035 >> 0x3c)
  t132 = (v4044 >> 0x20)
  t133 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
  t134 = (v4060 ^ v4002)
  t135 = (v4053 ^ v4031)
  t136 = (v4069 * v4009)
  t137 = (v4076 ^ v3987)
  t138 = (v4098 ^ v4080)
  t139 = (v4100 | v4062)
  t140 = (v4116 ^ v4114)
  t141 = (v4118 * v4114)
  t142 = (v4129 >> 0x3c)
  t143 = (v4138 >> 0x20)
  t144 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
  t145 = (v4147 ^ v4125)
  t146 = (v4154 * v4114)
  t147 = (v4161 ^ v3987)
  t148 = (v4172 ^ v4165)
  t149 = (v4174 | v4107)
  t150 = concat(0x0, ((v4206 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v4212)
  t152 = (v4244 | v4231)
  t153 = (v4264 * v4246)
  t154 = (v4270 + v4266)
  t155 = concat(extract<63:8>(v4554), ~(extract<7:0>(v4554)))
  t156 = concat(extract<63:8>(v4565), ~(extract<7:0>(v4565)))
  t157 = concat(extract<63:8>(v4565), (~(extract<7:0>(v4565)) & ~(extract<7:0>(v4554))))
  t158 = concat(extract<63:8>(v4576), ~(v2908))
  t159 = concat(extract<63:8>(v4576), (~(v2908) & (~(extract<7:0>(v4565)) & ~(extract<7:0>(v4554)))))
  t160 = zext<?>(v4617)
  t161 = zext<?>(v4620)
  t162 = zext<?>(v4807)
  t163 = zext<?>(v4815)
  t164 = (v4823 * v4608)
  t165 = (v4880 * v4873)
  t166 = (v4882 + v4608)
  t167 = (v4907 - v4825)
  t168 = (v4909 - v4589)
  t169 = (v4886 - v4825)
  t170 = (v4925 * v4933)
  t171 = (v4917 - v4935)
  t172 = (v4939 + v4947)
  t173 = (v4968 + v4825)
  t174 = (v4976 + v4935)
  t175 = (v5064 * v5056)
  t176 = (v5080 * v4873)
  t177 = (v5082 + v5056)
  t178 = (v5094 - v5066)
  t179 = (v5096 - v5035)
  t180 = (v5086 - v5066)
  t181 = (v5112 * v4933)
  t182 = (v5104 - v5120)
  t183 = (v5124 + v5054)
  t184 = (v5153 + v5066)
  t185 = (v5161 + v5120)
  t186 = (v5225 * v4873)
  t187 = (v4816 * v5207)
  t188 = (v5233 + v5207)
  t189 = (v5241 - v5237)
  t190 = (v5266 * v4933)
  t191 = (v5258 - v5237)
  t192 = (v5278 - v5274)
  t193 = (v5294 + v5286)
  t194 = (v5315 + v5237)
  t195 = (v5323 + v5274)
  t196 = (v5365 & v5350)
  t197 = (v5363 >> 0x1a)
  t198 = (v5390 & v5350)
  t199 = (v5516 >> 0x34)
  t200 = (v5502 & v5602)
  t201 = (v5640 >> 0x23)
  t202 = (v5483 >> 0x22)
  t203 = zext<?>(v5810)
  t204 = (v5504 & v5827)
  t205 = zext<?>(v5844)
  t206 = (v5845 << 0x23)
  t207 = (v5859 | v5829)
  t208 = (v5866 - v5884)
  t209 = (v5900 + v5892)
  t210 = (v5916 + v5910)
  t211 = (v6439 ^ v6437)
  t212 = (v6441 * v6437)
  t213 = (v6452 >> 0x3c)
  t214 = (v6461 >> 0x20)
  t215 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
  t216 = (v6470 ^ v6448)
  t217 = (v6477 * v6437)
  t218 = (v6484 ^ v3005)
  t219 = (v6534 * v6536)
  t220 = (v6495 - v6516)
  t221 = (v6542 - v6538)
  t222 = (v6558 + v6550)
  t223 = (v6512 + v6538)
  t224 = (v6429 - v6568)
  t225 = (v6560 * v3273)
  t226 = (v6538 + v6584)
  t227 = (v6526 - v6588)
  t228 = (v6598 * v6600)
  t229 = zext<?>(v6606)
  t230 = (v6576 - v6584)
  t231 = (v6625 - v6602)
  t232 = (v6633 * v6607)
  t233 = zext<?>(v6645)
  t234 = zext<?>(v6648)
  t235 = (v6602 + v6641)
  t236 = (v6590 - v6667)
  t237 = (v6677 * v6649)
  t238 = (v6669 - v6679)
  t239 = (v6691 + v6683)
  t240 = (v6703 ^ v6701)
  t241 = (v6705 * v6701)
  t242 = (v6716 >> 0x3c)
  t243 = (v6725 >> 0x20)
  t244 = (v6727 >> (zext<64>(extract<7:0>(v6718)) & 0x3f))
  t245 = (v6734 ^ v6712)
  t246 = (v6741 * v6701)
  t247 = (v6748 ^ v3987)
  t248 = (v6752 - v6516)
  t249 = (v6759 - v6538)
  t250 = (v6767 - v6584)
  t251 = (v6775 - v6602)
  t252 = (v6783 - v6641)
  t253 = (v6791 - v6679)
  t254 = (v6803 - v6799)
  t255 = (v6819 + v6811)
  t256 = (v6829 + v6588)
  t257 = (v6837 + v6667)
  t258 = (v6845 + v6679)
  t259 = (v6853 + v6799)
  t260 = (v6869 + v6861)
  t261 = (v6821 * v4213)
  t262 = (v6871 + v6879)
  t263 = (v5857 - v6904)
  t264 = (v6950 * v6906)
  t265 = (v6972 * v6904)
  t266 = (v6974 - v6968)
  t267 = (v6978 * v6986)
  t268 = (v6988 + v6968)
  t269 = (v6906 - v6992)
  t270 = (v6992 + v6904)
  t271 = -(v6992)
  t272 = (v7018 * v3764)
  t273 = (v7024 - v7020)
  t274 = (v7026 * v6607)
  t275 = (v7020 + v7034)
  t276 = (v7008 + v7038)
  t277 = (v7000 - v7038)
  t278 = (v7010 - v6904)
  t279 = (v7056 + v7066)
  t280 = (v7073 - v7020)
  t281 = (v7081 - v7034)
  t282 = (v7048 * v6649)
  t283 = (v7040 + v7097)
  t284 = (v7089 - v7097)
  t285 = (v7117 + v7109)
  t286 = (v7119 * v4246)
  t287 = (v7127 + v7101)
  t288 = (0x1 + v7163)
  t289 = (v7165 & v7167)
  t290 = zext<?>(v7186)
  t291 = zext<?>(v7189)
  t292 = (v7190 << 0x26)
  t293 = (v7198 | v7169)
  t294 = (v7212 * v7163)
  t295 = (v7214 - v7205)
  t296 = (v7232 * v7230)
  t297 = (v7262 ^ v7258)
  t298 = (v7264 * v7258)
  t299 = (v7275 >> 0x3c)
  t300 = (v7284 >> 0x20)
  t301 = (v7286 >> (zext<64>(extract<7:0>(v7277)) & 0x3f))
  t302 = (v7293 ^ v7271)
  t303 = (v7260 ^ v7307)
  t304 = (v7309 * v7307)
  t305 = (v7320 >> 0x3c)
  t306 = (v7329 >> 0x20)
  t307 = (v7331 >> (zext<64>(extract<7:0>(v7322)) & 0x3f))
  t308 = (v7300 * v7258)
  t309 = (v7338 ^ v7316)
  t310 = (v7349 * v7307)
  t311 = (v7356 ^ v7345)
  t312 = (v7367 ^ v7360)
  t313 = (v7376 + v7369)
  t314 = (v7378 + v7163)
  t315 = (v7386 & v7167)
  t316 = (v7250 + v7205)
  t317 = -(v7250)
  t318 = (v7405 * v7407)
  t319 = (v7395 + v7409)
  t320 = (v7378 >> 0x26)
  t321 = zext<?>(v7436)
  t322 = (v7437 << 0x26)
  t323 = (v7445 | v7388)
  t324 = (v7459 * v7452)
  t325 = (v7397 - v7205)
  t326 = (v7461 + v7465)
  t327 = (v7481 * v7163)
  t328 = (v7465 + v7163)
  t329 = (v7488 + v7465)
  t330 = (v7473 - v7409)
  t331 = (v7492 - v7409)
  t332 = (v7494 - v7409)
  t333 = (v7502 * v6986)
  t334 = (v7413 + v7526)
  t335 = (v7510 - v7526)
  t336 = (v7518 - v7526)
  t337 = (v7556 * v7558)
  t338 = (v7532 + v7560)
  t339 = (v7548 - v7560)
  t340 = (v7540 - v7560)
  t341 = (v7572 * v7588)
  t342 = (v7564 + v7590)
  t343 = (v7580 - v7590)
  t344 = (v7663 - v7645)
  t345 = (v7665 - v7636)
  t346 = (v7681 + v7673)
  t347 = concat(extract<63:8>(v7691), (v3762 ^ 0x1))
  t348 = zext<?>(v7725)
  t349 = zext<?>(v7733)
  t350 = zext<?>(v7742)
  t351 = zext<?>(v7745)
  t352 = zext<?>(v7753)
  t353 = zext<?>(v7761)
  t354 = zext<?>(v7769)
  t355 = (v7770 | v4246)
  t356 = (v7777 * v7683)
  t357 = (v6930 | v7407)
  t358 = (v7788 | v7714)
  t359 = (v7795 * v7802)
  t360 = (v7808 * v7804)
  t361 = (v7804 * v7814)
  t362 = (v7831 * v7802)
  t363 = (v7833 + v7810)
  t364 = (v7837 * v7530)
  t365 = (v7814 * v7802)
  t366 = (v7810 - v7845)
  t367 = (v7862 + v7868)
  t368 = (v7784 + v7655)
  t369 = (v7920 * v7866)
  t370 = (v7922 + v7868)
  t371 = (v7967 * v7957)
  t372 = -(v7969)
  t373 = (v7979 * v7860)
  t374 = (v7987 + v7969)
  t375 = (v7957 - v7991)
  t376 = -(v7991)
  t377 = (v8030 + v5866)
  t378 = (v8046 * v3764)
  t379 = (v8028 - v8048)
  t380 = (v8052 * v7588)
  t381 = (v8038 - v8048)
  t382 = (v8048 + v8060)
  t383 = (v8064 - v8060)
  t384 = (v8151 - v8158)
  t385 = (v7965 * v8160)
  t386 = (v8172 * v8158)
  t387 = (v8174 - v8168)
  t388 = (v8178 * v7860)
  t389 = (v8186 + v8168)
  t390 = (v8198 - v8190)
  t391 = (v8200 - v8158)
  t392 = (v8208 + v8120)
  t393 = (v8160 - v8190)
  t394 = (v8232 * v8234)
  t395 = (v8190 + v8236)
  t396 = -(v8240)
  t397 = (v8242 * v6607)
  t398 = (v8216 - v8236)
  t399 = (v8250 + v8236)
  t400 = (v8275 - v8250)
  t401 = (v8224 - v8262)
  t402 = (v8285 * v8293)
  t403 = (v8277 - v8295)
  t404 = (v8307 + v8299)
  t405 = (v7876 * v8234)
  t406 = (v7926 - v8317)
  t407 = (v8321 * v8329)
  t408 = (v7999 - v8072)
  t409 = (v8335 * v8293)
  t410 = (v8091 - v8343)
  t411 = (v8347 * v8329)
  t412 = (v8309 * v8329)
  t413 = (v8329 | v8293)
  t414 = (v8370 * v8363)
  t415 = (v8372 + v7594)
  t416 = (v8397 * v2805)
  t417 = (v8403 + v8399)
  t418 = (v8405 + v7845)
  t419 = (v8413 + v8317)
  t420 = (v8331 + v8421)
  t421 = (v8448 + v8072)
  t422 = (v8450 + v8343)
  t423 = (v8355 + v8458)
  t424 = (v8509 + v8190)
  t425 = (v8511 + v8262)
  t426 = (v8519 + v8295)
  t427 = (v8359 + v8527)
  t428 = (v8592 - v8556)
  t429 = (v8594 - v8588)
  t430 = (v8612 + v8610)
  t431 = (v8614 * v8646)
  t432 = -(v8648)
  t433 = (v8638 + v8648)
  t434 = (v8668 + v8660)
  t435 = (v8652 * v8678)
  t436 = (v8670 + v8680)
  t437 = (v8711 * v8703)
  t438 = (v8703 - v8713)
  t439 = (v8725 + v8717)
  t440 = (v8727 * v8646)
  t441 = (v8717 - v8735)
  t442 = (v8747 * v3764)
  t443 = (v8739 - v8749)
  t444 = (v8578 + v8753)
  t445 = (v8761 * v8678)
  t446 = (v8753 - v8769)
  t447 = (v8781 * v8773)
  t448 = (v8773 - v8783)
  t449 = (v8797 + v8787)
  t450 = (v8787 - v8807)
  t451 = (v8819 + v8811)
  t452 = (v8821 * v4213)
  t453 = (v8841 + v8713)
  t454 = (v8849 + v8735)
  t455 = (v8857 + v8749)
  t456 = (v8865 + v8769)
  t457 = (v8873 + v8795)
  t458 = (v8881 + v8807)
  t459 = (v8889 + v8829)
  t460 = (v8905 + v8897)
  t461 = (v8907 + v6883)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2054)
  t477 = extract<55:48>(v2054)
  t478 = extract<47:40>(v2054)
  t479 = extract<39:32>(v2054)
  t480 = extract<31:24>(v2054)
  t481 = extract<23:16>(v2054)
  t482 = extract<15:8>(v2054)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2056)
  t491 = extract<55:48>(v2056)
  t492 = extract<47:40>(v2056)
  t493 = extract<39:32>(v2056)
  t494 = extract<31:24>(v2056)
  t495 = extract<23:16>(v2056)
  t496 = extract<15:8>(v2056)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2053)
  t505 = extract<55:48>(v2053)
  t506 = extract<47:40>(v2053)
  t507 = extract<39:32>(v2053)
  t508 = extract<31:24>(v2053)
  t509 = extract<23:16>(v2053)
  t510 = extract<15:8>(v2053)
  t511 = extract<63:56>(v2055)
  t512 = extract<55:48>(v2055)
  t513 = extract<47:40>(v2055)
  t514 = extract<39:32>(v2055)
  t515 = extract<31:24>(v2055)
  t516 = extract<23:16>(v2055)
  t517 = extract<15:8>(v2055)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2403)
  t526 = extract<55:48>(v2403)
  t527 = extract<47:40>(v2403)
  t528 = extract<39:32>(v2403)
  t529 = extract<31:24>(v2403)
  t530 = extract<23:16>(v2403)
  t531 = extract<15:8>(v2403)
  t532 = extract<63:56>(v2059)
  t533 = extract<55:48>(v2059)
  t534 = extract<47:40>(v2059)
  t535 = extract<39:32>(v2059)
  t536 = extract<31:24>(v2059)
  t537 = extract<23:16>(v2059)
  t538 = extract<15:8>(v2059)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v2792)
  t547 = extract<55:48>(v2792)
  t548 = extract<47:40>(v2792)
  t549 = extract<39:32>(v2792)
  t550 = extract<31:24>(v2792)
  t551 = extract<23:16>(v2792)
  t552 = extract<15:8>(v2792)
  t553 = extract<63:56>(v2805)
  t554 = extract<55:48>(v2805)
  t555 = extract<47:40>(v2805)
  t556 = extract<39:32>(v2805)
  t557 = extract<31:24>(v2805)
  t558 = extract<23:16>(v2805)
  t559 = extract<15:8>(v2805)
  t560 = extract<63:56>(v2831)
  t561 = extract<55:48>(v2831)
  t562 = extract<47:40>(v2831)
  t563 = extract<39:32>(v2831)
  t564 = extract<31:24>(v2831)
  t565 = extract<23:16>(v2831)
  t566 = extract<15:8>(v2831)
  t567 = extract<7:0>(v2792)
  t568 = zext<?>(v2859)
  t569 = (v2860 | extract<31:0>(v2846))
  t570 = extract<31:0>(v2831)
  t571 = (v2871 & 0x1)
  t572 = (v2863 & 0x1)
  t573 = extract<63:56>(v2890)
  t574 = extract<55:48>(v2890)
  t575 = extract<47:40>(v2890)
  t576 = extract<39:32>(v2890)
  t577 = extract<31:24>(v2890)
  t578 = extract<23:16>(v2890)
  t579 = extract<15:8>(v2890)
  t580 = extract<7:0>(v2846)
  t581 = zext<?>(v2908)
  t582 = extract<63:56>(v2967)
  t583 = extract<55:48>(v2967)
  t584 = extract<47:40>(v2967)
  t585 = extract<39:32>(v2967)
  t586 = extract<31:24>(v2909)
  t587 = extract<23:16>(v2909)
  t588 = extract<15:8>(v2909)
  t589 = extract<63:56>(v3005)
  t590 = extract<55:48>(v3005)
  t591 = extract<47:40>(v3005)
  t592 = extract<39:32>(v3005)
  t593 = extract<31:24>(v3005)
  t594 = extract<23:16>(v3005)
  t595 = extract<15:8>(v3005)
  t596 = (v3251 - v3258)
  t597 = (extract<31:0>(v3270) & extract<31:0>(v3198))
  t598 = extract<63:56>(v3273)
  t599 = extract<55:48>(v3273)
  t600 = extract<47:40>(v3273)
  t601 = extract<39:32>(v3273)
  t602 = extract<31:24>(v3272)
  t603 = extract<23:16>(v3272)
  t604 = extract<15:8>(v3272)
  t605 = extract<63:56>(v3580)
  t606 = extract<55:48>(v3580)
  t607 = extract<47:40>(v3580)
  t608 = extract<39:32>(v3580)
  t609 = extract<31:24>(v3580)
  t610 = extract<23:16>(v3580)
  t611 = extract<15:8>(v3580)
  t612 = extract<63:56>(v3604)
  t613 = extract<55:48>(v3604)
  t614 = extract<47:40>(v3604)
  t615 = extract<39:32>(v3604)
  t616 = extract<31:24>(v3604)
  t617 = extract<23:16>(v3604)
  t618 = extract<15:8>(v3604)
  t619 = extract<63:56>(v3291)
  t620 = extract<55:48>(v3291)
  t621 = extract<47:40>(v3291)
  t622 = extract<39:32>(v3291)
  t623 = extract<31:24>(v3291)
  t624 = extract<23:16>(v3291)
  t625 = extract<15:8>(v3291)
  t626 = (v3643 - v3604)
  t627 = extract<31:0>(v3587)
  t628 = ((v3658 + 0xffffffff) + zext<?>(v3652))
  t629 = (v3661 >> 0x19)
  t630 = (v3670 & 0x1)
  t631 = extract<31:0>(v3686)
  t632 = (((extract<7:0>(v3686) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3686)) ^ (~((((extract<7:0>(v3686) ^ extract<7:0>(v3678)) & extract<7:0>(v3686)) ^ extract<7:0>(v3678))) & ((v3574 == 0) ? 0x1 : 0x0)))
  t633 = zext<?>(v3762)
  t634 = extract<63:56>(v3764)
  t635 = extract<55:48>(v3764)
  t636 = extract<47:40>(v3764)
  t637 = extract<39:32>(v3764)
  t638 = extract<31:24>(v3763)
  t639 = extract<23:16>(v3763)
  t640 = extract<15:8>(v3763)
  t641 = extract<63:56>(v3900)
  t642 = extract<55:48>(v3900)
  t643 = extract<47:40>(v3900)
  t644 = extract<39:32>(v3900)
  t645 = extract<31:24>(v3900)
  t646 = extract<23:16>(v3900)
  t647 = extract<15:8>(v3900)
  t648 = extract<63:56>(v3987)
  t649 = extract<55:48>(v3987)
  t650 = extract<47:40>(v3987)
  t651 = extract<39:32>(v3987)
  t652 = extract<31:24>(v3987)
  t653 = extract<23:16>(v3987)
  t654 = extract<15:8>(v3987)
  t655 = (extract<31:0>(v4210) & 0x1)
  t656 = extract<63:56>(v4213)
  t657 = extract<55:48>(v4213)
  t658 = extract<47:40>(v4213)
  t659 = extract<39:32>(v4213)
  t660 = extract<31:24>(v4212)
  t661 = extract<23:16>(v4212)
  t662 = extract<15:8>(v4212)
  t663 = extract<63:56>(v4246)
  t664 = extract<55:48>(v4246)
  t665 = extract<47:40>(v4246)
  t666 = extract<39:32>(v4246)
  t667 = extract<31:24>(v4246)
  t668 = extract<23:16>(v4246)
  t669 = extract<15:8>(v4246)
  t670 = extract<63:56>(v4321)
  t671 = extract<55:48>(v4321)
  t672 = extract<47:40>(v4321)
  t673 = extract<39:32>(v4321)
  t674 = extract<31:24>(v4321)
  t675 = extract<23:16>(v4321)
  t676 = extract<15:8>(v4321)
  t677 = extract<63:56>(v4334)
  t678 = extract<55:48>(v4334)
  t679 = extract<47:40>(v4334)
  t680 = extract<39:32>(v4334)
  t681 = extract<31:24>(v4334)
  t682 = extract<23:16>(v4334)
  t683 = extract<15:8>(v4334)
  t684 = extract<63:56>(v4347)
  t685 = extract<55:48>(v4347)
  t686 = extract<47:40>(v4347)
  t687 = extract<39:32>(v4347)
  t688 = extract<31:24>(v4347)
  t689 = extract<23:16>(v4347)
  t690 = extract<15:8>(v4347)
  t691 = (~(v2908) & (~(extract<7:0>(v4565)) & ~(extract<7:0>(v4554))))
  t692 = zext<?>(v4616)
  t693 = (v4617 & 0x1)
  t694 = extract<31:24>(v4620)
  t695 = extract<23:16>(v4620)
  t696 = extract<15:8>(v4620)
  t697 = extract<7:0>(v4620)
  t698 = (0x1 & v4620)
  t699 = (v4807 | v3272)
  t700 = extract<63:56>(v4949)
  t701 = extract<55:48>(v4949)
  t702 = extract<47:40>(v4949)
  t703 = extract<39:32>(v4949)
  t704 = extract<31:24>(v4949)
  t705 = extract<23:16>(v4949)
  t706 = extract<15:8>(v4949)
  t707 = extract<63:56>(v4984)
  t708 = extract<55:48>(v4984)
  t709 = extract<47:40>(v4984)
  t710 = extract<39:32>(v4984)
  t711 = extract<31:24>(v4984)
  t712 = extract<23:16>(v4984)
  t713 = extract<15:8>(v4984)
  t714 = extract<63:56>(v5132)
  t715 = extract<55:48>(v5132)
  t716 = extract<47:40>(v5132)
  t717 = extract<39:32>(v5132)
  t718 = extract<31:24>(v5132)
  t719 = extract<23:16>(v5132)
  t720 = extract<15:8>(v5132)
  t721 = extract<63:56>(v5169)
  t722 = extract<55:48>(v5169)
  t723 = extract<47:40>(v5169)
  t724 = extract<39:32>(v5169)
  t725 = extract<31:24>(v5169)
  t726 = extract<23:16>(v5169)
  t727 = extract<15:8>(v5169)
  t728 = extract<63:56>(v5296)
  t729 = extract<55:48>(v5296)
  t730 = extract<47:40>(v5296)
  t731 = extract<39:32>(v5296)
  t732 = extract<31:24>(v5296)
  t733 = extract<23:16>(v5296)
  t734 = extract<15:8>(v5296)
  t735 = extract<63:56>(v5331)
  t736 = extract<55:48>(v5331)
  t737 = extract<47:40>(v5331)
  t738 = extract<39:32>(v5331)
  t739 = extract<31:24>(v5331)
  t740 = extract<23:16>(v5331)
  t741 = extract<15:8>(v5331)
  t742 = extract<63:56>(v5544)
  t743 = extract<55:48>(v5544)
  t744 = extract<47:40>(v5544)
  t745 = extract<39:32>(v5544)
  t746 = extract<31:24>(v5544)
  t747 = extract<23:16>(v5544)
  t748 = extract<15:8>(v5544)
  t749 = extract<63:56>(v5561)
  t750 = extract<55:48>(v5561)
  t751 = extract<47:40>(v5561)
  t752 = extract<39:32>(v5561)
  t753 = extract<31:24>(v5561)
  t754 = extract<23:16>(v5561)
  t755 = extract<15:8>(v5561)
  t756 = extract<63:56>(v5578)
  t757 = extract<55:48>(v5578)
  t758 = extract<47:40>(v5578)
  t759 = extract<39:32>(v5578)
  t760 = extract<31:24>(v5578)
  t761 = extract<23:16>(v5578)
  t762 = extract<15:8>(v5578)
  t763 = extract<63:56>(v5622)
  t764 = extract<55:48>(v5622)
  t765 = extract<47:40>(v5622)
  t766 = extract<39:32>(v5622)
  t767 = extract<31:24>(v5622)
  t768 = extract<23:16>(v5622)
  t769 = extract<15:8>(v5622)
  t770 = (extract<31:0>(v5642) + zext<?>(v5802))
  t771 = (v5798 - v5829)
  t772 = (v5810 - zext<?>(v5838))
  t773 = extract<63:56>(v5866)
  t774 = extract<55:48>(v5866)
  t775 = extract<47:40>(v5866)
  t776 = extract<39:32>(v5866)
  t777 = extract<31:24>(v5866)
  t778 = extract<23:16>(v5866)
  t779 = extract<15:8>(v5866)
  t780 = extract<63:56>(v5924)
  t781 = extract<55:48>(v5924)
  t782 = extract<47:40>(v5924)
  t783 = extract<39:32>(v5924)
  t784 = extract<31:24>(v5924)
  t785 = extract<23:16>(v5924)
  t786 = extract<15:8>(v5924)
  t787 = extract<63:56>(v6488)
  t788 = extract<55:48>(v6488)
  t789 = extract<47:40>(v6488)
  t790 = extract<39:32>(v6488)
  t791 = extract<31:24>(v6488)
  t792 = extract<23:16>(v6488)
  t793 = extract<15:8>(v6488)
  t794 = (0x1 & v3763)
  t795 = extract<63:56>(v6607)
  t796 = extract<55:48>(v6607)
  t797 = extract<47:40>(v6607)
  t798 = extract<39:32>(v6607)
  t799 = extract<31:24>(v6606)
  t800 = extract<23:16>(v6606)
  t801 = extract<15:8>(v6606)
  t802 = extract<31:0>(v6536)
  t803 = (v6645 & v3763)
  t804 = extract<63:56>(v6649)
  t805 = extract<55:48>(v6649)
  t806 = extract<47:40>(v6649)
  t807 = extract<39:32>(v6649)
  t808 = extract<31:24>(v6648)
  t809 = extract<23:16>(v6648)
  t810 = extract<15:8>(v6648)
  t811 = extract<63:56>(v6883)
  t812 = extract<55:48>(v6883)
  t813 = extract<47:40>(v6883)
  t814 = extract<39:32>(v6883)
  t815 = extract<31:24>(v6883)
  t816 = extract<23:16>(v6883)
  t817 = extract<15:8>(v6883)
  t818 = extract<63:56>(v6950)
  t819 = extract<55:48>(v6950)
  t820 = extract<47:40>(v6950)
  t821 = extract<39:32>(v6950)
  t822 = extract<31:24>(v6950)
  t823 = extract<23:16>(v6950)
  t824 = extract<15:8>(v6950)
  t825 = extract<63:56>(v6891)
  t826 = extract<55:48>(v6891)
  t827 = extract<47:40>(v6891)
  t828 = extract<39:32>(v6891)
  t829 = extract<31:24>(v6891)
  t830 = extract<23:16>(v6891)
  t831 = extract<15:8>(v6891)
  t832 = extract<63:56>(v7131)
  t833 = extract<55:48>(v7131)
  t834 = extract<47:40>(v7131)
  t835 = extract<39:32>(v7131)
  t836 = extract<31:24>(v7131)
  t837 = extract<23:16>(v7131)
  t838 = extract<15:8>(v7131)
  t839 = (v7169 - 0x1)
  t840 = extract<31:0>(v7184)
  t841 = (v7186 + zext<?>(v7178))
  t842 = (v7388 - v3604)
  t843 = ((extract<31:0>(v7421) + extract<31:0>(v7184)) + zext<?>(v7430))
  t844 = extract<63:56>(v7594)
  t845 = extract<55:48>(v7594)
  t846 = extract<47:40>(v7594)
  t847 = extract<39:32>(v7594)
  t848 = extract<31:24>(v7594)
  t849 = extract<23:16>(v7594)
  t850 = extract<15:8>(v7594)
  t851 = extract<63:56>(v7613)
  t852 = extract<55:48>(v7613)
  t853 = extract<47:40>(v7613)
  t854 = extract<39:32>(v7613)
  t855 = extract<31:24>(v7613)
  t856 = extract<23:16>(v7613)
  t857 = extract<15:8>(v7613)
  t858 = (v7725 | v3272)
  t859 = (v3762 ^ 0x1)
  t860 = zext<?>(v7741)
  t861 = (v7733 & v7742)
  t862 = (v7742 | v4620)
  t863 = (v7745 | v6606)
  t864 = (v7761 & v7753)
  t865 = extract<63:56>(v7816)
  t866 = extract<55:48>(v7816)
  t867 = extract<47:40>(v7816)
  t868 = extract<39:32>(v7816)
  t869 = extract<31:24>(v7816)
  t870 = extract<23:16>(v7816)
  t871 = extract<15:8>(v7816)
  t872 = extract<63:56>(v7845)
  t873 = extract<55:48>(v7845)
  t874 = extract<47:40>(v7845)
  t875 = extract<39:32>(v7845)
  t876 = extract<31:24>(v7845)
  t877 = extract<23:16>(v7845)
  t878 = extract<15:8>(v7845)
  t879 = extract<63:56>(v8007)
  t880 = extract<55:48>(v8007)
  t881 = extract<47:40>(v8007)
  t882 = extract<39:32>(v8007)
  t883 = extract<31:24>(v8007)
  t884 = extract<23:16>(v8007)
  t885 = extract<15:8>(v8007)
  t886 = extract<63:56>(v8072)
  t887 = extract<55:48>(v8072)
  t888 = extract<47:40>(v8072)
  t889 = extract<39:32>(v8072)
  t890 = extract<31:24>(v8072)
  t891 = extract<23:16>(v8072)
  t892 = extract<15:8>(v8072)
  t893 = extract<63:56>(v8262)
  t894 = extract<55:48>(v8262)
  t895 = extract<47:40>(v8262)
  t896 = extract<39:32>(v8262)
  t897 = extract<31:24>(v8262)
  t898 = extract<23:16>(v8262)
  t899 = extract<15:8>(v8262)
  t900 = extract<63:56>(v8376)
  t901 = extract<55:48>(v8376)
  t902 = extract<47:40>(v8376)
  t903 = extract<39:32>(v8376)
  t904 = extract<31:24>(v8376)
  t905 = extract<23:16>(v8376)
  t906 = extract<15:8>(v8376)
  t907 = extract<63:56>(v8429)
  t908 = extract<55:48>(v8429)
  t909 = extract<47:40>(v8429)
  t910 = extract<39:32>(v8429)
  t911 = extract<31:24>(v8429)
  t912 = extract<23:16>(v8429)
  t913 = extract<15:8>(v8429)
  t914 = extract<63:56>(v8466)
  t915 = extract<55:48>(v8466)
  t916 = extract<47:40>(v8466)
  t917 = extract<39:32>(v8466)
  t918 = extract<31:24>(v8466)
  t919 = extract<23:16>(v8466)
  t920 = extract<15:8>(v8466)
  t921 = extract<63:56>(v7903)
  t922 = extract<55:48>(v7903)
  t923 = extract<47:40>(v7903)
  t924 = extract<39:32>(v7903)
  t925 = extract<31:24>(v7903)
  t926 = extract<23:16>(v7903)
  t927 = extract<15:8>(v7903)
  t928 = extract<63:56>(v8535)
  t929 = extract<55:48>(v8535)
  t930 = extract<47:40>(v8535)
  t931 = extract<39:32>(v8535)
  t932 = extract<31:24>(v8535)
  t933 = extract<23:16>(v8535)
  t934 = extract<15:8>(v8535)
  t935 = extract<63:56>(v8684)
  t936 = extract<55:48>(v8684)
  t937 = extract<47:40>(v8684)
  t938 = extract<39:32>(v8684)
  t939 = extract<31:24>(v8684)
  t940 = extract<23:16>(v8684)
  t941 = extract<15:8>(v8684)
  t942 = extract<7:0>(v8981)
  t943 = (0x2 * extract<7:0>(v8981))
  t944 = (0x3 * extract<7:0>(v8981))
  t945 = (0x4 * extract<7:0>(v8981))
  t946 = (0x5 * extract<7:0>(v8981))
  t947 = (0x6 * extract<7:0>(v8981))
  t948 = (0x7 * extract<7:0>(v8981))
  t949 = (0x8 * extract<7:0>(v8981))
  t950 = (0x9 * extract<7:0>(v8981))
  t951 = (0xa * extract<7:0>(v8981))
  t952 = (0xb * extract<7:0>(v8981))
  t953 = (0xc * extract<7:0>(v8981))
  t954 = (0xd * extract<7:0>(v8981))
  t955 = (0xe * extract<7:0>(v8981))
  t956 = (0xf * extract<7:0>(v8981))
  t957 = (0x10 * extract<7:0>(v8981))
  t958 = (0x11 * extract<7:0>(v8981))
  t959 = (0x12 * extract<7:0>(v8981))
  t960 = (0x13 * extract<7:0>(v8981))
  t961 = (0x14 * extract<7:0>(v8981))
  t962 = (0x15 * extract<7:0>(v8981))
  t963 = (0x16 * extract<7:0>(v8981))
  t964 = (0x17 * extract<7:0>(v8981))
  t965 = (0x18 * extract<7:0>(v8981))
  t966 = (0x19 * extract<7:0>(v8981))
  t967 = (0x1a * extract<7:0>(v8981))
  t968 = (0x1b * extract<7:0>(v8981))
  t969 = (0x1c * extract<7:0>(v8981))
  t970 = (0x1d * extract<7:0>(v8981))
  t971 = (0x1e * extract<7:0>(v8981))
  t972 = (0x1f * extract<7:0>(v8981))
  t973 = (0x20 * extract<7:0>(v8981))
  t974 = (0x21 * extract<7:0>(v8981))
  t975 = (0x22 * extract<7:0>(v8981))
  t976 = (0x23 * extract<7:0>(v8981))
  t977 = (0x24 * extract<7:0>(v8981))
  t978 = (0x25 * extract<7:0>(v8981))
  t979 = (0x26 * extract<7:0>(v8981))
  t980 = (0x27 * extract<7:0>(v8981))
  t981 = (0x28 * extract<7:0>(v8981))
  t982 = (0x29 * extract<7:0>(v8981))
  t983 = (0x2a * extract<7:0>(v8981))
  t984 = (0x2b * extract<7:0>(v8981))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000f1f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413943f6: mov rbp, rsp
    rbp = v2770;

    // 0x141394400: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141394409: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141394418: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141394424: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14139443d: imul rax, rcx
    rax = t1;

    // 0x141394443: or cl, dl
    rcx = t2;

    // 0x141394445: movzx edx, cl
    rdx = t3;

    // 0x141394448: or edx, eax
    rdx = t4;

    // 0x14139444a: mov ecx, esi
    rcx = t5;

    // 0x14139444c: and ecx, 1
    rcx = t6;

    // 0x14139444f: and edx, 1
    rdx = t7;

    // 0x141394452: or rdx, rcx
    rdx = t8;

    // 0x141394459: movzx ecx, al
    rcx = t9;

    // 0x141394466: mov rdx, rcx
    rdx = v2910;

    // 0x141394469: mov rdi, rcx
    rdi = v2910;

    // 0x14139446c: xor rdx, rax
    rdx = t10;

    // 0x14139446f: imul rdx, rax
    rdx = t11;

    // 0x141394473: mov rcx, rdx
    rcx = v2925;

    // 0x141394476: shr rcx, 0x3c
    rcx = t12;

    // 0x14139447a: mov rsi, rdx
    rsi = v2925;

    // 0x14139447d: shr rsi, 0x20
    rsi = t13;

    // 0x141394481: shr rsi, cl
    rsi = t14;

    // 0x141394484: xor rsi, rdx
    rsi = t15;

    // 0x141394487: mov r9, rsi
    r9 = v2954;

    // 0x141394494: mov rsi, rdi
    rsi = v2916;

    // 0x141394497: mov r8, rdi
    r8 = v2916;

    // 0x14139449a: xor rsi, rdx
    rsi = t16;

    // 0x14139449d: imul rsi, rdx
    rsi = t17;

    // 0x1413944a1: mov rcx, rsi
    rcx = v2976;

    // 0x1413944a4: shr rcx, 0x3c
    rcx = t18;

    // 0x1413944a8: mov rdi, rsi
    rdi = v2976;

    // 0x1413944ab: shr rdi, 0x20
    rdi = t19;

    // 0x1413944af: shr rdi, cl
    rdi = t20;

    // 0x1413944b2: imul r9, rax
    r9 = t21;

    // 0x1413944b6: xor rdi, rsi
    rdi = t22;

    // 0x1413944b9: imul rdi, rdx
    rdi = t23;

    // 0x1413944bd: xor rdi, r9
    rdi = t24;

    // 0x1413944ca: xor rdx, rdi
    rdx = t25;

    // 0x1413944d7: mov rsi, r8
    rsi = v2967;

    // 0x1413944da: mov r10, r8
    r10 = v2967;

    // 0x1413944e1: xor rsi, rax
    rsi = t26;

    // 0x1413944e4: imul rsi, rax
    rsi = t27;

    // 0x1413944e8: mov rcx, rsi
    rcx = v3060;

    // 0x1413944eb: shr rcx, 0x3c
    rcx = t28;

    // 0x1413944ef: mov rdi, rsi
    rdi = v3060;

    // 0x1413944f2: shr rdi, 0x20
    rdi = t29;

    // 0x1413944f6: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1413944fe: shr rdi, cl
    rdi = t30;

    // 0x141394501: xor rdi, rsi
    rdi = t31;

    // 0x141394504: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141394510: imul rdi, rax
    rdi = t32;

    // 0x141394514: xor rdi, r9
    rdi = t33;

    // 0x141394517: mov r11, r9
    r11 = v3005;

    // 0x14139452b: xor rcx, rdi
    rcx = t34;

    // 0x141394558: or rcx, rdx
    rcx = t35;

    // 0x14139455b: sete sil
    rsi = t36;

    // 0x141394569: mov r9, r10
    r9 = v3040;

    // 0x14139456c: xor r9, rdx
    r9 = t37;

    // 0x14139456f: imul r9, rdx
    r9 = t38;

    // 0x141394573: mov rcx, r9
    rcx = v3211;

    // 0x141394576: shr rcx, 0x3c
    rcx = t39;

    // 0x14139457a: mov r10, r9
    r10 = v3211;

    // 0x14139457d: shr r10, 0x20
    r10 = t40;

    // 0x141394581: shr r10, cl
    r10 = t41;

    // 0x141394584: xor r10, r9
    r10 = t42;

    // 0x141394587: imul r10, rdx
    r10 = t43;

    // 0x14139458b: xor r10, r11
    r10 = t44;

    // 0x1413945a1: sete r14b
    r14 = t45;

    // 0x1413945a5: and r14d, esi
    r14 = t46;

    // 0x1413945ac: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1413945bb: mov r9, rdi
    r9 = v3291;

    // 0x1413945be: xor r9, rsi
    r9 = t47;

    // 0x1413945c1: imul r9, rsi
    r9 = t48;

    // 0x1413945c5: mov rcx, r9
    rcx = v3304;

    // 0x1413945c8: shr rcx, 0x3c
    rcx = t49;

    // 0x1413945cc: mov rdx, r9
    rdx = v3304;

    // 0x1413945cf: shr rdx, 0x20
    rdx = t50;

    // 0x1413945d3: shr rdx, cl
    rdx = t51;

    // 0x1413945e0: mov r11, rdi
    r11 = v3291;

    // 0x1413945e3: xor r11, r10
    r11 = t52;

    // 0x1413945e6: imul r11, r10
    r11 = t53;

    // 0x1413945ea: mov rcx, r11
    rcx = v3344;

    // 0x1413945ed: shr rcx, 0x3c
    rcx = t54;

    // 0x1413945f1: mov rbx, r11
    rbx = v3344;

    // 0x1413945f4: shr rbx, 0x20
    rbx = t55;

    // 0x1413945f8: shr rbx, cl
    rbx = t56;

    // 0x1413945fb: xor rdx, r9
    rdx = t57;

    // 0x1413945fe: imul rdx, rsi
    rdx = t58;

    // 0x141394602: xor rbx, r11
    rbx = t59;

    // 0x141394605: imul rbx, r10
    rbx = t60;

    // 0x141394609: xor rbx, rdx
    rbx = t61;

    // 0x141394616: xor rsi, rbx
    rsi = t62;

    // 0x141394623: mov r10, rdi
    r10 = v3291;

    // 0x141394626: xor r10, r9
    r10 = t63;

    // 0x141394629: imul r10, r9
    r10 = t64;

    // 0x14139462d: mov rcx, r10
    rcx = v3422;

    // 0x141394630: shr rcx, 0x3c
    rcx = t65;

    // 0x141394634: mov r11, r10
    r11 = v3422;

    // 0x141394637: shr r11, 0x20
    r11 = t66;

    // 0x14139463b: shr r11, cl
    r11 = t67;

    // 0x14139463e: xor r11, r10
    r11 = t68;

    // 0x141394641: imul r11, r9
    r11 = t69;

    // 0x141394645: xor r11, rdx
    r11 = t70;

    // 0x141394652: xor r9, r11
    r9 = t71;

    // 0x14139465f: mov r11, rdi
    r11 = v3291;

    // 0x141394662: xor r11, r10
    r11 = t72;

    // 0x141394665: imul r11, r10
    r11 = t73;

    // 0x141394669: mov rcx, r11
    rcx = v3489;

    // 0x14139466c: shr rcx, 0x3c
    rcx = t74;

    // 0x141394670: mov rbx, r11
    rbx = v3489;

    // 0x141394673: shr rbx, 0x20
    rbx = t75;

    // 0x141394677: shr rbx, cl
    rbx = t76;

    // 0x14139467a: or r9, rsi
    r9 = t77;

    // 0x14139467d: xor rbx, r11
    rbx = t78;

    // 0x141394680: imul rbx, r10
    rbx = t79;

    // 0x141394684: xor rbx, rdx
    rbx = t80;

    // 0x141394691: xor rsi, rbx
    rsi = t81;

    // 0x141394694: mov rdx, r14
    rdx = v3273;

    // 0x141394697: mov r14, qword ptr [rbp - 0x38]
    r14 = v2890;

    // 0x14139469b: or rdx, r14
    rdx = t82;

    // 0x1413946a2: imul rdx, rcx
    rdx = t83;

    // 0x1413946a6: or rsi, r9
    rsi = t84;

    // 0x1413946a9: setne bl
    rbx = t85;

    // 0x1413946ac: mov rsi, rdi
    rsi = v3291;

    // 0x1413946af: shr rsi, 0x26
    rsi = t86;

    // 0x1413946b3: mov r9, rsi
    r9 = v3580;

    // 0x1413946c7: mov r10, rdi
    r10 = v3291;

    // 0x1413946ca: and r10, r11
    r10 = t87;

    // 0x1413946de: add rsi, rdi
    rsi = t88;

    // 0x1413946e8: and rsi, r11
    rsi = t89;

    // 0x1413946ee: mov esi, r9d
    rsi = t90;

    // 0x1413946f1: adc esi, -1
    rsi = t91;

    // 0x1413946f4: shr esi, 0x19
    rsi = t92;

    // 0x1413946f7: and esi, 1
    rsi = t93;

    // 0x1413946fa: shr rdi, 0x3f
    rdi = t94;

    // 0x1413946fe: mov r10d, edi
    r10 = t95;

    // 0x141394701: xor r10b, sil
    r10 = t96;

    // 0x141394704: and r10b, dil
    r10 = t97;

    // 0x141394707: xor r10b, sil
    r10 = t98;

    // 0x14139470a: not r10b
    r10 = t99;

    // 0x14139470d: and r10b, bl
    r10 = t100;

    // 0x141394710: mov ebx, edi
    rbx = t101;

    // 0x141394712: xor bl, r10b
    rbx = t102;

    // 0x141394715: and bl, dil
    rbx = t103;

    // 0x141394718: xor bl, r10b
    rbx = t104;

    // 0x14139471b: imul rcx, r14
    rcx = t105;

    // 0x14139471f: sub rcx, rdx
    rcx = t106;

    // 0x141394722: movzx esi, bl
    rsi = t107;

    // 0x141394729: imul rcx, rsi
    rcx = t108;

    // 0x141394739: mov r15, qword ptr [rbp - 0x30]
    r15 = v3098;

    // 0x141394758: sub rax, rdx
    rax = t109;

    // 0x14139475e: add r8, rdx
    r8 = t110;

    // 0x141394761: sub rax, rcx
    rax = t111;

    // 0x141394764: add r8, rcx
    r8 = t112;

    // 0x141394767: imul rax, rbx
    rax = v3866;

    // 0x14139476b: add r8, rax
    r8 = t113;

    // 0x14139476e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141394780: mov rdx, rcx
    rdx = v3894;

    // 0x141394783: mov r10, rcx
    r10 = v3894;

    // 0x141394786: xor rdx, rax
    rdx = t114;

    // 0x141394789: imul rdx, rax
    rdx = t115;

    // 0x14139478d: mov rcx, rdx
    rcx = v3909;

    // 0x141394790: shr rcx, 0x3c
    rcx = t116;

    // 0x141394794: mov rsi, rdx
    rsi = v3909;

    // 0x141394797: shr rsi, 0x20
    rsi = t117;

    // 0x14139479b: shr rsi, cl
    rsi = t118;

    // 0x14139479e: xor rsi, rdx
    rsi = t119;

    // 0x1413947a1: mov rdi, rsi
    rdi = v3938;

    // 0x1413947ae: mov r9, r10
    r9 = v3900;

    // 0x1413947b1: xor r9, rsi
    r9 = t120;

    // 0x1413947b4: imul r9, rsi
    r9 = t121;

    // 0x1413947b8: mov rcx, r9
    rcx = v3958;

    // 0x1413947bb: shr rcx, 0x3c
    rcx = t122;

    // 0x1413947bf: mov rdx, r9
    rdx = v3958;

    // 0x1413947c2: shr rdx, 0x20
    rdx = t123;

    // 0x1413947c6: shr rdx, cl
    rdx = t124;

    // 0x1413947c9: imul rdi, rax
    rdi = t125;

    // 0x1413947cd: xor rdx, r9
    rdx = t126;

    // 0x1413947d0: imul rdx, rsi
    rdx = t127;

    // 0x1413947d4: xor rdx, rdi
    rdx = t128;

    // 0x1413947e8: mov rsi, r10
    rsi = v3900;

    // 0x1413947eb: xor rsi, rax
    rsi = t129;

    // 0x1413947ee: imul rsi, rax
    rsi = t130;

    // 0x1413947f2: mov rcx, rsi
    rcx = v4031;

    // 0x1413947f5: shr rcx, 0x3c
    rcx = t131;

    // 0x1413947f9: mov r9, rsi
    r9 = v4031;

    // 0x1413947fc: shr r9, 0x20
    r9 = t132;

    // 0x141394800: shr r9, cl
    r9 = t133;

    // 0x14139480d: xor rcx, rdx
    rcx = t134;

    // 0x141394810: xor r9, rsi
    r9 = t135;

    // 0x141394813: imul r9, rax
    r9 = t136;

    // 0x141394817: xor r9, rdi
    r9 = t137;

    // 0x14139482b: xor rax, r9
    rax = t138;

    // 0x14139482e: or rax, rcx
    rax = t139;

    // 0x14139483b: mov rsi, r10
    rsi = v3900;

    // 0x14139483e: xor rsi, rdx
    rsi = t140;

    // 0x141394841: imul rsi, rdx
    rsi = t141;

    // 0x141394845: mov rcx, rsi
    rcx = v4125;

    // 0x141394848: shr rcx, 0x3c
    rcx = t142;

    // 0x14139484c: mov r9, rsi
    r9 = v4125;

    // 0x14139484f: shr r9, 0x20
    r9 = t143;

    // 0x141394853: shr r9, cl
    r9 = t144;

    // 0x141394856: xor r9, rsi
    r9 = t145;

    // 0x141394859: imul r9, rdx
    r9 = t146;

    // 0x14139485d: xor r9, rdi
    r9 = t147;

    // 0x14139486a: xor rcx, r9
    rcx = t148;

    // 0x141394876: or rcx, rax
    rcx = t149;

    // 0x14139487e: sete al
    rax = t150;

    // 0x141394881: and eax, ebx
    rax = t151;

    // 0x141394894: mov rdx, rax
    rdx = v4213;

    // 0x141394897: or rdx, rcx
    rdx = t152;

    // 0x1413948ab: imul rax, rdx
    rax = t153;

    // 0x1413948b9: add rcx, rax
    rcx = t154;

    // 0x1413948cc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413948d7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413948e6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1413948f2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141394901: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141394926: mov rsi, rdi
    rsi = v4362;

    // 0x141394929: xor rsi, rdx
    rsi = v4364;

    // 0x141394930: mov rcx, rsi
    rcx = v4375;

    // 0x141394937: mov rax, rsi
    rax = v4375;

    // 0x141394952: mov rsi, rdi
    rsi = v4362;

    // 0x141394955: mov r8, rdi
    r8 = v4362;

    // 0x141394958: xor rsi, rdx
    rsi = v4415;

    // 0x14139495f: mov rcx, rsi
    rcx = v4428;

    // 0x141394966: mov rdi, rsi
    rdi = v4428;

    // 0x14139497a: mov r10, rdi
    r10 = v4464;

    // 0x141394987: mov r9, r8
    r9 = v4419;

    // 0x14139498a: mov rbx, r8
    rbx = v4419;

    // 0x141394994: xor r9, rdx
    r9 = v4477;

    // 0x14139499b: mov rcx, r9
    rcx = v4501;

    // 0x1413949a2: mov r8, r9
    r8 = v4501;

    // 0x1413949c0: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x1413949c6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x1413949ca: not cl
    rcx = t155;

    // 0x1413949cc: and cl, al
    rcx = t155;

    // 0x1413949ce: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x1413949d5: not al
    rax = t156;

    // 0x1413949d7: and al, cl
    rax = t157;

    // 0x1413949d9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2967;

    // 0x1413949dd: not cl
    rcx = t158;

    // 0x1413949df: and cl, al
    rcx = t159;

    // 0x1413949ee: mov r14, qword ptr [rbp - 8]
    r14 = v3155;

    // 0x141394a02: movzx eax, cl
    rax = t160;

    // 0x141394a05: and eax, 1
    rax = t161;

    // 0x141394a08: mov edi, eax
    rdi = t161;

    // 0x141394a13: mov rdx, r10
    rdx = v4475;

    // 0x141394a42: mov r9, rbx
    r9 = v4481;

    // 0x141394a45: xor r9, r8
    r9 = v4686;

    // 0x141394a4c: mov rcx, r9
    rcx = v4697;

    // 0x141394a53: mov r10, r9
    r10 = v4697;

    // 0x141394a7e: or rax, rsi
    rax = v4532;

    // 0x141394a8a: mov r9, qword ptr [rbp - 0x68]
    r9 = v3082;

    // 0x141394a8e: mov rbx, r9
    rbx = v4791;

    // 0x141394a9e: and r10d, edi
    r10 = t162;

    // 0x141394aa1: or r10d, dword ptr [rbp - 0x70]
    r10 = t163;

    // 0x141394aa5: mov rcx, r10
    rcx = v4816;

    // 0x141394aa8: imul rcx, r14
    rcx = t164;

    // 0x141394abb: or r8, rsi
    r8 = v4532;

    // 0x141394ac9: or r13, qword ptr [rbp - 0x38]
    r13 = v2890;

    // 0x141394acd: or r13, rdi
    r13 = v4866;

    // 0x141394ad4: imul rsi, r13
    rsi = t165;

    // 0x141394ad8: add rsi, r14
    rsi = t166;

    // 0x141394ae2: mov r12, qword ptr [rbp - 0x10]
    r12 = v3815;

    // 0x141394ae6: mov rax, r12
    rax = v4905;

    // 0x141394ae9: sub rax, rcx
    rax = t167;

    // 0x141394aec: sub rax, r11
    rax = t168;

    // 0x141394aef: sub rsi, rcx
    rsi = t169;

    // 0x141394af2: mov r8, qword ptr [rbp - 0x28]
    r8 = v3764;

    // 0x141394af6: imul rsi, r8
    rsi = t170;

    // 0x141394afa: sub rax, rsi
    rax = t171;

    // 0x141394b07: add rax, rdi
    rax = t172;

    // 0x141394b11: add rdx, rcx
    rdx = t173;

    // 0x141394b14: add rdx, rsi
    rdx = t174;

    // 0x141394b4c: mov rdi, qword ptr [rbp - 8]
    rdi = v3155;

    // 0x141394b50: mov rsi, rdi
    rsi = v5042;

    // 0x141394b63: mov rcx, r10
    rcx = v4816;

    // 0x141394b66: imul rcx, rsi
    rcx = t175;

    // 0x141394b7b: imul r9, r13
    r9 = t176;

    // 0x141394b7f: add r9, rsi
    r9 = t177;

    // 0x141394b82: mov r11, r12
    r11 = v4905;

    // 0x141394b85: sub r11, rcx
    r11 = t178;

    // 0x141394b88: sub r11, rdx
    r11 = t179;

    // 0x141394b8b: sub r9, rcx
    r9 = t180;

    // 0x141394b8e: imul r9, r8
    r9 = t181;

    // 0x141394b92: sub r11, r9
    r11 = t182;

    // 0x141394b95: add r11, r14
    r11 = t183;

    // 0x141394b9c: mov r11, qword ptr [rbp - 0x68]
    r11 = v3082;

    // 0x141394ba3: add rax, rcx
    rax = t184;

    // 0x141394ba6: add rax, r9
    rax = t185;

    // 0x141394bdd: imul rbx, r13
    rbx = t186;

    // 0x141394be1: imul r10, rdx
    r10 = t187;

    // 0x141394be5: add rbx, rdx
    rbx = t188;

    // 0x141394bf8: sub rbx, r10
    rbx = t189;

    // 0x141394bfb: imul rbx, r8
    rbx = t190;

    // 0x141394bff: sub rdx, r10
    rdx = t191;

    // 0x141394c02: sub rdx, rbx
    rdx = t192;

    // 0x141394c0f: add rcx, rdx
    rcx = t193;

    // 0x141394c19: add rdi, r10
    rdi = t194;

    // 0x141394c1c: add rdi, rbx
    rdi = t195;

    // 0x141394c28: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x141394c2c: mov r14, rdx
    r14 = v5352;

    // 0x141394c32: mov r12, qword ptr [rbp - 0x18]
    r12 = v4347;

    // 0x141394c36: mov r10, r12
    r10 = v5363;

    // 0x141394c39: and r10, rcx
    r10 = t196;

    // 0x141394c3c: mov r9, rdx
    r9 = v5352;

    // 0x141394c46: shr r12, 0x1a
    r12 = t197;

    // 0x141394c4a: and r12, rcx
    r12 = t198;

    // 0x141394c55: mov r13, r10
    r13 = v5367;

    // 0x141394c60: mov rdi, r13
    rdi = v5421;

    // 0x141394c67: add rdi, r10
    rdi = v5417;

    // 0x141394c6a: mov r11, r12
    r11 = v5397;

    // 0x141394c71: mov rax, r11
    rax = v5444;

    // 0x141394c78: add rax, rdi
    rax = v5434;

    // 0x141394c8b: mov rsi, rax
    rsi = v5457;

    // 0x141394c8e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4321;

    // 0x141394c92: lea r8, [rax + rbx]
    r8 = v5483;

    // 0x141394c99: add rax, rax
    rax = v5487;

    // 0x141394c9c: mov r15, r8
    r15 = v5485;

    // 0x141394c9f: sub r8, rax
    r8 = v5485;

    // 0x141394ca6: mov rax, qword ptr [rbp - 0x18]
    rax = v4347;

    // 0x141394caa: shr rax, 0x34
    rax = t199;

    // 0x141394cb6: mov rax, qword ptr [rbp - 0x50]
    rax = v3800;

    // 0x141394cba: mov r9, qword ptr [rbp - 0x40]
    r9 = v4949;

    // 0x141394cbe: imul r9, rax
    r9 = v5542;

    // 0x141394cc6: mov r9, qword ptr [rbp - 0x10]
    r9 = v5132;

    // 0x141394cca: imul r9, rax
    r9 = v5559;

    // 0x141394cd2: mov r9, qword ptr [rbp - 8]
    r9 = v5296;

    // 0x141394cd6: imul r9, rax
    r9 = v5576;

    // 0x141394d00: and r15, rax
    r15 = t200;

    // 0x141394d0a: mov r15, rbx
    r15 = v5483;

    // 0x141394d0d: shr r15, 0x23
    r15 = t201;

    // 0x141394d11: mov r14, rcx
    r14 = v5474;

    // 0x141394d3a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5544;

    // 0x141394d3e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4984;

    // 0x141394d45: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5014;

    // 0x141394d5b: shr rbx, 0x22
    rbx = t202;

    // 0x141394d64: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5622;

    // 0x141394d72: mov rax, r14
    rax = v5651;

    // 0x141394d75: adc eax, r15d
    rax = t203;

    // 0x141394d78: add eax, edx
    rax = t203;

    // 0x141394d84: and r8, rdx
    r8 = t204;

    // 0x141394d8a: sbb eax, ecx
    rax = t205;

    // 0x141394d8c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5561;

    // 0x141394d90: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5169;

    // 0x141394d97: mov r14, qword ptr [rcx + rdx]
    r14 = v5741;

    // 0x141394d9b: shl rax, 0x23
    rax = t206;

    // 0x141394d9f: or rax, r8
    rax = t207;

    // 0x141394dad: sub rax, r9
    rax = t208;

    // 0x141394dba: add rcx, rax
    rcx = t209;

    // 0x141394dbd: imul rcx, qword ptr [rbp - 0x50]
    rcx = v5902;

    // 0x141394dcf: add rax, rcx
    rax = t210;

    // 0x141394ddc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2818;

    // 0x141394de0: mov rsi, rdi
    rsi = v5934;

    // 0x141394de3: xor rsi, rdx
    rsi = v5932;

    // 0x141394dea: mov rcx, rsi
    rcx = v5945;

    // 0x141394df1: mov r11, rsi
    r11 = v5945;

    // 0x141394e05: mov r9, rdi
    r9 = v5934;

    // 0x141394e08: mov r10, rdi
    r10 = v5934;

    // 0x141394e0b: xor r9, r8
    r9 = v5974;

    // 0x141394e12: mov rcx, r9
    rcx = v5987;

    // 0x141394e19: mov rdi, r9
    rdi = v5987;

    // 0x141394e3b: mov r8, r10
    r8 = v5978;

    // 0x141394e3e: xor r8, rsi
    r8 = v6038;

    // 0x141394e45: mov rcx, r8
    rcx = v6049;

    // 0x141394e4c: mov rdx, r8
    rdx = v6049;

    // 0x141394e6a: mov r8, r10
    r8 = v5978;

    // 0x141394e6d: xor r8, rsi
    r8 = v6096;

    // 0x141394e74: mov rcx, r8
    rcx = v6107;

    // 0x141394e7b: mov r9, r8
    r9 = v6107;

    // 0x141394e82: shr r9, cl
    r9 = v6122;

    // 0x141394ed4: mov r9, r10
    r9 = v5978;

    // 0x141394ed7: xor r9, r8
    r9 = v6227;

    // 0x141394ede: mov rcx, r9
    rcx = v6238;

    // 0x141394ee5: mov rbx, r9
    rbx = v6238;

    // 0x141394eef: mov rcx, qword ptr [rbp - 8]
    rcx = v5578;

    // 0x141394ef3: mov r10, qword ptr [rbp - 0x78]
    r10 = v5331;

    // 0x141394f20: mov rdi, rax
    rdi = v6324;

    // 0x141394f31: mov r8, qword ptr [rbp - 0x98]
    r8 = v4419;

    // 0x141394f38: xor r8, rax
    r8 = v6344;

    // 0x141394f3f: mov rcx, r8
    rcx = v6355;

    // 0x141394f46: mov rsi, r8
    rsi = v6355;

    // 0x141394f69: mov rax, rsi
    rax = v6395;

    // 0x141394f6c: sub rax, rdx
    rax = v6417;

    // 0x141394f86: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2967;

    // 0x141394f8a: xor rdi, rax
    rdi = t211;

    // 0x141394f8d: imul rdi, rax
    rdi = t212;

    // 0x141394f91: mov rcx, rdi
    rcx = v6448;

    // 0x141394f94: shr rcx, 0x3c
    rcx = t213;

    // 0x141394f98: mov r8, rdi
    r8 = v6448;

    // 0x141394f9b: shr r8, 0x20
    r8 = t214;

    // 0x141394f9f: shr r8, cl
    r8 = t215;

    // 0x141394fa2: xor r8, rdi
    r8 = t216;

    // 0x141394fa5: imul r8, rax
    r8 = t217;

    // 0x141394fa9: xor r8, qword ptr [rbp - 0xa0]
    r8 = t218;

    // 0x141394fb0: mov r9, r8
    r9 = v6488;

    // 0x141394fba: mov rax, qword ptr [rbp - 0x60]
    rax = v4773;

    // 0x141394fbe: mov r8, rax
    r8 = v6508;

    // 0x141394fc1: imul r8, rsi
    r8 = v6429;

    // 0x141394fc5: add rdx, r8
    rdx = v6512;

    // 0x141394fc8: mov rcx, rdx
    rcx = v6516;

    // 0x141394fce: mov r10, rcx
    r10 = v6526;

    // 0x141394fd1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2890;

    // 0x141394fd5: imul r10, rbx
    r10 = t219;

    // 0x141394fd9: sub r9, rdx
    r9 = t220;

    // 0x141394fdc: sub r9, r10
    r9 = t221;

    // 0x141394fe9: add rdi, r9
    rdi = t222;

    // 0x141394fec: add r8, r10
    r8 = t223;

    // 0x141394fef: sub rsi, r8
    rsi = t224;

    // 0x141394ff2: imul rdi, qword ptr [rbp - 0x70]
    rdi = t225;

    // 0x141394ff7: lea r11, [r10 + rdi]
    r11 = t226;

    // 0x141394ffb: sub rcx, r11
    rcx = t227;

    // 0x141394ffe: mov r12, rcx
    r12 = v6590;

    // 0x141395001: mov r8, qword ptr [rbp - 0x28]
    r8 = v3764;

    // 0x141395005: imul r12, r8
    r12 = t228;

    // 0x141395009: and eax, r8d
    rax = t229;

    // 0x141395010: sub rsi, rdi
    rsi = t230;

    // 0x141395013: sub rsi, r12
    rsi = t231;

    // 0x141395016: imul rsi, rax
    rsi = t232;

    // 0x14139501a: mov eax, ebx
    rax = t233;

    // 0x14139501c: and eax, r8d
    rax = t234;

    // 0x141395023: lea r9, [r12 + rsi]
    r9 = t235;

    // 0x141395027: sub rcx, r9
    rcx = t236;

    // 0x14139502a: mov rbx, rcx
    rbx = v6669;

    // 0x14139502d: imul rbx, rax
    rbx = t237;

    // 0x141395031: sub rcx, rbx
    rcx = t238;

    // 0x14139503e: add r15, rcx
    r15 = t239;

    // 0x14139504b: mov rax, qword ptr [rbp - 0x90]
    rax = v3900;

    // 0x141395052: xor rax, r8
    rax = t240;

    // 0x141395055: imul rax, r8
    rax = t241;

    // 0x141395059: mov rcx, rax
    rcx = v6712;

    // 0x14139505c: shr rcx, 0x3c
    rcx = t242;

    // 0x141395060: mov r13, rax
    r13 = v6712;

    // 0x141395063: shr r13, 0x20
    r13 = t243;

    // 0x141395067: shr r13, cl
    r13 = t244;

    // 0x14139506a: xor r13, rax
    r13 = t245;

    // 0x14139506d: imul r13, r8
    r13 = t246;

    // 0x141395071: xor r13, qword ptr [rbp - 0x88]
    r13 = t247;

    // 0x141395078: sub r13, rdx
    r13 = t248;

    // 0x14139507b: sub r13, r10
    r13 = t249;

    // 0x14139507e: sub r13, rdi
    r13 = t250;

    // 0x141395081: sub r13, r12
    r13 = t251;

    // 0x141395084: sub r13, rsi
    r13 = t252;

    // 0x141395087: imul r15, qword ptr [rbp - 0xe8]
    r15 = v6693;

    // 0x14139508f: sub r13, rbx
    r13 = t253;

    // 0x141395092: sub r13, r15
    r13 = t254;

    // 0x14139509f: add rax, r13
    rax = t255;

    // 0x1413950a9: add rdx, r11
    rdx = t256;

    // 0x1413950ac: add rdx, r9
    rdx = t257;

    // 0x1413950af: add rdx, rbx
    rdx = t258;

    // 0x1413950b2: add rdx, r15
    rdx = t259;

    // 0x1413950bf: add rcx, rdx
    rcx = t260;

    // 0x1413950c2: imul rax, qword ptr [rbp - 0xf0]
    rax = t261;

    // 0x1413950ca: add rcx, rax
    rcx = t262;

    // 0x1413950cd: mov r10, rcx
    r10 = v6883;

    // 0x1413950d7: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x1413950db: sub r14, r8
    r14 = t263;

    // 0x1413950e1: mov rax, qword ptr [rbp - 0x78]
    rax = v6302;

    // 0x1413950ed: mov rax, qword ptr [rbp - 0x130]
    rax = v4853;

    // 0x141395100: or rcx, qword ptr [rbp - 0x38]
    rcx = v2890;

    // 0x14139510b: imul rcx, r14
    rcx = t264;

    // 0x141395119: imul rax, r8
    rax = t265;

    // 0x14139511d: sub rax, rcx
    rax = t266;

    // 0x141395120: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3273;

    // 0x141395124: imul rax, rbx
    rax = t267;

    // 0x141395128: add rax, rcx
    rax = t268;

    // 0x14139512b: sub r14, rax
    r14 = t269;

    // 0x14139512e: lea rcx, [rax + r8]
    rcx = t270;

    // 0x141395132: neg rax
    rax = t271;

    // 0x141395135: mov rdx, r14
    rdx = v7000;

    // 0x141395138: imul rdx, qword ptr [rbp - 0x28]
    rdx = t272;

    // 0x14139513d: mov rsi, rax
    rsi = v7010;

    // 0x141395140: sub rsi, rdx
    rsi = t273;

    // 0x141395143: imul rsi, qword ptr [rbp - 0x10]
    rsi = t274;

    // 0x141395148: lea rdi, [rdx + rsi]
    rdi = t275;

    // 0x14139514c: add rcx, rdi
    rcx = t276;

    // 0x14139514f: sub r14, rdi
    r14 = t277;

    // 0x141395152: sub rax, r8
    rax = t278;

    // 0x141395163: add rax, rdi
    rax = t279;

    // 0x141395166: sub rax, rdx
    rax = t280;

    // 0x141395169: sub rax, rsi
    rax = t281;

    // 0x14139516c: imul r14, qword ptr [rbp - 0x18]
    r14 = t282;

    // 0x141395171: add rcx, r14
    rcx = t283;

    // 0x141395174: sub rax, r14
    rax = t284;

    // 0x141395181: add rdx, rax
    rdx = t285;

    // 0x141395184: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t286;

    // 0x14139518c: add rdx, rcx
    rdx = t287;

    // 0x14139518f: mov rax, qword ptr [rbp - 0xd0]
    rax = v2673;

    // 0x14139519d: mov r12, qword ptr [rbp - 0x140]
    r12 = v3291;

    // 0x1413951a4: lea rax, [r12 + 1]
    rax = t288;

    // 0x1413951b3: and rax, r15
    rax = t289;

    // 0x1413951ba: mov r13, qword ptr [rbp - 0x148]
    r13 = v3580;

    // 0x1413951c1: mov esi, r13d
    rsi = t290;

    // 0x1413951c4: adc esi, 0
    rsi = t291;

    // 0x1413951c7: shl rsi, 0x26
    rsi = t292;

    // 0x1413951cb: or rsi, rax
    rsi = t293;

    // 0x1413951d8: imul rcx, r12
    rcx = t294;

    // 0x1413951dc: sub rcx, rsi
    rcx = t295;

    // 0x1413951ee: mov rdx, rsi
    rdx = v7205;

    // 0x1413951f1: imul rdx, rax
    rdx = t296;

    // 0x1413951f5: sub rdx, rcx
    rdx = v7234;

    // 0x1413951f8: imul rdx, qword ptr [rbp - 0x60]
    rdx = v7238;

    // 0x1413951fd: add rdx, rcx
    rdx = v7246;

    // 0x14139520a: mov r14, qword ptr [rbp - 0x48]
    r14 = v2967;

    // 0x14139520e: mov r10, r14
    r10 = v7260;

    // 0x141395211: xor r10, rdi
    r10 = t297;

    // 0x141395214: imul r10, rdi
    r10 = t298;

    // 0x141395218: mov rcx, r10
    rcx = v7271;

    // 0x14139521b: shr rcx, 0x3c
    rcx = t299;

    // 0x14139521f: mov r8, r10
    r8 = v7271;

    // 0x141395222: shr r8, 0x20
    r8 = t300;

    // 0x141395226: shr r8, cl
    r8 = t301;

    // 0x141395229: xor r8, r10
    r8 = t302;

    // 0x141395236: xor r14, r10
    r14 = t303;

    // 0x141395239: imul r14, r10
    r14 = t304;

    // 0x14139523d: mov rcx, r14
    rcx = v7316;

    // 0x141395240: shr rcx, 0x3c
    rcx = t305;

    // 0x141395244: mov r11, r14
    r11 = v7316;

    // 0x141395247: shr r11, 0x20
    r11 = t306;

    // 0x14139524b: shr r11, cl
    r11 = t307;

    // 0x14139524e: imul r8, rdi
    r8 = t308;

    // 0x141395252: xor r11, r14
    r11 = t309;

    // 0x141395255: imul r11, r10
    r11 = t310;

    // 0x141395259: xor r11, r8
    r11 = t311;

    // 0x141395266: xor rcx, r11
    rcx = t312;

    // 0x141395273: add rdi, rcx
    rdi = t313;

    // 0x141395276: lea r8, [rdi + r12]
    r8 = t314;

    // 0x14139527a: and r8, r15
    r8 = t315;

    // 0x14139527d: lea r10, [rdx + rsi]
    r10 = t316;

    // 0x141395281: neg rdx
    rdx = t317;

    // 0x141395284: mov rcx, rdx
    rcx = v7397;

    // 0x141395287: mov r11, qword ptr [rbp - 0x38]
    r11 = v2890;

    // 0x14139528b: imul rcx, r11
    rcx = t318;

    // 0x14139528f: add r10, rcx
    r10 = t319;

    // 0x141395292: shr rdi, 0x26
    rdi = t320;

    // 0x14139529d: adc edi, r13d
    rdi = t321;

    // 0x1413952a0: shl rdi, 0x26
    rdi = t322;

    // 0x1413952a4: or rdi, r8
    rdi = t323;

    // 0x1413952b1: imul r8, rdi
    r8 = t324;

    // 0x1413952b5: sub rdx, rsi
    rdx = t325;

    // 0x1413952b8: add r8, rdx
    r8 = t326;

    // 0x1413952be: imul rax, r12
    rax = t327;

    // 0x1413952c2: lea rsi, [rdx + r12]
    rsi = t328;

    // 0x1413952c6: add rax, rdx
    rax = t329;

    // 0x1413952c9: sub r8, rcx
    r8 = t330;

    // 0x1413952cc: sub rsi, rcx
    rsi = t331;

    // 0x1413952cf: sub rax, rcx
    rax = t332;

    // 0x1413952d2: imul r8, rbx
    r8 = t333;

    // 0x1413952d6: mov rdx, rbx
    rdx = v6986;

    // 0x1413952d9: add r10, r8
    r10 = t334;

    // 0x1413952dc: sub rsi, r8
    rsi = t335;

    // 0x1413952df: sub rax, r8
    rax = t336;

    // 0x1413952e2: mov rcx, rsi
    rcx = v7540;

    // 0x1413952e5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3764;

    // 0x1413952e9: imul rcx, rdi
    rcx = t337;

    // 0x1413952ed: add r10, rcx
    r10 = t338;

    // 0x1413952f0: sub rax, rcx
    rax = t339;

    // 0x1413952f3: sub rsi, rcx
    rsi = t340;

    // 0x1413952f6: mov r13, qword ptr [rbp - 0x10]
    r13 = v6607;

    // 0x1413952fa: imul rax, r13
    rax = t341;

    // 0x1413952fe: add r10, rax
    r10 = t342;

    // 0x141395305: sub rsi, rax
    rsi = t343;

    // 0x141395316: mov r8, qword ptr [rbp - 0x30]
    r8 = v3098;

    // 0x141395327: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3082;

    // 0x141395331: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4334;

    // 0x141395338: sub rcx, rsi
    rcx = t344;

    // 0x14139533b: sub rcx, rax
    rcx = t345;

    // 0x141395348: add rax, rcx
    rax = t346;

    // 0x14139534b: mov ecx, edi
    rcx = t107;

    // 0x14139534d: xor cl, 1
    rcx = t347;

    // 0x14139535a: mov rdi, qword ptr [rbp - 8]
    rdi = v6324;

    // 0x141395370: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4773;

    // 0x141395376: mov ebx, dword ptr [rbp - 0xc4]
    rbx = t161;

    // 0x14139537c: and edi, ebx
    rdi = t348;

    // 0x14139537e: or edi, edx
    rdi = t349;

    // 0x141395380: movzx ecx, cl
    rcx = t350;

    // 0x141395383: and edi, ecx
    rdi = t351;

    // 0x141395385: or ecx, ebx
    rcx = t352;

    // 0x141395387: or edi, r13d
    rdi = t353;

    // 0x14139538a: and edi, ecx
    rdi = t354;

    // 0x14139538c: or rdi, qword ptr [rbp - 0xb8]
    rdi = t355;

    // 0x141395393: imul rdi, rax
    rdi = t356;

    // 0x141395397: or r9, r11
    r9 = t357;

    // 0x14139539a: or r9, rsi
    r9 = t358;

    // 0x14139539d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2805;

    // 0x1413953a4: imul r9, rcx
    r9 = t359;

    // 0x1413953b2: imul rax, r9
    rax = t360;

    // 0x1413953c0: imul r9, r15
    r9 = t361;

    // 0x1413953d5: imul rsi, rcx
    rsi = t362;

    // 0x1413953d9: add rsi, rax
    rsi = t363;

    // 0x1413953dc: imul rsi, rdx
    rsi = t364;

    // 0x1413953e4: mov r11, rdx
    r11 = v7530;

    // 0x1413953e7: imul r15, rcx
    r15 = t365;

    // 0x1413953eb: mov rdx, rcx
    rdx = v7802;

    // 0x1413953ee: sub rax, rsi
    rax = t366;

    // 0x1413953f1: add r15, rax
    r15 = t367;

    // 0x1413953f4: mov rbx, r8
    rbx = v7634;

    // 0x1413953ff: add rdi, r12
    rdi = t368;

    // 0x141395412: imul r12, rdx
    r12 = t369;

    // 0x141395416: add r12, rax
    r12 = t370;

    // 0x14139542b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x14139542f: sub r8, rsi
    r8 = v7913;

    // 0x141395432: mov r9, qword ptr [rbp - 0x88]
    r9 = v6950;

    // 0x141395439: mov rdx, r9
    rdx = v7965;

    // 0x14139543c: imul rdx, r8
    rdx = t371;

    // 0x14139544e: sub rax, rdx
    rax = t372;

    // 0x141395451: imul rax, r11
    rax = t373;

    // 0x141395455: add rax, rdx
    rax = t374;

    // 0x141395458: sub r8, rax
    r8 = t375;

    // 0x14139545b: lea rdx, [rax + rsi]
    rdx = v7991;

    // 0x141395466: neg rax
    rax = t376;

    // 0x141395469: mov rdx, rax
    rdx = v8020;

    // 0x14139546c: sub rax, rsi
    rax = v8020;

    // 0x14139546f: add rax, qword ptr [rbp - 0x40]
    rax = t377;

    // 0x141395473: mov rsi, r8
    rsi = v7999;

    // 0x141395476: imul rsi, qword ptr [rbp - 0x28]
    rsi = t378;

    // 0x14139547b: sub rdx, rsi
    rdx = t379;

    // 0x14139547e: imul rdx, r13
    rdx = t380;

    // 0x141395482: sub rax, rsi
    rax = t381;

    // 0x141395485: add rsi, rdx
    rsi = t382;

    // 0x14139548c: sub rax, rdx
    rax = t383;

    // 0x1413954c9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2831;

    // 0x1413954d0: sub rcx, rsi
    rcx = t384;

    // 0x1413954d3: imul r9, rcx
    r9 = t385;

    // 0x1413954e1: imul rdx, rsi
    rdx = t386;

    // 0x1413954e5: sub rdx, r9
    rdx = t387;

    // 0x1413954e8: imul rdx, r11
    rdx = t388;

    // 0x1413954ec: add rdx, r9
    rdx = t389;

    // 0x1413954ef: mov r9, qword ptr [rbp - 0x68]
    r9 = v3082;

    // 0x1413954f3: sub r9, rdx
    r9 = t390;

    // 0x1413954f6: sub r9, rsi
    r9 = t391;

    // 0x1413954f9: add r9, r13
    r9 = t392;

    // 0x1413954fc: sub rcx, rdx
    rcx = t393;

    // 0x1413954ff: mov r13, rcx
    r13 = v8224;

    // 0x141395502: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3764;

    // 0x141395506: imul r13, rbx
    r13 = t394;

    // 0x14139550a: lea rsi, [rdx + r13]
    rsi = t395;

    // 0x14139550e: neg rsi
    rsi = t396;

    // 0x141395511: imul rsi, qword ptr [rbp - 0x10]
    rsi = t397;

    // 0x141395516: sub r9, r13
    r9 = t398;

    // 0x141395519: lea r11, [rsi + r13]
    r11 = t399;

    // 0x141395521: mov r13, r9
    r13 = v8254;

    // 0x141395524: sub r13, rsi
    r13 = t400;

    // 0x141395527: sub rcx, r11
    rcx = t401;

    // 0x14139552a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6649;

    // 0x14139552e: imul rcx, r9
    rcx = t402;

    // 0x141395532: sub r13, rcx
    r13 = t403;

    // 0x14139553f: add rsi, r13
    rsi = t404;

    // 0x141395542: imul r15, rbx
    r15 = t405;

    // 0x141395546: sub r12, r15
    r12 = t406;

    // 0x141395549: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4246;

    // 0x141395550: imul r12, r13
    r12 = t407;

    // 0x141395554: sub r8, qword ptr [rbp - 0x20]
    r8 = t408;

    // 0x141395558: imul r8, r9
    r8 = t409;

    // 0x14139555c: sub rax, r8
    rax = t410;

    // 0x14139555f: imul rax, r13
    rax = t411;

    // 0x141395563: imul rsi, r13
    rsi = t412;

    // 0x141395567: or r13, r9
    r13 = t413;

    // 0x14139556a: mov r11, qword ptr [rbp - 0x58]
    r11 = v7613;

    // 0x14139556e: imul r11, r13
    r11 = t414;

    // 0x141395572: add r11, qword ptr [rbp - 0x48]
    r11 = t415;

    // 0x141395576: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2673;

    // 0x14139558b: imul r13, qword ptr [rbp - 0xf8]
    r13 = t416;

    // 0x141395593: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7816;

    // 0x14139559a: add r11, r13
    r11 = t417;

    // 0x14139559d: add r11, qword ptr [rbp - 8]
    r11 = t418;

    // 0x1413955a1: add r11, r15
    r11 = t419;

    // 0x1413955a4: add r12, r11
    r12 = t420;

    // 0x1413955ae: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8007;

    // 0x1413955b5: add r11, qword ptr [rbp - 0x20]
    r11 = t421;

    // 0x1413955b9: add r11, r8
    r11 = t422;

    // 0x1413955bc: add rax, r11
    rax = t423;

    // 0x1413955cd: mov rax, qword ptr [rbp - 0x150]
    rax = v4280;

    // 0x1413955db: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x1413955e2: add rax, rdx
    rax = t424;

    // 0x1413955e5: add rax, qword ptr [rbp - 0x30]
    rax = t425;

    // 0x1413955e9: add rax, rcx
    rax = t426;

    // 0x1413955ec: add rsi, rax
    rsi = t427;

    // 0x1413955f6: mov r12, r9
    r12 = v8384;

    // 0x1413955f9: mov r8, qword ptr [rbp - 0x50]
    r8 = v6172;

    // 0x1413955fd: mov rax, qword ptr [rbp - 0x98]
    rax = v6395;

    // 0x14139561e: lea rcx, [r10 + rax]
    rcx = v8578;

    // 0x141395622: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4773;

    // 0x141395626: imul rcx, rsi
    rcx = v8580;

    // 0x14139562a: imul rsi, rdx
    rsi = v8570;

    // 0x14139562e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6488;

    // 0x141395635: sub rdi, r8
    rdi = t428;

    // 0x141395638: sub rdi, rsi
    rdi = t429;

    // 0x14139563b: mov r9, rdi
    r9 = v8602;

    // 0x141395648: add rdi, r9
    rdi = t430;

    // 0x141395658: mov r11, qword ptr [rbp - 0x70]
    r11 = v3273;

    // 0x14139565c: imul rdi, r11
    rdi = t431;

    // 0x141395660: sub rdx, rdi
    rdx = t432;

    // 0x141395663: add r8, rdi
    r8 = t433;

    // 0x141395670: add rsi, r8
    rsi = t434;

    // 0x141395673: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6607;

    // 0x141395677: imul rdx, rdi
    rdx = t435;

    // 0x14139567b: add rsi, rdx
    rsi = t436;

    // 0x141395689: mov r9, qword ptr [rbp - 0x38]
    r9 = v2890;

    // 0x14139568d: imul r9, r10
    r9 = t437;

    // 0x141395691: sub r10, r9
    r10 = t438;

    // 0x14139569e: add rdx, r10
    rdx = t439;

    // 0x1413956a1: imul rdx, r11
    rdx = t440;

    // 0x1413956a5: sub r10, rdx
    r10 = t441;

    // 0x1413956a8: mov rsi, r10
    rsi = v8739;

    // 0x1413956ab: imul rsi, qword ptr [rbp - 0x28]
    rsi = t442;

    // 0x1413956b0: sub r10, rsi
    r10 = t443;

    // 0x1413956b3: add rax, r10
    rax = t444;

    // 0x1413956b6: imul rax, rdi
    rax = t445;

    // 0x1413956ba: sub r10, rax
    r10 = t446;

    // 0x1413956bd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6649;

    // 0x1413956c1: imul rdi, r10
    rdi = t447;

    // 0x1413956c5: sub r10, rdi
    r10 = t448;

    // 0x1413956c8: mov r11, rdi
    r11 = v8783;

    // 0x1413956d5: add rdi, r10
    rdi = t449;

    // 0x1413956d8: imul rdi, qword ptr [rbp - 0xe8]
    rdi = v8799;

    // 0x1413956e0: sub r10, rdi
    r10 = t450;

    // 0x1413956ed: add r8, r10
    r8 = t451;

    // 0x1413956f0: imul r8, qword ptr [rbp - 0xf0]
    r8 = t452;

    // 0x1413956f8: add r14, qword ptr [rbp - 0xe0]
    r14 = v4308;

    // 0x141395702: add r14, r9
    r14 = t453;

    // 0x141395705: add r14, rdx
    r14 = t454;

    // 0x141395708: add r14, rsi
    r14 = t455;

    // 0x14139570b: add r14, rax
    r14 = t456;

    // 0x14139570e: add r14, r11
    r14 = t457;

    // 0x141395711: add r14, rdi
    r14 = t458;

    // 0x141395714: add r14, r8
    r14 = t459;

    // 0x141395721: add rax, r14
    rax = t460;

    // 0x141395724: add rax, qword ptr [rbp - 0x90]
    rax = t461;

    // 0x141395732: pop rbp
    rbp = v2057;

    // 0x1403b00db: mov rsp, r12
    rsp = v8554;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7131;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8376;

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
    r9 = v8429;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8466;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7903;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8496;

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
    rdx = v8535;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b00eb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t476;
    *(uint8_t*)0x7fff001fee96 = t477;
    *(uint8_t*)0x7fff001fee95 = t478;
    *(uint8_t*)0x7fff001fee94 = t479;
    *(uint8_t*)0x7fff001fee93 = t480;
    *(uint8_t*)0x7fff001fee92 = t481;
    *(uint8_t*)0x7fff001fee91 = t482;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t483;
    *(uint8_t*)0x7fff001feece = t484;
    *(uint8_t*)0x7fff001feecd = t485;
    *(uint8_t*)0x7fff001feecc = t486;
    *(uint8_t*)0x7fff001feecb = t487;
    *(uint8_t*)0x7fff001feeca = t488;
    *(uint8_t*)0x7fff001feec9 = t489;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t511;
    *(uint8_t*)0x7fff001fef46 = t512;
    *(uint8_t*)0x7fff001fef45 = t513;
    *(uint8_t*)0x7fff001fef44 = t514;
    *(uint8_t*)0x7fff001fef43 = t515;
    *(uint8_t*)0x7fff001fef42 = t516;
    *(uint8_t*)0x7fff001fef41 = t517;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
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

    // 0x140410f7c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000f204: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000f215: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413943f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141394405: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t546;
    *(uint8_t*)0x7fff001fedde = t547;
    *(uint8_t*)0x7fff001feddd = t548;
    *(uint8_t*)0x7fff001feddc = t549;
    *(uint8_t*)0x7fff001feddb = t550;
    *(uint8_t*)0x7fff001fedda = t551;
    *(uint8_t*)0x7fff001fedd9 = t552;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141394411: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t553;
    *(uint8_t*)0x7fff001fed3e = t554;
    *(uint8_t*)0x7fff001fed3d = t555;
    *(uint8_t*)0x7fff001fed3c = t556;
    *(uint8_t*)0x7fff001fed3b = t557;
    *(uint8_t*)0x7fff001fed3a = t558;
    *(uint8_t*)0x7fff001fed39 = t559;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x141394420: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x14139442c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t560;
    *(uint8_t*)0x7fff001fed76 = t561;
    *(uint8_t*)0x7fff001fed75 = t562;
    *(uint8_t*)0x7fff001fed74 = t563;
    *(uint8_t*)0x7fff001fed73 = t564;
    *(uint8_t*)0x7fff001fed72 = t565;
    *(uint8_t*)0x7fff001fed71 = t566;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x141394445: movzx edx, cl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x141394448: or edx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14139444a: mov ecx, esi
    *(bytes<0>*)<sym> = t570;

    // 0x14139444c: and ecx, 1
    *(bytes<0>*)<sym> = t571;

    // 0x14139444f: and edx, 1
    *(bytes<0>*)<sym> = t572;

    // 0x141394455: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x141394459: movzx ecx, al
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x1413944dd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t582;
    *(uint8_t*)0x7fff001fedee = t583;
    *(uint8_t*)0x7fff001feded = t584;
    *(uint8_t*)0x7fff001fedec = t585;
    *(uint8_t*)0x7fff001fedeb = t586;
    *(uint8_t*)0x7fff001fedea = t587;
    *(uint8_t*)0x7fff001fede9 = t588;
    *(uint64_t*)0x7fff001fede8 = v2967;

    // 0x14139450c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3098;

    // 0x14139451a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t589;
    *(uint8_t*)0x7fff001fed96 = t590;
    *(uint8_t*)0x7fff001fed95 = t591;
    *(uint8_t*)0x7fff001fed94 = t592;
    *(uint8_t*)0x7fff001fed93 = t593;
    *(uint8_t*)0x7fff001fed92 = t594;
    *(uint8_t*)0x7fff001fed91 = t595;
    *(uint64_t*)0x7fff001fed90 = v3005;

    // 0x141394545: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3155;

    // 0x141394598: cmp r10, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x1413945a5: and r14d, esi
    *(bytes<0>*)<sym> = t597;

    // 0x1413945a8: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v3273;

    // 0x1413946b6: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t605;
    *(uint8_t*)0x7fff001fecee = t606;
    *(uint8_t*)0x7fff001feced = t607;
    *(uint8_t*)0x7fff001fecec = t608;
    *(uint8_t*)0x7fff001feceb = t609;
    *(uint8_t*)0x7fff001fecea = t610;
    *(uint8_t*)0x7fff001fece9 = t611;
    *(uint64_t*)0x7fff001fece8 = v3580;

    // 0x1413946cd: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t612;
    *(uint8_t*)0x7fff001fed86 = t613;
    *(uint8_t*)0x7fff001fed85 = t614;
    *(uint8_t*)0x7fff001fed84 = t615;
    *(uint8_t*)0x7fff001fed83 = t616;
    *(uint8_t*)0x7fff001fed82 = t617;
    *(uint8_t*)0x7fff001fed81 = t618;
    *(uint64_t*)0x7fff001fed80 = v3604;

    // 0x1413946e1: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t619;
    *(uint8_t*)0x7fff001fecf6 = t620;
    *(uint8_t*)0x7fff001fecf5 = t621;
    *(uint8_t*)0x7fff001fecf4 = t622;
    *(uint8_t*)0x7fff001fecf3 = t623;
    *(uint8_t*)0x7fff001fecf2 = t624;
    *(uint8_t*)0x7fff001fecf1 = t625;
    *(uint64_t*)0x7fff001fecf0 = v3291;

    // 0x1413946eb: cmp rsi, r10
    *(bytes<0>*)<sym> = t626;

    // 0x1413946ee: mov esi, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1413946f1: adc esi, -1
    *(bytes<0>*)<sym> = t628;

    // 0x1413946f4: shr esi, 0x19
    *(bytes<0>*)<sym> = t629;

    // 0x1413946f7: and esi, 1
    *(bytes<0>*)<sym> = t630;

    // 0x1413946fe: mov r10d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141394710: mov ebx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141394722: movzx esi, bl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x141394725: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t634;
    *(uint8_t*)0x7fff001fee0e = t635;
    *(uint8_t*)0x7fff001fee0d = t636;
    *(uint8_t*)0x7fff001fee0c = t637;
    *(uint8_t*)0x7fff001fee0b = t638;
    *(uint8_t*)0x7fff001fee0a = t639;
    *(uint8_t*)0x7fff001fee09 = t640;
    *(uint64_t*)0x7fff001fee08 = v3764;

    // 0x14139473d: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x16fe2afd0f9640b4;

    // 0x14139474a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3082;

    // 0x141394751: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3815;

    // 0x1413947e1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t641;
    *(uint8_t*)0x7fff001feda6 = t642;
    *(uint8_t*)0x7fff001feda5 = t643;
    *(uint8_t*)0x7fff001feda4 = t644;
    *(uint8_t*)0x7fff001feda3 = t645;
    *(uint8_t*)0x7fff001feda2 = t646;
    *(uint8_t*)0x7fff001feda1 = t647;
    *(uint64_t*)0x7fff001feda0 = v3900;

    // 0x14139481a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t648;
    *(uint8_t*)0x7fff001fedae = t649;
    *(uint8_t*)0x7fff001fedad = t650;
    *(uint8_t*)0x7fff001fedac = t651;
    *(uint8_t*)0x7fff001fedab = t652;
    *(uint8_t*)0x7fff001fedaa = t653;
    *(uint8_t*)0x7fff001feda9 = t654;
    *(uint64_t*)0x7fff001feda8 = v3987;

    // 0x14139486d: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3800;

    // 0x141394881: and eax, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x141394883: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t656;
    *(uint8_t*)0x7fff001fed46 = t657;
    *(uint8_t*)0x7fff001fed45 = t658;
    *(uint8_t*)0x7fff001fed44 = t659;
    *(uint8_t*)0x7fff001fed43 = t660;
    *(uint8_t*)0x7fff001fed42 = t661;
    *(uint8_t*)0x7fff001fed41 = t662;
    *(uint64_t*)0x7fff001fed40 = v4213;

    // 0x14139488d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4231;

    // 0x14139489a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t663;
    *(uint8_t*)0x7fff001fed7e = t664;
    *(uint8_t*)0x7fff001fed7d = t665;
    *(uint8_t*)0x7fff001fed7c = t666;
    *(uint8_t*)0x7fff001fed7b = t667;
    *(uint8_t*)0x7fff001fed7a = t668;
    *(uint8_t*)0x7fff001fed79 = t669;
    *(uint64_t*)0x7fff001fed78 = v4246;

    // 0x1413948c5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4280;

    // 0x1413948d0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x45;
    *(uint8_t*)0x7fff001fed5e = 0x34;
    *(uint8_t*)0x7fff001fed5d = 0xd9;
    *(uint8_t*)0x7fff001fed5c = 0xa4;
    *(uint8_t*)0x7fff001fed5b = 0x9c;
    *(uint8_t*)0x7fff001fed5a = 0xba;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v4295;

    // 0x1413948df: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4308;

    // 0x1413948ee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t670;
    *(uint8_t*)0x7fff001fedb6 = t671;
    *(uint8_t*)0x7fff001fedb5 = t672;
    *(uint8_t*)0x7fff001fedb4 = t673;
    *(uint8_t*)0x7fff001fedb3 = t674;
    *(uint8_t*)0x7fff001fedb2 = t675;
    *(uint8_t*)0x7fff001fedb1 = t676;
    *(uint64_t*)0x7fff001fedb0 = v4321;

    // 0x1413948fa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t677;
    *(uint8_t*)0x7fff001fed8e = t678;
    *(uint8_t*)0x7fff001fed8d = t679;
    *(uint8_t*)0x7fff001fed8c = t680;
    *(uint8_t*)0x7fff001fed8b = t681;
    *(uint8_t*)0x7fff001fed8a = t682;
    *(uint8_t*)0x7fff001fed89 = t683;
    *(uint64_t*)0x7fff001fed88 = v4334;

    // 0x141394909: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t684;
    *(uint8_t*)0x7fff001fee1e = t685;
    *(uint8_t*)0x7fff001fee1d = t686;
    *(uint8_t*)0x7fff001fee1c = t687;
    *(uint8_t*)0x7fff001fee1b = t688;
    *(uint8_t*)0x7fff001fee1a = t689;
    *(uint8_t*)0x7fff001fee19 = t690;
    *(uint64_t*)0x7fff001fee18 = v4347;

    // 0x14139498d: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4419;

    // 0x141394a02: movzx eax, cl
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x141394a05: and eax, 1
    *(bytes<0>*)<sym> = t693;

    // 0x141394a0a: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = t694;
    *(uint8_t*)0x7fff001fed6e = t695;
    *(uint8_t*)0x7fff001fed6d = t696;
    *(uint8_t*)0x7fff001fed6c = t697;
    *(uint32_t*)0x7fff001fed6c = v4620;

    // 0x141394a16: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x74;
    *(uint8_t*)0x7fff001fed0e = 0xf3;
    *(uint8_t*)0x7fff001fed0d = 0x3c;
    *(uint8_t*)0x7fff001fed0c = 0x59;
    *(uint8_t*)0x7fff001fed0b = 0xb;
    *(uint8_t*)0x7fff001fed0a = 0x9c;
    *(uint8_t*)0x7fff001fed09 = 0xd4;
    *(uint64_t*)0x7fff001fed08 = v4475;

    // 0x141394a31: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4673;

    // 0x141394a86: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4773;

    // 0x141394a9e: and r10d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x141394aa1: or r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t699;

    // 0x141394ac2: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4853;

    // 0x141394adb: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141394b0a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t700;
    *(uint8_t*)0x7fff001fedf6 = t701;
    *(uint8_t*)0x7fff001fedf5 = t702;
    *(uint8_t*)0x7fff001fedf4 = t703;
    *(uint8_t*)0x7fff001fedf3 = t704;
    *(uint8_t*)0x7fff001fedf2 = t705;
    *(uint8_t*)0x7fff001fedf1 = t706;
    *(uint64_t*)0x7fff001fedf0 = v4949;

    // 0x141394b17: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t707;
    *(uint8_t*)0x7fff001fed16 = t708;
    *(uint8_t*)0x7fff001fed15 = t709;
    *(uint8_t*)0x7fff001fed14 = t710;
    *(uint8_t*)0x7fff001fed13 = t711;
    *(uint8_t*)0x7fff001fed12 = t712;
    *(uint8_t*)0x7fff001fed11 = t713;
    *(uint64_t*)0x7fff001fed10 = v4984;

    // 0x141394b38: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0x44;
    *(uint8_t*)0x7fff001fed1d = 0xa7;
    *(uint8_t*)0x7fff001fed1c = 0xda;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xd3;
    *(uint8_t*)0x7fff001fed19 = 0xa6;
    *(uint64_t*)0x7fff001fed18 = v5014;

    // 0x141394b98: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t714;
    *(uint8_t*)0x7fff001fee26 = t715;
    *(uint8_t*)0x7fff001fee25 = t716;
    *(uint8_t*)0x7fff001fee24 = t717;
    *(uint8_t*)0x7fff001fee23 = t718;
    *(uint8_t*)0x7fff001fee22 = t719;
    *(uint8_t*)0x7fff001fee21 = t720;
    *(uint64_t*)0x7fff001fee20 = v5132;

    // 0x141394ba9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t721;
    *(uint8_t*)0x7fff001fed26 = t722;
    *(uint8_t*)0x7fff001fed25 = t723;
    *(uint8_t*)0x7fff001fed24 = t724;
    *(uint8_t*)0x7fff001fed23 = t725;
    *(uint8_t*)0x7fff001fed22 = t726;
    *(uint8_t*)0x7fff001fed21 = t727;
    *(uint64_t*)0x7fff001fed20 = v5169;

    // 0x141394c12: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t728;
    *(uint8_t*)0x7fff001fee2e = t729;
    *(uint8_t*)0x7fff001fee2d = t730;
    *(uint8_t*)0x7fff001fee2c = t731;
    *(uint8_t*)0x7fff001fee2b = t732;
    *(uint8_t*)0x7fff001fee2a = t733;
    *(uint8_t*)0x7fff001fee29 = t734;
    *(uint64_t*)0x7fff001fee28 = v5296;

    // 0x141394c1f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t735;
    *(uint8_t*)0x7fff001fedbe = t736;
    *(uint8_t*)0x7fff001fedbd = t737;
    *(uint8_t*)0x7fff001fedbc = t738;
    *(uint8_t*)0x7fff001fedbb = t739;
    *(uint8_t*)0x7fff001fedba = t740;
    *(uint8_t*)0x7fff001fedb9 = t741;
    *(uint64_t*)0x7fff001fedb8 = v5331;

    // 0x141394cb2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5525;

    // 0x141394cc2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t742;
    *(uint8_t*)0x7fff001fedf6 = t743;
    *(uint8_t*)0x7fff001fedf5 = t744;
    *(uint8_t*)0x7fff001fedf4 = t745;
    *(uint8_t*)0x7fff001fedf3 = t746;
    *(uint8_t*)0x7fff001fedf2 = t747;
    *(uint8_t*)0x7fff001fedf1 = t748;
    *(uint64_t*)0x7fff001fedf0 = v5544;

    // 0x141394cce: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t749;
    *(uint8_t*)0x7fff001fee26 = t750;
    *(uint8_t*)0x7fff001fee25 = t751;
    *(uint8_t*)0x7fff001fee24 = t752;
    *(uint8_t*)0x7fff001fee23 = t753;
    *(uint8_t*)0x7fff001fee22 = t754;
    *(uint8_t*)0x7fff001fee21 = t755;
    *(uint64_t*)0x7fff001fee20 = v5561;

    // 0x141394cda: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t756;
    *(uint8_t*)0x7fff001fee2e = t757;
    *(uint8_t*)0x7fff001fee2d = t758;
    *(uint8_t*)0x7fff001fee2c = t759;
    *(uint8_t*)0x7fff001fee2b = t760;
    *(uint8_t*)0x7fff001fee2a = t761;
    *(uint8_t*)0x7fff001fee29 = t762;
    *(uint64_t*)0x7fff001fee28 = v5578;

    // 0x141394cf9: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5604;

    // 0x141394d03: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t763;
    *(uint8_t*)0x7fff001fed36 = t764;
    *(uint8_t*)0x7fff001fed35 = t765;
    *(uint8_t*)0x7fff001fed34 = t766;
    *(uint8_t*)0x7fff001fed33 = t767;
    *(uint8_t*)0x7fff001fed32 = t768;
    *(uint8_t*)0x7fff001fed31 = t769;
    *(uint64_t*)0x7fff001fed30 = v5622;

    // 0x141394d22: cmp r10, rdi
    *(bytes<0>*)<sym> = v5417;

    // 0x141394d34: cmp rcx, rdi
    *(bytes<0>*)<sym> = v5474;

    // 0x141394d4c: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x51;
    *(uint8_t*)0x7fff001fecd6 = 0x44;
    *(uint8_t*)0x7fff001fecd5 = 0xa7;
    *(uint8_t*)0x7fff001fecd4 = 0xda;
    *(uint8_t*)0x7fff001fecd3 = 0xda;
    *(uint8_t*)0x7fff001fecd2 = 0xd3;
    *(uint8_t*)0x7fff001fecd1 = 0xa6;
    *(uint64_t*)0x7fff001fecd0 = v5741;

    // 0x141394d6b: cmp rsi, qword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = v5798;

    // 0x141394d75: adc eax, r15d
    *(bytes<0>*)<sym> = t770;

    // 0x141394d87: cmp rsi, r8
    *(bytes<0>*)<sym> = t771;

    // 0x141394d8a: sbb eax, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x141394da2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t773;
    *(uint8_t*)0x7fff001fedf6 = t774;
    *(uint8_t*)0x7fff001fedf5 = t775;
    *(uint8_t*)0x7fff001fedf4 = t776;
    *(uint8_t*)0x7fff001fedf3 = t777;
    *(uint8_t*)0x7fff001fedf2 = t778;
    *(uint8_t*)0x7fff001fedf1 = t779;
    *(uint64_t*)0x7fff001fedf0 = v5866;

    // 0x141394eac: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x1a;
    *(uint8_t*)0x7fff001fede6 = 0x83;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0x40;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0x73;
    *(uint8_t*)0x7fff001fede1 = 0xd6;
    *(uint64_t*)0x7fff001fede0 = v6172;

    // 0x141394ec2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xfc;
    *(uint8_t*)0x7fff001fedb6 = 0x9d;
    *(uint8_t*)0x7fff001fedb5 = 0x77;
    *(uint8_t*)0x7fff001fedb4 = 0xbc;
    *(uint8_t*)0x7fff001fedb3 = 0xdc;
    *(uint8_t*)0x7fff001fedb2 = 0xdf;
    *(uint8_t*)0x7fff001fedb1 = 0xf3;
    *(uint64_t*)0x7fff001fedb0 = v6207;

    // 0x141394ef7: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = t780;
    *(uint8_t*)0x7fff001ff00e = t781;
    *(uint8_t*)0x7fff001ff00d = t782;
    *(uint8_t*)0x7fff001ff00c = t783;
    *(uint8_t*)0x7fff001ff00b = t784;
    *(uint8_t*)0x7fff001ff00a = t785;
    *(uint8_t*)0x7fff001ff009 = t786;
    *(uint64_t*)0x7fff001ff008 = v5924;

    // 0x141394f12: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x43;
    *(uint8_t*)0x7fff001fedbd = 0xea;
    *(uint8_t*)0x7fff001fedbc = 0xcd;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xc5;
    *(uint8_t*)0x7fff001fedb9 = 0x50;
    *(uint64_t*)0x7fff001fedb8 = v6302;

    // 0x141394f23: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6324;

    // 0x141394f5e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xd1;
    *(uint8_t*)0x7fff001fed9e = 0x86;
    *(uint8_t*)0x7fff001fed9d = 0x35;
    *(uint8_t*)0x7fff001fed9c = 0x7d;
    *(uint8_t*)0x7fff001fed9b = 0xbc;
    *(uint8_t*)0x7fff001fed9a = 0x5b;
    *(uint8_t*)0x7fff001fed99 = 0xa5;
    *(uint64_t*)0x7fff001fed98 = v6395;

    // 0x141394fb3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t787;
    *(uint8_t*)0x7fff001fed96 = t788;
    *(uint8_t*)0x7fff001fed95 = t789;
    *(uint8_t*)0x7fff001fed94 = t790;
    *(uint8_t*)0x7fff001fed93 = t791;
    *(uint8_t*)0x7fff001fed92 = t792;
    *(uint8_t*)0x7fff001fed91 = t793;
    *(uint64_t*)0x7fff001fed90 = v6488;

    // 0x141395009: and eax, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x14139500c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t795;
    *(uint8_t*)0x7fff001fee26 = t796;
    *(uint8_t*)0x7fff001fee25 = t797;
    *(uint8_t*)0x7fff001fee24 = t798;
    *(uint8_t*)0x7fff001fee23 = t799;
    *(uint8_t*)0x7fff001fee22 = t800;
    *(uint8_t*)0x7fff001fee21 = t801;
    *(uint64_t*)0x7fff001fee20 = v6607;

    // 0x14139501a: mov eax, ebx
    *(bytes<0>*)<sym> = t802;

    // 0x14139501c: and eax, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x14139501f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t804;
    *(uint8_t*)0x7fff001fee1e = t805;
    *(uint8_t*)0x7fff001fee1d = t806;
    *(uint8_t*)0x7fff001fee1c = t807;
    *(uint8_t*)0x7fff001fee1b = t808;
    *(uint8_t*)0x7fff001fee1a = t809;
    *(uint8_t*)0x7fff001fee19 = t810;
    *(uint64_t*)0x7fff001fee18 = v6649;

    // 0x1413950d0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t811;
    *(uint8_t*)0x7fff001feda6 = t812;
    *(uint8_t*)0x7fff001feda5 = t813;
    *(uint8_t*)0x7fff001feda4 = t814;
    *(uint8_t*)0x7fff001feda3 = t815;
    *(uint8_t*)0x7fff001feda2 = t816;
    *(uint8_t*)0x7fff001feda1 = t817;
    *(uint64_t*)0x7fff001feda0 = v6883;

    // 0x141395104: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t818;
    *(uint8_t*)0x7fff001fedae = t819;
    *(uint8_t*)0x7fff001fedad = t820;
    *(uint8_t*)0x7fff001fedac = t821;
    *(uint8_t*)0x7fff001fedab = t822;
    *(uint8_t*)0x7fff001fedaa = t823;
    *(uint8_t*)0x7fff001feda9 = t824;
    *(uint64_t*)0x7fff001feda8 = v6950;

    // 0x141395196: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t825;
    *(uint8_t*)0x7fff001fee46 = t826;
    *(uint8_t*)0x7fff001fee45 = t827;
    *(uint8_t*)0x7fff001fee44 = t828;
    *(uint8_t*)0x7fff001fee43 = t829;
    *(uint8_t*)0x7fff001fee42 = t830;
    *(uint8_t*)0x7fff001fee41 = t831;
    *(uint64_t*)0x7fff001fee40 = v6891;

    // 0x141395199: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t832;
    *(uint8_t*)0x7fff001fee4e = t833;
    *(uint8_t*)0x7fff001fee4d = t834;
    *(uint8_t*)0x7fff001fee4c = t835;
    *(uint8_t*)0x7fff001fee4b = t836;
    *(uint8_t*)0x7fff001fee4a = t837;
    *(uint8_t*)0x7fff001fee49 = t838;
    *(uint64_t*)0x7fff001fee48 = v7131;

    // 0x1413951b6: cmp rax, 1
    *(bytes<0>*)<sym> = t839;

    // 0x1413951c1: mov esi, r13d
    *(bytes<0>*)<sym> = t840;

    // 0x1413951c4: adc esi, 0
    *(bytes<0>*)<sym> = t841;

    // 0x141395296: cmp r8, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t842;

    // 0x14139529d: adc edi, r13d
    *(bytes<0>*)<sym> = t843;

    // 0x141395301: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t844;
    *(uint8_t*)0x7fff001fedee = t845;
    *(uint8_t*)0x7fff001feded = t846;
    *(uint8_t*)0x7fff001fedec = t847;
    *(uint8_t*)0x7fff001fedeb = t848;
    *(uint8_t*)0x7fff001fedea = t849;
    *(uint8_t*)0x7fff001fede9 = t850;
    *(uint64_t*)0x7fff001fede8 = v7594;

    // 0x141395308: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t851;
    *(uint8_t*)0x7fff001fedde = t852;
    *(uint8_t*)0x7fff001feddd = t853;
    *(uint8_t*)0x7fff001feddc = t854;
    *(uint8_t*)0x7fff001feddb = t855;
    *(uint8_t*)0x7fff001fedda = t856;
    *(uint8_t*)0x7fff001fedd9 = t857;
    *(uint64_t*)0x7fff001fedd8 = v7613;

    // 0x14139537c: and edi, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x14139537e: or edi, edx
    *(bytes<0>*)<sym> = t858;

    // 0x141395380: movzx ecx, cl
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x141395383: and edi, ecx
    *(bytes<0>*)<sym> = t861;

    // 0x141395385: or ecx, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x141395387: or edi, r13d
    *(bytes<0>*)<sym> = t863;

    // 0x14139538a: and edi, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x1413953c4: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t865;
    *(uint8_t*)0x7fff001fed8e = t866;
    *(uint8_t*)0x7fff001fed8d = t867;
    *(uint8_t*)0x7fff001fed8c = t868;
    *(uint8_t*)0x7fff001fed8b = t869;
    *(uint8_t*)0x7fff001fed8a = t870;
    *(uint8_t*)0x7fff001fed89 = t871;
    *(uint64_t*)0x7fff001fed88 = v7816;

    // 0x1413953e0: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t872;
    *(uint8_t*)0x7fff001fee2e = t873;
    *(uint8_t*)0x7fff001fee2d = t874;
    *(uint8_t*)0x7fff001fee2c = t875;
    *(uint8_t*)0x7fff001fee2b = t876;
    *(uint8_t*)0x7fff001fee2a = t877;
    *(uint8_t*)0x7fff001fee29 = t878;
    *(uint64_t*)0x7fff001fee28 = v7845;

    // 0x14139545f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t879;
    *(uint8_t*)0x7fff001fed86 = t880;
    *(uint8_t*)0x7fff001fed85 = t881;
    *(uint8_t*)0x7fff001fed84 = t882;
    *(uint8_t*)0x7fff001fed83 = t883;
    *(uint8_t*)0x7fff001fed82 = t884;
    *(uint8_t*)0x7fff001fed81 = t885;
    *(uint64_t*)0x7fff001fed80 = v8007;

    // 0x141395488: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t886;
    *(uint8_t*)0x7fff001fee16 = t887;
    *(uint8_t*)0x7fff001fee15 = t888;
    *(uint8_t*)0x7fff001fee14 = t889;
    *(uint8_t*)0x7fff001fee13 = t890;
    *(uint8_t*)0x7fff001fee12 = t891;
    *(uint8_t*)0x7fff001fee11 = t892;
    *(uint64_t*)0x7fff001fee10 = v8072;

    // 0x14139551d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t893;
    *(uint8_t*)0x7fff001fee06 = t894;
    *(uint8_t*)0x7fff001fee05 = t895;
    *(uint8_t*)0x7fff001fee04 = t896;
    *(uint8_t*)0x7fff001fee03 = t897;
    *(uint8_t*)0x7fff001fee02 = t898;
    *(uint8_t*)0x7fff001fee01 = t899;
    *(uint64_t*)0x7fff001fee00 = v8262;

    // 0x14139557d: mov qword ptr [r9 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t900;
    *(uint8_t*)0x7fff001fee76 = t901;
    *(uint8_t*)0x7fff001fee75 = t902;
    *(uint8_t*)0x7fff001fee74 = t903;
    *(uint8_t*)0x7fff001fee73 = t904;
    *(uint8_t*)0x7fff001fee72 = t905;
    *(uint8_t*)0x7fff001fee71 = t906;
    *(uint64_t*)0x7fff001fee70 = v8376;

    // 0x1413955a7: mov qword ptr [r9 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t907;
    *(uint8_t*)0x7fff001fef2e = t908;
    *(uint8_t*)0x7fff001fef2d = t909;
    *(uint8_t*)0x7fff001fef2c = t910;
    *(uint8_t*)0x7fff001fef2b = t911;
    *(uint8_t*)0x7fff001fef2a = t912;
    *(uint8_t*)0x7fff001fef29 = t913;
    *(uint64_t*)0x7fff001fef28 = v8429;

    // 0x1413955bf: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t914;
    *(uint8_t*)0x7fff001fef36 = t915;
    *(uint8_t*)0x7fff001fef35 = t916;
    *(uint8_t*)0x7fff001fef34 = t917;
    *(uint8_t*)0x7fff001fef33 = t918;
    *(uint8_t*)0x7fff001fef32 = t919;
    *(uint8_t*)0x7fff001fef31 = t920;
    *(uint64_t*)0x7fff001fef30 = v8466;

    // 0x1413955c6: mov qword ptr [r9 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t921;
    *(uint8_t*)0x7fff001fef46 = t922;
    *(uint8_t*)0x7fff001fef45 = t923;
    *(uint8_t*)0x7fff001fef44 = t924;
    *(uint8_t*)0x7fff001fef43 = t925;
    *(uint8_t*)0x7fff001fef42 = t926;
    *(uint8_t*)0x7fff001fef41 = t927;
    *(uint64_t*)0x7fff001fef40 = v7903;

    // 0x1413955d4: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8496;

    // 0x1413955ef: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t928;
    *(uint8_t*)0x7fff001fefb6 = t929;
    *(uint8_t*)0x7fff001fefb5 = t930;
    *(uint8_t*)0x7fff001fefb4 = t931;
    *(uint8_t*)0x7fff001fefb3 = t932;
    *(uint8_t*)0x7fff001fefb2 = t933;
    *(uint8_t*)0x7fff001fefb1 = t934;
    *(uint64_t*)0x7fff001fefb0 = v8535;

    // 0x14139567e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t935;
    *(uint8_t*)0x7fff001fefde = t936;
    *(uint8_t*)0x7fff001fefdd = t937;
    *(uint8_t*)0x7fff001fefdc = t938;
    *(uint8_t*)0x7fff001fefdb = t939;
    *(uint8_t*)0x7fff001fefda = t940;
    *(uint8_t*)0x7fff001fefd9 = t941;
    *(uint64_t*)0x7fff001fefd8 = v8684;

    // 0x1403b00de: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1403b00e3;

    // 0x1403b00eb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1403b00ef;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;
```

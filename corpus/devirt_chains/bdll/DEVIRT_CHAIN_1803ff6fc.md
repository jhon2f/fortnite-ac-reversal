# Devirtualized pseudocode — chain bdll_1803ff6fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff6fc` |
| seed | `0x6beb94dcc06aa6a2` |
| insns_emulated | `4000` |
| expected_insns | `1408` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948860` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1364 |
| raw mem_writes | 6573 |
| stmts after lifting | 3087 |
| constant-only writes before fold | 1433 |
| constant-only writes after fold  | 1433 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 870 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948862
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v2982 & v2980)
    t3 = -(v3017)
    t4 = (v3019 & v2980)
    t5 = (v3034 - v3004)
    t6 = (v3044 >> 0x25)
    t7 = (v3064 >> 0x25)
    t8 = zext<?>(v3081)
    t9 = zext<?>(v3084)
   t10 = zext<?>(v3093)
   t11 = (v3036 & v2980)
   t12 = zext<?>(v3117)
   t13 = (v3118 << 0x25)
   t14 = (v3126 | v3102)
   t15 = (v3142 ^ v3140)
   t16 = (v3146 * v3140)
   t17 = (v3187 >> 0x36)
   t18 = (v3198 >> 0x20)
   t19 = zext<?>(v3207)
   t20 = (v3200 >> (zext<64>(extract<7:0>(v3191)) & 0x3f))
   t21 = (v3219 ^ v3217)
   t22 = (v3223 * v3217)
   t23 = (v3234 >> 0x36)
   t24 = (v3245 >> 0x20)
   t25 = zext<?>(v3254)
   t26 = (v3247 >> (zext<64>(extract<7:0>(v3238)) & 0x3f))
   t27 = (v3210 ^ v3153)
   t28 = (v3264 * v3140)
   t29 = (v3257 ^ v3230)
   t30 = (v3284 ^ v3282)
   t31 = (v3297 * v3282)
   t32 = (v3308 >> 0x36)
   t33 = (v3275 * v3217)
   t34 = (v3327 >> 0x20)
   t35 = zext<?>(v3336)
   t36 = (v3329 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t37 = (v3348 ^ v3346)
   t38 = (v3350 * v3346)
   t39 = (v3361 >> 0x36)
   t40 = (v3339 ^ v3304)
   t41 = (v3372 * v3282)
   t42 = (v3383 >> 0x20)
   t43 = zext<?>(v3392)
   t44 = (v3385 >> (zext<64>(extract<7:0>(v3365)) & 0x3f))
   t45 = (v3395 ^ v3357)
   t46 = (v3402 * v3346)
   t47 = (v3323 ^ v3271)
   t48 = (v3379 ^ v3271)
   t49 = (v3409 ^ v3271)
   t50 = concat(0x0, ((v3467 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3467 == 1) ? 0x1 : 0x0))
   t52 = (v3484 ^ v3431)
   t53 = concat(0x0, ((v3498 == 0) ? 0x1 : 0x0))
   t54 = (v3513 ^ v3424)
   t55 = concat(0x0, ((v3527 == 0) ? 0x1 : 0x0))
   t56 = (v3522 | v3493)
   t57 = concat(0x0, ((v3554 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3558)
   t59 = (v3577 * v3559)
   t60 = (v3579 + v2234)
   t61 = (v4301 * v3680)
   t62 = zext<?>(v4307)
   t63 = zext<?>(v4310)
   t64 = (v4336 >> 0x1f)
   t65 = concat(0x0, (((~(v4354) & ~(v4358)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4362)
   t67 = (v4371 << 0x1f)
   t68 = (v4381 | v4311)
   t69 = (v4303 >> 0x3e)
   t70 = zext<?>(v4417)
   t71 = concat(extract<63:8>(v4311), (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v4363), ((v4440 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, ((((~(v4354) & ~(v4358)) == 1) ? 0x1 : 0x0) & ((v4440 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v4354) & ~(v4358)) == 1) ? 0x1 : 0x0) & ((v4440 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((((~(v4354) & ~(v4358)) == 1) ? 0x1 : 0x0) & ((v4440 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4409)))
   t76 = zext<?>(v4467)
   t77 = (v4468 << 0x3e)
   t78 = (v4388 & v4477)
   t79 = (v4479 | v4470)
   t80 = (v4493 - v4486)
   t81 = (v5434 ^ v5432)
   t82 = (v5436 * v5432)
   t83 = (v5447 >> 0x36)
   t84 = (v5479 >> 0x20)
   t85 = zext<?>(v5488)
   t86 = (v5481 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
   t87 = (v5502 ^ v5498)
   t88 = (v5504 * v5498)
   t89 = (v5515 >> 0x36)
   t90 = (v5491 ^ v5443)
   t91 = (v5533 >> 0x20)
   t92 = zext<?>(v5542)
   t93 = (v5535 >> (zext<64>(extract<7:0>(v5519)) & 0x3f))
   t94 = (v5554 ^ v5552)
   t95 = (v5556 * v5552)
   t96 = (v5567 >> 0x36)
   t97 = (v5526 * v5432)
   t98 = (v5578 ^ v3271)
   t99 = (v5600 >> 0x20)
  t100 = zext<?>(v5609)
  t101 = (v5602 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
  t102 = (v5545 ^ v5511)
  t103 = (v5619 * v5498)
  t104 = (v5612 ^ v5563)
  t105 = (v5630 * v5552)
  t106 = (v5641 + v5582)
  t107 = (v5643 * v3559)
  t108 = (v5626 ^ v5637)
  t109 = concat(0x25ba89ce2c7626, ((v5670 == 1) ? 0x1 : 0x0))
  t110 = (v5680 ^ v5678)
  t111 = (v5682 * v5678)
  t112 = (v5693 >> 0x36)
  t113 = (v5704 >> 0x20)
  t114 = zext<?>(v5713)
  t115 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t116 = (v5716 ^ v5689)
  t117 = (v5723 * v5678)
  t118 = (v5730 ^ v5637)
  t119 = concat(0x0, ((v5756 == 1) ? 0x1 : 0x0))
  t120 = (v5775 ^ v5773)
  t121 = (v5777 * v5773)
  t122 = (v5788 >> 0x36)
  t123 = (v5799 >> 0x20)
  t124 = zext<?>(v5808)
  t125 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t126 = (v5811 ^ v5784)
  t127 = (v5818 * v5773)
  t128 = concat(0x0, (((v5756 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)))
  t129 = (v5825 ^ v5637)
  t130 = concat(0x0, ((v5858 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5862)
  t132 = (v5874 ^ v5872)
  t133 = (v5876 * v5872)
  t134 = (v5887 >> 0x36)
  t135 = (v5898 >> 0x20)
  t136 = zext<?>(v5907)
  t137 = (v5900 >> (zext<64>(extract<7:0>(v5891)) & 0x3f))
  t138 = (v5910 ^ v5883)
  t139 = (v5917 * v5872)
  t140 = (v5924 ^ v5637)
  t141 = (v5928 - v5651)
  t142 = (v5943 + v5935)
  t143 = zext<?>(v5954)
  t144 = zext<?>(v5957)
  t145 = (v5982 ^ v5978)
  t146 = (v5984 * v5978)
  t147 = (v5995 >> 0x2c)
  t148 = (v5945 * v5965)
  t149 = (v6010 >> 0x20)
  t150 = zext<?>(v6019)
  t151 = (v6012 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t152 = (v6031 ^ v6029)
  t153 = (v6035 * v6029)
  t154 = (v6046 >> 0x2c)
  t155 = (v6006 + v5651)
  t156 = (v6022 ^ v5991)
  t157 = (v6072 >> 0x20)
  t158 = zext<?>(v6081)
  t159 = (v6074 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
  t160 = (v6065 * v5978)
  t161 = (v6084 ^ v6042)
  t162 = (v6095 * v6029)
  t163 = (v6143 - v6057)
  t164 = (v6057 + v6155)
  t165 = (v6185 - v6159)
  t166 = (v6102 ^ v6091)
  t167 = concat(0x0, ((v6256 == 1) ? 0x1 : 0x0))
  t168 = (v6279 ^ v6277)
  t169 = (v6281 * v6277)
  t170 = (v6292 >> 0x2c)
  t171 = (v6303 >> 0x20)
  t172 = zext<?>(v6312)
  t173 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
  t174 = (v6315 ^ v6288)
  t175 = (v6322 * v6277)
  t176 = (v6329 ^ v6091)
  t177 = concat(0x0, ((v6355 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6359)
  t179 = (v6375 ^ v6373)
  t180 = (v6377 * v6373)
  t181 = (v6388 >> 0x2c)
  t182 = (v6399 >> 0x20)
  t183 = zext<?>(v6408)
  t184 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t185 = (v6411 ^ v6384)
  t186 = (v6418 * v6373)
  t187 = zext<?>(v6429)
  t188 = concat(extract<63:8>(v6430), (((v6256 == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)))
  t189 = concat(extract<63:8>(v6430), ((((v6256 == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) & 0x1))
  t190 = (v6425 ^ v6091)
  t191 = concat(0x0, ((v6468 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v6472)
  t193 = (v6488 ^ v6486)
  t194 = (v6490 * v6486)
  t195 = (v6501 >> 0x2c)
  t196 = (v6512 >> 0x20)
  t197 = zext<?>(v6521)
  t198 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t199 = (v6524 ^ v6497)
  t200 = (v6531 * v6486)
  t201 = (v6538 ^ v6091)
  t202 = (v6542 - v6145)
  t203 = (v6560 - v6161)
  t204 = (v6586 + v6578)
  t205 = zext<?>(v6597)
  t206 = zext<?>(v6600)
  t207 = (v6625 ^ v6621)
  t208 = (v6627 * v6621)
  t209 = (v6657 >> 0x3c)
  t210 = (v6588 * v6608)
  t211 = (v6683 + v6159)
  t212 = (v6704 - v6696)
  t213 = (v6714 >> 0x20)
  t214 = zext<?>(v6723)
  t215 = (v6716 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t216 = (v6735 ^ v6733)
  t217 = (v6737 * v6733)
  t218 = (v6748 >> 0x3c)
  t219 = (v6726 ^ v6634)
  t220 = (v6759 * v6621)
  t221 = (v6770 >> 0x20)
  t222 = zext<?>(v6779)
  t223 = (v6772 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t224 = (v6782 ^ v6744)
  t225 = (v6789 * v6733)
  t226 = (v6796 ^ v6766)
  t227 = (v6809 ^ v6807)
  t228 = (v6811 * v6807)
  t229 = (v6822 >> 0x3c)
  t230 = (v6833 ^ v6800)
  t231 = (v6842 >> 0x20)
  t232 = zext<?>(v6851)
  t233 = (v6844 >> (zext<64>(extract<7:0>(v6826)) & 0x3f))
  t234 = (v6854 ^ v6818)
  t235 = (v6861 * v6807)
  t236 = (v6868 ^ v6766)
  t237 = (v6879 ^ v6872)
  t238 = concat(extract<63:8>(v6033), 0x1)
  t239 = (v6881 | v6835)
  t240 = concat(extract<63:8>(v6872), ((v6912 == 1) ? 0x1 : 0x0))
  t241 = (v6918 ^ v6916)
  t242 = (v6920 * v6916)
  t243 = (v6931 >> 0x3c)
  t244 = (v6942 >> 0x20)
  t245 = zext<?>(v6951)
  t246 = (v6944 >> (zext<64>(extract<7:0>(v6935)) & 0x3f))
  t247 = (v6954 ^ v6927)
  t248 = (v6974 * v6916)
  t249 = concat(extract<63:8>(v6872), (((v6912 == 1) ? 0x1 : 0x0) & 0x1))
  t250 = (v6981 ^ v6766)
  t251 = concat(0x0, ((v7007 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7014)
  t253 = zext<?>(v7017)
  t254 = (v7027 ^ v7025)
  t255 = (v7029 * v7025)
  t256 = (v7040 >> 0x3c)
  t257 = (v7053 | v7073)
  t258 = (v7093 | v7018)
  t259 = (v7095 | v7075)
  t260 = (v7111 | v7129)
  t261 = (v7149 * v7131)
  t262 = (v7155 + v7151)
  t263 = (v7157 * v6623)
  t264 = (v7169 >> 0x20)
  t265 = zext<?>(v7178)
  t266 = (v7171 >> (zext<64>(extract<7:0>(v7044)) & 0x3f))
  t267 = (v7181 ^ v7036)
  t268 = (v7205 * v7212)
  t269 = (v7214 ^ v6766)
  t270 = (v7236 - v6057)
  t271 = (v7238 - v6155)
  t272 = (v7254 - v6668)
  t273 = (v7262 - v6901)
  t274 = (v7278 + v7270)
  t275 = (v6159 + v3602)
  t276 = (v7288 + v6683)
  t277 = (v7296 + v6901)
  t278 = (v7280 * v7018)
  t279 = (v7304 + v7316)
  t280 = (v7318 + v7312)
  t281 = concat(extract<63:8>(v7036), 0xb4)
  t282 = zext<?>(v7360)
  t283 = concat(extract<63:8>(v7361), 0xb4)
  t284 = (v7385 + v7398)
  t285 = (v7414 * v7073)
  t286 = (v7434 * v7398)
  t287 = (v7442 + v7426)
  t288 = (v7400 - v7426)
  t289 = (v7436 - v7426)
  t290 = (v7462 + v7385)
  t291 = (v7446 + v7478)
  t292 = (v7470 - v7478)
  t293 = (v7490 * v7018)
  t294 = (v7498 + v7482)
  t295 = zext<?>(v7541)
  t296 = concat(extract<63:8>(v7542), (((v5858 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)))
  t297 = zext<?>(v7552)
  t298 = zext<?>(v7557)
  t299 = zext<?>(v7567)
  t300 = zext<?>(v7575)
  t301 = zext<?>(v7578)
  t302 = zext<?>(v7586)
  t303 = zext<?>(v7594)
  t304 = zext<?>(v7622)
  t305 = zext<?>(v7641)
  t306 = zext<?>(v7651)
  t307 = (v7666 * v7659)
  t308 = (v7672 * v7685)
  t309 = extract<127:64>((zext<?>(v7672) * 0xa08813651b96dbb2))
  t310 = (v7688 + v7668)
  t311 = (v7692 + v7702)
  t312 = ((v7712 + v7694) + zext<?>(v7706))
  t313 = zext<?>(v7779)
  t314 = concat(extract<63:8>(v7780), 0xb4)
  t315 = (v7791 - v7789)
  t316 = (v7810 * v7793)
  t317 = (v7817 + v7789)
  t318 = (v7858 * v7860)
  t319 = (v7866 + v7862)
  t320 = (v7842 - v7876)
  t321 = (v7890 * v7876)
  t322 = (v7876 + v7886)
  t323 = (v7848 - v7896)
  t324 = (v7854 - v7896)
  t325 = (v7868 * v7924)
  t326 = (v7924 - v7896)
  t327 = (v7892 - v7962)
  t328 = (v7946 * v7073)
  t329 = (v7938 + v7978)
  t330 = (v7954 - v7978)
  t331 = (v7970 - v7978)
  t332 = (v7982 + v8008)
  t333 = (v7998 - v8008)
  t334 = (v8020 * v7018)
  t335 = (v8028 + v8012)
  t336 = concat(0x0, (0x1 | ((v6468 == 0) ? 0x1 : 0x0)))
  t337 = concat(extract<63:8>(v7962), ((v6355 == 0) ? 0x1 : 0x0))
  t338 = concat(extract<63:8>(v7962), (((v6355 == 0) ? 0x1 : 0x0) | ((v6256 == 0) ? 0x1 : 0x0)))
  t339 = concat(extract<63:8>(v7962), ((((v6355 == 0) ? 0x1 : 0x0) | ((v6256 == 0) ? 0x1 : 0x0)) | (0x1 | ((v6468 == 0) ? 0x1 : 0x0))))
  t340 = zext<?>(v8083)
  t341 = zext<?>(v8097)
  t342 = (v8161 * v7860)
  t343 = (v8169 + v8163)
  t344 = (v8171 * v3706)
  t345 = (v8205 * v8207)
  t346 = (v8207 - v8213)
  t347 = (v8235 * v7073)
  t348 = (v8215 - v8247)
  t349 = (v8209 - v8247)
  t350 = (v8247 + v8213)
  t351 = (v8263 - v8213)
  t352 = (v8271 + v8281)
  t353 = (v8273 - v8281)
  t354 = (v8293 * v7018)
  t355 = (v8301 + v8285)
  t356 = (v8324 * v8167)
  t357 = (v8330 + v8326)
  t358 = (v8332 * v3745)
  t359 = (v8355 * v8167)
  t360 = (v8361 + v8357)
  t361 = (v8363 * v3758)
  t362 = (v8098 | v7018)
  t363 = (v8393 * v8386)
  t364 = (v8399 + v8395)
  t365 = (v8401 * v3004)
  t366 = (v8413 * v8415)
  t367 = (v8415 * v8421)
  t368 = extract<127:64>((zext<?>(v8415) * 0x25e6ce42981b4af4))
  t369 = (v8424 + v8417)
  t370 = (v8423 + v8436)
  t371 = ((v8446 + v8428) + zext<?>(v8440))
  t372 = (v8531 | v7018)
  t373 = (v8553 * v8535)
  t374 = (v8559 + v8555)
  t375 = (v8561 * v3797)
  t376 = (v8604 * v8586)
  t377 = (v8586 * v8610)
  t378 = extract<127:64>((zext<?>(v8586) * 0x2d388a6b4f5d53dc))
  t379 = (v8613 + v8606)
  t380 = (v8617 + v8627)
  t381 = ((v8637 + v8619) + zext<?>(v8631))
  t382 = (v8704 | v3500)
  t383 = (v8713 | v5958)
  t384 = (v8706 | v8715)
  t385 = (0x60 + v8832)
  t386 = (v8834 & v8836)
  t387 = zext<?>(v8855)
  t388 = zext<?>(v8858)
  t389 = (v8859 << 0x25)
  t390 = (v8867 | v8838)
  t391 = (v8885 ^ v8881)
  t392 = (v8887 * v8881)
  t393 = (v8898 >> 0x36)
  t394 = (v8911 * v8874)
  t395 = (v8917 >> 0x20)
  t396 = zext<?>(v8926)
  t397 = (v8919 >> (zext<64>(extract<7:0>(v8904)) & 0x3f))
  t398 = (v8883 ^ v8936)
  t399 = (v8938 * v8936)
  t400 = (v8949 >> 0x36)
  t401 = (v8960 * v8874)
  t402 = (v8929 ^ v8894)
  t403 = (v8973 >> 0x20)
  t404 = zext<?>(v8982)
  t405 = (v8975 >> (zext<64>(extract<7:0>(v8953)) & 0x3f))
  t406 = (v8966 * v8881)
  t407 = (v8985 ^ v8945)
  t408 = (v8996 * v8936)
  t409 = (v9003 ^ v8992)
  t410 = (v9014 ^ v9007)
  t411 = (v9023 + v9016)
  t412 = (v9025 + v8832)
  t413 = (v9035 & v9037)
  t414 = (v9025 >> 0x25)
  t415 = zext<?>(v9061)
  t416 = (v9062 << 0x25)
  t417 = (v9070 | v9039)
  t418 = (v9084 * v9077)
  t419 = (v9086 + v8962)
  t420 = (v8962 + v9033)
  t421 = (v9090 * v9106)
  t422 = (v8913 + v9108)
  t423 = (v9098 - v9108)
  t424 = (v9120 * v7111)
  t425 = (v9128 + v9112)
  t426 = (v9151 * v9153)
  t427 = (v9153 * v9159)
  t428 = extract<127:64>((zext<?>(v9153) * 0x516a2ef40db60c52))
  t429 = (v9162 + v9155)
  t430 = (v9166 + v9176)
  t431 = ((v9186 + v9168) + zext<?>(v9180))
  t432 = (v9396 + v5582)
  t433 = (v9398 * v9106)
  t434 = (v9410 - v9406)
  t435 = (v9422 + v9406)
  t436 = (v9434 - v9426)
  t437 = (v9450 - v9426)
  t438 = (v9470 + v9468)
  t439 = (v9472 * v9301)
  t440 = (v9486 - v9426)
  t441 = (v9496 - v9480)
  t442 = (v9514 + v9512)
  t443 = (v9426 + v3602)
  t444 = (v9532 + v9480)
  t445 = (v9548 + v9540)
  t446 = (v9516 * v9371)
  t447 = (v9550 + v9558)
  t448 = (v9581 * v9106)
  t449 = (v9587 + v9583)
  t450 = (v9589 * v5958)
  t451 = (v9583 - v9597)
  t452 = (v9609 + v9601)
  t453 = (v9601 - v9619)
  t454 = (v9631 + v9623)
  t455 = (v9633 + 0x32832)
  t456 = (v9661 + v9653)
  t457 = (v9663 * v9484)
  t458 = (v9653 - v9671)
  t459 = (v9683 + v9675)
  t460 = (v9675 - v9693)
  t461 = (v9705 + v9697)
  t462 = (v9597 + v3583)
  t463 = (v9715 + v9619)
  t464 = (v9723 + v7326)
  t465 = (v9707 * v9371)
  t466 = (v9743 + v9671)
  t467 = (v9751 + v9693)
  t468 = (v9767 + v9759)
  t469 = (v9769 + v9739)
  t470 = (v10011 * v10009)
  t471 = (v10017 >> 0x20)
  t472 = (v10026 >> 0x3c)
  t473 = (v10019 >> (zext<64>(extract<7:0>(v10028)) & 0x3f))
  t474 = (v10035 ^ v10013)
  t475 = (v10046 * v10009)
  t476 = (v10055 ^ v9993)
  t477 = (v10053 * v10059)
  t478 = (v10044 ^ v9993)
  t479 = (v10089 ^ v10085)
  t480 = (v10042 * v10059)
  t481 = (v10001 ^ v9993)
  t482 = (v10107 ^ v10103)
  t483 = (v9999 * v10059)
  t484 = (v10121 ^ v9997)
  t485 = (v10007 * v10059)
  t486 = -(v10132)
  t487 = (v10148 * v10059)
  t488 = -(v10150)
  t489 = (v10166 * v10059)
  t490 = -(v10168)
  t491 = (v10005 * v10059)
  t492 = -(v10184)
  t493 = (v10003 * v10059)
  t494 = (v10204 - v10200)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2050)
  t503 = extract<55:48>(v2050)
  t504 = extract<47:40>(v2050)
  t505 = extract<39:32>(v2050)
  t506 = extract<31:24>(v2050)
  t507 = extract<23:16>(v2050)
  t508 = extract<15:8>(v2050)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2048)
  t517 = extract<55:48>(v2048)
  t518 = extract<47:40>(v2048)
  t519 = extract<39:32>(v2048)
  t520 = extract<31:24>(v2048)
  t521 = extract<23:16>(v2048)
  t522 = extract<15:8>(v2048)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2054)
  t538 = extract<55:48>(v2054)
  t539 = extract<47:40>(v2054)
  t540 = extract<39:32>(v2054)
  t541 = extract<31:24>(v2054)
  t542 = extract<23:16>(v2054)
  t543 = extract<15:8>(v2054)
  t544 = extract<63:56>(v2051)
  t545 = extract<55:48>(v2051)
  t546 = extract<47:40>(v2051)
  t547 = extract<39:32>(v2051)
  t548 = extract<31:24>(v2051)
  t549 = extract<23:16>(v2051)
  t550 = extract<15:8>(v2051)
  t551 = extract<63:56>(v2247)
  t552 = extract<55:48>(v2247)
  t553 = extract<47:40>(v2247)
  t554 = extract<39:32>(v2247)
  t555 = extract<31:24>(v2247)
  t556 = extract<23:16>(v2247)
  t557 = extract<15:8>(v2247)
  t558 = extract<63:56>(v2058)
  t559 = extract<55:48>(v2058)
  t560 = extract<47:40>(v2058)
  t561 = extract<39:32>(v2058)
  t562 = extract<31:24>(v2058)
  t563 = extract<23:16>(v2058)
  t564 = extract<15:8>(v2058)
  t565 = extract<63:56>(v2053)
  t566 = extract<55:48>(v2053)
  t567 = extract<47:40>(v2053)
  t568 = extract<39:32>(v2053)
  t569 = extract<31:24>(v2053)
  t570 = extract<23:16>(v2053)
  t571 = extract<15:8>(v2053)
  t572 = extract<63:56>(v2057)
  t573 = extract<55:48>(v2057)
  t574 = extract<47:40>(v2057)
  t575 = extract<39:32>(v2057)
  t576 = extract<31:24>(v2057)
  t577 = extract<23:16>(v2057)
  t578 = extract<15:8>(v2057)
  t579 = extract<63:56>(v2794)
  t580 = extract<55:48>(v2794)
  t581 = extract<47:40>(v2794)
  t582 = extract<39:32>(v2794)
  t583 = extract<31:24>(v2794)
  t584 = extract<23:16>(v2794)
  t585 = extract<15:8>(v2794)
  t586 = extract<63:56>(v2984)
  t587 = extract<55:48>(v2984)
  t588 = extract<47:40>(v2984)
  t589 = extract<39:32>(v2984)
  t590 = extract<31:24>(v2984)
  t591 = extract<23:16>(v2984)
  t592 = extract<15:8>(v2984)
  t593 = extract<63:56>(v3004)
  t594 = extract<55:48>(v3004)
  t595 = extract<47:40>(v3004)
  t596 = extract<39:32>(v3004)
  t597 = extract<31:24>(v3004)
  t598 = extract<23:16>(v3004)
  t599 = extract<15:8>(v3004)
  t600 = extract<63:56>(v3046)
  t601 = extract<55:48>(v3046)
  t602 = extract<47:40>(v3046)
  t603 = extract<39:32>(v3046)
  t604 = extract<31:24>(v3046)
  t605 = extract<23:16>(v3046)
  t606 = extract<15:8>(v3046)
  t607 = (v3027 - 0x1)
  t608 = extract<31:0>(v3046)
  t609 = ((v3081 + 0xffffffff) + zext<?>(v3075))
  t610 = (v3084 - extract<31:0>(v3066))
  t611 = (v3102 - v2991)
  t612 = (v3093 + zext<?>(v3111))
  t613 = extract<31:0>(v3191)
  t614 = extract<31:0>(v3238)
  t615 = extract<63:56>(v3221)
  t616 = extract<55:48>(v3221)
  t617 = extract<47:40>(v3221)
  t618 = extract<39:32>(v3221)
  t619 = extract<31:24>(v3221)
  t620 = extract<23:16>(v3221)
  t621 = extract<15:8>(v3221)
  t622 = extract<31:0>(v3316)
  t623 = extract<31:0>(v3365)
  t624 = extract<63:56>(v3271)
  t625 = extract<55:48>(v3271)
  t626 = extract<47:40>(v3271)
  t627 = extract<39:32>(v3271)
  t628 = extract<31:24>(v3271)
  t629 = extract<23:16>(v3271)
  t630 = extract<15:8>(v3271)
  t631 = (v3438 - v3445)
  t632 = (extract<31:0>(v3482) & extract<31:0>(v3556))
  t633 = extract<63:56>(v3559)
  t634 = extract<55:48>(v3559)
  t635 = extract<47:40>(v3559)
  t636 = extract<39:32>(v3559)
  t637 = extract<31:24>(v3558)
  t638 = extract<23:16>(v3558)
  t639 = extract<15:8>(v3558)
  t640 = extract<63:56>(v3583)
  t641 = extract<55:48>(v3583)
  t642 = extract<47:40>(v3583)
  t643 = extract<39:32>(v3583)
  t644 = extract<31:24>(v3583)
  t645 = extract<23:16>(v3583)
  t646 = extract<15:8>(v3583)
  t647 = extract<63:56>(v3615)
  t648 = extract<55:48>(v3615)
  t649 = extract<47:40>(v3615)
  t650 = extract<39:32>(v3615)
  t651 = extract<31:24>(v3615)
  t652 = extract<23:16>(v3615)
  t653 = extract<15:8>(v3615)
  t654 = extract<63:56>(v3628)
  t655 = extract<55:48>(v3628)
  t656 = extract<47:40>(v3628)
  t657 = extract<39:32>(v3628)
  t658 = extract<31:24>(v3628)
  t659 = extract<23:16>(v3628)
  t660 = extract<15:8>(v3628)
  t661 = extract<63:56>(v3667)
  t662 = extract<55:48>(v3667)
  t663 = extract<47:40>(v3667)
  t664 = extract<39:32>(v3667)
  t665 = extract<31:24>(v3667)
  t666 = extract<23:16>(v3667)
  t667 = extract<15:8>(v3667)
  t668 = extract<63:56>(v3680)
  t669 = extract<55:48>(v3680)
  t670 = extract<47:40>(v3680)
  t671 = extract<39:32>(v3680)
  t672 = extract<31:24>(v3680)
  t673 = extract<23:16>(v3680)
  t674 = extract<15:8>(v3680)
  t675 = extract<63:56>(v3706)
  t676 = extract<55:48>(v3706)
  t677 = extract<47:40>(v3706)
  t678 = extract<39:32>(v3706)
  t679 = extract<31:24>(v3706)
  t680 = extract<23:16>(v3706)
  t681 = extract<15:8>(v3706)
  t682 = extract<63:56>(v3719)
  t683 = extract<55:48>(v3719)
  t684 = extract<47:40>(v3719)
  t685 = extract<39:32>(v3719)
  t686 = extract<31:24>(v3719)
  t687 = extract<23:16>(v3719)
  t688 = extract<15:8>(v3719)
  t689 = extract<63:56>(v3732)
  t690 = extract<55:48>(v3732)
  t691 = extract<47:40>(v3732)
  t692 = extract<39:32>(v3732)
  t693 = extract<31:24>(v3732)
  t694 = extract<23:16>(v3732)
  t695 = extract<15:8>(v3732)
  t696 = extract<63:56>(v3745)
  t697 = extract<55:48>(v3745)
  t698 = extract<47:40>(v3745)
  t699 = extract<39:32>(v3745)
  t700 = extract<31:24>(v3745)
  t701 = extract<23:16>(v3745)
  t702 = extract<15:8>(v3745)
  t703 = extract<63:56>(v3797)
  t704 = extract<55:48>(v3797)
  t705 = extract<47:40>(v3797)
  t706 = extract<39:32>(v3797)
  t707 = extract<31:24>(v3797)
  t708 = extract<23:16>(v3797)
  t709 = extract<15:8>(v3797)
  t710 = extract<31:0>((v4303 + v4288))
  t711 = (v4307 & 0x7fffffff)
  t712 = (0x71ba0f23 - v4310)
  t713 = (extract<31:0>(v4338) + extract<31:0>(v4360))
  t714 = (v4362 & 0x7fffffff)
  t715 = -(v4417)
  t716 = ((((((~(v4354) & ~(v4358)) == 1) ? 0x1 : 0x0) & ((v4440 == 1) ? 0x1 : 0x0)) | (((~(v4427) & ~(v4431)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4409))
  t717 = zext<?>(v4466)
  t718 = extract<31:0>(v5453)
  t719 = extract<31:0>(v5519)
  t720 = extract<63:56>(v5582)
  t721 = extract<55:48>(v5582)
  t722 = extract<47:40>(v5582)
  t723 = extract<39:32>(v5582)
  t724 = extract<31:24>(v5582)
  t725 = extract<23:16>(v5582)
  t726 = extract<15:8>(v5582)
  t727 = extract<31:0>(v5571)
  t728 = (v5655 - v5662)
  t729 = ((v5670 == 1) ? 0x1 : 0x0)
  t730 = extract<31:0>(v5697)
  t731 = (v5734 - v5741)
  t732 = extract<31:0>(v5792)
  t733 = (v5836 - v5843)
  t734 = extract<31:0>(v5860)
  t735 = ((v5858 == 1) ? 0x1 : 0x0)
  t736 = extract<31:0>(v5891)
  t737 = (((v5756 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0))
  t738 = zext<?>(v5953)
  t739 = (v5954 & v5862)
  t740 = extract<63:56>(v5958)
  t741 = extract<55:48>(v5958)
  t742 = extract<47:40>(v5958)
  t743 = extract<39:32>(v5958)
  t744 = extract<31:24>(v5957)
  t745 = extract<23:16>(v5957)
  t746 = extract<15:8>(v5957)
  t747 = extract<31:0>(v5999)
  t748 = extract<31:0>(v6050)
  t749 = extract<63:56>(v6155)
  t750 = extract<55:48>(v6155)
  t751 = extract<47:40>(v6155)
  t752 = extract<39:32>(v6155)
  t753 = extract<31:24>(v6155)
  t754 = extract<23:16>(v6155)
  t755 = extract<15:8>(v6155)
  t756 = extract<63:56>(v6057)
  t757 = extract<55:48>(v6057)
  t758 = extract<47:40>(v6057)
  t759 = extract<39:32>(v6057)
  t760 = extract<31:24>(v6057)
  t761 = extract<23:16>(v6057)
  t762 = extract<15:8>(v6057)
  t763 = (v6234 - v6241)
  t764 = extract<31:0>(v6296)
  t765 = (v6333 - v6340)
  t766 = extract<31:0>(v6357)
  t767 = ((v6355 == 1) ? 0x1 : 0x0)
  t768 = ((v6355 == 0) ? 0x1 : 0x0)
  t769 = extract<31:0>(v6392)
  t770 = extract<31:0>(v6260)
  t771 = (v6446 - v6453)
  t772 = extract<31:0>(v6470)
  t773 = ((v6468 == 1) ? 0x1 : 0x0)
  t774 = ((v6468 == 0) ? 0x1 : 0x0)
  t775 = extract<31:0>(v6505)
  t776 = extract<63:56>(v6542)
  t777 = extract<55:48>(v6542)
  t778 = extract<47:40>(v6542)
  t779 = extract<39:32>(v6542)
  t780 = extract<31:24>(v6542)
  t781 = extract<23:16>(v6542)
  t782 = extract<15:8>(v6542)
  t783 = ((((v6256 == 1) ? 0x1 : 0x0) & ((v6355 == 1) ? 0x1 : 0x0)) & 0x1)
  t784 = zext<?>(v6596)
  t785 = (v6597 & v6472)
  t786 = extract<63:56>(v6601)
  t787 = extract<55:48>(v6601)
  t788 = extract<47:40>(v6601)
  t789 = extract<39:32>(v6601)
  t790 = extract<31:24>(v6600)
  t791 = extract<23:16>(v6600)
  t792 = extract<15:8>(v6600)
  t793 = extract<63:56>(v6668)
  t794 = extract<55:48>(v6668)
  t795 = extract<47:40>(v6668)
  t796 = extract<39:32>(v6668)
  t797 = extract<31:24>(v6668)
  t798 = extract<23:16>(v6668)
  t799 = extract<15:8>(v6668)
  t800 = extract<63:56>(v6683)
  t801 = extract<55:48>(v6683)
  t802 = extract<47:40>(v6683)
  t803 = extract<39:32>(v6683)
  t804 = extract<31:24>(v6683)
  t805 = extract<23:16>(v6683)
  t806 = extract<15:8>(v6683)
  t807 = extract<31:0>(v6661)
  t808 = extract<31:0>(v6752)
  t809 = extract<31:0>(v6826)
  t810 = extract<31:0>(v6935)
  t811 = (v6992 - v6999)
  t812 = (((v6912 == 1) ? 0x1 : 0x0) & 0x1)
  t813 = zext<?>(v7013)
  t814 = (extract<31:0>(v7011) & v7014)
  t815 = extract<63:56>(v7075)
  t816 = extract<55:48>(v7075)
  t817 = extract<47:40>(v7075)
  t818 = extract<39:32>(v7075)
  t819 = extract<31:24>(v7075)
  t820 = extract<23:16>(v7075)
  t821 = extract<15:8>(v7075)
  t822 = extract<63:56>(v7111)
  t823 = extract<55:48>(v7111)
  t824 = extract<47:40>(v7111)
  t825 = extract<39:32>(v7111)
  t826 = extract<31:24>(v7111)
  t827 = extract<23:16>(v7111)
  t828 = extract<15:8>(v7111)
  t829 = extract<63:56>(v7131)
  t830 = extract<55:48>(v7131)
  t831 = extract<47:40>(v7131)
  t832 = extract<39:32>(v7131)
  t833 = extract<31:24>(v7131)
  t834 = extract<23:16>(v7131)
  t835 = extract<15:8>(v7131)
  t836 = extract<31:0>(v7044)
  t837 = extract<63:56>(v7218)
  t838 = extract<55:48>(v7218)
  t839 = extract<47:40>(v7218)
  t840 = extract<39:32>(v7218)
  t841 = extract<31:24>(v7218)
  t842 = extract<23:16>(v7218)
  t843 = extract<15:8>(v7218)
  t844 = extract<63:56>(v7326)
  t845 = extract<55:48>(v7326)
  t846 = extract<47:40>(v7326)
  t847 = extract<39:32>(v7326)
  t848 = extract<31:24>(v7326)
  t849 = extract<23:16>(v7326)
  t850 = extract<15:8>(v7326)
  t851 = extract<63:56>(v7165)
  t852 = extract<55:48>(v7165)
  t853 = extract<47:40>(v7165)
  t854 = extract<39:32>(v7165)
  t855 = extract<31:24>(v7165)
  t856 = extract<23:16>(v7165)
  t857 = extract<15:8>(v7165)
  t858 = extract<31:0>(v7358)
  t859 = extract<63:56>(v7502)
  t860 = extract<55:48>(v7502)
  t861 = extract<47:40>(v7502)
  t862 = extract<39:32>(v7502)
  t863 = extract<31:24>(v7502)
  t864 = extract<23:16>(v7502)
  t865 = extract<15:8>(v7502)
  t866 = (((v5858 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0))
  t867 = zext<?>(v7551)
  t868 = (extract<31:0>(v7555) & v7552)
  t869 = (extract<31:0>(v7565) & extract<31:0>(v6470))
  t870 = (v7575 & 0x1)
  t871 = (v7567 & v7578)
  t872 = (v7586 | 0x1)
  t873 = (v7594 | v7017)
  t874 = extract<63:56>(v7623)
  t875 = extract<55:48>(v7623)
  t876 = extract<47:40>(v7623)
  t877 = extract<39:32>(v7623)
  t878 = extract<31:24>(v7622)
  t879 = extract<23:16>(v7622)
  t880 = extract<15:8>(v7622)
  t881 = (v7557 | v7622)
  t882 = (v7641 | v3558)
  t883 = extract<63:56>(v7659)
  t884 = extract<55:48>(v7659)
  t885 = extract<47:40>(v7659)
  t886 = extract<39:32>(v7659)
  t887 = extract<31:24>(v7651)
  t888 = extract<23:16>(v7651)
  t889 = extract<15:8>(v7651)
  t890 = extract<63:56>(v7821)
  t891 = extract<55:48>(v7821)
  t892 = extract<47:40>(v7821)
  t893 = extract<39:32>(v7821)
  t894 = extract<31:24>(v7821)
  t895 = extract<23:16>(v7821)
  t896 = extract<15:8>(v7821)
  t897 = extract<63:56>(v8032)
  t898 = extract<55:48>(v8032)
  t899 = extract<47:40>(v8032)
  t900 = extract<39:32>(v8032)
  t901 = extract<31:24>(v8032)
  t902 = extract<23:16>(v8032)
  t903 = extract<15:8>(v8032)
  t904 = extract<31:0>(v8076)
  t905 = ((((v6355 == 0) ? 0x1 : 0x0) | ((v6256 == 0) ? 0x1 : 0x0)) | (0x1 | ((v6468 == 0) ? 0x1 : 0x0)))
  t906 = zext<?>(v8096)
  t907 = extract<63:56>(v8179)
  t908 = extract<55:48>(v8179)
  t909 = extract<47:40>(v8179)
  t910 = extract<39:32>(v8179)
  t911 = extract<31:24>(v8179)
  t912 = extract<23:16>(v8179)
  t913 = extract<15:8>(v8179)
  t914 = extract<63:56>(v7926)
  t915 = extract<55:48>(v7926)
  t916 = extract<47:40>(v7926)
  t917 = extract<39:32>(v7926)
  t918 = extract<31:24>(v7926)
  t919 = extract<23:16>(v7926)
  t920 = extract<15:8>(v7926)
  t921 = extract<63:56>(v8305)
  t922 = extract<55:48>(v8305)
  t923 = extract<47:40>(v8305)
  t924 = extract<39:32>(v8305)
  t925 = extract<31:24>(v8305)
  t926 = extract<23:16>(v8305)
  t927 = extract<15:8>(v8305)
  t928 = extract<63:56>(v8340)
  t929 = extract<55:48>(v8340)
  t930 = extract<47:40>(v8340)
  t931 = extract<39:32>(v8340)
  t932 = extract<31:24>(v8340)
  t933 = extract<23:16>(v8340)
  t934 = extract<15:8>(v8340)
  t935 = extract<63:56>(v8371)
  t936 = extract<55:48>(v8371)
  t937 = extract<47:40>(v8371)
  t938 = extract<39:32>(v8371)
  t939 = extract<31:24>(v8371)
  t940 = extract<23:16>(v8371)
  t941 = extract<15:8>(v8371)
  t942 = extract<63:56>(v8409)
  t943 = extract<55:48>(v8409)
  t944 = extract<47:40>(v8409)
  t945 = extract<39:32>(v8409)
  t946 = extract<31:24>(v8409)
  t947 = extract<23:16>(v8409)
  t948 = extract<15:8>(v8409)
  t949 = extract<63:56>(v7018)
  t950 = extract<55:48>(v7018)
  t951 = extract<47:40>(v7018)
  t952 = extract<39:32>(v7018)
  t953 = extract<31:24>(v7017)
  t954 = extract<23:16>(v7017)
  t955 = extract<15:8>(v7017)
  t956 = extract<63:56>(v8569)
  t957 = extract<55:48>(v8569)
  t958 = extract<47:40>(v8569)
  t959 = extract<39:32>(v8569)
  t960 = extract<31:24>(v8569)
  t961 = extract<23:16>(v8569)
  t962 = extract<15:8>(v8569)
  t963 = extract<63:56>(v8586)
  t964 = extract<55:48>(v8586)
  t965 = extract<47:40>(v8586)
  t966 = extract<39:32>(v8586)
  t967 = (v8838 - 0x60)
  t968 = extract<31:0>(v8853)
  t969 = (v8855 + zext<?>(v8847))
  t970 = extract<31:0>(v8904)
  t971 = extract<31:0>(v8953)
  t972 = (v9039 - v2984)
  t973 = ((extract<31:0>(v9046) + extract<31:0>(v8853)) + zext<?>(v9055))
  t974 = extract<63:56>(v9132)
  t975 = extract<55:48>(v9132)
  t976 = extract<47:40>(v9132)
  t977 = extract<39:32>(v9132)
  t978 = extract<31:24>(v9132)
  t979 = extract<23:16>(v9132)
  t980 = extract<15:8>(v9132)
  t981 = extract<63:56>(v9562)
  t982 = extract<55:48>(v9562)
  t983 = extract<47:40>(v9562)
  t984 = extract<39:32>(v9562)
  t985 = extract<31:24>(v9562)
  t986 = extract<23:16>(v9562)
  t987 = extract<15:8>(v9562)
  t988 = extract<63:56>(v9833)
  t989 = extract<55:48>(v9833)
  t990 = extract<47:40>(v9833)
  t991 = extract<39:32>(v9833)
  t992 = extract<31:24>(v9833)
  t993 = extract<23:16>(v9833)
  t994 = extract<15:8>(v9833)
  t995 = extract<63:56>(v9837)
  t996 = extract<55:48>(v9837)
  t997 = extract<47:40>(v9837)
  t998 = extract<39:32>(v9837)
  t999 = extract<31:24>(v9837)
  t1000 = extract<23:16>(v9837)
  t1001 = extract<15:8>(v9837)
  t1002 = extract<63:56>(v9857)
  t1003 = extract<55:48>(v9857)
  t1004 = extract<47:40>(v9857)
  t1005 = extract<39:32>(v9857)
  t1006 = extract<31:24>(v9857)
  t1007 = extract<23:16>(v9857)
  t1008 = extract<15:8>(v9857)
  t1009 = extract<63:56>(v9847)
  t1010 = extract<55:48>(v9847)
  t1011 = extract<47:40>(v9847)
  t1012 = extract<39:32>(v9847)
  t1013 = extract<31:24>(v9847)
  t1014 = extract<23:16>(v9847)
  t1015 = extract<15:8>(v9847)
  t1016 = extract<63:56>(v9853)
  t1017 = extract<55:48>(v9853)
  t1018 = extract<47:40>(v9853)
  t1019 = extract<39:32>(v9853)
  t1020 = extract<31:24>(v9853)
  t1021 = extract<23:16>(v9853)
  t1022 = extract<15:8>(v9853)
  t1023 = extract<63:56>(v9811)
  t1024 = extract<55:48>(v9811)
  t1025 = extract<47:40>(v9811)
  t1026 = extract<39:32>(v9811)
  t1027 = extract<31:24>(v9811)
  t1028 = extract<23:16>(v9811)
  t1029 = extract<15:8>(v9811)
  t1030 = extract<63:56>(v9867)
  t1031 = extract<55:48>(v9867)
  t1032 = extract<47:40>(v9867)
  t1033 = extract<39:32>(v9867)
  t1034 = extract<31:24>(v9867)
  t1035 = extract<23:16>(v9867)
  t1036 = extract<15:8>(v9867)
  t1037 = extract<63:56>(v9845)
  t1038 = extract<55:48>(v9845)
  t1039 = extract<47:40>(v9845)
  t1040 = extract<39:32>(v9845)
  t1041 = extract<31:24>(v9845)
  t1042 = extract<23:16>(v9845)
  t1043 = extract<15:8>(v9845)
  t1044 = extract<63:56>(v9995)
  t1045 = extract<55:48>(v9995)
  t1046 = extract<47:40>(v9995)
  t1047 = extract<39:32>(v9995)
  t1048 = extract<31:24>(v9995)
  t1049 = extract<23:16>(v9995)
  t1050 = extract<15:8>(v9995)
  t1051 = extract<7:0>(v10206)
  t1052 = (0x2 * extract<7:0>(v10206))
  t1053 = (0x3 * extract<7:0>(v10206))
  t1054 = (0x4 * extract<7:0>(v10206))
  t1055 = (0x5 * extract<7:0>(v10206))
  t1056 = (0x6 * extract<7:0>(v10206))
  t1057 = (0x7 * extract<7:0>(v10206))
  t1058 = (0x8 * extract<7:0>(v10206))
  t1059 = (0x9 * extract<7:0>(v10206))
  t1060 = (0xa * extract<7:0>(v10206))
  t1061 = (0xb * extract<7:0>(v10206))
  t1062 = (0xc * extract<7:0>(v10206))
  t1063 = (0xd * extract<7:0>(v10206))
  t1064 = (0xe * extract<7:0>(v10206))
  t1065 = (0xf * extract<7:0>(v10206))
  t1066 = (0x10 * extract<7:0>(v10206))
  t1067 = (0x11 * extract<7:0>(v10206))
  t1068 = (0x12 * extract<7:0>(v10206))
  t1069 = (0x13 * extract<7:0>(v10206))
  t1070 = (0x14 * extract<7:0>(v10206))
  t1071 = (0x15 * extract<7:0>(v10206))
  t1072 = (0x16 * extract<7:0>(v10206))
  t1073 = (0x17 * extract<7:0>(v10206))
  t1074 = (0x18 * extract<7:0>(v10206))
  t1075 = (0x19 * extract<7:0>(v10206))
  t1076 = (0x1a * extract<7:0>(v10206))
  t1077 = (0x1b * extract<7:0>(v10206))
  t1078 = (0x1c * extract<7:0>(v10206))
  t1079 = (0x1d * extract<7:0>(v10206))
  t1080 = (0x1e * extract<7:0>(v10206))
  t1081 = (0x1f * extract<7:0>(v10206))
  t1082 = (0x20 * extract<7:0>(v10206))
  t1083 = (0x21 * extract<7:0>(v10206))
  t1084 = (0x22 * extract<7:0>(v10206))
  t1085 = (0x23 * extract<7:0>(v10206))
  t1086 = (0x24 * extract<7:0>(v10206))
  t1087 = (0x25 * extract<7:0>(v10206))
  t1088 = (0x26 * extract<7:0>(v10206))
  t1089 = (0x27 * extract<7:0>(v10206))
  t1090 = (0x28 * extract<7:0>(v10206))
  t1091 = (0x29 * extract<7:0>(v10206))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18164ae6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180feef90: mov rbp, rsp
    rbp = v2770;

    // 0x180feef9a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180feefa2: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180feefb1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180feefe4: seta bl
    rbx = t1;

    // 0x180fef03e: imul rcx, rsi
    rcx = v2952;

    // 0x180fef052: mov rax, rdx
    rax = v2794;

    // 0x180fef055: and rax, r8
    rax = t2;

    // 0x180fef058: mov rsi, rax
    rsi = v2984;

    // 0x180fef062: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180fef071: mov rax, r11
    rax = v3004;

    // 0x180fef074: neg rax
    rax = t3;

    // 0x180fef077: and rax, r8
    rax = t4;

    // 0x180fef07a: mov rcx, rdx
    rcx = v2794;

    // 0x180fef07d: sub rcx, r11
    rcx = t5;

    // 0x180fef080: mov rdi, rdx
    rdi = v2794;

    // 0x180fef083: shr rdi, 0x25
    rdi = t6;

    // 0x180fef08e: mov rdx, r11
    rdx = v3004;

    // 0x180fef091: shr rdx, 0x25
    rdx = t7;

    // 0x180fef099: mov eax, edi
    rax = t8;

    // 0x180fef09b: adc eax, -1
    rax = t9;

    // 0x180fef09e: sub eax, edx
    rax = t10;

    // 0x180fef0a0: and rcx, r8
    rcx = t11;

    // 0x180fef0a6: adc eax, 0
    rax = t12;

    // 0x180fef0a9: shl rax, 0x25
    rax = t13;

    // 0x180fef0ad: or rax, rcx
    rax = t14;

    // 0x180fef0ba: mov rbx, rax
    rbx = v3133;

    // 0x180fef0bd: mov rdx, rax
    rdx = v3133;

    // 0x180fef0c0: xor rbx, r8
    rbx = t15;

    // 0x180fef0c3: imul rbx, r8
    rbx = t16;

    // 0x180fef0ca: mov r9, r14
    r9 = v2807;

    // 0x180fef0d9: mov rax, rbx
    rax = v3153;

    // 0x180fef0df: shr rax, cl
    rax = t17;

    // 0x180fef0e2: mov r15, rbx
    r15 = v3153;

    // 0x180fef0e5: shr r15, 0x20
    r15 = t18;

    // 0x180fef0e9: mov ecx, eax
    rcx = t19;

    // 0x180fef0eb: shr r15, cl
    r15 = t20;

    // 0x180fef0f8: mov rsi, rdx
    rsi = v3144;

    // 0x180fef0fb: mov rdi, rdx
    rdi = v3144;

    // 0x180fef0fe: xor rsi, r14
    rsi = t21;

    // 0x180fef101: imul rsi, r14
    rsi = t22;

    // 0x180fef105: mov rax, rsi
    rax = v3230;

    // 0x180fef10b: shr rax, cl
    rax = t23;

    // 0x180fef10e: mov rdx, rsi
    rdx = v3230;

    // 0x180fef111: shr rdx, 0x20
    rdx = t24;

    // 0x180fef115: mov ecx, eax
    rcx = t25;

    // 0x180fef117: shr rdx, cl
    rdx = t26;

    // 0x180fef11a: xor r15, rbx
    r15 = t27;

    // 0x180fef11d: imul r15, r8
    r15 = t28;

    // 0x180fef121: xor rdx, rsi
    rdx = t29;

    // 0x180fef12e: mov rsi, rdi
    rsi = v3221;

    // 0x180fef138: xor rsi, r8
    rsi = t30;

    // 0x180fef13b: imul rsi, r8
    rsi = t31;

    // 0x180fef13f: mov rax, rsi
    rax = v3304;

    // 0x180fef149: shr rax, cl
    rax = t32;

    // 0x180fef14c: imul rdx, r14
    rdx = t33;

    // 0x180fef150: mov rbx, rsi
    rbx = v3304;

    // 0x180fef153: shr rbx, 0x20
    rbx = t34;

    // 0x180fef157: mov ecx, eax
    rcx = t35;

    // 0x180fef159: shr rbx, cl
    rbx = t36;

    // 0x180fef166: mov r14, rdi
    r14 = v3221;

    // 0x180fef169: xor r14, r11
    r14 = t37;

    // 0x180fef16c: imul r14, r11
    r14 = t38;

    // 0x180fef170: mov rax, r14
    rax = v3357;

    // 0x180fef176: shr rax, cl
    rax = t39;

    // 0x180fef179: xor rbx, rsi
    rbx = t40;

    // 0x180fef17c: imul rbx, r8
    rbx = t41;

    // 0x180fef180: mov rsi, r14
    rsi = v3357;

    // 0x180fef183: shr rsi, 0x20
    rsi = t42;

    // 0x180fef187: mov ecx, eax
    rcx = t43;

    // 0x180fef189: shr rsi, cl
    rsi = t44;

    // 0x180fef18c: xor rsi, r14
    rsi = t45;

    // 0x180fef18f: imul rsi, r11
    rsi = t46;

    // 0x180fef197: xor rdx, r15
    rdx = t47;

    // 0x180fef19a: xor rbx, r15
    rbx = t48;

    // 0x180fef19d: xor rsi, r15
    rsi = t49;

    // 0x180fef1b1: setne cl
    rcx = t50;

    // 0x180fef1bb: sete dil
    rdi = t51;

    // 0x180fef1cb: xor rax, rbx
    rax = t52;

    // 0x180fef1ce: setne cl
    rcx = t53;

    // 0x180fef1e4: xor rcx, rdx
    rcx = t54;

    // 0x180fef1e7: setne sil
    rsi = t55;

    // 0x180fef1f4: or rcx, rax
    rcx = t56;

    // 0x180fef1f7: sete dl
    rdx = t57;

    // 0x180fef1fa: and edi, edx
    rdi = t58;

    // 0x180fef20a: imul rax, rdi
    rax = t59;

    // 0x180fef20e: add rax, qword ptr [r12 + 0x50]
    rax = t60;

    // 0x180fef21a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180fef225: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180fef231: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180fef255: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180fef261: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180fef27f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180fef28e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180fef29d: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180fef2ac: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180fef2e8: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180fef315: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180fef442: mov rax, qword ptr [rbp - 0x18]
    rax = v2923;

    // 0x180fef45a: mov r9, qword ptr [rbp - 0x20]
    r9 = v2897;

    // 0x180fef45e: imul rax, r9
    rax = v4232;

    // 0x180fef46c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x180fef494: imul r12, qword ptr [rbp - 0xc0]
    r12 = t61;

    // 0x180fef49c: lea edx, [r12 + r8]
    rdx = t62;

    // 0x180fef4a0: and edx, r10d
    rdx = t63;

    // 0x180fef4a3: mov rax, r8
    rax = v4288;

    // 0x180fef4b0: mov rcx, r12
    rcx = v4303;

    // 0x180fef4b3: shr rcx, 0x1f
    rcx = t64;

    // 0x180fef4bc: seta r13b
    r13 = t65;

    // 0x180fef4c0: add ecx, r13d
    rcx = t66;

    // 0x180fef4c3: add eax, ecx
    rax = t66;

    // 0x180fef4c5: mov esi, eax
    rsi = t66;

    // 0x180fef4c7: shl rax, 0x1f
    rax = t67;

    // 0x180fef4cb: or rax, rdx
    rax = t68;

    // 0x180fef4d2: shr r12, 0x3e
    r12 = t69;

    // 0x180fef4d6: add r12b, r8b
    r12 = v4402;

    // 0x180fef4d9: and esi, r10d
    rsi = t70;

    // 0x180fef4df: seta dl
    rdx = t71;

    // 0x180fef4e8: sete cl
    rcx = t72;

    // 0x180fef4eb: and r13b, cl
    r13 = t73;

    // 0x180fef4ee: or r13b, dl
    r13 = t74;

    // 0x180fef4f1: add r13b, r12b
    r13 = t75;

    // 0x180fef4f4: movzx ecx, r13b
    rcx = t76;

    // 0x180fef4f8: shl rcx, 0x3e
    rcx = t77;

    // 0x180fef506: and rax, r12
    rax = t78;

    // 0x180fef509: or rax, rcx
    rax = t79;

    // 0x180fef513: sub rcx, rax
    rcx = t80;

    // 0x180fef516: imul rcx, r9
    rcx = v4495;

    // 0x180fef51a: mov r8, rcx
    r8 = v4503;

    // 0x180fef550: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x180fef557: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2923;

    // 0x180fef56b: imul rax, r9
    rax = v4615;

    // 0x180fef5a1: mov r8, rdx
    r8 = v4701;

    // 0x180fef5db: mov rdi, rsi
    rdi = v4762;

    // 0x180fef5e2: mov r9, rsi
    r9 = v4762;

    // 0x180fef677: mov r12, r9
    r12 = v5004;

    // 0x180fef688: mov rdx, r12
    rdx = v5043;

    // 0x180fef695: mov r15, r12
    r15 = v5043;

    // 0x180fef6ab: mov r10, r9
    r10 = v5004;

    // 0x180fef6b5: mov rdx, r10
    rdx = v5113;

    // 0x180fef6c3: mov rbx, r10
    rbx = v5113;

    // 0x180fef6cf: xor r15, r12
    r15 = v5043;

    // 0x180fef6e3: mov r12, r9
    r12 = v5004;

    // 0x180fef6ed: mov rdx, r12
    rdx = v5189;

    // 0x180fef6fc: mov r8, r12
    r8 = v5189;

    // 0x180fef72d: mov rdx, r9
    rdx = v5262;

    // 0x180fef738: mov r15, r9
    r15 = v5262;

    // 0x180fef754: xor r15, r9
    r15 = v5262;

    // 0x180fef787: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4741;

    // 0x180fef78f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4232;

    // 0x180fef793: sub rcx, rdx
    rcx = v5405;

    // 0x180fef796: mov r8, rdx
    r8 = v5401;

    // 0x180fef799: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5407;

    // 0x180fef7ac: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3221;

    // 0x180fef7b3: xor rdi, rsi
    rdi = t81;

    // 0x180fef7b6: imul rdi, rsi
    rdi = t82;

    // 0x180fef7ba: mov rdx, rdi
    rdx = v5443;

    // 0x180fef7c4: shr rdx, cl
    rdx = t83;

    // 0x180fef7c7: add r8, qword ptr [rbp - 0x30]
    r8 = v4269;

    // 0x180fef7cf: mov r14, rdi
    r14 = v5443;

    // 0x180fef7d2: shr r14, 0x20
    r14 = t84;

    // 0x180fef7d6: mov ecx, edx
    rcx = t85;

    // 0x180fef7d8: shr r14, cl
    r14 = t86;

    // 0x180fef7e5: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3615;

    // 0x180fef7ec: mov r10, r12
    r10 = v5500;

    // 0x180fef7ef: xor r10, r9
    r10 = t87;

    // 0x180fef7f2: imul r10, r9
    r10 = t88;

    // 0x180fef7f6: mov rdx, r10
    rdx = v5511;

    // 0x180fef7fc: shr rdx, cl
    rdx = t89;

    // 0x180fef7ff: xor r14, rdi
    r14 = t90;

    // 0x180fef802: mov r8, r10
    r8 = v5511;

    // 0x180fef805: shr r8, 0x20
    r8 = t91;

    // 0x180fef809: mov ecx, edx
    rcx = t92;

    // 0x180fef80b: shr r8, cl
    r8 = t93;

    // 0x180fef818: mov rbx, r12
    rbx = v5500;

    // 0x180fef81b: xor rbx, r11
    rbx = t94;

    // 0x180fef81e: imul rbx, r11
    rbx = t95;

    // 0x180fef822: mov rdx, rbx
    rdx = v5563;

    // 0x180fef828: shr rdx, cl
    rdx = t96;

    // 0x180fef82b: imul r14, rsi
    r14 = t97;

    // 0x180fef82f: xor r14, qword ptr [rbp - 0x38]
    r14 = t98;

    // 0x180fef83a: mov rdi, rbx
    rdi = v5563;

    // 0x180fef83d: shr rdi, 0x20
    rdi = t99;

    // 0x180fef841: mov ecx, edx
    rcx = t100;

    // 0x180fef843: shr rdi, cl
    rdi = t101;

    // 0x180fef846: xor r8, r10
    r8 = t102;

    // 0x180fef849: imul r8, r9
    r8 = t103;

    // 0x180fef84d: xor rdi, rbx
    rdi = t104;

    // 0x180fef850: imul rdi, r11
    rdi = t105;

    // 0x180fef85e: add rsi, r14
    rsi = t106;

    // 0x180fef861: imul rsi, qword ptr [rbp - 0x68]
    rsi = t107;

    // 0x180fef866: xor r8, rdi
    r8 = t108;

    // 0x180fef876: sete r11b
    r11 = t109;

    // 0x180fef888: mov r9, r12
    r9 = v5500;

    // 0x180fef88b: xor r9, r8
    r9 = t110;

    // 0x180fef88e: imul r9, r8
    r9 = t111;

    // 0x180fef892: mov rdx, r9
    rdx = v5689;

    // 0x180fef898: shr rdx, cl
    rdx = t112;

    // 0x180fef89b: mov r10, r9
    r10 = v5689;

    // 0x180fef89e: shr r10, 0x20
    r10 = t113;

    // 0x180fef8a2: mov ecx, edx
    rcx = t114;

    // 0x180fef8a4: shr r10, cl
    r10 = t115;

    // 0x180fef8a7: xor r10, r9
    r10 = t116;

    // 0x180fef8aa: imul r10, r8
    r10 = t117;

    // 0x180fef8ae: xor r10, rdi
    r10 = t118;

    // 0x180fef8c0: sete dl
    rdx = t119;

    // 0x180fef8c3: mov rbx, rdx
    rbx = v5758;

    // 0x180fef8d4: mov r9, r12
    r9 = v5500;

    // 0x180fef8d7: xor r9, r8
    r9 = t120;

    // 0x180fef8da: imul r9, r8
    r9 = t121;

    // 0x180fef8de: mov rdx, r9
    rdx = v5784;

    // 0x180fef8e4: shr rdx, cl
    rdx = t122;

    // 0x180fef8e7: mov r10, r9
    r10 = v5784;

    // 0x180fef8ea: shr r10, 0x20
    r10 = t123;

    // 0x180fef8ee: mov ecx, edx
    rcx = t124;

    // 0x180fef8f0: shr r10, cl
    r10 = t125;

    // 0x180fef8f3: xor r10, r9
    r10 = t126;

    // 0x180fef8f6: imul r10, r8
    r10 = t127;

    // 0x180fef8fa: and bl, r11b
    rbx = t128;

    // 0x180fef8fd: xor r10, rdi
    r10 = t129;

    // 0x180fef90f: sete dl
    rdx = t130;

    // 0x180fef912: mov r11d, edx
    r11 = t131;

    // 0x180fef922: mov r9, r12
    r9 = v5500;

    // 0x180fef925: xor r9, r8
    r9 = t132;

    // 0x180fef928: imul r9, r8
    r9 = t133;

    // 0x180fef92c: mov rdx, r9
    rdx = v5883;

    // 0x180fef932: shr rdx, cl
    rdx = t134;

    // 0x180fef935: mov r10, r9
    r10 = v5883;

    // 0x180fef938: shr r10, 0x20
    r10 = t135;

    // 0x180fef93c: mov ecx, edx
    rcx = t136;

    // 0x180fef93e: shr r10, cl
    r10 = t137;

    // 0x180fef941: xor r10, r9
    r10 = t138;

    // 0x180fef944: imul r10, r8
    r10 = t139;

    // 0x180fef948: xor r10, rdi
    r10 = t140;

    // 0x180fef94b: sub r10, rsi
    r10 = t141;

    // 0x180fef958: add r15, r10
    r15 = t142;

    // 0x180fef95b: movzx ecx, bl
    rcx = t143;

    // 0x180fef95e: and ecx, r11d
    rcx = t144;

    // 0x180fef961: mov rdi, rcx
    rdi = v5958;

    // 0x180fef972: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3004;

    // 0x180fef979: mov r9, rbx
    r9 = v5980;

    // 0x180fef97c: xor r9, r8
    r9 = t145;

    // 0x180fef97f: imul r9, r8
    r9 = t146;

    // 0x180fef983: mov rdx, r9
    rdx = v5991;

    // 0x180fef988: shr rdx, cl
    rdx = t147;

    // 0x180fef98b: imul r15, rdi
    r15 = t148;

    // 0x180fef98f: mov rdi, r9
    rdi = v5991;

    // 0x180fef992: shr rdi, 0x20
    rdi = t149;

    // 0x180fef996: mov ecx, edx
    rcx = t150;

    // 0x180fef998: shr rdi, cl
    rdi = t151;

    // 0x180fef9a5: mov r11, rbx
    r11 = v5980;

    // 0x180fef9a8: mov r14, rbx
    r14 = v5980;

    // 0x180fef9ab: xor r11, r10
    r11 = t152;

    // 0x180fef9ae: imul r11, r10
    r11 = t153;

    // 0x180fef9b2: mov rdx, r11
    rdx = v6042;

    // 0x180fef9b7: shr rdx, cl
    rdx = t154;

    // 0x180fef9ba: add r15, rsi
    r15 = t155;

    // 0x180fef9bd: xor rdi, r9
    rdi = t156;

    // 0x180fef9c0: mov rsi, r11
    rsi = v6042;

    // 0x180fef9c3: shr rsi, 0x20
    rsi = t157;

    // 0x180fef9c7: mov ecx, edx
    rcx = t158;

    // 0x180fef9c9: shr rsi, cl
    rsi = t159;

    // 0x180fef9cc: imul rdi, r8
    rdi = t160;

    // 0x180fef9d0: xor rsi, r11
    rsi = t161;

    // 0x180fef9d3: imul rsi, r10
    rsi = t162;

    // 0x180fef9d7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2807;

    // 0x180fef9fa: mov r11, r15
    r11 = v6057;

    // 0x180fef9fd: sub rcx, r15
    rcx = t163;

    // 0x180fefa00: imul rcx, r8
    rcx = v6147;

    // 0x180fefa04: lea rbx, [r15 + rcx]
    rbx = t164;

    // 0x180fefa08: mov r13, rcx
    r13 = v6155;

    // 0x180fefa23: sub r8, rbx
    r8 = t165;

    // 0x180fefa26: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5386;

    // 0x180fefa41: xor rsi, rdi
    rsi = t166;

    // 0x180fefa53: sete dl
    rdx = t167;

    // 0x180fefa56: mov r8, rdx
    r8 = v6258;

    // 0x180fefa6b: mov r9, r14
    r9 = v6033;

    // 0x180fefa6e: xor r9, rsi
    r9 = t168;

    // 0x180fefa71: imul r9, rsi
    r9 = t169;

    // 0x180fefa75: mov rdx, r9
    rdx = v6288;

    // 0x180fefa7a: shr rdx, cl
    rdx = t170;

    // 0x180fefa7d: mov r10, r9
    r10 = v6288;

    // 0x180fefa80: shr r10, 0x20
    r10 = t171;

    // 0x180fefa84: mov ecx, edx
    rcx = t172;

    // 0x180fefa86: shr r10, cl
    r10 = t173;

    // 0x180fefa89: xor r10, r9
    r10 = t174;

    // 0x180fefa8c: imul r10, rsi
    r10 = t175;

    // 0x180fefa90: xor r10, rdi
    r10 = t176;

    // 0x180fefaa2: sete dl
    rdx = t177;

    // 0x180fefaa5: mov r12d, edx
    r12 = t178;

    // 0x180fefab9: mov r9, r14
    r9 = v6033;

    // 0x180fefabc: xor r9, rsi
    r9 = t179;

    // 0x180fefabf: imul r9, rsi
    r9 = t180;

    // 0x180fefac3: mov rdx, r9
    rdx = v6384;

    // 0x180fefac8: shr rdx, cl
    rdx = t181;

    // 0x180fefacb: mov r10, r9
    r10 = v6384;

    // 0x180feface: shr r10, 0x20
    r10 = t182;

    // 0x180fefad2: mov ecx, edx
    rcx = t183;

    // 0x180fefad4: shr r10, cl
    r10 = t184;

    // 0x180fefad7: xor r10, r9
    r10 = t185;

    // 0x180fefada: imul r10, rsi
    r10 = t186;

    // 0x180fefade: mov r9d, r8d
    r9 = t187;

    // 0x180fefae1: and r9b, r12b
    r9 = t188;

    // 0x180fefae4: and r9b, r15b
    r9 = t189;

    // 0x180fefae7: xor r10, rdi
    r10 = t190;

    // 0x180fefaf9: sete dl
    rdx = t191;

    // 0x180fefafc: mov r8d, edx
    r8 = t192;

    // 0x180fefb10: mov r10, r14
    r10 = v6033;

    // 0x180fefb13: xor r10, rsi
    r10 = t193;

    // 0x180fefb16: imul r10, rsi
    r10 = t194;

    // 0x180fefb1a: mov rdx, r10
    rdx = v6497;

    // 0x180fefb1f: shr rdx, cl
    rdx = t195;

    // 0x180fefb22: mov rax, r10
    rax = v6497;

    // 0x180fefb25: shr rax, 0x20
    rax = t196;

    // 0x180fefb29: mov ecx, edx
    rcx = t197;

    // 0x180fefb2b: shr rax, cl
    rax = t198;

    // 0x180fefb2e: xor rax, r10
    rax = t199;

    // 0x180fefb31: imul rax, rsi
    rax = t200;

    // 0x180fefb35: xor rax, rdi
    rax = t201;

    // 0x180fefb3f: sub rax, r11
    rax = t202;

    // 0x180fefb42: sub rax, r13
    rax = t203;

    // 0x180fefb45: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6219;

    // 0x180fefb49: sub rax, rdi
    rax = v6568;

    // 0x180fefb56: add r11, rax
    r11 = t204;

    // 0x180fefb59: movzx eax, r9b
    rax = t205;

    // 0x180fefb5d: and eax, r8d
    rax = t206;

    // 0x180fefb60: mov rsi, rax
    rsi = v6601;

    // 0x180fefb74: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3615;

    // 0x180fefb7b: mov r10, r13
    r10 = v6623;

    // 0x180fefb7e: xor r10, r9
    r10 = t207;

    // 0x180fefb81: imul r10, r9
    r10 = t208;

    // 0x180fefb85: mov r8, qword ptr [rbp - 0x58]
    r8 = v2807;

    // 0x180fefb90: mov rdx, r10
    rdx = v6634;

    // 0x180fefb95: shr rdx, cl
    rdx = t209;

    // 0x180fefb98: imul r11, rsi
    r11 = t210;

    // 0x180fefba3: lea rcx, [rdi + r11]
    rcx = v6668;

    // 0x180fefbae: add rcx, rbx
    rcx = t211;

    // 0x180fefbbb: sub r12, rcx
    r12 = t212;

    // 0x180fefbbe: mov rdi, r10
    rdi = v6634;

    // 0x180fefbc1: shr rdi, 0x20
    rdi = t213;

    // 0x180fefbc5: mov ecx, edx
    rcx = t214;

    // 0x180fefbc7: shr rdi, cl
    rdi = t215;

    // 0x180fefbd4: mov rdx, r13
    rdx = v6623;

    // 0x180fefbd7: xor rdx, rsi
    rdx = t216;

    // 0x180fefbda: imul rdx, rsi
    rdx = t217;

    // 0x180fefbde: mov r11, rdx
    r11 = v6744;

    // 0x180fefbe3: shr r11, cl
    r11 = t218;

    // 0x180fefbe6: xor rdi, r10
    rdi = t219;

    // 0x180fefbe9: imul rdi, r9
    rdi = t220;

    // 0x180fefbed: mov r9, rdx
    r9 = v6744;

    // 0x180fefbf0: shr r9, 0x20
    r9 = t221;

    // 0x180fefbf4: mov ecx, r11d
    rcx = t222;

    // 0x180fefbf7: shr r9, cl
    r9 = t223;

    // 0x180fefbfa: xor r9, rdx
    r9 = t224;

    // 0x180fefbfd: imul r9, rsi
    r9 = t225;

    // 0x180fefc01: xor r9, rdi
    r9 = t226;

    // 0x180fefc0e: mov r10, r13
    r10 = v6623;

    // 0x180fefc11: xor r10, rsi
    r10 = t227;

    // 0x180fefc14: imul r10, rsi
    r10 = t228;

    // 0x180fefc18: mov rdx, r10
    rdx = v6818;

    // 0x180fefc1d: shr rdx, cl
    rdx = t229;

    // 0x180fefc2a: xor r11, r9
    r11 = t230;

    // 0x180fefc2d: mov r9, r10
    r9 = v6818;

    // 0x180fefc30: shr r9, 0x20
    r9 = t231;

    // 0x180fefc34: mov ecx, edx
    rcx = t232;

    // 0x180fefc36: shr r9, cl
    r9 = t233;

    // 0x180fefc39: xor r9, r10
    r9 = t234;

    // 0x180fefc3c: imul r9, rsi
    r9 = t235;

    // 0x180fefc40: xor r9, rdi
    r9 = t236;

    // 0x180fefc4d: xor rcx, r9
    rcx = t237;

    // 0x180fefc53: mov r14b, byte ptr [rbp - 2]
    r14 = t238;

    // 0x180fefc5d: imul r12, rdx
    r12 = v6706;

    // 0x180fefc61: mov r15, rdx
    r15 = v6899;

    // 0x180fefc64: or rcx, r11
    rcx = t239;

    // 0x180fefc67: sete r9b
    r9 = t240;

    // 0x180fefc75: mov r10, r13
    r10 = v6623;

    // 0x180fefc78: xor r10, rsi
    r10 = t241;

    // 0x180fefc7b: imul r10, rsi
    r10 = t242;

    // 0x180fefc7f: mov rdx, r10
    rdx = v6927;

    // 0x180fefc84: shr rdx, cl
    rdx = t243;

    // 0x180fefc87: mov r11, r10
    r11 = v6927;

    // 0x180fefc8a: shr r11, 0x20
    r11 = t244;

    // 0x180fefc8e: mov ecx, edx
    rcx = t245;

    // 0x180fefc90: shr r11, cl
    r11 = t246;

    // 0x180fefc93: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4701;

    // 0x180fefca4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4635;

    // 0x180fefcac: xor r11, r10
    r11 = t247;

    // 0x180fefcaf: imul r11, rsi
    r11 = t248;

    // 0x180fefcb3: and r9b, r14b
    r9 = t249;

    // 0x180fefcb6: xor r11, rdi
    r11 = t250;

    // 0x180fefccc: sete r14b
    r14 = t251;

    // 0x180fefcd0: movzx ecx, r9b
    rcx = t252;

    // 0x180fefcd4: and r14d, ecx
    r14 = t253;

    // 0x180fefce1: mov r9, r13
    r9 = v6623;

    // 0x180fefce4: xor r9, rcx
    r9 = t254;

    // 0x180fefce7: imul r9, rcx
    r9 = t255;

    // 0x180fefceb: mov r8, r9
    r8 = v7036;

    // 0x180fefcf0: shr r8, cl
    r8 = t256;

    // 0x180fefcf3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6125;

    // 0x180fefcf7: or rcx, r15
    rcx = v7051;

    // 0x180fefcfa: mov r10, r15
    r10 = v6905;

    // 0x180fefd04: mov r15, qword ptr [rbp - 0x90]
    r15 = v6601;

    // 0x180fefd0b: or rcx, r15
    rcx = t257;

    // 0x180fefd15: mov rax, qword ptr [rbp - 0x20]
    rax = v5958;

    // 0x180fefd19: or rax, r14
    rax = t258;

    // 0x180fefd1c: or rax, rcx
    rax = t259;

    // 0x180fefd1f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6206;

    // 0x180fefd26: or rax, rsi
    rax = v7102;

    // 0x180fefd2d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3559;

    // 0x180fefd31: or rax, r11
    rax = t260;

    // 0x180fefd45: imul rcx, rax
    rcx = t261;

    // 0x180fefd53: add rax, rcx
    rax = t262;

    // 0x180fefd56: imul rax, r13
    rax = t263;

    // 0x180fefd5a: mov rdx, r9
    rdx = v7036;

    // 0x180fefd5d: shr rdx, 0x20
    rdx = t264;

    // 0x180fefd61: mov ecx, r8d
    rcx = t265;

    // 0x180fefd64: shr rdx, cl
    rdx = t266;

    // 0x180fefd67: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5417;

    // 0x180fefd6b: mov r8, qword ptr [rbp - 0x40]
    r8 = v5460;

    // 0x180fefd77: xor rdx, r9
    rdx = t267;

    // 0x180fefd84: imul rdx, rcx
    rdx = t268;

    // 0x180fefd88: xor rdx, rdi
    rdx = t269;

    // 0x180fefd8f: mov rcx, rdx
    rcx = v7218;

    // 0x180fefd92: sub rcx, qword ptr [rbp - 0x100]
    rcx = t270;

    // 0x180fefd99: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t271;

    // 0x180fefda0: sub rcx, qword ptr [rbp - 0x80]
    rcx = v7246;

    // 0x180fefda4: sub rcx, qword ptr [rbp - 0xe0]
    rcx = t272;

    // 0x180fefdab: sub rcx, r12
    rcx = t273;

    // 0x180fefdb8: add rdx, rcx
    rdx = t274;

    // 0x180fefdbb: add rbx, qword ptr [rbp - 0xd8]
    rbx = t275;

    // 0x180fefdc2: add rbx, qword ptr [rbp - 0xf0]
    rbx = t276;

    // 0x180fefdc9: add rbx, r12
    rbx = t277;

    // 0x180fefdcc: imul rdx, r14
    rdx = t278;

    // 0x180fefdda: add rbx, rcx
    rbx = t279;

    // 0x180fefddd: add rbx, rdx
    rbx = t280;

    // 0x180fefde0: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x180fefdf0: mov r9b, byte ptr [rbp - 4]
    r9 = t281;

    // 0x180fefdf4: mov eax, r9d
    rax = t282;

    // 0x180fefdf7: or al, byte ptr [rbp - 3]
    rax = t283;

    // 0x180fefdfc: mov rbx, rsi
    rbx = v7109;

    // 0x180fefe0b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4701;

    // 0x180fefe1e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3628;

    // 0x180fefe25: lea rcx, [rax + rdi]
    rcx = t284;

    // 0x180fefe29: mov rdx, r13
    rdx = v7391;

    // 0x180fefe3e: sub rsi, rdx
    rsi = v7410;

    // 0x180fefe41: imul rsi, r15
    rsi = t285;

    // 0x180fefe45: add rsi, rdx
    rsi = v7422;

    // 0x180fefe52: imul rdx, rdi
    rdx = t286;

    // 0x180fefe64: add rdi, rsi
    rdi = t287;

    // 0x180fefe67: sub rcx, rsi
    rcx = t288;

    // 0x180fefe6a: sub rdx, rsi
    rdx = t289;

    // 0x180fefe6d: add rdx, rax
    rdx = t290;

    // 0x180fefe70: imul rcx, r10
    rcx = v7454;

    // 0x180fefe74: add rdi, rcx
    rdi = t291;

    // 0x180fefe77: sub rdx, rcx
    rdx = t292;

    // 0x180fefe7a: imul rdx, r14
    rdx = t293;

    // 0x180fefe7e: add rdx, rdi
    rdx = t294;

    // 0x180fefe95: mov ecx, dword ptr [rbp - 0x74]
    rcx = t295;

    // 0x180fefe98: and cl, byte ptr [rbp - 5]
    rcx = t296;

    // 0x180fefe9b: movzx ecx, cl
    rcx = t297;

    // 0x180fefe9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5758;

    // 0x180fefea2: and edx, ecx
    rdx = t298;

    // 0x180fefea4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6258;

    // 0x180fefea8: and ecx, dword ptr [rbp - 0x6c]
    rcx = t299;

    // 0x180fefeab: mov edi, dword ptr [rbp - 0x70]
    rdi = t300;

    // 0x180fefeae: and edi, esi
    rdi = t301;

    // 0x180fefeb0: and ecx, edi
    rcx = t302;

    // 0x180fefeb2: or ecx, eax
    rcx = t303;

    // 0x180fefeb4: mov rax, qword ptr [rbp - 0x28]
    rax = v5386;

    // 0x180fefebe: or ecx, r14d
    rcx = t304;

    // 0x180fefec5: or edx, ecx
    rdx = t305;

    // 0x180fefec7: mov rcx, rdx
    rcx = v7642;

    // 0x180fefeca: or ecx, r11d
    rcx = t306;

    // 0x180fefecd: or ecx, eax
    rcx = t306;

    // 0x180fefed9: imul rsi, rcx
    rsi = t307;

    // 0x180fefedd: mov rax, rcx
    rax = v7659;

    // 0x180fefeee: mul rcx
    rax = t308;
    rdx = t309;

    // 0x180fefef1: mov rcx, rax
    rcx = v7687;

    // 0x180fefef4: add rdx, rsi
    rdx = t310;

    // 0x180feff01: add rcx, rax
    rcx = t311;

    // 0x180feff0e: adc rsi, rdx
    rsi = t312;

    // 0x180feff11: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3654;

    // 0x180feff1c: mov rax, rcx
    rax = v7704;

    // 0x180feff22: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3641;

    // 0x180feff2d: add rdx, rdi
    rdx = v7737;

    // 0x180feff30: add rdx, rsi
    rdx = v7724;

    // 0x180feff3d: mov eax, r9d
    rax = t313;

    // 0x180feff40: or al, byte ptr [rbp - 9]
    rax = t314;

    // 0x180feff43: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3745;

    // 0x180feff4a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3667;

    // 0x180feff51: sub rcx, rdx
    rcx = t315;

    // 0x180feff5a: or rax, r14
    rax = v7018;

    // 0x180feff5d: imul rax, rcx
    rax = t316;

    // 0x180feff61: add rax, rdx
    rax = t317;

    // 0x180feff9d: mov r9, qword ptr [rbp - 0x108]
    r9 = v7131;

    // 0x180feffa4: imul rdi, r9
    rdi = t318;

    // 0x180feffb2: add rsi, rdi
    rsi = t319;

    // 0x180feffb5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3680;

    // 0x180feffbc: sub rax, r8
    rax = t320;

    // 0x180feffbf: imul rax, qword ptr [rbp - 0x30]
    rax = v7878;

    // 0x180feffce: imul rdi, r8
    rdi = t321;

    // 0x180feffd2: add r8, rax
    r8 = t322;

    // 0x180feffd5: sub rcx, r8
    rcx = t323;

    // 0x180feffdc: sub rdx, r8
    rdx = t324;

    // 0x180feffdf: mov r10, qword ptr [rbp - 0x150]
    r10 = v3719;

    // 0x180feffe6: imul rsi, r10
    rsi = t325;

    // 0x180feffea: sub r10, r8
    r10 = t326;

    // 0x180feffed: add r8, rcx
    r8 = v7896;

    // 0x180fefff0: sub rdx, rcx
    rdx = v7916;

    // 0x180fefff3: sub r10, rcx
    r10 = v7930;

    // 0x180fefff6: add rcx, rax
    rcx = v7886;

    // 0x180fefff9: sub rdi, rcx
    rdi = t327;

    // 0x180fefffc: imul rdx, r15
    rdx = t328;

    // 0x180ff0000: add r8, rdx
    r8 = t329;

    // 0x180ff0003: sub r10, rdx
    r10 = t330;

    // 0x180ff0006: sub rdi, rdx
    rdi = t331;

    // 0x180ff0009: mov r11, qword ptr [rbp - 0x98]
    r11 = v6905;

    // 0x180ff0010: imul r10, r11
    r10 = v7990;

    // 0x180ff0014: add r8, r10
    r8 = t332;

    // 0x180ff0017: sub rdi, r10
    rdi = t333;

    // 0x180ff001a: imul rdi, r14
    rdi = t334;

    // 0x180ff001e: add rdi, r8
    rdi = t335;

    // 0x180ff002f: or al, byte ptr [rbp - 6]
    rax = t336;

    // 0x180ff0032: mov cl, byte ptr [rbp - 7]
    rcx = t337;

    // 0x180ff0035: or cl, byte ptr [rbp - 8]
    rcx = t338;

    // 0x180ff0038: or cl, al
    rcx = t339;

    // 0x180ff003a: mov eax, ecx
    rax = t340;

    // 0x180ff004a: mov r10, qword ptr [rbp - 0x158]
    r10 = v3693;

    // 0x180ff0055: movzx eax, al
    rax = t341;

    // 0x180ff0058: mov rdi, rax
    rdi = v8098;

    // 0x180ff006d: add r8, rdx
    r8 = v8092;

    // 0x180ff0082: add rdi, rdx
    rdi = v8122;

    // 0x180ff0089: add rdi, r8
    rdi = v8112;

    // 0x180ff009e: imul rcx, r9
    rcx = t342;

    // 0x180ff00a2: mov r8, r9
    r8 = v7860;

    // 0x180ff00af: add rdx, rcx
    rdx = t343;

    // 0x180ff00b2: imul rdx, qword ptr [rbp - 0x160]
    rdx = t344;

    // 0x180ff00d4: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3732;

    // 0x180ff00db: imul rcx, rdx
    rcx = t345;

    // 0x180ff00df: mov r9, qword ptr [rbp - 0x40]
    r9 = v7192;

    // 0x180ff00e3: sub rdx, r9
    rdx = t346;

    // 0x180ff00e6: mov rsi, r13
    rsi = v7391;

    // 0x180ff00fb: sub rdi, rsi
    rdi = v8231;

    // 0x180ff00fe: imul rdi, r15
    rdi = t347;

    // 0x180ff0102: add rdi, rsi
    rdi = v8243;

    // 0x180ff0105: sub rdx, rdi
    rdx = t348;

    // 0x180ff0108: sub rcx, rdi
    rcx = t349;

    // 0x180ff010b: lea rsi, [rdi + r9]
    rsi = t350;

    // 0x180ff010f: sub rcx, r9
    rcx = t351;

    // 0x180ff0112: imul rdx, r11
    rdx = v8255;

    // 0x180ff0116: add rsi, rdx
    rsi = t352;

    // 0x180ff0119: sub rcx, rdx
    rcx = t353;

    // 0x180ff011c: imul rcx, r14
    rcx = t354;

    // 0x180ff0120: add rcx, rsi
    rcx = t355;

    // 0x180ff0135: imul rcx, r8
    rcx = t356;

    // 0x180ff0143: add rdx, rcx
    rdx = t357;

    // 0x180ff0146: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t358;

    // 0x180ff0160: imul rcx, r8
    rcx = t359;

    // 0x180ff016e: add rdx, rcx
    rdx = t360;

    // 0x180ff0171: imul rdx, qword ptr [rbp - 0x170]
    rdx = t361;

    // 0x180ff0181: or rax, r14
    rax = t362;

    // 0x180ff018e: imul rcx, rax
    rcx = t363;

    // 0x180ff019c: add rsi, rcx
    rsi = t364;

    // 0x180ff019f: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t365;

    // 0x180ff01b1: mov rax, qword ptr [rbp - 0x38]
    rax = v7659;

    // 0x180ff01b5: imul rcx, rax
    rcx = t366;

    // 0x180ff01c3: mul rdx
    rax = t367;
    rdx = t368;

    // 0x180ff01c6: add rdx, rcx
    rdx = t369;

    // 0x180ff01d3: add rax, rcx
    rax = t370;

    // 0x180ff01e0: adc rcx, rdx
    rcx = t371;

    // 0x180ff01eb: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3784;

    // 0x180ff01f6: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3771;

    // 0x180ff0204: add rdx, rsi
    rdx = v8475;

    // 0x180ff0207: add rdx, rcx
    rdx = v8469;

    // 0x180ff021a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7075;

    // 0x180ff0221: or rcx, rbx
    rcx = v8522;

    // 0x180ff0224: mov rax, rcx
    rax = v8524;

    // 0x180ff0227: mov r8, rcx
    r8 = v8524;

    // 0x180ff022a: or rax, r14
    rax = t372;

    // 0x180ff023e: imul rcx, rax
    rcx = t373;

    // 0x180ff024c: add rax, rcx
    rax = t374;

    // 0x180ff024f: imul rax, qword ptr [rbp - 0x188]
    rax = t375;

    // 0x180ff025f: mov rax, qword ptr [rbp - 0x18]
    rax = v7623;

    // 0x180ff0263: or eax, dword ptr [rbp - 0x28]
    rax = t304;

    // 0x180ff0274: imul rsi, rax
    rsi = t376;

    // 0x180ff0282: mul rcx
    rax = t377;
    rdx = t378;

    // 0x180ff0285: mov rcx, rax
    rcx = v8612;

    // 0x180ff0288: add rdx, rsi
    rdx = t379;

    // 0x180ff0295: add rcx, rax
    rcx = t380;

    // 0x180ff02a2: adc rsi, rdx
    rsi = t381;

    // 0x180ff02a5: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3823;

    // 0x180ff02b0: mov rax, rcx
    rax = v8629;

    // 0x180ff02b6: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3810;

    // 0x180ff02c1: add rdx, rdi
    rdx = v8662;

    // 0x180ff02c4: add rdx, rsi
    rdx = v8649;

    // 0x180ff02d7: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3469;

    // 0x180ff02de: or rdx, qword ptr [rbp - 0x1b0]
    rdx = t382;

    // 0x180ff02e5: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3529;

    // 0x180ff02ec: or rax, qword ptr [rbp - 0x20]
    rax = t383;

    // 0x180ff02f0: or rdx, rax
    rdx = t384;

    // 0x180ff02fd: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3836;

    // 0x180ff031a: add rax, rcx
    rax = v8733;

    // 0x180ff0339: add rdx, rcx
    rdx = v8757;

    // 0x180ff034e: add rsi, rcx
    rsi = v8757;

    // 0x180ff0351: add rax, rdx
    rax = v8775;

    // 0x180ff0354: sub rsi, rdx
    rsi = v8785;

    // 0x180ff035b: add rsi, rax
    rsi = v8793;

    // 0x180ff0366: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v2794;

    // 0x180ff036d: lea rax, [r8 + 0x60]
    rax = t385;

    // 0x180ff037b: and rax, rcx
    rax = t386;

    // 0x180ff0382: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v3046;

    // 0x180ff0389: mov edi, r14d
    rdi = t387;

    // 0x180ff038c: adc edi, 0
    rdi = t388;

    // 0x180ff038f: shl rdi, 0x25
    rdi = t389;

    // 0x180ff0393: or rdi, rax
    rdi = t390;

    // 0x180ff03a0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3221;

    // 0x180ff03a7: mov r11, rdx
    r11 = v8883;

    // 0x180ff03aa: xor r11, rbx
    r11 = t391;

    // 0x180ff03ad: imul r11, rbx
    r11 = t392;

    // 0x180ff03b1: mov rax, r11
    rax = v8894;

    // 0x180ff03ba: shr rax, cl
    rax = t393;

    // 0x180ff03c7: imul r9, rdi
    r9 = t394;

    // 0x180ff03cb: mov r10, r11
    r10 = v8894;

    // 0x180ff03ce: shr r10, 0x20
    r10 = t395;

    // 0x180ff03d2: mov ecx, eax
    rcx = t396;

    // 0x180ff03d4: shr r10, cl
    r10 = t397;

    // 0x180ff03e1: xor rdx, r15
    rdx = t398;

    // 0x180ff03e4: imul rdx, r15
    rdx = t399;

    // 0x180ff03e8: mov rax, rdx
    rax = v8945;

    // 0x180ff03ed: shr rax, cl
    rax = t400;

    // 0x180ff03fa: imul rsi, rdi
    rsi = t401;

    // 0x180ff03fe: xor r10, r11
    r10 = t402;

    // 0x180ff0401: mov rdi, rdx
    rdi = v8945;

    // 0x180ff0404: shr rdi, 0x20
    rdi = t403;

    // 0x180ff0408: mov ecx, eax
    rcx = t404;

    // 0x180ff040a: shr rdi, cl
    rdi = t405;

    // 0x180ff040d: imul r10, rbx
    r10 = t406;

    // 0x180ff0411: xor rdi, rdx
    rdi = t407;

    // 0x180ff0414: imul rdi, r15
    rdi = t408;

    // 0x180ff0418: xor rdi, r10
    rdi = t409;

    // 0x180ff0425: xor rax, rdi
    rax = t410;

    // 0x180ff0432: add rcx, rax
    rcx = t411;

    // 0x180ff0435: mov rdi, r8
    rdi = v8832;

    // 0x180ff0438: lea rax, [rcx + r8]
    rax = t412;

    // 0x180ff0446: and rax, r8
    rax = t413;

    // 0x180ff0449: shr rcx, 0x25
    rcx = t414;

    // 0x180ff0454: adc ecx, r14d
    rcx = t415;

    // 0x180ff0457: shl rcx, 0x25
    rcx = t416;

    // 0x180ff045b: or rcx, rax
    rcx = t417;

    // 0x180ff0468: imul rax, rcx
    rax = t418;

    // 0x180ff046c: add rax, rsi
    rax = t419;

    // 0x180ff046f: add rsi, rdi
    rsi = t420;

    // 0x180ff0472: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3559;

    // 0x180ff0476: imul rax, rdi
    rax = t421;

    // 0x180ff047a: add r9, rax
    r9 = t422;

    // 0x180ff047d: sub rsi, rax
    rsi = t423;

    // 0x180ff0480: imul rsi, qword ptr [rbp - 0x60]
    rsi = t424;

    // 0x180ff0485: add rsi, r9
    rsi = t425;

    // 0x180ff049a: mov rax, qword ptr [rbp - 0x18]
    rax = v8586;

    // 0x180ff049e: imul rsi, rax
    rsi = t426;

    // 0x180ff04ac: mul rcx
    rax = t427;
    rdx = t428;

    // 0x180ff04af: mov rcx, rax
    rcx = v9161;

    // 0x180ff04b2: add rdx, rsi
    rdx = t429;

    // 0x180ff04bf: add rcx, rax
    rcx = t430;

    // 0x180ff04cc: adc rsi, rdx
    rsi = t431;

    // 0x180ff04cf: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3862;

    // 0x180ff04da: mov rax, rcx
    rax = v9178;

    // 0x180ff04e0: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3849;

    // 0x180ff04eb: add rdx, r8
    rdx = v9211;

    // 0x180ff04ee: add rdx, rsi
    rdx = v9198;

    // 0x180ff050f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3875;

    // 0x180ff0528: mov rax, r13
    rax = v9263;

    // 0x180ff052f: add rax, rsi
    rax = v9259;

    // 0x180ff0544: add rdx, r13
    rdx = v9283;

    // 0x180ff0547: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6601;

    // 0x180ff0552: add rax, rdx
    rax = v9303;

    // 0x180ff0555: sub r13, rdx
    r13 = v9283;

    // 0x180ff056a: add rcx, r13
    rcx = v9315;

    // 0x180ff056d: add rdx, r13
    rdx = v9315;

    // 0x180ff0570: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6905;

    // 0x180ff057b: add rax, rcx
    rax = v9351;

    // 0x180ff057e: sub rdx, rcx
    rdx = v9341;

    // 0x180ff0581: mov r14, qword ptr [rbp - 0xe8]
    r14 = v7018;

    // 0x180ff058c: add rdx, rax
    rdx = v9355;

    // 0x180ff05a1: add rcx, qword ptr [rbp - 0x148]
    rcx = t432;

    // 0x180ff05a8: imul rcx, rdi
    rcx = t433;

    // 0x180ff05b6: sub rax, rcx
    rax = t434;

    // 0x180ff05b9: mov r8, qword ptr [rbp - 0x30]
    r8 = v6125;

    // 0x180ff05bd: imul rax, r8
    rax = v9412;

    // 0x180ff05c1: add rax, rcx
    rax = t435;

    // 0x180ff05ce: sub rcx, rax
    rcx = t436;

    // 0x180ff05d1: mov r10, qword ptr [rbp - 0x88]
    r10 = v6206;

    // 0x180ff05dc: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6542;

    // 0x180ff05e3: sub rdx, rax
    rdx = t437;

    // 0x180ff05e6: sub rdx, rcx
    rdx = v9452;

    // 0x180ff05e9: mov r9, rdx
    r9 = v9460;

    // 0x180ff05f6: add rdx, r9
    rdx = t438;

    // 0x180ff05f9: imul rdx, rsi
    rdx = t439;

    // 0x180ff05fd: mov r9, rsi
    r9 = v9301;

    // 0x180ff0600: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7218;

    // 0x180ff0604: sub rsi, rax
    rsi = t440;

    // 0x180ff0607: sub rsi, rcx
    rsi = v9488;

    // 0x180ff060a: sub rsi, rdx
    rsi = t441;

    // 0x180ff060d: mov r11, rsi
    r11 = v9504;

    // 0x180ff061a: add rsi, r11
    rsi = t442;

    // 0x180ff061d: add rax, qword ptr [rbp - 0xd8]
    rax = t443;

    // 0x180ff0624: add rax, rcx
    rax = v9524;

    // 0x180ff0627: add rax, rdx
    rax = t444;

    // 0x180ff0634: add rcx, rax
    rcx = t445;

    // 0x180ff0637: imul rsi, r14
    rsi = t446;

    // 0x180ff063b: add rcx, rsi
    rcx = t447;

    // 0x180ff0650: imul rcx, rdi
    rcx = t448;

    // 0x180ff065e: add rax, rcx
    rax = t449;

    // 0x180ff0661: imul rax, qword ptr [rbp - 0x20]
    rax = t450;

    // 0x180ff0666: sub rcx, rax
    rcx = t451;

    // 0x180ff0673: add rdx, rcx
    rdx = t452;

    // 0x180ff0676: imul rdx, r8
    rdx = v9611;

    // 0x180ff067a: sub rcx, rdx
    rcx = t453;

    // 0x180ff0687: add rsi, rcx
    rsi = t454;

    // 0x180ff068a: add rsi, 0x32832
    rsi = t455;

    // 0x180ff0695: sub rcx, rsi
    rcx = v9623;

    // 0x180ff06a2: add rdi, rcx
    rdi = t456;

    // 0x180ff06a5: imul rdi, r9
    rdi = t457;

    // 0x180ff06a9: sub rcx, rdi
    rcx = t458;

    // 0x180ff06b6: add r8, rcx
    r8 = t459;

    // 0x180ff06b9: imul r8, rbx
    r8 = v9685;

    // 0x180ff06bd: sub rcx, r8
    rcx = t460;

    // 0x180ff06ca: add r9, rcx
    r9 = t461;

    // 0x180ff06cd: add rax, qword ptr [rbp - 0x1e8]
    rax = t462;

    // 0x180ff06d4: add rax, rdx
    rax = t463;

    // 0x180ff06d7: add rax, qword ptr [r12]
    rax = t464;

    // 0x180ff06db: imul r9, r14
    r9 = t465;

    // 0x180ff06df: add rax, rsi
    rax = v9731;

    // 0x180ff06e2: add rax, rdi
    rax = t466;

    // 0x180ff06e5: add rax, r8
    rax = t467;

    // 0x180ff06f2: add rcx, rax
    rcx = t468;

    // 0x180ff06f5: add rcx, r9
    rcx = t469;

    // 0x180ff06ff: pop rbp
    rbp = v2057;

    // 0x1803eae61: mov rsp, r12
    rsp = v7334;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7165;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7502;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7821;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8032;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8142;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8179;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7926;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8305;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8340;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8371;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8409;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8569;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8813;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9132;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9377;

    // 0x180185c29: mov r15, rdx
    r15 = v9827;

    // 0x180185c2c: mov r8, rcx
    r8 = v9825;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v9993;

    // 0x180185c78: imul rax, rdx
    rax = t470;

    // 0x180185c7c: mov rbp, rax
    rbp = v10013;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t471;

    // 0x180185c83: mov rcx, rax
    rcx = v10013;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t472;

    // 0x180185c8a: shr rbp, cl
    rbp = t473;

    // 0x180185ca1: xor rbp, rax
    rbp = t474;

    // 0x180185cae: imul rbp, rdx
    rbp = t475;

    // 0x180185cb2: xor rbp, r15
    rbp = t476;

    // 0x180185e2a: imul rax, rbp
    rax = t477;

    // 0x180185e2e: xor r14, r15
    r14 = t478;

    // 0x180185e31: xor r14, rax
    r14 = t479;

    // 0x180185e34: imul rsi, rbp
    rsi = t480;

    // 0x180185e38: xor rbx, r15
    rbx = t481;

    // 0x180185e3b: xor rbx, rsi
    rbx = t482;

    // 0x180185e3e: imul rdi, rbp
    rdi = t483;

    // 0x180185e42: xor rdi, r10
    rdi = t484;

    // 0x180185e45: imul r12, rbp
    r12 = t485;

    // 0x180185e50: neg r12
    r12 = t486;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t487;

    // 0x180185e6c: neg rax
    rax = t488;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t489;

    // 0x180185e88: neg rax
    rax = t490;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t491;

    // 0x180185e9a: neg r13
    r13 = t492;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t493;

    // 0x180185eac: sub rax, r9
    rax = t494;

    // 0x180185eaf: mov r8, r14
    r8 = v10096;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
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
    *(uint8_t*)0x7fff001fee7f = t502;
    *(uint8_t*)0x7fff001fee7e = t503;
    *(uint8_t*)0x7fff001fee7d = t504;
    *(uint8_t*)0x7fff001fee7c = t505;
    *(uint8_t*)0x7fff001fee7b = t506;
    *(uint8_t*)0x7fff001fee7a = t507;
    *(uint8_t*)0x7fff001fee79 = t508;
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
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001feebf = t516;
    *(uint8_t*)0x7fff001feebe = t517;
    *(uint8_t*)0x7fff001feebd = t518;
    *(uint8_t*)0x7fff001feebc = t519;
    *(uint8_t*)0x7fff001feebb = t520;
    *(uint8_t*)0x7fff001feeba = t521;
    *(uint8_t*)0x7fff001feeb9 = t522;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t523;
    *(uint8_t*)0x7fff001feec6 = t524;
    *(uint8_t*)0x7fff001feec5 = t525;
    *(uint8_t*)0x7fff001feec4 = t526;
    *(uint8_t*)0x7fff001feec3 = t527;
    *(uint8_t*)0x7fff001feec2 = t528;
    *(uint8_t*)0x7fff001feec1 = t529;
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
    *(uint8_t*)0x7fff001feee7 = t530;
    *(uint8_t*)0x7fff001feee6 = t531;
    *(uint8_t*)0x7fff001feee5 = t532;
    *(uint8_t*)0x7fff001feee4 = t533;
    *(uint8_t*)0x7fff001feee3 = t534;
    *(uint8_t*)0x7fff001feee2 = t535;
    *(uint8_t*)0x7fff001feee1 = t536;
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
    *(uint8_t*)0x7fff001feeff = t537;
    *(uint8_t*)0x7fff001feefe = t538;
    *(uint8_t*)0x7fff001feefd = t539;
    *(uint8_t*)0x7fff001feefc = t540;
    *(uint8_t*)0x7fff001feefb = t541;
    *(uint8_t*)0x7fff001feefa = t542;
    *(uint8_t*)0x7fff001feef9 = t543;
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
    *(uint8_t*)0x7fff001fef0f = t544;
    *(uint8_t*)0x7fff001fef0e = t545;
    *(uint8_t*)0x7fff001fef0d = t546;
    *(uint8_t*)0x7fff001fef0c = t547;
    *(uint8_t*)0x7fff001fef0b = t548;
    *(uint8_t*)0x7fff001fef0a = t549;
    *(uint8_t*)0x7fff001fef09 = t550;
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
    *(uint8_t*)0x7fff001fef37 = t551;
    *(uint8_t*)0x7fff001fef36 = t552;
    *(uint8_t*)0x7fff001fef35 = t553;
    *(uint8_t*)0x7fff001fef34 = t554;
    *(uint8_t*)0x7fff001fef33 = t555;
    *(uint8_t*)0x7fff001fef32 = t556;
    *(uint8_t*)0x7fff001fef31 = t557;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t565;
    *(uint8_t*)0x7fff001fef7e = t566;
    *(uint8_t*)0x7fff001fef7d = t567;
    *(uint8_t*)0x7fff001fef7c = t568;
    *(uint8_t*)0x7fff001fef7b = t569;
    *(uint8_t*)0x7fff001fef7a = t570;
    *(uint8_t*)0x7fff001fef79 = t571;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t572;
    *(uint8_t*)0x7fff001fefbe = t573;
    *(uint8_t*)0x7fff001fefbd = t574;
    *(uint8_t*)0x7fff001fefbc = t575;
    *(uint8_t*)0x7fff001fefbb = t576;
    *(uint8_t*)0x7fff001fefba = t577;
    *(uint8_t*)0x7fff001fefb9 = t578;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ff713: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18164ae7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18164ae8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180feef8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t572;
    *(uint8_t*)0x7fff001fee36 = t573;
    *(uint8_t*)0x7fff001fee35 = t574;
    *(uint8_t*)0x7fff001fee34 = t575;
    *(uint8_t*)0x7fff001fee33 = t576;
    *(uint8_t*)0x7fff001fee32 = t577;
    *(uint8_t*)0x7fff001fee31 = t578;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180feefaa: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t579;
    *(uint8_t*)0x7fff001fec5e = t580;
    *(uint8_t*)0x7fff001fec5d = t581;
    *(uint8_t*)0x7fff001fec5c = t582;
    *(uint8_t*)0x7fff001fec5b = t583;
    *(uint8_t*)0x7fff001fec5a = t584;
    *(uint8_t*)0x7fff001fec59 = t585;
    *(uint64_t*)0x7fff001fec58 = v2794;

    // 0x180feefd0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x90a642dbe5d09b;

    // 0x180feefd3: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180feefe1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x90a642dbe5d09c;

    // 0x180feefe7: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180feeff6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x26a4589822ecbcd6;

    // 0x180feeffd: mov dword ptr [rbp - 0x4c], esi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x180fef00a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x26a4589822ecbcd5;

    // 0x180fef010: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180fef018: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2897;

    // 0x180fef023: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180fef02a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x180fef05b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t586;
    *(uint8_t*)0x7fff001fec56 = t587;
    *(uint8_t*)0x7fff001fec55 = t588;
    *(uint8_t*)0x7fff001fec54 = t589;
    *(uint8_t*)0x7fff001fec53 = t590;
    *(uint8_t*)0x7fff001fec52 = t591;
    *(uint8_t*)0x7fff001fec51 = t592;
    *(uint64_t*)0x7fff001fec50 = v2984;

    // 0x180fef06a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t593;
    *(uint8_t*)0x7fff001fed86 = t594;
    *(uint8_t*)0x7fff001fed85 = t595;
    *(uint8_t*)0x7fff001fed84 = t596;
    *(uint8_t*)0x7fff001fed83 = t597;
    *(uint8_t*)0x7fff001fed82 = t598;
    *(uint8_t*)0x7fff001fed81 = t599;
    *(uint64_t*)0x7fff001fed80 = v3004;

    // 0x180fef087: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t600;
    *(uint8_t*)0x7fff001fec66 = t601;
    *(uint8_t*)0x7fff001fec65 = t602;
    *(uint8_t*)0x7fff001fec64 = t603;
    *(uint8_t*)0x7fff001fec63 = t604;
    *(uint8_t*)0x7fff001fec62 = t605;
    *(uint8_t*)0x7fff001fec61 = t606;
    *(uint64_t*)0x7fff001fec60 = v3046;

    // 0x180fef095: cmp rax, 1
    *(bytes<0>*)<sym> = t607;

    // 0x180fef099: mov eax, edi
    *(bytes<0>*)<sym> = t608;

    // 0x180fef09b: adc eax, -1
    *(bytes<0>*)<sym> = t609;

    // 0x180fef09e: sub eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x180fef0a3: cmp rcx, rsi
    *(bytes<0>*)<sym> = t611;

    // 0x180fef0a6: adc eax, 0
    *(bytes<0>*)<sym> = t612;

    // 0x180fef0cd: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x69;
    *(uint8_t*)0x7fff001fedde = 0xeb;
    *(uint8_t*)0x7fff001feddd = 0x5a;
    *(uint8_t*)0x7fff001feddc = 0xe6;
    *(uint8_t*)0x7fff001feddb = 0x41;
    *(uint8_t*)0x7fff001fedda = 0x8f;
    *(uint8_t*)0x7fff001fedd9 = 0x51;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x180fef0e9: mov ecx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x180fef115: mov ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x180fef131: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t615;
    *(uint8_t*)0x7fff001fed6e = t616;
    *(uint8_t*)0x7fff001fed6d = t617;
    *(uint8_t*)0x7fff001fed6c = t618;
    *(uint8_t*)0x7fff001fed6b = t619;
    *(uint8_t*)0x7fff001fed6a = t620;
    *(uint8_t*)0x7fff001fed69 = t621;
    *(uint64_t*)0x7fff001fed68 = v3221;

    // 0x180fef145: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x180fef157: mov ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x180fef187: mov ecx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x180fef193: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t624;
    *(uint8_t*)0x7fff001fedfe = t625;
    *(uint8_t*)0x7fff001fedfd = t626;
    *(uint8_t*)0x7fff001fedfc = t627;
    *(uint8_t*)0x7fff001fedfb = t628;
    *(uint8_t*)0x7fff001fedfa = t629;
    *(uint8_t*)0x7fff001fedf9 = t630;
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x180fef1ae: cmp rsi, rax
    *(bytes<0>*)<sym> = t631;

    // 0x180fef1b4: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3469;

    // 0x180fef1d1: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3500;

    // 0x180fef1eb: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3529;

    // 0x180fef1fa: and edi, edx
    *(bytes<0>*)<sym> = t632;

    // 0x180fef1fc: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v3559;

    // 0x180fef213: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t640;
    *(uint8_t*)0x7fff001fec4e = t641;
    *(uint8_t*)0x7fff001fec4d = t642;
    *(uint8_t*)0x7fff001fec4c = t643;
    *(uint8_t*)0x7fff001fec4b = t644;
    *(uint8_t*)0x7fff001fec4a = t645;
    *(uint8_t*)0x7fff001fec49 = t646;
    *(uint64_t*)0x7fff001fec48 = v3583;

    // 0x180fef21e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x96;
    *(uint8_t*)0x7fff001fed5e = 0xea;
    *(uint8_t*)0x7fff001fed5d = 0xbf;
    *(uint8_t*)0x7fff001fed5c = 0xa4;
    *(uint8_t*)0x7fff001fed5b = 0xac;
    *(uint8_t*)0x7fff001fed5a = 0xb4;
    *(uint8_t*)0x7fff001fed59 = 0x4d;
    *(uint64_t*)0x7fff001fed58 = v3602;

    // 0x180fef22a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t647;
    *(uint8_t*)0x7fff001fed96 = t648;
    *(uint8_t*)0x7fff001fed95 = t649;
    *(uint8_t*)0x7fff001fed94 = t650;
    *(uint8_t*)0x7fff001fed93 = t651;
    *(uint8_t*)0x7fff001fed92 = t652;
    *(uint8_t*)0x7fff001fed91 = t653;
    *(uint64_t*)0x7fff001fed90 = v3615;

    // 0x180fef236: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t654;
    *(uint8_t*)0x7fff001fed0e = t655;
    *(uint8_t*)0x7fff001fed0d = t656;
    *(uint8_t*)0x7fff001fed0c = t657;
    *(uint8_t*)0x7fff001fed0b = t658;
    *(uint8_t*)0x7fff001fed0a = t659;
    *(uint8_t*)0x7fff001fed09 = t660;
    *(uint64_t*)0x7fff001fed08 = v3628;

    // 0x180fef242: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3641;

    // 0x180fef24e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3654;

    // 0x180fef25a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t661;
    *(uint8_t*)0x7fff001fecf6 = t662;
    *(uint8_t*)0x7fff001fecf5 = t663;
    *(uint8_t*)0x7fff001fecf4 = t664;
    *(uint8_t*)0x7fff001fecf3 = t665;
    *(uint8_t*)0x7fff001fecf2 = t666;
    *(uint8_t*)0x7fff001fecf1 = t667;
    *(uint64_t*)0x7fff001fecf0 = v3667;

    // 0x180fef269: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t668;
    *(uint8_t*)0x7fff001fed76 = t669;
    *(uint8_t*)0x7fff001fed75 = t670;
    *(uint8_t*)0x7fff001fed74 = t671;
    *(uint8_t*)0x7fff001fed73 = t672;
    *(uint8_t*)0x7fff001fed72 = t673;
    *(uint8_t*)0x7fff001fed71 = t674;
    *(uint64_t*)0x7fff001fed70 = v3680;

    // 0x180fef278: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3693;

    // 0x180fef287: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t675;
    *(uint8_t*)0x7fff001fecd6 = t676;
    *(uint8_t*)0x7fff001fecd5 = t677;
    *(uint8_t*)0x7fff001fecd4 = t678;
    *(uint8_t*)0x7fff001fecd3 = t679;
    *(uint8_t*)0x7fff001fecd2 = t680;
    *(uint8_t*)0x7fff001fecd1 = t681;
    *(uint64_t*)0x7fff001fecd0 = v3706;

    // 0x180fef296: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t682;
    *(uint8_t*)0x7fff001fece6 = t683;
    *(uint8_t*)0x7fff001fece5 = t684;
    *(uint8_t*)0x7fff001fece4 = t685;
    *(uint8_t*)0x7fff001fece3 = t686;
    *(uint8_t*)0x7fff001fece2 = t687;
    *(uint8_t*)0x7fff001fece1 = t688;
    *(uint64_t*)0x7fff001fece0 = v3719;

    // 0x180fef2a5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t689;
    *(uint8_t*)0x7fff001fecce = t690;
    *(uint8_t*)0x7fff001feccd = t691;
    *(uint8_t*)0x7fff001feccc = t692;
    *(uint8_t*)0x7fff001feccb = t693;
    *(uint8_t*)0x7fff001fecca = t694;
    *(uint8_t*)0x7fff001fecc9 = t695;
    *(uint64_t*)0x7fff001fecc8 = v3732;

    // 0x180fef2b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t696;
    *(uint8_t*)0x7fff001fed7e = t697;
    *(uint8_t*)0x7fff001fed7d = t698;
    *(uint8_t*)0x7fff001fed7c = t699;
    *(uint8_t*)0x7fff001fed7b = t700;
    *(uint8_t*)0x7fff001fed7a = t701;
    *(uint8_t*)0x7fff001fed79 = t702;
    *(uint64_t*)0x7fff001fed78 = v3745;

    // 0x180fef2c3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3758;

    // 0x180fef2d2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3771;

    // 0x180fef2e1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3784;

    // 0x180fef2f0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t703;
    *(uint8_t*)0x7fff001fecae = t704;
    *(uint8_t*)0x7fff001fecad = t705;
    *(uint8_t*)0x7fff001fecac = t706;
    *(uint8_t*)0x7fff001fecab = t707;
    *(uint8_t*)0x7fff001fecaa = t708;
    *(uint8_t*)0x7fff001feca9 = t709;
    *(uint64_t*)0x7fff001feca8 = v3797;

    // 0x180fef2ff: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3810;

    // 0x180fef30e: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3823;

    // 0x180fef31d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3836;

    // 0x180fef32c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3849;

    // 0x180fef33b: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3862;

    // 0x180fef34a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3875;

    // 0x180fef377: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180fef3f2: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fef3ff: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fef414: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fef456: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4232;

    // 0x180fef476: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4269;

    // 0x180fef49c: lea edx, [r12 + r8]
    *(bytes<0>*)<sym> = t710;

    // 0x180fef4a0: and edx, r10d
    *(bytes<0>*)<sym> = t711;

    // 0x180fef4ba: cmp esi, edx
    *(bytes<0>*)<sym> = t712;

    // 0x180fef4c0: add ecx, r13d
    *(bytes<0>*)<sym> = t713;

    // 0x180fef4d9: and esi, r10d
    *(bytes<0>*)<sym> = t714;

    // 0x180fef4dc: cmp r11d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x180fef4e2: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t714;

    // 0x180fef4f4: movzx ecx, r13b
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x180fef530: cmp cl, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x180fef575: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4635;

    // 0x180fef593: cmp eax, 1
    *(bytes<0>*)<sym> = 0xfa0;

    // 0x180fef5a4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0xf;
    *(uint64_t*)0x7fff001fed88 = v4701;

    // 0x180fef5c5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4741;

    // 0x180fef604: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf1ba0fa1;

    // 0x180fef60c: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0xe45f05f;

    // 0x180fef62b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x180fef632: test edx, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180fef783: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5386;

    // 0x180fef79e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5417;

    // 0x180fef7cb: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5460;

    // 0x180fef7d6: mov ecx, edx
    *(bytes<0>*)<sym> = t718;

    // 0x180fef809: mov ecx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x180fef833: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t720;
    *(uint8_t*)0x7fff001fecee = t721;
    *(uint8_t*)0x7fff001feced = t722;
    *(uint8_t*)0x7fff001fecec = t723;
    *(uint8_t*)0x7fff001feceb = t724;
    *(uint8_t*)0x7fff001fecea = t725;
    *(uint8_t*)0x7fff001fece9 = t726;
    *(uint64_t*)0x7fff001fece8 = v5582;

    // 0x180fef841: mov ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x180fef873: cmp r8, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x180fef87a: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t729;
    *(uint8_t*)0x7fff001fee2b = t729;

    // 0x180fef8a2: mov ecx, edx
    *(bytes<0>*)<sym> = t730;

    // 0x180fef8bd: cmp r10, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x180fef8c6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5758;

    // 0x180fef8ee: mov ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x180fef90c: cmp r10, rcx
    *(bytes<0>*)<sym> = t733;

    // 0x180fef912: mov r11d, edx
    *(bytes<0>*)<sym> = t734;

    // 0x180fef915: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t735;
    *(uint32_t*)0x7fff001fedbc = t734;

    // 0x180fef93c: mov ecx, edx
    *(bytes<0>*)<sym> = t736;

    // 0x180fef95b: movzx ecx, bl
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x180fef95e: and ecx, r11d
    *(bytes<0>*)<sym> = t739;

    // 0x180fef964: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t740;
    *(uint8_t*)0x7fff001fee16 = t741;
    *(uint8_t*)0x7fff001fee15 = t742;
    *(uint8_t*)0x7fff001fee14 = t743;
    *(uint8_t*)0x7fff001fee13 = t744;
    *(uint8_t*)0x7fff001fee12 = t745;
    *(uint8_t*)0x7fff001fee11 = t746;
    *(uint64_t*)0x7fff001fee10 = v5958;

    // 0x180fef996: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x180fef9c7: mov ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x180fef9e0: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0xb4;

    // 0x180fef9ec: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6125;

    // 0x180fefa0b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t749;
    *(uint8_t*)0x7fff001fed3e = t750;
    *(uint8_t*)0x7fff001fed3d = t751;
    *(uint8_t*)0x7fff001fed3c = t752;
    *(uint8_t*)0x7fff001fed3b = t753;
    *(uint8_t*)0x7fff001fed3a = t754;
    *(uint8_t*)0x7fff001fed39 = t755;
    *(uint64_t*)0x7fff001fed38 = v6155;

    // 0x180fefa12: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t756;
    *(uint8_t*)0x7fff001fed36 = t757;
    *(uint8_t*)0x7fff001fed35 = t758;
    *(uint8_t*)0x7fff001fed34 = t759;
    *(uint8_t*)0x7fff001fed33 = t760;
    *(uint8_t*)0x7fff001fed32 = t761;
    *(uint8_t*)0x7fff001fed31 = t762;
    *(uint64_t*)0x7fff001fed30 = v6057;

    // 0x180fefa32: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6206;

    // 0x180fefa3d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6219;

    // 0x180fefa50: cmp rsi, rcx
    *(bytes<0>*)<sym> = t763;

    // 0x180fefa59: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6258;

    // 0x180fefa84: mov ecx, edx
    *(bytes<0>*)<sym> = t764;

    // 0x180fefa9f: cmp r10, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x180fefaa5: mov r12d, edx
    *(bytes<0>*)<sym> = t766;

    // 0x180fefaa8: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t767;
    *(uint32_t*)0x7fff001fedc0 = t766;

    // 0x180fefaab: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = t768;
    *(uint8_t*)0x7fff001fee29 = t768;

    // 0x180fefad2: mov ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x180fefade: mov r9d, r8d
    *(bytes<0>*)<sym> = t770;

    // 0x180fefaf6: cmp r10, rcx
    *(bytes<0>*)<sym> = t771;

    // 0x180fefafc: mov r8d, edx
    *(bytes<0>*)<sym> = t772;

    // 0x180fefaff: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t773;
    *(uint32_t*)0x7fff001fedc4 = t772;

    // 0x180fefb02: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t774;
    *(uint8_t*)0x7fff001fee2a = t774;

    // 0x180fefb29: mov ecx, edx
    *(bytes<0>*)<sym> = t775;

    // 0x180fefb38: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t776;
    *(uint8_t*)0x7fff001fed1e = t777;
    *(uint8_t*)0x7fff001fed1d = t778;
    *(uint8_t*)0x7fff001fed1c = t779;
    *(uint8_t*)0x7fff001fed1b = t780;
    *(uint8_t*)0x7fff001fed1a = t781;
    *(uint8_t*)0x7fff001fed19 = t782;
    *(uint64_t*)0x7fff001fed18 = v6542;

    // 0x180fefb59: movzx eax, r9b
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x180fefb5d: and eax, r8d
    *(bytes<0>*)<sym> = t785;

    // 0x180fefb63: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t786;
    *(uint8_t*)0x7fff001feda6 = t787;
    *(uint8_t*)0x7fff001feda5 = t788;
    *(uint8_t*)0x7fff001feda4 = t789;
    *(uint8_t*)0x7fff001feda3 = t790;
    *(uint8_t*)0x7fff001feda2 = t791;
    *(uint8_t*)0x7fff001feda1 = t792;
    *(uint64_t*)0x7fff001feda0 = v6601;

    // 0x180fefb9c: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t793;
    *(uint8_t*)0x7fff001fed56 = t794;
    *(uint8_t*)0x7fff001fed55 = t795;
    *(uint8_t*)0x7fff001fed54 = t796;
    *(uint8_t*)0x7fff001fed53 = t797;
    *(uint8_t*)0x7fff001fed52 = t798;
    *(uint8_t*)0x7fff001fed51 = t799;
    *(uint64_t*)0x7fff001fed50 = v6668;

    // 0x180fefba7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t800;
    *(uint8_t*)0x7fff001fed46 = t801;
    *(uint8_t*)0x7fff001fed45 = t802;
    *(uint8_t*)0x7fff001fed44 = t803;
    *(uint8_t*)0x7fff001fed43 = t804;
    *(uint8_t*)0x7fff001fed42 = t805;
    *(uint8_t*)0x7fff001fed41 = t806;
    *(uint64_t*)0x7fff001fed40 = v6683;

    // 0x180fefbc5: mov ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x180fefbf4: mov ecx, r11d
    *(bytes<0>*)<sym> = t808;

    // 0x180fefc34: mov ecx, edx
    *(bytes<0>*)<sym> = t809;

    // 0x180fefc8e: mov ecx, edx
    *(bytes<0>*)<sym> = t810;

    // 0x180fefca8: mov dword ptr [rdx + r8], ecx
    *(uint8_t*)0x7fff001fec43 = 0x71;
    *(uint8_t*)0x7fff001fec42 = 0xba;
    *(uint8_t*)0x7fff001fec41 = 0xf;
    *(uint8_t*)0x7fff001fec40 = 0xa1;
    *(uint32_t*)0x7fff001fec40 = 0x71ba0fa1;

    // 0x180fefcc3: cmp r11, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x180fefcd0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x180fefcd4: and r14d, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x180fefcfd: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6905;

    // 0x180fefd0e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t815;
    *(uint8_t*)0x7fff001fed26 = t816;
    *(uint8_t*)0x7fff001fed25 = t817;
    *(uint8_t*)0x7fff001fed24 = t818;
    *(uint8_t*)0x7fff001fed23 = t819;
    *(uint8_t*)0x7fff001fed22 = t820;
    *(uint8_t*)0x7fff001fed21 = t821;
    *(uint64_t*)0x7fff001fed20 = v7075;

    // 0x180fefd29: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t822;
    *(uint8_t*)0x7fff001fedd6 = t823;
    *(uint8_t*)0x7fff001fedd5 = t824;
    *(uint8_t*)0x7fff001fedd4 = t825;
    *(uint8_t*)0x7fff001fedd3 = t826;
    *(uint8_t*)0x7fff001fedd2 = t827;
    *(uint8_t*)0x7fff001fedd1 = t828;
    *(uint64_t*)0x7fff001fedd0 = v7111;

    // 0x180fefd34: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t829;
    *(uint8_t*)0x7fff001fed2e = t830;
    *(uint8_t*)0x7fff001fed2d = t831;
    *(uint8_t*)0x7fff001fed2c = t832;
    *(uint8_t*)0x7fff001fed2b = t833;
    *(uint8_t*)0x7fff001fed2a = t834;
    *(uint8_t*)0x7fff001fed29 = t835;
    *(uint64_t*)0x7fff001fed28 = v7131;

    // 0x180fefd61: mov ecx, r8d
    *(bytes<0>*)<sym> = t836;

    // 0x180fefd73: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x71;
    *(uint8_t*)0x7fff001fedf2 = 0xba;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v7192;

    // 0x180fefd8b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t837;
    *(uint8_t*)0x7fff001fedee = t838;
    *(uint8_t*)0x7fff001feded = t839;
    *(uint8_t*)0x7fff001fedec = t840;
    *(uint8_t*)0x7fff001fedeb = t841;
    *(uint8_t*)0x7fff001fedea = t842;
    *(uint8_t*)0x7fff001fede9 = t843;
    *(uint64_t*)0x7fff001fede8 = v7218;

    // 0x180fefde7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t844;
    *(uint8_t*)0x7fff001fee46 = t845;
    *(uint8_t*)0x7fff001fee45 = t846;
    *(uint8_t*)0x7fff001fee44 = t847;
    *(uint8_t*)0x7fff001fee43 = t848;
    *(uint8_t*)0x7fff001fee42 = t849;
    *(uint8_t*)0x7fff001fee41 = t850;
    *(uint64_t*)0x7fff001fee40 = v7326;

    // 0x180fefdeb: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t851;
    *(uint8_t*)0x7fff001fee4e = t852;
    *(uint8_t*)0x7fff001fee4d = t853;
    *(uint8_t*)0x7fff001fee4c = t854;
    *(uint8_t*)0x7fff001fee4b = t855;
    *(uint8_t*)0x7fff001fee4a = t856;
    *(uint8_t*)0x7fff001fee49 = t857;
    *(uint64_t*)0x7fff001fee48 = v7165;

    // 0x180fefdf4: mov eax, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x180fefe81: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t859;
    *(uint8_t*)0x7fff001fee7e = t860;
    *(uint8_t*)0x7fff001fee7d = t861;
    *(uint8_t*)0x7fff001fee7c = t862;
    *(uint8_t*)0x7fff001fee7b = t863;
    *(uint8_t*)0x7fff001fee7a = t864;
    *(uint8_t*)0x7fff001fee79 = t865;
    *(uint64_t*)0x7fff001fee78 = v7502;

    // 0x180fefe95: mov ecx, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t734;

    // 0x180fefe9b: movzx ecx, cl
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x180fefea2: and edx, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x180fefea8: and ecx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t869;

    // 0x180fefeab: mov edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t766;

    // 0x180fefeae: and edi, esi
    *(bytes<0>*)<sym> = t870;

    // 0x180fefeb0: and ecx, edi
    *(bytes<0>*)<sym> = t871;

    // 0x180fefeb2: or ecx, eax
    *(bytes<0>*)<sym> = t872;

    // 0x180fefeba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7604;

    // 0x180fefebe: or ecx, r14d
    *(bytes<0>*)<sym> = t873;

    // 0x180fefec1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t874;
    *(uint8_t*)0x7fff001fee1e = t875;
    *(uint8_t*)0x7fff001fee1d = t876;
    *(uint8_t*)0x7fff001fee1c = t877;
    *(uint8_t*)0x7fff001fee1b = t878;
    *(uint8_t*)0x7fff001fee1a = t879;
    *(uint8_t*)0x7fff001fee19 = t880;
    *(uint64_t*)0x7fff001fee18 = v7623;

    // 0x180fefec5: or edx, ecx
    *(bytes<0>*)<sym> = t881;

    // 0x180fefeca: or ecx, r11d
    *(bytes<0>*)<sym> = t882;

    // 0x180fefee0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t883;
    *(uint8_t*)0x7fff001fedfe = t884;
    *(uint8_t*)0x7fff001fedfd = t885;
    *(uint8_t*)0x7fff001fedfc = t886;
    *(uint8_t*)0x7fff001fedfb = t887;
    *(uint8_t*)0x7fff001fedfa = t888;
    *(uint8_t*)0x7fff001fedf9 = t889;
    *(uint64_t*)0x7fff001fedf8 = v7659;

    // 0x180feff33: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7730;

    // 0x180feff38: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7749;

    // 0x180feff3d: mov eax, r9d
    *(bytes<0>*)<sym> = t858;

    // 0x180feff64: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v7821;

    // 0x180ff0021: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t897;
    *(uint8_t*)0x7fff001feec6 = t898;
    *(uint8_t*)0x7fff001feec5 = t899;
    *(uint8_t*)0x7fff001feec4 = t900;
    *(uint8_t*)0x7fff001feec3 = t901;
    *(uint8_t*)0x7fff001feec2 = t902;
    *(uint8_t*)0x7fff001feec1 = t903;
    *(uint64_t*)0x7fff001feec0 = v8032;

    // 0x180ff003a: mov eax, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x180ff0055: movzx eax, al
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x180ff008c: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8142;

    // 0x180ff00ba: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t907;
    *(uint8_t*)0x7fff001feee6 = t908;
    *(uint8_t*)0x7fff001feee5 = t909;
    *(uint8_t*)0x7fff001feee4 = t910;
    *(uint8_t*)0x7fff001feee3 = t911;
    *(uint8_t*)0x7fff001feee2 = t912;
    *(uint8_t*)0x7fff001feee1 = t913;
    *(uint64_t*)0x7fff001feee0 = v8179;

    // 0x180ff00c2: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t914;
    *(uint8_t*)0x7fff001feefe = t915;
    *(uint8_t*)0x7fff001feefd = t916;
    *(uint8_t*)0x7fff001feefc = t917;
    *(uint8_t*)0x7fff001feefb = t918;
    *(uint8_t*)0x7fff001feefa = t919;
    *(uint8_t*)0x7fff001feef9 = t920;
    *(uint64_t*)0x7fff001feef8 = v7926;

    // 0x180ff0123: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t921;
    *(uint8_t*)0x7fff001fef0e = t922;
    *(uint8_t*)0x7fff001fef0d = t923;
    *(uint8_t*)0x7fff001fef0c = t924;
    *(uint8_t*)0x7fff001fef0b = t925;
    *(uint8_t*)0x7fff001fef0a = t926;
    *(uint8_t*)0x7fff001fef09 = t927;
    *(uint64_t*)0x7fff001fef08 = v8305;

    // 0x180ff014e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t928;
    *(uint8_t*)0x7fff001fef36 = t929;
    *(uint8_t*)0x7fff001fef35 = t930;
    *(uint8_t*)0x7fff001fef34 = t931;
    *(uint8_t*)0x7fff001fef33 = t932;
    *(uint8_t*)0x7fff001fef32 = t933;
    *(uint8_t*)0x7fff001fef31 = t934;
    *(uint64_t*)0x7fff001fef30 = v8340;

    // 0x180ff0179: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t935;
    *(uint8_t*)0x7fff001fef3e = t936;
    *(uint8_t*)0x7fff001fef3d = t937;
    *(uint8_t*)0x7fff001fef3c = t938;
    *(uint8_t*)0x7fff001fef3b = t939;
    *(uint8_t*)0x7fff001fef3a = t940;
    *(uint8_t*)0x7fff001fef39 = t941;
    *(uint64_t*)0x7fff001fef38 = v8371;

    // 0x180ff01e3: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t942;
    *(uint8_t*)0x7fff001fef66 = t943;
    *(uint8_t*)0x7fff001fef65 = t944;
    *(uint8_t*)0x7fff001fef64 = t945;
    *(uint8_t*)0x7fff001fef63 = t946;
    *(uint8_t*)0x7fff001fef62 = t947;
    *(uint8_t*)0x7fff001fef61 = t948;
    *(uint64_t*)0x7fff001fef60 = v8409;

    // 0x180ff020a: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8479;

    // 0x180ff0212: mov qword ptr [r12 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v8492;

    // 0x180ff022d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t949;
    *(uint8_t*)0x7fff001fed4e = t950;
    *(uint8_t*)0x7fff001fed4d = t951;
    *(uint8_t*)0x7fff001fed4c = t952;
    *(uint8_t*)0x7fff001fed4b = t953;
    *(uint8_t*)0x7fff001fed4a = t954;
    *(uint8_t*)0x7fff001fed49 = t955;
    *(uint64_t*)0x7fff001fed48 = v7018;

    // 0x180ff0257: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t956;
    *(uint8_t*)0x7fff001fef7e = t957;
    *(uint8_t*)0x7fff001fef7d = t958;
    *(uint8_t*)0x7fff001fef7c = t959;
    *(uint8_t*)0x7fff001fef7b = t960;
    *(uint8_t*)0x7fff001fef7a = t961;
    *(uint8_t*)0x7fff001fef79 = t962;
    *(uint64_t*)0x7fff001fef78 = v8569;

    // 0x180ff0266: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t963;
    *(uint8_t*)0x7fff001fee1e = t964;
    *(uint8_t*)0x7fff001fee1d = t965;
    *(uint8_t*)0x7fff001fee1c = t966;
    *(uint8_t*)0x7fff001fee1b = t878;
    *(uint8_t*)0x7fff001fee1a = t879;
    *(uint8_t*)0x7fff001fee19 = t880;
    *(uint64_t*)0x7fff001fee18 = v8586;

    // 0x180ff02c7: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8655;

    // 0x180ff02cf: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8674;

    // 0x180ff035e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8813;

    // 0x180ff037e: cmp rax, 0x60
    *(bytes<0>*)<sym> = t967;

    // 0x180ff0389: mov edi, r14d
    *(bytes<0>*)<sym> = t968;

    // 0x180ff038c: adc edi, 0
    *(bytes<0>*)<sym> = t969;

    // 0x180ff03d2: mov ecx, eax
    *(bytes<0>*)<sym> = t970;

    // 0x180ff0408: mov ecx, eax
    *(bytes<0>*)<sym> = t971;

    // 0x180ff044d: cmp rax, qword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t972;

    // 0x180ff0454: adc ecx, r14d
    *(bytes<0>*)<sym> = t973;

    // 0x180ff0488: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t974;
    *(uint8_t*)0x7fff001fefbe = t975;
    *(uint8_t*)0x7fff001fefbd = t976;
    *(uint8_t*)0x7fff001fefbc = t977;
    *(uint8_t*)0x7fff001fefbb = t978;
    *(uint8_t*)0x7fff001fefba = t979;
    *(uint8_t*)0x7fff001fefb9 = t980;
    *(uint64_t*)0x7fff001fefb8 = v9132;

    // 0x180ff04f1: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9204;

    // 0x180ff04f9: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9223;

    // 0x180ff058f: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v9377;

    // 0x180ff063e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t981;
    *(uint8_t*)0x7fff001fefde = t982;
    *(uint8_t*)0x7fff001fefdd = t983;
    *(uint8_t*)0x7fff001fefdc = t984;
    *(uint8_t*)0x7fff001fefdb = t985;
    *(uint8_t*)0x7fff001fefda = t986;
    *(uint8_t*)0x7fff001fefd9 = t987;
    *(uint64_t*)0x7fff001fefd8 = v9562;

    // 0x1803eae64: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1803eae69;

    // 0x1803eae71: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x1803eae76;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t988;
    *(uint8_t*)0x7fff001feff6 = t989;
    *(uint8_t*)0x7fff001feff5 = t990;
    *(uint8_t*)0x7fff001feff4 = t991;
    *(uint8_t*)0x7fff001feff3 = t992;
    *(uint8_t*)0x7fff001feff2 = t993;
    *(uint8_t*)0x7fff001feff1 = t994;
    *(uint64_t*)0x7fff001feff0 = v9833;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t995;
    *(uint8_t*)0x7fff001fefee = t996;
    *(uint8_t*)0x7fff001fefed = t997;
    *(uint8_t*)0x7fff001fefec = t998;
    *(uint8_t*)0x7fff001fefeb = t999;
    *(uint8_t*)0x7fff001fefea = t1000;
    *(uint8_t*)0x7fff001fefe9 = t1001;
    *(uint64_t*)0x7fff001fefe8 = v9837;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t1002;
    *(uint8_t*)0x7fff001fefe6 = t1003;
    *(uint8_t*)0x7fff001fefe5 = t1004;
    *(uint8_t*)0x7fff001fefe4 = t1005;
    *(uint8_t*)0x7fff001fefe3 = t1006;
    *(uint8_t*)0x7fff001fefe2 = t1007;
    *(uint8_t*)0x7fff001fefe1 = t1008;
    *(uint64_t*)0x7fff001fefe0 = v9857;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = t1009;
    *(uint8_t*)0x7fff001fefde = t1010;
    *(uint8_t*)0x7fff001fefdd = t1011;
    *(uint8_t*)0x7fff001fefdc = t1012;
    *(uint8_t*)0x7fff001fefdb = t1013;
    *(uint8_t*)0x7fff001fefda = t1014;
    *(uint8_t*)0x7fff001fefd9 = t1015;
    *(uint64_t*)0x7fff001fefd8 = v9847;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1016;
    *(uint8_t*)0x7fff001fefd6 = t1017;
    *(uint8_t*)0x7fff001fefd5 = t1018;
    *(uint8_t*)0x7fff001fefd4 = t1019;
    *(uint8_t*)0x7fff001fefd3 = t1020;
    *(uint8_t*)0x7fff001fefd2 = t1021;
    *(uint8_t*)0x7fff001fefd1 = t1022;
    *(uint64_t*)0x7fff001fefd0 = v9853;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t1023;
    *(uint8_t*)0x7fff001fefce = t1024;
    *(uint8_t*)0x7fff001fefcd = t1025;
    *(uint8_t*)0x7fff001fefcc = t1026;
    *(uint8_t*)0x7fff001fefcb = t1027;
    *(uint8_t*)0x7fff001fefca = t1028;
    *(uint8_t*)0x7fff001fefc9 = t1029;
    *(uint64_t*)0x7fff001fefc8 = v9811;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1030;
    *(uint8_t*)0x7fff001fefc6 = t1031;
    *(uint8_t*)0x7fff001fefc5 = t1032;
    *(uint8_t*)0x7fff001fefc4 = t1033;
    *(uint8_t*)0x7fff001fefc3 = t1034;
    *(uint8_t*)0x7fff001fefc2 = t1035;
    *(uint8_t*)0x7fff001fefc1 = t1036;
    *(uint64_t*)0x7fff001fefc0 = v9867;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t1037;
    *(uint8_t*)0x7fff001fefbe = t1038;
    *(uint8_t*)0x7fff001fefbd = t1039;
    *(uint8_t*)0x7fff001fefbc = t1040;
    *(uint8_t*)0x7fff001fefbb = t1041;
    *(uint8_t*)0x7fff001fefba = t1042;
    *(uint8_t*)0x7fff001fefb9 = t1043;
    *(uint64_t*)0x7fff001fefb8 = v9845;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v9995;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t1044;
    *(uint8_t*)0x7fff001fef9e = t1045;
    *(uint8_t*)0x7fff001fef9d = t1046;
    *(uint8_t*)0x7fff001fef9c = t1047;
    *(uint8_t*)0x7fff001fef9b = t1048;
    *(uint8_t*)0x7fff001fef9a = t1049;
    *(uint8_t*)0x7fff001fef99 = t1050;
    *(uint64_t*)0x7fff001fef98 = v9995;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1051;
    *(uint8_t*)0xa7a9e26ed394751e = t1051;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1052;
    *(uint8_t*)0xa7a9e26ed394751e = t1052;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1053;
    *(uint8_t*)0xa7a9e26ed394751e = t1053;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1054;
    *(uint8_t*)0xa7a9e26ed394751e = t1054;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1055;
    *(uint8_t*)0xa7a9e26ed394751e = t1055;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1056;
    *(uint8_t*)0xa7a9e26ed394751e = t1056;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1057;
    *(uint8_t*)0xa7a9e26ed394751e = t1057;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1058;
    *(uint8_t*)0xa7a9e26ed394751e = t1058;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1059;
    *(uint8_t*)0xa7a9e26ed394751e = t1059;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1060;
    *(uint8_t*)0xa7a9e26ed394751e = t1060;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1061;
    *(uint8_t*)0xa7a9e26ed394751e = t1061;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1062;
    *(uint8_t*)0xa7a9e26ed394751e = t1062;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1063;
    *(uint8_t*)0xa7a9e26ed394751e = t1063;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1064;
    *(uint8_t*)0xa7a9e26ed394751e = t1064;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1065;
    *(uint8_t*)0xa7a9e26ed394751e = t1065;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1066;
    *(uint8_t*)0xa7a9e26ed394751e = t1066;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1067;
    *(uint8_t*)0xa7a9e26ed394751e = t1067;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1068;
    *(uint8_t*)0xa7a9e26ed394751e = t1068;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1069;
    *(uint8_t*)0xa7a9e26ed394751e = t1069;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1070;
    *(uint8_t*)0xa7a9e26ed394751e = t1070;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1071;
    *(uint8_t*)0xa7a9e26ed394751e = t1071;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1072;
    *(uint8_t*)0xa7a9e26ed394751e = t1072;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1073;
    *(uint8_t*)0xa7a9e26ed394751e = t1073;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1074;
    *(uint8_t*)0xa7a9e26ed394751e = t1074;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1075;
    *(uint8_t*)0xa7a9e26ed394751e = t1075;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1076;
    *(uint8_t*)0xa7a9e26ed394751e = t1076;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1077;
    *(uint8_t*)0xa7a9e26ed394751e = t1077;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1078;
    *(uint8_t*)0xa7a9e26ed394751e = t1078;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1079;
    *(uint8_t*)0xa7a9e26ed394751e = t1079;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1080;
    *(uint8_t*)0xa7a9e26ed394751e = t1080;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1081;
    *(uint8_t*)0xa7a9e26ed394751e = t1081;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1082;
    *(uint8_t*)0xa7a9e26ed394751e = t1082;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1083;
    *(uint8_t*)0xa7a9e26ed394751e = t1083;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1084;
    *(uint8_t*)0xa7a9e26ed394751e = t1084;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1085;
    *(uint8_t*)0xa7a9e26ed394751e = t1085;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1086;
    *(uint8_t*)0xa7a9e26ed394751e = t1086;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1087;
    *(uint8_t*)0xa7a9e26ed394751e = t1087;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1088;
    *(uint8_t*)0xa7a9e26ed394751e = t1088;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1089;
    *(uint8_t*)0xa7a9e26ed394751e = t1089;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1090;
    *(uint8_t*)0xa7a9e26ed394751e = t1090;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t1091;
    *(uint8_t*)0xa7a9e26ed394751e = t1091;
```

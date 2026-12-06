# Devirtualized pseudocode — chain driver_14039597d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039597d` |
| seed | `0x68da17614431249e` |
| insns_emulated | `3981` |
| expected_insns | `1496` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf91130229ff3008a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1423 |
| raw mem_writes | 6234 |
| stmts after lifting | 2945 |
| constant-only writes before fold | 1305 |
| constant-only writes after fold  | 1305 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 710 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xbeb67a65649594a6
   rcx = 0x6d9389d2aa82119
   rdx = 0xf91130229ff2edd2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf91130229ff3008c
```

## CSE common sub-expressions

```
    t1 = (v3056 * v3026)
    t2 = (v3064 ^ v3062)
    t3 = (v3066 * v3062)
    t4 = (v3077 >> 0x3c)
    t5 = (v3086 >> 0x20)
    t6 = (v3088 >> (zext<64>(extract<7:0>(v3079)) & 0x3f))
    t7 = (v3095 ^ v3073)
    t8 = (v3110 * v3062)
    t9 = (v3123 ^ v3121)
   t10 = (v3125 * v3121)
   t11 = (v3136 >> 0x3c)
   t12 = (v3145 >> 0x20)
   t13 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t14 = (v3154 ^ v3132)
   t15 = (v3161 * v3121)
   t16 = (v3117 ^ v3168)
   t17 = (v3181 ^ v3172)
   t18 = (v3192 ^ v3190)
   t19 = (v3205 * v3190)
   t20 = (v3216 >> 0x3c)
   t21 = (v3225 >> 0x20)
   t22 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t23 = (v3234 ^ v3212)
   t24 = (v3241 * v3190)
   t25 = (v3248 ^ v3179)
   t26 = (v3270 ^ v3252)
   t27 = (v3272 | v3183)
   t28 = concat(0x0, ((v3291 == 1) ? 0x1 : 0x0))
   t29 = (v3297 ^ v3295)
   t30 = (v3299 * v3295)
   t31 = (v3310 >> 0x3c)
   t32 = (v3319 >> 0x20)
   t33 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t34 = (v3328 ^ v3306)
   t35 = (v3335 * v3295)
   t36 = (v3342 ^ v3179)
   t37 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3367)
   t39 = (v3392 ^ v3390)
   t40 = (v3396 * v3390)
   t41 = (v3407 >> 0x3c)
   t42 = (v3416 >> 0x20)
   t43 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t44 = (v3425 ^ v3403)
   t45 = (v3443 ^ v3441)
   t46 = (v3445 * v3441)
   t47 = (v3456 >> 0x3c)
   t48 = (v3465 >> 0x20)
   t49 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t50 = (v3439 * v3390)
   t51 = (v3474 ^ v3452)
   t52 = (v3485 * v3441)
   t53 = (v3492 ^ v3481)
   t54 = (v3503 ^ v3496)
   t55 = concat(0x0, ((v3517 == 0) ? 0x1 : 0x0))
   t56 = (v3545 ^ v3532)
   t57 = (v3547 * v3532)
   t58 = (v3558 >> 0x3c)
   t59 = (v3567 >> 0x20)
   t60 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t61 = (v3576 ^ v3554)
   t62 = (v3583 * v3532)
   t63 = (v3590 ^ v3481)
   t64 = (v3614 ^ v3594)
   t65 = concat(0x0, ((v3628 == 0) ? 0x1 : 0x0))
   t66 = (v3645 ^ v3643)
   t67 = (v3647 * v3643)
   t68 = (v3658 >> 0x3c)
   t69 = (v3667 >> 0x20)
   t70 = (v3669 >> (zext<64>(extract<7:0>(v3660)) & 0x3f))
   t71 = (v3676 ^ v3654)
   t72 = (v3683 * v3643)
   t73 = (v3690 ^ v3601)
   t74 = concat(0x0, ((v3723 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v3723 == 0) ? 0x1 : 0x0))
   t76 = (v3641 | v2954)
   t77 = (v3738 | v3740)
   t78 = (v3530 | v3747)
   t79 = (v3788 * v3781)
   t80 = (v3794 + v3790)
   t81 = (v3796 * 0x600000000400)
   t82 = (v3929 * v3026)
   t83 = zext<?>(v3937)
   t84 = zext<?>(v3940)
   t85 = zext<?>(v3948)
   t86 = zext<?>(v3951)
   t87 = zext<?>(v3959)
   t88 = zext<?>(v3962)
   t89 = zext<?>(v3971)
   t90 = (v3988 >> 0x15)
   t91 = zext<?>(v4008)
   t92 = zext<?>(v4022)
   t93 = zext<?>(v4055)
   t94 = zext<?>(v4060)
   t95 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4085)
   t97 = (v4094 << 0x15)
   t98 = (v4096 | v3972)
   t99 = (v3931 >> 0x2a)
  t100 = zext<?>(v4137)
  t101 = zext<?>(v4151)
  t102 = zext<?>(v4216)
  t103 = zext<?>(v4221)
  t104 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4245)
  t106 = zext<?>(v4253)
  t107 = zext<?>(v4264)
  t108 = (v4254 << 0x2a)
  t109 = (v4103 & v4279)
  t110 = (v4281 | v4272)
  t111 = (v4304 >> 0x3f)
  t112 = zext<?>(v4324)
  t113 = concat(extract<63:8>(v4222), 0x0)
  t114 = concat(0x0, extract<7:0>(v4306))
  t115 = concat(extract<63:8>(v4265), ((v4391 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((v4077 == 1) ? 0x1 : 0x0) & ((v4391 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, ((((v4077 == 1) ? 0x1 : 0x0) & ((v4391 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4306)))
  t118 = zext<?>(v4410)
  t119 = (v4411 << 0x3f)
  t120 = ((extract<0:0>((v4288 >> 0x3f)) == 0) ? v4288 : (v4288 & (v4288 - 0x8000000000000000)))
  t121 = (v4421 | v4413)
  t122 = (v4430 - v4423)
  t123 = zext<?>(v4450)
  t124 = zext<?>(v4453)
  t125 = zext<?>(v4461)
  t126 = zext<?>(v4464)
  t127 = zext<?>(v4472)
  t128 = zext<?>(v4475)
  t129 = zext<?>(v4484)
  t130 = (v4501 >> 0x1d)
  t131 = zext<?>(v4512)
  t132 = zext<?>(v4526)
  t133 = zext<?>(v4559)
  t134 = zext<?>(v4562)
  t135 = zext<?>(v4580)
  t136 = (v4581 << 0x1d)
  t137 = (v4591 | v4485)
  t138 = zext<?>(v4605)
  t139 = (v4503 >> 0x3a)
  t140 = concat(0x0, (extract<7:0>(v4620) + zext<?>(v4640)))
  t141 = concat(extract<63:8>(v4563), 0x0)
  t142 = concat(extract<63:8>(v4606), 0x1)
  t143 = zext<?>(v4696)
  t144 = (v4697 << 0x3a)
  t145 = (v4598 & v4706)
  t146 = (v4708 | v4699)
  t147 = (v4715 - v4423)
  t148 = (v4442 + v4423)
  t149 = (v4722 - v4442)
  t150 = concat(extract<63:8>(v4730), 0x0)
  t151 = zext<?>(v4874)
  t152 = zext<?>(v4877)
  t153 = zext<?>(v4885)
  t154 = zext<?>(v4894)
  t155 = zext<?>(v4903)
  t156 = concat(0x0, (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v4948)
  t158 = zext<?>(v4959)
  t159 = zext<?>(v4975)
  t160 = (v4976 << 0x15)
  t161 = (v4988 | v4904)
  t162 = zext<?>(v5002)
  t163 = zext<?>(v5030)
  t164 = concat(0x0, (((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, ((v5068 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5072)
  t167 = zext<?>(v5075)
  t168 = zext<?>(v5083)
  t169 = zext<?>(v5091)
  t170 = zext<?>(v5094)
  t171 = zext<?>(v5110)
  t172 = zext<?>(v5121)
  t173 = (v4995 & v5129)
  t174 = (v5111 << 0x2a)
  t175 = (v5131 | v5138)
  t176 = zext<?>(v5161)
  t177 = concat(extract<63:8>(v5122), (((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0))
  t178 = concat(extract<63:8>(v5122), ((((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4306)))
  t179 = concat(extract<63:8>(v5162), (((~(v5188) & ~(v5192)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0)))
  t181 = concat(0x0, ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) | (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0))))
  t182 = zext<?>(v5210)
  t183 = concat(0x0, ((v5224 == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((v5224 == 1) ? 0x1 : 0x0) & ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) | (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0)))))
  t185 = concat(0x0, ((((v5224 == 1) ? 0x1 : 0x0) & ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) | (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0)))) | (((~(v5188) & ~(v5192)) == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((v5224 == 1) ? 0x1 : 0x0) & ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) | (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0)))) | (((~(v5188) & ~(v5192)) == 1) ? 0x1 : 0x0)) ^ ((((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4306))))
  t187 = zext<?>(v5250)
  t188 = (v5251 << 0x3f)
  t189 = ((extract<0:0>((v5145 >> 0x3f)) == 0) ? v5145 : (v5145 & (v5145 - 0x8000000000000000)))
  t190 = (v5261 | v5253)
  t191 = (v5270 - v5263)
  t192 = zext<?>(v5308)
  t193 = zext<?>(v5311)
  t194 = zext<?>(v5319)
  t195 = zext<?>(v5322)
  t196 = zext<?>(v5331)
  t197 = concat(0x0, (((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5387)
  t199 = zext<?>(v5404)
  t200 = concat(0x0, ((v5421 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v5429)
  t202 = (v5438 << 0x1d)
  t203 = (v5440 | v5332)
  t204 = concat(0x0, v4635)
  t205 = concat(0x0, (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v5405), ((v5484 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((v5507 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v5421 == 1) ? 0x1 : 0x0) & ((v5507 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v5421 == 1) ? 0x1 : 0x0) & ((v5507 == 1) ? 0x1 : 0x0)) + v4635))
  t212 = concat(0x0, (((((v5421 == 1) ? 0x1 : 0x0) & ((v5507 == 1) ? 0x1 : 0x0)) + v4635) + (((((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))))
  t213 = (v5447 & v5534)
  t214 = zext<?>(v5544)
  t215 = (v5545 << 0x3a)
  t216 = (v5536 | v5547)
  t217 = zext<?>(v5569)
  t218 = concat(extract<63:8>(v5570), 0x0)
  t219 = zext<?>(v5587)
  t220 = concat(extract<63:8>(v5588), 0x0)
  t221 = zext<?>(v5602)
  t222 = concat(extract<63:8>(v5603), 0x0)
  t223 = (v5554 - v5263)
  t224 = (v5628 - v5284)
  t225 = zext<?>(v5650)
  t226 = concat(extract<63:8>(v5651), 0x0)
  t227 = concat(extract<63:8>(v5592), 0x0)
  t228 = zext<?>(v5667)
  t229 = concat(extract<63:8>(v5668), 0x0)
  t230 = zext<?>(v5679)
  t231 = concat(extract<63:8>(v5680), 0x0)
  t232 = concat(extract<63:8>(v5312), 0x0)
  t233 = zext<?>(v5745)
  t234 = zext<?>(v5764)
  t235 = concat(extract<63:8>(v5746), 0x0)
  t236 = concat(extract<63:8>(v5765), 0x0)
  t237 = zext<?>(v5797)
  t238 = concat(extract<63:8>(v5798), 0x0)
  t239 = zext<?>(v5831)
  t240 = concat(extract<63:8>(v5832), 0x0)
  t241 = (v5910 + v5263)
  t242 = concat(extract<63:8>(v5263), 0x1)
  t243 = zext<?>(v5966)
  t244 = zext<?>(v5989)
  t245 = concat(extract<63:8>(v5967), -(extract<7:0>((v5969 + v5969))))
  t246 = concat(extract<63:8>(v5263), 0x0)
  t247 = concat(extract<63:8>(v5987), 0x0)
  t248 = concat(extract<63:8>(v5967), (-(extract<7:0>((v5969 + v5969))) & 0x1f))
  t249 = concat(0x0, -(zext<?>(v6122)))
  t250 = concat(0x0, (-(zext<?>(v6122)) << 0x5))
  t251 = concat(0x0, ((-(zext<?>(v6122)) << 0x5) | (-(extract<7:0>((v5969 + v5969))) & 0x1f)))
  t252 = (v6195 ^ v6191)
  t253 = (v6197 * v6191)
  t254 = (v6208 >> 0x3c)
  t255 = (v6217 >> 0x20)
  t256 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
  t257 = (v6235 ^ v6233)
  t258 = (v6237 * v6233)
  t259 = (v6248 >> 0x3c)
  t260 = (v6257 >> 0x20)
  t261 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
  t262 = (v6226 ^ v6204)
  t263 = (v6273 * v6191)
  t264 = (v6266 ^ v6244)
  t265 = (v6284 * v6233)
  t266 = (v6280 ^ v6291)
  t267 = (v6302 ^ v6295)
  t268 = (v6313 ^ v6311)
  t269 = (v6315 * v6311)
  t270 = (v6326 >> 0x3c)
  t271 = (v6335 >> 0x20)
  t272 = (v6337 >> (zext<64>(extract<7:0>(v6328)) & 0x3f))
  t273 = (v6344 ^ v6322)
  t274 = (v6351 * v6311)
  t275 = (v6358 ^ v6291)
  t276 = (v6369 ^ v6362)
  t277 = (v6371 | v6304)
  t278 = concat(0x0, ((v6410 == 1) ? 0x1 : 0x0))
  t279 = (v6427 ^ v6425)
  t280 = (v6431 * v6425)
  t281 = (v6442 >> 0x3c)
  t282 = (v6451 >> 0x20)
  t283 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t284 = (v6460 ^ v6438)
  t285 = (v6473 * v6425)
  t286 = (v6480 ^ v6291)
  t287 = (v6491 ^ v6484)
  t288 = concat(0x0, ((v6498 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v6515)
  t290 = (v6183 * v6523)
  t291 = (v6562 - v6552)
  t292 = (v6544 * v6578)
  t293 = (v6580 - v6552)
  t294 = (v6560 + v6552)
  t295 = (v6592 + v6602)
  t296 = (v6584 - v6602)
  t297 = concat(extract<63:8>(v6484), 0x0)
  t298 = (v6731 * v6556)
  t299 = (v6765 - v6739)
  t300 = (v6781 + v6773)
  t301 = (v6810 * v6578)
  t302 = (v6822 + v6739)
  t303 = (v6818 - v6739)
  t304 = (v6824 + v6842)
  t305 = (v6832 - v6842)
  t306 = (v6981 ^ v6979)
  t307 = (v6983 * v6979)
  t308 = (v6994 >> 0x3c)
  t309 = (v7003 >> 0x20)
  t310 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t311 = (v7012 ^ v6990)
  t312 = (v7034 * v6979)
  t313 = (v7041 ^ v6291)
  t314 = (v7052 + v7045)
  t315 = (v7054 * v6743)
  t316 = (v7446 - v7273)
  t317 = (v7461 + v7453)
  t318 = (v7679 - v7475)
  t319 = (v7890 - v7475)
  t320 = (v7892 - v7702)
  t321 = (v7908 + v7900)
  t322 = (v7475 + v7922)
  t323 = (v7924 + v7926)
  t324 = (v7926 + v7475)
  t325 = -(v7947)
  t326 = (v7988 | v3512)
  t327 = concat(0x0, ((v7995 == 1) ? 0x1 : 0x0))
  t328 = (v8017 ^ v8025)
  t329 = (v8025 ^ v8034)
  t330 = (v8036 * v8034)
  t331 = (v8047 >> 0x3c)
  t332 = (v8056 >> 0x20)
  t333 = (v8058 >> (zext<64>(extract<7:0>(v8049)) & 0x3f))
  t334 = (v8065 ^ v8043)
  t335 = (v8094 * v8034)
  t336 = (v8101 ^ v3481)
  t337 = (v8123 - v7475)
  t338 = (v8125 - v7702)
  t339 = (v8157 + v8149)
  t340 = (v8169 ^ v8167)
  t341 = (v8171 * v8167)
  t342 = (v8182 >> 0x3c)
  t343 = (v8191 >> 0x20)
  t344 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t345 = (v8200 ^ v8178)
  t346 = (v8207 * v8167)
  t347 = (v8214 ^ v3179)
  t348 = (v8218 - v7475)
  t349 = (v8225 - v7702)
  t350 = (v8277 + v8269)
  t351 = (v8334 - v8336)
  t352 = (v8346 + v8338)
  t353 = (v8365 * v8336)
  t354 = (v8367 + v8358)
  t355 = (v8348 * v6556)
  t356 = (v8371 - v8379)
  t357 = (v8391 + v8383)
  t358 = (v8407 - v8405)
  t359 = (v8417 * v8336)
  t360 = (v8419 + v8409)
  t361 = (v8431 * v8336)
  t362 = (v8433 + v8409)
  t363 = (v8409 - v8336)
  t364 = (v8027 + v8445)
  t365 = (v8423 - v8463)
  t366 = (v8405 + v8463)
  t367 = (v8495 - v8487)
  t368 = (v8379 + v8336)
  t369 = (v8521 - v8463)
  t370 = (v8445 + v3845)
  t371 = (v8531 - v8463)
  t372 = (v8513 + v8463)
  t373 = (v8631 + v8623)
  t374 = (v8676 | v6405)
  t375 = concat(0x0, ((v8683 == 0) ? 0x1 : 0x0))
  t376 = (v8700 * v8655)
  t377 = (v8706 | v8461)
  t378 = (v8731 * v8661)
  t379 = (v8739 - v8733)
  t380 = (v8661 - v8761)
  t381 = -(v8821)
  t382 = (v8871 * v8873)
  t383 = (v8879 * v8873)
  t384 = (v8873 + v8863)
  t385 = (v8875 + v8863)
  t386 = (v8881 + v8863)
  t387 = (v8909 * v8885)
  t388 = (v8893 - v8911)
  t389 = (v8901 - v8911)
  t390 = (v8885 - v8937)
  t391 = (v8332 + v8937)
  t392 = (v9019 + v9011)
  t393 = (v9085 * v9087)
  t394 = (v9077 + v9087)
  t395 = (v8724 * v9093)
  t396 = (v9089 + v9077)
  t397 = (v9099 - v9095)
  t398 = (v9130 - v9095)
  t399 = (v9095 + v9162)
  t400 = zext<?>(v9297)
  t401 = (v9316 * v9318)
  t402 = (v9077 + v9318)
  t403 = (v9320 + v9077)
  t404 = (v9389 ^ v9385)
  t405 = (v9391 * v9385)
  t406 = (v9402 >> 0x3c)
  t407 = (v9411 >> 0x20)
  t408 = (v9413 >> (zext<64>(extract<7:0>(v9404)) & 0x3f))
  t409 = (v9427 * v9324)
  t410 = (v9093 - v9429)
  t411 = (v9337 - v9429)
  t412 = (v9469 - v9454)
  t413 = (v9506 * v9508)
  t414 = (v9514 + v9510)
  t415 = (v9549 + v9541)
  t416 = (v9541 - v9559)
  t417 = (v9582 + v9574)
  t418 = zext<?>(v9614)
  t419 = zext<?>(v9622)
  t420 = (v9387 ^ v9627)
  t421 = (v9629 * v9627)
  t422 = (v9640 >> 0x3c)
  t423 = (v9649 >> 0x20)
  t424 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
  t425 = zext<?>(v9665)
  t426 = zext<?>(v9673)
  t427 = zext<?>(v9678)
  t428 = concat(extract<63:8>(v9679), (extract<7:0>(v9678) ^ 0x7e))
  t429 = concat(extract<63:8>(v9679), ((extract<7:0>(v9678) ^ 0x7e) + 0x12))
  t430 = zext<?>(v9709)
  t431 = (v9813 | v9298)
  t432 = (v9827 * v9820)
  t433 = (v9833 + v9829)
  t434 = (v9835 * v3884)
  t435 = (v9909 ^ v9905)
  t436 = (v9911 * v9905)
  t437 = (v9922 >> 0x3c)
  t438 = (v9931 >> 0x20)
  t439 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t440 = zext<?>(v9953)
  t441 = zext<?>(v9961)
  t442 = (v9907 ^ v9966)
  t443 = (v9968 * v9966)
  t444 = (v9979 >> 0x3c)
  t445 = (v9988 >> 0x20)
  t446 = (v9990 >> (zext<64>(extract<7:0>(v9981)) & 0x3f))
  t447 = zext<?>(v10004)
  t448 = zext<?>(v10012)
  t449 = zext<?>(v10017)
  t450 = concat(extract<63:8>(v10018), (extract<7:0>(v10017) ^ 0xfa))
  t451 = concat(extract<63:8>(v10018), ((extract<7:0>(v10017) ^ 0xfa) + 0x63))
  t452 = zext<?>(v10060)
  t453 = (v10223 - v10225)
  t454 = (v10227 - v10235)
  t455 = (v10235 + v10225)
  t456 = (v9878 - v10257)
  t457 = (v10265 - v9047)
  t458 = (v10299 + v10289)
  t459 = (v10257 + v9162)
  t460 = (v10394 + v10392)
  t461 = (v10453 * v6556)
  t462 = (v10485 + v10475)
  t463 = (v10507 + v10499)
  t464 = (v10455 + v3871)
  t465 = (v10529 + v9559)
  t466 = (v10577 + v10569)
  t467 = (v10579 + v8291)
  t468 = (v10735 * v10733)
  t469 = (v10741 >> 0x20)
  t470 = (v10750 >> 0x3c)
  t471 = (v10743 >> (zext<64>(extract<7:0>(v10752)) & 0x3f))
  t472 = (v10759 ^ v10737)
  t473 = (v10766 * v10733)
  t474 = (v10773 ^ v10731)
  t475 = concat(extract<63:8>(v10671), 0x0)
  t476 = (v10788 * v10777)
  t477 = (v10794 ^ v10731)
  t478 = (v10796 ^ v10790)
  t479 = (v10810 * v10777)
  t480 = (v10816 - v10812)
  t481 = extract<63:56>(v2048)
  t482 = extract<55:48>(v2048)
  t483 = extract<47:40>(v2048)
  t484 = extract<39:32>(v2048)
  t485 = extract<31:24>(v2048)
  t486 = extract<23:16>(v2048)
  t487 = extract<15:8>(v2048)
  t488 = extract<63:56>(v2050)
  t489 = extract<55:48>(v2050)
  t490 = extract<47:40>(v2050)
  t491 = extract<39:32>(v2050)
  t492 = extract<31:24>(v2050)
  t493 = extract<23:16>(v2050)
  t494 = extract<15:8>(v2050)
  t495 = extract<63:56>(v2054)
  t496 = extract<55:48>(v2054)
  t497 = extract<47:40>(v2054)
  t498 = extract<39:32>(v2054)
  t499 = extract<31:24>(v2054)
  t500 = extract<23:16>(v2054)
  t501 = extract<15:8>(v2054)
  t502 = extract<63:56>(v2058)
  t503 = extract<55:48>(v2058)
  t504 = extract<47:40>(v2058)
  t505 = extract<39:32>(v2058)
  t506 = extract<31:24>(v2058)
  t507 = extract<23:16>(v2058)
  t508 = extract<15:8>(v2058)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2051)
  t517 = extract<55:48>(v2051)
  t518 = extract<47:40>(v2051)
  t519 = extract<39:32>(v2051)
  t520 = extract<31:24>(v2051)
  t521 = extract<23:16>(v2051)
  t522 = extract<15:8>(v2051)
  t523 = extract<63:56>(v2053)
  t524 = extract<55:48>(v2053)
  t525 = extract<47:40>(v2053)
  t526 = extract<39:32>(v2053)
  t527 = extract<31:24>(v2053)
  t528 = extract<23:16>(v2053)
  t529 = extract<15:8>(v2053)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2057)
  t538 = extract<55:48>(v2057)
  t539 = extract<47:40>(v2057)
  t540 = extract<39:32>(v2057)
  t541 = extract<31:24>(v2057)
  t542 = extract<23:16>(v2057)
  t543 = extract<15:8>(v2057)
  t544 = extract<63:56>(v2403)
  t545 = extract<55:48>(v2403)
  t546 = extract<47:40>(v2403)
  t547 = extract<39:32>(v2403)
  t548 = extract<31:24>(v2403)
  t549 = extract<23:16>(v2403)
  t550 = extract<15:8>(v2403)
  t551 = extract<63:56>(v2059)
  t552 = extract<55:48>(v2059)
  t553 = extract<47:40>(v2059)
  t554 = extract<39:32>(v2059)
  t555 = extract<31:24>(v2059)
  t556 = extract<23:16>(v2059)
  t557 = extract<15:8>(v2059)
  t558 = extract<63:56>(v2049)
  t559 = extract<55:48>(v2049)
  t560 = extract<47:40>(v2049)
  t561 = extract<39:32>(v2049)
  t562 = extract<31:24>(v2049)
  t563 = extract<23:16>(v2049)
  t564 = extract<15:8>(v2049)
  t565 = extract<63:56>(v3026)
  t566 = extract<55:48>(v3026)
  t567 = extract<47:40>(v3026)
  t568 = extract<39:32>(v3026)
  t569 = extract<31:24>(v3026)
  t570 = extract<23:16>(v3026)
  t571 = extract<15:8>(v3026)
  t572 = extract<63:56>(v3058)
  t573 = extract<55:48>(v3058)
  t574 = extract<47:40>(v3058)
  t575 = extract<39:32>(v3058)
  t576 = extract<31:24>(v3058)
  t577 = extract<23:16>(v3058)
  t578 = extract<15:8>(v3058)
  t579 = extract<63:56>(v3179)
  t580 = extract<55:48>(v3179)
  t581 = extract<47:40>(v3179)
  t582 = extract<39:32>(v3179)
  t583 = extract<31:24>(v3179)
  t584 = extract<23:16>(v3179)
  t585 = extract<15:8>(v3179)
  t586 = (v3346 - v3353)
  t587 = (extract<31:0>(v3365) & extract<31:0>(v3293))
  t588 = extract<63:56>(v3368)
  t589 = extract<55:48>(v3368)
  t590 = extract<47:40>(v3368)
  t591 = extract<39:32>(v3368)
  t592 = extract<31:24>(v3367)
  t593 = extract<23:16>(v3367)
  t594 = extract<15:8>(v3367)
  t595 = extract<63:56>(v3512)
  t596 = extract<55:48>(v3512)
  t597 = extract<47:40>(v3512)
  t598 = extract<39:32>(v3512)
  t599 = extract<31:24>(v3512)
  t600 = extract<23:16>(v3512)
  t601 = extract<15:8>(v3512)
  t602 = extract<63:56>(v3394)
  t603 = extract<55:48>(v3394)
  t604 = extract<47:40>(v3394)
  t605 = extract<39:32>(v3394)
  t606 = extract<31:24>(v3394)
  t607 = extract<23:16>(v3394)
  t608 = extract<15:8>(v3394)
  t609 = extract<63:56>(v3481)
  t610 = extract<55:48>(v3481)
  t611 = extract<47:40>(v3481)
  t612 = extract<39:32>(v3481)
  t613 = extract<31:24>(v3481)
  t614 = extract<23:16>(v3481)
  t615 = extract<15:8>(v3481)
  t616 = extract<63:56>(v3623)
  t617 = extract<55:48>(v3623)
  t618 = extract<47:40>(v3623)
  t619 = extract<39:32>(v3623)
  t620 = extract<31:24>(v3623)
  t621 = extract<23:16>(v3623)
  t622 = extract<15:8>(v3623)
  t623 = (v3694 - v3701)
  t624 = extract<63:56>(v3804)
  t625 = extract<55:48>(v3804)
  t626 = extract<47:40>(v3804)
  t627 = extract<39:32>(v3804)
  t628 = extract<31:24>(v3804)
  t629 = extract<23:16>(v3804)
  t630 = extract<15:8>(v3804)
  t631 = extract<63:56>(v3832)
  t632 = extract<55:48>(v3832)
  t633 = extract<47:40>(v3832)
  t634 = extract<39:32>(v3832)
  t635 = extract<31:24>(v3832)
  t636 = extract<23:16>(v3832)
  t637 = extract<15:8>(v3832)
  t638 = extract<63:56>(v3845)
  t639 = extract<55:48>(v3845)
  t640 = extract<47:40>(v3845)
  t641 = extract<39:32>(v3845)
  t642 = extract<31:24>(v3845)
  t643 = extract<23:16>(v3845)
  t644 = extract<15:8>(v3845)
  t645 = extract<63:56>(v3858)
  t646 = extract<55:48>(v3858)
  t647 = extract<47:40>(v3858)
  t648 = extract<39:32>(v3858)
  t649 = extract<31:24>(v3858)
  t650 = extract<23:16>(v3858)
  t651 = extract<15:8>(v3858)
  t652 = extract<63:56>(v3884)
  t653 = extract<55:48>(v3884)
  t654 = extract<47:40>(v3884)
  t655 = extract<39:32>(v3884)
  t656 = extract<31:24>(v3884)
  t657 = extract<23:16>(v3884)
  t658 = extract<15:8>(v3884)
  t659 = extract<63:56>(v3910)
  t660 = extract<55:48>(v3910)
  t661 = extract<47:40>(v3910)
  t662 = extract<39:32>(v3910)
  t663 = extract<31:24>(v3910)
  t664 = extract<23:16>(v3910)
  t665 = extract<15:8>(v3910)
  t666 = extract<31:0>(v3931)
  t667 = (v3937 & 0x1fffff)
  t668 = (v3948 & 0x1fffff)
  t669 = (v3959 + 0xc)
  t670 = (v3962 & 0x1fffff)
  t671 = extract<63:56>(v3931)
  t672 = extract<55:48>(v3931)
  t673 = extract<47:40>(v3931)
  t674 = extract<39:32>(v3931)
  t675 = extract<31:24>(v3931)
  t676 = extract<23:16>(v3931)
  t677 = extract<15:8>(v3931)
  t678 = extract<31:0>(v4001)
  t679 = extract<63:56>(v4001)
  t680 = extract<55:48>(v4001)
  t681 = extract<47:40>(v4001)
  t682 = extract<39:32>(v4001)
  t683 = extract<31:24>(v4001)
  t684 = extract<23:16>(v4001)
  t685 = extract<15:8>(v4001)
  t686 = (v4008 & 0x1fffff)
  t687 = (v4055 & 0x1fffff)
  t688 = (v3971 - 0xc)
  t689 = (v4055 + extract<31:0>(v4083))
  t690 = extract<31:0>(v4119)
  t691 = extract<63:56>(v4119)
  t692 = extract<55:48>(v4119)
  t693 = extract<47:40>(v4119)
  t694 = extract<39:32>(v4119)
  t695 = extract<31:24>(v4119)
  t696 = extract<23:16>(v4119)
  t697 = extract<15:8>(v4119)
  t698 = (v4137 & 0x1fffff)
  t699 = (v4216 & 0x1fffff)
  t700 = (v4085 & 0x1fffff)
  t701 = (extract<31:0>(v4243) & extract<31:0>(v4083))
  t702 = (v4245 + v4216)
  t703 = (v4253 | v4085)
  t704 = extract<63:56>(v4306)
  t705 = extract<55:48>(v4306)
  t706 = extract<47:40>(v4306)
  t707 = extract<39:32>(v4306)
  t708 = extract<31:24>(v4306)
  t709 = extract<23:16>(v4306)
  t710 = extract<15:8>(v4306)
  t711 = extract<31:0>(v4306)
  t712 = (v4264 & 0x1fffff)
  t713 = ((((v4077 == 1) ? 0x1 : 0x0) & ((v4391 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4306))
  t714 = zext<?>(v4409)
  t715 = extract<31:0>(v4448)
  t716 = (v4450 & 0x1fffffff)
  t717 = (v4461 & 0x1fffffff)
  t718 = (v4472 + 0x8)
  t719 = (v4475 & 0x1fffffff)
  t720 = extract<31:0>(v4505)
  t721 = extract<63:56>(v4505)
  t722 = extract<55:48>(v4505)
  t723 = extract<47:40>(v4505)
  t724 = extract<39:32>(v4505)
  t725 = extract<31:24>(v4505)
  t726 = extract<23:16>(v4505)
  t727 = extract<15:8>(v4505)
  t728 = (v4512 & 0x1fffffff)
  t729 = (v4559 & 0x1fffffff)
  t730 = (v4484 - v4464)
  t731 = (extract<31:0>(v4505) + zext<?>(v4572))
  t732 = (v4580 & 0x1fffffff)
  t733 = extract<63:56>(v4620)
  t734 = extract<55:48>(v4620)
  t735 = extract<47:40>(v4620)
  t736 = extract<39:32>(v4620)
  t737 = extract<31:24>(v4620)
  t738 = extract<23:16>(v4620)
  t739 = extract<15:8>(v4620)
  t740 = (v4605 - v4562)
  t741 = (extract<7:0>(v4620) + zext<?>(v4640))
  t742 = zext<?>(v4695)
  t743 = extract<63:56>(v4730)
  t744 = extract<55:48>(v4730)
  t745 = extract<47:40>(v4730)
  t746 = extract<39:32>(v4730)
  t747 = extract<31:24>(v4730)
  t748 = extract<23:16>(v4730)
  t749 = extract<15:8>(v4730)
  t750 = extract<31:0>(v4872)
  t751 = (v4874 & 0x1fffff)
  t752 = (v4885 + 0xc)
  t753 = (v4894 & 0x1fffff)
  t754 = -(v4877)
  t755 = (extract<31:0>(v4946) + extract<31:0>(v4944))
  t756 = (v4948 & 0x1fffff)
  t757 = (v4903 - v4877)
  t758 = (v4948 + zext<?>(v4969))
  t759 = (v4975 & 0x1fffff)
  t760 = extract<31:0>(v5028)
  t761 = -(v4959)
  t762 = extract<31:0>(v5070)
  t763 = (v5072 & extract<31:0>(v4944))
  t764 = (v5075 | extract<31:0>(v5054))
  t765 = extract<31:0>((v5084 + v5031))
  t766 = (v5091 & 0x1fffff)
  t767 = (v5002 - v4959)
  t768 = ((v5030 + v5083) + zext<?>(v5104))
  t769 = (v5110 & 0x1fffff)
  t770 = (v5094 - v5121)
  t771 = -(v5094)
  t772 = (v5083 + extract<31:0>(v5028))
  t773 = (v5210 & 0x1fffff)
  t774 = (((((v5224 == 1) ? 0x1 : 0x0) & ((((~(v5048) & ~(v5052)) == 1) ? 0x1 : 0x0) | (((v5068 == 1) ? 0x1 : 0x0) & (((~(v4938) & ~(v4942)) == 1) ? 0x1 : 0x0)))) | (((~(v5188) & ~(v5192)) == 1) ? 0x1 : 0x0)) ^ ((((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4306)))
  t775 = zext<?>(v5249)
  t776 = extract<63:56>(v5280)
  t777 = extract<55:48>(v5280)
  t778 = extract<47:40>(v5280)
  t779 = extract<39:32>(v5280)
  t780 = extract<31:24>(v5280)
  t781 = extract<23:16>(v5280)
  t782 = extract<15:8>(v5280)
  t783 = extract<31:0>(v5306)
  t784 = (v5308 & 0x1fffffff)
  t785 = (v5319 + 0x8)
  t786 = (v5322 & 0x1fffffff)
  t787 = -(v5311)
  t788 = (extract<31:0>(v5385) + extract<31:0>(v5383))
  t789 = (0x1fffffff & v5387)
  t790 = (v5331 - 0x8)
  t791 = (v5387 + extract<31:0>(v5427))
  t792 = -(v5404)
  t793 = (v5387 & 0x1fffffff)
  t794 = (v5429 & 0x1fffffff)
  t795 = (((((v5421 == 1) ? 0x1 : 0x0) & ((v5507 == 1) ? 0x1 : 0x0)) + v4635) + (((((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0) & ((v5484 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0)))
  t796 = zext<?>(v5543)
  t797 = extract<31:0>(v5567)
  t798 = extract<31:0>(v5648)
  t799 = extract<31:0>(v5672)
  t800 = extract<31:0>(v5737)
  t801 = extract<31:0>(v5756)
  t802 = extract<31:0>(v5795)
  t803 = extract<63:56>(v5912)
  t804 = extract<55:48>(v5912)
  t805 = extract<47:40>(v5912)
  t806 = extract<39:32>(v5912)
  t807 = extract<31:24>(v5912)
  t808 = extract<23:16>(v5912)
  t809 = extract<15:8>(v5912)
  t810 = extract<31:0>((v5969 + v5969))
  t811 = -((-(extract<7:0>((v5969 + v5969))) & 0x1f))
  t812 = extract<63:56>(v6405)
  t813 = extract<55:48>(v6405)
  t814 = extract<47:40>(v6405)
  t815 = extract<39:32>(v6405)
  t816 = extract<31:24>(v6405)
  t817 = extract<23:16>(v6405)
  t818 = extract<15:8>(v6405)
  t819 = extract<63:56>(v6493)
  t820 = extract<55:48>(v6493)
  t821 = extract<47:40>(v6493)
  t822 = extract<39:32>(v6493)
  t823 = extract<31:24>(v6493)
  t824 = extract<23:16>(v6493)
  t825 = extract<15:8>(v6493)
  t826 = (extract<31:0>(v6513) & extract<31:0>(v6423))
  t827 = extract<63:56>(v6556)
  t828 = extract<55:48>(v6556)
  t829 = extract<47:40>(v6556)
  t830 = extract<39:32>(v6556)
  t831 = extract<31:24>(v6515)
  t832 = extract<23:16>(v6515)
  t833 = extract<15:8>(v6515)
  t834 = extract<63:56>(v8105)
  t835 = extract<55:48>(v8105)
  t836 = extract<47:40>(v8105)
  t837 = extract<39:32>(v8105)
  t838 = extract<31:24>(v8105)
  t839 = extract<23:16>(v8105)
  t840 = extract<15:8>(v8105)
  t841 = extract<63:56>(v8291)
  t842 = extract<55:48>(v8291)
  t843 = extract<47:40>(v8291)
  t844 = extract<39:32>(v8291)
  t845 = extract<31:24>(v8291)
  t846 = extract<23:16>(v8291)
  t847 = extract<15:8>(v8291)
  t848 = extract<63:56>(v9223)
  t849 = extract<55:48>(v9223)
  t850 = extract<47:40>(v9223)
  t851 = extract<39:32>(v9223)
  t852 = extract<31:24>(v9223)
  t853 = extract<23:16>(v9223)
  t854 = extract<15:8>(v9223)
  t855 = extract<63:56>(v8647)
  t856 = extract<55:48>(v8647)
  t857 = extract<47:40>(v8647)
  t858 = extract<39:32>(v8647)
  t859 = extract<31:24>(v8647)
  t860 = extract<23:16>(v8647)
  t861 = extract<15:8>(v8647)
  t862 = extract<63:56>(v8841)
  t863 = extract<55:48>(v8841)
  t864 = extract<47:40>(v8841)
  t865 = extract<39:32>(v8841)
  t866 = extract<31:24>(v8841)
  t867 = extract<23:16>(v8841)
  t868 = extract<15:8>(v8841)
  t869 = extract<63:56>(v9258)
  t870 = extract<55:48>(v9258)
  t871 = extract<47:40>(v9258)
  t872 = extract<39:32>(v9258)
  t873 = extract<31:24>(v9258)
  t874 = extract<23:16>(v9258)
  t875 = extract<15:8>(v9258)
  t876 = extract<63:56>(v9035)
  t877 = extract<55:48>(v9035)
  t878 = extract<47:40>(v9035)
  t879 = extract<39:32>(v9035)
  t880 = extract<31:24>(v9035)
  t881 = extract<23:16>(v9035)
  t882 = extract<15:8>(v9035)
  t883 = extract<63:56>(v9197)
  t884 = extract<55:48>(v9197)
  t885 = extract<47:40>(v9197)
  t886 = extract<39:32>(v9197)
  t887 = extract<31:24>(v9197)
  t888 = extract<23:16>(v9197)
  t889 = extract<15:8>(v9197)
  t890 = (0x1 & concat(v8694, v8695, v8696, v8697))
  t891 = extract<63:56>(v9298)
  t892 = extract<55:48>(v9298)
  t893 = extract<47:40>(v9298)
  t894 = extract<39:32>(v9298)
  t895 = extract<31:24>(v9297)
  t896 = extract<23:16>(v9297)
  t897 = extract<15:8>(v9297)
  t898 = extract<63:56>(v9324)
  t899 = extract<55:48>(v9324)
  t900 = extract<47:40>(v9324)
  t901 = extract<39:32>(v9324)
  t902 = extract<31:24>(v9324)
  t903 = extract<23:16>(v9324)
  t904 = extract<15:8>(v9324)
  t905 = extract<63:56>(v9429)
  t906 = extract<55:48>(v9429)
  t907 = extract<47:40>(v9429)
  t908 = extract<39:32>(v9429)
  t909 = extract<31:24>(v9429)
  t910 = extract<23:16>(v9429)
  t911 = extract<15:8>(v9429)
  t912 = extract<63:56>(v9454)
  t913 = extract<55:48>(v9454)
  t914 = extract<47:40>(v9454)
  t915 = extract<39:32>(v9454)
  t916 = extract<31:24>(v9454)
  t917 = extract<23:16>(v9454)
  t918 = extract<15:8>(v9454)
  t919 = extract<63:56>(v9559)
  t920 = extract<55:48>(v9559)
  t921 = extract<47:40>(v9559)
  t922 = extract<39:32>(v9559)
  t923 = extract<31:24>(v9559)
  t924 = extract<23:16>(v9559)
  t925 = extract<15:8>(v9559)
  t926 = (extract<31:0>(v9398) ^ extract<31:0>(v9420))
  t927 = (0x5a8e5691 * v9614)
  t928 = (extract<31:0>(v9636) ^ extract<31:0>(v9658))
  t929 = (0xb6d75111 * v9665)
  t930 = (v9673 ^ v9622)
  t931 = extract<31:0>(v9701)
  t932 = extract<63:56>(v9843)
  t933 = extract<55:48>(v9843)
  t934 = extract<47:40>(v9843)
  t935 = extract<39:32>(v9843)
  t936 = extract<31:24>(v9843)
  t937 = extract<23:16>(v9843)
  t938 = extract<15:8>(v9843)
  t939 = (extract<31:0>(v9918) ^ extract<31:0>(v9940))
  t940 = (0x6eeaa465 * v9953)
  t941 = (extract<31:0>(v9975) ^ extract<31:0>(v9997))
  t942 = (0x2ab5b6ad * v10004)
  t943 = (v10012 ^ v9961)
  t944 = extract<31:0>(v10052)
  t945 = extract<63:56>(v10337)
  t946 = extract<55:48>(v10337)
  t947 = extract<47:40>(v10337)
  t948 = extract<39:32>(v10337)
  t949 = extract<31:24>(v10337)
  t950 = extract<23:16>(v10337)
  t951 = extract<15:8>(v10337)
  t952 = extract<63:56>(v10641)
  t953 = extract<55:48>(v10641)
  t954 = extract<47:40>(v10641)
  t955 = extract<39:32>(v10641)
  t956 = extract<31:24>(v10641)
  t957 = extract<23:16>(v10641)
  t958 = extract<15:8>(v10641)
  t959 = extract<63:56>(v10671)
  t960 = extract<55:48>(v10671)
  t961 = extract<47:40>(v10671)
  t962 = extract<39:32>(v10671)
  t963 = extract<31:24>(v10671)
  t964 = extract<23:16>(v10671)
  t965 = extract<15:8>(v10671)
  t966 = extract<7:0>(v10812)
  t967 = (0x2 * extract<7:0>(v10812))
  t968 = (0x3 * extract<7:0>(v10812))
  t969 = (0x4 * extract<7:0>(v10812))
  t970 = (0x5 * extract<7:0>(v10812))
  t971 = (0x6 * extract<7:0>(v10812))
  t972 = (0x7 * extract<7:0>(v10812))
  t973 = (0x8 * extract<7:0>(v10812))
  t974 = (0x9 * extract<7:0>(v10812))
  t975 = (0xa * extract<7:0>(v10812))
  t976 = (0xb * extract<7:0>(v10812))
  t977 = (0xc * extract<7:0>(v10812))
  t978 = (0xd * extract<7:0>(v10812))
  t979 = (0xe * extract<7:0>(v10812))
  t980 = (0xf * extract<7:0>(v10812))
  t981 = (0x10 * extract<7:0>(v10812))
  t982 = (0x11 * extract<7:0>(v10812))
  t983 = (0x12 * extract<7:0>(v10812))
  t984 = (0x13 * extract<7:0>(v10812))
  t985 = (0x14 * extract<7:0>(v10812))
  t986 = (0x15 * extract<7:0>(v10812))
  t987 = (0x16 * extract<7:0>(v10812))
  t988 = (0x17 * extract<7:0>(v10812))
  t989 = (0x18 * extract<7:0>(v10812))
  t990 = (0x19 * extract<7:0>(v10812))
  t991 = (0x1a * extract<7:0>(v10812))
  t992 = (0x1b * extract<7:0>(v10812))
  t993 = (0x1c * extract<7:0>(v10812))
  t994 = (0x1d * extract<7:0>(v10812))
  t995 = (0x1e * extract<7:0>(v10812))
  t996 = (0x1f * extract<7:0>(v10812))
  t997 = (0x20 * extract<7:0>(v10812))
  t998 = (0x21 * extract<7:0>(v10812))
  t999 = (0x22 * extract<7:0>(v10812))
  t1000 = (0x23 * extract<7:0>(v10812))
  t1001 = (0x24 * extract<7:0>(v10812))
  t1002 = (0x25 * extract<7:0>(v10812))
  t1003 = (0x26 * extract<7:0>(v10812))
  t1004 = (0x27 * extract<7:0>(v10812))
  t1005 = (0x28 * extract<7:0>(v10812))
  t1006 = (0x29 * extract<7:0>(v10812))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14145f193: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14054bbae: mov rbp, rsp
    rbp = v2770;

    // 0x14054bbb8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14054bbc0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14054bbfd: mov rcx, rsi
    rcx = v2792;

    // 0x14054bc18: mov r8, rsi
    r8 = v2792;

    // 0x14054bc2f: imul rcx, rdi
    rcx = v2914;

    // 0x14054bc87: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14054bca6: imul r13, rdx
    r13 = t1;

    // 0x14054bcb4: mov r9, r13
    r9 = v3058;

    // 0x14054bcb7: xor r9, r8
    r9 = t2;

    // 0x14054bcba: imul r9, r8
    r9 = t3;

    // 0x14054bcbe: mov rcx, r9
    rcx = v3073;

    // 0x14054bcc1: shr rcx, 0x3c
    rcx = t4;

    // 0x14054bcc5: mov rdx, r9
    rdx = v3073;

    // 0x14054bcc8: shr rdx, 0x20
    rdx = t5;

    // 0x14054bccc: shr rdx, cl
    rdx = t6;

    // 0x14054bccf: add rax, rdi
    rax = v3018;

    // 0x14054bcd2: xor rdx, r9
    rdx = t7;

    // 0x14054bcd5: imul rdx, r8
    rdx = t8;

    // 0x14054bce3: mov r8, r13
    r8 = v3058;

    // 0x14054bce6: xor r8, rdi
    r8 = t9;

    // 0x14054bce9: imul r8, rdi
    r8 = t10;

    // 0x14054bced: mov rcx, r8
    rcx = v3132;

    // 0x14054bcf0: shr rcx, 0x3c
    rcx = t11;

    // 0x14054bcf4: mov r9, r8
    r9 = v3132;

    // 0x14054bcf7: shr r9, 0x20
    r9 = t12;

    // 0x14054bcfb: shr r9, cl
    r9 = t13;

    // 0x14054bcfe: xor r9, r8
    r9 = t14;

    // 0x14054bd01: imul r9, rdi
    r9 = t15;

    // 0x14054bd05: xor rdx, r9
    rdx = t16;

    // 0x14054bd08: mov r10, r9
    r10 = v3168;

    // 0x14054bd15: xor rdi, rdx
    rdi = t17;

    // 0x14054bd22: mov r8, r13
    r8 = v3058;

    // 0x14054bd2c: xor r8, rdx
    r8 = t18;

    // 0x14054bd2f: imul r8, rdx
    r8 = t19;

    // 0x14054bd33: mov rcx, r8
    rcx = v3212;

    // 0x14054bd36: shr rcx, 0x3c
    rcx = t20;

    // 0x14054bd3a: mov r9, r8
    r9 = v3212;

    // 0x14054bd3d: shr r9, 0x20
    r9 = t21;

    // 0x14054bd41: shr r9, cl
    r9 = t22;

    // 0x14054bd44: xor r9, r8
    r9 = t23;

    // 0x14054bd47: imul r9, rdx
    r9 = t24;

    // 0x14054bd4b: xor r9, r10
    r9 = t25;

    // 0x14054bd5f: xor rcx, r9
    rcx = t26;

    // 0x14054bd64: or rcx, rdi
    rcx = t27;

    // 0x14054bd67: sete dl
    rdx = t28;

    // 0x14054bd74: mov r8, r13
    r8 = v3058;

    // 0x14054bd77: xor r8, rdi
    r8 = t29;

    // 0x14054bd7a: imul r8, rdi
    r8 = t30;

    // 0x14054bd7e: mov rcx, r8
    rcx = v3306;

    // 0x14054bd81: shr rcx, 0x3c
    rcx = t31;

    // 0x14054bd85: mov r9, r8
    r9 = v3306;

    // 0x14054bd88: shr r9, 0x20
    r9 = t32;

    // 0x14054bd8c: shr r9, cl
    r9 = t33;

    // 0x14054bd8f: xor r9, r8
    r9 = t34;

    // 0x14054bd92: imul r9, rdi
    r9 = t35;

    // 0x14054bd96: xor r9, r10
    r9 = t36;

    // 0x14054bdab: sete cl
    rcx = t37;

    // 0x14054bdae: and ecx, edx
    rcx = t38;

    // 0x14054bdb0: mov r15, rcx
    r15 = v3368;

    // 0x14054bdb7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14054bdc9: mov rdi, rcx
    rdi = v3388;

    // 0x14054bdcc: mov rbx, rcx
    rbx = v3388;

    // 0x14054bdcf: xor rdi, rdx
    rdi = t39;

    // 0x14054bdd2: imul rdi, rdx
    rdi = t40;

    // 0x14054bdd6: mov rcx, rdi
    rcx = v3403;

    // 0x14054bdd9: shr rcx, 0x3c
    rcx = t41;

    // 0x14054bddd: mov r8, rdi
    r8 = v3403;

    // 0x14054bde0: shr r8, 0x20
    r8 = t42;

    // 0x14054bde4: shr r8, cl
    r8 = t43;

    // 0x14054bde7: xor r8, rdi
    r8 = t44;

    // 0x14054bdea: mov r10, r8
    r10 = v3432;

    // 0x14054bdf7: mov r8, rbx
    r8 = v3394;

    // 0x14054bdfa: xor r8, rdi
    r8 = t45;

    // 0x14054bdfd: imul r8, rdi
    r8 = t46;

    // 0x14054be01: mov rcx, r8
    rcx = v3452;

    // 0x14054be04: shr rcx, 0x3c
    rcx = t47;

    // 0x14054be08: mov r9, r8
    r9 = v3452;

    // 0x14054be0b: shr r9, 0x20
    r9 = t48;

    // 0x14054be0f: shr r9, cl
    r9 = t49;

    // 0x14054be12: imul r10, rdx
    r10 = t50;

    // 0x14054be16: xor r9, r8
    r9 = t51;

    // 0x14054be19: imul r9, rdi
    r9 = t52;

    // 0x14054be1d: xor r9, r10
    r9 = t53;

    // 0x14054be2c: xor rcx, r9
    rcx = t54;

    // 0x14054be33: setne dil
    rdi = t55;

    // 0x14054be48: mov r8, rbx
    r8 = v3394;

    // 0x14054be4b: xor r8, rdx
    r8 = t56;

    // 0x14054be4e: imul r8, rdx
    r8 = t57;

    // 0x14054be52: mov rcx, r8
    rcx = v3554;

    // 0x14054be55: shr rcx, 0x3c
    rcx = t58;

    // 0x14054be59: mov r9, r8
    r9 = v3554;

    // 0x14054be5c: shr r9, 0x20
    r9 = t59;

    // 0x14054be60: shr r9, cl
    r9 = t60;

    // 0x14054be63: xor r9, r8
    r9 = t61;

    // 0x14054be66: imul r9, rdx
    r9 = t62;

    // 0x14054be6a: xor r9, r10
    r9 = t63;

    // 0x14054be6d: mov r14, r10
    r14 = v3481;

    // 0x14054be80: xor rcx, r9
    rcx = t64;

    // 0x14054be8a: setne dl
    rdx = t65;

    // 0x14054be97: mov r9, rbx
    r9 = v3394;

    // 0x14054be9a: xor r9, r8
    r9 = t66;

    // 0x14054be9d: imul r9, r8
    r9 = t67;

    // 0x14054bea1: mov rcx, r9
    rcx = v3654;

    // 0x14054bea4: shr rcx, 0x3c
    rcx = t68;

    // 0x14054bea8: mov r10, r9
    r10 = v3654;

    // 0x14054beab: shr r10, 0x20
    r10 = t69;

    // 0x14054beaf: shr r10, cl
    r10 = t70;

    // 0x14054beb2: xor r10, r9
    r10 = t71;

    // 0x14054beb5: imul r10, r8
    r10 = t72;

    // 0x14054beb9: xor r10, r14
    r10 = t73;

    // 0x14054becf: sete r9b
    r9 = t74;

    // 0x14054bed7: setne r8b
    r8 = t75;

    // 0x14054bedb: or rdx, rsi
    rdx = t76;

    // 0x14054bede: or r8, rdx
    r8 = t77;

    // 0x14054bee1: or rdi, r8
    rdi = t78;

    // 0x14054bee4: mov ecx, r15d
    rcx = t38;

    // 0x14054bef1: or rdi, rcx
    rdi = v3754;

    // 0x14054befe: imul rcx, rdi
    rcx = t79;

    // 0x14054bf0c: add rdx, rcx
    rdx = t80;

    // 0x14054bf0f: imul rdx, qword ptr [r12 + 0x48]
    rdx = t81;

    // 0x14054bf1c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14054bf27: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14054bf33: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14054bf3f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14054bf4e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14054bf5d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14054bf6c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14054bf78: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14054bfa3: imul r8, qword ptr [rbp - 0x60]
    r8 = t82;

    // 0x14054bfae: mov esi, r8d
    rsi = t83;

    // 0x14054bfb1: and esi, r13d
    rsi = t84;

    // 0x14054bfb4: lea edi, [r15 + r8]
    rdi = t85;

    // 0x14054bfb8: and edi, r13d
    rdi = t86;

    // 0x14054bfbb: lea edx, [r15 + r8]
    rdx = t87;

    // 0x14054bfbf: add edx, 0xc
    rdx = t88;

    // 0x14054bfc2: and edx, r13d
    rdx = t89;

    // 0x14054bfc5: mov r10, r15
    r10 = v3925;

    // 0x14054bfcc: mov rcx, r8
    rcx = v3931;

    // 0x14054bfd6: shr rcx, 0x15
    rcx = t90;

    // 0x14054bfda: mov eax, ecx
    rax = t91;

    // 0x14054bfe0: and eax, r13d
    rax = t92;

    // 0x14054bfef: lea r11d, [r10 + rcx]
    r11 = t93;

    // 0x14054bff3: mov edi, r11d
    rdi = t93;

    // 0x14054bff6: and edi, r13d
    rdi = t94;

    // 0x14054bffe: setb bl
    rbx = t95;

    // 0x14054c001: add r11d, ebx
    r11 = t96;

    // 0x14054c004: mov rsi, r11
    rsi = v4086;

    // 0x14054c007: shl rsi, 0x15
    rsi = t97;

    // 0x14054c00b: or rsi, rdx
    rsi = t98;

    // 0x14054c00e: mov rcx, r15
    rcx = v3925;

    // 0x14054c015: shr r8, 0x2a
    r8 = t99;

    // 0x14054c020: mov r12d, r8d
    r12 = t100;

    // 0x14054c027: and r12d, r13d
    r12 = t101;

    // 0x14054c04b: lea eax, [r10 + r8]
    rax = t102;

    // 0x14054c04f: mov edi, eax
    rdi = t102;

    // 0x14054c051: and edi, r13d
    rdi = t103;

    // 0x14054c05d: sete cl
    rcx = t104;

    // 0x14054c060: and ecx, ebx
    rcx = t105;

    // 0x14054c062: add ecx, eax
    rcx = t106;

    // 0x14054c064: mov eax, ecx
    rax = t106;

    // 0x14054c066: or eax, r11d
    rax = t107;

    // 0x14054c069: shl rcx, 0x2a
    rcx = t108;

    // 0x14054c077: and rsi, r8
    rsi = t109;

    // 0x14054c07a: or rsi, rcx
    rsi = t110;

    // 0x14054c07d: mov rcx, r15
    rcx = v3925;

    // 0x14054c084: mov r8, qword ptr [rbp - 0x98]
    r8 = v3931;

    // 0x14054c08b: shr r8, 0x3f
    r8 = t111;

    // 0x14054c096: xor ecx, r8d
    rcx = t112;

    // 0x14054c09c: seta dil
    rdi = t113;

    // 0x14054c0b7: xor r9b, cl
    r9 = t114;

    // 0x14054c0bf: sete al
    rax = t115;

    // 0x14054c0c2: and bl, al
    rbx = t116;

    // 0x14054c0c4: xor bl, r9b
    rbx = t117;

    // 0x14054c0c7: movzx eax, bl
    rax = t118;

    // 0x14054c0ca: shl rax, 0x3f
    rax = t119;

    // 0x14054c0ce: btr rsi, 0x3f
    rsi = t120;

    // 0x14054c0d3: or rsi, rax
    rsi = t121;

    // 0x14054c0dd: sub r9, rsi
    r9 = t122;

    // 0x14054c0e0: mov r11, qword ptr [rbp - 0x10]
    r11 = v2836;

    // 0x14054c0e4: imul r9, r11
    r9 = v4432;

    // 0x14054c0ed: mov rax, qword ptr [rbp - 0xa8]
    rax = v3058;

    // 0x14054c0f4: mov ecx, eax
    rcx = t123;

    // 0x14054c0f6: and ecx, ebx
    rcx = t124;

    // 0x14054c0f8: lea edx, [r15 + rax]
    rdx = t125;

    // 0x14054c0fc: and edx, ebx
    rdx = t126;

    // 0x14054c0fe: lea r12d, [r15 + rax]
    r12 = t127;

    // 0x14054c102: add r12d, 8
    r12 = t128;

    // 0x14054c106: and r12d, ebx
    r12 = t129;

    // 0x14054c109: mov r10, r15
    r10 = v3925;

    // 0x14054c110: mov rdi, rax
    rdi = v4448;

    // 0x14054c113: mov r8, rax
    r8 = v4448;

    // 0x14054c116: shr rdi, 0x1d
    rdi = t130;

    // 0x14054c11a: mov r14d, edi
    r14 = t131;

    // 0x14054c121: and r14d, ebx
    r14 = t132;

    // 0x14054c12e: lea ecx, [r10 + rdi]
    rcx = t133;

    // 0x14054c132: and ecx, ebx
    rcx = t134;

    // 0x14054c13a: adc edx, edi
    rdx = t135;

    // 0x14054c13c: mov edi, edx
    rdi = t135;

    // 0x14054c13e: shl rdx, 0x1d
    rdx = t136;

    // 0x14054c142: or rdx, r12
    rdx = t137;

    // 0x14054c145: and edi, ebx
    rdi = t138;

    // 0x14054c14b: shr r8, 0x3a
    r8 = t139;

    // 0x14054c155: adc r15b, r8b
    r15 = t140;

    // 0x14054c15b: seta cl
    rcx = t141;

    // 0x14054c165: sete dil
    rdi = t142;

    // 0x14054c16e: add al, r15b
    rax = t140;

    // 0x14054c171: movzx eax, al
    rax = t143;

    // 0x14054c174: shl rax, 0x3a
    rax = t144;

    // 0x14054c182: and rdx, rcx
    rdx = t145;

    // 0x14054c185: or rdx, rax
    rdx = t146;

    // 0x14054c188: sub rdx, rsi
    rdx = t147;

    // 0x14054c18b: lea rax, [r9 + rsi]
    rax = t148;

    // 0x14054c18f: sub rdx, r9
    rdx = t149;

    // 0x14054c192: mov rdi, qword ptr [rbp - 8]
    rdi = v2973;

    // 0x14054c19a: mov al, byte ptr [rdx + rax]
    rax = t150;

    // 0x14054c1ab: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2794;

    // 0x14054c1b5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2872;

    // 0x14054c1c9: imul rdx, r11
    rdx = v4782;

    // 0x14054c1f8: add rax, rsi
    rax = v4837;

    // 0x14054c213: mov rax, qword ptr [rbp - 0x98]
    rax = v3931;

    // 0x14054c21a: lea edi, [r11 + rax]
    rdi = t151;

    // 0x14054c21e: and edi, esi
    rdi = t152;

    // 0x14054c220: add eax, r11d
    rax = t153;

    // 0x14054c223: add eax, 0xc
    rax = t154;

    // 0x14054c226: and eax, esi
    rax = t155;

    // 0x14054c228: mov r9, r11
    r9 = v4859;

    // 0x14054c239: seta r12b
    r12 = t156;

    // 0x14054c23d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4001;

    // 0x14054c241: add edx, r12d
    rdx = t157;

    // 0x14054c244: lea esi, [rdx + r9]
    rsi = t157;

    // 0x14054c248: and esi, r13d
    rsi = t158;

    // 0x14054c24d: adc r9d, edx
    r9 = t159;

    // 0x14054c250: mov r8, rdx
    r8 = v4949;

    // 0x14054c253: mov edi, r9d
    rdi = t159;

    // 0x14054c256: shl r9, 0x15
    r9 = t160;

    // 0x14054c25a: or r9, rax
    r9 = t161;

    // 0x14054c25d: and edi, r13d
    rdi = t162;

    // 0x14054c260: mov rax, r11
    rax = v4859;

    // 0x14054c26d: mov r14, qword ptr [rbp - 0x40]
    r14 = v4119;

    // 0x14054c271: add eax, r14d
    rax = t163;

    // 0x14054c278: seta dl
    rdx = t164;

    // 0x14054c284: sete cl
    rcx = t165;

    // 0x14054c287: mov r8d, ecx
    r8 = t166;

    // 0x14054c28a: and r8d, r12d
    r8 = t167;

    // 0x14054c28d: or r8d, edx
    r8 = t168;

    // 0x14054c290: lea r15d, [r8 + rax]
    r15 = t169;

    // 0x14054c294: and r15d, r13d
    r15 = t170;

    // 0x14054c299: adc eax, r8d
    rax = t171;

    // 0x14054c29c: mov esi, eax
    rsi = t171;

    // 0x14054c29e: and esi, r13d
    rsi = t172;

    // 0x14054c2ab: and r9, rdi
    r9 = t173;

    // 0x14054c2ae: shl rax, 0x2a
    rax = t174;

    // 0x14054c2b2: or r9, rax
    r9 = t175;

    // 0x14054c2b5: mov rax, r11
    rax = v4859;

    // 0x14054c2bc: xor eax, dword ptr [rbp - 0xc0]
    rax = t176;

    // 0x14054c2c5: seta sil
    rsi = t177;

    // 0x14054c2c9: xor sil, al
    rsi = t178;

    // 0x14054c2cf: seta al
    rax = t179;

    // 0x14054c2d2: and cl, r12b
    rcx = t180;

    // 0x14054c2d5: or dl, cl
    rdx = t181;

    // 0x14054c2d7: add r8d, r14d
    r8 = t182;

    // 0x14054c2e1: sete cl
    rcx = t183;

    // 0x14054c2e4: and cl, dl
    rcx = t184;

    // 0x14054c2e6: or cl, al
    rcx = t185;

    // 0x14054c2e8: xor cl, sil
    rcx = t186;

    // 0x14054c2eb: movzx eax, cl
    rax = t187;

    // 0x14054c2ee: shl rax, 0x3f
    rax = t188;

    // 0x14054c2f2: btr r9, 0x3f
    r9 = t189;

    // 0x14054c2f7: or r9, rax
    r9 = t190;

    // 0x14054c301: sub rax, r9
    rax = t191;

    // 0x14054c304: imul rax, qword ptr [rbp - 0x10]
    rax = v5272;

    // 0x14054c309: mov r15, rax
    r15 = v5280;

    // 0x14054c315: mov rax, qword ptr [rbp - 0xa8]
    rax = v3058;

    // 0x14054c31c: lea r8d, [r11 + rax]
    r8 = t192;

    // 0x14054c320: and r8d, ebx
    r8 = t193;

    // 0x14054c323: lea edx, [r11 + rax]
    rdx = t194;

    // 0x14054c327: add edx, 8
    rdx = t195;

    // 0x14054c32a: and edx, ebx
    rdx = t196;

    // 0x14054c32c: mov rdi, r11
    rdi = v4859;

    // 0x14054c343: seta al
    rax = t197;

    // 0x14054c346: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4505;

    // 0x14054c34a: add esi, eax
    rsi = t198;

    // 0x14054c34c: add edi, esi
    rdi = t198;

    // 0x14054c34e: and ebx, edi
    rbx = t199;

    // 0x14054c356: setb r10b
    r10 = t200;

    // 0x14054c35a: add edi, r10d
    rdi = t201;

    // 0x14054c35d: mov r14, rdi
    r14 = v5430;

    // 0x14054c360: shl r14, 0x1d
    r14 = t202;

    // 0x14054c364: or r14, rdx
    r14 = t203;

    // 0x14054c36b: add r11b, byte ptr [rbp - 0x38]
    r11 = t204;

    // 0x14054c371: seta cl
    rcx = t205;

    // 0x14054c37a: sete bl
    rbx = t206;

    // 0x14054c37d: and al, bl
    rax = t207;

    // 0x14054c37f: or al, cl
    rax = t208;

    // 0x14054c387: sete cl
    rcx = t209;

    // 0x14054c38a: and r10b, cl
    r10 = t210;

    // 0x14054c38d: add r10b, r11b
    r10 = t211;

    // 0x14054c390: add r10b, al
    r10 = t212;

    // 0x14054c39d: and r14, rax
    r14 = t213;

    // 0x14054c3a0: movzx eax, r10b
    rax = t214;

    // 0x14054c3a4: shl rax, 0x3a
    rax = t215;

    // 0x14054c3a8: or r14, rax
    r14 = t216;

    // 0x14054c3ba: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4746;

    // 0x14054c3be: mov ecx, esi
    rcx = t217;

    // 0x14054c3c0: and cl, dl
    rcx = t218;

    // 0x14054c3c2: add cl, cl
    rcx = t218;

    // 0x14054c3c4: lea eax, [rsi + rdx]
    rax = t219;

    // 0x14054c3c7: mov r11, rdx
    r11 = v5563;

    // 0x14054c3ca: mov edi, eax
    rdi = t219;

    // 0x14054c3cc: sub al, cl
    rax = t220;

    // 0x14054c3ce: mov ecx, esi
    rcx = t221;

    // 0x14054c3d0: shr cl, 2
    rcx = t222;

    // 0x14054c3dd: sub r14, r9
    r14 = t223;

    // 0x14054c3e0: sub r14, r15
    r14 = t224;

    // 0x14054c3e8: mov rcx, rsi
    rcx = v5567;

    // 0x14054c3eb: mov edx, ecx
    rdx = t225;

    // 0x14054c3ed: and dl, 7
    rdx = t226;

    // 0x14054c3f0: and dil, 7
    rdi = t227;

    // 0x14054c3f4: mov ebx, ecx
    rbx = t228;

    // 0x14054c3f6: mov r15, rsi
    r15 = v5567;

    // 0x14054c3f9: shr bl, 3
    rbx = t229;

    // 0x14054c3fc: mov r10d, ebx
    r10 = t230;

    // 0x14054c3ff: and r10b, 7
    r10 = t231;

    // 0x14054c409: add bl, cl
    rbx = t229;

    // 0x14054c40e: seta r8b
    r8 = t232;

    // 0x14054c412: and al, 7
    rax = t220;

    // 0x14054c417: seta sil
    rsi = t150;

    // 0x14054c422: add bl, r8b
    rbx = t229;

    // 0x14054c425: mov edx, ebx
    rdx = t233;

    // 0x14054c427: sub bl, r13b
    rbx = t229;

    // 0x14054c42a: sub bl, sil
    rbx = t229;

    // 0x14054c42d: mov esi, ebx
    rsi = t234;

    // 0x14054c42f: shl bl, 3
    rbx = t229;

    // 0x14054c432: or bl, al
    rbx = t229;

    // 0x14054c434: and dl, 7
    rdx = t235;

    // 0x14054c437: and sil, 7
    rsi = t236;

    // 0x14054c43b: mov rdi, r15
    rdi = v5670;

    // 0x14054c43e: mov eax, edi
    rax = t237;

    // 0x14054c440: shr al, 6
    rax = t238;

    // 0x14054c454: mov r12d, edi
    r12 = t239;

    // 0x14054c457: shr r12b, 5
    r12 = t240;

    // 0x14054c467: seta r10b
    r10 = t231;

    // 0x14054c482: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5280;

    // 0x14054c486: add rcx, r9
    rcx = t241;

    // 0x14054c48d: mov r10b, byte ptr [rbp - 0xb0]
    r10 = t231;

    // 0x14054c49e: sete r9b
    r9 = t242;

    // 0x14054c4b1: mov rsi, rdi
    rsi = v5795;

    // 0x14054c4b4: lea ecx, [rdi + rdx]
    rcx = t243;

    // 0x14054c4b7: and sil, dl
    rsi = t150;

    // 0x14054c4be: mov r8d, ecx
    r8 = t243;

    // 0x14054c4c1: lea r13d, [rsi + rsi]
    r13 = t244;

    // 0x14054c4c5: sub cl, r13b
    rcx = t245;

    // 0x14054c4c8: and r9b, r10b
    r9 = t246;

    // 0x14054c4cb: or r9b, byte ptr [rbp - 0x30]
    r9 = t246;

    // 0x14054c4cf: add r9b, al
    r9 = t246;

    // 0x14054c4e0: and bl, 0x3f
    rbx = t229;

    // 0x14054c4e3: or bl, r15b
    rbx = t229;

    // 0x14054c4e6: and dil, 0x1f
    rdi = t150;

    // 0x14054c4ea: and r8b, 0x1f
    r8 = t247;

    // 0x14054c4f3: shr sil, 4
    rsi = t150;

    // 0x14054c4fd: and cl, 0x1f
    rcx = t248;

    // 0x14054c503: sbb al, sil
    rax = t249;

    // 0x14054c506: shl al, 5
    rax = t250;

    // 0x14054c509: or al, cl
    rax = t251;

    // 0x14054c515: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2794;

    // 0x14054c526: mov r9, qword ptr [rbp - 0x18]
    r9 = v2792;

    // 0x14054c547: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3931;

    // 0x14054c54e: mov r11, rdx
    r11 = v6193;

    // 0x14054c551: xor r11, r10
    r11 = t252;

    // 0x14054c554: imul r11, r10
    r11 = t253;

    // 0x14054c558: mov rcx, r11
    rcx = v6204;

    // 0x14054c55b: shr rcx, 0x3c
    rcx = t254;

    // 0x14054c55f: mov rsi, r11
    rsi = v6204;

    // 0x14054c562: shr rsi, 0x20
    rsi = t255;

    // 0x14054c566: shr rsi, cl
    rsi = t256;

    // 0x14054c573: mov r13, rdx
    r13 = v6193;

    // 0x14054c576: xor r13, r15
    r13 = t257;

    // 0x14054c579: imul r13, r15
    r13 = t258;

    // 0x14054c57d: mov rcx, r13
    rcx = v6244;

    // 0x14054c580: shr rcx, 0x3c
    rcx = t259;

    // 0x14054c584: mov rdi, r13
    rdi = v6244;

    // 0x14054c587: shr rdi, 0x20
    rdi = t260;

    // 0x14054c58b: shr rdi, cl
    rdi = t261;

    // 0x14054c58e: xor rsi, r11
    rsi = t262;

    // 0x14054c591: imul rsi, r10
    rsi = t263;

    // 0x14054c595: xor rdi, r13
    rdi = t264;

    // 0x14054c598: imul rdi, r15
    rdi = t265;

    // 0x14054c59c: xor rsi, rdi
    rsi = t266;

    // 0x14054c5a9: xor r10, rsi
    r10 = t267;

    // 0x14054c5b6: mov r11, rdx
    r11 = v6193;

    // 0x14054c5b9: xor r11, rsi
    r11 = t268;

    // 0x14054c5bc: imul r11, rsi
    r11 = t269;

    // 0x14054c5c0: mov rcx, r11
    rcx = v6322;

    // 0x14054c5c3: shr rcx, 0x3c
    rcx = t270;

    // 0x14054c5c7: mov r15, r11
    r15 = v6322;

    // 0x14054c5ca: shr r15, 0x20
    r15 = t271;

    // 0x14054c5ce: shr r15, cl
    r15 = t272;

    // 0x14054c5d1: xor r15, r11
    r15 = t273;

    // 0x14054c5d4: imul r15, rsi
    r15 = t274;

    // 0x14054c5d8: xor r15, rdi
    r15 = t275;

    // 0x14054c5e5: xor rcx, r15
    rcx = t276;

    // 0x14054c5e8: sub al, bl
    rax = t251;

    // 0x14054c5f1: or rcx, r10
    rcx = t277;

    // 0x14054c5f8: sete sil
    rsi = t278;

    // 0x14054c606: mov r11, rdx
    r11 = v6193;

    // 0x14054c609: mov r13, rdx
    r13 = v6193;

    // 0x14054c60c: xor r11, r10
    r11 = t279;

    // 0x14054c60f: imul r11, r10
    r11 = t280;

    // 0x14054c613: mov rcx, r11
    rcx = v6438;

    // 0x14054c616: shr rcx, 0x3c
    rcx = t281;

    // 0x14054c61a: mov rbx, r11
    rbx = v6438;

    // 0x14054c61d: shr rbx, 0x20
    rbx = t282;

    // 0x14054c621: shr rbx, cl
    rbx = t283;

    // 0x14054c624: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5912;

    // 0x14054c62c: xor rbx, r11
    rbx = t284;

    // 0x14054c62f: imul rbx, r10
    rbx = t285;

    // 0x14054c633: xor rbx, rdi
    rbx = t286;

    // 0x14054c640: xor rax, rbx
    rax = t287;

    // 0x14054c64c: sete al
    rax = t288;

    // 0x14054c64f: and eax, esi
    rax = t289;

    // 0x14054c651: mov rsi, rax
    rsi = v6516;

    // 0x14054c671: imul r12, rsi
    r12 = t290;

    // 0x14054c675: mov rdx, rsi
    rdx = v6523;

    // 0x14054c689: sub rsi, r12
    rsi = t291;

    // 0x14054c68c: mov r15, qword ptr [rbp - 0x78]
    r15 = v3368;

    // 0x14054c690: imul rcx, r15
    rcx = t292;

    // 0x14054c694: sub rcx, r12
    rcx = t293;

    // 0x14054c697: add rax, r12
    rax = t294;

    // 0x14054c69a: mov r11, qword ptr [rbp - 0x10]
    r11 = v2836;

    // 0x14054c69e: imul rsi, r11
    rsi = v6570;

    // 0x14054c6a2: add rax, rsi
    rax = t295;

    // 0x14054c6a5: sub rcx, rsi
    rcx = t296;

    // 0x14054c6a8: mov r12, qword ptr [rbp - 8]
    r12 = v2973;

    // 0x14054c6c5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2872;

    // 0x14054c6d9: mov bl, byte ptr [rbp - 0x80]
    rbx = t297;

    // 0x14054c6dc: or bl, r12b
    rbx = t297;

    // 0x14054c6ea: add rax, rsi
    rax = v6685;

    // 0x14054c6f7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3897;

    // 0x14054c71b: imul rcx, rdx
    rcx = t298;

    // 0x14054c71f: mov r14, rdx
    r14 = v6556;

    // 0x14054c736: sub rax, rcx
    rax = t299;

    // 0x14054c743: add rsi, rax
    rsi = t300;

    // 0x14054c763: imul rax, r15
    rax = t301;

    // 0x14054c76e: add rbx, rcx
    rbx = t302;

    // 0x14054c771: sub rax, rcx
    rax = t303;

    // 0x14054c774: mov rdx, r11
    rdx = v6600;

    // 0x14054c777: imul rsi, r11
    rsi = v6783;

    // 0x14054c77b: add rbx, rsi
    rbx = t304;

    // 0x14054c77e: sub rax, rsi
    rax = t305;

    // 0x14054c79b: mov r9, r8
    r9 = v6152;

    // 0x14054c7ae: imul r8, r11
    r8 = v6892;

    // 0x14054c7bf: mov r15, r9
    r15 = v6880;

    // 0x14054c7f0: add rsi, r10
    rsi = v6959;

    // 0x14054c7fd: mov r10, r13
    r10 = v6429;

    // 0x14054c800: xor r10, r8
    r10 = t306;

    // 0x14054c803: imul r10, r8
    r10 = t307;

    // 0x14054c807: mov rcx, r10
    rcx = v6990;

    // 0x14054c80a: shr rcx, 0x3c
    rcx = t308;

    // 0x14054c80e: mov r11, r10
    r11 = v6990;

    // 0x14054c811: shr r11, 0x20
    r11 = t309;

    // 0x14054c815: shr r11, cl
    r11 = t310;

    // 0x14054c820: xor r11, r10
    r11 = t311;

    // 0x14054c823: imul r11, r8
    r11 = t312;

    // 0x14054c827: xor r11, rdi
    r11 = t313;

    // 0x14054c834: add rax, r11
    rax = t314;

    // 0x14054c841: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4859;

    // 0x14054c848: mov r8, r11
    r8 = v7064;

    // 0x14054c84b: xor r8, rsi
    r8 = v7062;

    // 0x14054c852: mov rcx, r8
    rcx = v7075;

    // 0x14054c859: mov rdi, r8
    rdi = v7075;

    // 0x14054c870: mov r10, r11
    r10 = v7064;

    // 0x14054c873: xor r10, r9
    r10 = v7111;

    // 0x14054c87a: mov rcx, r10
    rcx = v7122;

    // 0x14054c881: mov r8, r10
    r8 = v7122;

    // 0x14054c8a3: mov r9, r11
    r9 = v7064;

    // 0x14054c8a6: xor r9, rsi
    r9 = v7173;

    // 0x14054c8ad: mov rcx, r9
    rcx = v7184;

    // 0x14054c8b4: mov r10, r9
    r10 = v7184;

    // 0x14054c8cb: mov r8, rcx
    r8 = v7215;

    // 0x14054c8f3: imul rax, r14
    rax = t315;

    // 0x14054c90a: mov r9, r11
    r9 = v7064;

    // 0x14054c90d: xor r9, r8
    r9 = v7293;

    // 0x14054c914: mov rcx, r9
    rcx = v7304;

    // 0x14054c91b: mov r10, r9
    r10 = v7304;

    // 0x14054c94d: mov r10, rcx
    r10 = v7375;

    // 0x14054c95e: mov r8, r11
    r8 = v7064;

    // 0x14054c961: xor r8, rsi
    r8 = v7395;

    // 0x14054c968: mov rcx, r8
    rcx = v7406;

    // 0x14054c96f: mov r9, r8
    r9 = v7406;

    // 0x14054c976: shr r9, cl
    r9 = v7421;

    // 0x14054c983: sub r9, rax
    r9 = t316;

    // 0x14054c990: add r8, r9
    r8 = t317;

    // 0x14054c997: add r8, rax
    r8 = v7273;

    // 0x14054c9a4: mov r11, qword ptr [rbp - 0x20]
    r11 = v3897;

    // 0x14054c9a8: mov rdi, r11
    rdi = v7485;

    // 0x14054c9ab: xor rdi, rsi
    rdi = v7483;

    // 0x14054c9b2: mov rcx, rdi
    rcx = v7496;

    // 0x14054c9b9: mov rax, rdi
    rax = v7496;

    // 0x14054c9d0: mov r10, r11
    r10 = v7485;

    // 0x14054c9d3: xor r10, r9
    r10 = v7532;

    // 0x14054c9da: mov rcx, r10
    rcx = v7543;

    // 0x14054c9e1: mov rdi, r10
    rdi = v7543;

    // 0x14054ca03: mov r9, r11
    r9 = v7485;

    // 0x14054ca06: xor r9, rsi
    r9 = v7594;

    // 0x14054ca0d: mov rcx, r9
    rcx = v7605;

    // 0x14054ca14: mov r10, r9
    r10 = v7605;

    // 0x14054ca51: sub rsi, r8
    rsi = t318;

    // 0x14054ca5c: imul rsi, r9
    rsi = v7681;

    // 0x14054ca72: mov r9, r11
    r9 = v7485;

    // 0x14054ca75: xor r9, rax
    r9 = v7722;

    // 0x14054ca7c: mov rcx, r9
    rcx = v7733;

    // 0x14054ca83: mov r10, r9
    r10 = v7733;

    // 0x14054caa9: mov rax, rcx
    rax = v7797;

    // 0x14054cab6: mov r10, r11
    r10 = v7485;

    // 0x14054cab9: xor r10, r9
    r10 = v7801;

    // 0x14054cac0: mov rcx, r10
    rcx = v7812;

    // 0x14054cac7: mov rdx, r10
    rdx = v7812;

    // 0x14054caeb: mov rcx, rdx
    rcx = v7872;

    // 0x14054caee: sub rcx, r8
    rcx = t319;

    // 0x14054caf1: sub rcx, rsi
    rcx = t320;

    // 0x14054cafe: add r9, rcx
    r9 = t321;

    // 0x14054cb05: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3819;

    // 0x14054cb0c: lea rdi, [r8 + rcx]
    rdi = t322;

    // 0x14054cb10: lea r11, [rsi + r9]
    r11 = v7702;

    // 0x14054cb14: add rdi, r11
    rdi = t323;

    // 0x14054cb1a: mov rdx, r15
    rdx = v6913;

    // 0x14054cb20: add r11, r8
    r11 = t324;

    // 0x14054cb23: neg r11
    r11 = t325;

    // 0x14054cb31: add rdi, r11
    rdi = v7928;

    // 0x14054cb34: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3623;

    // 0x14054cb3b: or rcx, qword ptr [rbp - 0x48]
    rcx = t326;

    // 0x14054cb3f: sete bl
    rbx = t327;

    // 0x14054cb5f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3394;

    // 0x14054cb66: xor r10, r14
    r10 = t328;

    // 0x14054cb73: xor r14, r15
    r14 = t329;

    // 0x14054cb76: imul r14, r15
    r14 = t330;

    // 0x14054cb7a: mov rcx, r14
    rcx = v8043;

    // 0x14054cb7d: shr rcx, 0x3c
    rcx = t331;

    // 0x14054cb81: mov rax, r14
    rax = v8043;

    // 0x14054cb84: shr rax, 0x20
    rax = t332;

    // 0x14054cb88: shr rax, cl
    rax = t333;

    // 0x14054cb8e: mov r13, qword ptr [rbp - 0x70]
    r13 = v3725;

    // 0x14054cb99: xor rax, r14
    rax = t334;

    // 0x14054cb9c: imul rax, r15
    rax = t335;

    // 0x14054cba0: xor rax, qword ptr [rbp - 0x50]
    rax = t336;

    // 0x14054cbab: mov rcx, rax
    rcx = v8105;

    // 0x14054cbae: sub rcx, r8
    rcx = t337;

    // 0x14054cbb1: sub rcx, rsi
    rcx = t338;

    // 0x14054cbb4: sub rcx, r9
    rcx = v8133;

    // 0x14054cbb7: sub rcx, r11
    rcx = v8141;

    // 0x14054cbc4: add rbx, rcx
    rbx = t339;

    // 0x14054cbd1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3058;

    // 0x14054cbd8: xor r15, r14
    r15 = t340;

    // 0x14054cbdb: imul r15, r14
    r15 = t341;

    // 0x14054cbdf: mov rcx, r15
    rcx = v8178;

    // 0x14054cbe2: shr rcx, 0x3c
    rcx = t342;

    // 0x14054cbe6: mov r12, r15
    r12 = v8178;

    // 0x14054cbe9: shr r12, 0x20
    r12 = t343;

    // 0x14054cbed: shr r12, cl
    r12 = t344;

    // 0x14054cbf0: xor r12, r15
    r12 = t345;

    // 0x14054cbf3: imul r12, r14
    r12 = t346;

    // 0x14054cbf7: xor r12, qword ptr [rbp - 0x88]
    r12 = t347;

    // 0x14054cbfe: sub r12, r8
    r12 = t348;

    // 0x14054cc01: sub r12, rsi
    r12 = t349;

    // 0x14054cc04: sub r12, r9
    r12 = v8233;

    // 0x14054cc07: sub r12, r11
    r12 = v8241;

    // 0x14054cc0e: add rdi, rbx
    rdi = v7980;

    // 0x14054cc11: sub r12, rbx
    r12 = v8249;

    // 0x14054cc1e: add rax, r12
    rax = t350;

    // 0x14054cc29: add rax, rdi
    rax = v8261;

    // 0x14054cc44: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x14054cc4c: mov rsi, r15
    rsi = v8332;

    // 0x14054cc4f: mov r12, qword ptr [rbp - 0x60]
    r12 = v3026;

    // 0x14054cc53: sub rsi, r12
    rsi = t351;

    // 0x14054cc60: add rdi, rsi
    rdi = t352;

    // 0x14054cc7a: imul r8, r12
    r8 = t353;

    // 0x14054cc7e: add r8, rsi
    r8 = t354;

    // 0x14054cc81: imul rdi, qword ptr [rbp - 0x68]
    rdi = t355;

    // 0x14054cc86: sub r8, rdi
    r8 = t356;

    // 0x14054cc93: add rsi, r8
    rsi = t357;

    // 0x14054cc9b: lea rbx, [rdi + rsi]
    rbx = v8379;

    // 0x14054cca9: sub r11, rbx
    r11 = t358;

    // 0x14054ccb6: imul r8, r12
    r8 = t359;

    // 0x14054ccba: add r8, r11
    r8 = t360;

    // 0x14054ccc7: imul r13, r12
    r13 = t361;

    // 0x14054cccb: add r13, r11
    r13 = t362;

    // 0x14054ccce: sub r11, r12
    r11 = t363;

    // 0x14054ccd1: add r10, r11
    r10 = t364;

    // 0x14054ccd4: mov r9, qword ptr [rbp - 0x80]
    r9 = v7689;

    // 0x14054ccd8: imul r10, r9
    r10 = v8453;

    // 0x14054ccdc: sub r8, r10
    r8 = t365;

    // 0x14054cce4: add rbx, r10
    rbx = t366;

    // 0x14054cce7: add rbx, r8
    rbx = v8479;

    // 0x14054ccf4: sub r14, rbx
    r14 = t367;

    // 0x14054ccf7: add rdi, r12
    rdi = t368;

    // 0x14054ccfa: add rdi, rsi
    rdi = v8505;

    // 0x14054ccfd: mov rsi, r13
    rsi = v8437;

    // 0x14054cd00: sub rsi, r10
    rsi = t369;

    // 0x14054cd03: add r11, qword ptr [rbp - 0x90]
    r11 = t370;

    // 0x14054cd0a: sub r11, r10
    r11 = t371;

    // 0x14054cd0d: add rdi, r10
    rdi = t372;

    // 0x14054cd10: sub rsi, r8
    rsi = v8523;

    // 0x14054cd13: sub r11, r8
    r11 = v8539;

    // 0x14054cd16: add rdi, r8
    rdi = v8547;

    // 0x14054cd19: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7963;

    // 0x14054cd21: sub rsi, r14
    rsi = v8555;

    // 0x14054cd24: sub r11, r14
    r11 = v8563;

    // 0x14054cd27: add rdi, r14
    rdi = v8571;

    // 0x14054cd2a: mov r14, qword ptr [rbp - 0x70]
    r14 = v8076;

    // 0x14054cd32: sub r11, rsi
    r11 = v8593;

    // 0x14054cd35: add rdi, rsi
    rdi = v8601;

    // 0x14054cd42: add r13, rdi
    r13 = t373;

    // 0x14054cd45: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3763;

    // 0x14054cd50: add r13, r11
    r13 = v8633;

    // 0x14054cd53: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3832;

    // 0x14054cd5a: mov r8, rdx
    r8 = v8655;

    // 0x14054cd5d: mov rax, qword ptr [rbp - 0x30]
    rax = v6628;

    // 0x14054cd61: sub r8, rax
    r8 = v8657;

    // 0x14054cd66: mov r10, qword ptr [rbp - 0x38]
    r10 = v6493;

    // 0x14054cd6a: or r10, qword ptr [rbp - 0x40]
    r10 = t374;

    // 0x14054cd6e: setne sil
    rsi = t375;

    // 0x14054cd72: mov r10, rsi
    r10 = v8685;

    // 0x14054cd83: imul r11, rdx
    r11 = t376;

    // 0x14054cd87: or r10, qword ptr [rbp - 0x28]
    r10 = v8687;

    // 0x14054cd8f: or r10, r9
    r10 = t377;

    // 0x14054cd92: mov rbx, r10
    rbx = v8724;

    // 0x14054cd95: imul rbx, r8
    rbx = t378;

    // 0x14054cd99: mov rdx, rax
    rdx = v8659;

    // 0x14054cd9c: sub r11, rax
    r11 = v8702;

    // 0x14054cd9f: sub r11, rbx
    r11 = t379;

    // 0x14054cda2: mov rax, qword ptr [rbp - 0x78]
    rax = v7843;

    // 0x14054cdaa: add r11, rbx
    r11 = v8733;

    // 0x14054cdad: add rdx, r11
    rdx = v8761;

    // 0x14054cdb0: mov r9, r14
    r9 = v8609;

    // 0x14054cdb3: mov rdi, r14
    rdi = v8609;

    // 0x14054cdb6: or r9, rcx
    r9 = v8579;

    // 0x14054cdbd: mov rsi, rcx
    rsi = v8579;

    // 0x14054cdc0: sub r8, r11
    r8 = t380;

    // 0x14054cdc7: add rdx, r8
    rdx = v8769;

    // 0x14054cdca: add r8, r11
    r8 = v8761;

    // 0x14054cdcd: neg r8
    r8 = t381;

    // 0x14054cdd4: add r8, rdx
    r8 = v8813;

    // 0x14054cdd7: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2851;

    // 0x14054cdde: mov rdx, r14
    rdx = v8849;

    // 0x14054cdfc: mov r9, qword ptr [rbp - 0x90]
    r9 = v3845;

    // 0x14054ce03: imul r11, r9
    r11 = t382;

    // 0x14054ce11: imul rdx, r9
    rdx = t383;

    // 0x14054ce15: add r9, rbx
    r9 = t384;

    // 0x14054ce18: add r11, rbx
    r11 = t385;

    // 0x14054ce1b: add rdx, rbx
    rdx = t386;

    // 0x14054ce1e: mov rbx, r10
    rbx = v8724;

    // 0x14054ce21: imul rbx, r9
    rbx = t387;

    // 0x14054ce25: sub r11, rbx
    r11 = t388;

    // 0x14054ce2c: mov rcx, rax
    rcx = v8755;

    // 0x14054ce2f: sub rdx, rbx
    rdx = t389;

    // 0x14054ce32: add rbx, r11
    rbx = v8911;

    // 0x14054ce35: sub rdx, r11
    rdx = v8929;

    // 0x14054ce38: sub r9, rbx
    r9 = t390;

    // 0x14054ce3b: add r15, rbx
    r15 = t391;

    // 0x14054ce3e: mov r11, r9
    r11 = v8953;

    // 0x14054ce45: sub rdx, r11
    rdx = v8945;

    // 0x14054ce48: sub r9, r11
    r9 = v8953;

    // 0x14054ce4b: add r15, r11
    r15 = v8961;

    // 0x14054ce52: sub r9, rdx
    r9 = v8983;

    // 0x14054ce55: add r15, rdx
    r15 = v8991;

    // 0x14054ce62: add rdx, r15
    rdx = t392;

    // 0x14054ce65: mov rsi, r12
    rsi = v8641;

    // 0x14054ce6c: add rdx, r9
    rdx = v9021;

    // 0x14054ce79: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2794;

    // 0x14054ce83: mov r9, r14
    r9 = v8849;

    // 0x14054cea7: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3858;

    // 0x14054ceae: imul r9, r11
    r9 = t393;

    // 0x14054ceb2: lea r14, [rdi + r11]
    r14 = t394;

    // 0x14054ceb6: imul r10, r14
    r10 = t395;

    // 0x14054ceba: add r9, rdi
    r9 = t396;

    // 0x14054cebd: sub r9, r10
    r9 = t397;

    // 0x14054cec4: mov r15, rcx
    r15 = v8927;

    // 0x14054cec7: mov r11, qword ptr [rbp - 0x60]
    r11 = v8781;

    // 0x14054cecb: or r11, rsi
    r11 = v9029;

    // 0x14054cece: mov rbx, r14
    rbx = v9093;

    // 0x14054ced1: sub rbx, r10
    rbx = t398;

    // 0x14054ced4: sub rbx, r9
    rbx = v9132;

    // 0x14054cef0: add r10, rsi
    r10 = t399;

    // 0x14054cef3: add r10, r9
    r10 = v9181;

    // 0x14054cef6: add r10, rbx
    r10 = v9189;

    // 0x14054cef9: mov rax, qword ptr [rbp - 0x128]
    rax = v7353;

    // 0x14054cf0e: mov r9, qword ptr [rbp - 0x100]
    r9 = v2673;

    // 0x14054cf15: mov rax, qword ptr [rbp - 0x88]
    rax = v8291;

    // 0x14054cf27: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3804;

    // 0x14054cf45: and eax, dword ptr [rbp - 0x50]
    rax = t400;

    // 0x14054cf59: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3910;

    // 0x14054cf60: imul r13, rdx
    r13 = t401;

    // 0x14054cf64: lea rbx, [rdi + rdx]
    rbx = t402;

    // 0x14054cf6f: add r13, rdi
    r13 = t403;

    // 0x14054cf83: mov rdi, rax
    rdi = v9347;

    // 0x14054cf8f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5590;

    // 0x14054cfa6: mov r8, qword ptr [rbp - 0x98]
    r8 = v3931;

    // 0x14054cfad: mov rax, r8
    rax = v9387;

    // 0x14054cfb0: xor rax, rsi
    rax = t404;

    // 0x14054cfb3: imul rax, rsi
    rax = t405;

    // 0x14054cfb7: mov rcx, rax
    rcx = v9398;

    // 0x14054cfba: shr rcx, 0x3c
    rcx = t406;

    // 0x14054cfbe: mov r10, rax
    r10 = v9398;

    // 0x14054cfc1: shr r10, 0x20
    r10 = t407;

    // 0x14054cfc5: shr r10, cl
    r10 = t408;

    // 0x14054cfc8: mov rdx, qword ptr [rbp - 8]
    rdx = v8706;

    // 0x14054cfcc: imul rdx, rbx
    rdx = t409;

    // 0x14054cfd4: sub r14, rdx
    r14 = t410;

    // 0x14054cfd7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7689;

    // 0x14054cfdb: imul r14, rcx
    r14 = v9444;

    // 0x14054cfe3: sub r13, rdx
    r13 = t411;

    // 0x14054cfe6: sub r13, r14
    r13 = t412;

    // 0x14054cfe9: mov rdx, r15
    rdx = v9119;

    // 0x14054d005: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6556;

    // 0x14054d009: imul r14, rbx
    r14 = t413;

    // 0x14054d017: add rdi, r14
    rdi = t414;

    // 0x14054d01a: mov r15, qword ptr [rbp - 0x28]
    r15 = v7375;

    // 0x14054d029: sub r14, rdi
    r14 = v9510;

    // 0x14054d036: add rdi, r14
    rdi = t415;

    // 0x14054d039: imul rdi, rcx
    rdi = v9551;

    // 0x14054d044: sub r14, rdi
    r14 = t416;

    // 0x14054d051: add rdi, r14
    rdi = t417;

    // 0x14054d05c: or rdx, rcx
    rdx = v9452;

    // 0x14054d05f: xor eax, r10d
    rax = t418;

    // 0x14054d062: imul esi, eax
    rsi = t419;

    // 0x14054d06f: xor r8, rax
    r8 = t420;

    // 0x14054d072: imul r8, rax
    r8 = t421;

    // 0x14054d076: mov rcx, r8
    rcx = v9636;

    // 0x14054d079: shr rcx, 0x3c
    rcx = t422;

    // 0x14054d07d: mov rdi, r8
    rdi = v9636;

    // 0x14054d080: shr rdi, 0x20
    rdi = t423;

    // 0x14054d084: shr rdi, cl
    rdi = t424;

    // 0x14054d087: xor r8d, edi
    r8 = t425;

    // 0x14054d08a: imul eax, r8d
    rax = t426;

    // 0x14054d08e: xor eax, esi
    rax = t427;

    // 0x14054d09a: mov r10, r11
    r10 = v9378;

    // 0x14054d0a1: xor al, 0x7e
    rax = t428;

    // 0x14054d0a3: add al, 0x12
    rax = t429;

    // 0x14054d0a5: mov ecx, eax
    rcx = t430;

    // 0x14054d0a7: mov rax, r9
    rax = v9374;

    // 0x14054d0ac: add rax, r10
    rax = v9690;

    // 0x14054d0ba: sub r8, rax
    r8 = v9740;

    // 0x14054d0c1: sub r10, rax
    r10 = v9690;

    // 0x14054d0c4: mov rsi, rax
    rsi = v9729;

    // 0x14054d0c7: mov rax, qword ptr [rbp - 0x20]
    rax = v3897;

    // 0x14054d0cb: add rax, r10
    rax = v9756;

    // 0x14054d0ce: sub rax, r8
    rax = v9768;

    // 0x14054d0d9: or rdx, qword ptr [rbp - 0x10]
    rdx = v9607;

    // 0x14054d0dd: or rdx, qword ptr [rbp - 0x70]
    rdx = v9799;

    // 0x14054d0e1: or rdx, qword ptr [rbp - 0xa0]
    rdx = v9806;

    // 0x14054d0e8: or rdx, qword ptr [rbp - 0xe8]
    rdx = t431;

    // 0x14054d0f9: imul rax, rdx
    rax = t432;

    // 0x14054d107: add rcx, rax
    rcx = t433;

    // 0x14054d10a: imul rcx, qword ptr [rbp - 0x140]
    rcx = t434;

    // 0x14054d112: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x14054d12e: add rdi, rsi
    rdi = v9764;

    // 0x14054d13b: mov rax, r12
    rax = v9045;

    // 0x14054d146: mov r12, qword ptr [rbp - 0x58]
    r12 = v5960;

    // 0x14054d159: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3058;

    // 0x14054d160: mov rax, r15
    rax = v9907;

    // 0x14054d163: xor rax, r9
    rax = t435;

    // 0x14054d166: imul rax, r9
    rax = t436;

    // 0x14054d16a: mov rcx, rax
    rcx = v9918;

    // 0x14054d16d: shr rcx, 0x3c
    rcx = t437;

    // 0x14054d171: mov rsi, rax
    rsi = v9918;

    // 0x14054d174: shr rsi, 0x20
    rsi = t438;

    // 0x14054d178: shr rsi, cl
    rsi = t439;

    // 0x14054d189: xor eax, esi
    rax = t440;

    // 0x14054d18b: imul r9d, eax
    r9 = t441;

    // 0x14054d199: xor r15, rax
    r15 = t442;

    // 0x14054d19c: imul r15, rax
    r15 = t443;

    // 0x14054d1a0: mov rcx, r15
    rcx = v9975;

    // 0x14054d1a3: shr rcx, 0x3c
    rcx = t444;

    // 0x14054d1a7: mov rsi, r15
    rsi = v9975;

    // 0x14054d1aa: shr rsi, 0x20
    rsi = t445;

    // 0x14054d1ae: shr rsi, cl
    rsi = t446;

    // 0x14054d1b1: xor r15d, esi
    r15 = t447;

    // 0x14054d1b4: imul eax, r15d
    rax = t448;

    // 0x14054d1b8: xor eax, r9d
    rax = t449;

    // 0x14054d1bb: add rdx, r10
    rdx = v9756;

    // 0x14054d1be: mov r9, r12
    r9 = v9894;

    // 0x14054d1c1: mov rsi, r12
    rsi = v9894;

    // 0x14054d1c4: add rsi, r10
    rsi = v9756;

    // 0x14054d1c7: xor al, 0xfa
    rax = t450;

    // 0x14054d1c9: add al, 0x63
    rax = t451;

    // 0x14054d1cb: mov ecx, eax
    rcx = t452;

    // 0x14054d1d0: add r9, r10
    r9 = v9756;

    // 0x14054d1d3: add rdi, r8
    rdi = v9752;

    // 0x14054d1d6: sub rdx, r8
    rdx = v10025;

    // 0x14054d1d9: sub rsi, r8
    rsi = v10037;

    // 0x14054d1dc: sub r9, r8
    r9 = v10070;

    // 0x14054d1df: mov rax, qword ptr [rbp - 0x20]
    rax = v9784;

    // 0x14054d1e3: add rdi, rax
    rdi = v10110;

    // 0x14054d1e6: sub rdx, rax
    rdx = v10086;

    // 0x14054d1e9: sub rsi, rax
    rsi = v10094;

    // 0x14054d1ec: sub r9, rax
    r9 = v10102;

    // 0x14054d1ef: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7963;

    // 0x14054d1f7: add rdi, rdx
    rdi = v10146;

    // 0x14054d1fa: sub rsi, rdx
    rsi = v10128;

    // 0x14054d1fd: sub r9, rdx
    r9 = v10136;

    // 0x14054d200: mov r8, qword ptr [rbp - 0x70]
    r8 = v8076;

    // 0x14054d208: add rdi, rsi
    rdi = v10176;

    // 0x14054d20b: sub r9, rsi
    r9 = v10166;

    // 0x14054d20e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3763;

    // 0x14054d219: add r9, rdi
    r9 = v10180;

    // 0x14054d21c: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x14054d22b: mov rax, qword ptr [rbp - 0xd0]
    rax = v9324;

    // 0x14054d232: mov rdi, qword ptr [rbp - 8]
    rdi = v9429;

    // 0x14054d236: sub rax, rdi
    rax = t453;

    // 0x14054d239: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9454;

    // 0x14054d23d: sub rax, rdx
    rax = t454;

    // 0x14054d240: sub rax, r13
    rax = v10237;

    // 0x14054d248: add rdx, rdi
    rdx = t455;

    // 0x14054d24b: sub r11, rdx
    r11 = t456;

    // 0x14054d24e: sub r11, qword ptr [rbp - 0x90]
    r11 = t457;

    // 0x14054d255: sub r11, r13
    r11 = v10273;

    // 0x14054d258: sub r11, rax
    r11 = v10281;

    // 0x14054d25b: mov rdi, rax
    rdi = v10253;

    // 0x14054d268: add rax, r11
    rax = t458;

    // 0x14054d26b: add rdx, qword ptr [rbp - 0x18]
    rdx = t459;

    // 0x14054d26f: add rdx, r13
    rdx = v10309;

    // 0x14054d272: add rdx, rdi
    rdx = v10317;

    // 0x14054d279: add rdx, rax
    rdx = v10325;

    // 0x14054d28e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v9491;

    // 0x14054d295: sub rax, r9
    rax = v10356;

    // 0x14054d29c: mov rdx, rcx
    rdx = v10144;

    // 0x14054d29f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8105;

    // 0x14054d2a6: sub rcx, r9
    rcx = v10374;

    // 0x14054d2a9: sub rcx, rax
    rcx = v10376;

    // 0x14054d2ac: mov rdi, rcx
    rdi = v10384;

    // 0x14054d2b9: add rcx, rdi
    rcx = t460;

    // 0x14054d2bc: add r9, qword ptr [rbp - 0x110]
    r9 = v3819;

    // 0x14054d2c3: add r9, rax
    r9 = v10404;

    // 0x14054d2d7: add rax, rcx
    rax = v10422;

    // 0x14054d2ec: imul rax, qword ptr [rbp - 0x68]
    rax = t461;

    // 0x14054d2f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v9592;

    // 0x14054d2f5: sub r14, r9
    r14 = v9574;

    // 0x14054d2f8: mov rcx, rdx
    rcx = v10372;

    // 0x14054d2ff: sub r14, rcx
    r14 = v10461;

    // 0x14054d302: mov rdi, rcx
    rdi = v10471;

    // 0x14054d30f: add rcx, r14
    rcx = t462;

    // 0x14054d316: sub r14, rcx
    r14 = v10475;

    // 0x14054d323: add rdx, r14
    rdx = t463;

    // 0x14054d32a: add rax, qword ptr [rbp - 0x118]
    rax = t464;

    // 0x14054d331: add rax, qword ptr [rbp - 0xe0]
    rax = v10521;

    // 0x14054d338: add rax, qword ptr [rbp - 0xd8]
    rax = t465;

    // 0x14054d33f: add rax, r9
    rax = v10537;

    // 0x14054d342: add rax, rdi
    rax = v10545;

    // 0x14054d345: add rax, rcx
    rax = v10553;

    // 0x14054d348: add rax, rdx
    rax = v10561;

    // 0x14054d355: add rcx, rax
    rcx = t466;

    // 0x14054d358: add rcx, qword ptr [rbp - 0x88]
    rcx = t467;

    // 0x14054d366: pop rbp
    rbp = v2057;

    // 0x14043f1d6: mov rsp, r12
    rsp = v10210;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8647;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8841;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9258;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9035;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9197;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9843;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10202;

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
    rdx = v10337;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026e88: mov rax, rcx
    rax = v10621;

    // 0x140026e8b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140026e95: mov r9, rcx
    r9 = v10621;

    // 0x140026e98: imul r9, r8
    r9 = t468;

    // 0x140026e9c: mov r10, r9
    r10 = v10737;

    // 0x140026e9f: shr r10, 0x20
    r10 = t469;

    // 0x140026ea3: mov rcx, r9
    rcx = v10737;

    // 0x140026ea6: shr rcx, 0x3c
    rcx = t470;

    // 0x140026eaa: shr r10, cl
    r10 = t471;

    // 0x140026ead: xor r10, r9
    r10 = t472;

    // 0x140026eb0: imul r10, r8
    r10 = t473;

    // 0x140026eb4: xor r10, rax
    r10 = t474;

    // 0x140026eb7: mov bl, byte ptr [rdx + 8]
    rbx = t475;

    // 0x140026eba: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140026ecd: imul rdx, r10
    rdx = t476;

    // 0x140026edb: xor rcx, rax
    rcx = t477;

    // 0x140026ede: xor rcx, rdx
    rcx = t478;

    // 0x140026eeb: imul rax, r10
    rax = t479;

    // 0x140026ef6: sub rdx, rax
    rdx = t480;

    // 0x140026ef9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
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
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t495;
    *(uint8_t*)0x7fff001fee96 = t496;
    *(uint8_t*)0x7fff001fee95 = t497;
    *(uint8_t*)0x7fff001fee94 = t498;
    *(uint8_t*)0x7fff001fee93 = t499;
    *(uint8_t*)0x7fff001fee92 = t500;
    *(uint8_t*)0x7fff001fee91 = t501;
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
    *(uint8_t*)0x7fff001feecf = t502;
    *(uint8_t*)0x7fff001feece = t503;
    *(uint8_t*)0x7fff001feecd = t504;
    *(uint8_t*)0x7fff001feecc = t505;
    *(uint8_t*)0x7fff001feecb = t506;
    *(uint8_t*)0x7fff001feeca = t507;
    *(uint8_t*)0x7fff001feec9 = t508;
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
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001fef2f = t516;
    *(uint8_t*)0x7fff001fef2e = t517;
    *(uint8_t*)0x7fff001fef2d = t518;
    *(uint8_t*)0x7fff001fef2c = t519;
    *(uint8_t*)0x7fff001fef2b = t520;
    *(uint8_t*)0x7fff001fef2a = t521;
    *(uint8_t*)0x7fff001fef29 = t522;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t523;
    *(uint8_t*)0x7fff001fef3e = t524;
    *(uint8_t*)0x7fff001fef3d = t525;
    *(uint8_t*)0x7fff001fef3c = t526;
    *(uint8_t*)0x7fff001fef3b = t527;
    *(uint8_t*)0x7fff001fef3a = t528;
    *(uint8_t*)0x7fff001fef39 = t529;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t530;
    *(uint8_t*)0x7fff001fef46 = t531;
    *(uint8_t*)0x7fff001fef45 = t532;
    *(uint8_t*)0x7fff001fef44 = t533;
    *(uint8_t*)0x7fff001fef43 = t534;
    *(uint8_t*)0x7fff001fef42 = t535;
    *(uint8_t*)0x7fff001fef41 = t536;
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
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t551;
    *(uint8_t*)0x7fff001fef9e = t552;
    *(uint8_t*)0x7fff001fef9d = t553;
    *(uint8_t*)0x7fff001fef9c = t554;
    *(uint8_t*)0x7fff001fef9b = t555;
    *(uint8_t*)0x7fff001fef9a = t556;
    *(uint8_t*)0x7fff001fef99 = t557;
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
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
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

    // 0x140395994: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14145f1a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14145f1b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14054bbad: push rbp
    *(uint8_t*)0x7fff001fee37 = t537;
    *(uint8_t*)0x7fff001fee36 = t538;
    *(uint8_t*)0x7fff001fee35 = t539;
    *(uint8_t*)0x7fff001fee34 = t540;
    *(uint8_t*)0x7fff001fee33 = t541;
    *(uint8_t*)0x7fff001fee32 = t542;
    *(uint8_t*)0x7fff001fee31 = t543;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14054bbdf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x124ead072c43a80f;

    // 0x14054bbf2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x124ead072c43a810;

    // 0x14054bbf9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x14054bc03: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2851;

    // 0x14054bc14: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2872;

    // 0x14054bc1b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14054bc3f: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x87;
    *(uint8_t*)0x7fff001fed3e = 0x32;
    *(uint8_t*)0x7fff001fed3d = 0xcb;
    *(uint8_t*)0x7fff001fed3c = 0x3b;
    *(uint8_t*)0x7fff001fed3b = 0xb5;
    *(uint8_t*)0x7fff001fed3a = 0x29;
    *(uint8_t*)0x7fff001fed39 = 0xf8;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x14054bc46: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd8cd3ae786f4eb2d;

    // 0x14054bc5a: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd8cd3ae786f4eb2e;

    // 0x14054bc8c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t565;
    *(uint8_t*)0x7fff001fedd6 = t566;
    *(uint8_t*)0x7fff001fedd5 = t567;
    *(uint8_t*)0x7fff001fedd4 = t568;
    *(uint8_t*)0x7fff001fedd3 = t569;
    *(uint8_t*)0x7fff001fedd2 = t570;
    *(uint8_t*)0x7fff001fedd1 = t571;
    *(uint64_t*)0x7fff001fedd0 = v3026;

    // 0x14054bc94: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2973;

    // 0x14054bd25: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t572;
    *(uint8_t*)0x7fff001fed8e = t573;
    *(uint8_t*)0x7fff001fed8d = t574;
    *(uint8_t*)0x7fff001fed8c = t575;
    *(uint8_t*)0x7fff001fed8b = t576;
    *(uint8_t*)0x7fff001fed8a = t577;
    *(uint8_t*)0x7fff001fed89 = t578;
    *(uint64_t*)0x7fff001fed88 = v3058;

    // 0x14054bd4e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t579;
    *(uint8_t*)0x7fff001fedae = t580;
    *(uint8_t*)0x7fff001fedad = t581;
    *(uint8_t*)0x7fff001fedac = t582;
    *(uint8_t*)0x7fff001fedab = t583;
    *(uint8_t*)0x7fff001fedaa = t584;
    *(uint8_t*)0x7fff001feda9 = t585;
    *(uint64_t*)0x7fff001feda8 = v3179;

    // 0x14054bda3: cmp r9, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x14054bdae: and ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x14054bdb3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t588;
    *(uint8_t*)0x7fff001fedbe = t589;
    *(uint8_t*)0x7fff001fedbd = t590;
    *(uint8_t*)0x7fff001fedbc = t591;
    *(uint8_t*)0x7fff001fedbb = t592;
    *(uint8_t*)0x7fff001fedba = t593;
    *(uint8_t*)0x7fff001fedb9 = t594;
    *(uint64_t*)0x7fff001fedb8 = v3368;

    // 0x14054be2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t595;
    *(uint8_t*)0x7fff001fedee = t596;
    *(uint8_t*)0x7fff001feded = t597;
    *(uint8_t*)0x7fff001fedec = t598;
    *(uint8_t*)0x7fff001fedeb = t599;
    *(uint8_t*)0x7fff001fedea = t600;
    *(uint8_t*)0x7fff001fede9 = t601;
    *(uint64_t*)0x7fff001fede8 = v3512;

    // 0x14054be41: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t602;
    *(uint8_t*)0x7fff001fed6e = t603;
    *(uint8_t*)0x7fff001fed6d = t604;
    *(uint8_t*)0x7fff001fed6c = t605;
    *(uint8_t*)0x7fff001fed6b = t606;
    *(uint8_t*)0x7fff001fed6a = t607;
    *(uint8_t*)0x7fff001fed69 = t608;
    *(uint64_t*)0x7fff001fed68 = v3394;

    // 0x14054be70: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t609;
    *(uint8_t*)0x7fff001fede6 = t610;
    *(uint8_t*)0x7fff001fede5 = t611;
    *(uint8_t*)0x7fff001fede4 = t612;
    *(uint8_t*)0x7fff001fede3 = t613;
    *(uint8_t*)0x7fff001fede2 = t614;
    *(uint8_t*)0x7fff001fede1 = t615;
    *(uint64_t*)0x7fff001fede0 = v3481;

    // 0x14054be83: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t616;
    *(uint8_t*)0x7fff001fecfe = t617;
    *(uint8_t*)0x7fff001fecfd = t618;
    *(uint8_t*)0x7fff001fecfc = t619;
    *(uint8_t*)0x7fff001fecfb = t620;
    *(uint8_t*)0x7fff001fecfa = t621;
    *(uint8_t*)0x7fff001fecf9 = t622;
    *(uint64_t*)0x7fff001fecf8 = v3623;

    // 0x14054becc: cmp r10, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x14054bed3: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3725;

    // 0x14054beea: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3763;

    // 0x14054bf15: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t624;
    *(uint8_t*)0x7fff001fed56 = t625;
    *(uint8_t*)0x7fff001fed55 = t626;
    *(uint8_t*)0x7fff001fed54 = t627;
    *(uint8_t*)0x7fff001fed53 = t628;
    *(uint8_t*)0x7fff001fed52 = t629;
    *(uint8_t*)0x7fff001fed51 = t630;
    *(uint64_t*)0x7fff001fed50 = v3804;

    // 0x14054bf20: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x83;
    *(uint8_t*)0x7fff001fed26 = 0xda;
    *(uint8_t*)0x7fff001fed25 = 0x9;
    *(uint8_t*)0x7fff001fed24 = 0xee;
    *(uint8_t*)0x7fff001fed23 = 0x1a;
    *(uint8_t*)0x7fff001fed22 = 0xb7;
    *(uint8_t*)0x7fff001fed21 = 0x46;
    *(uint64_t*)0x7fff001fed20 = v3819;

    // 0x14054bf2c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t631;
    *(uint8_t*)0x7fff001fed66 = t632;
    *(uint8_t*)0x7fff001fed65 = t633;
    *(uint8_t*)0x7fff001fed64 = t634;
    *(uint8_t*)0x7fff001fed63 = t635;
    *(uint8_t*)0x7fff001fed62 = t636;
    *(uint8_t*)0x7fff001fed61 = t637;
    *(uint64_t*)0x7fff001fed60 = v3832;

    // 0x14054bf38: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t638;
    *(uint8_t*)0x7fff001feda6 = t639;
    *(uint8_t*)0x7fff001feda5 = t640;
    *(uint8_t*)0x7fff001feda4 = t641;
    *(uint8_t*)0x7fff001feda3 = t642;
    *(uint8_t*)0x7fff001feda2 = t643;
    *(uint8_t*)0x7fff001feda1 = t644;
    *(uint64_t*)0x7fff001feda0 = v3845;

    // 0x14054bf47: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t645;
    *(uint8_t*)0x7fff001fed5e = t646;
    *(uint8_t*)0x7fff001fed5d = t647;
    *(uint8_t*)0x7fff001fed5c = t648;
    *(uint8_t*)0x7fff001fed5b = t649;
    *(uint8_t*)0x7fff001fed5a = t650;
    *(uint8_t*)0x7fff001fed59 = t651;
    *(uint64_t*)0x7fff001fed58 = v3858;

    // 0x14054bf56: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3871;

    // 0x14054bf65: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t652;
    *(uint8_t*)0x7fff001fecf6 = t653;
    *(uint8_t*)0x7fff001fecf5 = t654;
    *(uint8_t*)0x7fff001fecf4 = t655;
    *(uint8_t*)0x7fff001fecf3 = t656;
    *(uint8_t*)0x7fff001fecf2 = t657;
    *(uint8_t*)0x7fff001fecf1 = t658;
    *(uint64_t*)0x7fff001fecf0 = v3884;

    // 0x14054bf74: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3897;

    // 0x14054bf80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t659;
    *(uint8_t*)0x7fff001fed46 = t660;
    *(uint8_t*)0x7fff001fed45 = t661;
    *(uint8_t*)0x7fff001fed44 = t662;
    *(uint8_t*)0x7fff001fed43 = t663;
    *(uint8_t*)0x7fff001fed42 = t664;
    *(uint8_t*)0x7fff001fed41 = t665;
    *(uint64_t*)0x7fff001fed40 = v3910;

    // 0x14054bfae: mov esi, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x14054bfb1: and esi, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x14054bfb4: lea edi, [r15 + r8]
    *(bytes<0>*)<sym> = t666;

    // 0x14054bfb8: and edi, r13d
    *(bytes<0>*)<sym> = t668;

    // 0x14054bfbb: lea edx, [r15 + r8]
    *(bytes<0>*)<sym> = t666;

    // 0x14054bfbf: add edx, 0xc
    *(bytes<0>*)<sym> = t669;

    // 0x14054bfc2: and edx, r13d
    *(bytes<0>*)<sym> = t670;

    // 0x14054bfcf: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t671;
    *(uint8_t*)0x7fff001fed9e = t672;
    *(uint8_t*)0x7fff001fed9d = t673;
    *(uint8_t*)0x7fff001fed9c = t674;
    *(uint8_t*)0x7fff001fed9b = t675;
    *(uint8_t*)0x7fff001fed9a = t676;
    *(uint8_t*)0x7fff001fed99 = t677;
    *(uint64_t*)0x7fff001fed98 = v3931;

    // 0x14054bfda: mov eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14054bfdc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t679;
    *(uint8_t*)0x7fff001fedde = t680;
    *(uint8_t*)0x7fff001feddd = t681;
    *(uint8_t*)0x7fff001feddc = t682;
    *(uint8_t*)0x7fff001feddb = t683;
    *(uint8_t*)0x7fff001fedda = t684;
    *(uint8_t*)0x7fff001fedd9 = t685;
    *(uint64_t*)0x7fff001fedd8 = v4001;

    // 0x14054bfe0: and eax, r13d
    *(bytes<0>*)<sym> = t686;

    // 0x14054bfe6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054bfef: lea r11d, [r10 + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x14054bff6: and edi, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x14054bffb: cmp edx, 0xc
    *(bytes<0>*)<sym> = t688;

    // 0x14054c001: add r11d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x14054c019: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14054c020: mov r12d, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x14054c023: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t691;
    *(uint8_t*)0x7fff001fedf6 = t692;
    *(uint8_t*)0x7fff001fedf5 = t693;
    *(uint8_t*)0x7fff001fedf4 = t694;
    *(uint8_t*)0x7fff001fedf3 = t695;
    *(uint8_t*)0x7fff001fedf2 = t696;
    *(uint8_t*)0x7fff001fedf1 = t697;
    *(uint64_t*)0x7fff001fedf0 = v4119;

    // 0x14054c027: and r12d, r13d
    *(bytes<0>*)<sym> = t698;

    // 0x14054c02c: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c034: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c04b: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t690;

    // 0x14054c051: and edi, r13d
    *(bytes<0>*)<sym> = t699;

    // 0x14054c056: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t700;

    // 0x14054c060: and ecx, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x14054c062: add ecx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x14054c066: or eax, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x14054c08f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t704;
    *(uint8_t*)0x7fff001fed76 = t705;
    *(uint8_t*)0x7fff001fed75 = t706;
    *(uint8_t*)0x7fff001fed74 = t707;
    *(uint8_t*)0x7fff001fed73 = t708;
    *(uint8_t*)0x7fff001fed72 = t709;
    *(uint8_t*)0x7fff001fed71 = t710;
    *(uint64_t*)0x7fff001fed70 = v4306;

    // 0x14054c096: xor ecx, r8d
    *(bytes<0>*)<sym> = t711;

    // 0x14054c099: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c0a6: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c0ba: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t712;

    // 0x14054c0c7: movzx eax, bl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x14054c0f4: mov ecx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x14054c0f6: and ecx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x14054c0f8: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t715;

    // 0x14054c0fc: and edx, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x14054c0fe: lea r12d, [r15 + rax]
    *(bytes<0>*)<sym> = t715;

    // 0x14054c102: add r12d, 8
    *(bytes<0>*)<sym> = t718;

    // 0x14054c106: and r12d, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x14054c11a: mov r14d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x14054c11d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t721;
    *(uint8_t*)0x7fff001fee06 = t722;
    *(uint8_t*)0x7fff001fee05 = t723;
    *(uint8_t*)0x7fff001fee04 = t724;
    *(uint8_t*)0x7fff001fee03 = t725;
    *(uint8_t*)0x7fff001fee02 = t726;
    *(uint8_t*)0x7fff001fee01 = t727;
    *(uint64_t*)0x7fff001fee00 = v4505;

    // 0x14054c121: and r14d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x14054c126: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c12e: lea ecx, [r10 + rdi]
    *(bytes<0>*)<sym> = t720;

    // 0x14054c132: and ecx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x14054c134: cmp r12d, edx
    *(bytes<0>*)<sym> = t730;

    // 0x14054c13a: adc edx, edi
    *(bytes<0>*)<sym> = t731;

    // 0x14054c145: and edi, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x14054c14f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v4620;

    // 0x14054c153: cmp edi, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x14054c158: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c15e: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c171: movzx eax, al
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x14054c19d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t743;
    *(uint8_t*)0x7fff001fedce = t744;
    *(uint8_t*)0x7fff001fedcd = t745;
    *(uint8_t*)0x7fff001fedcc = t746;
    *(uint8_t*)0x7fff001fedcb = t747;
    *(uint8_t*)0x7fff001fedca = t748;
    *(uint8_t*)0x7fff001fedc9 = t749;
    *(uint64_t*)0x7fff001fedc8 = v4746;

    // 0x14054c21a: lea edi, [r11 + rax]
    *(bytes<0>*)<sym> = t750;

    // 0x14054c21e: and edi, esi
    *(bytes<0>*)<sym> = t751;

    // 0x14054c220: add eax, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x14054c223: add eax, 0xc
    *(bytes<0>*)<sym> = t752;

    // 0x14054c226: and eax, esi
    *(bytes<0>*)<sym> = t753;

    // 0x14054c237: cmp edx, edi
    *(bytes<0>*)<sym> = t754;

    // 0x14054c241: add edx, r12d
    *(bytes<0>*)<sym> = t755;

    // 0x14054c248: and esi, r13d
    *(bytes<0>*)<sym> = t756;

    // 0x14054c24b: cmp eax, edi
    *(bytes<0>*)<sym> = t757;

    // 0x14054c24d: adc r9d, edx
    *(bytes<0>*)<sym> = t758;

    // 0x14054c25d: and edi, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x14054c271: add eax, r14d
    *(bytes<0>*)<sym> = t760;

    // 0x14054c276: cmp ecx, esi
    *(bytes<0>*)<sym> = t761;

    // 0x14054c27d: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t756;

    // 0x14054c287: mov r8d, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x14054c28a: and r8d, r12d
    *(bytes<0>*)<sym> = t763;

    // 0x14054c28d: or r8d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x14054c290: lea r15d, [r8 + rax]
    *(bytes<0>*)<sym> = t765;

    // 0x14054c294: and r15d, r13d
    *(bytes<0>*)<sym> = t766;

    // 0x14054c297: cmp edi, esi
    *(bytes<0>*)<sym> = t767;

    // 0x14054c299: adc eax, r8d
    *(bytes<0>*)<sym> = t768;

    // 0x14054c29e: and esi, r13d
    *(bytes<0>*)<sym> = t769;

    // 0x14054c2bc: xor eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t711;

    // 0x14054c2c2: cmp r15d, esi
    *(bytes<0>*)<sym> = t770;

    // 0x14054c2cc: cmp r10d, r15d
    *(bytes<0>*)<sym> = t771;

    // 0x14054c2d7: add r8d, r14d
    *(bytes<0>*)<sym> = t772;

    // 0x14054c2da: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t773;

    // 0x14054c2eb: movzx eax, cl
    *(bytes<0>*)<sym> = t774;
    *(bytes<0>*)<sym> = t775;

    // 0x14054c30c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t776;
    *(uint8_t*)0x7fff001fedde = t777;
    *(uint8_t*)0x7fff001feddd = t778;
    *(uint8_t*)0x7fff001feddc = t779;
    *(uint8_t*)0x7fff001feddb = t780;
    *(uint8_t*)0x7fff001fedda = t781;
    *(uint8_t*)0x7fff001fedd9 = t782;
    *(uint64_t*)0x7fff001fedd8 = v5280;

    // 0x14054c31c: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t783;

    // 0x14054c320: and r8d, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x14054c323: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t783;

    // 0x14054c327: add edx, 8
    *(bytes<0>*)<sym> = t785;

    // 0x14054c32a: and edx, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x14054c32f: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4859;

    // 0x14054c340: cmp esi, r8d
    *(bytes<0>*)<sym> = t787;

    // 0x14054c34a: add esi, eax
    *(bytes<0>*)<sym> = t788;

    // 0x14054c34e: and ebx, edi
    *(bytes<0>*)<sym> = t789;

    // 0x14054c353: cmp edx, 8
    *(bytes<0>*)<sym> = t790;

    // 0x14054c35a: add edi, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x14054c36f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x14054c374: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t793;

    // 0x14054c381: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t794;

    // 0x14054c3a0: movzx eax, r10b
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x14054c3be: mov ecx, esi
    *(bytes<0>*)<sym> = t797;

    // 0x14054c3c4: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t797;

    // 0x14054c3ce: mov ecx, esi
    *(bytes<0>*)<sym> = t797;

    // 0x14054c3eb: mov edx, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x14054c3f4: mov ebx, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x14054c3fc: mov r10d, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x14054c40b: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c414: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c425: mov edx, ebx
    *(bytes<0>*)<sym> = t800;

    // 0x14054c42d: mov esi, ebx
    *(bytes<0>*)<sym> = t801;

    // 0x14054c43e: mov eax, edi
    *(bytes<0>*)<sym> = t802;

    // 0x14054c446: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5590;

    // 0x14054c454: mov r12d, edi
    *(bytes<0>*)<sym> = t802;

    // 0x14054c464: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c46e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c47b: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c489: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t803;
    *(uint8_t*)0x7fff001fedfe = t804;
    *(uint8_t*)0x7fff001fedfd = t805;
    *(uint8_t*)0x7fff001fedfc = t806;
    *(uint8_t*)0x7fff001fedfb = t807;
    *(uint8_t*)0x7fff001fedfa = t808;
    *(uint8_t*)0x7fff001fedf9 = t809;
    *(uint64_t*)0x7fff001fedf8 = v5912;

    // 0x14054c49a: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c4b4: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t802;

    // 0x14054c4ba: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5960;

    // 0x14054c4c1: lea r13d, [rsi + rsi]
    *(bytes<0>*)<sym> = t810;

    // 0x14054c4f7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14054c500: cmp r8b, cl
    *(bytes<0>*)<sym> = t811;

    // 0x14054c5f4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t812;
    *(uint8_t*)0x7fff001fedf6 = t813;
    *(uint8_t*)0x7fff001fedf5 = t814;
    *(uint8_t*)0x7fff001fedf4 = t815;
    *(uint8_t*)0x7fff001fedf3 = t816;
    *(uint8_t*)0x7fff001fedf2 = t817;
    *(uint8_t*)0x7fff001fedf1 = t818;
    *(uint64_t*)0x7fff001fedf0 = v6405;

    // 0x14054c628: mov byte ptr [r14 + rcx], al
    *(uint8_t*)0x7fff001fed28 = 0x0;

    // 0x14054c643: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t819;
    *(uint8_t*)0x7fff001fedfe = t820;
    *(uint8_t*)0x7fff001fedfd = t821;
    *(uint8_t*)0x7fff001fedfc = t822;
    *(uint8_t*)0x7fff001fedfb = t823;
    *(uint8_t*)0x7fff001fedfa = t824;
    *(uint8_t*)0x7fff001fedf9 = t825;
    *(uint64_t*)0x7fff001fedf8 = v6493;

    // 0x14054c64f: and eax, esi
    *(bytes<0>*)<sym> = t826;

    // 0x14054c6b4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6628;

    // 0x14054c6fb: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint32_t*)0x7fff001ff078 = 0x0;

    // 0x14054c722: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t827;
    *(uint8_t*)0x7fff001fedce = t828;
    *(uint8_t*)0x7fff001fedcd = t829;
    *(uint8_t*)0x7fff001fedcc = t830;
    *(uint8_t*)0x7fff001fedcb = t831;
    *(uint8_t*)0x7fff001fedca = t832;
    *(uint8_t*)0x7fff001fedc9 = t833;
    *(uint64_t*)0x7fff001fedc8 = v6556;

    // 0x14054c81c: mov qword ptr [rax + rbx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6e;
    *(uint64_t*)0x7fff001ff008 = v6971;

    // 0x14054c8ce: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xd8;
    *(uint8_t*)0x7fff001fed06 = 0x8a;
    *(uint8_t*)0x7fff001fed05 = 0x2d;
    *(uint8_t*)0x7fff001fed04 = 0x6d;
    *(uint8_t*)0x7fff001fed03 = 0xcf;
    *(uint8_t*)0x7fff001fed02 = 0xeb;
    *(uint8_t*)0x7fff001fed01 = 0x6d;
    *(uint64_t*)0x7fff001fed00 = v7215;

    // 0x14054c8ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x17;
    *(uint8_t*)0x7fff001fed86 = 0xf1;
    *(uint8_t*)0x7fff001fed85 = 0x62;
    *(uint8_t*)0x7fff001fed84 = 0x77;
    *(uint8_t*)0x7fff001fed83 = 0x89;
    *(uint8_t*)0x7fff001fed82 = 0x6;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v7255;

    // 0x14054c93c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x2b;
    *(uint8_t*)0x7fff001fed0e = 0xf;
    *(uint8_t*)0x7fff001fed0d = 0x4e;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x63;
    *(uint8_t*)0x7fff001fed0a = 0xb;
    *(uint8_t*)0x7fff001fed09 = 0xe2;
    *(uint64_t*)0x7fff001fed08 = v7353;

    // 0x14054c950: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7375;

    // 0x14054ca58: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7689;

    // 0x14054caa3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x80f84fcec425a31c;

    // 0x14054cad6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7843;

    // 0x14054cae4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x35;
    *(uint8_t*)0x7fff001fed7e = 0xa;
    *(uint8_t*)0x7fff001fed7d = 0xdb;
    *(uint8_t*)0x7fff001fed7c = 0x6c;
    *(uint8_t*)0x7fff001fed7b = 0x38;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0x68;
    *(uint64_t*)0x7fff001fed78 = v7872;

    // 0x14054cb29: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7963;

    // 0x14054cb95: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8076;

    // 0x14054cba4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t834;
    *(uint8_t*)0x7fff001fed6e = t835;
    *(uint8_t*)0x7fff001fed6d = t836;
    *(uint8_t*)0x7fff001fed6c = t837;
    *(uint8_t*)0x7fff001fed6b = t838;
    *(uint8_t*)0x7fff001fed6a = t839;
    *(uint8_t*)0x7fff001fed69 = t840;
    *(uint64_t*)0x7fff001fed68 = v8105;

    // 0x14054cc2c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t841;
    *(uint8_t*)0x7fff001fedae = t842;
    *(uint8_t*)0x7fff001fedad = t843;
    *(uint8_t*)0x7fff001fedac = t844;
    *(uint8_t*)0x7fff001fedab = t845;
    *(uint8_t*)0x7fff001fedaa = t846;
    *(uint8_t*)0x7fff001feda9 = t847;
    *(uint64_t*)0x7fff001feda8 = v8291;

    // 0x14054cc40: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8312;

    // 0x14054cd75: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8685;

    // 0x14054cd8b: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v8706;

    // 0x14054cdb9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8781;

    // 0x14054ce89: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0xe7;
    *(uint8_t*)0x7fff001feda2 = 0x1b;
    *(uint8_t*)0x7fff001feda1 = 0x14;
    *(uint64_t*)0x7fff001feda0 = v9047;

    // 0x14054ceec: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x57;
    *(uint8_t*)0x7fff001fee1e = 0x70;
    *(uint8_t*)0x7fff001fee1d = 0xc1;
    *(uint8_t*)0x7fff001fee1c = 0x75;
    *(uint8_t*)0x7fff001fee1b = 0x2e;
    *(uint8_t*)0x7fff001fee1a = 0x23;
    *(uint8_t*)0x7fff001fee19 = 0x1b;
    *(uint64_t*)0x7fff001fee18 = v9162;

    // 0x14054cf1c: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t848;
    *(uint8_t*)0x7fff001fee46 = t849;
    *(uint8_t*)0x7fff001fee45 = t850;
    *(uint8_t*)0x7fff001fee44 = t851;
    *(uint8_t*)0x7fff001fee43 = t852;
    *(uint8_t*)0x7fff001fee42 = t853;
    *(uint8_t*)0x7fff001fee41 = t854;
    *(uint64_t*)0x7fff001fee40 = v9223;

    // 0x14054cf1f: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t855;
    *(uint8_t*)0x7fff001fee4e = t856;
    *(uint8_t*)0x7fff001fee4d = t857;
    *(uint8_t*)0x7fff001fee4c = t858;
    *(uint8_t*)0x7fff001fee4b = t859;
    *(uint8_t*)0x7fff001fee4a = t860;
    *(uint8_t*)0x7fff001fee49 = t861;
    *(uint64_t*)0x7fff001fee48 = v8647;

    // 0x14054cf23: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t862;
    *(uint8_t*)0x7fff001fee76 = t863;
    *(uint8_t*)0x7fff001fee75 = t864;
    *(uint8_t*)0x7fff001fee74 = t865;
    *(uint8_t*)0x7fff001fee73 = t866;
    *(uint8_t*)0x7fff001fee72 = t867;
    *(uint8_t*)0x7fff001fee71 = t868;
    *(uint64_t*)0x7fff001fee70 = v8841;

    // 0x14054cf2e: mov qword ptr [r9 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t869;
    *(uint8_t*)0x7fff001fee8e = t870;
    *(uint8_t*)0x7fff001fee8d = t871;
    *(uint8_t*)0x7fff001fee8c = t872;
    *(uint8_t*)0x7fff001fee8b = t873;
    *(uint8_t*)0x7fff001fee8a = t874;
    *(uint8_t*)0x7fff001fee89 = t875;
    *(uint64_t*)0x7fff001fee88 = v9258;

    // 0x14054cf32: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t876;
    *(uint8_t*)0x7fff001fee96 = t877;
    *(uint8_t*)0x7fff001fee95 = t878;
    *(uint8_t*)0x7fff001fee94 = t879;
    *(uint8_t*)0x7fff001fee93 = t880;
    *(uint8_t*)0x7fff001fee92 = t881;
    *(uint8_t*)0x7fff001fee91 = t882;
    *(uint64_t*)0x7fff001fee90 = v9035;

    // 0x14054cf36: mov qword ptr [r9 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t883;
    *(uint8_t*)0x7fff001feece = t884;
    *(uint8_t*)0x7fff001feecd = t885;
    *(uint8_t*)0x7fff001feecc = t886;
    *(uint8_t*)0x7fff001feecb = t887;
    *(uint8_t*)0x7fff001feeca = t888;
    *(uint8_t*)0x7fff001feec9 = t889;
    *(uint64_t*)0x7fff001feec8 = v9197;

    // 0x14054cf45: and eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t890;

    // 0x14054cf48: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t891;
    *(uint8_t*)0x7fff001fed4e = t892;
    *(uint8_t*)0x7fff001fed4d = t893;
    *(uint8_t*)0x7fff001fed4c = t894;
    *(uint8_t*)0x7fff001fed4b = t895;
    *(uint8_t*)0x7fff001fed4a = t896;
    *(uint8_t*)0x7fff001fed49 = t897;
    *(uint64_t*)0x7fff001fed48 = v9298;

    // 0x14054cf68: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t898;
    *(uint8_t*)0x7fff001fed66 = t899;
    *(uint8_t*)0x7fff001fed65 = t900;
    *(uint8_t*)0x7fff001fed64 = t901;
    *(uint8_t*)0x7fff001fed63 = t902;
    *(uint8_t*)0x7fff001fed62 = t903;
    *(uint8_t*)0x7fff001fed61 = t904;
    *(uint64_t*)0x7fff001fed60 = v9324;

    // 0x14054cfd0: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t905;
    *(uint8_t*)0x7fff001fee2e = t906;
    *(uint8_t*)0x7fff001fee2d = t907;
    *(uint8_t*)0x7fff001fee2c = t908;
    *(uint8_t*)0x7fff001fee2b = t909;
    *(uint8_t*)0x7fff001fee2a = t910;
    *(uint8_t*)0x7fff001fee29 = t911;
    *(uint64_t*)0x7fff001fee28 = v9429;

    // 0x14054cfdf: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t912;
    *(uint8_t*)0x7fff001fede6 = t913;
    *(uint8_t*)0x7fff001fede5 = t914;
    *(uint8_t*)0x7fff001fede4 = t915;
    *(uint8_t*)0x7fff001fede3 = t916;
    *(uint8_t*)0x7fff001fede2 = t917;
    *(uint8_t*)0x7fff001fede1 = t918;
    *(uint64_t*)0x7fff001fede0 = v9454;

    // 0x14054cff4: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9491;

    // 0x14054d022: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9526;

    // 0x14054d03d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t919;
    *(uint8_t*)0x7fff001fed5e = t920;
    *(uint8_t*)0x7fff001fed5d = t921;
    *(uint8_t*)0x7fff001fed5c = t922;
    *(uint8_t*)0x7fff001fed5b = t923;
    *(uint8_t*)0x7fff001fed5a = t924;
    *(uint8_t*)0x7fff001fed59 = t925;
    *(uint64_t*)0x7fff001fed58 = v9559;

    // 0x14054d058: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9592;

    // 0x14054d05f: xor eax, r10d
    *(bytes<0>*)<sym> = t926;

    // 0x14054d062: imul esi, eax
    *(bytes<0>*)<sym> = t927;

    // 0x14054d087: xor r8d, edi
    *(bytes<0>*)<sym> = t928;

    // 0x14054d08a: imul eax, r8d
    *(bytes<0>*)<sym> = t929;

    // 0x14054d08e: xor eax, esi
    *(bytes<0>*)<sym> = t930;

    // 0x14054d0a5: mov ecx, eax
    *(bytes<0>*)<sym> = t931;

    // 0x14054d0d5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9784;

    // 0x14054d119: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t932;
    *(uint8_t*)0x7fff001fef2e = t933;
    *(uint8_t*)0x7fff001fef2d = t934;
    *(uint8_t*)0x7fff001fef2c = t935;
    *(uint8_t*)0x7fff001fef2b = t936;
    *(uint8_t*)0x7fff001fef2a = t937;
    *(uint8_t*)0x7fff001fef29 = t938;
    *(uint64_t*)0x7fff001fef28 = v9843;

    // 0x14054d189: xor eax, esi
    *(bytes<0>*)<sym> = t939;

    // 0x14054d18b: imul r9d, eax
    *(bytes<0>*)<sym> = t940;

    // 0x14054d1b1: xor r15d, esi
    *(bytes<0>*)<sym> = t941;

    // 0x14054d1b4: imul eax, r15d
    *(bytes<0>*)<sym> = t942;

    // 0x14054d1b8: xor eax, r9d
    *(bytes<0>*)<sym> = t943;

    // 0x14054d1cb: mov ecx, eax
    *(bytes<0>*)<sym> = t944;

    // 0x14054d223: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10202;

    // 0x14054d27c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t945;
    *(uint8_t*)0x7fff001fefb6 = t946;
    *(uint8_t*)0x7fff001fefb5 = t947;
    *(uint8_t*)0x7fff001fefb4 = t948;
    *(uint8_t*)0x7fff001fefb3 = t949;
    *(uint8_t*)0x7fff001fefb2 = t950;
    *(uint8_t*)0x7fff001fefb1 = t951;
    *(uint64_t*)0x7fff001fefb0 = v10337;

    // 0x14054d2da: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0x75;
    *(uint8_t*)0x7fff001fefdc = 0xcd;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0x5;
    *(uint64_t*)0x7fff001fefd8 = v10434;

    // 0x14043f1d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14043f1de;

    // 0x14043f1e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x14043f1ea;

    // 0x140026e82: push rsi
    *(uint8_t*)0x7fff001feff7 = t952;
    *(uint8_t*)0x7fff001feff6 = t953;
    *(uint8_t*)0x7fff001feff5 = t954;
    *(uint8_t*)0x7fff001feff4 = t955;
    *(uint8_t*)0x7fff001feff3 = t956;
    *(uint8_t*)0x7fff001feff2 = t957;
    *(uint8_t*)0x7fff001feff1 = t958;
    *(uint64_t*)0x7fff001feff0 = v10641;

    // 0x140026e83: push rbx
    *(uint8_t*)0x7fff001fefef = t959;
    *(uint8_t*)0x7fff001fefee = t960;
    *(uint8_t*)0x7fff001fefed = t961;
    *(uint8_t*)0x7fff001fefec = t962;
    *(uint8_t*)0x7fff001fefeb = t963;
    *(uint8_t*)0x7fff001fefea = t964;
    *(uint8_t*)0x7fff001fefe9 = t965;
    *(uint64_t*)0x7fff001fefe8 = v10671;

    // 0x140026ef9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x6e;
    *(uint64_t*)0x7fff001fefb8 = 0x140026efb;

    // 0xf91130229ff2edd2: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t966;
    *(uint8_t*)0xbeb67a65649594a6 = t966;

    // 0xf91130229ff2edd4: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t967;
    *(uint8_t*)0xbeb67a65649594a6 = t967;

    // 0xf91130229ff2edd6: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t968;
    *(uint8_t*)0xbeb67a65649594a6 = t968;

    // 0xf91130229ff2edd8: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t969;
    *(uint8_t*)0xbeb67a65649594a6 = t969;

    // 0xf91130229ff2edda: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t970;
    *(uint8_t*)0xbeb67a65649594a6 = t970;

    // 0xf91130229ff2eddc: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t971;
    *(uint8_t*)0xbeb67a65649594a6 = t971;

    // 0xf91130229ff2edde: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t972;
    *(uint8_t*)0xbeb67a65649594a6 = t972;

    // 0xf91130229ff2ede0: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t973;
    *(uint8_t*)0xbeb67a65649594a6 = t973;

    // 0xf91130229ff2ede2: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t974;
    *(uint8_t*)0xbeb67a65649594a6 = t974;

    // 0xf91130229ff2ede4: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t975;
    *(uint8_t*)0xbeb67a65649594a6 = t975;

    // 0xf91130229ff2ede6: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t976;
    *(uint8_t*)0xbeb67a65649594a6 = t976;

    // 0xf91130229ff2ede8: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t977;
    *(uint8_t*)0xbeb67a65649594a6 = t977;

    // 0xf91130229ff2edea: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t978;
    *(uint8_t*)0xbeb67a65649594a6 = t978;

    // 0xf91130229ff2edec: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t979;
    *(uint8_t*)0xbeb67a65649594a6 = t979;

    // 0xf91130229ff2edee: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t980;
    *(uint8_t*)0xbeb67a65649594a6 = t980;

    // 0xf91130229ff2edf0: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t981;
    *(uint8_t*)0xbeb67a65649594a6 = t981;

    // 0xf91130229ff2edf2: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t982;
    *(uint8_t*)0xbeb67a65649594a6 = t982;

    // 0xf91130229ff2edf4: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t983;
    *(uint8_t*)0xbeb67a65649594a6 = t983;

    // 0xf91130229ff2edf6: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t984;
    *(uint8_t*)0xbeb67a65649594a6 = t984;

    // 0xf91130229ff2edf8: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t985;
    *(uint8_t*)0xbeb67a65649594a6 = t985;

    // 0xf91130229ff2edfa: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t986;
    *(uint8_t*)0xbeb67a65649594a6 = t986;

    // 0xf91130229ff2edfc: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t987;
    *(uint8_t*)0xbeb67a65649594a6 = t987;

    // 0xf91130229ff2edfe: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t988;
    *(uint8_t*)0xbeb67a65649594a6 = t988;

    // 0xf91130229ff2ee00: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t989;
    *(uint8_t*)0xbeb67a65649594a6 = t989;

    // 0xf91130229ff2ee02: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t990;
    *(uint8_t*)0xbeb67a65649594a6 = t990;

    // 0xf91130229ff2ee04: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t991;
    *(uint8_t*)0xbeb67a65649594a6 = t991;

    // 0xf91130229ff2ee06: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t992;
    *(uint8_t*)0xbeb67a65649594a6 = t992;

    // 0xf91130229ff2ee08: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t993;
    *(uint8_t*)0xbeb67a65649594a6 = t993;

    // 0xf91130229ff2ee0a: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t994;
    *(uint8_t*)0xbeb67a65649594a6 = t994;

    // 0xf91130229ff2ee0c: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t995;
    *(uint8_t*)0xbeb67a65649594a6 = t995;

    // 0xf91130229ff2ee0e: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t996;
    *(uint8_t*)0xbeb67a65649594a6 = t996;

    // 0xf91130229ff2ee10: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t997;
    *(uint8_t*)0xbeb67a65649594a6 = t997;

    // 0xf91130229ff2ee12: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t998;
    *(uint8_t*)0xbeb67a65649594a6 = t998;

    // 0xf91130229ff2ee14: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t999;
    *(uint8_t*)0xbeb67a65649594a6 = t999;

    // 0xf91130229ff2ee16: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1000;
    *(uint8_t*)0xbeb67a65649594a6 = t1000;

    // 0xf91130229ff2ee18: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1001;
    *(uint8_t*)0xbeb67a65649594a6 = t1001;

    // 0xf91130229ff2ee1a: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1002;
    *(uint8_t*)0xbeb67a65649594a6 = t1002;

    // 0xf91130229ff2ee1c: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1003;
    *(uint8_t*)0xbeb67a65649594a6 = t1003;

    // 0xf91130229ff2ee1e: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1004;
    *(uint8_t*)0xbeb67a65649594a6 = t1004;

    // 0xf91130229ff2ee20: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1005;
    *(uint8_t*)0xbeb67a65649594a6 = t1005;

    // 0xf91130229ff2ee22: add byte ptr [rax], al
    *(uint8_t*)0xbeb67a65649594a6 = t1006;
    *(uint8_t*)0xbeb67a65649594a6 = t1006;
```

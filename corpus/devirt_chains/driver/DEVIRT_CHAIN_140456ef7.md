# Devirtualized pseudocode — chain driver_140456ef7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456ef7` |
| seed | `0xac6f2f3625efa430` |
| insns_emulated | `3930` |
| expected_insns | `1225` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1175 |
| raw mem_writes | 6685 |
| stmts after lifting | 2732 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a70
```

## CSE common sub-expressions

```
    t1 = (0x3 + v2869)
    t2 = (v2932 >> 0x3f)
    t3 = (v2941 >> 0x3f)
    t4 = zext<?>(v2952)
    t5 = concat(extract<63:8>(v2953), (extract<7:0>(v2945) ^ 0x33))
    t6 = zext<?>(v2962)
    t7 = concat(extract<63:8>(v2963), (extract<7:0>(v2945) ^ extract<7:0>(v2934)))
    t8 = concat(extract<63:8>(v2963), ((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)))
    t9 = concat(extract<63:8>(v2963), (((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934)))
   t10 = (v2988 ^ v2986)
   t11 = (v2990 * v2986)
   t12 = (v3001 >> 0x3c)
   t13 = (v3010 >> 0x20)
   t14 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t15 = (v3028 ^ v3026)
   t16 = (v3030 * v3026)
   t17 = (v3041 >> 0x3c)
   t18 = (v3050 >> 0x20)
   t19 = (v3052 >> (zext<64>(extract<7:0>(v3043)) & 0x3f))
   t20 = (v3019 ^ v2997)
   t21 = (v3066 * v2986)
   t22 = (v3059 ^ v3037)
   t23 = (v3077 * v3026)
   t24 = (v3084 ^ v3073)
   t25 = (v3095 ^ v3088)
   t26 = (v3117 ^ v3104)
   t27 = (v3119 * v3104)
   t28 = (v3130 >> 0x3c)
   t29 = (v3139 >> 0x20)
   t30 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t31 = (v3148 ^ v3126)
   t32 = (v3155 * v3104)
   t33 = (v3162 ^ v3073)
   t34 = (v3173 ^ v3166)
   t35 = (v2943 ^ v3182)
   t36 = (v3184 * v3182)
   t37 = (v3195 >> 0x3c)
   t38 = (v3204 >> 0x20)
   t39 = (v3206 >> (zext<64>(extract<7:0>(v3197)) & 0x3f))
   t40 = (v3175 | v3097)
   t41 = (v3213 ^ v3191)
   t42 = (v3227 * v3182)
   t43 = (v3234 ^ v3073)
   t44 = (v3245 ^ v3238)
   t45 = (v3247 | v3220)
   t46 = concat(extract<63:8>(v3254), ((v3259 == 0) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v2963), ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))
   t48 = concat(extract<63:8>(v3254), (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934)))))
   t49 = concat(extract<63:8>(v2945), (extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))))
   t50 = concat(extract<63:8>(v2945), ((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x33)))
   t51 = concat(extract<63:8>(v2945), (((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x33)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))))
   t52 = zext<?>(v3337)
   t53 = (v2924 * v3338)
   t54 = (v3298 + v3351)
   t55 = (v3803 - v3367)
   t56 = (v3834 ^ v3832)
   t57 = (v3836 * v3832)
   t58 = (v3847 >> 0x3c)
   t59 = (v3856 >> 0x20)
   t60 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t61 = (v3872 + v3811)
   t62 = (v3865 ^ v3843)
   t63 = (v3884 * v3832)
   t64 = (v3897 ^ v3895)
   t65 = (v3899 * v3895)
   t66 = (v3910 >> 0x3c)
   t67 = (v3919 >> 0x20)
   t68 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t69 = (v3928 ^ v3906)
   t70 = (v3935 * v3895)
   t71 = (v3942 ^ v3891)
   t72 = (v3968 ^ v3961)
   t73 = concat(0x0, ((v3982 == 0) ? 0x1 : 0x0))
   t74 = (v4010 ^ v4008)
   t75 = (v4012 * v4008)
   t76 = (v4023 >> 0x3c)
   t77 = (v4032 >> 0x20)
   t78 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t79 = (v4041 ^ v4019)
   t80 = (v4048 * v4008)
   t81 = (v4055 ^ v3891)
   t82 = (v4077 ^ v4059)
   t83 = concat(0x0, ((v4091 == 0) ? 0x1 : 0x0))
   t84 = (v4108 ^ v4106)
   t85 = (v4110 * v4106)
   t86 = (v4121 >> 0x3c)
   t87 = (v4130 >> 0x20)
   t88 = (v4132 >> (zext<64>(extract<7:0>(v4123)) & 0x3f))
   t89 = (v4139 ^ v4117)
   t90 = (v4146 * v4106)
   t91 = (v4153 ^ v3891)
   t92 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v4186 == 0) ? 0x1 : 0x0))
   t94 = (v4207 ^ v4205)
   t95 = (v4209 * v4205)
   t96 = (v4220 >> 0x3c)
   t97 = (v4229 >> 0x20)
   t98 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t99 = (v4238 ^ v4216)
  t100 = (v4254 ^ v4252)
  t101 = (v4256 * v4252)
  t102 = (v4267 >> 0x3c)
  t103 = (v4276 >> 0x20)
  t104 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
  t105 = (v4245 * v4205)
  t106 = (v4285 ^ v4263)
  t107 = (v4296 * v4252)
  t108 = (v4292 ^ v4303)
  t109 = (v4316 ^ v4314)
  t110 = (v4329 * v4314)
  t111 = (v4340 >> 0x3c)
  t112 = (v4349 >> 0x20)
  t113 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t114 = (v4365 ^ v4307)
  t115 = (v4358 ^ v4336)
  t116 = (v4374 * v4314)
  t117 = (v4381 ^ v4303)
  t118 = (v4392 ^ v4385)
  t119 = (v4394 | v4367)
  t120 = (v4410 ^ v4408)
  t121 = (v4412 * v4408)
  t122 = (v4423 >> 0x3c)
  t123 = (v4432 >> 0x20)
  t124 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
  t125 = (v4441 ^ v4419)
  t126 = (v4448 * v4408)
  t127 = (v4455 ^ v4303)
  t128 = (v4466 ^ v4459)
  t129 = (v4468 | v4401)
  t130 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
  t131 = (v4493 ^ v4491)
  t132 = (v4495 * v4491)
  t133 = (v4506 >> 0x3c)
  t134 = (v4515 >> 0x20)
  t135 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
  t136 = (v4524 ^ v4502)
  t137 = (v4531 * v4491)
  t138 = (v4544 ^ v4542)
  t139 = (v4548 * v4542)
  t140 = (v4559 >> 0x3c)
  t141 = (v4568 >> 0x20)
  t142 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
  t143 = (v4577 ^ v4555)
  t144 = (v4584 * v4542)
  t145 = zext<?>(v4597)
  t146 = (v4538 ^ v4591)
  t147 = concat(0x0, ((v4638 == 1) ? 0x1 : 0x0))
  t148 = (v4651 ^ v4649)
  t149 = (v4666 * v4649)
  t150 = (v4677 >> 0x3c)
  t151 = (v4686 >> 0x20)
  t152 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
  t153 = (v4695 ^ v4673)
  t154 = (v4702 * v4649)
  t155 = (v4709 ^ v4591)
  t156 = concat(0x0, ((v4746 == 1) ? 0x1 : 0x0))
  t157 = (v4653 ^ v4750)
  t158 = (v4752 * v4750)
  t159 = (v4763 >> 0x3c)
  t160 = (v4772 >> 0x20)
  t161 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
  t162 = (v4781 ^ v4759)
  t163 = (v4788 * v4750)
  t164 = (v4795 ^ v4591)
  t165 = concat(0x0, ((v4821 == 1) ? 0x1 : 0x0))
  t166 = (v4832 | v4201)
  t167 = (v4104 | v4834)
  t168 = zext<?>(v4857)
  t169 = zext<?>(v4929)
  t170 = (v4930 | v4902)
  t171 = zext<?>(v4948)
  t172 = (v4937 | v4949)
  t173 = (v4965 * v4958)
  t174 = (v4958 * v4971)
  t175 = extract<127:64>((zext<?>(v4958) * 0x12216e26df8860a2))
  t176 = (v4974 + v4967)
  t177 = (v4973 + v4986)
  t178 = ((v5007 + v4978) + zext<?>(v4990))
  t179 = (v5051 * v4944)
  t180 = (v5071 + v5079)
  t181 = (v5142 + v5140)
  t182 = (v5140 + v5163)
  t183 = (v5132 - v5163)
  t184 = (v5194 + v5186)
  t185 = (v5241 * v4944)
  t186 = (v5268 + v5276)
  t187 = (v5327 - v5335)
  t188 = (v5347 + v5339)
  t189 = (v5357 + v5335)
  t190 = (v5532 ^ v5528)
  t191 = (v5534 * v5528)
  t192 = (v5545 >> 0x3c)
  t193 = (v5554 >> 0x20)
  t194 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
  t195 = (v5563 ^ v5541)
  t196 = (v5570 * v5528)
  t197 = (v5577 ^ v3891)
  t198 = (v5633 + v5588)
  t199 = (v5650 | v3977)
  t200 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v5773)
  t202 = (v5794 ^ v5792)
  t203 = (v5796 * v5792)
  t204 = (v5807 >> 0x3c)
  t205 = (v5816 >> 0x20)
  t206 = (v5818 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
  t207 = (v5825 ^ v5803)
  t208 = (v5832 * v5792)
  t209 = (v5839 ^ v4303)
  t210 = (v5635 * v5774)
  t211 = concat(extract<63:8>(v5867), (v3336 & 0x1))
  t212 = (v5896 - v5861)
  t213 = (v5906 + v5861)
  t214 = (v5918 - v5910)
  t215 = (v5928 + v5920)
  t216 = (v5930 * v5938)
  t217 = (v5940 + v5910)
  t218 = zext<?>(v5953)
  t219 = (v5967 - v5944)
  t220 = (v5969 * v5954)
  t221 = (v5981 - v5944)
  t222 = (v5983 - v5977)
  t223 = concat(0x0, (((v4746 == 1) ? 0x1 : 0x0) & v4646))
  t224 = (v5530 ^ v6024)
  t225 = (v6026 * v6024)
  t226 = (v6037 >> 0x3c)
  t227 = (v6046 >> 0x20)
  t228 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
  t229 = (v6055 ^ v6033)
  t230 = (v6062 * v6024)
  t231 = (v6069 ^ v4591)
  t232 = (v6073 - v5944)
  t233 = (v6106 - v5977)
  t234 = (v6130 + v6122)
  t235 = (v6233 - v5944)
  t236 = (v6235 - v5977)
  t237 = (v6267 + v6259)
  t238 = (v5944 + v5659)
  t239 = (v6277 + v5977)
  t240 = (v6309 + v6301)
  t241 = zext<?>(v6372)
  t242 = (v5672 - v6373)
  t243 = (v6418 * v6380)
  t244 = (v6373 + v6420)
  t245 = -(v6424)
  t246 = (v6420 + v6442)
  t247 = (v6380 - v6446)
  t248 = (v6490 - v6454)
  t249 = (v6454 + v6424)
  t250 = (v6514 | v5938)
  t251 = (v6523 * v6456)
  t252 = (v6498 - v6538)
  t253 = (v6456 - v6538)
  t254 = (v6506 + v6538)
  t255 = (v6370 >> 0x26)
  t256 = (v6662 - v6644)
  t257 = (v6672 * v6664)
  t258 = (v6674 + v6644)
  t259 = (v6684 - v6680)
  t260 = (v6680 + v6694)
  t261 = (v6694 + v6674)
  t262 = (v6678 - v6706)
  t263 = zext<?>(v6737)
  t264 = zext<?>(v6742)
  t265 = zext<?>(v6750)
  t266 = zext<?>(v6759)
  t267 = zext<?>(v6766)
  t268 = (v6775 >> 0x18)
  t269 = (v6735 >> 0x18)
  t270 = zext<?>(v6791)
  t271 = (v6525 * v6722)
  t272 = (v6698 + v6799)
  t273 = zext<?>(v6824)
  t274 = zext<?>(v6827)
  t275 = zext<?>(v6835)
  t276 = zext<?>(v6843)
  t277 = (v6851 >> 0x19)
  t278 = (v6860 >> 0x19)
  t279 = zext<?>(v6869)
  t280 = zext<?>(v6872)
  t281 = zext<?>(v6880)
  t282 = concat(0x0, (((~(v6898) & ~(v6902)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v6915) & ~(v6919)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v6923)
  t285 = zext<?>(v6934)
  t286 = zext<?>(v6943)
  t287 = (v6944 << 0x19)
  t288 = (v6954 | v6844)
  t289 = (v6979 >> 0x31)
  t290 = (v6988 >> 0x31)
  t291 = zext<?>(v6997)
  t292 = zext<?>(v7007)
  t293 = zext<?>(v7015)
  t294 = (v7023 >> 0x32)
  t295 = (v6740 >> 0x32)
  t296 = concat(0x0, (((~(v7048) & ~(v7052)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7056)
  t298 = concat(0x0, ((v7077 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v7081)
  t300 = zext<?>(v7089)
  t301 = concat(0x0, (((~(v7106) & ~(v7110)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7114)
  t303 = zext<?>(v7123)
  t304 = concat(0x0, ((v7144 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7148)
  t306 = zext<?>(v7156)
  t307 = zext<?>(v7164)
  t308 = zext<?>(v7173)
  t309 = zext<?>(v7182)
  t310 = zext<?>(v7191)
  t311 = (v7192 << 0x32)
  t312 = (v7209 & v7207)
  t313 = (v7211 | v7200)
  t314 = (v7236 - v6799)
  t315 = (v7218 - v6814)
  t316 = zext<?>(v7303)
  t317 = zext<?>(v7311)
  t318 = zext<?>(v7353)
  t319 = (v7386 >> 0x17)
  t320 = zext<?>(v7395)
  t321 = zext<?>(v7398)
  t322 = concat(0x0, (((~(v7415) & ~(v7419)) == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, (((~(v7432) & ~(v7436)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v7440)
  t325 = zext<?>(v7451)
  t326 = zext<?>(v7459)
  t327 = zext<?>(v7468)
  t328 = zext<?>(v7479)
  t329 = (v7469 << 0x17)
  t330 = (v7510 >> 0x2e)
  t331 = zext<?>(v7523)
  t332 = concat(0x0, (((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v7548)
  t334 = concat(0x0, ((v7569 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v7573)
  t336 = zext<?>(v7581)
  t337 = concat(0x0, (((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v7623)
  t339 = zext<?>(v7632)
  t340 = concat(0x0, ((v7653 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v7657)
  t342 = zext<?>(v7665)
  t343 = zext<?>(v7673)
  t344 = zext<?>(v7682)
  t345 = zext<?>(v7691)
  t346 = zext<?>(v7700)
  t347 = (v7709 & v7494)
  t348 = (v7701 << 0x2e)
  t349 = (v7711 | v7718)
  t350 = (v7752 - v7725)
  t351 = (v7773 * v7754)
  t352 = zext<?>(v7799)
  t353 = (v7820 >> 0x19)
  t354 = zext<?>(v7849)
  t355 = zext<?>(v7852)
  t356 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v7896)
  t359 = zext<?>(v7907)
  t360 = zext<?>(v7915)
  t361 = zext<?>(v7924)
  t362 = zext<?>(v7935)
  t363 = (v7925 << 0x19)
  t364 = (v7818 >> 0x32)
  t365 = zext<?>(v7995)
  t366 = concat(0x0, (((~(v8012) & ~(v8016)) == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v8037)
  t368 = concat(0x0, ((v8058 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v8062)
  t370 = zext<?>(v8070)
  t371 = concat(0x0, (((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v8138)
  t373 = zext<?>(v8147)
  t374 = concat(0x0, ((v8168 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v8172)
  t376 = zext<?>(v8180)
  t377 = zext<?>(v8188)
  t378 = zext<?>(v8199)
  t379 = zext<?>(v8208)
  t380 = zext<?>(v8217)
  t381 = (v7950 & v8226)
  t382 = (v8218 << 0x32)
  t383 = (v8228 | v8235)
  t384 = (v8242 - v7725)
  t385 = (v7780 + v7725)
  t386 = (v8249 - v7780)
  t387 = (v8267 - v7780)
  t388 = (v8337 ^ v5713)
  t389 = (v8352 - v8354)
  t390 = (v8364 - v8345)
  t391 = (v8387 * v8366)
  t392 = -(v8345)
  t393 = (v8406 - v8389)
  t394 = (v8452 * v8385)
  t395 = (v8458 + v8454)
  t396 = (v8435 | v8385)
  t397 = (v8472 | v6516)
  t398 = (v8479 * v8356)
  t399 = -(v8354)
  t400 = (v8486 + v8354)
  t401 = (v8492 - v8486)
  t402 = (v8356 - v8486)
  t403 = (v8565 + v8563)
  t404 = (v8586 - v8567)
  t405 = (v8588 * v8596)
  t406 = (v8454 - v8468)
  t407 = (v8610 + v8602)
  t408 = (v8612 * v8596)
  t409 = (v8563 + v8598)
  t410 = (v8643 - v8624)
  t411 = (v8645 * v8653)
  t412 = (v8602 - v8620)
  t413 = (v8659 + v8667)
  t414 = (v8669 * v8653)
  t415 = (v8653 * v8675)
  t416 = (v8681 * v8677)
  t417 = (v8677 * v8687)
  t418 = (v8689 + v8675)
  t419 = (v8701 - v8675)
  t420 = (v8711 * v8718)
  t421 = (v8718 + v8703)
  t422 = (v8720 + v8703)
  t423 = (v8868 + v8345)
  t424 = (v8872 - v8868)
  t425 = (v8870 + v8882)
  t426 = (v8874 - v8882)
  t427 = (v8900 - v8882)
  t428 = (v8910 * v8892)
  t429 = (v8884 + v8912)
  t430 = (v8902 - v8912)
  t431 = (v8892 - v8912)
  t432 = (v8983 - v8624)
  t433 = (v8985 - v8655)
  t434 = (v9003 + v9001)
  t435 = (v8598 + v8567)
  t436 = (v9013 + v8655)
  t437 = (v9029 + v9021)
  t438 = (v9064 + v5843)
  t439 = (v9091 * v5774)
  t440 = (v8659 - v8671)
  t441 = (v9105 + v9097)
  t442 = (v9133 + v9141)
  t443 = (v9093 + v2794)
  t444 = (v9155 + v8468)
  t445 = (v9163 + v8620)
  t446 = (v9171 + v8671)
  t447 = (v9211 + v9203)
  t448 = (v9213 + v6334)
  t449 = (v9397 * v9395)
  t450 = (v9403 >> 0x20)
  t451 = (v9412 >> 0x3c)
  t452 = (v9405 >> (zext<64>(extract<7:0>(v9414)) & 0x3f))
  t453 = (v9421 ^ v9399)
  t454 = (v9430 * v9395)
  t455 = (v9437 ^ v9391)
  t456 = (v9393 << 0x30)
  t457 = (v9448 | v9287)
  t458 = (v9462 * v9441)
  t459 = -(v9464)
  t460 = (v9480 * v9441)
  t461 = (v9486 ^ v9391)
  t462 = (v9488 ^ v9482)
  t463 = (v9502 * v9441)
  t464 = (v9508 - v9504)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<31:0>(v2945)
  t550 = extract<63:56>(v2943)
  t551 = extract<55:48>(v2943)
  t552 = extract<47:40>(v2943)
  t553 = extract<39:32>(v2943)
  t554 = extract<31:24>(v2943)
  t555 = extract<23:16>(v2943)
  t556 = extract<15:8>(v2943)
  t557 = (((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x33)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x33)) ^ extract<7:0>(v2934)))))
  t558 = zext<?>(v3336)
  t559 = extract<63:56>(v3338)
  t560 = extract<55:48>(v3338)
  t561 = extract<47:40>(v3338)
  t562 = extract<39:32>(v3338)
  t563 = extract<31:24>(v3337)
  t564 = extract<23:16>(v3337)
  t565 = extract<15:8>(v3337)
  t566 = extract<63:56>(v3363)
  t567 = extract<55:48>(v3363)
  t568 = extract<47:40>(v3363)
  t569 = extract<39:32>(v3363)
  t570 = extract<31:24>(v3363)
  t571 = extract<23:16>(v3363)
  t572 = extract<15:8>(v3363)
  t573 = extract<63:56>(v3977)
  t574 = extract<55:48>(v3977)
  t575 = extract<47:40>(v3977)
  t576 = extract<39:32>(v3977)
  t577 = extract<31:24>(v3977)
  t578 = extract<23:16>(v3977)
  t579 = extract<15:8>(v3977)
  t580 = extract<63:56>(v3891)
  t581 = extract<55:48>(v3891)
  t582 = extract<47:40>(v3891)
  t583 = extract<39:32>(v3891)
  t584 = extract<31:24>(v3891)
  t585 = extract<23:16>(v3891)
  t586 = extract<15:8>(v3891)
  t587 = extract<63:56>(v4086)
  t588 = extract<55:48>(v4086)
  t589 = extract<47:40>(v4086)
  t590 = extract<39:32>(v4086)
  t591 = extract<31:24>(v4086)
  t592 = extract<23:16>(v4086)
  t593 = extract<15:8>(v4086)
  t594 = (v4157 - v4164)
  t595 = extract<63:56>(v4203)
  t596 = extract<55:48>(v4203)
  t597 = extract<47:40>(v4203)
  t598 = extract<39:32>(v4203)
  t599 = extract<31:24>(v4203)
  t600 = extract<23:16>(v4203)
  t601 = extract<15:8>(v4203)
  t602 = (extract<31:0>(v4489) & 0x1)
  t603 = extract<63:56>(v4598)
  t604 = extract<55:48>(v4598)
  t605 = extract<47:40>(v4598)
  t606 = extract<39:32>(v4598)
  t607 = extract<31:24>(v4597)
  t608 = extract<23:16>(v4597)
  t609 = extract<15:8>(v4597)
  t610 = (v4616 - v4623)
  t611 = extract<31:0>(v4640)
  t612 = extract<63:56>(v4546)
  t613 = extract<55:48>(v4546)
  t614 = extract<47:40>(v4546)
  t615 = extract<39:32>(v4546)
  t616 = extract<31:24>(v4546)
  t617 = extract<23:16>(v4546)
  t618 = extract<15:8>(v4546)
  t619 = extract<63:56>(v4591)
  t620 = extract<55:48>(v4591)
  t621 = extract<47:40>(v4591)
  t622 = extract<39:32>(v4591)
  t623 = extract<31:24>(v4591)
  t624 = extract<23:16>(v4591)
  t625 = extract<15:8>(v4591)
  t626 = (v4713 - v4731)
  t627 = (v4799 - v4806)
  t628 = extract<31:0>(v4823)
  t629 = (extract<31:0>(v4823) & extract<31:0>(v4748))
  t630 = (0x1 | v4597)
  t631 = (v3337 & 0x1)
  t632 = extract<63:56>(v4988)
  t633 = extract<55:48>(v4988)
  t634 = extract<47:40>(v4988)
  t635 = extract<39:32>(v4988)
  t636 = extract<31:24>(v4988)
  t637 = extract<23:16>(v4988)
  t638 = extract<15:8>(v4988)
  t639 = extract<63:56>(v5009)
  t640 = extract<55:48>(v5009)
  t641 = extract<47:40>(v5009)
  t642 = extract<39:32>(v5009)
  t643 = extract<31:24>(v5009)
  t644 = extract<23:16>(v5009)
  t645 = extract<15:8>(v5009)
  t646 = extract<63:56>(v5144)
  t647 = extract<55:48>(v5144)
  t648 = extract<47:40>(v5144)
  t649 = extract<39:32>(v5144)
  t650 = extract<31:24>(v5144)
  t651 = extract<23:16>(v5144)
  t652 = extract<15:8>(v5144)
  t653 = extract<63:56>(v5167)
  t654 = extract<55:48>(v5167)
  t655 = extract<47:40>(v5167)
  t656 = extract<39:32>(v5167)
  t657 = extract<31:24>(v5167)
  t658 = extract<23:16>(v5167)
  t659 = extract<15:8>(v5167)
  t660 = extract<63:56>(v5379)
  t661 = extract<55:48>(v5379)
  t662 = extract<47:40>(v5379)
  t663 = extract<39:32>(v5379)
  t664 = extract<31:24>(v5379)
  t665 = extract<23:16>(v5379)
  t666 = extract<15:8>(v5379)
  t667 = extract<63:56>(v5581)
  t668 = extract<55:48>(v5581)
  t669 = extract<47:40>(v5581)
  t670 = extract<39:32>(v5581)
  t671 = extract<31:24>(v5581)
  t672 = extract<23:16>(v5581)
  t673 = extract<15:8>(v5581)
  t674 = extract<63:56>(v5674)
  t675 = extract<55:48>(v5674)
  t676 = extract<47:40>(v5674)
  t677 = extract<39:32>(v5674)
  t678 = extract<31:24>(v5674)
  t679 = extract<23:16>(v5674)
  t680 = extract<15:8>(v5674)
  t681 = extract<63:56>(v5687)
  t682 = extract<55:48>(v5687)
  t683 = extract<47:40>(v5687)
  t684 = extract<39:32>(v5687)
  t685 = extract<31:24>(v5687)
  t686 = extract<23:16>(v5687)
  t687 = extract<15:8>(v5687)
  t688 = extract<63:56>(v5700)
  t689 = extract<55:48>(v5700)
  t690 = extract<47:40>(v5700)
  t691 = extract<39:32>(v5700)
  t692 = extract<31:24>(v5700)
  t693 = extract<23:16>(v5700)
  t694 = extract<15:8>(v5700)
  t695 = extract<63:56>(v5713)
  t696 = extract<55:48>(v5713)
  t697 = extract<47:40>(v5713)
  t698 = extract<39:32>(v5713)
  t699 = extract<31:24>(v5713)
  t700 = extract<23:16>(v5713)
  t701 = extract<15:8>(v5713)
  t702 = extract<63:56>(v5739)
  t703 = extract<55:48>(v5739)
  t704 = extract<47:40>(v5739)
  t705 = extract<39:32>(v5739)
  t706 = extract<31:24>(v5739)
  t707 = extract<23:16>(v5739)
  t708 = extract<15:8>(v5739)
  t709 = (extract<31:0>(v5771) & extract<31:0>(v5769))
  t710 = extract<63:56>(v5774)
  t711 = extract<55:48>(v5774)
  t712 = extract<47:40>(v5774)
  t713 = extract<39:32>(v5774)
  t714 = extract<31:24>(v5773)
  t715 = extract<23:16>(v5773)
  t716 = extract<15:8>(v5773)
  t717 = extract<63:56>(v5843)
  t718 = extract<55:48>(v5843)
  t719 = extract<47:40>(v5843)
  t720 = extract<39:32>(v5843)
  t721 = extract<31:24>(v5843)
  t722 = extract<23:16>(v5843)
  t723 = extract<15:8>(v5843)
  t724 = (v3336 & 0x1)
  t725 = zext<?>(v5952)
  t726 = extract<63:56>(v5954)
  t727 = extract<55:48>(v5954)
  t728 = extract<47:40>(v5954)
  t729 = extract<39:32>(v5954)
  t730 = extract<31:24>(v5953)
  t731 = extract<23:16>(v5953)
  t732 = extract<15:8>(v5953)
  t733 = extract<63:56>(v6334)
  t734 = extract<55:48>(v6334)
  t735 = extract<47:40>(v6334)
  t736 = extract<39:32>(v6334)
  t737 = extract<31:24>(v6334)
  t738 = extract<23:16>(v6334)
  t739 = extract<15:8>(v6334)
  t740 = (0x766ce86d & extract<31:0>(v6370))
  t741 = extract<63:56>(v6516)
  t742 = extract<55:48>(v6516)
  t743 = extract<47:40>(v6516)
  t744 = extract<39:32>(v6516)
  t745 = extract<31:24>(v6516)
  t746 = extract<23:16>(v6516)
  t747 = extract<15:8>(v6516)
  t748 = extract<63:56>(v6608)
  t749 = extract<55:48>(v6608)
  t750 = extract<47:40>(v6608)
  t751 = extract<39:32>(v6608)
  t752 = extract<31:24>(v6608)
  t753 = extract<23:16>(v6608)
  t754 = extract<15:8>(v6608)
  t755 = extract<63:56>(v6644)
  t756 = extract<55:48>(v6644)
  t757 = extract<47:40>(v6644)
  t758 = extract<39:32>(v6644)
  t759 = extract<31:24>(v6644)
  t760 = extract<23:16>(v6644)
  t761 = extract<15:8>(v6644)
  t762 = extract<63:56>(v6714)
  t763 = extract<55:48>(v6714)
  t764 = extract<47:40>(v6714)
  t765 = extract<39:32>(v6714)
  t766 = extract<31:24>(v6714)
  t767 = extract<23:16>(v6714)
  t768 = extract<15:8>(v6714)
  t769 = extract<31:0>(v6735)
  t770 = (v6737 & extract<31:0>(v6740))
  t771 = (v6742 + v6742)
  t772 = extract<31:0>((v6682 + v6740))
  t773 = (v6759 - v6750)
  t774 = (extract<31:0>(v6784) & extract<31:0>(v6777))
  t775 = extract<63:56>(v6799)
  t776 = extract<55:48>(v6799)
  t777 = extract<47:40>(v6799)
  t778 = extract<39:32>(v6799)
  t779 = extract<31:24>(v6799)
  t780 = extract<23:16>(v6799)
  t781 = extract<15:8>(v6799)
  t782 = extract<31:0>(v6762)
  t783 = (v6824 & 0x1ffffff)
  t784 = (v6759 & 0x1ffffff)
  t785 = (v6766 & 0x1ffffff)
  t786 = extract<31:0>(v6862)
  t787 = (v6869 & 0x1ffffff)
  t788 = (extract<31:0>(v6862) + extract<31:0>(v6853))
  t789 = (v6827 - v6835)
  t790 = (v6843 - v6835)
  t791 = (v6880 + extract<31:0>(v6904))
  t792 = (v6923 - v6791)
  t793 = (v6934 - extract<31:0>(v6921))
  t794 = extract<63:56>(v6961)
  t795 = extract<55:48>(v6961)
  t796 = extract<47:40>(v6961)
  t797 = extract<39:32>(v6961)
  t798 = extract<31:24>(v6961)
  t799 = extract<23:16>(v6961)
  t800 = extract<15:8>(v6961)
  t801 = (extract<31:0>(v6990) & extract<31:0>(v6981))
  t802 = (v6923 & 0x1ffffff)
  t803 = (v6943 & 0x1ffffff)
  t804 = (v6872 - v7007)
  t805 = (extract<31:0>(v6853) + extract<31:0>(v6904))
  t806 = (v7056 & 0x1ffffff)
  t807 = (extract<31:0>(v7079) & extract<31:0>(v6904))
  t808 = (v7081 | extract<31:0>(v7054))
  t809 = (v7015 - v7007)
  t810 = (v6791 + extract<31:0>(v6921))
  t811 = -(v7114)
  t812 = (v7123 & 0x1ffffff)
  t813 = (extract<31:0>(v7146) & extract<31:0>(v6921))
  t814 = (v7148 | extract<31:0>(v7112))
  t815 = (v7156 + v6997)
  t816 = (extract<31:0>(v7032) + extract<31:0>(v7025))
  t817 = (v7173 + v7089)
  t818 = (v7182 - v7164)
  t819 = extract<63:56>(v7218)
  t820 = extract<55:48>(v7218)
  t821 = extract<47:40>(v7218)
  t822 = extract<39:32>(v7218)
  t823 = extract<31:24>(v7218)
  t824 = extract<23:16>(v7218)
  t825 = extract<15:8>(v7218)
  t826 = extract<63:56>(v7278)
  t827 = extract<55:48>(v7278)
  t828 = extract<47:40>(v7278)
  t829 = extract<39:32>(v7278)
  t830 = extract<31:24>(v7278)
  t831 = extract<23:16>(v7278)
  t832 = extract<15:8>(v7278)
  t833 = extract<31:0>(v7301)
  t834 = extract<31:24>(v7301)
  t835 = extract<23:16>(v7301)
  t836 = extract<15:8>(v7301)
  t837 = (v7311 & 0x7fffff)
  t838 = extract<31:0>(v7388)
  t839 = -(v7353)
  t840 = (v7395 + extract<31:0>(v7421))
  t841 = (v7440 & 0x7fffff)
  t842 = (v7440 - v7398)
  t843 = (v7459 - extract<31:0>(v7438))
  t844 = (v7468 & 0x7fffff)
  t845 = extract<31:0>(v7514)
  t846 = -(v7451)
  t847 = (extract<31:0>(v7388) + extract<31:0>(v7421))
  t848 = (v7548 & 0x7fffff)
  t849 = (extract<31:0>(v7571) & extract<31:0>(v7421))
  t850 = (v7573 | extract<31:0>(v7546))
  t851 = (v7479 - v7451)
  t852 = (v7398 + extract<31:0>(v7438))
  t853 = -(v7623)
  t854 = (v7632 & 0x7fffff)
  t855 = (extract<31:0>(v7655) & extract<31:0>(v7438))
  t856 = (v7657 | extract<31:0>(v7621))
  t857 = (v7665 + v7523)
  t858 = (v7682 + v7581)
  t859 = (v7691 - v7673)
  t860 = extract<63:56>(v7754)
  t861 = extract<55:48>(v7754)
  t862 = extract<47:40>(v7754)
  t863 = extract<39:32>(v7754)
  t864 = extract<31:24>(v7754)
  t865 = extract<23:16>(v7754)
  t866 = extract<15:8>(v7754)
  t867 = (v7311 & 0x1ffffff)
  t868 = extract<31:0>(v7822)
  t869 = -(v7799)
  t870 = (v7849 + extract<31:0>(v7875))
  t871 = (v7896 & 0x1ffffff)
  t872 = (v7896 - v7852)
  t873 = (v7915 - extract<31:0>(v7894))
  t874 = (v7924 & 0x1ffffff)
  t875 = extract<63:56>(v7957)
  t876 = extract<55:48>(v7957)
  t877 = extract<47:40>(v7957)
  t878 = extract<39:32>(v7957)
  t879 = extract<31:24>(v7957)
  t880 = extract<23:16>(v7957)
  t881 = extract<15:8>(v7957)
  t882 = extract<31:0>(v7957)
  t883 = -(v7907)
  t884 = (extract<31:0>(v7822) + extract<31:0>(v7875))
  t885 = (v8037 & 0x1ffffff)
  t886 = (extract<31:0>(v8060) & extract<31:0>(v7875))
  t887 = (v8062 | extract<31:0>(v8018))
  t888 = (v7935 - v7907)
  t889 = extract<63:56>(v8095)
  t890 = extract<55:48>(v8095)
  t891 = extract<47:40>(v8095)
  t892 = extract<39:32>(v8095)
  t893 = extract<31:24>(v8095)
  t894 = extract<23:16>(v8095)
  t895 = extract<15:8>(v8095)
  t896 = extract<63:56>(v8108)
  t897 = extract<55:48>(v8108)
  t898 = extract<47:40>(v8108)
  t899 = extract<39:32>(v8108)
  t900 = extract<31:24>(v8108)
  t901 = extract<23:16>(v8108)
  t902 = extract<15:8>(v8108)
  t903 = extract<63:56>(v8121)
  t904 = extract<55:48>(v8121)
  t905 = extract<47:40>(v8121)
  t906 = extract<39:32>(v8121)
  t907 = extract<31:24>(v8121)
  t908 = extract<23:16>(v8121)
  t909 = extract<15:8>(v8121)
  t910 = (v7852 + extract<31:0>(v7894))
  t911 = -(v8138)
  t912 = (v8147 & 0x1ffffff)
  t913 = (extract<31:0>(v8170) & extract<31:0>(v7894))
  t914 = (v8172 | extract<31:0>(v8136))
  t915 = (v8180 + v7995)
  t916 = (v8199 + v8070)
  t917 = (v8208 - v8188)
  t918 = extract<63:56>(v8305)
  t919 = extract<55:48>(v8305)
  t920 = extract<47:40>(v8305)
  t921 = extract<39:32>(v8305)
  t922 = extract<31:24>(v8305)
  t923 = extract<23:16>(v8305)
  t924 = extract<15:8>(v8305)
  t925 = extract<63:56>(v8366)
  t926 = extract<55:48>(v8366)
  t927 = extract<47:40>(v8366)
  t928 = extract<39:32>(v8366)
  t929 = extract<31:24>(v8366)
  t930 = extract<23:16>(v8366)
  t931 = extract<15:8>(v8366)
  t932 = extract<63:56>(v8389)
  t933 = extract<55:48>(v8389)
  t934 = extract<47:40>(v8389)
  t935 = extract<39:32>(v8389)
  t936 = extract<31:24>(v8389)
  t937 = extract<23:16>(v8389)
  t938 = extract<15:8>(v8389)
  t939 = extract<63:56>(v8414)
  t940 = extract<55:48>(v8414)
  t941 = extract<47:40>(v8414)
  t942 = extract<39:32>(v8414)
  t943 = extract<31:24>(v8414)
  t944 = extract<23:16>(v8414)
  t945 = extract<15:8>(v8414)
  t946 = extract<63:56>(v8437)
  t947 = extract<55:48>(v8437)
  t948 = extract<47:40>(v8437)
  t949 = extract<39:32>(v8437)
  t950 = extract<31:24>(v8437)
  t951 = extract<23:16>(v8437)
  t952 = extract<15:8>(v8437)
  t953 = extract<63:56>(v8544)
  t954 = extract<55:48>(v8544)
  t955 = extract<47:40>(v8544)
  t956 = extract<39:32>(v8544)
  t957 = extract<31:24>(v8544)
  t958 = extract<23:16>(v8544)
  t959 = extract<15:8>(v8544)
  t960 = extract<63:56>(v8567)
  t961 = extract<55:48>(v8567)
  t962 = extract<47:40>(v8567)
  t963 = extract<39:32>(v8567)
  t964 = extract<31:24>(v8567)
  t965 = extract<23:16>(v8567)
  t966 = extract<15:8>(v8567)
  t967 = extract<63:56>(v8624)
  t968 = extract<55:48>(v8624)
  t969 = extract<47:40>(v8624)
  t970 = extract<39:32>(v8624)
  t971 = extract<31:24>(v8624)
  t972 = extract<23:16>(v8624)
  t973 = extract<15:8>(v8624)
  t974 = extract<63:56>(v8794)
  t975 = extract<55:48>(v8794)
  t976 = extract<47:40>(v8794)
  t977 = extract<39:32>(v8794)
  t978 = extract<31:24>(v8794)
  t979 = extract<23:16>(v8794)
  t980 = extract<15:8>(v8794)
  t981 = extract<63:56>(v8964)
  t982 = extract<55:48>(v8964)
  t983 = extract<47:40>(v8964)
  t984 = extract<39:32>(v8964)
  t985 = extract<31:24>(v8964)
  t986 = extract<23:16>(v8964)
  t987 = extract<15:8>(v8964)
  t988 = extract<63:56>(v9043)
  t989 = extract<55:48>(v9043)
  t990 = extract<47:40>(v9043)
  t991 = extract<39:32>(v9043)
  t992 = extract<31:24>(v9043)
  t993 = extract<23:16>(v9043)
  t994 = extract<15:8>(v9043)
  t995 = extract<63:56>(v9072)
  t996 = extract<55:48>(v9072)
  t997 = extract<47:40>(v9072)
  t998 = extract<39:32>(v9072)
  t999 = extract<31:24>(v9072)
  t1000 = extract<23:16>(v9072)
  t1001 = extract<15:8>(v9072)
  t1002 = extract<63:56>(v9269)
  t1003 = extract<55:48>(v9269)
  t1004 = extract<47:40>(v9269)
  t1005 = extract<39:32>(v9269)
  t1006 = extract<31:24>(v9269)
  t1007 = extract<23:16>(v9269)
  t1008 = extract<15:8>(v9269)
  t1009 = extract<63:56>(v9277)
  t1010 = extract<55:48>(v9277)
  t1011 = extract<47:40>(v9277)
  t1012 = extract<39:32>(v9277)
  t1013 = extract<31:24>(v9277)
  t1014 = extract<23:16>(v9277)
  t1015 = extract<15:8>(v9277)
  t1016 = extract<63:56>(v9309)
  t1017 = extract<55:48>(v9309)
  t1018 = extract<47:40>(v9309)
  t1019 = extract<39:32>(v9309)
  t1020 = extract<31:24>(v9309)
  t1021 = extract<23:16>(v9309)
  t1022 = extract<15:8>(v9309)
  t1023 = extract<63:56>(v9307)
  t1024 = extract<55:48>(v9307)
  t1025 = extract<47:40>(v9307)
  t1026 = extract<39:32>(v9307)
  t1027 = extract<31:24>(v9307)
  t1028 = extract<23:16>(v9307)
  t1029 = extract<15:8>(v9307)
  t1030 = extract<7:0>(v9455)
  t1031 = (0x2 * extract<7:0>(v9455))
  t1032 = (0x3 * extract<7:0>(v9455))
  t1033 = (0x4 * extract<7:0>(v9455))
  t1034 = (0x5 * extract<7:0>(v9455))
  t1035 = (0x6 * extract<7:0>(v9455))
  t1036 = (0x7 * extract<7:0>(v9455))
  t1037 = (0x8 * extract<7:0>(v9455))
  t1038 = (0x9 * extract<7:0>(v9455))
  t1039 = (0xa * extract<7:0>(v9455))
  t1040 = (0xb * extract<7:0>(v9455))
  t1041 = (0xc * extract<7:0>(v9455))
  t1042 = (0xd * extract<7:0>(v9455))
  t1043 = (0xe * extract<7:0>(v9455))
  t1044 = (0xf * extract<7:0>(v9455))
  t1045 = (0x10 * extract<7:0>(v9455))
  t1046 = (0x11 * extract<7:0>(v9455))
  t1047 = (0x12 * extract<7:0>(v9455))
  t1048 = (0x13 * extract<7:0>(v9455))
  t1049 = (0x14 * extract<7:0>(v9455))
  t1050 = (0x15 * extract<7:0>(v9455))
  t1051 = (0x16 * extract<7:0>(v9455))
  t1052 = (0x17 * extract<7:0>(v9455))
  t1053 = (0x18 * extract<7:0>(v9455))
  t1054 = (0x19 * extract<7:0>(v9455))
  t1055 = (0x1a * extract<7:0>(v9455))
  t1056 = (0x1b * extract<7:0>(v9455))
  t1057 = (0x1c * extract<7:0>(v9455))
  t1058 = (0x1d * extract<7:0>(v9455))
  t1059 = (0x1e * extract<7:0>(v9455))
  t1060 = (0x1f * extract<7:0>(v9455))
  t1061 = (0x20 * extract<7:0>(v9455))
  t1062 = (0x21 * extract<7:0>(v9455))
  t1063 = (0x22 * extract<7:0>(v9455))
  t1064 = (0x23 * extract<7:0>(v9455))
  t1065 = (0x24 * extract<7:0>(v9455))
  t1066 = (0x25 * extract<7:0>(v9455))
  t1067 = (0x26 * extract<7:0>(v9455))
  t1068 = (0x27 * extract<7:0>(v9455))
  t1069 = (0x28 * extract<7:0>(v9455))
  t1070 = (0x29 * extract<7:0>(v9455))
  t1071 = (0x2a * extract<7:0>(v9455))
  t1072 = (0x2b * extract<7:0>(v9455))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b52158: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e03e64: mov rbp, rsp
    rbp = v2770;

    // 0x140e03e6e: mov r13, r12
    r13 = v2673;

    // 0x140e03e71: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e03e80: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140e03eb7: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140e03ede: mov rcx, rax
    rcx = v2893;

    // 0x140e03ef1: lea rcx, [rdi + 3]
    rcx = t1;

    // 0x140e03ef5: shr rcx, 0x3f
    rcx = t2;

    // 0x140e03ef9: mov rsi, rdi
    rsi = v2869;

    // 0x140e03efc: mov rax, rdi
    rax = v2869;

    // 0x140e03eff: shr rsi, 0x3f
    rsi = t3;

    // 0x140e03f03: mov r12d, esi
    r12 = t4;

    // 0x140e03f06: xor r12b, r8b
    r12 = t5;

    // 0x140e03f09: mov edi, esi
    rdi = t6;

    // 0x140e03f0b: xor dil, cl
    rdi = t7;

    // 0x140e03f0e: and dil, r12b
    rdi = t8;

    // 0x140e03f11: xor dil, cl
    rdi = t9;

    // 0x140e03f1e: mov r10, rax
    r10 = v2943;

    // 0x140e03f21: xor r10, r9
    r10 = t10;

    // 0x140e03f24: imul r10, r9
    r10 = t11;

    // 0x140e03f28: mov rcx, r10
    rcx = v2997;

    // 0x140e03f2b: shr rcx, 0x3c
    rcx = t12;

    // 0x140e03f2f: mov r8, r10
    r8 = v2997;

    // 0x140e03f32: shr r8, 0x20
    r8 = t13;

    // 0x140e03f36: shr r8, cl
    r8 = t14;

    // 0x140e03f43: mov r14, rax
    r14 = v2943;

    // 0x140e03f46: xor r14, r11
    r14 = t15;

    // 0x140e03f49: imul r14, r11
    r14 = t16;

    // 0x140e03f4d: mov rcx, r14
    rcx = v3037;

    // 0x140e03f50: shr rcx, 0x3c
    rcx = t17;

    // 0x140e03f54: mov r15, r14
    r15 = v3037;

    // 0x140e03f57: shr r15, 0x20
    r15 = t18;

    // 0x140e03f5b: shr r15, cl
    r15 = t19;

    // 0x140e03f5e: xor r8, r10
    r8 = t20;

    // 0x140e03f61: imul r8, r9
    r8 = t21;

    // 0x140e03f65: xor r15, r14
    r15 = t22;

    // 0x140e03f68: imul r15, r11
    r15 = t23;

    // 0x140e03f6c: xor r15, r8
    r15 = t24;

    // 0x140e03f79: xor r9, r15
    r9 = t25;

    // 0x140e03f8d: mov r11, rax
    r11 = v2943;

    // 0x140e03f90: xor r11, r10
    r11 = t26;

    // 0x140e03f93: imul r11, r10
    r11 = t27;

    // 0x140e03f97: mov rcx, r11
    rcx = v3126;

    // 0x140e03f9a: shr rcx, 0x3c
    rcx = t28;

    // 0x140e03f9e: mov r14, r11
    r14 = v3126;

    // 0x140e03fa1: shr r14, 0x20
    r14 = t29;

    // 0x140e03fa5: shr r14, cl
    r14 = t30;

    // 0x140e03fa8: xor r14, r11
    r14 = t31;

    // 0x140e03fab: imul r14, r10
    r14 = t32;

    // 0x140e03faf: xor r14, r8
    r14 = t33;

    // 0x140e03fbc: xor r10, r14
    r10 = t34;

    // 0x140e03fc9: xor rax, r11
    rax = t35;

    // 0x140e03fcc: imul rax, r11
    rax = t36;

    // 0x140e03fd0: mov rcx, rax
    rcx = v3191;

    // 0x140e03fd3: shr rcx, 0x3c
    rcx = t37;

    // 0x140e03fd7: mov r15, rax
    r15 = v3191;

    // 0x140e03fda: shr r15, 0x20
    r15 = t38;

    // 0x140e03fde: shr r15, cl
    r15 = t39;

    // 0x140e03fe1: or r10, r9
    r10 = t40;

    // 0x140e03fe4: xor r15, rax
    r15 = t41;

    // 0x140e03fe7: imul r15, r11
    r15 = t42;

    // 0x140e03feb: xor r15, r8
    r15 = t43;

    // 0x140e03ff8: xor rcx, r15
    rcx = t44;

    // 0x140e03ffb: or rcx, r10
    rcx = t45;

    // 0x140e03ffe: setne cl
    rcx = t46;

    // 0x140e04008: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2794;

    // 0x140e04015: mov r14, r8
    r14 = v3267;

    // 0x140e04029: not dil
    rdi = t47;

    // 0x140e0402c: and cl, dil
    rcx = t48;

    // 0x140e0402f: xor sil, cl
    rsi = t49;

    // 0x140e04032: and sil, r12b
    rsi = t50;

    // 0x140e04035: xor sil, cl
    rsi = t51;

    // 0x140e04038: movzx eax, sil
    rax = t52;

    // 0x140e04040: imul rbx, rax
    rbx = t53;

    // 0x140e04044: add r8, rbx
    r8 = t54;

    // 0x140e04047: imul r8, qword ptr [rbp - 0x30]
    r8 = v3355;

    // 0x140e0404c: mov rbx, r8
    rbx = v3363;

    // 0x140e0405f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x140e04069: mov r15, rcx
    r15 = v3399;

    // 0x140e0407d: mov rcx, qword ptr [rbp - 8]
    rcx = v2893;

    // 0x140e04091: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x140e040a2: mov r8, rcx
    r8 = v3443;

    // 0x140e040a5: mov r10, rcx
    r10 = v3443;

    // 0x140e040a8: xor r8, rdi
    r8 = v3445;

    // 0x140e040af: mov rcx, r8
    rcx = v3458;

    // 0x140e040b6: mov rdx, r8
    rdx = v3458;

    // 0x140e040cd: mov r9, r10
    r9 = v3449;

    // 0x140e040d0: xor r9, r8
    r9 = v3494;

    // 0x140e040d7: mov rcx, r9
    rcx = v3505;

    // 0x140e040de: mov r11, r9
    r11 = v3505;

    // 0x140e04120: mov rdi, r10
    rdi = v3449;

    // 0x140e04123: xor rdi, rdx
    rdi = v3584;

    // 0x140e0412a: mov rcx, rdi
    rcx = v3606;

    // 0x140e04131: mov r8, rdi
    r8 = v3606;

    // 0x140e04165: mov r8, r10
    r8 = v3449;

    // 0x140e04168: xor r8, rdi
    r8 = v3683;

    // 0x140e0416f: mov rcx, r8
    rcx = v3694;

    // 0x140e04176: mov r9, r8
    r9 = v3694;

    // 0x140e041b4: imul rsi, rcx
    rsi = v3435;

    // 0x140e041be: sub rax, rbx
    rax = t55;

    // 0x140e041c8: mov rbx, qword ptr [r13 + 0x158]
    rbx = v2059;

    // 0x140e041d9: mov rdi, rbx
    rdi = v3830;

    // 0x140e041dc: xor rdi, rsi
    rdi = t56;

    // 0x140e041df: imul rdi, rsi
    rdi = t57;

    // 0x140e041e3: mov rcx, rdi
    rcx = v3843;

    // 0x140e041e6: shr rcx, 0x3c
    rcx = t58;

    // 0x140e041ea: mov r10, rdi
    r10 = v3843;

    // 0x140e041ed: shr r10, 0x20
    r10 = t59;

    // 0x140e041f1: shr r10, cl
    r10 = t60;

    // 0x140e041fe: add rcx, rax
    rcx = t61;

    // 0x140e04201: mov r9, rcx
    r9 = v3874;

    // 0x140e04204: xor r10, rdi
    r10 = t62;

    // 0x140e04207: imul r10, rsi
    r10 = t63;

    // 0x140e04215: mov rsi, rbx
    rsi = v3830;

    // 0x140e04218: xor rsi, rax
    rsi = t64;

    // 0x140e0421b: imul rsi, rax
    rsi = t65;

    // 0x140e0421f: mov rcx, rsi
    rcx = v3906;

    // 0x140e04222: shr rcx, 0x3c
    rcx = t66;

    // 0x140e04226: mov rdi, rsi
    rdi = v3906;

    // 0x140e04229: shr rdi, 0x20
    rdi = t67;

    // 0x140e0422d: shr rdi, cl
    rdi = t68;

    // 0x140e04230: xor rdi, rsi
    rdi = t69;

    // 0x140e04233: imul rdi, rax
    rdi = t70;

    // 0x140e0423f: xor rdi, r10
    rdi = t71;

    // 0x140e0424e: xor rax, rdi
    rax = t72;

    // 0x140e04255: setne cl
    rcx = t73;

    // 0x140e04269: mov rsi, rbx
    rsi = v3830;

    // 0x140e0426c: xor rsi, rax
    rsi = t74;

    // 0x140e0426f: imul rsi, rax
    rsi = t75;

    // 0x140e04273: mov rcx, rsi
    rcx = v4019;

    // 0x140e04276: shr rcx, 0x3c
    rcx = t76;

    // 0x140e0427a: mov rdi, rsi
    rdi = v4019;

    // 0x140e0427d: shr rdi, 0x20
    rdi = t77;

    // 0x140e04281: shr rdi, cl
    rdi = t78;

    // 0x140e04284: xor rdi, rsi
    rdi = t79;

    // 0x140e04287: imul rdi, rax
    rdi = t80;

    // 0x140e0428b: xor rdi, r10
    rdi = t81;

    // 0x140e042a2: xor rax, rdi
    rax = t82;

    // 0x140e042a9: setne r12b
    r12 = t83;

    // 0x140e042b7: mov rdi, rbx
    rdi = v3830;

    // 0x140e042ba: xor rdi, rsi
    rdi = t84;

    // 0x140e042bd: imul rdi, rsi
    rdi = t85;

    // 0x140e042c1: mov rcx, rdi
    rcx = v4117;

    // 0x140e042c4: shr rcx, 0x3c
    rcx = t86;

    // 0x140e042c8: mov r9, rdi
    r9 = v4117;

    // 0x140e042cb: shr r9, 0x20
    r9 = t87;

    // 0x140e042cf: shr r9, cl
    r9 = t88;

    // 0x140e042d2: xor r9, rdi
    r9 = t89;

    // 0x140e042d5: imul r9, rsi
    r9 = t90;

    // 0x140e042d9: xor r9, r10
    r9 = t91;

    // 0x140e042ee: sete al
    rax = t92;

    // 0x140e042f5: setne r11b
    r11 = t93;

    // 0x140e042f9: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x140e04307: mov rdi, rax
    rdi = v4203;

    // 0x140e0430a: xor rdi, r14
    rdi = t94;

    // 0x140e0430d: imul rdi, r14
    rdi = t95;

    // 0x140e04311: mov rcx, rdi
    rcx = v4216;

    // 0x140e04314: shr rcx, 0x3c
    rcx = t96;

    // 0x140e04318: mov rsi, rdi
    rsi = v4216;

    // 0x140e0431b: shr rsi, 0x20
    rsi = t97;

    // 0x140e0431f: shr rsi, cl
    rsi = t98;

    // 0x140e04322: xor rsi, rdi
    rsi = t99;

    // 0x140e0432f: mov rdi, rax
    rdi = v4203;

    // 0x140e04332: xor rdi, r13
    rdi = t100;

    // 0x140e04335: imul rdi, r13
    rdi = t101;

    // 0x140e04339: mov rcx, rdi
    rcx = v4263;

    // 0x140e0433c: shr rcx, 0x3c
    rcx = t102;

    // 0x140e04340: mov r15, rdi
    r15 = v4263;

    // 0x140e04343: shr r15, 0x20
    r15 = t103;

    // 0x140e04347: shr r15, cl
    r15 = t104;

    // 0x140e0434a: imul rsi, r14
    rsi = t105;

    // 0x140e0434e: xor r15, rdi
    r15 = t106;

    // 0x140e04351: imul r15, r13
    r15 = t107;

    // 0x140e04355: xor rsi, r15
    rsi = t108;

    // 0x140e04362: mov r14, rax
    r14 = v4203;

    // 0x140e0436c: xor r14, rdi
    r14 = t109;

    // 0x140e0436f: imul r14, rdi
    r14 = t110;

    // 0x140e04373: mov rcx, r14
    rcx = v4336;

    // 0x140e04376: shr rcx, 0x3c
    rcx = t111;

    // 0x140e0437a: mov r13, r14
    r13 = v4336;

    // 0x140e0437d: shr r13, 0x20
    r13 = t112;

    // 0x140e04381: shr r13, cl
    r13 = t113;

    // 0x140e0438e: xor rcx, rsi
    rcx = t114;

    // 0x140e04391: xor r13, r14
    r13 = t115;

    // 0x140e04394: imul r13, rdi
    r13 = t116;

    // 0x140e04398: xor r13, r15
    r13 = t117;

    // 0x140e043a5: xor rsi, r13
    rsi = t118;

    // 0x140e043a8: or rsi, rcx
    rsi = t119;

    // 0x140e043b5: mov r14, rax
    r14 = v4203;

    // 0x140e043b8: xor r14, rdi
    r14 = t120;

    // 0x140e043bb: imul r14, rdi
    r14 = t121;

    // 0x140e043bf: mov rcx, r14
    rcx = v4419;

    // 0x140e043c2: shr rcx, 0x3c
    rcx = t122;

    // 0x140e043c6: mov r13, r14
    r13 = v4419;

    // 0x140e043c9: shr r13, 0x20
    r13 = t123;

    // 0x140e043cd: shr r13, cl
    r13 = t124;

    // 0x140e043d0: xor r13, r14
    r13 = t125;

    // 0x140e043d3: imul r13, rdi
    r13 = t126;

    // 0x140e043d7: xor r13, r15
    r13 = t127;

    // 0x140e043e4: xor rcx, r13
    rcx = t128;

    // 0x140e043ea: or rcx, rsi
    rcx = t129;

    // 0x140e043ed: sete r10b
    r10 = t130;

    // 0x140e043fb: mov rdi, rbx
    rdi = v3830;

    // 0x140e043fe: xor rdi, rsi
    rdi = t131;

    // 0x140e04401: imul rdi, rsi
    rdi = t132;

    // 0x140e04405: mov rcx, rdi
    rcx = v4502;

    // 0x140e04408: shr rcx, 0x3c
    rcx = t133;

    // 0x140e0440c: mov r14, rdi
    r14 = v4502;

    // 0x140e0440f: shr r14, 0x20
    r14 = t134;

    // 0x140e04413: shr r14, cl
    r14 = t135;

    // 0x140e04416: xor r14, rdi
    r14 = t136;

    // 0x140e04419: imul r14, rsi
    r14 = t137;

    // 0x140e04427: mov r13, rbx
    r13 = v3830;

    // 0x140e0442a: mov rsi, rbx
    rsi = v3830;

    // 0x140e0442d: xor r13, rdi
    r13 = t138;

    // 0x140e04430: imul r13, rdi
    r13 = t139;

    // 0x140e04434: mov rcx, r13
    rcx = v4555;

    // 0x140e04437: shr rcx, 0x3c
    rcx = t140;

    // 0x140e0443b: mov r9, r13
    r9 = v4555;

    // 0x140e0443e: shr r9, 0x20
    r9 = t141;

    // 0x140e04442: shr r9, cl
    r9 = t142;

    // 0x140e04445: xor r9, r13
    r9 = t143;

    // 0x140e04448: imul r9, rdi
    r9 = t144;

    // 0x140e0444c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2856;

    // 0x140e04450: and r10d, r8d
    r10 = t145;

    // 0x140e0445a: xor r14, r9
    r14 = t146;

    // 0x140e0446c: sete bl
    rbx = t147;

    // 0x140e0447f: mov r13, rsi
    r13 = v4546;

    // 0x140e04482: mov rax, rsi
    rax = v4546;

    // 0x140e0448c: xor r13, rdi
    r13 = t148;

    // 0x140e0448f: imul r13, rdi
    r13 = t149;

    // 0x140e04493: mov rcx, r13
    rcx = v4673;

    // 0x140e04496: shr rcx, 0x3c
    rcx = t150;

    // 0x140e0449a: mov r14, r13
    r14 = v4673;

    // 0x140e0449d: shr r14, 0x20
    r14 = t151;

    // 0x140e044a1: shr r14, cl
    r14 = t152;

    // 0x140e044a4: xor r14, r13
    r14 = t153;

    // 0x140e044a7: imul r14, rdi
    r14 = t154;

    // 0x140e044ab: xor r14, r9
    r14 = t155;

    // 0x140e044c5: sete r13b
    r13 = t156;

    // 0x140e044d3: xor rax, rdi
    rax = t157;

    // 0x140e044d6: imul rax, rdi
    rax = t158;

    // 0x140e044da: mov rcx, rax
    rcx = v4759;

    // 0x140e044dd: shr rcx, 0x3c
    rcx = t159;

    // 0x140e044e1: mov r14, rax
    r14 = v4759;

    // 0x140e044e4: shr r14, 0x20
    r14 = t160;

    // 0x140e044e8: shr r14, cl
    r14 = t161;

    // 0x140e044eb: xor r14, rax
    r14 = t162;

    // 0x140e044ee: imul r14, rdi
    r14 = t163;

    // 0x140e044f2: xor r14, r9
    r14 = t164;

    // 0x140e04504: sete cl
    rcx = t165;

    // 0x140e0450a: mov rax, qword ptr [rbp - 0x98]
    rax = v3995;

    // 0x140e04511: or rax, r11
    rax = t166;

    // 0x140e04514: or r12, rax
    r12 = t167;

    // 0x140e04517: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3399;

    // 0x140e0451d: and ecx, r13d
    rcx = t168;

    // 0x140e0452c: or rdx, r12
    rdx = v4841;

    // 0x140e0452f: or rdx, rcx
    rdx = v4895;

    // 0x140e0453a: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x140e04541: or eax, r10d
    rax = t169;

    // 0x140e04544: or rax, rdx
    rax = t170;

    // 0x140e04547: mov r10, qword ptr [rbp - 0x28]
    r10 = v3338;

    // 0x140e0454b: mov ecx, r10d
    rcx = t52;

    // 0x140e0454e: and ecx, r8d
    rcx = t171;

    // 0x140e04551: mov rbx, r8
    rbx = v4595;

    // 0x140e04554: or rax, rcx
    rax = t172;

    // 0x140e04561: imul rcx, rax
    rcx = t173;

    // 0x140e0456f: mul rdx
    rax = t174;
    rdx = t175;

    // 0x140e04572: add rdx, rcx
    rdx = t176;

    // 0x140e0457f: add rax, rcx
    rax = t177;

    // 0x140e04593: adc rax, rdx
    rax = t178;

    // 0x140e045aa: mov rsi, qword ptr [rbp - 8]
    rsi = v2893;

    // 0x140e045ae: mov rax, rsi
    rax = v5037;

    // 0x140e045c1: mov r8, qword ptr [rbp - 0x50]
    r8 = v3267;

    // 0x140e045d5: imul rdx, r10
    rdx = t179;

    // 0x140e045d9: add rax, rdx
    rax = t180;

    // 0x140e045fc: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3773;

    // 0x140e04603: imul rdx, rsi
    rdx = v5110;

    // 0x140e04611: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3363;

    // 0x140e04615: add rdi, rdx
    rdi = t181;

    // 0x140e0461c: imul rax, rbx
    rax = v5083;

    // 0x140e04620: add rdx, rax
    rdx = t182;

    // 0x140e04627: sub rcx, rax
    rcx = t183;

    // 0x140e04634: add r11, rcx
    r11 = t184;

    // 0x140e04641: mov rdx, r9
    rdx = v4920;

    // 0x140e04647: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2792;

    // 0x140e0464e: mov r9, qword ptr [r14 + 0xa8]
    r9 = v2315;

    // 0x140e0465f: mov rcx, rax
    rcx = v5221;

    // 0x140e0468f: imul r8, r10
    r8 = t185;

    // 0x140e04693: add rcx, r8
    rcx = t186;

    // 0x140e046b3: imul r8, rsi
    r8 = v5307;

    // 0x140e046bd: imul rcx, rbx
    rcx = v5280;

    // 0x140e046c1: sub rdi, rcx
    rdi = t187;

    // 0x140e046ce: add r8, rdi
    r8 = t188;

    // 0x140e046d4: add r12, rcx
    r12 = t189;

    // 0x140e046d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3399;

    // 0x140e046df: add r12, r8
    r12 = v5365;

    // 0x140e046f3: mov r12, rdx
    r12 = v5206;

    // 0x140e04716: imul rdi, rbx
    rdi = v5428;

    // 0x140e0471a: mov r9, rbx
    r9 = v4956;

    // 0x140e04758: mov rbx, rsi
    rbx = v5373;

    // 0x140e0475b: add rcx, r8
    rcx = v5495;

    // 0x140e0476f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4546;

    // 0x140e04776: mov rdi, r10
    rdi = v5530;

    // 0x140e04779: xor rdi, rax
    rdi = t190;

    // 0x140e0477c: imul rdi, rax
    rdi = t191;

    // 0x140e04780: mov rcx, rdi
    rcx = v5541;

    // 0x140e04783: shr rcx, 0x3c
    rcx = t192;

    // 0x140e04787: mov r8, rdi
    r8 = v5541;

    // 0x140e0478a: shr r8, 0x20
    r8 = t193;

    // 0x140e0478e: shr r8, cl
    r8 = t194;

    // 0x140e04791: xor r8, rdi
    r8 = t195;

    // 0x140e04794: imul r8, rax
    r8 = t196;

    // 0x140e04798: xor r8, qword ptr [rbp - 0x88]
    r8 = t197;

    // 0x140e0479f: mov rcx, r8
    rcx = v5581;

    // 0x140e047d1: add r8, rcx
    r8 = t198;

    // 0x140e047d6: mov rax, qword ptr [rbp - 0x58]
    rax = v4086;

    // 0x140e047da: or rax, qword ptr [rbp - 0x60]
    rax = t199;

    // 0x140e047de: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x140e047e5: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140e047e9: mov rsi, qword ptr [r14 + 0x30]
    rsi = v2050;

    // 0x140e047f1: mov rsi, qword ptr [r14 + 0x88]
    rsi = v2058;

    // 0x140e047fc: mov rsi, qword ptr [r14 + 0xe8]
    rsi = v2051;

    // 0x140e04807: mov rsi, qword ptr [r14 + 0x150]
    rsi = v2403;

    // 0x140e04823: mov r11, qword ptr [r14 + 0x170]
    r11 = v2049;

    // 0x140e0482e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3946;

    // 0x140e04832: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5144;

    // 0x140e0483e: sete cl
    rcx = t200;

    // 0x140e04841: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4188;

    // 0x140e04845: and edi, ecx
    rdi = t201;

    // 0x140e04855: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4203;

    // 0x140e0485c: xor rsi, rdx
    rsi = t202;

    // 0x140e0485f: imul rsi, rdx
    rsi = t203;

    // 0x140e04863: mov rcx, rsi
    rcx = v5803;

    // 0x140e04866: shr rcx, 0x3c
    rcx = t204;

    // 0x140e0486a: mov r11, rsi
    r11 = v5803;

    // 0x140e0486d: shr r11, 0x20
    r11 = t205;

    // 0x140e04871: shr r11, cl
    r11 = t206;

    // 0x140e04874: xor r11, rsi
    r11 = t207;

    // 0x140e04877: imul r11, rdx
    r11 = t208;

    // 0x140e0487b: xor r11, r15
    r11 = t209;

    // 0x140e04885: imul r8, rdi
    r8 = t210;

    // 0x140e04889: mov rcx, r9
    rcx = v5440;

    // 0x140e0488c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3338;

    // 0x140e04890: and r9b, cl
    r9 = t211;

    // 0x140e048a6: sub rcx, r8
    rcx = t212;

    // 0x140e048a9: imul rcx, rdx
    rcx = v5898;

    // 0x140e048ad: add rcx, r8
    rcx = t213;

    // 0x140e048b0: mov rdi, r11
    rdi = v5843;

    // 0x140e048b3: sub rdi, rcx
    rdi = t214;

    // 0x140e048c0: add rdx, rdi
    rdx = t215;

    // 0x140e048c3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4598;

    // 0x140e048ca: imul rdx, r14
    rdx = t216;

    // 0x140e048ce: add rdx, rcx
    rdx = t217;

    // 0x140e048d1: movzx ecx, r9b
    rcx = t218;

    // 0x140e048e6: sub rdi, rdx
    rdi = t219;

    // 0x140e048e9: imul rdi, rcx
    rdi = t220;

    // 0x140e048f7: sub r8, rdx
    r8 = t221;

    // 0x140e048fa: sub r8, rdi
    r8 = t222;

    // 0x140e048fd: and r13b, byte ptr [rbp - 0xb0]
    r13 = t223;

    // 0x140e0490e: mov r15, rcx
    r15 = v6015;

    // 0x140e0491b: xor r10, r9
    r10 = t224;

    // 0x140e0491e: imul r10, r9
    r10 = t225;

    // 0x140e04922: mov rcx, r10
    rcx = v6033;

    // 0x140e04925: shr rcx, 0x3c
    rcx = t226;

    // 0x140e04929: mov r11, r10
    r11 = v6033;

    // 0x140e0492c: shr r11, 0x20
    r11 = t227;

    // 0x140e04930: shr r11, cl
    r11 = t228;

    // 0x140e04933: xor r11, r10
    r11 = t229;

    // 0x140e04936: imul r11, r9
    r11 = t230;

    // 0x140e0493a: xor r11, qword ptr [rbp - 0xb8]
    r11 = t231;

    // 0x140e04951: sub r11, rdx
    r11 = t232;

    // 0x140e04954: sub r11, rdi
    r11 = t233;

    // 0x140e04957: sub r11, r8
    r11 = v6114;

    // 0x140e04964: add rsi, r11
    rsi = t234;

    // 0x140e04967: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3773;

    // 0x140e0497b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3449;

    // 0x140e04982: xor r10, r9
    r10 = v6149;

    // 0x140e04989: mov rcx, r10
    rcx = v6160;

    // 0x140e04990: mov r13, r10
    r13 = v6160;

    // 0x140e049b4: mov rcx, r13
    rcx = v6200;

    // 0x140e049b7: sub rcx, rdx
    rcx = t235;

    // 0x140e049ba: sub rcx, rdi
    rcx = t236;

    // 0x140e049bd: sub rcx, r8
    rcx = v6243;

    // 0x140e049c0: sub rcx, rsi
    rcx = v6251;

    // 0x140e049cd: add r9, rcx
    r9 = t237;

    // 0x140e049d0: add rdx, qword ptr [rbp - 0x60]
    rdx = t238;

    // 0x140e049d4: add rdx, rdi
    rdx = t239;

    // 0x140e049d7: add rdx, r8
    rdx = v6285;

    // 0x140e049da: add rdx, rsi
    rdx = v6293;

    // 0x140e049e7: add rcx, rdx
    rcx = t240;

    // 0x140e049f5: add rcx, r9
    rcx = v6311;

    // 0x140e04a0e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2943;

    // 0x140e04a15: and edx, edi
    rdx = t241;

    // 0x140e04a17: sub rax, rdx
    rax = t242;

    // 0x140e04a23: mov r10, qword ptr [rbp - 0x10]
    r10 = v5756;

    // 0x140e04a27: mov rsi, r10
    rsi = v6405;

    // 0x140e04a2d: mov r8, qword ptr [rbp - 0x70]
    r8 = v5774;

    // 0x140e04a31: mov rcx, r8
    rcx = v6416;

    // 0x140e04a34: imul rcx, rax
    rcx = t243;

    // 0x140e04a38: add rdx, rcx
    rdx = t244;

    // 0x140e04a3b: sub rsi, rdx
    rsi = t245;

    // 0x140e04a3e: mov r9, qword ptr [rbp - 0x78]
    r9 = v5878;

    // 0x140e04a42: imul rsi, r9
    rsi = v6432;

    // 0x140e04a46: add rcx, rsi
    rcx = t246;

    // 0x140e04a49: mov r13, rsi
    r13 = v6442;

    // 0x140e04a4c: sub rax, rcx
    rax = t247;

    // 0x140e04a58: mov rsi, r10
    rsi = v6405;

    // 0x140e04a5e: sub rsi, rdx
    rsi = t245;

    // 0x140e04a61: sub rsi, r13
    rsi = t248;

    // 0x140e04a64: add r13, rdx
    r13 = t249;

    // 0x140e04a67: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5954;

    // 0x140e04a6e: or rdx, r14
    rdx = t250;

    // 0x140e04a71: mov rcx, rdx
    rcx = v6516;

    // 0x140e04a74: mov rbx, rdx
    rbx = v6516;

    // 0x140e04a7b: imul rcx, rax
    rcx = t251;

    // 0x140e04a7f: sub rsi, rcx
    rsi = t252;

    // 0x140e04a82: sub rax, rcx
    rax = t253;

    // 0x140e04a85: add r13, rcx
    r13 = t254;

    // 0x140e04a8d: sub rax, rsi
    rax = v6550;

    // 0x140e04a90: add r13, rsi
    r13 = v6558;

    // 0x140e04a93: or r15, r11
    r15 = v6142;

    // 0x140e04a9e: add r13, rax
    r13 = v6578;

    // 0x140e04ab1: shr rdi, cl
    rdi = t255;

    // 0x140e04abb: mov rcx, qword ptr [rbp - 8]
    rcx = v5674;

    // 0x140e04abf: sub rcx, rdi
    rcx = t256;

    // 0x140e04ac2: mov rax, r8
    rax = v6416;

    // 0x140e04ac5: imul rax, rcx
    rax = t257;

    // 0x140e04ac9: mov rsi, rcx
    rsi = v6664;

    // 0x140e04acc: lea r10, [rax + rdi]
    r10 = t258;

    // 0x140e04ad0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4546;

    // 0x140e04ad7: mov rcx, rdx
    rcx = v6682;

    // 0x140e04ada: sub rcx, r10
    rcx = t259;

    // 0x140e04add: imul rcx, r9
    rcx = v6686;

    // 0x140e04ae1: add r10, rcx
    r10 = t260;

    // 0x140e04ae4: add rcx, rax
    rcx = t261;

    // 0x140e04ae7: sub rsi, rcx
    rsi = t262;

    // 0x140e04aea: mov rdi, rsi
    rdi = v6714;

    // 0x140e04af1: mov rcx, rdx
    rcx = v6682;

    // 0x140e04af4: mov eax, ecx
    rax = t263;

    // 0x140e04af6: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5713;

    // 0x140e04afd: and eax, r14d
    rax = t264;

    // 0x140e04b00: add eax, eax
    rax = t265;

    // 0x140e04b02: lea esi, [rdx + r14]
    rsi = t266;

    // 0x140e04b06: mov r15, rdx
    r15 = v6682;

    // 0x140e04b09: mov r8d, esi
    r8 = t266;

    // 0x140e04b0c: sub esi, eax
    rsi = t267;

    // 0x140e04b0e: mov rax, r14
    rax = v6740;

    // 0x140e04b11: shr rax, 0x18
    rax = t268;

    // 0x140e04b15: shr rcx, 0x18
    rcx = t269;

    // 0x140e04b19: and ecx, eax
    rcx = t270;

    // 0x140e04b1b: imul rbx, rdi
    rbx = t271;

    // 0x140e04b26: add r10, rbx
    r10 = t272;

    // 0x140e04b2e: mov eax, r15d
    rax = t273;

    // 0x140e04b31: and eax, edx
    rax = t274;

    // 0x140e04b33: and r8d, edx
    r8 = t275;

    // 0x140e04b36: and esi, edx
    rsi = t276;

    // 0x140e04b38: mov rdi, r14
    rdi = v6740;

    // 0x140e04b3b: shr rdi, 0x19
    rdi = t277;

    // 0x140e04b3f: mov r13, r15
    r13 = v6762;

    // 0x140e04b42: shr r13, 0x19
    r13 = t278;

    // 0x140e04b46: mov r11d, r13d
    r11 = t279;

    // 0x140e04b49: and r11d, edx
    r11 = t280;

    // 0x140e04b4c: add r13d, edi
    r13 = t281;

    // 0x140e04b54: seta bl
    rbx = t282;

    // 0x140e04b5c: seta dl
    rdx = t283;

    // 0x140e04b5f: add r13d, ebx
    r13 = t284;

    // 0x140e04b62: mov r12d, r13d
    r12 = t284;

    // 0x140e04b65: sub r13d, ecx
    r13 = t285;

    // 0x140e04b68: sub r13d, edx
    r13 = t286;

    // 0x140e04b6b: mov r9d, r13d
    r9 = t286;

    // 0x140e04b6e: shl r13, 0x19
    r13 = t287;

    // 0x140e04b72: or r13, rsi
    r13 = t288;

    // 0x140e04b79: mov rax, r15
    rax = v6762;

    // 0x140e04b7c: shr rax, 0x31
    rax = t289;

    // 0x140e04b80: mov r8, r14
    r8 = v6740;

    // 0x140e04b83: shr r8, 0x31
    r8 = t290;

    // 0x140e04b87: and r8d, eax
    r8 = t291;

    // 0x140e04b8f: and r12d, eax
    r12 = t292;

    // 0x140e04b92: and r9d, eax
    r9 = t293;

    // 0x140e04b95: mov rax, r15
    rax = v6762;

    // 0x140e04b98: shr rax, 0x32
    rax = t294;

    // 0x140e04b9c: shr r14, 0x32
    r14 = t295;

    // 0x140e04ba6: seta r13b
    r13 = t296;

    // 0x140e04baa: add edi, ebx
    rdi = t297;

    // 0x140e04bb5: sete r11b
    r11 = t298;

    // 0x140e04bb9: and r11d, ebx
    r11 = t299;

    // 0x140e04bbc: or r11d, r13d
    r11 = t300;

    // 0x140e04bc4: seta dil
    rdi = t301;

    // 0x140e04bc8: add ecx, edx
    rcx = t302;

    // 0x140e04bca: neg ecx
    rcx = t303;

    // 0x140e04bd4: sete bl
    rbx = t304;

    // 0x140e04bd7: and ebx, edx
    rbx = t305;

    // 0x140e04bd9: or ebx, edi
    rbx = t306;

    // 0x140e04bdb: add ebx, r8d
    rbx = t307;

    // 0x140e04bde: add r14d, eax
    r14 = t308;

    // 0x140e04be1: add r14d, r11d
    r14 = t309;

    // 0x140e04be4: sub r14d, ebx
    r14 = t310;

    // 0x140e04be7: shl r14, 0x32
    r14 = t311;

    // 0x140e04bf5: mov rax, qword ptr [rbp - 0x20]
    rax = v6961;

    // 0x140e04bf9: and rax, rcx
    rax = t312;

    // 0x140e04bfc: or rax, r14
    rax = t313;

    // 0x140e04c03: mov rcx, qword ptr [rbp - 8]
    rcx = v6714;

    // 0x140e04c07: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t314;

    // 0x140e04c0e: sub rax, r10
    rax = t315;

    // 0x140e04c16: add r10, rax
    r10 = v6814;

    // 0x140e04c19: sub rcx, rax
    rcx = v7238;

    // 0x140e04c21: add rcx, r10
    rcx = v7258;

    // 0x140e04c28: mov r15, qword ptr [rbp - 0x10]
    r15 = v5756;

    // 0x140e04c2f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5687;

    // 0x140e04c33: or eax, r11d
    rax = t316;

    // 0x140e04c36: lea r14d, [r15 + r11]
    r14 = t317;

    // 0x140e04c41: mov r10d, r14d
    r10 = t317;

    // 0x140e04c58: and r14d, edi
    r14 = t318;

    // 0x140e04c5e: mov rcx, r15
    rcx = v7297;

    // 0x140e04c69: mov rsi, r11
    rsi = v7301;

    // 0x140e04c6c: shr rsi, 0x17
    rsi = t319;

    // 0x140e04c70: lea edx, [rcx + rsi]
    rdx = t320;

    // 0x140e04c73: or ecx, esi
    rcx = t321;

    // 0x140e04c7b: seta r8b
    r8 = t322;

    // 0x140e04c85: seta r9b
    r9 = t323;

    // 0x140e04c89: add edx, r8d
    rdx = t324;

    // 0x140e04c8c: mov r13d, edx
    r13 = t324;

    // 0x140e04c8f: and r13d, edi
    r13 = t325;

    // 0x140e04c92: sub edx, ecx
    rdx = t326;

    // 0x140e04c94: sub edx, r9d
    rdx = t327;

    // 0x140e04c97: mov r12d, edx
    r12 = t327;

    // 0x140e04c9a: and r12d, edi
    r12 = t328;

    // 0x140e04c9d: shl rdx, 0x17
    rdx = t329;

    // 0x140e04ca1: or rdx, r10
    rdx = v7487;

    // 0x140e04ca4: mov rdi, r15
    rdi = v7297;

    // 0x140e04cab: mov r14, r11
    r14 = v7301;

    // 0x140e04cae: mov r15, r11
    r15 = v7301;

    // 0x140e04cb1: shr r14, 0x2e
    r14 = t330;

    // 0x140e04cb8: or r10d, r14d
    r10 = t331;

    // 0x140e04cc0: seta bl
    rbx = t332;

    // 0x140e04cc3: add esi, r8d
    rsi = t333;

    // 0x140e04cce: sete al
    rax = t334;

    // 0x140e04cd1: and eax, r8d
    rax = t335;

    // 0x140e04cd4: or eax, ebx
    rax = t336;

    // 0x140e04cdb: mov r8, qword ptr [rbp - 0x18]
    r8 = v5167;

    // 0x140e04cdf: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5618;

    // 0x140e04cee: seta sil
    rsi = t337;

    // 0x140e04cf2: add ecx, r9d
    rcx = t338;

    // 0x140e04cf5: neg ecx
    rcx = t339;

    // 0x140e04cff: sete bl
    rbx = t340;

    // 0x140e04d02: and ebx, r9d
    rbx = t341;

    // 0x140e04d05: or ebx, esi
    rbx = t342;

    // 0x140e04d07: add ebx, r10d
    rbx = t343;

    // 0x140e04d0a: add edi, r14d
    rdi = t344;

    // 0x140e04d0d: add edi, eax
    rdi = t345;

    // 0x140e04d0f: sub edi, ebx
    rdi = t346;

    // 0x140e04d1b: and r8, rdx
    r8 = t347;

    // 0x140e04d1e: shl rdi, 0x2e
    rdi = t348;

    // 0x140e04d22: or r8, rdi
    r8 = t349;

    // 0x140e04d25: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e04d31: or rdx, qword ptr [rbp - 0x140]
    rdx = v2826;

    // 0x140e04d38: mov rax, qword ptr [rbp - 0x50]
    rax = v5700;

    // 0x140e04d3c: sub rax, r8
    rax = t350;

    // 0x140e04d43: or rdx, qword ptr [rbp - 0x30]
    rdx = v6516;

    // 0x140e04d47: imul rdx, rax
    rdx = t351;

    // 0x140e04d4b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5756;

    // 0x140e04d58: mov r10d, dword ptr [rbp - 0xa8]
    r10 = t317;

    // 0x140e04d5f: and r10d, eax
    r10 = t352;

    // 0x140e04d62: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7323;

    // 0x140e04d71: mov r9, r15
    r9 = v7512;

    // 0x140e04d74: mov r13, r15
    r13 = v7512;

    // 0x140e04d77: shr r13, 0x19
    r13 = t353;

    // 0x140e04d7b: mov rdi, rcx
    rdi = v7784;

    // 0x140e04d7e: mov r12, rcx
    r12 = v7784;

    // 0x140e04d8b: lea eax, [rdi + r13]
    rax = t354;

    // 0x140e04d8f: or edi, r13d
    rdi = t355;

    // 0x140e04d97: seta cl
    rcx = t356;

    // 0x140e04d9f: mov r15, r11
    r15 = v7809;

    // 0x140e04da2: seta sil
    rsi = t357;

    // 0x140e04da6: add eax, ecx
    rax = t358;

    // 0x140e04da8: mov r10d, eax
    r10 = t358;

    // 0x140e04dab: and r10d, ebx
    r10 = t359;

    // 0x140e04dae: sub eax, edi
    rax = t360;

    // 0x140e04db0: sub eax, esi
    rax = t361;

    // 0x140e04db2: mov r11d, eax
    r11 = t361;

    // 0x140e04db5: and r11d, ebx
    r11 = t362;

    // 0x140e04db8: shl rax, 0x19
    rax = t363;

    // 0x140e04dbc: or rax, r15
    rax = v7943;

    // 0x140e04dbf: shr r9, 0x32
    r9 = t364;

    // 0x140e04dd2: or ebx, r9d
    rbx = t365;

    // 0x140e04ddb: seta r15b
    r15 = t366;

    // 0x140e04de9: mov r14, qword ptr [rbp - 0x118]
    r14 = v5379;

    // 0x140e04df0: mov r12, qword ptr [rbp - 0x110]
    r12 = v5509;

    // 0x140e04dfb: add r13d, ecx
    r13 = t367;

    // 0x140e04e08: sete r9b
    r9 = t368;

    // 0x140e04e0c: and r9d, ecx
    r9 = t369;

    // 0x140e04e0f: or r9d, r15d
    r9 = t370;

    // 0x140e04e17: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x140e04e1e: mov r11, qword ptr [rbp - 0x90]
    r11 = v6334;

    // 0x140e04e28: mov r11, qword ptr [rbp - 0x100]
    r11 = v6608;

    // 0x140e04e33: mov r11, qword ptr [rbp - 8]
    r11 = v7278;

    // 0x140e04e3b: mov r11, r10
    r11 = v8093;

    // 0x140e04e3e: seta cl
    rcx = t371;

    // 0x140e04e41: add edi, esi
    rdi = t372;

    // 0x140e04e43: neg edi
    rdi = t373;

    // 0x140e04e4e: sete r10b
    r10 = t374;

    // 0x140e04e52: and r10d, esi
    r10 = t375;

    // 0x140e04e55: or r10d, ecx
    r10 = t376;

    // 0x140e04e58: add r10d, ebx
    r10 = t377;

    // 0x140e04e5b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7975;

    // 0x140e04e5f: add ecx, dword ptr [rbp - 0x48]
    rcx = t378;

    // 0x140e04e62: add ecx, r9d
    rcx = t379;

    // 0x140e04e65: sub ecx, r10d
    rcx = t380;

    // 0x140e04e72: and rax, rsi
    rax = t381;

    // 0x140e04e75: shl rcx, 0x32
    rcx = t382;

    // 0x140e04e79: or rax, rcx
    rax = t383;

    // 0x140e04e7c: sub rax, r8
    rax = t384;

    // 0x140e04e7f: lea rcx, [rdx + r8]
    rcx = t385;

    // 0x140e04e83: sub rax, rdx
    rax = t386;

    // 0x140e04e86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7754;

    // 0x140e04e8a: sub rsi, rdx
    rsi = t387;

    // 0x140e04e8d: mov r12, qword ptr [rbp - 0x28]
    r12 = v6089;

    // 0x140e04e95: add rcx, rax
    rcx = v8257;

    // 0x140e04e98: sub rsi, rax
    rsi = v8269;

    // 0x140e04e9b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6586;

    // 0x140e04ea3: add rsi, rcx
    rsi = v8283;

    // 0x140e04ead: mov r9, r11
    r9 = v8134;

    // 0x140e04ecb: xor r11, qword ptr [rbp - 0xd8]
    r11 = t388;

    // 0x140e04ed2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2943;

    // 0x140e04ed9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6644;

    // 0x140e04ee0: sub rdx, r8
    rdx = t389;

    // 0x140e04ee3: mov rax, qword ptr [rbp - 0x58]
    rax = v5739;

    // 0x140e04ee7: sub rax, r11
    rax = t390;

    // 0x140e04eee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5774;

    // 0x140e04ef2: mov rsi, rcx
    rsi = v8385;

    // 0x140e04ef5: imul rsi, rax
    rsi = t391;

    // 0x140e04efd: mov rax, qword ptr [rbp - 0x18]
    rax = v7608;

    // 0x140e04f01: sub rax, r11
    rax = t392;

    // 0x140e04f04: sub rax, rsi
    rax = t393;

    // 0x140e04f0b: mov rsi, rax
    rsi = v8414;

    // 0x140e04f0e: mov rax, qword ptr [rbp - 0x78]
    rax = v5878;

    // 0x140e04f12: imul rsi, rax
    rsi = v8433;

    // 0x140e04f24: imul rbx, rcx
    rbx = t394;

    // 0x140e04f32: add r14, rbx
    r14 = t395;

    // 0x140e04f35: imul r14, rax
    r14 = v8460;

    // 0x140e04f39: or rax, rcx
    rax = t396;

    // 0x140e04f3c: or rax, qword ptr [rbp - 0x30]
    rax = t397;

    // 0x140e04f40: imul rax, rdx
    rax = t398;

    // 0x140e04f44: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3449;

    // 0x140e04f4b: sub rsi, r8
    rsi = t399;

    // 0x140e04f4e: lea rcx, [rax + r8]
    rcx = t400;

    // 0x140e04f52: sub rsi, rax
    rsi = t401;

    // 0x140e04f55: sub rdx, rax
    rdx = t402;

    // 0x140e04f58: mov rax, rdx
    rax = v8510;

    // 0x140e04f5f: add rcx, rsi
    rcx = v8500;

    // 0x140e04f62: sub rax, rsi
    rax = v8518;

    // 0x140e04f69: add rax, rcx
    rax = v8524;

    // 0x140e04f73: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5581;

    // 0x140e04f77: mov rax, qword ptr [rbp - 0x60]
    rax = v5659;

    // 0x140e04f7b: add rax, rcx
    rax = t403;

    // 0x140e04f8c: sub rdi, rax
    rdi = t404;

    // 0x140e04f8f: mov rax, qword ptr [rbp - 0xe0]
    rax = v4598;

    // 0x140e04f96: imul rdi, rax
    rdi = t405;

    // 0x140e04f9a: sub rbx, r14
    rbx = t406;

    // 0x140e04fa7: add r10, rbx
    r10 = t407;

    // 0x140e04faa: imul r10, rax
    r10 = t408;

    // 0x140e04fae: add rcx, rdi
    rcx = t409;

    // 0x140e04fbf: sub r8, rcx
    r8 = t410;

    // 0x140e04fc2: mov rax, qword ptr [rbp - 0x88]
    rax = v5954;

    // 0x140e04fc9: imul r8, rax
    r8 = t411;

    // 0x140e04fcd: sub rbx, r10
    rbx = t412;

    // 0x140e04fda: lea r13, [rbx + rcx]
    r13 = t413;

    // 0x140e04fde: imul r13, rax
    r13 = t414;

    // 0x140e04fe2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4546;

    // 0x140e04fe9: imul rax, rcx
    rax = t415;

    // 0x140e04ff7: imul rdx, rax
    rdx = t416;

    // 0x140e05005: imul rax, r15
    rax = t417;

    // 0x140e05009: add rax, rcx
    rax = t418;

    // 0x140e0500c: mov rsi, rdx
    rsi = v8683;

    // 0x140e0500f: sub rsi, rcx
    rsi = t419;

    // 0x140e05015: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7218;

    // 0x140e05019: imul r15, rcx
    r15 = t420;

    // 0x140e0501d: add rcx, rsi
    rcx = t421;

    // 0x140e05020: add r15, rsi
    r15 = t422;

    // 0x140e05027: add rax, rcx
    rax = v8693;

    // 0x140e0502a: sub rdx, rcx
    rdx = v8683;

    // 0x140e0502d: sub r15, rcx
    r15 = v8732;

    // 0x140e05035: add rax, rdx
    rax = v8744;

    // 0x140e05038: sub r15, rdx
    r15 = v8760;

    // 0x140e0503b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6142;

    // 0x140e05046: add r15, rax
    r15 = v8772;

    // 0x140e05049: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x140e05057: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5009;

    // 0x140e0505e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5726;

    // 0x140e05069: mov rax, qword ptr [rbp - 0x98]
    rax = v4988;

    // 0x140e05073: add rdx, rcx
    rdx = v8819;

    // 0x140e05076: add rdx, qword ptr [rbp - 0x130]
    rdx = v5603;

    // 0x140e0508b: mov rdx, qword ptr [rbp - 8]
    rdx = v8389;

    // 0x140e0508f: lea rax, [rdx + r11]
    rax = t423;

    // 0x140e05093: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8366;

    // 0x140e05097: sub rcx, rdx
    rcx = t424;

    // 0x140e0509a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8437;

    // 0x140e0509e: add rax, rdx
    rax = t425;

    // 0x140e050a1: sub rcx, rdx
    rcx = t426;

    // 0x140e050a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v8414;

    // 0x140e050a8: sub r11, rdx
    r11 = t427;

    // 0x140e050ab: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6516;

    // 0x140e050af: imul rdx, rcx
    rdx = t428;

    // 0x140e050b3: add rax, rdx
    rax = t429;

    // 0x140e050b6: sub r11, rdx
    r11 = t430;

    // 0x140e050b9: sub rcx, rdx
    rcx = t431;

    // 0x140e050c0: add rax, r11
    rax = v8916;

    // 0x140e050c3: sub rcx, r11
    rcx = v8932;

    // 0x140e050cb: add rcx, rax
    rcx = v8944;

    // 0x140e050d5: mov rax, qword ptr [rbp - 0xb8]
    rax = v6200;

    // 0x140e050dc: sub rax, qword ptr [rbp - 0x68]
    rax = t432;

    // 0x140e050e0: sub rax, r8
    rax = t433;

    // 0x140e050e3: mov rcx, rax
    rcx = v8993;

    // 0x140e050f0: add rax, rcx
    rax = t434;

    // 0x140e050f3: add rdi, qword ptr [rbp - 0x38]
    rdi = t435;

    // 0x140e050f7: add rdi, r8
    rdi = t436;

    // 0x140e05104: add rcx, rdi
    rcx = t437;

    // 0x140e0510b: add rcx, rax
    rcx = v9031;

    // 0x140e05123: add rax, qword ptr [rbp - 0x120]
    rax = t438;

    // 0x140e0513b: imul rax, qword ptr [rbp - 0x70]
    rax = t439;

    // 0x140e05140: sub rbx, r13
    rbx = t440;

    // 0x140e0514d: add rcx, rbx
    rcx = t441;

    // 0x140e05154: sub rbx, rcx
    rbx = v9097;

    // 0x140e05157: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6022;

    // 0x140e0515f: sub rbx, rdx
    rbx = v9119;

    // 0x140e0516c: add rbx, rdi
    rbx = t442;

    // 0x140e05173: add rax, qword ptr [rbp - 0xd0]
    rax = t443;

    // 0x140e0517a: add rax, r14
    rax = t444;

    // 0x140e0517d: add rax, r10
    rax = t445;

    // 0x140e05180: add rax, r13
    rax = t446;

    // 0x140e05183: add rax, rcx
    rax = v9179;

    // 0x140e05186: add rax, rdx
    rax = v9187;

    // 0x140e05189: add rax, rbx
    rax = v9195;

    // 0x140e05196: add rcx, rax
    rcx = t447;

    // 0x140e05199: add rcx, qword ptr [rbp - 0x90]
    rcx = t448;

    // 0x140e051a0: mov r12, rsi
    r12 = v8802;

    // 0x140e051aa: pop rbp
    rbp = v2057;

    // 0x14048df61: mov rsp, r12
    rsp = v9229;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8108;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8121;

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
    r9 = v8305;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8544;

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
    rdi = v8794;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8964;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9263;

    // 0x14014ff7b: mov rax, rcx
    rax = v9257;

    // 0x14014ff88: mov r10, rsi
    r10 = v9391;

    // 0x14014ff8b: imul r10, r8
    r10 = t449;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9399;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t450;

    // 0x14014ff96: mov rcx, r10
    rcx = v9399;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t451;

    // 0x14014ff9d: shr rbx, cl
    rbx = t452;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9313;

    // 0x14014ffa3: xor rbx, r10
    rbx = t453;

    // 0x14014ffa6: imul rbx, r8
    rbx = t454;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t455;

    // 0x14014ffad: shl rax, 0x30
    rax = t456;

    // 0x14014ffb1: or rax, r9
    rax = t457;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t458;

    // 0x14014ffc9: neg rcx
    rcx = t459;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t460;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t461;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t462;

    // 0x14014fff8: imul rdx, rbx
    rdx = t463;

    // 0x140150003: sub r9, rdx
    r9 = t464;

    // 0x140150006: mov rdx, rax
    rdx = v9455;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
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
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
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
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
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

    // 0x140456f0e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b52169: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b5217a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e03e63: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e03e79: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x140e03e94: cmp r8, rax
    *(bytes<0>*)<sym> = 0x13cea3833bf063ab;

    // 0x140e03e9a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2826;

    // 0x140e03ead: cmp r8, rax
    *(bytes<0>*)<sym> = 0x13cea3833bf063ac;

    // 0x140e03eb3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2856;

    // 0x140e03ecc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140e03eda: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x140e03f03: mov r12d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x140e03f09: mov edi, esi
    *(bytes<0>*)<sym> = t549;

    // 0x140e03f86: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v2943;

    // 0x140e04018: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3267;

    // 0x140e04038: movzx eax, sil
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x140e0403c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t559;
    *(uint8_t*)0x7fff001fee0e = t560;
    *(uint8_t*)0x7fff001fee0d = t561;
    *(uint8_t*)0x7fff001fee0c = t562;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v3338;

    // 0x140e0404f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t566;
    *(uint8_t*)0x7fff001fedce = t567;
    *(uint8_t*)0x7fff001fedcd = t568;
    *(uint8_t*)0x7fff001fedcc = t569;
    *(uint8_t*)0x7fff001fedcb = t570;
    *(uint8_t*)0x7fff001fedca = t571;
    *(uint8_t*)0x7fff001fedc9 = t572;
    *(uint64_t*)0x7fff001fedc8 = v3363;

    // 0x140e04063: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb7b7d97874b039a0;

    // 0x140e0406c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3399;

    // 0x140e04102: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e0410c: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x140e04119: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3449;

    // 0x140e04145: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3545;

    // 0x140e04155: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e04199: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e041a5: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x140e041ad: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3773;

    // 0x140e041c1: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140e0423b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3946;

    // 0x140e04251: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t573;
    *(uint8_t*)0x7fff001fedd6 = t574;
    *(uint8_t*)0x7fff001fedd5 = t575;
    *(uint8_t*)0x7fff001fedd4 = t576;
    *(uint8_t*)0x7fff001fedd3 = t577;
    *(uint8_t*)0x7fff001fedd2 = t578;
    *(uint8_t*)0x7fff001fedd1 = t579;
    *(uint64_t*)0x7fff001fedd0 = v3977;

    // 0x140e04258: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3995;

    // 0x140e0428e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t580;
    *(uint8_t*)0x7fff001fedae = t581;
    *(uint8_t*)0x7fff001fedad = t582;
    *(uint8_t*)0x7fff001fedac = t583;
    *(uint8_t*)0x7fff001fedab = t584;
    *(uint8_t*)0x7fff001fedaa = t585;
    *(uint8_t*)0x7fff001feda9 = t586;
    *(uint64_t*)0x7fff001feda8 = v3891;

    // 0x140e042a5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t587;
    *(uint8_t*)0x7fff001fedde = t588;
    *(uint8_t*)0x7fff001feddd = t589;
    *(uint8_t*)0x7fff001feddc = t590;
    *(uint8_t*)0x7fff001feddb = t591;
    *(uint8_t*)0x7fff001fedda = t592;
    *(uint8_t*)0x7fff001fedd9 = t593;
    *(uint64_t*)0x7fff001fedd8 = v4086;

    // 0x140e042eb: cmp r9, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x140e042f1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4188;

    // 0x140e04365: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v4203;

    // 0x140e04450: and r10d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x140e04453: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t603;
    *(uint8_t*)0x7fff001fed56 = t604;
    *(uint8_t*)0x7fff001fed55 = t605;
    *(uint8_t*)0x7fff001fed54 = t606;
    *(uint8_t*)0x7fff001fed53 = t607;
    *(uint8_t*)0x7fff001fed52 = t608;
    *(uint8_t*)0x7fff001fed51 = t609;
    *(uint64_t*)0x7fff001fed50 = v4598;

    // 0x140e04469: cmp r14, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x140e0446f: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = t611;

    // 0x140e04485: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t612;
    *(uint8_t*)0x7fff001fed76 = t613;
    *(uint8_t*)0x7fff001fed75 = t614;
    *(uint8_t*)0x7fff001fed74 = t615;
    *(uint8_t*)0x7fff001fed73 = t616;
    *(uint8_t*)0x7fff001fed72 = t617;
    *(uint8_t*)0x7fff001fed71 = t618;
    *(uint64_t*)0x7fff001fed70 = v4546;

    // 0x140e044ae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t619;
    *(uint8_t*)0x7fff001fed7e = t620;
    *(uint8_t*)0x7fff001fed7d = t621;
    *(uint8_t*)0x7fff001fed7c = t622;
    *(uint8_t*)0x7fff001fed7b = t623;
    *(uint8_t*)0x7fff001fed7a = t624;
    *(uint8_t*)0x7fff001fed79 = t625;
    *(uint64_t*)0x7fff001fed78 = v4591;

    // 0x140e044c2: cmp r14, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x140e04501: cmp r14, rax
    *(bytes<0>*)<sym> = t627;

    // 0x140e04507: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = t628;

    // 0x140e0451d: and ecx, r13d
    *(bytes<0>*)<sym> = t629;

    // 0x140e04541: or eax, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x140e0454e: and ecx, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x140e04582: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t632;
    *(uint8_t*)0x7fff001fed9e = t633;
    *(uint8_t*)0x7fff001fed9d = t634;
    *(uint8_t*)0x7fff001fed9c = t635;
    *(uint8_t*)0x7fff001fed9b = t636;
    *(uint8_t*)0x7fff001fed9a = t637;
    *(uint8_t*)0x7fff001fed99 = t638;
    *(uint64_t*)0x7fff001fed98 = v4988;

    // 0x140e04596: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t639;
    *(uint8_t*)0x7fff001fecfe = t640;
    *(uint8_t*)0x7fff001fecfd = t641;
    *(uint8_t*)0x7fff001fecfc = t642;
    *(uint8_t*)0x7fff001fecfb = t643;
    *(uint8_t*)0x7fff001fecfa = t644;
    *(uint8_t*)0x7fff001fecf9 = t645;
    *(uint64_t*)0x7fff001fecf8 = v5009;

    // 0x140e04618: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t646;
    *(uint8_t*)0x7fff001fedbe = t647;
    *(uint8_t*)0x7fff001fedbd = t648;
    *(uint8_t*)0x7fff001fedbc = t649;
    *(uint8_t*)0x7fff001fedbb = t650;
    *(uint8_t*)0x7fff001fedba = t651;
    *(uint8_t*)0x7fff001fedb9 = t652;
    *(uint64_t*)0x7fff001fedb8 = v5144;

    // 0x140e04623: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t653;
    *(uint8_t*)0x7fff001fee1e = t654;
    *(uint8_t*)0x7fff001fee1d = t655;
    *(uint8_t*)0x7fff001fee1c = t656;
    *(uint8_t*)0x7fff001fee1b = t657;
    *(uint8_t*)0x7fff001fee1a = t658;
    *(uint8_t*)0x7fff001fee19 = t659;
    *(uint64_t*)0x7fff001fee18 = v5167;

    // 0x140e046e2: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t660;
    *(uint8_t*)0x7fff001fed1e = t661;
    *(uint8_t*)0x7fff001fed1d = t662;
    *(uint8_t*)0x7fff001fed1c = t663;
    *(uint8_t*)0x7fff001fed1b = t664;
    *(uint8_t*)0x7fff001fed1a = t665;
    *(uint8_t*)0x7fff001fed19 = t666;
    *(uint64_t*)0x7fff001fed18 = v5379;

    // 0x140e0475e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v5509;

    // 0x140e047a2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v5581;

    // 0x140e047b5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5603;

    // 0x140e047c0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5618;

    // 0x140e047e1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xc7;
    *(uint8_t*)0x7fff001fedd6 = 0xfc;
    *(uint8_t*)0x7fff001fedd5 = 0x39;
    *(uint8_t*)0x7fff001fedd4 = 0xde;
    *(uint8_t*)0x7fff001fedd3 = 0xe2;
    *(uint8_t*)0x7fff001fedd2 = 0xa9;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v5659;

    // 0x140e047ed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v5674;

    // 0x140e047f8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t681;
    *(uint8_t*)0x7fff001fedee = t682;
    *(uint8_t*)0x7fff001feded = t683;
    *(uint8_t*)0x7fff001fedec = t684;
    *(uint8_t*)0x7fff001fedeb = t685;
    *(uint8_t*)0x7fff001fedea = t686;
    *(uint8_t*)0x7fff001fede9 = t687;
    *(uint64_t*)0x7fff001fede8 = v5687;

    // 0x140e04803: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t688;
    *(uint8_t*)0x7fff001fede6 = t689;
    *(uint8_t*)0x7fff001fede5 = t690;
    *(uint8_t*)0x7fff001fede4 = t691;
    *(uint8_t*)0x7fff001fede3 = t692;
    *(uint8_t*)0x7fff001fede2 = t693;
    *(uint8_t*)0x7fff001fede1 = t694;
    *(uint64_t*)0x7fff001fede0 = v5700;

    // 0x140e0480e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t695;
    *(uint8_t*)0x7fff001fed5e = t696;
    *(uint8_t*)0x7fff001fed5d = t697;
    *(uint8_t*)0x7fff001fed5c = t698;
    *(uint8_t*)0x7fff001fed5b = t699;
    *(uint8_t*)0x7fff001fed5a = t700;
    *(uint8_t*)0x7fff001fed59 = t701;
    *(uint64_t*)0x7fff001fed58 = v5713;

    // 0x140e0481c: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5726;

    // 0x140e0482a: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t702;
    *(uint8_t*)0x7fff001fedde = t703;
    *(uint8_t*)0x7fff001feddd = t704;
    *(uint8_t*)0x7fff001feddc = t705;
    *(uint8_t*)0x7fff001feddb = t706;
    *(uint8_t*)0x7fff001fedda = t707;
    *(uint8_t*)0x7fff001fedd9 = t708;
    *(uint64_t*)0x7fff001fedd8 = v5739;

    // 0x140e0483a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5756;

    // 0x140e04845: and edi, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x140e04847: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t710;
    *(uint8_t*)0x7fff001fedc6 = t711;
    *(uint8_t*)0x7fff001fedc5 = t712;
    *(uint8_t*)0x7fff001fedc4 = t713;
    *(uint8_t*)0x7fff001fedc3 = t714;
    *(uint8_t*)0x7fff001fedc2 = t715;
    *(uint8_t*)0x7fff001fedc1 = t716;
    *(uint64_t*)0x7fff001fedc0 = v5774;

    // 0x140e0487e: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t717;
    *(uint8_t*)0x7fff001fed16 = t718;
    *(uint8_t*)0x7fff001fed15 = t719;
    *(uint8_t*)0x7fff001fed14 = t720;
    *(uint8_t*)0x7fff001fed13 = t721;
    *(uint8_t*)0x7fff001fed12 = t722;
    *(uint8_t*)0x7fff001fed11 = t723;
    *(uint64_t*)0x7fff001fed10 = v5843;

    // 0x140e04898: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5878;

    // 0x140e048d1: movzx ecx, r9b
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x140e048d5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t726;
    *(uint8_t*)0x7fff001fedae = t727;
    *(uint8_t*)0x7fff001fedad = t728;
    *(uint8_t*)0x7fff001fedac = t729;
    *(uint8_t*)0x7fff001fedab = t730;
    *(uint8_t*)0x7fff001fedaa = t731;
    *(uint8_t*)0x7fff001feda9 = t732;
    *(uint64_t*)0x7fff001feda8 = v5954;

    // 0x140e04949: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6089;

    // 0x140e049a5: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x43;
    *(uint8_t*)0x7fff001fed7e = 0xe2;
    *(uint8_t*)0x7fff001fed7d = 0xb7;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0xd0;
    *(uint8_t*)0x7fff001fed7a = 0x9b;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v6200;

    // 0x140e049b0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6022;

    // 0x140e049ee: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6142;

    // 0x140e049f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t733;
    *(uint8_t*)0x7fff001feda6 = t734;
    *(uint8_t*)0x7fff001feda5 = t735;
    *(uint8_t*)0x7fff001feda4 = t736;
    *(uint8_t*)0x7fff001feda3 = t737;
    *(uint8_t*)0x7fff001feda2 = t738;
    *(uint8_t*)0x7fff001feda1 = t739;
    *(uint64_t*)0x7fff001feda0 = v6334;

    // 0x140e04a15: and edx, edi
    *(bytes<0>*)<sym> = t740;

    // 0x140e04a77: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t741;
    *(uint8_t*)0x7fff001fee06 = t742;
    *(uint8_t*)0x7fff001fee05 = t743;
    *(uint8_t*)0x7fff001fee04 = t744;
    *(uint8_t*)0x7fff001fee03 = t745;
    *(uint8_t*)0x7fff001fee02 = t746;
    *(uint8_t*)0x7fff001fee01 = t747;
    *(uint64_t*)0x7fff001fee00 = v6516;

    // 0x140e04a96: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6586;

    // 0x140e04aa1: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t748;
    *(uint8_t*)0x7fff001fed36 = t749;
    *(uint8_t*)0x7fff001fed35 = t750;
    *(uint8_t*)0x7fff001fed34 = t751;
    *(uint8_t*)0x7fff001fed33 = t752;
    *(uint8_t*)0x7fff001fed32 = t753;
    *(uint8_t*)0x7fff001fed31 = t754;
    *(uint64_t*)0x7fff001fed30 = v6608;

    // 0x140e04ab4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t755;
    *(uint8_t*)0x7fff001fed86 = t756;
    *(uint8_t*)0x7fff001fed85 = t757;
    *(uint8_t*)0x7fff001fed84 = t758;
    *(uint8_t*)0x7fff001fed83 = t759;
    *(uint8_t*)0x7fff001fed82 = t760;
    *(uint8_t*)0x7fff001fed81 = t761;
    *(uint64_t*)0x7fff001fed80 = v6644;

    // 0x140e04aed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t762;
    *(uint8_t*)0x7fff001fee2e = t763;
    *(uint8_t*)0x7fff001fee2d = t764;
    *(uint8_t*)0x7fff001fee2c = t765;
    *(uint8_t*)0x7fff001fee2b = t766;
    *(uint8_t*)0x7fff001fee2a = t767;
    *(uint8_t*)0x7fff001fee29 = t768;
    *(uint64_t*)0x7fff001fee28 = v6714;

    // 0x140e04af4: mov eax, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x140e04afd: and eax, r14d
    *(bytes<0>*)<sym> = t770;

    // 0x140e04b00: add eax, eax
    *(bytes<0>*)<sym> = t771;

    // 0x140e04b02: lea esi, [rdx + r14]
    *(bytes<0>*)<sym> = t772;

    // 0x140e04b0c: sub esi, eax
    *(bytes<0>*)<sym> = t773;

    // 0x140e04b19: and ecx, eax
    *(bytes<0>*)<sym> = t774;

    // 0x140e04b1f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t775;
    *(uint8_t*)0x7fff001fed8e = t776;
    *(uint8_t*)0x7fff001fed8d = t777;
    *(uint8_t*)0x7fff001fed8c = t778;
    *(uint8_t*)0x7fff001fed8b = t779;
    *(uint8_t*)0x7fff001fed8a = t780;
    *(uint8_t*)0x7fff001fed89 = t781;
    *(uint64_t*)0x7fff001fed88 = v6799;

    // 0x140e04b2e: mov eax, r15d
    *(bytes<0>*)<sym> = t782;

    // 0x140e04b31: and eax, edx
    *(bytes<0>*)<sym> = t783;

    // 0x140e04b33: and r8d, edx
    *(bytes<0>*)<sym> = t784;

    // 0x140e04b36: and esi, edx
    *(bytes<0>*)<sym> = t785;

    // 0x140e04b46: mov r11d, r13d
    *(bytes<0>*)<sym> = t786;

    // 0x140e04b49: and r11d, edx
    *(bytes<0>*)<sym> = t787;

    // 0x140e04b4c: add r13d, edi
    *(bytes<0>*)<sym> = t788;

    // 0x140e04b51: cmp eax, r8d
    *(bytes<0>*)<sym> = t789;

    // 0x140e04b59: cmp esi, r8d
    *(bytes<0>*)<sym> = t790;

    // 0x140e04b5f: add r13d, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x140e04b65: sub r13d, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x140e04b68: sub r13d, edx
    *(bytes<0>*)<sym> = t793;

    // 0x140e04b75: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t794;
    *(uint8_t*)0x7fff001fee16 = t795;
    *(uint8_t*)0x7fff001fee15 = t796;
    *(uint8_t*)0x7fff001fee14 = t797;
    *(uint8_t*)0x7fff001fee13 = t798;
    *(uint8_t*)0x7fff001fee12 = t799;
    *(uint8_t*)0x7fff001fee11 = t800;
    *(uint64_t*)0x7fff001fee10 = v6961;

    // 0x140e04b87: and r8d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x140e04b8f: and r12d, eax
    *(bytes<0>*)<sym> = t802;

    // 0x140e04b92: and r9d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x140e04ba3: cmp r11d, r12d
    *(bytes<0>*)<sym> = t804;

    // 0x140e04baa: add edi, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x140e04baf: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t806;

    // 0x140e04bb9: and r11d, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x140e04bbc: or r11d, r13d
    *(bytes<0>*)<sym> = t808;

    // 0x140e04bc1: cmp r9d, r12d
    *(bytes<0>*)<sym> = t809;

    // 0x140e04bc8: add ecx, edx
    *(bytes<0>*)<sym> = t810;

    // 0x140e04bca: neg ecx
    *(bytes<0>*)<sym> = t811;

    // 0x140e04bce: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t812;

    // 0x140e04bd7: and ebx, edx
    *(bytes<0>*)<sym> = t813;

    // 0x140e04bd9: or ebx, edi
    *(bytes<0>*)<sym> = t814;

    // 0x140e04bdb: add ebx, r8d
    *(bytes<0>*)<sym> = t815;

    // 0x140e04bde: add r14d, eax
    *(bytes<0>*)<sym> = t816;

    // 0x140e04be1: add r14d, r11d
    *(bytes<0>*)<sym> = t817;

    // 0x140e04be4: sub r14d, ebx
    *(bytes<0>*)<sym> = t818;

    // 0x140e04bff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t819;
    *(uint8_t*)0x7fff001fee16 = t820;
    *(uint8_t*)0x7fff001fee15 = t821;
    *(uint8_t*)0x7fff001fee14 = t822;
    *(uint8_t*)0x7fff001fee13 = t823;
    *(uint8_t*)0x7fff001fee12 = t824;
    *(uint8_t*)0x7fff001fee11 = t825;
    *(uint64_t*)0x7fff001fee10 = v7218;

    // 0x140e04c24: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t826;
    *(uint8_t*)0x7fff001fee2e = t827;
    *(uint8_t*)0x7fff001fee2d = t828;
    *(uint8_t*)0x7fff001fee2c = t829;
    *(uint8_t*)0x7fff001fee2b = t830;
    *(uint8_t*)0x7fff001fee2a = t831;
    *(uint8_t*)0x7fff001fee29 = t832;
    *(uint64_t*)0x7fff001fee28 = v7278;

    // 0x140e04c33: or eax, r11d
    *(bytes<0>*)<sym> = t833;

    // 0x140e04c36: lea r14d, [r15 + r11]
    *(bytes<0>*)<sym> = t833;

    // 0x140e04c3a: mov dword ptr [rbp - 0xa8], r14d
    *(uint8_t*)0x7fff001fed8b = t834;
    *(uint8_t*)0x7fff001fed8a = t835;
    *(uint8_t*)0x7fff001fed89 = t836;
    *(uint32_t*)0x7fff001fed88 = v7311;

    // 0x140e04c47: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7323;

    // 0x140e04c58: and r14d, edi
    *(bytes<0>*)<sym> = t837;

    // 0x140e04c70: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t838;

    // 0x140e04c73: or ecx, esi
    *(bytes<0>*)<sym> = t838;

    // 0x140e04c78: cmp ebx, r14d
    *(bytes<0>*)<sym> = t839;

    // 0x140e04c82: cmp r10d, r14d
    *(bytes<0>*)<sym> = t839;

    // 0x140e04c89: add edx, r8d
    *(bytes<0>*)<sym> = t840;

    // 0x140e04c8f: and r13d, edi
    *(bytes<0>*)<sym> = t841;

    // 0x140e04c92: sub edx, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x140e04c94: sub edx, r9d
    *(bytes<0>*)<sym> = t843;

    // 0x140e04c9a: and r12d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x140e04cb8: or r10d, r14d
    *(bytes<0>*)<sym> = t845;

    // 0x140e04cbd: cmp eax, r13d
    *(bytes<0>*)<sym> = t846;

    // 0x140e04cc3: add esi, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x140e04cc8: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t848;

    // 0x140e04cd1: and eax, r8d
    *(bytes<0>*)<sym> = t849;

    // 0x140e04cd4: or eax, ebx
    *(bytes<0>*)<sym> = t850;

    // 0x140e04cd8: cmp r12d, r13d
    *(bytes<0>*)<sym> = t851;

    // 0x140e04cea: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7608;

    // 0x140e04cf2: add ecx, r9d
    *(bytes<0>*)<sym> = t852;

    // 0x140e04cf5: neg ecx
    *(bytes<0>*)<sym> = t853;

    // 0x140e04cf9: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t854;

    // 0x140e04d02: and ebx, r9d
    *(bytes<0>*)<sym> = t855;

    // 0x140e04d05: or ebx, esi
    *(bytes<0>*)<sym> = t856;

    // 0x140e04d07: add ebx, r10d
    *(bytes<0>*)<sym> = t857;

    // 0x140e04d0a: add edi, r14d
    *(bytes<0>*)<sym> = t845;

    // 0x140e04d0d: add edi, eax
    *(bytes<0>*)<sym> = t858;

    // 0x140e04d0f: sub edi, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x140e04d3f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t860;
    *(uint8_t*)0x7fff001fede6 = t861;
    *(uint8_t*)0x7fff001fede5 = t862;
    *(uint8_t*)0x7fff001fede4 = t863;
    *(uint8_t*)0x7fff001fede3 = t864;
    *(uint8_t*)0x7fff001fede2 = t865;
    *(uint8_t*)0x7fff001fede1 = t866;
    *(uint64_t*)0x7fff001fede0 = v7754;

    // 0x140e04d5f: and r10d, eax
    *(bytes<0>*)<sym> = t867;

    // 0x140e04d8b: lea eax, [rdi + r13]
    *(bytes<0>*)<sym> = t868;

    // 0x140e04d8f: or edi, r13d
    *(bytes<0>*)<sym> = t868;

    // 0x140e04d94: cmp esi, r10d
    *(bytes<0>*)<sym> = t869;

    // 0x140e04d9c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t869;

    // 0x140e04da6: add eax, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x140e04dab: and r10d, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x140e04dae: sub eax, edi
    *(bytes<0>*)<sym> = t872;

    // 0x140e04db0: sub eax, esi
    *(bytes<0>*)<sym> = t873;

    // 0x140e04db5: and r11d, ebx
    *(bytes<0>*)<sym> = t874;

    // 0x140e04dc3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t875;
    *(uint8_t*)0x7fff001fedee = t876;
    *(uint8_t*)0x7fff001feded = t877;
    *(uint8_t*)0x7fff001fedec = t878;
    *(uint8_t*)0x7fff001fedeb = t879;
    *(uint8_t*)0x7fff001fedea = t880;
    *(uint8_t*)0x7fff001fede9 = t881;
    *(uint64_t*)0x7fff001fede8 = v7957;

    // 0x140e04dcb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7975;

    // 0x140e04dd2: or ebx, r9d
    *(bytes<0>*)<sym> = t882;

    // 0x140e04dd8: cmp r14d, r10d
    *(bytes<0>*)<sym> = t883;

    // 0x140e04df7: mov qword ptr [r9 + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8024;

    // 0x140e04dfb: add r13d, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x140e04e01: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t885;

    // 0x140e04e0c: and r9d, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x140e04e0f: or r9d, r15d
    *(bytes<0>*)<sym> = t887;

    // 0x140e04e14: cmp r11d, r10d
    *(bytes<0>*)<sym> = t888;

    // 0x140e04e25: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t889;
    *(uint8_t*)0x7fff001fee46 = t890;
    *(uint8_t*)0x7fff001fee45 = t891;
    *(uint8_t*)0x7fff001fee44 = t892;
    *(uint8_t*)0x7fff001fee43 = t893;
    *(uint8_t*)0x7fff001fee42 = t894;
    *(uint8_t*)0x7fff001fee41 = t895;
    *(uint64_t*)0x7fff001fee40 = v8095;

    // 0x140e04e2f: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t896;
    *(uint8_t*)0x7fff001fee4e = t897;
    *(uint8_t*)0x7fff001fee4d = t898;
    *(uint8_t*)0x7fff001fee4c = t899;
    *(uint8_t*)0x7fff001fee4b = t900;
    *(uint8_t*)0x7fff001fee4a = t901;
    *(uint8_t*)0x7fff001fee49 = t902;
    *(uint64_t*)0x7fff001fee48 = v8108;

    // 0x140e04e37: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t903;
    *(uint8_t*)0x7fff001fee76 = t904;
    *(uint8_t*)0x7fff001fee75 = t905;
    *(uint8_t*)0x7fff001fee74 = t906;
    *(uint8_t*)0x7fff001fee73 = t907;
    *(uint8_t*)0x7fff001fee72 = t908;
    *(uint8_t*)0x7fff001fee71 = t909;
    *(uint64_t*)0x7fff001fee70 = v8121;

    // 0x140e04e41: add edi, esi
    *(bytes<0>*)<sym> = t910;

    // 0x140e04e43: neg edi
    *(bytes<0>*)<sym> = t911;

    // 0x140e04e48: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t912;

    // 0x140e04e52: and r10d, esi
    *(bytes<0>*)<sym> = t913;

    // 0x140e04e55: or r10d, ecx
    *(bytes<0>*)<sym> = t914;

    // 0x140e04e58: add r10d, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x140e04e5f: add ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t882;

    // 0x140e04e62: add ecx, r9d
    *(bytes<0>*)<sym> = t916;

    // 0x140e04e65: sub ecx, r10d
    *(bytes<0>*)<sym> = t917;

    // 0x140e04ea6: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t918;
    *(uint8_t*)0x7fff001fef2e = t919;
    *(uint8_t*)0x7fff001fef2d = t920;
    *(uint8_t*)0x7fff001fef2c = t921;
    *(uint8_t*)0x7fff001fef2b = t922;
    *(uint8_t*)0x7fff001fef2a = t923;
    *(uint8_t*)0x7fff001fef29 = t924;
    *(uint64_t*)0x7fff001fef28 = v8305;

    // 0x140e04eea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t925;
    *(uint8_t*)0x7fff001fedde = t926;
    *(uint8_t*)0x7fff001feddd = t927;
    *(uint8_t*)0x7fff001feddc = t928;
    *(uint8_t*)0x7fff001feddb = t929;
    *(uint8_t*)0x7fff001fedda = t930;
    *(uint8_t*)0x7fff001fedd9 = t931;
    *(uint64_t*)0x7fff001fedd8 = v8366;

    // 0x140e04ef9: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t932;
    *(uint8_t*)0x7fff001fee2e = t933;
    *(uint8_t*)0x7fff001fee2d = t934;
    *(uint8_t*)0x7fff001fee2c = t935;
    *(uint8_t*)0x7fff001fee2b = t936;
    *(uint8_t*)0x7fff001fee2a = t937;
    *(uint8_t*)0x7fff001fee29 = t938;
    *(uint64_t*)0x7fff001fee28 = v8389;

    // 0x140e04f07: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t939;
    *(uint8_t*)0x7fff001fee1e = t940;
    *(uint8_t*)0x7fff001fee1d = t941;
    *(uint8_t*)0x7fff001fee1c = t942;
    *(uint8_t*)0x7fff001fee1b = t943;
    *(uint8_t*)0x7fff001fee1a = t944;
    *(uint8_t*)0x7fff001fee19 = t945;
    *(uint64_t*)0x7fff001fee18 = v8414;

    // 0x140e04f16: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t946;
    *(uint8_t*)0x7fff001fee26 = t947;
    *(uint8_t*)0x7fff001fee25 = t948;
    *(uint8_t*)0x7fff001fee24 = t949;
    *(uint8_t*)0x7fff001fee23 = t950;
    *(uint8_t*)0x7fff001fee22 = t951;
    *(uint8_t*)0x7fff001fee21 = t952;
    *(uint64_t*)0x7fff001fee20 = v8437;

    // 0x140e04f6c: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t953;
    *(uint8_t*)0x7fff001fef46 = t954;
    *(uint8_t*)0x7fff001fef45 = t955;
    *(uint8_t*)0x7fff001fef44 = t956;
    *(uint8_t*)0x7fff001fef43 = t957;
    *(uint8_t*)0x7fff001fef42 = t958;
    *(uint8_t*)0x7fff001fef41 = t959;
    *(uint64_t*)0x7fff001fef40 = v8544;

    // 0x140e04f7e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t960;
    *(uint8_t*)0x7fff001fedfe = t961;
    *(uint8_t*)0x7fff001fedfd = t962;
    *(uint8_t*)0x7fff001fedfc = t963;
    *(uint8_t*)0x7fff001fedfb = t964;
    *(uint8_t*)0x7fff001fedfa = t965;
    *(uint8_t*)0x7fff001fedf9 = t966;
    *(uint64_t*)0x7fff001fedf8 = v8567;

    // 0x140e04fb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t967;
    *(uint8_t*)0x7fff001fedce = t968;
    *(uint8_t*)0x7fff001fedcd = t969;
    *(uint8_t*)0x7fff001fedcc = t970;
    *(uint8_t*)0x7fff001fedcb = t971;
    *(uint8_t*)0x7fff001fedca = t972;
    *(uint8_t*)0x7fff001fedc9 = t973;
    *(uint64_t*)0x7fff001fedc8 = v8624;

    // 0x140e05050: mov qword ptr [rsi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t974;
    *(uint8_t*)0x7fff001fef9e = t975;
    *(uint8_t*)0x7fff001fef9d = t976;
    *(uint8_t*)0x7fff001fef9c = t977;
    *(uint8_t*)0x7fff001fef9b = t978;
    *(uint8_t*)0x7fff001fef9a = t979;
    *(uint8_t*)0x7fff001fef99 = t980;
    *(uint64_t*)0x7fff001fef98 = v8794;

    // 0x140e0507d: mov qword ptr [rsi + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8838;

    // 0x140e05084: mov qword ptr [rsi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8825;

    // 0x140e050ce: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t981;
    *(uint8_t*)0x7fff001fefb6 = t982;
    *(uint8_t*)0x7fff001fefb5 = t983;
    *(uint8_t*)0x7fff001fefb4 = t984;
    *(uint8_t*)0x7fff001fefb3 = t985;
    *(uint8_t*)0x7fff001fefb2 = t986;
    *(uint8_t*)0x7fff001fefb1 = t987;
    *(uint64_t*)0x7fff001fefb0 = v8964;

    // 0x140e0510e: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t988;
    *(uint8_t*)0x7fff001fefde = t989;
    *(uint8_t*)0x7fff001fefdd = t990;
    *(uint8_t*)0x7fff001fefdc = t991;
    *(uint8_t*)0x7fff001fefdb = t992;
    *(uint8_t*)0x7fff001fefda = t993;
    *(uint8_t*)0x7fff001fefd9 = t994;
    *(uint64_t*)0x7fff001fefd8 = v9043;

    // 0x140e0512a: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t995;
    *(uint8_t*)0x7fff001fefe6 = t996;
    *(uint8_t*)0x7fff001fefe5 = t997;
    *(uint8_t*)0x7fff001fefe4 = t998;
    *(uint8_t*)0x7fff001fefe3 = t999;
    *(uint8_t*)0x7fff001fefe2 = t1000;
    *(uint8_t*)0x7fff001fefe1 = t1001;
    *(uint64_t*)0x7fff001fefe0 = v9072;

    // 0x14048df64: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14048df69;

    // 0x14048df71: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14048df75;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1002;
    *(uint8_t*)0x7fff001feff6 = t1003;
    *(uint8_t*)0x7fff001feff5 = t1004;
    *(uint8_t*)0x7fff001feff4 = t1005;
    *(uint8_t*)0x7fff001feff3 = t1006;
    *(uint8_t*)0x7fff001feff2 = t1007;
    *(uint8_t*)0x7fff001feff1 = t1008;
    *(uint64_t*)0x7fff001feff0 = v9269;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1009;
    *(uint8_t*)0x7fff001fefee = t1010;
    *(uint8_t*)0x7fff001fefed = t1011;
    *(uint8_t*)0x7fff001fefec = t1012;
    *(uint8_t*)0x7fff001fefeb = t1013;
    *(uint8_t*)0x7fff001fefea = t1014;
    *(uint8_t*)0x7fff001fefe9 = t1015;
    *(uint64_t*)0x7fff001fefe8 = v9277;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1016;
    *(uint8_t*)0x7fff001fefe6 = t1017;
    *(uint8_t*)0x7fff001fefe5 = t1018;
    *(uint8_t*)0x7fff001fefe4 = t1019;
    *(uint8_t*)0x7fff001fefe3 = t1020;
    *(uint8_t*)0x7fff001fefe2 = t1021;
    *(uint8_t*)0x7fff001fefe1 = t1022;
    *(uint64_t*)0x7fff001fefe0 = v9309;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1023;
    *(uint8_t*)0x7fff001fefde = t1024;
    *(uint8_t*)0x7fff001fefdd = t1025;
    *(uint8_t*)0x7fff001fefdc = t1026;
    *(uint8_t*)0x7fff001fefdb = t1027;
    *(uint8_t*)0x7fff001fefda = t1028;
    *(uint8_t*)0x7fff001fefd9 = t1029;
    *(uint64_t*)0x7fff001fefd8 = v9307;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;
```

# Devirtualized pseudocode — chain driver_1403f9f02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9f02` |
| seed | `0x3015e59b3a61b88d` |
| insns_emulated | `3840` |
| expected_insns | `1225` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x77808f5d6d221898` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1167 |
| raw mem_writes | 6498 |
| stmts after lifting | 2701 |
| constant-only writes before fold | 1201 |
| constant-only writes after fold  | 1201 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 643 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x2f30f4f9dc54adb8
   rcx = 0xb179ab9109f5f49c
   rdx = 0x77808f5d6d2204e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x77808f5d6d22189a
```

## CSE common sub-expressions

```
    t1 = (0x3 + v2869)
    t2 = (v2932 >> 0x3f)
    t3 = (v2941 >> 0x3f)
    t4 = zext<?>(v2952)
    t5 = concat(extract<63:8>(v2953), (extract<7:0>(v2945) ^ 0x95))
    t6 = zext<?>(v2962)
    t7 = concat(extract<63:8>(v2963), (extract<7:0>(v2945) ^ extract<7:0>(v2934)))
    t8 = concat(extract<63:8>(v2963), ((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)))
    t9 = concat(extract<63:8>(v2963), (((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934)))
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
   t47 = concat(extract<63:8>(v2963), ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))
   t48 = concat(extract<63:8>(v3254), (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934)))))
   t49 = concat(extract<63:8>(v2945), (extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))))
   t50 = concat(extract<63:8>(v2945), ((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x95)))
   t51 = concat(extract<63:8>(v2945), (((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x95)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))))
   t52 = zext<?>(v3337)
   t53 = (v2924 * v3338)
   t54 = (v3298 + v3351)
   t55 = (v3834 ^ v3832)
   t56 = (v3836 * v3832)
   t57 = (v3847 >> 0x3c)
   t58 = (v3856 >> 0x20)
   t59 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t60 = (v3865 ^ v3843)
   t61 = (v3884 * v3832)
   t62 = (v3897 ^ v3895)
   t63 = (v3899 * v3895)
   t64 = (v3910 >> 0x3c)
   t65 = (v3919 >> 0x20)
   t66 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t67 = (v3928 ^ v3906)
   t68 = (v3935 * v3895)
   t69 = (v3942 ^ v3891)
   t70 = (v3968 ^ v3961)
   t71 = concat(0x0, ((v3982 == 0) ? 0x1 : 0x0))
   t72 = (v4010 ^ v4008)
   t73 = (v4012 * v4008)
   t74 = (v4023 >> 0x3c)
   t75 = (v4032 >> 0x20)
   t76 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t77 = (v4041 ^ v4019)
   t78 = (v4048 * v4008)
   t79 = (v4055 ^ v3891)
   t80 = (v4077 ^ v4059)
   t81 = concat(0x0, ((v4091 == 0) ? 0x1 : 0x0))
   t82 = (v4108 ^ v4106)
   t83 = (v4110 * v4106)
   t84 = (v4121 >> 0x3c)
   t85 = (v4130 >> 0x20)
   t86 = (v4132 >> (zext<64>(extract<7:0>(v4123)) & 0x3f))
   t87 = (v4139 ^ v4117)
   t88 = (v4146 * v4106)
   t89 = (v4153 ^ v3891)
   t90 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v4186 == 0) ? 0x1 : 0x0))
   t92 = (v4207 ^ v4205)
   t93 = (v4209 * v4205)
   t94 = (v4220 >> 0x3c)
   t95 = (v4229 >> 0x20)
   t96 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t97 = (v4238 ^ v4216)
   t98 = (v4254 ^ v4252)
   t99 = (v4256 * v4252)
  t100 = (v4267 >> 0x3c)
  t101 = (v4276 >> 0x20)
  t102 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
  t103 = (v4245 * v4205)
  t104 = (v4285 ^ v4263)
  t105 = (v4296 * v4252)
  t106 = (v4292 ^ v4303)
  t107 = (v4316 ^ v4314)
  t108 = (v4329 * v4314)
  t109 = (v4340 >> 0x3c)
  t110 = (v4349 >> 0x20)
  t111 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t112 = (v4365 ^ v4307)
  t113 = (v4358 ^ v4336)
  t114 = (v4374 * v4314)
  t115 = (v4381 ^ v4303)
  t116 = (v4392 ^ v4385)
  t117 = (v4394 | v4367)
  t118 = (v4410 ^ v4408)
  t119 = (v4412 * v4408)
  t120 = (v4423 >> 0x3c)
  t121 = (v4432 >> 0x20)
  t122 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
  t123 = (v4441 ^ v4419)
  t124 = (v4448 * v4408)
  t125 = (v4455 ^ v4303)
  t126 = (v4466 ^ v4459)
  t127 = (v4468 | v4401)
  t128 = concat(0x0, ((v4487 == 1) ? 0x1 : 0x0))
  t129 = (v4493 ^ v4491)
  t130 = (v4495 * v4491)
  t131 = (v4506 >> 0x3c)
  t132 = (v4515 >> 0x20)
  t133 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
  t134 = (v4524 ^ v4502)
  t135 = (v4531 * v4491)
  t136 = (v4544 ^ v4542)
  t137 = (v4548 * v4542)
  t138 = (v4559 >> 0x3c)
  t139 = (v4568 >> 0x20)
  t140 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
  t141 = (v4577 ^ v4555)
  t142 = (v4584 * v4542)
  t143 = (v4538 ^ v4591)
  t144 = concat(0x0, ((v4637 == 1) ? 0x1 : 0x0))
  t145 = (v4650 ^ v4648)
  t146 = (v4665 * v4648)
  t147 = (v4676 >> 0x3c)
  t148 = (v4685 >> 0x20)
  t149 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
  t150 = (v4694 ^ v4672)
  t151 = (v4701 * v4648)
  t152 = (v4708 ^ v4591)
  t153 = concat(0x0, ((v4745 == 1) ? 0x1 : 0x0))
  t154 = (v4652 ^ v4749)
  t155 = (v4751 * v4749)
  t156 = (v4762 >> 0x3c)
  t157 = (v4771 >> 0x20)
  t158 = (v4773 >> (zext<64>(extract<7:0>(v4764)) & 0x3f))
  t159 = (v4780 ^ v4758)
  t160 = (v4787 * v4749)
  t161 = (v4794 ^ v4591)
  t162 = concat(0x0, ((v4820 == 1) ? 0x1 : 0x0))
  t163 = (v4831 | v4201)
  t164 = (v4104 | v4833)
  t165 = zext<?>(v4856)
  t166 = (v4962 * v4955)
  t167 = (v4955 * v4968)
  t168 = extract<127:64>((zext<?>(v4955) * 0x12216e26df8860a2))
  t169 = (v4971 + v4964)
  t170 = (v4970 + v4983)
  t171 = ((v5004 + v4975) + zext<?>(v4987))
  t172 = (v5048 * v4942)
  t173 = (v5068 + v5076)
  t174 = (v5238 * v4942)
  t175 = (v5265 + v5273)
  t176 = (v5529 ^ v5525)
  t177 = (v5531 * v5525)
  t178 = (v5542 >> 0x3c)
  t179 = (v5551 >> 0x20)
  t180 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t181 = (v5560 ^ v5538)
  t182 = (v5567 * v5525)
  t183 = (v5574 ^ v3891)
  t184 = (v5630 + v5585)
  t185 = (v5647 | v3977)
  t186 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5770)
  t188 = (v5791 ^ v5789)
  t189 = (v5793 * v5789)
  t190 = (v5804 >> 0x3c)
  t191 = (v5813 >> 0x20)
  t192 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
  t193 = (v5822 ^ v5800)
  t194 = (v5829 * v5789)
  t195 = (v5836 ^ v4303)
  t196 = (v5632 * v5771)
  t197 = concat(extract<63:8>(v5864), 0x0)
  t198 = (v5893 - v5858)
  t199 = (v5915 - v5907)
  t200 = (v5925 + v5917)
  t201 = (v5962 - v5941)
  t202 = (v5976 - v5941)
  t203 = concat(0x0, (((v4745 == 1) ? 0x1 : 0x0) & v4645))
  t204 = (v5527 ^ v6019)
  t205 = (v6021 * v6019)
  t206 = (v6032 >> 0x3c)
  t207 = (v6041 >> 0x20)
  t208 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t209 = (v6050 ^ v6028)
  t210 = (v6057 * v6019)
  t211 = (v6064 ^ v4591)
  t212 = (v6068 - v5941)
  t213 = (v6125 + v6117)
  t214 = (v6228 - v5941)
  t215 = (v6262 + v6254)
  t216 = (v5941 + v5656)
  t217 = (v6304 + v6296)
  t218 = zext<?>(v6367)
  t219 = (v5669 - v6368)
  t220 = (v6413 * v6375)
  t221 = (v6368 + v6415)
  t222 = -(v6419)
  t223 = (v6375 - v6441)
  t224 = (v6365 >> 0x4)
  t225 = (v6657 - v6639)
  t226 = (v6667 * v6659)
  t227 = (v6669 + v6639)
  t228 = (v6679 - v6675)
  t229 = (v6673 - v6701)
  t230 = zext<?>(v6732)
  t231 = zext<?>(v6737)
  t232 = zext<?>(v6745)
  t233 = zext<?>(v6754)
  t234 = zext<?>(v6761)
  t235 = (v6770 >> 0x18)
  t236 = (v6730 >> 0x18)
  t237 = zext<?>(v6786)
  t238 = zext<?>(v6819)
  t239 = zext<?>(v6822)
  t240 = zext<?>(v6830)
  t241 = zext<?>(v6838)
  t242 = (v6846 >> 0x19)
  t243 = (v6855 >> 0x19)
  t244 = zext<?>(v6864)
  t245 = zext<?>(v6867)
  t246 = zext<?>(v6875)
  t247 = concat(0x0, (((~(v6893) & ~(v6897)) == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, (((~(v6910) & ~(v6914)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6918)
  t250 = zext<?>(v6929)
  t251 = zext<?>(v6938)
  t252 = (v6939 << 0x19)
  t253 = (v6949 | v6839)
  t254 = (v6974 >> 0x31)
  t255 = (v6983 >> 0x31)
  t256 = zext<?>(v6992)
  t257 = zext<?>(v7002)
  t258 = zext<?>(v7010)
  t259 = (v7018 >> 0x32)
  t260 = (v6735 >> 0x32)
  t261 = concat(0x0, (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7051)
  t263 = concat(0x0, ((v7072 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v7076)
  t265 = zext<?>(v7084)
  t266 = concat(0x0, (((~(v7101) & ~(v7105)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7109)
  t268 = zext<?>(v7118)
  t269 = concat(0x0, ((v7139 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v7143)
  t271 = zext<?>(v7151)
  t272 = zext<?>(v7159)
  t273 = zext<?>(v7168)
  t274 = zext<?>(v7177)
  t275 = zext<?>(v7186)
  t276 = (v7187 << 0x32)
  t277 = (v7204 & v7202)
  t278 = (v7206 | v7195)
  t279 = (v7213 - v6809)
  t280 = zext<?>(v7298)
  t281 = zext<?>(v7306)
  t282 = zext<?>(v7348)
  t283 = (v7381 >> 0x17)
  t284 = zext<?>(v7390)
  t285 = zext<?>(v7393)
  t286 = concat(0x0, (((~(v7410) & ~(v7414)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((~(v7427) & ~(v7431)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7435)
  t289 = zext<?>(v7446)
  t290 = zext<?>(v7454)
  t291 = zext<?>(v7463)
  t292 = zext<?>(v7474)
  t293 = (v7464 << 0x17)
  t294 = (v7505 >> 0x2e)
  t295 = zext<?>(v7518)
  t296 = concat(0x0, (((~(v7535) & ~(v7539)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7543)
  t298 = concat(0x0, ((v7564 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v7568)
  t300 = zext<?>(v7576)
  t301 = concat(0x0, (((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7618)
  t303 = zext<?>(v7627)
  t304 = concat(0x0, ((v7648 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v7652)
  t306 = zext<?>(v7660)
  t307 = zext<?>(v7668)
  t308 = zext<?>(v7677)
  t309 = zext<?>(v7686)
  t310 = zext<?>(v7695)
  t311 = (v7704 & v7489)
  t312 = (v7696 << 0x2e)
  t313 = (v7706 | v7713)
  t314 = (v7747 - v7720)
  t315 = zext<?>(v7794)
  t316 = (v7815 >> 0x19)
  t317 = zext<?>(v7844)
  t318 = zext<?>(v7847)
  t319 = concat(0x0, (((~(v7864) & ~(v7868)) == 1) ? 0x1 : 0x0))
  t320 = concat(0x0, (((~(v7881) & ~(v7885)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v7891)
  t322 = zext<?>(v7902)
  t323 = zext<?>(v7910)
  t324 = zext<?>(v7919)
  t325 = zext<?>(v7930)
  t326 = (v7920 << 0x19)
  t327 = (v7813 >> 0x32)
  t328 = zext<?>(v7990)
  t329 = concat(0x0, (((~(v8007) & ~(v8011)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v8032)
  t331 = concat(0x0, ((v8053 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v8057)
  t333 = zext<?>(v8065)
  t334 = concat(0x0, (((~(v8082) & ~(v8086)) == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v8133)
  t336 = zext<?>(v8142)
  t337 = concat(0x0, ((v8163 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v8167)
  t339 = zext<?>(v8175)
  t340 = zext<?>(v8183)
  t341 = zext<?>(v8194)
  t342 = zext<?>(v8203)
  t343 = zext<?>(v8212)
  t344 = (v7945 & v8221)
  t345 = (v8213 << 0x32)
  t346 = (v8223 | v8230)
  t347 = (v8237 - v7720)
  t348 = (v7775 + v7720)
  t349 = (v8244 - v7775)
  t350 = (v8332 ^ v5710)
  t351 = (v8347 - v8349)
  t352 = (v8359 - v8340)
  t353 = (v8382 * v8361)
  t354 = -(v8340)
  t355 = (v8401 - v8384)
  t356 = (v8447 * v8380)
  t357 = (v8453 + v8449)
  t358 = (v8474 * v8351)
  t359 = -(v8349)
  t360 = (v8481 + v8349)
  t361 = (v8487 - v8481)
  t362 = (v8351 - v8481)
  t363 = (v8560 + v8558)
  t364 = (v8581 - v8562)
  t365 = (v8605 + v8597)
  t366 = (v8638 - v8619)
  t367 = (v8654 + v8662)
  t368 = -(v8670)
  t369 = (v8706 * v8713)
  t370 = (v8713 + v8698)
  t371 = (v8715 + v8698)
  t372 = (v8863 + v8340)
  t373 = (v8867 - v8863)
  t374 = (v8978 - v8619)
  t375 = (v8998 + v8996)
  t376 = (v9024 + v9016)
  t377 = (v9059 + v5840)
  t378 = (v9086 * v5771)
  t379 = (v9100 + v9092)
  t380 = (v9128 + v9136)
  t381 = (v9088 + v2794)
  t382 = (v9206 + v9198)
  t383 = (v9208 + v6329)
  t384 = (v9366 * v9364)
  t385 = (v9372 >> 0x20)
  t386 = (v9381 >> 0x3c)
  t387 = (v9374 >> (zext<64>(extract<7:0>(v9383)) & 0x3f))
  t388 = (v9390 ^ v9368)
  t389 = (v9397 * v9364)
  t390 = (v9404 ^ v9308)
  t391 = (v9258 << 0x4)
  t392 = (v9415 | v9362)
  t393 = concat(extract<63:8>(v9302), 0x0)
  t394 = (v9433 * v9408)
  t395 = (v9439 ^ v9308)
  t396 = (v9441 ^ v9435)
  t397 = (v9455 * v9408)
  t398 = (v9461 - v9457)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<31:0>(v2945)
  t484 = extract<63:56>(v2943)
  t485 = extract<55:48>(v2943)
  t486 = extract<47:40>(v2943)
  t487 = extract<39:32>(v2943)
  t488 = extract<31:24>(v2943)
  t489 = extract<23:16>(v2943)
  t490 = extract<15:8>(v2943)
  t491 = (((extract<7:0>(v2945) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934))))) & (extract<7:0>(v2945) ^ 0x95)) ^ (((v3259 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2945) ^ extract<7:0>(v2934)) & (extract<7:0>(v2945) ^ 0x95)) ^ extract<7:0>(v2934)))))
  t492 = zext<?>(v3336)
  t493 = extract<63:56>(v3338)
  t494 = extract<55:48>(v3338)
  t495 = extract<47:40>(v3338)
  t496 = extract<39:32>(v3338)
  t497 = extract<31:24>(v3337)
  t498 = extract<23:16>(v3337)
  t499 = extract<15:8>(v3337)
  t500 = extract<63:56>(v3977)
  t501 = extract<55:48>(v3977)
  t502 = extract<47:40>(v3977)
  t503 = extract<39:32>(v3977)
  t504 = extract<31:24>(v3977)
  t505 = extract<23:16>(v3977)
  t506 = extract<15:8>(v3977)
  t507 = extract<63:56>(v3891)
  t508 = extract<55:48>(v3891)
  t509 = extract<47:40>(v3891)
  t510 = extract<39:32>(v3891)
  t511 = extract<31:24>(v3891)
  t512 = extract<23:16>(v3891)
  t513 = extract<15:8>(v3891)
  t514 = extract<63:56>(v4086)
  t515 = extract<55:48>(v4086)
  t516 = extract<47:40>(v4086)
  t517 = extract<39:32>(v4086)
  t518 = extract<31:24>(v4086)
  t519 = extract<23:16>(v4086)
  t520 = extract<15:8>(v4086)
  t521 = (v4157 - v4164)
  t522 = extract<63:56>(v4203)
  t523 = extract<55:48>(v4203)
  t524 = extract<47:40>(v4203)
  t525 = extract<39:32>(v4203)
  t526 = extract<31:24>(v4203)
  t527 = extract<23:16>(v4203)
  t528 = extract<15:8>(v4203)
  t529 = (v4615 - v4622)
  t530 = extract<31:0>(v4639)
  t531 = extract<63:56>(v4546)
  t532 = extract<55:48>(v4546)
  t533 = extract<47:40>(v4546)
  t534 = extract<39:32>(v4546)
  t535 = extract<31:24>(v4546)
  t536 = extract<23:16>(v4546)
  t537 = extract<15:8>(v4546)
  t538 = extract<63:56>(v4591)
  t539 = extract<55:48>(v4591)
  t540 = extract<47:40>(v4591)
  t541 = extract<39:32>(v4591)
  t542 = extract<31:24>(v4591)
  t543 = extract<23:16>(v4591)
  t544 = extract<15:8>(v4591)
  t545 = (v4712 - v4730)
  t546 = (v4798 - v4805)
  t547 = extract<31:0>(v4822)
  t548 = (extract<31:0>(v4822) & extract<31:0>(v4747))
  t549 = extract<63:56>(v4985)
  t550 = extract<55:48>(v4985)
  t551 = extract<47:40>(v4985)
  t552 = extract<39:32>(v4985)
  t553 = extract<31:24>(v4985)
  t554 = extract<23:16>(v4985)
  t555 = extract<15:8>(v4985)
  t556 = extract<63:56>(v5006)
  t557 = extract<55:48>(v5006)
  t558 = extract<47:40>(v5006)
  t559 = extract<39:32>(v5006)
  t560 = extract<31:24>(v5006)
  t561 = extract<23:16>(v5006)
  t562 = extract<15:8>(v5006)
  t563 = extract<63:56>(v5578)
  t564 = extract<55:48>(v5578)
  t565 = extract<47:40>(v5578)
  t566 = extract<39:32>(v5578)
  t567 = extract<31:24>(v5578)
  t568 = extract<23:16>(v5578)
  t569 = extract<15:8>(v5578)
  t570 = extract<63:56>(v5671)
  t571 = extract<55:48>(v5671)
  t572 = extract<47:40>(v5671)
  t573 = extract<39:32>(v5671)
  t574 = extract<31:24>(v5671)
  t575 = extract<23:16>(v5671)
  t576 = extract<15:8>(v5671)
  t577 = extract<63:56>(v5684)
  t578 = extract<55:48>(v5684)
  t579 = extract<47:40>(v5684)
  t580 = extract<39:32>(v5684)
  t581 = extract<31:24>(v5684)
  t582 = extract<23:16>(v5684)
  t583 = extract<15:8>(v5684)
  t584 = extract<63:56>(v5697)
  t585 = extract<55:48>(v5697)
  t586 = extract<47:40>(v5697)
  t587 = extract<39:32>(v5697)
  t588 = extract<31:24>(v5697)
  t589 = extract<23:16>(v5697)
  t590 = extract<15:8>(v5697)
  t591 = extract<63:56>(v5710)
  t592 = extract<55:48>(v5710)
  t593 = extract<47:40>(v5710)
  t594 = extract<39:32>(v5710)
  t595 = extract<31:24>(v5710)
  t596 = extract<23:16>(v5710)
  t597 = extract<15:8>(v5710)
  t598 = extract<63:56>(v5736)
  t599 = extract<55:48>(v5736)
  t600 = extract<47:40>(v5736)
  t601 = extract<39:32>(v5736)
  t602 = extract<31:24>(v5736)
  t603 = extract<23:16>(v5736)
  t604 = extract<15:8>(v5736)
  t605 = (extract<31:0>(v5768) & extract<31:0>(v5766))
  t606 = extract<63:56>(v5771)
  t607 = extract<55:48>(v5771)
  t608 = extract<47:40>(v5771)
  t609 = extract<39:32>(v5771)
  t610 = extract<31:24>(v5770)
  t611 = extract<23:16>(v5770)
  t612 = extract<15:8>(v5770)
  t613 = extract<63:56>(v5840)
  t614 = extract<55:48>(v5840)
  t615 = extract<47:40>(v5840)
  t616 = extract<39:32>(v5840)
  t617 = extract<31:24>(v5840)
  t618 = extract<23:16>(v5840)
  t619 = extract<15:8>(v5840)
  t620 = extract<63:56>(v6329)
  t621 = extract<55:48>(v6329)
  t622 = extract<47:40>(v6329)
  t623 = extract<39:32>(v6329)
  t624 = extract<31:24>(v6329)
  t625 = extract<23:16>(v6329)
  t626 = extract<15:8>(v6329)
  t627 = (0xf & extract<31:0>(v6365))
  t628 = extract<63:56>(v6603)
  t629 = extract<55:48>(v6603)
  t630 = extract<47:40>(v6603)
  t631 = extract<39:32>(v6603)
  t632 = extract<31:24>(v6603)
  t633 = extract<23:16>(v6603)
  t634 = extract<15:8>(v6603)
  t635 = extract<63:56>(v6639)
  t636 = extract<55:48>(v6639)
  t637 = extract<47:40>(v6639)
  t638 = extract<39:32>(v6639)
  t639 = extract<31:24>(v6639)
  t640 = extract<23:16>(v6639)
  t641 = extract<15:8>(v6639)
  t642 = extract<63:56>(v6709)
  t643 = extract<55:48>(v6709)
  t644 = extract<47:40>(v6709)
  t645 = extract<39:32>(v6709)
  t646 = extract<31:24>(v6709)
  t647 = extract<23:16>(v6709)
  t648 = extract<15:8>(v6709)
  t649 = extract<31:0>(v6730)
  t650 = (v6732 & extract<31:0>(v6735))
  t651 = (v6737 + v6737)
  t652 = extract<31:0>((v6677 + v6735))
  t653 = (v6754 - v6745)
  t654 = (extract<31:0>(v6779) & extract<31:0>(v6772))
  t655 = extract<31:0>(v6757)
  t656 = (v6819 & 0x1ffffff)
  t657 = (v6754 & 0x1ffffff)
  t658 = (v6761 & 0x1ffffff)
  t659 = extract<31:0>(v6857)
  t660 = (v6864 & 0x1ffffff)
  t661 = (extract<31:0>(v6857) + extract<31:0>(v6848))
  t662 = (v6822 - v6830)
  t663 = (v6838 - v6830)
  t664 = (v6875 + extract<31:0>(v6899))
  t665 = (v6918 - v6786)
  t666 = (v6929 - extract<31:0>(v6916))
  t667 = extract<63:56>(v6956)
  t668 = extract<55:48>(v6956)
  t669 = extract<47:40>(v6956)
  t670 = extract<39:32>(v6956)
  t671 = extract<31:24>(v6956)
  t672 = extract<23:16>(v6956)
  t673 = extract<15:8>(v6956)
  t674 = (extract<31:0>(v6985) & extract<31:0>(v6976))
  t675 = (v6918 & 0x1ffffff)
  t676 = (v6938 & 0x1ffffff)
  t677 = (v6867 - v7002)
  t678 = (extract<31:0>(v6848) + extract<31:0>(v6899))
  t679 = (v7051 & 0x1ffffff)
  t680 = (extract<31:0>(v7074) & extract<31:0>(v6899))
  t681 = (v7076 | extract<31:0>(v7049))
  t682 = (v7010 - v7002)
  t683 = (v6786 + extract<31:0>(v6916))
  t684 = -(v7109)
  t685 = (v7118 & 0x1ffffff)
  t686 = (extract<31:0>(v7141) & extract<31:0>(v6916))
  t687 = (v7143 | extract<31:0>(v7107))
  t688 = (v7151 + v6992)
  t689 = (extract<31:0>(v7027) + extract<31:0>(v7020))
  t690 = (v7168 + v7084)
  t691 = (v7177 - v7159)
  t692 = extract<63:56>(v7213)
  t693 = extract<55:48>(v7213)
  t694 = extract<47:40>(v7213)
  t695 = extract<39:32>(v7213)
  t696 = extract<31:24>(v7213)
  t697 = extract<23:16>(v7213)
  t698 = extract<15:8>(v7213)
  t699 = extract<63:56>(v7273)
  t700 = extract<55:48>(v7273)
  t701 = extract<47:40>(v7273)
  t702 = extract<39:32>(v7273)
  t703 = extract<31:24>(v7273)
  t704 = extract<23:16>(v7273)
  t705 = extract<15:8>(v7273)
  t706 = extract<31:0>(v7296)
  t707 = extract<31:24>(v7296)
  t708 = extract<23:16>(v7296)
  t709 = extract<15:8>(v7296)
  t710 = (v7306 & 0x7fffff)
  t711 = extract<31:0>(v7383)
  t712 = -(v7348)
  t713 = (v7390 + extract<31:0>(v7416))
  t714 = (v7435 & 0x7fffff)
  t715 = (v7435 - v7393)
  t716 = (v7454 - extract<31:0>(v7433))
  t717 = (v7463 & 0x7fffff)
  t718 = extract<31:0>(v7509)
  t719 = -(v7446)
  t720 = (extract<31:0>(v7383) + extract<31:0>(v7416))
  t721 = (v7543 & 0x7fffff)
  t722 = (extract<31:0>(v7566) & extract<31:0>(v7416))
  t723 = (v7568 | extract<31:0>(v7541))
  t724 = (v7474 - v7446)
  t725 = (v7393 + extract<31:0>(v7433))
  t726 = -(v7618)
  t727 = (v7627 & 0x7fffff)
  t728 = (extract<31:0>(v7650) & extract<31:0>(v7433))
  t729 = (v7652 | extract<31:0>(v7616))
  t730 = (v7660 + v7518)
  t731 = (v7677 + v7576)
  t732 = (v7686 - v7668)
  t733 = extract<63:56>(v7749)
  t734 = extract<55:48>(v7749)
  t735 = extract<47:40>(v7749)
  t736 = extract<39:32>(v7749)
  t737 = extract<31:24>(v7749)
  t738 = extract<23:16>(v7749)
  t739 = extract<15:8>(v7749)
  t740 = (v7306 & 0x1ffffff)
  t741 = extract<31:0>(v7817)
  t742 = -(v7794)
  t743 = (v7844 + extract<31:0>(v7870))
  t744 = (v7891 & 0x1ffffff)
  t745 = (v7891 - v7847)
  t746 = (v7910 - extract<31:0>(v7889))
  t747 = (v7919 & 0x1ffffff)
  t748 = extract<63:56>(v7952)
  t749 = extract<55:48>(v7952)
  t750 = extract<47:40>(v7952)
  t751 = extract<39:32>(v7952)
  t752 = extract<31:24>(v7952)
  t753 = extract<23:16>(v7952)
  t754 = extract<15:8>(v7952)
  t755 = extract<31:0>(v7952)
  t756 = -(v7902)
  t757 = (extract<31:0>(v7817) + extract<31:0>(v7870))
  t758 = (v8032 & 0x1ffffff)
  t759 = (extract<31:0>(v8055) & extract<31:0>(v7870))
  t760 = (v8057 | extract<31:0>(v8013))
  t761 = (v7930 - v7902)
  t762 = extract<63:56>(v8090)
  t763 = extract<55:48>(v8090)
  t764 = extract<47:40>(v8090)
  t765 = extract<39:32>(v8090)
  t766 = extract<31:24>(v8090)
  t767 = extract<23:16>(v8090)
  t768 = extract<15:8>(v8090)
  t769 = extract<63:56>(v8103)
  t770 = extract<55:48>(v8103)
  t771 = extract<47:40>(v8103)
  t772 = extract<39:32>(v8103)
  t773 = extract<31:24>(v8103)
  t774 = extract<23:16>(v8103)
  t775 = extract<15:8>(v8103)
  t776 = extract<63:56>(v8116)
  t777 = extract<55:48>(v8116)
  t778 = extract<47:40>(v8116)
  t779 = extract<39:32>(v8116)
  t780 = extract<31:24>(v8116)
  t781 = extract<23:16>(v8116)
  t782 = extract<15:8>(v8116)
  t783 = (v7847 + extract<31:0>(v7889))
  t784 = -(v8133)
  t785 = (v8142 & 0x1ffffff)
  t786 = (extract<31:0>(v8165) & extract<31:0>(v7889))
  t787 = (v8167 | extract<31:0>(v8131))
  t788 = (v8175 + v7990)
  t789 = (v8194 + v8065)
  t790 = (v8203 - v8183)
  t791 = extract<63:56>(v8300)
  t792 = extract<55:48>(v8300)
  t793 = extract<47:40>(v8300)
  t794 = extract<39:32>(v8300)
  t795 = extract<31:24>(v8300)
  t796 = extract<23:16>(v8300)
  t797 = extract<15:8>(v8300)
  t798 = extract<63:56>(v8361)
  t799 = extract<55:48>(v8361)
  t800 = extract<47:40>(v8361)
  t801 = extract<39:32>(v8361)
  t802 = extract<31:24>(v8361)
  t803 = extract<23:16>(v8361)
  t804 = extract<15:8>(v8361)
  t805 = extract<63:56>(v8384)
  t806 = extract<55:48>(v8384)
  t807 = extract<47:40>(v8384)
  t808 = extract<39:32>(v8384)
  t809 = extract<31:24>(v8384)
  t810 = extract<23:16>(v8384)
  t811 = extract<15:8>(v8384)
  t812 = extract<63:56>(v8409)
  t813 = extract<55:48>(v8409)
  t814 = extract<47:40>(v8409)
  t815 = extract<39:32>(v8409)
  t816 = extract<31:24>(v8409)
  t817 = extract<23:16>(v8409)
  t818 = extract<15:8>(v8409)
  t819 = extract<63:56>(v8539)
  t820 = extract<55:48>(v8539)
  t821 = extract<47:40>(v8539)
  t822 = extract<39:32>(v8539)
  t823 = extract<31:24>(v8539)
  t824 = extract<23:16>(v8539)
  t825 = extract<15:8>(v8539)
  t826 = extract<63:56>(v8562)
  t827 = extract<55:48>(v8562)
  t828 = extract<47:40>(v8562)
  t829 = extract<39:32>(v8562)
  t830 = extract<31:24>(v8562)
  t831 = extract<23:16>(v8562)
  t832 = extract<15:8>(v8562)
  t833 = extract<63:56>(v8619)
  t834 = extract<55:48>(v8619)
  t835 = extract<47:40>(v8619)
  t836 = extract<39:32>(v8619)
  t837 = extract<31:24>(v8619)
  t838 = extract<23:16>(v8619)
  t839 = extract<15:8>(v8619)
  t840 = extract<63:56>(v8789)
  t841 = extract<55:48>(v8789)
  t842 = extract<47:40>(v8789)
  t843 = extract<39:32>(v8789)
  t844 = extract<31:24>(v8789)
  t845 = extract<23:16>(v8789)
  t846 = extract<15:8>(v8789)
  t847 = extract<63:56>(v8959)
  t848 = extract<55:48>(v8959)
  t849 = extract<47:40>(v8959)
  t850 = extract<39:32>(v8959)
  t851 = extract<31:24>(v8959)
  t852 = extract<23:16>(v8959)
  t853 = extract<15:8>(v8959)
  t854 = extract<63:56>(v9038)
  t855 = extract<55:48>(v9038)
  t856 = extract<47:40>(v9038)
  t857 = extract<39:32>(v9038)
  t858 = extract<31:24>(v9038)
  t859 = extract<23:16>(v9038)
  t860 = extract<15:8>(v9038)
  t861 = extract<63:56>(v9067)
  t862 = extract<55:48>(v9067)
  t863 = extract<47:40>(v9067)
  t864 = extract<39:32>(v9067)
  t865 = extract<31:24>(v9067)
  t866 = extract<23:16>(v9067)
  t867 = extract<15:8>(v9067)
  t868 = extract<63:56>(v9272)
  t869 = extract<55:48>(v9272)
  t870 = extract<47:40>(v9272)
  t871 = extract<39:32>(v9272)
  t872 = extract<31:24>(v9272)
  t873 = extract<23:16>(v9272)
  t874 = extract<15:8>(v9272)
  t875 = extract<63:56>(v9302)
  t876 = extract<55:48>(v9302)
  t877 = extract<47:40>(v9302)
  t878 = extract<39:32>(v9302)
  t879 = extract<31:24>(v9302)
  t880 = extract<23:16>(v9302)
  t881 = extract<15:8>(v9302)
  t882 = extract<7:0>(v9457)
  t883 = (0x2 * extract<7:0>(v9457))
  t884 = (0x3 * extract<7:0>(v9457))
  t885 = (0x4 * extract<7:0>(v9457))
  t886 = (0x5 * extract<7:0>(v9457))
  t887 = (0x6 * extract<7:0>(v9457))
  t888 = (0x7 * extract<7:0>(v9457))
  t889 = (0x8 * extract<7:0>(v9457))
  t890 = (0x9 * extract<7:0>(v9457))
  t891 = (0xa * extract<7:0>(v9457))
  t892 = (0xb * extract<7:0>(v9457))
  t893 = (0xc * extract<7:0>(v9457))
  t894 = (0xd * extract<7:0>(v9457))
  t895 = (0xe * extract<7:0>(v9457))
  t896 = (0xf * extract<7:0>(v9457))
  t897 = (0x10 * extract<7:0>(v9457))
  t898 = (0x11 * extract<7:0>(v9457))
  t899 = (0x12 * extract<7:0>(v9457))
  t900 = (0x13 * extract<7:0>(v9457))
  t901 = (0x14 * extract<7:0>(v9457))
  t902 = (0x15 * extract<7:0>(v9457))
  t903 = (0x16 * extract<7:0>(v9457))
  t904 = (0x17 * extract<7:0>(v9457))
  t905 = (0x18 * extract<7:0>(v9457))
  t906 = (0x19 * extract<7:0>(v9457))
  t907 = (0x1a * extract<7:0>(v9457))
  t908 = (0x1b * extract<7:0>(v9457))
  t909 = (0x1c * extract<7:0>(v9457))
  t910 = (0x1d * extract<7:0>(v9457))
  t911 = (0x1e * extract<7:0>(v9457))
  t912 = (0x1f * extract<7:0>(v9457))
  t913 = (0x20 * extract<7:0>(v9457))
  t914 = (0x21 * extract<7:0>(v9457))
  t915 = (0x22 * extract<7:0>(v9457))
  t916 = (0x23 * extract<7:0>(v9457))
  t917 = (0x24 * extract<7:0>(v9457))
  t918 = (0x25 * extract<7:0>(v9457))
  t919 = (0x26 * extract<7:0>(v9457))
  t920 = (0x27 * extract<7:0>(v9457))
  t921 = (0x28 * extract<7:0>(v9457))
  t922 = (0x29 * extract<7:0>(v9457))
  t923 = (0x2a * extract<7:0>(v9457))
  t924 = (0x2b * extract<7:0>(v9457))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cf2c4c: mov rax, qword ptr [r12]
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
    rax = v3803;

    // 0x140e041c8: mov rbx, qword ptr [r13 + 0x158]
    rbx = v2059;

    // 0x140e041d9: mov rdi, rbx
    rdi = v3830;

    // 0x140e041dc: xor rdi, rsi
    rdi = t55;

    // 0x140e041df: imul rdi, rsi
    rdi = t56;

    // 0x140e041e3: mov rcx, rdi
    rcx = v3843;

    // 0x140e041e6: shr rcx, 0x3c
    rcx = t57;

    // 0x140e041ea: mov r10, rdi
    r10 = v3843;

    // 0x140e041ed: shr r10, 0x20
    r10 = t58;

    // 0x140e041f1: shr r10, cl
    r10 = t59;

    // 0x140e04201: mov r9, rcx
    r9 = v3874;

    // 0x140e04204: xor r10, rdi
    r10 = t60;

    // 0x140e04207: imul r10, rsi
    r10 = t61;

    // 0x140e04215: mov rsi, rbx
    rsi = v3830;

    // 0x140e04218: xor rsi, rax
    rsi = t62;

    // 0x140e0421b: imul rsi, rax
    rsi = t63;

    // 0x140e0421f: mov rcx, rsi
    rcx = v3906;

    // 0x140e04222: shr rcx, 0x3c
    rcx = t64;

    // 0x140e04226: mov rdi, rsi
    rdi = v3906;

    // 0x140e04229: shr rdi, 0x20
    rdi = t65;

    // 0x140e0422d: shr rdi, cl
    rdi = t66;

    // 0x140e04230: xor rdi, rsi
    rdi = t67;

    // 0x140e04233: imul rdi, rax
    rdi = t68;

    // 0x140e0423f: xor rdi, r10
    rdi = t69;

    // 0x140e0424e: xor rax, rdi
    rax = t70;

    // 0x140e04255: setne cl
    rcx = t71;

    // 0x140e04269: mov rsi, rbx
    rsi = v3830;

    // 0x140e0426c: xor rsi, rax
    rsi = t72;

    // 0x140e0426f: imul rsi, rax
    rsi = t73;

    // 0x140e04273: mov rcx, rsi
    rcx = v4019;

    // 0x140e04276: shr rcx, 0x3c
    rcx = t74;

    // 0x140e0427a: mov rdi, rsi
    rdi = v4019;

    // 0x140e0427d: shr rdi, 0x20
    rdi = t75;

    // 0x140e04281: shr rdi, cl
    rdi = t76;

    // 0x140e04284: xor rdi, rsi
    rdi = t77;

    // 0x140e04287: imul rdi, rax
    rdi = t78;

    // 0x140e0428b: xor rdi, r10
    rdi = t79;

    // 0x140e042a2: xor rax, rdi
    rax = t80;

    // 0x140e042a9: setne r12b
    r12 = t81;

    // 0x140e042b7: mov rdi, rbx
    rdi = v3830;

    // 0x140e042ba: xor rdi, rsi
    rdi = t82;

    // 0x140e042bd: imul rdi, rsi
    rdi = t83;

    // 0x140e042c1: mov rcx, rdi
    rcx = v4117;

    // 0x140e042c4: shr rcx, 0x3c
    rcx = t84;

    // 0x140e042c8: mov r9, rdi
    r9 = v4117;

    // 0x140e042cb: shr r9, 0x20
    r9 = t85;

    // 0x140e042cf: shr r9, cl
    r9 = t86;

    // 0x140e042d2: xor r9, rdi
    r9 = t87;

    // 0x140e042d5: imul r9, rsi
    r9 = t88;

    // 0x140e042d9: xor r9, r10
    r9 = t89;

    // 0x140e042ee: sete al
    rax = t90;

    // 0x140e042f5: setne r11b
    r11 = t91;

    // 0x140e042f9: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x140e04307: mov rdi, rax
    rdi = v4203;

    // 0x140e0430a: xor rdi, r14
    rdi = t92;

    // 0x140e0430d: imul rdi, r14
    rdi = t93;

    // 0x140e04311: mov rcx, rdi
    rcx = v4216;

    // 0x140e04314: shr rcx, 0x3c
    rcx = t94;

    // 0x140e04318: mov rsi, rdi
    rsi = v4216;

    // 0x140e0431b: shr rsi, 0x20
    rsi = t95;

    // 0x140e0431f: shr rsi, cl
    rsi = t96;

    // 0x140e04322: xor rsi, rdi
    rsi = t97;

    // 0x140e0432f: mov rdi, rax
    rdi = v4203;

    // 0x140e04332: xor rdi, r13
    rdi = t98;

    // 0x140e04335: imul rdi, r13
    rdi = t99;

    // 0x140e04339: mov rcx, rdi
    rcx = v4263;

    // 0x140e0433c: shr rcx, 0x3c
    rcx = t100;

    // 0x140e04340: mov r15, rdi
    r15 = v4263;

    // 0x140e04343: shr r15, 0x20
    r15 = t101;

    // 0x140e04347: shr r15, cl
    r15 = t102;

    // 0x140e0434a: imul rsi, r14
    rsi = t103;

    // 0x140e0434e: xor r15, rdi
    r15 = t104;

    // 0x140e04351: imul r15, r13
    r15 = t105;

    // 0x140e04355: xor rsi, r15
    rsi = t106;

    // 0x140e04362: mov r14, rax
    r14 = v4203;

    // 0x140e0436c: xor r14, rdi
    r14 = t107;

    // 0x140e0436f: imul r14, rdi
    r14 = t108;

    // 0x140e04373: mov rcx, r14
    rcx = v4336;

    // 0x140e04376: shr rcx, 0x3c
    rcx = t109;

    // 0x140e0437a: mov r13, r14
    r13 = v4336;

    // 0x140e0437d: shr r13, 0x20
    r13 = t110;

    // 0x140e04381: shr r13, cl
    r13 = t111;

    // 0x140e0438e: xor rcx, rsi
    rcx = t112;

    // 0x140e04391: xor r13, r14
    r13 = t113;

    // 0x140e04394: imul r13, rdi
    r13 = t114;

    // 0x140e04398: xor r13, r15
    r13 = t115;

    // 0x140e043a5: xor rsi, r13
    rsi = t116;

    // 0x140e043a8: or rsi, rcx
    rsi = t117;

    // 0x140e043b5: mov r14, rax
    r14 = v4203;

    // 0x140e043b8: xor r14, rdi
    r14 = t118;

    // 0x140e043bb: imul r14, rdi
    r14 = t119;

    // 0x140e043bf: mov rcx, r14
    rcx = v4419;

    // 0x140e043c2: shr rcx, 0x3c
    rcx = t120;

    // 0x140e043c6: mov r13, r14
    r13 = v4419;

    // 0x140e043c9: shr r13, 0x20
    r13 = t121;

    // 0x140e043cd: shr r13, cl
    r13 = t122;

    // 0x140e043d0: xor r13, r14
    r13 = t123;

    // 0x140e043d3: imul r13, rdi
    r13 = t124;

    // 0x140e043d7: xor r13, r15
    r13 = t125;

    // 0x140e043e4: xor rcx, r13
    rcx = t126;

    // 0x140e043ea: or rcx, rsi
    rcx = t127;

    // 0x140e043ed: sete r10b
    r10 = t128;

    // 0x140e043fb: mov rdi, rbx
    rdi = v3830;

    // 0x140e043fe: xor rdi, rsi
    rdi = t129;

    // 0x140e04401: imul rdi, rsi
    rdi = t130;

    // 0x140e04405: mov rcx, rdi
    rcx = v4502;

    // 0x140e04408: shr rcx, 0x3c
    rcx = t131;

    // 0x140e0440c: mov r14, rdi
    r14 = v4502;

    // 0x140e0440f: shr r14, 0x20
    r14 = t132;

    // 0x140e04413: shr r14, cl
    r14 = t133;

    // 0x140e04416: xor r14, rdi
    r14 = t134;

    // 0x140e04419: imul r14, rsi
    r14 = t135;

    // 0x140e04427: mov r13, rbx
    r13 = v3830;

    // 0x140e0442a: mov rsi, rbx
    rsi = v3830;

    // 0x140e0442d: xor r13, rdi
    r13 = t136;

    // 0x140e04430: imul r13, rdi
    r13 = t137;

    // 0x140e04434: mov rcx, r13
    rcx = v4555;

    // 0x140e04437: shr rcx, 0x3c
    rcx = t138;

    // 0x140e0443b: mov r9, r13
    r9 = v4555;

    // 0x140e0443e: shr r9, 0x20
    r9 = t139;

    // 0x140e04442: shr r9, cl
    r9 = t140;

    // 0x140e04445: xor r9, r13
    r9 = t141;

    // 0x140e04448: imul r9, rdi
    r9 = t142;

    // 0x140e0444c: mov r8, qword ptr [rbp - 0x30]
    r8 = v2856;

    // 0x140e0445a: xor r14, r9
    r14 = t143;

    // 0x140e0446c: sete bl
    rbx = t144;

    // 0x140e0447f: mov r13, rsi
    r13 = v4546;

    // 0x140e04482: mov rax, rsi
    rax = v4546;

    // 0x140e0448c: xor r13, rdi
    r13 = t145;

    // 0x140e0448f: imul r13, rdi
    r13 = t146;

    // 0x140e04493: mov rcx, r13
    rcx = v4672;

    // 0x140e04496: shr rcx, 0x3c
    rcx = t147;

    // 0x140e0449a: mov r14, r13
    r14 = v4672;

    // 0x140e0449d: shr r14, 0x20
    r14 = t148;

    // 0x140e044a1: shr r14, cl
    r14 = t149;

    // 0x140e044a4: xor r14, r13
    r14 = t150;

    // 0x140e044a7: imul r14, rdi
    r14 = t151;

    // 0x140e044ab: xor r14, r9
    r14 = t152;

    // 0x140e044c5: sete r13b
    r13 = t153;

    // 0x140e044d3: xor rax, rdi
    rax = t154;

    // 0x140e044d6: imul rax, rdi
    rax = t155;

    // 0x140e044da: mov rcx, rax
    rcx = v4758;

    // 0x140e044dd: shr rcx, 0x3c
    rcx = t156;

    // 0x140e044e1: mov r14, rax
    r14 = v4758;

    // 0x140e044e4: shr r14, 0x20
    r14 = t157;

    // 0x140e044e8: shr r14, cl
    r14 = t158;

    // 0x140e044eb: xor r14, rax
    r14 = t159;

    // 0x140e044ee: imul r14, rdi
    r14 = t160;

    // 0x140e044f2: xor r14, r9
    r14 = t161;

    // 0x140e04504: sete cl
    rcx = t162;

    // 0x140e0450a: mov rax, qword ptr [rbp - 0x98]
    rax = v3995;

    // 0x140e04511: or rax, r11
    rax = t163;

    // 0x140e04514: or r12, rax
    r12 = t164;

    // 0x140e04517: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3399;

    // 0x140e0451d: and ecx, r13d
    rcx = t165;

    // 0x140e0452c: or rdx, r12
    rdx = v4840;

    // 0x140e0452f: or rdx, rcx
    rdx = v4894;

    // 0x140e0453a: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x140e04544: or rax, rdx
    rax = v4901;

    // 0x140e04547: mov r10, qword ptr [rbp - 0x28]
    r10 = v3338;

    // 0x140e0454b: mov ecx, r10d
    rcx = t52;

    // 0x140e04551: mov rbx, r8
    rbx = v4595;

    // 0x140e04554: or rax, rcx
    rax = v4935;

    // 0x140e04561: imul rcx, rax
    rcx = t166;

    // 0x140e0456f: mul rdx
    rax = t167;
    rdx = t168;

    // 0x140e04572: add rdx, rcx
    rdx = t169;

    // 0x140e0457f: add rax, rcx
    rax = t170;

    // 0x140e04593: adc rax, rdx
    rax = t171;

    // 0x140e045aa: mov rsi, qword ptr [rbp - 8]
    rsi = v2893;

    // 0x140e045ae: mov rax, rsi
    rax = v5034;

    // 0x140e045c1: mov r8, qword ptr [rbp - 0x50]
    r8 = v3267;

    // 0x140e045d5: imul rdx, r10
    rdx = t172;

    // 0x140e045d9: add rax, rdx
    rax = t173;

    // 0x140e045fc: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3773;

    // 0x140e04603: imul rdx, rsi
    rdx = v5107;

    // 0x140e04611: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3363;

    // 0x140e04615: add rdi, rdx
    rdi = v5137;

    // 0x140e04620: add rdx, rax
    rdx = v5137;

    // 0x140e04627: sub rcx, rax
    rcx = v5129;

    // 0x140e04641: mov rdx, r9
    rdx = v4919;

    // 0x140e04647: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2792;

    // 0x140e0464e: mov r9, qword ptr [r14 + 0xa8]
    r9 = v2315;

    // 0x140e0465f: mov rcx, rax
    rcx = v5218;

    // 0x140e0468f: imul r8, r10
    r8 = t174;

    // 0x140e04693: add rcx, r8
    rcx = t175;

    // 0x140e046b3: imul r8, rsi
    r8 = v5304;

    // 0x140e046c1: sub rdi, rcx
    rdi = v5324;

    // 0x140e046d4: add r12, rcx
    r12 = v5354;

    // 0x140e046d7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3399;

    // 0x140e046df: add r12, r8
    r12 = v5362;

    // 0x140e046f3: mov r12, rdx
    r12 = v5203;

    // 0x140e0471a: mov r9, rbx
    r9 = v4953;

    // 0x140e0472d: sub rcx, rdi
    rcx = v5448;

    // 0x140e04744: add rax, rdi
    rax = v5474;

    // 0x140e04758: mov rbx, rsi
    rbx = v5370;

    // 0x140e0475b: add rcx, r8
    rcx = v5492;

    // 0x140e0476f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4546;

    // 0x140e04776: mov rdi, r10
    rdi = v5527;

    // 0x140e04779: xor rdi, rax
    rdi = t176;

    // 0x140e0477c: imul rdi, rax
    rdi = t177;

    // 0x140e04780: mov rcx, rdi
    rcx = v5538;

    // 0x140e04783: shr rcx, 0x3c
    rcx = t178;

    // 0x140e04787: mov r8, rdi
    r8 = v5538;

    // 0x140e0478a: shr r8, 0x20
    r8 = t179;

    // 0x140e0478e: shr r8, cl
    r8 = t180;

    // 0x140e04791: xor r8, rdi
    r8 = t181;

    // 0x140e04794: imul r8, rax
    r8 = t182;

    // 0x140e04798: xor r8, qword ptr [rbp - 0x88]
    r8 = t183;

    // 0x140e0479f: mov rcx, r8
    rcx = v5578;

    // 0x140e047d1: add r8, rcx
    r8 = t184;

    // 0x140e047d6: mov rax, qword ptr [rbp - 0x58]
    rax = v4086;

    // 0x140e047da: or rax, qword ptr [rbp - 0x60]
    rax = t185;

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
    rsi = v5141;

    // 0x140e0483e: sete cl
    rcx = t186;

    // 0x140e04841: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4188;

    // 0x140e04845: and edi, ecx
    rdi = t187;

    // 0x140e04855: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4203;

    // 0x140e0485c: xor rsi, rdx
    rsi = t188;

    // 0x140e0485f: imul rsi, rdx
    rsi = t189;

    // 0x140e04863: mov rcx, rsi
    rcx = v5800;

    // 0x140e04866: shr rcx, 0x3c
    rcx = t190;

    // 0x140e0486a: mov r11, rsi
    r11 = v5800;

    // 0x140e0486d: shr r11, 0x20
    r11 = t191;

    // 0x140e04871: shr r11, cl
    r11 = t192;

    // 0x140e04874: xor r11, rsi
    r11 = t193;

    // 0x140e04877: imul r11, rdx
    r11 = t194;

    // 0x140e0487b: xor r11, r15
    r11 = t195;

    // 0x140e04885: imul r8, rdi
    r8 = t196;

    // 0x140e04889: mov rcx, r9
    rcx = v5437;

    // 0x140e0488c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3338;

    // 0x140e04890: and r9b, cl
    r9 = t197;

    // 0x140e048a6: sub rcx, r8
    rcx = t198;

    // 0x140e048ad: add rcx, r8
    rcx = v5858;

    // 0x140e048b0: mov rdi, r11
    rdi = v5840;

    // 0x140e048b3: sub rdi, rcx
    rdi = t199;

    // 0x140e048c0: add rdx, rdi
    rdx = t200;

    // 0x140e048c3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4597;

    // 0x140e048ce: add rdx, rcx
    rdx = v5907;

    // 0x140e048e6: sub rdi, rdx
    rdi = t201;

    // 0x140e048f7: sub r8, rdx
    r8 = t202;

    // 0x140e048fa: sub r8, rdi
    r8 = v5978;

    // 0x140e048fd: and r13b, byte ptr [rbp - 0xb0]
    r13 = t203;

    // 0x140e0490e: mov r15, rcx
    r15 = v6010;

    // 0x140e0491b: xor r10, r9
    r10 = t204;

    // 0x140e0491e: imul r10, r9
    r10 = t205;

    // 0x140e04922: mov rcx, r10
    rcx = v6028;

    // 0x140e04925: shr rcx, 0x3c
    rcx = t206;

    // 0x140e04929: mov r11, r10
    r11 = v6028;

    // 0x140e0492c: shr r11, 0x20
    r11 = t207;

    // 0x140e04930: shr r11, cl
    r11 = t208;

    // 0x140e04933: xor r11, r10
    r11 = t209;

    // 0x140e04936: imul r11, r9
    r11 = t210;

    // 0x140e0493a: xor r11, qword ptr [rbp - 0xb8]
    r11 = t211;

    // 0x140e04951: sub r11, rdx
    r11 = t212;

    // 0x140e04954: sub r11, rdi
    r11 = v6101;

    // 0x140e04957: sub r11, r8
    r11 = v6109;

    // 0x140e04964: add rsi, r11
    rsi = t213;

    // 0x140e04967: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3773;

    // 0x140e0497b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3449;

    // 0x140e04982: xor r10, r9
    r10 = v6144;

    // 0x140e04989: mov rcx, r10
    rcx = v6155;

    // 0x140e04990: mov r13, r10
    r13 = v6155;

    // 0x140e049b4: mov rcx, r13
    rcx = v6195;

    // 0x140e049b7: sub rcx, rdx
    rcx = t214;

    // 0x140e049ba: sub rcx, rdi
    rcx = v6230;

    // 0x140e049bd: sub rcx, r8
    rcx = v6238;

    // 0x140e049c0: sub rcx, rsi
    rcx = v6246;

    // 0x140e049cd: add r9, rcx
    r9 = t215;

    // 0x140e049d0: add rdx, qword ptr [rbp - 0x60]
    rdx = t216;

    // 0x140e049d4: add rdx, rdi
    rdx = v6272;

    // 0x140e049d7: add rdx, r8
    rdx = v6280;

    // 0x140e049da: add rdx, rsi
    rdx = v6288;

    // 0x140e049e7: add rcx, rdx
    rcx = t217;

    // 0x140e049f5: add rcx, r9
    rcx = v6306;

    // 0x140e04a0e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2943;

    // 0x140e04a15: and edx, edi
    rdx = t218;

    // 0x140e04a17: sub rax, rdx
    rax = t219;

    // 0x140e04a23: mov r10, qword ptr [rbp - 0x10]
    r10 = v5753;

    // 0x140e04a27: mov rsi, r10
    rsi = v6400;

    // 0x140e04a2d: mov r8, qword ptr [rbp - 0x70]
    r8 = v5771;

    // 0x140e04a31: mov rcx, r8
    rcx = v6411;

    // 0x140e04a34: imul rcx, rax
    rcx = t220;

    // 0x140e04a38: add rdx, rcx
    rdx = t221;

    // 0x140e04a3b: sub rsi, rdx
    rsi = t222;

    // 0x140e04a3e: mov r9, qword ptr [rbp - 0x78]
    r9 = v5875;

    // 0x140e04a46: add rcx, rsi
    rcx = v6415;

    // 0x140e04a49: mov r13, rsi
    r13 = v6437;

    // 0x140e04a4c: sub rax, rcx
    rax = t223;

    // 0x140e04a58: mov rsi, r10
    rsi = v6400;

    // 0x140e04a5e: sub rsi, rdx
    rsi = t222;

    // 0x140e04a61: sub rsi, r13
    rsi = v6485;

    // 0x140e04a64: add r13, rdx
    r13 = v6419;

    // 0x140e04a67: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5949;

    // 0x140e04a6e: or rdx, r14
    rdx = v5935;

    // 0x140e04a71: mov rcx, rdx
    rcx = v6511;

    // 0x140e04a74: mov rbx, rdx
    rbx = v6511;

    // 0x140e04a7f: sub rsi, rcx
    rsi = v6493;

    // 0x140e04a82: sub rax, rcx
    rax = v6451;

    // 0x140e04a85: add r13, rcx
    r13 = v6501;

    // 0x140e04a8d: sub rax, rsi
    rax = v6545;

    // 0x140e04a90: add r13, rsi
    r13 = v6553;

    // 0x140e04a93: or r15, r11
    r15 = v6137;

    // 0x140e04a9e: add r13, rax
    r13 = v6573;

    // 0x140e04ab1: shr rdi, cl
    rdi = t224;

    // 0x140e04abb: mov rcx, qword ptr [rbp - 8]
    rcx = v5671;

    // 0x140e04abf: sub rcx, rdi
    rcx = t225;

    // 0x140e04ac2: mov rax, r8
    rax = v6411;

    // 0x140e04ac5: imul rax, rcx
    rax = t226;

    // 0x140e04ac9: mov rsi, rcx
    rsi = v6659;

    // 0x140e04acc: lea r10, [rax + rdi]
    r10 = t227;

    // 0x140e04ad0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4546;

    // 0x140e04ad7: mov rcx, rdx
    rcx = v6677;

    // 0x140e04ada: sub rcx, r10
    rcx = t228;

    // 0x140e04ae1: add r10, rcx
    r10 = v6675;

    // 0x140e04ae4: add rcx, rax
    rcx = v6669;

    // 0x140e04ae7: sub rsi, rcx
    rsi = t229;

    // 0x140e04aea: mov rdi, rsi
    rdi = v6709;

    // 0x140e04af1: mov rcx, rdx
    rcx = v6677;

    // 0x140e04af4: mov eax, ecx
    rax = t230;

    // 0x140e04af6: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5710;

    // 0x140e04afd: and eax, r14d
    rax = t231;

    // 0x140e04b00: add eax, eax
    rax = t232;

    // 0x140e04b02: lea esi, [rdx + r14]
    rsi = t233;

    // 0x140e04b06: mov r15, rdx
    r15 = v6677;

    // 0x140e04b09: mov r8d, esi
    r8 = t233;

    // 0x140e04b0c: sub esi, eax
    rsi = t234;

    // 0x140e04b0e: mov rax, r14
    rax = v6735;

    // 0x140e04b11: shr rax, 0x18
    rax = t235;

    // 0x140e04b15: shr rcx, 0x18
    rcx = t236;

    // 0x140e04b19: and ecx, eax
    rcx = t237;

    // 0x140e04b26: add r10, rbx
    r10 = v6693;

    // 0x140e04b2e: mov eax, r15d
    rax = t238;

    // 0x140e04b31: and eax, edx
    rax = t239;

    // 0x140e04b33: and r8d, edx
    r8 = t240;

    // 0x140e04b36: and esi, edx
    rsi = t241;

    // 0x140e04b38: mov rdi, r14
    rdi = v6735;

    // 0x140e04b3b: shr rdi, 0x19
    rdi = t242;

    // 0x140e04b3f: mov r13, r15
    r13 = v6757;

    // 0x140e04b42: shr r13, 0x19
    r13 = t243;

    // 0x140e04b46: mov r11d, r13d
    r11 = t244;

    // 0x140e04b49: and r11d, edx
    r11 = t245;

    // 0x140e04b4c: add r13d, edi
    r13 = t246;

    // 0x140e04b54: seta bl
    rbx = t247;

    // 0x140e04b5c: seta dl
    rdx = t248;

    // 0x140e04b5f: add r13d, ebx
    r13 = t249;

    // 0x140e04b62: mov r12d, r13d
    r12 = t249;

    // 0x140e04b65: sub r13d, ecx
    r13 = t250;

    // 0x140e04b68: sub r13d, edx
    r13 = t251;

    // 0x140e04b6b: mov r9d, r13d
    r9 = t251;

    // 0x140e04b6e: shl r13, 0x19
    r13 = t252;

    // 0x140e04b72: or r13, rsi
    r13 = t253;

    // 0x140e04b79: mov rax, r15
    rax = v6757;

    // 0x140e04b7c: shr rax, 0x31
    rax = t254;

    // 0x140e04b80: mov r8, r14
    r8 = v6735;

    // 0x140e04b83: shr r8, 0x31
    r8 = t255;

    // 0x140e04b87: and r8d, eax
    r8 = t256;

    // 0x140e04b8f: and r12d, eax
    r12 = t257;

    // 0x140e04b92: and r9d, eax
    r9 = t258;

    // 0x140e04b95: mov rax, r15
    rax = v6757;

    // 0x140e04b98: shr rax, 0x32
    rax = t259;

    // 0x140e04b9c: shr r14, 0x32
    r14 = t260;

    // 0x140e04ba6: seta r13b
    r13 = t261;

    // 0x140e04baa: add edi, ebx
    rdi = t262;

    // 0x140e04bb5: sete r11b
    r11 = t263;

    // 0x140e04bb9: and r11d, ebx
    r11 = t264;

    // 0x140e04bbc: or r11d, r13d
    r11 = t265;

    // 0x140e04bc4: seta dil
    rdi = t266;

    // 0x140e04bc8: add ecx, edx
    rcx = t267;

    // 0x140e04bca: neg ecx
    rcx = t268;

    // 0x140e04bd4: sete bl
    rbx = t269;

    // 0x140e04bd7: and ebx, edx
    rbx = t270;

    // 0x140e04bd9: or ebx, edi
    rbx = t271;

    // 0x140e04bdb: add ebx, r8d
    rbx = t272;

    // 0x140e04bde: add r14d, eax
    r14 = t273;

    // 0x140e04be1: add r14d, r11d
    r14 = t274;

    // 0x140e04be4: sub r14d, ebx
    r14 = t275;

    // 0x140e04be7: shl r14, 0x32
    r14 = t276;

    // 0x140e04bf5: mov rax, qword ptr [rbp - 0x20]
    rax = v6956;

    // 0x140e04bf9: and rax, rcx
    rax = t277;

    // 0x140e04bfc: or rax, r14
    rax = t278;

    // 0x140e04c03: mov rcx, qword ptr [rbp - 8]
    rcx = v6709;

    // 0x140e04c07: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v7231;

    // 0x140e04c0e: sub rax, r10
    rax = t279;

    // 0x140e04c16: add r10, rax
    r10 = v6809;

    // 0x140e04c19: sub rcx, rax
    rcx = v7233;

    // 0x140e04c21: add rcx, r10
    rcx = v7253;

    // 0x140e04c28: mov r15, qword ptr [rbp - 0x10]
    r15 = v5753;

    // 0x140e04c2f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5684;

    // 0x140e04c33: or eax, r11d
    rax = t280;

    // 0x140e04c36: lea r14d, [r15 + r11]
    r14 = t281;

    // 0x140e04c41: mov r10d, r14d
    r10 = t281;

    // 0x140e04c58: and r14d, edi
    r14 = t282;

    // 0x140e04c5e: mov rcx, r15
    rcx = v7292;

    // 0x140e04c69: mov rsi, r11
    rsi = v7296;

    // 0x140e04c6c: shr rsi, 0x17
    rsi = t283;

    // 0x140e04c70: lea edx, [rcx + rsi]
    rdx = t284;

    // 0x140e04c73: or ecx, esi
    rcx = t285;

    // 0x140e04c7b: seta r8b
    r8 = t286;

    // 0x140e04c85: seta r9b
    r9 = t287;

    // 0x140e04c89: add edx, r8d
    rdx = t288;

    // 0x140e04c8c: mov r13d, edx
    r13 = t288;

    // 0x140e04c8f: and r13d, edi
    r13 = t289;

    // 0x140e04c92: sub edx, ecx
    rdx = t290;

    // 0x140e04c94: sub edx, r9d
    rdx = t291;

    // 0x140e04c97: mov r12d, edx
    r12 = t291;

    // 0x140e04c9a: and r12d, edi
    r12 = t292;

    // 0x140e04c9d: shl rdx, 0x17
    rdx = t293;

    // 0x140e04ca1: or rdx, r10
    rdx = v7482;

    // 0x140e04ca4: mov rdi, r15
    rdi = v7292;

    // 0x140e04cab: mov r14, r11
    r14 = v7296;

    // 0x140e04cae: mov r15, r11
    r15 = v7296;

    // 0x140e04cb1: shr r14, 0x2e
    r14 = t294;

    // 0x140e04cb8: or r10d, r14d
    r10 = t295;

    // 0x140e04cc0: seta bl
    rbx = t296;

    // 0x140e04cc3: add esi, r8d
    rsi = t297;

    // 0x140e04cce: sete al
    rax = t298;

    // 0x140e04cd1: and eax, r8d
    rax = t299;

    // 0x140e04cd4: or eax, ebx
    rax = t300;

    // 0x140e04cdb: mov r8, qword ptr [rbp - 0x18]
    r8 = v5164;

    // 0x140e04cdf: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5615;

    // 0x140e04cee: seta sil
    rsi = t301;

    // 0x140e04cf2: add ecx, r9d
    rcx = t302;

    // 0x140e04cf5: neg ecx
    rcx = t303;

    // 0x140e04cff: sete bl
    rbx = t304;

    // 0x140e04d02: and ebx, r9d
    rbx = t305;

    // 0x140e04d05: or ebx, esi
    rbx = t306;

    // 0x140e04d07: add ebx, r10d
    rbx = t307;

    // 0x140e04d0a: add edi, r14d
    rdi = t308;

    // 0x140e04d0d: add edi, eax
    rdi = t309;

    // 0x140e04d0f: sub edi, ebx
    rdi = t310;

    // 0x140e04d1b: and r8, rdx
    r8 = t311;

    // 0x140e04d1e: shl rdi, 0x2e
    rdi = t312;

    // 0x140e04d22: or r8, rdi
    r8 = t313;

    // 0x140e04d25: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x140e04d31: or rdx, qword ptr [rbp - 0x140]
    rdx = v2826;

    // 0x140e04d38: mov rax, qword ptr [rbp - 0x50]
    rax = v5697;

    // 0x140e04d3c: sub rax, r8
    rax = t314;

    // 0x140e04d43: or rdx, qword ptr [rbp - 0x30]
    rdx = v7740;

    // 0x140e04d47: imul rdx, rax
    rdx = v7749;

    // 0x140e04d4b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5753;

    // 0x140e04d58: mov r10d, dword ptr [rbp - 0xa8]
    r10 = t281;

    // 0x140e04d5f: and r10d, eax
    r10 = t315;

    // 0x140e04d62: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7318;

    // 0x140e04d71: mov r9, r15
    r9 = v7507;

    // 0x140e04d74: mov r13, r15
    r13 = v7507;

    // 0x140e04d77: shr r13, 0x19
    r13 = t316;

    // 0x140e04d7b: mov rdi, rcx
    rdi = v7779;

    // 0x140e04d7e: mov r12, rcx
    r12 = v7779;

    // 0x140e04d8b: lea eax, [rdi + r13]
    rax = t317;

    // 0x140e04d8f: or edi, r13d
    rdi = t318;

    // 0x140e04d97: seta cl
    rcx = t319;

    // 0x140e04d9f: mov r15, r11
    r15 = v7804;

    // 0x140e04da2: seta sil
    rsi = t320;

    // 0x140e04da6: add eax, ecx
    rax = t321;

    // 0x140e04da8: mov r10d, eax
    r10 = t321;

    // 0x140e04dab: and r10d, ebx
    r10 = t322;

    // 0x140e04dae: sub eax, edi
    rax = t323;

    // 0x140e04db0: sub eax, esi
    rax = t324;

    // 0x140e04db2: mov r11d, eax
    r11 = t324;

    // 0x140e04db5: and r11d, ebx
    r11 = t325;

    // 0x140e04db8: shl rax, 0x19
    rax = t326;

    // 0x140e04dbc: or rax, r15
    rax = v7938;

    // 0x140e04dbf: shr r9, 0x32
    r9 = t327;

    // 0x140e04dd2: or ebx, r9d
    rbx = t328;

    // 0x140e04ddb: seta r15b
    r15 = t329;

    // 0x140e04de9: mov r14, qword ptr [rbp - 0x118]
    r14 = v5376;

    // 0x140e04df0: mov r12, qword ptr [rbp - 0x110]
    r12 = v5506;

    // 0x140e04dfb: add r13d, ecx
    r13 = t330;

    // 0x140e04e08: sete r9b
    r9 = t331;

    // 0x140e04e0c: and r9d, ecx
    r9 = t332;

    // 0x140e04e0f: or r9d, r15d
    r9 = t333;

    // 0x140e04e17: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x140e04e1e: mov r11, qword ptr [rbp - 0x90]
    r11 = v6329;

    // 0x140e04e28: mov r11, qword ptr [rbp - 0x100]
    r11 = v6603;

    // 0x140e04e33: mov r11, qword ptr [rbp - 8]
    r11 = v7273;

    // 0x140e04e3b: mov r11, r10
    r11 = v8088;

    // 0x140e04e3e: seta cl
    rcx = t334;

    // 0x140e04e41: add edi, esi
    rdi = t335;

    // 0x140e04e43: neg edi
    rdi = t336;

    // 0x140e04e4e: sete r10b
    r10 = t337;

    // 0x140e04e52: and r10d, esi
    r10 = t338;

    // 0x140e04e55: or r10d, ecx
    r10 = t339;

    // 0x140e04e58: add r10d, ebx
    r10 = t340;

    // 0x140e04e5b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7970;

    // 0x140e04e5f: add ecx, dword ptr [rbp - 0x48]
    rcx = t341;

    // 0x140e04e62: add ecx, r9d
    rcx = t342;

    // 0x140e04e65: sub ecx, r10d
    rcx = t343;

    // 0x140e04e72: and rax, rsi
    rax = t344;

    // 0x140e04e75: shl rcx, 0x32
    rcx = t345;

    // 0x140e04e79: or rax, rcx
    rax = t346;

    // 0x140e04e7c: sub rax, r8
    rax = t347;

    // 0x140e04e7f: lea rcx, [rdx + r8]
    rcx = t348;

    // 0x140e04e83: sub rax, rdx
    rax = t349;

    // 0x140e04e86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7749;

    // 0x140e04e8d: mov r12, qword ptr [rbp - 0x28]
    r12 = v6084;

    // 0x140e04e95: add rcx, rax
    rcx = v8252;

    // 0x140e04e98: sub rsi, rax
    rsi = v8264;

    // 0x140e04e9b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6581;

    // 0x140e04ea3: add rsi, rcx
    rsi = v8278;

    // 0x140e04ead: mov r9, r11
    r9 = v8129;

    // 0x140e04ecb: xor r11, qword ptr [rbp - 0xd8]
    r11 = t350;

    // 0x140e04ed2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2943;

    // 0x140e04ed9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6639;

    // 0x140e04ee0: sub rdx, r8
    rdx = t351;

    // 0x140e04ee3: mov rax, qword ptr [rbp - 0x58]
    rax = v5736;

    // 0x140e04ee7: sub rax, r11
    rax = t352;

    // 0x140e04eee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5771;

    // 0x140e04ef2: mov rsi, rcx
    rsi = v8380;

    // 0x140e04ef5: imul rsi, rax
    rsi = t353;

    // 0x140e04efd: mov rax, qword ptr [rbp - 0x18]
    rax = v7603;

    // 0x140e04f01: sub rax, r11
    rax = t354;

    // 0x140e04f04: sub rax, rsi
    rax = t355;

    // 0x140e04f0b: mov rsi, rax
    rsi = v8409;

    // 0x140e04f0e: mov rax, qword ptr [rbp - 0x78]
    rax = v5875;

    // 0x140e04f24: imul rbx, rcx
    rbx = t356;

    // 0x140e04f32: add r14, rbx
    r14 = t357;

    // 0x140e04f39: or rax, rcx
    rax = v8380;

    // 0x140e04f3c: or rax, qword ptr [rbp - 0x30]
    rax = v8467;

    // 0x140e04f40: imul rax, rdx
    rax = t358;

    // 0x140e04f44: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3449;

    // 0x140e04f4b: sub rsi, r8
    rsi = t359;

    // 0x140e04f4e: lea rcx, [rax + r8]
    rcx = t360;

    // 0x140e04f52: sub rsi, rax
    rsi = t361;

    // 0x140e04f55: sub rdx, rax
    rdx = t362;

    // 0x140e04f58: mov rax, rdx
    rax = v8505;

    // 0x140e04f5f: add rcx, rsi
    rcx = v8495;

    // 0x140e04f62: sub rax, rsi
    rax = v8513;

    // 0x140e04f69: add rax, rcx
    rax = v8519;

    // 0x140e04f73: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5578;

    // 0x140e04f77: mov rax, qword ptr [rbp - 0x60]
    rax = v5656;

    // 0x140e04f7b: add rax, rcx
    rax = t363;

    // 0x140e04f8c: sub rdi, rax
    rdi = t364;

    // 0x140e04f8f: mov rax, qword ptr [rbp - 0xe0]
    rax = v4597;

    // 0x140e04f9a: sub rbx, r14
    rbx = v8449;

    // 0x140e04fa7: add r10, rbx
    r10 = t365;

    // 0x140e04fae: add rcx, rdi
    rcx = v8558;

    // 0x140e04fbf: sub r8, rcx
    r8 = t366;

    // 0x140e04fc2: mov rax, qword ptr [rbp - 0x88]
    rax = v5949;

    // 0x140e04fcd: sub rbx, r10
    rbx = v8597;

    // 0x140e04fda: lea r13, [rbx + rcx]
    r13 = t367;

    // 0x140e04fe2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4546;

    // 0x140e05009: add rax, rcx
    rax = v8670;

    // 0x140e0500c: mov rsi, rdx
    rsi = v8678;

    // 0x140e0500f: sub rsi, rcx
    rsi = t368;

    // 0x140e05015: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7213;

    // 0x140e05019: imul r15, rcx
    r15 = t369;

    // 0x140e0501d: add rcx, rsi
    rcx = t370;

    // 0x140e05020: add r15, rsi
    r15 = t371;

    // 0x140e05027: add rax, rcx
    rax = v8688;

    // 0x140e0502a: sub rdx, rcx
    rdx = v8678;

    // 0x140e0502d: sub r15, rcx
    r15 = v8727;

    // 0x140e05035: add rax, rdx
    rax = v8739;

    // 0x140e05038: sub r15, rdx
    r15 = v8755;

    // 0x140e0503b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6137;

    // 0x140e05046: add r15, rax
    r15 = v8767;

    // 0x140e05049: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x140e05057: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5006;

    // 0x140e0505e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5723;

    // 0x140e05069: mov rax, qword ptr [rbp - 0x98]
    rax = v4985;

    // 0x140e05073: add rdx, rcx
    rdx = v8814;

    // 0x140e05076: add rdx, qword ptr [rbp - 0x130]
    rdx = v5600;

    // 0x140e0508b: mov rdx, qword ptr [rbp - 8]
    rdx = v8384;

    // 0x140e0508f: lea rax, [rdx + r11]
    rax = t372;

    // 0x140e05093: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8361;

    // 0x140e05097: sub rcx, rdx
    rcx = t373;

    // 0x140e0509a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8432;

    // 0x140e0509e: add rax, rdx
    rax = v8865;

    // 0x140e050a1: sub rcx, rdx
    rcx = v8869;

    // 0x140e050a4: mov r11, qword ptr [rbp - 0x18]
    r11 = v8409;

    // 0x140e050a8: sub r11, rdx
    r11 = v8895;

    // 0x140e050ab: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6511;

    // 0x140e050b3: add rax, rdx
    rax = v8879;

    // 0x140e050b6: sub r11, rdx
    r11 = v8897;

    // 0x140e050b9: sub rcx, rdx
    rcx = v8887;

    // 0x140e050c0: add rax, r11
    rax = v8911;

    // 0x140e050c3: sub rcx, r11
    rcx = v8927;

    // 0x140e050cb: add rcx, rax
    rcx = v8939;

    // 0x140e050d5: mov rax, qword ptr [rbp - 0xb8]
    rax = v6195;

    // 0x140e050dc: sub rax, qword ptr [rbp - 0x68]
    rax = t374;

    // 0x140e050e0: sub rax, r8
    rax = v8980;

    // 0x140e050e3: mov rcx, rax
    rcx = v8988;

    // 0x140e050f0: add rax, rcx
    rax = t375;

    // 0x140e050f3: add rdi, qword ptr [rbp - 0x38]
    rdi = v8562;

    // 0x140e050f7: add rdi, r8
    rdi = v9008;

    // 0x140e05104: add rcx, rdi
    rcx = t376;

    // 0x140e0510b: add rcx, rax
    rcx = v9026;

    // 0x140e05123: add rax, qword ptr [rbp - 0x120]
    rax = t377;

    // 0x140e0513b: imul rax, qword ptr [rbp - 0x70]
    rax = t378;

    // 0x140e05140: sub rbx, r13
    rbx = v8654;

    // 0x140e0514d: add rcx, rbx
    rcx = t379;

    // 0x140e05154: sub rbx, rcx
    rbx = v9092;

    // 0x140e05157: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6017;

    // 0x140e0515f: sub rbx, rdx
    rbx = v9114;

    // 0x140e0516c: add rbx, rdi
    rbx = t380;

    // 0x140e05173: add rax, qword ptr [rbp - 0xd0]
    rax = t381;

    // 0x140e0517a: add rax, r14
    rax = v9150;

    // 0x140e0517d: add rax, r10
    rax = v9158;

    // 0x140e05180: add rax, r13
    rax = v9166;

    // 0x140e05183: add rax, rcx
    rax = v9174;

    // 0x140e05186: add rax, rdx
    rax = v9182;

    // 0x140e05189: add rax, rbx
    rax = v9190;

    // 0x140e05196: add rcx, rax
    rcx = t382;

    // 0x140e05199: add rcx, qword ptr [rbp - 0x90]
    rcx = t383;

    // 0x140e051a0: mov r12, rsi
    r12 = v8797;

    // 0x140e051aa: pop rbp
    rbp = v2057;

    // 0x1403e69fb: mov rsp, r12
    rsp = v9224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8103;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8116;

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
    r9 = v8300;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8539;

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
    rdi = v8789;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8959;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002605e: mov rax, rcx
    rax = v9252;

    // 0x140026061: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14002606b: mov r10, rdx
    r10 = v9308;

    // 0x14002606e: imul r10, r9
    r10 = t384;

    // 0x140026072: mov r11, r10
    r11 = v9368;

    // 0x140026075: shr r11, 0x20
    r11 = t385;

    // 0x140026079: mov rcx, r10
    rcx = v9368;

    // 0x14002607c: shr rcx, 0x3c
    rcx = t386;

    // 0x140026080: shr r11, cl
    r11 = t387;

    // 0x140026083: xor r11, r10
    r11 = t388;

    // 0x140026086: imul r11, r9
    r11 = t389;

    // 0x14002608a: xor r11, rdx
    r11 = t390;

    // 0x14002608d: shl r8, 4
    r8 = t391;

    // 0x140026091: or r8, rax
    r8 = t392;

    // 0x140026094: mov bl, byte ptr [r8 + 8]
    rbx = t393;

    // 0x140026098: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400260ab: imul rax, r11
    rax = t394;

    // 0x1400260b9: xor rcx, rdx
    rcx = t395;

    // 0x1400260bc: xor rcx, rax
    rcx = t396;

    // 0x1400260c9: imul rax, r11
    rax = t397;

    // 0x1400260d4: sub rdx, rax
    rdx = t398;

    // 0x1400260d7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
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
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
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
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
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
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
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
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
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
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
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
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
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
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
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
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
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

    // 0x1403f9f19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cf2c5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cf2c6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e03e63: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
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
    *(bytes<0>*)<sym> = 0xe0e2e1d805ad7c0d;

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
    *(bytes<0>*)<sym> = 0xe0e2e1d805ad7c0e;

    // 0x140e03eb3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2856;

    // 0x140e03ecc: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140e03eda: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x140e03f03: mov r12d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x140e03f09: mov edi, esi
    *(bytes<0>*)<sym> = t483;

    // 0x140e03f86: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t484;
    *(uint8_t*)0x7fff001fed4e = t485;
    *(uint8_t*)0x7fff001fed4d = t486;
    *(uint8_t*)0x7fff001fed4c = t487;
    *(uint8_t*)0x7fff001fed4b = t488;
    *(uint8_t*)0x7fff001fed4a = t489;
    *(uint8_t*)0x7fff001fed49 = t490;
    *(uint64_t*)0x7fff001fed48 = v2943;

    // 0x140e04018: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3267;

    // 0x140e04038: movzx eax, sil
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x140e0403c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t493;
    *(uint8_t*)0x7fff001fee0e = t494;
    *(uint8_t*)0x7fff001fee0d = t495;
    *(uint8_t*)0x7fff001fee0c = t496;
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint64_t*)0x7fff001fee08 = v3338;

    // 0x140e0404f: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3363;

    // 0x140e04063: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x84cc17cd3e6d5202;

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
    *(uint8_t*)0x7fff001fedd7 = t500;
    *(uint8_t*)0x7fff001fedd6 = t501;
    *(uint8_t*)0x7fff001fedd5 = t502;
    *(uint8_t*)0x7fff001fedd4 = t503;
    *(uint8_t*)0x7fff001fedd3 = t504;
    *(uint8_t*)0x7fff001fedd2 = t505;
    *(uint8_t*)0x7fff001fedd1 = t506;
    *(uint64_t*)0x7fff001fedd0 = v3977;

    // 0x140e04258: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3995;

    // 0x140e0428e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v3891;

    // 0x140e042a5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v4086;

    // 0x140e042eb: cmp r9, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x140e042f1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4188;

    // 0x140e04365: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t522;
    *(uint8_t*)0x7fff001feda6 = t523;
    *(uint8_t*)0x7fff001feda5 = t524;
    *(uint8_t*)0x7fff001feda4 = t525;
    *(uint8_t*)0x7fff001feda3 = t526;
    *(uint8_t*)0x7fff001feda2 = t527;
    *(uint8_t*)0x7fff001feda1 = t528;
    *(uint64_t*)0x7fff001feda0 = v4203;

    // 0x140e04453: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4597;

    // 0x140e04469: cmp r14, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x140e0446f: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = t530;

    // 0x140e04485: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t531;
    *(uint8_t*)0x7fff001fed76 = t532;
    *(uint8_t*)0x7fff001fed75 = t533;
    *(uint8_t*)0x7fff001fed74 = t534;
    *(uint8_t*)0x7fff001fed73 = t535;
    *(uint8_t*)0x7fff001fed72 = t536;
    *(uint8_t*)0x7fff001fed71 = t537;
    *(uint64_t*)0x7fff001fed70 = v4546;

    // 0x140e044ae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint8_t*)0x7fff001fed7b = t542;
    *(uint8_t*)0x7fff001fed7a = t543;
    *(uint8_t*)0x7fff001fed79 = t544;
    *(uint64_t*)0x7fff001fed78 = v4591;

    // 0x140e044c2: cmp r14, rcx
    *(bytes<0>*)<sym> = t545;

    // 0x140e04501: cmp r14, rax
    *(bytes<0>*)<sym> = t546;

    // 0x140e04507: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = t547;

    // 0x140e0451d: and ecx, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x140e04582: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t549;
    *(uint8_t*)0x7fff001fed9e = t550;
    *(uint8_t*)0x7fff001fed9d = t551;
    *(uint8_t*)0x7fff001fed9c = t552;
    *(uint8_t*)0x7fff001fed9b = t553;
    *(uint8_t*)0x7fff001fed9a = t554;
    *(uint8_t*)0x7fff001fed99 = t555;
    *(uint64_t*)0x7fff001fed98 = v4985;

    // 0x140e04596: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t556;
    *(uint8_t*)0x7fff001fecfe = t557;
    *(uint8_t*)0x7fff001fecfd = t558;
    *(uint8_t*)0x7fff001fecfc = t559;
    *(uint8_t*)0x7fff001fecfb = t560;
    *(uint8_t*)0x7fff001fecfa = t561;
    *(uint8_t*)0x7fff001fecf9 = t562;
    *(uint64_t*)0x7fff001fecf8 = v5006;

    // 0x140e04618: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5141;

    // 0x140e04623: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5164;

    // 0x140e046e2: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x32;
    *(uint8_t*)0x7fff001fed1e = 0xa8;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xe2;
    *(uint8_t*)0x7fff001fed1a = 0xce;
    *(uint8_t*)0x7fff001fed19 = 0xc3;
    *(uint64_t*)0x7fff001fed18 = v5376;

    // 0x140e0475e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x2;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v5506;

    // 0x140e047a2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t563;
    *(uint8_t*)0x7fff001fedce = t564;
    *(uint8_t*)0x7fff001fedcd = t565;
    *(uint8_t*)0x7fff001fedcc = t566;
    *(uint8_t*)0x7fff001fedcb = t567;
    *(uint8_t*)0x7fff001fedca = t568;
    *(uint8_t*)0x7fff001fedc9 = t569;
    *(uint64_t*)0x7fff001fedc8 = v5578;

    // 0x140e047b5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5600;

    // 0x140e047c0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5615;

    // 0x140e047e1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xc7;
    *(uint8_t*)0x7fff001fedd6 = 0xfc;
    *(uint8_t*)0x7fff001fedd5 = 0x39;
    *(uint8_t*)0x7fff001fedd4 = 0xde;
    *(uint8_t*)0x7fff001fedd3 = 0xe2;
    *(uint8_t*)0x7fff001fedd2 = 0xa9;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v5656;

    // 0x140e047ed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t570;
    *(uint8_t*)0x7fff001fee2e = t571;
    *(uint8_t*)0x7fff001fee2d = t572;
    *(uint8_t*)0x7fff001fee2c = t573;
    *(uint8_t*)0x7fff001fee2b = t574;
    *(uint8_t*)0x7fff001fee2a = t575;
    *(uint8_t*)0x7fff001fee29 = t576;
    *(uint64_t*)0x7fff001fee28 = v5671;

    // 0x140e047f8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v5684;

    // 0x140e04803: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t584;
    *(uint8_t*)0x7fff001fede6 = t585;
    *(uint8_t*)0x7fff001fede5 = t586;
    *(uint8_t*)0x7fff001fede4 = t587;
    *(uint8_t*)0x7fff001fede3 = t588;
    *(uint8_t*)0x7fff001fede2 = t589;
    *(uint8_t*)0x7fff001fede1 = t590;
    *(uint64_t*)0x7fff001fede0 = v5697;

    // 0x140e0480e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v5710;

    // 0x140e0481c: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5723;

    // 0x140e0482a: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t598;
    *(uint8_t*)0x7fff001fedde = t599;
    *(uint8_t*)0x7fff001feddd = t600;
    *(uint8_t*)0x7fff001feddc = t601;
    *(uint8_t*)0x7fff001feddb = t602;
    *(uint8_t*)0x7fff001fedda = t603;
    *(uint8_t*)0x7fff001fedd9 = t604;
    *(uint64_t*)0x7fff001fedd8 = v5736;

    // 0x140e0483a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5753;

    // 0x140e04845: and edi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140e04847: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t606;
    *(uint8_t*)0x7fff001fedc6 = t607;
    *(uint8_t*)0x7fff001fedc5 = t608;
    *(uint8_t*)0x7fff001fedc4 = t609;
    *(uint8_t*)0x7fff001fedc3 = t610;
    *(uint8_t*)0x7fff001fedc2 = t611;
    *(uint8_t*)0x7fff001fedc1 = t612;
    *(uint64_t*)0x7fff001fedc0 = v5771;

    // 0x140e0487e: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t613;
    *(uint8_t*)0x7fff001fed16 = t614;
    *(uint8_t*)0x7fff001fed15 = t615;
    *(uint8_t*)0x7fff001fed14 = t616;
    *(uint8_t*)0x7fff001fed13 = t617;
    *(uint8_t*)0x7fff001fed12 = t618;
    *(uint8_t*)0x7fff001fed11 = t619;
    *(uint64_t*)0x7fff001fed10 = v5840;

    // 0x140e04898: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5875;

    // 0x140e048d5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5949;

    // 0x140e04949: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6084;

    // 0x140e049a5: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x43;
    *(uint8_t*)0x7fff001fed7e = 0xe2;
    *(uint8_t*)0x7fff001fed7d = 0xb7;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0xd0;
    *(uint8_t*)0x7fff001fed7a = 0x9b;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v6195;

    // 0x140e049b0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6017;

    // 0x140e049ee: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6137;

    // 0x140e049f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t620;
    *(uint8_t*)0x7fff001feda6 = t621;
    *(uint8_t*)0x7fff001feda5 = t622;
    *(uint8_t*)0x7fff001feda4 = t623;
    *(uint8_t*)0x7fff001feda3 = t624;
    *(uint8_t*)0x7fff001feda2 = t625;
    *(uint8_t*)0x7fff001feda1 = t626;
    *(uint64_t*)0x7fff001feda0 = v6329;

    // 0x140e04a15: and edx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x140e04a77: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6511;

    // 0x140e04a96: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6581;

    // 0x140e04aa1: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t628;
    *(uint8_t*)0x7fff001fed36 = t629;
    *(uint8_t*)0x7fff001fed35 = t630;
    *(uint8_t*)0x7fff001fed34 = t631;
    *(uint8_t*)0x7fff001fed33 = t632;
    *(uint8_t*)0x7fff001fed32 = t633;
    *(uint8_t*)0x7fff001fed31 = t634;
    *(uint64_t*)0x7fff001fed30 = v6603;

    // 0x140e04ab4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t635;
    *(uint8_t*)0x7fff001fed86 = t636;
    *(uint8_t*)0x7fff001fed85 = t637;
    *(uint8_t*)0x7fff001fed84 = t638;
    *(uint8_t*)0x7fff001fed83 = t639;
    *(uint8_t*)0x7fff001fed82 = t640;
    *(uint8_t*)0x7fff001fed81 = t641;
    *(uint64_t*)0x7fff001fed80 = v6639;

    // 0x140e04aed: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v6709;

    // 0x140e04af4: mov eax, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140e04afd: and eax, r14d
    *(bytes<0>*)<sym> = t650;

    // 0x140e04b00: add eax, eax
    *(bytes<0>*)<sym> = t651;

    // 0x140e04b02: lea esi, [rdx + r14]
    *(bytes<0>*)<sym> = t652;

    // 0x140e04b0c: sub esi, eax
    *(bytes<0>*)<sym> = t653;

    // 0x140e04b19: and ecx, eax
    *(bytes<0>*)<sym> = t654;

    // 0x140e04b1f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6794;

    // 0x140e04b2e: mov eax, r15d
    *(bytes<0>*)<sym> = t655;

    // 0x140e04b31: and eax, edx
    *(bytes<0>*)<sym> = t656;

    // 0x140e04b33: and r8d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140e04b36: and esi, edx
    *(bytes<0>*)<sym> = t658;

    // 0x140e04b46: mov r11d, r13d
    *(bytes<0>*)<sym> = t659;

    // 0x140e04b49: and r11d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x140e04b4c: add r13d, edi
    *(bytes<0>*)<sym> = t661;

    // 0x140e04b51: cmp eax, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x140e04b59: cmp esi, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x140e04b5f: add r13d, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x140e04b65: sub r13d, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x140e04b68: sub r13d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x140e04b75: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = v6956;

    // 0x140e04b87: and r8d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x140e04b8f: and r12d, eax
    *(bytes<0>*)<sym> = t675;

    // 0x140e04b92: and r9d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x140e04ba3: cmp r11d, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x140e04baa: add edi, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x140e04baf: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t679;

    // 0x140e04bb9: and r11d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x140e04bbc: or r11d, r13d
    *(bytes<0>*)<sym> = t681;

    // 0x140e04bc1: cmp r9d, r12d
    *(bytes<0>*)<sym> = t682;

    // 0x140e04bc8: add ecx, edx
    *(bytes<0>*)<sym> = t683;

    // 0x140e04bca: neg ecx
    *(bytes<0>*)<sym> = t684;

    // 0x140e04bce: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t685;

    // 0x140e04bd7: and ebx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x140e04bd9: or ebx, edi
    *(bytes<0>*)<sym> = t687;

    // 0x140e04bdb: add ebx, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x140e04bde: add r14d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x140e04be1: add r14d, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x140e04be4: sub r14d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x140e04bff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t692;
    *(uint8_t*)0x7fff001fee16 = t693;
    *(uint8_t*)0x7fff001fee15 = t694;
    *(uint8_t*)0x7fff001fee14 = t695;
    *(uint8_t*)0x7fff001fee13 = t696;
    *(uint8_t*)0x7fff001fee12 = t697;
    *(uint8_t*)0x7fff001fee11 = t698;
    *(uint64_t*)0x7fff001fee10 = v7213;

    // 0x140e04c24: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t699;
    *(uint8_t*)0x7fff001fee2e = t700;
    *(uint8_t*)0x7fff001fee2d = t701;
    *(uint8_t*)0x7fff001fee2c = t702;
    *(uint8_t*)0x7fff001fee2b = t703;
    *(uint8_t*)0x7fff001fee2a = t704;
    *(uint8_t*)0x7fff001fee29 = t705;
    *(uint64_t*)0x7fff001fee28 = v7273;

    // 0x140e04c33: or eax, r11d
    *(bytes<0>*)<sym> = t706;

    // 0x140e04c36: lea r14d, [r15 + r11]
    *(bytes<0>*)<sym> = t706;

    // 0x140e04c3a: mov dword ptr [rbp - 0xa8], r14d
    *(uint8_t*)0x7fff001fed8b = t707;
    *(uint8_t*)0x7fff001fed8a = t708;
    *(uint8_t*)0x7fff001fed89 = t709;
    *(uint32_t*)0x7fff001fed88 = v7306;

    // 0x140e04c47: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7318;

    // 0x140e04c58: and r14d, edi
    *(bytes<0>*)<sym> = t710;

    // 0x140e04c70: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t711;

    // 0x140e04c73: or ecx, esi
    *(bytes<0>*)<sym> = t711;

    // 0x140e04c78: cmp ebx, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x140e04c82: cmp r10d, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x140e04c89: add edx, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x140e04c8f: and r13d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x140e04c92: sub edx, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x140e04c94: sub edx, r9d
    *(bytes<0>*)<sym> = t716;

    // 0x140e04c9a: and r12d, edi
    *(bytes<0>*)<sym> = t717;

    // 0x140e04cb8: or r10d, r14d
    *(bytes<0>*)<sym> = t718;

    // 0x140e04cbd: cmp eax, r13d
    *(bytes<0>*)<sym> = t719;

    // 0x140e04cc3: add esi, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x140e04cc8: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t721;

    // 0x140e04cd1: and eax, r8d
    *(bytes<0>*)<sym> = t722;

    // 0x140e04cd4: or eax, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x140e04cd8: cmp r12d, r13d
    *(bytes<0>*)<sym> = t724;

    // 0x140e04cea: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7603;

    // 0x140e04cf2: add ecx, r9d
    *(bytes<0>*)<sym> = t725;

    // 0x140e04cf5: neg ecx
    *(bytes<0>*)<sym> = t726;

    // 0x140e04cf9: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t727;

    // 0x140e04d02: and ebx, r9d
    *(bytes<0>*)<sym> = t728;

    // 0x140e04d05: or ebx, esi
    *(bytes<0>*)<sym> = t729;

    // 0x140e04d07: add ebx, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x140e04d0a: add edi, r14d
    *(bytes<0>*)<sym> = t718;

    // 0x140e04d0d: add edi, eax
    *(bytes<0>*)<sym> = t731;

    // 0x140e04d0f: sub edi, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x140e04d3f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t733;
    *(uint8_t*)0x7fff001fede6 = t734;
    *(uint8_t*)0x7fff001fede5 = t735;
    *(uint8_t*)0x7fff001fede4 = t736;
    *(uint8_t*)0x7fff001fede3 = t737;
    *(uint8_t*)0x7fff001fede2 = t738;
    *(uint8_t*)0x7fff001fede1 = t739;
    *(uint64_t*)0x7fff001fede0 = v7749;

    // 0x140e04d5f: and r10d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x140e04d8b: lea eax, [rdi + r13]
    *(bytes<0>*)<sym> = t741;

    // 0x140e04d8f: or edi, r13d
    *(bytes<0>*)<sym> = t741;

    // 0x140e04d94: cmp esi, r10d
    *(bytes<0>*)<sym> = t742;

    // 0x140e04d9c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t742;

    // 0x140e04da6: add eax, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x140e04dab: and r10d, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x140e04dae: sub eax, edi
    *(bytes<0>*)<sym> = t745;

    // 0x140e04db0: sub eax, esi
    *(bytes<0>*)<sym> = t746;

    // 0x140e04db5: and r11d, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x140e04dc3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t748;
    *(uint8_t*)0x7fff001fedee = t749;
    *(uint8_t*)0x7fff001feded = t750;
    *(uint8_t*)0x7fff001fedec = t751;
    *(uint8_t*)0x7fff001fedeb = t752;
    *(uint8_t*)0x7fff001fedea = t753;
    *(uint8_t*)0x7fff001fede9 = t754;
    *(uint64_t*)0x7fff001fede8 = v7952;

    // 0x140e04dcb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7970;

    // 0x140e04dd2: or ebx, r9d
    *(bytes<0>*)<sym> = t755;

    // 0x140e04dd8: cmp r14d, r10d
    *(bytes<0>*)<sym> = t756;

    // 0x140e04df7: mov qword ptr [r9 + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8019;

    // 0x140e04dfb: add r13d, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x140e04e01: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t758;

    // 0x140e04e0c: and r9d, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x140e04e0f: or r9d, r15d
    *(bytes<0>*)<sym> = t760;

    // 0x140e04e14: cmp r11d, r10d
    *(bytes<0>*)<sym> = t761;

    // 0x140e04e25: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t762;
    *(uint8_t*)0x7fff001fee46 = t763;
    *(uint8_t*)0x7fff001fee45 = t764;
    *(uint8_t*)0x7fff001fee44 = t765;
    *(uint8_t*)0x7fff001fee43 = t766;
    *(uint8_t*)0x7fff001fee42 = t767;
    *(uint8_t*)0x7fff001fee41 = t768;
    *(uint64_t*)0x7fff001fee40 = v8090;

    // 0x140e04e2f: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t769;
    *(uint8_t*)0x7fff001fee4e = t770;
    *(uint8_t*)0x7fff001fee4d = t771;
    *(uint8_t*)0x7fff001fee4c = t772;
    *(uint8_t*)0x7fff001fee4b = t773;
    *(uint8_t*)0x7fff001fee4a = t774;
    *(uint8_t*)0x7fff001fee49 = t775;
    *(uint64_t*)0x7fff001fee48 = v8103;

    // 0x140e04e37: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t776;
    *(uint8_t*)0x7fff001fee76 = t777;
    *(uint8_t*)0x7fff001fee75 = t778;
    *(uint8_t*)0x7fff001fee74 = t779;
    *(uint8_t*)0x7fff001fee73 = t780;
    *(uint8_t*)0x7fff001fee72 = t781;
    *(uint8_t*)0x7fff001fee71 = t782;
    *(uint64_t*)0x7fff001fee70 = v8116;

    // 0x140e04e41: add edi, esi
    *(bytes<0>*)<sym> = t783;

    // 0x140e04e43: neg edi
    *(bytes<0>*)<sym> = t784;

    // 0x140e04e48: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t785;

    // 0x140e04e52: and r10d, esi
    *(bytes<0>*)<sym> = t786;

    // 0x140e04e55: or r10d, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x140e04e58: add r10d, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x140e04e5f: add ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t755;

    // 0x140e04e62: add ecx, r9d
    *(bytes<0>*)<sym> = t789;

    // 0x140e04e65: sub ecx, r10d
    *(bytes<0>*)<sym> = t790;

    // 0x140e04ea6: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t791;
    *(uint8_t*)0x7fff001fef2e = t792;
    *(uint8_t*)0x7fff001fef2d = t793;
    *(uint8_t*)0x7fff001fef2c = t794;
    *(uint8_t*)0x7fff001fef2b = t795;
    *(uint8_t*)0x7fff001fef2a = t796;
    *(uint8_t*)0x7fff001fef29 = t797;
    *(uint64_t*)0x7fff001fef28 = v8300;

    // 0x140e04eea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t798;
    *(uint8_t*)0x7fff001fedde = t799;
    *(uint8_t*)0x7fff001feddd = t800;
    *(uint8_t*)0x7fff001feddc = t801;
    *(uint8_t*)0x7fff001feddb = t802;
    *(uint8_t*)0x7fff001fedda = t803;
    *(uint8_t*)0x7fff001fedd9 = t804;
    *(uint64_t*)0x7fff001fedd8 = v8361;

    // 0x140e04ef9: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t805;
    *(uint8_t*)0x7fff001fee2e = t806;
    *(uint8_t*)0x7fff001fee2d = t807;
    *(uint8_t*)0x7fff001fee2c = t808;
    *(uint8_t*)0x7fff001fee2b = t809;
    *(uint8_t*)0x7fff001fee2a = t810;
    *(uint8_t*)0x7fff001fee29 = t811;
    *(uint64_t*)0x7fff001fee28 = v8384;

    // 0x140e04f07: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t812;
    *(uint8_t*)0x7fff001fee1e = t813;
    *(uint8_t*)0x7fff001fee1d = t814;
    *(uint8_t*)0x7fff001fee1c = t815;
    *(uint8_t*)0x7fff001fee1b = t816;
    *(uint8_t*)0x7fff001fee1a = t817;
    *(uint8_t*)0x7fff001fee19 = t818;
    *(uint64_t*)0x7fff001fee18 = v8409;

    // 0x140e04f16: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8432;

    // 0x140e04f6c: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t819;
    *(uint8_t*)0x7fff001fef46 = t820;
    *(uint8_t*)0x7fff001fef45 = t821;
    *(uint8_t*)0x7fff001fef44 = t822;
    *(uint8_t*)0x7fff001fef43 = t823;
    *(uint8_t*)0x7fff001fef42 = t824;
    *(uint8_t*)0x7fff001fef41 = t825;
    *(uint64_t*)0x7fff001fef40 = v8539;

    // 0x140e04f7e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t826;
    *(uint8_t*)0x7fff001fedfe = t827;
    *(uint8_t*)0x7fff001fedfd = t828;
    *(uint8_t*)0x7fff001fedfc = t829;
    *(uint8_t*)0x7fff001fedfb = t830;
    *(uint8_t*)0x7fff001fedfa = t831;
    *(uint8_t*)0x7fff001fedf9 = t832;
    *(uint64_t*)0x7fff001fedf8 = v8562;

    // 0x140e04fb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t833;
    *(uint8_t*)0x7fff001fedce = t834;
    *(uint8_t*)0x7fff001fedcd = t835;
    *(uint8_t*)0x7fff001fedcc = t836;
    *(uint8_t*)0x7fff001fedcb = t837;
    *(uint8_t*)0x7fff001fedca = t838;
    *(uint8_t*)0x7fff001fedc9 = t839;
    *(uint64_t*)0x7fff001fedc8 = v8619;

    // 0x140e05050: mov qword ptr [rsi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t840;
    *(uint8_t*)0x7fff001fef9e = t841;
    *(uint8_t*)0x7fff001fef9d = t842;
    *(uint8_t*)0x7fff001fef9c = t843;
    *(uint8_t*)0x7fff001fef9b = t844;
    *(uint8_t*)0x7fff001fef9a = t845;
    *(uint8_t*)0x7fff001fef99 = t846;
    *(uint64_t*)0x7fff001fef98 = v8789;

    // 0x140e0507d: mov qword ptr [rsi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8833;

    // 0x140e05084: mov qword ptr [rsi + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8820;

    // 0x140e050ce: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t847;
    *(uint8_t*)0x7fff001fefb6 = t848;
    *(uint8_t*)0x7fff001fefb5 = t849;
    *(uint8_t*)0x7fff001fefb4 = t850;
    *(uint8_t*)0x7fff001fefb3 = t851;
    *(uint8_t*)0x7fff001fefb2 = t852;
    *(uint8_t*)0x7fff001fefb1 = t853;
    *(uint64_t*)0x7fff001fefb0 = v8959;

    // 0x140e0510e: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t854;
    *(uint8_t*)0x7fff001fefde = t855;
    *(uint8_t*)0x7fff001fefdd = t856;
    *(uint8_t*)0x7fff001fefdc = t857;
    *(uint8_t*)0x7fff001fefdb = t858;
    *(uint8_t*)0x7fff001fefda = t859;
    *(uint8_t*)0x7fff001fefd9 = t860;
    *(uint64_t*)0x7fff001fefd8 = v9038;

    // 0x140e0512a: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t861;
    *(uint8_t*)0x7fff001fefe6 = t862;
    *(uint8_t*)0x7fff001fefe5 = t863;
    *(uint8_t*)0x7fff001fefe4 = t864;
    *(uint8_t*)0x7fff001fefe3 = t865;
    *(uint8_t*)0x7fff001fefe2 = t866;
    *(uint8_t*)0x7fff001fefe1 = t867;
    *(uint64_t*)0x7fff001fefe0 = v9067;

    // 0x1403e69fe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e6a03;

    // 0x1403e6a0b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6a0f;

    // 0x140026058: push rsi
    *(uint8_t*)0x7fff001feff7 = t868;
    *(uint8_t*)0x7fff001feff6 = t869;
    *(uint8_t*)0x7fff001feff5 = t870;
    *(uint8_t*)0x7fff001feff4 = t871;
    *(uint8_t*)0x7fff001feff3 = t872;
    *(uint8_t*)0x7fff001feff2 = t873;
    *(uint8_t*)0x7fff001feff1 = t874;
    *(uint64_t*)0x7fff001feff0 = v9272;

    // 0x140026059: push rbx
    *(uint8_t*)0x7fff001fefef = t875;
    *(uint8_t*)0x7fff001fefee = t876;
    *(uint8_t*)0x7fff001fefed = t877;
    *(uint8_t*)0x7fff001fefec = t878;
    *(uint8_t*)0x7fff001fefeb = t879;
    *(uint8_t*)0x7fff001fefea = t880;
    *(uint8_t*)0x7fff001fefe9 = t881;
    *(uint64_t*)0x7fff001fefe8 = v9302;

    // 0x1400260d7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x1400260d9;

    // 0x77808f5d6d2204e0: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t882;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t882;

    // 0x77808f5d6d2204e2: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t883;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t883;

    // 0x77808f5d6d2204e4: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t884;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t884;

    // 0x77808f5d6d2204e6: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t885;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t885;

    // 0x77808f5d6d2204e8: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t886;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t886;

    // 0x77808f5d6d2204ea: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t887;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t887;

    // 0x77808f5d6d2204ec: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t888;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t888;

    // 0x77808f5d6d2204ee: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t889;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t889;

    // 0x77808f5d6d2204f0: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t890;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t890;

    // 0x77808f5d6d2204f2: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t891;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t891;

    // 0x77808f5d6d2204f4: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t892;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t892;

    // 0x77808f5d6d2204f6: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t893;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t893;

    // 0x77808f5d6d2204f8: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t894;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t894;

    // 0x77808f5d6d2204fa: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t895;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t895;

    // 0x77808f5d6d2204fc: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t896;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t896;

    // 0x77808f5d6d2204fe: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t897;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t897;

    // 0x77808f5d6d220500: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t898;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t898;

    // 0x77808f5d6d220502: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t899;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t899;

    // 0x77808f5d6d220504: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t900;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t900;

    // 0x77808f5d6d220506: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t901;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t901;

    // 0x77808f5d6d220508: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t902;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t902;

    // 0x77808f5d6d22050a: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t903;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t903;

    // 0x77808f5d6d22050c: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t904;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t904;

    // 0x77808f5d6d22050e: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t905;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t905;

    // 0x77808f5d6d220510: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t906;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t906;

    // 0x77808f5d6d220512: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t907;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t907;

    // 0x77808f5d6d220514: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t908;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t908;

    // 0x77808f5d6d220516: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t909;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t909;

    // 0x77808f5d6d220518: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t910;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t910;

    // 0x77808f5d6d22051a: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t911;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t911;

    // 0x77808f5d6d22051c: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t912;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t912;

    // 0x77808f5d6d22051e: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t913;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t913;

    // 0x77808f5d6d220520: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t914;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t914;

    // 0x77808f5d6d220522: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t915;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t915;

    // 0x77808f5d6d220524: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t916;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t916;

    // 0x77808f5d6d220526: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t917;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t917;

    // 0x77808f5d6d220528: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t918;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t918;

    // 0x77808f5d6d22052a: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t919;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t919;

    // 0x77808f5d6d22052c: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t920;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t920;

    // 0x77808f5d6d22052e: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t921;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t921;

    // 0x77808f5d6d220530: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t922;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t922;

    // 0x77808f5d6d220532: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t923;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t923;

    // 0x77808f5d6d220534: add byte ptr [rax], al
    *(uint8_t*)0x2f30f4f9dc54adb8 = t924;
    *(uint8_t*)0x2f30f4f9dc54adb8 = t924;
```

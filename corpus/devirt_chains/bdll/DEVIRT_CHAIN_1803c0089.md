# Devirtualized pseudocode — chain bdll_1803c0089

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c0089` |
| seed | `0x3d6715d19fa1bc59` |
| insns_emulated | `1423` |
| expected_insns | `4469` |
| halt_reason | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x1803f3f3b)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f3f3b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1265 |
| raw mem_writes | 1536 |
| stmts after lifting | 2796 |
| constant-only writes before fold | 1192 |
| constant-only writes after fold  | 1192 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x23762a6eba253688
   rcx = 0x1803f3f21
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0xb44b468f0971e404
   rsp = 0x7fff001fee38
   rip = 0x1803f3f3b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2818)
    t2 = (v2823 - v2805)
    t3 = zext<?>(v2859)
    t4 = zext<?>(v2897)
    t5 = zext<?>(v2933)
    t6 = concat(extract<63:16>(v2860), (extract<15:0>(v2859) + zext<?>(v2943)))
    t7 = zext<?>(v2957)
    t8 = zext<?>(v2968)
    t9 = zext<?>(v2976)
   t10 = zext<?>(v2993)
   t11 = zext<?>(v3003)
   t12 = concat(extract<63:8>(v3020), (extract<7:0>(v2993) ^ extract<7:0>(v2976)))
   t13 = zext<?>(v3029)
   t14 = zext<?>(v3037)
   t15 = (v3047 ^ v3045)
   t16 = (v3049 * v3045)
   t17 = (v3090 >> 0x20)
   t18 = (v3116 >> 0x4)
   t19 = zext<?>(v3127)
   t20 = (v3120 >> (zext<64>(extract<7:0>(v3094)) & 0x3f))
   t21 = concat(extract<63:8>(v3020), ((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)))
   t22 = concat(extract<63:8>(v3020), (((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976)))
   t23 = (v3153 ^ v3151)
   t24 = (v3155 * v3151)
   t25 = (v3166 >> 0x20)
   t26 = (v3177 >> 0x4)
   t27 = zext<?>(v3188)
   t28 = (v3181 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t29 = (v3130 ^ v3056)
   t30 = (v3198 * v3045)
   t31 = (v3191 ^ v3162)
   t32 = (v3218 ^ v3216)
   t33 = (v3220 * v3216)
   t34 = (v3231 >> 0x20)
   t35 = (v3209 * v3151)
   t36 = (v3205 ^ v3242)
   t37 = (v3253 >> 0x4)
   t38 = zext<?>(v3268)
   t39 = (v3261 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
   t40 = (v3278 ^ v3246)
   t41 = (v3271 ^ v3227)
   t42 = (v3287 * v3216)
   t43 = (v3294 ^ v3242)
   t44 = (v3305 ^ v3298)
   t45 = (v3307 | v3280)
   t46 = (v3038 ^ v3321)
   t47 = (v3323 * v3321)
   t48 = (v3334 >> 0x20)
   t49 = (v3347 >> 0x4)
   t50 = zext<?>(v3358)
   t51 = (v3351 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t52 = (v3361 ^ v3330)
   t53 = (v3368 * v3321)
   t54 = (v3375 ^ v3242)
   t55 = (v3386 ^ v3379)
   t56 = (v3388 | v3314)
   t57 = concat(extract<63:8>(v3020), ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))
   t58 = concat(0x8f92a5f0a82350, ((v3400 == 0) ? 0x1 : 0x0))
   t59 = concat(0x8f92a5f0a82350, (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976)))))
   t60 = concat(extract<63:8>(v2994), (extract<7:0>(v2993) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))))
   t61 = concat(extract<63:8>(v2994), ((extract<7:0>(v2993) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))) & v3017))
   t62 = concat(extract<63:8>(v2994), (((extract<7:0>(v2993) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))) & v3017) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))))
   t63 = zext<?>(v3450)
   t64 = (v3464 * v3451)
   t65 = (v3504 - v3506)
   t66 = (v3506 + v3466)
   t67 = (v3508 - v3466)
   t68 = zext<?>(v3649)
   t69 = zext<?>(v3772)
   t70 = zext<?>(v3783)
   t71 = zext<?>(v3793)
   t72 = zext<?>(v3809)
   t73 = concat(extract<63:16>(v3810), (extract<15:0>(v3809) - (0xffff + zext<?>(v3819))))
   t74 = zext<?>(v3833)
   t75 = zext<?>(v3842)
   t76 = concat(extract<63:16>(v3858), extract<15:0>(v3833))
   t77 = zext<?>(v3868)
   t78 = zext<?>(v3876)
   t79 = (v3886 ^ v3884)
   t80 = (v3890 * v3884)
   t81 = (v3901 >> 0x20)
   t82 = concat(extract<63:8>(v3314), 0x44)
   t83 = zext<?>(v3918)
   t84 = (v3914 >> 0x4)
   t85 = zext<?>(v3928)
   t86 = (v3921 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t87 = (v3940 ^ v3938)
   t88 = (v3942 * v3938)
   t89 = (v3953 >> 0x20)
   t90 = zext<?>(v3966)
   t91 = (v3964 >> 0x4)
   t92 = zext<?>(v3976)
   t93 = (v3969 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t94 = (v3931 ^ v3897)
   t95 = (v3986 * v3884)
   t96 = (v3979 ^ v3949)
   t97 = (v4017 ^ v4004)
   t98 = (v4019 * v4004)
   t99 = (v4030 >> 0x20)
  t100 = (v3997 * v3938)
  t101 = (v3993 ^ v4045)
  t102 = zext<?>(v4060)
  t103 = (v4058 >> 0x4)
  t104 = zext<?>(v4070)
  t105 = (v4063 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
  t106 = (v4080 ^ v4049)
  t107 = (v4073 ^ v4026)
  t108 = (v4102 * v4004)
  t109 = (v4109 ^ v4056)
  t110 = (v4131 ^ v4113)
  t111 = (v4133 | v4089)
  t112 = concat(0x0, ((v4163 == 1) ? 0x1 : 0x0))
  t113 = (v4169 ^ v4167)
  t114 = (v4171 * v4167)
  t115 = (v4182 >> 0x20)
  t116 = zext<?>(v4195)
  t117 = (v4193 >> 0x4)
  t118 = zext<?>(v4205)
  t119 = (v4198 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
  t120 = (v4208 ^ v4178)
  t121 = (v4215 * v4167)
  t122 = (v4222 ^ v4056)
  t123 = (v4233 ^ v4226)
  t124 = concat(0x0, ((v4240 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4257)
  t126 = (v4276 | v4258)
  t127 = (v4287 * v4278)
  t128 = (v4307 - v4289)
  t129 = (v4325 + v4289)
  t130 = (v4333 + v4343)
  t131 = (v4398 * v4293)
  t132 = (v4426 - v4411)
  t133 = (v4442 + v4411)
  t134 = (v4450 + v4460)
  t135 = (v4516 * v4293)
  t136 = (v4533 - v4518)
  t137 = (v4603 * v3532)
  t138 = zext<?>(v4615)
  t139 = zext<?>(v4620)
  t140 = zext<?>(v4628)
  t141 = (v4665 >> 0x16)
  t142 = zext<?>(v4674)
  t143 = concat(0x0, (((~(v4701) & ~(v4705)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v4728)
  t145 = zext<?>(v4739)
  t146 = zext<?>(v4763)
  t147 = (v4755 << 0x16)
  t148 = (v4716 | v4771)
  t149 = (v4605 >> 0x2c)
  t150 = concat(0x0, (((~(v4835) & ~(v4839)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v4851)
  t152 = concat(0x0, ((v4872 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v4876)
  t154 = zext<?>(v4884)
  t155 = zext<?>(v4947)
  t156 = zext<?>(v4964)
  t157 = (v4981 & v4778)
  t158 = (v4992 + v4983)
  t159 = (v4973 << 0x2c)
  t160 = (v5000 + v5008)
  t161 = (v5015 - v5023)
  t162 = (v5033 + v5023)
  t163 = (v5025 - v5049)
  t164 = (v5041 + v5049)
  t165 = concat(0x0, 0x0, 0x0, 0x0, v4360, v4361, v4362, v4848)
  t166 = (v5106 * v4293)
  t167 = (v5118 - v5114)
  t168 = (v5134 + v5114)
  t169 = (v5142 + v5152)
  t170 = zext<?>(v5177)
  t171 = zext<?>(v5180)
  t172 = zext<?>(v5188)
  t173 = zext<?>(v5197)
  t174 = zext<?>(v5202)
  t175 = zext<?>(v5210)
  t176 = zext<?>(v5219)
  t177 = zext<?>(v5228)
  t178 = zext<?>(v5237)
  t179 = (v5245 >> 0x1d)
  t180 = (v5254 >> 0x1c)
  t181 = zext<?>(v5263)
  t182 = concat(0x0, ((v5280 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5305)
  t185 = zext<?>(v5316)
  t186 = zext<?>(v5321)
  t187 = zext<?>(v5329)
  t188 = zext<?>(v5338)
  t189 = zext<?>(v5347)
  t190 = (v5339 << 0x1d)
  t191 = (v5238 | v5355)
  t192 = (v5369 >> 0x3a)
  t193 = (v5378 >> 0x39)
  t194 = concat(extract<63:8>(v5380), (extract<7:0>(v5380) & 0xe))
  t195 = concat(extract<63:8>(v5306), ((v5399 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v5306), ((v5412 == 1) ? 0x1 : 0x0))
  t198 = concat(extract<63:8>(v5306), (((v5412 == 1) ? 0x1 : 0x0) | (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0))))
  t199 = zext<?>(v5427)
  t200 = zext<?>(v5435)
  t201 = concat(extract<63:8>(v5436), ((v5449 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v5348), (((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0))
  t204 = concat(extract<63:8>(v5348), ((((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0) | ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0))))
  t205 = concat(extract<63:8>(v5348), (((((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0) | ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5380) & 0xe)))
  t206 = concat(extract<63:8>(v5306), ((((v5412 == 1) ? 0x1 : 0x0) | (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5371)))
  t207 = (v5492 & v5362)
  t208 = concat(extract<63:8>(v5306), (((((v5412 == 1) ? 0x1 : 0x0) | (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5371)) - (((((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0) | ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5380) & 0xe))))
  t209 = concat(extract<63:8>(v5306), ((((((v5412 == 1) ? 0x1 : 0x0) | (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5371)) - (((((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0) | ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5380) & 0xe))) + 0x7))
  t210 = zext<?>(v5518)
  t211 = (v5519 << 0x3a)
  t212 = (v5494 | v5521)
  t213 = (v5567 * v5569)
  t214 = (v5577 - v5571)
  t215 = (v5593 + v5571)
  t216 = (v5601 + v5609)
  t217 = (v5653 * v5569)
  t218 = (v5661 - v5669)
  t219 = (v5683 + v5669)
  t220 = (v5691 + v5699)
  t221 = zext<?>(v5751)
  t222 = zext<?>(v5754)
  t223 = zext<?>(v5762)
  t224 = zext<?>(v5765)
  t225 = zext<?>(v5773)
  t226 = zext<?>(v5809)
  t227 = zext<?>(v5831)
  t228 = zext<?>(v5834)
  t229 = zext<?>(v5842)
  t230 = zext<?>(v5861)
  t231 = (v5862 << 0x20)
  t232 = (v5817 | v5894)
  t233 = (v5930 >> 0x20)
  t234 = zext<?>(v5939)
  t235 = zext<?>(v5947)
  t236 = zext<?>(v5955)
  t237 = (v5976 >> 0x30)
  t238 = zext<?>(v5985)
  t239 = zext<?>(v5988)
  t240 = zext<?>(v5996)
  t241 = zext<?>(v6015)
  t242 = zext<?>(v6025)
  t243 = (v6026 << 0x20)
  t244 = (v6016 | v6033)
  t245 = (v6060 ^ v6058)
  t246 = (v6062 * v6058)
  t247 = (v6073 >> 0x20)
  t248 = (v6084 >> 0x4)
  t249 = zext<?>(v6095)
  t250 = (v6088 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t251 = (v6098 ^ v6069)
  t252 = (v6105 * v6058)
  t253 = (v6112 ^ v4056)
  t254 = (v6134 + v6116)
  t255 = (v6136 * v4258)
  t256 = (v6148 - v6144)
  t257 = (v6150 * v3451)
  t258 = (v6158 + v6144)
  t259 = (v6174 ^ v6170)
  t260 = (v6176 * v6170)
  t261 = (v6204 >> 0x3c)
  t262 = (v6237 >> 0x20)
  t263 = zext<?>(v6248)
  t264 = (v6241 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
  t265 = (v6260 ^ v6258)
  t266 = (v6262 * v6258)
  t267 = (v6273 >> 0x3c)
  t268 = (v6251 ^ v6183)
  t269 = (v6284 * v6170)
  t270 = (v6295 >> 0x20)
  t271 = zext<?>(v6306)
  t272 = (v6299 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t273 = (v6309 ^ v6269)
  t274 = (v6316 * v6258)
  t275 = (v6291 ^ v6323)
  t276 = (v6336 ^ v6334)
  t277 = (v6338 * v6334)
  t278 = (v6349 >> 0x3c)
  t279 = (v6360 >> 0x20)
  t280 = zext<?>(v6371)
  t281 = (v6364 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
  t282 = (v6381 ^ v6327)
  t283 = (v6374 ^ v6345)
  t284 = (v6390 * v6334)
  t285 = (v6397 ^ v6323)
  t286 = (v6408 ^ v6401)
  t287 = (v6456 - v6162)
  t288 = (v6410 | v6383)
  t289 = concat(0x2e25a664653599, ((v6477 == 1) ? 0x1 : 0x0))
  t290 = (v6483 ^ v6481)
  t291 = (v6485 * v6481)
  t292 = (v6496 >> 0x3c)
  t293 = (v6507 >> 0x20)
  t294 = zext<?>(v6518)
  t295 = (v6511 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
  t296 = (v6521 ^ v6492)
  t297 = (v6528 * v6481)
  t298 = concat(0x0, (0x1 & ((v6477 == 1) ? 0x1 : 0x0)))
  t299 = (v6535 ^ v6323)
  t300 = concat(0x0, ((v6568 == 1) ? 0x1 : 0x0))
  t301 = (v6574 ^ v6572)
  t302 = (v6576 * v6572)
  t303 = (v6587 >> 0x3c)
  t304 = zext<?>(v6599)
  t305 = zext<?>(v6602)
  t306 = (v6623 >> 0x20)
  t307 = zext<?>(v6634)
  t308 = (v6627 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t309 = (v6637 ^ v6583)
  t310 = (v6644 * v6572)
  t311 = (v6651 ^ v6323)
  t312 = (v6655 - v6162)
  t313 = (v6673 - v6470)
  t314 = (v6691 + v6681)
  t315 = (v6693 * v6610)
  t316 = (v6946 + v6689)
  t317 = (v6974 + v6989)
  t318 = (v7010 - v6991)
  t319 = (v7263 - v6989)
  t320 = (v7265 - v6961)
  t321 = (v7273 - v6976)
  t322 = (v7299 + v7291)
  t323 = (v7313 ^ v7309)
  t324 = (v7315 * v7309)
  t325 = (v7326 >> 0x8)
  t326 = (v7359 >> 0x2c)
  t327 = zext<?>(v7370)
  t328 = (v7363 >> (zext<64>(extract<7:0>(v7330)) & 0x3f))
  t329 = (v7382 ^ v7380)
  t330 = (v7384 * v7380)
  t331 = (v7395 >> 0x8)
  t332 = (v7373 ^ v7322)
  t333 = (v7406 * v7309)
  t334 = (v7417 >> 0x2c)
  t335 = zext<?>(v7428)
  t336 = (v7421 >> (zext<64>(extract<7:0>(v7399)) & 0x3f))
  t337 = (v7431 ^ v7391)
  t338 = (v7438 * v7380)
  t339 = (v7445 ^ v7413)
  t340 = concat(0x0, ((v7468 == 1) ? 0x1 : 0x0))
  t341 = (v7478 ^ v7476)
  t342 = (v7480 * v7476)
  t343 = (v7491 >> 0x8)
  t344 = (v7502 >> 0x2c)
  t345 = zext<?>(v7513)
  t346 = (v7506 >> (zext<64>(extract<7:0>(v7495)) & 0x3f))
  t347 = (v7516 ^ v7487)
  t348 = (v7523 * v7476)
  t349 = (v7530 ^ v7413)
  t350 = concat(0x0, ((v7556 == 1) ? 0x1 : 0x0))
  t351 = (v7575 ^ v7573)
  t352 = (v7577 * v7573)
  t353 = (v7588 >> 0x8)
  t354 = (v7612 >> 0x2c)
  t355 = zext<?>(v7623)
  t356 = (v7616 >> (zext<64>(extract<7:0>(v7592)) & 0x3f))
  t357 = (v7626 ^ v7584)
  t358 = (v7646 * v7573)
  t359 = zext<?>(v7657)
  t360 = concat(extract<63:8>(v7658), (((v7468 == 1) ? 0x1 : 0x0) & ((v7556 == 1) ? 0x1 : 0x0)))
  t361 = concat(extract<63:8>(v7658), 0x0)
  t362 = (v7653 ^ v7413)
  t363 = concat(0x0, ((v7696 == 1) ? 0x1 : 0x0))
  t364 = (v7702 ^ v7700)
  t365 = (v7704 * v7700)
  t366 = (v7715 >> 0x8)
  t367 = (v7726 >> 0x2c)
  t368 = zext<?>(v7737)
  t369 = (v7730 >> (zext<64>(extract<7:0>(v7719)) & 0x3f))
  t370 = zext<?>(v7747)
  t371 = zext<?>(v7750)
  t372 = (v7740 ^ v7711)
  t373 = (v7753 * v7700)
  t374 = (v7760 ^ v7413)
  t375 = (v7764 - v6162)
  t376 = (v7771 - v6689)
  t377 = (v7779 - v6946)
  t378 = (v7811 + v7803)
  t379 = (v7821 + v3404)
  t380 = (v7901 * v7903)
  t381 = zext<?>(v8074)
  t382 = zext<?>(v8084)
  t383 = (v8085 << 0x20)
  t384 = zext<?>(v8101)
  t385 = zext<?>(v8111)
  t386 = (v8075 | v8092)
  t387 = (v8112 << 0x20)
  t388 = (v8102 | v8126)
  t389 = (v8119 * v8140)
  t390 = extract<127:64>((zext<?>(v8119) * 0xabc5615da5cdffa5))
  t391 = (v8149 * v8142)
  t392 = (v8145 + v8151)
  t393 = (v8140 * v8133)
  t394 = (v8163 + v8155)
  t395 = (v8175 + v7879)
  t396 = (v8177 + 0x4cb7d)
  t397 = (v7879 + v8175)
  t398 = (v8167 - zext<?>(v8221))
  t399 = zext<?>(v8237)
  t400 = concat(0x0, (((v7696 == 1) ? 0x1 : 0x0) & ((v7468 == 1) ? 0x1 : 0x0)))
  t401 = (v8326 - zext<?>(v8320))
  t402 = (v8328 - zext<?>(v8338))
  t403 = (v8376 - v8378)
  t404 = (v8388 | v6438)
  t405 = (v8422 | v8413)
  t406 = (v8380 * v8424)
  t407 = (v8431 + v8378)
  t408 = (v8454 - v8456)
  t409 = (v8458 - v8447)
  t410 = (v8476 + v8474)
  t411 = (v8478 * v8424)
  t412 = (v8500 + v8486)
  t413 = (v8525 * v8527)
  t414 = (v8529 + v8535)
  t415 = (v8535 + v8527)
  t416 = (v8543 - v8518)
  t417 = (v8551 - v8518)
  t418 = (v8559 * v8420)
  t419 = (v8567 - v8583)
  t420 = (v8575 + v8583)
  t421 = (v8603 + v8595)
  t422 = (v8587 * v8413)
  t423 = (v8605 + v8613)
  t424 = (v8625 | v4082)
  t425 = (v8627 | v4133)
  t426 = concat(0x0, ((v8646 == 0) ? 0x1 : 0x0))
  t427 = (v8726 ^ v8722)
  t428 = (v8728 * v8722)
  t429 = (v8739 >> 0x20)
  t430 = concat(extract<63:8>(v8613), 0x44)
  t431 = zext<?>(v8756)
  t432 = (v8752 >> 0x4)
  t433 = zext<?>(v8766)
  t434 = (v8759 >> (zext<64>(extract<7:0>(v8745)) & 0x3f))
  t435 = zext<?>(v8787)
  t436 = zext<?>(v8795)
  t437 = (v8802 ^ v8800)
  t438 = (v8804 * v8800)
  t439 = (v8815 >> 0x20)
  t440 = zext<?>(v8828)
  t441 = (v8826 >> 0x4)
  t442 = zext<?>(v8838)
  t443 = (v8831 >> (zext<64>(extract<7:0>(v8819)) & 0x3f))
  t444 = zext<?>(v8848)
  t445 = zext<?>(v8856)
  t446 = zext<?>(v8861)
  t447 = concat(extract<63:8>(v8862), (extract<7:0>(v8861) ^ 0xaf))
  t448 = concat(extract<63:8>(v8862), ((extract<7:0>(v8861) ^ 0xaf) + 0x82))
  t449 = (v8886 & 0xffffffffffffff00)
  t450 = zext<?>(v8896)
  t451 = (v8897 | v8888)
  t452 = (v8899 * v8906)
  t453 = (v8908 - v8884)
  t454 = (v8912 * v4258)
  t455 = (v8936 | v8888)
  t456 = (v8938 * v8906)
  t457 = (v8945 - v8920)
  t458 = (v8949 - v8922)
  t459 = (v8957 * v8965)
  t460 = (v8971 - v6116)
  t461 = (v8973 * v8965)
  t462 = concat(extract<63:8>(v8985), ~(v3449))
  t463 = zext<?>(v8990)
  t464 = zext<?>(v8993)
  t465 = (v8994 | v8413)
  t466 = (v9008 * v9001)
  t467 = (v9014 + v9010)
  t468 = (v9016 * v3665)
  t469 = (v9039 * v9041)
  t470 = (v9060 * v9041)
  t471 = (v9041 * v9083)
  t472 = (v9089 * v9085)
  t473 = (v9095 * v9085)
  t474 = (v9097 - v9083)
  t475 = (v8390 * v9111)
  t476 = (v9111 - v9119)
  t477 = (v9133 + v9131)
  t478 = (v9143 - v9119)
  t479 = (v9119 + v9083)
  t480 = (v9177 + v9091)
  t481 = (v8967 + v8922)
  t482 = (v8920 + v9222)
  t483 = -(v9222)
  t484 = (v9238 * v8413)
  t485 = (v9246 + v9230)
  t486 = (v8981 + v9354)
  t487 = -(v9356)
  t488 = (v9362 - v9358)
  t489 = (v9378 + v9370)
  t490 = (v9398 + v9400)
  t491 = (v9499 - v9356)
  t492 = (v9501 - v9394)
  t493 = (v9517 + v9509)
  t494 = (v9529 + v9358)
  t495 = (v9531 + v8981)
  t496 = (v9539 + v9394)
  t497 = (v9555 + v9547)
  t498 = (v9630 - v9410)
  t499 = (v9640 + v9632)
  t500 = (v9642 * v6603)
  t501 = (v9632 - v9650)
  t502 = (v9662 + v9654)
  t503 = (v9686 + v9676)
  t504 = (v9710 + v9708)
  t505 = (v9588 + v9724)
  t506 = (v9726 + 0x4cb7d)
  t507 = (v9410 + v9043)
  t508 = (v9742 + v9650)
  t509 = (v9782 + v9774)
  t510 = (v9784 + v9734)
  t511 = zext<?>(v9818)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2050)
  t520 = extract<55:48>(v2050)
  t521 = extract<47:40>(v2050)
  t522 = extract<39:32>(v2050)
  t523 = extract<31:24>(v2050)
  t524 = extract<23:16>(v2050)
  t525 = extract<15:8>(v2050)
  t526 = extract<63:56>(v2056)
  t527 = extract<55:48>(v2056)
  t528 = extract<47:40>(v2056)
  t529 = extract<39:32>(v2056)
  t530 = extract<31:24>(v2056)
  t531 = extract<23:16>(v2056)
  t532 = extract<15:8>(v2056)
  t533 = extract<63:56>(v2048)
  t534 = extract<55:48>(v2048)
  t535 = extract<47:40>(v2048)
  t536 = extract<39:32>(v2048)
  t537 = extract<31:24>(v2048)
  t538 = extract<23:16>(v2048)
  t539 = extract<15:8>(v2048)
  t540 = extract<63:56>(v2049)
  t541 = extract<55:48>(v2049)
  t542 = extract<47:40>(v2049)
  t543 = extract<39:32>(v2049)
  t544 = extract<31:24>(v2049)
  t545 = extract<23:16>(v2049)
  t546 = extract<15:8>(v2049)
  t547 = extract<63:56>(v2055)
  t548 = extract<55:48>(v2055)
  t549 = extract<47:40>(v2055)
  t550 = extract<39:32>(v2055)
  t551 = extract<31:24>(v2055)
  t552 = extract<23:16>(v2055)
  t553 = extract<15:8>(v2055)
  t554 = extract<63:56>(v2054)
  t555 = extract<55:48>(v2054)
  t556 = extract<47:40>(v2054)
  t557 = extract<39:32>(v2054)
  t558 = extract<31:24>(v2054)
  t559 = extract<23:16>(v2054)
  t560 = extract<15:8>(v2054)
  t561 = extract<63:56>(v2051)
  t562 = extract<55:48>(v2051)
  t563 = extract<47:40>(v2051)
  t564 = extract<39:32>(v2051)
  t565 = extract<31:24>(v2051)
  t566 = extract<23:16>(v2051)
  t567 = extract<15:8>(v2051)
  t568 = extract<63:56>(v2247)
  t569 = extract<55:48>(v2247)
  t570 = extract<47:40>(v2247)
  t571 = extract<39:32>(v2247)
  t572 = extract<31:24>(v2247)
  t573 = extract<23:16>(v2247)
  t574 = extract<15:8>(v2247)
  t575 = extract<63:56>(v2058)
  t576 = extract<55:48>(v2058)
  t577 = extract<47:40>(v2058)
  t578 = extract<39:32>(v2058)
  t579 = extract<31:24>(v2058)
  t580 = extract<23:16>(v2058)
  t581 = extract<15:8>(v2058)
  t582 = extract<63:56>(v2053)
  t583 = extract<55:48>(v2053)
  t584 = extract<47:40>(v2053)
  t585 = extract<39:32>(v2053)
  t586 = extract<31:24>(v2053)
  t587 = extract<23:16>(v2053)
  t588 = extract<15:8>(v2053)
  t589 = extract<63:56>(v2057)
  t590 = extract<55:48>(v2057)
  t591 = extract<47:40>(v2057)
  t592 = extract<39:32>(v2057)
  t593 = extract<31:24>(v2057)
  t594 = extract<23:16>(v2057)
  t595 = extract<15:8>(v2057)
  t596 = extract<63:56>(v2805)
  t597 = extract<55:48>(v2805)
  t598 = extract<47:40>(v2805)
  t599 = extract<39:32>(v2805)
  t600 = extract<31:24>(v2805)
  t601 = extract<23:16>(v2805)
  t602 = extract<15:8>(v2805)
  t603 = extract<31:0>(v2054)
  t604 = extract<63:56>(v2825)
  t605 = extract<55:48>(v2825)
  t606 = extract<47:40>(v2825)
  t607 = extract<39:32>(v2825)
  t608 = extract<31:24>(v2825)
  t609 = extract<23:16>(v2825)
  t610 = extract<15:8>(v2825)
  t611 = (v2818 >> 0x13)
  t612 = (v2818 - 0x99887477)
  t613 = (v2897 & 0x7ffff)
  t614 = (v2933 - 0x78b89)
  t615 = (extract<31:0>(v2949) - 0x1332)
  t616 = (v2957 >> 0xc)
  t617 = (v2968 & 0x1)
  t618 = (v2818 >> 0x1f)
  t619 = (v2993 ^ 0x1)
  t620 = extract<31:24>(v3003)
  t621 = extract<23:16>(v3003)
  t622 = extract<15:8>(v3003)
  t623 = (v2957 << 0x13)
  t624 = (v3029 | v2933)
  t625 = extract<31:0>(v3094)
  t626 = extract<31:0>(v3170)
  t627 = extract<31:0>(v3235)
  t628 = extract<31:0>(v3340)
  t629 = (((extract<7:0>(v2993) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976))))) & v3017) ^ (((v3400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2993) ^ extract<7:0>(v2976)) & extract<7:0>(v3003)) ^ extract<7:0>(v2976)))))
  t630 = zext<?>(v3449)
  t631 = extract<63:56>(v3451)
  t632 = extract<55:48>(v3451)
  t633 = extract<47:40>(v3451)
  t634 = extract<39:32>(v3451)
  t635 = extract<31:24>(v3450)
  t636 = extract<23:16>(v3450)
  t637 = extract<15:8>(v3450)
  t638 = extract<63:56>(v3532)
  t639 = extract<55:48>(v3532)
  t640 = extract<47:40>(v3532)
  t641 = extract<39:32>(v3532)
  t642 = extract<31:24>(v3532)
  t643 = extract<23:16>(v3532)
  t644 = extract<15:8>(v3532)
  t645 = extract<63:56>(v3575)
  t646 = extract<55:48>(v3575)
  t647 = extract<47:40>(v3575)
  t648 = extract<39:32>(v3575)
  t649 = extract<31:24>(v3575)
  t650 = extract<23:16>(v3575)
  t651 = extract<15:8>(v3575)
  t652 = extract<63:56>(v3601)
  t653 = extract<55:48>(v3601)
  t654 = extract<47:40>(v3601)
  t655 = extract<39:32>(v3601)
  t656 = extract<31:24>(v3601)
  t657 = extract<23:16>(v3601)
  t658 = extract<15:8>(v3601)
  t659 = extract<63:56>(v3614)
  t660 = extract<55:48>(v3614)
  t661 = extract<47:40>(v3614)
  t662 = extract<39:32>(v3614)
  t663 = extract<31:24>(v3614)
  t664 = extract<23:16>(v3614)
  t665 = extract<15:8>(v3614)
  t666 = extract<31:0>(v2247)
  t667 = extract<63:56>(v3665)
  t668 = extract<55:48>(v3665)
  t669 = extract<47:40>(v3665)
  t670 = extract<39:32>(v3665)
  t671 = extract<31:24>(v3665)
  t672 = extract<23:16>(v3665)
  t673 = extract<15:8>(v3665)
  t674 = extract<63:56>(v3691)
  t675 = extract<55:48>(v3691)
  t676 = extract<47:40>(v3691)
  t677 = extract<39:32>(v3691)
  t678 = extract<31:24>(v3691)
  t679 = extract<23:16>(v3691)
  t680 = extract<15:8>(v3691)
  t681 = -(v3649)
  t682 = (v3772 & 0x7ffff)
  t683 = (v3649 >> 0x13)
  t684 = (v3783 - 0x1)
  t685 = -(extract<31:0>(v3825))
  t686 = (v3793 & 0x7ffff)
  t687 = (extract<31:0>(v3860) << 0x13)
  t688 = (v3868 | v3842)
  t689 = extract<31:0>(v3916)
  t690 = extract<31:0>(v3907)
  t691 = extract<31:0>(v3957)
  t692 = extract<63:56>(v3888)
  t693 = extract<55:48>(v3888)
  t694 = extract<47:40>(v3888)
  t695 = extract<39:32>(v3888)
  t696 = extract<31:24>(v3876)
  t697 = extract<23:16>(v3876)
  t698 = extract<15:8>(v3876)
  t699 = extract<31:0>(v4038)
  t700 = extract<63:56>(v4082)
  t701 = extract<55:48>(v4082)
  t702 = extract<47:40>(v4082)
  t703 = extract<39:32>(v4082)
  t704 = extract<31:24>(v4082)
  t705 = extract<23:16>(v4082)
  t706 = extract<15:8>(v4082)
  t707 = extract<63:56>(v4056)
  t708 = extract<55:48>(v4056)
  t709 = extract<47:40>(v4056)
  t710 = extract<39:32>(v4056)
  t711 = extract<31:24>(v4056)
  t712 = extract<23:16>(v4056)
  t713 = extract<15:8>(v4056)
  t714 = extract<63:56>(v4133)
  t715 = extract<55:48>(v4133)
  t716 = extract<47:40>(v4133)
  t717 = extract<39:32>(v4133)
  t718 = extract<31:24>(v4133)
  t719 = extract<23:16>(v4133)
  t720 = extract<15:8>(v4133)
  t721 = extract<31:0>(v4186)
  t722 = extract<63:56>(v4235)
  t723 = extract<55:48>(v4235)
  t724 = extract<47:40>(v4235)
  t725 = extract<39:32>(v4235)
  t726 = extract<31:24>(v4235)
  t727 = extract<23:16>(v4235)
  t728 = extract<15:8>(v4235)
  t729 = (extract<31:0>(v4255) & extract<31:0>(v4165))
  t730 = extract<63:56>(v4258)
  t731 = extract<55:48>(v4258)
  t732 = extract<47:40>(v4258)
  t733 = extract<39:32>(v4258)
  t734 = extract<31:24>(v4257)
  t735 = extract<23:16>(v4257)
  t736 = extract<15:8>(v4257)
  t737 = extract<31:24>(v4357)
  t738 = extract<23:16>(v4357)
  t739 = extract<15:8>(v4357)
  t740 = extract<31:0>(v4357)
  t741 = extract<63:56>(v4293)
  t742 = extract<55:48>(v4293)
  t743 = extract<47:40>(v4293)
  t744 = extract<39:32>(v4293)
  t745 = extract<31:24>(v4293)
  t746 = extract<23:16>(v4293)
  t747 = extract<15:8>(v4293)
  t748 = extract<63:56>(v4518)
  t749 = extract<55:48>(v4518)
  t750 = extract<47:40>(v4518)
  t751 = extract<39:32>(v4518)
  t752 = extract<31:24>(v4518)
  t753 = extract<23:16>(v4518)
  t754 = extract<15:8>(v4518)
  t755 = extract<63:56>(v4543)
  t756 = extract<55:48>(v4543)
  t757 = extract<47:40>(v4543)
  t758 = extract<39:32>(v4543)
  t759 = extract<31:24>(v4543)
  t760 = extract<23:16>(v4543)
  t761 = extract<15:8>(v4543)
  t762 = extract<31:0>((v4605 + v4590))
  t763 = (v4615 & 0x3fffff)
  t764 = extract<63:56>(v4629)
  t765 = extract<55:48>(v4629)
  t766 = extract<47:40>(v4629)
  t767 = extract<39:32>(v4629)
  t768 = extract<31:24>(v4628)
  t769 = extract<23:16>(v4628)
  t770 = extract<15:8>(v4628)
  t771 = (0x1800000 + extract<31:0>(v4667))
  t772 = (0x400 - v4620)
  t773 = (v4674 + extract<31:0>(v4707))
  t774 = (v4728 & 0x3fffff)
  t775 = (0x3fffff & v4728)
  t776 = extract<63:56>(v4778)
  t777 = extract<55:48>(v4778)
  t778 = extract<47:40>(v4778)
  t779 = extract<39:32>(v4778)
  t780 = extract<31:24>(v4778)
  t781 = extract<23:16>(v4778)
  t782 = extract<15:8>(v4778)
  t783 = -(v4739)
  t784 = (extract<31:0>(v4667) + extract<31:0>(v4707))
  t785 = (v4851 & 0x3fffff)
  t786 = (extract<31:0>(v4874) & extract<31:0>(v4707))
  t787 = (v4876 | extract<31:0>(v4841))
  t788 = (extract<31:0>(v4819) + 0x6)
  t789 = (v4947 + v4884)
  t790 = extract<63:56>(v5156)
  t791 = extract<55:48>(v5156)
  t792 = extract<47:40>(v5156)
  t793 = extract<39:32>(v5156)
  t794 = extract<31:24>(v5156)
  t795 = extract<23:16>(v5156)
  t796 = extract<15:8>(v5156)
  t797 = extract<31:0>(v5081)
  t798 = (v5177 & 0x60a08b8)
  t799 = (v5180 + v5180)
  t800 = extract<31:0>((v5175 + v5081))
  t801 = (v5197 & 0x1fffffff)
  t802 = -(v5188)
  t803 = (v5210 + extract<31:0>(v5081))
  t804 = (v5219 + 0x60a08b8)
  t805 = (v5228 & 0x1fffffff)
  t806 = (extract<31:0>(v5256) & 0x170b32be)
  t807 = (v5202 - 0x60a08b8)
  t808 = (v5237 - v5202)
  t809 = (extract<31:0>(v5247) + extract<31:0>(v5286))
  t810 = extract<31:0>((v5306 + v5314))
  t811 = (v5316 & 0x1fffffff)
  t812 = (v5316 - v5263)
  t813 = (v5329 - extract<31:0>(v5303))
  t814 = (0x1fffffff & v5338)
  t815 = (v5305 & 0x1fffffff)
  t816 = (v5321 - 0xb85995f)
  t817 = (v5263 | extract<31:0>(v5303))
  t818 = -(v5427)
  t819 = (v5435 & 0x1fffffff)
  t820 = (v5347 - v5321)
  t821 = ((((((v5412 == 1) ? 0x1 : 0x0) | (((v5280 == 1) ? 0x1 : 0x0) & ((v5399 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5371)) - (((((~(v5462) & ~(v5466)) == 1) ? 0x1 : 0x0) | ((((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0) & ((v5449 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5380) & 0xe))) + 0x7)
  t822 = zext<?>(v5517)
  t823 = extract<63:56>(v5528)
  t824 = extract<55:48>(v5528)
  t825 = extract<47:40>(v5528)
  t826 = extract<39:32>(v5528)
  t827 = extract<31:24>(v5528)
  t828 = extract<23:16>(v5528)
  t829 = extract<15:8>(v5528)
  t830 = extract<63:56>(v5613)
  t831 = extract<55:48>(v5613)
  t832 = extract<47:40>(v5613)
  t833 = extract<39:32>(v5613)
  t834 = extract<31:24>(v5613)
  t835 = extract<23:16>(v5613)
  t836 = extract<15:8>(v5613)
  t837 = extract<63:56>(v5703)
  t838 = extract<55:48>(v5703)
  t839 = extract<47:40>(v5703)
  t840 = extract<39:32>(v5703)
  t841 = extract<31:24>(v5703)
  t842 = extract<23:16>(v5703)
  t843 = extract<15:8>(v5703)
  t844 = (v5751 & 0xffff)
  t845 = (v5762 << 0x10)
  t846 = (v5765 | v5754)
  t847 = extract<63:56>(v5774)
  t848 = extract<55:48>(v5774)
  t849 = extract<47:40>(v5774)
  t850 = extract<39:32>(v5774)
  t851 = extract<31:24>(v5773)
  t852 = extract<23:16>(v5773)
  t853 = extract<15:8>(v5773)
  t854 = (v5773 >>a 0x1c)
  t855 = (v5831 >> 0x10)
  t856 = extract<63:56>(v5843)
  t857 = extract<55:48>(v5843)
  t858 = extract<47:40>(v5843)
  t859 = extract<39:32>(v5843)
  t860 = (v5842 >>a 0x1c)
  t861 = extract<63:56>(v5901)
  t862 = extract<55:48>(v5901)
  t863 = extract<47:40>(v5901)
  t864 = extract<39:32>(v5901)
  t865 = extract<31:24>(v5901)
  t866 = extract<23:16>(v5901)
  t867 = extract<15:8>(v5901)
  t868 = (0xffff & extract<31:0>(v5932))
  t869 = (extract<31:0>(v5932) << 0x10)
  t870 = (v5947 | v5939)
  t871 = extract<63:56>(v5956)
  t872 = extract<55:48>(v5956)
  t873 = extract<47:40>(v5956)
  t874 = extract<39:32>(v5956)
  t875 = extract<31:24>(v5955)
  t876 = extract<23:16>(v5955)
  t877 = extract<15:8>(v5955)
  t878 = extract<31:0>(v5978)
  t879 = (v5985 << 0x10)
  t880 = (v5988 | extract<31:0>(v5978))
  t881 = extract<63:56>(v5997)
  t882 = extract<55:48>(v5997)
  t883 = extract<47:40>(v5997)
  t884 = extract<39:32>(v5997)
  t885 = extract<31:24>(v5996)
  t886 = extract<23:16>(v5996)
  t887 = extract<15:8>(v5996)
  t888 = (v5955 >>a 0x1c)
  t889 = (v5996 >>a 0x1c)
  t890 = extract<63:56>(v6040)
  t891 = extract<55:48>(v6040)
  t892 = extract<47:40>(v6040)
  t893 = extract<39:32>(v6040)
  t894 = extract<31:24>(v6040)
  t895 = extract<23:16>(v6040)
  t896 = extract<15:8>(v6040)
  t897 = extract<31:0>(v6077)
  t898 = extract<63:56>(v6116)
  t899 = extract<55:48>(v6116)
  t900 = extract<47:40>(v6116)
  t901 = extract<39:32>(v6116)
  t902 = extract<31:24>(v6116)
  t903 = extract<23:16>(v6116)
  t904 = extract<15:8>(v6116)
  t905 = extract<31:0>(v6208)
  t906 = extract<31:0>(v6277)
  t907 = extract<31:0>(v6353)
  t908 = extract<31:0>(v6500)
  t909 = (v6546 - v6553)
  t910 = (0x1 & ((v6477 == 1) ? 0x1 : 0x0))
  t911 = zext<?>(v6598)
  t912 = (extract<31:0>(v6570) & v6599)
  t913 = extract<63:56>(v6603)
  t914 = extract<55:48>(v6603)
  t915 = extract<47:40>(v6603)
  t916 = extract<39:32>(v6603)
  t917 = extract<31:24>(v6602)
  t918 = extract<23:16>(v6602)
  t919 = extract<15:8>(v6602)
  t920 = extract<31:0>(v6591)
  t921 = extract<63:56>(v6162)
  t922 = extract<55:48>(v6162)
  t923 = extract<47:40>(v6162)
  t924 = extract<39:32>(v6162)
  t925 = extract<31:24>(v6162)
  t926 = extract<23:16>(v6162)
  t927 = extract<15:8>(v6162)
  t928 = extract<63:56>(v6689)
  t929 = extract<55:48>(v6689)
  t930 = extract<47:40>(v6689)
  t931 = extract<39:32>(v6689)
  t932 = extract<31:24>(v6689)
  t933 = extract<23:16>(v6689)
  t934 = extract<15:8>(v6689)
  t935 = extract<63:56>(v6946)
  t936 = extract<55:48>(v6946)
  t937 = extract<47:40>(v6946)
  t938 = extract<39:32>(v6946)
  t939 = extract<31:24>(v6946)
  t940 = extract<23:16>(v6946)
  t941 = extract<15:8>(v6946)
  t942 = extract<63:56>(v6991)
  t943 = extract<55:48>(v6991)
  t944 = extract<47:40>(v6991)
  t945 = extract<39:32>(v6991)
  t946 = extract<31:24>(v6991)
  t947 = extract<23:16>(v6991)
  t948 = extract<15:8>(v6991)
  t949 = extract<63:56>(v7219)
  t950 = extract<55:48>(v7219)
  t951 = extract<47:40>(v7219)
  t952 = extract<39:32>(v7219)
  t953 = extract<31:24>(v7219)
  t954 = extract<23:16>(v7219)
  t955 = extract<15:8>(v7219)
  t956 = extract<31:0>(v7330)
  t957 = extract<31:0>(v7399)
  t958 = (v7453 - v7460)
  t959 = ((v7468 == 1) ? 0x1 : 0x0)
  t960 = extract<31:0>(v7495)
  t961 = (v7534 - v7541)
  t962 = extract<31:0>(v7592)
  t963 = extract<31:0>(v7470)
  t964 = (v7674 - v7681)
  t965 = extract<31:0>(v7719)
  t966 = concat(0x0, v5901)
  t967 = concat(0x0, v6040)
  t968 = extract<63:56>(v7961)
  t969 = extract<55:48>(v7961)
  t970 = extract<47:40>(v7961)
  t971 = extract<39:32>(v7961)
  t972 = extract<31:24>(v7961)
  t973 = extract<23:16>(v7961)
  t974 = extract<15:8>(v7961)
  t975 = (v5773 >>a 0x1b)
  t976 = (v5842 >>a 0x1b)
  t977 = (v5955 >>a 0x1b)
  t978 = (v5996 >>a 0x1b)
  t979 = extract<63:56>(v8179)
  t980 = extract<55:48>(v8179)
  t981 = extract<47:40>(v8179)
  t982 = extract<39:32>(v8179)
  t983 = extract<31:24>(v8179)
  t984 = extract<23:16>(v8179)
  t985 = extract<15:8>(v8179)
  t986 = extract<63:56>(v8198)
  t987 = extract<55:48>(v8198)
  t988 = extract<47:40>(v8198)
  t989 = extract<39:32>(v8198)
  t990 = extract<31:24>(v8198)
  t991 = extract<23:16>(v8198)
  t992 = extract<15:8>(v8198)
  t993 = concat(v6040, v5901)
  t994 = extract<7:0>(v6040)
  t995 = extract<63:56>(v8650)
  t996 = extract<55:48>(v8650)
  t997 = extract<47:40>(v8650)
  t998 = extract<39:32>(v8650)
  t999 = extract<31:24>(v8650)
  t1000 = extract<23:16>(v8650)
  t1001 = extract<15:8>(v8650)
  t1002 = extract<63:56>(v8663)
  t1003 = extract<55:48>(v8663)
  t1004 = extract<47:40>(v8663)
  t1005 = extract<39:32>(v8663)
  t1006 = extract<31:24>(v8663)
  t1007 = extract<23:16>(v8663)
  t1008 = extract<15:8>(v8663)
  t1009 = extract<63:56>(v8435)
  t1010 = extract<55:48>(v8435)
  t1011 = extract<47:40>(v8435)
  t1012 = extract<39:32>(v8435)
  t1013 = extract<31:24>(v8435)
  t1014 = extract<23:16>(v8435)
  t1015 = extract<15:8>(v8435)
  t1016 = extract<63:56>(v8508)
  t1017 = extract<55:48>(v8508)
  t1018 = extract<47:40>(v8508)
  t1019 = extract<39:32>(v8508)
  t1020 = extract<31:24>(v8508)
  t1021 = extract<23:16>(v8508)
  t1022 = extract<15:8>(v8508)
  t1023 = extract<31:0>(v8754)
  t1024 = extract<31:0>(v8745)
  t1025 = extract<63:56>(v8617)
  t1026 = extract<55:48>(v8617)
  t1027 = extract<47:40>(v8617)
  t1028 = extract<39:32>(v8617)
  t1029 = extract<31:24>(v8617)
  t1030 = extract<23:16>(v8617)
  t1031 = extract<15:8>(v8617)
  t1032 = (extract<31:0>(v8735) ^ extract<31:0>(v8769))
  t1033 = (0x6b5b1191 * v8787)
  t1034 = extract<31:0>(v8819)
  t1035 = (extract<31:0>(v8811) ^ extract<31:0>(v8841))
  t1036 = (0xdd2e49db * v8848)
  t1037 = (v8856 ^ v8795)
  t1038 = ((extract<7:0>(v8861) ^ 0xaf) + 0x82)
  t1039 = zext<?>(v8895)
  t1040 = ~(v3449)
  t1041 = zext<?>(v8989)
  t1042 = (v8990 & extract<31:0>(v8720))
  t1043 = extract<63:56>(v9024)
  t1044 = extract<55:48>(v9024)
  t1045 = extract<47:40>(v9024)
  t1046 = extract<39:32>(v9024)
  t1047 = extract<31:24>(v9024)
  t1048 = extract<23:16>(v9024)
  t1049 = extract<15:8>(v9024)
  t1050 = extract<63:56>(v9043)
  t1051 = extract<55:48>(v9043)
  t1052 = extract<47:40>(v9043)
  t1053 = extract<39:32>(v9043)
  t1054 = extract<31:24>(v9043)
  t1055 = extract<23:16>(v9043)
  t1056 = extract<15:8>(v9043)
  t1057 = extract<63:56>(v9068)
  t1058 = extract<55:48>(v9068)
  t1059 = extract<47:40>(v9068)
  t1060 = extract<39:32>(v9068)
  t1061 = extract<31:24>(v9068)
  t1062 = extract<23:16>(v9068)
  t1063 = extract<15:8>(v9068)
  t1064 = extract<63:56>(v9201)
  t1065 = extract<55:48>(v9201)
  t1066 = extract<47:40>(v9201)
  t1067 = extract<39:32>(v9201)
  t1068 = extract<31:24>(v9201)
  t1069 = extract<23:16>(v9201)
  t1070 = extract<15:8>(v9201)
  t1071 = extract<63:56>(v9250)
  t1072 = extract<55:48>(v9250)
  t1073 = extract<47:40>(v9250)
  t1074 = extract<39:32>(v9250)
  t1075 = extract<31:24>(v9250)
  t1076 = extract<23:16>(v9250)
  t1077 = extract<15:8>(v9250)
  t1078 = extract<63:56>(v9569)
  t1079 = extract<55:48>(v9569)
  t1080 = extract<47:40>(v9569)
  t1081 = extract<39:32>(v9569)
  t1082 = extract<31:24>(v9569)
  t1083 = extract<23:16>(v9569)
  t1084 = extract<15:8>(v9569)
  t1085 = concat(v9609, v9610, v9611, v9612, v9613, v9614, v9615, v9616, v9578, v9579, v9580, v9581, v9582, v9583, v9584, v9585)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f3001f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a82b7f: mov rbp, rsp
    rbp = v2783;

    // 0x180a82b89: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a82b95: mov ebx, dword ptr [r12 + 0xb8]
    rbx = t1;

    // 0x180a82b9d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x180a82bac: sub r8, rax
    r8 = t2;

    // 0x180a82bb3: mov rdi, r12
    rdi = v2673;

    // 0x180a82bbd: mov r12d, ebx
    r12 = t1;

    // 0x180a82bc0: shr r12d, 0x13
    r12 = t3;

    // 0x180a82bd6: mov eax, ebx
    rax = t1;

    // 0x180a82bd8: sub eax, esi
    rax = t4;

    // 0x180a82be8: and eax, r9d
    rax = t5;

    // 0x180a82bed: adc r12w, 0
    r12 = t6;

    // 0x180a82bf2: sub r12d, ecx
    r12 = t7;

    // 0x180a82bf5: mov edx, r12d
    rdx = t7;

    // 0x180a82bf8: shr edx, 0xc
    rdx = t8;

    // 0x180a82bfb: and edx, 1
    rdx = t9;

    // 0x180a82c03: shr ebx, 0x1f
    rbx = t10;

    // 0x180a82c06: mov esi, ebx
    rsi = t10;

    // 0x180a82c08: xor esi, ecx
    rsi = t11;

    // 0x180a82c0a: mov r9d, esi
    r9 = t11;

    // 0x180a82c10: mov r11d, ebx
    r11 = t10;

    // 0x180a82c13: xor r11b, dl
    r11 = t12;

    // 0x180a82c16: shl r12d, 0x13
    r12 = t13;

    // 0x180a82c1a: or r12d, eax
    r12 = t14;

    // 0x180a82c27: mov rsi, r12
    rsi = v3038;

    // 0x180a82c2a: xor rsi, r15
    rsi = t15;

    // 0x180a82c2d: imul rsi, r15
    rsi = t16;

    // 0x180a82c31: mov r8, qword ptr [rdi + 0x1a0]
    r8 = v2744;

    // 0x180a82c47: mov rax, rsi
    rax = v3056;

    // 0x180a82c4d: shr rax, cl
    rax = t17;

    // 0x180a82c58: mov r14, rsi
    r14 = v3056;

    // 0x180a82c5e: shr r14, cl
    r14 = t18;

    // 0x180a82c61: mov ecx, eax
    rcx = t19;

    // 0x180a82c63: shr r14, cl
    r14 = t20;

    // 0x180a82c66: and r11b, r9b
    r11 = t21;

    // 0x180a82c69: xor r11b, dl
    r11 = t22;

    // 0x180a82c76: mov r9, r12
    r9 = v3038;

    // 0x180a82c79: xor r9, r10
    r9 = t23;

    // 0x180a82c7c: imul r9, r10
    r9 = t24;

    // 0x180a82c80: mov rax, r9
    rax = v3162;

    // 0x180a82c86: shr rax, cl
    rax = t25;

    // 0x180a82c89: mov rdx, r9
    rdx = v3162;

    // 0x180a82c8f: shr rdx, cl
    rdx = t26;

    // 0x180a82c92: mov ecx, eax
    rcx = t27;

    // 0x180a82c94: shr rdx, cl
    rdx = t28;

    // 0x180a82c97: xor r14, rsi
    r14 = t29;

    // 0x180a82c9a: imul r14, r15
    r14 = t30;

    // 0x180a82c9e: xor rdx, r9
    rdx = t31;

    // 0x180a82cab: mov r9, r12
    r9 = v3038;

    // 0x180a82cae: xor r9, rsi
    r9 = t32;

    // 0x180a82cb1: imul r9, rsi
    r9 = t33;

    // 0x180a82cb5: mov rax, r9
    rax = v3227;

    // 0x180a82cbb: shr rax, cl
    rax = t34;

    // 0x180a82cbe: imul rdx, r10
    rdx = t35;

    // 0x180a82cc2: xor r14, rdx
    r14 = t36;

    // 0x180a82cc5: mov r15, r9
    r15 = v3227;

    // 0x180a82ccf: shr r15, cl
    r15 = t37;

    // 0x180a82cd2: mov ecx, eax
    rcx = t38;

    // 0x180a82cd4: shr r15, cl
    r15 = t39;

    // 0x180a82ce1: xor rax, r14
    rax = t40;

    // 0x180a82ce4: xor r15, r9
    r15 = t41;

    // 0x180a82ce7: imul r15, rsi
    r15 = t42;

    // 0x180a82ceb: xor r15, rdx
    r15 = t43;

    // 0x180a82cf8: xor r14, r15
    r14 = t44;

    // 0x180a82cfb: or r14, rax
    r14 = t45;

    // 0x180a82d08: xor r12, rsi
    r12 = t46;

    // 0x180a82d0b: imul r12, rsi
    r12 = t47;

    // 0x180a82d0f: mov rax, r12
    rax = v3330;

    // 0x180a82d18: shr rax, cl
    rax = t48;

    // 0x180a82d1b: mov r9, r12
    r9 = v3330;

    // 0x180a82d21: shr r9, cl
    r9 = t49;

    // 0x180a82d24: mov ecx, eax
    rcx = t50;

    // 0x180a82d26: shr r9, cl
    r9 = t51;

    // 0x180a82d29: xor r9, r12
    r9 = t52;

    // 0x180a82d2c: imul r9, rsi
    r9 = t53;

    // 0x180a82d30: xor r9, rdx
    r9 = t54;

    // 0x180a82d3d: xor rax, r9
    rax = t55;

    // 0x180a82d40: or rax, r14
    rax = t56;

    // 0x180a82d43: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x180a82d4a: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180a82d54: not r11b
    r11 = t57;

    // 0x180a82d57: setne al
    rax = t58;

    // 0x180a82d5a: and al, r11b
    rax = t59;

    // 0x180a82d5d: xor bl, al
    rbx = t60;

    // 0x180a82d5f: and bl, byte ptr [rbp - 0x48]
    rbx = t61;

    // 0x180a82d62: xor bl, al
    rbx = t62;

    // 0x180a82d64: movzx eax, bl
    rax = t63;

    // 0x180a82d6e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2825;

    // 0x180a82d72: imul rsi, rax
    rsi = t64;

    // 0x180a82d82: mov r8, qword ptr [rbp - 0x38]
    r8 = v3060;

    // 0x180a82d8c: mov rax, rcx
    rax = v3489;

    // 0x180a82d9a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x180a82d9e: sub rcx, rdx
    rcx = t65;

    // 0x180a82da1: add rdx, rsi
    rdx = t66;

    // 0x180a82da4: sub rcx, rsi
    rcx = t67;

    // 0x180a82da7: mov rsi, qword ptr [rdi + 8]
    rsi = v2059;

    // 0x180a82daf: imul rcx, rax
    rcx = v3524;

    // 0x180a82dc9: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180a82dd4: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180a82ddf: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180a82dea: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180a82e04: mov r10, qword ptr [rdi + 0xc0]
    r10 = v2398;

    // 0x180a82e12: mov eax, dword ptr [rdi + 0xf0]
    rax = t68;

    // 0x180a82e23: mov rsi, qword ptr [rdi + 0x138]
    rsi = v2053;

    // 0x180a82e31: mov rsi, qword ptr [rdi + 0x170]
    rsi = v2411;

    // 0x180a82e3c: mov rsi, qword ptr [rdi + 0x178]
    rsi = v2057;

    // 0x180a82e91: mov ecx, eax
    rcx = t68;

    // 0x180a82e93: neg ecx
    rcx = t69;

    // 0x180a82e9a: and ecx, edi
    rcx = t70;

    // 0x180a82e9e: sub edx, eax
    rdx = t71;

    // 0x180a82ea3: shr eax, 0x13
    rax = t72;

    // 0x180a82ea9: sbb ax, -1
    rax = t73;

    // 0x180a82ead: sub esi, eax
    rsi = t74;

    // 0x180a82eaf: and edx, edi
    rdx = t75;

    // 0x180a82eb3: mov rax, rsi
    rax = v3834;

    // 0x180a82eb6: adc ax, 0
    rax = t76;

    // 0x180a82eba: shl eax, 0x13
    rax = t77;

    // 0x180a82ebd: or eax, edx
    rax = t78;

    // 0x180a82ec9: mov rdi, rax
    rdi = v3877;

    // 0x180a82ecc: mov r12, rax
    r12 = v3877;

    // 0x180a82ecf: xor rdi, rsi
    rdi = t79;

    // 0x180a82ed2: imul rdi, rsi
    rdi = t80;

    // 0x180a82ed6: mov rax, rdi
    rax = v3897;

    // 0x180a82edf: shr rax, cl
    rax = t81;

    // 0x180a82ee2: mov rdx, rdi
    rdx = v3897;

    // 0x180a82ee5: mov r14b, byte ptr [rbp - 1]
    r14 = t82;

    // 0x180a82ee9: mov ecx, r14d
    rcx = t83;

    // 0x180a82eec: shr rdx, cl
    rdx = t84;

    // 0x180a82eef: mov ecx, eax
    rcx = t85;

    // 0x180a82ef1: shr rdx, cl
    rdx = t86;

    // 0x180a82efe: mov r11, r12
    r11 = v3888;

    // 0x180a82f01: xor r11, r15
    r11 = t87;

    // 0x180a82f04: imul r11, r15
    r11 = t88;

    // 0x180a82f08: mov rax, r11
    rax = v3949;

    // 0x180a82f0d: shr rax, cl
    rax = t89;

    // 0x180a82f10: mov r8, r11
    r8 = v3949;

    // 0x180a82f13: mov ecx, r14d
    rcx = t90;

    // 0x180a82f16: shr r8, cl
    r8 = t91;

    // 0x180a82f19: mov ecx, eax
    rcx = t92;

    // 0x180a82f1b: shr r8, cl
    r8 = t93;

    // 0x180a82f1e: xor rdx, rdi
    rdx = t94;

    // 0x180a82f21: imul rdx, rsi
    rdx = t95;

    // 0x180a82f25: xor r8, r11
    r8 = t96;

    // 0x180a82f39: mov rdi, r12
    rdi = v3888;

    // 0x180a82f3c: xor rdi, rsi
    rdi = t97;

    // 0x180a82f3f: imul rdi, rsi
    rdi = t98;

    // 0x180a82f43: mov rax, rdi
    rax = v4026;

    // 0x180a82f4b: shr rax, cl
    rax = t99;

    // 0x180a82f4e: imul r8, r15
    r8 = t100;

    // 0x180a82f52: xor rdx, r8
    rdx = t101;

    // 0x180a82f55: mov r11, r8
    r11 = v4045;

    // 0x180a82f58: mov r8, rdi
    r8 = v4026;

    // 0x180a82f5b: mov ecx, r14d
    rcx = t102;

    // 0x180a82f5e: shr r8, cl
    r8 = t103;

    // 0x180a82f61: mov ecx, eax
    rcx = t104;

    // 0x180a82f63: shr r8, cl
    r8 = t105;

    // 0x180a82f70: xor rax, rdx
    rax = t106;

    // 0x180a82f73: mov rcx, rax
    rcx = v4082;

    // 0x180a82f7d: xor r8, rdi
    r8 = t107;

    // 0x180a82f80: imul r8, rsi
    r8 = t108;

    // 0x180a82f84: xor r8, r11
    r8 = t109;

    // 0x180a82f95: xor rax, r8
    rax = t110;

    // 0x180a82fa1: or rax, rcx
    rax = t111;

    // 0x180a82fa4: sete dl
    rdx = t112;

    // 0x180a82fb1: mov rdi, r12
    rdi = v3888;

    // 0x180a82fb4: xor rdi, rsi
    rdi = t113;

    // 0x180a82fb7: imul rdi, rsi
    rdi = t114;

    // 0x180a82fbb: mov rax, rdi
    rax = v4178;

    // 0x180a82fc0: shr rax, cl
    rax = t115;

    // 0x180a82fc3: mov r8, rdi
    r8 = v4178;

    // 0x180a82fc6: mov ecx, r14d
    rcx = t116;

    // 0x180a82fc9: shr r8, cl
    r8 = t117;

    // 0x180a82fcc: mov ecx, eax
    rcx = t118;

    // 0x180a82fce: shr r8, cl
    r8 = t119;

    // 0x180a82fd1: xor r8, rdi
    r8 = t120;

    // 0x180a82fd4: imul r8, rsi
    r8 = t121;

    // 0x180a82fd8: xor r8, r11
    r8 = t122;

    // 0x180a82fe5: xor rax, r8
    rax = t123;

    // 0x180a82ff4: sete al
    rax = t124;

    // 0x180a82ff7: and eax, edx
    rax = t125;

    // 0x180a83000: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3451;

    // 0x180a83007: or rcx, rax
    rcx = t126;

    // 0x180a8300a: mov rdx, r13
    rdx = v3752;

    // 0x180a83011: imul rax, rcx
    rax = t127;

    // 0x180a83015: mov r8, rcx
    r8 = v4278;

    // 0x180a8301f: mov r13, qword ptr [rbp - 0x98]
    r13 = v3636;

    // 0x180a8302c: mov rsi, rcx
    rsi = v4299;

    // 0x180a8302f: sub r10, rax
    r10 = t128;

    // 0x180a83035: add r9, rax
    r9 = t129;

    // 0x180a83038: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3489;

    // 0x180a8303c: imul r10, rbx
    r10 = v4317;

    // 0x180a83040: add r9, r10
    r9 = t130;

    // 0x180a8304d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3614;

    // 0x180a83062: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3060;

    // 0x180a83082: imul rcx, r8
    rcx = t131;

    // 0x180a8308d: sub rax, rcx
    rax = t132;

    // 0x180a83093: add r11, rcx
    r11 = t133;

    // 0x180a83096: mov rcx, rbx
    rcx = v4341;

    // 0x180a83099: imul rax, rbx
    rax = v4434;

    // 0x180a8309d: add r11, rax
    r11 = t134;

    // 0x180a830a0: mov rax, rdi
    rax = v4368;

    // 0x180a830bb: mov r9, rdi
    r9 = v4368;

    // 0x180a830cf: imul rax, r8
    rax = t135;

    // 0x180a830db: sub rdx, rax
    rdx = t136;

    // 0x180a830de: imul rdx, rcx
    rdx = v4535;

    // 0x180a83102: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3652;

    // 0x180a83119: imul rbx, qword ptr [rbp - 0x60]
    rbx = t137;

    // 0x180a8312d: lea r8d, [rbx + rdx]
    r8 = t138;

    // 0x180a83131: lea eax, [r15 + r8]
    rax = t138;

    // 0x180a83135: and r8d, r9d
    r8 = t139;

    // 0x180a83138: and eax, r9d
    rax = t140;

    // 0x180a8313f: mov rax, rdx
    rax = v4590;

    // 0x180a8314c: mov rdx, rbx
    rdx = v4605;

    // 0x180a8314f: shr rdx, 0x16
    rdx = t141;

    // 0x180a83153: add eax, edx
    rax = t142;

    // 0x180a83155: mov r13, r15
    r13 = v4611;

    // 0x180a83161: seta sil
    rsi = t143;

    // 0x180a83168: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4629;

    // 0x180a83173: add eax, esi
    rax = t144;

    // 0x180a83175: mov r8d, eax
    r8 = t144;

    // 0x180a83178: and r8d, r9d
    r8 = t145;

    // 0x180a8317b: add eax, r13d
    rax = t144;

    // 0x180a8317e: add eax, r10d
    rax = t144;

    // 0x180a83181: and r9d, eax
    r9 = t146;

    // 0x180a83184: shl rax, 0x16
    rax = t147;

    // 0x180a83188: or rcx, rax
    rcx = t148;

    // 0x180a83198: shr rbx, 0x2c
    rbx = t149;

    // 0x180a831a1: seta cl
    rcx = t150;

    // 0x180a831b6: add edx, esi
    rdx = t151;

    // 0x180a831c0: sete al
    rax = t152;

    // 0x180a831c3: and eax, esi
    rax = t153;

    // 0x180a831c5: or eax, ecx
    rax = t154;

    // 0x180a831e3: add ebx, dword ptr [rbp - 0x18]
    rbx = t155;

    // 0x180a831e6: add ebx, r15d
    rbx = t155;

    // 0x180a831e9: add ebx, eax
    rbx = t156;

    // 0x180a831eb: add ebx, edx
    rbx = t156;

    // 0x180a831f7: and rax, qword ptr [rbp - 0x28]
    rax = t157;

    // 0x180a831fb: mov r15, qword ptr [rbp - 0x98]
    r15 = v3636;

    // 0x180a83205: add rdi, rax
    rdi = t158;

    // 0x180a83208: shl rbx, 0x2c
    rbx = t159;

    // 0x180a8320c: add rdi, rbx
    rdi = t160;

    // 0x180a8320f: mov rax, qword ptr [rbp - 0x68]
    rax = v4518;

    // 0x180a83213: sub rdi, rax
    rdi = t161;

    // 0x180a83219: add r14, rax
    r14 = t162;

    // 0x180a8321c: mov rax, qword ptr [rbp - 0x70]
    rax = v4543;

    // 0x180a83220: sub rdi, rax
    rdi = t163;

    // 0x180a83223: add r14, rax
    r14 = t164;

    // 0x180a8322b: add r14, rdi
    r14 = v5059;

    // 0x180a83238: mov r13, qword ptr [rax + r14]
    r13 = t165;

    // 0x180a83246: mov r12, qword ptr [rbp - 0x38]
    r12 = v3060;

    // 0x180a8325a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4285;

    // 0x180a83261: imul rcx, qword ptr [rbp - 0x48]
    rcx = t166;

    // 0x180a8326a: sub rax, rcx
    rax = t167;

    // 0x180a83270: add rdx, rcx
    rdx = t168;

    // 0x180a83273: mov r11, qword ptr [rbp - 0x30]
    r11 = v3489;

    // 0x180a83277: imul rax, r11
    rax = v5126;

    // 0x180a8327b: add rdx, rax
    rdx = t169;

    // 0x180a83287: mov eax, r13d
    rax = t170;

    // 0x180a8328a: and eax, esi
    rax = t171;

    // 0x180a8328c: add eax, eax
    rax = t172;

    // 0x180a8328e: lea r9d, [rsi + r13]
    r9 = t173;

    // 0x180a83297: and r9d, ecx
    r9 = t174;

    // 0x180a8329a: neg eax
    rax = t175;

    // 0x180a8329c: add eax, r13d
    rax = t176;

    // 0x180a8329f: add eax, 0x60a08b8
    rax = t177;

    // 0x180a832a4: and eax, ecx
    rax = t178;

    // 0x180a832a6: mov r8, r13
    r8 = v5081;

    // 0x180a832a9: shr r8, 0x1d
    r8 = t179;

    // 0x180a832ad: mov rdx, r13
    rdx = v5081;

    // 0x180a832b0: shr rdx, 0x1c
    rdx = t180;

    // 0x180a832b4: and edx, 0x170b32be
    rdx = t181;

    // 0x180a832bf: setb bl
    rbx = t182;

    // 0x180a832c7: seta sil
    rsi = t183;

    // 0x180a832cb: add r8d, ebx
    r8 = t184;

    // 0x180a832d3: lea r10d, [r8 + rdi]
    r10 = t185;

    // 0x180a832d7: mov r9d, r10d
    r9 = t185;

    // 0x180a832da: and r9d, ecx
    r9 = t186;

    // 0x180a832dd: sub r10d, edx
    r10 = t187;

    // 0x180a832e0: sub r10d, esi
    r10 = t188;

    // 0x180a832e3: and ecx, r10d
    rcx = t189;

    // 0x180a832e6: shl r10, 0x1d
    r10 = t190;

    // 0x180a832ea: or rax, r10
    rax = t191;

    // 0x180a832ed: mov r10, r13
    r10 = v5081;

    // 0x180a832f0: shr r10, 0x3a
    r10 = t192;

    // 0x180a832f4: mov r14, r13
    r14 = v5081;

    // 0x180a832f7: shr r14, 0x39
    r14 = t193;

    // 0x180a832fb: and r14b, 0xe
    r14 = t194;

    // 0x180a83306: sete r8b
    r8 = t195;

    // 0x180a8330a: and bl, r8b
    rbx = t196;

    // 0x180a83310: setb r8b
    r8 = t197;

    // 0x180a83314: or r8b, bl
    r8 = t198;

    // 0x180a83317: or edx, esi
    rdx = t199;

    // 0x180a83319: neg edx
    rdx = t200;

    // 0x180a83321: sete dl
    rdx = t201;

    // 0x180a83324: and sil, dl
    rsi = t202;

    // 0x180a8332a: seta cl
    rcx = t203;

    // 0x180a8332d: or cl, sil
    rcx = t204;

    // 0x180a83330: or cl, r14b
    rcx = t205;

    // 0x180a83333: add r8b, r10b
    r8 = t206;

    // 0x180a83340: and rdx, rax
    rdx = t207;

    // 0x180a83343: sub r8b, cl
    r8 = t208;

    // 0x180a83346: add r8b, 7
    r8 = t209;

    // 0x180a8334a: movzx eax, r8b
    rax = t210;

    // 0x180a8334e: shl rax, 0x3a
    rax = t211;

    // 0x180a83352: or rdx, rax
    rdx = t212;

    // 0x180a83373: mov r9, qword ptr [rbp - 0x58]
    r9 = v4285;

    // 0x180a8337b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4293;

    // 0x180a8337f: imul rcx, rdx
    rcx = t213;

    // 0x180a83383: mov r8, qword ptr [rbp - 0x40]
    r8 = v4315;

    // 0x180a8338a: sub rax, rcx
    rax = t214;

    // 0x180a83390: add rsi, rcx
    rsi = t215;

    // 0x180a83393: imul rax, r11
    rax = v5585;

    // 0x180a83397: add rsi, rax
    rsi = t216;

    // 0x180a833bb: mov rcx, r9
    rcx = v5565;

    // 0x180a833c4: imul rcx, rdx
    rcx = t217;

    // 0x180a833c8: sub rax, rcx
    rax = t218;

    // 0x180a833cb: mov rdx, r15
    rdx = v4990;

    // 0x180a833d1: add rsi, rcx
    rsi = t219;

    // 0x180a833d4: imul rax, r11
    rax = v5673;

    // 0x180a833d8: add rsi, rax
    rsi = t220;

    // 0x180a83401: mov ecx, r13d
    rcx = t221;

    // 0x180a83404: and ecx, eax
    rcx = t222;

    // 0x180a83406: mov esi, r13d
    rsi = t223;

    // 0x180a83409: shl esi, 0x10
    rsi = t224;

    // 0x180a8340c: or esi, ecx
    rsi = t225;

    // 0x180a8341e: sar esi, cl
    rsi = t226;

    // 0x180a83420: mov r8, rsi
    r8 = v5810;

    // 0x180a83430: mov rdi, rsi
    rdi = v5821;

    // 0x180a83433: mov edx, r13d
    rdx = t227;

    // 0x180a83436: shr edx, 0x10
    rdx = t228;

    // 0x180a83439: shld edx, r13d, 0x10
    rdx = t229;

    // 0x180a83445: sar edx, cl
    rdx = t230;

    // 0x180a83456: add rdi, rsi
    rdi = v5829;

    // 0x180a8345d: shl rdx, 0x20
    rdx = t231;

    // 0x180a83461: or r8, rdx
    r8 = t232;

    // 0x180a83472: mov rdx, r13
    rdx = v5081;

    // 0x180a83475: shr rdx, 0x20
    rdx = t233;

    // 0x180a83479: and eax, edx
    rax = t234;

    // 0x180a8347b: shl edx, 0x10
    rdx = t235;

    // 0x180a8347e: or edx, eax
    rdx = t236;

    // 0x180a83480: mov rsi, rdx
    rsi = v5956;

    // 0x180a8348a: mov rax, r13
    rax = v5081;

    // 0x180a8348d: shr rax, 0x30
    rax = t237;

    // 0x180a83491: mov edx, eax
    rdx = t238;

    // 0x180a83493: shl edx, 0x10
    rdx = t239;

    // 0x180a83496: or edx, eax
    rdx = t240;

    // 0x180a8349f: sar esi, cl
    rsi = t241;

    // 0x180a834a1: mov eax, edx
    rax = t240;

    // 0x180a834a3: sar eax, cl
    rax = t242;

    // 0x180a834a5: shl rax, 0x20
    rax = t243;

    // 0x180a834a9: or rsi, rax
    rsi = t244;

    // 0x180a834bd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3888;

    // 0x180a834c4: xor rsi, rdx
    rsi = t245;

    // 0x180a834c7: imul rsi, rdx
    rsi = t246;

    // 0x180a834cb: mov rax, rsi
    rax = v6069;

    // 0x180a834d1: shr rax, cl
    rax = t247;

    // 0x180a834d4: mov r8, rsi
    r8 = v6069;

    // 0x180a834da: shr r8, cl
    r8 = t248;

    // 0x180a834dd: mov ecx, eax
    rcx = t249;

    // 0x180a834df: shr r8, cl
    r8 = t250;

    // 0x180a834e2: xor r8, rsi
    r8 = t251;

    // 0x180a834e5: imul r8, rdx
    r8 = t252;

    // 0x180a834e9: xor r8, qword ptr [rbp - 0x78]
    r8 = t253;

    // 0x180a834fb: add rax, r8
    rax = t254;

    // 0x180a834fe: imul rax, qword ptr [rbp - 0xb8]
    rax = t255;

    // 0x180a83510: sub r13, rax
    r13 = t256;

    // 0x180a83513: imul r13, qword ptr [rbp - 0xa0]
    r13 = t257;

    // 0x180a8351b: add r13, rax
    r13 = t258;

    // 0x180a83528: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3532;

    // 0x180a8352c: mov rbx, rdx
    rbx = v6172;

    // 0x180a8352f: xor rbx, r9
    rbx = t259;

    // 0x180a83532: imul rbx, r9
    rbx = t260;

    // 0x180a8353d: mov r8, rbx
    r8 = v6183;

    // 0x180a83542: shr r8, cl
    r8 = t261;

    // 0x180a83555: mov r10, rbx
    r10 = v6183;

    // 0x180a8355a: shr r10, cl
    r10 = t262;

    // 0x180a8355d: mov ecx, r8d
    rcx = t263;

    // 0x180a83560: shr r10, cl
    r10 = t264;

    // 0x180a8356d: mov r15, rdx
    r15 = v6172;

    // 0x180a83570: xor r15, r14
    r15 = t265;

    // 0x180a83573: imul r15, r14
    r15 = t266;

    // 0x180a83577: mov r8, r15
    r8 = v6269;

    // 0x180a8357c: shr r8, cl
    r8 = t267;

    // 0x180a8357f: xor r10, rbx
    r10 = t268;

    // 0x180a83582: imul r10, r9
    r10 = t269;

    // 0x180a83586: mov r9, r15
    r9 = v6269;

    // 0x180a8358b: shr r9, cl
    r9 = t270;

    // 0x180a8358e: mov ecx, r8d
    rcx = t271;

    // 0x180a83591: shr r9, cl
    r9 = t272;

    // 0x180a83594: xor r9, r15
    r9 = t273;

    // 0x180a83597: imul r9, r14
    r9 = t274;

    // 0x180a8359b: xor r10, r9
    r10 = t275;

    // 0x180a835a8: mov r14, rdx
    r14 = v6172;

    // 0x180a835ab: xor r14, rbx
    r14 = t276;

    // 0x180a835ae: imul r14, rbx
    r14 = t277;

    // 0x180a835b2: mov r8, r14
    r8 = v6345;

    // 0x180a835b7: shr r8, cl
    r8 = t278;

    // 0x180a835ba: mov r15, r14
    r15 = v6345;

    // 0x180a835bf: shr r15, cl
    r15 = t279;

    // 0x180a835c2: mov ecx, r8d
    rcx = t280;

    // 0x180a835c5: shr r15, cl
    r15 = t281;

    // 0x180a835d2: xor rcx, r10
    rcx = t282;

    // 0x180a835d5: xor r15, r14
    r15 = t283;

    // 0x180a835d8: imul r15, rbx
    r15 = t284;

    // 0x180a835dc: xor r15, r9
    r15 = t285;

    // 0x180a835e9: xor r8, r15
    r8 = t286;

    // 0x180a835ec: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5875;

    // 0x180a835fc: mov r12, qword ptr [rbp - 0x30]
    r12 = v3489;

    // 0x180a83611: sub r10, r13
    r10 = t287;

    // 0x180a83614: imul r10, rsi
    r10 = v6458;

    // 0x180a83618: mov r11, r10
    r11 = v6466;

    // 0x180a8361b: or r8, rcx
    r8 = t288;

    // 0x180a8361e: sete bl
    rbx = t289;

    // 0x180a8362b: mov r14, rdx
    r14 = v6172;

    // 0x180a8362e: xor r14, r10
    r14 = t290;

    // 0x180a83631: imul r14, r10
    r14 = t291;

    // 0x180a83635: mov r8, r14
    r8 = v6492;

    // 0x180a8363a: shr r8, cl
    r8 = t292;

    // 0x180a8363d: mov r15, r14
    r15 = v6492;

    // 0x180a83642: shr r15, cl
    r15 = t293;

    // 0x180a83645: mov ecx, r8d
    rcx = t294;

    // 0x180a83648: shr r15, cl
    r15 = t295;

    // 0x180a8364b: xor r15, r14
    r15 = t296;

    // 0x180a8364e: imul r15, r10
    r15 = t297;

    // 0x180a83652: and r12b, bl
    r12 = t298;

    // 0x180a83655: xor r15, r9
    r15 = t299;

    // 0x180a83667: sete sil
    rsi = t300;

    // 0x180a83675: mov rbx, rdx
    rbx = v6172;

    // 0x180a83678: xor rbx, r10
    rbx = t301;

    // 0x180a8367b: imul rbx, r10
    rbx = t302;

    // 0x180a8367f: mov r8, rbx
    r8 = v6583;

    // 0x180a83684: shr r8, cl
    r8 = t303;

    // 0x180a83687: movzx eax, r12b
    rax = t304;

    // 0x180a8368b: and esi, eax
    rsi = t305;

    // 0x180a8368d: mov rdx, rsi
    rdx = v6603;

    // 0x180a83694: mov rax, rbx
    rax = v6583;

    // 0x180a83699: shr rax, cl
    rax = t306;

    // 0x180a8369c: mov ecx, r8d
    rcx = t307;

    // 0x180a8369f: shr rax, cl
    rax = t308;

    // 0x180a836a2: xor rax, rbx
    rax = t309;

    // 0x180a836a5: imul rax, r10
    rax = t310;

    // 0x180a836a9: xor rax, r9
    rax = t311;

    // 0x180a836b0: sub rax, r13
    rax = t312;

    // 0x180a836b3: sub rax, r11
    rax = t313;

    // 0x180a836b6: mov r13, r11
    r13 = v6470;

    // 0x180a836c3: add rdi, rax
    rdi = t314;

    // 0x180a836df: mov rbx, r12
    rbx = v6703;

    // 0x180a836e2: xor rbx, r10
    rbx = v6707;

    // 0x180a836e9: mov rax, qword ptr [rbp - 0x38]
    rax = v3060;

    // 0x180a836f7: mov r8, rbx
    r8 = v6718;

    // 0x180a8370a: mov r9, rbx
    r9 = v6718;

    // 0x180a83719: xor r9, rbx
    r9 = v6718;

    // 0x180a8372a: mov rbx, r12
    rbx = v6703;

    // 0x180a8372d: xor rbx, r10
    rbx = v6800;

    // 0x180a83734: mov r8, rbx
    r8 = v6811;

    // 0x180a8373c: mov r14, rbx
    r14 = v6811;

    // 0x180a8375f: mov r15, r12
    r15 = v6703;

    // 0x180a83762: xor r15, r10
    r15 = v6864;

    // 0x180a83769: mov r8, r15
    r8 = v6875;

    // 0x180a8377e: mov r14, r15
    r14 = v6875;

    // 0x180a8378d: xor r14, r15
    r14 = v6875;

    // 0x180a837a4: imul rdi, rdx
    rdi = t315;

    // 0x180a837ab: mov rax, qword ptr [rbp - 0x10]
    rax = v4575;

    // 0x180a837b2: mov rdx, r13
    rdx = v6689;

    // 0x180a837bc: lea r14, [rdi + r13]
    r14 = t316;

    // 0x180a837c0: mov r13, rdi
    r13 = v6946;

    // 0x180a837ca: mov r10, qword ptr [rbp - 0x20]
    r10 = v6162;

    // 0x180a837ce: add r14, r10
    r14 = t317;

    // 0x180a837df: sub r15, r14
    r15 = t318;

    // 0x180a83805: mov rdi, r12
    rdi = v6703;

    // 0x180a8380f: mov r15, r12
    r15 = v6703;

    // 0x180a83812: xor r15, r14
    r15 = v7057;

    // 0x180a83819: mov r8, r15
    r8 = v7081;

    // 0x180a83821: mov r12, r15
    r12 = v7081;

    // 0x180a83830: xor r12, r15
    r12 = v7081;

    // 0x180a8385c: mov r15, rdi
    r15 = v7059;

    // 0x180a8385f: xor r15, r14
    r15 = v7171;

    // 0x180a83866: mov r8, r15
    r8 = v7182;

    // 0x180a8386e: mov rdi, r15
    rdi = v7182;

    // 0x180a83887: mov rax, qword ptr [rbp - 0x70]
    rax = v5528;

    // 0x180a8388b: mov r8, qword ptr [rbp - 0x80]
    r8 = v5156;

    // 0x180a83893: xor rdi, r15
    rdi = v7182;

    // 0x180a838a1: mov rcx, rdi
    rcx = v7245;

    // 0x180a838a4: sub rcx, r10
    rcx = t319;

    // 0x180a838a7: sub rcx, rdx
    rcx = t320;

    // 0x180a838aa: sub rcx, r13
    rcx = t321;

    // 0x180a838ad: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7033;

    // 0x180a838b4: sub rcx, r10
    rcx = v7281;

    // 0x180a838c1: add r9, rcx
    r9 = t322;

    // 0x180a838ce: mov r13, qword ptr [rbp - 0x108]
    r13 = v5081;

    // 0x180a838d5: mov r12, r13
    r12 = v7311;

    // 0x180a838d8: xor r12, r14
    r12 = t323;

    // 0x180a838db: imul r12, r14
    r12 = t324;

    // 0x180a838df: mov r8, r12
    r8 = v7322;

    // 0x180a838e4: shr r8, cl
    r8 = t325;

    // 0x180a838ea: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7158;

    // 0x180a838f4: mov r15, r12
    r15 = v7322;

    // 0x180a838fa: shr r15, cl
    r15 = t326;

    // 0x180a838fd: mov ecx, r8d
    rcx = t327;

    // 0x180a83900: shr r15, cl
    r15 = t328;

    // 0x180a8390d: mov r8, r13
    r8 = v7311;

    // 0x180a83910: xor r8, rbx
    r8 = t329;

    // 0x180a83913: imul r8, rbx
    r8 = t330;

    // 0x180a83917: mov rax, r8
    rax = v7391;

    // 0x180a8391c: shr rax, cl
    rax = t331;

    // 0x180a8391f: xor r15, r12
    r15 = t332;

    // 0x180a83922: imul r15, r14
    r15 = t333;

    // 0x180a83926: mov r14, r8
    r14 = v7391;

    // 0x180a8392c: shr r14, cl
    r14 = t334;

    // 0x180a8392f: mov ecx, eax
    rcx = t335;

    // 0x180a83931: shr r14, cl
    r14 = t336;

    // 0x180a83934: xor r14, r8
    r14 = t337;

    // 0x180a83937: imul r14, rbx
    r14 = t338;

    // 0x180a8393f: xor r14, r15
    r14 = t339;

    // 0x180a8394f: sete dl
    rdx = t340;

    // 0x180a8395f: mov rbx, r13
    rbx = v7311;

    // 0x180a83962: xor rbx, rax
    rbx = t341;

    // 0x180a83965: imul rbx, rax
    rbx = t342;

    // 0x180a83969: mov r8, rbx
    r8 = v7487;

    // 0x180a8396e: shr r8, cl
    r8 = t343;

    // 0x180a83971: mov r12, rbx
    r12 = v7487;

    // 0x180a83977: shr r12, cl
    r12 = t344;

    // 0x180a8397a: mov ecx, r8d
    rcx = t345;

    // 0x180a8397d: shr r12, cl
    r12 = t346;

    // 0x180a83980: xor r12, rbx
    r12 = t347;

    // 0x180a83983: imul r12, rax
    r12 = t348;

    // 0x180a83987: xor r12, r15
    r12 = t349;

    // 0x180a83999: sete cl
    rcx = t350;

    // 0x180a8399c: mov r14, rcx
    r14 = v7558;

    // 0x180a839b0: mov r12, r13
    r12 = v7311;

    // 0x180a839b3: xor r12, rax
    r12 = t351;

    // 0x180a839b6: imul r12, rax
    r12 = t352;

    // 0x180a839ba: mov r8, r12
    r8 = v7584;

    // 0x180a839bf: shr r8, cl
    r8 = t353;

    // 0x180a839d2: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5613;

    // 0x180a839dc: mov rbx, r12
    rbx = v7584;

    // 0x180a839e2: shr rbx, cl
    rbx = t354;

    // 0x180a839e5: mov ecx, r8d
    rcx = t355;

    // 0x180a839e8: shr rbx, cl
    rbx = t356;

    // 0x180a839fb: mov r8, qword ptr [rbp - 0x128]
    r8 = v5703;

    // 0x180a83a06: xor rbx, r12
    rbx = t357;

    // 0x180a83a09: imul rbx, rax
    rbx = t358;

    // 0x180a83a0d: mov r12d, edx
    r12 = t359;

    // 0x180a83a10: and r12b, r14b
    r12 = t360;

    // 0x180a83a13: and r12b, byte ptr [rbp - 0x10]
    r12 = t361;

    // 0x180a83a17: xor rbx, r15
    rbx = t362;

    // 0x180a83a2a: sete r14b
    r14 = t363;

    // 0x180a83a38: mov rdx, r13
    rdx = v7311;

    // 0x180a83a3b: xor rdx, rax
    rdx = t364;

    // 0x180a83a3e: imul rdx, rax
    rdx = t365;

    // 0x180a83a42: mov r8, rdx
    r8 = v7711;

    // 0x180a83a47: shr r8, cl
    r8 = t366;

    // 0x180a83a4a: mov rbx, rdx
    rbx = v7711;

    // 0x180a83a50: shr rbx, cl
    rbx = t367;

    // 0x180a83a53: mov ecx, r8d
    rcx = t368;

    // 0x180a83a56: shr rbx, cl
    rbx = t369;

    // 0x180a83a59: movsd xmm0, qword ptr [rbp - 0x120]
    zmm0 = t370;

    // 0x180a83a61: movsd xmm1, qword ptr [rbp - 0x118]
    zmm1 = t371;

    // 0x180a83a69: xor rbx, rdx
    rbx = t372;

    // 0x180a83a6c: imul rbx, rax
    rbx = t373;

    // 0x180a83a70: xor rbx, r15
    rbx = t374;

    // 0x180a83a73: sub rbx, qword ptr [rbp - 0x20]
    rbx = t375;

    // 0x180a83a77: sub rbx, qword ptr [rbp - 0xf8]
    rbx = t376;

    // 0x180a83a7e: sub rbx, qword ptr [rbp - 0xf0]
    rbx = t377;

    // 0x180a83a85: sub rbx, r10
    rbx = v7787;

    // 0x180a83a88: sub rbx, r9
    rbx = v7795;

    // 0x180a83a95: add rax, rbx
    rax = t378;

    // 0x180a83a98: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6991;

    // 0x180a83a9c: add rcx, qword ptr [rbp - 0xd0]
    rcx = t379;

    // 0x180a83aa3: add rcx, r10
    rcx = v7823;

    // 0x180a83aa6: add rcx, r9
    rcx = v7831;

    // 0x180a83ab8: add rcx, rax
    rcx = v7839;

    // 0x180a83abb: mov r13, rcx
    r13 = v7871;

    // 0x180a83abe: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7341;

    // 0x180a83ac2: or rdx, rdi
    rdx = v7881;

    // 0x180a83ad6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3532;

    // 0x180a83ada: imul rax, rbx
    rax = t380;

    // 0x180a83ae8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6703;

    // 0x180a83aef: mov r15, r9
    r15 = v7911;

    // 0x180a83af2: xor r15, r10
    r15 = v7909;

    // 0x180a83af9: mov r8, r15
    r8 = v7922;

    // 0x180a83b01: mov r12, r15
    r12 = v7922;

    // 0x180a83b14: add rax, rbx
    rax = v7903;

    // 0x180a83b25: mov rax, r9
    rax = v7911;

    // 0x180a83b28: xor rax, r8
    rax = v7980;

    // 0x180a83b2f: mov r9, rax
    r9 = v7991;

    // 0x180a83b37: mov rsi, rax
    rsi = v7991;

    // 0x180a83b61: mov rax, qword ptr [rbp - 0x148]
    rax = v5774;

    // 0x180a83b68: sar eax, cl
    rax = t381;

    // 0x180a83b6a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5843;

    // 0x180a83b71: sar edx, cl
    rdx = t382;

    // 0x180a83b73: shl rdx, 0x20
    rdx = t383;

    // 0x180a83b77: mov r12, qword ptr [rbp - 0x110]
    r12 = v5956;

    // 0x180a83b7e: sar r12d, cl
    r12 = t384;

    // 0x180a83b81: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5997;

    // 0x180a83b88: sar esi, cl
    rsi = t385;

    // 0x180a83b8a: or rax, rdx
    rax = t386;

    // 0x180a83b8d: shl rsi, 0x20
    rsi = t387;

    // 0x180a83b91: or r12, rsi
    r12 = t388;

    // 0x180a83b9e: mov r15, rax
    r15 = v8119;

    // 0x180a83ba1: mul r8
    rax = t389;
    rdx = t390;

    // 0x180a83bae: imul rcx, r15
    rcx = t391;

    // 0x180a83bb2: add rdx, rcx
    rdx = t392;

    // 0x180a83bb5: imul r8, r12
    r8 = t393;

    // 0x180a83bb9: add r8, rdx
    r8 = t394;

    // 0x180a83bc6: lea rdx, [rcx + r13]
    rdx = t395;

    // 0x180a83bca: add rdx, 0x4cb7d
    rdx = t396;

    // 0x180a83bd8: add r13, rcx
    r13 = t397;

    // 0x180a83bdf: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3562;

    // 0x180a83be6: sub rax, rbx
    rax = v8144;

    // 0x180a83be9: mov r11, qword ptr [rbp - 0x178]
    r11 = v3549;

    // 0x180a83bf0: sbb r8, r11
    r8 = t398;

    // 0x180a83bf3: movlhps xmm0, xmm1
    zmm0 = t399;

    // 0x180a83bfe: mov r9, rax
    r9 = v8244;

    // 0x180a83c01: add r9, rbx
    r9 = v8217;

    // 0x180a83c04: mov r10, r8
    r10 = v8240;

    // 0x180a83c11: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6419;

    // 0x180a83c19: and r14b, byte ptr [rbp - 3]
    r14 = t400;

    // 0x180a83c25: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7558;

    // 0x180a83c2e: mov rcx, r15
    rcx = v8142;

    // 0x180a83c31: sub rcx, rbx
    rcx = v8316;

    // 0x180a83c34: mov r13, r12
    r13 = v8133;

    // 0x180a83c37: sbb r13, r11
    r13 = t401;

    // 0x180a83c3a: sub rcx, rax
    rcx = v8318;

    // 0x180a83c3d: sbb r13, r8
    r13 = t402;

    // 0x180a83c48: add rcx, r9
    rcx = v8250;

    // 0x180a83c4e: mov r11, qword ptr [rbp - 0x180]
    r11 = v3575;

    // 0x180a83c55: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5528;

    // 0x180a83c59: sub r11, rdx
    r11 = t403;

    // 0x180a83c5c: mov r9, qword ptr [rbp - 0x68]
    r9 = v6603;

    // 0x180a83c60: or r9, qword ptr [rbp - 0x78]
    r9 = t404;

    // 0x180a83c64: mov r8, r9
    r8 = v8390;

    // 0x180a83c67: or r8, qword ptr [rbp - 0x30]
    r8 = v8397;

    // 0x180a83c6b: or r8, rdi
    r8 = v8399;

    // 0x180a83c6e: or r8, qword ptr [rbp - 0x20]
    r8 = v8406;

    // 0x180a83c72: mov r15, qword ptr [rbp - 0x48]
    r15 = v4293;

    // 0x180a83c76: mov rax, r15
    rax = v8420;

    // 0x180a83c79: or rax, r8
    rax = t405;

    // 0x180a83c7c: imul r11, rax
    r11 = t406;

    // 0x180a83c80: add r11, rdx
    r11 = t407;

    // 0x180a83c8d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3060;

    // 0x180a83c94: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3601;

    // 0x180a83c9b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3636;

    // 0x180a83ca2: sub rdi, rbx
    rdi = t408;

    // 0x180a83ca5: sub rdi, rsi
    rdi = t409;

    // 0x180a83ca8: mov r10, rdi
    r10 = v8466;

    // 0x180a83cb5: add rdi, r10
    rdi = t410;

    // 0x180a83cb8: imul rdi, rax
    rdi = t411;

    // 0x180a83ccc: add rax, rdi
    rax = t412;

    // 0x180a83ce6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3614;

    // 0x180a83ced: imul rsi, rdi
    rsi = t413;

    // 0x180a83cfe: add rsi, r14
    rsi = t414;

    // 0x180a83d01: add r14, rdi
    r14 = t415;

    // 0x180a83d04: sub rsi, r10
    rsi = t416;

    // 0x180a83d07: sub r14, r10
    r14 = t417;

    // 0x180a83d0d: imul rsi, r15
    rsi = t418;

    // 0x180a83d11: sub r14, rsi
    r14 = t419;

    // 0x180a83d14: add r10, rsi
    r10 = t420;

    // 0x180a83d21: add rbx, r10
    rbx = t421;

    // 0x180a83d24: imul r14, r8
    r14 = t422;

    // 0x180a83d28: add rbx, r14
    rbx = t423;

    // 0x180a83d2b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4235;

    // 0x180a83d32: or rsi, qword ptr [rbp - 0x160]
    rsi = t424;

    // 0x180a83d3b: or rsi, qword ptr [rbp - 0x168]
    rsi = t425;

    // 0x180a83d42: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x180a83d49: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8179;

    // 0x180a83d54: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7961;

    // 0x180a83d71: setne dl
    rdx = t426;

    // 0x180a83d7e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3888;

    // 0x180a83d85: mov rsi, r15
    rsi = v8724;

    // 0x180a83d88: xor rsi, r11
    rsi = t427;

    // 0x180a83d8b: imul rsi, r11
    rsi = t428;

    // 0x180a83d8f: mov rax, rsi
    rax = v8735;

    // 0x180a83d99: shr rax, cl
    rax = t429;

    // 0x180a83d9c: mov rdi, rsi
    rdi = v8735;

    // 0x180a83d9f: mov r14b, byte ptr [rbp - 1]
    r14 = t430;

    // 0x180a83da3: mov ecx, r14d
    rcx = t431;

    // 0x180a83da6: shr rdi, cl
    rdi = t432;

    // 0x180a83da9: mov ecx, eax
    rcx = t433;

    // 0x180a83dab: shr rdi, cl
    rdi = t434;

    // 0x180a83db6: xor esi, edi
    rsi = t435;

    // 0x180a83db8: imul r11d, esi
    r11 = t436;

    // 0x180a83dc6: mov rdi, r15
    rdi = v8724;

    // 0x180a83dc9: xor rdi, rbx
    rdi = t437;

    // 0x180a83dcc: imul rdi, rbx
    rdi = t438;

    // 0x180a83dd0: mov rax, rdi
    rax = v8811;

    // 0x180a83dd6: shr rax, cl
    rax = t439;

    // 0x180a83dd9: mov rsi, rdi
    rsi = v8811;

    // 0x180a83ddc: mov ecx, r14d
    rcx = t440;

    // 0x180a83ddf: shr rsi, cl
    rsi = t441;

    // 0x180a83de2: mov ecx, eax
    rcx = t442;

    // 0x180a83de4: shr rsi, cl
    rsi = t443;

    // 0x180a83de7: xor edi, esi
    rdi = t444;

    // 0x180a83de9: imul ebx, edi
    rbx = t445;

    // 0x180a83dec: xor ebx, r11d
    rbx = t446;

    // 0x180a83def: xor bl, 0xaf
    rbx = t447;

    // 0x180a83df2: add bl, 0x82
    rbx = t448;

    // 0x180a83df5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3691;

    // 0x180a83dfc: mov rsi, rcx
    rsi = v8884;

    // 0x180a83dff: and rsi, 0xffffffffffffff00
    rsi = t449;

    // 0x180a83e06: movzx eax, bl
    rax = t450;

    // 0x180a83e09: or rax, rsi
    rax = t451;

    // 0x180a83e16: imul rax, rdi
    rax = t452;

    // 0x180a83e1a: sub rax, rcx
    rax = t453;

    // 0x180a83e1d: mov r15, rcx
    r15 = v8884;

    // 0x180a83e20: imul rax, qword ptr [rbp - 0xb8]
    rax = t454;

    // 0x180a83e28: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6217;

    // 0x180a83e35: or rcx, rsi
    rcx = t455;

    // 0x180a83e38: imul rcx, rdi
    rcx = t456;

    // 0x180a83e3c: sub rcx, r15
    rcx = t457;

    // 0x180a83e3f: sub rcx, rax
    rcx = t458;

    // 0x180a83e42: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3451;

    // 0x180a83e49: imul rcx, rsi
    rcx = t459;

    // 0x180a83e57: sub r10, qword ptr [rbp - 0x58]
    r10 = t460;

    // 0x180a83e5b: imul r10, rsi
    r10 = t461;

    // 0x180a83e5f: mov ebx, esi
    rbx = t63;

    // 0x180a83e61: not bl
    rbx = t462;

    // 0x180a83e63: movzx esi, bl
    rsi = t463;

    // 0x180a83e66: and esi, edx
    rsi = t464;

    // 0x180a83e68: or rsi, r8
    rsi = t465;

    // 0x180a83e75: imul rdi, rsi
    rdi = t466;

    // 0x180a83e83: add rsi, rdi
    rsi = t467;

    // 0x180a83e86: imul rsi, qword ptr [rbp - 0x198]
    rsi = t468;

    // 0x180a83ea0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4293;

    // 0x180a83ea4: imul rdx, rsi
    rdx = t469;

    // 0x180a83ebd: imul rdx, rsi
    rdx = t470;

    // 0x180a83ec5: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v2821;

    // 0x180a83ecc: imul rsi, r14
    rsi = t471;

    // 0x180a83eda: imul rdi, rsi
    rdi = t472;

    // 0x180a83ee8: imul rbx, rsi
    rbx = t473;

    // 0x180a83eec: sub rbx, r14
    rbx = t474;

    // 0x180a83eef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3678;

    // 0x180a83ef3: add rsi, rbx
    rsi = v9101;

    // 0x180a83ef6: imul r9, rsi
    r9 = t475;

    // 0x180a83efa: sub rsi, r9
    rsi = t476;

    // 0x180a83efd: mov r13, rsi
    r13 = v9123;

    // 0x180a83f0a: add rsi, r13
    rsi = t477;

    // 0x180a83f0d: add rbx, qword ptr [rbp - 0xa8]
    rbx = v9101;

    // 0x180a83f14: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7020;

    // 0x180a83f1c: sub rbx, r9
    rbx = t478;

    // 0x180a83f1f: sub rbx, rsi
    rbx = v9157;

    // 0x180a83f2a: add r9, r14
    r9 = t479;

    // 0x180a83f2d: add r9, rdi
    r9 = t480;

    // 0x180a83f30: add r9, rsi
    r9 = v9185;

    // 0x180a83f33: add r9, rbx
    r9 = v9193;

    // 0x180a83f36: mov r11, r12
    r11 = v8648;

    // 0x180a83f41: add rcx, rax
    rcx = t481;

    // 0x180a83f44: add r15, rcx
    r15 = t482;

    // 0x180a83f47: neg rcx
    rcx = t483;

    // 0x180a83f4a: imul rcx, r8
    rcx = t484;

    // 0x180a83f4e: add rcx, r15
    rcx = t485;

    // 0x180a83f63: add rax, qword ptr [rbp - 0x1a0]
    rax = v9269;

    // 0x180a83f6a: mov r8, qword ptr [rbp - 0x78]
    r8 = v6438;

    // 0x180a83f6e: imul rax, r8
    rax = v9271;

    // 0x180a83f83: mov r14, rdx
    r14 = v9151;

    // 0x180a83f86: add rcx, rax
    rcx = v9281;

    // 0x180a83fa3: mov r9, qword ptr [rbp - 0x18]
    r9 = v7341;

    // 0x180a83fab: add rsi, rax
    rsi = v9331;

    // 0x180a83fb6: mov r13, qword ptr [rbp - 0x58]
    r13 = v6116;

    // 0x180a83fba: lea rsi, [r10 + r13]
    rsi = t486;

    // 0x180a83fbe: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3404;

    // 0x180a83fc5: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3726;

    // 0x180a83fcc: sub rdi, rsi
    rdi = t487;

    // 0x180a83fcf: sub rdi, r15
    rdi = t488;

    // 0x180a83fdc: add rcx, rdi
    rcx = t489;

    // 0x180a83fe9: imul rdi, r8
    rdi = v9388;

    // 0x180a83fed: imul rcx, r8
    rcx = v9380;

    // 0x180a83ffb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9068;

    // 0x180a83fff: add rax, rdx
    rax = t490;

    // 0x180a84002: imul rax, r8
    rax = v9402;

    // 0x180a84010: imul r8, r12
    r8 = v9414;

    // 0x180a84028: sub r8, rbx
    r8 = v9416;

    // 0x180a84038: add rbx, rdi
    rbx = v9390;

    // 0x180a8403e: imul r14, r9
    r14 = 0x0;

    // 0x180a84042: add rbx, r14
    rbx = v9476;

    // 0x180a8404c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7245;

    // 0x180a84050: sub rdi, rsi
    rdi = t491;

    // 0x180a84053: sub rdi, rcx
    rdi = t492;

    // 0x180a84060: add rsi, rdi
    rsi = t493;

    // 0x180a84063: mov rdi, r15
    rdi = v9358;

    // 0x180a84066: mov r8, r13
    r8 = v9354;

    // 0x180a84069: add r8, r15
    r8 = t494;

    // 0x180a8406c: add r8, r10
    r8 = t495;

    // 0x180a8406f: add r8, rcx
    r8 = t496;

    // 0x180a8407c: add rcx, r8
    rcx = t497;

    // 0x180a84083: add rcx, rsi
    rcx = v9557;

    // 0x180a8408d: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3588;

    // 0x180a840b6: mov rdi, rdx
    rdi = v9400;

    // 0x180a840b9: sub rdi, rax
    rdi = t498;

    // 0x180a840c6: add rcx, rdi
    rcx = t499;

    // 0x180a840c9: imul rcx, qword ptr [rbp - 0x68]
    rcx = t500;

    // 0x180a840ce: sub rdi, rcx
    rdi = t501;

    // 0x180a840db: add rsi, rdi
    rsi = t502;

    // 0x180a840e3: sub rdi, rsi
    rdi = v9654;

    // 0x180a840e6: mov rdx, rsi
    rdx = v9672;

    // 0x180a840f3: add rsi, rdi
    rsi = t503;

    // 0x180a840f6: imul rsi, r9
    rsi = 0x0;

    // 0x180a840fa: sub rdi, rsi
    rdi = v9676;

    // 0x180a840fd: mov r9, rdi
    r9 = v9700;

    // 0x180a8410a: add rdi, r9
    rdi = t504;

    // 0x180a8410d: imul rdi, qword ptr [rbp - 0x20]
    rdi = 0x0;

    // 0x180a84112: mov r9, qword ptr [rbp - 0x40]
    r9 = v8198;

    // 0x180a84116: add r8, r9
    r8 = t505;

    // 0x180a84119: add r8, 0x4cb7d
    r8 = t506;

    // 0x180a84120: add rax, qword ptr [rbp - 0x10]
    rax = t507;

    // 0x180a84124: add rax, rcx
    rax = t508;

    // 0x180a84127: add rax, rdx
    rax = v9750;

    // 0x180a8412a: add rax, rsi
    rax = v9758;

    // 0x180a8412d: add rax, rdi
    rax = v9766;

    // 0x180a8413a: add rcx, rax
    rcx = t509;

    // 0x180a8413d: add rcx, r8
    rcx = t510;

    // 0x180a84140: mov r12, r11
    r12 = v9209;

    // 0x180a8414a: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803f3f21: mov rbp, qword ptr [r12 + 0x1b8]
    rbp = v9600;

    // 0x1803f3f29: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = 0x0;

    // 0x1803f3f32: movups xmm1, xmmword ptr [r12 + 0x1a8]
    zmm1 = t511;

    // 0x1803c0091: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0096;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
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
    *(uint8_t*)0x7fff001fee7f = t519;
    *(uint8_t*)0x7fff001fee7e = t520;
    *(uint8_t*)0x7fff001fee7d = t521;
    *(uint8_t*)0x7fff001fee7c = t522;
    *(uint8_t*)0x7fff001fee7b = t523;
    *(uint8_t*)0x7fff001fee7a = t524;
    *(uint8_t*)0x7fff001fee79 = t525;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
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
    *(uint8_t*)0x7fff001feebf = t533;
    *(uint8_t*)0x7fff001feebe = t534;
    *(uint8_t*)0x7fff001feebd = t535;
    *(uint8_t*)0x7fff001feebc = t536;
    *(uint8_t*)0x7fff001feebb = t537;
    *(uint8_t*)0x7fff001feeba = t538;
    *(uint8_t*)0x7fff001feeb9 = t539;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t540;
    *(uint8_t*)0x7fff001feec6 = t541;
    *(uint8_t*)0x7fff001feec5 = t542;
    *(uint8_t*)0x7fff001feec4 = t543;
    *(uint8_t*)0x7fff001feec3 = t544;
    *(uint8_t*)0x7fff001feec2 = t545;
    *(uint8_t*)0x7fff001feec1 = t546;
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
    *(uint8_t*)0x7fff001feee7 = t547;
    *(uint8_t*)0x7fff001feee6 = t548;
    *(uint8_t*)0x7fff001feee5 = t549;
    *(uint8_t*)0x7fff001feee4 = t550;
    *(uint8_t*)0x7fff001feee3 = t551;
    *(uint8_t*)0x7fff001feee2 = t552;
    *(uint8_t*)0x7fff001feee1 = t553;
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
    *(uint8_t*)0x7fff001feeff = t554;
    *(uint8_t*)0x7fff001feefe = t555;
    *(uint8_t*)0x7fff001feefd = t556;
    *(uint8_t*)0x7fff001feefc = t557;
    *(uint8_t*)0x7fff001feefb = t558;
    *(uint8_t*)0x7fff001feefa = t559;
    *(uint8_t*)0x7fff001feef9 = t560;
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
    *(uint8_t*)0x7fff001fef0f = t561;
    *(uint8_t*)0x7fff001fef0e = t562;
    *(uint8_t*)0x7fff001fef0d = t563;
    *(uint8_t*)0x7fff001fef0c = t564;
    *(uint8_t*)0x7fff001fef0b = t565;
    *(uint8_t*)0x7fff001fef0a = t566;
    *(uint8_t*)0x7fff001fef09 = t567;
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
    *(uint8_t*)0x7fff001fef37 = t568;
    *(uint8_t*)0x7fff001fef36 = t569;
    *(uint8_t*)0x7fff001fef35 = t570;
    *(uint8_t*)0x7fff001fef34 = t571;
    *(uint8_t*)0x7fff001fef33 = t572;
    *(uint8_t*)0x7fff001fef32 = t573;
    *(uint8_t*)0x7fff001fef31 = t574;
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
    *(uint8_t*)0x7fff001fef67 = t575;
    *(uint8_t*)0x7fff001fef66 = t576;
    *(uint8_t*)0x7fff001fef65 = t577;
    *(uint8_t*)0x7fff001fef64 = t578;
    *(uint8_t*)0x7fff001fef63 = t579;
    *(uint8_t*)0x7fff001fef62 = t580;
    *(uint8_t*)0x7fff001fef61 = t581;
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
    *(uint8_t*)0x7fff001fef7f = t582;
    *(uint8_t*)0x7fff001fef7e = t583;
    *(uint8_t*)0x7fff001fef7d = t584;
    *(uint8_t*)0x7fff001fef7c = t585;
    *(uint8_t*)0x7fff001fef7b = t586;
    *(uint8_t*)0x7fff001fef7a = t587;
    *(uint8_t*)0x7fff001fef79 = t588;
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
    *(uint8_t*)0x7fff001fefbf = t589;
    *(uint8_t*)0x7fff001fefbe = t590;
    *(uint8_t*)0x7fff001fefbd = t591;
    *(uint8_t*)0x7fff001fefbc = t592;
    *(uint8_t*)0x7fff001fefbb = t593;
    *(uint8_t*)0x7fff001fefba = t594;
    *(uint8_t*)0x7fff001fefb9 = t595;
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

    // 0x1803c00a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f30030: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3003e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180f30053: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180a82b7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t589;
    *(uint8_t*)0x7fff001fee36 = t590;
    *(uint8_t*)0x7fff001fee35 = t591;
    *(uint8_t*)0x7fff001fee34 = t592;
    *(uint8_t*)0x7fff001fee33 = t593;
    *(uint8_t*)0x7fff001fee32 = t594;
    *(uint8_t*)0x7fff001fee31 = t595;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a82b91: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x180a82b95: mov ebx, dword ptr [r12 + 0xb8]
    *(bytes<0>*)<sym> = t603;

    // 0x180a82baf: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t604;
    *(uint8_t*)0x7fff001fede6 = t605;
    *(uint8_t*)0x7fff001fede5 = t606;
    *(uint8_t*)0x7fff001fede4 = t607;
    *(uint8_t*)0x7fff001fede3 = t608;
    *(uint8_t*)0x7fff001fede2 = t609;
    *(uint8_t*)0x7fff001fede1 = t610;
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x180a82bb6: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180a82bc0: shr r12d, 0x13
    *(bytes<0>*)<sym> = t611;

    // 0x180a82bd8: sub eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x180a82bda: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0xf;
    *(uint8_t*)0x7fff001fec7e = 0xdf;
    *(uint8_t*)0x7fff001fec7d = 0x47;
    *(uint8_t*)0x7fff001fec7c = 0xcf;
    *(uint8_t*)0x7fff001fec7b = 0x99;
    *(uint8_t*)0x7fff001fec7a = 0x88;
    *(uint8_t*)0x7fff001fec79 = 0x74;
    *(uint64_t*)0x7fff001fec78 = v2821;

    // 0x180a82be1: cmp edx, 1
    *(bytes<0>*)<sym> = 0x78b88;

    // 0x180a82be8: and eax, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x180a82beb: cmp eax, edx
    *(bytes<0>*)<sym> = t614;

    // 0x180a82bf2: sub r12d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x180a82bf8: shr edx, 0xc
    *(bytes<0>*)<sym> = t616;

    // 0x180a82bfb: and edx, 1
    *(bytes<0>*)<sym> = t617;

    // 0x180a82c03: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t618;

    // 0x180a82c08: xor esi, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x180a82c0d: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = t620;
    *(uint8_t*)0x7fff001fedea = t621;
    *(uint8_t*)0x7fff001fede9 = t622;
    *(uint32_t*)0x7fff001fede8 = v3003;

    // 0x180a82c16: shl r12d, 0x13
    *(bytes<0>*)<sym> = t623;

    // 0x180a82c1a: or r12d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x180a82c38: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3060;

    // 0x180a82c61: mov ecx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x180a82c92: mov ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x180a82ccb: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x180a82cd2: mov ecx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x180a82d24: mov ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x180a82d4d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x8f;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0xa5;
    *(uint8_t*)0x7fff001fed64 = 0xf0;
    *(uint8_t*)0x7fff001fed63 = 0xa8;
    *(uint8_t*)0x7fff001fed62 = 0x23;
    *(uint8_t*)0x7fff001fed61 = 0x50;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x180a82d64: movzx eax, bl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x180a82d67: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t631;
    *(uint8_t*)0x7fff001fed96 = t632;
    *(uint8_t*)0x7fff001fed95 = t633;
    *(uint8_t*)0x7fff001fed94 = t634;
    *(uint8_t*)0x7fff001fed93 = t635;
    *(uint8_t*)0x7fff001fed92 = t636;
    *(uint8_t*)0x7fff001fed91 = t637;
    *(uint64_t*)0x7fff001fed90 = v3451;

    // 0x180a82d86: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2d210de49683e660;

    // 0x180a82d8f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3489;

    // 0x180a82dab: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t638;
    *(uint8_t*)0x7fff001fedd6 = t639;
    *(uint8_t*)0x7fff001fedd5 = t640;
    *(uint8_t*)0x7fff001fedd4 = t641;
    *(uint8_t*)0x7fff001fedd3 = t642;
    *(uint8_t*)0x7fff001fedd2 = t643;
    *(uint8_t*)0x7fff001fedd1 = t644;
    *(uint64_t*)0x7fff001fedd0 = v3532;

    // 0x180a82db7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3549;

    // 0x180a82dc2: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3562;

    // 0x180a82dcd: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t645;
    *(uint8_t*)0x7fff001fecb6 = t646;
    *(uint8_t*)0x7fff001fecb5 = t647;
    *(uint8_t*)0x7fff001fecb4 = t648;
    *(uint8_t*)0x7fff001fecb3 = t649;
    *(uint8_t*)0x7fff001fecb2 = t650;
    *(uint8_t*)0x7fff001fecb1 = t651;
    *(uint64_t*)0x7fff001fecb0 = v3575;

    // 0x180a82dd8: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xb6;
    *(uint64_t*)0x7fff001fec80 = v3588;

    // 0x180a82de3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t652;
    *(uint8_t*)0x7fff001fecae = t653;
    *(uint8_t*)0x7fff001fecad = t654;
    *(uint8_t*)0x7fff001fecac = t655;
    *(uint8_t*)0x7fff001fecab = t656;
    *(uint8_t*)0x7fff001fecaa = t657;
    *(uint8_t*)0x7fff001feca9 = t658;
    *(uint64_t*)0x7fff001feca8 = v3601;

    // 0x180a82df1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t659;
    *(uint8_t*)0x7fff001fed76 = t660;
    *(uint8_t*)0x7fff001fed75 = t661;
    *(uint8_t*)0x7fff001fed74 = t662;
    *(uint8_t*)0x7fff001fed73 = t663;
    *(uint8_t*)0x7fff001fed72 = t664;
    *(uint8_t*)0x7fff001fed71 = t665;
    *(uint64_t*)0x7fff001fed70 = v3614;

    // 0x180a82dfe: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180a82e0b: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3636;

    // 0x180a82e12: mov eax, dword ptr [rdi + 0xf0]
    *(bytes<0>*)<sym> = t666;

    // 0x180a82e1f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3652;

    // 0x180a82e2a: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t667;
    *(uint8_t*)0x7fff001fec9e = t668;
    *(uint8_t*)0x7fff001fec9d = t669;
    *(uint8_t*)0x7fff001fec9c = t670;
    *(uint8_t*)0x7fff001fec9b = t671;
    *(uint8_t*)0x7fff001fec9a = t672;
    *(uint8_t*)0x7fff001fec99 = t673;
    *(uint64_t*)0x7fff001fec98 = v3665;

    // 0x180a82e38: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3678;

    // 0x180a82e43: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t674;
    *(uint8_t*)0x7fff001feca6 = t675;
    *(uint8_t*)0x7fff001feca5 = t676;
    *(uint8_t*)0x7fff001feca4 = t677;
    *(uint8_t*)0x7fff001feca3 = t678;
    *(uint8_t*)0x7fff001feca2 = t679;
    *(uint8_t*)0x7fff001feca1 = t680;
    *(uint64_t*)0x7fff001feca0 = v3691;

    // 0x180a82e50: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180a82e59: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3713;

    // 0x180a82e63: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3726;

    // 0x180a82e93: neg ecx
    *(bytes<0>*)<sym> = t681;

    // 0x180a82e9a: and ecx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180a82e9e: sub edx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x180a82ea3: shr eax, 0x13
    *(bytes<0>*)<sym> = t683;

    // 0x180a82ea6: cmp ecx, 1
    *(bytes<0>*)<sym> = t684;

    // 0x180a82ead: sub esi, eax
    *(bytes<0>*)<sym> = t685;

    // 0x180a82eaf: and edx, edi
    *(bytes<0>*)<sym> = t686;

    // 0x180a82eb1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a82eba: shl eax, 0x13
    *(bytes<0>*)<sym> = t687;

    // 0x180a82ebd: or eax, edx
    *(bytes<0>*)<sym> = t688;

    // 0x180a82ee9: mov ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x180a82eef: mov ecx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x180a82f13: mov ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x180a82f19: mov ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x180a82f32: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t692;
    *(uint8_t*)0x7fff001fed86 = t693;
    *(uint8_t*)0x7fff001fed85 = t694;
    *(uint8_t*)0x7fff001fed84 = t695;
    *(uint8_t*)0x7fff001fed83 = t696;
    *(uint8_t*)0x7fff001fed82 = t697;
    *(uint8_t*)0x7fff001fed81 = t698;
    *(uint64_t*)0x7fff001fed80 = v3888;

    // 0x180a82f46: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x60;

    // 0x180a82f5b: mov ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x180a82f61: mov ecx, eax
    *(bytes<0>*)<sym> = t699;

    // 0x180a82f76: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t700;
    *(uint8_t*)0x7fff001fecd6 = t701;
    *(uint8_t*)0x7fff001fecd5 = t702;
    *(uint8_t*)0x7fff001fecd4 = t703;
    *(uint8_t*)0x7fff001fecd3 = t704;
    *(uint8_t*)0x7fff001fecd2 = t705;
    *(uint8_t*)0x7fff001fecd1 = t706;
    *(uint64_t*)0x7fff001fecd0 = v4082;

    // 0x180a82f87: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t707;
    *(uint8_t*)0x7fff001fedbe = t708;
    *(uint8_t*)0x7fff001fedbd = t709;
    *(uint8_t*)0x7fff001fedbc = t710;
    *(uint8_t*)0x7fff001fedbb = t711;
    *(uint8_t*)0x7fff001fedba = t712;
    *(uint8_t*)0x7fff001fedb9 = t713;
    *(uint64_t*)0x7fff001fedb8 = v4056;

    // 0x180a82f98: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t714;
    *(uint8_t*)0x7fff001fecce = t715;
    *(uint8_t*)0x7fff001feccd = t716;
    *(uint8_t*)0x7fff001feccc = t717;
    *(uint8_t*)0x7fff001feccb = t718;
    *(uint8_t*)0x7fff001fecca = t719;
    *(uint8_t*)0x7fff001fecc9 = t720;
    *(uint64_t*)0x7fff001fecc8 = v4133;

    // 0x180a82fc6: mov ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x180a82fcc: mov ecx, eax
    *(bytes<0>*)<sym> = t721;

    // 0x180a82fe8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t722;
    *(uint8_t*)0x7fff001fecde = t723;
    *(uint8_t*)0x7fff001fecdd = t724;
    *(uint8_t*)0x7fff001fecdc = t725;
    *(uint8_t*)0x7fff001fecdb = t726;
    *(uint8_t*)0x7fff001fecda = t727;
    *(uint8_t*)0x7fff001fecd9 = t728;
    *(uint64_t*)0x7fff001fecd8 = v4235;

    // 0x180a82ff7: and eax, edx
    *(bytes<0>*)<sym> = t729;

    // 0x180a82ff9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t730;
    *(uint8_t*)0x7fff001fed7e = t731;
    *(uint8_t*)0x7fff001fed7d = t732;
    *(uint8_t*)0x7fff001fed7c = t733;
    *(uint8_t*)0x7fff001fed7b = t734;
    *(uint8_t*)0x7fff001fed7a = t735;
    *(uint8_t*)0x7fff001fed79 = t736;
    *(uint64_t*)0x7fff001fed78 = v4258;

    // 0x180a83054: mov dword ptr [rax + r9], ecx
    *(uint8_t*)0x7fff001fed53 = t737;
    *(uint8_t*)0x7fff001fed52 = t738;
    *(uint8_t*)0x7fff001fed51 = t739;
    *(uint32_t*)0x7fff001fed50 = t740;

    // 0x180a83076: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4285;

    // 0x180a8307e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t741;
    *(uint8_t*)0x7fff001fedee = t742;
    *(uint8_t*)0x7fff001feded = t743;
    *(uint8_t*)0x7fff001fedec = t744;
    *(uint8_t*)0x7fff001fedeb = t745;
    *(uint8_t*)0x7fff001fedea = t746;
    *(uint8_t*)0x7fff001fede9 = t747;
    *(uint64_t*)0x7fff001fede8 = v4293;

    // 0x180a83086: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4315;

    // 0x180a830d3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t748;
    *(uint8_t*)0x7fff001fedce = t749;
    *(uint8_t*)0x7fff001fedcd = t750;
    *(uint8_t*)0x7fff001fedcc = t751;
    *(uint8_t*)0x7fff001fedcb = t752;
    *(uint8_t*)0x7fff001fedca = t753;
    *(uint8_t*)0x7fff001fedc9 = t754;
    *(uint64_t*)0x7fff001fedc8 = v4518;

    // 0x180a830e2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v4543;

    // 0x180a830f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd92960626f175132;

    // 0x180a830f8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4575;

    // 0x180a8312d: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t762;

    // 0x180a83135: and r8d, r9d
    *(bytes<0>*)<sym> = t763;

    // 0x180a83138: and eax, r9d
    *(bytes<0>*)<sym> = t763;

    // 0x180a8313b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t764;
    *(uint8_t*)0x7fff001fee0e = t765;
    *(uint8_t*)0x7fff001fee0d = t766;
    *(uint8_t*)0x7fff001fee0c = t767;
    *(uint8_t*)0x7fff001fee0b = t768;
    *(uint8_t*)0x7fff001fee0a = t769;
    *(uint8_t*)0x7fff001fee09 = t770;
    *(uint64_t*)0x7fff001fee08 = v4629;

    // 0x180a83153: add eax, edx
    *(bytes<0>*)<sym> = t771;

    // 0x180a8315e: cmp ecx, r8d
    *(bytes<0>*)<sym> = t772;

    // 0x180a8316c: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a83173: add eax, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180a83178: and r8d, r9d
    *(bytes<0>*)<sym> = t774;

    // 0x180a83181: and r9d, eax
    *(bytes<0>*)<sym> = t775;

    // 0x180a8318b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t776;
    *(uint8_t*)0x7fff001fee0e = t777;
    *(uint8_t*)0x7fff001fee0d = t778;
    *(uint8_t*)0x7fff001fee0c = t779;
    *(uint8_t*)0x7fff001fee0b = t780;
    *(uint8_t*)0x7fff001fee0a = t781;
    *(uint8_t*)0x7fff001fee09 = t782;
    *(uint64_t*)0x7fff001fee08 = v4778;

    // 0x180a8319e: cmp r12d, r8d
    *(bytes<0>*)<sym> = t783;

    // 0x180a831b6: add edx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x180a831ba: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t785;

    // 0x180a831c3: and eax, esi
    *(bytes<0>*)<sym> = t786;

    // 0x180a831c5: or eax, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x180a831c9: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a831d4: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a831e3: add ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t788;

    // 0x180a831e9: add ebx, eax
    *(bytes<0>*)<sym> = t789;

    // 0x180a8327e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t790;
    *(uint8_t*)0x7fff001fedb6 = t791;
    *(uint8_t*)0x7fff001fedb5 = t792;
    *(uint8_t*)0x7fff001fedb4 = t793;
    *(uint8_t*)0x7fff001fedb3 = t794;
    *(uint8_t*)0x7fff001fedb2 = t795;
    *(uint8_t*)0x7fff001fedb1 = t796;
    *(uint64_t*)0x7fff001fedb0 = v5156;

    // 0x180a83287: mov eax, r13d
    *(bytes<0>*)<sym> = t797;

    // 0x180a8328a: and eax, esi
    *(bytes<0>*)<sym> = t798;

    // 0x180a8328c: add eax, eax
    *(bytes<0>*)<sym> = t799;

    // 0x180a8328e: lea r9d, [rsi + r13]
    *(bytes<0>*)<sym> = t800;

    // 0x180a83297: and r9d, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x180a8329a: neg eax
    *(bytes<0>*)<sym> = t802;

    // 0x180a8329c: add eax, r13d
    *(bytes<0>*)<sym> = t803;

    // 0x180a8329f: add eax, 0x60a08b8
    *(bytes<0>*)<sym> = t804;

    // 0x180a832a4: and eax, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x180a832b4: and edx, 0x170b32be
    *(bytes<0>*)<sym> = t806;

    // 0x180a832bc: cmp r9d, esi
    *(bytes<0>*)<sym> = t807;

    // 0x180a832c4: cmp eax, r9d
    *(bytes<0>*)<sym> = t808;

    // 0x180a832cb: add r8d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x180a832d3: lea r10d, [r8 + rdi]
    *(bytes<0>*)<sym> = t810;

    // 0x180a832da: and r9d, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x180a832dd: sub r10d, edx
    *(bytes<0>*)<sym> = t812;

    // 0x180a832e0: sub r10d, esi
    *(bytes<0>*)<sym> = t813;

    // 0x180a832e3: and ecx, r10d
    *(bytes<0>*)<sym> = t814;

    // 0x180a832ff: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t815;

    // 0x180a8330d: cmp r9d, edi
    *(bytes<0>*)<sym> = t816;

    // 0x180a83317: or edx, esi
    *(bytes<0>*)<sym> = t817;

    // 0x180a83319: neg edx
    *(bytes<0>*)<sym> = t818;

    // 0x180a8331b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t819;

    // 0x180a83327: cmp ecx, r9d
    *(bytes<0>*)<sym> = t820;

    // 0x180a8334a: movzx eax, r8b
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x180a83355: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t823;
    *(uint8_t*)0x7fff001fedc6 = t824;
    *(uint8_t*)0x7fff001fedc5 = t825;
    *(uint8_t*)0x7fff001fedc4 = t826;
    *(uint8_t*)0x7fff001fedc3 = t827;
    *(uint8_t*)0x7fff001fedc2 = t828;
    *(uint8_t*)0x7fff001fedc1 = t829;
    *(uint64_t*)0x7fff001fedc0 = v5528;

    // 0x180a8339a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t830;
    *(uint8_t*)0x7fff001fed06 = t831;
    *(uint8_t*)0x7fff001fed05 = t832;
    *(uint8_t*)0x7fff001fed04 = t833;
    *(uint8_t*)0x7fff001fed03 = t834;
    *(uint8_t*)0x7fff001fed02 = t835;
    *(uint8_t*)0x7fff001fed01 = t836;
    *(uint64_t*)0x7fff001fed00 = v5613;

    // 0x180a833db: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t837;
    *(uint8_t*)0x7fff001fed0e = t838;
    *(uint8_t*)0x7fff001fed0d = t839;
    *(uint8_t*)0x7fff001fed0c = t840;
    *(uint8_t*)0x7fff001fed0b = t841;
    *(uint8_t*)0x7fff001fed0a = t842;
    *(uint8_t*)0x7fff001fed09 = t843;
    *(uint64_t*)0x7fff001fed08 = v5703;

    // 0x180a83401: mov ecx, r13d
    *(bytes<0>*)<sym> = t797;

    // 0x180a83404: and ecx, eax
    *(bytes<0>*)<sym> = t844;

    // 0x180a83406: mov esi, r13d
    *(bytes<0>*)<sym> = t797;

    // 0x180a83409: shl esi, 0x10
    *(bytes<0>*)<sym> = t845;

    // 0x180a8340c: or esi, ecx
    *(bytes<0>*)<sym> = t846;

    // 0x180a8340e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t847;
    *(uint8_t*)0x7fff001fecee = t848;
    *(uint8_t*)0x7fff001feced = t849;
    *(uint8_t*)0x7fff001fecec = t850;
    *(uint8_t*)0x7fff001feceb = t851;
    *(uint8_t*)0x7fff001fecea = t852;
    *(uint8_t*)0x7fff001fece9 = t853;
    *(uint64_t*)0x7fff001fece8 = v5774;

    // 0x180a8341e: sar esi, cl
    *(bytes<0>*)<sym> = t854;

    // 0x180a83433: mov edx, r13d
    *(bytes<0>*)<sym> = t797;

    // 0x180a83436: shr edx, 0x10
    *(bytes<0>*)<sym> = t855;

    // 0x180a8343e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t856;
    *(uint8_t*)0x7fff001fecf6 = t857;
    *(uint8_t*)0x7fff001fecf5 = t858;
    *(uint8_t*)0x7fff001fecf4 = t859;
    *(uint64_t*)0x7fff001fecf0 = v5843;

    // 0x180a83445: sar edx, cl
    *(bytes<0>*)<sym> = t860;

    // 0x180a83459: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5875;

    // 0x180a83464: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t861;
    *(uint8_t*)0x7fff001fed16 = t862;
    *(uint8_t*)0x7fff001fed15 = t863;
    *(uint8_t*)0x7fff001fed14 = t864;
    *(uint8_t*)0x7fff001fed13 = t865;
    *(uint8_t*)0x7fff001fed12 = t866;
    *(uint8_t*)0x7fff001fed11 = t867;
    *(uint64_t*)0x7fff001fed10 = v5901;

    // 0x180a8346b: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = v4360;
    *(uint8_t*)0x7fff001fed2a = v4361;
    *(uint8_t*)0x7fff001fed29 = v4362;
    *(uint64_t*)0x7fff001fed28 = v5081;

    // 0x180a83479: and eax, edx
    *(bytes<0>*)<sym> = t868;

    // 0x180a8347b: shl edx, 0x10
    *(bytes<0>*)<sym> = t869;

    // 0x180a8347e: or edx, eax
    *(bytes<0>*)<sym> = t870;

    // 0x180a83483: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t871;
    *(uint8_t*)0x7fff001fed26 = t872;
    *(uint8_t*)0x7fff001fed25 = t873;
    *(uint8_t*)0x7fff001fed24 = t874;
    *(uint8_t*)0x7fff001fed23 = t875;
    *(uint8_t*)0x7fff001fed22 = t876;
    *(uint8_t*)0x7fff001fed21 = t877;
    *(uint64_t*)0x7fff001fed20 = v5956;

    // 0x180a83491: mov edx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x180a83493: shl edx, 0x10
    *(bytes<0>*)<sym> = t879;

    // 0x180a83496: or edx, eax
    *(bytes<0>*)<sym> = t880;

    // 0x180a83498: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t881;
    *(uint8_t*)0x7fff001fecfe = t882;
    *(uint8_t*)0x7fff001fecfd = t883;
    *(uint8_t*)0x7fff001fecfc = t884;
    *(uint8_t*)0x7fff001fecfb = t885;
    *(uint8_t*)0x7fff001fecfa = t886;
    *(uint8_t*)0x7fff001fecf9 = t887;
    *(uint64_t*)0x7fff001fecf8 = v5997;

    // 0x180a8349f: sar esi, cl
    *(bytes<0>*)<sym> = t888;

    // 0x180a834a3: sar eax, cl
    *(bytes<0>*)<sym> = t889;

    // 0x180a834ac: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t890;
    *(uint8_t*)0x7fff001fed1e = t891;
    *(uint8_t*)0x7fff001fed1d = t892;
    *(uint8_t*)0x7fff001fed1c = t893;
    *(uint8_t*)0x7fff001fed1b = t894;
    *(uint8_t*)0x7fff001fed1a = t895;
    *(uint8_t*)0x7fff001fed19 = t896;
    *(uint64_t*)0x7fff001fed18 = v6040;

    // 0x180a834dd: mov ecx, eax
    *(bytes<0>*)<sym> = t897;

    // 0x180a834ed: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t898;
    *(uint8_t*)0x7fff001fedde = t899;
    *(uint8_t*)0x7fff001feddd = t900;
    *(uint8_t*)0x7fff001feddc = t901;
    *(uint8_t*)0x7fff001feddb = t902;
    *(uint8_t*)0x7fff001fedda = t903;
    *(uint8_t*)0x7fff001fedd9 = t904;
    *(uint64_t*)0x7fff001fedd8 = v6116;

    // 0x180a8354b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xb3;
    *(uint8_t*)0x7fff001fece2 = 0x2b;
    *(uint8_t*)0x7fff001fece1 = 0xf4;
    *(uint64_t*)0x7fff001fece0 = v6217;

    // 0x180a8355d: mov ecx, r8d
    *(bytes<0>*)<sym> = t905;

    // 0x180a8358e: mov ecx, r8d
    *(bytes<0>*)<sym> = t906;

    // 0x180a835c2: mov ecx, r8d
    *(bytes<0>*)<sym> = t907;

    // 0x180a835f5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6419;

    // 0x180a83603: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6438;

    // 0x180a83645: mov ecx, r8d
    *(bytes<0>*)<sym> = t908;

    // 0x180a83664: cmp r15, rcx
    *(bytes<0>*)<sym> = t909;

    // 0x180a83687: movzx eax, r12b
    *(bytes<0>*)<sym> = t910;
    *(bytes<0>*)<sym> = t911;

    // 0x180a8368b: and esi, eax
    *(bytes<0>*)<sym> = t912;

    // 0x180a83690: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t913;
    *(uint8_t*)0x7fff001fedce = t914;
    *(uint8_t*)0x7fff001fedcd = t915;
    *(uint8_t*)0x7fff001fedcc = t916;
    *(uint8_t*)0x7fff001fedcb = t917;
    *(uint8_t*)0x7fff001fedca = t918;
    *(uint8_t*)0x7fff001fedc9 = t919;
    *(uint64_t*)0x7fff001fedc8 = v6603;

    // 0x180a8369c: mov ecx, r8d
    *(bytes<0>*)<sym> = t920;

    // 0x180a836ac: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t921;
    *(uint8_t*)0x7fff001fee16 = t922;
    *(uint8_t*)0x7fff001fee15 = t923;
    *(uint8_t*)0x7fff001fee14 = t924;
    *(uint8_t*)0x7fff001fee13 = t925;
    *(uint8_t*)0x7fff001fee12 = t926;
    *(uint8_t*)0x7fff001fee11 = t927;
    *(uint64_t*)0x7fff001fee10 = v6162;

    // 0x180a837b5: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t928;
    *(uint8_t*)0x7fff001fed3e = t929;
    *(uint8_t*)0x7fff001fed3d = t930;
    *(uint8_t*)0x7fff001fed3c = t931;
    *(uint8_t*)0x7fff001fed3b = t932;
    *(uint8_t*)0x7fff001fed3a = t933;
    *(uint8_t*)0x7fff001fed39 = t934;
    *(uint64_t*)0x7fff001fed38 = v6689;

    // 0x180a837c3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t935;
    *(uint8_t*)0x7fff001fed46 = t936;
    *(uint8_t*)0x7fff001fed45 = t937;
    *(uint8_t*)0x7fff001fed44 = t938;
    *(uint8_t*)0x7fff001fed43 = t939;
    *(uint8_t*)0x7fff001fed42 = t940;
    *(uint8_t*)0x7fff001fed41 = t941;
    *(uint64_t*)0x7fff001fed40 = v6946;

    // 0x180a837d1: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t942;
    *(uint8_t*)0x7fff001fedf6 = t943;
    *(uint8_t*)0x7fff001fedf5 = t944;
    *(uint8_t*)0x7fff001fedf4 = t945;
    *(uint8_t*)0x7fff001fedf3 = t946;
    *(uint8_t*)0x7fff001fedf2 = t947;
    *(uint8_t*)0x7fff001fedf1 = t948;
    *(uint64_t*)0x7fff001fedf0 = v6991;

    // 0x180a837e6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7020;

    // 0x180a837ee: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7033;

    // 0x180a83808: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6703;

    // 0x180a83848: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xebbd7364a73ba7f5;

    // 0x180a8384e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7158;

    // 0x180a8388f: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001fed57 = t949;
    *(uint8_t*)0x7fff001fed56 = t950;
    *(uint8_t*)0x7fff001fed55 = t951;
    *(uint8_t*)0x7fff001fed54 = t952;
    *(uint8_t*)0x7fff001fed53 = t953;
    *(uint8_t*)0x7fff001fed52 = t954;
    *(uint8_t*)0x7fff001fed51 = t955;
    *(uint64_t*)0x7fff001fed50 = v7219;

    // 0x180a8389d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe7;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0xc1;
    *(uint8_t*)0x7fff001fedb4 = 0xb;
    *(uint8_t*)0x7fff001fedb3 = 0x45;
    *(uint8_t*)0x7fff001fedb2 = 0x33;
    *(uint8_t*)0x7fff001fedb1 = 0x6e;
    *(uint64_t*)0x7fff001fedb0 = v7245;

    // 0x180a838f0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7341;

    // 0x180a838fd: mov ecx, r8d
    *(bytes<0>*)<sym> = t956;

    // 0x180a8392f: mov ecx, eax
    *(bytes<0>*)<sym> = t957;

    // 0x180a8394c: cmp r14, rax
    *(bytes<0>*)<sym> = t958;

    // 0x180a83952: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t959;
    *(uint8_t*)0x7fff001fee2d = t959;

    // 0x180a8397a: mov ecx, r8d
    *(bytes<0>*)<sym> = t960;

    // 0x180a83996: cmp r12, rax
    *(bytes<0>*)<sym> = t961;

    // 0x180a8399f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7558;

    // 0x180a839e5: mov ecx, r8d
    *(bytes<0>*)<sym> = t962;

    // 0x180a83a02: mov dword ptr [rcx + r8], edi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180a83a0d: mov r12d, edx
    *(bytes<0>*)<sym> = t963;

    // 0x180a83a27: cmp rbx, rax
    *(bytes<0>*)<sym> = t964;

    // 0x180a83a53: mov ecx, r8d
    *(bytes<0>*)<sym> = t965;

    // 0x180a83a59: movsd xmm0, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t966;

    // 0x180a83a61: movsd xmm1, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t967;

    // 0x180a83ab4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7849;

    // 0x180a83ac5: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7883;

    // 0x180a83b17: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t968;
    *(uint8_t*)0x7fff001fedd6 = t969;
    *(uint8_t*)0x7fff001fedd5 = t970;
    *(uint8_t*)0x7fff001fedd4 = t971;
    *(uint8_t*)0x7fff001fedd3 = t972;
    *(uint8_t*)0x7fff001fedd2 = t973;
    *(uint8_t*)0x7fff001fedd1 = t974;
    *(uint64_t*)0x7fff001fedd0 = v7961;

    // 0x180a83b68: sar eax, cl
    *(bytes<0>*)<sym> = t975;

    // 0x180a83b71: sar edx, cl
    *(bytes<0>*)<sym> = t976;

    // 0x180a83b7e: sar r12d, cl
    *(bytes<0>*)<sym> = t977;

    // 0x180a83b88: sar esi, cl
    *(bytes<0>*)<sym> = t978;

    // 0x180a83bd1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t979;
    *(uint8_t*)0x7fff001fedae = t980;
    *(uint8_t*)0x7fff001fedad = t981;
    *(uint8_t*)0x7fff001fedac = t982;
    *(uint8_t*)0x7fff001fedab = t983;
    *(uint8_t*)0x7fff001fedaa = t984;
    *(uint8_t*)0x7fff001feda9 = t985;
    *(uint64_t*)0x7fff001feda8 = v8179;

    // 0x180a83bdb: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t986;
    *(uint8_t*)0x7fff001fedf6 = t987;
    *(uint8_t*)0x7fff001fedf5 = t988;
    *(uint8_t*)0x7fff001fedf4 = t989;
    *(uint8_t*)0x7fff001fedf3 = t990;
    *(uint8_t*)0x7fff001fedf2 = t991;
    *(uint8_t*)0x7fff001fedf1 = t992;
    *(uint64_t*)0x7fff001fedf0 = v8198;

    // 0x180a83bf3: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t993;

    // 0x180a83c15: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fed5f = t890;
    *(uint8_t*)0x7fff001fed5e = t891;
    *(uint8_t*)0x7fff001fed5d = t892;
    *(uint8_t*)0x7fff001fed5c = t893;
    *(uint8_t*)0x7fff001fed5b = t894;
    *(uint8_t*)0x7fff001fed5a = t895;
    *(uint8_t*)0x7fff001fed59 = t896;
    *(uint8_t*)0x7fff001fed58 = t994;
    *(uint8_t*)0x7fff001fed57 = t861;
    *(uint8_t*)0x7fff001fed56 = t862;
    *(uint8_t*)0x7fff001fed55 = t863;
    *(uint8_t*)0x7fff001fed54 = t864;
    *(uint8_t*)0x7fff001fed53 = t865;
    *(uint8_t*)0x7fff001fed52 = t866;
    *(uint8_t*)0x7fff001fed51 = t867;
    *(uint128_t*)0x7fff001fed50 = v8237;

    // 0x180a83d50: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t995;
    *(uint8_t*)0x7fff001fee46 = t996;
    *(uint8_t*)0x7fff001fee45 = t997;
    *(uint8_t*)0x7fff001fee44 = t998;
    *(uint8_t*)0x7fff001fee43 = t999;
    *(uint8_t*)0x7fff001fee42 = t1000;
    *(uint8_t*)0x7fff001fee41 = t1001;
    *(uint64_t*)0x7fff001fee40 = v8650;

    // 0x180a83d58: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1002;
    *(uint8_t*)0x7fff001fee4e = t1003;
    *(uint8_t*)0x7fff001fee4d = t1004;
    *(uint8_t*)0x7fff001fee4c = t1005;
    *(uint8_t*)0x7fff001fee4b = t1006;
    *(uint8_t*)0x7fff001fee4a = t1007;
    *(uint8_t*)0x7fff001fee49 = t1008;
    *(uint64_t*)0x7fff001fee48 = v8663;

    // 0x180a83d5d: mov qword ptr [r12 + 0x20], r13
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8368;

    // 0x180a83d62: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8360;

    // 0x180a83d67: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t1009;
    *(uint8_t*)0x7fff001fee7e = t1010;
    *(uint8_t*)0x7fff001fee7d = t1011;
    *(uint8_t*)0x7fff001fee7c = t1012;
    *(uint8_t*)0x7fff001fee7b = t1013;
    *(uint8_t*)0x7fff001fee7a = t1014;
    *(uint8_t*)0x7fff001fee79 = t1015;
    *(uint64_t*)0x7fff001fee78 = v8435;

    // 0x180a83d6c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1016;
    *(uint8_t*)0x7fff001feebe = t1017;
    *(uint8_t*)0x7fff001feebd = t1018;
    *(uint8_t*)0x7fff001feebc = t1019;
    *(uint8_t*)0x7fff001feebb = t1020;
    *(uint8_t*)0x7fff001feeba = t1021;
    *(uint8_t*)0x7fff001feeb9 = t1022;
    *(uint64_t*)0x7fff001feeb8 = v8508;

    // 0x180a83da3: mov ecx, r14d
    *(bytes<0>*)<sym> = t1023;

    // 0x180a83da9: mov ecx, eax
    *(bytes<0>*)<sym> = t1024;

    // 0x180a83dae: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t1025;
    *(uint8_t*)0x7fff001feec6 = t1026;
    *(uint8_t*)0x7fff001feec5 = t1027;
    *(uint8_t*)0x7fff001feec4 = t1028;
    *(uint8_t*)0x7fff001feec3 = t1029;
    *(uint8_t*)0x7fff001feec2 = t1030;
    *(uint8_t*)0x7fff001feec1 = t1031;
    *(uint64_t*)0x7fff001feec0 = v8617;

    // 0x180a83db6: xor esi, edi
    *(bytes<0>*)<sym> = t1032;

    // 0x180a83db8: imul r11d, esi
    *(bytes<0>*)<sym> = t1033;

    // 0x180a83ddc: mov ecx, r14d
    *(bytes<0>*)<sym> = t1023;

    // 0x180a83de2: mov ecx, eax
    *(bytes<0>*)<sym> = t1034;

    // 0x180a83de7: xor edi, esi
    *(bytes<0>*)<sym> = t1035;

    // 0x180a83de9: imul ebx, edi
    *(bytes<0>*)<sym> = t1036;

    // 0x180a83dec: xor ebx, r11d
    *(bytes<0>*)<sym> = t1037;

    // 0x180a83e06: movzx eax, bl
    *(bytes<0>*)<sym> = t1038;
    *(bytes<0>*)<sym> = t1039;

    // 0x180a83e63: movzx esi, bl
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x180a83e66: and esi, edx
    *(bytes<0>*)<sym> = t1042;

    // 0x180a83e8e: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t1043;
    *(uint8_t*)0x7fff001fef7e = t1044;
    *(uint8_t*)0x7fff001fef7d = t1045;
    *(uint8_t*)0x7fff001fef7c = t1046;
    *(uint8_t*)0x7fff001fef7b = t1047;
    *(uint8_t*)0x7fff001fef7a = t1048;
    *(uint8_t*)0x7fff001fef79 = t1049;
    *(uint64_t*)0x7fff001fef78 = v9024;

    // 0x180a83ea8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1050;
    *(uint8_t*)0x7fff001fee26 = t1051;
    *(uint8_t*)0x7fff001fee25 = t1052;
    *(uint8_t*)0x7fff001fee24 = t1053;
    *(uint8_t*)0x7fff001fee23 = t1054;
    *(uint8_t*)0x7fff001fee22 = t1055;
    *(uint8_t*)0x7fff001fee21 = t1056;
    *(uint64_t*)0x7fff001fee20 = v9043;

    // 0x180a83ec1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1057;
    *(uint8_t*)0x7fff001fedfe = t1058;
    *(uint8_t*)0x7fff001fedfd = t1059;
    *(uint8_t*)0x7fff001fedfc = t1060;
    *(uint8_t*)0x7fff001fedfb = t1061;
    *(uint8_t*)0x7fff001fedfa = t1062;
    *(uint8_t*)0x7fff001fedf9 = t1063;
    *(uint64_t*)0x7fff001fedf8 = v9068;

    // 0x180a83f39: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t1064;
    *(uint8_t*)0x7fff001fefb6 = t1065;
    *(uint8_t*)0x7fff001fefb5 = t1066;
    *(uint8_t*)0x7fff001fefb4 = t1067;
    *(uint8_t*)0x7fff001fefb3 = t1068;
    *(uint8_t*)0x7fff001fefb2 = t1069;
    *(uint8_t*)0x7fff001fefb1 = t1070;
    *(uint64_t*)0x7fff001fefb0 = v9201;

    // 0x180a83f51: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1071;
    *(uint8_t*)0x7fff001fefbe = t1072;
    *(uint8_t*)0x7fff001fefbd = t1073;
    *(uint8_t*)0x7fff001fefbc = t1074;
    *(uint8_t*)0x7fff001fefbb = t1075;
    *(uint8_t*)0x7fff001fefba = t1076;
    *(uint8_t*)0x7fff001fefb9 = t1077;
    *(uint64_t*)0x7fff001fefb8 = v9250;

    // 0x180a83fae: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9335;

    // 0x180a84045: mov qword ptr [r11 + 0x1a0], rbx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v9480;

    // 0x180a84086: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t1078;
    *(uint8_t*)0x7fff001fefee = t1079;
    *(uint8_t*)0x7fff001fefed = t1080;
    *(uint8_t*)0x7fff001fefec = t1081;
    *(uint8_t*)0x7fff001fefeb = t1082;
    *(uint8_t*)0x7fff001fefea = t1083;
    *(uint8_t*)0x7fff001fefe9 = t1084;
    *(uint64_t*)0x7fff001fefe8 = v9569;

    // 0x180a840a4: mov qword ptr [r11 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180a840af: mov qword ptr [r11 + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = v9600;

    // 0x1803f3f32: movups xmm1, xmmword ptr [r12 + 0x1a8]
    *(bytes<0>*)<sym> = t1085;
```

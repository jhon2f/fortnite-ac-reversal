# Devirtualized pseudocode — chain driver_140402d22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140402d22` |
| seed | `0x45b5c8223ca6df0d` |
| insns_emulated | `4000` |
| expected_insns | `2882` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14206a1fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3559 |
| raw mem_writes | 3632 |
| stmts after lifting | 7161 |
| constant-only writes before fold | 1788 |
| constant-only writes after fold  | 1788 |
| byte-stores coalesced | 273 |
| stmts killed by DCE | 1229 |
| CSE duplicate RHS avoided | 370 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.35 |

## Final register state (meta.final_regs)

```
   rax = 0xac3f52a3d18f5f21
   rcx = 0x1
   rdx = 0x13d7089125711260
   r12 = 0x0
   r13 = 0x3a56fa3f
   rsp = 0x7fff001fec60
   rip = 0x14206a1fe
```

## CSE common sub-expressions

```
    t1 = (v2896 * v2805)
    t2 = zext<?>(v2902)
    t3 = zext<?>(v2905)
    t4 = zext<?>(v2915)
    t5 = zext<?>(v2918)
    t6 = zext<?>(v2926)
    t7 = zext<?>(v2940)
    t8 = concat(extract<63:16>(v2906), (extract<15:0>(v2905) + zext<?>(v2950)))
    t9 = zext<?>(v2964)
   t10 = zext<?>(v2972)
   t11 = zext<?>(v2980)
   t12 = zext<?>(v2988)
   t13 = zext<?>(v2991)
   t14 = concat(extract<63:8>(v2999), (extract<7:0>(v2991) ^ extract<7:0>(v2980)))
   t15 = concat(extract<63:8>(v2999), ((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)))
   t16 = zext<?>(v3015)
   t17 = (v3020 ^ v3018)
   t18 = (v3024 * v3018)
   t19 = (v3035 >> 0x3c)
   t20 = (v3044 >> 0x20)
   t21 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t22 = concat(extract<63:8>(v2999), (((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980)))
   t23 = (v3053 ^ v3031)
   t24 = (v3067 * v3018)
   t25 = (v3080 ^ v3078)
   t26 = (v3084 * v3078)
   t27 = (v3095 >> 0x3c)
   t28 = (v3104 >> 0x20)
   t29 = (v3106 >> (zext<64>(extract<7:0>(v3097)) & 0x3f))
   t30 = (v3113 ^ v3091)
   t31 = (v3120 * v3078)
   t32 = (v3127 ^ v3074)
   t33 = (v3138 ^ v3131)
   t34 = (v3022 ^ v3147)
   t35 = (v3160 * v3147)
   t36 = (v3171 >> 0x3c)
   t37 = (v3180 >> 0x20)
   t38 = (v3182 >> (zext<64>(extract<7:0>(v3173)) & 0x3f))
   t39 = (v3189 ^ v3167)
   t40 = (v3196 * v3147)
   t41 = (v3203 ^ v3074)
   t42 = (v3216 ^ v3214)
   t43 = (v3218 * v3214)
   t44 = (v3229 >> 0x3c)
   t45 = (v3238 >> 0x20)
   t46 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t47 = (v3254 ^ v3207)
   t48 = (v3256 | v3140)
   t49 = (v3247 ^ v3225)
   t50 = (v3270 * v3214)
   t51 = (v3277 ^ v3074)
   t52 = (v3288 ^ v3281)
   t53 = (v3290 | v3263)
   t54 = concat(extract<63:8>(v2999), ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))
   t55 = concat(extract<63:8>(v3263), ((v3302 == 0) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v3263), (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980)))))
   t57 = concat(extract<63:8>(v3315), (extract<7:0>(v2991) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))))
   t58 = concat(extract<63:8>(v3315), ((extract<7:0>(v2991) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))) & extract<7:0>(v2991)))
   t59 = concat(extract<63:8>(v3315), (((extract<7:0>(v2991) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))) & extract<7:0>(v2991)) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))))
   t60 = zext<?>(v3352)
   t61 = (v3342 * v3353)
   t62 = (v2883 + v3366)
   t63 = (v3451 - v3366)
   t64 = (v3497 * v3484)
   t65 = zext<?>(v3503)
   t66 = zext<?>(v3508)
   t67 = zext<?>(v3516)
   t68 = zext<?>(v3521)
   t69 = zext<?>(v3529)
   t70 = concat(extract<63:8>(v3522), (extract<7:0>(v3521) + 0x1))
   t71 = concat(extract<63:8>(v3499), ((v3545 == 0) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v3499), (((v3545 == 0) ? 0x1 : 0x0) - zext<?>(v3551)))
   t73 = concat(extract<63:8>(v3499), ((((v3545 == 0) ? 0x1 : 0x0) - zext<?>(v3551)) << 0x5))
   t74 = concat(extract<63:8>(v3499), (((((v3545 == 0) ? 0x1 : 0x0) - zext<?>(v3551)) << 0x5) | extract<7:0>((0x2 + v3522))))
   t75 = zext<?>(v3579)
   t76 = zext<?>(v3582)
   t77 = zext<?>(v3592)
   t78 = zext<?>(v3600)
   t79 = zext<?>(v3618)
   t80 = zext<?>(v3627)
   t81 = zext<?>(v3636)
   t82 = zext<?>(v3644)
   t83 = zext<?>(v3647)
   t84 = zext<?>(v3655)
   t85 = zext<?>(v3663)
   t86 = zext<?>(v3671)
   t87 = concat(extract<63:16>(v3664), (extract<15:0>(v3663) + zext<?>(v3681)))
   t88 = concat(extract<63:16>(v3656), ((extract<15:0>(v3655) + extract<15:0>(v3647)) + zext<?>(v3697)))
   t89 = zext<?>(v3711)
   t90 = zext<?>(v3722)
   t91 = zext<?>(v3730)
   t92 = zext<?>(v3742)
   t93 = zext<?>(v3752)
   t94 = zext<?>(v3760)
   t95 = zext<?>(v3768)
   t96 = zext<?>(v3780)
   t97 = zext<?>(v3788)
   t98 = zext<?>(v3802)
   t99 = zext<?>(v3810)
  t100 = zext<?>(v3822)
  t101 = zext<?>(v3833)
  t102 = zext<?>(v3844)
  t103 = zext<?>(v3849)
  t104 = zext<?>(v3859)
  t105 = zext<?>(v3867)
  t106 = zext<?>(v3880)
  t107 = zext<?>(v3893)
  t108 = zext<?>(v3903)
  t109 = zext<?>(v3913)
  t110 = zext<?>(v3921)
  t111 = zext<?>(v3929)
  t112 = zext<?>(v3939)
  t113 = zext<?>(v3949)
  t114 = zext<?>(v3957)
  t115 = zext<?>(v3967)
  t116 = zext<?>(v3977)
  t117 = zext<?>(v3987)
  t118 = zext<?>(v4008)
  t119 = zext<?>(v4016)
  t120 = zext<?>(v4028)
  t121 = zext<?>(v4033)
  t122 = zext<?>(v4041)
  t123 = zext<?>(v4048)
  t124 = zext<?>(v4058)
  t125 = concat(0x0, (((~(v4075) & ~(v4079)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v4083)
  t127 = zext<?>(v4092)
  t128 = zext<?>(v4101)
  t129 = zext<?>(v4110)
  t130 = zext<?>(v4127)
  t131 = zext<?>(v4136)
  t132 = concat(extract<63:16>(v4009), (extract<15:0>(v4008) + zext<?>(v4146)))
  t133 = zext<?>(v4160)
  t134 = zext<?>(v4171)
  t135 = zext<?>(v4174)
  t136 = zext<?>(v4186)
  t137 = zext<?>(v4194)
  t138 = zext<?>(v4202)
  t139 = zext<?>(v4212)
  t140 = zext<?>(v4222)
  t141 = zext<?>(v4232)
  t142 = zext<?>(v4240)
  t143 = zext<?>(v4251)
  t144 = zext<?>(v4260)
  t145 = zext<?>(v4263)
  t146 = zext<?>(v4272)
  t147 = zext<?>(v4282)
  t148 = zext<?>(v4290)
  t149 = zext<?>(v4298)
  t150 = zext<?>(v4308)
  t151 = zext<?>(v4318)
  t152 = zext<?>(v4329)
  t153 = concat(extract<63:16>(v4273), (extract<15:0>(v4272) + zext<?>(v4341)))
  t154 = concat(extract<63:16>(v4299), ((extract<15:0>(v4298) + extract<15:0>(v4160)) + zext<?>(v4357)))
  t155 = zext<?>(v4371)
  t156 = zext<?>(v4384)
  t157 = zext<?>(v4395)
  t158 = zext<?>(v4403)
  t159 = zext<?>(v4411)
  t160 = zext<?>(v4420)
  t161 = zext<?>(v4423)
  t162 = zext<?>(v4434)
  t163 = zext<?>(v4447)
  t164 = zext<?>(v4455)
  t165 = zext<?>(v4465)
  t166 = zext<?>(v4473)
  t167 = zext<?>(v4481)
  t168 = zext<?>(v4491)
  t169 = zext<?>(v4501)
  t170 = zext<?>(v4509)
  t171 = zext<?>(v4520)
  t172 = zext<?>(v4528)
  t173 = concat(extract<63:16>(v4372), (extract<15:0>(v4371) + zext<?>(v4538)))
  t174 = concat(extract<63:16>(v4372), ((extract<15:0>(v4371) + zext<?>(v4538)) - zext<?>(v4554)))
  t175 = zext<?>(v4568)
  t176 = zext<?>(v4571)
  t177 = zext<?>(v4580)
  t178 = zext<?>(v4583)
  t179 = zext<?>(v4594)
  t180 = zext<?>(v4611)
  t181 = zext<?>(v4619)
  t182 = zext<?>(v4627)
  t183 = zext<?>(v4635)
  t184 = zext<?>(v4645)
  t185 = zext<?>(v4653)
  t186 = zext<?>(v4661)
  t187 = zext<?>(v4672)
  t188 = zext<?>(v4683)
  t189 = zext<?>(v4691)
  t190 = zext<?>(v4703)
  t191 = zext<?>(v4711)
  t192 = zext<?>(v4719)
  t193 = concat(extract<63:16>(v4684), (extract<15:0>(v4683) + zext<?>(v4729)))
  t194 = concat(extract<63:16>(v4712), ((extract<15:0>(v4711) + extract<15:0>(v4583)) + zext<?>(v4745)))
  t195 = zext<?>(v4759)
  t196 = zext<?>(v4770)
  t197 = zext<?>(v4778)
  t198 = zext<?>(v4786)
  t199 = zext<?>(v4796)
  t200 = zext<?>(v4806)
  t201 = zext<?>(v4814)
  t202 = zext<?>(v4817)
  t203 = zext<?>(v4825)
  t204 = zext<?>(v4836)
  t205 = zext<?>(v4844)
  t206 = zext<?>(v4852)
  t207 = zext<?>(v4859)
  t208 = zext<?>(v4867)
  t209 = zext<?>(v4872)
  t210 = zext<?>(v4883)
  t211 = zext<?>(v4894)
  t212 = zext<?>(v4904)
  t213 = zext<?>(v4914)
  t214 = zext<?>(v4925)
  t215 = zext<?>(v4935)
  t216 = zext<?>(v4943)
  t217 = zext<?>(v4950)
  t218 = zext<?>(v4958)
  t219 = zext<?>(v4963)
  t220 = zext<?>(v4971)
  t221 = concat(0x0, (((~(v4988) & ~(v4992)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v4996)
  t223 = zext<?>(v4999)
  t224 = zext<?>(v5002)
  t225 = zext<?>(v5011)
  t226 = zext<?>(v5020)
  t227 = zext<?>(v5029)
  t228 = zext<?>(v5046)
  t229 = zext<?>(v5055)
  t230 = concat(extract<63:16>(v4936), (extract<15:0>(v4935) + zext<?>(v5065)))
  t231 = zext<?>(v5079)
  t232 = zext<?>(v5082)
  t233 = zext<?>(v5093)
  t234 = zext<?>(v5101)
  t235 = zext<?>(v5111)
  t236 = zext<?>(v5119)
  t237 = zext<?>(v5127)
  t238 = zext<?>(v5135)
  t239 = zext<?>(v5143)
  t240 = zext<?>(v5153)
  t241 = zext<?>(v5161)
  t242 = zext<?>(v5169)
  t243 = zext<?>(v5177)
  t244 = zext<?>(v5185)
  t245 = zext<?>(v5193)
  t246 = zext<?>(v5218)
  t247 = zext<?>(v5221)
  t248 = zext<?>(v5249)
  t249 = zext<?>(v5254)
  t250 = concat(0x0, (((~(v5271) & ~(v5275)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v5279)
  t252 = (v5288 << 0x16)
  t253 = (v5222 | v5298)
  t254 = zext<?>(v5312)
  t255 = concat(0x0, (((~(v5336) & ~(v5340)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((v5356 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v5360)
  t258 = zext<?>(v5368)
  t259 = (v5376 << 0x2c)
  t260 = (v5305 & v5391)
  t261 = (v5393 | v5384)
  t262 = (v5407 - v5400)
  t263 = (v5409 * v3353)
  t264 = (v5421 - v5400)
  t265 = (v5423 - v5417)
  t266 = zext<?>(v5445)
  t267 = concat(extract<63:8>(v5446), (extract<7:0>(v5443) & 0x1f))
  t268 = zext<?>(v5455)
  t269 = zext<?>(v5458)
  t270 = concat(extract<63:8>(v5459), (extract<7:0>((0xffffffffffffffff + v5456)) & 0x1f))
  t271 = concat(0x0, ((v5474 == 0) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v5456), (extract<7:0>((v5252 * 0x8)) & 0x18))
  t273 = concat(0x0, (((v5474 == 0) ? 0x1 : 0x0) - zext<?>(v5487)))
  t274 = concat(0x0, ((((v5474 == 0) ? 0x1 : 0x0) - zext<?>(v5487)) << 0x5))
  t275 = concat(0x0, (((((v5474 == 0) ? 0x1 : 0x0) - zext<?>(v5487)) << 0x5) | (extract<7:0>((v5252 * 0x8)) & 0x18)))
  t276 = (v5660 + v5658)
  t277 = zext<?>(v5673)
  t278 = concat(extract<63:8>(v5681), (extract<7:0>(v5673) & extract<7:0>(v5683)))
  t279 = concat(extract<63:8>(v5681), (0x2 * (extract<7:0>(v5673) & extract<7:0>(v5683))))
  t280 = zext<?>(v5711)
  t281 = concat(extract<63:8>(v5712), (extract<7:0>(v5711) - (0x2 * (extract<7:0>(v5673) & extract<7:0>(v5683)))))
  t282 = concat(extract<63:8>(v5720), (extract<7:0>(v5711) & 0x1f))
  t283 = zext<?>(v5737)
  t284 = concat(extract<63:8>(v5738), (extract<7:0>(v5683) >> 0x5))
  t285 = concat(extract<63:8>(v5747), (extract<7:0>(v5673) >> 0x5))
  t286 = zext<?>(v5756)
  t287 = concat(extract<63:8>(v5757), (extract<7:0>(v5756) >> 0x4))
  t288 = concat(extract<63:8>(v5747), (((extract<7:0>(v5673) >> 0x5) + (extract<7:0>(v5683) >> 0x5)) + zext<?>(v5773)))
  t289 = concat(extract<63:8>(v5712), ((extract<7:0>(v5711) - (0x2 * (extract<7:0>(v5673) & extract<7:0>(v5683)))) & 0x1f))
  t290 = concat(extract<63:8>(v5747), ((((extract<7:0>(v5673) >> 0x5) + (extract<7:0>(v5683) >> 0x5)) + zext<?>(v5773)) - ((extract<7:0>(v5756) >> 0x4) + zext<?>(v5796))))
  t291 = (v5417 + v5400)
  t292 = concat(extract<63:8>(v5747), (((((extract<7:0>(v5673) >> 0x5) + (extract<7:0>(v5683) >> 0x5)) + zext<?>(v5773)) - ((extract<7:0>(v5756) >> 0x4) + zext<?>(v5796))) << 0x5))
  t293 = concat(extract<63:8>(v5747), ((((((extract<7:0>(v5673) >> 0x5) + (extract<7:0>(v5683) >> 0x5)) + zext<?>(v5773)) - ((extract<7:0>(v5756) >> 0x4) + zext<?>(v5796))) << 0x5) | ((extract<7:0>(v5711) - (0x2 * (extract<7:0>(v5673) & extract<7:0>(v5683)))) & 0x1f)))
  t294 = (v5662 + v5664)
  t295 = (v6003 - v5660)
  t296 = (v6010 - v5658)
  t297 = (v6026 + v6018)
  t298 = zext<?>(v6065)
  t299 = zext<?>(v6083)
  t300 = zext<?>(v6090)
  t301 = zext<?>(v6097)
  t302 = zext<?>(v6115)
  t303 = zext<?>(v6133)
  t304 = zext<?>(v6352)
  t305 = zext<?>(v6360)
  t306 = zext<?>(v6369)
  t307 = zext<?>(v6374)
  t308 = zext<?>(v6385)
  t309 = zext<?>(v6408)
  t310 = zext<?>(v6440)
  t311 = zext<?>(v6468)
  t312 = zext<?>(v6483)
  t313 = zext<?>(v6491)
  t314 = zext<?>(v6507)
  t315 = zext<?>(v6524)
  t316 = zext<?>(v6541)
  t317 = zext<?>(v6549)
  t318 = zext<?>(v6561)
  t319 = zext<?>(v6569)
  t320 = zext<?>(v6578)
  t321 = zext<?>(v6587)
  t322 = zext<?>(v6596)
  t323 = zext<?>(v6605)
  t324 = zext<?>(v6614)
  t325 = zext<?>(v6622)
  t326 = concat(extract<63:16>(v6508), (extract<15:0>(v6507) + zext<?>(v6632)))
  t327 = concat(extract<63:16>(v6508), ((extract<15:0>(v6507) + zext<?>(v6632)) - zext<?>(v6648)))
  t328 = zext<?>(v6662)
  t329 = zext<?>(v6665)
  t330 = zext<?>(v6673)
  t331 = concat(0x0, (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v6706)
  t333 = concat(extract<63:16>(v6508), (((extract<15:0>(v6507) + zext<?>(v6632)) - zext<?>(v6648)) + zext<?>(v6700)))
  t334 = zext<?>(v6717)
  t335 = zext<?>(v6726)
  t336 = zext<?>(v6734)
  t337 = zext<?>(v6737)
  t338 = zext<?>(v6916)
  t339 = zext<?>(v6959)
  t340 = zext<?>(v7027)
  t341 = zext<?>(v7051)
  t342 = zext<?>(v7061)
  t343 = zext<?>(v7073)
  t344 = zext<?>(v7081)
  t345 = zext<?>(v7090)
  t346 = zext<?>(v7093)
  t347 = zext<?>(v7101)
  t348 = concat(extract<63:16>(v7009), (extract<15:0>(v6916) + zext<?>(v7112)))
  t349 = zext<?>(v7126)
  t350 = zext<?>(v7129)
  t351 = zext<?>(v7140)
  t352 = zext<?>(v7164)
  t353 = zext<?>(v7167)
  t354 = zext<?>(v7175)
  t355 = concat(extract<63:16>(v7168), (extract<15:0>(v7167) + zext<?>(v7185)))
  t356 = concat(extract<63:16>(v7009), ((extract<15:0>(v6916) + zext<?>(v7112)) + zext<?>(v7201)))
  t357 = zext<?>(v7215)
  t358 = zext<?>(v7224)
  t359 = (v7286 - v3366)
  t360 = (v7294 - v3467)
  t361 = zext<?>(v7329)
  t362 = zext<?>(v7350)
  t363 = zext<?>(v7364)
  t364 = zext<?>(v7374)
  t365 = concat(extract<63:16>(v7375), (extract<15:0>(v7374) + zext<?>(v7384)))
  t366 = zext<?>(v7400)
  t367 = zext<?>(v7408)
  t368 = zext<?>(v7417)
  t369 = zext<?>(v7439)
  t370 = concat(extract<63:16>(v7375), ((extract<15:0>(v7374) + zext<?>(v7384)) - zext<?>(v7449)))
  t371 = zext<?>(v7463)
  t372 = zext<?>(v7471)
  t373 = zext<?>(v7485)
  t374 = zext<?>(v7493)
  t375 = zext<?>(v7502)
  t376 = zext<?>(v7509)
  t377 = zext<?>(v7518)
  t378 = zext<?>(v7541)
  t379 = zext<?>(v7564)
  t380 = zext<?>(v7583)
  t381 = zext<?>(v7598)
  t382 = zext<?>(v7606)
  t383 = zext<?>(v7609)
  t384 = zext<?>(v7622)
  t385 = zext<?>(v7639)
  t386 = zext<?>(v7654)
  t387 = zext<?>(v7664)
  t388 = zext<?>(v7674)
  t389 = zext<?>(v7682)
  t390 = zext<?>(v7693)
  t391 = zext<?>(v7696)
  t392 = zext<?>(v7704)
  t393 = concat(extract<63:16>(v7610), (extract<15:0>(v7609) + zext<?>(v7715)))
  t394 = zext<?>(v7731)
  t395 = zext<?>(v7747)
  t396 = zext<?>(v7750)
  t397 = concat(extract<63:16>(v7610), ((extract<15:0>(v7609) + zext<?>(v7715)) - zext<?>(v7741)))
  t398 = zext<?>(v7761)
  t399 = zext<?>(v7764)
  t400 = zext<?>(v7772)
  t401 = concat(extract<63:16>(v7765), (extract<15:0>(v7764) + zext<?>(v7782)))
  t402 = concat(extract<63:16>(v7610), (((extract<15:0>(v7609) + zext<?>(v7715)) - zext<?>(v7741)) + zext<?>(v7807)))
  t403 = zext<?>(v7821)
  t404 = zext<?>(v7830)
  t405 = zext<?>(v7838)
  t406 = zext<?>(v7847)
  t407 = zext<?>(v7856)
  t408 = (v7912 * v3353)
  t409 = (v7902 + v7920)
  t410 = (v7934 - v7920)
  t411 = (v7924 + v7950)
  t412 = (v8042 - v7920)
  t413 = (v8050 - v7962)
  t414 = zext<?>(v8074)
  t415 = zext<?>(v8082)
  t416 = zext<?>(v8085)
  t417 = zext<?>(v8108)
  t418 = concat(extract<63:16>(v8109), (extract<15:0>(v8108) + zext<?>(v8118)))
  t419 = zext<?>(v8132)
  t420 = zext<?>(v8140)
  t421 = (v8161 >> 0x2)
  t422 = zext<?>(v8189)
  t423 = zext<?>(v8198)
  t424 = zext<?>(v8206)
  t425 = zext<?>(v8215)
  t426 = zext<?>(v8235)
  t427 = zext<?>(v8246)
  t428 = zext<?>(v8269)
  t429 = zext<?>(v8292)
  t430 = zext<?>(v8309)
  t431 = zext<?>(v8324)
  t432 = zext<?>(v8332)
  t433 = zext<?>(v8335)
  t434 = zext<?>(v8346)
  t435 = zext<?>(v8354)
  t436 = zext<?>(v8366)
  t437 = zext<?>(v8374)
  t438 = zext<?>(v8383)
  t439 = zext<?>(v8392)
  t440 = zext<?>(v8401)
  t441 = zext<?>(v8410)
  t442 = zext<?>(v8419)
  t443 = zext<?>(v8427)
  t444 = concat(extract<63:16>(v8336), (extract<15:0>(v8335) + zext<?>(v8437)))
  t445 = concat(extract<63:16>(v8336), ((extract<15:0>(v8335) + zext<?>(v8437)) - zext<?>(v8453)))
  t446 = zext<?>(v8467)
  t447 = zext<?>(v8470)
  t448 = zext<?>(v8478)
  t449 = concat(0x0, (((~(v8495) & ~(v8499)) == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v8511)
  t451 = concat(extract<63:16>(v8336), (((extract<15:0>(v8335) + zext<?>(v8437)) - zext<?>(v8453)) + zext<?>(v8505)))
  t452 = zext<?>(v8522)
  t453 = zext<?>(v8531)
  t454 = zext<?>(v8539)
  t455 = zext<?>(v8548)
  t456 = zext<?>(v8551)
  t457 = (v8814 * v8816)
  t458 = (v8816 * v8833)
  t459 = (v8839 + v8835)
  t460 = (v8841 * v3353)
  t461 = (v8835 + v8853)
  t462 = (v8855 - v8849)
  t463 = (v8849 + v8818)
  t464 = zext<?>(v9306)
  t465 = zext<?>(v9314)
  t466 = zext<?>(v9323)
  t467 = zext<?>(v9326)
  t468 = zext<?>(v9329)
  t469 = zext<?>(v9351)
  t470 = zext<?>(v9361)
  t471 = zext<?>(v9364)
  t472 = zext<?>(v9373)
  t473 = zext<?>(v9383)
  t474 = zext<?>(v9392)
  t475 = zext<?>(v9397)
  t476 = zext<?>(v9400)
  t477 = zext<?>(v9422)
  t478 = zext<?>(v9430)
  t479 = zext<?>(v9446)
  t480 = zext<?>(v9455)
  t481 = zext<?>(v9460)
  t482 = zext<?>(v9463)
  t483 = zext<?>(v9472)
  t484 = zext<?>(v9485)
  t485 = zext<?>(v9496)
  t486 = zext<?>(v9499)
  t487 = zext<?>(v9508)
  t488 = zext<?>(v9517)
  t489 = zext<?>(v9526)
  t490 = zext<?>(v9535)
  t491 = zext<?>(v9557)
  t492 = zext<?>(v9565)
  t493 = zext<?>(v9581)
  t494 = zext<?>(v9590)
  t495 = zext<?>(v9599)
  t496 = zext<?>(v9608)
  t497 = zext<?>(v9632)
  t498 = zext<?>(v9640)
  t499 = zext<?>(v9656)
  t500 = zext<?>(v9665)
  t501 = zext<?>(v9674)
  t502 = zext<?>(v9747)
  t503 = zext<?>(v9755)
  t504 = zext<?>(v9771)
  t505 = zext<?>(v9780)
  t506 = zext<?>(v9788)
  t507 = zext<?>(v9798)
  t508 = zext<?>(v9808)
  t509 = concat(extract<63:8>(v9809), (0x2 * extract<7:0>(v9808)))
  t510 = concat(extract<63:8>(v9824), (extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))))
  t511 = concat(extract<63:8>(v9824), ((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)))
  t512 = zext<?>(v9842)
  t513 = zext<?>(v9845)
  t514 = concat(extract<63:8>(v9846), (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))
  t515 = concat(extract<63:8>(v9824), (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) + extract<7:0>(v9780)))
  t516 = zext<?>(v9865)
  t517 = zext<?>(v9875)
  t518 = zext<?>(v9885)
  t519 = zext<?>(v9893)
  t520 = concat(extract<63:8>(v9894), (extract<7:0>((v9886 + v9876)) + extract<7:0>((v9789 + v9781))))
  t521 = concat(extract<63:8>(v9894), ((extract<7:0>((v9886 + v9876)) + extract<7:0>((v9789 + v9781))) + extract<7:0>(v9865)))
  t522 = concat(extract<63:8>(v9846), (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780))))
  t523 = concat(extract<63:8>(v9824), ((((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) + extract<7:0>(v9780)) - (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))))
  t524 = concat(extract<63:8>(v9824), (((((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) + extract<7:0>(v9780)) - (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))) & extract<7:0>(v9865)))
  t525 = concat(extract<63:8>(v9843), (extract<7:0>((v9789 + v9781)) + extract<7:0>(v9865)))
  t526 = concat(extract<63:8>(v9824), (0x2 * (((((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) + extract<7:0>(v9780)) - (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))) & extract<7:0>(v9865))))
  t527 = concat(extract<63:8>(v9824), ((0x2 * (((((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) + extract<7:0>(v9780)) - (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))) & extract<7:0>(v9865))) + (0x2 * (((extract<7:0>(v9798) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v9788)) & extract<7:0>(v9780)))))
  t528 = concat(extract<63:8>(v9894), (((extract<7:0>((v9886 + v9876)) + extract<7:0>((v9789 + v9781))) + extract<7:0>(v9865)) + extract<7:0>(v9798)))
  t529 = zext<?>(v9991)
  t530 = zext<?>(v10032)
  t531 = concat(extract<63:8>(v10033), ((((extract<7:0>((v9886 + v9876)) + extract<7:0>((v9789 + v9781))) + extract<7:0>(v9865)) + extract<7:0>(v9798)) - (0x2 * extract<7:0>(v9808))))
  t532 = zext<?>(v10059)
  t533 = concat(extract<63:8>(v10033), (((((extract<7:0>((v9886 + v9876)) + extract<7:0>((v9789 + v9781))) + extract<7:0>(v9865)) + extract<7:0>(v9798)) - (0x2 * extract<7:0>(v9808))) + extract<7:0>(v10059)))
  t534 = zext<?>(v10176)
  t535 = zext<?>(v10184)
  t536 = zext<?>(v10193)
  t537 = zext<?>(v10217)
  t538 = zext<?>(v10237)
  t539 = zext<?>(v10246)
  t540 = zext<?>(v10268)
  t541 = zext<?>(v10299)
  t542 = zext<?>(v10325)
  t543 = zext<?>(v10349)
  t544 = zext<?>(v10359)
  t545 = zext<?>(v10369)
  t546 = zext<?>(v10379)
  t547 = zext<?>(v10389)
  t548 = zext<?>(v10399)
  t549 = zext<?>(v10432)
  t550 = zext<?>(v10467)
  t551 = zext<?>(v10512)
  t552 = zext<?>(v10533)
  t553 = zext<?>(v10560)
  t554 = concat(0x0, (((~(v10584) & ~(v10588)) == 1) ? 0x1 : 0x0))
  t555 = zext<?>(v10596)
  t556 = zext<?>(v10607)
  t557 = zext<?>(v10616)
  t558 = zext<?>(v10625)
  t559 = concat(0x0, (((~(v10654) & ~(v10658)) == 1) ? 0x1 : 0x0))
  t560 = zext<?>(v10662)
  t561 = concat(0x0, (((~(v10676) & ~(v10680)) == 1) ? 0x1 : 0x0))
  t562 = zext<?>(v10684)
  t563 = concat(0x0, (((~(v10696) & ~(v10700)) == 1) ? 0x1 : 0x0))
  t564 = concat(0x0, (((~(v10726) & ~(v10730)) == 1) ? 0x1 : 0x0))
  t565 = zext<?>(v10736)
  t566 = zext<?>(v10746)
  t567 = zext<?>(v10755)
  t568 = zext<?>(v10764)
  t569 = zext<?>(v10775)
  t570 = zext<?>(v10778)
  t571 = zext<?>(v10795)
  t572 = concat(0x0, (((~(v10800) & ~(v10804)) == 1) ? 0x1 : 0x0))
  t573 = concat(0x0, (((~(v10826) & ~(v10830)) == 1) ? 0x1 : 0x0))
  t574 = zext<?>(v10841)
  t575 = zext<?>(v10850)
  t576 = zext<?>(v10858)
  t577 = zext<?>(v10867)
  t578 = zext<?>(v10878)
  t579 = zext<?>(v10889)
  t580 = zext<?>(v10898)
  t581 = zext<?>(v10907)
  t582 = zext<?>(v10916)
  t583 = zext<?>(v10919)
  t584 = zext<?>(v10943)
  t585 = concat(0x0, (((~(v10948) & ~(v10952)) == 1) ? 0x1 : 0x0))
  t586 = concat(0x0, (((~(v10972) & ~(v10976)) == 1) ? 0x1 : 0x0))
  t587 = zext<?>(v10987)
  t588 = zext<?>(v10996)
  t589 = zext<?>(v11006)
  t590 = zext<?>(v11017)
  t591 = zext<?>(v11026)
  t592 = zext<?>(v11035)
  t593 = zext<?>(v11046)
  t594 = zext<?>(v11057)
  t595 = zext<?>(v11066)
  t596 = zext<?>(v11075)
  t597 = zext<?>(v11091)
  t598 = zext<?>(v11094)
  t599 = zext<?>(v11103)
  t600 = zext<?>(v11112)
  t601 = zext<?>(v11115)
  t602 = zext<?>(v11134)
  t603 = concat(0x0, (((~(v11139) & ~(v11143)) == 1) ? 0x1 : 0x0))
  t604 = concat(0x0, (((~(v11163) & ~(v11167)) == 1) ? 0x1 : 0x0))
  t605 = zext<?>(v11182)
  t606 = zext<?>(v11191)
  t607 = zext<?>(v11200)
  t608 = zext<?>(v11211)
  t609 = zext<?>(v11221)
  t610 = zext<?>(v11232)
  t611 = zext<?>(v11241)
  t612 = zext<?>(v11250)
  t613 = zext<?>(v11253)
  t614 = zext<?>(v11262)
  t615 = zext<?>(v11265)
  t616 = zext<?>(v11274)
  t617 = zext<?>(v11283)
  t618 = zext<?>(v11294)
  t619 = zext<?>(v11303)
  t620 = zext<?>(v11312)
  t621 = zext<?>(v11330)
  t622 = zext<?>(v11333)
  t623 = zext<?>(v11384)
  t624 = zext<?>(v11393)
  t625 = zext<?>(v11402)
  t626 = zext<?>(v11413)
  t627 = zext<?>(v11422)
  t628 = zext<?>(v11432)
  t629 = zext<?>(v11437)
  t630 = zext<?>(v11448)
  t631 = zext<?>(v11459)
  t632 = zext<?>(v11468)
  t633 = zext<?>(v11471)
  t634 = zext<?>(v11480)
  t635 = zext<?>(v11489)
  t636 = zext<?>(v11492)
  t637 = zext<?>(v11501)
  t638 = zext<?>(v11504)
  t639 = zext<?>(v11513)
  t640 = zext<?>(v11522)
  t641 = zext<?>(v11525)
  t642 = zext<?>(v11536)
  t643 = zext<?>(v11545)
  t644 = zext<?>(v11555)
  t645 = zext<?>(v11564)
  t646 = zext<?>(v11573)
  t647 = zext<?>(v11582)
  t648 = zext<?>(v11593)
  t649 = zext<?>(v11602)
  t650 = zext<?>(v11613)
  t651 = zext<?>(v11622)
  t652 = zext<?>(v11631)
  t653 = zext<?>(v11642)
  t654 = zext<?>(v11651)
  t655 = zext<?>(v11654)
  t656 = zext<?>(v11663)
  t657 = zext<?>(v11672)
  t658 = zext<?>(v11683)
  t659 = concat(extract<63:16>(v11673), (extract<15:0>(v11672) + zext<?>(v11688)))
  t660 = zext<?>(v11710)
  t661 = zext<?>(v11719)
  t662 = zext<?>(v11728)
  t663 = zext<?>(v11737)
  t664 = zext<?>(v11746)
  t665 = zext<?>(v11755)
  t666 = zext<?>(v11764)
  t667 = zext<?>(v11773)
  t668 = zext<?>(v11782)
  t669 = zext<?>(v11791)
  t670 = zext<?>(v11800)
  t671 = zext<?>(v11809)
  t672 = zext<?>(v11820)
  t673 = zext<?>(v11837)
  t674 = zext<?>(v11853)
  t675 = zext<?>(v11856)
  t676 = zext<?>(v11868)
  t677 = concat(extract<63:16>(v11821), ((extract<15:0>(v11672) + zext<?>(v11688)) - zext<?>(v11878)))
  t678 = zext<?>(v11892)
  t679 = zext<?>(v11901)
  t680 = zext<?>(v11906)
  t681 = zext<?>(v11918)
  t682 = concat(0x0, (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0))
  t683 = zext<?>(v11945)
  t684 = concat(extract<63:16>(v11961), (extract<15:0>(v11892) + zext<?>(v11955)))
  t685 = zext<?>(v11971)
  t686 = zext<?>(v11980)
  t687 = zext<?>(v11988)
  t688 = zext<?>(v11998)
  t689 = zext<?>(v12009)
  t690 = zext<?>(v12019)
  t691 = zext<?>(v12022)
  t692 = zext<?>(v12030)
  t693 = zext<?>(v12041)
  t694 = zext<?>(v12052)
  t695 = zext<?>(v12060)
  t696 = zext<?>(v12070)
  t697 = zext<?>(v12080)
  t698 = zext<?>(v12092)
  t699 = zext<?>(v12100)
  t700 = zext<?>(v12109)
  t701 = zext<?>(v12120)
  t702 = zext<?>(v12130)
  t703 = zext<?>(v12139)
  t704 = concat(extract<63:16>(v12061), (extract<15:0>(v12060) + zext<?>(v12149)))
  t705 = zext<?>(v12171)
  t706 = concat(extract<63:16>(v12140), ((extract<15:0>(v12139) + extract<15:0>(v11892)) + zext<?>(v12165)))
  t707 = zext<?>(v12182)
  t708 = zext<?>(v12193)
  t709 = zext<?>(v12201)
  t710 = concat(0x0, (((~(v12218) & ~(v12222)) == 1) ? 0x1 : 0x0))
  t711 = concat(extract<63:16>(v12183), (extract<15:0>(v12182) + zext<?>(v12228)))
  t712 = zext<?>(v12242)
  t713 = zext<?>(v12245)
  t714 = zext<?>(v12254)
  t715 = zext<?>(v12262)
  t716 = zext<?>(v12271)
  t717 = zext<?>(v12280)
  t718 = zext<?>(v12291)
  t719 = zext<?>(v12299)
  t720 = (v12300 * v12307)
  t721 = (v12292 * 0x2aa2be07)
  t722 = (v12313 + v12309)
  t723 = zext<?>(v12327)
  t724 = zext<?>(v12332)
  t725 = zext<?>(v12342)
  t726 = zext<?>(v12350)
  t727 = zext<?>(v12359)
  t728 = zext<?>(v12362)
  t729 = zext<?>(v12373)
  t730 = zext<?>(v12381)
  t731 = zext<?>(v12391)
  t732 = zext<?>(v12401)
  t733 = (v12409 >> 0x13)
  t734 = concat(extract<63:16>(v12411), (extract<15:0>(v12411) + zext<?>(v12420)))
  t735 = zext<?>(v12440)
  t736 = zext<?>(v12448)
  t737 = zext<?>(v12457)
  t738 = zext<?>(v12462)
  t739 = zext<?>(v12473)
  t740 = zext<?>(v12481)
  t741 = zext<?>(v12489)
  t742 = zext<?>(v12497)
  t743 = zext<?>(v12506)
  t744 = zext<?>(v12517)
  t745 = zext<?>(v12525)
  t746 = zext<?>(v12530)
  t747 = zext<?>(v12540)
  t748 = zext<?>(v12548)
  t749 = zext<?>(v12556)
  t750 = concat(extract<63:16>(v12490), (extract<15:0>(v12489) + zext<?>(v12566)))
  t751 = concat(extract<63:16>(v12549), ((extract<15:0>(v12548) + (extract<15:0>(v12411) + zext<?>(v12420))) + zext<?>(v12582)))
  t752 = zext<?>(v12596)
  t753 = zext<?>(v12605)
  t754 = zext<?>(v12610)
  t755 = zext<?>(v12621)
  t756 = zext<?>(v12629)
  t757 = zext<?>(v12637)
  t758 = zext<?>(v12646)
  t759 = zext<?>(v12649)
  t760 = zext<?>(v12660)
  t761 = zext<?>(v12671)
  t762 = zext<?>(v12683)
  t763 = zext<?>(v12691)
  t764 = zext<?>(v12701)
  t765 = zext<?>(v12711)
  t766 = zext<?>(v12721)
  t767 = zext<?>(v12731)
  t768 = zext<?>(v12739)
  t769 = zext<?>(v12750)
  t770 = zext<?>(v12758)
  t771 = zext<?>(v12768)
  t772 = zext<?>(v12776)
  t773 = concat(extract<63:16>(v12597), (extract<15:0>(v12596) + zext<?>(v12786)))
  t774 = concat(extract<63:16>(v12597), ((extract<15:0>(v12596) + zext<?>(v12786)) - zext<?>(v12802)))
  t775 = zext<?>(v12816)
  t776 = zext<?>(v12819)
  t777 = zext<?>(v12830)
  t778 = zext<?>(v12838)
  t779 = zext<?>(v12854)
  t780 = zext<?>(v12865)
  t781 = zext<?>(v12876)
  t782 = zext<?>(v12884)
  t783 = zext<?>(v12892)
  t784 = zext<?>(v12903)
  t785 = zext<?>(v12911)
  t786 = zext<?>(v12919)
  t787 = zext<?>(v12930)
  t788 = zext<?>(v12941)
  t789 = zext<?>(v12951)
  t790 = zext<?>(v12959)
  t791 = zext<?>(v12967)
  t792 = concat(extract<63:16>(v12942), (extract<15:0>(v12941) + zext<?>(v12979)))
  t793 = concat(extract<63:16>(v12960), ((extract<15:0>(v12959) + extract<15:0>(v12865)) + zext<?>(v12995)))
  t794 = zext<?>(v13009)
  t795 = zext<?>(v13018)
  t796 = zext<?>(v13026)
  t797 = zext<?>(v13036)
  t798 = zext<?>(v13044)
  t799 = (v13045 * v13052)
  t800 = (v13037 * 0x4280bf31)
  t801 = (v13058 + v13054)
  t802 = (v13070 >> 0x13)
  t803 = zext<?>(v13081)
  t804 = zext<?>(v13092)
  t805 = concat(extract<63:16>(v13072), (extract<15:0>(v13072) + zext<?>(v13102)))
  t806 = zext<?>(v13118)
  t807 = zext<?>(v13131)
  t808 = zext<?>(v13139)
  t809 = concat(extract<63:8>(v13147), (extract<7:0>(v13139) & 0x1))
  t810 = concat(extract<63:8>(v13147), (0x2 * (extract<7:0>(v13139) & 0x1)))
  t811 = zext<?>(v13164)
  t812 = concat(extract<63:8>(v13165), (extract<7:0>((0x1 + v13140)) - (0x2 * (extract<7:0>(v13139) & 0x1))))
  t813 = zext<?>(v13181)
  t814 = concat(extract<63:8>(v13167), (extract<7:0>((0x1 + v13140)) & 0x1f))
  t815 = zext<?>(v13196)
  t816 = concat(extract<63:8>(v13197), (extract<7:0>(v13196) + zext<?>(v13206)))
  t817 = concat(extract<63:8>(v13165), ((extract<7:0>((0x1 + v13140)) - (0x2 * (extract<7:0>(v13139) & 0x1))) & 0x1f))
  t818 = concat(extract<63:8>(v13197), ((extract<7:0>(v13196) + zext<?>(v13206)) - zext<?>(v13229)))
  t819 = concat(extract<63:8>(v13197), (((extract<7:0>(v13196) + zext<?>(v13206)) - zext<?>(v13229)) << 0x5))
  t820 = concat(extract<63:8>(v13197), ((((extract<7:0>(v13196) + zext<?>(v13206)) - zext<?>(v13229)) << 0x5) | ((extract<7:0>((0x1 + v13140)) - (0x2 * (extract<7:0>(v13139) & 0x1))) & 0x1f)))
  t821 = zext<?>(v13315)
  t822 = zext<?>(v13323)
  t823 = zext<?>(v13331)
  t824 = zext<?>(v13339)
  t825 = zext<?>(v13347)
  t826 = zext<?>(v13372)
  t827 = zext<?>(v13382)
  t828 = concat(extract<63:8>(v13390), (extract<7:0>(v13081) >> 0x5))
  t829 = zext<?>(v13399)
  t830 = concat(extract<63:8>(v13390), ((extract<7:0>(v13081) >> 0x5) + 0x1))
  t831 = concat(0x7ff00, ((v13415 == 0) ? 0x1 : 0x0))
  t832 = concat(0x7ff00, (((v13415 == 0) ? 0x1 : 0x0) - zext<?>(v13421)))
  t833 = concat(0x7ff00, ((((v13415 == 0) ? 0x1 : 0x0) - zext<?>(v13421)) << 0x5))
  t834 = concat(0x7ff00, (((((v13415 == 0) ? 0x1 : 0x0) - zext<?>(v13421)) << 0x5) | extract<7:0>((0x2 + v13392))))
  t835 = zext<?>(v13449)
  t836 = zext<?>(v13457)
  t837 = zext<?>(v13460)
  t838 = zext<?>(v13463)
  t839 = zext<?>(v13473)
  t840 = zext<?>(v13481)
  t841 = zext<?>(v13492)
  t842 = zext<?>(v13503)
  t843 = zext<?>(v13513)
  t844 = zext<?>(v13521)
  t845 = zext<?>(v13529)
  t846 = zext<?>(v13537)
  t847 = concat(extract<63:16>(v13553), (extract<15:0>(v13529) + zext<?>(v13547)))
  t848 = zext<?>(v13563)
  t849 = concat(extract<63:16>(v13553), ((extract<15:0>(v13529) + zext<?>(v13547)) - zext<?>(v13573)))
  t850 = zext<?>(v13587)
  t851 = zext<?>(v13595)
  t852 = zext<?>(v13603)
  t853 = zext<?>(v13611)
  t854 = zext<?>(v13614)
  t855 = zext<?>(v13622)
  t856 = zext<?>(v13633)
  t857 = zext<?>(v13644)
  t858 = zext<?>(v13652)
  t859 = zext<?>(v13660)
  t860 = zext<?>(v13668)
  t861 = zext<?>(v13680)
  t862 = zext<?>(v13688)
  t863 = zext<?>(v13698)
  t864 = zext<?>(v13706)
  t865 = zext<?>(v13716)
  t866 = zext<?>(v13728)
  t867 = zext<?>(v13736)
  t868 = zext<?>(v13745)
  t869 = zext<?>(v13748)
  t870 = zext<?>(v13756)
  t871 = zext<?>(v13765)
  t872 = concat(0x0, (((~(v13782) & ~(v13786)) == 1) ? 0x1 : 0x0))
  t873 = zext<?>(v13805)
  t874 = concat(0x0, (((~(v13799) & ~(v13803)) == 1) ? 0x1 : 0x0))
  t875 = zext<?>(v13810)
  t876 = concat(0x0, ((extract<15:0>(v13808) + extract<15:0>(v13688)) + zext<?>(v13820)))
  t877 = zext<?>(v13834)
  t878 = concat(extract<63:16>(v13835), ((extract<15:0>(v13834) + extract<15:0>(v13788)) + zext<?>(v13845)))
  t879 = zext<?>(v13859)
  t880 = zext<?>(v13868)
  t881 = zext<?>(v13876)
  t882 = zext<?>(v13884)
  t883 = (v13885 * v13892)
  t884 = zext<?>(v13898)
  t885 = (v13899 * 0x2aa2be07)
  t886 = (v13906 + v13894)
  t887 = zext<?>(v13920)
  t888 = zext<?>(v13925)
  t889 = zext<?>(v13935)
  t890 = zext<?>(v13943)
  t891 = zext<?>(v13952)
  t892 = zext<?>(v13955)
  t893 = zext<?>(v13966)
  t894 = zext<?>(v13976)
  t895 = zext<?>(v13984)
  t896 = zext<?>(v13994)
  t897 = (v14002 >> 0x13)
  t898 = concat(extract<63:16>(v14004), (extract<15:0>(v14004) + zext<?>(v14013)))
  t899 = zext<?>(v14027)
  t900 = zext<?>(v14032)
  t901 = zext<?>(v14041)
  t902 = zext<?>(v14044)
  t903 = zext<?>(v14055)
  t904 = zext<?>(v14063)
  t905 = zext<?>(v14074)
  t906 = zext<?>(v14082)
  t907 = zext<?>(v14090)
  t908 = zext<?>(v14100)
  t909 = zext<?>(v14111)
  t910 = zext<?>(v14121)
  t911 = zext<?>(v14129)
  t912 = zext<?>(v14137)
  t913 = concat(extract<63:16>(v14091), (extract<15:0>(v14090) + zext<?>(v14147)))
  t914 = concat(extract<63:16>(v14130), ((extract<15:0>(v14129) + (extract<15:0>(v14004) + zext<?>(v14013))) + zext<?>(v14163)))
  t915 = zext<?>(v14177)
  t916 = zext<?>(v14186)
  t917 = zext<?>(v14191)
  t918 = zext<?>(v14202)
  t919 = zext<?>(v14210)
  t920 = zext<?>(v14218)
  t921 = zext<?>(v14227)
  t922 = zext<?>(v14230)
  t923 = zext<?>(v14241)
  t924 = zext<?>(v14252)
  t925 = zext<?>(v14262)
  t926 = zext<?>(v14270)
  t927 = zext<?>(v14280)
  t928 = zext<?>(v14290)
  t929 = zext<?>(v14298)
  t930 = zext<?>(v14308)
  t931 = zext<?>(v14316)
  t932 = zext<?>(v14327)
  t933 = zext<?>(v14335)
  t934 = zext<?>(v14345)
  t935 = zext<?>(v14353)
  t936 = concat(extract<63:16>(v14178), (extract<15:0>(v14177) + zext<?>(v14363)))
  t937 = concat(extract<63:16>(v14178), ((extract<15:0>(v14177) + zext<?>(v14363)) - zext<?>(v14379)))
  t938 = zext<?>(v14393)
  t939 = zext<?>(v14396)
  t940 = zext<?>(v14405)
  t941 = zext<?>(v14413)
  t942 = zext<?>(v14429)
  t943 = zext<?>(v14440)
  t944 = zext<?>(v14451)
  t945 = zext<?>(v14459)
  t946 = zext<?>(v14467)
  t947 = zext<?>(v14478)
  t948 = zext<?>(v14486)
  t949 = zext<?>(v14494)
  t950 = zext<?>(v14505)
  t951 = zext<?>(v14516)
  t952 = zext<?>(v14524)
  t953 = zext<?>(v14532)
  t954 = zext<?>(v14540)
  t955 = concat(extract<63:16>(v14517), (extract<15:0>(v14516) + zext<?>(v14550)))
  t956 = concat(extract<63:16>(v14533), ((extract<15:0>(v14532) + extract<15:0>(v14440)) + zext<?>(v14566)))
  t957 = zext<?>(v14580)
  t958 = zext<?>(v14589)
  t959 = zext<?>(v14597)
  t960 = zext<?>(v14607)
  t961 = zext<?>(v14615)
  t962 = (v14616 * v14623)
  t963 = (v14608 * 0x4280bf31)
  t964 = (v14629 + v14625)
  t965 = zext<?>(v14641)
  t966 = zext<?>(v14644)
  t967 = zext<?>(v14654)
  t968 = zext<?>(v14667)
  t969 = zext<?>(v14677)
  t970 = (v14633 >> 0x13)
  t971 = (v14702 + v14700)
  t972 = concat(extract<63:16>(v14685), (extract<15:0>(v14685) + zext<?>(v14694)))
  t973 = zext<?>(v14716)
  t974 = zext<?>(v14725)
  t975 = zext<?>(v14730)
  t976 = zext<?>(v14743)
  t977 = concat(extract<63:8>(v14731), (extract<7:0>(v14730) & extract<7:0>(v14741)))
  t978 = concat(extract<63:8>(v14731), (0x2 * (extract<7:0>(v14730) & extract<7:0>(v14741))))
  t979 = concat(extract<63:8>(v14744), (extract<7:0>((v14731 + v14741)) - (0x2 * (extract<7:0>(v14730) & extract<7:0>(v14741)))))
  t980 = zext<?>(v14773)
  t981 = concat(extract<63:8>(v14774), (extract<7:0>(v14753) >> 0x4))
  t982 = concat(extract<63:8>(v14783), (extract<7:0>(v14716) >> 0x1))
  t983 = concat(extract<63:8>(v14783), ((extract<7:0>(v14716) >> 0x1) & (extract<7:0>(v14753) >> 0x4)))
  t984 = zext<?>(v14801)
  t985 = concat(extract<63:8>(v14739), (extract<7:0>(v14730) & 0x1f))
  t986 = concat(extract<63:8>(v14763), (extract<7:0>((v14731 + v14741)) & 0x1f))
  t987 = zext<?>(v14823)
  t988 = concat(extract<63:8>(v14824), (extract<7:0>(v14753) >> 0x5))
  t989 = concat(extract<63:8>(v14835), (extract<7:0>(v14716) >> 0x2))
  t990 = concat(extract<63:8>(v14835), (((extract<7:0>(v14716) >> 0x2) + (extract<7:0>(v14753) >> 0x5)) + zext<?>(v14846)))
  t991 = concat(extract<63:8>(v14744), ((extract<7:0>((v14731 + v14741)) - (0x2 * (extract<7:0>(v14730) & extract<7:0>(v14741)))) & 0x1f))
  t992 = concat(extract<63:8>(v14835), ((((extract<7:0>(v14716) >> 0x2) + (extract<7:0>(v14753) >> 0x5)) + zext<?>(v14846)) - (((extract<7:0>(v14716) >> 0x1) & (extract<7:0>(v14753) >> 0x4)) + zext<?>(v14869))))
  t993 = concat(extract<63:8>(v14835), (((((extract<7:0>(v14716) >> 0x2) + (extract<7:0>(v14753) >> 0x5)) + zext<?>(v14846)) - (((extract<7:0>(v14716) >> 0x1) & (extract<7:0>(v14753) >> 0x4)) + zext<?>(v14869))) << 0x5))
  t994 = concat(extract<63:8>(v14835), ((((((extract<7:0>(v14716) >> 0x2) + (extract<7:0>(v14753) >> 0x5)) + zext<?>(v14846)) - (((extract<7:0>(v14716) >> 0x1) & (extract<7:0>(v14753) >> 0x4)) + zext<?>(v14869))) << 0x5) | ((extract<7:0>((v14731 + v14741)) - (0x2 * (extract<7:0>(v14730) & extract<7:0>(v14741)))) & 0x1f)))
  t995 = zext<?>(v14926)
  t996 = zext<?>(v14934)
  t997 = zext<?>(v14942)
  t998 = zext<?>(v14950)
  t999 = zext<?>(v14958)
  t1000 = zext<?>(v14968)
  t1001 = zext<?>(v14978)
  t1002 = zext<?>(v14988)
  t1003 = zext<?>(v14996)
  t1004 = zext<?>(v15017)
  t1005 = zext<?>(v15038)
  t1006 = zext<?>(v15046)
  t1007 = zext<?>(v15057)
  t1008 = zext<?>(v15062)
  t1009 = zext<?>(v15082)
  t1010 = zext<?>(v15090)
  t1011 = zext<?>(v15098)
  t1012 = zext<?>(v15106)
  t1013 = zext<?>(v15133)
  t1014 = zext<?>(v15141)
  t1015 = concat(extract<63:16>(v15107), (extract<15:0>(v15106) + zext<?>(v15151)))
  t1016 = zext<?>(v15165)
  t1017 = concat(extract<63:16>(v15107), ((extract<15:0>(v15106) + zext<?>(v15151)) - zext<?>(v15175)))
  t1018 = zext<?>(v15200)
  t1019 = zext<?>(v15208)
  t1020 = (v15220 ^ v15216)
  t1021 = (v15222 * v15216)
  t1022 = (v15233 >> 0x3c)
  t1023 = (v15242 >> 0x20)
  t1024 = (v15244 >> (zext<64>(extract<7:0>(v15235)) & 0x3f))
  t1025 = (v15251 ^ v15229)
  t1026 = (v15267 ^ v15265)
  t1027 = (v15269 * v15265)
  t1028 = (v15280 >> 0x3c)
  t1029 = (v15289 >> 0x20)
  t1030 = (v15291 >> (zext<64>(extract<7:0>(v15282)) & 0x3f))
  t1031 = (v15258 * v15216)
  t1032 = (v15298 ^ v15276)
  t1033 = (v15309 * v15265)
  t1034 = (v15322 ^ v15320)
  t1035 = (v15326 * v15320)
  t1036 = (v15337 >> 0x3c)
  t1037 = (v15346 >> 0x20)
  t1038 = (v15348 >> (zext<64>(extract<7:0>(v15339)) & 0x3f))
  t1039 = (v15355 ^ v15333)
  t1040 = (v15362 * v15320)
  t1041 = (v15316 ^ v15305)
  t1042 = (v15380 - v15373)
  t1043 = (v15369 ^ v15305)
  t1044 = concat(v6164, v6165, v6166, v6167, v15194, v15195, v15196, v15197)
  t1045 = concat(0x0, ((v15412 == 1) ? 0x1 : 0x0))
  t1046 = (v15456 ^ v15454)
  t1047 = (v15460 * v15454)
  t1048 = (v15471 >> 0x3c)
  t1049 = (v15480 >> 0x20)
  t1050 = (v15482 >> (zext<64>(extract<7:0>(v15473)) & 0x3f))
  t1051 = (v15489 ^ v15467)
  t1052 = (v15517 * v15454)
  t1053 = (v15524 ^ v15305)
  t1054 = (v15535 ^ v15528)
  t1055 = concat(0xc934dd11468dad, ((v15542 == 0) ? 0x1 : 0x0))
  t1056 = (v15559 ^ v15557)
  t1057 = (v15561 * v15557)
  t1058 = (v15572 >> 0x3c)
  t1059 = (v15581 >> 0x20)
  t1060 = (v15583 >> (zext<64>(extract<7:0>(v15574)) & 0x3f))
  t1061 = (v15590 ^ v15568)
  t1062 = (v15612 * v15557)
  t1063 = (v15619 ^ v15305)
  t1064 = (v15630 ^ v15623)
  t1065 = concat(extract<63:8>(v15209), ((v15637 == 0) ? 0x1 : 0x0))
  t1066 = concat(extract<63:8>(v15760), (v3351 | ((v15412 == 0) ? 0x1 : 0x0)))
  t1067 = concat(extract<63:8>(v15209), (((v15637 == 0) ? 0x1 : 0x0) | ((v15542 == 0) ? 0x1 : 0x0)))
  t1068 = concat(extract<63:8>(v15209), ((((v15637 == 0) ? 0x1 : 0x0) | ((v15542 == 0) ? 0x1 : 0x0)) | (v3351 | ((v15412 == 0) ? 0x1 : 0x0))))
  t1069 = zext<?>(v15784)
  t1070 = zext<?>(v15787)
  t1071 = (v15382 * v15788)
  t1072 = (v15834 + v15373)
  t1073 = (v15373 + v15806)
  t1074 = (v15863 - v15855)
  t1075 = (v16159 - v15855)
  t1076 = (v16161 - v15877)
  t1077 = (v16177 + v16169)
  t1078 = (v16280 - v15855)
  t1079 = (v16282 - v15877)
  t1080 = (v16317 + v16309)
  t1081 = (v15855 + v16331)
  t1082 = (v16333 + v16327)
  t1083 = (v16347 ^ v16343)
  t1084 = (v16349 * v16343)
  t1085 = (v16360 >> 0x3c)
  t1086 = (v16369 >> 0x20)
  t1087 = (v16371 >> (zext<64>(extract<7:0>(v16362)) & 0x3f))
  t1088 = (v16385 - v16335)
  t1089 = (v16378 ^ v16356)
  t1090 = (v16395 * v16343)
  t1091 = (v16408 ^ v16406)
  t1092 = (v16410 * v16406)
  t1093 = (v16421 >> 0x3c)
  t1094 = (v16430 >> 0x20)
  t1095 = (v16432 >> (zext<64>(extract<7:0>(v16423)) & 0x3f))
  t1096 = (v16439 ^ v16417)
  t1097 = (v16446 * v16406)
  t1098 = (v16453 ^ v16402)
  t1099 = (v16464 ^ v16457)
  t1100 = (v16475 ^ v16473)
  t1101 = (v16477 * v16473)
  t1102 = (v16488 >> 0x3c)
  t1103 = (v16497 >> 0x20)
  t1104 = (v16499 >> (zext<64>(extract<7:0>(v16490)) & 0x3f))
  t1105 = (v16506 ^ v16484)
  t1106 = (v16513 * v16473)
  t1107 = (v16520 ^ v16402)
  t1108 = (v16533 ^ v16531)
  t1109 = (v16535 * v16531)
  t1110 = (v16546 >> 0x3c)
  t1111 = (v16555 >> 0x20)
  t1112 = (v16557 >> (zext<64>(extract<7:0>(v16548)) & 0x3f))
  t1113 = (v16571 ^ v16524)
  t1114 = (v16573 | v16466)
  t1115 = (v16564 ^ v16542)
  t1116 = (v16587 * v16531)
  t1117 = (v16594 ^ v16402)
  t1118 = (v16605 ^ v16598)
  t1119 = (v16607 | v16580)
  t1120 = concat(0x0, ((v16647 == 1) ? 0x1 : 0x0))
  t1121 = (v16664 ^ v16662)
  t1122 = (v16666 * v16662)
  t1123 = (v16677 >> 0x3c)
  t1124 = (v16686 >> 0x20)
  t1125 = (v16688 >> (zext<64>(extract<7:0>(v16679)) & 0x3f))
  t1126 = (v16695 ^ v16673)
  t1127 = (v16702 * v16662)
  t1128 = (v16709 ^ v16402)
  t1129 = (v16731 - v15855)
  t1130 = (v16733 - v15877)
  t1131 = (v16749 - v16327)
  t1132 = (v16773 + v16765)
  t1133 = (v15806 + v15836)
  t1134 = (v16783 + v16331)
  t1135 = (v16791 + v16327)
  t1136 = (v16815 + v16807)
  t1137 = (v16863 * v16859)
  t1138 = (v16876 | v15537)
  t1139 = concat(0x0, ((v16883 == 1) ? 0x1 : 0x0))
  t1140 = zext<?>(v16889)
  t1141 = (v16908 * v16890)
  t1142 = (v16916 * v16910)
  t1143 = (v16918 + v16865)
  t1144 = (v16930 * v16932)
  t1145 = zext<?>(v16938)
  t1146 = (v16939 * v16859)
  t1147 = (v16914 * v16861)
  t1148 = (v16949 * v16910)
  t1149 = (v16956 + v16945)
  t1150 = (v16941 + v16960)
  t1151 = (v16960 + v5528)
  t1152 = (v16995 * v17021)
  t1153 = (v16922 + v17023)
  t1154 = (v17005 - v17023)
  t1155 = (v17013 - v17023)
  t1156 = (v17027 + v17053)
  t1157 = (v17043 - v17053)
  t1158 = (v17073 + v17057)
  t1159 = (v17117 * v17115)
  t1160 = (v17107 + v17119)
  t1161 = (v17131 * v16932)
  t1162 = (v16934 + v17142)
  t1163 = (v17138 - v17142)
  t1164 = (v17162 + v17146)
  t1165 = (v17176 * v17174)
  t1166 = (v17184 * v16910)
  t1167 = (v17199 + v17178)
  t1168 = (v17211 * v5606)
  t1169 = zext<?>(v17217)
  t1170 = (v17218 * v17174)
  t1171 = (v17182 * v16861)
  t1172 = (v17228 * v17186)
  t1173 = (v17235 + v17224)
  t1174 = (v17220 + v17239)
  t1175 = (v17239 + v5554)
  t1176 = (v17247 * v17021)
  t1177 = (v17203 + v17265)
  t1178 = (v17255 - v17265)
  t1179 = (v17330 + v17269)
  t1180 = (v17344 * v17342)
  t1181 = (v17350 * v16861)
  t1182 = (v17356 + v17352)
  t1183 = (v17342 * v3022)
  t1184 = (v17366 + v17352)
  t1185 = (v17378 * v16890)
  t1186 = (v17346 + v17380)
  t1187 = (v17370 - v17380)
  t1188 = (v17358 - v17380)
  t1189 = (v17392 * v17263)
  t1190 = (v17384 + v17408)
  t1191 = (v17420 - v17408)
  t1192 = (v17430 + v17412)
  t1193 = (v17453 * v17455)
  t1194 = (v17461 * v17457)
  t1195 = (v17463 + v8818)
  t1196 = (v17475 * v17457)
  t1197 = (v17483 * v17455)
  t1198 = (v17477 + v17490)
  t1199 = (v17502 + v17467)
  t1200 = (v17514 * v5606)
  t1201 = (v17520 + v17213)
  t1202 = (v17599 * v17595)
  t1203 = (v17611 * v17597)
  t1204 = (v17617 + v17613)
  t1205 = (v17619 * v17627)
  t1206 = (v17601 + v17629)
  t1207 = (v17613 - v17629)
  t1208 = (v17641 + v2805)
  t1209 = (v17649 * v3353)
  t1210 = (v17633 + v17665)
  t1211 = (v17657 - v17665)
  t1212 = (v17685 + v17669)
  t1213 = (v17697 * v17699)
  t1214 = (v17705 * v17699)
  t1215 = (v17711 * v17707)
  t1216 = (v17713 + v17701)
  t1217 = (v17727 * v17725)
  t1218 = (v17741 * v17707)
  t1219 = (v17747 * v17699)
  t1220 = (v17733 + v17743)
  t1221 = (v17754 + v17743)
  t1222 = (v17717 + v17774)
  t1223 = (v17766 - v17774)
  t1224 = (v17794 + v17778)
  t1225 = zext<?>(v17810)
  t1226 = zext<?>(v17820)
  t1227 = zext<?>(v17830)
  t1228 = concat(0x0, (((~(v17847) & ~(v17851)) == 1) ? 0x1 : 0x0))
  t1229 = zext<?>(v17855)
  t1230 = zext<?>(v17876)
  t1231 = (v17885 << 0x16)
  t1232 = (v17821 | v17887)
  t1233 = concat(0x0, ((v17913 == 1) ? 0x1 : 0x0))
  t1234 = zext<?>(v17917)
  t1235 = zext<?>(v18040)
  t1236 = (v18051 & v18049)
  t1237 = (v18041 << 0x2c)
  t1238 = (v18053 | v18060)
  t1239 = (v18074 * v18067)
  t1240 = (v18082 * v18080)
  t1241 = (v18088 + v18084)
  t1242 = (v18090 * v17627)
  t1243 = (v18076 + v18098)
  t1244 = (v18084 - v18098)
  t1245 = (v18118 * v18120)
  t1246 = (v18122 + v18110)
  t1247 = (v18126 * v18134)
  t1248 = (v18102 + v18136)
  t1249 = (v18110 - v18136)
  t1250 = (v18156 + v18148)
  t1251 = (v18140 + v18166)
  t1252 = (v18148 - v18166)
  t1253 = zext<?>(v18188)
  t1254 = zext<?>(v18198)
  t1255 = zext<?>(v18206)
  t1256 = zext<?>(v18214)
  t1257 = (v18207 + v18215)
  t1258 = zext<?>(v18219)
  t1259 = zext<?>(v18227)
  t1260 = (v18238 - v18236)
  t1261 = concat(0x0, (((~(v18257) & ~(v18261)) == 1) ? 0x1 : 0x0))
  t1262 = zext<?>(v18284)
  t1263 = (v18240 & v18293)
  t1264 = (v18285 << 0x29)
  t1265 = (v18295 | v18302)
  t1266 = (v18316 * v18309)
  t1267 = (v18322 * v18309)
  t1268 = (v18318 + v18178)
  t1269 = (v18324 + v18178)
  t1270 = (v18391 - v18393)
  t1271 = (v18403 | v18134)
  t1272 = (v18405 * v18395)
  t1273 = (v18420 - v18393)
  t1274 = (v18427 - v18412)
  t1275 = (v18443 + v18435)
  t1276 = (v18412 + v18393)
  t1277 = (v18395 - v18412)
  t1278 = (v18453 + v18465)
  t1279 = (v18455 - v18465)
  t1280 = (v18487 + v18469)
  t1281 = (v18514 * v18510)
  t1282 = (v18522 * v18524)
  t1283 = (v18526 + v18516)
  t1284 = (v18512 * v18520)
  t1285 = (v18542 * v18510)
  t1286 = (v18548 * v18524)
  t1287 = (v18555 + v18538)
  t1288 = (v18544 + v18559)
  t1289 = (v18567 * v18134)
  t1290 = (v18583 + v18559)
  t1291 = (v18590 - v18579)
  t1292 = (v18606 + v18598)
  t1293 = (v18559 + v5645)
  t1294 = (v18530 + v18579)
  t1295 = (v18616 - v18579)
  t1296 = (v18624 + v18640)
  t1297 = (v18632 - v18640)
  t1298 = (v18660 + v18644)
  t1299 = (v18707 * v18715)
  t1300 = (v18705 - v18717)
  t1301 = (v18685 + v18721)
  t1302 = (v18695 + v18743)
  t1303 = (v18765 - v18761)
  t1304 = (v18775 + v18767)
  t1305 = (v18743 + v16713)
  t1306 = (v18785 - v18761)
  t1307 = (v18813 + v18805)
  t1308 = (v18823 + v18761)
  t1309 = (v18847 + v18839)
  t1310 = (v18882 + v15836)
  t1311 = (v18903 * v18715)
  t1312 = (v18909 * v18715)
  t1313 = (v18915 + v18911)
  t1314 = (v18911 - v18925)
  t1315 = (v18937 + v18929)
  t1316 = (v18959 + v18951)
  t1317 = (v18951 - v18969)
  t1318 = (v18990 + v18982)
  t1319 = (v18905 + v5593)
  t1320 = (v19004 + v18925)
  t1321 = (v19020 + v18969)
  t1322 = (v19044 + v19036)
  t1323 = (v19046 + v16840)
  t1324 = concat(0x0, (((~(v19155) & ~(v19159)) == 1) ? 0x1 : 0x0))
  t1325 = (v19175 ^ v19142)
  t1326 = (v19177 + v19167)
  t1327 = (v19192 + v19184)
  t1328 = (v19194 * v19161)
  t1329 = (v19206 ^ v19142)
  t1330 = (v19215 + v19208)
  t1331 = (v19225 * v17506)
  t1332 = zext<?>(v19294)
  t1333 = (v19386 ^ v19142)
  t1334 = (v19388 + v19167)
  t1335 = (v19403 + v19395)
  t1336 = (v19413 ^ v19142)
  t1337 = (v19415 + v19167)
  t1338 = (v19430 + v19422)
  t1339 = (v19440 ^ v19142)
  t1340 = (v19442 + v19167)
  t1341 = (v19457 + v19449)
  t1342 = (v19467 ^ v19142)
  t1343 = (v19469 + v19167)
  t1344 = (v19484 + v19476)
  t1345 = (v19405 * v19161)
  t1346 = (v19432 * v19161)
  t1347 = (v19459 * v19161)
  t1348 = (v19486 * v19161)
  t1349 = (v19536 ^ v19142)
  t1350 = (v19556 - v19538)
  t1351 = (v19308 + v19598)
  t1352 = (v19308 >> 0x27)
  t1353 = (v19600 & v19609)
  t1354 = zext<?>(v19626)
  t1355 = (v19627 << 0x27)
  t1356 = (v19635 | v19611)
  t1357 = (v19649 ^ v19142)
  t1358 = (v19658 + v19651)
  t1359 = (v19668 ^ v19142)
  t1360 = (v19677 ^ v19142)
  t1361 = (v19679 - v19670)
  t1362 = (v19705 + v19697)
  t1363 = (v19707 * v19161)
  t1364 = (v19670 + v19140)
  t1365 = (v19730 + v19726)
  t1366 = (v19759 - v19642)
  t1367 = (v19660 + v19783)
  t1368 = (v19802 * v19161)
  t1369 = (v20046 ^ v19142)
  t1370 = (v20076 - v20048)
  t1371 = zext<?>(v20213)
  t1372 = (v20218 ^ v20216)
  t1373 = (v20222 * v20216)
  t1374 = (v20233 >> 0x3c)
  t1375 = (v20242 >> 0x20)
  t1376 = (v20244 >> (zext<64>(extract<7:0>(v20235)) & 0x3f))
  t1377 = (v20260 ^ v20258)
  t1378 = (v20262 * v20258)
  t1379 = (v20273 >> 0x3c)
  t1380 = (v20282 >> 0x20)
  t1381 = (v20284 >> (zext<64>(extract<7:0>(v20275)) & 0x3f))
  t1382 = (v20251 ^ v20229)
  t1383 = (v20298 * v20216)
  t1384 = (v20291 ^ v20269)
  t1385 = (v20309 * v20258)
  t1386 = (v20305 ^ v20316)
  t1387 = (v20327 ^ v20320)
  t1388 = (v20349 ^ v20336)
  t1389 = (v20351 * v20336)
  t1390 = (v20362 >> 0x3c)
  t1391 = (v20371 >> 0x20)
  t1392 = (v20373 >> (zext<64>(extract<7:0>(v20364)) & 0x3f))
  t1393 = (v20380 ^ v20358)
  t1394 = (v20387 * v20336)
  t1395 = (v20394 ^ v20316)
  t1396 = (v20405 ^ v20398)
  t1397 = (v20416 ^ v20414)
  t1398 = (v20418 * v20414)
  t1399 = (v20429 >> 0x3c)
  t1400 = (v20438 >> 0x20)
  t1401 = (v20440 >> (zext<64>(extract<7:0>(v20431)) & 0x3f))
  t1402 = (v20407 | v20329)
  t1403 = (v20447 ^ v20425)
  t1404 = (v20461 * v20414)
  t1405 = (v20468 ^ v20316)
  t1406 = (v20479 ^ v20472)
  t1407 = (v20481 | v20454)
  t1408 = concat(extract<63:8>(v20488), ((v20493 == 0) ? 0x1 : 0x0))
  t1409 = zext<?>(v20497)
  t1410 = zext<?>(v20500)
  t1411 = zext<?>(v20508)
  t1412 = zext<?>(v20511)
  t1413 = zext<?>(v20519)
  t1414 = zext<?>(v20535)
  t1415 = zext<?>(v20540)
  t1416 = concat(extract<63:16>(v20512), (extract<15:0>(v20511) + zext<?>(v20550)))
  t1417 = zext<?>(v20564)
  t1418 = concat(0x7f, ((v20570 == 0) ? 0x1 : 0x0))
  t1419 = concat(extract<63:16>(v20565), (extract<15:0>(v20564) | extract<15:0>(v20540)))
  t1420 = concat(extract<63:8>(v20574), ((v20579 == 1) ? 0x1 : 0x0))
  t1421 = concat(extract<63:8>(v20574), (((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)))
  t1422 = concat(extract<63:8>(v20574), ((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)))
  t1423 = concat(extract<63:8>(v20574), (((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1))
  t1424 = concat(extract<63:8>(v20574), ((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2))
  t1425 = concat(extract<63:8>(v20574), (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1))
  t1426 = zext<?>(v20619)
  t1427 = zext<?>(v20622)
  t1428 = concat(extract<63:8>(v20630), (extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)))
  t1429 = concat(extract<63:8>(v20630), ((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)))
  t1430 = concat(extract<63:8>(v20630), (((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)))
  t1431 = concat(extract<63:8>(v20630), ((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1))
  t1432 = concat(extract<63:8>(v20630), (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0)))
  t1433 = concat(extract<63:8>(v20667), (extract<7:0>(v20622) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0))))
  t1434 = concat(extract<63:8>(v20667), ((extract<7:0>(v20622) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0))) & extract<7:0>(v20622)))
  t1435 = concat(extract<63:8>(v20667), (((extract<7:0>(v20622) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0))) & extract<7:0>(v20622)) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0))))
  t1436 = zext<?>(v20691)
  t1437 = (v20195 | v20692)
  t1438 = (v20078 + v20057)
  t1439 = (v20723 * v20705)
  t1440 = (v20078 + v20733)
  t1441 = (v20752 - v20725)
  t1442 = (v20048 + v20731)
  t1443 = (v20768 + v20725)
  t1444 = (v20760 * v19161)
  t1445 = (v20776 + v20784)
  t1446 = (v20809 >> 0x1d)
  t1447 = zext<?>(v20818)
  t1448 = concat(extract<63:8>(v20819), (extract<7:0>(v20811) & 0x7))
  t1449 = zext<?>(v20828)
  t1450 = concat(extract<63:8>(v20819), ((extract<7:0>(v20811) & 0x7) + 0x1))
  t1451 = concat(0xfffffffffffffd, ((v20844 == 0) ? 0x1 : 0x0))
  t1452 = concat(0xfffffffffffffd, (((v20844 == 0) ? 0x1 : 0x0) - zext<?>(v20850)))
  t1453 = concat(0xfffffffffffffd, ((((v20844 == 0) ? 0x1 : 0x0) - zext<?>(v20850)) << 0x5))
  t1454 = concat(0xfffffffffffffd, (((((v20844 == 0) ? 0x1 : 0x0) - zext<?>(v20850)) << 0x5) | extract<7:0>((0x2 + v20821))))
  t1455 = zext<?>(v20878)
  t1456 = zext<?>(v20883)
  t1457 = zext<?>(v20893)
  t1458 = zext<?>(v20901)
  t1459 = zext<?>(v20908)
  t1460 = zext<?>(v20917)
  t1461 = zext<?>(v20930)
  t1462 = zext<?>(v20938)
  t1463 = zext<?>(v20946)
  t1464 = zext<?>(v20956)
  t1465 = zext<?>(v20961)
  t1466 = zext<?>(v20971)
  t1467 = zext<?>(v20981)
  t1468 = zext<?>(v20989)
  t1469 = zext<?>(v20998)
  t1470 = concat(0x0, (((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0))
  t1471 = concat(0x0, (((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0))
  t1472 = zext<?>(v21042)
  t1473 = concat(extract<63:8>(v21043), (extract<7:0>(v21042) & extract<7:0>(v20811)))
  t1474 = zext<?>(v21057)
  t1475 = zext<?>(v21070)
  t1476 = zext<?>(v21078)
  t1477 = zext<?>(v21087)
  t1478 = zext<?>(v21098)
  t1479 = zext<?>(v21106)
  t1480 = zext<?>(v21114)
  t1481 = zext<?>(v21122)
  t1482 = zext<?>(v21125)
  t1483 = zext<?>(v21133)
  t1484 = concat(extract<63:8>(v20982), (((~(v21143) & ~(v21147)) == 1) ? 0x1 : 0x0))
  t1485 = zext<?>(v21151)
  t1486 = concat(extract<63:8>(v21152), ((v21165 == 1) ? 0x1 : 0x0))
  t1487 = concat(0x0, ((((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0) & ((v21165 == 1) ? 0x1 : 0x0)))
  t1488 = concat(0x0, (((((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0) & ((v21165 == 1) ? 0x1 : 0x0)) | (((~(v21143) & ~(v21147)) == 1) ? 0x1 : 0x0)))
  t1489 = concat(extract<63:8>(v21152), (((~(v21185) & ~(v21189)) == 1) ? 0x1 : 0x0))
  t1490 = zext<?>(v21193)
  t1491 = zext<?>(v21202)
  t1492 = concat(extract<63:8>(v21203), ((v21216 == 1) ? 0x1 : 0x0))
  t1493 = concat(0x0, ((((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0) & ((v21216 == 1) ? 0x1 : 0x0)))
  t1494 = concat(0x0, (((((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0) & ((v21216 == 1) ? 0x1 : 0x0)) | (((~(v21185) & ~(v21189)) == 1) ? 0x1 : 0x0)))
  t1495 = concat(0x0, ((((((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0) & ((v21216 == 1) ? 0x1 : 0x0)) | (((~(v21185) & ~(v21189)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v21042) & extract<7:0>(v20811))))
  t1496 = concat(extract<63:8>(v21134), (extract<7:0>(v21133) + extract<7:0>(v21125)))
  t1497 = concat(extract<63:8>(v21134), ((extract<7:0>(v21133) + extract<7:0>(v21125)) + (((((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0) & ((v21165 == 1) ? 0x1 : 0x0)) | (((~(v21143) & ~(v21147)) == 1) ? 0x1 : 0x0))))
  t1498 = concat(extract<63:8>(v21134), (((extract<7:0>(v21133) + extract<7:0>(v21125)) + (((((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0) & ((v21165 == 1) ? 0x1 : 0x0)) | (((~(v21143) & ~(v21147)) == 1) ? 0x1 : 0x0))) - ((((((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0) & ((v21216 == 1) ? 0x1 : 0x0)) | (((~(v21185) & ~(v21189)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v21042) & extract<7:0>(v20811)))))
  t1499 = zext<?>(v21267)
  t1500 = zext<?>(v21270)
  t1501 = zext<?>(v21280)
  t1502 = zext<?>(v21288)
  t1503 = zext<?>(v21296)
  t1504 = (v21304 * v21297)
  t1505 = zext<?>(v21312)
  t1506 = (v21313 * 0x2aa2be07)
  t1507 = (v21331 + v21306)
  t1508 = zext<?>(v21343)
  t1509 = zext<?>(v21348)
  t1510 = zext<?>(v21358)
  t1511 = zext<?>(v21369)
  t1512 = zext<?>(v21381)
  t1513 = zext<?>(v21390)
  t1514 = zext<?>(v21393)
  t1515 = zext<?>(v21401)
  t1516 = zext<?>(v21413)
  t1517 = zext<?>(v21423)
  t1518 = zext<?>(v21431)
  t1519 = zext<?>(v21434)
  t1520 = zext<?>(v21444)
  t1521 = concat(extract<63:16>(v21435), (extract<15:0>(v21434) + zext<?>(v21454)))
  t1522 = zext<?>(v21470)
  t1523 = zext<?>(v21480)
  t1524 = zext<?>(v21488)
  t1525 = zext<?>(v21496)
  t1526 = zext<?>(v21504)
  t1527 = zext<?>(v21514)
  t1528 = zext<?>(v21519)
  t1529 = zext<?>(v21529)
  t1530 = zext<?>(v21537)
  t1531 = zext<?>(v21540)
  t1532 = zext<?>(v21549)
  t1533 = zext<?>(v21572)
  t1534 = concat(0x0, (((~(v21566) & ~(v21570)) == 1) ? 0x1 : 0x0))
  t1535 = zext<?>(v21579)
  t1536 = zext<?>(v21588)
  t1537 = zext<?>(v21597)
  t1538 = zext<?>(v21604)
  t1539 = zext<?>(v21621)
  t1540 = concat(0x0, (((~(v21645) & ~(v21649)) == 1) ? 0x1 : 0x0))
  t1541 = zext<?>(v21655)
  t1542 = zext<?>(v21665)
  t1543 = concat(extract<63:16>(v21656), (extract<15:0>(v21655) + zext<?>(v21675)))
  t1544 = (v21335 >> 0x1e)
  t1545 = concat(extract<63:8>(v21689), (extract<7:0>(v21689) + zext<?>(v21698)))
  t1546 = zext<?>(v21712)
  t1547 = zext<?>(v21715)
  t1548 = zext<?>(v21724)
  t1549 = zext<?>(v21727)
  t1550 = zext<?>(v21735)
  t1551 = zext<?>(v21743)
  t1552 = zext<?>(v21746)
  t1553 = zext<?>(v21754)
  t1554 = zext<?>(v21762)
  t1555 = zext<?>(v21772)
  t1556 = zext<?>(v21781)
  t1557 = zext<?>(v21789)
  t1558 = concat(extract<63:8>(v21782), (extract<7:0>(v21781) | extract<7:0>((v21704 + v21704))))
  t1559 = concat(extract<63:8>(v21782), ((extract<7:0>(v21781) | extract<7:0>((v21704 + v21704))) + 0x2))
  t1560 = zext<?>(v21807)
  t1561 = zext<?>(v21810)
  t1562 = concat(extract<63:8>(v21811), (extract<7:0>(v21810) & ((extract<7:0>(v21781) | extract<7:0>((v21704 + v21704))) + 0x2)))
  t1563 = zext<?>(v21827)
  t1564 = zext<?>(v21835)
  t1565 = zext<?>(v21846)
  t1566 = zext<?>(v21866)
  t1567 = zext<?>(v21877)
  t1568 = zext<?>(v21886)
  t1569 = zext<?>(v21898)
  t1570 = zext<?>(v21906)
  t1571 = concat(0x73, ((v21922 == 1) ? 0x1 : 0x0))
  t1572 = concat(0x0, ((((~(v21566) & ~(v21570)) == 1) ? 0x1 : 0x0) & ((v21922 == 1) ? 0x1 : 0x0)))
  t1573 = zext<?>(v21933)
  t1574 = zext<?>(v21942)
  t1575 = concat(0x73, (((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0))
  t1576 = concat(0x73, ((((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0) | ((((~(v21566) & ~(v21570)) == 1) ? 0x1 : 0x0) & ((v21922 == 1) ? 0x1 : 0x0))))
  t1577 = concat(0x0, ((v21972 == 1) ? 0x1 : 0x0))
  t1578 = concat(0x0, ((((~(v21645) & ~(v21649)) == 1) ? 0x1 : 0x0) & ((v21972 == 1) ? 0x1 : 0x0)))
  t1579 = concat(extract<63:8>(v21887), (((~(v21985) & ~(v21989)) == 1) ? 0x1 : 0x0))
  t1580 = concat(extract<63:8>(v21887), ((((~(v21985) & ~(v21989)) == 1) ? 0x1 : 0x0) | ((((~(v21645) & ~(v21649)) == 1) ? 0x1 : 0x0) & ((v21972 == 1) ? 0x1 : 0x0))))
  t1581 = concat(extract<63:8>(v21887), (((((~(v21985) & ~(v21989)) == 1) ? 0x1 : 0x0) | ((((~(v21645) & ~(v21649)) == 1) ? 0x1 : 0x0) & ((v21972 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v21810) & ((extract<7:0>(v21781) | extract<7:0>((v21704 + v21704))) + 0x2))))
  t1582 = concat(extract<63:8>(v21907), (extract<7:0>(v21906) + (extract<7:0>(v21689) + zext<?>(v21698))))
  t1583 = concat(extract<63:8>(v21907), ((extract<7:0>(v21906) + (extract<7:0>(v21689) + zext<?>(v21698))) + ((((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0) | ((((~(v21566) & ~(v21570)) == 1) ? 0x1 : 0x0) & ((v21922 == 1) ? 0x1 : 0x0)))))
  t1584 = concat(extract<63:8>(v21907), (((extract<7:0>(v21906) + (extract<7:0>(v21689) + zext<?>(v21698))) + ((((~(v21952) & ~(v21956)) == 1) ? 0x1 : 0x0) | ((((~(v21566) & ~(v21570)) == 1) ? 0x1 : 0x0) & ((v21922 == 1) ? 0x1 : 0x0)))) - (((((~(v21985) & ~(v21989)) == 1) ? 0x1 : 0x0) | ((((~(v21645) & ~(v21649)) == 1) ? 0x1 : 0x0) & ((v21972 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v21810) & ((extract<7:0>(v21781) | extract<7:0>((v21704 + v21704))) + 0x2)))))
  t1585 = zext<?>(v22043)
  t1586 = zext<?>(v22047)
  t1587 = zext<?>(v22052)
  t1588 = zext<?>(v22060)
  t1589 = zext<?>(v22070)
  t1590 = zext<?>(v22080)
  t1591 = zext<?>(v22089)
  t1592 = zext<?>(v22100)
  t1593 = zext<?>(v22111)
  t1594 = concat(extract<63:8>(v22048), (v22046 >> 0x1))
  t1595 = zext<?>(v22127)
  t1596 = zext<?>(v22130)
  t1597 = zext<?>(v22149)
  t1598 = zext<?>(v22159)
  t1599 = zext<?>(v22169)
  t1600 = zext<?>(v22177)
  t1601 = zext<?>(v22187)
  t1602 = zext<?>(v22197)
  t1603 = zext<?>(v22205)
  t1604 = zext<?>(v22215)
  t1605 = zext<?>(v22223)
  t1606 = zext<?>(v22234)
  t1607 = zext<?>(v22242)
  t1608 = zext<?>(v22252)
  t1609 = zext<?>(v22260)
  t1610 = concat(0x0, (((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0))
  t1611 = concat(0x0, (((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0))
  t1612 = zext<?>(v22304)
  t1613 = zext<?>(v22326)
  t1614 = zext<?>(v22335)
  t1615 = zext<?>(v22346)
  t1616 = zext<?>(v22364)
  t1617 = zext<?>(v22374)
  t1618 = zext<?>(v22384)
  t1619 = zext<?>(v22401)
  t1620 = zext<?>(v22416)
  t1621 = zext<?>(v22419)
  t1622 = zext<?>(v22435)
  t1623 = zext<?>(v22443)
  t1624 = zext<?>(v22451)
  t1625 = zext<?>(v22459)
  t1626 = concat(extract<63:16>(v22460), (extract<15:0>(v22459) + zext<?>(v22469)))
  t1627 = zext<?>(v22483)
  t1628 = zext<?>(v22486)
  t1629 = zext<?>(v22494)
  t1630 = zext<?>(v22502)
  t1631 = zext<?>(v22513)
  t1632 = zext<?>(v22522)
  t1633 = zext<?>(v22532)
  t1634 = zext<?>(v22540)
  t1635 = concat(0x0, (((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0))
  t1636 = concat(0x0, (((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0))
  t1637 = zext<?>(v22584)
  t1638 = zext<?>(v22592)
  t1639 = zext<?>(v22600)
  t1640 = concat(0x0, (((~(v22617) & ~(v22621)) == 1) ? 0x1 : 0x0))
  t1641 = concat(0x0, ((extract<15:0>(v22623) + extract<15:0>(v22600)) + zext<?>(v22627)))
  t1642 = zext<?>(v22645)
  t1643 = concat(0x73, ((v22661 == 1) ? 0x1 : 0x0))
  t1644 = zext<?>(v22669)
  t1645 = concat(0x0, ((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)))
  t1646 = concat(0x0, (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040))
  t1647 = zext<?>(v22695)
  t1648 = concat(0x7f, (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0))
  t1649 = zext<?>(v22715)
  t1650 = concat(extract<63:16>(v22716), (extract<15:0>(v22300) + extract<15:0>(v22130)))
  t1651 = concat(extract<63:8>(v22718), ((v22724 == 1) ? 0x1 : 0x0))
  t1652 = concat(0x0, ((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)))
  t1653 = concat(0x0, (((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)))
  t1654 = concat(0x0, ((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3))
  t1655 = concat(0x0, (((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3) + (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040)))
  t1656 = zext<?>(v22757)
  t1657 = concat(extract<63:8>(v22646), (extract<7:0>(v22645) | extract<7:0>((v22749 * 0x4))))
  t1658 = zext<?>(v22768)
  t1659 = zext<?>(v22771)
  t1660 = zext<?>(v22779)
  t1661 = zext<?>(v22787)
  t1662 = zext<?>(v22798)
  t1663 = zext<?>(v22806)
  t1664 = zext<?>(v22816)
  t1665 = zext<?>(v22824)
  t1666 = zext<?>(v22832)
  t1667 = zext<?>(v22842)
  t1668 = zext<?>(v22850)
  t1669 = concat(extract<63:8>(v22843), (extract<7:0>(v22842) | extract<7:0>((v22749 + v22749))))
  t1670 = zext<?>(v22862)
  t1671 = concat(extract<63:8>(v22863), (extract<7:0>(v22862) & (extract<7:0>(v22842) | extract<7:0>((v22749 + v22749)))))
  t1672 = zext<?>(v22879)
  t1673 = zext<?>(v22882)
  t1674 = zext<?>(v22891)
  t1675 = zext<?>(v22902)
  t1676 = zext<?>(v22911)
  t1677 = zext<?>(v22924)
  t1678 = zext<?>(v22932)
  t1679 = zext<?>(v22940)
  t1680 = concat(extract<63:8>(v22860), (extract<7:0>(v22787) >> 0x2))
  t1681 = zext<?>(v22955)
  t1682 = concat(extract<63:8>(v22956), ((v22969 == 1) ? 0x1 : 0x0))
  t1683 = concat(0x0, ((((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0) & ((v22969 == 1) ? 0x1 : 0x0)))
  t1684 = zext<?>(v22980)
  t1685 = concat(extract<63:8>(v22956), (((~(v22990) & ~(v22994)) == 1) ? 0x1 : 0x0))
  t1686 = concat(extract<63:8>(v22956), ((((~(v22990) & ~(v22994)) == 1) ? 0x1 : 0x0) | ((((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0) & ((v22969 == 1) ? 0x1 : 0x0))))
  t1687 = zext<?>(v23005)
  t1688 = zext<?>(v23014)
  t1689 = concat(extract<63:8>(v23015), ((v23028 == 1) ? 0x1 : 0x0))
  t1690 = concat(0x0, ((((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0) & ((v23028 == 1) ? 0x1 : 0x0)))
  t1691 = concat(extract<63:8>(v23015), (((~(v23041) & ~(v23045)) == 1) ? 0x1 : 0x0))
  t1692 = concat(extract<63:8>(v23015), ((((~(v23041) & ~(v23045)) == 1) ? 0x1 : 0x0) | ((((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0) & ((v23028 == 1) ? 0x1 : 0x0))))
  t1693 = concat(extract<63:8>(v23015), (((((~(v23041) & ~(v23045)) == 1) ? 0x1 : 0x0) | ((((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0) & ((v23028 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v22862) & (extract<7:0>(v22842) | extract<7:0>((v22749 + v22749))))))
  t1694 = concat(extract<63:8>(v22860), ((extract<7:0>(v22787) >> 0x2) + (((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3) + (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040))))
  t1695 = zext<?>(v23074)
  t1696 = concat(extract<63:8>(v22860), (((extract<7:0>(v22787) >> 0x2) + (((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3) + (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040))) + ((((~(v22990) & ~(v22994)) == 1) ? 0x1 : 0x0) | ((((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0) & ((v22969 == 1) ? 0x1 : 0x0)))))
  t1697 = concat(extract<63:8>(v22860), ((((extract<7:0>(v22787) >> 0x2) + (((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3) + (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040))) + ((((~(v22990) & ~(v22994)) == 1) ? 0x1 : 0x0) | ((((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0) & ((v22969 == 1) ? 0x1 : 0x0)))) - (((((~(v23041) & ~(v23045)) == 1) ? 0x1 : 0x0) | ((((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0) & ((v23028 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v22862) & (extract<7:0>(v22842) | extract<7:0>((v22749 + v22749)))))))
  t1698 = zext<?>(v23099)
  t1699 = zext<?>(v23102)
  t1700 = zext<?>(v23110)
  t1701 = zext<?>(v23120)
  t1702 = zext<?>(v23128)
  t1703 = zext<?>(v23136)
  t1704 = zext<?>(v23141)
  t1705 = zext<?>(v23146)
  t1706 = zext<?>(v23157)
  t1707 = zext<?>(v23167)
  t1708 = zext<?>(v23172)
  t1709 = concat(0x0, ((v23189 == 1) ? 0x1 : 0x0))
  t1710 = zext<?>(v23197)
  t1711 = zext<?>(v23208)
  t1712 = zext<?>(v23213)
  t1713 = zext<?>(v23223)
  t1714 = zext<?>(v23231)
  t1715 = concat(extract<63:8>(v23198), ((v23244 == 1) ? 0x1 : 0x0))
  t1716 = concat(0x0, (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0)))
  t1717 = concat(extract<63:8>(v23198), ((v23257 == 1) ? 0x1 : 0x0))
  t1718 = concat(extract<63:8>(v23198), (((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))))
  t1719 = concat(extract<63:8>(v23198), ((((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))) + extract<7:0>(v23231)))
  t1720 = concat(extract<63:8>(v23198), (((((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))) + extract<7:0>(v23231)) << 0x6))
  t1721 = concat(extract<63:8>(v23224), (extract<7:0>(v23223) | (((((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))) + extract<7:0>(v23231)) << 0x6)))
  t1722 = concat(extract<63:8>(v23224), ((extract<7:0>(v23223) | (((((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))) + extract<7:0>(v23231)) << 0x6)) + 0x40))
  t1723 = zext<?>(v23304)
  t1724 = zext<?>(v23312)
  t1725 = zext<?>(v23321)
  t1726 = zext<?>(v23324)
  t1727 = zext<?>(v23332)
  t1728 = zext<?>(v23340)
  t1729 = zext<?>(v23348)
  t1730 = zext<?>(v23356)
  t1731 = zext<?>(v23364)
  t1732 = zext<?>(v23372)
  t1733 = zext<?>(v23380)
  t1734 = zext<?>(v23388)
  t1735 = (v23411 & v23400)
  t1736 = zext<?>(v23443)
  t1737 = (v23444 << 0x27)
  t1738 = (v23452 | v23419)
  t1739 = (v23477 - v23459)
  t1740 = (v23479 * v23487)
  t1741 = (v23493 - v23459)
  t1742 = (v23459 + v23489)
  t1743 = zext<?>(v23513)
  t1744 = zext<?>(v23516)
  t1745 = (v23495 - v23489)
  t1746 = concat(extract<63:8>(v23532), 0x0)
  t1747 = concat(extract<63:8>(v23551), extract<7:0>(v23516))
  t1748 = (v23524 * v23563)
  t1749 = concat(extract<63:8>(v23569), (extract<7:0>(v23516) & 0x1f))
  t1750 = concat(extract<63:8>(v23553), (extract<7:0>(v23516) & 0x1f))
  t1751 = concat(extract<63:8>(v23594), (extract<7:0>(v23516) >> 0x5))
  t1752 = concat(extract<63:8>(v23551), (extract<7:0>(v23516) & 0x1f))
  t1753 = concat(extract<63:8>(v23594), ((extract<7:0>(v23516) >> 0x5) << 0x5))
  t1754 = concat(extract<63:8>(v23594), (((extract<7:0>(v23516) >> 0x5) << 0x5) | (extract<7:0>(v23516) & 0x1f)))
  t1755 = zext<?>(v23674)
  t1756 = zext<?>(v23681)
  t1757 = zext<?>(v23702)
  t1758 = zext<?>(v23744)
  t1759 = zext<?>(v23765)
  t1760 = zext<?>(v23775)
  t1761 = concat(extract<63:16>(v23766), extract<15:0>(v23765))
  t1762 = zext<?>(v23799)
  t1763 = zext<?>(v23802)
  t1764 = zext<?>(v23828)
  t1765 = zext<?>(v23831)
  t1766 = zext<?>(v23839)
  t1767 = zext<?>(v23847)
  t1768 = zext<?>(v23857)
  t1769 = concat(extract<63:8>(v23858), (extract<7:0>(v23857) + zext<?>(v23867)))
  t1770 = zext<?>(v23898)
  t1771 = zext<?>(v23901)
  t1772 = zext<?>(v23911)
  t1773 = zext<?>(v23919)
  t1774 = (v23934 ^ v23936)
  t1775 = (v23945 - v23938)
  t1776 = (v23955 + v23947)
  t1777 = (v23947 + v20733)
  t1778 = (v23957 * v23487)
  t1779 = (v23965 - v23975)
  t1780 = (v23938 + v23987)
  t1781 = (v23989 + v23975)
  t1782 = (v23979 * v23563)
  t1783 = (v23997 + v24007)
  t1784 = zext<?>(v24023)
  t1785 = zext<?>(v24028)
  t1786 = zext<?>(v24038)
  t1787 = concat(extract<63:16>(v24039), (extract<15:0>(v24038) + zext<?>(v24048)))
  t1788 = zext<?>(v24062)
  t1789 = zext<?>(v24070)
  t1790 = zext<?>(v24078)
  t1791 = zext<?>(v24086)
  t1792 = zext<?>(v24094)
  t1793 = concat(extract<63:8>(v24095), (extract<7:0>(v24094) + zext<?>(v24104)))
  t1794 = zext<?>(v24118)
  t1795 = zext<?>(v24127)
  t1796 = zext<?>(v24130)
  t1797 = zext<?>(v24138)
  t1798 = (v24159 ^ v23936)
  t1799 = (v24161 + v19783)
  t1800 = (v24178 - v24176)
  t1801 = (v24180 * v23973)
  t1802 = (v24176 + v24188)
  t1803 = (v24168 - v24188)
  t1804 = (v24208 + v24200)
  t1805 = (v24218 ^ v23936)
  t1806 = (v24227 ^ v23936)
  t1807 = (v24229 - v24220)
  t1808 = (v24244 + v24236)
  t1809 = (v24220 + v23987)
  t1810 = (v24246 * v24005)
  t1811 = (v24254 + v24262)
  t1812 = (v24291 ^ v24287)
  t1813 = (v24293 * v24287)
  t1814 = (v24304 >> 0x3c)
  t1815 = (v24313 >> 0x20)
  t1816 = (v24315 >> (zext<64>(extract<7:0>(v24306)) & 0x3f))
  t1817 = (v24322 ^ v24300)
  t1818 = (v24338 ^ v24336)
  t1819 = (v24340 * v24336)
  t1820 = (v24351 >> 0x3c)
  t1821 = (v24360 >> 0x20)
  t1822 = (v24362 >> (zext<64>(extract<7:0>(v24353)) & 0x3f))
  t1823 = (v24329 * v24287)
  t1824 = (v24369 ^ v24347)
  t1825 = (v24380 * v24336)
  t1826 = (v24376 ^ v24387)
  t1827 = (v24400 ^ v24398)
  t1828 = (v24404 * v24398)
  t1829 = (v24415 >> 0x3c)
  t1830 = (v24424 >> 0x20)
  t1831 = (v24426 >> (zext<64>(extract<7:0>(v24417)) & 0x3f))
  t1832 = (v24440 + v24391)
  t1833 = (v24433 ^ v24411)
  t1834 = (v24450 * v24398)
  t1835 = (v24457 ^ v24387)
  t1836 = (v24468 ^ v24461)
  t1837 = (v24479 ^ v24477)
  t1838 = (v24481 * v24477)
  t1839 = (v24492 >> 0x3c)
  t1840 = (v24501 >> 0x20)
  t1841 = (v24503 >> (zext<64>(extract<7:0>(v24494)) & 0x3f))
  t1842 = (v24510 ^ v24488)
  t1843 = (v24517 * v24477)
  t1844 = (v24524 ^ v24387)
  t1845 = (v24535 ^ v24528)
  t1846 = (v24210 * v24266)
  t1847 = (v24537 | v24470)
  t1848 = concat(0x0, ((v24560 == 1) ? 0x1 : 0x0))
  t1849 = (v24566 ^ v24564)
  t1850 = (v24568 * v24564)
  t1851 = (v24579 >> 0x3c)
  t1852 = (v24588 >> 0x20)
  t1853 = (v24590 >> (zext<64>(extract<7:0>(v24581)) & 0x3f))
  t1854 = (v24597 ^ v24575)
  t1855 = (v24611 * v24564)
  t1856 = (v24618 ^ v24387)
  t1857 = concat(0x0, ((v24637 == 1) ? 0x1 : 0x0))
  t1858 = zext<?>(v24645)
  t1859 = (v24646 * v24442)
  t1860 = -(v25146)
  t1861 = extract<63:56>(v2048)
  t1862 = extract<55:48>(v2048)
  t1863 = extract<47:40>(v2048)
  t1864 = extract<39:32>(v2048)
  t1865 = extract<31:24>(v2048)
  t1866 = extract<23:16>(v2048)
  t1867 = extract<15:8>(v2048)
  t1868 = extract<63:56>(v2050)
  t1869 = extract<55:48>(v2050)
  t1870 = extract<47:40>(v2050)
  t1871 = extract<39:32>(v2050)
  t1872 = extract<31:24>(v2050)
  t1873 = extract<23:16>(v2050)
  t1874 = extract<15:8>(v2050)
  t1875 = extract<63:56>(v2054)
  t1876 = extract<55:48>(v2054)
  t1877 = extract<47:40>(v2054)
  t1878 = extract<39:32>(v2054)
  t1879 = extract<31:24>(v2054)
  t1880 = extract<23:16>(v2054)
  t1881 = extract<15:8>(v2054)
  t1882 = extract<63:56>(v2058)
  t1883 = extract<55:48>(v2058)
  t1884 = extract<47:40>(v2058)
  t1885 = extract<39:32>(v2058)
  t1886 = extract<31:24>(v2058)
  t1887 = extract<23:16>(v2058)
  t1888 = extract<15:8>(v2058)
  t1889 = extract<63:56>(v2056)
  t1890 = extract<55:48>(v2056)
  t1891 = extract<47:40>(v2056)
  t1892 = extract<39:32>(v2056)
  t1893 = extract<31:24>(v2056)
  t1894 = extract<23:16>(v2056)
  t1895 = extract<15:8>(v2056)
  t1896 = extract<63:56>(v2051)
  t1897 = extract<55:48>(v2051)
  t1898 = extract<47:40>(v2051)
  t1899 = extract<39:32>(v2051)
  t1900 = extract<31:24>(v2051)
  t1901 = extract<23:16>(v2051)
  t1902 = extract<15:8>(v2051)
  t1903 = extract<63:56>(v2053)
  t1904 = extract<55:48>(v2053)
  t1905 = extract<47:40>(v2053)
  t1906 = extract<39:32>(v2053)
  t1907 = extract<31:24>(v2053)
  t1908 = extract<23:16>(v2053)
  t1909 = extract<15:8>(v2053)
  t1910 = extract<63:56>(v2055)
  t1911 = extract<55:48>(v2055)
  t1912 = extract<47:40>(v2055)
  t1913 = extract<39:32>(v2055)
  t1914 = extract<31:24>(v2055)
  t1915 = extract<23:16>(v2055)
  t1916 = extract<15:8>(v2055)
  t1917 = extract<63:56>(v2057)
  t1918 = extract<55:48>(v2057)
  t1919 = extract<47:40>(v2057)
  t1920 = extract<39:32>(v2057)
  t1921 = extract<31:24>(v2057)
  t1922 = extract<23:16>(v2057)
  t1923 = extract<15:8>(v2057)
  t1924 = extract<63:56>(v2403)
  t1925 = extract<55:48>(v2403)
  t1926 = extract<47:40>(v2403)
  t1927 = extract<39:32>(v2403)
  t1928 = extract<31:24>(v2403)
  t1929 = extract<23:16>(v2403)
  t1930 = extract<15:8>(v2403)
  t1931 = extract<63:56>(v2059)
  t1932 = extract<55:48>(v2059)
  t1933 = extract<47:40>(v2059)
  t1934 = extract<39:32>(v2059)
  t1935 = extract<31:24>(v2059)
  t1936 = extract<23:16>(v2059)
  t1937 = extract<15:8>(v2059)
  t1938 = extract<63:56>(v2049)
  t1939 = extract<55:48>(v2049)
  t1940 = extract<47:40>(v2049)
  t1941 = extract<39:32>(v2049)
  t1942 = extract<31:24>(v2049)
  t1943 = extract<23:16>(v2049)
  t1944 = extract<15:8>(v2049)
  t1945 = extract<63:56>(v2805)
  t1946 = extract<55:48>(v2805)
  t1947 = extract<47:40>(v2805)
  t1948 = extract<39:32>(v2805)
  t1949 = extract<31:24>(v2805)
  t1950 = extract<23:16>(v2805)
  t1951 = extract<15:8>(v2805)
  t1952 = extract<31:0>(v2898)
  t1953 = (v2902 >> 0x11)
  t1954 = (v2915 & 0x1ffff)
  t1955 = extract<31:0>((0x18001 + v2898))
  t1956 = extract<63:56>(v2898)
  t1957 = extract<55:48>(v2898)
  t1958 = extract<47:40>(v2898)
  t1959 = extract<39:32>(v2898)
  t1960 = extract<31:24>(v2898)
  t1961 = extract<23:16>(v2898)
  t1962 = extract<15:8>(v2898)
  t1963 = (v2926 & 0x1ffff)
  t1964 = (v2940 - v2918)
  t1965 = (extract<31:0>(v2956) - 0x1)
  t1966 = (v2964 >> 0xe)
  t1967 = (v2972 & 0x1)
  t1968 = (v2988 >> 0x1f)
  t1969 = extract<63:56>(v3022)
  t1970 = extract<55:48>(v3022)
  t1971 = extract<47:40>(v3022)
  t1972 = extract<39:32>(v3022)
  t1973 = (((extract<7:0>(v2991) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980))))) & extract<7:0>(v2991)) ^ (((v3302 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2991) ^ extract<7:0>(v2980)) & extract<7:0>(v2991)) ^ extract<7:0>(v2980)))))
  t1974 = zext<?>(v3351)
  t1975 = extract<63:56>(v3353)
  t1976 = extract<55:48>(v3353)
  t1977 = extract<47:40>(v3353)
  t1978 = extract<39:32>(v3353)
  t1979 = extract<31:24>(v3352)
  t1980 = extract<23:16>(v3352)
  t1981 = extract<15:8>(v3352)
  t1982 = extract<63:56>(v3370)
  t1983 = extract<55:48>(v3370)
  t1984 = extract<47:40>(v3370)
  t1985 = extract<39:32>(v3370)
  t1986 = extract<31:24>(v3370)
  t1987 = extract<23:16>(v3370)
  t1988 = extract<15:8>(v3370)
  t1989 = extract<63:56>(v3366)
  t1990 = extract<55:48>(v3366)
  t1991 = extract<47:40>(v3366)
  t1992 = extract<39:32>(v3366)
  t1993 = extract<31:24>(v3366)
  t1994 = extract<23:16>(v3366)
  t1995 = extract<15:8>(v3366)
  t1996 = extract<63:56>(v3467)
  t1997 = extract<55:48>(v3467)
  t1998 = extract<47:40>(v3467)
  t1999 = extract<39:32>(v3467)
  t2000 = extract<31:24>(v3467)
  t2001 = extract<23:16>(v3467)
  t2002 = extract<15:8>(v3467)
  t2003 = extract<63:56>(v3484)
  t2004 = extract<55:48>(v3484)
  t2005 = extract<47:40>(v3484)
  t2006 = extract<39:32>(v3484)
  t2007 = extract<31:24>(v3484)
  t2008 = extract<23:16>(v3484)
  t2009 = extract<15:8>(v3484)
  t2010 = extract<31:0>(v3499)
  t2011 = (v3503 & 0x1ffff)
  t2012 = (v3516 >> 0x1d)
  t2013 = extract<31:0>((0x2 + v3522))
  t2014 = ((extract<7:0>(v3521) + 0x1) - 0x1f)
  t2015 = ((extract<7:0>(v3521) + 0x1) - extract<7:0>((0x2 + v3522)))
  t2016 = extract<31:0>(v3519)
  t2017 = (v3579 >> (zext<32>((((((v3545 == 0) ? 0x1 : 0x0) - zext<?>(v3551)) << 0x5) | extract<7:0>((0x2 + v3522)))) & 0x1f))
  t2018 = (v3582 & extract<31:0>(v3519))
  t2019 = extract<31:0>((v3583 + v3519))
  t2020 = extract<63:56>(v3519)
  t2021 = extract<55:48>(v3519)
  t2022 = extract<47:40>(v3519)
  t2023 = extract<39:32>(v3519)
  t2024 = extract<31:24>(v3519)
  t2025 = extract<23:16>(v3519)
  t2026 = extract<15:8>(v3519)
  t2027 = (v3600 - v3592)
  t2028 = (v3618 - v3592)
  t2029 = (v3600 & 0x1ffff)
  t2030 = extract<31:0>(v3603)
  t2031 = (v3644 >> 0x11)
  t2032 = (v3582 >> 0x11)
  t2033 = (v3592 >> 0x10)
  t2034 = (v3627 & 0x1ffff)
  t2035 = (v3636 - v3671)
  t2036 = (v3636 - v3508)
  t2037 = (extract<31:0>(v3703) - extract<31:0>(v3687))
  t2038 = (v3711 << 0x11)
  t2039 = (v3722 | v3671)
  t2040 = (v3730 & 0x3ff800)
  t2041 = (v3730 & 0x7ff)
  t2042 = (v3742 >> 0xb)
  t2043 = (v3760 * 0x607)
  t2044 = extract<31:24>(v3768)
  t2045 = extract<23:16>(v3768)
  t2046 = extract<15:8>(v3768)
  t2047 = (v3768 << 0xb)
  t2048 = (v3752 * 0x457)
  t2049 = extract<31:24>(v3788)
  t2050 = extract<23:16>(v3788)
  t2051 = extract<15:8>(v3788)
  t2052 = (v3788 << 0xb)
  t2053 = (v3752 * 0x607)
  t2054 = extract<31:24>(v3810)
  t2055 = extract<23:16>(v3810)
  t2056 = extract<15:8>(v3810)
  t2057 = (v3802 + v3810)
  t2058 = (v3822 + v3780)
  t2059 = extract<31:0>((v3834 + v3842))
  t2060 = (v3844 << 0xd)
  t2061 = (v3849 & v3844)
  t2062 = (v3859 + v3859)
  t2063 = (v3833 - v3867)
  t2064 = (v3844 & 0xff)
  t2065 = (v3844 >> 0x3)
  t2066 = (v3903 & 0x1fe0)
  t2067 = (v3893 >> 0x3)
  t2068 = (v3921 | v3913)
  t2069 = (v3711 & 0x7fe0)
  t2070 = (v3822 & 0x3fffff)
  t2071 = (v3833 & 0x3fffff)
  t2072 = (v3833 & 0x1ffff)
  t2073 = (v3844 & 0x1ffff)
  t2074 = (v3977 >> 0x10)
  t2075 = extract<63:56>(v3988)
  t2076 = extract<55:48>(v3988)
  t2077 = extract<47:40>(v3988)
  t2078 = extract<39:32>(v3988)
  t2079 = extract<31:24>(v3987)
  t2080 = extract<23:16>(v3987)
  t2081 = extract<15:8>(v3987)
  t2082 = (v3957 >> 0x11)
  t2083 = (v3760 * 0x457)
  t2084 = extract<31:24>(v4016)
  t2085 = extract<23:16>(v4016)
  t2086 = extract<15:8>(v4016)
  t2087 = (v3752 * 0xaa)
  t2088 = (v3939 >> 0x5)
  t2089 = (v4033 * 0x607)
  t2090 = (v3788 >> 0xb)
  t2091 = (v3768 >> 0xb)
  t2092 = (v3810 - v3949)
  t2093 = (v4041 + v4028)
  t2094 = (v4083 + v4016)
  t2095 = (v4092 + v4048)
  t2096 = (v4101 + v4058)
  t2097 = (v3957 - v3949)
  t2098 = ((v4110 + extract<31:0>(v4081)) + zext<?>(v4121))
  t2099 = (v4127 << 0x5)
  t2100 = (v3977 - v3967)
  t2101 = (extract<31:0>(v4152) + v4136)
  t2102 = extract<31:0>((v4161 + v4169))
  t2103 = (v4171 << 0xe)
  t2104 = (v3987 << 0xd)
  t2105 = (v4186 | v4174)
  t2106 = (v4194 | v3929)
  t2107 = (v4202 << 0x10)
  t2108 = (v3849 & 0xffff)
  t2109 = (v4222 | v4212)
  t2110 = (v3880 + v4232)
  t2111 = (v4232 + v3844)
  t2112 = extract<31:0>((v4182 + (v4161 * 0x2)))
  t2113 = (v4260 + 0xc608)
  t2114 = (v4263 & v4202)
  t2115 = (v4202 & 0xffff)
  t2116 = (v4232 & 0x1e000)
  t2117 = (v4282 >> 0x1)
  t2118 = (v4251 & 0x1ffff)
  t2119 = (0x13405 + v4240)
  t2120 = (v4318 & 0x1ffff)
  t2121 = (v4308 - v4329)
  t2122 = (v4308 - v4290)
  t2123 = (extract<31:0>(v4363) - extract<31:0>(v4347))
  t2124 = (v4371 + 0x6304)
  t2125 = (v4384 & 0x7fff)
  t2126 = (v4318 & v4395)
  t2127 = (v4403 + v4403)
  t2128 = extract<31:0>((v4396 + v4241))
  t2129 = (v4420 + 0x13405)
  t2130 = (v4423 - v4411)
  t2131 = (v4434 & 0xff)
  t2132 = (v4447 << 0x5)
  t2133 = (v4434 << 0x5)
  t2134 = (v4465 & 0xffffe000)
  t2135 = (v4473 | v4455)
  t2136 = (v4434 & 0x1ffff)
  t2137 = (v4481 & v4434)
  t2138 = (v4501 + v4501)
  t2139 = (v4491 >> 0x10)
  t2140 = (v4423 & 0x1ffff)
  t2141 = (v4528 - v4395)
  t2142 = (v4528 - v4491)
  t2143 = extract<31:0>((v4521 + (v4560 * 0x2)))
  t2144 = (v4568 + 0xc608)
  t2145 = extract<31:0>(v4560)
  t2146 = (v4580 + 0x6304)
  t2147 = (v4571 & 0xff)
  t2148 = (v4583 & 0xffffff80)
  t2149 = (v4611 << 0x6)
  t2150 = (v4619 | extract<31:0>(v4602))
  t2151 = (extract<31:0>(v4602) << 0x10)
  t2152 = (v4481 & 0xffff)
  t2153 = (v4645 | v4635)
  t2154 = (v4653 + v4434)
  t2155 = (v4661 - v4509)
  t2156 = (v4627 & v4571)
  t2157 = (v4627 & 0xffff)
  t2158 = (v4672 & 0x1ffff)
  t2159 = (v4691 >> 0x1)
  t2160 = (v4661 & 0x1ffff)
  t2161 = (v4719 - v4703)
  t2162 = (v4719 - v4491)
  t2163 = (extract<31:0>(v4751) - extract<31:0>(v4735))
  t2164 = (0x7fe0 & v4759)
  t2165 = (v4759 << 0x11)
  t2166 = (v4778 | v4703)
  t2167 = (0x3ff800 & v4786)
  t2168 = (v4786 & 0x7ff)
  t2169 = extract<31:0>((v4807 + (v4807 * 0x2)))
  t2170 = (v4814 << 0x3)
  t2171 = (v4817 - v4806)
  t2172 = (v4825 << 0xb)
  t2173 = (v4796 >> 0xb)
  t2174 = (v4844 * 0x731)
  t2175 = (v4852 << 0xb)
  t2176 = (v4806 * 0x731)
  t2177 = (v4859 + v4867)
  t2178 = (v4872 + v4836)
  t2179 = (v4872 & 0x3fffff)
  t2180 = (v4883 & 0x3fffff)
  t2181 = (v4883 + 0x38a9)
  t2182 = (v4914 & 0x1ffff)
  t2183 = (v4904 >> 0x11)
  t2184 = (v4806 * 0x10a)
  t2185 = (v4770 >> 0x5)
  t2186 = (v4950 * 0x731)
  t2187 = (v4825 >> 0xb)
  t2188 = (v4852 >> 0xb)
  t2189 = (v4867 - v4894)
  t2190 = extract<31:0>((v4845 + (v4845 * 0x2)))
  t2191 = extract<31:0>((v4959 + (v4997 * 0x8)))
  t2192 = (v4999 - v4844)
  t2193 = (v5002 + v4943)
  t2194 = (v5011 + v4963)
  t2195 = (v5020 + v4971)
  t2196 = (v4904 - v4894)
  t2197 = ((v5029 + extract<31:0>(v4994)) + zext<?>(v5040))
  t2198 = (v5046 << 0x5)
  t2199 = (v4925 - 0x38a9)
  t2200 = extract<31:0>((v5071 + v5056))
  t2201 = (v5079 + 0x3672)
  t2202 = (v5082 & 0x7f80)
  t2203 = (v5093 >> 0x7)
  t2204 = (v4914 >> 0x8)
  t2205 = (v5111 & 0x100)
  t2206 = (v5119 | v5101)
  t2207 = (v5082 << 0x9)
  t2208 = (v5135 | v5127)
  t2209 = (v4914 << 0x8)
  t2210 = (v5153 & 0xff0000)
  t2211 = (v5143 & 0xffff)
  t2212 = (v5169 | v5161)
  t2213 = (v4914 << 0x18)
  t2214 = (v5185 | v5177)
  t2215 = extract<31:0>(v5216)
  t2216 = (v5218 & 0x3fffff)
  t2217 = (v5249 >> 0x16)
  t2218 = -(v5221)
  t2219 = (v5254 + extract<31:0>(v5277))
  t2220 = (v5279 & 0x3fffff)
  t2221 = -(v5312)
  t2222 = (extract<31:0>(v5358) & extract<31:0>(v5277))
  t2223 = (v5360 | extract<31:0>(v5342))
  t2224 = extract<31:0>(v5443)
  t2225 = extract<31:0>((v5252 * 0x8))
  t2226 = extract<31:0>((0xffffffffffffffff + v5456))
  t2227 = ((extract<7:0>((0xffffffffffffffff + v5456)) & 0x1f) - 0x1f)
  t2228 = ((extract<7:0>((0xffffffffffffffff + v5456)) & 0x1f) - (extract<7:0>((v5252 * 0x8)) & 0x18))
  t2229 = extract<63:56>(v5528)
  t2230 = extract<55:48>(v5528)
  t2231 = extract<47:40>(v5528)
  t2232 = extract<39:32>(v5528)
  t2233 = extract<31:24>(v5528)
  t2234 = extract<23:16>(v5528)
  t2235 = extract<15:8>(v5528)
  t2236 = extract<63:56>(v5541)
  t2237 = extract<55:48>(v5541)
  t2238 = extract<47:40>(v5541)
  t2239 = extract<39:32>(v5541)
  t2240 = extract<31:24>(v5541)
  t2241 = extract<23:16>(v5541)
  t2242 = extract<15:8>(v5541)
  t2243 = extract<63:56>(v5567)
  t2244 = extract<55:48>(v5567)
  t2245 = extract<47:40>(v5567)
  t2246 = extract<39:32>(v5567)
  t2247 = extract<31:24>(v5567)
  t2248 = extract<23:16>(v5567)
  t2249 = extract<15:8>(v5567)
  t2250 = extract<63:56>(v5580)
  t2251 = extract<55:48>(v5580)
  t2252 = extract<47:40>(v5580)
  t2253 = extract<39:32>(v5580)
  t2254 = extract<31:24>(v5580)
  t2255 = extract<23:16>(v5580)
  t2256 = extract<15:8>(v5580)
  t2257 = extract<63:56>(v5606)
  t2258 = extract<55:48>(v5606)
  t2259 = extract<47:40>(v5606)
  t2260 = extract<39:32>(v5606)
  t2261 = extract<31:24>(v5606)
  t2262 = extract<23:16>(v5606)
  t2263 = extract<15:8>(v5606)
  t2264 = extract<63:56>(v5632)
  t2265 = extract<55:48>(v5632)
  t2266 = extract<47:40>(v5632)
  t2267 = extract<39:32>(v5632)
  t2268 = extract<31:24>(v5632)
  t2269 = extract<23:16>(v5632)
  t2270 = extract<15:8>(v5632)
  t2271 = extract<63:56>(v5645)
  t2272 = extract<55:48>(v5645)
  t2273 = extract<47:40>(v5645)
  t2274 = extract<39:32>(v5645)
  t2275 = extract<31:24>(v5645)
  t2276 = extract<23:16>(v5645)
  t2277 = extract<15:8>(v5645)
  t2278 = extract<31:24>(v5193)
  t2279 = extract<23:16>(v5193)
  t2280 = extract<15:8>(v5193)
  t2281 = (v5193 >> (zext<32>((((((v5474 == 0) ? 0x1 : 0x0) - zext<?>(v5487)) << 0x5) | (extract<7:0>((v5252 * 0x8)) & 0x18))) & 0x1f))
  t2282 = extract<63:56>(v5443)
  t2283 = extract<55:48>(v5443)
  t2284 = extract<47:40>(v5443)
  t2285 = extract<39:32>(v5443)
  t2286 = extract<31:24>(v5443)
  t2287 = extract<23:16>(v5443)
  t2288 = extract<15:8>(v5443)
  t2289 = (extract<31:0>(v5443) + v5673)
  t2290 = extract<31:0>(v5683)
  t2291 = (v5673 & extract<31:0>(v5683))
  t2292 = ((extract<7:0>(v5711) & 0x1f) - (extract<7:0>(v5443) & 0x1f))
  t2293 = ((extract<7:0>(v5711) & 0x1f) - ((extract<7:0>(v5711) - (0x2 * (extract<7:0>(v5673) & extract<7:0>(v5683)))) & 0x1f))
  t2294 = extract<63:56>(v5830)
  t2295 = extract<55:48>(v5830)
  t2296 = extract<47:40>(v5830)
  t2297 = extract<39:32>(v5830)
  t2298 = extract<31:24>(v5830)
  t2299 = extract<23:16>(v5830)
  t2300 = extract<15:8>(v5830)
  t2301 = concat(v5667, v5668, v5669, v5827)
  t2302 = extract<63:56>(v6066)
  t2303 = extract<55:48>(v6066)
  t2304 = extract<47:40>(v6066)
  t2305 = extract<39:32>(v6066)
  t2306 = extract<63:56>(v6098)
  t2307 = extract<55:48>(v6098)
  t2308 = extract<47:40>(v6098)
  t2309 = extract<39:32>(v6098)
  t2310 = extract<63:56>(v6116)
  t2311 = extract<55:48>(v6116)
  t2312 = extract<47:40>(v6116)
  t2313 = extract<39:32>(v6116)
  t2314 = extract<63:56>(v6134)
  t2315 = extract<55:48>(v6134)
  t2316 = extract<47:40>(v6134)
  t2317 = extract<39:32>(v6134)
  t2318 = (v6090 & v6083)
  t2319 = (v6352 + v6352)
  t2320 = extract<31:0>((v6091 + v6084))
  t2321 = (v6369 - v6360)
  t2322 = (v6083 >> 0x13)
  t2323 = extract<63:56>(v6386)
  t2324 = extract<55:48>(v6386)
  t2325 = extract<47:40>(v6386)
  t2326 = extract<39:32>(v6386)
  t2327 = extract<31:24>(v6385)
  t2328 = extract<23:16>(v6385)
  t2329 = extract<15:8>(v6385)
  t2330 = (v6090 >> 0x13)
  t2331 = extract<63:56>(v6409)
  t2332 = extract<55:48>(v6409)
  t2333 = extract<47:40>(v6409)
  t2334 = extract<39:32>(v6409)
  t2335 = extract<31:24>(v6408)
  t2336 = extract<23:16>(v6408)
  t2337 = extract<15:8>(v6408)
  t2338 = extract<63:56>(v6091)
  t2339 = extract<55:48>(v6091)
  t2340 = extract<47:40>(v6091)
  t2341 = extract<39:32>(v6091)
  t2342 = (v6090 >> 0x12)
  t2343 = extract<31:24>(v6440)
  t2344 = extract<23:16>(v6440)
  t2345 = extract<15:8>(v6440)
  t2346 = extract<63:56>(v6084)
  t2347 = extract<55:48>(v6084)
  t2348 = extract<47:40>(v6084)
  t2349 = extract<39:32>(v6084)
  t2350 = (v6083 >> 0x12)
  t2351 = extract<31:24>(v6468)
  t2352 = extract<23:16>(v6468)
  t2353 = extract<15:8>(v6468)
  t2354 = extract<7:0>(v6468)
  t2355 = (v6440 & v6468)
  t2356 = (v6408 + v6385)
  t2357 = extract<31:24>(v6491)
  t2358 = extract<23:16>(v6491)
  t2359 = extract<15:8>(v6491)
  t2360 = (v6491 - v6483)
  t2361 = (v6083 & 0x7ffff)
  t2362 = extract<31:24>(v6524)
  t2363 = extract<23:16>(v6524)
  t2364 = extract<15:8>(v6524)
  t2365 = extract<7:0>(v6524)
  t2366 = (v6090 & 0x7ffff)
  t2367 = (v6369 & 0x7ffff)
  t2368 = (v6374 & 0x3ae2b)
  t2369 = (v6561 + v6561)
  t2370 = (0x3ae2b + v6374)
  t2371 = -(v6569)
  t2372 = (v6587 + v6374)
  t2373 = (v6596 + 0x3ae2b)
  t2374 = (v6374 & 0x7ffff)
  t2375 = (v6578 & 0x7ffff)
  t2376 = (v6549 - v6541)
  t2377 = (v6549 - v6614)
  t2378 = extract<31:0>(v6654)
  t2379 = (v6662 & 0x543)
  t2380 = (v6605 & 0x7ffff)
  t2381 = (v6673 - v6622)
  t2382 = (v6622 - v6614)
  t2383 = extract<31:0>((v6696 + (v6666 * 0x2)))
  t2384 = (extract<31:0>(v6709) - v6706)
  t2385 = (v6717 << 0x13)
  t2386 = extract<31:0>((v6727 + v6674))
  t2387 = (v6734 + 0xaa180000)
  t2388 = extract<31:24>(v6737)
  t2389 = extract<23:16>(v6737)
  t2390 = extract<15:8>(v6737)
  t2391 = (v6097 >> 0x13)
  t2392 = extract<63:56>(v6917)
  t2393 = extract<55:48>(v6917)
  t2394 = extract<47:40>(v6917)
  t2395 = extract<39:32>(v6917)
  t2396 = extract<31:24>(v6916)
  t2397 = extract<23:16>(v6916)
  t2398 = extract<15:8>(v6916)
  t2399 = (v6097 >> 0x12)
  t2400 = extract<31:24>(v6959)
  t2401 = extract<23:16>(v6959)
  t2402 = extract<15:8>(v6959)
  t2403 = extract<7:0>(v6959)
  t2404 = (v6097 & 0x7ffff)
  t2405 = extract<31:24>(v7027)
  t2406 = extract<23:16>(v7027)
  t2407 = extract<15:8>(v7027)
  t2408 = extract<7:0>(v7027)
  t2409 = (v6097 & 0x39f98)
  t2410 = (v7073 + v7073)
  t2411 = extract<31:0>((0x79f98 + v6908))
  t2412 = (v7090 & 0x7ffff)
  t2413 = -(v7081)
  t2414 = extract<31:0>((v6908 + v7102))
  t2415 = (v7126 + 0x79f98)
  t2416 = (v7061 >> 0x12)
  t2417 = extract<31:0>((v7141 + (v7156 * 0x2)))
  t2418 = (v7164 & 0x6a3)
  t2419 = (v7129 & 0x7ffff)
  t2420 = (v7093 - v7175)
  t2421 = (v7093 - v7061)
  t2422 = (extract<31:0>(v7207) - extract<31:0>(v7191))
  t2423 = (v7215 << 0x13)
  t2424 = (extract<31:0>(v7325) & 0xff)
  t2425 = extract<63:56>(v7330)
  t2426 = extract<55:48>(v7330)
  t2427 = extract<47:40>(v7330)
  t2428 = extract<39:32>(v7330)
  t2429 = extract<31:24>(v7329)
  t2430 = extract<23:16>(v7329)
  t2431 = extract<15:8>(v7329)
  t2432 = extract<31:0>((v7348 + v7330))
  t2433 = extract<31:24>((v7348 + v7330))
  t2434 = extract<23:16>((v7348 + v7330))
  t2435 = extract<15:8>((v7348 + v7330))
  t2436 = (v7350 & 0x1ffff)
  t2437 = (v6133 >> 0x11)
  t2438 = (v7364 - v7329)
  t2439 = (v7329 & v6133)
  t2440 = (v7400 + v7400)
  t2441 = (v7350 - v7408)
  t2442 = extract<63:56>(v7418)
  t2443 = extract<55:48>(v7418)
  t2444 = extract<47:40>(v7418)
  t2445 = extract<39:32>(v7418)
  t2446 = extract<31:24>(v7417)
  t2447 = extract<23:16>(v7417)
  t2448 = extract<15:8>(v7417)
  t2449 = (v7417 & 0x1ffff)
  t2450 = (v7364 - v7439)
  t2451 = (extract<31:0>(v7455) << 0x11)
  t2452 = (v7463 | v7439)
  t2453 = (v6115 & v6065)
  t2454 = (v7485 + v7485)
  t2455 = extract<31:0>((v7479 + v7483))
  t2456 = (v7502 - v7493)
  t2457 = (v6115 >> 0x13)
  t2458 = extract<63:56>(v7519)
  t2459 = extract<55:48>(v7519)
  t2460 = extract<47:40>(v7519)
  t2461 = extract<39:32>(v7519)
  t2462 = extract<31:24>(v7518)
  t2463 = extract<23:16>(v7518)
  t2464 = extract<15:8>(v7518)
  t2465 = (v6065 >> 0x13)
  t2466 = extract<63:56>(v7542)
  t2467 = extract<55:48>(v7542)
  t2468 = extract<47:40>(v7542)
  t2469 = extract<39:32>(v7542)
  t2470 = extract<31:24>(v7541)
  t2471 = extract<23:16>(v7541)
  t2472 = extract<15:8>(v7541)
  t2473 = (v6115 >> 0x12)
  t2474 = extract<31:24>(v7564)
  t2475 = extract<23:16>(v7564)
  t2476 = extract<15:8>(v7564)
  t2477 = (v6065 >> 0x12)
  t2478 = extract<31:24>(v7583)
  t2479 = extract<23:16>(v7583)
  t2480 = extract<15:8>(v7583)
  t2481 = (v7564 & v7583)
  t2482 = extract<31:0>((v7526 + v7549))
  t2483 = (v7606 - v7598)
  t2484 = (v6115 & 0x7ffff)
  t2485 = extract<31:24>(v7622)
  t2486 = extract<23:16>(v7622)
  t2487 = extract<15:8>(v7622)
  t2488 = extract<7:0>(v7622)
  t2489 = (v6065 & 0x7ffff)
  t2490 = extract<31:24>(v7639)
  t2491 = extract<23:16>(v7639)
  t2492 = extract<15:8>(v7639)
  t2493 = (v7502 & 0x7ffff)
  t2494 = (v7509 & 0x7ffff)
  t2495 = (v7509 & 0x34c6)
  t2496 = (v7674 + v7674)
  t2497 = extract<31:0>((v7510 + v7691))
  t2498 = (v7693 & 0x7ffff)
  t2499 = -(v7682)
  t2500 = (v7654 - v7639)
  t2501 = (v7664 >> 0x12)
  t2502 = (v7654 - v7664)
  t2503 = extract<31:0>((0x434c6 + (v7510 + v7705)))
  t2504 = extract<31:0>((0xffffffff9a880000 + (v7225 + v7176)))
  t2505 = extract<31:0>((v7732 + (v7753 * 0x2)))
  t2506 = (v7761 & 0x3df)
  t2507 = (v7747 & 0x7ffff)
  t2508 = (v7696 - v7772)
  t2509 = extract<31:24>((0xffffffff9a880000 + (v7225 + v7176)))
  t2510 = extract<23:16>((0xffffffff9a880000 + (v7225 + v7176)))
  t2511 = extract<15:8>((0xffffffff9a880000 + (v7225 + v7176)))
  t2512 = (v7696 - 0x434c6)
  t2513 = (extract<31:0>(v7813) - extract<31:0>(v7788))
  t2514 = (v7821 << 0x13)
  t2515 = (v7772 - v7471)
  t2516 = (v7838 + v7830)
  t2517 = (v7847 + 0xf780000)
  t2518 = extract<63:56>(v7954)
  t2519 = extract<55:48>(v7954)
  t2520 = extract<47:40>(v7954)
  t2521 = extract<39:32>(v7954)
  t2522 = extract<31:24>(v7954)
  t2523 = extract<23:16>(v7954)
  t2524 = extract<15:8>(v7954)
  t2525 = extract<31:24>(v7471)
  t2526 = extract<23:16>(v7471)
  t2527 = extract<15:8>(v7471)
  t2528 = (v7471 & 0x1ffff)
  t2529 = extract<31:0>((0x1 + v8068))
  t2530 = (v8082 & 0x1ffff)
  t2531 = (v7471 >> 0x11)
  t2532 = (v8085 - v8074)
  t2533 = (extract<31:0>(v8124) << 0x11)
  t2534 = (v8132 | v8085)
  t2535 = extract<63:56>(v8141)
  t2536 = extract<55:48>(v8141)
  t2537 = extract<47:40>(v8141)
  t2538 = extract<39:32>(v8141)
  t2539 = extract<31:24>(v8140)
  t2540 = extract<23:16>(v8140)
  t2541 = extract<15:8>(v8140)
  t2542 = (extract<31:0>(v8163) * 0xc0b3b1ef)
  t2543 = (v6133 & v8189)
  t2544 = (v8198 + v8198)
  t2545 = extract<31:0>((v8194 + v8190))
  t2546 = extract<63:56>(v8190)
  t2547 = extract<55:48>(v8190)
  t2548 = extract<47:40>(v8190)
  t2549 = extract<39:32>(v8190)
  t2550 = extract<31:24>(v8189)
  t2551 = extract<23:16>(v8189)
  t2552 = extract<15:8>(v8189)
  t2553 = (v8215 - v8206)
  t2554 = (v6133 >> 0x13)
  t2555 = extract<63:56>(v8247)
  t2556 = extract<55:48>(v8247)
  t2557 = extract<47:40>(v8247)
  t2558 = extract<39:32>(v8247)
  t2559 = extract<31:24>(v8246)
  t2560 = extract<23:16>(v8246)
  t2561 = extract<15:8>(v8246)
  t2562 = (v8189 >> 0x13)
  t2563 = extract<63:56>(v8270)
  t2564 = extract<55:48>(v8270)
  t2565 = extract<47:40>(v8270)
  t2566 = extract<39:32>(v8270)
  t2567 = extract<31:24>(v8269)
  t2568 = extract<23:16>(v8269)
  t2569 = extract<15:8>(v8269)
  t2570 = (v6133 >> 0x12)
  t2571 = extract<31:24>(v8292)
  t2572 = extract<23:16>(v8292)
  t2573 = extract<15:8>(v8292)
  t2574 = (v8189 >> 0x12)
  t2575 = extract<31:24>(v8309)
  t2576 = extract<23:16>(v8309)
  t2577 = extract<15:8>(v8309)
  t2578 = extract<7:0>(v8309)
  t2579 = (v8292 & v8309)
  t2580 = extract<31:0>((v8254 + v8277))
  t2581 = (v8332 - v8324)
  t2582 = (v6133 & 0x7ffff)
  t2583 = (v8215 & 0x7ffff)
  t2584 = (v8235 & 0x4f2d)
  t2585 = (v8366 + v8366)
  t2586 = (0x4f2d + v8235)
  t2587 = -(v8374)
  t2588 = (v8392 + v8235)
  t2589 = (v8401 + 0x4f2d)
  t2590 = (v8235 & 0x7ffff)
  t2591 = (v8383 & 0x7ffff)
  t2592 = (v8354 - v8346)
  t2593 = (v8354 - v8419)
  t2594 = extract<31:0>(v8459)
  t2595 = (v8467 & 0x338)
  t2596 = (v8410 & 0x7ffff)
  t2597 = (v8478 - v8427)
  t2598 = (v8427 - v8419)
  t2599 = extract<31:0>((v8501 + (v8471 * 0x2)))
  t2600 = (extract<31:0>(v8514) - v8511)
  t2601 = (v8522 << 0x13)
  t2602 = (v8478 - v8140)
  t2603 = extract<31:0>((v8532 + v8540))
  t2604 = (v8548 + 0x99c00000)
  t2605 = extract<7:0>(v8140)
  t2606 = extract<63:56>(v8818)
  t2607 = extract<55:48>(v8818)
  t2608 = extract<47:40>(v8818)
  t2609 = extract<39:32>(v8818)
  t2610 = extract<31:24>(v8818)
  t2611 = extract<23:16>(v8818)
  t2612 = extract<15:8>(v8818)
  t2613 = extract<63:56>(v8873)
  t2614 = extract<55:48>(v8873)
  t2615 = extract<47:40>(v8873)
  t2616 = extract<39:32>(v8873)
  t2617 = extract<31:24>(v8873)
  t2618 = extract<23:16>(v8873)
  t2619 = extract<15:8>(v8873)
  t2620 = extract<63:56>(v8894)
  t2621 = extract<55:48>(v8894)
  t2622 = extract<47:40>(v8894)
  t2623 = extract<39:32>(v8894)
  t2624 = extract<31:24>(v8894)
  t2625 = extract<23:16>(v8894)
  t2626 = extract<15:8>(v8894)
  t2627 = (v6133 & v6097)
  t2628 = extract<31:0>((v9300 + v9304))
  t2629 = extract<31:0>((v9315 + v9321))
  t2630 = extract<31:0>((v9307 + v9307))
  t2631 = (v9314 - v9326)
  t2632 = extract<63:56>(v9338)
  t2633 = extract<55:48>(v9338)
  t2634 = extract<47:40>(v9338)
  t2635 = extract<39:32>(v9338)
  t2636 = extract<31:24>(v9329)
  t2637 = extract<23:16>(v9329)
  t2638 = extract<15:8>(v9329)
  t2639 = (v9329 & v6083)
  t2640 = extract<31:0>((v9324 + v9359))
  t2641 = (v9323 - v9326)
  t2642 = extract<31:0>((v9352 + v9352))
  t2643 = extract<31:24>(v9364)
  t2644 = extract<23:16>(v9364)
  t2645 = extract<15:8>(v9364)
  t2646 = extract<7:0>(v9364)
  t2647 = (v9364 - v9373)
  t2648 = extract<31:0>((v9374 + (v9307 * 0x2)))
  t2649 = extract<31:0>((v9362 + v9395))
  t2650 = (v9361 - v9392)
  t2651 = extract<63:56>(v9409)
  t2652 = extract<55:48>(v9409)
  t2653 = extract<47:40>(v9409)
  t2654 = extract<39:32>(v9409)
  t2655 = extract<31:24>(v9383)
  t2656 = extract<23:16>(v9383)
  t2657 = extract<15:8>(v9383)
  t2658 = (v9383 & v6090)
  t2659 = (v9422 + v9422)
  t2660 = extract<31:24>(v9400)
  t2661 = extract<23:16>(v9400)
  t2662 = extract<15:8>(v9400)
  t2663 = extract<7:0>(v9400)
  t2664 = (v9400 - v9430)
  t2665 = extract<31:0>((v9431 + (v9352 * 0x2)))
  t2666 = extract<31:0>((v9398 + v9458))
  t2667 = (v9397 - v9455)
  t2668 = (v9463 - v9326)
  t2669 = -(v9455)
  t2670 = extract<31:0>((v9486 + v9494))
  t2671 = (v9496 - v9326)
  t2672 = (v9499 + v9460)
  t2673 = (v9460 - v9326)
  t2674 = (v9485 + v9517)
  t2675 = (v9517 - v9455)
  t2676 = extract<63:56>(v9544)
  t2677 = extract<55:48>(v9544)
  t2678 = extract<47:40>(v9544)
  t2679 = extract<39:32>(v9544)
  t2680 = extract<31:24>(v9446)
  t2681 = extract<23:16>(v9446)
  t2682 = extract<15:8>(v9446)
  t2683 = (v9446 & v6115)
  t2684 = (v9557 + v9557)
  t2685 = extract<31:24>(v9472)
  t2686 = extract<23:16>(v9472)
  t2687 = extract<15:8>(v9472)
  t2688 = extract<7:0>(v9472)
  t2689 = (v9472 - v9565)
  t2690 = (v9535 - v9565)
  t2691 = (v9508 - v9565)
  t2692 = (v9526 - v9565)
  t2693 = extract<63:56>(v9617)
  t2694 = extract<55:48>(v9617)
  t2695 = extract<47:40>(v9617)
  t2696 = extract<39:32>(v9617)
  t2697 = extract<31:24>(v9581)
  t2698 = extract<23:16>(v9581)
  t2699 = extract<15:8>(v9581)
  t2700 = (v9581 & v6065)
  t2701 = (v9632 + v9632)
  t2702 = extract<31:24>(v9590)
  t2703 = extract<23:16>(v9590)
  t2704 = extract<15:8>(v9590)
  t2705 = (v9590 - v9640)
  t2706 = (v9599 - v9640)
  t2707 = (v9608 - v9640)
  t2708 = extract<63:56>(v9683)
  t2709 = extract<55:48>(v9683)
  t2710 = extract<47:40>(v9683)
  t2711 = extract<39:32>(v9683)
  t2712 = extract<31:24>(v9656)
  t2713 = extract<23:16>(v9656)
  t2714 = extract<15:8>(v9656)
  t2715 = extract<31:24>(v9674)
  t2716 = extract<23:16>(v9674)
  t2717 = extract<15:8>(v9674)
  t2718 = extract<7:0>(v9674)
  t2719 = extract<63:56>(v9734)
  t2720 = extract<55:48>(v9734)
  t2721 = extract<47:40>(v9734)
  t2722 = extract<39:32>(v9734)
  t2723 = (v9674 & v8189)
  t2724 = (v9747 + v9747)
  t2725 = extract<31:24>(v9665)
  t2726 = extract<23:16>(v9665)
  t2727 = extract<15:8>(v9665)
  t2728 = (v9665 - v9755)
  t2729 = (v6097 >> 0x1d)
  t2730 = (v6115 >> 0x1d)
  t2731 = (v6133 >> 0x1d)
  t2732 = (v9798 & v9788)
  t2733 = extract<31:0>((v9789 + v9781))
  t2734 = extract<31:0>(v9834)
  t2735 = (v6090 >> 0x1d)
  t2736 = (v6083 >> 0x1d)
  t2737 = (v6065 >> 0x1d)
  t2738 = extract<31:0>((v9886 + v9876))
  t2739 = extract<31:0>(v9983)
  t2740 = extract<31:0>(v9959)
  t2741 = (v8189 >> 0x1d)
  t2742 = (v9771 & 0x28c80)
  t2743 = (v10176 + v10176)
  t2744 = (0x28c80 + v9771)
  t2745 = extract<63:56>(v9772)
  t2746 = extract<55:48>(v9772)
  t2747 = extract<47:40>(v9772)
  t2748 = extract<39:32>(v9772)
  t2749 = extract<31:24>(v9771)
  t2750 = extract<23:16>(v9771)
  t2751 = extract<15:8>(v9771)
  t2752 = (v10193 - v10184)
  t2753 = extract<31:24>(v10217)
  t2754 = extract<23:16>(v10217)
  t2755 = extract<15:8>(v10217)
  t2756 = (v7518 + v6916)
  t2757 = (v10237 + v6491)
  t2758 = extract<63:56>(v10247)
  t2759 = extract<55:48>(v10247)
  t2760 = extract<47:40>(v10247)
  t2761 = extract<39:32>(v10247)
  t2762 = extract<31:24>(v10246)
  t2763 = extract<23:16>(v10246)
  t2764 = extract<15:8>(v10246)
  t2765 = (v8292 & v6959)
  t2766 = extract<31:24>(v10268)
  t2767 = extract<23:16>(v10268)
  t2768 = extract<15:8>(v10268)
  t2769 = extract<31:0>(v10291)
  t2770 = extract<31:0>(v10317)
  t2771 = (v9314 & 0x7ffff)
  t2772 = (v9329 & 0x7ffff)
  t2773 = (v9364 & 0x7ffff)
  t2774 = (v9383 & 0x7ffff)
  t2775 = (v9400 & 0x7ffff)
  t2776 = (v9446 & 0x7ffff)
  t2777 = extract<63:56>(v10400)
  t2778 = extract<55:48>(v10400)
  t2779 = extract<47:40>(v10400)
  t2780 = extract<39:32>(v10400)
  t2781 = extract<31:24>(v10399)
  t2782 = extract<23:16>(v10399)
  t2783 = extract<15:8>(v10399)
  t2784 = extract<31:24>((v9472 & 0x7ffff))
  t2785 = extract<23:16>((v9472 & 0x7ffff))
  t2786 = extract<15:8>((v9472 & 0x7ffff))
  t2787 = extract<7:0>((v9472 & 0x7ffff))
  t2788 = (v9472 & 0x7ffff)
  t2789 = (v9581 & 0x7ffff)
  t2790 = extract<63:56>(v10433)
  t2791 = extract<55:48>(v10433)
  t2792 = extract<47:40>(v10433)
  t2793 = extract<39:32>(v10433)
  t2794 = extract<31:24>(v10432)
  t2795 = extract<23:16>(v10432)
  t2796 = extract<15:8>(v10432)
  t2797 = extract<31:24>((v9590 & 0x7ffff))
  t2798 = extract<23:16>((v9590 & 0x7ffff))
  t2799 = extract<15:8>((v9590 & 0x7ffff))
  t2800 = (v9590 & 0x7ffff)
  t2801 = (v9656 & 0x7ffff)
  t2802 = extract<63:56>(v10468)
  t2803 = extract<55:48>(v10468)
  t2804 = extract<47:40>(v10468)
  t2805 = extract<39:32>(v10468)
  t2806 = extract<31:24>(v10467)
  t2807 = extract<23:16>(v10467)
  t2808 = extract<15:8>(v10467)
  t2809 = extract<31:24>((v9665 & 0x7ffff))
  t2810 = extract<23:16>((v9665 & 0x7ffff))
  t2811 = extract<15:8>((v9665 & 0x7ffff))
  t2812 = (v9665 & 0x7ffff)
  t2813 = extract<31:24>((v9674 & 0x7ffff))
  t2814 = extract<23:16>((v9674 & 0x7ffff))
  t2815 = extract<15:8>((v9674 & 0x7ffff))
  t2816 = extract<7:0>((v9674 & 0x7ffff))
  t2817 = (v9674 & 0x7ffff)
  t2818 = extract<63:56>(v10513)
  t2819 = extract<55:48>(v10513)
  t2820 = extract<47:40>(v10513)
  t2821 = extract<39:32>(v10513)
  t2822 = extract<31:24>(v10512)
  t2823 = extract<23:16>(v10512)
  t2824 = extract<15:8>(v10512)
  t2825 = (v9771 & 0x7ffff)
  t2826 = extract<31:24>(v10533)
  t2827 = extract<23:16>(v10533)
  t2828 = extract<15:8>(v10533)
  t2829 = extract<7:0>(v10533)
  t2830 = (v10193 & 0x7ffff)
  t2831 = extract<31:24>(v10560)
  t2832 = extract<23:16>(v10560)
  t2833 = extract<15:8>(v10560)
  t2834 = (v7027 - v10349)
  t2835 = (v8246 - v10268)
  t2836 = (v7541 + v10246)
  t2837 = (v10607 + v10596)
  t2838 = (v10616 + extract<31:0>(v10592))
  t2839 = extract<63:56>(v10626)
  t2840 = extract<55:48>(v10626)
  t2841 = extract<47:40>(v10626)
  t2842 = extract<39:32>(v10626)
  t2843 = extract<31:24>(v10625)
  t2844 = extract<23:16>(v10625)
  t2845 = extract<15:8>(v10625)
  t2846 = (v6524 - v10369)
  t2847 = extract<31:0>(v10660)
  t2848 = (v10359 - v10349)
  t2849 = extract<31:0>(v10682)
  t2850 = (v10379 - v10389)
  t2851 = (v10379 - v10369)
  t2852 = (v10359 >> 0x12)
  t2853 = (v6916 + v10596)
  t2854 = (v10746 + extract<31:0>(v10592))
  t2855 = (v10755 - v10684)
  t2856 = extract<31:0>((v10737 + (v10765 * 0x2)))
  t2857 = (v10775 & v6468)
  t2858 = (v7622 - v10795)
  t2859 = (((~(v10800) & ~(v10804)) == 1) ? 0x1 : 0x0)
  t2860 = extract<31:0>(v10806)
  t2861 = (v10399 - v10389)
  t2862 = extract<31:0>(v10832)
  t2863 = (v6916 + v6385)
  t2864 = (v10379 >> 0x12)
  t2865 = (v10596 + v10841)
  t2866 = (v10858 + extract<31:0>(v10592))
  t2867 = (v10867 + v10662)
  t2868 = (v10878 - v10684)
  t2869 = (v10889 - extract<31:0>(v10734))
  t2870 = (v10898 - v10778)
  t2871 = extract<31:0>((v10851 + (v10908 * 0x2)))
  t2872 = (v10916 & v6440)
  t2873 = extract<31:24>(v10919)
  t2874 = extract<23:16>(v10919)
  t2875 = extract<15:8>(v10919)
  t2876 = (v7639 - v10943)
  t2877 = extract<31:0>(v10954)
  t2878 = (v10432 - v10795)
  t2879 = extract<31:0>(v10978)
  t2880 = (v10841 + v6408)
  t2881 = (v10399 >> 0x12)
  t2882 = (v10987 + v8246)
  t2883 = (v11006 - v10268)
  t2884 = (v11017 + extract<31:0>(v10592))
  t2885 = (v11026 + v10662)
  t2886 = (v11035 - v10684)
  t2887 = (v11046 + extract<31:0>(v11055))
  t2888 = (v11057 - extract<31:0>(v10734))
  t2889 = (v11066 - v10778)
  t2890 = extract<31:24>(v10778)
  t2891 = extract<23:16>(v10778)
  t2892 = extract<15:8>(v10778)
  t2893 = (v11075 - v11091)
  t2894 = (v11094 - v10919)
  t2895 = extract<31:0>((v10997 + (v11104 * 0x2)))
  t2896 = (v11112 & v7564)
  t2897 = (v10467 - v11134)
  t2898 = extract<31:0>(v11145)
  t2899 = (v10467 - v10943)
  t2900 = extract<31:0>(v11171)
  t2901 = (v10246 + v8246)
  t2902 = (v11182 - v10268)
  t2903 = (v11191 + extract<31:0>(v10592))
  t2904 = (v10432 >> 0x12)
  t2905 = (v11200 + v10662)
  t2906 = (v11221 - v10684)
  t2907 = (v11232 + extract<31:0>(v11055))
  t2908 = extract<31:0>(v10734)
  t2909 = (v11241 - extract<31:0>(v10734))
  t2910 = (v11253 + v11262)
  t2911 = (v11265 - v10778)
  t2912 = (v11274 - v11091)
  t2913 = (v11283 - v10919)
  t2914 = (v11294 - extract<31:0>(v10978))
  t2915 = (v11303 - v11115)
  t2916 = extract<31:24>(v11115)
  t2917 = extract<23:16>(v11115)
  t2918 = extract<15:8>(v11115)
  t2919 = extract<7:0>(v11115)
  t2920 = extract<31:0>((v11212 + (v11313 * 0x2)))
  t2921 = (v11330 & v7583)
  t2922 = extract<31:24>(v11333)
  t2923 = extract<23:16>(v11333)
  t2924 = extract<15:8>(v11333)
  t2925 = (v8269 + v10625)
  t2926 = (v11384 + v10662)
  t2927 = (v10662 - v10684)
  t2928 = (v11402 + v10625)
  t2929 = (v10467 >> 0x12)
  t2930 = extract<31:0>((v11430 + v11414))
  t2931 = (v11432 - v11250)
  t2932 = (v11437 + v11262)
  t2933 = (v11448 - v10778)
  t2934 = (v11459 - v11468)
  t2935 = (v11471 - v10919)
  t2936 = (v11480 + v11489)
  t2937 = (v11492 - v11501)
  t2938 = (v11504 - v11115)
  t2939 = (v11513 - v11522)
  t2940 = (v11525 - v11333)
  t2941 = extract<31:0>((v11423 + (v11537 * 0x2)))
  t2942 = (v11393 - v10684)
  t2943 = (v11555 + extract<31:0>(v11430))
  t2944 = (v11564 - v11250)
  t2945 = (v11573 + v11262)
  t2946 = (v11582 - v10778)
  t2947 = (v11593 - v11468)
  t2948 = (v11602 - v10919)
  t2949 = (v11613 + v11489)
  t2950 = (v11622 - v11501)
  t2951 = (v11631 - v11115)
  t2952 = (v11642 + v11651)
  t2953 = (v11654 - v11522)
  t2954 = (v11663 - v11333)
  t2955 = (v11683 - v10512)
  t2956 = (v11413 + extract<31:0>(v11430))
  t2957 = (v11710 - v11250)
  t2958 = (v11719 + v11262)
  t2959 = (v11728 - v10778)
  t2960 = (v11737 - extract<31:0>(v10832))
  t2961 = (v11746 - v10919)
  t2962 = (v11755 + extract<31:0>(v10954))
  t2963 = (v11764 - extract<31:0>(v10978))
  t2964 = (v11773 - v11115)
  t2965 = (v11782 + v11651)
  t2966 = (v11791 - v11522)
  t2967 = (v11800 - v11333)
  t2968 = extract<31:0>(v11694)
  t2969 = (v10512 >> 0x12)
  t2970 = extract<31:0>((v11838 + (v11845 * 0x2)))
  t2971 = (v11853 & v8309)
  t2972 = (v10533 >> 0x12)
  t2973 = (v11683 - v10533)
  t2974 = (extract<31:0>(v11884) - v11856)
  t2975 = extract<31:0>((v11869 + (v11893 * 0x2)))
  t2976 = (v11901 & 0x11c0)
  t2977 = (v10217 & 0x7ffff)
  t2978 = (v11918 - v10560)
  t2979 = (extract<31:0>(v11943) | v11906)
  t2980 = (v10560 - v10533)
  t2981 = (extract<31:0>(v11963) - v11945)
  t2982 = (v11971 << 0x13)
  t2983 = (v11980 | v11918)
  t2984 = (v11988 + 0x47000000)
  t2985 = extract<31:0>((v12010 + v12017))
  t2986 = (v9771 & v12009)
  t2987 = (v12022 + v12022)
  t2988 = (v12019 - v12030)
  t2989 = (v12009 >> 0x12)
  t2990 = (v12052 & v11901)
  t2991 = (v12019 & 0x7ffff)
  t2992 = (v12041 & 0x7ffff)
  t2993 = (v12041 & 0x28c80)
  t2994 = (v12092 + v12092)
  t2995 = (0x28c80 + v12041)
  t2996 = (v12109 & 0x7ffff)
  t2997 = -(v12100)
  t2998 = (v12009 >> 0x13)
  t2999 = (v12070 - v12080)
  t3000 = (v12070 - v10533)
  t3001 = extract<31:0>((0x28c80 + (v12042 + v12131)))
  t3002 = (extract<31:0>(v12174) - extract<31:0>(v12155))
  t3003 = (v12182 & 0x8e0)
  t3004 = (v12171 & 0x7ffff)
  t3005 = (v12201 - v12120)
  t3006 = (v12120 - 0x28c80)
  t3007 = extract<31:0>((v12224 + (v12194 * 0x2)))
  t3008 = (extract<31:0>(v12234) - v12242)
  t3009 = (v12245 << 0x13)
  t3010 = (0x47000000 + v12254)
  t3011 = (v12254 + v12201)
  t3012 = (v12271 + 0x47000000)
  t3013 = (v12280 & 0xfffff)
  t3014 = (v12262 >> 0x14)
  t3015 = extract<31:0>((v12317 + v12325))
  t3016 = (v12327 << 0xd)
  t3017 = (v12332 & v12327)
  t3018 = (v12342 + v12342)
  t3019 = extract<31:0>(v12317)
  t3020 = (v12359 - v12350)
  t3021 = (v12327 & 0x7ffff)
  t3022 = (v12327 >> 0x5)
  t3023 = (v12381 & 0x1fff)
  t3024 = (v12373 >> 0x12)
  t3025 = (v12373 - 0x13405)
  t3026 = (v12332 & 0x3fe000)
  t3027 = (v12440 + v12362)
  t3028 = extract<31:0>((v12402 + (v12428 * 0x2)))
  t3029 = (v12457 + 0x3182)
  t3030 = (v12462 << 0xd)
  t3031 = (v12473 | v12391)
  t3032 = (v12462 & v12391)
  t3033 = (extract<31:0>(v12317) + v12332)
  t3034 = (v12497 + 0x13405)
  t3035 = (v12332 & 0x7e000)
  t3036 = extract<31:0>((v12449 + v12426))
  t3037 = (v12525 & 0x7ffff)
  t3038 = (v12530 >> 0x11)
  t3039 = (v12481 >> 0x1)
  t3040 = (v12506 & 0x7ffff)
  t3041 = (v12556 - v12530)
  t3042 = (v12556 - v12517)
  t3043 = (extract<31:0>(v12588) - extract<31:0>(v12572))
  t3044 = extract<31:0>((v12541 + (v12597 * 0x4)))
  t3045 = (v12605 + 0x6304)
  t3046 = (v12610 & 0x7fff)
  t3047 = (v12525 & v12621)
  t3048 = (v12629 + v12629)
  t3049 = extract<31:0>((v12622 + v12449))
  t3050 = (v12646 + 0x13405)
  t3051 = (v12649 - v12637)
  t3052 = (v12660 & 0x7ffff)
  t3053 = (v12660 & 0x1ff)
  t3054 = (v12683 << 0x5)
  t3055 = (v12660 << 0x5)
  t3056 = (v12701 & 0x3c000)
  t3057 = (v12711 | v12691)
  t3058 = (v12721 & v12660)
  t3059 = (v12731 + v12731)
  t3060 = (v12660 >> 0xd)
  t3061 = (v12750 & 0x1f)
  t3062 = (v12671 >> 0x12)
  t3063 = (v12649 & 0x7ffff)
  t3064 = (v12776 - v12621)
  t3065 = (v12776 - v12671)
  t3066 = extract<31:0>((v12769 + (v12808 * 0x2)))
  t3067 = (v12816 + 0x3182)
  t3068 = (v12819 & 0x1ff)
  t3069 = (v12830 << 0x5)
  t3070 = (v12721 - v12691)
  t3071 = ((v12838 + v12758) + zext<?>(v12848))
  t3072 = (extract<31:0>(v12808) + 0x18c1)
  t3073 = (v12865 << 0x6)
  t3074 = (v12876 & 0x3c000)
  t3075 = (v12884 + v12854)
  t3076 = (v12892 << 0x12)
  t3077 = (v12903 | v12721)
  t3078 = (v12911 + v12660)
  t3079 = (v12919 - v12739)
  t3080 = (v12892 & v12819)
  t3081 = (v12930 & 0x7ffff)
  t3082 = (v12892 >> 0x1)
  t3083 = (v12919 & 0x7ffff)
  t3084 = (v12967 - v12951)
  t3085 = (v12967 - v12671)
  t3086 = (extract<31:0>(v13001) - extract<31:0>(v12985))
  t3087 = (v13009 << 0x13)
  t3088 = (v12951 | v13018)
  t3089 = (v13026 & 0xfffff)
  t3090 = (v13018 >> 0x14)
  t3091 = (extract<31:0>(v13062) + 0x438a9)
  t3092 = (v13081 & 0x7ffff)
  t3093 = (v13092 - 0x438a9)
  t3094 = (extract<31:0>(v13108) + 0xd9c)
  t3095 = (v13118 & 0x1fe0)
  t3096 = (v13131 >> 0x5)
  t3097 = extract<31:0>((0x1 + v13140))
  t3098 = (v13118 & 0xffff)
  t3099 = (v13181 >> 0xa)
  t3100 = ((extract<7:0>((0x1 + v13140)) & 0x1f) - 0x1)
  t3101 = ((extract<7:0>((0x1 + v13140)) & 0x1f) - ((extract<7:0>((0x1 + v13140)) - (0x2 * (extract<7:0>(v13139) & 0x1))) & 0x1f))
  t3102 = (v13081 >> 0x8)
  t3103 = (v13315 & 0x700)
  t3104 = (v13323 | v13139)
  t3105 = (v13118 << 0xb)
  t3106 = (v13339 | v13331)
  t3107 = (v13081 << 0x8)
  t3108 = (v13372 & 0x7ff0000)
  t3109 = extract<31:0>((0x2 + v13392))
  t3110 = (((extract<7:0>(v13081) >> 0x5) + 0x1) - 0x1f)
  t3111 = (((extract<7:0>(v13081) >> 0x5) + 0x1) - extract<7:0>((0x2 + v13392)))
  t3112 = (v13347 & 0xffff)
  t3113 = extract<31:0>((v13383 + v13450))
  t3114 = (v13460 + 0x1)
  t3115 = (v13457 & 0x1)
  t3116 = (v13473 + v13473)
  t3117 = (v13463 - v13481)
  t3118 = (v13081 >> 0xb)
  t3119 = (v13081 << 0x5)
  t3120 = (v13503 & 0x1f)
  t3121 = (v13521 | v13513)
  t3122 = (v13463 & 0x7ffff)
  t3123 = (v13537 - 0x1)
  t3124 = (v13492 & 0x7ffff)
  t3125 = (v13537 - v13563)
  t3126 = (extract<31:0>(v13579) << 0x13)
  t3127 = (v13587 | v13563)
  t3128 = (v13595 >> (zext<32>((((((v13415 == 0) ? 0x1 : 0x0) - zext<?>(v13421)) << 0x5) | extract<7:0>((0x2 + v13392)))) & 0x1f))
  t3129 = extract<31:0>((v13604 + v13458))
  t3130 = (v13457 & v13603)
  t3131 = (v13614 + v13614)
  t3132 = (v13611 - v13622)
  t3133 = (v13081 >> 0xa)
  t3134 = (v13081 << 0x6)
  t3135 = (v13644 & 0x3f)
  t3136 = (v13660 | v13652)
  t3137 = (v13603 >> 0x12)
  t3138 = (v13680 & v13668)
  t3139 = (v13603 & 0x7ffff)
  t3140 = (v13611 & 0x7ffff)
  t3141 = (v13633 & 0x7ffff)
  t3142 = (v13633 & 0x1)
  t3143 = (v13728 + v13728)
  t3144 = extract<31:0>((0x1 + v13634))
  t3145 = (v13745 & 0x7ffff)
  t3146 = -(v13736)
  t3147 = (v13603 >> 0x13)
  t3148 = (v13698 - v13706)
  t3149 = (v13716 - v13706)
  t3150 = extract<31:0>((0x1 + (v13634 + v13757)))
  t3151 = (v13805 & 0x7ffff)
  t3152 = (v13748 - v13810)
  t3153 = (v13765 + v13529)
  t3154 = (v13748 - 0x1)
  t3155 = (extract<31:0>(v13851) - extract<31:0>(v13826))
  t3156 = (v13859 << 0x13)
  t3157 = (v13810 | v13868)
  t3158 = (v13868 >> 0x14)
  t3159 = (v13876 & 0xfffff)
  t3160 = extract<31:0>((v13910 + v13918))
  t3161 = (v13920 << 0xd)
  t3162 = (v13925 & v13920)
  t3163 = (v13935 + v13935)
  t3164 = extract<31:0>(v13910)
  t3165 = (v13952 - v13943)
  t3166 = (v13920 >> 0x5)
  t3167 = (v13966 & 0x1fff)
  t3168 = (v13920 & 0x7ffff)
  t3169 = (v13984 >> 0x12)
  t3170 = (v13984 - 0x13405)
  t3171 = extract<31:0>((v13995 + (v14019 * 0x2)))
  t3172 = (v14027 + 0x3182)
  t3173 = extract<31:0>((v13910 + v13926))
  t3174 = (v14041 + 0x13405)
  t3175 = (0x3fe000 & v13925)
  t3176 = (v14055 + v13955)
  t3177 = (v14032 << 0xd)
  t3178 = (v14074 | v13976)
  t3179 = (v14032 & v13976)
  t3180 = (0x13405 + v14063)
  t3181 = (v14100 & 0x7ffff)
  t3182 = (v14111 >> 0x11)
  t3183 = (v14082 >> 0x1)
  t3184 = (v14044 & 0x7ffff)
  t3185 = (v14137 - v14111)
  t3186 = (v14137 - v13984)
  t3187 = (extract<31:0>(v14169) - extract<31:0>(v14153))
  t3188 = extract<31:0>((v14122 + (v14178 * 0x4)))
  t3189 = (v14186 + 0x6304)
  t3190 = (v14191 & 0x7fff)
  t3191 = (v14100 & v14202)
  t3192 = (v14210 + v14210)
  t3193 = extract<31:0>((v14203 + v14064))
  t3194 = (v14227 + 0x13405)
  t3195 = (v14230 - v14218)
  t3196 = (v14241 & 0x7ffff)
  t3197 = (v14241 & 0x1ff)
  t3198 = (v14262 << 0x5)
  t3199 = (v14241 << 0x5)
  t3200 = (v14280 & 0x3c000)
  t3201 = (v14290 | v14270)
  t3202 = (v14298 & v14241)
  t3203 = (v14308 + v14308)
  t3204 = (v14241 >> 0xd)
  t3205 = (v14327 & 0x1f)
  t3206 = (v14252 >> 0x12)
  t3207 = (v14230 & 0x7ffff)
  t3208 = (v14353 - v14202)
  t3209 = (v14353 - v14252)
  t3210 = extract<31:0>((v14346 + (v14385 * 0x2)))
  t3211 = (v14393 + 0x3182)
  t3212 = (0x1ff & v14396)
  t3213 = (v14405 << 0x5)
  t3214 = (v14298 - v14270)
  t3215 = ((v14413 + v14335) + zext<?>(v14423))
  t3216 = (extract<31:0>(v14385) + 0x18c1)
  t3217 = (v14440 << 0x6)
  t3218 = (v14451 & 0x3c000)
  t3219 = (v14459 + v14429)
  t3220 = (v14467 << 0x12)
  t3221 = (v14478 | v14298)
  t3222 = (v14486 + v14241)
  t3223 = (v14494 - v14316)
  t3224 = (v14467 & v14396)
  t3225 = (v14505 & 0x7ffff)
  t3226 = (v14467 >> 0x1)
  t3227 = (v14494 & 0x7ffff)
  t3228 = (v14540 - v14524)
  t3229 = (v14540 - v14252)
  t3230 = (extract<31:0>(v14572) - extract<31:0>(v14556))
  t3231 = (v14580 << 0x13)
  t3232 = (v14524 | v14589)
  t3233 = (v14597 & 0xfffff)
  t3234 = (v14589 >> 0x14)
  t3235 = extract<31:0>(v14633)
  t3236 = (v14641 & 0x7ffff)
  t3237 = (0x438a9 + extract<31:0>(v14633))
  t3238 = (v14654 & 0x7ffff)
  t3239 = (v14667 >> 0x10)
  t3240 = (v14667 - v14644)
  t3241 = (extract<31:0>(v14706) + 0xd9c)
  t3242 = extract<31:0>((v14717 * 0x8))
  t3243 = (v14725 + v14677)
  t3244 = extract<31:0>((v14731 + v14741))
  t3245 = extract<31:0>(v14753)
  t3246 = (0x1fe0 & v14716)
  t3247 = ((extract<7:0>((v14731 + v14741)) & 0x1f) - (extract<7:0>(v14730) & 0x1f))
  t3248 = ((extract<7:0>((v14731 + v14741)) & 0x1f) - ((extract<7:0>((v14731 + v14741)) - (0x2 * (extract<7:0>(v14730) & extract<7:0>(v14741)))) & 0x1f))
  t3249 = (v14801 >> 0x5)
  t3250 = (v14677 << 0x8)
  t3251 = (v14934 | v14926)
  t3252 = (v14716 << 0xb)
  t3253 = (v14950 | v14942)
  t3254 = (v14654 << 0x8)
  t3255 = (v14968 & 0x7ff0000)
  t3256 = (v14958 & 0xffff)
  t3257 = (v14988 | v14978)
  t3258 = extract<63:56>(v14997)
  t3259 = extract<55:48>(v14997)
  t3260 = extract<47:40>(v14997)
  t3261 = extract<39:32>(v14997)
  t3262 = extract<31:24>(v14996)
  t3263 = extract<23:16>(v14996)
  t3264 = extract<15:8>(v14996)
  t3265 = (0xff & extract<31:0>(v14826))
  t3266 = extract<63:56>(v15018)
  t3267 = extract<55:48>(v15018)
  t3268 = extract<47:40>(v15018)
  t3269 = extract<39:32>(v15018)
  t3270 = extract<31:24>(v15017)
  t3271 = extract<23:16>(v15017)
  t3272 = extract<15:8>(v15017)
  t3273 = (v14926 & v15017)
  t3274 = (v15038 + v15038)
  t3275 = extract<31:0>((v14997 + v15018))
  t3276 = (v15057 - v15046)
  t3277 = extract<31:24>(v14654)
  t3278 = extract<23:16>(v14654)
  t3279 = extract<15:8>(v14654)
  t3280 = (v14654 >> 0xb)
  t3281 = (v14654 << 0x5)
  t3282 = (v15082 & 0x1f)
  t3283 = (v15098 | v15090)
  t3284 = (v14996 & 0x7ffff)
  t3285 = (v15057 & 0x7ffff)
  t3286 = (v15141 - v15133)
  t3287 = (v15062 & 0x7ffff)
  t3288 = (v15141 - v15165)
  t3289 = (extract<31:0>(v15181) << 0x13)
  t3290 = (v15200 | v15165)
  t3291 = (v15390 - v15397)
  t3292 = extract<63:56>(v15537)
  t3293 = extract<55:48>(v15537)
  t3294 = extract<47:40>(v15537)
  t3295 = extract<39:32>(v15537)
  t3296 = extract<31:24>(v15537)
  t3297 = extract<23:16>(v15537)
  t3298 = extract<15:8>(v15537)
  t3299 = extract<31:24>(v15208)
  t3300 = extract<23:16>(v15208)
  t3301 = extract<15:8>(v15208)
  t3302 = extract<63:56>(v15632)
  t3303 = extract<55:48>(v15632)
  t3304 = extract<47:40>(v15632)
  t3305 = extract<39:32>(v15632)
  t3306 = extract<31:24>(v15632)
  t3307 = extract<23:16>(v15632)
  t3308 = extract<15:8>(v15632)
  t3309 = ((((v15637 == 0) ? 0x1 : 0x0) | ((v15542 == 0) ? 0x1 : 0x0)) | (v3351 | ((v15412 == 0) ? 0x1 : 0x0)))
  t3310 = zext<?>(v15783)
  t3311 = (v15784 & 0x1)
  t3312 = extract<63:56>(v15788)
  t3313 = extract<55:48>(v15788)
  t3314 = extract<47:40>(v15788)
  t3315 = extract<39:32>(v15788)
  t3316 = extract<31:24>(v15787)
  t3317 = extract<23:16>(v15787)
  t3318 = extract<15:8>(v15787)
  t3319 = extract<63:56>(v15836)
  t3320 = extract<55:48>(v15836)
  t3321 = extract<47:40>(v15836)
  t3322 = extract<39:32>(v15836)
  t3323 = extract<31:24>(v15836)
  t3324 = extract<23:16>(v15836)
  t3325 = extract<15:8>(v15836)
  t3326 = extract<63:56>(v15877)
  t3327 = extract<55:48>(v15877)
  t3328 = extract<47:40>(v15877)
  t3329 = extract<39:32>(v15877)
  t3330 = extract<31:24>(v15877)
  t3331 = extract<23:16>(v15877)
  t3332 = extract<15:8>(v15877)
  t3333 = extract<63:56>(v16713)
  t3334 = extract<55:48>(v16713)
  t3335 = extract<47:40>(v16713)
  t3336 = extract<39:32>(v16713)
  t3337 = extract<31:24>(v16713)
  t3338 = extract<23:16>(v16713)
  t3339 = extract<15:8>(v16713)
  t3340 = extract<63:56>(v16840)
  t3341 = extract<55:48>(v16840)
  t3342 = extract<47:40>(v16840)
  t3343 = extract<39:32>(v16840)
  t3344 = extract<31:24>(v16840)
  t3345 = extract<23:16>(v16840)
  t3346 = extract<15:8>(v16840)
  t3347 = (extract<31:0>(v16887) & extract<31:0>(v16885))
  t3348 = extract<63:56>(v16890)
  t3349 = extract<55:48>(v16890)
  t3350 = extract<47:40>(v16890)
  t3351 = extract<39:32>(v16890)
  t3352 = extract<31:24>(v16889)
  t3353 = extract<23:16>(v16889)
  t3354 = extract<15:8>(v16889)
  t3355 = extract<31:0>(v16934)
  t3356 = extract<63:56>(v16910)
  t3357 = extract<55:48>(v16910)
  t3358 = extract<47:40>(v16910)
  t3359 = extract<39:32>(v16910)
  t3360 = extract<31:24>(v16910)
  t3361 = extract<23:16>(v16910)
  t3362 = extract<15:8>(v16910)
  t3363 = extract<31:0>(v17213)
  t3364 = extract<63:56>(v17434)
  t3365 = extract<55:48>(v17434)
  t3366 = extract<47:40>(v17434)
  t3367 = extract<39:32>(v17434)
  t3368 = extract<31:24>(v17434)
  t3369 = extract<23:16>(v17434)
  t3370 = extract<15:8>(v17434)
  t3371 = (v7350 & 0x3fffff)
  t3372 = (v7417 & 0x3fffff)
  t3373 = (v6133 >> 0x16)
  t3374 = (v7329 - v17810)
  t3375 = (v17830 + extract<31:0>(v17853))
  t3376 = (v17810 - v17820)
  t3377 = (v17855 - zext<?>(v17866))
  t3378 = (extract<31:0>(v17915) & extract<31:0>(v17853))
  t3379 = (v17855 - v17876)
  t3380 = extract<63:56>(v17935)
  t3381 = extract<55:48>(v17935)
  t3382 = extract<47:40>(v17935)
  t3383 = extract<39:32>(v17935)
  t3384 = extract<31:24>(v17935)
  t3385 = extract<23:16>(v17935)
  t3386 = extract<15:8>(v17935)
  t3387 = extract<63:56>(v17088)
  t3388 = extract<55:48>(v17088)
  t3389 = extract<47:40>(v17088)
  t3390 = extract<39:32>(v17088)
  t3391 = extract<31:24>(v17088)
  t3392 = extract<23:16>(v17088)
  t3393 = extract<15:8>(v17088)
  t3394 = extract<63:56>(v17166)
  t3395 = extract<55:48>(v17166)
  t3396 = extract<47:40>(v17166)
  t3397 = extract<39:32>(v17166)
  t3398 = extract<31:24>(v17166)
  t3399 = extract<23:16>(v17166)
  t3400 = extract<15:8>(v17166)
  t3401 = extract<63:56>(v17334)
  t3402 = extract<55:48>(v17334)
  t3403 = extract<47:40>(v17334)
  t3404 = extract<39:32>(v17334)
  t3405 = extract<31:24>(v17334)
  t3406 = extract<23:16>(v17334)
  t3407 = extract<15:8>(v17334)
  t3408 = extract<63:56>(v17981)
  t3409 = extract<55:48>(v17981)
  t3410 = extract<47:40>(v17981)
  t3411 = extract<39:32>(v17981)
  t3412 = extract<31:24>(v17981)
  t3413 = extract<23:16>(v17981)
  t3414 = extract<15:8>(v17981)
  t3415 = extract<63:56>(v17506)
  t3416 = extract<55:48>(v17506)
  t3417 = extract<47:40>(v17506)
  t3418 = extract<39:32>(v17506)
  t3419 = extract<31:24>(v17506)
  t3420 = extract<23:16>(v17506)
  t3421 = extract<15:8>(v17506)
  t3422 = extract<63:56>(v17524)
  t3423 = extract<55:48>(v17524)
  t3424 = extract<47:40>(v17524)
  t3425 = extract<39:32>(v17524)
  t3426 = extract<31:24>(v17524)
  t3427 = extract<23:16>(v17524)
  t3428 = extract<15:8>(v17524)
  t3429 = extract<63:56>(v17689)
  t3430 = extract<55:48>(v17689)
  t3431 = extract<47:40>(v17689)
  t3432 = extract<39:32>(v17689)
  t3433 = extract<31:24>(v17689)
  t3434 = extract<23:16>(v17689)
  t3435 = extract<15:8>(v17689)
  t3436 = (v17917 - zext<?>(v17927))
  t3437 = (v14654 << 0x18)
  t3438 = (v14996 & 0xffffff)
  t3439 = (v18198 | v18188)
  t3440 = zext<?>(v5590)
  t3441 = (v18206 & v15017)
  t3442 = (v18219 + v18219)
  t3443 = (v18215 - v18217)
  t3444 = extract<63:56>(v17798)
  t3445 = extract<55:48>(v17798)
  t3446 = extract<47:40>(v17798)
  t3447 = extract<39:32>(v17798)
  t3448 = extract<31:24>(v17798)
  t3449 = extract<23:16>(v17798)
  t3450 = extract<15:8>(v17798)
  t3451 = (v18217 - v18240)
  t3452 = (extract<31:0>(v18263) - zext<?>(v18278))
  t3453 = extract<63:56>(v18372)
  t3454 = extract<55:48>(v18372)
  t3455 = extract<47:40>(v18372)
  t3456 = extract<39:32>(v18372)
  t3457 = extract<31:24>(v18372)
  t3458 = extract<23:16>(v18372)
  t3459 = extract<15:8>(v18372)
  t3460 = extract<63:56>(v18491)
  t3461 = extract<55:48>(v18491)
  t3462 = extract<47:40>(v18491)
  t3463 = extract<39:32>(v18491)
  t3464 = extract<31:24>(v18491)
  t3465 = extract<23:16>(v18491)
  t3466 = extract<15:8>(v18491)
  t3467 = extract<63:56>(v18664)
  t3468 = extract<55:48>(v18664)
  t3469 = extract<47:40>(v18664)
  t3470 = extract<39:32>(v18664)
  t3471 = extract<31:24>(v18664)
  t3472 = extract<23:16>(v18664)
  t3473 = extract<15:8>(v18664)
  t3474 = extract<63:56>(v18863)
  t3475 = extract<55:48>(v18863)
  t3476 = extract<47:40>(v18863)
  t3477 = extract<39:32>(v18863)
  t3478 = extract<31:24>(v18863)
  t3479 = extract<23:16>(v18863)
  t3480 = extract<15:8>(v18863)
  t3481 = extract<63:56>(v18884)
  t3482 = extract<55:48>(v18884)
  t3483 = extract<47:40>(v18884)
  t3484 = extract<39:32>(v18884)
  t3485 = extract<31:24>(v18884)
  t3486 = extract<23:16>(v18884)
  t3487 = extract<15:8>(v18884)
  t3488 = extract<63:56>(v19072)
  t3489 = extract<55:48>(v19072)
  t3490 = extract<47:40>(v19072)
  t3491 = extract<39:32>(v19072)
  t3492 = extract<31:24>(v19072)
  t3493 = extract<23:16>(v19072)
  t3494 = extract<15:8>(v19072)
  t3495 = extract<63:56>(v19099)
  t3496 = extract<55:48>(v19099)
  t3497 = extract<47:40>(v19099)
  t3498 = extract<39:32>(v19099)
  t3499 = extract<31:24>(v19099)
  t3500 = extract<23:16>(v19099)
  t3501 = extract<15:8>(v19099)
  t3502 = extract<63:56>(v19112)
  t3503 = extract<55:48>(v19112)
  t3504 = extract<47:40>(v19112)
  t3505 = extract<39:32>(v19112)
  t3506 = extract<31:24>(v19112)
  t3507 = extract<23:16>(v19112)
  t3508 = extract<15:8>(v19112)
  t3509 = extract<63:56>(v19125)
  t3510 = extract<55:48>(v19125)
  t3511 = extract<47:40>(v19125)
  t3512 = extract<39:32>(v19125)
  t3513 = extract<31:24>(v19125)
  t3514 = extract<23:16>(v19125)
  t3515 = extract<15:8>(v19125)
  t3516 = (v19142 - v19144)
  t3517 = extract<63:56>(v19227)
  t3518 = extract<55:48>(v19227)
  t3519 = extract<47:40>(v19227)
  t3520 = extract<39:32>(v19227)
  t3521 = extract<31:24>(v19227)
  t3522 = extract<23:16>(v19227)
  t3523 = extract<15:8>(v19227)
  t3524 = extract<63:56>(v19242)
  t3525 = extract<55:48>(v19242)
  t3526 = extract<47:40>(v19242)
  t3527 = extract<39:32>(v19242)
  t3528 = extract<31:24>(v19242)
  t3529 = extract<23:16>(v19242)
  t3530 = extract<15:8>(v19242)
  t3531 = extract<63:56>(v19268)
  t3532 = extract<55:48>(v19268)
  t3533 = extract<47:40>(v19268)
  t3534 = extract<39:32>(v19268)
  t3535 = extract<31:24>(v19268)
  t3536 = extract<23:16>(v19268)
  t3537 = extract<15:8>(v19268)
  t3538 = extract<31:0>(v17689)
  t3539 = extract<63:56>(v19295)
  t3540 = extract<55:48>(v19295)
  t3541 = extract<47:40>(v19295)
  t3542 = extract<39:32>(v19295)
  t3543 = extract<63:56>(v19323)
  t3544 = extract<55:48>(v19323)
  t3545 = extract<47:40>(v19323)
  t3546 = extract<39:32>(v19323)
  t3547 = extract<31:24>(v19323)
  t3548 = extract<23:16>(v19323)
  t3549 = extract<15:8>(v19323)
  t3550 = extract<63:56>(v19336)
  t3551 = extract<55:48>(v19336)
  t3552 = extract<47:40>(v19336)
  t3553 = extract<39:32>(v19336)
  t3554 = extract<31:24>(v19336)
  t3555 = extract<23:16>(v19336)
  t3556 = extract<15:8>(v19336)
  t3557 = extract<63:56>(v19349)
  t3558 = extract<55:48>(v19349)
  t3559 = extract<47:40>(v19349)
  t3560 = extract<39:32>(v19349)
  t3561 = extract<31:24>(v19349)
  t3562 = extract<23:16>(v19349)
  t3563 = extract<15:8>(v19349)
  t3564 = extract<63:56>(v19362)
  t3565 = extract<55:48>(v19362)
  t3566 = extract<47:40>(v19362)
  t3567 = extract<39:32>(v19362)
  t3568 = extract<31:24>(v19362)
  t3569 = extract<23:16>(v19362)
  t3570 = extract<15:8>(v19362)
  t3571 = extract<63:56>(v19217)
  t3572 = extract<55:48>(v19217)
  t3573 = extract<47:40>(v19217)
  t3574 = extract<39:32>(v19217)
  t3575 = extract<31:24>(v19217)
  t3576 = extract<23:16>(v19217)
  t3577 = extract<15:8>(v19217)
  t3578 = extract<63:56>(v19538)
  t3579 = extract<55:48>(v19538)
  t3580 = extract<47:40>(v19538)
  t3581 = extract<39:32>(v19538)
  t3582 = extract<31:24>(v19538)
  t3583 = extract<23:16>(v19538)
  t3584 = extract<15:8>(v19538)
  t3585 = extract<63:56>(v19558)
  t3586 = extract<55:48>(v19558)
  t3587 = extract<47:40>(v19558)
  t3588 = extract<39:32>(v19558)
  t3589 = extract<31:24>(v19558)
  t3590 = extract<23:16>(v19558)
  t3591 = extract<15:8>(v19558)
  t3592 = extract<63:56>(v19579)
  t3593 = extract<55:48>(v19579)
  t3594 = extract<47:40>(v19579)
  t3595 = extract<39:32>(v19579)
  t3596 = extract<31:24>(v19579)
  t3597 = extract<23:16>(v19579)
  t3598 = extract<15:8>(v19579)
  t3599 = (v19611 - v19598)
  t3600 = (extract<31:0>(v19602) + zext<?>(v19620))
  t3601 = extract<63:56>(v19142)
  t3602 = extract<55:48>(v19142)
  t3603 = extract<47:40>(v19142)
  t3604 = extract<39:32>(v19142)
  t3605 = extract<31:24>(v19142)
  t3606 = extract<23:16>(v19142)
  t3607 = extract<15:8>(v19142)
  t3608 = extract<63:56>(v19642)
  t3609 = extract<55:48>(v19642)
  t3610 = extract<47:40>(v19642)
  t3611 = extract<39:32>(v19642)
  t3612 = extract<31:24>(v19642)
  t3613 = extract<23:16>(v19642)
  t3614 = extract<15:8>(v19642)
  t3615 = extract<63:56>(v19783)
  t3616 = extract<55:48>(v19783)
  t3617 = extract<47:40>(v19783)
  t3618 = extract<39:32>(v19783)
  t3619 = extract<31:24>(v19783)
  t3620 = extract<23:16>(v19783)
  t3621 = extract<15:8>(v19783)
  t3622 = extract<31:0>(v19138)
  t3623 = extract<63:56>(v20220)
  t3624 = extract<55:48>(v20220)
  t3625 = extract<47:40>(v20220)
  t3626 = extract<39:32>(v20220)
  t3627 = extract<31:24>(v19138)
  t3628 = extract<23:16>(v19138)
  t3629 = extract<15:8>(v19138)
  t3630 = (v20497 >> 0x1e)
  t3631 = (v20508 >> 0xf)
  t3632 = extract<63:56>(v19138)
  t3633 = extract<55:48>(v19138)
  t3634 = extract<47:40>(v19138)
  t3635 = extract<39:32>(v19138)
  t3636 = ~(v20519)
  t3637 = (v20535 & 0x7fff)
  t3638 = (extract<15:0>(v20540) - 0x1)
  t3639 = (extract<31:0>(v20556) & 0x7fff)
  t3640 = extract<31:0>(v20522)
  t3641 = (v20619 >> 0x1f)
  t3642 = (((extract<7:0>(v20622) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0))) & extract<7:0>(v20622)) ^ (((((extract<7:0>(v20622) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v20622)) ^ (((((((v20579 == 1) ? 0x1 : 0x0) | ((v20570 == 0) ? 0x1 : 0x0)) + extract<7:0>(v20500)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v20493 == 0) ? 0x1 : 0x0)))
  t3643 = zext<?>(v20690)
  t3644 = extract<63:56>(v20692)
  t3645 = extract<55:48>(v20692)
  t3646 = extract<47:40>(v20692)
  t3647 = extract<39:32>(v20692)
  t3648 = extract<31:24>(v20691)
  t3649 = extract<23:16>(v20691)
  t3650 = extract<15:8>(v20691)
  t3651 = extract<63:56>(v20705)
  t3652 = extract<55:48>(v20705)
  t3653 = extract<47:40>(v20705)
  t3654 = extract<39:32>(v20705)
  t3655 = extract<31:24>(v20705)
  t3656 = extract<23:16>(v20705)
  t3657 = extract<15:8>(v20705)
  t3658 = extract<63:56>(v20788)
  t3659 = extract<55:48>(v20788)
  t3660 = extract<47:40>(v20788)
  t3661 = extract<39:32>(v20788)
  t3662 = extract<31:24>(v20788)
  t3663 = extract<23:16>(v20788)
  t3664 = extract<15:8>(v20788)
  t3665 = extract<31:0>(v20811)
  t3666 = extract<31:0>((0x2 + v20821))
  t3667 = (((extract<7:0>(v20811) & 0x7) + 0x1) - 0x1f)
  t3668 = (((extract<7:0>(v20811) & 0x7) + 0x1) - extract<7:0>((0x2 + v20821)))
  t3669 = extract<31:0>(v20807)
  t3670 = (v20878 >> (zext<32>((((((v20844 == 0) ? 0x1 : 0x0) - zext<?>(v20850)) << 0x5) | extract<7:0>((0x2 + v20821)))) & 0x1f))
  t3671 = (v20883 & extract<31:0>(v20881))
  t3672 = extract<31:0>((v20884 + v20881))
  t3673 = (v20901 - v20893)
  t3674 = (v20908 - v20893)
  t3675 = (v20883 & 0x7fff)
  t3676 = (v20901 & 0x7fff)
  t3677 = (v20917 & 0x7fff)
  t3678 = extract<31:0>(v20904)
  t3679 = (v20956 >> 0xf)
  t3680 = (v20883 >> 0xf)
  t3681 = (v20971 & 0x7fff)
  t3682 = (v20971 + v20961)
  t3683 = (v20893 >> 0xe)
  t3684 = (extract<15:0>(v20930) - extract<15:0>(v20938))
  t3685 = (extract<15:0>(v20946) - extract<15:0>(v20938))
  t3686 = (v20883 >> 0x1d)
  t3687 = (v20989 + extract<31:0>(v21021))
  t3688 = (v21057 & 0x7fff)
  t3689 = (v21057 - v20998)
  t3690 = (v21078 - extract<31:0>(v21038))
  t3691 = (v21087 & 0x7fff)
  t3692 = (v21087 << 0xf)
  t3693 = (v20946 | v21106)
  t3694 = extract<31:0>(v20959)
  t3695 = (v21122 >> 0x1e)
  t3696 = (v20883 >> 0x1e)
  t3697 = (extract<15:0>(v20981) - extract<15:0>(v21070))
  t3698 = (v20961 + extract<31:0>(v21021))
  t3699 = (v21151 & 0x7fff)
  t3700 = (extract<15:0>(v21098) - extract<15:0>(v21070))
  t3701 = (v20998 + extract<31:0>(v21038))
  t3702 = -(v21193)
  t3703 = (v21202 & 0x7fff)
  t3704 = (((extract<7:0>(v21133) + extract<7:0>(v21125)) + (((((~(v21015) & ~(v21019)) == 1) ? 0x1 : 0x0) & ((v21165 == 1) ? 0x1 : 0x0)) | (((~(v21143) & ~(v21147)) == 1) ? 0x1 : 0x0))) - ((((((~(v21032) & ~(v21036)) == 1) ? 0x1 : 0x0) & ((v21216 == 1) ? 0x1 : 0x0)) | (((~(v21185) & ~(v21189)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v21042) & extract<7:0>(v20811))))
  t3705 = zext<?>(v21266)
  t3706 = (v21267 << 0x1e)
  t3707 = (v21106 & 0x3ff80000)
  t3708 = (v21280 | v21270)
  t3709 = (v21288 >> 0x13)
  t3710 = (v21114 & 0x7ffff)
  t3711 = extract<31:0>(v21335)
  t3712 = (v21343 & 0x7fff)
  t3713 = (0x3405 + extract<31:0>(v21335))
  t3714 = (v21358 & 0x7fff)
  t3715 = (v21358 << 0xd)
  t3716 = extract<15:0>(v21358)
  t3717 = zext<?>(v21389)
  t3718 = (v21358 & v21381)
  t3719 = (v21390 >> 0x1)
  t3720 = (v21401 & 0x1fff)
  t3721 = (v21369 >> 0xe)
  t3722 = (v21431 >> 0xf)
  t3723 = (v21434 & 0x7fff)
  t3724 = (extract<15:0>(v21369) - extract<15:0>(v21348))
  t3725 = (v21423 << 0xd)
  t3726 = (v21470 | v21413)
  t3727 = (v21401 << 0xe)
  t3728 = (v21381 & 0x2000)
  t3729 = (v21496 | v21488)
  t3730 = extract<31:0>((v21460 + v21512))
  t3731 = (v21514 & 0x7fff)
  t3732 = (v21504 & 0x6000)
  t3733 = extract<31:0>((v21335 + v21505))
  t3734 = (v21537 + 0x3405)
  t3735 = (v21540 & 0x7fff)
  t3736 = (extract<15:0>(v21529) - extract<15:0>(v21549))
  t3737 = extract<31:0>((v21335 + (v21394 * 0x2)))
  t3738 = (v21572 + 0x3405)
  t3739 = (v21579 + v21504)
  t3740 = extract<31:0>((v21575 + v21460))
  t3741 = (v21597 & 0x7fff)
  t3742 = extract<31:24>(v21604)
  t3743 = extract<23:16>(v21604)
  t3744 = extract<15:8>(v21604)
  t3745 = (v21588 & 0x7fff)
  t3746 = extract<31:24>(v21621)
  t3747 = extract<23:16>(v21621)
  t3748 = extract<15:8>(v21621)
  t3749 = (extract<15:0>(v21621) - extract<15:0>(v21549))
  t3750 = (v21514 & 0x1fff)
  t3751 = (v21480 >> 0x1)
  t3752 = (extract<15:0>(v21480) - extract<15:0>(v21470))
  t3753 = (extract<15:0>(v21519) - extract<15:0>(v21444))
  t3754 = extract<31:0>((v21424 + (v21460 * 0x2)))
  t3755 = (v21712 + 0x1824)
  t3756 = extract<31:0>(v21681)
  t3757 = (v21724 << 0xd)
  t3758 = (v21727 | v21665)
  t3759 = (v21743 << 0xe)
  t3760 = (v21746 | v21480)
  t3761 = (v21754 & v21715)
  t3762 = (v21735 + v21597)
  t3763 = (v21519 >> 0xe)
  t3764 = extract<31:0>((v21704 + v21704))
  t3765 = (extract<31:0>(v21681) >> 0x1)
  t3766 = (v21735 & 0x7fff)
  t3767 = (v21762 + extract<31:0>(v21651))
  t3768 = (v21772 - v21835)
  t3769 = extract<63:56>(v21847)
  t3770 = extract<55:48>(v21847)
  t3771 = extract<47:40>(v21847)
  t3772 = extract<39:32>(v21847)
  t3773 = extract<31:24>(v21846)
  t3774 = extract<23:16>(v21846)
  t3775 = extract<15:8>(v21846)
  t3776 = -(v21835)
  t3777 = (v21846 + 0xc12)
  t3778 = (v21877 & 0x7fff)
  t3779 = (v21886 >> 0x2)
  t3780 = (v21807 >> 0x2)
  t3781 = (v21604 - 0x73ee)
  t3782 = (v21772 + 0xc12)
  t3783 = (v21933 & 0x7fff)
  t3784 = (extract<15:0>(v21827) - extract<15:0>(v21942))
  t3785 = (v21866 & 0x7fff)
  t3786 = (extract<15:0>(v21886) - extract<15:0>(v21942))
  t3787 = extract<63:56>(v21907)
  t3788 = extract<55:48>(v21907)
  t3789 = extract<47:40>(v21907)
  t3790 = extract<39:32>(v21907)
  t3791 = extract<31:24>(v21906)
  t3792 = extract<23:16>(v21906)
  t3793 = extract<15:8>(v21906)
  t3794 = extract<31:0>((0x3 + v22024))
  t3795 = extract<7:0>((0x3 + v22024))
  t3796 = zext<?>(v22046)
  t3797 = (v22047 << 0xd)
  t3798 = (v22052 | v21898)
  t3799 = (v22060 & v21588)
  t3800 = (v22060 + v21588)
  t3801 = (v22070 + v22070)
  t3802 = (v22080 - v22089)
  t3803 = (v21621 >> 0xe)
  t3804 = (v22046 >> 0x1)
  t3805 = zext<?>(v22126)
  t3806 = (v22127 & v22111)
  t3807 = extract<31:24>(v22130)
  t3808 = extract<23:16>(v22130)
  t3809 = extract<15:8>(v22130)
  t3810 = (v22060 & 0x7fff)
  t3811 = (v22100 & 0x7fff)
  t3812 = (v22100 & 0x7f)
  t3813 = (v22169 << 0x5)
  t3814 = (v22100 << 0x5)
  t3815 = (v22187 & 0x3000)
  t3816 = (v22197 | v22177)
  t3817 = (v22205 & v22100)
  t3818 = (v22215 + v22215)
  t3819 = (v22100 >> 0x9)
  t3820 = (v22234 & 0x1f)
  t3821 = (v22159 >> 0xe)
  t3822 = (v22080 & 0x7fff)
  t3823 = (extract<15:0>(v22149) - extract<15:0>(v22260))
  t3824 = (extract<15:0>(v22159) - extract<15:0>(v22260))
  t3825 = (v21846 + extract<31:0>(v22283))
  t3826 = extract<63:56>(v22305)
  t3827 = extract<55:48>(v22305)
  t3828 = extract<47:40>(v22305)
  t3829 = extract<39:32>(v22305)
  t3830 = extract<31:24>(v22304)
  t3831 = extract<23:16>(v22304)
  t3832 = extract<15:8>(v22304)
  t3833 = (v22304 - v22130)
  t3834 = (v22326 - extract<31:0>(v22300))
  t3835 = extract<31:0>((v22336 + v22344))
  t3836 = extract<63:56>(v22336)
  t3837 = extract<55:48>(v22336)
  t3838 = extract<47:40>(v22336)
  t3839 = extract<39:32>(v22336)
  t3840 = extract<31:24>(v22335)
  t3841 = extract<23:16>(v22335)
  t3842 = extract<15:8>(v22335)
  t3843 = (v22346 << 0x6)
  t3844 = (v22364 & 0x3000)
  t3845 = (v22304 & 0x7fff)
  t3846 = extract<31:24>(v22384)
  t3847 = extract<23:16>(v22384)
  t3848 = extract<15:8>(v22384)
  t3849 = (v22346 & 0x7fff)
  t3850 = extract<31:24>(v22401)
  t3851 = extract<23:16>(v22401)
  t3852 = extract<15:8>(v22401)
  t3853 = extract<31:0>((v22253 + (v22349 * 0x2)))
  t3854 = (v22416 + 0x1824)
  t3855 = extract<31:24>(v22419)
  t3856 = extract<23:16>(v22419)
  t3857 = extract<15:8>(v22419)
  t3858 = (v22419 & 0x7f)
  t3859 = (v22435 << 0x5)
  t3860 = (v22374 | v22443)
  t3861 = (v22242 | v22451)
  t3862 = (extract<15:0>(v22205) - extract<15:0>(v22177))
  t3863 = extract<31:0>(v22475)
  t3864 = (extract<31:0>(v22475) << 0xe)
  t3865 = (v22486 | v22205)
  t3866 = (v22494 + v22100)
  t3867 = (v22502 - v22223)
  t3868 = (v22483 & 0x3fff)
  t3869 = (v22513 & 0x7fff)
  t3870 = (v22502 & 0x7fff)
  t3871 = (extract<15:0>(v22159) - extract<15:0>(v22540))
  t3872 = (extract<15:0>(v22532) - extract<15:0>(v22540))
  t3873 = (v22522 >> 0x1)
  t3874 = (v22346 >> 0x8)
  t3875 = (v22592 & 0x1f)
  t3876 = (extract<15:0>(v22443) - extract<15:0>(v22451))
  t3877 = (extract<15:0>(v22522) - extract<15:0>(v22451))
  t3878 = (v22401 >> 0xd)
  t3879 = (v22384 - 0x73ee)
  t3880 = (v22304 + 0xc12)
  t3881 = (v22669 & 0x7fff)
  t3882 = (extract<15:0>(v22401) - extract<15:0>(v22695))
  t3883 = extract<31:0>(v22300)
  t3884 = extract<31:0>((v22749 * 0x4))
  t3885 = (extract<7:0>(v22645) | extract<7:0>((v22749 * 0x4)))
  t3886 = zext<?>(v22767)
  t3887 = (v22768 & 0xf)
  t3888 = (v22771 << 0x5)
  t3889 = (v22779 + extract<31:0>(v22633))
  t3890 = (v22787 << 0xd)
  t3891 = (v22798 | v22584)
  t3892 = (v22787 << 0xe)
  t3893 = (v22816 | v22522)
  t3894 = (v22824 & v22419)
  t3895 = (v22401 >> 0xe)
  t3896 = extract<31:0>((v22749 + v22749))
  t3897 = (v22787 >> 0x1)
  t3898 = extract<31:0>((v22877 + v22563))
  t3899 = (v22879 + 0xc12)
  t3900 = (v22882 + v22806)
  t3901 = (v22891 - extract<31:0>(v22580))
  t3902 = (v22902 - v22832)
  t3903 = (v22911 & 0x7fff)
  t3904 = (v22911 << 0xf)
  t3905 = (v22532 | v22932)
  t3906 = (v22806 + extract<31:0>(v22563))
  t3907 = (v22955 & 0x7fff)
  t3908 = (v22891 & 0x7fff)
  t3909 = (extract<15:0>(v22401) - extract<15:0>(v22980))
  t3910 = (v22832 + extract<31:0>(v22580))
  t3911 = -(v23005)
  t3912 = (v23014 & 0x7fff)
  t3913 = (extract<15:0>(v22924) - extract<15:0>(v22980))
  t3914 = (v22932 & 0x3ff80000)
  t3915 = ((((extract<7:0>(v22787) >> 0x2) + (((((((~(v22294) & ~(v22298)) == 1) ? 0x1 : 0x0) & ((v22724 == 1) ? 0x1 : 0x0)) | (((~(v22705) & ~(v22709)) == 1) ? 0x1 : 0x0)) ^ 0x3) + (((((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0) & ((v22661 == 1) ? 0x1 : 0x0)) + v22040))) + ((((~(v22990) & ~(v22994)) == 1) ? 0x1 : 0x0) | ((((~(v22557) & ~(v22561)) == 1) ? 0x1 : 0x0) & ((v22969 == 1) ? 0x1 : 0x0)))) - (((((~(v23041) & ~(v23045)) == 1) ? 0x1 : 0x0) | ((((~(v22574) & ~(v22578)) == 1) ? 0x1 : 0x0) & ((v23028 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v22862) & (extract<7:0>(v22842) | extract<7:0>((v22749 + v22749))))))
  t3916 = zext<?>(v23098)
  t3917 = (v23099 << 0x1e)
  t3918 = (v23074 | v23102)
  t3919 = (v22940 & 0x7ffff)
  t3920 = (v23110 >> 0x13)
  t3921 = (v23128 * 0xf9880000)
  t3922 = (v23120 * 0x4280bf31)
  t3923 = (v23141 + v23136)
  t3924 = (v23146 >> 0xf)
  t3925 = extract<31:0>((v23147 + v23165))
  t3926 = (v23167 & 0x7fff)
  t3927 = (v23172 - 0x38a9)
  t3928 = (v23157 + extract<31:0>(v23195))
  t3929 = extract<31:0>((v23198 + v23206))
  t3930 = (v23208 & 0x7fff)
  t3931 = (v23213 >> 0x9)
  t3932 = (v23146 >> 0x1e)
  t3933 = (v23197 & 0x7fff)
  t3934 = (v23213 - 0x59c8)
  t3935 = (v23208 << 0x7)
  t3936 = (v23304 & 0xff00)
  t3937 = ((extract<7:0>(v23223) | (((((v23257 == 1) ? 0x1 : 0x0) | (((v23189 == 1) ? 0x1 : 0x0) & ((v23244 == 1) ? 0x1 : 0x0))) + extract<7:0>(v23231)) << 0x6)) + 0x40)
  t3938 = zext<?>(v23320)
  t3939 = (v23321 | v23312)
  t3940 = (v23172 << 0x8)
  t3941 = (v23332 & 0x7f0000)
  t3942 = (v23340 | v23324)
  t3943 = (v23208 << 0x17)
  t3944 = (v23356 | v23348)
  t3945 = (v23167 << 0x18)
  t3946 = (v23364 & 0xffffff)
  t3947 = (v23380 | v23372)
  t3948 = zext<?>(v23437)
  t3949 = extract<31:24>(v23388)
  t3950 = extract<23:16>(v23388)
  t3951 = extract<15:8>(v23388)
  t3952 = extract<31:0>((v23511 * 0x8))
  t3953 = (v23388 >> (zext<32>(extract<7:0>((v23511 * 0x8))) & 0x1f))
  t3954 = concat(v23471, v23472, v23473, v23671)
  t3955 = (v23674 & 0x7fff)
  t3956 = extract<63:56>(v23675)
  t3957 = extract<55:48>(v23675)
  t3958 = extract<47:40>(v23675)
  t3959 = extract<39:32>(v23675)
  t3960 = (v23674 >> 0xf)
  t3961 = (v23765 & 0x7fff)
  t3962 = extract<31:0>(v23791)
  t3963 = (v23799 & 0x7fff)
  t3964 = extract<31:0>(v23820)
  t3965 = (extract<31:0>(v23820) << 0xf)
  t3966 = (v23831 | v23744)
  t3967 = (v23828 & 0x7fff)
  t3968 = (v23674 >> 0x1e)
  t3969 = (extract<15:0>(v23802) - extract<15:0>(v23775))
  t3970 = (extract<7:0>(v23857) + zext<?>(v23867))
  t3971 = zext<?>(v23897)
  t3972 = (v23898 << 0x1e)
  t3973 = (v23839 & 0x3fffffff)
  t3974 = (v23911 | v23901)
  t3975 = extract<31:24>(v23919)
  t3976 = extract<23:16>(v23919)
  t3977 = extract<15:8>(v23919)
  t3978 = extract<31:0>((0x1 + v24021))
  t3979 = (v24023 & 0x7fff)
  t3980 = (v23919 >> 0xf)
  t3981 = (extract<15:0>(v24028) - 0x1)
  t3982 = (v24023 | extract<31:0>(v24054))
  t3983 = (extract<31:0>(v24054) << 0xf)
  t3984 = (v24070 | v24028)
  t3985 = (v24062 & 0x7fff)
  t3986 = (v23919 >> 0x1e)
  t3987 = (extract<15:0>(v24086) - 0x1)
  t3988 = (v24078 & 0x3fffffff)
  t3989 = (extract<7:0>(v24094) + zext<?>(v24104))
  t3990 = zext<?>(v24126)
  t3991 = (v24127 << 0x1e)
  t3992 = (v24118 | v24130)
  t3993 = extract<63:56>(v24139)
  t3994 = extract<55:48>(v24139)
  t3995 = extract<47:40>(v24139)
  t3996 = extract<39:32>(v24139)
  t3997 = extract<31:24>(v24138)
  t3998 = extract<23:16>(v24138)
  t3999 = extract<15:8>(v24138)
  t4000 = extract<63:56>(v24268)
  t4001 = extract<55:48>(v24268)
  t4002 = extract<47:40>(v24268)
  t4003 = extract<39:32>(v24268)
  t4004 = extract<31:24>(v24268)
  t4005 = extract<23:16>(v24268)
  t4006 = extract<15:8>(v24268)
  t4007 = (v24622 - v24629)
  t4008 = (extract<31:0>(v24643) & extract<31:0>(v24562))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14193eeea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407f97e9: mov rbp, rsp
    rbp = v2770;

    // 0x1407f97fa: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1407f9802: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1407f9811: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1407f9837: mov r11, rdx
    r11 = v2842;

    // 0x1407f984e: mov r12, rdx
    r12 = v2865;

    // 0x1407f9854: mov r13, rsi
    r13 = v2875;

    // 0x1407f9865: imul rsi, rax
    rsi = t1;

    // 0x1407f9869: mov edx, esi
    rdx = t2;

    // 0x1407f986b: shr edx, 0x11
    rdx = t3;

    // 0x1407f9873: mov eax, esi
    rax = t4;

    // 0x1407f9875: and eax, edi
    rax = t5;

    // 0x1407f9877: lea ecx, [rsi + 0x18001]
    rcx = t6;

    // 0x1407f9884: and ecx, edi
    rcx = t7;

    // 0x1407f9888: adc dx, 0
    rdx = t8;

    // 0x1407f988c: dec edx
    rdx = t9;

    // 0x1407f988e: shr edx, 0xe
    rdx = t10;

    // 0x1407f9891: and edx, 1
    rdx = t11;

    // 0x1407f9894: mov eax, esi
    rax = t12;

    // 0x1407f9896: shr eax, 0x1f
    rax = t13;

    // 0x1407f9899: mov ebx, eax
    rbx = t13;

    // 0x1407f989b: xor bl, dl
    rbx = t14;

    // 0x1407f989d: and bl, al
    rbx = t15;

    // 0x1407f989f: mov ecx, esi
    rcx = t16;

    // 0x1407f98ab: mov r8, rcx
    r8 = v3016;

    // 0x1407f98ae: mov r9, rcx
    r9 = v3016;

    // 0x1407f98b1: xor r8, rdi
    r8 = t17;

    // 0x1407f98b4: imul r8, rdi
    r8 = t18;

    // 0x1407f98b8: mov rcx, r8
    rcx = v3031;

    // 0x1407f98bb: shr rcx, 0x3c
    rcx = t19;

    // 0x1407f98bf: mov rsi, r8
    rsi = v3031;

    // 0x1407f98c2: shr rsi, 0x20
    rsi = t20;

    // 0x1407f98c6: shr rsi, cl
    rsi = t21;

    // 0x1407f98c9: xor bl, dl
    rbx = t22;

    // 0x1407f98cb: xor rsi, r8
    rsi = t23;

    // 0x1407f98ce: imul rsi, rdi
    rsi = t24;

    // 0x1407f98dc: mov rdi, r9
    rdi = v3022;

    // 0x1407f98df: mov r10, r9
    r10 = v3022;

    // 0x1407f98e2: xor rdi, rdx
    rdi = t25;

    // 0x1407f98e5: imul rdi, rdx
    rdi = t26;

    // 0x1407f98e9: mov rcx, rdi
    rcx = v3091;

    // 0x1407f98ec: shr rcx, 0x3c
    rcx = t27;

    // 0x1407f98f0: mov r8, rdi
    r8 = v3091;

    // 0x1407f98f3: shr r8, 0x20
    r8 = t28;

    // 0x1407f98f7: shr r8, cl
    r8 = t29;

    // 0x1407f98fa: xor r8, rdi
    r8 = t30;

    // 0x1407f98fd: imul r8, rdx
    r8 = t31;

    // 0x1407f9901: xor r8, rsi
    r8 = t32;

    // 0x1407f990e: xor rdx, r8
    rdx = t33;

    // 0x1407f9922: xor r9, r8
    r9 = t34;

    // 0x1407f9925: imul r9, r8
    r9 = t35;

    // 0x1407f9929: mov rcx, r9
    rcx = v3167;

    // 0x1407f992c: shr rcx, 0x3c
    rcx = t36;

    // 0x1407f9930: mov rdi, r9
    rdi = v3167;

    // 0x1407f9933: shr rdi, 0x20
    rdi = t37;

    // 0x1407f9937: shr rdi, cl
    rdi = t38;

    // 0x1407f993a: xor rdi, r9
    rdi = t39;

    // 0x1407f993d: imul rdi, r8
    rdi = t40;

    // 0x1407f9941: xor rdi, rsi
    rdi = t41;

    // 0x1407f994e: mov r9, r10
    r9 = v3082;

    // 0x1407f9951: xor r9, r8
    r9 = t42;

    // 0x1407f9954: imul r9, r8
    r9 = t43;

    // 0x1407f9958: mov rcx, r9
    rcx = v3225;

    // 0x1407f995b: shr rcx, 0x3c
    rcx = t44;

    // 0x1407f995f: mov r10, r9
    r10 = v3225;

    // 0x1407f9962: shr r10, 0x20
    r10 = t45;

    // 0x1407f9966: shr r10, cl
    r10 = t46;

    // 0x1407f9973: xor rcx, rdi
    rcx = t47;

    // 0x1407f9976: or rcx, rdx
    rcx = t48;

    // 0x1407f9979: xor r10, r9
    r10 = t49;

    // 0x1407f997c: imul r10, r8
    r10 = t50;

    // 0x1407f9980: xor r10, rsi
    r10 = t51;

    // 0x1407f998d: xor rdx, r10
    rdx = t52;

    // 0x1407f9990: or rdx, rcx
    rdx = t53;

    // 0x1407f9993: not bl
    rbx = t54;

    // 0x1407f9995: setne cl
    rcx = t55;

    // 0x1407f9998: and cl, bl
    rcx = t56;

    // 0x1407f999a: mov edx, eax
    rdx = t13;

    // 0x1407f999c: xor dl, cl
    rdx = t57;

    // 0x1407f999e: and dl, al
    rdx = t58;

    // 0x1407f99a8: xor dl, cl
    rdx = t59;

    // 0x1407f99aa: movzx eax, dl
    rax = t60;

    // 0x1407f99b4: imul rsi, rax
    rsi = t61;

    // 0x1407f99b8: add r13, rsi
    r13 = t62;

    // 0x1407f99ea: sub rax, rsi
    rax = t63;

    // 0x1407f99ed: imul rax, rcx
    rax = v3459;

    // 0x1407f99f5: mov rax, qword ptr [rbp - 0x130]
    rax = v2673;

    // 0x1407f99fc: mov rax, qword ptr [rax + 0x120]
    rax = v2057;

    // 0x1407f9a14: imul rcx, rax
    rcx = t64;

    // 0x1407f9a18: mov eax, ecx
    rax = t65;

    // 0x1407f9a1f: and eax, ebx
    rax = t66;

    // 0x1407f9a21: mov edx, ecx
    rdx = t67;

    // 0x1407f9a23: mov rdi, rcx
    rdi = v3499;

    // 0x1407f9a26: shr edx, 0x1d
    rdx = t68;

    // 0x1407f9a29: lea esi, [rdx + 2]
    rsi = t69;

    // 0x1407f9a2c: inc dl
    rdx = t70;

    // 0x1407f9a31: setne cl
    rcx = t71;

    // 0x1407f9a37: sbb cl, 0
    rcx = t72;

    // 0x1407f9a3a: shl cl, 5
    rcx = t73;

    // 0x1407f9a3d: or cl, sil
    rcx = t74;

    // 0x1407f9a40: mov r14d, edi
    r14 = t75;

    // 0x1407f9a43: shr r14d, cl
    r14 = t76;

    // 0x1407f9a46: mov edx, r14d
    rdx = t76;

    // 0x1407f9a49: and edx, edi
    rdx = t77;

    // 0x1407f9a4b: lea ecx, [r14 + rdi]
    rcx = t78;

    // 0x1407f9a4f: mov r8, rdi
    r8 = v3519;

    // 0x1407f9a59: mov esi, ecx
    rsi = t78;

    // 0x1407f9a5b: sub ecx, edx
    rcx = t79;

    // 0x1407f9a5d: sub ecx, edx
    rcx = t80;

    // 0x1407f9a5f: and esi, ebx
    rsi = t81;

    // 0x1407f9a61: mov edi, r8d
    rdi = t82;

    // 0x1407f9a64: shr edi, 0x11
    rdi = t83;

    // 0x1407f9a67: shr r14d, 0x11
    r14 = t84;

    // 0x1407f9a6b: shr edx, 0x10
    rdx = t85;

    // 0x1407f9a6e: and ecx, ebx
    rcx = t86;

    // 0x1407f9a72: adc dx, 0
    rdx = t87;

    // 0x1407f9a78: adc r14w, di
    r14 = t88;

    // 0x1407f9a7c: sub r14d, edx
    r14 = t89;

    // 0x1407f9a7f: mov edx, r14d
    rdx = t89;

    // 0x1407f9a82: shl r14d, 0x11
    r14 = t90;

    // 0x1407f9a86: or r14d, ecx
    r14 = t91;

    // 0x1407f9a8e: mov eax, r14d
    rax = t91;

    // 0x1407f9a91: and eax, ecx
    rax = t92;

    // 0x1407f9a98: and r14d, ecx
    r14 = t93;

    // 0x1407f9a9b: shr eax, 0xb
    rax = t94;

    // 0x1407f9a9e: imul ecx, eax, 0x607
    rcx = t95;

    // 0x1407f9aa7: shl ecx, 0xb
    rcx = t96;

    // 0x1407f9aaa: imul esi, r14d, 0x457
    rsi = t97;

    // 0x1407f9ab7: mov r9d, esi
    r9 = t97;

    // 0x1407f9aba: shl r9d, 0xb
    r9 = t98;

    // 0x1407f9abe: imul esi, r14d, 0x607
    rsi = t99;

    // 0x1407f9ac8: add r9d, esi
    r9 = t100;

    // 0x1407f9acb: mov r10d, r9d
    r10 = t100;

    // 0x1407f9ace: add r9d, ecx
    r9 = t101;

    // 0x1407f9ad6: lea r8d, [r9 + rcx]
    r8 = t102;

    // 0x1407f9ada: mov r11d, r8d
    r11 = t102;

    // 0x1407f9add: shl r11d, 0xd
    r11 = t103;

    // 0x1407f9ae1: mov esi, r11d
    rsi = t103;

    // 0x1407f9ae4: and esi, r8d
    rsi = t104;

    // 0x1407f9ae7: add esi, esi
    rsi = t105;

    // 0x1407f9ae9: mov edi, r9d
    rdi = t101;

    // 0x1407f9aec: mov r13d, r9d
    r13 = t101;

    // 0x1407f9aef: sub r9d, esi
    r9 = t106;

    // 0x1407f9af7: mov r15d, r8d
    r15 = t102;

    // 0x1407f9afa: and r15d, esi
    r15 = t107;

    // 0x1407f9afd: mov esi, r8d
    rsi = t102;

    // 0x1407f9b00: shr esi, 3
    rsi = t108;

    // 0x1407f9b09: and esi, r12d
    rsi = t109;

    // 0x1407f9b0c: shr r15d, 3
    r15 = t110;

    // 0x1407f9b10: or r15d, esi
    r15 = t111;

    // 0x1407f9b18: and edx, esi
    rdx = t112;

    // 0x1407f9b1f: and r10d, esi
    r10 = t113;

    // 0x1407f9b22: and edi, esi
    rdi = t114;

    // 0x1407f9b2a: and r13d, r12d
    r13 = t115;

    // 0x1407f9b2d: mov ebx, r8d
    rbx = t102;

    // 0x1407f9b30: and ebx, r12d
    rbx = t116;

    // 0x1407f9b33: mov ecx, ebx
    rcx = t116;

    // 0x1407f9b35: shr ecx, 0x10
    rcx = t117;

    // 0x1407f9b3f: mov r12d, edi
    r12 = t114;

    // 0x1407f9b42: shr r12d, 0x11
    r12 = t118;

    // 0x1407f9b46: imul eax, eax, 0x457
    rax = t119;

    // 0x1407f9b52: imul r14d, r14d, 0xaa
    r14 = t120;

    // 0x1407f9b59: shr edx, 5
    rdx = t121;

    // 0x1407f9b5c: imul eax, edx, 0x607
    rax = t122;

    // 0x1407f9b62: mov edx, dword ptr [rbp - 0xd0]
    rdx = t97;

    // 0x1407f9b68: shr edx, 0xb
    rdx = t123;

    // 0x1407f9b6b: mov ecx, dword ptr [rbp - 0x40]
    rcx = t95;

    // 0x1407f9b6e: shr ecx, 0xb
    rcx = t124;

    // 0x1407f9b77: seta sil
    rsi = t125;

    // 0x1407f9b7b: add eax, r14d
    rax = t126;

    // 0x1407f9b7e: add eax, dword ptr [rbp - 0x108]
    rax = t127;

    // 0x1407f9b84: add eax, edx
    rax = t128;

    // 0x1407f9b86: add eax, ecx
    rax = t129;

    // 0x1407f9b8b: adc eax, esi
    rax = t130;

    // 0x1407f9b8d: shl eax, 5
    rax = t131;

    // 0x1407f9b93: adc r12w, 0
    r12 = t132;

    // 0x1407f9b98: add r12d, eax
    r12 = t133;

    // 0x1407f9ba0: lea ecx, [r12 + rax]
    rcx = t134;

    // 0x1407f9ba4: shl ecx, 0xe
    rcx = t135;

    // 0x1407f9ba7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3988;

    // 0x1407f9bae: mov eax, esi
    rax = t117;

    // 0x1407f9bb0: shl eax, 0xd
    rax = t136;

    // 0x1407f9bb3: or eax, ecx
    rax = t137;

    // 0x1407f9bb5: or eax, r15d
    rax = t138;

    // 0x1407f9bb8: mov ecx, eax
    rcx = t138;

    // 0x1407f9bba: shl ecx, 0x10
    rcx = t139;

    // 0x1407f9bc2: and r11d, edx
    r11 = t140;

    // 0x1407f9bca: or r11d, ecx
    r11 = t141;

    // 0x1407f9bcd: add r9d, r11d
    r9 = t142;

    // 0x1407f9bd0: mov edx, r11d
    rdx = t141;

    // 0x1407f9bd3: add r11d, r8d
    r11 = t143;

    // 0x1407f9bd6: lea esi, [rsi + r12*2]
    rsi = t144;

    // 0x1407f9bda: add esi, 0xc608
    rsi = t145;

    // 0x1407f9be0: and esi, eax
    rsi = t146;

    // 0x1407f9be2: mov ecx, eax
    rcx = t138;

    // 0x1407f9be4: and ecx, edi
    rcx = t147;

    // 0x1407f9be6: and edx, 0x1e000
    rdx = t148;

    // 0x1407f9bec: shr ecx, 1
    rcx = t149;

    // 0x1407f9bf3: and r11d, ebx
    r11 = t150;

    // 0x1407f9bfb: add eax, r9d
    rax = t151;

    // 0x1407f9bfe: mov edi, eax
    rdi = t151;

    // 0x1407f9c00: and edi, ebx
    rdi = t152;

    // 0x1407f9c0b: adc si, 0
    rsi = t153;

    // 0x1407f9c12: adc cx, r12w
    rcx = t154;

    // 0x1407f9c16: sub ecx, esi
    rcx = t155;

    // 0x1407f9c18: mov r8d, ecx
    r8 = t155;

    // 0x1407f9c21: add r8d, r10d
    r8 = t156;

    // 0x1407f9c29: and r8d, edx
    r8 = t157;

    // 0x1407f9c2c: and eax, r8d
    rax = t158;

    // 0x1407f9c2f: add eax, eax
    rax = t159;

    // 0x1407f9c31: lea ebx, [r8 + r9]
    rbx = t160;

    // 0x1407f9c35: add ebx, 0x13405
    rbx = t161;

    // 0x1407f9c3b: mov esi, ebx
    rsi = t161;

    // 0x1407f9c3d: sub esi, eax
    rsi = t162;

    // 0x1407f9c3f: mov edx, esi
    rdx = t162;

    // 0x1407f9c47: and edx, r11d
    rdx = t163;

    // 0x1407f9c4a: shl edx, 5
    rdx = t164;

    // 0x1407f9c4d: mov eax, esi
    rax = t162;

    // 0x1407f9c4f: shl eax, 5
    rax = t165;

    // 0x1407f9c52: and eax, 0xffffe000
    rax = t166;

    // 0x1407f9c57: or eax, edx
    rax = t167;

    // 0x1407f9c59: mov edx, esi
    rdx = t162;

    // 0x1407f9c5b: and edx, r14d
    rdx = t168;

    // 0x1407f9c5e: mov edi, eax
    rdi = t167;

    // 0x1407f9c60: and edi, esi
    rdi = t169;

    // 0x1407f9c62: add edi, edi
    rdi = t170;

    // 0x1407f9c64: mov r9d, edx
    r9 = t168;

    // 0x1407f9c67: shr r9d, 0x10
    r9 = t171;

    // 0x1407f9c6b: and ebx, r14d
    rbx = t172;

    // 0x1407f9c71: adc cx, 0
    rcx = t173;

    // 0x1407f9c77: sbb cx, 0
    rcx = t174;

    // 0x1407f9c7b: lea r9d, [r9 + rcx*2]
    r9 = t175;

    // 0x1407f9c7f: add r9d, 0xc608
    r9 = t176;

    // 0x1407f9c86: mov ebx, ecx
    rbx = t177;

    // 0x1407f9c88: add ebx, r10d
    rbx = t178;

    // 0x1407f9c8b: mov ecx, r9d
    rcx = t176;

    // 0x1407f9c8e: and ecx, r11d
    rcx = t179;

    // 0x1407f9c96: mov r8d, ebx
    r8 = t178;

    // 0x1407f9c99: and r8d, 0xffffff80
    r8 = t180;

    // 0x1407f9c9d: shl r8d, 6
    r8 = t181;

    // 0x1407f9ca1: or r8d, ecx
    r8 = t182;

    // 0x1407f9ca4: shl ecx, 0x10
    rcx = t183;

    // 0x1407f9cad: and eax, r10d
    rax = t184;

    // 0x1407f9cb0: or eax, ecx
    rax = t185;

    // 0x1407f9cb2: add eax, esi
    rax = t186;

    // 0x1407f9cb4: mov esi, eax
    rsi = t186;

    // 0x1407f9cb6: sub esi, edi
    rsi = t187;

    // 0x1407f9cb8: mov ecx, r8d
    rcx = t182;

    // 0x1407f9cbb: and r8d, r9d
    r8 = t188;

    // 0x1407f9cbe: and ecx, r10d
    rcx = t189;

    // 0x1407f9ccc: and esi, edi
    rsi = t190;

    // 0x1407f9cce: shr ecx, 1
    rcx = t191;

    // 0x1407f9cd0: and eax, edi
    rax = t192;

    // 0x1407f9cd4: adc r8w, 0
    r8 = t193;

    // 0x1407f9cdb: adc cx, bx
    rcx = t194;

    // 0x1407f9cde: sub ecx, r8d
    rcx = t195;

    // 0x1407f9ce7: and r15d, ecx
    r15 = t196;

    // 0x1407f9cea: shl ecx, 0x11
    rcx = t197;

    // 0x1407f9ced: or ecx, esi
    rcx = t198;

    // 0x1407f9cf5: and r13d, ecx
    r13 = t199;

    // 0x1407f9cfd: and ecx, eax
    rcx = t200;

    // 0x1407f9cff: lea eax, [rcx + rcx*2]
    rax = t201;

    // 0x1407f9d02: shl eax, 3
    rax = t202;

    // 0x1407f9d05: sub eax, ecx
    rax = t203;

    // 0x1407f9d07: mov edi, eax
    rdi = t203;

    // 0x1407f9d09: shl edi, 0xb
    rdi = t204;

    // 0x1407f9d0c: shr r13d, 0xb
    r13 = t205;

    // 0x1407f9d10: imul edx, r13d, 0x731
    rdx = t206;

    // 0x1407f9d17: mov r9d, edx
    r9 = t206;

    // 0x1407f9d1a: shl r9d, 0xb
    r9 = t207;

    // 0x1407f9d1e: imul r11d, ecx, 0x731
    r11 = t208;

    // 0x1407f9d25: add r9d, r11d
    r9 = t209;

    // 0x1407f9d28: mov esi, r9d
    rsi = t209;

    // 0x1407f9d2b: add r9d, edi
    r9 = t210;

    // 0x1407f9d33: and esi, edi
    rsi = t211;

    // 0x1407f9d35: mov r8d, r9d
    r8 = t210;

    // 0x1407f9d38: and r8d, edi
    r8 = t212;

    // 0x1407f9d40: add r9d, ebx
    r9 = t213;

    // 0x1407f9d43: mov r10d, r9d
    r10 = t213;

    // 0x1407f9d46: and r10d, r14d
    r10 = t214;

    // 0x1407f9d49: mov edi, r8d
    rdi = t212;

    // 0x1407f9d4c: shr edi, 0x11
    rdi = t215;

    // 0x1407f9d4f: imul ecx, ecx, 0x10a
    rcx = t216;

    // 0x1407f9d55: mov r14d, r15d
    r14 = t196;

    // 0x1407f9d58: shr r14d, 5
    r14 = t217;

    // 0x1407f9d5c: imul r14d, r14d, 0x731
    r14 = t218;

    // 0x1407f9d63: shr eax, 0xb
    rax = t219;

    // 0x1407f9d66: shr edx, 0xb
    rdx = t220;

    // 0x1407f9d6f: seta r15b
    r15 = t221;

    // 0x1407f9d73: lea r11d, [r13 + r13*2]
    r11 = t222;

    // 0x1407f9d78: lea r11d, [r14 + r11*8]
    r11 = t223;

    // 0x1407f9d7c: sub r11d, r13d
    r11 = t224;

    // 0x1407f9d7f: add r11d, ecx
    r11 = t225;

    // 0x1407f9d82: add r11d, eax
    r11 = t226;

    // 0x1407f9d85: add r11d, edx
    r11 = t227;

    // 0x1407f9d8b: adc r11d, r15d
    r11 = t228;

    // 0x1407f9d8e: shl r11d, 5
    r11 = t229;

    // 0x1407f9d95: adc di, 0
    rdi = t230;

    // 0x1407f9d99: lea eax, [rdi + r11]
    rax = t231;

    // 0x1407f9d9d: add eax, 0x3672
    rax = t232;

    // 0x1407f9da2: mov ecx, eax
    rcx = t232;

    // 0x1407f9da4: and ecx, 0x7f80
    rcx = t233;

    // 0x1407f9daa: shr ecx, 7
    rcx = t234;

    // 0x1407f9dad: mov edx, r9d
    rdx = t213;

    // 0x1407f9db0: shr edx, 8
    rdx = t235;

    // 0x1407f9db3: and edx, 0x100
    rdx = t236;

    // 0x1407f9db9: or edx, ecx
    rdx = t237;

    // 0x1407f9dbb: shl eax, 9
    rax = t238;

    // 0x1407f9dbe: or eax, edx
    rax = t239;

    // 0x1407f9dc0: mov ecx, r9d
    rcx = t213;

    // 0x1407f9dc3: shl ecx, 8
    rcx = t240;

    // 0x1407f9dc6: and ecx, 0xff0000
    rcx = t241;

    // 0x1407f9dcc: and eax, r12d
    rax = t242;

    // 0x1407f9dcf: or eax, ecx
    rax = t243;

    // 0x1407f9dd1: shl r9d, 0x18
    r9 = t244;

    // 0x1407f9dd5: or r9d, eax
    r9 = t245;

    // 0x1407f9dd8: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x1407f9def: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2898;

    // 0x1407f9df6: lea r8d, [rax + rcx]
    r8 = t246;

    // 0x1407f9dfa: and r8d, edx
    r8 = t247;

    // 0x1407f9dfd: mov rdi, rax
    rdi = v5203;

    // 0x1407f9e0e: mov edx, ecx
    rdx = t248;

    // 0x1407f9e10: mov r14, rcx
    r14 = v5216;

    // 0x1407f9e13: shr edx, 0x16
    rdx = t249;

    // 0x1407f9e1b: seta cl
    rcx = t250;

    // 0x1407f9e1e: add edx, ecx
    rdx = t251;

    // 0x1407f9e20: add edi, edx
    rdi = t251;

    // 0x1407f9e22: mov esi, edi
    rsi = t251;

    // 0x1407f9e24: shl rdi, 0x16
    rdi = t252;

    // 0x1407f9e28: or r8, rdi
    r8 = t253;

    // 0x1407f9e2b: and esi, r10d
    rsi = t254;

    // 0x1407f9e36: seta dil
    rdi = t255;

    // 0x1407f9e3e: sete sil
    rsi = t256;

    // 0x1407f9e42: and esi, ecx
    rsi = t257;

    // 0x1407f9e44: or esi, edi
    rsi = t258;

    // 0x1407f9e46: add esi, eax
    rsi = t258;

    // 0x1407f9e48: shl rsi, 0x2c
    rsi = t259;

    // 0x1407f9e56: and r8, rax
    r8 = t260;

    // 0x1407f9e59: or r8, rsi
    r8 = t261;

    // 0x1407f9e63: sub r11, r8
    r11 = t262;

    // 0x1407f9e66: imul r11, qword ptr [rbp - 0xa8]
    r11 = t263;

    // 0x1407f9e75: sub rbx, r8
    rbx = t264;

    // 0x1407f9e78: sub rbx, r11
    rbx = t265;

    // 0x1407f9e7b: imul rbx, qword ptr [rbp - 0x70]
    rbx = v5431;

    // 0x1407f9e80: mov rdi, qword ptr [r15 + 0x158]
    rdi = v2059;

    // 0x1407f9e87: mov eax, edi
    rax = t266;

    // 0x1407f9e89: and al, 0x1f
    rax = t267;

    // 0x1407f9e8b: lea edx, [r14*8]
    rdx = t268;

    // 0x1407f9e93: lea esi, [rdx - 1]
    rsi = t269;

    // 0x1407f9e96: and sil, 0x1f
    rsi = t270;

    // 0x1407f9e9e: setne cl
    rcx = t271;

    // 0x1407f9ea1: and dl, 0x18
    rdx = t272;

    // 0x1407f9ea7: sbb cl, 0
    rcx = t273;

    // 0x1407f9eaa: shl cl, 5
    rcx = t274;

    // 0x1407f9ead: or cl, dl
    rcx = t275;

    // 0x1407f9eaf: mov rsi, qword ptr [r15]
    rsi = v2710;

    // 0x1407f9eb9: mov rsi, qword ptr [r15 + 8]
    rsi = v2048;

    // 0x1407f9ec4: mov rsi, qword ptr [r15 + 0x30]
    rsi = v2050;

    // 0x1407f9eda: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2054;

    // 0x1407f9ee5: mov rsi, qword ptr [r15 + 0x88]
    rsi = v2058;

    // 0x1407f9ef3: mov rsi, qword ptr [r15 + 0xc0]
    rsi = v2390;

    // 0x1407f9f01: mov rsi, qword ptr [r15 + 0xe8]
    rsi = v2051;

    // 0x1407f9f0f: mov rsi, qword ptr [r15 + 0xf0]
    rsi = v2406;

    // 0x1407f9f1a: mov rsi, qword ptr [r15 + 0x100]
    rsi = v2055;

    // 0x1407f9f28: mov rsi, qword ptr [r15 + 0x170]
    rsi = v2049;

    // 0x1407f9f36: mov r13, qword ptr [rbp - 8]
    r13 = v3467;

    // 0x1407f9f3a: mov r12, qword ptr [rbp - 0x80]
    r12 = v3370;

    // 0x1407f9f3e: lea rdx, [r12 + r13]
    rdx = t276;

    // 0x1407f9f50: shr r9d, cl
    r9 = t277;

    // 0x1407f9f53: mov ecx, r9d
    rcx = t277;

    // 0x1407f9f56: mov r15, rdi
    r15 = v5443;

    // 0x1407f9f60: and cl, r15b
    rcx = t278;

    // 0x1407f9f63: add cl, cl
    rcx = t279;

    // 0x1407f9f65: add edi, r9d
    rdi = t280;

    // 0x1407f9f68: mov r10d, edi
    r10 = t280;

    // 0x1407f9f6b: sub dil, cl
    rdi = t281;

    // 0x1407f9f6e: and r10b, 0x1f
    r10 = t282;

    // 0x1407f9f72: mov ecx, r15d
    rcx = t283;

    // 0x1407f9f75: shr cl, 5
    rcx = t284;

    // 0x1407f9f78: mov r14d, r9d
    r14 = t277;

    // 0x1407f9f7b: shr r14b, 5
    r14 = t285;

    // 0x1407f9f7f: and r9d, r15d
    r9 = t286;

    // 0x1407f9f82: shr r9b, 4
    r9 = t287;

    // 0x1407f9f89: adc r14b, cl
    r14 = t288;

    // 0x1407f9f8c: and dil, 0x1f
    rdi = t289;

    // 0x1407f9f93: sbb r14b, r9b
    r14 = t290;

    // 0x1407f9f96: lea rax, [r11 + r8]
    rax = t291;

    // 0x1407f9f9a: shl r14b, 5
    r14 = t292;

    // 0x1407f9f9e: or r14b, dil
    r14 = t293;

    // 0x1407f9fa5: lea r15, [rdx + rsi]
    r15 = t294;

    // 0x1407f9fb9: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2818;

    // 0x1407fa06b: sub r10, r12
    r10 = t295;

    // 0x1407fa06e: sub r10, r13
    r10 = t296;

    // 0x1407fa07b: add r9, r10
    r9 = t297;

    // 0x1407fa08b: mov r12, r11
    r12 = v5852;

    // 0x1407fa09b: mov rbx, rcx
    rbx = v5862;

    // 0x1407fa0a2: mov r10, r14
    r10 = v5873;

    // 0x1407fa0a5: mov eax, dword ptr [rax + r14]
    rax = t298;

    // 0x1407fa0b4: mov r13d, dword ptr [rdx + r14]
    r13 = t299;

    // 0x1407fa0bc: mov r14d, dword ptr [rsi + r14]
    r14 = t300;

    // 0x1407fa0c4: mov eax, dword ptr [rdi + r10]
    rax = t301;

    // 0x1407fa0d3: mov eax, dword ptr [r8 + r10]
    rax = t302;

    // 0x1407fa0e2: mov eax, dword ptr [r9 + r15]
    rax = t303;

    // 0x1407fa0ea: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5619;

    // 0x1407fa0ee: mov rax, rcx
    rax = v6147;

    // 0x1407fa106: mov r8, rcx
    r8 = v6147;

    // 0x1407fa117: mov r15, rcx
    r15 = v6147;

    // 0x1407fa11a: mov r11, rcx
    r11 = v6147;

    // 0x1407fa131: add rax, rdx
    rax = v6241;

    // 0x1407fa138: mov rcx, rbx
    rcx = v6057;

    // 0x1407fa152: mov r12, r10
    r12 = v6063;

    // 0x1407fa16d: add rdx, rax
    rdx = v6334;

    // 0x1407fa170: mov edi, r14d
    rdi = t300;

    // 0x1407fa173: and edi, r13d
    rdi = t304;

    // 0x1407fa176: add edi, edi
    rdi = t305;

    // 0x1407fa178: lea esi, [r14 + r13]
    rsi = t306;

    // 0x1407fa17c: mov eax, esi
    rax = t306;

    // 0x1407fa17e: sub esi, edi
    rsi = t307;

    // 0x1407fa180: mov edi, r13d
    rdi = t299;

    // 0x1407fa183: shr edi, 0x13
    rdi = t308;

    // 0x1407fa186: mov r8, rdi
    r8 = v6386;

    // 0x1407fa190: mov edi, r14d
    rdi = t300;

    // 0x1407fa193: shr edi, 0x13
    rdi = t309;

    // 0x1407fa19d: mov ebx, r14d
    rbx = t300;

    // 0x1407fa1a4: shr ebx, 0x12
    rbx = t310;

    // 0x1407fa1b1: mov r9d, r13d
    r9 = t299;

    // 0x1407fa1b4: shr r9d, 0x12
    r9 = t311;

    // 0x1407fa1bf: and ebx, r9d
    rbx = t312;

    // 0x1407fa1c2: add edi, r8d
    rdi = t313;

    // 0x1407fa1cb: sub edi, ebx
    rdi = t314;

    // 0x1407fa1d7: mov ebx, r13d
    rbx = t299;

    // 0x1407fa1da: and ebx, r10d
    rbx = t315;

    // 0x1407fa1e3: mov ebx, r14d
    rbx = t300;

    // 0x1407fa1e6: and ebx, r10d
    rbx = t316;

    // 0x1407fa1e9: and eax, r10d
    rax = t317;

    // 0x1407fa1f2: mov r8d, esi
    r8 = t307;

    // 0x1407fa1f5: and r8d, r9d
    r8 = t318;

    // 0x1407fa1f8: add r8d, r8d
    r8 = t319;

    // 0x1407fa1fb: add r9d, esi
    r9 = t320;

    // 0x1407fa1fe: neg r8d
    r8 = t321;

    // 0x1407fa201: add r8d, esi
    r8 = t322;

    // 0x1407fa204: add r8d, 0x3ae2b
    r8 = t323;

    // 0x1407fa20b: and esi, r10d
    rsi = t324;

    // 0x1407fa20e: and r9d, r10d
    r9 = t325;

    // 0x1407fa213: adc di, 0
    rdi = t326;

    // 0x1407fa219: sbb di, 0
    rdi = t327;

    // 0x1407fa21d: mov eax, edi
    rax = t328;

    // 0x1407fa21f: and eax, 0x543
    rax = t329;

    // 0x1407fa224: and r8d, r10d
    r8 = t330;

    // 0x1407fa22d: seta r10b
    r10 = t331;

    // 0x1407fa234: lea eax, [r10 + rax*2]
    rax = t332;

    // 0x1407fa238: adc di, 0
    rdi = t333;

    // 0x1407fa23c: sub edi, eax
    rdi = t334;

    // 0x1407fa23e: shl edi, 0x13
    rdi = t335;

    // 0x1407fa241: lea eax, [rdi + r8]
    rax = t336;

    // 0x1407fa245: add eax, 0xaa180000
    rax = t337;

    // 0x1407fa24a: mov rcx, r12
    rcx = v6298;

    // 0x1407fa251: mov r14, r11
    r14 = v6207;

    // 0x1407fa27a: add r12, rax
    r12 = v6804;

    // 0x1407fa2ae: add rax, rdi
    rax = v6847;

    // 0x1407fa2b1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6098;

    // 0x1407fa2b8: mov edi, ecx
    rdi = t301;

    // 0x1407fa2be: lea esi, [rcx + rax]
    rsi = t301;

    // 0x1407fa2c1: mov r10, rcx
    r10 = v6870;

    // 0x1407fa2c4: mov r8, rax
    r8 = v6862;

    // 0x1407fa2cb: mov eax, esi
    rax = t301;

    // 0x1407fa2cd: sub esi, edi
    rsi = t301;

    // 0x1407fa2cf: shr ecx, 0x13
    rcx = t338;

    // 0x1407fa2d2: mov r9, rcx
    r9 = v6917;

    // 0x1407fa2dc: mov rcx, r8
    rcx = v6893;

    // 0x1407fa2ea: mov edi, r10d
    rdi = t301;

    // 0x1407fa2ed: shr edi, 0x12
    rdi = t339;

    // 0x1407fa2f6: mov rdx, r8
    rdx = v6893;

    // 0x1407fa306: add r9d, ecx
    r9 = t338;

    // 0x1407fa309: sub r9d, edi
    r9 = t338;

    // 0x1407fa30c: mov r11, qword ptr [rbp - 0x10]
    r11 = v6057;

    // 0x1407fa314: mov ecx, r10d
    rcx = t301;

    // 0x1407fa31c: and ecx, edx
    rcx = t340;

    // 0x1407fa329: and eax, edx
    rax = t341;

    // 0x1407fa32b: mov edi, esi
    rdi = t301;

    // 0x1407fa32d: and edi, edx
    rdi = t342;

    // 0x1407fa334: mov r8d, esi
    r8 = t301;

    // 0x1407fa337: and r8d, 0x39f98
    r8 = t343;

    // 0x1407fa33e: add r8d, r8d
    r8 = t344;

    // 0x1407fa341: lea r10d, [rsi + 0x79f98]
    r10 = t345;

    // 0x1407fa348: and r10d, ecx
    r10 = t346;

    // 0x1407fa34b: neg r8d
    r8 = t347;

    // 0x1407fa350: adc r9w, 0
    r9 = t348;

    // 0x1407fa355: lea r13d, [rsi + r8]
    r13 = t349;

    // 0x1407fa359: add r13d, 0x79f98
    r13 = t350;

    // 0x1407fa360: mov esi, edi
    rsi = t342;

    // 0x1407fa362: shr esi, 0x12
    rsi = t351;

    // 0x1407fa367: sbb r9w, 0
    r9 = t348;

    // 0x1407fa36c: lea eax, [rsi + r9*2]
    rax = t352;

    // 0x1407fa370: and eax, 0x6a3
    rax = t353;

    // 0x1407fa375: and r13d, ecx
    r13 = t354;

    // 0x1407fa37b: adc ax, 0
    rax = t355;

    // 0x1407fa382: adc r9w, 0
    r9 = t356;

    // 0x1407fa387: sub r9d, eax
    r9 = t357;

    // 0x1407fa38a: shl r9d, 0x13
    r9 = t358;

    // 0x1407fa3a9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2873;

    // 0x1407fa3b8: add rcx, rsi
    rcx = v7271;

    // 0x1407fa3bb: sub rcx, qword ptr [rbp - 0x20]
    rcx = t359;

    // 0x1407fa3bf: sub rcx, qword ptr [rbp - 8]
    rcx = t360;

    // 0x1407fa3cb: mov r15, qword ptr [rbp - 0x108]
    r15 = v5443;

    // 0x1407fa3d7: and r15d, eax
    r15 = t361;

    // 0x1407fa3e1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6134;

    // 0x1407fa3e5: lea ecx, [rdx + r15]
    rcx = t362;

    // 0x1407fa3e9: mov eax, ecx
    rax = t362;

    // 0x1407fa3f6: and eax, ebx
    rax = t363;

    // 0x1407fa3f8: mov esi, edx
    rsi = t303;

    // 0x1407fa3fa: shr esi, 0x11
    rsi = t364;

    // 0x1407fa400: adc si, 0
    rsi = t365;

    // 0x1407fa404: mov edi, r15d
    rdi = t361;

    // 0x1407fa407: and edi, edx
    rdi = t366;

    // 0x1407fa409: add edi, edi
    rdi = t367;

    // 0x1407fa40b: sub ecx, edi
    rcx = t368;

    // 0x1407fa414: mov edi, ecx
    rdi = t368;

    // 0x1407fa416: and edi, ebx
    rdi = t369;

    // 0x1407fa41a: sbb si, 0
    rsi = t370;

    // 0x1407fa41e: shl esi, 0x11
    rsi = t371;

    // 0x1407fa421: or esi, edi
    rsi = t372;

    // 0x1407fa423: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6116;

    // 0x1407fa42a: mov r8d, edx
    r8 = t302;

    // 0x1407fa42d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6066;

    // 0x1407fa434: and r8d, ecx
    r8 = t373;

    // 0x1407fa437: add r8d, r8d
    r8 = t374;

    // 0x1407fa43a: lea eax, [rdx + rcx]
    rax = t375;

    // 0x1407fa43d: mov rbx, rdx
    rbx = v7479;

    // 0x1407fa440: mov edi, eax
    rdi = t375;

    // 0x1407fa442: sub eax, r8d
    rax = t376;

    // 0x1407fa445: shr edx, 0x13
    rdx = t377;

    // 0x1407fa448: mov r11, rdx
    r11 = v7519;

    // 0x1407fa452: mov r8, rcx
    r8 = v7483;

    // 0x1407fa455: shr ecx, 0x13
    rcx = t378;

    // 0x1407fa458: mov rdx, rcx
    rdx = v7542;

    // 0x1407fa45f: mov r10d, ebx
    r10 = t302;

    // 0x1407fa462: shr r10d, 0x12
    r10 = t379;

    // 0x1407fa46d: mov ecx, r8d
    rcx = t298;

    // 0x1407fa470: mov r14, r8
    r14 = v7539;

    // 0x1407fa473: shr ecx, 0x12
    rcx = t380;

    // 0x1407fa47c: and r10d, ecx
    r10 = t381;

    // 0x1407fa47f: lea r8d, [r11 + rdx]
    r8 = t382;

    // 0x1407fa483: sub r8d, r10d
    r8 = t383;

    // 0x1407fa486: mov ecx, ebx
    rcx = t302;

    // 0x1407fa48e: and ecx, r11d
    rcx = t384;

    // 0x1407fa497: mov ecx, r14d
    rcx = t298;

    // 0x1407fa49a: and ecx, r11d
    rcx = t385;

    // 0x1407fa4a3: and edi, r11d
    rdi = t386;

    // 0x1407fa4a6: mov r10d, eax
    r10 = t376;

    // 0x1407fa4a9: and r10d, r11d
    r10 = t387;

    // 0x1407fa4ac: mov r14d, eax
    r14 = t376;

    // 0x1407fa4af: and r14d, 0x34c6
    r14 = t388;

    // 0x1407fa4b6: add r14d, r14d
    r14 = t389;

    // 0x1407fa4be: lea edx, [rax + rbx]
    rdx = t390;

    // 0x1407fa4c1: and edx, r11d
    rdx = t391;

    // 0x1407fa4c4: neg r14d
    r14 = t392;

    // 0x1407fa4c9: adc r8w, 0
    r8 = t393;

    // 0x1407fa4ce: mov ecx, r10d
    rcx = t387;

    // 0x1407fa4d1: shr ecx, 0x12
    rcx = t394;

    // 0x1407fa4d7: lea eax, [rax + r14 + 0x434c6]
    rax = t395;

    // 0x1407fa4df: lea edi, [r9 + r13 - 0x65780000]
    rdi = t396;

    // 0x1407fa4e7: sbb r8w, 0
    r8 = t397;

    // 0x1407fa4ec: lea ecx, [rcx + r8*2]
    rcx = t398;

    // 0x1407fa4f0: and ecx, 0x3df
    rcx = t399;

    // 0x1407fa4f6: and eax, r11d
    rax = t400;

    // 0x1407fa4fb: adc cx, 0
    rcx = t401;

    // 0x1407fa50c: adc r8w, 0
    r8 = t402;

    // 0x1407fa511: sub r8d, ecx
    r8 = t403;

    // 0x1407fa514: shl r8d, 0x13
    r8 = t404;

    // 0x1407fa518: sub eax, esi
    rax = t405;

    // 0x1407fa51a: add eax, r8d
    rax = t406;

    // 0x1407fa51d: add eax, 0xf780000
    rax = t407;

    // 0x1407fa522: mov r14, qword ptr [rbp - 0x10]
    r14 = v6057;

    // 0x1407fa52a: add eax, esi
    rax = t372;

    // 0x1407fa536: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2818;

    // 0x1407fa54d: mov r9, qword ptr [rbp - 0x28]
    r9 = v2803;

    // 0x1407fa554: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2842;

    // 0x1407fa55e: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t408;

    // 0x1407fa566: add rcx, rdx
    rcx = t409;

    // 0x1407fa569: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3432;

    // 0x1407fa570: sub rsi, rdx
    rsi = t410;

    // 0x1407fa573: imul rsi, qword ptr [rbp - 0x70]
    rsi = v7942;

    // 0x1407fa578: add rcx, rsi
    rcx = t411;

    // 0x1407fa57b: mov r10, rsi
    r10 = v7950;

    // 0x1407fa57e: mov r8, rcx
    r8 = v7954;

    // 0x1407fa588: mov r15, qword ptr [rbp - 0x40]
    r15 = v5619;

    // 0x1407fa5a1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6209;

    // 0x1407fa5a8: mov r13, qword ptr [rbp - 0x18]
    r13 = v5830;

    // 0x1407fa5ac: mov r12, qword ptr [rbp - 0x78]
    r12 = v7310;

    // 0x1407fa5be: add rdi, rsi
    rdi = v8027;

    // 0x1407fa5c1: sub rdi, rdx
    rdi = t412;

    // 0x1407fa5c4: sub rdi, r10
    rdi = t413;

    // 0x1407fa5d1: mov edx, dword ptr [rax + r8]
    rdx = t372;

    // 0x1407fa5d5: mov eax, edx
    rax = t372;

    // 0x1407fa5dc: and eax, esi
    rax = t414;

    // 0x1407fa5de: lea ecx, [rdx + 1]
    rcx = t415;

    // 0x1407fa5e1: and ecx, esi
    rcx = t416;

    // 0x1407fa5ee: shr edx, 0x11
    rdx = t417;

    // 0x1407fa5f3: adc dx, 0
    rdx = t418;

    // 0x1407fa5f7: shl edx, 0x11
    rdx = t419;

    // 0x1407fa5fa: or edx, ecx
    rdx = t420;

    // 0x1407fa5fc: mov r9, rdx
    r9 = v8141;

    // 0x1407fa603: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5443;

    // 0x1407fa60a: shr rcx, 2
    rcx = t421;

    // 0x1407fa610: mov r14, rbx
    r14 = v7881;

    // 0x1407fa61d: imul ecx, eax
    rcx = t422;

    // 0x1407fa620: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6134;

    // 0x1407fa624: mov eax, edx
    rax = t303;

    // 0x1407fa626: and eax, ecx
    rax = t423;

    // 0x1407fa628: add eax, eax
    rax = t424;

    // 0x1407fa62a: lea edi, [rdx + rcx]
    rdi = t425;

    // 0x1407fa62d: mov r10, rdx
    r10 = v8194;

    // 0x1407fa630: mov rdx, rcx
    rdx = v8190;

    // 0x1407fa63a: mov ecx, edi
    rcx = t425;

    // 0x1407fa63c: sub edi, eax
    rdi = t426;

    // 0x1407fa63e: mov eax, r10d
    rax = t303;

    // 0x1407fa641: shr eax, 0x13
    rax = t427;

    // 0x1407fa644: mov r8, rax
    r8 = v8247;

    // 0x1407fa64e: mov eax, edx
    rax = t422;

    // 0x1407fa650: shr eax, 0x13
    rax = t428;

    // 0x1407fa653: mov rbx, rax
    rbx = v8270;

    // 0x1407fa65d: mov eax, r10d
    rax = t303;

    // 0x1407fa660: shr eax, 0x12
    rax = t429;

    // 0x1407fa666: mov esi, edx
    rsi = t422;

    // 0x1407fa668: shr esi, 0x12
    rsi = t430;

    // 0x1407fa671: and eax, esi
    rax = t431;

    // 0x1407fa673: lea esi, [r8 + rbx]
    rsi = t432;

    // 0x1407fa677: sub esi, eax
    rsi = t433;

    // 0x1407fa679: mov ebx, r10d
    rbx = t303;

    // 0x1407fa67c: and ebx, r11d
    rbx = t434;

    // 0x1407fa67f: and ecx, r11d
    rcx = t435;

    // 0x1407fa688: mov eax, edi
    rax = t426;

    // 0x1407fa68a: and eax, r8d
    rax = t436;

    // 0x1407fa68d: add eax, eax
    rax = t437;

    // 0x1407fa68f: add r8d, edi
    r8 = t438;

    // 0x1407fa692: neg eax
    rax = t439;

    // 0x1407fa694: add eax, edi
    rax = t440;

    // 0x1407fa696: add eax, 0x4f2d
    rax = t441;

    // 0x1407fa69b: and edi, r11d
    rdi = t442;

    // 0x1407fa69e: and r8d, r11d
    r8 = t443;

    // 0x1407fa6a3: adc si, 0
    rsi = t444;

    // 0x1407fa6a9: sbb si, 0
    rsi = t445;

    // 0x1407fa6ad: mov ecx, esi
    rcx = t446;

    // 0x1407fa6af: and ecx, 0x338
    rcx = t447;

    // 0x1407fa6b5: and eax, r11d
    rax = t448;

    // 0x1407fa6be: seta r10b
    r10 = t449;

    // 0x1407fa6c5: lea ecx, [r10 + rcx*2]
    rcx = t450;

    // 0x1407fa6c9: adc si, 0
    rsi = t451;

    // 0x1407fa6cd: sub esi, ecx
    rsi = t452;

    // 0x1407fa6cf: shl esi, 0x13
    rsi = t453;

    // 0x1407fa6d2: sub eax, r9d
    rax = t454;

    // 0x1407fa6d5: lea edx, [rsi + rax]
    rdx = t455;

    // 0x1407fa6d8: add edx, 0x99c00000
    rdx = t456;

    // 0x1407fa6eb: mov r12, r14
    r12 = v8172;

    // 0x1407fa6ee: mov rax, qword ptr [rbp - 0x98]
    rax = v2842;

    // 0x1407fa70f: mov r14, r15
    r14 = v7977;

    // 0x1407fa712: mov r10, r15
    r10 = v7977;

    // 0x1407fa715: xor r10, rax
    r10 = v8591;

    // 0x1407fa71c: mov rcx, r10
    rcx = v8604;

    // 0x1407fa723: mov r8, r10
    r8 = v8604;

    // 0x1407fa72a: shr r8, cl
    r8 = v8619;

    // 0x1407fa73a: mov r11, r15
    r11 = v7977;

    // 0x1407fa73d: xor r11, r10
    r11 = v8640;

    // 0x1407fa744: mov rcx, r11
    rcx = v8651;

    // 0x1407fa74b: mov rbx, r11
    rbx = v8651;

    // 0x1407fa76d: mov r10, r15
    r10 = v7977;

    // 0x1407fa770: xor r10, rax
    r10 = v8702;

    // 0x1407fa777: mov rcx, r10
    rcx = v8713;

    // 0x1407fa77e: mov r11, r10
    r11 = v8713;

    // 0x1407fa79f: mov rdi, rbx
    rdi = v8691;

    // 0x1407fa7b6: mov eax, edx
    rax = t456;

    // 0x1407fa7b8: mov r15, qword ptr [rbp - 0x10]
    r15 = v6057;

    // 0x1407fa7c0: add eax, dword ptr [rbp - 0x78]
    rax = t420;

    // 0x1407fa7d3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5580;

    // 0x1407fa7da: imul r11, rbx
    r11 = t457;

    // 0x1407fa7ef: imul rbx, r10
    rbx = t458;

    // 0x1407fa7fa: add rax, rbx
    rax = t459;

    // 0x1407fa7fd: imul rax, qword ptr [rbp - 0xa8]
    rax = t460;

    // 0x1407fa80c: add rbx, rdx
    rbx = t461;

    // 0x1407fa80f: sub rbx, rax
    rbx = t462;

    // 0x1407fa812: mov r10, rbx
    r10 = v8863;

    // 0x1407fa815: add rax, r11
    rax = t463;

    // 0x1407fa81f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3417;

    // 0x1407fa823: imul r10, rbx
    r10 = v8871;

    // 0x1407fa830: or r8, rcx
    r8 = v8744;

    // 0x1407fa840: mov r10, r14
    r10 = v8593;

    // 0x1407fa843: xor r10, r8
    r10 = v8925;

    // 0x1407fa84a: mov rcx, r10
    rcx = v8936;

    // 0x1407fa851: mov r11, r10
    r11 = v8936;

    // 0x1407fa858: shr r11, cl
    r11 = v8951;

    // 0x1407fa883: mov rax, qword ptr [rbp - 0x28]
    rax = v2803;

    // 0x1407fa89e: imul r9, rcx
    r9 = v8583;

    // 0x1407fa8a5: imul rax, rbx
    rax = v9058;

    // 0x1407fa8a9: mov r10, rax
    r10 = v9066;

    // 0x1407fa8c8: mov r8, qword ptr [rbp - 0x60]
    r8 = v6209;

    // 0x1407fa8d9: add rsi, rax
    rsi = v9121;

    // 0x1407fa8dc: mov r9, rsi
    r9 = v9129;

    // 0x1407fa921: add rcx, rsi
    rcx = v9185;

    // 0x1407fa951: add rcx, rax
    rcx = v9273;

    // 0x1407fa958: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6134;

    // 0x1407fa95c: mov eax, ecx
    rax = t303;

    // 0x1407fa95e: mov r14, qword ptr [rbp - 0xf0]
    r14 = v6098;

    // 0x1407fa965: and eax, r14d
    rax = t464;

    // 0x1407fa968: lea edi, [rcx + r14]
    rdi = t465;

    // 0x1407fa96c: mov r15, r14
    r15 = v9304;

    // 0x1407fa96f: mov r12d, edi
    r12 = t465;

    // 0x1407fa972: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6084;

    // 0x1407fa976: lea r8d, [rdi + rcx]
    r8 = t466;

    // 0x1407fa97a: lea ebx, [rax + rax]
    rbx = t467;

    // 0x1407fa97d: sub edi, ebx
    rdi = t468;

    // 0x1407fa97f: mov edx, edi
    rdx = t468;

    // 0x1407fa988: and edi, ecx
    rdi = t469;

    // 0x1407fa98a: mov r9, qword ptr [rbp - 0x58]
    r9 = v6091;

    // 0x1407fa98e: lea ecx, [r8 + r9]
    rcx = t470;

    // 0x1407fa992: sub r8d, ebx
    r8 = t471;

    // 0x1407fa995: lea esi, [rdi + rdi]
    rsi = t472;

    // 0x1407fa99f: sub r8d, esi
    r8 = t473;

    // 0x1407fa9a2: lea eax, [rsi + rax*2]
    rax = t474;

    // 0x1407fa9a5: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6116;

    // 0x1407fa9ac: lea esi, [rcx + r14]
    rsi = t475;

    // 0x1407fa9b0: sub ecx, eax
    rcx = t476;

    // 0x1407fa9b2: mov eax, r8d
    rax = t473;

    // 0x1407fa9bc: and r8d, r9d
    r8 = t477;

    // 0x1407fa9bf: add r8d, r8d
    r8 = t478;

    // 0x1407fa9c8: sub ecx, r8d
    rcx = t479;

    // 0x1407fa9cb: lea r10d, [r8 + rdi*2]
    r10 = t480;

    // 0x1407fa9cf: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6066;

    // 0x1407fa9d6: lea eax, [rsi + r9]
    rax = t481;

    // 0x1407fa9da: sub esi, r10d
    rsi = t482;

    // 0x1407fa9dd: sub esi, ebx
    rsi = t483;

    // 0x1407fa9df: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6862;

    // 0x1407fa9e5: sub edi, r10d
    rdi = t484;

    // 0x1407fa9e8: mov r11, qword ptr [rbp - 0x128]
    r11 = v8190;

    // 0x1407fa9ef: lea r8d, [rdi + r11]
    r8 = t485;

    // 0x1407fa9f3: sub r8d, ebx
    r8 = t486;

    // 0x1407fa9f6: add r8d, eax
    r8 = t487;

    // 0x1407fa9f9: sub eax, ebx
    rax = t488;

    // 0x1407fa9fb: add edi, eax
    rdi = t489;

    // 0x1407fa9fd: sub eax, r10d
    rax = t490;

    // 0x1407faa00: mov r10d, ecx
    r10 = t479;

    // 0x1407faa0a: and ecx, r14d
    rcx = t491;

    // 0x1407faa0d: add ecx, ecx
    rcx = t492;

    // 0x1407faa12: sub esi, ecx
    rsi = t493;

    // 0x1407faa14: sub eax, ecx
    rax = t494;

    // 0x1407faa16: sub r8d, ecx
    r8 = t495;

    // 0x1407faa19: sub edi, ecx
    rdi = t496;

    // 0x1407faa1b: mov ecx, esi
    rcx = t493;

    // 0x1407faa24: mov r10, r9
    r10 = v9458;

    // 0x1407faa27: and esi, r10d
    rsi = t497;

    // 0x1407faa2a: add esi, esi
    rsi = t498;

    // 0x1407faa2f: sub eax, esi
    rax = t499;

    // 0x1407faa31: sub r8d, esi
    r8 = t500;

    // 0x1407faa34: sub edi, esi
    rdi = t501;

    // 0x1407faa36: mov ecx, eax
    rcx = t499;

    // 0x1407faa43: sub r8d, eax
    r8 = t500;

    // 0x1407faa4c: sub edi, eax
    rdi = t501;

    // 0x1407faa4e: mov eax, edi
    rax = t501;

    // 0x1407faa54: and edi, r11d
    rdi = t502;

    // 0x1407faa57: add edi, edi
    rdi = t503;

    // 0x1407faa60: sub r8d, edi
    r8 = t504;

    // 0x1407faa63: shr r15d, 0x1d
    r15 = t505;

    // 0x1407faa67: shr r14d, 0x1d
    r14 = t506;

    // 0x1407faa6b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6134;

    // 0x1407faa6f: shr ecx, 0x1d
    rcx = t507;

    // 0x1407faa72: mov edi, ecx
    rdi = t507;

    // 0x1407faa74: and edi, r14d
    rdi = t508;

    // 0x1407faa77: add dil, dil
    rdi = t509;

    // 0x1407faa7a: mov ebx, ecx
    rbx = t507;

    // 0x1407faa7c: sub bl, dil
    rbx = t510;

    // 0x1407faa7f: add bl, r14b
    rbx = t511;

    // 0x1407faa82: lea esi, [r14 + r15]
    rsi = t512;

    // 0x1407faa86: mov eax, ebx
    rax = t513;

    // 0x1407faa88: and al, r15b
    rax = t514;

    // 0x1407faa8b: add bl, r15b
    rbx = t515;

    // 0x1407faa8e: mov r14, qword ptr [rbp - 0x58]
    r14 = v6091;

    // 0x1407faa92: shr r14d, 0x1d
    r14 = t516;

    // 0x1407faa96: mov r9, qword ptr [rbp - 0x50]
    r9 = v6084;

    // 0x1407faa9a: shr r9d, 0x1d
    r9 = t517;

    // 0x1407faa9e: mov rdx, r10
    rdx = v9630;

    // 0x1407faaa1: shr edx, 0x1d
    rdx = t518;

    // 0x1407faaa4: lea r10d, [rdx + r9]
    r10 = t519;

    // 0x1407faaa8: add r10b, sil
    r10 = t520;

    // 0x1407faaab: add r10b, r14b
    r10 = t521;

    // 0x1407faaae: add al, al
    rax = t522;

    // 0x1407faab0: sub bl, al
    rbx = t523;

    // 0x1407faab2: and bl, r14b
    rbx = t524;

    // 0x1407faab5: add sil, r14b
    rsi = t525;

    // 0x1407faab8: add bl, bl
    rbx = t526;

    // 0x1407faaba: add bl, al
    rbx = t527;

    // 0x1407faabc: add r10b, cl
    r10 = t528;

    // 0x1407faac8: mov eax, esi
    rax = t529;

    // 0x1407faad7: mov ecx, r10d
    rcx = t530;

    // 0x1407faada: sub cl, dil
    rcx = t531;

    // 0x1407faae3: shr r11d, 0x1d
    r11 = t532;

    // 0x1407faae7: add cl, r11b
    rcx = t533;

    // 0x1407fab03: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6862;

    // 0x1407fab16: mov esi, r8d
    rsi = t504;

    // 0x1407fab19: and esi, edx
    rsi = t534;

    // 0x1407fab1b: add esi, esi
    rsi = t535;

    // 0x1407fab1d: add edx, r8d
    rdx = t536;

    // 0x1407fab20: mov rbx, r8
    rbx = v9772;

    // 0x1407fab2a: mov edi, edx
    rdi = t536;

    // 0x1407fab2c: sub edx, esi
    rdx = t537;

    // 0x1407fab34: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v6917;

    // 0x1407fab3b: mov r14, qword ptr [rbp - 0x90]
    r14 = v7519;

    // 0x1407fab42: add r14d, r9d
    r14 = t538;

    // 0x1407fab45: add r14d, dword ptr [rbp - 0xb0]
    r14 = t539;

    // 0x1407fab53: mov r10d, dword ptr [rbp - 0x18]
    r10 = t429;

    // 0x1407fab57: and r10d, dword ptr [rbp - 0xac]
    r10 = t540;

    // 0x1407fab66: mov eax, ecx
    rax = t541;

    // 0x1407fab6e: mov r15d, ecx
    r15 = t542;

    // 0x1407fab71: mov rax, qword ptr [rbp - 0x68]
    rax = v9281;

    // 0x1407fab83: mov esi, r12d
    rsi = t465;

    // 0x1407fab86: and esi, eax
    rsi = t543;

    // 0x1407fab88: mov r8, qword ptr [rbp - 0x120]
    r8 = v9338;

    // 0x1407fab8f: and r8d, eax
    r8 = t544;

    // 0x1407fab92: mov ecx, dword ptr [rbp - 0x138]
    rcx = t471;

    // 0x1407fab98: and ecx, eax
    rcx = t545;

    // 0x1407fab9a: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v9409;

    // 0x1407faba1: and r12d, eax
    r12 = t546;

    // 0x1407faba4: mov r11d, dword ptr [rbp - 0x134]
    r11 = t476;

    // 0x1407fabab: and r11d, eax
    r11 = t547;

    // 0x1407fabae: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9544;

    // 0x1407fabb5: and edx, eax
    rdx = t548;

    // 0x1407fabc1: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9617;

    // 0x1407fabc8: and edx, eax
    rdx = t549;

    // 0x1407fabca: mov r13, rdx
    r13 = v10433;

    // 0x1407fabd7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9683;

    // 0x1407fabde: and edx, eax
    rdx = t550;

    // 0x1407fabf3: mov rdx, qword ptr [rbp - 8]
    rdx = v9734;

    // 0x1407fabf7: and edx, eax
    rdx = t551;

    // 0x1407fabfd: mov edx, ebx
    rdx = t504;

    // 0x1407fabff: and edx, eax
    rdx = t552;

    // 0x1407fac12: and edi, eax
    rdi = t553;

    // 0x1407fac22: mov edx, esi
    rdx = t543;

    // 0x1407fac24: seta bl
    rbx = t554;

    // 0x1407fac27: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8247;

    // 0x1407fac2e: sub esi, r10d
    rsi = t555;

    // 0x1407fac31: mov rax, qword ptr [rbp - 0x20]
    rax = v7542;

    // 0x1407fac35: add eax, r14d
    rax = t556;

    // 0x1407fac38: add eax, esi
    rax = t557;

    // 0x1407fac3a: add eax, ebx
    rax = t558;

    // 0x1407fac48: seta al
    rax = t559;

    // 0x1407fac4b: mov r15d, eax
    r15 = t560;

    // 0x1407fac50: mov rax, r8
    rax = v10360;

    // 0x1407fac55: seta dil
    rdi = t561;

    // 0x1407fac59: mov r8d, edi
    r8 = t562;

    // 0x1407fac61: mov edi, r11d
    rdi = t547;

    // 0x1407fac64: seta dl
    rdx = t563;

    // 0x1407fac74: mov r11, r12
    r11 = v10380;

    // 0x1407fac77: seta r14b
    r14 = t564;

    // 0x1407fac7b: shr eax, 0x12
    rax = t565;

    // 0x1407fac7e: mov rdx, r9
    rdx = v10233;

    // 0x1407fac81: add r9d, esi
    r9 = t566;

    // 0x1407fac84: add r9d, ebx
    r9 = t567;

    // 0x1407fac87: sub r9d, r8d
    r9 = t568;

    // 0x1407fac8a: mov r10d, r8d
    r10 = t562;

    // 0x1407fac8d: lea eax, [rax + r9*2]
    rax = t569;

    // 0x1407fac91: and eax, dword ptr [rbp - 0xb4]
    rax = t570;

    // 0x1407fac97: mov r9d, eax
    r9 = t570;

    // 0x1407fac9c: mov r8d, dword ptr [rbp - 0x44]
    r8 = t571;

    // 0x1407faca7: seta al
    rax = t572;

    // 0x1407facb2: mov rax, qword ptr [rbp - 0x88]
    rax = v10400;

    // 0x1407facbb: seta cl
    rcx = t573;

    // 0x1407facc1: add edx, dword ptr [rbp - 0x1b8]
    rdx = t574;

    // 0x1407facc7: shr r11d, 0x12
    r11 = t575;

    // 0x1407faccb: add esi, edx
    rsi = t576;

    // 0x1407faccd: add esi, ebx
    rsi = t577;

    // 0x1407faccf: mov r12d, r15d
    r12 = t560;

    // 0x1407facd2: add esi, r15d
    rsi = t578;

    // 0x1407facd5: mov r15d, r10d
    r15 = t562;

    // 0x1407facd8: sub esi, r10d
    rsi = t579;

    // 0x1407facdb: sub esi, r14d
    rsi = t580;

    // 0x1407facde: sub esi, r9d
    rsi = t581;

    // 0x1407face1: lea esi, [r11 + rsi*2]
    rsi = t582;

    // 0x1407face5: and esi, dword ptr [rbp - 0x158]
    rsi = t583;

    // 0x1407faceb: mov r10d, esi
    r10 = t583;

    // 0x1407facf6: mov r11d, dword ptr [rbp - 0x48]
    r11 = t584;

    // 0x1407fad01: seta sil
    rsi = t585;

    // 0x1407fad0d: seta sil
    rsi = t586;

    // 0x1407fad14: add edx, dword ptr [rbp - 0x1c8]
    rdx = t587;

    // 0x1407fad1a: shr eax, 0x12
    rax = t588;

    // 0x1407fad1d: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8247;

    // 0x1407fad24: add edx, esi
    rdx = t589;

    // 0x1407fad26: mov edi, dword ptr [rbp - 0x18]
    rdi = t540;

    // 0x1407fad29: sub edx, edi
    rdx = t590;

    // 0x1407fad2b: add edx, ebx
    rdx = t591;

    // 0x1407fad2d: add edx, r12d
    rdx = t592;

    // 0x1407fad30: mov r13d, r12d
    r13 = t560;

    // 0x1407fad33: sub edx, r15d
    rdx = t593;

    // 0x1407fad36: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10704;

    // 0x1407fad3d: add edx, ecx
    rdx = t594;

    // 0x1407fad3f: sub edx, r14d
    rdx = t595;

    // 0x1407fad42: sub edx, r9d
    rdx = t596;

    // 0x1407fad4c: mov r8d, dword ptr [rbp - 0x50]
    r8 = t597;

    // 0x1407fad50: sub edx, r8d
    rdx = t598;

    // 0x1407fad53: sub edx, r10d
    rdx = t599;

    // 0x1407fad56: lea eax, [rax + rdx*2]
    rax = t600;

    // 0x1407fad59: and eax, dword ptr [rbp - 0x148]
    rax = t601;

    // 0x1407fad5f: mov r12d, eax
    r12 = t601;

    // 0x1407fad64: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10468;

    // 0x1407fad6b: mov r10d, dword ptr [rbp - 0x10c]
    r10 = t602;

    // 0x1407fad75: seta al
    rax = t603;

    // 0x1407fad83: mov r11, rdx
    r11 = v11132;

    // 0x1407fad86: seta al
    rax = t604;

    // 0x1407fad8c: mov rax, qword ptr [rbp - 0x90]
    rax = v10247;

    // 0x1407fad93: add eax, esi
    rax = t605;

    // 0x1407fad95: sub eax, edi
    rax = t606;

    // 0x1407fad97: add eax, ebx
    rax = t607;

    // 0x1407fad99: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10433;

    // 0x1407fada0: shr esi, 0x12
    rsi = t608;

    // 0x1407fada3: mov ebx, r13d
    rbx = t560;

    // 0x1407fada6: add eax, r13d
    rax = t609;

    // 0x1407fada9: mov edi, r15d
    rdi = t562;

    // 0x1407fadac: sub eax, r15d
    rax = t610;

    // 0x1407fadaf: add eax, ecx
    rax = t611;

    // 0x1407fadb1: mov r15d, r14d
    r15 = t612;

    // 0x1407fadb4: sub eax, r14d
    rax = t613;

    // 0x1407fadb7: mov edx, dword ptr [rbp - 0xb4]
    rdx = t614;

    // 0x1407fadbd: add eax, edx
    rax = t615;

    // 0x1407fadbf: sub eax, r9d
    rax = t616;

    // 0x1407fadc2: sub eax, r8d
    rax = t617;

    // 0x1407fadc5: mov r9d, dword ptr [rbp - 0xe0]
    r9 = t583;

    // 0x1407fadcc: sub eax, r9d
    rax = t618;

    // 0x1407fadcf: sub eax, dword ptr [rbp - 0x58]
    rax = t619;

    // 0x1407fadd2: sub eax, r12d
    rax = t620;

    // 0x1407fadd5: mov r14d, r12d
    r14 = t601;

    // 0x1407faddc: lea eax, [rsi + rax*2]
    rax = t621;

    // 0x1407faddf: and eax, dword ptr [rbp - 0x150]
    rax = t622;

    // 0x1407fadf7: mov r13, qword ptr [rbp - 0x198]
    r13 = v8270;

    // 0x1407fadfe: add r13d, dword ptr [rbp - 0x118]
    r13 = t428;

    // 0x1407fae05: mov rax, qword ptr [rbp - 0x20]
    rax = v10626;

    // 0x1407fae09: add r13d, eax
    r13 = t623;

    // 0x1407fae0c: add r13d, ebx
    r13 = t624;

    // 0x1407fae0f: sub ebx, edi
    rbx = t625;

    // 0x1407fae11: mov r12d, edi
    r12 = t562;

    // 0x1407fae14: add ebx, eax
    rbx = t626;

    // 0x1407fae16: shr r11d, 0x12
    r11 = t627;

    // 0x1407fae1a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10704;

    // 0x1407fae21: lea eax, [rcx + rbx]
    rax = t628;

    // 0x1407fae24: mov r8d, r15d
    r8 = t612;

    // 0x1407fae27: sub eax, r15d
    rax = t629;

    // 0x1407fae2a: mov edi, edx
    rdi = t614;

    // 0x1407fae2c: add eax, edx
    rax = t630;

    // 0x1407fae2e: mov edx, dword ptr [rbp - 0xe8]
    rdx = t570;

    // 0x1407fae34: sub eax, edx
    rax = t631;

    // 0x1407fae36: mov esi, dword ptr [rbp - 0x50]
    rsi = t632;

    // 0x1407fae39: sub eax, esi
    rax = t633;

    // 0x1407fae3b: sub eax, r9d
    rax = t634;

    // 0x1407fae3e: mov r9d, dword ptr [rbp - 0x30]
    r9 = t635;

    // 0x1407fae42: add eax, r9d
    rax = t636;

    // 0x1407fae45: mov r10d, dword ptr [rbp - 0x58]
    r10 = t637;

    // 0x1407fae49: sub eax, r10d
    rax = t638;

    // 0x1407fae4c: sub eax, r14d
    rax = t639;

    // 0x1407fae4f: mov r14d, dword ptr [rbp - 0x48]
    r14 = t640;

    // 0x1407fae53: sub eax, r14d
    rax = t641;

    // 0x1407fae56: mov r15d, dword ptr [rbp - 0x90]
    r15 = t622;

    // 0x1407fae5d: sub eax, r15d
    rax = t642;

    // 0x1407fae60: lea eax, [r11 + rax*2]
    rax = t643;

    // 0x1407fae6a: sub r13d, r12d
    r13 = t644;

    // 0x1407fae6d: add r13d, ecx
    r13 = t645;

    // 0x1407fae70: sub r13d, r8d
    r13 = t646;

    // 0x1407fae73: add r13d, edi
    r13 = t647;

    // 0x1407fae76: mov r12d, edi
    r12 = t614;

    // 0x1407fae79: sub r13d, edx
    r13 = t648;

    // 0x1407fae7c: sub r13d, esi
    r13 = t649;

    // 0x1407fae7f: mov r11d, dword ptr [rbp - 0xe0]
    r11 = t583;

    // 0x1407fae86: sub r13d, r11d
    r13 = t650;

    // 0x1407fae89: add r13d, r9d
    r13 = t651;

    // 0x1407fae8c: sub r13d, r10d
    r13 = t652;

    // 0x1407fae8f: mov r9d, dword ptr [rbp - 0x44]
    r9 = t601;

    // 0x1407fae93: sub r13d, r9d
    r13 = t653;

    // 0x1407fae96: mov esi, dword ptr [rbp - 0x88]
    rsi = t654;

    // 0x1407fae9c: add r13d, esi
    r13 = t655;

    // 0x1407fae9f: sub r13d, r14d
    r13 = t656;

    // 0x1407faea2: sub r13d, r15d
    r13 = t657;

    // 0x1407faea5: mov rdi, qword ptr [rbp - 8]
    rdi = v10513;

    // 0x1407faea9: mov edx, dword ptr [rbp - 0x110]
    rdx = t658;

    // 0x1407faeb1: adc r13w, 0
    r13 = t659;

    // 0x1407faeb6: add ebx, dword ptr [rbp - 0x118]
    rbx = t626;

    // 0x1407faebc: add ebx, ecx
    rbx = t660;

    // 0x1407faebe: sub ebx, r8d
    rbx = t661;

    // 0x1407faec1: add ebx, r12d
    rbx = t662;

    // 0x1407faec4: sub ebx, dword ptr [rbp - 0xe8]
    rbx = t663;

    // 0x1407faeca: sub ebx, dword ptr [rbp - 0x50]
    rbx = t664;

    // 0x1407faecd: sub ebx, r11d
    rbx = t665;

    // 0x1407faed0: add ebx, dword ptr [rbp - 0x30]
    rbx = t666;

    // 0x1407faed3: sub ebx, dword ptr [rbp - 0x58]
    rbx = t667;

    // 0x1407faed6: sub ebx, r9d
    rbx = t668;

    // 0x1407faed9: add ebx, esi
    rbx = t669;

    // 0x1407faedb: sub ebx, r14d
    rbx = t670;

    // 0x1407faede: sub ebx, r15d
    rbx = t671;

    // 0x1407faee4: sub r13d, ecx
    r13 = t672;

    // 0x1407faee7: sub ebx, ecx
    rbx = t671;

    // 0x1407faee9: shr edi, 0x12
    rdi = t673;

    // 0x1407faeec: sub ebx, eax
    rbx = t671;

    // 0x1407faeee: lea esi, [rdi + rbx*2]
    rsi = t674;

    // 0x1407faef1: and esi, dword ptr [rbp - 0x144]
    rsi = t675;

    // 0x1407faef7: mov r14d, dword ptr [rbp - 0xac]
    r14 = t552;

    // 0x1407faefe: mov edi, r14d
    rdi = t552;

    // 0x1407faf01: shr edi, 0x12
    rdi = t676;

    // 0x1407faf07: sbb r13w, ax
    r13 = t677;

    // 0x1407faf0b: sub r13d, esi
    r13 = t678;

    // 0x1407faf0e: lea edi, [rdi + r13*2]
    rdi = t679;

    // 0x1407faf12: mov eax, edi
    rax = t679;

    // 0x1407faf14: and eax, 0x11c0
    rax = t680;

    // 0x1407faf19: mov edx, dword ptr [rbp - 0x128]
    rdx = t537;

    // 0x1407faf24: and edx, ecx
    rdx = t681;

    // 0x1407faf28: mov esi, dword ptr [rbp - 0xb0]
    rsi = t553;

    // 0x1407faf30: seta bl
    rbx = t682;

    // 0x1407faf33: or ebx, eax
    rbx = t683;

    // 0x1407faf38: mov esi, r13d
    rsi = t678;

    // 0x1407faf3b: adc si, 0
    rsi = t684;

    // 0x1407faf3f: sub esi, ebx
    rsi = t685;

    // 0x1407faf41: shl esi, 0x13
    rsi = t686;

    // 0x1407faf44: or esi, edx
    rsi = t687;

    // 0x1407faf4b: add esi, eax
    rsi = t688;

    // 0x1407faf53: shr esi, cl
    rsi = t689;

    // 0x1407faf55: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v9772;

    // 0x1407faf5c: lea r9d, [rsi + rcx]
    r9 = t690;

    // 0x1407faf60: and ecx, esi
    rcx = t691;

    // 0x1407faf62: add ecx, ecx
    rcx = t692;

    // 0x1407faf64: mov ebx, r9d
    rbx = t690;

    // 0x1407faf67: sub r9d, ecx
    r9 = t693;

    // 0x1407faf6a: mov ecx, esi
    rcx = t689;

    // 0x1407faf6c: shr esi, 0x12
    rsi = t694;

    // 0x1407faf6f: and esi, edi
    rsi = t695;

    // 0x1407faf76: and ebx, edx
    rbx = t696;

    // 0x1407faf78: mov edi, r9d
    rdi = t693;

    // 0x1407faf7b: and edi, edx
    rdi = t697;

    // 0x1407faf7d: mov r8d, r9d
    r8 = t693;

    // 0x1407faf86: and r8d, r10d
    r8 = t698;

    // 0x1407faf89: add r8d, r8d
    r8 = t699;

    // 0x1407faf8c: add r10d, r9d
    r10 = t700;

    // 0x1407faf95: and r10d, edx
    r10 = t701;

    // 0x1407faf9e: neg r8d
    r8 = t702;

    // 0x1407fafa1: shr ecx, 0x13
    rcx = t703;

    // 0x1407fafa6: adc si, 0
    rsi = t704;

    // 0x1407fafad: lea edi, [r9 + r8 + 0x28c80]
    rdi = t705;

    // 0x1407fafb5: adc cx, r13w
    rcx = t706;

    // 0x1407fafb9: sub ecx, esi
    rcx = t707;

    // 0x1407fafbb: mov edx, ecx
    rdx = t707;

    // 0x1407fafbd: and edx, 0x8e0
    rdx = t708;

    // 0x1407fafc3: and edi, r15d
    rdi = t709;

    // 0x1407fafcb: seta sil
    rsi = t710;

    // 0x1407fafd2: adc cx, 0
    rcx = t711;

    // 0x1407fafd6: lea edx, [rsi + rdx*2]
    rdx = t712;

    // 0x1407fafd9: sub ecx, edx
    rcx = t713;

    // 0x1407fafdb: shl ecx, 0x13
    rcx = t714;

    // 0x1407fafde: add eax, ecx
    rax = t715;

    // 0x1407fafe0: add ecx, edi
    rcx = t716;

    // 0x1407fafe2: add ecx, 0x47000000
    rcx = t717;

    // 0x1407fafed: and ecx, edx
    rcx = t718;

    // 0x1407fafef: shr eax, 0x14
    rax = t719;

    // 0x1407faffc: imul rax, rdx
    rax = t720;

    // 0x1407fb000: imul rdx, rcx, 0x2aa2be07
    rdx = t721;

    // 0x1407fb007: add rdx, rax
    rdx = t722;

    // 0x1407fb010: lea esi, [rdx + r9]
    rsi = t723;

    // 0x1407fb014: mov eax, esi
    rax = t723;

    // 0x1407fb016: shl eax, 0xd
    rax = t724;

    // 0x1407fb019: mov edi, eax
    rdi = t724;

    // 0x1407fb01b: and edi, esi
    rdi = t725;

    // 0x1407fb01d: add edi, edi
    rdi = t726;

    // 0x1407fb01f: mov ecx, edx
    rcx = t727;

    // 0x1407fb021: sub ecx, edi
    rcx = t728;

    // 0x1407fb023: mov ebx, esi
    rbx = t723;

    // 0x1407fb025: and ebx, r15d
    rbx = t729;

    // 0x1407fb028: shr esi, 5
    rsi = t730;

    // 0x1407fb030: and esi, edi
    rsi = t731;

    // 0x1407fb032: mov r8d, ebx
    r8 = t729;

    // 0x1407fb035: shr r8d, 0x12
    r8 = t732;

    // 0x1407fb039: mov rdi, rdx
    rdi = v12317;

    // 0x1407fb03c: shr rdi, 0x13
    rdi = t733;

    // 0x1407fb049: adc di, 0
    rdi = t734;

    // 0x1407fb04d: mov r11d, eax
    r11 = t724;

    // 0x1407fb056: and r11d, r9d
    r11 = t735;

    // 0x1407fb059: add r11d, ecx
    r11 = t736;

    // 0x1407fb05c: lea ebx, [r8 + rdi*2]
    rbx = t737;

    // 0x1407fb065: add ebx, ecx
    rbx = t738;

    // 0x1407fb067: mov ecx, ebx
    rcx = t738;

    // 0x1407fb069: shl ecx, 0xd
    rcx = t739;

    // 0x1407fb06c: or ecx, esi
    rcx = t740;

    // 0x1407fb06e: and ebx, esi
    rbx = t741;

    // 0x1407fb070: add edx, eax
    rdx = t742;

    // 0x1407fb072: add edx, 0x13405
    rdx = t743;

    // 0x1407fb078: mov esi, eax
    rsi = t724;

    // 0x1407fb07a: and esi, 0x7e000
    rsi = t744;

    // 0x1407fb080: lea eax, [r11 + r10]
    rax = t745;

    // 0x1407fb084: mov r8d, eax
    r8 = t745;

    // 0x1407fb087: and r8d, r15d
    r8 = t746;

    // 0x1407fb08a: mov r10d, r8d
    r10 = t746;

    // 0x1407fb08d: shr r10d, 0x11
    r10 = t747;

    // 0x1407fb091: shr ecx, 1
    rcx = t748;

    // 0x1407fb093: and edx, r15d
    rdx = t749;

    // 0x1407fb099: adc bx, 0
    rbx = t750;

    // 0x1407fb09f: adc cx, di
    rcx = t751;

    // 0x1407fb0a2: sub ecx, ebx
    rcx = t752;

    // 0x1407fb0a4: lea ebx, [r10 + rcx*4]
    rbx = t753;

    // 0x1407fb0ad: add ebx, edx
    rbx = t754;

    // 0x1407fb0b4: and ebx, edx
    rbx = t755;

    // 0x1407fb0b6: and eax, ebx
    rax = t756;

    // 0x1407fb0b8: add eax, eax
    rax = t757;

    // 0x1407fb0ba: lea r12d, [rbx + r11]
    r12 = t758;

    // 0x1407fb0be: add r12d, 0x13405
    r12 = t759;

    // 0x1407fb0c5: mov edx, r12d
    rdx = t759;

    // 0x1407fb0c8: sub edx, eax
    rdx = t760;

    // 0x1407fb0ca: mov r8d, edx
    r8 = t760;

    // 0x1407fb0cd: and r8d, r15d
    r8 = t761;

    // 0x1407fb0d6: mov r11d, edx
    r11 = t760;

    // 0x1407fb0d9: and r11d, r14d
    r11 = t762;

    // 0x1407fb0dc: shl r11d, 5
    r11 = t763;

    // 0x1407fb0e0: mov esi, edx
    rsi = t760;

    // 0x1407fb0e2: shl esi, 5
    rsi = t764;

    // 0x1407fb0ea: and esi, eax
    rsi = t765;

    // 0x1407fb0f2: or esi, r11d
    rsi = t766;

    // 0x1407fb0f5: mov edi, esi
    rdi = t766;

    // 0x1407fb0f7: and edi, edx
    rdi = t767;

    // 0x1407fb0f9: add edi, edi
    rdi = t768;

    // 0x1407fb0fb: mov r13d, edx
    r13 = t760;

    // 0x1407fb0fe: shr r13d, 0xd
    r13 = t769;

    // 0x1407fb102: and r13d, 0x1f
    r13 = t770;

    // 0x1407fb106: mov eax, r8d
    rax = t761;

    // 0x1407fb109: shr eax, 0x12
    rax = t771;

    // 0x1407fb10c: and r12d, r15d
    r12 = t772;

    // 0x1407fb112: adc cx, 0
    rcx = t773;

    // 0x1407fb119: sbb cx, 0
    rcx = t774;

    // 0x1407fb11d: lea r12d, [rax + rcx*2]
    r12 = t775;

    // 0x1407fb121: add r12d, 0x3182
    r12 = t776;

    // 0x1407fb128: mov eax, r12d
    rax = t776;

    // 0x1407fb12b: and eax, r14d
    rax = t777;

    // 0x1407fb12e: shl eax, 5
    rax = t778;

    // 0x1407fb134: adc eax, r13d
    rax = t779;

    // 0x1407fb13c: add ecx, ebx
    rcx = t780;

    // 0x1407fb13e: mov ebx, ecx
    rbx = t780;

    // 0x1407fb140: shl ebx, 6
    rbx = t781;

    // 0x1407fb143: and ebx, r9d
    rbx = t782;

    // 0x1407fb146: add ebx, eax
    rbx = t783;

    // 0x1407fb148: mov eax, ebx
    rax = t783;

    // 0x1407fb14a: shl eax, 0x12
    rax = t784;

    // 0x1407fb14d: or eax, esi
    rax = t785;

    // 0x1407fb14f: add eax, edx
    rax = t786;

    // 0x1407fb151: mov edx, eax
    rdx = t786;

    // 0x1407fb153: sub edx, edi
    rdx = t787;

    // 0x1407fb155: mov edi, ebx
    rdi = t783;

    // 0x1407fb157: and ebx, r12d
    rbx = t788;

    // 0x1407fb15f: and edx, esi
    rdx = t789;

    // 0x1407fb161: shr edi, 1
    rdi = t790;

    // 0x1407fb163: and eax, esi
    rax = t791;

    // 0x1407fb16d: adc bx, 0
    rbx = t792;

    // 0x1407fb174: adc di, cx
    rdi = t793;

    // 0x1407fb177: sub edi, ebx
    rdi = t794;

    // 0x1407fb179: shl edi, 0x13
    rdi = t795;

    // 0x1407fb17c: or edx, edi
    rdx = t796;

    // 0x1407fb184: and edx, r15d
    rdx = t797;

    // 0x1407fb187: shr edi, 0x14
    rdi = t798;

    // 0x1407fb194: imul rdi, rax
    rdi = t799;

    // 0x1407fb198: imul rsi, rdx, 0x4280bf31
    rsi = t800;

    // 0x1407fb19f: add rsi, rdi
    rsi = t801;

    // 0x1407fb1a2: mov r13, rsi
    r13 = v13062;

    // 0x1407fb1a5: shr r13, 0x13
    r13 = t802;

    // 0x1407fb1ae: add esi, ecx
    rsi = t803;

    // 0x1407fb1b0: mov eax, esi
    rax = t803;

    // 0x1407fb1b2: and eax, r9d
    rax = t804;

    // 0x1407fb1b7: adc r13w, 0
    r13 = t805;

    // 0x1407fb1c1: add r13d, eax
    r13 = t806;

    // 0x1407fb1c4: mov eax, r13d
    rax = t806;

    // 0x1407fb1cc: and eax, ecx
    rax = t807;

    // 0x1407fb1ce: shr eax, 5
    rax = t808;

    // 0x1407fb1d1: mov ecx, eax
    rcx = t808;

    // 0x1407fb1d3: and cl, 1
    rcx = t809;

    // 0x1407fb1d6: add cl, cl
    rcx = t810;

    // 0x1407fb1d8: lea edx, [rax + 1]
    rdx = t811;

    // 0x1407fb1db: mov ebx, edx
    rbx = t811;

    // 0x1407fb1dd: sub dl, cl
    rdx = t812;

    // 0x1407fb1df: mov r12d, r13d
    r12 = t806;

    // 0x1407fb1e8: and r12d, r8d
    r12 = t813;

    // 0x1407fb1eb: and bl, 0x1f
    rbx = t814;

    // 0x1407fb1ee: shr r12d, 0xa
    r12 = t815;

    // 0x1407fb1f5: adc r12b, 0
    r12 = t816;

    // 0x1407fb1f9: and dl, 0x1f
    rdx = t817;

    // 0x1407fb1fe: sbb r12b, 0
    r12 = t818;

    // 0x1407fb202: shl r12b, 5
    r12 = t819;

    // 0x1407fb206: or r12b, dl
    r12 = t820;

    // 0x1407fb209: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5619;

    // 0x1407fb222: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6209;

    // 0x1407fb237: add rdi, rcx
    rdi = v13297;

    // 0x1407fb23a: mov ecx, esi
    rcx = t803;

    // 0x1407fb23c: shr ecx, 8
    rcx = t821;

    // 0x1407fb23f: and ecx, 0x700
    rcx = t822;

    // 0x1407fb245: or ecx, eax
    rcx = t823;

    // 0x1407fb247: shl r13d, 0xb
    r13 = t824;

    // 0x1407fb24b: or r13d, ecx
    r13 = t825;

    // 0x1407fb257: mov eax, esi
    rax = t803;

    // 0x1407fb259: shl eax, 8
    rax = t826;

    // 0x1407fb261: and eax, ecx
    rax = t827;

    // 0x1407fb263: mov edx, esi
    rdx = t803;

    // 0x1407fb265: shr dl, 5
    rdx = t828;

    // 0x1407fb268: lea edi, [rdx + 2]
    rdi = t829;

    // 0x1407fb26b: inc dl
    rdx = t830;

    // 0x1407fb270: setne cl
    rcx = t831;

    // 0x1407fb276: sbb cl, 0
    rcx = t832;

    // 0x1407fb279: shl cl, 5
    rcx = t833;

    // 0x1407fb27c: or cl, dil
    rcx = t834;

    // 0x1407fb27f: and r13d, r8d
    r13 = t835;

    // 0x1407fb282: lea edx, [rax + r13]
    rdx = t836;

    // 0x1407fb286: lea edi, [rax + r13]
    rdi = t837;

    // 0x1407fb28a: inc edi
    rdi = t838;

    // 0x1407fb28c: mov eax, edx
    rax = t836;

    // 0x1407fb28e: and eax, 1
    rax = t839;

    // 0x1407fb291: add eax, eax
    rax = t840;

    // 0x1407fb293: mov ebx, edi
    rbx = t838;

    // 0x1407fb295: sub edi, eax
    rdi = t841;

    // 0x1407fb297: mov r13d, esi
    r13 = t803;

    // 0x1407fb29a: shr r13d, 0xb
    r13 = t842;

    // 0x1407fb29e: mov eax, esi
    rax = t803;

    // 0x1407fb2a0: shl eax, 5
    rax = t843;

    // 0x1407fb2a3: and r13d, 0x1f
    r13 = t844;

    // 0x1407fb2a7: or r13d, eax
    r13 = t845;

    // 0x1407fb2aa: and ebx, r9d
    rbx = t846;

    // 0x1407fb2b0: mov eax, r13d
    rax = t845;

    // 0x1407fb2b3: adc ax, 0
    rax = t847;

    // 0x1407fb2b7: and edi, r9d
    rdi = t848;

    // 0x1407fb2bc: sbb ax, 0
    rax = t849;

    // 0x1407fb2c0: shl eax, 0x13
    rax = t850;

    // 0x1407fb2c3: or eax, edi
    rax = t851;

    // 0x1407fb2c5: shr eax, cl
    rax = t852;

    // 0x1407fb2c7: lea ecx, [rax + rdx]
    rcx = t853;

    // 0x1407fb2ca: and edx, eax
    rdx = t854;

    // 0x1407fb2cc: add edx, edx
    rdx = t855;

    // 0x1407fb2ce: mov r10d, ecx
    r10 = t853;

    // 0x1407fb2d1: sub ecx, edx
    rcx = t856;

    // 0x1407fb2d3: mov ebx, esi
    rbx = t803;

    // 0x1407fb2d5: shr ebx, 0xa
    rbx = t857;

    // 0x1407fb2d8: shl esi, 6
    rsi = t858;

    // 0x1407fb2db: and ebx, 0x3f
    rbx = t859;

    // 0x1407fb2de: or ebx, esi
    rbx = t860;

    // 0x1407fb2e0: mov edi, eax
    rdi = t852;

    // 0x1407fb2e2: mov edx, eax
    rdx = t852;

    // 0x1407fb2e4: shr eax, 0x12
    rax = t861;

    // 0x1407fb2e7: and eax, ebx
    rax = t862;

    // 0x1407fb2ee: and edi, esi
    rdi = t863;

    // 0x1407fb2f0: and r10d, esi
    r10 = t864;

    // 0x1407fb2f3: mov ebx, ecx
    rbx = t856;

    // 0x1407fb2f5: and ebx, esi
    rbx = t865;

    // 0x1407fb2fd: mov r8d, ecx
    r8 = t856;

    // 0x1407fb300: and r8d, 1
    r8 = t866;

    // 0x1407fb304: add r8d, r8d
    r8 = t867;

    // 0x1407fb307: lea esi, [rcx + 1]
    rsi = t868;

    // 0x1407fb30a: and esi, r11d
    rsi = t869;

    // 0x1407fb30d: neg r8d
    r8 = t870;

    // 0x1407fb310: shr edx, 0x13
    rdx = t871;

    // 0x1407fb319: seta r9b
    r9 = t872;

    // 0x1407fb322: lea ecx, [rcx + r8 + 1]
    rcx = t873;

    // 0x1407fb327: seta dil
    rdi = t874;

    // 0x1407fb32b: and ecx, r11d
    rcx = t875;

    // 0x1407fb330: adc di, ax
    rdi = t876;

    // 0x1407fb333: add edx, r13d
    rdx = t877;

    // 0x1407fb339: adc dx, r9w
    rdx = t878;

    // 0x1407fb33d: sub edx, edi
    rdx = t879;

    // 0x1407fb33f: shl edx, 0x13
    rdx = t880;

    // 0x1407fb342: or ecx, edx
    rcx = t881;

    // 0x1407fb344: shr edx, 0x14
    rdx = t882;

    // 0x1407fb351: imul rdx, rax
    rdx = t883;

    // 0x1407fb355: and ecx, r15d
    rcx = t884;

    // 0x1407fb358: imul rax, rcx, 0x2aa2be07
    rax = t885;

    // 0x1407fb35f: add rax, rdx
    rax = t886;

    // 0x1407fb368: lea edx, [rax + r8]
    rdx = t887;

    // 0x1407fb36c: mov esi, edx
    rsi = t887;

    // 0x1407fb36e: shl esi, 0xd
    rsi = t888;

    // 0x1407fb371: mov ecx, esi
    rcx = t888;

    // 0x1407fb373: and ecx, edx
    rcx = t889;

    // 0x1407fb375: add ecx, ecx
    rcx = t890;

    // 0x1407fb377: mov ebx, eax
    rbx = t891;

    // 0x1407fb379: sub ebx, ecx
    rbx = t892;

    // 0x1407fb37b: mov ecx, edx
    rcx = t887;

    // 0x1407fb37d: shr edx, 5
    rdx = t893;

    // 0x1407fb385: and edx, edi
    rdx = t894;

    // 0x1407fb387: and ecx, r11d
    rcx = t895;

    // 0x1407fb38a: mov edi, ecx
    rdi = t895;

    // 0x1407fb38c: shr edi, 0x12
    rdi = t896;

    // 0x1407fb38f: mov r13, rax
    r13 = v13910;

    // 0x1407fb392: shr r13, 0x13
    r13 = t897;

    // 0x1407fb399: adc r13w, 0
    r13 = t898;

    // 0x1407fb39e: lea edi, [rdi + r13*2]
    rdi = t899;

    // 0x1407fb3a8: add edi, r8d
    rdi = t900;

    // 0x1407fb3ab: lea r8d, [rax + rsi]
    r8 = t901;

    // 0x1407fb3af: add r8d, 0x13405
    r8 = t902;

    // 0x1407fb3bc: and r10d, esi
    r10 = t903;

    // 0x1407fb3bf: add r10d, ebx
    r10 = t904;

    // 0x1407fb3c2: mov eax, edi
    rax = t900;

    // 0x1407fb3c4: shl eax, 0xd
    rax = t905;

    // 0x1407fb3c7: or eax, edx
    rax = t906;

    // 0x1407fb3c9: and edi, edx
    rdi = t907;

    // 0x1407fb3d1: add r9d, r10d
    r9 = t908;

    // 0x1407fb3d4: mov edx, r9d
    rdx = t908;

    // 0x1407fb3d7: and edx, r11d
    rdx = t909;

    // 0x1407fb3da: mov esi, edx
    rsi = t909;

    // 0x1407fb3dc: shr esi, 0x11
    rsi = t910;

    // 0x1407fb3df: shr eax, 1
    rax = t911;

    // 0x1407fb3e1: and r8d, r11d
    r8 = t912;

    // 0x1407fb3e7: adc di, 0
    rdi = t913;

    // 0x1407fb3ee: adc ax, r13w
    rax = t914;

    // 0x1407fb3f2: sub eax, edi
    rax = t915;

    // 0x1407fb3f4: lea ebx, [rsi + rax*4]
    rbx = t916;

    // 0x1407fb3fc: add ebx, ecx
    rbx = t917;

    // 0x1407fb403: and ebx, ecx
    rbx = t918;

    // 0x1407fb405: and r9d, ebx
    r9 = t919;

    // 0x1407fb408: add r9d, r9d
    r9 = t920;

    // 0x1407fb40b: lea r15d, [rbx + r10]
    r15 = t921;

    // 0x1407fb40f: add r15d, 0x13405
    r15 = t922;

    // 0x1407fb416: mov edx, r15d
    rdx = t922;

    // 0x1407fb419: sub edx, r9d
    rdx = t923;

    // 0x1407fb41c: mov ecx, edx
    rcx = t923;

    // 0x1407fb41e: and ecx, r11d
    rcx = t924;

    // 0x1407fb421: mov r9d, edx
    r9 = t923;

    // 0x1407fb424: and r9d, r14d
    r9 = t925;

    // 0x1407fb427: shl r9d, 5
    r9 = t926;

    // 0x1407fb42b: mov esi, edx
    rsi = t923;

    // 0x1407fb42d: shl esi, 5
    rsi = t927;

    // 0x1407fb436: and esi, r13d
    rsi = t928;

    // 0x1407fb439: or esi, r9d
    rsi = t929;

    // 0x1407fb43c: mov edi, esi
    rdi = t929;

    // 0x1407fb43e: and edi, edx
    rdi = t930;

    // 0x1407fb440: add edi, edi
    rdi = t931;

    // 0x1407fb442: mov r8d, edx
    r8 = t923;

    // 0x1407fb445: shr r8d, 0xd
    r8 = t932;

    // 0x1407fb449: and r8d, 0x1f
    r8 = t933;

    // 0x1407fb44d: mov r10d, ecx
    r10 = t924;

    // 0x1407fb450: shr r10d, 0x12
    r10 = t934;

    // 0x1407fb454: and r15d, r11d
    r15 = t935;

    // 0x1407fb45a: adc ax, 0
    rax = t936;

    // 0x1407fb461: sbb ax, 0
    rax = t937;

    // 0x1407fb465: lea r15d, [r10 + rax*2]
    r15 = t938;

    // 0x1407fb469: add r15d, 0x3182
    r15 = t939;

    // 0x1407fb470: and r14d, r15d
    r14 = t940;

    // 0x1407fb473: shl r14d, 5
    r14 = t941;

    // 0x1407fb47a: adc r14d, r8d
    r14 = t942;

    // 0x1407fb482: add eax, ebx
    rax = t943;

    // 0x1407fb484: mov ebx, eax
    rbx = t943;

    // 0x1407fb486: shl ebx, 6
    rbx = t944;

    // 0x1407fb489: and ebx, r13d
    rbx = t945;

    // 0x1407fb48c: add ebx, r14d
    rbx = t946;

    // 0x1407fb48f: mov r8d, ebx
    r8 = t946;

    // 0x1407fb492: shl r8d, 0x12
    r8 = t947;

    // 0x1407fb496: or r8d, esi
    r8 = t948;

    // 0x1407fb499: add r8d, edx
    r8 = t949;

    // 0x1407fb49c: mov edx, r8d
    rdx = t949;

    // 0x1407fb49f: sub edx, edi
    rdx = t950;

    // 0x1407fb4a1: mov esi, ebx
    rsi = t946;

    // 0x1407fb4a3: and ebx, r15d
    rbx = t951;

    // 0x1407fb4a6: and edx, r11d
    rdx = t952;

    // 0x1407fb4a9: shr esi, 1
    rsi = t953;

    // 0x1407fb4ab: and r8d, r11d
    r8 = t954;

    // 0x1407fb4b1: adc bx, 0
    rbx = t955;

    // 0x1407fb4b8: adc si, ax
    rsi = t956;

    // 0x1407fb4bb: sub esi, ebx
    rsi = t957;

    // 0x1407fb4bd: shl esi, 0x13
    rsi = t958;

    // 0x1407fb4c0: or edx, esi
    rdx = t959;

    // 0x1407fb4c7: and edx, eax
    rdx = t960;

    // 0x1407fb4c9: shr esi, 0x14
    rsi = t961;

    // 0x1407fb4d6: imul rsi, rax
    rsi = t962;

    // 0x1407fb4da: imul rdi, rdx, 0x4280bf31
    rdi = t963;

    // 0x1407fb4e1: add rdi, rsi
    rdi = t964;

    // 0x1407fb4e4: mov eax, edi
    rax = t965;

    // 0x1407fb4e6: and eax, r11d
    rax = t966;

    // 0x1407fb4ee: add edx, edi
    rdx = t967;

    // 0x1407fb4f0: mov ecx, edx
    rcx = t967;

    // 0x1407fb4f2: mov r10d, edx
    r10 = t967;

    // 0x1407fb4f5: and ecx, r11d
    rcx = t968;

    // 0x1407fb4f8: mov esi, ecx
    rsi = t968;

    // 0x1407fb4fa: shr esi, 0x10
    rsi = t969;

    // 0x1407fb4fd: shr rdi, 0x13
    rdi = t970;

    // 0x1407fb50d: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v7954;

    // 0x1407fb514: lea rcx, [rcx + rax]
    rcx = t971;

    // 0x1407fb518: adc di, 0
    rdi = t972;

    // 0x1407fb521: add edi, eax
    rdi = t973;

    // 0x1407fb523: lea eax, [rdi*8]
    rax = t974;

    // 0x1407fb52a: mov r14, rdi
    r14 = v14717;

    // 0x1407fb52d: add eax, esi
    rax = t975;

    // 0x1407fb52f: mov ebx, eax
    rbx = t975;

    // 0x1407fb531: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5580;

    // 0x1407fb538: lea edx, [rax + rdi]
    rdx = t976;

    // 0x1407fb53b: and al, dil
    rax = t977;

    // 0x1407fb53e: mov r11, rdi
    r11 = v14741;

    // 0x1407fb541: add al, al
    rax = t978;

    // 0x1407fb543: mov edi, edx
    rdi = t976;

    // 0x1407fb545: sub dl, al
    rdx = t979;

    // 0x1407fb547: mov eax, r11d
    rax = t980;

    // 0x1407fb54a: shr al, 4
    rax = t981;

    // 0x1407fb54d: mov r8d, r14d
    r8 = t973;

    // 0x1407fb550: shr r8b, 1
    r8 = t982;

    // 0x1407fb553: and r8b, al
    r8 = t983;

    // 0x1407fb55b: and eax, r14d
    rax = t984;

    // 0x1407fb55e: and bl, 0x1f
    rbx = t985;

    // 0x1407fb561: and dil, 0x1f
    rdi = t986;

    // 0x1407fb565: mov r9d, r11d
    r9 = t987;

    // 0x1407fb568: mov r15, r11
    r15 = v14753;

    // 0x1407fb56b: shr r9b, 5
    r9 = t988;

    // 0x1407fb56f: mov r11d, r14d
    r11 = t973;

    // 0x1407fb572: shr r11b, 2
    r11 = t989;

    // 0x1407fb579: adc r11b, r9b
    r11 = t990;

    // 0x1407fb57c: and dl, 0x1f
    rdx = t991;

    // 0x1407fb582: sbb r11b, r8b
    r11 = t992;

    // 0x1407fb585: shl r11b, 5
    r11 = t993;

    // 0x1407fb589: or r11b, dl
    r11 = t994;

    // 0x1407fb5ae: mov edi, eax
    rdi = t984;

    // 0x1407fb5b0: shr edi, 5
    rdi = t995;

    // 0x1407fb5b3: shl esi, 8
    rsi = t996;

    // 0x1407fb5b6: or esi, edi
    rsi = t997;

    // 0x1407fb5b8: shl r14d, 0xb
    r14 = t998;

    // 0x1407fb5bc: or r14d, esi
    r14 = t999;

    // 0x1407fb5bf: mov esi, r10d
    rsi = t967;

    // 0x1407fb5c2: shl esi, 8
    rsi = t1000;

    // 0x1407fb5ca: and esi, eax
    rsi = t1001;

    // 0x1407fb5d1: and r14d, eax
    r14 = t1002;

    // 0x1407fb5d4: or r14d, esi
    r14 = t1003;

    // 0x1407fb5e3: and eax, r15d
    rax = t1004;

    // 0x1407fb5ed: mov esi, edi
    rsi = t995;

    // 0x1407fb5ef: and esi, eax
    rsi = t1005;

    // 0x1407fb5f1: add esi, esi
    rsi = t1006;

    // 0x1407fb5f3: mov ebx, esi
    rbx = t1006;

    // 0x1407fb5f5: lea esi, [r14 + rax]
    rsi = t1007;

    // 0x1407fb5f9: mov edi, esi
    rdi = t1007;

    // 0x1407fb5fb: sub esi, ebx
    rsi = t1008;

    // 0x1407fb5fd: mov r8d, r10d
    r8 = t967;

    // 0x1407fb607: mov ebx, r10d
    rbx = t967;

    // 0x1407fb60a: shr ebx, 0xb
    rbx = t1009;

    // 0x1407fb60d: shl r8d, 5
    r8 = t1010;

    // 0x1407fb611: and ebx, 0x1f
    rbx = t1011;

    // 0x1407fb614: or ebx, r8d
    rbx = t1012;

    // 0x1407fb620: mov r8d, r14d
    r8 = t1003;

    // 0x1407fb628: and r8d, eax
    r8 = t1013;

    // 0x1407fb62b: and edi, eax
    rdi = t1014;

    // 0x1407fb630: adc bx, 0
    rbx = t1015;

    // 0x1407fb634: and esi, eax
    rsi = t1016;

    // 0x1407fb638: sbb bx, 0
    rbx = t1017;

    // 0x1407fb63c: mov rax, qword ptr [rbp - 0x200]
    rax = v8093;

    // 0x1407fb643: mov edi, dword ptr [rbp - 0x15c]
    rdi = t420;

    // 0x1407fb64c: shl ebx, 0x13
    rbx = t1018;

    // 0x1407fb64f: or ebx, esi
    rbx = t1019;

    // 0x1407fb65b: mov rax, qword ptr [rbp - 0x80]
    rax = v6134;

    // 0x1407fb65f: mov rsi, rax
    rsi = v15218;

    // 0x1407fb662: xor rsi, rdi
    rsi = t1020;

    // 0x1407fb665: imul rsi, rdi
    rsi = t1021;

    // 0x1407fb669: mov rcx, rsi
    rcx = v15229;

    // 0x1407fb66c: shr rcx, 0x3c
    rcx = t1022;

    // 0x1407fb670: mov r9, rsi
    r9 = v15229;

    // 0x1407fb673: shr r9, 0x20
    r9 = t1023;

    // 0x1407fb677: shr r9, cl
    r9 = t1024;

    // 0x1407fb67a: xor r9, rsi
    r9 = t1025;

    // 0x1407fb687: mov r10, rax
    r10 = v15218;

    // 0x1407fb68a: xor r10, r8
    r10 = t1026;

    // 0x1407fb68d: imul r10, r8
    r10 = t1027;

    // 0x1407fb691: mov rcx, r10
    rcx = v15276;

    // 0x1407fb694: shr rcx, 0x3c
    rcx = t1028;

    // 0x1407fb698: mov rsi, r10
    rsi = v15276;

    // 0x1407fb69b: shr rsi, 0x20
    rsi = t1029;

    // 0x1407fb69f: shr rsi, cl
    rsi = t1030;

    // 0x1407fb6a2: imul r9, rdi
    r9 = t1031;

    // 0x1407fb6a6: xor rsi, r10
    rsi = t1032;

    // 0x1407fb6a9: imul rsi, r8
    rsi = t1033;

    // 0x1407fb6b7: mov r8, rax
    r8 = v15218;

    // 0x1407fb6ba: mov r13, rax
    r13 = v15218;

    // 0x1407fb6bd: xor r8, rdi
    r8 = t1034;

    // 0x1407fb6c0: imul r8, rdi
    r8 = t1035;

    // 0x1407fb6c4: mov rcx, r8
    rcx = v15333;

    // 0x1407fb6c7: shr rcx, 0x3c
    rcx = t1036;

    // 0x1407fb6cb: mov r10, r8
    r10 = v15333;

    // 0x1407fb6ce: shr r10, 0x20
    r10 = t1037;

    // 0x1407fb6d2: shr r10, cl
    r10 = t1038;

    // 0x1407fb6d5: xor r10, r8
    r10 = t1039;

    // 0x1407fb6d8: imul r10, rdi
    r10 = t1040;

    // 0x1407fb6dc: xor rsi, r9
    rsi = t1041;

    // 0x1407fb6e9: sub r15, rsi
    r15 = t1042;

    // 0x1407fb6ec: xor r10, r9
    r10 = t1043;

    // 0x1407fb6fe: mov rax, qword ptr [rbp - 0x1f0]
    rax = v8873;

    // 0x1407fb705: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v8894;

    // 0x1407fb70c: mov rax, qword ptr [rcx + rax]
    rax = t1044;

    // 0x1407fb71e: mov rax, qword ptr [rbp - 0x1d0]
    rax = v9066;

    // 0x1407fb729: sete dl
    rdx = t1045;

    // 0x1407fb73e: mov rax, r13
    rax = v15324;

    // 0x1407fb741: mov rdx, r13
    rdx = v15324;

    // 0x1407fb744: xor rax, r10
    rax = t1046;

    // 0x1407fb747: imul rax, r10
    rax = t1047;

    // 0x1407fb74b: mov rcx, rax
    rcx = v15467;

    // 0x1407fb74e: shr rcx, 0x3c
    rcx = t1048;

    // 0x1407fb752: mov r13, rax
    r13 = v15467;

    // 0x1407fb755: shr r13, 0x20
    r13 = t1049;

    // 0x1407fb759: shr r13, cl
    r13 = t1050;

    // 0x1407fb75c: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v9197;

    // 0x1407fb763: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v9224;

    // 0x1407fb76e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10330;

    // 0x1407fb776: xor r13, rax
    r13 = t1051;

    // 0x1407fb779: imul r13, r10
    r13 = t1052;

    // 0x1407fb77d: xor r13, r9
    r13 = t1053;

    // 0x1407fb78a: xor rax, r13
    rax = t1054;

    // 0x1407fb791: setne r10b
    r10 = t1055;

    // 0x1407fb79f: mov r8, rdx
    r8 = v15458;

    // 0x1407fb7a2: xor r8, rax
    r8 = t1056;

    // 0x1407fb7a5: imul r8, rax
    r8 = t1057;

    // 0x1407fb7a9: mov rcx, r8
    rcx = v15568;

    // 0x1407fb7ac: shr rcx, 0x3c
    rcx = t1058;

    // 0x1407fb7b0: mov r12, r8
    r12 = v15568;

    // 0x1407fb7b3: shr r12, 0x20
    r12 = t1059;

    // 0x1407fb7b7: shr r12, cl
    r12 = t1060;

    // 0x1407fb7ba: mov rdx, qword ptr [rbp - 8]
    rdx = v13355;

    // 0x1407fb7c2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15114;

    // 0x1407fb7ca: xor r12, r8
    r12 = t1061;

    // 0x1407fb7cd: imul r12, rax
    r12 = t1062;

    // 0x1407fb7d1: xor r12, r9
    r12 = t1063;

    // 0x1407fb7de: xor rax, r12
    rax = t1064;

    // 0x1407fb7e8: setne bl
    rbx = t1065;

    // 0x1407fb7f5: mov rax, qword ptr [rbp - 0x40]
    rax = v5619;

    // 0x1407fb7f9: mov r11, rax
    r11 = v15654;

    // 0x1407fb7fc: xor r11, r9
    r11 = v15652;

    // 0x1407fb803: mov rcx, r11
    rcx = v15665;

    // 0x1407fb80a: mov r8, r11
    r8 = v15665;

    // 0x1407fb81e: mov r13, rax
    r13 = v15654;

    // 0x1407fb821: mov r14, rax
    r14 = v15654;

    // 0x1407fb824: xor r13, r12
    r13 = v15694;

    // 0x1407fb82b: mov rcx, r13
    rcx = v15707;

    // 0x1407fb832: mov rdx, r13
    rdx = v15707;

    // 0x1407fb84a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3353;

    // 0x1407fb851: mov ecx, eax
    rcx = t60;

    // 0x1407fb853: or cl, byte ptr [rbp - 0x60]
    rcx = t1066;

    // 0x1407fb856: or bl, r10b
    rbx = t1067;

    // 0x1407fb859: or bl, cl
    rbx = t1068;

    // 0x1407fb85b: movzx eax, bl
    rax = t1069;

    // 0x1407fb85e: and eax, 1
    rax = t1070;

    // 0x1407fb865: imul r15, rax
    r15 = t1071;

    // 0x1407fb869: mov rax, qword ptr [rbp - 0xa0]
    rax = v2818;

    // 0x1407fb872: mov r11, qword ptr [rbp - 0x70]
    r11 = v3417;

    // 0x1407fb87d: mov rax, qword ptr [rbp - 0x178]
    rax = v5515;

    // 0x1407fb884: add rax, rsi
    rax = t1072;

    // 0x1407fb88b: add rsi, r15
    rsi = t1073;

    // 0x1407fb898: sub rax, rsi
    rax = t1074;

    // 0x1407fb89b: imul rax, rcx
    rax = v15865;

    // 0x1407fb89f: mov r12, rax
    r12 = v15873;

    // 0x1407fb8c2: mov r9, r14
    r9 = v15698;

    // 0x1407fb8c5: xor r9, r8
    r9 = v15905;

    // 0x1407fb8cc: mov rcx, r9
    rcx = v15916;

    // 0x1407fb8d3: mov r10, r9
    r10 = v15916;

    // 0x1407fb8e7: mov rax, r11
    rax = v15814;

    // 0x1407fb90b: mov r10, r14
    r10 = v15698;

    // 0x1407fb90e: xor r10, r9
    r10 = v15991;

    // 0x1407fb915: mov rcx, r10
    rcx = v16002;

    // 0x1407fb91c: mov r11, r10
    r11 = v16002;

    // 0x1407fb94a: mov r9, rcx
    r9 = v16070;

    // 0x1407fb95b: mov r8, r14
    r8 = v15698;

    // 0x1407fb95e: xor r8, rdi
    r8 = v16090;

    // 0x1407fb965: mov rcx, r8
    rcx = v16101;

    // 0x1407fb96c: mov r10, r8
    r10 = v16101;

    // 0x1407fb984: mov rcx, r10
    rcx = v16141;

    // 0x1407fb987: sub rcx, rsi
    rcx = t1075;

    // 0x1407fb98a: sub rcx, r12
    rcx = t1076;

    // 0x1407fb997: add rbx, rcx
    rbx = t1077;

    // 0x1407fb9a4: mov r8, r14
    r8 = v15698;

    // 0x1407fb9a7: xor r8, rdi
    r8 = v16187;

    // 0x1407fb9ae: mov rcx, r8
    rcx = v16198;

    // 0x1407fb9b5: mov r10, r8
    r10 = v16198;

    // 0x1407fb9bf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8997;

    // 0x1407fb9e5: mov rcx, r10
    rcx = v16258;

    // 0x1407fb9e8: sub rcx, rsi
    rcx = t1078;

    // 0x1407fb9ef: sub rcx, r12
    rcx = t1079;

    // 0x1407fb9f2: sub rcx, rbx
    rcx = v16301;

    // 0x1407fb9ff: add rdi, rcx
    rdi = t1080;

    // 0x1407fba02: imul rdi, rdx
    rdi = v16319;

    // 0x1407fba06: lea r8, [r12 + rbx]
    r8 = v15877;

    // 0x1407fba0a: lea r10, [rsi + r8]
    r10 = t1081;

    // 0x1407fba0e: add r10, rdi
    r10 = t1082;

    // 0x1407fba1b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5567;

    // 0x1407fba22: mov r13, r14
    r13 = v16345;

    // 0x1407fba25: xor r13, r12
    r13 = t1083;

    // 0x1407fba28: imul r13, r12
    r13 = t1084;

    // 0x1407fba2c: mov rcx, r13
    rcx = v16356;

    // 0x1407fba2f: shr rcx, 0x3c
    rcx = t1085;

    // 0x1407fba33: mov r11, r13
    r11 = v16356;

    // 0x1407fba36: shr r11, 0x20
    r11 = t1086;

    // 0x1407fba3a: shr r11, cl
    r11 = t1087;

    // 0x1407fba47: sub r9, r10
    r9 = t1088;

    // 0x1407fba4a: xor r11, r13
    r11 = t1089;

    // 0x1407fba4d: imul r11, r12
    r11 = t1090;

    // 0x1407fba5b: mov r12, r14
    r12 = v16345;

    // 0x1407fba5e: xor r12, r10
    r12 = t1091;

    // 0x1407fba61: imul r12, r10
    r12 = t1092;

    // 0x1407fba65: mov rcx, r12
    rcx = v16417;

    // 0x1407fba68: shr rcx, 0x3c
    rcx = t1093;

    // 0x1407fba6c: mov r13, r12
    r13 = v16417;

    // 0x1407fba6f: shr r13, 0x20
    r13 = t1094;

    // 0x1407fba73: shr r13, cl
    r13 = t1095;

    // 0x1407fba76: xor r13, r12
    r13 = t1096;

    // 0x1407fba79: imul r13, r10
    r13 = t1097;

    // 0x1407fba7d: xor r13, r11
    r13 = t1098;

    // 0x1407fba8a: xor r10, r13
    r10 = t1099;

    // 0x1407fba97: mov rax, r14
    rax = v16345;

    // 0x1407fba9a: xor rax, r13
    rax = t1100;

    // 0x1407fba9d: imul rax, r13
    rax = t1101;

    // 0x1407fbaa1: mov rcx, rax
    rcx = v16484;

    // 0x1407fbaa4: shr rcx, 0x3c
    rcx = t1102;

    // 0x1407fbaa8: mov r12, rax
    r12 = v16484;

    // 0x1407fbaab: shr r12, 0x20
    r12 = t1103;

    // 0x1407fbaaf: shr r12, cl
    r12 = t1104;

    // 0x1407fbab2: xor r12, rax
    r12 = t1105;

    // 0x1407fbab5: imul r12, r13
    r12 = t1106;

    // 0x1407fbab9: xor r12, r11
    r12 = t1107;

    // 0x1407fbac6: mov rax, r14
    rax = v16345;

    // 0x1407fbac9: xor rax, rdx
    rax = t1108;

    // 0x1407fbacc: imul rax, rdx
    rax = t1109;

    // 0x1407fbad0: mov rcx, rax
    rcx = v16542;

    // 0x1407fbad3: shr rcx, 0x3c
    rcx = t1110;

    // 0x1407fbad7: mov r13, rax
    r13 = v16542;

    // 0x1407fbada: shr r13, 0x20
    r13 = t1111;

    // 0x1407fbade: shr r13, cl
    r13 = t1112;

    // 0x1407fbaeb: xor rcx, r12
    rcx = t1113;

    // 0x1407fbaee: or rcx, r10
    rcx = t1114;

    // 0x1407fbaf1: xor r13, rax
    r13 = t1115;

    // 0x1407fbaf4: imul r13, rdx
    r13 = t1116;

    // 0x1407fbaf8: xor r13, r11
    r13 = t1117;

    // 0x1407fbb05: xor rax, r13
    rax = t1118;

    // 0x1407fbb08: mov r12, qword ptr [rbp - 0x10]
    r12 = v6057;

    // 0x1407fbb20: or rax, rcx
    rax = t1119;

    // 0x1407fbb28: sete al
    rax = t1120;

    // 0x1407fbb2e: mov r12, rax
    r12 = v16653;

    // 0x1407fbb3b: mov rdx, r14
    rdx = v16345;

    // 0x1407fbb3e: xor rdx, rax
    rdx = t1121;

    // 0x1407fbb41: imul rdx, rax
    rdx = t1122;

    // 0x1407fbb45: mov rcx, rdx
    rcx = v16673;

    // 0x1407fbb48: shr rcx, 0x3c
    rcx = t1123;

    // 0x1407fbb4c: mov r13, rdx
    r13 = v16673;

    // 0x1407fbb4f: shr r13, 0x20
    r13 = t1124;

    // 0x1407fbb53: shr r13, cl
    r13 = t1125;

    // 0x1407fbb56: xor r13, rdx
    r13 = t1126;

    // 0x1407fbb59: imul r13, rax
    r13 = t1127;

    // 0x1407fbb5d: xor r13, r11
    r13 = t1128;

    // 0x1407fbb67: mov rax, r13
    rax = v16713;

    // 0x1407fbb6a: sub rax, rsi
    rax = t1129;

    // 0x1407fbb6d: sub rax, qword ptr [rbp - 0x30]
    rax = t1130;

    // 0x1407fbb71: sub rax, rbx
    rax = v16741;

    // 0x1407fbb74: sub rax, rdi
    rax = t1131;

    // 0x1407fbb77: sub rax, r9
    rax = v16757;

    // 0x1407fbb84: add rcx, rax
    rcx = t1132;

    // 0x1407fbb87: add r15, qword ptr [rbp - 0x68]
    r15 = t1133;

    // 0x1407fbb8b: add r15, r8
    r15 = t1134;

    // 0x1407fbb8e: add r15, rdi
    r15 = t1135;

    // 0x1407fbb91: add r15, r9
    r15 = v16799;

    // 0x1407fbb9e: add rax, r15
    rax = t1136;

    // 0x1407fbba9: add rax, rcx
    rax = v16817;

    // 0x1407fbbba: mov r14, qword ptr [rbp - 0x78]
    r14 = v8141;

    // 0x1407fbbbe: mov rax, r14
    rax = v16861;

    // 0x1407fbbc1: imul rax, rbx
    rax = t1137;

    // 0x1407fbbc7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15632;

    // 0x1407fbbce: or rdx, qword ptr [rbp - 0x20]
    rdx = t1138;

    // 0x1407fbbd2: sete cl
    rcx = t1139;

    // 0x1407fbbd5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15437;

    // 0x1407fbbd9: and edx, ecx
    rdx = t1140;

    // 0x1407fbbdf: mov r10, r14
    r10 = v16861;

    // 0x1407fbbe2: imul r10, rdx
    r10 = t1141;

    // 0x1407fbbf4: imul rdx, r10
    rdx = t1142;

    // 0x1407fbbf8: add rdx, rax
    rdx = t1143;

    // 0x1407fbc05: mov r8, qword ptr [rbp - 0x228]
    r8 = v5541;

    // 0x1407fbc0c: imul rax, r8
    rax = t1144;

    // 0x1407fbc10: mov esi, eax
    rsi = t1145;

    // 0x1407fbc12: imul rsi, rbx
    rsi = t1146;

    // 0x1407fbc16: imul rcx, r14
    rcx = t1147;

    // 0x1407fbc1d: imul rbx, r10
    rbx = t1148;

    // 0x1407fbc21: add rbx, rcx
    rbx = t1149;

    // 0x1407fbc24: mov r9, qword ptr [rbp - 0x98]
    r9 = v16229;

    // 0x1407fbc2b: mov rcx, r9
    rcx = v16968;

    // 0x1407fbc2e: or rcx, qword ptr [rbp - 0x70]
    rcx = v16970;

    // 0x1407fbc32: mov r15, qword ptr [rbp - 0x60]
    r15 = v16070;

    // 0x1407fbc36: or r12, r15
    r12 = v16979;

    // 0x1407fbc39: or r12, rcx
    r12 = v16972;

    // 0x1407fbc3c: add rsi, rbx
    rsi = t1150;

    // 0x1407fbc3f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5619;

    // 0x1407fbc43: add rcx, rbx
    rcx = v16960;

    // 0x1407fbc46: add rbx, qword ptr [rbp - 0x230]
    rbx = t1151;

    // 0x1407fbc4d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3353;

    // 0x1407fbc54: imul rsi, rdi
    rsi = t1152;

    // 0x1407fbc58: add rdx, rsi
    rdx = t1153;

    // 0x1407fbc5b: sub rcx, rsi
    rcx = t1154;

    // 0x1407fbc5e: sub rbx, rsi
    rbx = t1155;

    // 0x1407fbc61: mov r11, qword ptr [rbp - 0x38]
    r11 = v15816;

    // 0x1407fbc65: imul rcx, r11
    rcx = v17035;

    // 0x1407fbc69: add rdx, rcx
    rdx = t1156;

    // 0x1407fbc6c: sub rbx, rcx
    rbx = t1157;

    // 0x1407fbc6f: imul rbx, r12
    rbx = v17065;

    // 0x1407fbc77: add rbx, rdx
    rbx = t1158;

    // 0x1407fbca2: mov rcx, r8
    rcx = v16932;

    // 0x1407fbca5: imul rcx, r13
    rcx = t1159;

    // 0x1407fbca9: add rdx, rcx
    rdx = t1160;

    // 0x1407fbcaf: imul r13, r8
    r13 = t1161;

    // 0x1407fbcb3: imul rdx, r11
    rdx = v17123;

    // 0x1407fbcb7: add rax, rdx
    rax = t1162;

    // 0x1407fbcba: sub r13, rdx
    r13 = t1163;

    // 0x1407fbcbd: imul r13, r12
    r13 = v17154;

    // 0x1407fbcc1: add r13, rax
    r13 = t1164;

    // 0x1407fbcce: mov rax, r14
    rax = v16861;

    // 0x1407fbcd1: imul rax, r8
    rax = t1165;

    // 0x1407fbce3: mov rcx, r10
    rcx = v16910;

    // 0x1407fbced: imul rdx, r10
    rdx = t1166;

    // 0x1407fbcf1: add rdx, rax
    rdx = t1167;

    // 0x1407fbcfe: imul r10, qword ptr [rbp - 0x168]
    r10 = t1168;

    // 0x1407fbd06: mov eax, r10d
    rax = t1169;

    // 0x1407fbd09: imul rax, r8
    rax = t1170;

    // 0x1407fbd0d: imul rsi, r14
    rsi = t1171;

    // 0x1407fbd14: imul r8, rcx
    r8 = t1172;

    // 0x1407fbd18: add r8, rsi
    r8 = t1173;

    // 0x1407fbd1b: add rax, r8
    rax = t1174;

    // 0x1407fbd1e: add r8, qword ptr [rbp - 0x238]
    r8 = t1175;

    // 0x1407fbd25: mov rcx, rdi
    rcx = v17021;

    // 0x1407fbd28: imul rax, rdi
    rax = t1176;

    // 0x1407fbd2c: add rdx, rax
    rdx = t1177;

    // 0x1407fbd2f: sub r8, rax
    r8 = t1178;

    // 0x1407fbd32: mov rdi, r11
    rdi = v17051;

    // 0x1407fbd35: or rdi, r15
    rdi = v17285;

    // 0x1407fbd3f: or rdi, qword ptr [rbp - 0x70]
    rdi = v17294;

    // 0x1407fbd43: mov r11, rdi
    r11 = v17312;

    // 0x1407fbd46: mov r12, qword ptr [rbp - 0x18]
    r12 = v16660;

    // 0x1407fbd4a: or r11, r12
    r11 = v17319;

    // 0x1407fbd4d: imul r8, r11
    r8 = v17277;

    // 0x1407fbd51: add r8, rdx
    r8 = t1179;

    // 0x1407fbd5e: mov rax, r14
    rax = v16861;

    // 0x1407fbd61: imul rax, rdx
    rax = t1180;

    // 0x1407fbd6f: imul r9, r14
    r9 = t1181;

    // 0x1407fbd73: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5567;

    // 0x1407fbd7a: add rsi, r9
    rsi = t1182;

    // 0x1407fbd7d: imul rdx, qword ptr [rbp - 0x188]
    rdx = t1183;

    // 0x1407fbd85: add rdx, r9
    rdx = t1184;

    // 0x1407fbd88: mov r9, rsi
    r9 = v17358;

    // 0x1407fbd8b: imul r9, qword ptr [rbp - 0x28]
    r9 = t1185;

    // 0x1407fbd90: add rax, r9
    rax = t1186;

    // 0x1407fbd93: sub rdx, r9
    rdx = t1187;

    // 0x1407fbd96: sub rsi, r9
    rsi = t1188;

    // 0x1407fbd99: imul rdx, rcx
    rdx = t1189;

    // 0x1407fbd9d: add rax, rdx
    rax = t1190;

    // 0x1407fbda0: mov rcx, rsi
    rcx = v17400;

    // 0x1407fbda3: sub rcx, rdx
    rcx = t1191;

    // 0x1407fbda6: imul rcx, r11
    rcx = v17422;

    // 0x1407fbdaa: add rcx, rax
    rcx = t1192;

    // 0x1407fbdb4: mov rax, qword ptr [rbp - 8]
    rax = v15788;

    // 0x1407fbdb8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5580;

    // 0x1407fbdbf: imul rax, rcx
    rax = t1193;

    // 0x1407fbdcd: imul r9, rax
    r9 = t1194;

    // 0x1407fbdd1: add r9, qword ptr [rbp - 0x210]
    r9 = t1195;

    // 0x1407fbde2: imul r14, rax
    r14 = t1196;

    // 0x1407fbdf3: imul rax, rcx
    rax = t1197;

    // 0x1407fbdf7: add r14, rax
    r14 = t1198;

    // 0x1407fbdfa: imul r14, r11
    r14 = v17494;

    // 0x1407fbdfe: add r14, r9
    r14 = t1199;

    // 0x1407fbe0b: imul r15, qword ptr [rbp - 0x168]
    r15 = t1200;

    // 0x1407fbe13: imul r15, r11
    r15 = v17516;

    // 0x1407fbe17: add r15, r10
    r15 = t1201;

    // 0x1407fbe1a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5619;

    // 0x1407fbe4c: add rdi, r10
    rdi = v17546;

    // 0x1407fbe56: add rax, rsi
    rax = v17571;

    // 0x1407fbe5d: add rdi, rax
    rdi = v17575;

    // 0x1407fbe6a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8141;

    // 0x1407fbe6e: mov rax, rcx
    rax = v17597;

    // 0x1407fbe71: imul rax, r10
    rax = t1202;

    // 0x1407fbe85: imul r10, rcx
    r10 = t1203;

    // 0x1407fbe89: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2898;

    // 0x1407fbe90: add rcx, r10
    rcx = t1204;

    // 0x1407fbe93: mov r12, qword ptr [rbp - 0x28]
    r12 = v16890;

    // 0x1407fbe97: imul rcx, r12
    rcx = t1205;

    // 0x1407fbe9b: add rax, rcx
    rax = t1206;

    // 0x1407fbe9e: sub r10, rcx
    r10 = t1207;

    // 0x1407fbea1: add rsi, r10
    rsi = v17641;

    // 0x1407fbea4: add r10, qword ptr [rbp - 0x260]
    r10 = t1208;

    // 0x1407fbeab: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t1209;

    // 0x1407fbeb3: add rax, rsi
    rax = t1210;

    // 0x1407fbeb6: sub r10, rsi
    r10 = t1211;

    // 0x1407fbeb9: imul r10, r11
    r10 = v17677;

    // 0x1407fbebd: add r10, rax
    r10 = t1212;

    // 0x1407fbeca: mov r9, qword ptr [rbp - 0x240]
    r9 = v5632;

    // 0x1407fbed1: imul rsi, r9
    rsi = t1213;

    // 0x1407fbed5: mov r11, qword ptr [rbp - 8]
    r11 = v15788;

    // 0x1407fbed9: imul r11, r9
    r11 = t1214;

    // 0x1407fbee7: imul rcx, r11
    rcx = t1215;

    // 0x1407fbeeb: add rcx, rsi
    rcx = t1216;

    // 0x1407fbef8: mov rax, r9
    rax = v17699;

    // 0x1407fbefb: imul rax, rsi
    rax = t1217;

    // 0x1407fbeff: add rax, qword ptr [rbp - 0x40]
    rax = v17729;

    // 0x1407fbf0d: imul rdx, r11
    rdx = t1218;

    // 0x1407fbf14: imul rsi, r9
    rsi = t1219;

    // 0x1407fbf18: add rax, rdx
    rax = t1220;

    // 0x1407fbf1b: add rsi, rdx
    rsi = t1221;

    // 0x1407fbf1e: imul rax, qword ptr [rbp - 0x38]
    rax = v17758;

    // 0x1407fbf23: add rcx, rax
    rcx = t1222;

    // 0x1407fbf26: sub rsi, rax
    rsi = t1223;

    // 0x1407fbf29: imul rsi, qword ptr [rbp - 0x20]
    rsi = v17786;

    // 0x1407fbf2e: add rsi, rcx
    rsi = t1224;

    // 0x1407fbf36: mov ecx, dword ptr [rbp - 0x160]
    rcx = t362;

    // 0x1407fbf3c: and ecx, eax
    rcx = t1225;

    // 0x1407fbf3e: mov r9, qword ptr [rbp - 0x218]
    r9 = v7418;

    // 0x1407fbf45: and r9d, eax
    r9 = t1226;

    // 0x1407fbf48: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6134;

    // 0x1407fbf4c: shr edx, 0x16
    rdx = t1227;

    // 0x1407fbf57: seta al
    rax = t1228;

    // 0x1407fbf5a: add edx, eax
    rdx = t1229;

    // 0x1407fbf5f: mov ecx, edx
    rcx = t1229;

    // 0x1407fbf61: mov r11, rdx
    r11 = v17856;

    // 0x1407fbf64: sbb ecx, 0
    rcx = t1230;

    // 0x1407fbf67: mov rdx, rcx
    rdx = v17877;

    // 0x1407fbf6a: shl rdx, 0x16
    rdx = t1231;

    // 0x1407fbf6e: or r9, rdx
    r9 = t1232;

    // 0x1407fbf76: sete dl
    rdx = t1233;

    // 0x1407fbf79: and edx, eax
    rdx = t1234;

    // 0x1407fbf7e: mov rax, qword ptr [rbp - 0x130]
    rax = v2673;

    // 0x1407fbf85: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16840;

    // 0x1407fbf98: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v17434;

    // 0x1407fbfbf: mov r10, rax
    r10 = v17933;

    // 0x1407fbfc2: sbb edx, 0
    rdx = t1235;

    // 0x1407fbfcf: mov rcx, r9
    rcx = v17894;

    // 0x1407fbfd2: and rcx, rax
    rcx = t1236;

    // 0x1407fbfd5: shl rdx, 0x2c
    rdx = t1237;

    // 0x1407fbfd9: or rcx, rdx
    rcx = t1238;

    // 0x1407fbfe6: imul rax, rcx
    rax = t1239;

    // 0x1407fbfea: mov rdx, rcx
    rdx = v18067;

    // 0x1407fbff7: imul rcx, rdx
    rcx = t1240;

    // 0x1407fbffb: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3519;

    // 0x1407fc002: add rdx, rcx
    rdx = t1241;

    // 0x1407fc005: imul rdx, r12
    rdx = t1242;

    // 0x1407fc009: add rax, rdx
    rax = t1243;

    // 0x1407fc00c: sub rcx, rdx
    rcx = t1244;

    // 0x1407fc019: mov rdi, qword ptr [rbp - 0x258]
    rdi = v3484;

    // 0x1407fc020: imul rdx, rdi
    rdx = t1245;

    // 0x1407fc024: add rdx, rcx
    rdx = t1246;

    // 0x1407fc027: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3353;

    // 0x1407fc02e: imul rdx, rbx
    rdx = t1247;

    // 0x1407fc032: add rax, rdx
    rax = t1248;

    // 0x1407fc035: sub rcx, rdx
    rcx = t1249;

    // 0x1407fc038: mov rdx, rdi
    rdx = v18120;

    // 0x1407fc03b: add rdx, rcx
    rdx = t1250;

    // 0x1407fc03e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v18158;

    // 0x1407fc043: add rax, rdx
    rax = t1251;

    // 0x1407fc046: sub rcx, rdx
    rcx = t1252;

    // 0x1407fc049: mov edi, dword ptr [rbp - 0x100]
    rdi = t967;

    // 0x1407fc04f: shl edi, 0x18
    rdi = t1253;

    // 0x1407fc052: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14997;

    // 0x1407fc059: and edx, 0xffffff
    rdx = t1254;

    // 0x1407fc05f: or edx, edi
    rdx = t1255;

    // 0x1407fc061: movzx edi, byte ptr [rbp - 0xc8]
    rdi = t1256;

    // 0x1407fc068: lea r8, [rdx + rdi]
    r8 = t1257;

    // 0x1407fc06c: and edx, dword ptr [rbp - 0x90]
    rdx = t1258;

    // 0x1407fc072: add edx, edx
    rdx = t1259;

    // 0x1407fc074: mov r9, rdx
    r9 = v18228;

    // 0x1407fc077: mov rdx, r8
    rdx = v18217;

    // 0x1407fc07a: sub rdx, r9
    rdx = t1260;

    // 0x1407fc083: seta r9b
    r9 = t1261;

    // 0x1407fc091: sbb r9d, 0
    r9 = t1262;

    // 0x1407fc09f: and rdx, rsi
    rdx = t1263;

    // 0x1407fc0a2: shl r9, 0x29
    r9 = t1264;

    // 0x1407fc0a6: or rdx, r9
    rdx = t1265;

    // 0x1407fc0b3: imul rsi, rdx
    rsi = t1266;

    // 0x1407fc0c1: imul rdi, rdx
    rdi = t1267;

    // 0x1407fc0c5: add rsi, rcx
    rsi = t1268;

    // 0x1407fc0c8: add rdi, rcx
    rdi = t1269;

    // 0x1407fc0cb: mov r14, qword ptr [rbp - 0x70]
    r14 = v16625;

    // 0x1407fc0d3: add rax, rsi
    rax = v18170;

    // 0x1407fc0d6: sub rdi, rsi
    rdi = v18336;

    // 0x1407fc0d9: mov r15, qword ptr [rbp - 0x18]
    r15 = v16660;

    // 0x1407fc0e1: add rdi, rax
    rdi = v18350;

    // 0x1407fc0eb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5443;

    // 0x1407fc0f2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v15418;

    // 0x1407fc0f9: sub rdx, rdi
    rdx = t1270;

    // 0x1407fc0fc: mov rsi, r12
    rsi = v17627;

    // 0x1407fc0ff: or rsi, rbx
    rsi = t1271;

    // 0x1407fc102: imul rsi, rdx
    rsi = t1272;

    // 0x1407fc110: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2818;

    // 0x1407fc11a: sub rax, rdi
    rax = t1273;

    // 0x1407fc11d: sub rax, rsi
    rax = t1274;

    // 0x1407fc12a: add rcx, rax
    rcx = t1275;

    // 0x1407fc12d: lea rax, [rsi + rdi]
    rax = t1276;

    // 0x1407fc131: sub rdx, rsi
    rdx = t1277;

    // 0x1407fc134: mov r12, qword ptr [rbp - 0x38]
    r12 = v15816;

    // 0x1407fc138: imul rcx, r12
    rcx = v18445;

    // 0x1407fc13c: add rax, rcx
    rax = t1278;

    // 0x1407fc13f: sub rdx, rcx
    rdx = t1279;

    // 0x1407fc142: mov r9, qword ptr [rbp - 0x20]
    r9 = v16988;

    // 0x1407fc146: imul rdx, r9
    rdx = v18477;

    // 0x1407fc14a: add rdx, rax
    rdx = t1280;

    // 0x1407fc15e: mov r11, qword ptr [rbp - 0x78]
    r11 = v8141;

    // 0x1407fc162: mov rdx, r11
    rdx = v18512;

    // 0x1407fc165: imul rdx, rax
    rdx = t1281;

    // 0x1407fc177: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v16910;

    // 0x1407fc17e: imul rcx, rdi
    rcx = t1282;

    // 0x1407fc182: add rcx, rdx
    rcx = t1283;

    // 0x1407fc185: imul r11, rsi
    r11 = t1284;

    // 0x1407fc189: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3022;

    // 0x1407fc190: imul rdx, rax
    rdx = t1285;

    // 0x1407fc197: imul rax, rdi
    rax = t1286;

    // 0x1407fc19b: add rax, r11
    rax = t1287;

    // 0x1407fc19e: add rdx, rax
    rdx = t1288;

    // 0x1407fc1a1: imul rdx, rbx
    rdx = t1289;

    // 0x1407fc1a5: mov rdi, rdx
    rdi = v18575;

    // 0x1407fc1b5: add rdx, rax
    rdx = t1290;

    // 0x1407fc1b8: sub rdx, rdi
    rdx = t1291;

    // 0x1407fc1c5: add rsi, rdx
    rsi = t1292;

    // 0x1407fc1c8: add rax, qword ptr [rbp - 0x248]
    rax = t1293;

    // 0x1407fc1cf: add rcx, rdi
    rcx = t1294;

    // 0x1407fc1d2: sub rax, rdi
    rax = t1295;

    // 0x1407fc1d5: imul rsi, r12
    rsi = v18608;

    // 0x1407fc1d9: add rcx, rsi
    rcx = t1296;

    // 0x1407fc1dc: sub rax, rsi
    rax = t1297;

    // 0x1407fc1df: imul rax, r9
    rax = v18652;

    // 0x1407fc1e3: add rax, rcx
    rax = t1298;

    // 0x1407fc213: mov r8, qword ptr [rbp - 0x178]
    r8 = v5515;

    // 0x1407fc21d: mov r9, qword ptr [rbp - 8]
    r9 = v15788;

    // 0x1407fc221: imul rdx, r9
    rdx = t1299;

    // 0x1407fc225: sub r8, rdx
    r8 = t1300;

    // 0x1407fc228: add rax, r8
    rax = t1301;

    // 0x1407fc22b: mov r11, qword ptr [rbp - 0x60]
    r11 = v16070;

    // 0x1407fc233: sub r8, rax
    r8 = v18721;

    // 0x1407fc236: add rcx, r8
    rcx = t1302;

    // 0x1407fc239: mov rbx, qword ptr [rbp - 0x98]
    rbx = v16229;

    // 0x1407fc240: imul rcx, rbx
    rcx = v18751;

    // 0x1407fc244: mov rsi, r8
    rsi = v18743;

    // 0x1407fc247: sub rsi, rcx
    rsi = t1303;

    // 0x1407fc254: add rdi, rsi
    rdi = t1304;

    // 0x1407fc257: add r8, qword ptr [rbp - 0x118]
    r8 = t1305;

    // 0x1407fc262: sub r8, rcx
    r8 = t1306;

    // 0x1407fc265: sub r8, rdi
    r8 = v18797;

    // 0x1407fc272: add rsi, r8
    rsi = t1307;

    // 0x1407fc275: add rax, rdx
    rax = v18717;

    // 0x1407fc278: add rax, rcx
    rax = t1308;

    // 0x1407fc27b: add rax, rdi
    rax = v18831;

    // 0x1407fc288: add rcx, rax
    rcx = t1309;

    // 0x1407fc28b: mov r8, r15
    r8 = v18366;

    // 0x1407fc292: add rcx, rsi
    rcx = v18849;

    // 0x1407fc2a6: add rax, qword ptr [rbp - 0x68]
    rax = t1310;

    // 0x1407fc2bb: imul rax, r9
    rax = t1311;

    // 0x1407fc2c9: imul rdx, r9
    rdx = t1312;

    // 0x1407fc2d7: add rcx, rdx
    rcx = t1313;

    // 0x1407fc2da: imul rcx, r12
    rcx = v18917;

    // 0x1407fc2de: sub rdx, rcx
    rdx = t1314;

    // 0x1407fc2eb: add rsi, rdx
    rsi = t1315;

    // 0x1407fc2f2: sub rdx, rsi
    rdx = v18929;

    // 0x1407fc2ff: add rdi, rdx
    rdi = t1316;

    // 0x1407fc302: imul rdi, rbx
    rdi = v18961;

    // 0x1407fc306: or r8, r14
    r8 = v18344;

    // 0x1407fc309: mov r9, r8
    r9 = v18973;

    // 0x1407fc30c: sub rdx, rdi
    rdx = t1317;

    // 0x1407fc319: add r8, rdx
    r8 = t1318;

    // 0x1407fc320: add rax, qword ptr [rbp - 0x180]
    rax = t1319;

    // 0x1407fc327: add rax, rcx
    rax = t1320;

    // 0x1407fc32a: add rax, rsi
    rax = v19012;

    // 0x1407fc32d: add rax, rdi
    rax = t1321;

    // 0x1407fc330: add rax, r8
    rax = v19028;

    // 0x1407fc33d: add rcx, rax
    rcx = t1322;

    // 0x1407fc340: add rcx, qword ptr [rbp - 0x10]
    rcx = t1323;

    // 0x1407fc344: mov r12, r10
    r12 = v18038;

    // 0x1407fc34e: pop rbp
    rbp = v2057;

    // 0x14206912d: mov rbp, rsp
    rbp = v19077;

    // 0x142069130: sub rsp, 0x1d0
    rsp = 0x7fff001fec60;

    // 0x142069137: mov rax, qword ptr [r12]
    rax = v17935;

    // 0x142069142: mov rax, qword ptr [r12 + 8]
    rax = v17088;

    // 0x14206914e: mov rax, qword ptr [r12 + 0x30]
    rax = v17166;

    // 0x14206915a: mov rbx, qword ptr [r12 + 0x48]
    rbx = v17334;

    // 0x14206915f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142069167: mov r11, qword ptr [r12 + 0x198]
    r11 = v18863;

    // 0x14206917f: seta r9b
    r9 = t1324;

    // 0x14206918a: mov rax, r14
    rax = v19140;

    // 0x14206919a: xor rcx, r11
    rcx = t1325;

    // 0x14206919d: add rcx, rax
    rcx = t1326;

    // 0x1420691aa: add rdx, rcx
    rdx = t1327;

    // 0x1420691ad: imul rdx, r9
    rdx = t1328;

    // 0x1420691bb: xor rcx, r11
    rcx = t1329;

    // 0x1420691c8: add rsi, rcx
    rsi = t1330;

    // 0x1420691d5: imul rcx, qword ptr [r12 + 0x88]
    rcx = t1331;

    // 0x1420691e5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v17981;

    // 0x1420691f1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142069200: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17524;

    // 0x14206920f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17587;

    // 0x14206921e: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t1332;

    // 0x14206922d: mov r10, qword ptr [r12 + 0x100]
    r10 = v17798;

    // 0x142069244: mov rcx, qword ptr [r12 + 0x120]
    rcx = v18372;

    // 0x142069253: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142069262: mov rcx, qword ptr [r12 + 0x158]
    rcx = v18491;

    // 0x142069271: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18664;

    // 0x14206928e: xor rdx, r11
    rdx = t1333;

    // 0x142069291: add rdx, rax
    rdx = t1334;

    // 0x14206929e: add rcx, rdx
    rcx = t1335;

    // 0x1420692ab: xor rdx, r11
    rdx = t1336;

    // 0x1420692ae: add rdx, rax
    rdx = t1337;

    // 0x1420692bb: add rsi, rdx
    rsi = t1338;

    // 0x1420692c8: xor rdx, r11
    rdx = t1339;

    // 0x1420692cb: add rdx, rax
    rdx = t1340;

    // 0x1420692d8: add rdi, rdx
    rdi = t1341;

    // 0x1420692e5: xor rdx, r11
    rdx = t1342;

    // 0x1420692e8: add rdx, rax
    rdx = t1343;

    // 0x1420692f5: add rax, rdx
    rax = t1344;

    // 0x1420692f8: imul rcx, r9
    rcx = t1345;

    // 0x142069307: imul rsi, r9
    rsi = t1346;

    // 0x142069316: imul rdi, r9
    rdi = t1347;

    // 0x14206931a: imul rax, r9
    rax = t1348;

    // 0x142069328: xor rcx, r11
    rcx = t1349;

    // 0x14206933c: sub rdx, rcx
    rdx = t1350;

    // 0x14206934a: add rcx, rdx
    rcx = v19558;

    // 0x142069359: lea rdx, [r10 + rcx]
    rdx = t1351;

    // 0x14206935d: shr r10, 0x27
    r10 = t1352;

    // 0x14206936b: and rdx, rsi
    rdx = t1353;

    // 0x142069371: adc r10d, 0
    r10 = t1354;

    // 0x142069375: shl r10, 0x27
    r10 = t1355;

    // 0x142069379: or r10, rdx
    r10 = t1356;

    // 0x142069386: xor rdx, r11
    rdx = t1357;

    // 0x142069393: add rcx, rdx
    rcx = t1358;

    // 0x1420693a0: xor rdx, r11
    rdx = t1359;

    // 0x1420693ad: xor rsi, r11
    rsi = t1360;

    // 0x1420693b7: sub rsi, rdx
    rsi = t1361;

    // 0x1420693c4: add rdi, rsi
    rdi = t1362;

    // 0x1420693cb: imul rdi, r9
    rdi = t1363;

    // 0x1420693cf: add rdx, r14
    rdx = t1364;

    // 0x1420693d2: add rdx, rdi
    rdx = t1365;

    // 0x1420693e0: mov rax, r14
    rax = v19140;

    // 0x1420693eb: sub rax, r10
    rax = t1366;

    // 0x1420693f2: add rcx, rax
    rcx = t1367;

    // 0x1420693f5: imul rcx, r9
    rcx = t1368;

    // 0x142069419: mov rsi, rcx
    rsi = v19829;

    // 0x14206941c: mov rdi, rcx
    rdi = v19829;

    // 0x14206941f: xor rsi, rax
    rsi = v19831;

    // 0x142069426: mov rcx, rsi
    rcx = v19844;

    // 0x14206942d: mov rdx, rsi
    rdx = v19844;

    // 0x142069448: mov rsi, rdi
    rsi = v19835;

    // 0x14206944b: mov r9, rdi
    r9 = v19835;

    // 0x14206944e: xor rsi, rax
    rsi = v19884;

    // 0x142069455: mov rcx, rsi
    rcx = v19897;

    // 0x14206945c: mov rdi, rsi
    rdi = v19897;

    // 0x142069470: mov r8, rdi
    r8 = v19933;

    // 0x14206948a: mov rsi, r9
    rsi = v19888;

    // 0x14206948d: mov r10, r9
    r10 = v19888;

    // 0x142069497: xor rsi, rdx
    rsi = v19955;

    // 0x14206949e: mov rcx, rsi
    rcx = v19979;

    // 0x1420694a5: mov rdi, rsi
    rdi = v19979;

    // 0x1420694d4: xor r15, r11
    r15 = t1369;

    // 0x1420694ef: sub r9, r15
    r9 = t1370;

    // 0x1420694f4: or rcx, rax
    rcx = v19948;

    // 0x14206950b: mov rsi, r10
    rsi = v19959;

    // 0x14206950e: xor rsi, rax
    rsi = v20113;

    // 0x142069515: mov rcx, rsi
    rcx = v20124;

    // 0x14206951c: mov rdi, rsi
    rdi = v20124;

    // 0x142069555: mov eax, ebx
    rax = t1371;

    // 0x142069561: mov rdi, rax
    rdi = v20214;

    // 0x142069564: mov r14, rax
    r14 = v20214;

    // 0x142069567: xor rdi, rdx
    rdi = t1372;

    // 0x14206956a: imul rdi, rdx
    rdi = t1373;

    // 0x14206956e: mov rcx, rdi
    rcx = v20229;

    // 0x142069571: shr rcx, 0x3c
    rcx = t1374;

    // 0x142069575: mov rsi, rdi
    rsi = v20229;

    // 0x142069578: shr rsi, 0x20
    rsi = t1375;

    // 0x14206957c: shr rsi, cl
    rsi = t1376;

    // 0x142069589: mov r10, rax
    r10 = v20214;

    // 0x14206958c: xor r10, r8
    r10 = t1377;

    // 0x14206958f: imul r10, r8
    r10 = t1378;

    // 0x142069593: mov rcx, r10
    rcx = v20269;

    // 0x142069596: shr rcx, 0x3c
    rcx = t1379;

    // 0x14206959a: mov rax, r10
    rax = v20269;

    // 0x14206959d: shr rax, 0x20
    rax = t1380;

    // 0x1420695a1: shr rax, cl
    rax = t1381;

    // 0x1420695a4: xor rsi, rdi
    rsi = t1382;

    // 0x1420695a7: imul rsi, rdx
    rsi = t1383;

    // 0x1420695ab: xor rax, r10
    rax = t1384;

    // 0x1420695ae: imul rax, r8
    rax = t1385;

    // 0x1420695b2: xor rsi, rax
    rsi = t1386;

    // 0x1420695bf: xor rdx, rsi
    rdx = t1387;

    // 0x1420695d0: mov rdi, r14
    rdi = v20220;

    // 0x1420695d3: xor rdi, rsi
    rdi = t1388;

    // 0x1420695d6: imul rdi, rsi
    rdi = t1389;

    // 0x1420695da: mov rcx, rdi
    rcx = v20358;

    // 0x1420695dd: shr rcx, 0x3c
    rcx = t1390;

    // 0x1420695e1: mov r8, rdi
    r8 = v20358;

    // 0x1420695e4: shr r8, 0x20
    r8 = t1391;

    // 0x1420695e8: shr r8, cl
    r8 = t1392;

    // 0x1420695eb: xor r8, rdi
    r8 = t1393;

    // 0x1420695ee: imul r8, rsi
    r8 = t1394;

    // 0x1420695f2: xor r8, rax
    r8 = t1395;

    // 0x1420695ff: xor rsi, r8
    rsi = t1396;

    // 0x14206960c: mov r8, r14
    r8 = v20220;

    // 0x14206960f: xor r8, rdi
    r8 = t1397;

    // 0x142069612: imul r8, rdi
    r8 = t1398;

    // 0x142069616: mov rcx, r8
    rcx = v20425;

    // 0x142069619: shr rcx, 0x3c
    rcx = t1399;

    // 0x14206961d: mov r10, r8
    r10 = v20425;

    // 0x142069620: shr r10, 0x20
    r10 = t1400;

    // 0x142069624: shr r10, cl
    r10 = t1401;

    // 0x142069627: or rsi, rdx
    rsi = t1402;

    // 0x14206962a: xor r10, r8
    r10 = t1403;

    // 0x14206962d: imul r10, rdi
    r10 = t1404;

    // 0x142069631: xor r10, rax
    r10 = t1405;

    // 0x14206963e: xor rax, r10
    rax = t1406;

    // 0x142069641: or rax, rsi
    rax = t1407;

    // 0x142069644: setne al
    rax = t1408;

    // 0x142069647: mov ecx, ebx
    rcx = t1409;

    // 0x142069649: shr ecx, 0x1e
    rcx = t1410;

    // 0x14206964c: mov edx, ebx
    rdx = t1411;

    // 0x14206964e: shr edx, 0xf
    rdx = t1412;

    // 0x142069651: mov esi, ebx
    rsi = t1413;

    // 0x142069653: mov rdi, rbx
    rdi = v19138;

    // 0x14206965d: not esi
    rsi = t1414;

    // 0x142069664: and esi, ebx
    rsi = t1415;

    // 0x14206966a: adc dx, 0
    rdx = t1416;

    // 0x14206966e: and edx, ebx
    rdx = t1417;

    // 0x142069670: setne bl
    rbx = t1418;

    // 0x142069673: or dx, si
    rdx = t1419;

    // 0x142069676: sete dl
    rdx = t1420;

    // 0x142069679: or dl, bl
    rdx = t1421;

    // 0x14206967b: add dl, cl
    rdx = t1422;

    // 0x14206967d: dec dl
    rdx = t1423;

    // 0x14206967f: and dl, 2
    rdx = t1424;

    // 0x142069682: shr dl, 1
    rdx = t1425;

    // 0x142069684: mov ecx, edi
    rcx = t1426;

    // 0x142069686: shr ecx, 0x1f
    rcx = t1427;

    // 0x142069689: mov ebx, ecx
    rbx = t1427;

    // 0x14206968b: xor bl, dl
    rbx = t1428;

    // 0x14206968d: and bl, cl
    rbx = t1429;

    // 0x14206968f: xor bl, dl
    rbx = t1430;

    // 0x142069691: xor bl, 1
    rbx = t1431;

    // 0x142069694: and bl, al
    rbx = t1432;

    // 0x142069696: mov eax, ecx
    rax = t1427;

    // 0x142069698: xor al, bl
    rax = t1433;

    // 0x14206969a: and al, cl
    rax = t1434;

    // 0x14206969c: xor al, bl
    rax = t1435;

    // 0x14206969e: movzx eax, al
    rax = t1436;

    // 0x1420696a8: or r11, rax
    r11 = t1437;

    // 0x1420696b2: lea rax, [r9 + r13]
    rax = t1438;

    // 0x1420696b6: imul rax, r11
    rax = t1439;

    // 0x1420696c1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19140;

    // 0x1420696cc: add r9, rcx
    r9 = t1440;

    // 0x1420696cf: sub r9, rax
    r9 = t1441;

    // 0x1420696d2: add r15, rdx
    r15 = t1442;

    // 0x1420696d5: add r15, rax
    r15 = t1443;

    // 0x1420696d8: imul r9, qword ptr [rbp - 0x18]
    r9 = t1444;

    // 0x1420696dd: add r15, r9
    r15 = t1445;

    // 0x1420696e4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v19323;

    // 0x1420696eb: mov rsi, rdi
    rsi = v20807;

    // 0x1420696ee: shr rsi, 0x1d
    rsi = t1446;

    // 0x1420696f2: mov eax, esi
    rax = t1447;

    // 0x1420696f4: and al, 7
    rax = t1448;

    // 0x1420696f6: lea edx, [rax + 2]
    rdx = t1449;

    // 0x1420696f9: inc al
    rax = t1450;

    // 0x1420696fd: setne cl
    rcx = t1451;

    // 0x142069702: sbb cl, 0
    rcx = t1452;

    // 0x142069705: shl cl, 5
    rcx = t1453;

    // 0x142069708: or cl, dl
    rcx = t1454;

    // 0x14206970a: mov edx, edi
    rdx = t1455;

    // 0x14206970c: mov r11, rdi
    r11 = v20807;

    // 0x14206970f: shr edx, cl
    rdx = t1456;

    // 0x142069711: mov edi, edx
    rdi = t1456;

    // 0x142069713: and edi, r11d
    rdi = t1457;

    // 0x142069716: lea eax, [rdx + r11]
    rax = t1458;

    // 0x14206971a: mov r10, r11
    r10 = v20881;

    // 0x14206971d: mov r11d, eax
    r11 = t1458;

    // 0x142069720: sub eax, edi
    rax = t1459;

    // 0x142069722: sub eax, edi
    rax = t1460;

    // 0x142069724: mov r8d, edx
    r8 = t1456;

    // 0x14206972c: and r8d, ecx
    r8 = t1461;

    // 0x14206972f: and r11d, ecx
    r11 = t1462;

    // 0x142069732: and eax, ecx
    rax = t1463;

    // 0x142069739: mov r9d, r10d
    r9 = t1464;

    // 0x14206973c: mov r13, r10
    r13 = v20904;

    // 0x14206973f: shr r9d, 0xf
    r9 = t1465;

    // 0x142069743: mov ecx, edx
    rcx = t1456;

    // 0x142069745: shr ecx, 0xf
    rcx = t1466;

    // 0x142069748: mov r10d, ecx
    r10 = t1466;

    // 0x14206974b: and r10d, ebx
    r10 = t1467;

    // 0x14206974e: add ecx, r9d
    rcx = t1468;

    // 0x142069751: shr edi, 0xe
    rdi = t1469;

    // 0x14206975a: seta bl
    rbx = t1470;

    // 0x142069764: seta r8b
    r8 = t1471;

    // 0x142069768: mov r11d, edx
    r11 = t1456;

    // 0x14206976b: shr edx, 0x1d
    rdx = t1472;

    // 0x14206976e: and dl, sil
    rdx = t1473;

    // 0x142069771: add ecx, ebx
    rcx = t1474;

    // 0x142069773: mov r14d, ecx
    r14 = t1474;

    // 0x14206977b: and r14d, esi
    r14 = t1475;

    // 0x14206977e: sub ecx, edi
    rcx = t1476;

    // 0x142069780: sub ecx, r8d
    rcx = t1477;

    // 0x142069783: mov r15d, ecx
    r15 = t1477;

    // 0x142069786: and r15d, esi
    r15 = t1478;

    // 0x142069789: shl ecx, 0xf
    rcx = t1479;

    // 0x14206978c: or eax, ecx
    rax = t1480;

    // 0x14206978e: mov esi, r13d
    rsi = t1481;

    // 0x142069791: shr esi, 0x1e
    rsi = t1482;

    // 0x142069794: shr r11d, 0x1e
    r11 = t1483;

    // 0x14206979c: seta r10b
    r10 = t1484;

    // 0x1420697a0: add r9d, ebx
    r9 = t1485;

    // 0x1420697aa: sete r9b
    r9 = t1486;

    // 0x1420697ae: and bl, r9b
    rbx = t1487;

    // 0x1420697b1: or bl, r10b
    rbx = t1488;

    // 0x1420697b8: seta r9b
    r9 = t1489;

    // 0x1420697bc: add edi, r8d
    rdi = t1490;

    // 0x1420697bf: neg edi
    rdi = t1491;

    // 0x1420697c7: sete dil
    rdi = t1492;

    // 0x1420697cb: and r8b, dil
    r8 = t1493;

    // 0x1420697ce: or r8b, r9b
    r8 = t1494;

    // 0x1420697d1: add r8b, dl
    r8 = t1495;

    // 0x1420697d4: add r11b, sil
    r11 = t1496;

    // 0x1420697d7: add r11b, bl
    r11 = t1497;

    // 0x1420697da: sub r11b, r8b
    r11 = t1498;

    // 0x1420697dd: movzx edx, r11b
    rdx = t1499;

    // 0x1420697e1: shl edx, 0x1e
    rdx = t1500;

    // 0x1420697e9: and ecx, esi
    rcx = t1501;

    // 0x1420697eb: or ecx, edx
    rcx = t1502;

    // 0x1420697ed: shr ecx, 0x13
    rcx = t1503;

    // 0x1420697fa: imul rdx, rcx
    rdx = t1504;

    // 0x142069803: and eax, ecx
    rax = t1505;

    // 0x14206980c: imul r12, rax, 0x2aa2be07
    r12 = t1506;

    // 0x142069813: add r12, rdx
    r12 = t1507;

    // 0x142069816: mov esi, r12d
    rsi = t1508;

    // 0x14206981e: and esi, eax
    rsi = t1509;

    // 0x142069825: add ecx, r12d
    rcx = t1510;

    // 0x142069828: mov ebx, ecx
    rbx = t1510;

    // 0x14206982a: and ebx, eax
    rbx = t1511;

    // 0x142069832: mov edi, ecx
    rdi = t1510;

    // 0x142069834: shl edi, 0xd
    rdi = t1512;

    // 0x142069837: movzx edx, cx
    rdx = t1513;

    // 0x14206983a: and ecx, edi
    rcx = t1514;

    // 0x14206983c: shr edx, 1
    rdx = t1515;

    // 0x142069843: mov r9d, edx
    r9 = t1515;

    // 0x142069846: and r9d, eax
    r9 = t1516;

    // 0x142069849: mov r8d, ebx
    r8 = t1511;

    // 0x14206984c: shr r8d, 0xe
    r8 = t1517;

    // 0x142069850: mov r14d, r12d
    r14 = t1518;

    // 0x142069853: shr r14d, 0xf
    r14 = t1519;

    // 0x142069857: mov r15d, r14d
    r15 = t1519;

    // 0x14206985a: and r15d, r11d
    r15 = t1520;

    // 0x142069860: adc r14w, 0
    r14 = t1521;

    // 0x142069865: mov r13d, r8d
    r13 = t1517;

    // 0x142069868: shl r13d, 0xd
    r13 = t1522;

    // 0x14206986c: mov r10d, r13d
    r10 = t1522;

    // 0x14206986f: or r10d, r9d
    r10 = t1523;

    // 0x142069872: shl edx, 0xe
    rdx = t1524;

    // 0x142069875: and edi, 0x2000
    rdi = t1525;

    // 0x14206987b: or edi, edx
    rdi = t1526;

    // 0x142069882: lea edx, [r14 + rax]
    rdx = t1527;

    // 0x142069886: mov ebx, edx
    rbx = t1527;

    // 0x142069888: and ebx, r11d
    rbx = t1528;

    // 0x14206988b: mov r9d, edi
    r9 = t1526;

    // 0x14206988e: and r9d, 0x6000
    r9 = t1529;

    // 0x142069895: lea eax, [r12 + rdi]
    rax = t1530;

    // 0x142069899: add eax, 0x3405
    rax = t1531;

    // 0x14206989e: and eax, r11d
    rax = t1532;

    // 0x1420698a7: lea ecx, [r12 + rcx*2]
    rcx = t1533;

    // 0x1420698ab: seta sil
    rsi = t1534;

    // 0x1420698b5: add ecx, r9d
    rcx = t1535;

    // 0x1420698b8: add ecx, edi
    rcx = t1536;

    // 0x1420698ba: lea r9d, [rsi + r14]
    r9 = t1537;

    // 0x1420698be: mov r11d, r9d
    r11 = t1537;

    // 0x1420698c6: and r11d, edi
    r11 = t1538;

    // 0x1420698cd: mov r11d, ecx
    r11 = t1536;

    // 0x1420698d0: and r11d, edi
    r11 = t1539;

    // 0x1420698dd: seta dil
    rdi = t1540;

    // 0x1420698e6: and edx, eax
    rdx = t1541;

    // 0x1420698e8: mov r11d, r10d
    r11 = t1523;

    // 0x1420698eb: shr r11d, 1
    r11 = t1542;

    // 0x1420698f2: adc dx, 0
    rdx = t1543;

    // 0x1420698f6: shr r12, 0x1e
    r12 = t1544;

    // 0x1420698fe: adc r12b, 0
    r12 = t1545;

    // 0x142069902: lea eax, [r8 + r14*2]
    rax = t1546;

    // 0x142069906: add eax, 0x1824
    rax = t1547;

    // 0x14206990b: mov r8d, edx
    r8 = t1548;

    // 0x14206990e: shl r8d, 0xd
    r8 = t1549;

    // 0x142069912: or r8d, r11d
    r8 = t1550;

    // 0x142069915: mov r11d, edx
    r11 = t1551;

    // 0x142069918: shl r11d, 0xe
    r11 = t1552;

    // 0x14206991c: or r11d, r10d
    r11 = t1553;

    // 0x14206991f: and r11d, eax
    r11 = t1554;

    // 0x142069922: mov r10d, r8d
    r10 = t1550;

    // 0x142069925: add r8d, r9d
    r8 = t1555;

    // 0x142069928: shr ebx, 0xe
    rbx = t1556;

    // 0x14206992b: lea eax, [r12 + r12]
    rax = t1557;

    // 0x14206992f: or bl, al
    rbx = t1558;

    // 0x142069931: add bl, 2
    rbx = t1559;

    // 0x142069934: mov r13d, edx
    r13 = t1560;

    // 0x142069937: shr edx, 1
    rdx = t1561;

    // 0x142069939: and dl, bl
    rdx = t1562;

    // 0x142069940: and r10d, ebx
    r10 = t1563;

    // 0x142069943: add r11d, edi
    r11 = t1564;

    // 0x142069946: mov eax, r8d
    rax = t1555;

    // 0x142069949: sub eax, r11d
    rax = t1565;

    // 0x142069950: neg r11d
    r11 = t1566;

    // 0x142069959: add eax, r14d
    rax = t1567;

    // 0x14206995c: and eax, ebx
    rax = t1568;

    // 0x142069964: mov ebx, eax
    rbx = t1568;

    // 0x142069966: shr ebx, 2
    rbx = t1569;

    // 0x142069969: shr r13d, 2
    r13 = t1570;

    // 0x142069977: sete r9b
    r9 = t1571;

    // 0x14206997b: and sil, r9b
    rsi = t1572;

    // 0x14206997e: add r8d, r14d
    r8 = t1573;

    // 0x142069981: and r8d, r15d
    r8 = t1574;

    // 0x142069988: seta r9b
    r9 = t1575;

    // 0x14206998c: or r9b, sil
    r9 = t1576;

    // 0x142069996: sete sil
    rsi = t1577;

    // 0x14206999a: and dil, sil
    rdi = t1578;

    // 0x1420699a1: seta al
    rax = t1579;

    // 0x1420699a4: or al, dil
    rax = t1580;

    // 0x1420699a7: add al, dl
    rax = t1581;

    // 0x1420699a9: add r13b, r12b
    r13 = t1582;

    // 0x1420699ac: add r13b, r9b
    r13 = t1583;

    // 0x1420699af: sub r13b, al
    r13 = t1584;

    // 0x1420699b6: lea eax, [r13 + 3]
    rax = t1585;

    // 0x1420699ba: movzx edx, al
    rdx = t1586;

    // 0x1420699bd: mov edi, edx
    rdi = t1586;

    // 0x1420699bf: shl edi, 0xd
    rdi = t1587;

    // 0x1420699c2: or edi, ebx
    rdi = t1588;

    // 0x1420699c4: mov eax, edi
    rax = t1588;

    // 0x1420699c6: and eax, ecx
    rax = t1589;

    // 0x1420699c8: mov ebx, edi
    rbx = t1588;

    // 0x1420699ca: add edi, ecx
    rdi = t1590;

    // 0x1420699cc: add eax, eax
    rax = t1591;

    // 0x1420699ce: mov r9d, edi
    r9 = t1590;

    // 0x1420699d1: sub r9d, eax
    r9 = t1592;

    // 0x1420699d4: mov eax, dword ptr [rbp - 0x30]
    rax = t1539;

    // 0x1420699d7: shr eax, 0xe
    rax = t1593;

    // 0x1420699da: shr dl, 1
    rdx = t1594;

    // 0x1420699dc: movzx ecx, dl
    rcx = t1595;

    // 0x1420699df: and ecx, eax
    rcx = t1596;

    // 0x1420699e1: mov r13d, ecx
    r13 = t1596;

    // 0x1420699ef: and ebx, eax
    rbx = t1597;

    // 0x1420699f1: mov r14d, r9d
    r14 = t1592;

    // 0x1420699f4: and r14d, eax
    r14 = t1598;

    // 0x1420699f7: mov edx, r9d
    rdx = t1592;

    // 0x1420699fa: and edx, 0x7f
    rdx = t1599;

    // 0x1420699fd: shl edx, 5
    rdx = t1600;

    // 0x142069a00: mov r8d, r9d
    r8 = t1592;

    // 0x142069a03: shl r8d, 5
    r8 = t1601;

    // 0x142069a0c: and r8d, ecx
    r8 = t1602;

    // 0x142069a0f: or r8d, edx
    r8 = t1603;

    // 0x142069a12: mov r10d, r8d
    r10 = t1603;

    // 0x142069a15: and r10d, r9d
    r10 = t1604;

    // 0x142069a18: add r10d, r10d
    r10 = t1605;

    // 0x142069a1b: mov ecx, r9d
    rcx = t1592;

    // 0x142069a1e: shr ecx, 9
    rcx = t1606;

    // 0x142069a21: and ecx, 0x1f
    rcx = t1607;

    // 0x142069a24: mov r11d, r14d
    r11 = t1598;

    // 0x142069a27: shr r11d, 0xe
    r11 = t1608;

    // 0x142069a2b: and edi, eax
    rdi = t1609;

    // 0x142069a33: seta r15b
    r15 = t1610;

    // 0x142069a3e: seta r12b
    r12 = t1611;

    // 0x142069a42: mov rsi, qword ptr [rbp - 0x20]
    rsi = v21847;

    // 0x142069a46: add esi, r15d
    rsi = t1612;

    // 0x142069a49: mov ebx, esi
    rbx = t1612;

    // 0x142069a4f: sub ebx, r13d
    rbx = t1613;

    // 0x142069a52: sub ebx, r12d
    rbx = t1614;

    // 0x142069a5a: lea r13d, [rbx + rdi]
    r13 = t1615;

    // 0x142069a5e: mov rax, rbx
    rax = v22336;

    // 0x142069a65: mov ebx, r13d
    rbx = t1615;

    // 0x142069a68: shl ebx, 6
    rbx = t1616;

    // 0x142069a70: and ebx, edi
    rbx = t1617;

    // 0x142069a77: and esi, edi
    rsi = t1618;

    // 0x142069a7f: mov esi, r13d
    rsi = t1615;

    // 0x142069a82: and esi, edi
    rsi = t1619;

    // 0x142069a87: lea eax, [r11 + rax*2]
    rax = t1620;

    // 0x142069a8b: add eax, 0x1824
    rax = t1621;

    // 0x142069a96: and eax, 0x7f
    rax = t1622;

    // 0x142069a99: shl eax, 5
    rax = t1623;

    // 0x142069a9c: or ebx, eax
    rbx = t1624;

    // 0x142069a9e: or ecx, ebx
    rcx = t1625;

    // 0x142069aa4: adc cx, 0
    rcx = t1626;

    // 0x142069aa8: mov edi, ecx
    rdi = t1627;

    // 0x142069aaa: shl ecx, 0xe
    rcx = t1628;

    // 0x142069aad: or ecx, r8d
    rcx = t1629;

    // 0x142069ab0: add ecx, r9d
    rcx = t1630;

    // 0x142069ab3: mov edx, ecx
    rdx = t1630;

    // 0x142069ab5: sub edx, r10d
    rdx = t1631;

    // 0x142069ab8: and edi, 0x3fff
    rdi = t1632;

    // 0x142069ac3: and edx, esi
    rdx = t1633;

    // 0x142069ac5: and ecx, esi
    rcx = t1634;

    // 0x142069ace: seta r8b
    r8 = t1635;

    // 0x142069ad8: seta r9b
    r9 = t1636;

    // 0x142069adc: mov ecx, edi
    rcx = t1632;

    // 0x142069ade: shr ecx, 1
    rcx = t1637;

    // 0x142069ae0: shr r13d, 8
    r13 = t1638;

    // 0x142069ae4: and r13d, 0x1f
    r13 = t1639;

    // 0x142069aed: seta sil
    rsi = t1640;

    // 0x142069af4: adc si, r13w
    rsi = t1641;

    // 0x142069af8: mov r14d, dword ptr [rbp - 0x80]
    r14 = t1619;

    // 0x142069afc: mov eax, r14d
    rax = t1619;

    // 0x142069aff: shr eax, 0xd
    rax = t1642;

    // 0x142069b0d: sete bl
    rbx = t1643;

    // 0x142069b16: mov r10, qword ptr [rbp - 0x20]
    r10 = v22305;

    // 0x142069b1a: add r10d, r11d
    r10 = t1644;

    // 0x142069b1d: and r15b, bl
    r15 = t1645;

    // 0x142069b20: add r15b, byte ptr [rbp - 0x38]
    r15 = t1646;

    // 0x142069b29: and r10d, ebx
    r10 = t1647;

    // 0x142069b30: mov r13d, r14d
    r13 = t1619;

    // 0x142069b33: seta bl
    rbx = t1648;

    // 0x142069b36: mov r11d, r12d
    r11 = t1649;

    // 0x142069b39: add r11w, word ptr [rbp - 0x90]
    r11 = t1650;

    // 0x142069b41: sete r11b
    r11 = t1651;

    // 0x142069b45: and r12b, r11b
    r12 = t1652;

    // 0x142069b48: or r12b, bl
    r12 = t1653;

    // 0x142069b4b: xor r12b, 3
    r12 = t1654;

    // 0x142069b4f: add r12b, r15b
    r12 = t1655;

    // 0x142069b52: lea ebx, [r12*4]
    rbx = t1656;

    // 0x142069b5a: or al, bl
    rax = t1657;

    // 0x142069b5c: movzx eax, al
    rax = t1658;

    // 0x142069b5f: and eax, 0xf
    rax = t1659;

    // 0x142069b62: shl eax, 5
    rax = t1660;

    // 0x142069b65: add eax, esi
    rax = t1661;

    // 0x142069b67: mov r10d, eax
    r10 = t1661;

    // 0x142069b6a: shl r10d, 0xd
    r10 = t1662;

    // 0x142069b6e: or r10d, ecx
    r10 = t1663;

    // 0x142069b71: mov ecx, eax
    rcx = t1661;

    // 0x142069b73: shl ecx, 0xe
    rcx = t1664;

    // 0x142069b76: or ecx, edi
    rcx = t1665;

    // 0x142069b78: and ecx, dword ptr [rbp - 0x98]
    rcx = t1666;

    // 0x142069b7e: mov esi, r14d
    rsi = t1619;

    // 0x142069b81: shr esi, 0xe
    rsi = t1667;

    // 0x142069b84: lea edi, [r12 + r12]
    rdi = t1668;

    // 0x142069b88: or sil, dil
    rsi = t1669;

    // 0x142069b8b: mov ebx, eax
    rbx = t1661;

    // 0x142069b8d: shr eax, 1
    rax = t1670;

    // 0x142069b8f: and al, sil
    rax = t1671;

    // 0x142069b92: mov rsi, qword ptr [rbp - 0x30]
    rsi = v22336;

    // 0x142069b96: lea edi, [rsi + r8]
    rdi = t1672;

    // 0x142069b9a: add edi, 0xc12
    rdi = t1673;

    // 0x142069ba0: add edi, r10d
    rdi = t1674;

    // 0x142069ba3: mov esi, edi
    rsi = t1674;

    // 0x142069ba5: sub esi, r9d
    rsi = t1675;

    // 0x142069ba8: sub esi, ecx
    rsi = t1676;

    // 0x142069baa: mov r11d, esi
    r11 = t1676;

    // 0x142069bb3: and r11d, r14d
    r11 = t1677;

    // 0x142069bb6: shl esi, 0xf
    rsi = t1678;

    // 0x142069bb9: or edx, esi
    rdx = t1679;

    // 0x142069bbb: shr bl, 2
    rbx = t1680;

    // 0x142069bbe: add r10d, r8d
    r10 = t1681;

    // 0x142069bc8: sete r10b
    r10 = t1682;

    // 0x142069bcc: and r8b, r10b
    r8 = t1683;

    // 0x142069bcf: and edi, r14d
    rdi = t1684;

    // 0x142069bd6: seta r10b
    r10 = t1685;

    // 0x142069bda: or r10b, r8b
    r10 = t1686;

    // 0x142069bdd: add ecx, r9d
    rcx = t1687;

    // 0x142069be0: neg ecx
    rcx = t1688;

    // 0x142069be8: sete cl
    rcx = t1689;

    // 0x142069beb: and r9b, cl
    r9 = t1690;

    // 0x142069bf2: seta cl
    rcx = t1691;

    // 0x142069bf5: or cl, r9b
    rcx = t1692;

    // 0x142069bf8: add cl, al
    rcx = t1693;

    // 0x142069bfa: add bl, r12b
    rbx = t1694;

    // 0x142069c02: and esi, eax
    rsi = t1695;

    // 0x142069c04: add bl, r10b
    rbx = t1696;

    // 0x142069c07: sub bl, cl
    rbx = t1697;

    // 0x142069c09: movzx eax, bl
    rax = t1698;

    // 0x142069c0c: shl eax, 0x1e
    rax = t1699;

    // 0x142069c0f: or esi, eax
    rsi = t1700;

    // 0x142069c16: and edx, eax
    rdx = t1701;

    // 0x142069c18: shr esi, 0x13
    rsi = t1702;

    // 0x142069c1b: imul eax, esi, 0xf9880000
    rax = t1703;

    // 0x142069c21: imul esi, edx, 0x4280bf31
    rsi = t1704;

    // 0x142069c27: add esi, eax
    rsi = t1705;

    // 0x142069c29: mov edi, esi
    rdi = t1705;

    // 0x142069c2b: shr edi, 0xf
    rdi = t1706;

    // 0x142069c33: lea eax, [rsi + rdx]
    rax = t1707;

    // 0x142069c36: mov ecx, eax
    rcx = t1707;

    // 0x142069c38: and ecx, r14d
    rcx = t1708;

    // 0x142069c3f: setb bl
    rbx = t1709;

    // 0x142069c42: add edi, ebx
    rdi = t1710;

    // 0x142069c4a: lea edx, [rdi + r8]
    rdx = t1711;

    // 0x142069c4e: mov r9d, edx
    r9 = t1711;

    // 0x142069c51: and r9d, r14d
    r9 = t1712;

    // 0x142069c54: mov r10d, r9d
    r10 = t1712;

    // 0x142069c57: shr r10d, 9
    r10 = t1713;

    // 0x142069c5b: shr esi, 0x1e
    rsi = t1714;

    // 0x142069c64: sete dil
    rdi = t1715;

    // 0x142069c68: and bl, dil
    rbx = t1716;

    // 0x142069c6e: setb dil
    rdi = t1717;

    // 0x142069c72: or dil, bl
    rdi = t1718;

    // 0x142069c75: add dil, sil
    rdi = t1719;

    // 0x142069c78: shl dil, 6
    rdi = t1720;

    // 0x142069c7c: or r10b, dil
    r10 = t1721;

    // 0x142069c7f: add r10b, 0x40
    r10 = t1722;

    // 0x142069c83: mov esi, edx
    rsi = t1711;

    // 0x142069c85: shl esi, 7
    rsi = t1723;

    // 0x142069c88: and esi, 0xff00
    rsi = t1724;

    // 0x142069c8e: movzx edi, r10b
    rdi = t1725;

    // 0x142069c92: or edi, esi
    rdi = t1726;

    // 0x142069c94: shl ecx, 8
    rcx = t1727;

    // 0x142069c97: and ecx, 0x7f0000
    rcx = t1728;

    // 0x142069c9d: or ecx, edi
    rcx = t1729;

    // 0x142069c9f: shl edx, 0x17
    rdx = t1730;

    // 0x142069ca2: or edx, ecx
    rdx = t1731;

    // 0x142069ca4: shl eax, 0x18
    rax = t1732;

    // 0x142069ca7: and edx, 0xffffff
    rdx = t1733;

    // 0x142069cad: or edx, eax
    rdx = t1734;

    // 0x142069caf: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v19888;

    // 0x142069cb6: mov rax, rdi
    rax = v23396;

    // 0x142069cc6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v20220;

    // 0x142069cca: add rcx, rdi
    rcx = v23409;

    // 0x142069ccd: and rcx, rsi
    rcx = t1735;

    // 0x142069cd0: mov rsi, rdi
    rsi = v23396;

    // 0x142069cda: adc esi, 0
    rsi = t1736;

    // 0x142069cdd: shl rsi, 0x27
    rsi = t1737;

    // 0x142069ce1: or rsi, rcx
    rsi = t1738;

    // 0x142069cee: mov rax, qword ptr [rbp - 0x28]
    rax = v20788;

    // 0x142069cfe: sub rdi, rsi
    rdi = t1739;

    // 0x142069d01: mov r15, qword ptr [rbp - 0xb8]
    r15 = v20705;

    // 0x142069d08: imul rdi, r15
    rdi = t1740;

    // 0x142069d13: sub r11, rsi
    r11 = t1741;

    // 0x142069d16: add rsi, rdi
    rsi = t1742;

    // 0x142069d19: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v19138;

    // 0x142069d20: lea ecx, [rcx*8]
    rcx = t1743;

    // 0x142069d27: shr edx, cl
    rdx = t1744;

    // 0x142069d29: sub r11, rdi
    r11 = t1745;

    // 0x142069d2c: mov ebx, edx
    rbx = t1744;

    // 0x142069d2e: mov r10, qword ptr [rbp - 0x70]
    r10 = v19814;

    // 0x142069d32: and bl, r10b
    rbx = t1746;

    // 0x142069d35: add bl, bl
    rbx = t1746;

    // 0x142069d37: lea ecx, [rdx + r10]
    rcx = t1744;

    // 0x142069d3b: mov edi, ecx
    rdi = t1744;

    // 0x142069d3d: sub cl, bl
    rcx = t1747;

    // 0x142069d3f: mov r14, qword ptr [rbp - 0x18]
    r14 = v19161;

    // 0x142069d43: imul r11, r14
    r11 = t1748;

    // 0x142069d47: mov ebx, edx
    rbx = t1744;

    // 0x142069d49: and bl, 0x1f
    rbx = t1749;

    // 0x142069d4c: and dil, 0x1f
    rdi = t1750;

    // 0x142069d57: mov r9d, edx
    r9 = t1744;

    // 0x142069d5a: shr r9b, 5
    r9 = t1751;

    // 0x142069d67: adc r9b, r8b
    r9 = t1751;

    // 0x142069d6a: and cl, 0x1f
    rcx = t1752;

    // 0x142069d70: sbb r9b, dl
    r9 = t1751;

    // 0x142069d73: shl r9b, 5
    r9 = t1753;

    // 0x142069d77: or r9b, cl
    r9 = t1754;

    // 0x142069d7e: mov r8d, dword ptr [r13 + rax]
    r8 = t1755;

    // 0x142069d83: mov esi, r8d
    rsi = t1755;

    // 0x142069d8c: and esi, r9d
    rsi = t1756;

    // 0x142069d98: lea ecx, [r8 + rdx]
    rcx = t1755;

    // 0x142069d9c: mov edi, ecx
    rdi = t1755;

    // 0x142069d9e: and edi, r9d
    rdi = t1757;

    // 0x142069daa: sub ecx, edx
    rcx = t1755;

    // 0x142069dac: and ecx, r9d
    rcx = t1758;

    // 0x142069daf: mov edx, r8d
    rdx = t1755;

    // 0x142069db6: shr edx, 0xf
    rdx = t1759;

    // 0x142069db9: mov ebx, edx
    rbx = t1759;

    // 0x142069dbb: and ebx, r9d
    rbx = t1760;

    // 0x142069dc1: adc dx, 0
    rdx = t1761;

    // 0x142069dc5: mov esi, edx
    rsi = t1762;

    // 0x142069dc7: and esi, r9d
    rsi = t1763;

    // 0x142069dd3: sbb dx, 0
    rdx = t1761;

    // 0x142069dd7: mov edi, edx
    rdi = t1764;

    // 0x142069dd9: shl edx, 0xf
    rdx = t1765;

    // 0x142069ddc: or edx, ecx
    rdx = t1766;

    // 0x142069dde: and edi, r12d
    rdi = t1767;

    // 0x142069de1: mov ecx, r8d
    rcx = t1755;

    // 0x142069de4: shr ecx, 0x1e
    rcx = t1768;

    // 0x142069dea: adc cl, 0
    rcx = t1769;

    // 0x142069df0: sbb cl, 0
    rcx = t1769;

    // 0x142069df3: movzx esi, cl
    rsi = t1770;

    // 0x142069df6: shl esi, 0x1e
    rsi = t1771;

    // 0x142069dfe: and edx, ecx
    rdx = t1772;

    // 0x142069e00: or edx, esi
    rdx = t1773;

    // 0x142069e11: mov r11, qword ptr [rbp - 0xa8]
    r11 = v19142;

    // 0x142069e18: xor rax, r11
    rax = t1774;

    // 0x142069e25: sub rdx, rax
    rdx = t1775;

    // 0x142069e28: mov rsi, qword ptr [rbp - 0x60]
    rsi = v20057;

    // 0x142069e2c: add rsi, rdx
    rsi = t1776;

    // 0x142069e2f: add rdx, qword ptr [rbp - 0x58]
    rdx = t1777;

    // 0x142069e33: mov r8, r15
    r8 = v23487;

    // 0x142069e36: imul rsi, r15
    rsi = t1778;

    // 0x142069e3a: sub rdx, rsi
    rdx = t1779;

    // 0x142069e3d: mov r15, qword ptr [rbp - 0x10]
    r15 = v19140;

    // 0x142069e41: add rax, r15
    rax = t1780;

    // 0x142069e44: add rax, rsi
    rax = t1781;

    // 0x142069e47: mov r9, r14
    r9 = v23563;

    // 0x142069e4a: imul rdx, r14
    rdx = t1782;

    // 0x142069e4e: add rax, rdx
    rax = t1783;

    // 0x142069e5b: mov edx, dword ptr [rsi + rax]
    rdx = t1773;

    // 0x142069e5e: lea edi, [rdx + 1]
    rdi = t1784;

    // 0x142069e61: mov ebx, edi
    rbx = t1784;

    // 0x142069e63: and ebx, r12d
    rbx = t1785;

    // 0x142069e66: mov r10d, edx
    r10 = t1773;

    // 0x142069e69: shr r10d, 0xf
    r10 = t1786;

    // 0x142069e71: adc r10w, 0
    r10 = t1787;

    // 0x142069e76: or edi, r10d
    rdi = t1788;

    // 0x142069e79: shl r10d, 0xf
    r10 = t1789;

    // 0x142069e7d: or r10d, ebx
    r10 = t1790;

    // 0x142069e80: and edi, r12d
    rdi = t1791;

    // 0x142069e83: shr edx, 0x1e
    rdx = t1792;

    // 0x142069e8a: adc dl, 0
    rdx = t1793;

    // 0x142069e8d: and r10d, ecx
    r10 = t1794;

    // 0x142069e90: movzx ecx, dl
    rcx = t1795;

    // 0x142069e93: shl ecx, 0x1e
    rcx = t1796;

    // 0x142069e96: or r10d, ecx
    r10 = t1797;

    // 0x142069e99: mov r13, r10
    r13 = v24139;

    // 0x142069eaa: xor rcx, r11
    rcx = t1798;

    // 0x142069ead: add rcx, qword ptr [rbp - 0x40]
    rcx = t1799;

    // 0x142069eb1: mov r14, qword ptr [rbp - 0x68]
    r14 = v19642;

    // 0x142069ebc: sub rdx, r14
    rdx = t1800;

    // 0x142069ebf: imul rdx, r8
    rdx = t1801;

    // 0x142069ec3: add r14, rdx
    r14 = t1802;

    // 0x142069ec6: sub rcx, rdx
    rcx = t1803;

    // 0x142069ed3: add rdx, rcx
    rdx = t1804;

    // 0x142069ee0: xor r8, r11
    r8 = t1805;

    // 0x142069eed: xor rcx, r11
    rcx = t1806;

    // 0x142069ef0: sub rcx, r8
    rcx = t1807;

    // 0x142069efd: add rdi, rcx
    rdi = t1808;

    // 0x142069f00: add r8, r15
    r8 = t1809;

    // 0x142069f03: imul rdi, r9
    rdi = t1810;

    // 0x142069f07: mov r15, r9
    r15 = v24005;

    // 0x142069f0a: add r8, rdi
    r8 = t1811;

    // 0x142069f1e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v19349;

    // 0x142069f25: mov rdi, rbx
    rdi = v24289;

    // 0x142069f28: xor rdi, r8
    rdi = t1812;

    // 0x142069f2b: imul rdi, r8
    rdi = t1813;

    // 0x142069f2f: mov rcx, rdi
    rcx = v24300;

    // 0x142069f32: shr rcx, 0x3c
    rcx = t1814;

    // 0x142069f36: mov r9, rdi
    r9 = v24300;

    // 0x142069f39: shr r9, 0x20
    r9 = t1815;

    // 0x142069f3d: shr r9, cl
    r9 = t1816;

    // 0x142069f40: xor r9, rdi
    r9 = t1817;

    // 0x142069f4d: mov r11, rbx
    r11 = v24289;

    // 0x142069f50: xor r11, r10
    r11 = t1818;

    // 0x142069f53: imul r11, r10
    r11 = t1819;

    // 0x142069f57: mov rcx, r11
    rcx = v24347;

    // 0x142069f5a: shr rcx, 0x3c
    rcx = t1820;

    // 0x142069f5e: mov rdi, r11
    rdi = v24347;

    // 0x142069f61: shr rdi, 0x20
    rdi = t1821;

    // 0x142069f65: shr rdi, cl
    rdi = t1822;

    // 0x142069f68: imul r9, r8
    r9 = t1823;

    // 0x142069f6c: xor rdi, r11
    rdi = t1824;

    // 0x142069f6f: imul rdi, r10
    rdi = t1825;

    // 0x142069f73: xor r9, rdi
    r9 = t1826;

    // 0x142069f80: mov r11, rbx
    r11 = v24289;

    // 0x142069f83: mov r12, rbx
    r12 = v24289;

    // 0x142069f86: xor r11, r10
    r11 = t1827;

    // 0x142069f89: imul r11, r10
    r11 = t1828;

    // 0x142069f8d: mov rcx, r11
    rcx = v24411;

    // 0x142069f90: shr rcx, 0x3c
    rcx = t1829;

    // 0x142069f94: mov rbx, r11
    rbx = v24411;

    // 0x142069f97: shr rbx, 0x20
    rbx = t1830;

    // 0x142069f9b: shr rbx, cl
    rbx = t1831;

    // 0x142069fa8: add r8, r9
    r8 = t1832;

    // 0x142069fab: xor rbx, r11
    rbx = t1833;

    // 0x142069fae: imul rbx, r10
    rbx = t1834;

    // 0x142069fb2: xor rbx, rdi
    rbx = t1835;

    // 0x142069fbf: xor r9, rbx
    r9 = t1836;

    // 0x142069fcc: mov r11, r12
    r11 = v24402;

    // 0x142069fcf: xor r11, r10
    r11 = t1837;

    // 0x142069fd2: imul r11, r10
    r11 = t1838;

    // 0x142069fd6: mov rcx, r11
    rcx = v24488;

    // 0x142069fd9: shr rcx, 0x3c
    rcx = t1839;

    // 0x142069fdd: mov rbx, r11
    rbx = v24488;

    // 0x142069fe0: shr rbx, 0x20
    rbx = t1840;

    // 0x142069fe4: shr rbx, cl
    rbx = t1841;

    // 0x142069fe7: xor rbx, r11
    rbx = t1842;

    // 0x142069fea: imul rbx, r10
    rbx = t1843;

    // 0x142069fee: xor rbx, rdi
    rbx = t1844;

    // 0x142069ffb: xor rcx, rbx
    rcx = t1845;

    // 0x142069ffe: imul rdx, r15
    rdx = t1846;

    // 0x14206a004: or rcx, r9
    rcx = t1847;

    // 0x14206a007: sete bl
    rbx = t1848;

    // 0x14206a014: mov r10, r12
    r10 = v24402;

    // 0x14206a017: xor r10, r9
    r10 = t1849;

    // 0x14206a01a: imul r10, r9
    r10 = t1850;

    // 0x14206a01e: mov rcx, r10
    rcx = v24575;

    // 0x14206a021: shr rcx, 0x3c
    rcx = t1851;

    // 0x14206a025: mov r11, r10
    r11 = v24575;

    // 0x14206a028: shr r11, 0x20
    r11 = t1852;

    // 0x14206a02c: shr r11, cl
    r11 = t1853;

    // 0x14206a033: xor r11, r10
    r11 = t1854;

    // 0x14206a036: imul r11, r9
    r11 = t1855;

    // 0x14206a03a: xor r11, rdi
    r11 = t1856;

    // 0x14206a053: sete al
    rax = t1857;

    // 0x14206a056: and eax, ebx
    rax = t1858;

    // 0x14206a058: imul rax, r8
    rax = t1859;

    // 0x14206a05c: mov r9, rax
    r9 = v24653;

    // 0x14206a069: mov rax, rcx
    rax = v24639;

    // 0x14206a06c: mov r10, rcx
    r10 = v24639;

    // 0x14206a06f: xor rax, rsi
    rax = v24659;

    // 0x14206a076: mov rcx, rax
    rcx = v24672;

    // 0x14206a07d: mov rdx, rax
    rdx = v24672;

    // 0x14206a094: mov r8, r10
    r8 = v24663;

    // 0x14206a097: xor r8, rdi
    r8 = v24708;

    // 0x14206a09e: mov rcx, r8
    rcx = v24719;

    // 0x14206a0a5: mov rax, r8
    rax = v24719;

    // 0x14206a0d8: mov rdi, r10
    rdi = v24663;

    // 0x14206a0db: xor rdi, rdx
    rdi = v24783;

    // 0x14206a0e2: mov rcx, rdi
    rcx = v24794;

    // 0x14206a0e9: mov r8, rdi
    r8 = v24794;

    // 0x14206a110: or rcx, rsi
    rcx = v24772;

    // 0x14206a120: mov rdi, r10
    rdi = v24663;

    // 0x14206a127: xor rdi, rsi
    rdi = v24870;

    // 0x14206a12e: mov rcx, rdi
    rcx = v24892;

    // 0x14206a135: mov r8, rdi
    r8 = v24892;

    // 0x14206a15c: mov r8, rsi
    r8 = v24956;

    // 0x14206a16d: mov rdi, r10
    rdi = v24663;

    // 0x14206a170: xor rdi, rsi
    rdi = v24964;

    // 0x14206a177: mov rcx, rdi
    rcx = v24975;

    // 0x14206a17e: mov r10, rdi
    r10 = v24975;

    // 0x14206a18b: mov rbx, r8
    rbx = v25004;

    // 0x14206a1a3: mov r8, qword ptr [rbp - 0x70]
    r8 = v19814;

    // 0x14206a1a7: mov rdi, r8
    rdi = v25037;

    // 0x14206a1aa: xor rdi, rsi
    rdi = v25035;

    // 0x14206a1b1: mov rcx, rdi
    rcx = v25048;

    // 0x14206a1b8: mov rdx, rdi
    rdx = v25048;

    // 0x14206a1c2: xor r10, rax
    r10 = 0x5d0f60e0b95ff9d8;

    // 0x14206a1c8: imul rdx, rsi
    rdx = 0x13d7089125711260;

    // 0x14206a1cc: movabs rsi, 0xccaa74da73372455
    rsi = 0xccaa74da73372455;

    // 0x14206a1d6: mov rdi, r8
    rdi = v25037;

    // 0x14206a1d9: xor rdi, rsi
    rdi = v25095;

    // 0x14206a1dc: imul rdi, rsi
    rdi = 0x1f957f48ffae0439;

    // 0x14206a1e0: mov rcx, rdi
    rcx = v25106;

    // 0x14206a1e3: shr rcx, 0x3c
    rcx = 0x1;

    // 0x14206a1e7: mov rax, rdi
    rax = v25106;

    // 0x14206a1f4: imul rax, rsi
    rax = 0xac3f52a3d18f5f21;

    // 0x14206a1f8: mov r11, r9
    r11 = v24657;

    // 0x14206a1fb: neg r11
    r11 = t1860;

    // 0x140402d2a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140402d2f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1861;
    *(uint8_t*)0x7fff001fee4e = t1862;
    *(uint8_t*)0x7fff001fee4d = t1863;
    *(uint8_t*)0x7fff001fee4c = t1864;
    *(uint8_t*)0x7fff001fee4b = t1865;
    *(uint8_t*)0x7fff001fee4a = t1866;
    *(uint8_t*)0x7fff001fee49 = t1867;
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
    *(uint8_t*)0x7fff001fee77 = t1868;
    *(uint8_t*)0x7fff001fee76 = t1869;
    *(uint8_t*)0x7fff001fee75 = t1870;
    *(uint8_t*)0x7fff001fee74 = t1871;
    *(uint8_t*)0x7fff001fee73 = t1872;
    *(uint8_t*)0x7fff001fee72 = t1873;
    *(uint8_t*)0x7fff001fee71 = t1874;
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
    *(uint8_t*)0x7fff001fee97 = t1875;
    *(uint8_t*)0x7fff001fee96 = t1876;
    *(uint8_t*)0x7fff001fee95 = t1877;
    *(uint8_t*)0x7fff001fee94 = t1878;
    *(uint8_t*)0x7fff001fee93 = t1879;
    *(uint8_t*)0x7fff001fee92 = t1880;
    *(uint8_t*)0x7fff001fee91 = t1881;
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
    *(uint8_t*)0x7fff001feecf = t1882;
    *(uint8_t*)0x7fff001feece = t1883;
    *(uint8_t*)0x7fff001feecd = t1884;
    *(uint8_t*)0x7fff001feecc = t1885;
    *(uint8_t*)0x7fff001feecb = t1886;
    *(uint8_t*)0x7fff001feeca = t1887;
    *(uint8_t*)0x7fff001feec9 = t1888;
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
    *(uint8_t*)0x7fff001fee27 = t1889;
    *(uint8_t*)0x7fff001fee26 = t1890;
    *(uint8_t*)0x7fff001fee25 = t1891;
    *(uint8_t*)0x7fff001fee24 = t1892;
    *(uint8_t*)0x7fff001fee23 = t1893;
    *(uint8_t*)0x7fff001fee22 = t1894;
    *(uint8_t*)0x7fff001fee21 = t1895;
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
    *(uint8_t*)0x7fff001fef2f = t1896;
    *(uint8_t*)0x7fff001fef2e = t1897;
    *(uint8_t*)0x7fff001fef2d = t1898;
    *(uint8_t*)0x7fff001fef2c = t1899;
    *(uint8_t*)0x7fff001fef2b = t1900;
    *(uint8_t*)0x7fff001fef2a = t1901;
    *(uint8_t*)0x7fff001fef29 = t1902;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1903;
    *(uint8_t*)0x7fff001fef3e = t1904;
    *(uint8_t*)0x7fff001fef3d = t1905;
    *(uint8_t*)0x7fff001fef3c = t1906;
    *(uint8_t*)0x7fff001fef3b = t1907;
    *(uint8_t*)0x7fff001fef3a = t1908;
    *(uint8_t*)0x7fff001fef39 = t1909;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1910;
    *(uint8_t*)0x7fff001fef46 = t1911;
    *(uint8_t*)0x7fff001fef45 = t1912;
    *(uint8_t*)0x7fff001fef44 = t1913;
    *(uint8_t*)0x7fff001fef43 = t1914;
    *(uint8_t*)0x7fff001fef42 = t1915;
    *(uint8_t*)0x7fff001fef41 = t1916;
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
    *(uint8_t*)0x7fff001fef67 = t1917;
    *(uint8_t*)0x7fff001fef66 = t1918;
    *(uint8_t*)0x7fff001fef65 = t1919;
    *(uint8_t*)0x7fff001fef64 = t1920;
    *(uint8_t*)0x7fff001fef63 = t1921;
    *(uint8_t*)0x7fff001fef62 = t1922;
    *(uint8_t*)0x7fff001fef61 = t1923;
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
    *(uint8_t*)0x7fff001fef97 = t1924;
    *(uint8_t*)0x7fff001fef96 = t1925;
    *(uint8_t*)0x7fff001fef95 = t1926;
    *(uint8_t*)0x7fff001fef94 = t1927;
    *(uint8_t*)0x7fff001fef93 = t1928;
    *(uint8_t*)0x7fff001fef92 = t1929;
    *(uint8_t*)0x7fff001fef91 = t1930;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1931;
    *(uint8_t*)0x7fff001fef9e = t1932;
    *(uint8_t*)0x7fff001fef9d = t1933;
    *(uint8_t*)0x7fff001fef9c = t1934;
    *(uint8_t*)0x7fff001fef9b = t1935;
    *(uint8_t*)0x7fff001fef9a = t1936;
    *(uint8_t*)0x7fff001fef99 = t1937;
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
    *(uint8_t*)0x7fff001fefb7 = t1938;
    *(uint8_t*)0x7fff001fefb6 = t1939;
    *(uint8_t*)0x7fff001fefb5 = t1940;
    *(uint8_t*)0x7fff001fefb4 = t1941;
    *(uint8_t*)0x7fff001fefb3 = t1942;
    *(uint8_t*)0x7fff001fefb2 = t1943;
    *(uint8_t*)0x7fff001fefb1 = t1944;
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

    // 0x140402d39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14193eefb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14193ef0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407f97e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t1917;
    *(uint8_t*)0x7fff001fee36 = t1918;
    *(uint8_t*)0x7fff001fee35 = t1919;
    *(uint8_t*)0x7fff001fee34 = t1920;
    *(uint8_t*)0x7fff001fee33 = t1921;
    *(uint8_t*)0x7fff001fee32 = t1922;
    *(uint8_t*)0x7fff001fee31 = t1923;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407f97f3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1407f980a: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = t1945;
    *(uint8_t*)0x7fff001febd6 = t1946;
    *(uint8_t*)0x7fff001febd5 = t1947;
    *(uint8_t*)0x7fff001febd4 = t1948;
    *(uint8_t*)0x7fff001febd3 = t1949;
    *(uint8_t*)0x7fff001febd2 = t1950;
    *(uint8_t*)0x7fff001febd1 = t1951;
    *(uint64_t*)0x7fff001febd0 = v2805;

    // 0x1407f9826: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1407f983a: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2842;

    // 0x1407f9857: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2803;

    // 0x1407f9869: mov edx, esi
    *(bytes<0>*)<sym> = t1952;

    // 0x1407f986b: shr edx, 0x11
    *(bytes<0>*)<sym> = t1953;

    // 0x1407f9873: mov eax, esi
    *(bytes<0>*)<sym> = t1952;

    // 0x1407f9875: and eax, edi
    *(bytes<0>*)<sym> = t1954;

    // 0x1407f9877: lea ecx, [rsi + 0x18001]
    *(bytes<0>*)<sym> = t1955;

    // 0x1407f987d: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t1956;
    *(uint8_t*)0x7fff001fecc6 = t1957;
    *(uint8_t*)0x7fff001fecc5 = t1958;
    *(uint8_t*)0x7fff001fecc4 = t1959;
    *(uint8_t*)0x7fff001fecc3 = t1960;
    *(uint8_t*)0x7fff001fecc2 = t1961;
    *(uint8_t*)0x7fff001fecc1 = t1962;
    *(uint64_t*)0x7fff001fecc0 = v2898;

    // 0x1407f9884: and ecx, edi
    *(bytes<0>*)<sym> = t1963;

    // 0x1407f9886: cmp ecx, eax
    *(bytes<0>*)<sym> = t1964;

    // 0x1407f988c: dec edx
    *(bytes<0>*)<sym> = t1965;

    // 0x1407f988e: shr edx, 0xe
    *(bytes<0>*)<sym> = t1966;

    // 0x1407f9891: and edx, 1
    *(bytes<0>*)<sym> = t1967;

    // 0x1407f9894: mov eax, esi
    *(bytes<0>*)<sym> = t1952;

    // 0x1407f9896: shr eax, 0x1f
    *(bytes<0>*)<sym> = t1968;

    // 0x1407f989f: mov ecx, esi
    *(bytes<0>*)<sym> = t1952;

    // 0x1407f991b: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t1969;
    *(uint8_t*)0x7fff001fecae = t1970;
    *(uint8_t*)0x7fff001fecad = t1971;
    *(uint8_t*)0x7fff001fecac = t1972;
    *(uint8_t*)0x7fff001fecab = t1960;
    *(uint8_t*)0x7fff001fecaa = t1961;
    *(uint8_t*)0x7fff001feca9 = t1962;
    *(uint64_t*)0x7fff001feca8 = v3022;

    // 0x1407f99a0: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2873;

    // 0x1407f99aa: movzx eax, dl
    *(bytes<0>*)<sym> = t1973;
    *(bytes<0>*)<sym> = t1974;

    // 0x1407f99ad: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1975;
    *(uint8_t*)0x7fff001fed8e = t1976;
    *(uint8_t*)0x7fff001fed8d = t1977;
    *(uint8_t*)0x7fff001fed8c = t1978;
    *(uint8_t*)0x7fff001fed8b = t1979;
    *(uint8_t*)0x7fff001fed8a = t1980;
    *(uint8_t*)0x7fff001fed89 = t1981;
    *(uint64_t*)0x7fff001fed88 = v3353;

    // 0x1407f99bb: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t1982;
    *(uint8_t*)0x7fff001fedb6 = t1983;
    *(uint8_t*)0x7fff001fedb5 = t1984;
    *(uint8_t*)0x7fff001fedb4 = t1985;
    *(uint8_t*)0x7fff001fedb3 = t1986;
    *(uint8_t*)0x7fff001fedb2 = t1987;
    *(uint8_t*)0x7fff001fedb1 = t1988;
    *(uint64_t*)0x7fff001fedb0 = v3370;

    // 0x1407f99bf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1989;
    *(uint8_t*)0x7fff001fee16 = t1990;
    *(uint8_t*)0x7fff001fee15 = t1991;
    *(uint8_t*)0x7fff001fee14 = t1992;
    *(uint8_t*)0x7fff001fee13 = t1993;
    *(uint8_t*)0x7fff001fee12 = t1994;
    *(uint8_t*)0x7fff001fee11 = t1995;
    *(uint64_t*)0x7fff001fee10 = v3366;

    // 0x1407f99cf: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdc1fee3ea583fa;

    // 0x1407f99d5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3417;

    // 0x1407f99e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3432;

    // 0x1407f99f1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1996;
    *(uint8_t*)0x7fff001fee2e = t1997;
    *(uint8_t*)0x7fff001fee2d = t1998;
    *(uint8_t*)0x7fff001fee2c = t1999;
    *(uint8_t*)0x7fff001fee2b = t2000;
    *(uint8_t*)0x7fff001fee2a = t2001;
    *(uint8_t*)0x7fff001fee29 = t2002;
    *(uint64_t*)0x7fff001fee28 = v3467;

    // 0x1407f9a03: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t2003;
    *(uint8_t*)0x7fff001febde = t2004;
    *(uint8_t*)0x7fff001febdd = t2005;
    *(uint8_t*)0x7fff001febdc = t2006;
    *(uint8_t*)0x7fff001febdb = t2007;
    *(uint8_t*)0x7fff001febda = t2008;
    *(uint8_t*)0x7fff001febd9 = t2009;
    *(uint64_t*)0x7fff001febd8 = v3484;

    // 0x1407f9a18: mov eax, ecx
    *(bytes<0>*)<sym> = t2010;

    // 0x1407f9a1f: and eax, ebx
    *(bytes<0>*)<sym> = t2011;

    // 0x1407f9a21: mov edx, ecx
    *(bytes<0>*)<sym> = t2010;

    // 0x1407f9a26: shr edx, 0x1d
    *(bytes<0>*)<sym> = t2012;

    // 0x1407f9a29: lea esi, [rdx + 2]
    *(bytes<0>*)<sym> = t2013;

    // 0x1407f9a2e: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t2014;

    // 0x1407f9a34: cmp dl, sil
    *(bytes<0>*)<sym> = t2015;

    // 0x1407f9a40: mov r14d, edi
    *(bytes<0>*)<sym> = t2016;

    // 0x1407f9a43: shr r14d, cl
    *(bytes<0>*)<sym> = t2017;

    // 0x1407f9a49: and edx, edi
    *(bytes<0>*)<sym> = t2018;

    // 0x1407f9a4b: lea ecx, [r14 + rdi]
    *(bytes<0>*)<sym> = t2019;

    // 0x1407f9a52: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = t2020;
    *(uint8_t*)0x7fff001febe6 = t2021;
    *(uint8_t*)0x7fff001febe5 = t2022;
    *(uint8_t*)0x7fff001febe4 = t2023;
    *(uint8_t*)0x7fff001febe3 = t2024;
    *(uint8_t*)0x7fff001febe2 = t2025;
    *(uint8_t*)0x7fff001febe1 = t2026;
    *(uint64_t*)0x7fff001febe0 = v3519;

    // 0x1407f9a5b: sub ecx, edx
    *(bytes<0>*)<sym> = t2027;

    // 0x1407f9a5d: sub ecx, edx
    *(bytes<0>*)<sym> = t2028;

    // 0x1407f9a5f: and esi, ebx
    *(bytes<0>*)<sym> = t2029;

    // 0x1407f9a61: mov edi, r8d
    *(bytes<0>*)<sym> = t2030;

    // 0x1407f9a64: shr edi, 0x11
    *(bytes<0>*)<sym> = t2031;

    // 0x1407f9a67: shr r14d, 0x11
    *(bytes<0>*)<sym> = t2032;

    // 0x1407f9a6b: shr edx, 0x10
    *(bytes<0>*)<sym> = t2033;

    // 0x1407f9a6e: and ecx, ebx
    *(bytes<0>*)<sym> = t2034;

    // 0x1407f9a70: cmp esi, ecx
    *(bytes<0>*)<sym> = t2035;

    // 0x1407f9a76: cmp esi, eax
    *(bytes<0>*)<sym> = t2036;

    // 0x1407f9a7c: sub r14d, edx
    *(bytes<0>*)<sym> = t2037;

    // 0x1407f9a82: shl r14d, 0x11
    *(bytes<0>*)<sym> = t2038;

    // 0x1407f9a86: or r14d, ecx
    *(bytes<0>*)<sym> = t2039;

    // 0x1407f9a91: and eax, ecx
    *(bytes<0>*)<sym> = t2040;

    // 0x1407f9a98: and r14d, ecx
    *(bytes<0>*)<sym> = t2041;

    // 0x1407f9a9b: shr eax, 0xb
    *(bytes<0>*)<sym> = t2042;

    // 0x1407f9a9e: imul ecx, eax, 0x607
    *(bytes<0>*)<sym> = t2043;

    // 0x1407f9aa4: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t2044;
    *(uint8_t*)0x7fff001fedf2 = t2045;
    *(uint8_t*)0x7fff001fedf1 = t2046;
    *(uint32_t*)0x7fff001fedf0 = v3768;

    // 0x1407f9aa7: shl ecx, 0xb
    *(bytes<0>*)<sym> = t2047;

    // 0x1407f9aaa: imul esi, r14d, 0x457
    *(bytes<0>*)<sym> = t2048;

    // 0x1407f9ab1: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = t2049;
    *(uint8_t*)0x7fff001fed62 = t2050;
    *(uint8_t*)0x7fff001fed61 = t2051;
    *(uint32_t*)0x7fff001fed60 = v3788;

    // 0x1407f9aba: shl r9d, 0xb
    *(bytes<0>*)<sym> = t2052;

    // 0x1407f9abe: imul esi, r14d, 0x607
    *(bytes<0>*)<sym> = t2053;

    // 0x1407f9ac5: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t2054;
    *(uint8_t*)0x7fff001fee22 = t2055;
    *(uint8_t*)0x7fff001fee21 = t2056;
    *(uint32_t*)0x7fff001fee20 = v3810;

    // 0x1407f9ac8: add r9d, esi
    *(bytes<0>*)<sym> = t2057;

    // 0x1407f9ace: add r9d, ecx
    *(bytes<0>*)<sym> = t2058;

    // 0x1407f9ad6: lea r8d, [r9 + rcx]
    *(bytes<0>*)<sym> = t2059;

    // 0x1407f9add: shl r11d, 0xd
    *(bytes<0>*)<sym> = t2060;

    // 0x1407f9ae4: and esi, r8d
    *(bytes<0>*)<sym> = t2061;

    // 0x1407f9ae7: add esi, esi
    *(bytes<0>*)<sym> = t2062;

    // 0x1407f9aef: sub r9d, esi
    *(bytes<0>*)<sym> = t2063;

    // 0x1407f9afa: and r15d, esi
    *(bytes<0>*)<sym> = t2064;

    // 0x1407f9b00: shr esi, 3
    *(bytes<0>*)<sym> = t2065;

    // 0x1407f9b09: and esi, r12d
    *(bytes<0>*)<sym> = t2066;

    // 0x1407f9b0c: shr r15d, 3
    *(bytes<0>*)<sym> = t2067;

    // 0x1407f9b10: or r15d, esi
    *(bytes<0>*)<sym> = t2068;

    // 0x1407f9b18: and edx, esi
    *(bytes<0>*)<sym> = t2069;

    // 0x1407f9b1f: and r10d, esi
    *(bytes<0>*)<sym> = t2070;

    // 0x1407f9b22: and edi, esi
    *(bytes<0>*)<sym> = t2071;

    // 0x1407f9b2a: and r13d, r12d
    *(bytes<0>*)<sym> = t2072;

    // 0x1407f9b30: and ebx, r12d
    *(bytes<0>*)<sym> = t2073;

    // 0x1407f9b35: shr ecx, 0x10
    *(bytes<0>*)<sym> = t2074;

    // 0x1407f9b38: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t2075;
    *(uint8_t*)0x7fff001fed6e = t2076;
    *(uint8_t*)0x7fff001fed6d = t2077;
    *(uint8_t*)0x7fff001fed6c = t2078;
    *(uint8_t*)0x7fff001fed6b = t2079;
    *(uint8_t*)0x7fff001fed6a = t2080;
    *(uint8_t*)0x7fff001fed69 = t2081;
    *(uint64_t*)0x7fff001fed68 = v3988;

    // 0x1407f9b42: shr r12d, 0x11
    *(bytes<0>*)<sym> = t2082;

    // 0x1407f9b46: imul eax, eax, 0x457
    *(bytes<0>*)<sym> = t2083;

    // 0x1407f9b4c: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = t2084;
    *(uint8_t*)0x7fff001fed2a = t2085;
    *(uint8_t*)0x7fff001fed29 = t2086;
    *(uint32_t*)0x7fff001fed28 = v4016;

    // 0x1407f9b52: imul r14d, r14d, 0xaa
    *(bytes<0>*)<sym> = t2087;

    // 0x1407f9b59: shr edx, 5
    *(bytes<0>*)<sym> = t2088;

    // 0x1407f9b5c: imul eax, edx, 0x607
    *(bytes<0>*)<sym> = t2089;

    // 0x1407f9b68: shr edx, 0xb
    *(bytes<0>*)<sym> = t2090;

    // 0x1407f9b6e: shr ecx, 0xb
    *(bytes<0>*)<sym> = t2091;

    // 0x1407f9b73: cmp dword ptr [rbp - 0x10], r10d
    *(bytes<0>*)<sym> = t2092;

    // 0x1407f9b7b: add eax, r14d
    *(bytes<0>*)<sym> = t2093;

    // 0x1407f9b7e: add eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t2094;

    // 0x1407f9b84: add eax, edx
    *(bytes<0>*)<sym> = t2095;

    // 0x1407f9b86: add eax, ecx
    *(bytes<0>*)<sym> = t2096;

    // 0x1407f9b88: cmp edi, r10d
    *(bytes<0>*)<sym> = t2097;

    // 0x1407f9b8b: adc eax, esi
    *(bytes<0>*)<sym> = t2098;

    // 0x1407f9b8d: shl eax, 5
    *(bytes<0>*)<sym> = t2099;

    // 0x1407f9b90: cmp ebx, r13d
    *(bytes<0>*)<sym> = t2100;

    // 0x1407f9b98: add r12d, eax
    *(bytes<0>*)<sym> = t2101;

    // 0x1407f9ba0: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t2102;

    // 0x1407f9ba4: shl ecx, 0xe
    *(bytes<0>*)<sym> = t2103;

    // 0x1407f9bb0: shl eax, 0xd
    *(bytes<0>*)<sym> = t2104;

    // 0x1407f9bb3: or eax, ecx
    *(bytes<0>*)<sym> = t2105;

    // 0x1407f9bb5: or eax, r15d
    *(bytes<0>*)<sym> = t2106;

    // 0x1407f9bba: shl ecx, 0x10
    *(bytes<0>*)<sym> = t2107;

    // 0x1407f9bc2: and r11d, edx
    *(bytes<0>*)<sym> = t2108;

    // 0x1407f9bca: or r11d, ecx
    *(bytes<0>*)<sym> = t2109;

    // 0x1407f9bcd: add r9d, r11d
    *(bytes<0>*)<sym> = t2110;

    // 0x1407f9bd3: add r11d, r8d
    *(bytes<0>*)<sym> = t2111;

    // 0x1407f9bd6: lea esi, [rsi + r12*2]
    *(bytes<0>*)<sym> = t2112;

    // 0x1407f9bda: add esi, 0xc608
    *(bytes<0>*)<sym> = t2113;

    // 0x1407f9be0: and esi, eax
    *(bytes<0>*)<sym> = t2114;

    // 0x1407f9be4: and ecx, edi
    *(bytes<0>*)<sym> = t2115;

    // 0x1407f9be6: and edx, 0x1e000
    *(bytes<0>*)<sym> = t2116;

    // 0x1407f9bec: shr ecx, 1
    *(bytes<0>*)<sym> = t2117;

    // 0x1407f9bf3: and r11d, ebx
    *(bytes<0>*)<sym> = t2118;

    // 0x1407f9bfb: add eax, r9d
    *(bytes<0>*)<sym> = t2119;

    // 0x1407f9c00: and edi, ebx
    *(bytes<0>*)<sym> = t2120;

    // 0x1407f9c08: cmp r11d, edi
    *(bytes<0>*)<sym> = t2121;

    // 0x1407f9c0f: cmp r11d, edx
    *(bytes<0>*)<sym> = t2122;

    // 0x1407f9c16: sub ecx, esi
    *(bytes<0>*)<sym> = t2123;

    // 0x1407f9c21: add r8d, r10d
    *(bytes<0>*)<sym> = t2124;

    // 0x1407f9c29: and r8d, edx
    *(bytes<0>*)<sym> = t2125;

    // 0x1407f9c2c: and eax, r8d
    *(bytes<0>*)<sym> = t2126;

    // 0x1407f9c2f: add eax, eax
    *(bytes<0>*)<sym> = t2127;

    // 0x1407f9c31: lea ebx, [r8 + r9]
    *(bytes<0>*)<sym> = t2128;

    // 0x1407f9c35: add ebx, 0x13405
    *(bytes<0>*)<sym> = t2129;

    // 0x1407f9c3d: sub esi, eax
    *(bytes<0>*)<sym> = t2130;

    // 0x1407f9c47: and edx, r11d
    *(bytes<0>*)<sym> = t2131;

    // 0x1407f9c4a: shl edx, 5
    *(bytes<0>*)<sym> = t2132;

    // 0x1407f9c4f: shl eax, 5
    *(bytes<0>*)<sym> = t2133;

    // 0x1407f9c52: and eax, 0xffffe000
    *(bytes<0>*)<sym> = t2134;

    // 0x1407f9c57: or eax, edx
    *(bytes<0>*)<sym> = t2135;

    // 0x1407f9c5b: and edx, r14d
    *(bytes<0>*)<sym> = t2136;

    // 0x1407f9c60: and edi, esi
    *(bytes<0>*)<sym> = t2137;

    // 0x1407f9c62: add edi, edi
    *(bytes<0>*)<sym> = t2138;

    // 0x1407f9c67: shr r9d, 0x10
    *(bytes<0>*)<sym> = t2139;

    // 0x1407f9c6b: and ebx, r14d
    *(bytes<0>*)<sym> = t2140;

    // 0x1407f9c6e: cmp ebx, r8d
    *(bytes<0>*)<sym> = t2141;

    // 0x1407f9c75: cmp ebx, edx
    *(bytes<0>*)<sym> = t2142;

    // 0x1407f9c7b: lea r9d, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t2143;

    // 0x1407f9c7f: add r9d, 0xc608
    *(bytes<0>*)<sym> = t2144;

    // 0x1407f9c86: mov ebx, ecx
    *(bytes<0>*)<sym> = t2145;

    // 0x1407f9c88: add ebx, r10d
    *(bytes<0>*)<sym> = t2146;

    // 0x1407f9c8e: and ecx, r11d
    *(bytes<0>*)<sym> = t2147;

    // 0x1407f9c99: and r8d, 0xffffff80
    *(bytes<0>*)<sym> = t2148;

    // 0x1407f9c9d: shl r8d, 6
    *(bytes<0>*)<sym> = t2149;

    // 0x1407f9ca1: or r8d, ecx
    *(bytes<0>*)<sym> = t2150;

    // 0x1407f9ca4: shl ecx, 0x10
    *(bytes<0>*)<sym> = t2151;

    // 0x1407f9cad: and eax, r10d
    *(bytes<0>*)<sym> = t2152;

    // 0x1407f9cb0: or eax, ecx
    *(bytes<0>*)<sym> = t2153;

    // 0x1407f9cb2: add eax, esi
    *(bytes<0>*)<sym> = t2154;

    // 0x1407f9cb6: sub esi, edi
    *(bytes<0>*)<sym> = t2155;

    // 0x1407f9cbb: and r8d, r9d
    *(bytes<0>*)<sym> = t2156;

    // 0x1407f9cbe: and ecx, r10d
    *(bytes<0>*)<sym> = t2157;

    // 0x1407f9ccc: and esi, edi
    *(bytes<0>*)<sym> = t2158;

    // 0x1407f9cce: shr ecx, 1
    *(bytes<0>*)<sym> = t2159;

    // 0x1407f9cd0: and eax, edi
    *(bytes<0>*)<sym> = t2160;

    // 0x1407f9cd2: cmp eax, esi
    *(bytes<0>*)<sym> = t2161;

    // 0x1407f9cd9: cmp eax, edx
    *(bytes<0>*)<sym> = t2162;

    // 0x1407f9cde: sub ecx, r8d
    *(bytes<0>*)<sym> = t2163;

    // 0x1407f9ce7: and r15d, ecx
    *(bytes<0>*)<sym> = t2164;

    // 0x1407f9cea: shl ecx, 0x11
    *(bytes<0>*)<sym> = t2165;

    // 0x1407f9ced: or ecx, esi
    *(bytes<0>*)<sym> = t2166;

    // 0x1407f9cf5: and r13d, ecx
    *(bytes<0>*)<sym> = t2167;

    // 0x1407f9cfd: and ecx, eax
    *(bytes<0>*)<sym> = t2168;

    // 0x1407f9cff: lea eax, [rcx + rcx*2]
    *(bytes<0>*)<sym> = t2169;

    // 0x1407f9d02: shl eax, 3
    *(bytes<0>*)<sym> = t2170;

    // 0x1407f9d05: sub eax, ecx
    *(bytes<0>*)<sym> = t2171;

    // 0x1407f9d09: shl edi, 0xb
    *(bytes<0>*)<sym> = t2172;

    // 0x1407f9d0c: shr r13d, 0xb
    *(bytes<0>*)<sym> = t2173;

    // 0x1407f9d10: imul edx, r13d, 0x731
    *(bytes<0>*)<sym> = t2174;

    // 0x1407f9d1a: shl r9d, 0xb
    *(bytes<0>*)<sym> = t2175;

    // 0x1407f9d1e: imul r11d, ecx, 0x731
    *(bytes<0>*)<sym> = t2176;

    // 0x1407f9d25: add r9d, r11d
    *(bytes<0>*)<sym> = t2177;

    // 0x1407f9d2b: add r9d, edi
    *(bytes<0>*)<sym> = t2178;

    // 0x1407f9d33: and esi, edi
    *(bytes<0>*)<sym> = t2179;

    // 0x1407f9d38: and r8d, edi
    *(bytes<0>*)<sym> = t2180;

    // 0x1407f9d40: add r9d, ebx
    *(bytes<0>*)<sym> = t2181;

    // 0x1407f9d46: and r10d, r14d
    *(bytes<0>*)<sym> = t2182;

    // 0x1407f9d4c: shr edi, 0x11
    *(bytes<0>*)<sym> = t2183;

    // 0x1407f9d4f: imul ecx, ecx, 0x10a
    *(bytes<0>*)<sym> = t2184;

    // 0x1407f9d58: shr r14d, 5
    *(bytes<0>*)<sym> = t2185;

    // 0x1407f9d5c: imul r14d, r14d, 0x731
    *(bytes<0>*)<sym> = t2186;

    // 0x1407f9d63: shr eax, 0xb
    *(bytes<0>*)<sym> = t2187;

    // 0x1407f9d66: shr edx, 0xb
    *(bytes<0>*)<sym> = t2188;

    // 0x1407f9d6c: cmp r11d, esi
    *(bytes<0>*)<sym> = t2189;

    // 0x1407f9d73: lea r11d, [r13 + r13*2]
    *(bytes<0>*)<sym> = t2190;

    // 0x1407f9d78: lea r11d, [r14 + r11*8]
    *(bytes<0>*)<sym> = t2191;

    // 0x1407f9d7c: sub r11d, r13d
    *(bytes<0>*)<sym> = t2192;

    // 0x1407f9d7f: add r11d, ecx
    *(bytes<0>*)<sym> = t2193;

    // 0x1407f9d82: add r11d, eax
    *(bytes<0>*)<sym> = t2194;

    // 0x1407f9d85: add r11d, edx
    *(bytes<0>*)<sym> = t2195;

    // 0x1407f9d88: cmp r8d, esi
    *(bytes<0>*)<sym> = t2196;

    // 0x1407f9d8b: adc r11d, r15d
    *(bytes<0>*)<sym> = t2197;

    // 0x1407f9d8e: shl r11d, 5
    *(bytes<0>*)<sym> = t2198;

    // 0x1407f9d92: cmp r10d, ebx
    *(bytes<0>*)<sym> = t2199;

    // 0x1407f9d99: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t2200;

    // 0x1407f9d9d: add eax, 0x3672
    *(bytes<0>*)<sym> = t2201;

    // 0x1407f9da4: and ecx, 0x7f80
    *(bytes<0>*)<sym> = t2202;

    // 0x1407f9daa: shr ecx, 7
    *(bytes<0>*)<sym> = t2203;

    // 0x1407f9db0: shr edx, 8
    *(bytes<0>*)<sym> = t2204;

    // 0x1407f9db3: and edx, 0x100
    *(bytes<0>*)<sym> = t2205;

    // 0x1407f9db9: or edx, ecx
    *(bytes<0>*)<sym> = t2206;

    // 0x1407f9dbb: shl eax, 9
    *(bytes<0>*)<sym> = t2207;

    // 0x1407f9dbe: or eax, edx
    *(bytes<0>*)<sym> = t2208;

    // 0x1407f9dc3: shl ecx, 8
    *(bytes<0>*)<sym> = t2209;

    // 0x1407f9dc6: and ecx, 0xff0000
    *(bytes<0>*)<sym> = t2210;

    // 0x1407f9dcc: and eax, r12d
    *(bytes<0>*)<sym> = t2211;

    // 0x1407f9dcf: or eax, ecx
    *(bytes<0>*)<sym> = t2212;

    // 0x1407f9dd1: shl r9d, 0x18
    *(bytes<0>*)<sym> = t2213;

    // 0x1407f9dd5: or r9d, eax
    *(bytes<0>*)<sym> = t2214;

    // 0x1407f9df6: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t2215;

    // 0x1407f9dfa: and r8d, edx
    *(bytes<0>*)<sym> = t2216;

    // 0x1407f9e0e: mov edx, ecx
    *(bytes<0>*)<sym> = t2215;

    // 0x1407f9e13: shr edx, 0x16
    *(bytes<0>*)<sym> = t2217;

    // 0x1407f9e18: cmp esi, r8d
    *(bytes<0>*)<sym> = t2218;

    // 0x1407f9e1e: add edx, ecx
    *(bytes<0>*)<sym> = t2219;

    // 0x1407f9e2b: and esi, r10d
    *(bytes<0>*)<sym> = t2220;

    // 0x1407f9e34: cmp ebx, esi
    *(bytes<0>*)<sym> = t2221;

    // 0x1407f9e3c: test edx, edx
    *(bytes<0>*)<sym> = v5279;

    // 0x1407f9e42: and esi, ecx
    *(bytes<0>*)<sym> = t2222;

    // 0x1407f9e44: or esi, edi
    *(bytes<0>*)<sym> = t2223;

    // 0x1407f9e87: mov eax, edi
    *(bytes<0>*)<sym> = t2224;

    // 0x1407f9e8b: lea edx, [r14*8]
    *(bytes<0>*)<sym> = t2225;

    // 0x1407f9e93: lea esi, [rdx - 1]
    *(bytes<0>*)<sym> = t2226;

    // 0x1407f9e9a: cmp sil, 0x1f
    *(bytes<0>*)<sym> = t2227;

    // 0x1407f9ea4: cmp sil, dl
    *(bytes<0>*)<sym> = t2228;

    // 0x1407f9eb2: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5515;

    // 0x1407f9ebd: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = t2229;
    *(uint8_t*)0x7fff001fec06 = t2230;
    *(uint8_t*)0x7fff001fec05 = t2231;
    *(uint8_t*)0x7fff001fec04 = t2232;
    *(uint8_t*)0x7fff001fec03 = t2233;
    *(uint8_t*)0x7fff001fec02 = t2234;
    *(uint8_t*)0x7fff001fec01 = t2235;
    *(uint64_t*)0x7fff001fec00 = v5528;

    // 0x1407f9ec8: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t2236;
    *(uint8_t*)0x7fff001fec0e = t2237;
    *(uint8_t*)0x7fff001fec0d = t2238;
    *(uint8_t*)0x7fff001fec0c = t2239;
    *(uint8_t*)0x7fff001fec0b = t2240;
    *(uint8_t*)0x7fff001fec0a = t2241;
    *(uint8_t*)0x7fff001fec09 = t2242;
    *(uint64_t*)0x7fff001fec08 = v5541;

    // 0x1407f9ed3: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x60;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x4;
    *(uint64_t*)0x7fff001febf8 = v5554;

    // 0x1407f9ede: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t2243;
    *(uint8_t*)0x7fff001fed66 = t2244;
    *(uint8_t*)0x7fff001fed65 = t2245;
    *(uint8_t*)0x7fff001fed64 = t2246;
    *(uint8_t*)0x7fff001fed63 = t2247;
    *(uint8_t*)0x7fff001fed62 = t2248;
    *(uint8_t*)0x7fff001fed61 = t2249;
    *(uint64_t*)0x7fff001fed60 = v5567;

    // 0x1407f9eec: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t2250;
    *(uint8_t*)0x7fff001fed6e = t2251;
    *(uint8_t*)0x7fff001fed6d = t2252;
    *(uint8_t*)0x7fff001fed6c = t2253;
    *(uint8_t*)0x7fff001fed6b = t2254;
    *(uint8_t*)0x7fff001fed6a = t2255;
    *(uint8_t*)0x7fff001fed69 = t2256;
    *(uint64_t*)0x7fff001fed68 = v5580;

    // 0x1407f9efa: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v5593;

    // 0x1407f9f08: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t2257;
    *(uint8_t*)0x7fff001fecce = t2258;
    *(uint8_t*)0x7fff001feccd = t2259;
    *(uint8_t*)0x7fff001feccc = t2260;
    *(uint8_t*)0x7fff001feccb = t2261;
    *(uint8_t*)0x7fff001fecca = t2262;
    *(uint8_t*)0x7fff001fecc9 = t2263;
    *(uint64_t*)0x7fff001fecc8 = v5606;

    // 0x1407f9f16: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5619;

    // 0x1407f9f21: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = t2264;
    *(uint8_t*)0x7fff001febf6 = t2265;
    *(uint8_t*)0x7fff001febf5 = t2266;
    *(uint8_t*)0x7fff001febf4 = t2267;
    *(uint8_t*)0x7fff001febf3 = t2268;
    *(uint8_t*)0x7fff001febf2 = t2269;
    *(uint8_t*)0x7fff001febf1 = t2270;
    *(uint64_t*)0x7fff001febf0 = v5632;

    // 0x1407f9f2f: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t2271;
    *(uint8_t*)0x7fff001febee = t2272;
    *(uint8_t*)0x7fff001febed = t2273;
    *(uint8_t*)0x7fff001febec = t2274;
    *(uint8_t*)0x7fff001febeb = t2275;
    *(uint8_t*)0x7fff001febea = t2276;
    *(uint8_t*)0x7fff001febe9 = t2277;
    *(uint64_t*)0x7fff001febe8 = v5645;

    // 0x1407f9f4c: mov dword ptr [rsi + rdx], r9d
    *(uint8_t*)0x7fff001fed5b = t2278;
    *(uint8_t*)0x7fff001fed5a = t2279;
    *(uint8_t*)0x7fff001fed59 = t2280;
    *(uint32_t*)0x7fff001fed58 = v5193;

    // 0x1407f9f50: shr r9d, cl
    *(bytes<0>*)<sym> = t2281;

    // 0x1407f9f59: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t2282;
    *(uint8_t*)0x7fff001fed2e = t2283;
    *(uint8_t*)0x7fff001fed2d = t2284;
    *(uint8_t*)0x7fff001fed2c = t2285;
    *(uint8_t*)0x7fff001fed2b = t2286;
    *(uint8_t*)0x7fff001fed2a = t2287;
    *(uint8_t*)0x7fff001fed29 = t2288;
    *(uint64_t*)0x7fff001fed28 = v5443;

    // 0x1407f9f65: add edi, r9d
    *(bytes<0>*)<sym> = t2289;

    // 0x1407f9f72: mov ecx, r15d
    *(bytes<0>*)<sym> = t2290;

    // 0x1407f9f7f: and r9d, r15d
    *(bytes<0>*)<sym> = t2291;

    // 0x1407f9f86: cmp r10b, al
    *(bytes<0>*)<sym> = t2292;

    // 0x1407f9f90: cmp r10b, dil
    *(bytes<0>*)<sym> = t2293;

    // 0x1407f9fa9: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t2294;
    *(uint8_t*)0x7fff001fee1e = t2295;
    *(uint8_t*)0x7fff001fee1d = t2296;
    *(uint8_t*)0x7fff001fee1c = t2297;
    *(uint8_t*)0x7fff001fee1b = t2298;
    *(uint8_t*)0x7fff001fee1a = t2299;
    *(uint8_t*)0x7fff001fee19 = t2300;
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x1407f9fc0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe35ada08703b2ab0;

    // 0x1407fa0a5: mov eax, dword ptr [rax + r14]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0a9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t2302;
    *(uint8_t*)0x7fff001fed4e = t2303;
    *(uint8_t*)0x7fff001fed4d = t2304;
    *(uint8_t*)0x7fff001fed4c = t2305;
    *(uint8_t*)0x7fff001fed4b = v5667;
    *(uint8_t*)0x7fff001fed4a = v5668;
    *(uint8_t*)0x7fff001fed49 = v5669;
    *(uint64_t*)0x7fff001fed48 = v6066;

    // 0x1407fa0b4: mov r13d, dword ptr [rdx + r14]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0bc: mov r14d, dword ptr [rsi + r14]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0c4: mov eax, dword ptr [rdi + r10]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0c8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t2306;
    *(uint8_t*)0x7fff001fed46 = t2307;
    *(uint8_t*)0x7fff001fed45 = t2308;
    *(uint8_t*)0x7fff001fed44 = t2309;
    *(uint8_t*)0x7fff001fed43 = v5667;
    *(uint8_t*)0x7fff001fed42 = v5668;
    *(uint8_t*)0x7fff001fed41 = v5669;
    *(uint64_t*)0x7fff001fed40 = v6098;

    // 0x1407fa0d3: mov eax, dword ptr [r8 + r10]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0d7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t2310;
    *(uint8_t*)0x7fff001fed56 = t2311;
    *(uint8_t*)0x7fff001fed55 = t2312;
    *(uint8_t*)0x7fff001fed54 = t2313;
    *(uint8_t*)0x7fff001fed53 = v5667;
    *(uint8_t*)0x7fff001fed52 = v5668;
    *(uint8_t*)0x7fff001fed51 = v5669;
    *(uint64_t*)0x7fff001fed50 = v6116;

    // 0x1407fa0e2: mov eax, dword ptr [r9 + r15]
    *(bytes<0>*)<sym> = t2301;

    // 0x1407fa0e6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t2314;
    *(uint8_t*)0x7fff001fedb6 = t2315;
    *(uint8_t*)0x7fff001fedb5 = t2316;
    *(uint8_t*)0x7fff001fedb4 = t2317;
    *(uint8_t*)0x7fff001fedb3 = v5667;
    *(uint8_t*)0x7fff001fedb2 = v5668;
    *(uint8_t*)0x7fff001fedb1 = v5669;
    *(uint64_t*)0x7fff001fedb0 = v6134;

    // 0x1407fa0f8: mov qword ptr [rax + r10], r11
    *(uint64_t*)0x7fff001fed58 = v6049;

    // 0x1407fa10c: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6178;

    // 0x1407fa121: cmp rax, r8
    *(bytes<0>*)<sym> = v6198;

    // 0x1407fa13b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6057;

    // 0x1407fa15c: cmp rdx, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa173: and edi, r13d
    *(bytes<0>*)<sym> = t2318;

    // 0x1407fa176: add edi, edi
    *(bytes<0>*)<sym> = t2319;

    // 0x1407fa178: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t2320;

    // 0x1407fa17e: sub esi, edi
    *(bytes<0>*)<sym> = t2321;

    // 0x1407fa183: shr edi, 0x13
    *(bytes<0>*)<sym> = t2322;

    // 0x1407fa189: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t2323;
    *(uint8_t*)0x7fff001fec7e = t2324;
    *(uint8_t*)0x7fff001fec7d = t2325;
    *(uint8_t*)0x7fff001fec7c = t2326;
    *(uint8_t*)0x7fff001fec7b = t2327;
    *(uint8_t*)0x7fff001fec7a = t2328;
    *(uint8_t*)0x7fff001fec79 = t2329;
    *(uint64_t*)0x7fff001fec78 = v6386;

    // 0x1407fa193: shr edi, 0x13
    *(bytes<0>*)<sym> = t2330;

    // 0x1407fa196: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t2331;
    *(uint8_t*)0x7fff001fec6e = t2332;
    *(uint8_t*)0x7fff001fec6d = t2333;
    *(uint8_t*)0x7fff001fec6c = t2334;
    *(uint8_t*)0x7fff001fec6b = t2335;
    *(uint8_t*)0x7fff001fec6a = t2336;
    *(uint8_t*)0x7fff001fec69 = t2337;
    *(uint64_t*)0x7fff001fec68 = v6409;

    // 0x1407fa1a0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t2338;
    *(uint8_t*)0x7fff001fedde = t2339;
    *(uint8_t*)0x7fff001feddd = t2340;
    *(uint8_t*)0x7fff001feddc = t2341;
    *(uint8_t*)0x7fff001feddb = v5667;
    *(uint8_t*)0x7fff001fedda = v5668;
    *(uint8_t*)0x7fff001fedd9 = v5669;
    *(uint64_t*)0x7fff001fedd8 = v6091;

    // 0x1407fa1a4: shr ebx, 0x12
    *(bytes<0>*)<sym> = t2342;

    // 0x1407fa1a7: mov dword ptr [rbp - 0x158], ebx
    *(uint8_t*)0x7fff001fecdb = t2343;
    *(uint8_t*)0x7fff001fecda = t2344;
    *(uint8_t*)0x7fff001fecd9 = t2345;
    *(uint32_t*)0x7fff001fecd8 = v6440;

    // 0x1407fa1ad: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t2346;
    *(uint8_t*)0x7fff001fede6 = t2347;
    *(uint8_t*)0x7fff001fede5 = t2348;
    *(uint8_t*)0x7fff001fede4 = t2349;
    *(uint8_t*)0x7fff001fede3 = v5667;
    *(uint8_t*)0x7fff001fede2 = v5668;
    *(uint8_t*)0x7fff001fede1 = v5669;
    *(uint64_t*)0x7fff001fede0 = v6084;

    // 0x1407fa1b4: shr r9d, 0x12
    *(bytes<0>*)<sym> = t2350;

    // 0x1407fa1b8: mov dword ptr [rbp - 0xb4], r9d
    *(uint8_t*)0x7fff001fed7f = t2351;
    *(uint8_t*)0x7fff001fed7e = t2352;
    *(uint8_t*)0x7fff001fed7d = t2353;
    *(uint8_t*)0x7fff001fed7c = t2354;
    *(uint32_t*)0x7fff001fed7c = v6468;

    // 0x1407fa1bf: and ebx, r9d
    *(bytes<0>*)<sym> = t2355;

    // 0x1407fa1c2: add edi, r8d
    *(bytes<0>*)<sym> = t2356;

    // 0x1407fa1c5: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t2357;
    *(uint8_t*)0x7fff001fed82 = t2358;
    *(uint8_t*)0x7fff001fed81 = t2359;
    *(uint32_t*)0x7fff001fed80 = v6491;

    // 0x1407fa1cb: sub edi, ebx
    *(bytes<0>*)<sym> = t2360;

    // 0x1407fa1da: and ebx, r10d
    *(bytes<0>*)<sym> = t2361;

    // 0x1407fa1dd: mov dword ptr [rbp - 0x154], ebx
    *(uint8_t*)0x7fff001fecdf = t2362;
    *(uint8_t*)0x7fff001fecde = t2363;
    *(uint8_t*)0x7fff001fecdd = t2364;
    *(uint8_t*)0x7fff001fecdc = t2365;
    *(uint32_t*)0x7fff001fecdc = v6524;

    // 0x1407fa1e6: and ebx, r10d
    *(bytes<0>*)<sym> = t2366;

    // 0x1407fa1e9: and eax, r10d
    *(bytes<0>*)<sym> = t2367;

    // 0x1407fa1f5: and r8d, r9d
    *(bytes<0>*)<sym> = t2368;

    // 0x1407fa1f8: add r8d, r8d
    *(bytes<0>*)<sym> = t2369;

    // 0x1407fa1fb: add r9d, esi
    *(bytes<0>*)<sym> = t2370;

    // 0x1407fa1fe: neg r8d
    *(bytes<0>*)<sym> = t2371;

    // 0x1407fa201: add r8d, esi
    *(bytes<0>*)<sym> = t2372;

    // 0x1407fa204: add r8d, 0x3ae2b
    *(bytes<0>*)<sym> = t2373;

    // 0x1407fa20b: and esi, r10d
    *(bytes<0>*)<sym> = t2374;

    // 0x1407fa20e: and r9d, r10d
    *(bytes<0>*)<sym> = t2375;

    // 0x1407fa211: cmp eax, ebx
    *(bytes<0>*)<sym> = t2376;

    // 0x1407fa217: cmp eax, esi
    *(bytes<0>*)<sym> = t2377;

    // 0x1407fa21d: mov eax, edi
    *(bytes<0>*)<sym> = t2378;

    // 0x1407fa21f: and eax, 0x543
    *(bytes<0>*)<sym> = t2379;

    // 0x1407fa224: and r8d, r10d
    *(bytes<0>*)<sym> = t2380;

    // 0x1407fa22a: cmp r8d, r9d
    *(bytes<0>*)<sym> = t2381;

    // 0x1407fa231: cmp r9d, esi
    *(bytes<0>*)<sym> = t2382;

    // 0x1407fa234: lea eax, [r10 + rax*2]
    *(bytes<0>*)<sym> = t2383;

    // 0x1407fa23c: sub edi, eax
    *(bytes<0>*)<sym> = t2384;

    // 0x1407fa23e: shl edi, 0x13
    *(bytes<0>*)<sym> = t2385;

    // 0x1407fa241: lea eax, [rdi + r8]
    *(bytes<0>*)<sym> = t2386;

    // 0x1407fa245: add eax, 0xaa180000
    *(bytes<0>*)<sym> = t2387;

    // 0x1407fa24d: mov dword ptr [rdx + r12], eax
    *(uint8_t*)0x7fff001fed5b = t2388;
    *(uint8_t*)0x7fff001fed5a = t2389;
    *(uint8_t*)0x7fff001fed59 = t2390;
    *(uint32_t*)0x7fff001fed58 = v6737;

    // 0x1407fa265: cmp r12, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa26c: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6209;

    // 0x1407fa2c7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6862;

    // 0x1407fa2cf: shr ecx, 0x13
    *(bytes<0>*)<sym> = t2391;

    // 0x1407fa2d5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t2392;
    *(uint8_t*)0x7fff001fec86 = t2393;
    *(uint8_t*)0x7fff001fec85 = t2394;
    *(uint8_t*)0x7fff001fec84 = t2395;
    *(uint8_t*)0x7fff001fec83 = t2396;
    *(uint8_t*)0x7fff001fec82 = t2397;
    *(uint8_t*)0x7fff001fec81 = t2398;
    *(uint64_t*)0x7fff001fec80 = v6917;

    // 0x1407fa2e3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6939;

    // 0x1407fa2ed: shr edi, 0x12
    *(bytes<0>*)<sym> = t2399;

    // 0x1407fa2f0: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = t2400;
    *(uint8_t*)0x7fff001fed86 = t2401;
    *(uint8_t*)0x7fff001fed85 = t2402;
    *(uint8_t*)0x7fff001fed84 = t2403;
    *(uint32_t*)0x7fff001fed84 = v6959;

    // 0x1407fa2fd: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v6976;

    // 0x1407fa31c: and ecx, edx
    *(bytes<0>*)<sym> = t2404;

    // 0x1407fa31e: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = t2405;
    *(uint8_t*)0x7fff001fece6 = t2406;
    *(uint8_t*)0x7fff001fece5 = t2407;
    *(uint8_t*)0x7fff001fece4 = t2408;
    *(uint32_t*)0x7fff001fece4 = v7027;

    // 0x1407fa329: and eax, edx
    *(bytes<0>*)<sym> = t2404;

    // 0x1407fa32d: and edi, edx
    *(bytes<0>*)<sym> = t2404;

    // 0x1407fa337: and r8d, 0x39f98
    *(bytes<0>*)<sym> = t2409;

    // 0x1407fa33e: add r8d, r8d
    *(bytes<0>*)<sym> = t2410;

    // 0x1407fa341: lea r10d, [rsi + 0x79f98]
    *(bytes<0>*)<sym> = t2411;

    // 0x1407fa348: and r10d, ecx
    *(bytes<0>*)<sym> = t2412;

    // 0x1407fa34b: neg r8d
    *(bytes<0>*)<sym> = t2413;

    // 0x1407fa34e: cmp eax, ebx
    *(bytes<0>*)<sym> = v7051;

    // 0x1407fa355: lea r13d, [rsi + r8]
    *(bytes<0>*)<sym> = t2414;

    // 0x1407fa359: add r13d, 0x79f98
    *(bytes<0>*)<sym> = t2415;

    // 0x1407fa362: shr esi, 0x12
    *(bytes<0>*)<sym> = t2416;

    // 0x1407fa365: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa36c: lea eax, [rsi + r9*2]
    *(bytes<0>*)<sym> = t2417;

    // 0x1407fa370: and eax, 0x6a3
    *(bytes<0>*)<sym> = t2418;

    // 0x1407fa375: and r13d, ecx
    *(bytes<0>*)<sym> = t2419;

    // 0x1407fa378: cmp r10d, r13d
    *(bytes<0>*)<sym> = t2420;

    // 0x1407fa37f: cmp r10d, edi
    *(bytes<0>*)<sym> = t2421;

    // 0x1407fa387: sub r9d, eax
    *(bytes<0>*)<sym> = t2422;

    // 0x1407fa38a: shl r9d, 0x13
    *(bytes<0>*)<sym> = t2423;

    // 0x1407fa39f: cmp rax, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v7236;

    // 0x1407fa3c7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7310;

    // 0x1407fa3d7: and r15d, eax
    *(bytes<0>*)<sym> = t2424;

    // 0x1407fa3da: mov qword ptr [rbp - 0x220], r15
    *(uint8_t*)0x7fff001fec17 = t2425;
    *(uint8_t*)0x7fff001fec16 = t2426;
    *(uint8_t*)0x7fff001fec15 = t2427;
    *(uint8_t*)0x7fff001fec14 = t2428;
    *(uint8_t*)0x7fff001fec13 = t2429;
    *(uint8_t*)0x7fff001fec12 = t2430;
    *(uint8_t*)0x7fff001fec11 = t2431;
    *(uint64_t*)0x7fff001fec10 = v7330;

    // 0x1407fa3e5: lea ecx, [rdx + r15]
    *(bytes<0>*)<sym> = t2432;

    // 0x1407fa3eb: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = t2433;
    *(uint8_t*)0x7fff001fecd2 = t2434;
    *(uint8_t*)0x7fff001fecd1 = t2435;
    *(uint32_t*)0x7fff001fecd0 = v7350;

    // 0x1407fa3f6: and eax, ebx
    *(bytes<0>*)<sym> = t2436;

    // 0x1407fa3fa: shr esi, 0x11
    *(bytes<0>*)<sym> = t2437;

    // 0x1407fa3fd: cmp eax, r15d
    *(bytes<0>*)<sym> = t2438;

    // 0x1407fa407: and edi, edx
    *(bytes<0>*)<sym> = t2439;

    // 0x1407fa409: add edi, edi
    *(bytes<0>*)<sym> = t2440;

    // 0x1407fa40b: sub ecx, edi
    *(bytes<0>*)<sym> = t2441;

    // 0x1407fa40d: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t2442;
    *(uint8_t*)0x7fff001fec1e = t2443;
    *(uint8_t*)0x7fff001fec1d = t2444;
    *(uint8_t*)0x7fff001fec1c = t2445;
    *(uint8_t*)0x7fff001fec1b = t2446;
    *(uint8_t*)0x7fff001fec1a = t2447;
    *(uint8_t*)0x7fff001fec19 = t2448;
    *(uint64_t*)0x7fff001fec18 = v7418;

    // 0x1407fa416: and edi, ebx
    *(bytes<0>*)<sym> = t2449;

    // 0x1407fa418: cmp eax, edi
    *(bytes<0>*)<sym> = t2450;

    // 0x1407fa41e: shl esi, 0x11
    *(bytes<0>*)<sym> = t2451;

    // 0x1407fa421: or esi, edi
    *(bytes<0>*)<sym> = t2452;

    // 0x1407fa434: and r8d, ecx
    *(bytes<0>*)<sym> = t2453;

    // 0x1407fa437: add r8d, r8d
    *(bytes<0>*)<sym> = t2454;

    // 0x1407fa43a: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t2455;

    // 0x1407fa442: sub eax, r8d
    *(bytes<0>*)<sym> = t2456;

    // 0x1407fa445: shr edx, 0x13
    *(bytes<0>*)<sym> = t2457;

    // 0x1407fa44b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t2458;
    *(uint8_t*)0x7fff001feda6 = t2459;
    *(uint8_t*)0x7fff001feda5 = t2460;
    *(uint8_t*)0x7fff001feda4 = t2461;
    *(uint8_t*)0x7fff001feda3 = t2462;
    *(uint8_t*)0x7fff001feda2 = t2463;
    *(uint8_t*)0x7fff001feda1 = t2464;
    *(uint64_t*)0x7fff001feda0 = v7519;

    // 0x1407fa455: shr ecx, 0x13
    *(bytes<0>*)<sym> = t2465;

    // 0x1407fa45b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t2466;
    *(uint8_t*)0x7fff001fee16 = t2467;
    *(uint8_t*)0x7fff001fee15 = t2468;
    *(uint8_t*)0x7fff001fee14 = t2469;
    *(uint8_t*)0x7fff001fee13 = t2470;
    *(uint8_t*)0x7fff001fee12 = t2471;
    *(uint8_t*)0x7fff001fee11 = t2472;
    *(uint64_t*)0x7fff001fee10 = v7542;

    // 0x1407fa462: shr r10d, 0x12
    *(bytes<0>*)<sym> = t2473;

    // 0x1407fa466: mov dword ptr [rbp - 0x148], r10d
    *(uint8_t*)0x7fff001feceb = t2474;
    *(uint8_t*)0x7fff001fecea = t2475;
    *(uint8_t*)0x7fff001fece9 = t2476;
    *(uint32_t*)0x7fff001fece8 = v7564;

    // 0x1407fa473: shr ecx, 0x12
    *(bytes<0>*)<sym> = t2477;

    // 0x1407fa476: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = t2478;
    *(uint8_t*)0x7fff001fece2 = t2479;
    *(uint8_t*)0x7fff001fece1 = t2480;
    *(uint32_t*)0x7fff001fece0 = v7583;

    // 0x1407fa47c: and r10d, ecx
    *(bytes<0>*)<sym> = t2481;

    // 0x1407fa47f: lea r8d, [r11 + rdx]
    *(bytes<0>*)<sym> = t2482;

    // 0x1407fa483: sub r8d, r10d
    *(bytes<0>*)<sym> = t2483;

    // 0x1407fa48e: and ecx, r11d
    *(bytes<0>*)<sym> = t2484;

    // 0x1407fa491: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = t2485;
    *(uint8_t*)0x7fff001fecf6 = t2486;
    *(uint8_t*)0x7fff001fecf5 = t2487;
    *(uint8_t*)0x7fff001fecf4 = t2488;
    *(uint32_t*)0x7fff001fecf4 = v7622;

    // 0x1407fa49a: and ecx, r11d
    *(bytes<0>*)<sym> = t2489;

    // 0x1407fa49d: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t2490;
    *(uint8_t*)0x7fff001fecf2 = t2491;
    *(uint8_t*)0x7fff001fecf1 = t2492;
    *(uint32_t*)0x7fff001fecf0 = v7639;

    // 0x1407fa4a3: and edi, r11d
    *(bytes<0>*)<sym> = t2493;

    // 0x1407fa4a9: and r10d, r11d
    *(bytes<0>*)<sym> = t2494;

    // 0x1407fa4af: and r14d, 0x34c6
    *(bytes<0>*)<sym> = t2495;

    // 0x1407fa4b6: add r14d, r14d
    *(bytes<0>*)<sym> = t2496;

    // 0x1407fa4be: lea edx, [rax + rbx]
    *(bytes<0>*)<sym> = t2497;

    // 0x1407fa4c1: and edx, r11d
    *(bytes<0>*)<sym> = t2498;

    // 0x1407fa4c4: neg r14d
    *(bytes<0>*)<sym> = t2499;

    // 0x1407fa4c7: cmp edi, ecx
    *(bytes<0>*)<sym> = t2500;

    // 0x1407fa4d1: shr ecx, 0x12
    *(bytes<0>*)<sym> = t2501;

    // 0x1407fa4d4: cmp edi, r10d
    *(bytes<0>*)<sym> = t2502;

    // 0x1407fa4d7: lea eax, [rax + r14 + 0x434c6]
    *(bytes<0>*)<sym> = t2503;

    // 0x1407fa4df: lea edi, [r9 + r13 - 0x65780000]
    *(bytes<0>*)<sym> = t2504;

    // 0x1407fa4ec: lea ecx, [rcx + r8*2]
    *(bytes<0>*)<sym> = t2505;

    // 0x1407fa4f0: and ecx, 0x3df
    *(bytes<0>*)<sym> = t2506;

    // 0x1407fa4f6: and eax, r11d
    *(bytes<0>*)<sym> = t2507;

    // 0x1407fa4f9: cmp edx, eax
    *(bytes<0>*)<sym> = t2508;

    // 0x1407fa506: mov dword ptr [r12 + r9], edi
    *(uint8_t*)0x7fff001fed5b = t2509;
    *(uint8_t*)0x7fff001fed5a = t2510;
    *(uint8_t*)0x7fff001fed59 = t2511;
    *(uint32_t*)0x7fff001fed58 = v7750;

    // 0x1407fa50a: cmp edx, ebx
    *(bytes<0>*)<sym> = t2512;

    // 0x1407fa511: sub r8d, ecx
    *(bytes<0>*)<sym> = t2513;

    // 0x1407fa514: shl r8d, 0x13
    *(bytes<0>*)<sym> = t2514;

    // 0x1407fa518: sub eax, esi
    *(bytes<0>*)<sym> = t2515;

    // 0x1407fa51a: add eax, r8d
    *(bytes<0>*)<sym> = t2516;

    // 0x1407fa51d: add eax, 0xf780000
    *(bytes<0>*)<sym> = t2517;

    // 0x1407fa581: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t2518;
    *(uint8_t*)0x7fff001fec3e = t2519;
    *(uint8_t*)0x7fff001fec3d = t2520;
    *(uint8_t*)0x7fff001fec3c = t2521;
    *(uint8_t*)0x7fff001fec3b = t2522;
    *(uint8_t*)0x7fff001fec3a = t2523;
    *(uint8_t*)0x7fff001fec39 = t2524;
    *(uint64_t*)0x7fff001fec38 = v7954;

    // 0x1407fa59d: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa5b0: mov dword ptr [r12 + r13], eax
    *(uint8_t*)0x7fff001fed5b = t2525;
    *(uint8_t*)0x7fff001fed5a = t2526;
    *(uint8_t*)0x7fff001fed59 = t2527;
    *(uint32_t*)0x7fff001fed58 = v7471;

    // 0x1407fa5dc: and eax, esi
    *(bytes<0>*)<sym> = t2528;

    // 0x1407fa5de: lea ecx, [rdx + 1]
    *(bytes<0>*)<sym> = t2529;

    // 0x1407fa5e1: and ecx, esi
    *(bytes<0>*)<sym> = t2530;

    // 0x1407fa5e7: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8093;

    // 0x1407fa5ee: shr edx, 0x11
    *(bytes<0>*)<sym> = t2531;

    // 0x1407fa5f1: cmp ecx, eax
    *(bytes<0>*)<sym> = t2532;

    // 0x1407fa5f7: shl edx, 0x11
    *(bytes<0>*)<sym> = t2533;

    // 0x1407fa5fa: or edx, ecx
    *(bytes<0>*)<sym> = t2534;

    // 0x1407fa5ff: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t2535;
    *(uint8_t*)0x7fff001fedbe = t2536;
    *(uint8_t*)0x7fff001fedbd = t2537;
    *(uint8_t*)0x7fff001fedbc = t2538;
    *(uint8_t*)0x7fff001fedbb = t2539;
    *(uint8_t*)0x7fff001fedba = t2540;
    *(uint8_t*)0x7fff001fedb9 = t2541;
    *(uint64_t*)0x7fff001fedb8 = v8141;

    // 0x1407fa61d: imul ecx, eax
    *(bytes<0>*)<sym> = t2542;

    // 0x1407fa626: and eax, ecx
    *(bytes<0>*)<sym> = t2543;

    // 0x1407fa628: add eax, eax
    *(bytes<0>*)<sym> = t2544;

    // 0x1407fa62a: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t2545;

    // 0x1407fa633: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t2546;
    *(uint8_t*)0x7fff001fed0e = t2547;
    *(uint8_t*)0x7fff001fed0d = t2548;
    *(uint8_t*)0x7fff001fed0c = t2549;
    *(uint8_t*)0x7fff001fed0b = t2550;
    *(uint8_t*)0x7fff001fed0a = t2551;
    *(uint8_t*)0x7fff001fed09 = t2552;
    *(uint64_t*)0x7fff001fed08 = v8190;

    // 0x1407fa63c: sub edi, eax
    *(bytes<0>*)<sym> = t2553;

    // 0x1407fa641: shr eax, 0x13
    *(bytes<0>*)<sym> = t2554;

    // 0x1407fa647: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t2555;
    *(uint8_t*)0x7fff001fed76 = t2556;
    *(uint8_t*)0x7fff001fed75 = t2557;
    *(uint8_t*)0x7fff001fed74 = t2558;
    *(uint8_t*)0x7fff001fed73 = t2559;
    *(uint8_t*)0x7fff001fed72 = t2560;
    *(uint8_t*)0x7fff001fed71 = t2561;
    *(uint64_t*)0x7fff001fed70 = v8247;

    // 0x1407fa650: shr eax, 0x13
    *(bytes<0>*)<sym> = t2562;

    // 0x1407fa656: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t2563;
    *(uint8_t*)0x7fff001fec9e = t2564;
    *(uint8_t*)0x7fff001fec9d = t2565;
    *(uint8_t*)0x7fff001fec9c = t2566;
    *(uint8_t*)0x7fff001fec9b = t2567;
    *(uint8_t*)0x7fff001fec9a = t2568;
    *(uint8_t*)0x7fff001fec99 = t2569;
    *(uint64_t*)0x7fff001fec98 = v8270;

    // 0x1407fa660: shr eax, 0x12
    *(bytes<0>*)<sym> = t2570;

    // 0x1407fa663: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t2571;
    *(uint8_t*)0x7fff001fee1a = t2572;
    *(uint8_t*)0x7fff001fee19 = t2573;
    *(uint32_t*)0x7fff001fee18 = v8292;

    // 0x1407fa668: shr esi, 0x12
    *(bytes<0>*)<sym> = t2574;

    // 0x1407fa66b: mov dword ptr [rbp - 0x144], esi
    *(uint8_t*)0x7fff001fecef = t2575;
    *(uint8_t*)0x7fff001fecee = t2576;
    *(uint8_t*)0x7fff001feced = t2577;
    *(uint8_t*)0x7fff001fecec = t2578;
    *(uint32_t*)0x7fff001fecec = v8309;

    // 0x1407fa671: and eax, esi
    *(bytes<0>*)<sym> = t2579;

    // 0x1407fa673: lea esi, [r8 + rbx]
    *(bytes<0>*)<sym> = t2580;

    // 0x1407fa677: sub esi, eax
    *(bytes<0>*)<sym> = t2581;

    // 0x1407fa67c: and ebx, r11d
    *(bytes<0>*)<sym> = t2582;

    // 0x1407fa67f: and ecx, r11d
    *(bytes<0>*)<sym> = t2583;

    // 0x1407fa68a: and eax, r8d
    *(bytes<0>*)<sym> = t2584;

    // 0x1407fa68d: add eax, eax
    *(bytes<0>*)<sym> = t2585;

    // 0x1407fa68f: add r8d, edi
    *(bytes<0>*)<sym> = t2586;

    // 0x1407fa692: neg eax
    *(bytes<0>*)<sym> = t2587;

    // 0x1407fa694: add eax, edi
    *(bytes<0>*)<sym> = t2588;

    // 0x1407fa696: add eax, 0x4f2d
    *(bytes<0>*)<sym> = t2589;

    // 0x1407fa69b: and edi, r11d
    *(bytes<0>*)<sym> = t2590;

    // 0x1407fa69e: and r8d, r11d
    *(bytes<0>*)<sym> = t2591;

    // 0x1407fa6a1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t2592;

    // 0x1407fa6a7: cmp ecx, edi
    *(bytes<0>*)<sym> = t2593;

    // 0x1407fa6ad: mov ecx, esi
    *(bytes<0>*)<sym> = t2594;

    // 0x1407fa6af: and ecx, 0x338
    *(bytes<0>*)<sym> = t2595;

    // 0x1407fa6b5: and eax, r11d
    *(bytes<0>*)<sym> = t2596;

    // 0x1407fa6bb: cmp eax, r8d
    *(bytes<0>*)<sym> = t2597;

    // 0x1407fa6c2: cmp r8d, edi
    *(bytes<0>*)<sym> = t2598;

    // 0x1407fa6c5: lea ecx, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t2599;

    // 0x1407fa6cd: sub esi, ecx
    *(bytes<0>*)<sym> = t2600;

    // 0x1407fa6cf: shl esi, 0x13
    *(bytes<0>*)<sym> = t2601;

    // 0x1407fa6d2: sub eax, r9d
    *(bytes<0>*)<sym> = t2602;

    // 0x1407fa6d5: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t2603;

    // 0x1407fa6d8: add edx, 0x99c00000
    *(bytes<0>*)<sym> = t2604;

    // 0x1407fa7a2: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0xd4;
    *(uint8_t*)0x7fff001fec2e = 0x76;
    *(uint8_t*)0x7fff001fec2d = 0x6d;
    *(uint8_t*)0x7fff001fec2c = 0xc;
    *(uint8_t*)0x7fff001fec2b = 0xc6;
    *(uint8_t*)0x7fff001fec2a = 0xc3;
    *(uint8_t*)0x7fff001fec29 = 0xbe;
    *(uint64_t*)0x7fff001fec28 = v8691;

    // 0x1407fa7c3: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = t2539;
    *(uint8_t*)0x7fff001fecd6 = t2540;
    *(uint8_t*)0x7fff001fecd5 = t2541;
    *(uint8_t*)0x7fff001fecd4 = t2605;
    *(uint32_t*)0x7fff001fecd4 = v8140;

    // 0x1407fa7de: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = t2606;
    *(uint8_t*)0x7fff001fec26 = t2607;
    *(uint8_t*)0x7fff001fec25 = t2608;
    *(uint8_t*)0x7fff001fec24 = t2609;
    *(uint8_t*)0x7fff001fec23 = t2610;
    *(uint8_t*)0x7fff001fec22 = t2611;
    *(uint8_t*)0x7fff001fec21 = t2612;
    *(uint64_t*)0x7fff001fec20 = v8818;

    // 0x1407fa818: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t2613;
    *(uint8_t*)0x7fff001fec46 = t2614;
    *(uint8_t*)0x7fff001fec45 = t2615;
    *(uint8_t*)0x7fff001fec44 = t2616;
    *(uint8_t*)0x7fff001fec43 = t2617;
    *(uint8_t*)0x7fff001fec42 = t2618;
    *(uint8_t*)0x7fff001fec41 = t2619;
    *(uint64_t*)0x7fff001fec40 = v8873;

    // 0x1407fa827: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t2620;
    *(uint8_t*)0x7fff001fec4e = t2621;
    *(uint8_t*)0x7fff001fec4d = t2622;
    *(uint8_t*)0x7fff001fec4c = t2623;
    *(uint8_t*)0x7fff001fec4b = t2624;
    *(uint8_t*)0x7fff001fec4a = t2625;
    *(uint8_t*)0x7fff001fec49 = t2626;
    *(uint64_t*)0x7fff001fec48 = v8894;

    // 0x1407fa86f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa87c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8997;

    // 0x1407fa88a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9017;

    // 0x1407fa8ac: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v9066;

    // 0x1407fa8c4: cmp rsi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fa924: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x40;
    *(uint8_t*)0x7fff001fec52 = 0x27;
    *(uint8_t*)0x7fff001fec51 = 0xc2;
    *(uint64_t*)0x7fff001fec50 = v9197;

    // 0x1407fa932: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v9224;

    // 0x1407fa940: cmp rcx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v9241;

    // 0x1407fa954: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9281;

    // 0x1407fa965: and eax, r14d
    *(bytes<0>*)<sym> = t2627;

    // 0x1407fa968: lea edi, [rcx + r14]
    *(bytes<0>*)<sym> = t2628;

    // 0x1407fa976: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t2629;

    // 0x1407fa97a: lea ebx, [rax + rax]
    *(bytes<0>*)<sym> = t2630;

    // 0x1407fa97d: sub edi, ebx
    *(bytes<0>*)<sym> = t2631;

    // 0x1407fa981: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t2632;
    *(uint8_t*)0x7fff001fed16 = t2633;
    *(uint8_t*)0x7fff001fed15 = t2634;
    *(uint8_t*)0x7fff001fed14 = t2635;
    *(uint8_t*)0x7fff001fed13 = t2636;
    *(uint8_t*)0x7fff001fed12 = t2637;
    *(uint8_t*)0x7fff001fed11 = t2638;
    *(uint64_t*)0x7fff001fed10 = v9338;

    // 0x1407fa988: and edi, ecx
    *(bytes<0>*)<sym> = t2639;

    // 0x1407fa98e: lea ecx, [r8 + r9]
    *(bytes<0>*)<sym> = t2640;

    // 0x1407fa992: sub r8d, ebx
    *(bytes<0>*)<sym> = t2641;

    // 0x1407fa995: lea esi, [rdi + rdi]
    *(bytes<0>*)<sym> = t2642;

    // 0x1407fa998: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = t2643;
    *(uint8_t*)0x7fff001fecfa = t2644;
    *(uint8_t*)0x7fff001fecf9 = t2645;
    *(uint8_t*)0x7fff001fecf8 = t2646;
    *(uint32_t*)0x7fff001fecf8 = v9364;

    // 0x1407fa99f: sub r8d, esi
    *(bytes<0>*)<sym> = t2647;

    // 0x1407fa9a2: lea eax, [rsi + rax*2]
    *(bytes<0>*)<sym> = t2648;

    // 0x1407fa9ac: lea esi, [rcx + r14]
    *(bytes<0>*)<sym> = t2649;

    // 0x1407fa9b0: sub ecx, eax
    *(bytes<0>*)<sym> = t2650;

    // 0x1407fa9b5: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t2651;
    *(uint8_t*)0x7fff001fec96 = t2652;
    *(uint8_t*)0x7fff001fec95 = t2653;
    *(uint8_t*)0x7fff001fec94 = t2654;
    *(uint8_t*)0x7fff001fec93 = t2655;
    *(uint8_t*)0x7fff001fec92 = t2656;
    *(uint8_t*)0x7fff001fec91 = t2657;
    *(uint64_t*)0x7fff001fec90 = v9409;

    // 0x1407fa9bc: and r8d, r9d
    *(bytes<0>*)<sym> = t2658;

    // 0x1407fa9bf: add r8d, r8d
    *(bytes<0>*)<sym> = t2659;

    // 0x1407fa9c2: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = t2660;
    *(uint8_t*)0x7fff001fecfe = t2661;
    *(uint8_t*)0x7fff001fecfd = t2662;
    *(uint8_t*)0x7fff001fecfc = t2663;
    *(uint32_t*)0x7fff001fecfc = v9400;

    // 0x1407fa9c8: sub ecx, r8d
    *(bytes<0>*)<sym> = t2664;

    // 0x1407fa9cb: lea r10d, [r8 + rdi*2]
    *(bytes<0>*)<sym> = t2665;

    // 0x1407fa9d6: lea eax, [rsi + r9]
    *(bytes<0>*)<sym> = t2666;

    // 0x1407fa9da: sub esi, r10d
    *(bytes<0>*)<sym> = t2667;

    // 0x1407fa9dd: sub esi, ebx
    *(bytes<0>*)<sym> = t2668;

    // 0x1407fa9e5: sub edi, r10d
    *(bytes<0>*)<sym> = t2669;

    // 0x1407fa9ef: lea r8d, [rdi + r11]
    *(bytes<0>*)<sym> = t2670;

    // 0x1407fa9f3: sub r8d, ebx
    *(bytes<0>*)<sym> = t2671;

    // 0x1407fa9f6: add r8d, eax
    *(bytes<0>*)<sym> = t2672;

    // 0x1407fa9f9: sub eax, ebx
    *(bytes<0>*)<sym> = t2673;

    // 0x1407fa9fb: add edi, eax
    *(bytes<0>*)<sym> = t2674;

    // 0x1407fa9fd: sub eax, r10d
    *(bytes<0>*)<sym> = t2675;

    // 0x1407faa03: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t2676;
    *(uint8_t*)0x7fff001fedae = t2677;
    *(uint8_t*)0x7fff001fedad = t2678;
    *(uint8_t*)0x7fff001fedac = t2679;
    *(uint8_t*)0x7fff001fedab = t2680;
    *(uint8_t*)0x7fff001fedaa = t2681;
    *(uint8_t*)0x7fff001feda9 = t2682;
    *(uint64_t*)0x7fff001feda8 = v9544;

    // 0x1407faa0a: and ecx, r14d
    *(bytes<0>*)<sym> = t2683;

    // 0x1407faa0d: add ecx, ecx
    *(bytes<0>*)<sym> = t2684;

    // 0x1407faa0f: mov dword ptr [rbp - 0x44], esi
    *(uint8_t*)0x7fff001fedef = t2685;
    *(uint8_t*)0x7fff001fedee = t2686;
    *(uint8_t*)0x7fff001feded = t2687;
    *(uint8_t*)0x7fff001fedec = t2688;
    *(uint32_t*)0x7fff001fedec = v9472;

    // 0x1407faa12: sub esi, ecx
    *(bytes<0>*)<sym> = t2689;

    // 0x1407faa14: sub eax, ecx
    *(bytes<0>*)<sym> = t2690;

    // 0x1407faa16: sub r8d, ecx
    *(bytes<0>*)<sym> = t2691;

    // 0x1407faa19: sub edi, ecx
    *(bytes<0>*)<sym> = t2692;

    // 0x1407faa1d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t2693;
    *(uint8_t*)0x7fff001fed3e = t2694;
    *(uint8_t*)0x7fff001fed3d = t2695;
    *(uint8_t*)0x7fff001fed3c = t2696;
    *(uint8_t*)0x7fff001fed3b = t2697;
    *(uint8_t*)0x7fff001fed3a = t2698;
    *(uint8_t*)0x7fff001fed39 = t2699;
    *(uint64_t*)0x7fff001fed38 = v9617;

    // 0x1407faa27: and esi, r10d
    *(bytes<0>*)<sym> = t2700;

    // 0x1407faa2a: add esi, esi
    *(bytes<0>*)<sym> = t2701;

    // 0x1407faa2c: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t2702;
    *(uint8_t*)0x7fff001fedea = t2703;
    *(uint8_t*)0x7fff001fede9 = t2704;
    *(uint32_t*)0x7fff001fede8 = v9590;

    // 0x1407faa2f: sub eax, esi
    *(bytes<0>*)<sym> = t2705;

    // 0x1407faa31: sub r8d, esi
    *(bytes<0>*)<sym> = t2706;

    // 0x1407faa34: sub edi, esi
    *(bytes<0>*)<sym> = t2707;

    // 0x1407faa38: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t2708;
    *(uint8_t*)0x7fff001fed36 = t2709;
    *(uint8_t*)0x7fff001fed35 = t2710;
    *(uint8_t*)0x7fff001fed34 = t2711;
    *(uint8_t*)0x7fff001fed33 = t2712;
    *(uint8_t*)0x7fff001fed32 = t2713;
    *(uint8_t*)0x7fff001fed31 = t2714;
    *(uint64_t*)0x7fff001fed30 = v9683;

    // 0x1407faa46: mov dword ptr [rbp - 0x10c], edi
    *(uint8_t*)0x7fff001fed27 = t2715;
    *(uint8_t*)0x7fff001fed26 = t2716;
    *(uint8_t*)0x7fff001fed25 = t2717;
    *(uint8_t*)0x7fff001fed24 = t2718;
    *(uint32_t*)0x7fff001fed24 = v9674;

    // 0x1407faa50: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t2719;
    *(uint8_t*)0x7fff001fee2e = t2720;
    *(uint8_t*)0x7fff001fee2d = t2721;
    *(uint8_t*)0x7fff001fee2c = t2722;
    *(uint8_t*)0x7fff001fee2b = t2715;
    *(uint8_t*)0x7fff001fee2a = t2716;
    *(uint8_t*)0x7fff001fee29 = t2717;
    *(uint64_t*)0x7fff001fee28 = v9734;

    // 0x1407faa54: and edi, r11d
    *(bytes<0>*)<sym> = t2723;

    // 0x1407faa57: add edi, edi
    *(bytes<0>*)<sym> = t2724;

    // 0x1407faa59: mov dword ptr [rbp - 0x110], r8d
    *(uint8_t*)0x7fff001fed23 = t2725;
    *(uint8_t*)0x7fff001fed22 = t2726;
    *(uint8_t*)0x7fff001fed21 = t2727;
    *(uint32_t*)0x7fff001fed20 = v9665;

    // 0x1407faa60: sub r8d, edi
    *(bytes<0>*)<sym> = t2728;

    // 0x1407faa63: shr r15d, 0x1d
    *(bytes<0>*)<sym> = t2729;

    // 0x1407faa67: shr r14d, 0x1d
    *(bytes<0>*)<sym> = t2730;

    // 0x1407faa6f: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t2731;

    // 0x1407faa74: and edi, r14d
    *(bytes<0>*)<sym> = t2732;

    // 0x1407faa82: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t2733;

    // 0x1407faa86: mov eax, ebx
    *(bytes<0>*)<sym> = t2734;

    // 0x1407faa92: shr r14d, 0x1d
    *(bytes<0>*)<sym> = t2735;

    // 0x1407faa9a: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t2736;

    // 0x1407faaa1: shr edx, 0x1d
    *(bytes<0>*)<sym> = t2737;

    // 0x1407faaa4: lea r10d, [rdx + r9]
    *(bytes<0>*)<sym> = t2738;

    // 0x1407faac8: mov eax, esi
    *(bytes<0>*)<sym> = t2739;

    // 0x1407faad7: mov ecx, r10d
    *(bytes<0>*)<sym> = t2740;

    // 0x1407faae3: shr r11d, 0x1d
    *(bytes<0>*)<sym> = t2741;

    // 0x1407fab19: and esi, edx
    *(bytes<0>*)<sym> = t2742;

    // 0x1407fab1b: add esi, esi
    *(bytes<0>*)<sym> = t2743;

    // 0x1407fab1d: add edx, r8d
    *(bytes<0>*)<sym> = t2744;

    // 0x1407fab23: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t2745;
    *(uint8_t*)0x7fff001fec8e = t2746;
    *(uint8_t*)0x7fff001fec8d = t2747;
    *(uint8_t*)0x7fff001fec8c = t2748;
    *(uint8_t*)0x7fff001fec8b = t2749;
    *(uint8_t*)0x7fff001fec8a = t2750;
    *(uint8_t*)0x7fff001fec89 = t2751;
    *(uint64_t*)0x7fff001fec88 = v9772;

    // 0x1407fab2c: sub edx, esi
    *(bytes<0>*)<sym> = t2752;

    // 0x1407fab2e: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = t2753;
    *(uint8_t*)0x7fff001fed0a = t2754;
    *(uint8_t*)0x7fff001fed09 = t2755;
    *(uint32_t*)0x7fff001fed08 = v10217;

    // 0x1407fab42: add r14d, r9d
    *(bytes<0>*)<sym> = t2756;

    // 0x1407fab45: add r14d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t2757;

    // 0x1407fab4c: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t2758;
    *(uint8_t*)0x7fff001feda6 = t2759;
    *(uint8_t*)0x7fff001feda5 = t2760;
    *(uint8_t*)0x7fff001feda4 = t2761;
    *(uint8_t*)0x7fff001feda3 = t2762;
    *(uint8_t*)0x7fff001feda2 = t2763;
    *(uint8_t*)0x7fff001feda1 = t2764;
    *(uint64_t*)0x7fff001feda0 = v10247;

    // 0x1407fab57: and r10d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t2765;

    // 0x1407fab5e: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = t2766;
    *(uint8_t*)0x7fff001fee1a = t2767;
    *(uint8_t*)0x7fff001fee19 = t2768;
    *(uint32_t*)0x7fff001fee18 = v10268;

    // 0x1407fab66: mov eax, ecx
    *(bytes<0>*)<sym> = t2769;

    // 0x1407fab6e: mov r15d, ecx
    *(bytes<0>*)<sym> = t2770;

    // 0x1407fab7a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10330;

    // 0x1407fab86: and esi, eax
    *(bytes<0>*)<sym> = t2771;

    // 0x1407fab8f: and r8d, eax
    *(bytes<0>*)<sym> = t2772;

    // 0x1407fab98: and ecx, eax
    *(bytes<0>*)<sym> = t2773;

    // 0x1407faba1: and r12d, eax
    *(bytes<0>*)<sym> = t2774;

    // 0x1407fabab: and r11d, eax
    *(bytes<0>*)<sym> = t2775;

    // 0x1407fabb5: and edx, eax
    *(bytes<0>*)<sym> = t2776;

    // 0x1407fabb7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t2777;
    *(uint8_t*)0x7fff001fedae = t2778;
    *(uint8_t*)0x7fff001fedad = t2779;
    *(uint8_t*)0x7fff001fedac = t2780;
    *(uint8_t*)0x7fff001fedab = t2781;
    *(uint8_t*)0x7fff001fedaa = t2782;
    *(uint8_t*)0x7fff001feda9 = t2783;
    *(uint64_t*)0x7fff001feda8 = v10400;

    // 0x1407fabbe: and dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = t2784;
    *(uint8_t*)0x7fff001fedee = t2785;
    *(uint8_t*)0x7fff001feded = t2786;
    *(uint8_t*)0x7fff001fedec = t2787;
    *(uint32_t*)0x7fff001fedec = t2788;

    // 0x1407fabc8: and edx, eax
    *(bytes<0>*)<sym> = t2789;

    // 0x1407fabcd: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t2790;
    *(uint8_t*)0x7fff001fed3e = t2791;
    *(uint8_t*)0x7fff001fed3d = t2792;
    *(uint8_t*)0x7fff001fed3c = t2793;
    *(uint8_t*)0x7fff001fed3b = t2794;
    *(uint8_t*)0x7fff001fed3a = t2795;
    *(uint8_t*)0x7fff001fed39 = t2796;
    *(uint64_t*)0x7fff001fed38 = v10433;

    // 0x1407fabd4: and dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t2797;
    *(uint8_t*)0x7fff001fedea = t2798;
    *(uint8_t*)0x7fff001fede9 = t2799;
    *(uint32_t*)0x7fff001fede8 = t2800;

    // 0x1407fabde: and edx, eax
    *(bytes<0>*)<sym> = t2801;

    // 0x1407fabe0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t2802;
    *(uint8_t*)0x7fff001fed36 = t2803;
    *(uint8_t*)0x7fff001fed35 = t2804;
    *(uint8_t*)0x7fff001fed34 = t2805;
    *(uint8_t*)0x7fff001fed33 = t2806;
    *(uint8_t*)0x7fff001fed32 = t2807;
    *(uint8_t*)0x7fff001fed31 = t2808;
    *(uint64_t*)0x7fff001fed30 = v10468;

    // 0x1407fabe7: and dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = t2809;
    *(uint8_t*)0x7fff001fed22 = t2810;
    *(uint8_t*)0x7fff001fed21 = t2811;
    *(uint32_t*)0x7fff001fed20 = t2812;

    // 0x1407fabed: and dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = t2813;
    *(uint8_t*)0x7fff001fed26 = t2814;
    *(uint8_t*)0x7fff001fed25 = t2815;
    *(uint8_t*)0x7fff001fed24 = t2816;
    *(uint32_t*)0x7fff001fed24 = t2817;

    // 0x1407fabf7: and edx, eax
    *(bytes<0>*)<sym> = t2817;

    // 0x1407fabf9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t2818;
    *(uint8_t*)0x7fff001fee2e = t2819;
    *(uint8_t*)0x7fff001fee2d = t2820;
    *(uint8_t*)0x7fff001fee2c = t2821;
    *(uint8_t*)0x7fff001fee2b = t2822;
    *(uint8_t*)0x7fff001fee2a = t2823;
    *(uint8_t*)0x7fff001fee29 = t2824;
    *(uint64_t*)0x7fff001fee28 = v10513;

    // 0x1407fabff: and edx, eax
    *(bytes<0>*)<sym> = t2825;

    // 0x1407fac01: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t2826;
    *(uint8_t*)0x7fff001fed86 = t2827;
    *(uint8_t*)0x7fff001fed85 = t2828;
    *(uint8_t*)0x7fff001fed84 = t2829;
    *(uint32_t*)0x7fff001fed84 = v10533;

    // 0x1407fac12: and edi, eax
    *(bytes<0>*)<sym> = t2830;

    // 0x1407fac14: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t2831;
    *(uint8_t*)0x7fff001fed82 = t2832;
    *(uint8_t*)0x7fff001fed81 = t2833;
    *(uint32_t*)0x7fff001fed80 = v10560;

    // 0x1407fac1c: cmp dword ptr [rbp - 0x14c], esi
    *(bytes<0>*)<sym> = t2834;

    // 0x1407fac2e: sub esi, r10d
    *(bytes<0>*)<sym> = t2835;

    // 0x1407fac35: add eax, r14d
    *(bytes<0>*)<sym> = t2836;

    // 0x1407fac38: add eax, esi
    *(bytes<0>*)<sym> = t2837;

    // 0x1407fac3a: add eax, ebx
    *(bytes<0>*)<sym> = t2838;

    // 0x1407fac3c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t2839;
    *(uint8_t*)0x7fff001fee16 = t2840;
    *(uint8_t*)0x7fff001fee15 = t2841;
    *(uint8_t*)0x7fff001fee14 = t2842;
    *(uint8_t*)0x7fff001fee13 = t2843;
    *(uint8_t*)0x7fff001fee12 = t2844;
    *(uint8_t*)0x7fff001fee11 = t2845;
    *(uint64_t*)0x7fff001fee10 = v10626;

    // 0x1407fac42: cmp dword ptr [rbp - 0x154], ecx
    *(bytes<0>*)<sym> = t2846;

    // 0x1407fac4b: mov r15d, eax
    *(bytes<0>*)<sym> = t2847;

    // 0x1407fac53: cmp eax, edx
    *(bytes<0>*)<sym> = t2848;

    // 0x1407fac59: mov r8d, edi
    *(bytes<0>*)<sym> = t2849;

    // 0x1407fac5e: cmp r12d, r11d
    *(bytes<0>*)<sym> = t2850;

    // 0x1407fac67: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10704;

    // 0x1407fac71: cmp r12d, ecx
    *(bytes<0>*)<sym> = t2851;

    // 0x1407fac7b: shr eax, 0x12
    *(bytes<0>*)<sym> = t2852;

    // 0x1407fac81: add r9d, esi
    *(bytes<0>*)<sym> = t2853;

    // 0x1407fac84: add r9d, ebx
    *(bytes<0>*)<sym> = t2854;

    // 0x1407fac87: sub r9d, r8d
    *(bytes<0>*)<sym> = t2855;

    // 0x1407fac8d: lea eax, [rax + r9*2]
    *(bytes<0>*)<sym> = t2856;

    // 0x1407fac91: and eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t2857;

    // 0x1407fac9c: mov r8d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t2788;

    // 0x1407faca0: cmp dword ptr [rbp - 0x13c], r8d
    *(bytes<0>*)<sym> = t2858;

    // 0x1407facaa: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7c = t2859;
    *(uint32_t*)0x7fff001fed7c = t2860;

    // 0x1407facb9: cmp eax, edi
    *(bytes<0>*)<sym> = t2861;

    // 0x1407facbe: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = t2862;

    // 0x1407facc1: add edx, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t2863;

    // 0x1407facc7: shr r11d, 0x12
    *(bytes<0>*)<sym> = t2864;

    // 0x1407faccb: add esi, edx
    *(bytes<0>*)<sym> = t2865;

    // 0x1407faccd: add esi, ebx
    *(bytes<0>*)<sym> = t2866;

    // 0x1407facd2: add esi, r15d
    *(bytes<0>*)<sym> = t2867;

    // 0x1407facd8: sub esi, r10d
    *(bytes<0>*)<sym> = t2868;

    // 0x1407facdb: sub esi, r14d
    *(bytes<0>*)<sym> = t2869;

    // 0x1407facde: sub esi, r9d
    *(bytes<0>*)<sym> = t2870;

    // 0x1407face1: lea esi, [r11 + rsi*2]
    *(bytes<0>*)<sym> = t2871;

    // 0x1407face5: and esi, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t2872;

    // 0x1407facee: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = t2873;
    *(uint8_t*)0x7fff001fed52 = t2874;
    *(uint8_t*)0x7fff001fed51 = t2875;
    *(uint32_t*)0x7fff001fed50 = v10919;

    // 0x1407facf6: mov r11d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t2800;

    // 0x1407facfa: cmp dword ptr [rbp - 0x140], r11d
    *(bytes<0>*)<sym> = t2876;

    // 0x1407fad05: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = t2877;

    // 0x1407fad0a: cmp r13d, r8d
    *(bytes<0>*)<sym> = t2878;

    // 0x1407fad11: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = t2879;

    // 0x1407fad14: add edx, dword ptr [rbp - 0x1c8]
    *(bytes<0>*)<sym> = t2880;

    // 0x1407fad1a: shr eax, 0x12
    *(bytes<0>*)<sym> = t2881;

    // 0x1407fad24: add edx, esi
    *(bytes<0>*)<sym> = t2882;

    // 0x1407fad29: sub edx, edi
    *(bytes<0>*)<sym> = t2883;

    // 0x1407fad2b: add edx, ebx
    *(bytes<0>*)<sym> = t2884;

    // 0x1407fad2d: add edx, r12d
    *(bytes<0>*)<sym> = t2885;

    // 0x1407fad33: sub edx, r15d
    *(bytes<0>*)<sym> = t2886;

    // 0x1407fad3d: add edx, ecx
    *(bytes<0>*)<sym> = t2887;

    // 0x1407fad3f: sub edx, r14d
    *(bytes<0>*)<sym> = t2888;

    // 0x1407fad42: sub edx, r9d
    *(bytes<0>*)<sym> = t2889;

    // 0x1407fad45: mov dword ptr [rbp - 0xe8], r9d
    *(uint8_t*)0x7fff001fed4b = t2890;
    *(uint8_t*)0x7fff001fed4a = t2891;
    *(uint8_t*)0x7fff001fed49 = t2892;
    *(uint32_t*)0x7fff001fed48 = v10778;

    // 0x1407fad4c: mov r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t2862;

    // 0x1407fad50: sub edx, r8d
    *(bytes<0>*)<sym> = t2893;

    // 0x1407fad53: sub edx, r10d
    *(bytes<0>*)<sym> = t2894;

    // 0x1407fad56: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t2895;

    // 0x1407fad59: and eax, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t2896;

    // 0x1407fad6b: mov r10d, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t2817;

    // 0x1407fad72: cmp edx, r10d
    *(bytes<0>*)<sym> = t2897;

    // 0x1407fad78: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = t2898;

    // 0x1407fad80: cmp edx, r11d
    *(bytes<0>*)<sym> = t2899;

    // 0x1407fad89: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = t2900;

    // 0x1407fad93: add eax, esi
    *(bytes<0>*)<sym> = t2901;

    // 0x1407fad95: sub eax, edi
    *(bytes<0>*)<sym> = t2902;

    // 0x1407fad97: add eax, ebx
    *(bytes<0>*)<sym> = t2903;

    // 0x1407fada0: shr esi, 0x12
    *(bytes<0>*)<sym> = t2904;

    // 0x1407fada6: add eax, r13d
    *(bytes<0>*)<sym> = t2905;

    // 0x1407fadac: sub eax, r15d
    *(bytes<0>*)<sym> = t2906;

    // 0x1407fadaf: add eax, ecx
    *(bytes<0>*)<sym> = t2907;

    // 0x1407fadb1: mov r15d, r14d
    *(bytes<0>*)<sym> = t2908;

    // 0x1407fadb4: sub eax, r14d
    *(bytes<0>*)<sym> = t2909;

    // 0x1407fadb7: mov edx, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t2860;

    // 0x1407fadbd: add eax, edx
    *(bytes<0>*)<sym> = t2910;

    // 0x1407fadbf: sub eax, r9d
    *(bytes<0>*)<sym> = t2911;

    // 0x1407fadc2: sub eax, r8d
    *(bytes<0>*)<sym> = t2912;

    // 0x1407fadcc: sub eax, r9d
    *(bytes<0>*)<sym> = t2913;

    // 0x1407fadcf: sub eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t2914;

    // 0x1407fadd2: sub eax, r12d
    *(bytes<0>*)<sym> = t2915;

    // 0x1407fadd8: mov dword ptr [rbp - 0x44], r12d
    *(uint8_t*)0x7fff001fedef = t2916;
    *(uint8_t*)0x7fff001fedee = t2917;
    *(uint8_t*)0x7fff001feded = t2918;
    *(uint8_t*)0x7fff001fedec = t2919;
    *(uint32_t*)0x7fff001fedec = v11115;

    // 0x1407faddc: lea eax, [rsi + rax*2]
    *(bytes<0>*)<sym> = t2920;

    // 0x1407faddf: and eax, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t2921;

    // 0x1407fade5: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t2922;
    *(uint8_t*)0x7fff001feda2 = t2923;
    *(uint8_t*)0x7fff001feda1 = t2924;
    *(uint32_t*)0x7fff001feda0 = v11333;

    // 0x1407faded: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fadf4: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1407fae09: add r13d, eax
    *(bytes<0>*)<sym> = t2925;

    // 0x1407fae0c: add r13d, ebx
    *(bytes<0>*)<sym> = t2926;

    // 0x1407fae0f: sub ebx, edi
    *(bytes<0>*)<sym> = t2927;

    // 0x1407fae14: add ebx, eax
    *(bytes<0>*)<sym> = t2928;

    // 0x1407fae16: shr r11d, 0x12
    *(bytes<0>*)<sym> = t2929;

    // 0x1407fae21: lea eax, [rcx + rbx]
    *(bytes<0>*)<sym> = t2930;

    // 0x1407fae27: sub eax, r15d
    *(bytes<0>*)<sym> = t2931;

    // 0x1407fae2c: add eax, edx
    *(bytes<0>*)<sym> = t2932;

    // 0x1407fae34: sub eax, edx
    *(bytes<0>*)<sym> = t2933;

    // 0x1407fae36: mov esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t2862;

    // 0x1407fae39: sub eax, esi
    *(bytes<0>*)<sym> = t2934;

    // 0x1407fae3b: sub eax, r9d
    *(bytes<0>*)<sym> = t2935;

    // 0x1407fae3e: mov r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t2877;

    // 0x1407fae42: add eax, r9d
    *(bytes<0>*)<sym> = t2936;

    // 0x1407fae45: mov r10d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t2879;

    // 0x1407fae49: sub eax, r10d
    *(bytes<0>*)<sym> = t2937;

    // 0x1407fae4c: sub eax, r14d
    *(bytes<0>*)<sym> = t2938;

    // 0x1407fae4f: mov r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t2900;

    // 0x1407fae53: sub eax, r14d
    *(bytes<0>*)<sym> = t2939;

    // 0x1407fae5d: sub eax, r15d
    *(bytes<0>*)<sym> = t2940;

    // 0x1407fae60: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t2941;

    // 0x1407fae6a: sub r13d, r12d
    *(bytes<0>*)<sym> = t2942;

    // 0x1407fae6d: add r13d, ecx
    *(bytes<0>*)<sym> = t2943;

    // 0x1407fae70: sub r13d, r8d
    *(bytes<0>*)<sym> = t2944;

    // 0x1407fae73: add r13d, edi
    *(bytes<0>*)<sym> = t2945;

    // 0x1407fae79: sub r13d, edx
    *(bytes<0>*)<sym> = t2946;

    // 0x1407fae7c: sub r13d, esi
    *(bytes<0>*)<sym> = t2947;

    // 0x1407fae86: sub r13d, r11d
    *(bytes<0>*)<sym> = t2948;

    // 0x1407fae89: add r13d, r9d
    *(bytes<0>*)<sym> = t2949;

    // 0x1407fae8c: sub r13d, r10d
    *(bytes<0>*)<sym> = t2950;

    // 0x1407fae93: sub r13d, r9d
    *(bytes<0>*)<sym> = t2951;

    // 0x1407fae96: mov esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t2898;

    // 0x1407fae9c: add r13d, esi
    *(bytes<0>*)<sym> = t2952;

    // 0x1407fae9f: sub r13d, r14d
    *(bytes<0>*)<sym> = t2953;

    // 0x1407faea2: sub r13d, r15d
    *(bytes<0>*)<sym> = t2954;

    // 0x1407faea9: mov edx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t2812;

    // 0x1407faeaf: cmp edx, edi
    *(bytes<0>*)<sym> = t2955;

    // 0x1407faebc: add ebx, ecx
    *(bytes<0>*)<sym> = t2956;

    // 0x1407faebe: sub ebx, r8d
    *(bytes<0>*)<sym> = t2957;

    // 0x1407faec1: add ebx, r12d
    *(bytes<0>*)<sym> = t2958;

    // 0x1407faec4: sub ebx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t2959;

    // 0x1407faeca: sub ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t2960;

    // 0x1407faecd: sub ebx, r11d
    *(bytes<0>*)<sym> = t2961;

    // 0x1407faed0: add ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t2962;

    // 0x1407faed3: sub ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t2963;

    // 0x1407faed6: sub ebx, r9d
    *(bytes<0>*)<sym> = t2964;

    // 0x1407faed9: add ebx, esi
    *(bytes<0>*)<sym> = t2965;

    // 0x1407faedb: sub ebx, r14d
    *(bytes<0>*)<sym> = t2966;

    // 0x1407faede: sub ebx, r15d
    *(bytes<0>*)<sym> = t2967;

    // 0x1407faee4: sub r13d, ecx
    *(bytes<0>*)<sym> = t2968;

    // 0x1407faee9: shr edi, 0x12
    *(bytes<0>*)<sym> = t2969;

    // 0x1407faeee: lea esi, [rdi + rbx*2]
    *(bytes<0>*)<sym> = t2970;

    // 0x1407faef1: and esi, dword ptr [rbp - 0x144]
    *(bytes<0>*)<sym> = t2971;

    // 0x1407faf01: shr edi, 0x12
    *(bytes<0>*)<sym> = t2972;

    // 0x1407faf04: cmp edx, r14d
    *(bytes<0>*)<sym> = t2973;

    // 0x1407faf0b: sub r13d, esi
    *(bytes<0>*)<sym> = t2974;

    // 0x1407faf0e: lea edi, [rdi + r13*2]
    *(bytes<0>*)<sym> = t2975;

    // 0x1407faf14: and eax, 0x11c0
    *(bytes<0>*)<sym> = t2976;

    // 0x1407faf24: and edx, ecx
    *(bytes<0>*)<sym> = t2977;

    // 0x1407faf2e: cmp edx, esi
    *(bytes<0>*)<sym> = t2978;

    // 0x1407faf33: or ebx, eax
    *(bytes<0>*)<sym> = t2979;

    // 0x1407faf35: cmp esi, r14d
    *(bytes<0>*)<sym> = t2980;

    // 0x1407faf3f: sub esi, ebx
    *(bytes<0>*)<sym> = t2981;

    // 0x1407faf41: shl esi, 0x13
    *(bytes<0>*)<sym> = t2982;

    // 0x1407faf44: or esi, edx
    *(bytes<0>*)<sym> = t2983;

    // 0x1407faf4b: add esi, eax
    *(bytes<0>*)<sym> = t2984;

    // 0x1407faf5c: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t2985;

    // 0x1407faf60: and ecx, esi
    *(bytes<0>*)<sym> = t2986;

    // 0x1407faf62: add ecx, ecx
    *(bytes<0>*)<sym> = t2987;

    // 0x1407faf67: sub r9d, ecx
    *(bytes<0>*)<sym> = t2988;

    // 0x1407faf6c: shr esi, 0x12
    *(bytes<0>*)<sym> = t2989;

    // 0x1407faf6f: and esi, edi
    *(bytes<0>*)<sym> = t2990;

    // 0x1407faf76: and ebx, edx
    *(bytes<0>*)<sym> = t2991;

    // 0x1407faf7b: and edi, edx
    *(bytes<0>*)<sym> = t2992;

    // 0x1407faf86: and r8d, r10d
    *(bytes<0>*)<sym> = t2993;

    // 0x1407faf89: add r8d, r8d
    *(bytes<0>*)<sym> = t2994;

    // 0x1407faf8c: add r10d, r9d
    *(bytes<0>*)<sym> = t2995;

    // 0x1407faf95: and r10d, edx
    *(bytes<0>*)<sym> = t2996;

    // 0x1407faf9e: neg r8d
    *(bytes<0>*)<sym> = t2997;

    // 0x1407fafa1: shr ecx, 0x13
    *(bytes<0>*)<sym> = t2998;

    // 0x1407fafa4: cmp ebx, edi
    *(bytes<0>*)<sym> = t2999;

    // 0x1407fafaa: cmp ebx, r14d
    *(bytes<0>*)<sym> = t3000;

    // 0x1407fafad: lea edi, [r9 + r8 + 0x28c80]
    *(bytes<0>*)<sym> = t3001;

    // 0x1407fafb9: sub ecx, esi
    *(bytes<0>*)<sym> = t3002;

    // 0x1407fafbd: and edx, 0x8e0
    *(bytes<0>*)<sym> = t3003;

    // 0x1407fafc3: and edi, r15d
    *(bytes<0>*)<sym> = t3004;

    // 0x1407fafc8: cmp edi, r10d
    *(bytes<0>*)<sym> = t3005;

    // 0x1407fafcf: cmp r10d, r11d
    *(bytes<0>*)<sym> = t3006;

    // 0x1407fafd6: lea edx, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t3007;

    // 0x1407fafd9: sub ecx, edx
    *(bytes<0>*)<sym> = t3008;

    // 0x1407fafdb: shl ecx, 0x13
    *(bytes<0>*)<sym> = t3009;

    // 0x1407fafde: add eax, ecx
    *(bytes<0>*)<sym> = t3010;

    // 0x1407fafe0: add ecx, edi
    *(bytes<0>*)<sym> = t3011;

    // 0x1407fafe2: add ecx, 0x47000000
    *(bytes<0>*)<sym> = t3012;

    // 0x1407fafed: and ecx, edx
    *(bytes<0>*)<sym> = t3013;

    // 0x1407fafef: shr eax, 0x14
    *(bytes<0>*)<sym> = t3014;

    // 0x1407fb010: lea esi, [rdx + r9]
    *(bytes<0>*)<sym> = t3015;

    // 0x1407fb016: shl eax, 0xd
    *(bytes<0>*)<sym> = t3016;

    // 0x1407fb01b: and edi, esi
    *(bytes<0>*)<sym> = t3017;

    // 0x1407fb01d: add edi, edi
    *(bytes<0>*)<sym> = t3018;

    // 0x1407fb01f: mov ecx, edx
    *(bytes<0>*)<sym> = t3019;

    // 0x1407fb021: sub ecx, edi
    *(bytes<0>*)<sym> = t3020;

    // 0x1407fb025: and ebx, r15d
    *(bytes<0>*)<sym> = t3021;

    // 0x1407fb028: shr esi, 5
    *(bytes<0>*)<sym> = t3022;

    // 0x1407fb030: and esi, edi
    *(bytes<0>*)<sym> = t3023;

    // 0x1407fb035: shr r8d, 0x12
    *(bytes<0>*)<sym> = t3024;

    // 0x1407fb040: cmp ebx, r9d
    *(bytes<0>*)<sym> = t3025;

    // 0x1407fb056: and r11d, r9d
    *(bytes<0>*)<sym> = t3026;

    // 0x1407fb059: add r11d, ecx
    *(bytes<0>*)<sym> = t3027;

    // 0x1407fb05c: lea ebx, [r8 + rdi*2]
    *(bytes<0>*)<sym> = t3028;

    // 0x1407fb065: add ebx, ecx
    *(bytes<0>*)<sym> = t3029;

    // 0x1407fb069: shl ecx, 0xd
    *(bytes<0>*)<sym> = t3030;

    // 0x1407fb06c: or ecx, esi
    *(bytes<0>*)<sym> = t3031;

    // 0x1407fb06e: and ebx, esi
    *(bytes<0>*)<sym> = t3032;

    // 0x1407fb070: add edx, eax
    *(bytes<0>*)<sym> = t3033;

    // 0x1407fb072: add edx, 0x13405
    *(bytes<0>*)<sym> = t3034;

    // 0x1407fb07a: and esi, 0x7e000
    *(bytes<0>*)<sym> = t3035;

    // 0x1407fb080: lea eax, [r11 + r10]
    *(bytes<0>*)<sym> = t3036;

    // 0x1407fb087: and r8d, r15d
    *(bytes<0>*)<sym> = t3037;

    // 0x1407fb08d: shr r10d, 0x11
    *(bytes<0>*)<sym> = t3038;

    // 0x1407fb091: shr ecx, 1
    *(bytes<0>*)<sym> = t3039;

    // 0x1407fb093: and edx, r15d
    *(bytes<0>*)<sym> = t3040;

    // 0x1407fb096: cmp edx, r8d
    *(bytes<0>*)<sym> = t3041;

    // 0x1407fb09d: cmp edx, esi
    *(bytes<0>*)<sym> = t3042;

    // 0x1407fb0a2: sub ecx, ebx
    *(bytes<0>*)<sym> = t3043;

    // 0x1407fb0a4: lea ebx, [r10 + rcx*4]
    *(bytes<0>*)<sym> = t3044;

    // 0x1407fb0ad: add ebx, edx
    *(bytes<0>*)<sym> = t3045;

    // 0x1407fb0b4: and ebx, edx
    *(bytes<0>*)<sym> = t3046;

    // 0x1407fb0b6: and eax, ebx
    *(bytes<0>*)<sym> = t3047;

    // 0x1407fb0b8: add eax, eax
    *(bytes<0>*)<sym> = t3048;

    // 0x1407fb0ba: lea r12d, [rbx + r11]
    *(bytes<0>*)<sym> = t3049;

    // 0x1407fb0be: add r12d, 0x13405
    *(bytes<0>*)<sym> = t3050;

    // 0x1407fb0c8: sub edx, eax
    *(bytes<0>*)<sym> = t3051;

    // 0x1407fb0cd: and r8d, r15d
    *(bytes<0>*)<sym> = t3052;

    // 0x1407fb0d9: and r11d, r14d
    *(bytes<0>*)<sym> = t3053;

    // 0x1407fb0dc: shl r11d, 5
    *(bytes<0>*)<sym> = t3054;

    // 0x1407fb0e2: shl esi, 5
    *(bytes<0>*)<sym> = t3055;

    // 0x1407fb0ea: and esi, eax
    *(bytes<0>*)<sym> = t3056;

    // 0x1407fb0f2: or esi, r11d
    *(bytes<0>*)<sym> = t3057;

    // 0x1407fb0f7: and edi, edx
    *(bytes<0>*)<sym> = t3058;

    // 0x1407fb0f9: add edi, edi
    *(bytes<0>*)<sym> = t3059;

    // 0x1407fb0fe: shr r13d, 0xd
    *(bytes<0>*)<sym> = t3060;

    // 0x1407fb102: and r13d, 0x1f
    *(bytes<0>*)<sym> = t3061;

    // 0x1407fb109: shr eax, 0x12
    *(bytes<0>*)<sym> = t3062;

    // 0x1407fb10c: and r12d, r15d
    *(bytes<0>*)<sym> = t3063;

    // 0x1407fb10f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t3064;

    // 0x1407fb116: cmp r12d, r8d
    *(bytes<0>*)<sym> = t3065;

    // 0x1407fb11d: lea r12d, [rax + rcx*2]
    *(bytes<0>*)<sym> = t3066;

    // 0x1407fb121: add r12d, 0x3182
    *(bytes<0>*)<sym> = t3067;

    // 0x1407fb12b: and eax, r14d
    *(bytes<0>*)<sym> = t3068;

    // 0x1407fb12e: shl eax, 5
    *(bytes<0>*)<sym> = t3069;

    // 0x1407fb131: cmp esi, r11d
    *(bytes<0>*)<sym> = t3070;

    // 0x1407fb134: adc eax, r13d
    *(bytes<0>*)<sym> = t3071;

    // 0x1407fb13c: add ecx, ebx
    *(bytes<0>*)<sym> = t3072;

    // 0x1407fb140: shl ebx, 6
    *(bytes<0>*)<sym> = t3073;

    // 0x1407fb143: and ebx, r9d
    *(bytes<0>*)<sym> = t3074;

    // 0x1407fb146: add ebx, eax
    *(bytes<0>*)<sym> = t3075;

    // 0x1407fb14a: shl eax, 0x12
    *(bytes<0>*)<sym> = t3076;

    // 0x1407fb14d: or eax, esi
    *(bytes<0>*)<sym> = t3077;

    // 0x1407fb14f: add eax, edx
    *(bytes<0>*)<sym> = t3078;

    // 0x1407fb153: sub edx, edi
    *(bytes<0>*)<sym> = t3079;

    // 0x1407fb157: and ebx, r12d
    *(bytes<0>*)<sym> = t3080;

    // 0x1407fb15f: and edx, esi
    *(bytes<0>*)<sym> = t3081;

    // 0x1407fb161: shr edi, 1
    *(bytes<0>*)<sym> = t3082;

    // 0x1407fb163: and eax, esi
    *(bytes<0>*)<sym> = t3083;

    // 0x1407fb16b: cmp eax, edx
    *(bytes<0>*)<sym> = t3084;

    // 0x1407fb171: cmp eax, r8d
    *(bytes<0>*)<sym> = t3085;

    // 0x1407fb177: sub edi, ebx
    *(bytes<0>*)<sym> = t3086;

    // 0x1407fb179: shl edi, 0x13
    *(bytes<0>*)<sym> = t3087;

    // 0x1407fb17c: or edx, edi
    *(bytes<0>*)<sym> = t3088;

    // 0x1407fb184: and edx, r15d
    *(bytes<0>*)<sym> = t3089;

    // 0x1407fb187: shr edi, 0x14
    *(bytes<0>*)<sym> = t3090;

    // 0x1407fb1ae: add esi, ecx
    *(bytes<0>*)<sym> = t3091;

    // 0x1407fb1b2: and eax, r9d
    *(bytes<0>*)<sym> = t3092;

    // 0x1407fb1b5: cmp eax, ecx
    *(bytes<0>*)<sym> = t3093;

    // 0x1407fb1c1: add r13d, eax
    *(bytes<0>*)<sym> = t3094;

    // 0x1407fb1cc: and eax, ecx
    *(bytes<0>*)<sym> = t3095;

    // 0x1407fb1ce: shr eax, 5
    *(bytes<0>*)<sym> = t3096;

    // 0x1407fb1d8: lea edx, [rax + 1]
    *(bytes<0>*)<sym> = t3097;

    // 0x1407fb1e8: and r12d, r8d
    *(bytes<0>*)<sym> = t3098;

    // 0x1407fb1ee: shr r12d, 0xa
    *(bytes<0>*)<sym> = t3099;

    // 0x1407fb1f2: cmp bl, 1
    *(bytes<0>*)<sym> = t3100;

    // 0x1407fb1fc: cmp bl, dl
    *(bytes<0>*)<sym> = t3101;

    // 0x1407fb21e: cmp rdi, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v13263;

    // 0x1407fb23c: shr ecx, 8
    *(bytes<0>*)<sym> = t3102;

    // 0x1407fb23f: and ecx, 0x700
    *(bytes<0>*)<sym> = t3103;

    // 0x1407fb245: or ecx, eax
    *(bytes<0>*)<sym> = t3104;

    // 0x1407fb247: shl r13d, 0xb
    *(bytes<0>*)<sym> = t3105;

    // 0x1407fb24b: or r13d, ecx
    *(bytes<0>*)<sym> = t3106;

    // 0x1407fb253: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v13355;

    // 0x1407fb259: shl eax, 8
    *(bytes<0>*)<sym> = t3107;

    // 0x1407fb261: and eax, ecx
    *(bytes<0>*)<sym> = t3108;

    // 0x1407fb268: lea edi, [rdx + 2]
    *(bytes<0>*)<sym> = t3109;

    // 0x1407fb26d: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t3110;

    // 0x1407fb273: cmp dl, dil
    *(bytes<0>*)<sym> = t3111;

    // 0x1407fb27f: and r13d, r8d
    *(bytes<0>*)<sym> = t3112;

    // 0x1407fb282: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t3113;

    // 0x1407fb286: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t3113;

    // 0x1407fb28a: inc edi
    *(bytes<0>*)<sym> = t3114;

    // 0x1407fb28e: and eax, 1
    *(bytes<0>*)<sym> = t3115;

    // 0x1407fb291: add eax, eax
    *(bytes<0>*)<sym> = t3116;

    // 0x1407fb295: sub edi, eax
    *(bytes<0>*)<sym> = t3117;

    // 0x1407fb29a: shr r13d, 0xb
    *(bytes<0>*)<sym> = t3118;

    // 0x1407fb2a0: shl eax, 5
    *(bytes<0>*)<sym> = t3119;

    // 0x1407fb2a3: and r13d, 0x1f
    *(bytes<0>*)<sym> = t3120;

    // 0x1407fb2a7: or r13d, eax
    *(bytes<0>*)<sym> = t3121;

    // 0x1407fb2aa: and ebx, r9d
    *(bytes<0>*)<sym> = t3122;

    // 0x1407fb2ad: cmp ebx, 1
    *(bytes<0>*)<sym> = t3123;

    // 0x1407fb2b7: and edi, r9d
    *(bytes<0>*)<sym> = t3124;

    // 0x1407fb2ba: cmp ebx, edi
    *(bytes<0>*)<sym> = t3125;

    // 0x1407fb2c0: shl eax, 0x13
    *(bytes<0>*)<sym> = t3126;

    // 0x1407fb2c3: or eax, edi
    *(bytes<0>*)<sym> = t3127;

    // 0x1407fb2c5: shr eax, cl
    *(bytes<0>*)<sym> = t3128;

    // 0x1407fb2c7: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t3129;

    // 0x1407fb2ca: and edx, eax
    *(bytes<0>*)<sym> = t3130;

    // 0x1407fb2cc: add edx, edx
    *(bytes<0>*)<sym> = t3131;

    // 0x1407fb2d1: sub ecx, edx
    *(bytes<0>*)<sym> = t3132;

    // 0x1407fb2d5: shr ebx, 0xa
    *(bytes<0>*)<sym> = t3133;

    // 0x1407fb2d8: shl esi, 6
    *(bytes<0>*)<sym> = t3134;

    // 0x1407fb2db: and ebx, 0x3f
    *(bytes<0>*)<sym> = t3135;

    // 0x1407fb2de: or ebx, esi
    *(bytes<0>*)<sym> = t3136;

    // 0x1407fb2e4: shr eax, 0x12
    *(bytes<0>*)<sym> = t3137;

    // 0x1407fb2e7: and eax, ebx
    *(bytes<0>*)<sym> = t3138;

    // 0x1407fb2ee: and edi, esi
    *(bytes<0>*)<sym> = t3139;

    // 0x1407fb2f0: and r10d, esi
    *(bytes<0>*)<sym> = t3140;

    // 0x1407fb2f5: and ebx, esi
    *(bytes<0>*)<sym> = t3141;

    // 0x1407fb300: and r8d, 1
    *(bytes<0>*)<sym> = t3142;

    // 0x1407fb304: add r8d, r8d
    *(bytes<0>*)<sym> = t3143;

    // 0x1407fb307: lea esi, [rcx + 1]
    *(bytes<0>*)<sym> = t3144;

    // 0x1407fb30a: and esi, r11d
    *(bytes<0>*)<sym> = t3145;

    // 0x1407fb30d: neg r8d
    *(bytes<0>*)<sym> = t3146;

    // 0x1407fb310: shr edx, 0x13
    *(bytes<0>*)<sym> = t3147;

    // 0x1407fb316: cmp edi, r10d
    *(bytes<0>*)<sym> = t3148;

    // 0x1407fb31f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t3149;

    // 0x1407fb322: lea ecx, [rcx + r8 + 1]
    *(bytes<0>*)<sym> = t3150;

    // 0x1407fb32b: and ecx, r11d
    *(bytes<0>*)<sym> = t3151;

    // 0x1407fb32e: cmp esi, ecx
    *(bytes<0>*)<sym> = t3152;

    // 0x1407fb333: add edx, r13d
    *(bytes<0>*)<sym> = t3153;

    // 0x1407fb336: cmp esi, 1
    *(bytes<0>*)<sym> = t3154;

    // 0x1407fb33d: sub edx, edi
    *(bytes<0>*)<sym> = t3155;

    // 0x1407fb33f: shl edx, 0x13
    *(bytes<0>*)<sym> = t3156;

    // 0x1407fb342: or ecx, edx
    *(bytes<0>*)<sym> = t3157;

    // 0x1407fb344: shr edx, 0x14
    *(bytes<0>*)<sym> = t3158;

    // 0x1407fb355: and ecx, r15d
    *(bytes<0>*)<sym> = t3159;

    // 0x1407fb368: lea edx, [rax + r8]
    *(bytes<0>*)<sym> = t3160;

    // 0x1407fb36e: shl esi, 0xd
    *(bytes<0>*)<sym> = t3161;

    // 0x1407fb373: and ecx, edx
    *(bytes<0>*)<sym> = t3162;

    // 0x1407fb375: add ecx, ecx
    *(bytes<0>*)<sym> = t3163;

    // 0x1407fb377: mov ebx, eax
    *(bytes<0>*)<sym> = t3164;

    // 0x1407fb379: sub ebx, ecx
    *(bytes<0>*)<sym> = t3165;

    // 0x1407fb37d: shr edx, 5
    *(bytes<0>*)<sym> = t3166;

    // 0x1407fb385: and edx, edi
    *(bytes<0>*)<sym> = t3167;

    // 0x1407fb387: and ecx, r11d
    *(bytes<0>*)<sym> = t3168;

    // 0x1407fb38c: shr edi, 0x12
    *(bytes<0>*)<sym> = t3169;

    // 0x1407fb396: cmp ecx, r8d
    *(bytes<0>*)<sym> = t3170;

    // 0x1407fb39e: lea edi, [rdi + r13*2]
    *(bytes<0>*)<sym> = t3171;

    // 0x1407fb3a8: add edi, r8d
    *(bytes<0>*)<sym> = t3172;

    // 0x1407fb3ab: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t3173;

    // 0x1407fb3af: add r8d, 0x13405
    *(bytes<0>*)<sym> = t3174;

    // 0x1407fb3bc: and r10d, esi
    *(bytes<0>*)<sym> = t3175;

    // 0x1407fb3bf: add r10d, ebx
    *(bytes<0>*)<sym> = t3176;

    // 0x1407fb3c4: shl eax, 0xd
    *(bytes<0>*)<sym> = t3177;

    // 0x1407fb3c7: or eax, edx
    *(bytes<0>*)<sym> = t3178;

    // 0x1407fb3c9: and edi, edx
    *(bytes<0>*)<sym> = t3179;

    // 0x1407fb3d1: add r9d, r10d
    *(bytes<0>*)<sym> = t3180;

    // 0x1407fb3d7: and edx, r11d
    *(bytes<0>*)<sym> = t3181;

    // 0x1407fb3dc: shr esi, 0x11
    *(bytes<0>*)<sym> = t3182;

    // 0x1407fb3df: shr eax, 1
    *(bytes<0>*)<sym> = t3183;

    // 0x1407fb3e1: and r8d, r11d
    *(bytes<0>*)<sym> = t3184;

    // 0x1407fb3e4: cmp r8d, edx
    *(bytes<0>*)<sym> = t3185;

    // 0x1407fb3eb: cmp r8d, ecx
    *(bytes<0>*)<sym> = t3186;

    // 0x1407fb3f2: sub eax, edi
    *(bytes<0>*)<sym> = t3187;

    // 0x1407fb3f4: lea ebx, [rsi + rax*4]
    *(bytes<0>*)<sym> = t3188;

    // 0x1407fb3fc: add ebx, ecx
    *(bytes<0>*)<sym> = t3189;

    // 0x1407fb403: and ebx, ecx
    *(bytes<0>*)<sym> = t3190;

    // 0x1407fb405: and r9d, ebx
    *(bytes<0>*)<sym> = t3191;

    // 0x1407fb408: add r9d, r9d
    *(bytes<0>*)<sym> = t3192;

    // 0x1407fb40b: lea r15d, [rbx + r10]
    *(bytes<0>*)<sym> = t3193;

    // 0x1407fb40f: add r15d, 0x13405
    *(bytes<0>*)<sym> = t3194;

    // 0x1407fb419: sub edx, r9d
    *(bytes<0>*)<sym> = t3195;

    // 0x1407fb41e: and ecx, r11d
    *(bytes<0>*)<sym> = t3196;

    // 0x1407fb424: and r9d, r14d
    *(bytes<0>*)<sym> = t3197;

    // 0x1407fb427: shl r9d, 5
    *(bytes<0>*)<sym> = t3198;

    // 0x1407fb42d: shl esi, 5
    *(bytes<0>*)<sym> = t3199;

    // 0x1407fb436: and esi, r13d
    *(bytes<0>*)<sym> = t3200;

    // 0x1407fb439: or esi, r9d
    *(bytes<0>*)<sym> = t3201;

    // 0x1407fb43e: and edi, edx
    *(bytes<0>*)<sym> = t3202;

    // 0x1407fb440: add edi, edi
    *(bytes<0>*)<sym> = t3203;

    // 0x1407fb445: shr r8d, 0xd
    *(bytes<0>*)<sym> = t3204;

    // 0x1407fb449: and r8d, 0x1f
    *(bytes<0>*)<sym> = t3205;

    // 0x1407fb450: shr r10d, 0x12
    *(bytes<0>*)<sym> = t3206;

    // 0x1407fb454: and r15d, r11d
    *(bytes<0>*)<sym> = t3207;

    // 0x1407fb457: cmp r15d, ebx
    *(bytes<0>*)<sym> = t3208;

    // 0x1407fb45e: cmp r15d, ecx
    *(bytes<0>*)<sym> = t3209;

    // 0x1407fb465: lea r15d, [r10 + rax*2]
    *(bytes<0>*)<sym> = t3210;

    // 0x1407fb469: add r15d, 0x3182
    *(bytes<0>*)<sym> = t3211;

    // 0x1407fb470: and r14d, r15d
    *(bytes<0>*)<sym> = t3212;

    // 0x1407fb473: shl r14d, 5
    *(bytes<0>*)<sym> = t3213;

    // 0x1407fb477: cmp esi, r9d
    *(bytes<0>*)<sym> = t3214;

    // 0x1407fb47a: adc r14d, r8d
    *(bytes<0>*)<sym> = t3215;

    // 0x1407fb482: add eax, ebx
    *(bytes<0>*)<sym> = t3216;

    // 0x1407fb486: shl ebx, 6
    *(bytes<0>*)<sym> = t3217;

    // 0x1407fb489: and ebx, r13d
    *(bytes<0>*)<sym> = t3218;

    // 0x1407fb48c: add ebx, r14d
    *(bytes<0>*)<sym> = t3219;

    // 0x1407fb492: shl r8d, 0x12
    *(bytes<0>*)<sym> = t3220;

    // 0x1407fb496: or r8d, esi
    *(bytes<0>*)<sym> = t3221;

    // 0x1407fb499: add r8d, edx
    *(bytes<0>*)<sym> = t3222;

    // 0x1407fb49f: sub edx, edi
    *(bytes<0>*)<sym> = t3223;

    // 0x1407fb4a3: and ebx, r15d
    *(bytes<0>*)<sym> = t3224;

    // 0x1407fb4a6: and edx, r11d
    *(bytes<0>*)<sym> = t3225;

    // 0x1407fb4a9: shr esi, 1
    *(bytes<0>*)<sym> = t3226;

    // 0x1407fb4ab: and r8d, r11d
    *(bytes<0>*)<sym> = t3227;

    // 0x1407fb4ae: cmp r8d, edx
    *(bytes<0>*)<sym> = t3228;

    // 0x1407fb4b5: cmp r8d, ecx
    *(bytes<0>*)<sym> = t3229;

    // 0x1407fb4bb: sub esi, ebx
    *(bytes<0>*)<sym> = t3230;

    // 0x1407fb4bd: shl esi, 0x13
    *(bytes<0>*)<sym> = t3231;

    // 0x1407fb4c0: or edx, esi
    *(bytes<0>*)<sym> = t3232;

    // 0x1407fb4c7: and edx, eax
    *(bytes<0>*)<sym> = t3233;

    // 0x1407fb4c9: shr esi, 0x14
    *(bytes<0>*)<sym> = t3234;

    // 0x1407fb4e4: mov eax, edi
    *(bytes<0>*)<sym> = t3235;

    // 0x1407fb4e6: and eax, r11d
    *(bytes<0>*)<sym> = t3236;

    // 0x1407fb4ee: add edx, edi
    *(bytes<0>*)<sym> = t3237;

    // 0x1407fb4f5: and ecx, r11d
    *(bytes<0>*)<sym> = t3238;

    // 0x1407fb4fa: shr esi, 0x10
    *(bytes<0>*)<sym> = t3239;

    // 0x1407fb501: cmp ecx, eax
    *(bytes<0>*)<sym> = t3240;

    // 0x1407fb521: add edi, eax
    *(bytes<0>*)<sym> = t3241;

    // 0x1407fb523: lea eax, [rdi*8]
    *(bytes<0>*)<sym> = t3242;

    // 0x1407fb52d: add eax, esi
    *(bytes<0>*)<sym> = t3243;

    // 0x1407fb538: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t3244;

    // 0x1407fb547: mov eax, r11d
    *(bytes<0>*)<sym> = t3245;

    // 0x1407fb55b: and eax, r14d
    *(bytes<0>*)<sym> = t3246;

    // 0x1407fb565: mov r9d, r11d
    *(bytes<0>*)<sym> = t3245;

    // 0x1407fb576: cmp dil, bl
    *(bytes<0>*)<sym> = t3247;

    // 0x1407fb57f: cmp dil, dl
    *(bytes<0>*)<sym> = t3248;

    // 0x1407fb5b0: shr edi, 5
    *(bytes<0>*)<sym> = t3249;

    // 0x1407fb5b3: shl esi, 8
    *(bytes<0>*)<sym> = t3250;

    // 0x1407fb5b6: or esi, edi
    *(bytes<0>*)<sym> = t3251;

    // 0x1407fb5b8: shl r14d, 0xb
    *(bytes<0>*)<sym> = t3252;

    // 0x1407fb5bc: or r14d, esi
    *(bytes<0>*)<sym> = t3253;

    // 0x1407fb5c2: shl esi, 8
    *(bytes<0>*)<sym> = t3254;

    // 0x1407fb5ca: and esi, eax
    *(bytes<0>*)<sym> = t3255;

    // 0x1407fb5d1: and r14d, eax
    *(bytes<0>*)<sym> = t3256;

    // 0x1407fb5d4: or r14d, esi
    *(bytes<0>*)<sym> = t3257;

    // 0x1407fb5d7: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t3258;
    *(uint8_t*)0x7fff001fedae = t3259;
    *(uint8_t*)0x7fff001fedad = t3260;
    *(uint8_t*)0x7fff001fedac = t3261;
    *(uint8_t*)0x7fff001fedab = t3262;
    *(uint8_t*)0x7fff001fedaa = t3263;
    *(uint8_t*)0x7fff001feda9 = t3264;
    *(uint64_t*)0x7fff001feda8 = v14997;

    // 0x1407fb5e3: and eax, r15d
    *(bytes<0>*)<sym> = t3265;

    // 0x1407fb5e6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t3266;
    *(uint8_t*)0x7fff001feda6 = t3267;
    *(uint8_t*)0x7fff001feda5 = t3268;
    *(uint8_t*)0x7fff001feda4 = t3269;
    *(uint8_t*)0x7fff001feda3 = t3270;
    *(uint8_t*)0x7fff001feda2 = t3271;
    *(uint8_t*)0x7fff001feda1 = t3272;
    *(uint64_t*)0x7fff001feda0 = v15018;

    // 0x1407fb5ef: and esi, eax
    *(bytes<0>*)<sym> = t3273;

    // 0x1407fb5f1: add esi, esi
    *(bytes<0>*)<sym> = t3274;

    // 0x1407fb5f5: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t3275;

    // 0x1407fb5fb: sub esi, ebx
    *(bytes<0>*)<sym> = t3276;

    // 0x1407fb600: mov dword ptr [rbp - 0x100], r10d
    *(uint8_t*)0x7fff001fed33 = t3277;
    *(uint8_t*)0x7fff001fed32 = t3278;
    *(uint8_t*)0x7fff001fed31 = t3279;
    *(uint32_t*)0x7fff001fed30 = v14654;

    // 0x1407fb60a: shr ebx, 0xb
    *(bytes<0>*)<sym> = t3280;

    // 0x1407fb60d: shl r8d, 5
    *(bytes<0>*)<sym> = t3281;

    // 0x1407fb611: and ebx, 0x1f
    *(bytes<0>*)<sym> = t3282;

    // 0x1407fb614: or ebx, r8d
    *(bytes<0>*)<sym> = t3283;

    // 0x1407fb61c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15114;

    // 0x1407fb628: and r8d, eax
    *(bytes<0>*)<sym> = t3284;

    // 0x1407fb62b: and edi, eax
    *(bytes<0>*)<sym> = t3285;

    // 0x1407fb62d: cmp edi, r8d
    *(bytes<0>*)<sym> = t3286;

    // 0x1407fb634: and esi, eax
    *(bytes<0>*)<sym> = t3287;

    // 0x1407fb636: cmp edi, esi
    *(bytes<0>*)<sym> = t3288;

    // 0x1407fb649: mov dword ptr [rax + rcx], edi
    *(uint8_t*)0x7fff001fed5b = t2539;
    *(uint8_t*)0x7fff001fed5a = t2540;
    *(uint8_t*)0x7fff001fed59 = t2541;
    *(uint32_t*)0x7fff001fed58 = v8140;

    // 0x1407fb64c: shl ebx, 0x13
    *(bytes<0>*)<sym> = t3289;

    // 0x1407fb64f: or ebx, esi
    *(bytes<0>*)<sym> = t3290;

    // 0x1407fb6fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t3291;

    // 0x1407fb710: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = v6164;
    *(uint8_t*)0x7fff001fed3e = v6165;
    *(uint8_t*)0x7fff001fed3d = v6166;
    *(uint8_t*)0x7fff001fed3c = v6167;
    *(uint8_t*)0x7fff001fed3b = v15194;
    *(uint8_t*)0x7fff001fed3a = v15195;
    *(uint8_t*)0x7fff001fed39 = v15196;
    *(uint64_t*)0x7fff001fed38 = v15418;

    // 0x1407fb72c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15437;

    // 0x1407fb76a: mov qword ptr [rdi + r8], rcx
    *(uint64_t*)0x7fff001feca0 = v15496;

    // 0x1407fb78d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t3292;
    *(uint8_t*)0x7fff001fee16 = t3293;
    *(uint8_t*)0x7fff001fee15 = t3294;
    *(uint8_t*)0x7fff001fee14 = t3295;
    *(uint8_t*)0x7fff001fee13 = t3296;
    *(uint8_t*)0x7fff001fee12 = t3297;
    *(uint8_t*)0x7fff001fee11 = t3298;
    *(uint64_t*)0x7fff001fee10 = v15537;

    // 0x1407fb7c6: mov dword ptr [rdx + r14], ebx
    *(uint8_t*)0x7fff001fed5b = t3299;
    *(uint8_t*)0x7fff001fed5a = t3300;
    *(uint8_t*)0x7fff001fed59 = t3301;
    *(uint32_t*)0x7fff001fed58 = v15208;

    // 0x1407fb7e1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t3302;
    *(uint8_t*)0x7fff001fed76 = t3303;
    *(uint8_t*)0x7fff001fed75 = t3304;
    *(uint8_t*)0x7fff001fed74 = t3305;
    *(uint8_t*)0x7fff001fed73 = t3306;
    *(uint8_t*)0x7fff001fed72 = t3307;
    *(uint8_t*)0x7fff001fed71 = t3308;
    *(uint64_t*)0x7fff001fed70 = v15632;

    // 0x1407fb85b: movzx eax, bl
    *(bytes<0>*)<sym> = t3309;
    *(bytes<0>*)<sym> = t3310;

    // 0x1407fb85e: and eax, 1
    *(bytes<0>*)<sym> = t3311;

    // 0x1407fb861: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t3312;
    *(uint8_t*)0x7fff001fee2e = t3313;
    *(uint8_t*)0x7fff001fee2d = t3314;
    *(uint8_t*)0x7fff001fee2c = t3315;
    *(uint8_t*)0x7fff001fee2b = t3316;
    *(uint8_t*)0x7fff001fee2a = t3317;
    *(uint8_t*)0x7fff001fee29 = t3318;
    *(uint64_t*)0x7fff001fee28 = v15788;

    // 0x1407fb879: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15816;

    // 0x1407fb887: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t3319;
    *(uint8_t*)0x7fff001fedce = t3320;
    *(uint8_t*)0x7fff001fedcd = t3321;
    *(uint8_t*)0x7fff001fedcc = t3322;
    *(uint8_t*)0x7fff001fedcb = t3323;
    *(uint8_t*)0x7fff001fedca = t3324;
    *(uint8_t*)0x7fff001fedc9 = t3325;
    *(uint64_t*)0x7fff001fedc8 = v15836;

    // 0x1407fb8b1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2ce3a23e5ec8f3b1;

    // 0x1407fb8fa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb381845dd23d1201;

    // 0x1407fb93a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x332df92d2a83b513;

    // 0x1407fb94d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16070;

    // 0x1407fb980: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v16141;

    // 0x1407fb9c8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16229;

    // 0x1407fb9dd: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v16258;

    // 0x1407fb9eb: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t3326;
    *(uint8_t*)0x7fff001fee06 = t3327;
    *(uint8_t*)0x7fff001fee05 = t3328;
    *(uint8_t*)0x7fff001fee04 = t3329;
    *(uint8_t*)0x7fff001fee03 = t3330;
    *(uint8_t*)0x7fff001fee02 = t3331;
    *(uint8_t*)0x7fff001fee01 = t3332;
    *(uint64_t*)0x7fff001fee00 = v15877;

    // 0x1407fbb18: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16625;

    // 0x1407fbb60: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t3333;
    *(uint8_t*)0x7fff001fed1e = t3334;
    *(uint8_t*)0x7fff001fed1d = t3335;
    *(uint8_t*)0x7fff001fed1c = t3336;
    *(uint8_t*)0x7fff001fed1b = t3337;
    *(uint8_t*)0x7fff001fed1a = t3338;
    *(uint8_t*)0x7fff001fed19 = t3339;
    *(uint64_t*)0x7fff001fed18 = v16713;

    // 0x1407fbba1: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v16660;

    // 0x1407fbbac: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t3340;
    *(uint8_t*)0x7fff001fee26 = t3341;
    *(uint8_t*)0x7fff001fee25 = t3342;
    *(uint8_t*)0x7fff001fee24 = t3343;
    *(uint8_t*)0x7fff001fee23 = t3344;
    *(uint8_t*)0x7fff001fee22 = t3345;
    *(uint8_t*)0x7fff001fee21 = t3346;
    *(uint64_t*)0x7fff001fee20 = v16840;

    // 0x1407fbbd9: and edx, ecx
    *(bytes<0>*)<sym> = t3347;

    // 0x1407fbbdb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t3348;
    *(uint8_t*)0x7fff001fee0e = t3349;
    *(uint8_t*)0x7fff001fee0d = t3350;
    *(uint8_t*)0x7fff001fee0c = t3351;
    *(uint8_t*)0x7fff001fee0b = t3352;
    *(uint8_t*)0x7fff001fee0a = t3353;
    *(uint8_t*)0x7fff001fee09 = t3354;
    *(uint64_t*)0x7fff001fee08 = v16890;

    // 0x1407fbc10: mov esi, eax
    *(bytes<0>*)<sym> = t3355;

    // 0x1407fbc73: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v16988;

    // 0x1407fbce6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t3356;
    *(uint8_t*)0x7fff001fed76 = t3357;
    *(uint8_t*)0x7fff001fed75 = t3358;
    *(uint8_t*)0x7fff001fed74 = t3359;
    *(uint8_t*)0x7fff001fed73 = t3360;
    *(uint8_t*)0x7fff001fed72 = t3361;
    *(uint8_t*)0x7fff001fed71 = t3362;
    *(uint64_t*)0x7fff001fed70 = v16910;

    // 0x1407fbd06: mov eax, r10d
    *(bytes<0>*)<sym> = t3363;

    // 0x1407fbd3b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v17294;

    // 0x1407fbdad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t3364;
    *(uint8_t*)0x7fff001fed66 = t3365;
    *(uint8_t*)0x7fff001fed65 = t3366;
    *(uint8_t*)0x7fff001fed64 = t3367;
    *(uint8_t*)0x7fff001fed63 = t3368;
    *(uint8_t*)0x7fff001fed62 = t3369;
    *(uint8_t*)0x7fff001fed61 = t3370;
    *(uint64_t*)0x7fff001fed60 = v17434;

    // 0x1407fbf3c: and ecx, eax
    *(bytes<0>*)<sym> = t3371;

    // 0x1407fbf45: and r9d, eax
    *(bytes<0>*)<sym> = t3372;

    // 0x1407fbf4c: shr edx, 0x16
    *(bytes<0>*)<sym> = t3373;

    // 0x1407fbf51: cmp dword ptr [rbp - 0x220], ecx
    *(bytes<0>*)<sym> = t3374;

    // 0x1407fbf5a: add edx, eax
    *(bytes<0>*)<sym> = t3375;

    // 0x1407fbf5c: cmp ecx, r9d
    *(bytes<0>*)<sym> = t3376;

    // 0x1407fbf64: sbb ecx, 0
    *(bytes<0>*)<sym> = t3377;

    // 0x1407fbf73: test r11d, r11d
    *(bytes<0>*)<sym> = v17855;

    // 0x1407fbf79: and edx, eax
    *(bytes<0>*)<sym> = t3378;

    // 0x1407fbf7b: cmp r11d, ecx
    *(bytes<0>*)<sym> = t3379;

    // 0x1407fbf89: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t3380;
    *(uint8_t*)0x7fff001fee46 = t3381;
    *(uint8_t*)0x7fff001fee45 = t3382;
    *(uint8_t*)0x7fff001fee44 = t3383;
    *(uint8_t*)0x7fff001fee43 = t3384;
    *(uint8_t*)0x7fff001fee42 = t3385;
    *(uint8_t*)0x7fff001fee41 = t3386;
    *(uint64_t*)0x7fff001fee40 = v17935;

    // 0x1407fbf8c: mov qword ptr [rax + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t3387;
    *(uint8_t*)0x7fff001fee4e = t3388;
    *(uint8_t*)0x7fff001fee4d = t3389;
    *(uint8_t*)0x7fff001fee4c = t3390;
    *(uint8_t*)0x7fff001fee4b = t3391;
    *(uint8_t*)0x7fff001fee4a = t3392;
    *(uint8_t*)0x7fff001fee49 = t3393;
    *(uint64_t*)0x7fff001fee48 = v17088;

    // 0x1407fbf90: mov qword ptr [rax + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t3394;
    *(uint8_t*)0x7fff001fee76 = t3395;
    *(uint8_t*)0x7fff001fee75 = t3396;
    *(uint8_t*)0x7fff001fee74 = t3397;
    *(uint8_t*)0x7fff001fee73 = t3398;
    *(uint8_t*)0x7fff001fee72 = t3399;
    *(uint8_t*)0x7fff001fee71 = t3400;
    *(uint64_t*)0x7fff001fee70 = v17166;

    // 0x1407fbf94: mov qword ptr [rax + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t3401;
    *(uint8_t*)0x7fff001fee8e = t3402;
    *(uint8_t*)0x7fff001fee8d = t3403;
    *(uint8_t*)0x7fff001fee8c = t3404;
    *(uint8_t*)0x7fff001fee8b = t3405;
    *(uint8_t*)0x7fff001fee8a = t3406;
    *(uint8_t*)0x7fff001fee89 = t3407;
    *(uint64_t*)0x7fff001fee88 = v17334;

    // 0x1407fbf9f: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t3408;
    *(uint8_t*)0x7fff001fee96 = t3409;
    *(uint8_t*)0x7fff001fee95 = t3410;
    *(uint8_t*)0x7fff001fee94 = t3411;
    *(uint8_t*)0x7fff001fee93 = t3412;
    *(uint8_t*)0x7fff001fee92 = t3413;
    *(uint8_t*)0x7fff001fee91 = t3414;
    *(uint64_t*)0x7fff001fee90 = v17981;

    // 0x1407fbfa3: mov qword ptr [rax + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t3415;
    *(uint8_t*)0x7fff001feece = t3416;
    *(uint8_t*)0x7fff001feecd = t3417;
    *(uint8_t*)0x7fff001feecc = t3418;
    *(uint8_t*)0x7fff001feecb = t3419;
    *(uint8_t*)0x7fff001feeca = t3420;
    *(uint8_t*)0x7fff001feec9 = t3421;
    *(uint64_t*)0x7fff001feec8 = v17506;

    // 0x1407fbfaa: mov qword ptr [rax + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t3422;
    *(uint8_t*)0x7fff001fef2e = t3423;
    *(uint8_t*)0x7fff001fef2d = t3424;
    *(uint8_t*)0x7fff001fef2c = t3425;
    *(uint8_t*)0x7fff001fef2b = t3426;
    *(uint8_t*)0x7fff001fef2a = t3427;
    *(uint8_t*)0x7fff001fef29 = t3428;
    *(uint64_t*)0x7fff001fef28 = v17524;

    // 0x1407fbfb1: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17587;

    // 0x1407fbfb8: mov qword ptr [rax + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t3429;
    *(uint8_t*)0x7fff001fef3e = t3430;
    *(uint8_t*)0x7fff001fef3d = t3431;
    *(uint8_t*)0x7fff001fef3c = t3432;
    *(uint8_t*)0x7fff001fef3b = t3433;
    *(uint8_t*)0x7fff001fef3a = t3434;
    *(uint8_t*)0x7fff001fef39 = t3435;
    *(uint64_t*)0x7fff001fef38 = v17689;

    // 0x1407fbfc2: sbb edx, 0
    *(bytes<0>*)<sym> = t3436;

    // 0x1407fc04f: shl edi, 0x18
    *(bytes<0>*)<sym> = t3437;

    // 0x1407fc059: and edx, 0xffffff
    *(bytes<0>*)<sym> = t3438;

    // 0x1407fc05f: or edx, edi
    *(bytes<0>*)<sym> = t3439;

    // 0x1407fc061: movzx edi, byte ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t3440;

    // 0x1407fc06c: and edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t3441;

    // 0x1407fc072: add edx, edx
    *(bytes<0>*)<sym> = t3442;

    // 0x1407fc080: cmp rdi, r8
    *(bytes<0>*)<sym> = t3443;

    // 0x1407fc087: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t3444;
    *(uint8_t*)0x7fff001fef46 = t3445;
    *(uint8_t*)0x7fff001fef45 = t3446;
    *(uint8_t*)0x7fff001fef44 = t3447;
    *(uint8_t*)0x7fff001fef43 = t3448;
    *(uint8_t*)0x7fff001fef42 = t3449;
    *(uint8_t*)0x7fff001fef41 = t3450;
    *(uint64_t*)0x7fff001fef40 = v17798;

    // 0x1407fc08e: cmp r8, rdx
    *(bytes<0>*)<sym> = t3451;

    // 0x1407fc091: sbb r9d, 0
    *(bytes<0>*)<sym> = t3452;

    // 0x1407fc0e4: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t3453;
    *(uint8_t*)0x7fff001fef66 = t3454;
    *(uint8_t*)0x7fff001fef65 = t3455;
    *(uint8_t*)0x7fff001fef64 = t3456;
    *(uint8_t*)0x7fff001fef63 = t3457;
    *(uint8_t*)0x7fff001fef62 = t3458;
    *(uint8_t*)0x7fff001fef61 = t3459;
    *(uint64_t*)0x7fff001fef60 = v18372;

    // 0x1407fc14d: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t3460;
    *(uint8_t*)0x7fff001fef9e = t3461;
    *(uint8_t*)0x7fff001fef9d = t3462;
    *(uint8_t*)0x7fff001fef9c = t3463;
    *(uint8_t*)0x7fff001fef9b = t3464;
    *(uint8_t*)0x7fff001fef9a = t3465;
    *(uint8_t*)0x7fff001fef99 = t3466;
    *(uint64_t*)0x7fff001fef98 = v18491;

    // 0x1407fc1e6: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t3467;
    *(uint8_t*)0x7fff001fefb6 = t3468;
    *(uint8_t*)0x7fff001fefb5 = t3469;
    *(uint8_t*)0x7fff001fefb4 = t3470;
    *(uint8_t*)0x7fff001fefb3 = t3471;
    *(uint8_t*)0x7fff001fefb2 = t3472;
    *(uint8_t*)0x7fff001fefb1 = t3473;
    *(uint64_t*)0x7fff001fefb0 = v18664;

    // 0x1407fc295: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t3474;
    *(uint8_t*)0x7fff001fefde = t3475;
    *(uint8_t*)0x7fff001fefdd = t3476;
    *(uint8_t*)0x7fff001fefdc = t3477;
    *(uint8_t*)0x7fff001fefdb = t3478;
    *(uint8_t*)0x7fff001fefda = t3479;
    *(uint8_t*)0x7fff001fefd9 = t3480;
    *(uint64_t*)0x7fff001fefd8 = v18863;

    // 0x1407fc2aa: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t3481;
    *(uint8_t*)0x7fff001fefe6 = t3482;
    *(uint8_t*)0x7fff001fefe5 = t3483;
    *(uint8_t*)0x7fff001fefe4 = t3484;
    *(uint8_t*)0x7fff001fefe3 = t3485;
    *(uint8_t*)0x7fff001fefe2 = t3486;
    *(uint8_t*)0x7fff001fefe1 = t3487;
    *(uint64_t*)0x7fff001fefe0 = v18884;

    // 0x14206912c: push rbp
    *(uint8_t*)0x7fff001fee37 = t3488;
    *(uint8_t*)0x7fff001fee36 = t3489;
    *(uint8_t*)0x7fff001fee35 = t3490;
    *(uint8_t*)0x7fff001fee34 = t3491;
    *(uint8_t*)0x7fff001fee33 = t3492;
    *(uint8_t*)0x7fff001fee32 = t3493;
    *(uint8_t*)0x7fff001fee31 = t3494;
    *(uint64_t*)0x7fff001fee30 = v19072;

    // 0x14206913b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t3495;
    *(uint8_t*)0x7fff001fed56 = t3496;
    *(uint8_t*)0x7fff001fed55 = t3497;
    *(uint8_t*)0x7fff001fed54 = t3498;
    *(uint8_t*)0x7fff001fed53 = t3499;
    *(uint8_t*)0x7fff001fed52 = t3500;
    *(uint8_t*)0x7fff001fed51 = t3501;
    *(uint64_t*)0x7fff001fed50 = v19099;

    // 0x142069147: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t3502;
    *(uint8_t*)0x7fff001fece6 = t3503;
    *(uint8_t*)0x7fff001fece5 = t3504;
    *(uint8_t*)0x7fff001fece4 = t3505;
    *(uint8_t*)0x7fff001fece3 = t3506;
    *(uint8_t*)0x7fff001fece2 = t3507;
    *(uint8_t*)0x7fff001fece1 = t3508;
    *(uint64_t*)0x7fff001fece0 = v19112;

    // 0x142069153: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t3509;
    *(uint8_t*)0x7fff001fecd6 = t3510;
    *(uint8_t*)0x7fff001fecd5 = t3511;
    *(uint8_t*)0x7fff001fecd4 = t3512;
    *(uint8_t*)0x7fff001fecd3 = t3513;
    *(uint8_t*)0x7fff001fecd2 = t3514;
    *(uint8_t*)0x7fff001fecd1 = t3515;
    *(uint64_t*)0x7fff001fecd0 = v19125;

    // 0x14206917c: cmp r11, rax
    *(bytes<0>*)<sym> = t3516;

    // 0x1420691de: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t3517;
    *(uint8_t*)0x7fff001fecc6 = t3518;
    *(uint8_t*)0x7fff001fecc5 = t3519;
    *(uint8_t*)0x7fff001fecc4 = t3520;
    *(uint8_t*)0x7fff001fecc3 = t3521;
    *(uint8_t*)0x7fff001fecc2 = t3522;
    *(uint8_t*)0x7fff001fecc1 = t3523;
    *(uint64_t*)0x7fff001fecc0 = v19227;

    // 0x1420691ea: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t3524;
    *(uint8_t*)0x7fff001fecce = t3525;
    *(uint8_t*)0x7fff001feccd = t3526;
    *(uint8_t*)0x7fff001feccc = t3527;
    *(uint8_t*)0x7fff001feccb = t3528;
    *(uint8_t*)0x7fff001fecca = t3529;
    *(uint8_t*)0x7fff001fecc9 = t3530;
    *(uint64_t*)0x7fff001fecc8 = v19242;

    // 0x1420691f9: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x40;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x3d;
    *(uint64_t*)0x7fff001fec60 = v19255;

    // 0x142069208: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t3531;
    *(uint8_t*)0x7fff001fecbe = t3532;
    *(uint8_t*)0x7fff001fecbd = t3533;
    *(uint8_t*)0x7fff001fecbc = t3534;
    *(uint8_t*)0x7fff001fecbb = t3535;
    *(uint8_t*)0x7fff001fecba = t3536;
    *(uint8_t*)0x7fff001fecb9 = t3537;
    *(uint64_t*)0x7fff001fecb8 = v19268;

    // 0x142069217: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v19281;

    // 0x14206921e: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t3538;

    // 0x142069226: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t3539;
    *(uint8_t*)0x7fff001fecb6 = t3540;
    *(uint8_t*)0x7fff001fecb5 = t3541;
    *(uint8_t*)0x7fff001fecb4 = t3542;
    *(uint8_t*)0x7fff001fecb3 = t3433;
    *(uint8_t*)0x7fff001fecb2 = t3434;
    *(uint8_t*)0x7fff001fecb1 = t3435;
    *(uint64_t*)0x7fff001fecb0 = v19295;

    // 0x14206923d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v19310;

    // 0x14206924c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t3543;
    *(uint8_t*)0x7fff001fed5e = t3544;
    *(uint8_t*)0x7fff001fed5d = t3545;
    *(uint8_t*)0x7fff001fed5c = t3546;
    *(uint8_t*)0x7fff001fed5b = t3547;
    *(uint8_t*)0x7fff001fed5a = t3548;
    *(uint8_t*)0x7fff001fed59 = t3549;
    *(uint64_t*)0x7fff001fed58 = v19323;

    // 0x14206925b: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t3550;
    *(uint8_t*)0x7fff001fec76 = t3551;
    *(uint8_t*)0x7fff001fec75 = t3552;
    *(uint8_t*)0x7fff001fec74 = t3553;
    *(uint8_t*)0x7fff001fec73 = t3554;
    *(uint8_t*)0x7fff001fec72 = t3555;
    *(uint8_t*)0x7fff001fec71 = t3556;
    *(uint64_t*)0x7fff001fec70 = v19336;

    // 0x14206926a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t3557;
    *(uint8_t*)0x7fff001fed6e = t3558;
    *(uint8_t*)0x7fff001fed6d = t3559;
    *(uint8_t*)0x7fff001fed6c = t3560;
    *(uint8_t*)0x7fff001fed6b = t3561;
    *(uint8_t*)0x7fff001fed6a = t3562;
    *(uint8_t*)0x7fff001fed69 = t3563;
    *(uint64_t*)0x7fff001fed68 = v19349;

    // 0x142069279: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t3564;
    *(uint8_t*)0x7fff001fec6e = t3565;
    *(uint8_t*)0x7fff001fec6d = t3566;
    *(uint8_t*)0x7fff001fec6c = t3567;
    *(uint8_t*)0x7fff001fec6b = t3568;
    *(uint8_t*)0x7fff001fec6a = t3569;
    *(uint8_t*)0x7fff001fec69 = t3570;
    *(uint64_t*)0x7fff001fec68 = v19362;

    // 0x142069280: mov qword ptr [rdx + r15], rsi
    *(uint8_t*)0x7fff001ff087 = t3571;
    *(uint8_t*)0x7fff001ff086 = t3572;
    *(uint8_t*)0x7fff001ff085 = t3573;
    *(uint8_t*)0x7fff001ff084 = t3574;
    *(uint8_t*)0x7fff001ff083 = t3575;
    *(uint8_t*)0x7fff001ff082 = t3576;
    *(uint8_t*)0x7fff001ff081 = t3577;
    *(uint64_t*)0x7fff001ff080 = v19217;

    // 0x142069300: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v19498;

    // 0x14206930f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v19515;

    // 0x14206932b: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t3578;
    *(uint8_t*)0x7fff001fec86 = t3579;
    *(uint8_t*)0x7fff001fec85 = t3580;
    *(uint8_t*)0x7fff001fec84 = t3581;
    *(uint8_t*)0x7fff001fec83 = t3582;
    *(uint8_t*)0x7fff001fec82 = t3583;
    *(uint8_t*)0x7fff001fec81 = t3584;
    *(uint64_t*)0x7fff001fec80 = v19538;

    // 0x14206933f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t3585;
    *(uint8_t*)0x7fff001fec96 = t3586;
    *(uint8_t*)0x7fff001fec95 = t3587;
    *(uint8_t*)0x7fff001fec94 = t3588;
    *(uint8_t*)0x7fff001fec93 = t3589;
    *(uint8_t*)0x7fff001fec92 = t3590;
    *(uint8_t*)0x7fff001fec91 = t3591;
    *(uint64_t*)0x7fff001fec90 = v19558;

    // 0x14206934d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t3592;
    *(uint8_t*)0x7fff001fec8e = t3593;
    *(uint8_t*)0x7fff001fec8d = t3594;
    *(uint8_t*)0x7fff001fec8c = t3595;
    *(uint8_t*)0x7fff001fec8b = t3596;
    *(uint8_t*)0x7fff001fec8a = t3597;
    *(uint8_t*)0x7fff001fec89 = t3598;
    *(uint64_t*)0x7fff001fec88 = v19579;

    // 0x14206936e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t3599;

    // 0x142069371: adc r10d, 0
    *(bytes<0>*)<sym> = t3600;

    // 0x1420693b0: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t3601;
    *(uint8_t*)0x7fff001fed8e = t3602;
    *(uint8_t*)0x7fff001fed8d = t3603;
    *(uint8_t*)0x7fff001fed8c = t3604;
    *(uint8_t*)0x7fff001fed8b = t3605;
    *(uint8_t*)0x7fff001fed8a = t3606;
    *(uint8_t*)0x7fff001fed89 = t3607;
    *(uint64_t*)0x7fff001fed88 = v19142;

    // 0x1420693c7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19161;

    // 0x1420693d9: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19746;

    // 0x1420693e3: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v19140;

    // 0x1420693e7: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t3608;
    *(uint8_t*)0x7fff001fedce = t3609;
    *(uint8_t*)0x7fff001fedcd = t3610;
    *(uint8_t*)0x7fff001fedcc = t3611;
    *(uint8_t*)0x7fff001fedcb = t3612;
    *(uint8_t*)0x7fff001fedca = t3613;
    *(uint8_t*)0x7fff001fedc9 = t3614;
    *(uint64_t*)0x7fff001fedc8 = v19642;

    // 0x1420693ee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t3615;
    *(uint8_t*)0x7fff001fedf6 = t3616;
    *(uint8_t*)0x7fff001fedf5 = t3617;
    *(uint8_t*)0x7fff001fedf4 = t3618;
    *(uint8_t*)0x7fff001fedf3 = t3619;
    *(uint8_t*)0x7fff001fedf2 = t3620;
    *(uint8_t*)0x7fff001fedf1 = t3621;
    *(uint64_t*)0x7fff001fedf0 = v19783;

    // 0x1420693fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19814;

    // 0x142069490: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19888;

    // 0x1420694b9: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x51;
    *(uint8_t*)0x7fff001fedee = 0x16;
    *(uint8_t*)0x7fff001feded = 0xa1;
    *(uint8_t*)0x7fff001fedec = 0x24;
    *(uint8_t*)0x7fff001fedeb = 0x49;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0x9c;
    *(uint64_t*)0x7fff001fede8 = v19944;

    // 0x1420694e1: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v20057;

    // 0x1420694f7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20093;

    // 0x14206953d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20173;

    // 0x142069551: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20195;

    // 0x142069555: mov eax, ebx
    *(bytes<0>*)<sym> = t3622;

    // 0x1420695cc: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t3623;
    *(uint8_t*)0x7fff001fedbe = t3624;
    *(uint8_t*)0x7fff001fedbd = t3625;
    *(uint8_t*)0x7fff001fedbc = t3626;
    *(uint8_t*)0x7fff001fedbb = t3627;
    *(uint8_t*)0x7fff001fedba = t3628;
    *(uint8_t*)0x7fff001fedb9 = t3629;
    *(uint64_t*)0x7fff001fedb8 = v20220;

    // 0x142069647: mov ecx, ebx
    *(bytes<0>*)<sym> = t3622;

    // 0x142069649: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t3630;

    // 0x14206964c: mov edx, ebx
    *(bytes<0>*)<sym> = t3622;

    // 0x14206964e: shr edx, 0xf
    *(bytes<0>*)<sym> = t3631;

    // 0x142069651: mov esi, ebx
    *(bytes<0>*)<sym> = t3622;

    // 0x142069656: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t3632;
    *(uint8_t*)0x7fff001fed86 = t3633;
    *(uint8_t*)0x7fff001fed85 = t3634;
    *(uint8_t*)0x7fff001fed84 = t3635;
    *(uint8_t*)0x7fff001fed83 = t3627;
    *(uint8_t*)0x7fff001fed82 = t3628;
    *(uint8_t*)0x7fff001fed81 = t3629;
    *(uint64_t*)0x7fff001fed80 = v19138;

    // 0x14206965d: not esi
    *(bytes<0>*)<sym> = t3636;

    // 0x142069664: and esi, ebx
    *(bytes<0>*)<sym> = t3637;

    // 0x142069666: cmp si, 1
    *(bytes<0>*)<sym> = t3638;

    // 0x14206966e: and edx, ebx
    *(bytes<0>*)<sym> = t3639;

    // 0x142069684: mov ecx, edi
    *(bytes<0>*)<sym> = t3640;

    // 0x142069686: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t3641;

    // 0x14206969e: movzx eax, al
    *(bytes<0>*)<sym> = t3642;
    *(bytes<0>*)<sym> = t3643;

    // 0x1420696a1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t3644;
    *(uint8_t*)0x7fff001fed76 = t3645;
    *(uint8_t*)0x7fff001fed75 = t3646;
    *(uint8_t*)0x7fff001fed74 = t3647;
    *(uint8_t*)0x7fff001fed73 = t3648;
    *(uint8_t*)0x7fff001fed72 = t3649;
    *(uint8_t*)0x7fff001fed71 = t3650;
    *(uint64_t*)0x7fff001fed70 = v20692;

    // 0x1420696ab: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t3651;
    *(uint8_t*)0x7fff001fed7e = t3652;
    *(uint8_t*)0x7fff001fed7d = t3653;
    *(uint8_t*)0x7fff001fed7c = t3654;
    *(uint8_t*)0x7fff001fed7b = t3655;
    *(uint8_t*)0x7fff001fed7a = t3656;
    *(uint8_t*)0x7fff001fed79 = t3657;
    *(uint64_t*)0x7fff001fed78 = v20705;

    // 0x1420696c8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v20733;

    // 0x1420696e0: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t3658;
    *(uint8_t*)0x7fff001fee0e = t3659;
    *(uint8_t*)0x7fff001fee0d = t3660;
    *(uint8_t*)0x7fff001fee0c = t3661;
    *(uint8_t*)0x7fff001fee0b = t3662;
    *(uint8_t*)0x7fff001fee0a = t3663;
    *(uint8_t*)0x7fff001fee09 = t3664;
    *(uint64_t*)0x7fff001fee08 = v20788;

    // 0x1420696f2: mov eax, esi
    *(bytes<0>*)<sym> = t3665;

    // 0x1420696f6: lea edx, [rax + 2]
    *(bytes<0>*)<sym> = t3666;

    // 0x1420696fb: cmp al, 0x1f
    *(bytes<0>*)<sym> = t3667;

    // 0x142069700: cmp al, dl
    *(bytes<0>*)<sym> = t3668;

    // 0x14206970a: mov edx, edi
    *(bytes<0>*)<sym> = t3669;

    // 0x14206970f: shr edx, cl
    *(bytes<0>*)<sym> = t3670;

    // 0x142069713: and edi, r11d
    *(bytes<0>*)<sym> = t3671;

    // 0x142069716: lea eax, [rdx + r11]
    *(bytes<0>*)<sym> = t3672;

    // 0x142069720: sub eax, edi
    *(bytes<0>*)<sym> = t3673;

    // 0x142069722: sub eax, edi
    *(bytes<0>*)<sym> = t3674;

    // 0x14206972c: and r8d, ecx
    *(bytes<0>*)<sym> = t3675;

    // 0x14206972f: and r11d, ecx
    *(bytes<0>*)<sym> = t3676;

    // 0x142069732: and eax, ecx
    *(bytes<0>*)<sym> = t3677;

    // 0x142069739: mov r9d, r10d
    *(bytes<0>*)<sym> = t3678;

    // 0x14206973f: shr r9d, 0xf
    *(bytes<0>*)<sym> = t3679;

    // 0x142069745: shr ecx, 0xf
    *(bytes<0>*)<sym> = t3680;

    // 0x14206974b: and r10d, ebx
    *(bytes<0>*)<sym> = t3681;

    // 0x14206974e: add ecx, r9d
    *(bytes<0>*)<sym> = t3682;

    // 0x142069751: shr edi, 0xe
    *(bytes<0>*)<sym> = t3683;

    // 0x142069756: cmp r8w, r11w
    *(bytes<0>*)<sym> = t3684;

    // 0x142069760: cmp ax, r11w
    *(bytes<0>*)<sym> = t3685;

    // 0x14206976b: shr edx, 0x1d
    *(bytes<0>*)<sym> = t3686;

    // 0x142069771: add ecx, ebx
    *(bytes<0>*)<sym> = t3687;

    // 0x14206977b: and r14d, esi
    *(bytes<0>*)<sym> = t3688;

    // 0x14206977e: sub ecx, edi
    *(bytes<0>*)<sym> = t3689;

    // 0x142069780: sub ecx, r8d
    *(bytes<0>*)<sym> = t3690;

    // 0x142069786: and r15d, esi
    *(bytes<0>*)<sym> = t3691;

    // 0x142069789: shl ecx, 0xf
    *(bytes<0>*)<sym> = t3692;

    // 0x14206978c: or eax, ecx
    *(bytes<0>*)<sym> = t3693;

    // 0x14206978e: mov esi, r13d
    *(bytes<0>*)<sym> = t3694;

    // 0x142069791: shr esi, 0x1e
    *(bytes<0>*)<sym> = t3695;

    // 0x142069794: shr r11d, 0x1e
    *(bytes<0>*)<sym> = t3696;

    // 0x142069798: cmp r10w, r14w
    *(bytes<0>*)<sym> = t3697;

    // 0x1420697a0: add r9d, ebx
    *(bytes<0>*)<sym> = t3698;

    // 0x1420697a3: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t3699;

    // 0x1420697b4: cmp r15w, r14w
    *(bytes<0>*)<sym> = t3700;

    // 0x1420697bc: add edi, r8d
    *(bytes<0>*)<sym> = t3701;

    // 0x1420697bf: neg edi
    *(bytes<0>*)<sym> = t3702;

    // 0x1420697c1: test edi, 0x7fff
    *(bytes<0>*)<sym> = t3703;

    // 0x1420697dd: movzx edx, r11b
    *(bytes<0>*)<sym> = t3704;
    *(bytes<0>*)<sym> = t3705;

    // 0x1420697e1: shl edx, 0x1e
    *(bytes<0>*)<sym> = t3706;

    // 0x1420697e9: and ecx, esi
    *(bytes<0>*)<sym> = t3707;

    // 0x1420697eb: or ecx, edx
    *(bytes<0>*)<sym> = t3708;

    // 0x1420697ed: shr ecx, 0x13
    *(bytes<0>*)<sym> = t3709;

    // 0x142069803: and eax, ecx
    *(bytes<0>*)<sym> = t3710;

    // 0x142069805: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v19062;

    // 0x142069816: mov esi, r12d
    *(bytes<0>*)<sym> = t3711;

    // 0x14206981e: and esi, eax
    *(bytes<0>*)<sym> = t3712;

    // 0x142069825: add ecx, r12d
    *(bytes<0>*)<sym> = t3713;

    // 0x14206982a: and ebx, eax
    *(bytes<0>*)<sym> = t3714;

    // 0x142069834: shl edi, 0xd
    *(bytes<0>*)<sym> = t3715;

    // 0x142069837: movzx edx, cx
    *(bytes<0>*)<sym> = t3716;
    *(bytes<0>*)<sym> = t3717;

    // 0x14206983a: and ecx, edi
    *(bytes<0>*)<sym> = t3718;

    // 0x14206983c: shr edx, 1
    *(bytes<0>*)<sym> = t3719;

    // 0x142069846: and r9d, eax
    *(bytes<0>*)<sym> = t3720;

    // 0x14206984c: shr r8d, 0xe
    *(bytes<0>*)<sym> = t3721;

    // 0x142069850: mov r14d, r12d
    *(bytes<0>*)<sym> = t3711;

    // 0x142069853: shr r14d, 0xf
    *(bytes<0>*)<sym> = t3722;

    // 0x14206985a: and r15d, r11d
    *(bytes<0>*)<sym> = t3723;

    // 0x14206985d: cmp bx, si
    *(bytes<0>*)<sym> = t3724;

    // 0x142069868: shl r13d, 0xd
    *(bytes<0>*)<sym> = t3725;

    // 0x14206986f: or r10d, r9d
    *(bytes<0>*)<sym> = t3726;

    // 0x142069872: shl edx, 0xe
    *(bytes<0>*)<sym> = t3727;

    // 0x142069875: and edi, 0x2000
    *(bytes<0>*)<sym> = t3728;

    // 0x14206987b: or edi, edx
    *(bytes<0>*)<sym> = t3729;

    // 0x142069882: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t3730;

    // 0x142069888: and ebx, r11d
    *(bytes<0>*)<sym> = t3731;

    // 0x14206988e: and r9d, 0x6000
    *(bytes<0>*)<sym> = t3732;

    // 0x142069895: lea eax, [r12 + rdi]
    *(bytes<0>*)<sym> = t3733;

    // 0x142069899: add eax, 0x3405
    *(bytes<0>*)<sym> = t3734;

    // 0x14206989e: and eax, r11d
    *(bytes<0>*)<sym> = t3735;

    // 0x1420698a3: cmp r9w, ax
    *(bytes<0>*)<sym> = t3736;

    // 0x1420698a7: lea ecx, [r12 + rcx*2]
    *(bytes<0>*)<sym> = t3737;

    // 0x1420698b5: add ecx, r9d
    *(bytes<0>*)<sym> = t3738;

    // 0x1420698b8: add ecx, edi
    *(bytes<0>*)<sym> = t3739;

    // 0x1420698ba: lea r9d, [rsi + r14]
    *(bytes<0>*)<sym> = t3740;

    // 0x1420698c6: and r11d, edi
    *(bytes<0>*)<sym> = t3741;

    // 0x1420698c9: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = t3742;
    *(uint8_t*)0x7fff001fedfa = t3743;
    *(uint8_t*)0x7fff001fedf9 = t3744;
    *(uint32_t*)0x7fff001fedf8 = v21604;

    // 0x1420698d0: and r11d, edi
    *(bytes<0>*)<sym> = t3745;

    // 0x1420698d3: mov dword ptr [rbp - 0x30], r11d
    *(uint8_t*)0x7fff001fee03 = t3746;
    *(uint8_t*)0x7fff001fee02 = t3747;
    *(uint8_t*)0x7fff001fee01 = t3748;
    *(uint32_t*)0x7fff001fee00 = v21621;

    // 0x1420698d9: cmp r11w, ax
    *(bytes<0>*)<sym> = t3749;

    // 0x1420698e6: and edx, eax
    *(bytes<0>*)<sym> = t3750;

    // 0x1420698eb: shr r11d, 1
    *(bytes<0>*)<sym> = t3751;

    // 0x1420698ee: cmp r10w, r13w
    *(bytes<0>*)<sym> = t3752;

    // 0x1420698fa: cmp bx, r15w
    *(bytes<0>*)<sym> = t3753;

    // 0x142069902: lea eax, [r8 + r14*2]
    *(bytes<0>*)<sym> = t3754;

    // 0x142069906: add eax, 0x1824
    *(bytes<0>*)<sym> = t3755;

    // 0x14206990b: mov r8d, edx
    *(bytes<0>*)<sym> = t3756;

    // 0x14206990e: shl r8d, 0xd
    *(bytes<0>*)<sym> = t3757;

    // 0x142069912: or r8d, r11d
    *(bytes<0>*)<sym> = t3758;

    // 0x142069915: mov r11d, edx
    *(bytes<0>*)<sym> = t3756;

    // 0x142069918: shl r11d, 0xe
    *(bytes<0>*)<sym> = t3759;

    // 0x14206991c: or r11d, r10d
    *(bytes<0>*)<sym> = t3760;

    // 0x14206991f: and r11d, eax
    *(bytes<0>*)<sym> = t3761;

    // 0x142069925: add r8d, r9d
    *(bytes<0>*)<sym> = t3762;

    // 0x142069928: shr ebx, 0xe
    *(bytes<0>*)<sym> = t3763;

    // 0x14206992b: lea eax, [r12 + r12]
    *(bytes<0>*)<sym> = t3764;

    // 0x142069934: mov r13d, edx
    *(bytes<0>*)<sym> = t3756;

    // 0x142069937: shr edx, 1
    *(bytes<0>*)<sym> = t3765;

    // 0x142069940: and r10d, ebx
    *(bytes<0>*)<sym> = t3766;

    // 0x142069943: add r11d, edi
    *(bytes<0>*)<sym> = t3767;

    // 0x142069949: sub eax, r11d
    *(bytes<0>*)<sym> = t3768;

    // 0x14206994c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t3769;
    *(uint8_t*)0x7fff001fee16 = t3770;
    *(uint8_t*)0x7fff001fee15 = t3771;
    *(uint8_t*)0x7fff001fee14 = t3772;
    *(uint8_t*)0x7fff001fee13 = t3773;
    *(uint8_t*)0x7fff001fee12 = t3774;
    *(uint8_t*)0x7fff001fee11 = t3775;
    *(uint64_t*)0x7fff001fee10 = v21847;

    // 0x142069950: neg r11d
    *(bytes<0>*)<sym> = t3776;

    // 0x142069959: add eax, r14d
    *(bytes<0>*)<sym> = t3777;

    // 0x14206995c: and eax, ebx
    *(bytes<0>*)<sym> = t3778;

    // 0x142069966: shr ebx, 2
    *(bytes<0>*)<sym> = t3779;

    // 0x142069969: shr r13d, 2
    *(bytes<0>*)<sym> = t3780;

    // 0x142069973: cmp dword ptr [rbp - 0x38], r9d
    *(bytes<0>*)<sym> = t3781;

    // 0x14206997e: add r8d, r14d
    *(bytes<0>*)<sym> = t3782;

    // 0x142069981: and r8d, r15d
    *(bytes<0>*)<sym> = t3783;

    // 0x142069984: cmp r10w, r8w
    *(bytes<0>*)<sym> = t3784;

    // 0x14206998f: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t3785;

    // 0x14206999d: cmp ax, r8w
    *(bytes<0>*)<sym> = t3786;

    // 0x1420699b2: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t3787;
    *(uint8_t*)0x7fff001fedfe = t3788;
    *(uint8_t*)0x7fff001fedfd = t3789;
    *(uint8_t*)0x7fff001fedfc = t3790;
    *(uint8_t*)0x7fff001fedfb = t3791;
    *(uint8_t*)0x7fff001fedfa = t3792;
    *(uint8_t*)0x7fff001fedf9 = t3793;
    *(uint64_t*)0x7fff001fedf8 = v22024;

    // 0x1420699b6: lea eax, [r13 + 3]
    *(bytes<0>*)<sym> = t3794;

    // 0x1420699ba: movzx edx, al
    *(bytes<0>*)<sym> = t3795;
    *(bytes<0>*)<sym> = t3796;

    // 0x1420699bf: shl edi, 0xd
    *(bytes<0>*)<sym> = t3797;

    // 0x1420699c2: or edi, ebx
    *(bytes<0>*)<sym> = t3798;

    // 0x1420699c6: and eax, ecx
    *(bytes<0>*)<sym> = t3799;

    // 0x1420699ca: add edi, ecx
    *(bytes<0>*)<sym> = t3800;

    // 0x1420699cc: add eax, eax
    *(bytes<0>*)<sym> = t3801;

    // 0x1420699d1: sub r9d, eax
    *(bytes<0>*)<sym> = t3802;

    // 0x1420699d7: shr eax, 0xe
    *(bytes<0>*)<sym> = t3803;

    // 0x1420699dc: movzx ecx, dl
    *(bytes<0>*)<sym> = t3804;
    *(bytes<0>*)<sym> = t3805;

    // 0x1420699df: and ecx, eax
    *(bytes<0>*)<sym> = t3806;

    // 0x1420699e4: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t3807;
    *(uint8_t*)0x7fff001feda2 = t3808;
    *(uint8_t*)0x7fff001feda1 = t3809;
    *(uint32_t*)0x7fff001feda0 = v22130;

    // 0x1420699ef: and ebx, eax
    *(bytes<0>*)<sym> = t3810;

    // 0x1420699f4: and r14d, eax
    *(bytes<0>*)<sym> = t3811;

    // 0x1420699fa: and edx, 0x7f
    *(bytes<0>*)<sym> = t3812;

    // 0x1420699fd: shl edx, 5
    *(bytes<0>*)<sym> = t3813;

    // 0x142069a03: shl r8d, 5
    *(bytes<0>*)<sym> = t3814;

    // 0x142069a0c: and r8d, ecx
    *(bytes<0>*)<sym> = t3815;

    // 0x142069a0f: or r8d, edx
    *(bytes<0>*)<sym> = t3816;

    // 0x142069a15: and r10d, r9d
    *(bytes<0>*)<sym> = t3817;

    // 0x142069a18: add r10d, r10d
    *(bytes<0>*)<sym> = t3818;

    // 0x142069a1e: shr ecx, 9
    *(bytes<0>*)<sym> = t3819;

    // 0x142069a21: and ecx, 0x1f
    *(bytes<0>*)<sym> = t3820;

    // 0x142069a27: shr r11d, 0xe
    *(bytes<0>*)<sym> = t3821;

    // 0x142069a2b: and edi, eax
    *(bytes<0>*)<sym> = t3822;

    // 0x142069a30: cmp bx, di
    *(bytes<0>*)<sym> = t3823;

    // 0x142069a3a: cmp r14w, di
    *(bytes<0>*)<sym> = t3824;

    // 0x142069a46: add esi, r15d
    *(bytes<0>*)<sym> = t3825;

    // 0x142069a4b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t3826;
    *(uint8_t*)0x7fff001fee16 = t3827;
    *(uint8_t*)0x7fff001fee15 = t3828;
    *(uint8_t*)0x7fff001fee14 = t3829;
    *(uint8_t*)0x7fff001fee13 = t3830;
    *(uint8_t*)0x7fff001fee12 = t3831;
    *(uint8_t*)0x7fff001fee11 = t3832;
    *(uint64_t*)0x7fff001fee10 = v22305;

    // 0x142069a4f: sub ebx, r13d
    *(bytes<0>*)<sym> = t3833;

    // 0x142069a52: sub ebx, r12d
    *(bytes<0>*)<sym> = t3834;

    // 0x142069a5a: lea r13d, [rbx + rdi]
    *(bytes<0>*)<sym> = t3835;

    // 0x142069a61: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t3836;
    *(uint8_t*)0x7fff001fee06 = t3837;
    *(uint8_t*)0x7fff001fee05 = t3838;
    *(uint8_t*)0x7fff001fee04 = t3839;
    *(uint8_t*)0x7fff001fee03 = t3840;
    *(uint8_t*)0x7fff001fee02 = t3841;
    *(uint8_t*)0x7fff001fee01 = t3842;
    *(uint64_t*)0x7fff001fee00 = v22336;

    // 0x142069a68: shl ebx, 6
    *(bytes<0>*)<sym> = t3843;

    // 0x142069a70: and ebx, edi
    *(bytes<0>*)<sym> = t3844;

    // 0x142069a77: and esi, edi
    *(bytes<0>*)<sym> = t3845;

    // 0x142069a79: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t3846;
    *(uint8_t*)0x7fff001fedaa = t3847;
    *(uint8_t*)0x7fff001feda9 = t3848;
    *(uint32_t*)0x7fff001feda8 = v22384;

    // 0x142069a82: and esi, edi
    *(bytes<0>*)<sym> = t3849;

    // 0x142069a84: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = t3850;
    *(uint8_t*)0x7fff001fedb2 = t3851;
    *(uint8_t*)0x7fff001fedb1 = t3852;
    *(uint32_t*)0x7fff001fedb0 = v22401;

    // 0x142069a87: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t3853;

    // 0x142069a8b: add eax, 0x1824
    *(bytes<0>*)<sym> = t3854;

    // 0x142069a90: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t3855;
    *(uint8_t*)0x7fff001fed9a = t3856;
    *(uint8_t*)0x7fff001fed99 = t3857;
    *(uint32_t*)0x7fff001fed98 = v22419;

    // 0x142069a96: and eax, 0x7f
    *(bytes<0>*)<sym> = t3858;

    // 0x142069a99: shl eax, 5
    *(bytes<0>*)<sym> = t3859;

    // 0x142069a9c: or ebx, eax
    *(bytes<0>*)<sym> = t3860;

    // 0x142069a9e: or ecx, ebx
    *(bytes<0>*)<sym> = t3861;

    // 0x142069aa0: cmp r8w, dx
    *(bytes<0>*)<sym> = t3862;

    // 0x142069aa8: mov edi, ecx
    *(bytes<0>*)<sym> = t3863;

    // 0x142069aaa: shl ecx, 0xe
    *(bytes<0>*)<sym> = t3864;

    // 0x142069aad: or ecx, r8d
    *(bytes<0>*)<sym> = t3865;

    // 0x142069ab0: add ecx, r9d
    *(bytes<0>*)<sym> = t3866;

    // 0x142069ab5: sub edx, r10d
    *(bytes<0>*)<sym> = t3867;

    // 0x142069ab8: and edi, 0x3fff
    *(bytes<0>*)<sym> = t3868;

    // 0x142069ac3: and edx, esi
    *(bytes<0>*)<sym> = t3869;

    // 0x142069ac5: and ecx, esi
    *(bytes<0>*)<sym> = t3870;

    // 0x142069aca: cmp r14w, cx
    *(bytes<0>*)<sym> = t3871;

    // 0x142069ad5: cmp dx, cx
    *(bytes<0>*)<sym> = t3872;

    // 0x142069ade: shr ecx, 1
    *(bytes<0>*)<sym> = t3873;

    // 0x142069ae0: shr r13d, 8
    *(bytes<0>*)<sym> = t3874;

    // 0x142069ae4: and r13d, 0x1f
    *(bytes<0>*)<sym> = t3875;

    // 0x142069aea: cmp ax, bx
    *(bytes<0>*)<sym> = t3876;

    // 0x142069af1: cmp di, bx
    *(bytes<0>*)<sym> = t3877;

    // 0x142069aff: shr eax, 0xd
    *(bytes<0>*)<sym> = t3878;

    // 0x142069b07: cmp dword ptr [rbp - 0x88], ebx
    *(bytes<0>*)<sym> = t3879;

    // 0x142069b1a: add r10d, r11d
    *(bytes<0>*)<sym> = t3880;

    // 0x142069b29: and r10d, ebx
    *(bytes<0>*)<sym> = t3881;

    // 0x142069b2c: cmp r14w, r10w
    *(bytes<0>*)<sym> = t3882;

    // 0x142069b36: mov r11d, r12d
    *(bytes<0>*)<sym> = t3883;

    // 0x142069b52: lea ebx, [r12*4]
    *(bytes<0>*)<sym> = t3884;

    // 0x142069b5c: movzx eax, al
    *(bytes<0>*)<sym> = t3885;
    *(bytes<0>*)<sym> = t3886;

    // 0x142069b5f: and eax, 0xf
    *(bytes<0>*)<sym> = t3887;

    // 0x142069b62: shl eax, 5
    *(bytes<0>*)<sym> = t3888;

    // 0x142069b65: add eax, esi
    *(bytes<0>*)<sym> = t3889;

    // 0x142069b6a: shl r10d, 0xd
    *(bytes<0>*)<sym> = t3890;

    // 0x142069b6e: or r10d, ecx
    *(bytes<0>*)<sym> = t3891;

    // 0x142069b73: shl ecx, 0xe
    *(bytes<0>*)<sym> = t3892;

    // 0x142069b76: or ecx, edi
    *(bytes<0>*)<sym> = t3893;

    // 0x142069b78: and ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t3894;

    // 0x142069b81: shr esi, 0xe
    *(bytes<0>*)<sym> = t3895;

    // 0x142069b84: lea edi, [r12 + r12]
    *(bytes<0>*)<sym> = t3896;

    // 0x142069b8d: shr eax, 1
    *(bytes<0>*)<sym> = t3897;

    // 0x142069b96: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t3898;

    // 0x142069b9a: add edi, 0xc12
    *(bytes<0>*)<sym> = t3899;

    // 0x142069ba0: add edi, r10d
    *(bytes<0>*)<sym> = t3900;

    // 0x142069ba5: sub esi, r9d
    *(bytes<0>*)<sym> = t3901;

    // 0x142069ba8: sub esi, ecx
    *(bytes<0>*)<sym> = t3902;

    // 0x142069bb3: and r11d, r14d
    *(bytes<0>*)<sym> = t3903;

    // 0x142069bb6: shl esi, 0xf
    *(bytes<0>*)<sym> = t3904;

    // 0x142069bb9: or edx, esi
    *(bytes<0>*)<sym> = t3905;

    // 0x142069bbe: add r10d, r8d
    *(bytes<0>*)<sym> = t3906;

    // 0x142069bc1: test r10d, 0x7fff
    *(bytes<0>*)<sym> = t3907;

    // 0x142069bcf: and edi, r14d
    *(bytes<0>*)<sym> = t3908;

    // 0x142069bd2: cmp r13w, di
    *(bytes<0>*)<sym> = t3909;

    // 0x142069bdd: add ecx, r9d
    *(bytes<0>*)<sym> = t3910;

    // 0x142069be0: neg ecx
    *(bytes<0>*)<sym> = t3911;

    // 0x142069be2: test ecx, 0x7fff
    *(bytes<0>*)<sym> = t3912;

    // 0x142069bee: cmp r11w, di
    *(bytes<0>*)<sym> = t3913;

    // 0x142069c02: and esi, eax
    *(bytes<0>*)<sym> = t3914;

    // 0x142069c09: movzx eax, bl
    *(bytes<0>*)<sym> = t3915;
    *(bytes<0>*)<sym> = t3916;

    // 0x142069c0c: shl eax, 0x1e
    *(bytes<0>*)<sym> = t3917;

    // 0x142069c0f: or esi, eax
    *(bytes<0>*)<sym> = t3918;

    // 0x142069c16: and edx, eax
    *(bytes<0>*)<sym> = t3919;

    // 0x142069c18: shr esi, 0x13
    *(bytes<0>*)<sym> = t3920;

    // 0x142069c1b: imul eax, esi, 0xf9880000
    *(bytes<0>*)<sym> = t3921;

    // 0x142069c21: imul esi, edx, 0x4280bf31
    *(bytes<0>*)<sym> = t3922;

    // 0x142069c27: add esi, eax
    *(bytes<0>*)<sym> = t3923;

    // 0x142069c2b: shr edi, 0xf
    *(bytes<0>*)<sym> = t3924;

    // 0x142069c33: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t3925;

    // 0x142069c38: and ecx, r14d
    *(bytes<0>*)<sym> = t3926;

    // 0x142069c3d: cmp ecx, edx
    *(bytes<0>*)<sym> = t3927;

    // 0x142069c42: add edi, ebx
    *(bytes<0>*)<sym> = t3928;

    // 0x142069c4a: lea edx, [rdi + r8]
    *(bytes<0>*)<sym> = t3929;

    // 0x142069c51: and r9d, r14d
    *(bytes<0>*)<sym> = t3930;

    // 0x142069c57: shr r10d, 9
    *(bytes<0>*)<sym> = t3931;

    // 0x142069c5b: shr esi, 0x1e
    *(bytes<0>*)<sym> = t3932;

    // 0x142069c5e: test edi, 0x7fff
    *(bytes<0>*)<sym> = t3933;

    // 0x142069c6b: cmp r9d, r8d
    *(bytes<0>*)<sym> = t3934;

    // 0x142069c85: shl esi, 7
    *(bytes<0>*)<sym> = t3935;

    // 0x142069c88: and esi, 0xff00
    *(bytes<0>*)<sym> = t3936;

    // 0x142069c8e: movzx edi, r10b
    *(bytes<0>*)<sym> = t3937;
    *(bytes<0>*)<sym> = t3938;

    // 0x142069c92: or edi, esi
    *(bytes<0>*)<sym> = t3939;

    // 0x142069c94: shl ecx, 8
    *(bytes<0>*)<sym> = t3940;

    // 0x142069c97: and ecx, 0x7f0000
    *(bytes<0>*)<sym> = t3941;

    // 0x142069c9d: or ecx, edi
    *(bytes<0>*)<sym> = t3942;

    // 0x142069c9f: shl edx, 0x17
    *(bytes<0>*)<sym> = t3943;

    // 0x142069ca2: or edx, ecx
    *(bytes<0>*)<sym> = t3944;

    // 0x142069ca4: shl eax, 0x18
    *(bytes<0>*)<sym> = t3945;

    // 0x142069ca7: and edx, 0xffffff
    *(bytes<0>*)<sym> = t3946;

    // 0x142069cad: or edx, eax
    *(bytes<0>*)<sym> = t3947;

    // 0x142069cd7: cmp rcx, rax
    *(bytes<0>*)<sym> = v23419;

    // 0x142069cda: adc esi, 0
    *(bytes<0>*)<sym> = t3948;

    // 0x142069cf2: mov dword ptr [r13 + rax], edx
    *(uint8_t*)0x7fff001fed43 = t3949;
    *(uint8_t*)0x7fff001fed42 = t3950;
    *(uint8_t*)0x7fff001fed41 = t3951;
    *(uint32_t*)0x7fff001fed40 = v23388;

    // 0x142069d20: lea ecx, [rcx*8]
    *(bytes<0>*)<sym> = t3952;

    // 0x142069d27: shr edx, cl
    *(bytes<0>*)<sym> = t3953;

    // 0x142069d64: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142069d6d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142069d7e: mov r8d, dword ptr [r13 + rax]
    *(bytes<0>*)<sym> = t3954;

    // 0x142069d8c: and esi, r9d
    *(bytes<0>*)<sym> = t3955;

    // 0x142069d9e: and edi, r9d
    *(bytes<0>*)<sym> = t3955;

    // 0x142069da6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23717;

    // 0x142069dac: and ecx, r9d
    *(bytes<0>*)<sym> = t3955;

    // 0x142069db2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t3956;
    *(uint8_t*)0x7fff001fee06 = t3957;
    *(uint8_t*)0x7fff001fee05 = t3958;
    *(uint8_t*)0x7fff001fee04 = t3959;
    *(uint8_t*)0x7fff001fee03 = v23471;
    *(uint8_t*)0x7fff001fee02 = v23472;
    *(uint8_t*)0x7fff001fee01 = v23473;
    *(uint64_t*)0x7fff001fee00 = v23675;

    // 0x142069db6: shr edx, 0xf
    *(bytes<0>*)<sym> = t3960;

    // 0x142069dbb: and ebx, r9d
    *(bytes<0>*)<sym> = t3961;

    // 0x142069dbe: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142069dc5: mov esi, edx
    *(bytes<0>*)<sym> = t3962;

    // 0x142069dc7: and esi, r9d
    *(bytes<0>*)<sym> = t3963;

    // 0x142069dd0: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142069dd7: mov edi, edx
    *(bytes<0>*)<sym> = t3964;

    // 0x142069dd9: shl edx, 0xf
    *(bytes<0>*)<sym> = t3965;

    // 0x142069ddc: or edx, ecx
    *(bytes<0>*)<sym> = t3966;

    // 0x142069dde: and edi, r12d
    *(bytes<0>*)<sym> = t3967;

    // 0x142069de4: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t3968;

    // 0x142069de7: cmp si, bx
    *(bytes<0>*)<sym> = t3969;

    // 0x142069ded: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142069df3: movzx esi, cl
    *(bytes<0>*)<sym> = t3970;
    *(bytes<0>*)<sym> = t3971;

    // 0x142069df6: shl esi, 0x1e
    *(bytes<0>*)<sym> = t3972;

    // 0x142069dfe: and edx, ecx
    *(bytes<0>*)<sym> = t3973;

    // 0x142069e00: or edx, esi
    *(bytes<0>*)<sym> = t3974;

    // 0x142069e02: mov dword ptr [r13 + rax], edx
    *(uint8_t*)0x7fff001fed43 = t3975;
    *(uint8_t*)0x7fff001fed42 = t3976;
    *(uint8_t*)0x7fff001fed41 = t3977;
    *(uint32_t*)0x7fff001fed40 = v23919;

    // 0x142069e5e: lea edi, [rdx + 1]
    *(bytes<0>*)<sym> = t3978;

    // 0x142069e63: and ebx, r12d
    *(bytes<0>*)<sym> = t3979;

    // 0x142069e69: shr r10d, 0xf
    *(bytes<0>*)<sym> = t3980;

    // 0x142069e6d: cmp bx, 1
    *(bytes<0>*)<sym> = t3981;

    // 0x142069e76: or edi, r10d
    *(bytes<0>*)<sym> = t3982;

    // 0x142069e79: shl r10d, 0xf
    *(bytes<0>*)<sym> = t3983;

    // 0x142069e7d: or r10d, ebx
    *(bytes<0>*)<sym> = t3984;

    // 0x142069e80: and edi, r12d
    *(bytes<0>*)<sym> = t3985;

    // 0x142069e83: shr edx, 0x1e
    *(bytes<0>*)<sym> = t3986;

    // 0x142069e86: cmp di, 1
    *(bytes<0>*)<sym> = t3987;

    // 0x142069e8d: and r10d, ecx
    *(bytes<0>*)<sym> = t3988;

    // 0x142069e90: movzx ecx, dl
    *(bytes<0>*)<sym> = t3989;
    *(bytes<0>*)<sym> = t3990;

    // 0x142069e93: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t3991;

    // 0x142069e96: or r10d, ecx
    *(bytes<0>*)<sym> = t3992;

    // 0x142069e9c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t3993;
    *(uint8_t*)0x7fff001fee16 = t3994;
    *(uint8_t*)0x7fff001fee15 = t3995;
    *(uint8_t*)0x7fff001fee14 = t3996;
    *(uint8_t*)0x7fff001fee13 = t3997;
    *(uint8_t*)0x7fff001fee12 = t3998;
    *(uint8_t*)0x7fff001fee11 = t3999;
    *(uint64_t*)0x7fff001fee10 = v24139;

    // 0x142069f0d: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t4000;
    *(uint8_t*)0x7fff001fed26 = t4001;
    *(uint8_t*)0x7fff001fed25 = t4002;
    *(uint8_t*)0x7fff001fed24 = t4003;
    *(uint8_t*)0x7fff001fed23 = t4004;
    *(uint8_t*)0x7fff001fed22 = t4005;
    *(uint8_t*)0x7fff001fed21 = t4006;
    *(uint64_t*)0x7fff001fed20 = v24268;

    // 0x14206a02f: mov dword ptr [rsi + rax], r13d
    *(uint8_t*)0x7fff001fed43 = t3997;
    *(uint8_t*)0x7fff001fed42 = t3998;
    *(uint8_t*)0x7fff001fed41 = t3999;
    *(uint32_t*)0x7fff001fed40 = v24138;

    // 0x14206a047: cmp r11, rax
    *(bytes<0>*)<sym> = t4007;

    // 0x14206a056: and eax, ebx
    *(bytes<0>*)<sym> = t4008;

    // 0x14206a0ca: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14206a10a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14206a123: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v24663;

    // 0x14206a155: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206a15f: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14206a18e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v25004;
```

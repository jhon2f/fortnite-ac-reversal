# Devirtualized pseudocode — chain bdll_1803e2d17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2d17` |
| seed | `0x6c59ba5f35ace041` |
| insns_emulated | `4000` |
| expected_insns | `699` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4fc99ef1a99dc973` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2005 |
| raw mem_writes | 6092 |
| stmts after lifting | 4681 |
| constant-only writes before fold | 2328 |
| constant-only writes after fold  | 2328 |
| byte-stores coalesced | 258 |
| stmts killed by DCE | 1733 |
| CSE duplicate RHS avoided | 100 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.43 |

## Final register state (meta.final_regs)

```
   rax = 0x605fef6331ca4b10
   rcx = 0x415a8340085fbdde
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x4fc99ef1a99dc975
```

## CSE common sub-expressions

```
    t1 = (v2971 ^ v2969)
    t2 = (v2973 * v2969)
    t3 = (v2984 >> 0x3c)
    t4 = (v2993 >> 0x20)
    t5 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
    t6 = (v3002 ^ v2980)
    t7 = (v3021 * v2969)
    t8 = (v3034 ^ v3032)
    t9 = (v3036 * v3032)
   t10 = (v3047 >> 0x3c)
   t11 = (v3056 >> 0x20)
   t12 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t13 = (v3065 ^ v3043)
   t14 = (v3072 * v3032)
   t15 = (v3028 ^ v3079)
   t16 = (v3092 ^ v3090)
   t17 = (v3094 * v3090)
   t18 = (v3105 >> 0x3c)
   t19 = (v3114 >> 0x20)
   t20 = (v3116 >> (zext<64>(extract<7:0>(v3107)) & 0x3f))
   t21 = (v3130 + v3083)
   t22 = (v3123 ^ v3101)
   t23 = (v3140 * v3090)
   t24 = (v3147 ^ v3079)
   t25 = (v3160 ^ v3158)
   t26 = (v3173 * v3158)
   t27 = (v3184 >> 0x3c)
   t28 = (v3193 >> 0x20)
   t29 = (v3195 >> (zext<64>(extract<7:0>(v3186)) & 0x3f))
   t30 = (v3209 ^ v3151)
   t31 = (v3202 ^ v3180)
   t32 = (v3218 * v3158)
   t33 = (v3225 ^ v3079)
   t34 = (v3236 ^ v3229)
   t35 = (v3238 | v3211)
   t36 = concat(0x0, ((v3272 == 1) ? 0x1 : 0x0))
   t37 = (v3278 ^ v3276)
   t38 = (v3280 * v3276)
   t39 = (v3291 >> 0x3c)
   t40 = (v3300 >> 0x20)
   t41 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
   t42 = (v3309 ^ v3287)
   t43 = (v3316 * v3276)
   t44 = (v3323 ^ v3079)
   t45 = concat(0x0, ((v3342 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3348)
   t47 = (v3349 * v3132)
   t48 = (v3371 + v3356)
   t49 = (v3749 ^ v3747)
   t50 = (v3751 * v3747)
   t51 = (v3762 >> 0x3c)
   t52 = (v3771 >> 0x20)
   t53 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t54 = (v3780 ^ v3758)
   t55 = (v3796 ^ v3794)
   t56 = (v3798 * v3794)
   t57 = (v3809 >> 0x3c)
   t58 = (v3818 >> 0x20)
   t59 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t60 = (v3787 * v3747)
   t61 = (v3827 ^ v3805)
   t62 = (v3838 * v3794)
   t63 = (v3834 ^ v3845)
   t64 = (v3858 ^ v3856)
   t65 = (v3860 * v3856)
   t66 = (v3871 >> 0x3c)
   t67 = (v3880 >> 0x20)
   t68 = (v3882 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
   t69 = (v3896 ^ v3849)
   t70 = (v3889 ^ v3867)
   t71 = (v3905 * v3856)
   t72 = (v3912 ^ v3845)
   t73 = (v3923 ^ v3916)
   t74 = (v3925 | v3898)
   t75 = concat(0x0, ((v3957 == 1) ? 0x1 : 0x0))
   t76 = (v3963 ^ v3961)
   t77 = (v3965 * v3961)
   t78 = (v3976 >> 0x3c)
   t79 = (v3985 >> 0x20)
   t80 = (v3987 >> (zext<64>(extract<7:0>(v3978)) & 0x3f))
   t81 = (v3994 ^ v3972)
   t82 = (v4001 * v3961)
   t83 = concat(0x0, (((v3957 == 1) ? 0x1 : 0x0) & 0x1))
   t84 = (v4008 ^ v3845)
   t85 = concat(0x0, ((v4041 == 1) ? 0x1 : 0x0))
   t86 = (v4051 ^ v4049)
   t87 = (v4055 * v4049)
   t88 = (v4066 >> 0x3c)
   t89 = (v4075 >> 0x20)
   t90 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t91 = zext<?>(v4092)
   t92 = zext<?>(v4095)
   t93 = (v4084 ^ v4062)
   t94 = (v4116 * v4049)
   t95 = (v4129 ^ v4127)
   t96 = (v4131 * v4127)
   t97 = (v4142 >> 0x3c)
   t98 = (v4151 >> 0x20)
   t99 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
  t100 = (v4160 ^ v4138)
  t101 = (v4167 * v4127)
  t102 = (v4123 ^ v4174)
  t103 = (v4187 ^ v4185)
  t104 = (v4200 * v4185)
  t105 = (v4211 >> 0x3c)
  t106 = (v4220 >> 0x20)
  t107 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
  t108 = (v4236 ^ v4178)
  t109 = (v4229 ^ v4207)
  t110 = (v4245 * v4185)
  t111 = (v4252 ^ v4174)
  t112 = (v4263 ^ v4256)
  t113 = (v4265 | v4238)
  t114 = (v4281 ^ v4279)
  t115 = (v4283 * v4279)
  t116 = (v4294 >> 0x3c)
  t117 = (v4303 >> 0x20)
  t118 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
  t119 = (v4312 ^ v4290)
  t120 = (v4319 * v4279)
  t121 = (v4326 ^ v4174)
  t122 = (v4337 ^ v4330)
  t123 = (v4339 | v4272)
  t124 = concat(0x0, ((v4362 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v4368)
  t126 = (v4103 | v4389)
  t127 = (v4448 | v4409)
  t128 = (v4473 | v4376)
  t129 = (v4482 * v4475)
  t130 = (v4488 + v4484)
  t131 = (v4498 * v4475)
  t132 = (v4504 + v4500)
  t133 = (v4490 * v2051)
  t134 = (v4506 * v2247)
  t135 = zext<?>(v4662)
  t136 = (v4759 - v4761)
  t137 = (v4761 + v4771)
  t138 = (v4750 - v4775)
  t139 = (v3745 ^ v4785)
  t140 = (v4787 * v4785)
  t141 = (v4798 >> 0x3c)
  t142 = (v4807 >> 0x20)
  t143 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
  t144 = (v4823 + v4777)
  t145 = (v4816 ^ v4794)
  t146 = (v4833 * v4785)
  t147 = (v4840 ^ v3845)
  t148 = (v4863 - v4855)
  t149 = (v4844 - v4855)
  t150 = (v4877 - v4873)
  t151 = (v4893 + v4885)
  t152 = (v4895 * v4096)
  t153 = (v4873 + v4903)
  t154 = (v4855 + v4907)
  t155 = (v4686 ^ v4917)
  t156 = (v4919 * v4917)
  t157 = (v4930 >> 0x3c)
  t158 = (v4939 >> 0x20)
  t159 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t160 = (v4955 - v4909)
  t161 = (v4948 ^ v4926)
  t162 = (v4965 * v4917)
  t163 = (v4972 ^ v4174)
  t164 = (v4976 - v3356)
  t165 = (v4999 - v4991)
  t166 = (v5001 - v4873)
  t167 = (v5009 - v4903)
  t168 = (v5017 - v5027)
  t169 = (v5039 + v5031)
  t170 = (v4991 + v3373)
  t171 = (v5049 + v4907)
  t172 = (v5057 + v5027)
  t173 = (v5073 + v5065)
  t174 = (v5041 * v5083)
  t175 = (v5075 + v5085)
  t176 = (v5108 * v5110)
  t177 = (v5116 * v5110)
  t178 = (v5142 + v5112)
  t179 = (v5112 - v5146)
  t180 = (v5118 + v5146)
  t181 = (v5166 * v5174)
  t182 = (v5180 * v5182)
  t183 = (v5184 + v5150)
  t184 = (v5150 + v5182)
  t185 = (v5196 - v5176)
  t186 = (v5188 - v5176)
  t187 = (v5158 + v5176)
  t188 = (v5212 - v5228)
  t189 = (v5220 + v5228)
  t190 = (v5232 * v5083)
  t191 = (v5240 + v5248)
  t192 = -(v5288)
  t193 = (v5300 + v5288)
  t194 = (v5333 - v5304)
  t195 = (v5325 + v5335)
  t196 = (v5343 * v5174)
  t197 = (v5355 - v5304)
  t198 = (v5357 - v5351)
  t199 = (v5351 + v5304)
  t200 = (v5381 | v5025)
  t201 = (v5365 * v5383)
  t202 = (v5373 + v5390)
  t203 = (v5422 * v5424)
  t204 = (v5430 * v5424)
  t205 = (v5438 + v5432)
  t206 = (v5432 - v5454)
  t207 = (v5458 + v5182)
  t208 = (v5466 * v5174)
  t209 = zext<?>(v5476)
  t210 = zext<?>(v5479)
  t211 = zext<?>(v5487)
  t212 = zext<?>(v5496)
  t213 = zext<?>(v5499)
  t214 = zext<?>(v5507)
  t215 = zext<?>(v5510)
  t216 = zext<?>(v5518)
  t217 = concat(0x0, (((~(v5535) & ~(v5539)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v5543)
  t219 = zext<?>(v5552)
  t220 = zext<?>(v5560)
  t221 = (v5568 * v5561)
  t222 = (v5458 + v5561)
  t223 = (v5570 + v5458)
  t224 = (v5454 + v5426)
  t225 = (v5574 - v5468)
  t226 = (v5576 - v5468)
  t227 = (v5584 + v5468)
  t228 = (v5600 - v5618)
  t229 = (v5608 + v5618)
  t230 = (v5622 * v5638)
  t231 = (v5630 + v5640)
  t232 = -(v5687)
  t233 = (v5701 - v5687)
  t234 = (v5703 - v5697)
  t235 = (v5711 * v5472)
  t236 = (v5719 + v5697)
  t237 = (v5687 + v5723)
  t238 = -(v5723)
  t239 = (v5739 * v5383)
  t240 = (v5747 + v5731)
  t241 = (v5800 * v5638)
  t242 = (v5804 + v5798)
  t243 = (v5827 * v5829)
  t244 = (v5831 * v5638)
  t245 = (v5835 + v5829)
  t246 = (v5909 + v4983)
  t247 = (v5919 + v3373)
  t248 = (v5911 * v5638)
  t249 = (v5921 + v5929)
  t250 = (v6010 * v4096)
  t251 = (v6000 - v6018)
  t252 = (v6030 + v6022)
  t253 = (v6022 - v6040)
  t254 = (v6052 + v6044)
  t255 = (v6054 * v5638)
  t256 = (v6074 + v6018)
  t257 = (v6082 + v6040)
  t258 = (v6090 + v6062)
  t259 = (v6106 + v6098)
  t260 = (v6108 + v5089)
  t261 = (v6338 * v6336)
  t262 = (v6344 >> 0x20)
  t263 = (v6353 >> 0x3c)
  t264 = (v6346 >> (zext<64>(extract<7:0>(v6355)) & 0x3f))
  t265 = (v6362 ^ v6340)
  t266 = (v6369 * v6336)
  t267 = (v6376 ^ v6156)
  t268 = -(v7725)
  t269 = (v7759 - v7709)
  t270 = (v7769 + v7761)
  t271 = (v7785 + v7777)
  t272 = (v7803 + v7761)
  t273 = (v7829 + v7812)
  t274 = (v7853 + v7845)
  t275 = (v7562 + v7383)
  t276 = (v7761 + v7918)
  t277 = (v7944 + v7936)
  t278 = (v7709 + v7727)
  t279 = (v8187 ^ v7508)
  t280 = (v9176 ^ v9172)
  t281 = (v9178 * v9172)
  t282 = (v9189 >> 0x3c)
  t283 = (v9198 >> 0x20)
  t284 = (v9200 >> (zext<64>(extract<7:0>(v9191)) & 0x3f))
  t285 = (v9207 ^ v9185)
  t286 = (v9222 * v9172)
  t287 = (v9235 ^ v9233)
  t288 = (v9237 * v9233)
  t289 = (v9248 >> 0x3c)
  t290 = (v9257 >> 0x20)
  t291 = (v9259 >> (zext<64>(extract<7:0>(v9250)) & 0x3f))
  t292 = (v9266 ^ v9244)
  t293 = (v9273 * v9233)
  t294 = (v9229 ^ v9280)
  t295 = (v9291 ^ v9284)
  t296 = (v9315 ^ v9313)
  t297 = (v9319 * v9313)
  t298 = (v9330 >> 0x3c)
  t299 = (v9339 >> 0x20)
  t300 = (v9341 >> (zext<64>(extract<7:0>(v9332)) & 0x3f))
  t301 = (v9348 ^ v9326)
  t302 = (v9355 * v9313)
  t303 = (v9362 ^ v9280)
  t304 = (v9373 ^ v9366)
  t305 = (v9431 | v9375)
  t306 = concat(extract<63:8>(v9366), ((v9438 == 1) ? 0x1 : 0x0))
  t307 = concat(extract<63:8>(v9366), 0x0)
  t308 = (v9174 ^ v9449)
  t309 = (v9451 * v9449)
  t310 = (v9462 >> 0x3c)
  t311 = (v9471 >> 0x20)
  t312 = (v9473 >> (zext<64>(extract<7:0>(v9464)) & 0x3f))
  t313 = (v9480 ^ v9458)
  t314 = (v9487 * v9449)
  t315 = (v9494 ^ v9280)
  t316 = (v9505 ^ v9498)
  t317 = concat(0x0, ((v9512 == 1) ? 0x1 : 0x0))
  t318 = (v9553 ^ v9551)
  t319 = (v9555 * v9551)
  t320 = (v9566 >> 0x3c)
  t321 = (v9575 >> 0x20)
  t322 = (v9577 >> (zext<64>(extract<7:0>(v9568)) & 0x3f))
  t323 = (v9584 ^ v9562)
  t324 = (v9591 * v9551)
  t325 = (v9598 ^ v9280)
  t326 = (v9625 + v9617)
  t327 = (v10133 - v10126)
  t328 = (v10143 + v10135)
  t329 = (v10174 * v10176)
  t330 = (v10182 * v10176)
  t331 = (v10176 - v10188)
  t332 = (v10178 + v10208)
  t333 = (v10184 + v10224)
  t334 = (v10264 - v10188)
  t335 = (v10494 * v10496)
  t336 = zext<?>(v10513)
  t337 = -(v10496)
  t338 = -(v10675)
  t339 = (v10769 + v10166)
  t340 = (v10166 - v10675)
  t341 = concat(extract<63:8>(v10948), 0x1)
  t342 = (v11083 - v8191)
  t343 = (v11093 | v9293)
  t344 = (v11102 + v8545)
  t345 = (v11095 | v9375)
  t346 = concat(0x0, ((v11130 == 0) ? 0x1 : 0x0))
  t347 = concat(0x0, (0x1 | ((v11130 == 0) ? 0x1 : 0x0)))
  t348 = zext<?>(v11144)
  t349 = zext<?>(v11147)
  t350 = (v11171 * v11155)
  t351 = (v11175 + v7812)
  t352 = (v11214 - v11216)
  t353 = -(v11216)
  t354 = (v11337 * v7495)
  t355 = (v11339 * v11155)
  t356 = (v11343 + v10498)
  t357 = (v11442 * v11450)
  t358 = zext<?>(v11499)
  t359 = zext<?>(v11502)
  t360 = (v11530 >> 0x19)
  t361 = concat(0x0, (((~(v11548) & ~(v11552)) == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v11556)
  t363 = zext<?>(v11565)
  t364 = (v11566 << 0x19)
  t365 = (v11503 | v11570)
  t366 = zext<?>(v11584)
  t367 = (v11467 >> 0x32)
  t368 = zext<?>(v11608)
  t369 = concat(0x0, (((~(v11626) & ~(v11630)) == 1) ? 0x1 : 0x0))
  t370 = concat(0x0, ((v11646 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v11650)
  t372 = zext<?>(v11658)
  t373 = zext<?>(v11666)
  t374 = (v11667 << 0x32)
  t375 = (v11577 & v11684)
  t376 = (v11686 | v11677)
  t377 = (v11693 >>a 0xd)
  t378 = zext<?>(v11966)
  t379 = zext<?>(v11974)
  t380 = zext<?>(v11989)
  t381 = zext<?>(v11992)
  t382 = zext<?>(v12255)
  t383 = zext<?>(v12278)
  t384 = zext<?>(v12312)
  t385 = (v12333 >> 0x19)
  t386 = zext<?>(v12342)
  t387 = zext<?>(v12345)
  t388 = zext<?>(v12406)
  t389 = zext<?>(v12411)
  t390 = zext<?>(v12478)
  t391 = (v12460 << 0x19)
  t392 = (v11700 >> 0x32)
  t393 = zext<?>(v12525)
  t394 = (v12661 + v12495)
  t395 = (v12667 << 0x32)
  t396 = (v12663 & v12682)
  t397 = (v12684 | v12675)
  t398 = -(v12691)
  t399 = zext<?>(v12851)
  t400 = zext<?>(v12960)
  t401 = (v12950 << 0x19)
  t402 = (v12852 | v13044)
  t403 = (v13051 & v13058)
  t404 = (v13029 << 0x32)
  t405 = (v13060 | v13069)
  t406 = zext<?>(v13083)
  t407 = zext<?>(v13091)
  t408 = concat(0x0, extract<7:0>(v11974))
  t409 = concat(extract<63:8>(v13113), (extract<7:0>(v11974) ^ extract<7:0>(v13091)))
  t410 = concat(extract<63:8>(v13113), ((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)))
  t411 = (v13133 ^ v13131)
  t412 = (v13135 * v13131)
  t413 = (v13146 >> 0x3c)
  t414 = (v13155 >> 0x20)
  t415 = (v13157 >> (zext<64>(extract<7:0>(v13148)) & 0x3f))
  t416 = concat(extract<63:8>(v13113), (((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091)))
  t417 = (v13164 ^ v13142)
  t418 = (v13178 * v13131)
  t419 = (v13191 ^ v13189)
  t420 = (v13193 * v13189)
  t421 = (v13204 >> 0x3c)
  t422 = (v13213 >> 0x20)
  t423 = (v13215 >> (zext<64>(extract<7:0>(v13206)) & 0x3f))
  t424 = (v13222 ^ v13200)
  t425 = (v13229 * v13189)
  t426 = (v13236 ^ v13185)
  t427 = (v13247 ^ v13240)
  t428 = (v13258 ^ v13256)
  t429 = (v13260 * v13256)
  t430 = (v13271 >> 0x3c)
  t431 = (v13280 >> 0x20)
  t432 = (v13282 >> (zext<64>(extract<7:0>(v13273)) & 0x3f))
  t433 = (v13289 ^ v13267)
  t434 = (v13296 * v13256)
  t435 = (v13303 ^ v13185)
  t436 = (v13314 ^ v13307)
  t437 = (v13076 ^ v13323)
  t438 = (v13325 * v13323)
  t439 = (v13336 >> 0x3c)
  t440 = (v13345 >> 0x20)
  t441 = (v13347 >> (zext<64>(extract<7:0>(v13338)) & 0x3f))
  t442 = (v13316 | v13249)
  t443 = (v13354 ^ v13332)
  t444 = (v13368 * v13323)
  t445 = (v13375 ^ v13185)
  t446 = (v13386 ^ v13379)
  t447 = (v13388 | v13361)
  t448 = concat(extract<63:8>(v13113), ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))
  t449 = concat(extract<63:8>(v13560), ((v13400 == 0) ? 0x1 : 0x0))
  t450 = concat(extract<63:8>(v13560), (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091)))))
  t451 = concat(extract<63:8>(v13037), (extract<7:0>(v11974) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))))
  t452 = concat(extract<63:8>(v13037), ((extract<7:0>(v11974) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))) & extract<7:0>(v11974)))
  t453 = concat(extract<63:8>(v13037), (((extract<7:0>(v11974) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))) & extract<7:0>(v11974)) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))))
  t454 = zext<?>(v13606)
  t455 = zext<?>(v13609)
  t456 = (v13610 * v12702)
  t457 = (v13617 + v12691)
  t458 = (v13623 * v13621)
  t459 = (v12691 - v13629)
  t460 = (v13631 + v13617)
  t461 = (v13625 - v13629)
  t462 = (v14224 * v14222)
  t463 = (v14230 >> 0x20)
  t464 = (v14239 >> 0x3c)
  t465 = (v14232 >> (zext<64>(extract<7:0>(v14241)) & 0x3f))
  t466 = (v14226 ^ v14248)
  t467 = (v14286 * v14222)
  t468 = (v14293 ^ v14060)
  t469 = (v14348 * v14297)
  t470 = (v14354 ^ v14350)
  t471 = zext<?>(v14376)
  t472 = (v14386 * v14297)
  t473 = (v14392 ^ v14388)
  t474 = (((~(v14441) & ~(v14445)) == 1) ? v14394 : v14437)
  t475 = (v14449 * v14297)
  t476 = (v14455 ^ v14060)
  t477 = (v14468 ^ v14451)
  t478 = (v14482 * v14297)
  t479 = (v14488 - v14484)
  t480 = extract<63:56>(v2059)
  t481 = extract<55:48>(v2059)
  t482 = extract<47:40>(v2059)
  t483 = extract<39:32>(v2059)
  t484 = extract<31:24>(v2059)
  t485 = extract<23:16>(v2059)
  t486 = extract<15:8>(v2059)
  t487 = extract<63:56>(v2050)
  t488 = extract<55:48>(v2050)
  t489 = extract<47:40>(v2050)
  t490 = extract<39:32>(v2050)
  t491 = extract<31:24>(v2050)
  t492 = extract<23:16>(v2050)
  t493 = extract<15:8>(v2050)
  t494 = extract<63:56>(v2056)
  t495 = extract<55:48>(v2056)
  t496 = extract<47:40>(v2056)
  t497 = extract<39:32>(v2056)
  t498 = extract<31:24>(v2056)
  t499 = extract<23:16>(v2056)
  t500 = extract<15:8>(v2056)
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v2055)
  t516 = extract<55:48>(v2055)
  t517 = extract<47:40>(v2055)
  t518 = extract<39:32>(v2055)
  t519 = extract<31:24>(v2055)
  t520 = extract<23:16>(v2055)
  t521 = extract<15:8>(v2055)
  t522 = extract<63:56>(v2054)
  t523 = extract<55:48>(v2054)
  t524 = extract<47:40>(v2054)
  t525 = extract<39:32>(v2054)
  t526 = extract<31:24>(v2054)
  t527 = extract<23:16>(v2054)
  t528 = extract<15:8>(v2054)
  t529 = extract<63:56>(v2051)
  t530 = extract<55:48>(v2051)
  t531 = extract<47:40>(v2051)
  t532 = extract<39:32>(v2051)
  t533 = extract<31:24>(v2051)
  t534 = extract<23:16>(v2051)
  t535 = extract<15:8>(v2051)
  t536 = extract<63:56>(v2247)
  t537 = extract<55:48>(v2247)
  t538 = extract<47:40>(v2247)
  t539 = extract<39:32>(v2247)
  t540 = extract<31:24>(v2247)
  t541 = extract<23:16>(v2247)
  t542 = extract<15:8>(v2247)
  t543 = extract<63:56>(v2058)
  t544 = extract<55:48>(v2058)
  t545 = extract<47:40>(v2058)
  t546 = extract<39:32>(v2058)
  t547 = extract<31:24>(v2058)
  t548 = extract<23:16>(v2058)
  t549 = extract<15:8>(v2058)
  t550 = extract<63:56>(v2053)
  t551 = extract<55:48>(v2053)
  t552 = extract<47:40>(v2053)
  t553 = extract<39:32>(v2053)
  t554 = extract<31:24>(v2053)
  t555 = extract<23:16>(v2053)
  t556 = extract<15:8>(v2053)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v2794)
  t565 = extract<55:48>(v2794)
  t566 = extract<47:40>(v2794)
  t567 = extract<39:32>(v2794)
  t568 = extract<31:24>(v2794)
  t569 = extract<23:16>(v2794)
  t570 = extract<15:8>(v2794)
  t571 = (v3327 - v3334)
  t572 = (extract<31:0>(v3346) & extract<31:0>(v3274))
  t573 = extract<63:56>(v3356)
  t574 = extract<55:48>(v3356)
  t575 = extract<47:40>(v3356)
  t576 = extract<39:32>(v3356)
  t577 = extract<31:24>(v3356)
  t578 = extract<23:16>(v3356)
  t579 = extract<15:8>(v3356)
  t580 = extract<63:56>(v3373)
  t581 = extract<55:48>(v3373)
  t582 = extract<47:40>(v3373)
  t583 = extract<39:32>(v3373)
  t584 = extract<31:24>(v3373)
  t585 = extract<23:16>(v3373)
  t586 = extract<15:8>(v3373)
  t587 = (v4019 - v4026)
  t588 = (((v3957 == 1) ? 0x1 : 0x0) & 0x1)
  t589 = zext<?>(v4091)
  t590 = (extract<31:0>(v4045) & v4092)
  t591 = extract<63:56>(v4096)
  t592 = extract<55:48>(v4096)
  t593 = extract<47:40>(v4096)
  t594 = extract<39:32>(v4096)
  t595 = extract<31:24>(v4095)
  t596 = extract<23:16>(v4095)
  t597 = extract<15:8>(v4095)
  t598 = extract<63:56>(v4053)
  t599 = extract<55:48>(v4053)
  t600 = extract<47:40>(v4053)
  t601 = extract<39:32>(v4053)
  t602 = extract<31:24>(v4053)
  t603 = extract<23:16>(v4053)
  t604 = extract<15:8>(v4053)
  t605 = (extract<31:0>(v4366) & 0x1)
  t606 = extract<63:56>(v4369)
  t607 = extract<55:48>(v4369)
  t608 = extract<47:40>(v4369)
  t609 = extract<39:32>(v4369)
  t610 = extract<31:24>(v4368)
  t611 = extract<23:16>(v4368)
  t612 = extract<15:8>(v4368)
  t613 = extract<63:56>(v4402)
  t614 = extract<55:48>(v4402)
  t615 = extract<47:40>(v4402)
  t616 = extract<39:32>(v4402)
  t617 = extract<31:24>(v4402)
  t618 = extract<23:16>(v4402)
  t619 = extract<15:8>(v4402)
  t620 = extract<63:56>(v4455)
  t621 = extract<55:48>(v4455)
  t622 = extract<47:40>(v4455)
  t623 = extract<39:32>(v4455)
  t624 = extract<31:24>(v4455)
  t625 = extract<23:16>(v4455)
  t626 = extract<15:8>(v4455)
  t627 = extract<63:56>(v4527)
  t628 = extract<55:48>(v4527)
  t629 = extract<47:40>(v4527)
  t630 = extract<39:32>(v4527)
  t631 = extract<31:24>(v4527)
  t632 = extract<23:16>(v4527)
  t633 = extract<15:8>(v4527)
  t634 = extract<63:56>(v4542)
  t635 = extract<55:48>(v4542)
  t636 = extract<47:40>(v4542)
  t637 = extract<39:32>(v4542)
  t638 = extract<31:24>(v4542)
  t639 = extract<23:16>(v4542)
  t640 = extract<15:8>(v4542)
  t641 = extract<63:56>(v4584)
  t642 = extract<55:48>(v4584)
  t643 = extract<47:40>(v4584)
  t644 = extract<39:32>(v4584)
  t645 = extract<31:24>(v4584)
  t646 = extract<23:16>(v4584)
  t647 = extract<15:8>(v4584)
  t648 = extract<63:56>(v4597)
  t649 = extract<55:48>(v4597)
  t650 = extract<47:40>(v4597)
  t651 = extract<39:32>(v4597)
  t652 = extract<31:24>(v4597)
  t653 = extract<23:16>(v4597)
  t654 = extract<15:8>(v4597)
  t655 = extract<63:56>(v4610)
  t656 = extract<55:48>(v4610)
  t657 = extract<47:40>(v4610)
  t658 = extract<39:32>(v4610)
  t659 = extract<31:24>(v4610)
  t660 = extract<23:16>(v4610)
  t661 = extract<15:8>(v4610)
  t662 = extract<63:56>(v4623)
  t663 = extract<55:48>(v4623)
  t664 = extract<47:40>(v4623)
  t665 = extract<39:32>(v4623)
  t666 = extract<31:24>(v4623)
  t667 = extract<23:16>(v4623)
  t668 = extract<15:8>(v4623)
  t669 = extract<63:56>(v4649)
  t670 = extract<55:48>(v4649)
  t671 = extract<47:40>(v4649)
  t672 = extract<39:32>(v4649)
  t673 = extract<31:24>(v4649)
  t674 = extract<23:16>(v4649)
  t675 = extract<15:8>(v4649)
  t676 = extract<31:0>(v2057)
  t677 = extract<63:56>(v4663)
  t678 = extract<55:48>(v4663)
  t679 = extract<47:40>(v4663)
  t680 = extract<39:32>(v4663)
  t681 = extract<63:56>(v4686)
  t682 = extract<55:48>(v4686)
  t683 = extract<47:40>(v4686)
  t684 = extract<39:32>(v4686)
  t685 = extract<31:24>(v4686)
  t686 = extract<23:16>(v4686)
  t687 = extract<15:8>(v4686)
  t688 = extract<63:56>(v5089)
  t689 = extract<55:48>(v5089)
  t690 = extract<47:40>(v5089)
  t691 = extract<39:32>(v5089)
  t692 = extract<31:24>(v5089)
  t693 = extract<23:16>(v5089)
  t694 = extract<15:8>(v5089)
  t695 = extract<63:56>(v5254)
  t696 = extract<55:48>(v5254)
  t697 = extract<47:40>(v5254)
  t698 = extract<39:32>(v5254)
  t699 = extract<31:24>(v5254)
  t700 = extract<23:16>(v5254)
  t701 = extract<15:8>(v5254)
  t702 = extract<63:56>(v5394)
  t703 = extract<55:48>(v5394)
  t704 = extract<47:40>(v5394)
  t705 = extract<39:32>(v5394)
  t706 = extract<31:24>(v5394)
  t707 = extract<23:16>(v5394)
  t708 = extract<15:8>(v5394)
  t709 = extract<31:0>(v5474)
  t710 = (v5476 & 0x3fff)
  t711 = (v5479 + v5479)
  t712 = (v5496 & 0x7ffc000)
  t713 = extract<31:0>((v5488 + (v5500 * 0x2)))
  t714 = (extract<31:0>(v5474) >> 0x1b)
  t715 = (v5510 & 0xf)
  t716 = (v5487 - v5507)
  t717 = (extract<31:0>(v5541) + v5518)
  t718 = (v5543 << 0x1c)
  t719 = (v5552 | v5507)
  t720 = extract<63:56>(v5644)
  t721 = extract<55:48>(v5644)
  t722 = extract<47:40>(v5644)
  t723 = extract<39:32>(v5644)
  t724 = extract<31:24>(v5644)
  t725 = extract<23:16>(v5644)
  t726 = extract<15:8>(v5644)
  t727 = extract<63:56>(v5751)
  t728 = extract<55:48>(v5751)
  t729 = extract<47:40>(v5751)
  t730 = extract<39:32>(v5751)
  t731 = extract<31:24>(v5751)
  t732 = extract<23:16>(v5751)
  t733 = extract<15:8>(v5751)
  t734 = extract<63:56>(v5770)
  t735 = extract<55:48>(v5770)
  t736 = extract<47:40>(v5770)
  t737 = extract<39:32>(v5770)
  t738 = extract<31:24>(v5770)
  t739 = extract<23:16>(v5770)
  t740 = extract<15:8>(v5770)
  t741 = extract<63:56>(v5783)
  t742 = extract<55:48>(v5783)
  t743 = extract<47:40>(v5783)
  t744 = extract<39:32>(v5783)
  t745 = extract<31:24>(v5783)
  t746 = extract<23:16>(v5783)
  t747 = extract<15:8>(v5783)
  t748 = extract<63:56>(v5808)
  t749 = extract<55:48>(v5808)
  t750 = extract<47:40>(v5808)
  t751 = extract<39:32>(v5808)
  t752 = extract<31:24>(v5808)
  t753 = extract<23:16>(v5808)
  t754 = extract<15:8>(v5808)
  t755 = extract<63:56>(v5839)
  t756 = extract<55:48>(v5839)
  t757 = extract<47:40>(v5839)
  t758 = extract<39:32>(v5839)
  t759 = extract<31:24>(v5839)
  t760 = extract<23:16>(v5839)
  t761 = extract<15:8>(v5839)
  t762 = extract<63:56>(v5933)
  t763 = extract<55:48>(v5933)
  t764 = extract<47:40>(v5933)
  t765 = extract<39:32>(v5933)
  t766 = extract<31:24>(v5933)
  t767 = extract<23:16>(v5933)
  t768 = extract<15:8>(v5933)
  t769 = extract<63:56>(v6172)
  t770 = extract<55:48>(v6172)
  t771 = extract<47:40>(v6172)
  t772 = extract<39:32>(v6172)
  t773 = extract<31:24>(v6172)
  t774 = extract<23:16>(v6172)
  t775 = extract<15:8>(v6172)
  t776 = extract<63:56>(v6176)
  t777 = extract<55:48>(v6176)
  t778 = extract<47:40>(v6176)
  t779 = extract<39:32>(v6176)
  t780 = extract<31:24>(v6176)
  t781 = extract<23:16>(v6176)
  t782 = extract<15:8>(v6176)
  t783 = extract<63:56>(v6196)
  t784 = extract<55:48>(v6196)
  t785 = extract<47:40>(v6196)
  t786 = extract<39:32>(v6196)
  t787 = extract<31:24>(v6196)
  t788 = extract<23:16>(v6196)
  t789 = extract<15:8>(v6196)
  t790 = extract<63:56>(v6186)
  t791 = extract<55:48>(v6186)
  t792 = extract<47:40>(v6186)
  t793 = extract<39:32>(v6186)
  t794 = extract<31:24>(v6186)
  t795 = extract<23:16>(v6186)
  t796 = extract<15:8>(v6186)
  t797 = extract<63:56>(v6192)
  t798 = extract<55:48>(v6192)
  t799 = extract<47:40>(v6192)
  t800 = extract<39:32>(v6192)
  t801 = extract<31:24>(v6192)
  t802 = extract<23:16>(v6192)
  t803 = extract<15:8>(v6192)
  t804 = extract<63:56>(v6150)
  t805 = extract<55:48>(v6150)
  t806 = extract<47:40>(v6150)
  t807 = extract<39:32>(v6150)
  t808 = extract<31:24>(v6150)
  t809 = extract<23:16>(v6150)
  t810 = extract<15:8>(v6150)
  t811 = extract<63:56>(v6206)
  t812 = extract<55:48>(v6206)
  t813 = extract<47:40>(v6206)
  t814 = extract<39:32>(v6206)
  t815 = extract<31:24>(v6206)
  t816 = extract<23:16>(v6206)
  t817 = extract<15:8>(v6206)
  t818 = extract<63:56>(v6184)
  t819 = extract<55:48>(v6184)
  t820 = extract<47:40>(v6184)
  t821 = extract<39:32>(v6184)
  t822 = extract<31:24>(v6184)
  t823 = extract<23:16>(v6184)
  t824 = extract<15:8>(v6184)
  t825 = extract<63:56>(v6427)
  t826 = extract<55:48>(v6427)
  t827 = extract<47:40>(v6427)
  t828 = extract<39:32>(v6427)
  t829 = extract<31:24>(v6427)
  t830 = extract<23:16>(v6427)
  t831 = extract<15:8>(v6427)
  t832 = extract<63:56>(v6156)
  t833 = extract<55:48>(v6156)
  t834 = extract<47:40>(v6156)
  t835 = extract<39:32>(v6156)
  t836 = extract<31:24>(v6156)
  t837 = extract<23:16>(v6156)
  t838 = extract<15:8>(v6156)
  t839 = extract<63:56>(v6421)
  t840 = extract<55:48>(v6421)
  t841 = extract<47:40>(v6421)
  t842 = extract<39:32>(v6421)
  t843 = extract<31:24>(v6421)
  t844 = extract<23:16>(v6421)
  t845 = extract<15:8>(v6421)
  t846 = extract<63:56>(v6442)
  t847 = extract<55:48>(v6442)
  t848 = extract<47:40>(v6442)
  t849 = extract<39:32>(v6442)
  t850 = extract<31:24>(v6442)
  t851 = extract<23:16>(v6442)
  t852 = extract<15:8>(v6442)
  t853 = extract<63:56>(v6439)
  t854 = extract<55:48>(v6439)
  t855 = extract<47:40>(v6439)
  t856 = extract<39:32>(v6439)
  t857 = extract<31:24>(v6439)
  t858 = extract<23:16>(v6439)
  t859 = extract<15:8>(v6439)
  t860 = extract<63:56>(v6178)
  t861 = extract<55:48>(v6178)
  t862 = extract<47:40>(v6178)
  t863 = extract<39:32>(v6178)
  t864 = extract<31:24>(v6178)
  t865 = extract<23:16>(v6178)
  t866 = extract<15:8>(v6178)
  t867 = extract<63:56>(v6634)
  t868 = extract<55:48>(v6634)
  t869 = extract<47:40>(v6634)
  t870 = extract<39:32>(v6634)
  t871 = extract<31:24>(v6634)
  t872 = extract<23:16>(v6634)
  t873 = extract<15:8>(v6634)
  t874 = extract<63:56>(v6433)
  t875 = extract<55:48>(v6433)
  t876 = extract<47:40>(v6433)
  t877 = extract<39:32>(v6433)
  t878 = extract<31:24>(v6433)
  t879 = extract<23:16>(v6433)
  t880 = extract<15:8>(v6433)
  t881 = extract<63:56>(v6430)
  t882 = extract<55:48>(v6430)
  t883 = extract<47:40>(v6430)
  t884 = extract<39:32>(v6430)
  t885 = extract<31:24>(v6430)
  t886 = extract<23:16>(v6430)
  t887 = extract<15:8>(v6430)
  t888 = extract<63:56>(v6436)
  t889 = extract<55:48>(v6436)
  t890 = extract<47:40>(v6436)
  t891 = extract<39:32>(v6436)
  t892 = extract<31:24>(v6436)
  t893 = extract<23:16>(v6436)
  t894 = extract<15:8>(v6436)
  t895 = extract<63:56>(v6424)
  t896 = extract<55:48>(v6424)
  t897 = extract<47:40>(v6424)
  t898 = extract<39:32>(v6424)
  t899 = extract<31:24>(v6424)
  t900 = extract<23:16>(v6424)
  t901 = extract<15:8>(v6424)
  t902 = extract<63:56>(v7404)
  t903 = extract<55:48>(v7404)
  t904 = extract<47:40>(v7404)
  t905 = extract<39:32>(v7404)
  t906 = extract<31:24>(v7404)
  t907 = extract<23:16>(v7404)
  t908 = extract<15:8>(v7404)
  t909 = extract<63:56>(v7417)
  t910 = extract<55:48>(v7417)
  t911 = extract<47:40>(v7417)
  t912 = extract<39:32>(v7417)
  t913 = extract<31:24>(v7417)
  t914 = extract<23:16>(v7417)
  t915 = extract<15:8>(v7417)
  t916 = extract<63:56>(v7482)
  t917 = extract<55:48>(v7482)
  t918 = extract<47:40>(v7482)
  t919 = extract<39:32>(v7482)
  t920 = extract<31:24>(v7482)
  t921 = extract<23:16>(v7482)
  t922 = extract<15:8>(v7482)
  t923 = extract<63:56>(v7495)
  t924 = extract<55:48>(v7495)
  t925 = extract<47:40>(v7495)
  t926 = extract<39:32>(v7495)
  t927 = extract<31:24>(v7495)
  t928 = extract<23:16>(v7495)
  t929 = extract<15:8>(v7495)
  t930 = extract<63:56>(v7508)
  t931 = extract<55:48>(v7508)
  t932 = extract<47:40>(v7508)
  t933 = extract<39:32>(v7508)
  t934 = extract<31:24>(v7508)
  t935 = extract<23:16>(v7508)
  t936 = extract<15:8>(v7508)
  t937 = extract<63:56>(v7523)
  t938 = extract<55:48>(v7523)
  t939 = extract<47:40>(v7523)
  t940 = extract<39:32>(v7523)
  t941 = extract<31:24>(v7523)
  t942 = extract<23:16>(v7523)
  t943 = extract<15:8>(v7523)
  t944 = extract<63:56>(v7521)
  t945 = extract<55:48>(v7521)
  t946 = extract<47:40>(v7521)
  t947 = extract<39:32>(v7521)
  t948 = extract<31:24>(v7521)
  t949 = extract<23:16>(v7521)
  t950 = extract<15:8>(v7521)
  t951 = extract<63:56>(v7740)
  t952 = extract<55:48>(v7740)
  t953 = extract<47:40>(v7740)
  t954 = extract<39:32>(v7740)
  t955 = extract<31:24>(v7740)
  t956 = extract<23:16>(v7740)
  t957 = extract<15:8>(v7740)
  t958 = extract<63:56>(v7863)
  t959 = extract<55:48>(v7863)
  t960 = extract<47:40>(v7863)
  t961 = extract<39:32>(v7863)
  t962 = extract<31:24>(v7863)
  t963 = extract<23:16>(v7863)
  t964 = extract<15:8>(v7863)
  t965 = extract<63:56>(v8517)
  t966 = extract<55:48>(v8517)
  t967 = extract<47:40>(v8517)
  t968 = extract<39:32>(v8517)
  t969 = extract<31:24>(v8517)
  t970 = extract<23:16>(v8517)
  t971 = extract<15:8>(v8517)
  t972 = extract<63:56>(v9293)
  t973 = extract<55:48>(v9293)
  t974 = extract<47:40>(v9293)
  t975 = extract<39:32>(v9293)
  t976 = extract<31:24>(v9293)
  t977 = extract<23:16>(v9293)
  t978 = extract<15:8>(v9293)
  t979 = extract<63:56>(v9375)
  t980 = extract<55:48>(v9375)
  t981 = extract<47:40>(v9375)
  t982 = extract<39:32>(v9375)
  t983 = extract<31:24>(v9375)
  t984 = extract<23:16>(v9375)
  t985 = extract<15:8>(v9375)
  t986 = extract<63:56>(v9507)
  t987 = extract<55:48>(v9507)
  t988 = extract<47:40>(v9507)
  t989 = extract<39:32>(v9507)
  t990 = extract<31:24>(v9507)
  t991 = extract<23:16>(v9507)
  t992 = extract<15:8>(v9507)
  t993 = extract<63:56>(v10145)
  t994 = extract<55:48>(v10145)
  t995 = extract<47:40>(v10145)
  t996 = extract<39:32>(v10145)
  t997 = extract<31:24>(v10145)
  t998 = extract<23:16>(v10145)
  t999 = extract<15:8>(v10145)
  t1000 = extract<63:56>(v10426)
  t1001 = extract<55:48>(v10426)
  t1002 = extract<47:40>(v10426)
  t1003 = extract<39:32>(v10426)
  t1004 = extract<31:24>(v10426)
  t1005 = extract<23:16>(v10426)
  t1006 = extract<15:8>(v10426)
  t1007 = extract<63:56>(v10498)
  t1008 = extract<55:48>(v10498)
  t1009 = extract<47:40>(v10498)
  t1010 = extract<39:32>(v10498)
  t1011 = extract<31:24>(v10498)
  t1012 = extract<23:16>(v10498)
  t1013 = extract<15:8>(v10498)
  t1014 = extract<31:0>(v10498)
  t1015 = extract<63:56>(v10773)
  t1016 = extract<55:48>(v10773)
  t1017 = extract<47:40>(v10773)
  t1018 = extract<39:32>(v10773)
  t1019 = extract<31:24>(v10773)
  t1020 = extract<23:16>(v10773)
  t1021 = extract<15:8>(v10773)
  t1022 = extract<63:56>(v10948)
  t1023 = extract<55:48>(v10948)
  t1024 = extract<47:40>(v10948)
  t1025 = extract<39:32>(v10948)
  t1026 = extract<31:24>(v10948)
  t1027 = extract<23:16>(v10948)
  t1028 = extract<15:8>(v10948)
  t1029 = extract<63:56>(v11106)
  t1030 = extract<55:48>(v11106)
  t1031 = extract<47:40>(v11106)
  t1032 = extract<39:32>(v11106)
  t1033 = extract<31:24>(v11106)
  t1034 = extract<23:16>(v11106)
  t1035 = extract<15:8>(v11106)
  t1036 = (0x1 | ((v11130 == 0) ? 0x1 : 0x0))
  t1037 = zext<?>(v11143)
  t1038 = (0x1 & v11144)
  t1039 = extract<63:56>(v11179)
  t1040 = extract<55:48>(v11179)
  t1041 = extract<47:40>(v11179)
  t1042 = extract<39:32>(v11179)
  t1043 = extract<31:24>(v11179)
  t1044 = extract<23:16>(v11179)
  t1045 = extract<15:8>(v11179)
  t1046 = extract<63:56>(v11232)
  t1047 = extract<55:48>(v11232)
  t1048 = extract<47:40>(v11232)
  t1049 = extract<39:32>(v11232)
  t1050 = extract<31:24>(v11232)
  t1051 = extract<23:16>(v11232)
  t1052 = extract<15:8>(v11232)
  t1053 = extract<63:56>(v11318)
  t1054 = extract<55:48>(v11318)
  t1055 = extract<47:40>(v11318)
  t1056 = extract<39:32>(v11318)
  t1057 = extract<31:24>(v11318)
  t1058 = extract<23:16>(v11318)
  t1059 = extract<15:8>(v11318)
  t1060 = extract<63:56>(v11347)
  t1061 = extract<55:48>(v11347)
  t1062 = extract<47:40>(v11347)
  t1063 = extract<39:32>(v11347)
  t1064 = extract<31:24>(v11347)
  t1065 = extract<23:16>(v11347)
  t1066 = extract<15:8>(v11347)
  t1067 = extract<63:56>(v11414)
  t1068 = extract<55:48>(v11414)
  t1069 = extract<47:40>(v11414)
  t1070 = extract<39:32>(v11414)
  t1071 = extract<31:24>(v11414)
  t1072 = extract<23:16>(v11414)
  t1073 = extract<15:8>(v11414)
  t1074 = extract<63:56>(v11452)
  t1075 = extract<55:48>(v11452)
  t1076 = extract<47:40>(v11452)
  t1077 = extract<39:32>(v11452)
  t1078 = extract<31:24>(v11452)
  t1079 = extract<23:16>(v11452)
  t1080 = extract<15:8>(v11452)
  t1081 = extract<31:0>((v11467 + v11488))
  t1082 = (v11499 & 0x1ffffff)
  t1083 = (0x13111eb - v11502)
  t1084 = (extract<31:0>(v11532) + extract<31:0>(v11554))
  t1085 = extract<31:0>((v11557 + v11514))
  t1086 = (v11565 & 0x1ffffff)
  t1087 = (extract<31:0>(v11601) + 0x2534)
  t1088 = (0x24dd89 - v11584)
  t1089 = (v11556 & 0x1ffffff)
  t1090 = (extract<31:0>(v11648) & extract<31:0>(v11554))
  t1091 = (v11650 | extract<31:0>(v11632))
  t1092 = (v11658 + v11608)
  t1093 = (v11666 >> 0xd)
  t1094 = (v11966 & 0x1)
  t1095 = extract<31:24>(v11974)
  t1096 = extract<23:16>(v11974)
  t1097 = extract<15:8>(v11974)
  t1098 = extract<31:0>(v11700)
  t1099 = (v11989 & 0x1ffffff)
  t1100 = (v12255 & 0x1ffffff)
  t1101 = extract<63:56>(v12313)
  t1102 = extract<55:48>(v12313)
  t1103 = extract<47:40>(v12313)
  t1104 = extract<39:32>(v12313)
  t1105 = extract<31:24>(v12312)
  t1106 = extract<23:16>(v12312)
  t1107 = extract<15:8>(v12312)
  t1108 = extract<31:0>(v12335)
  t1109 = (v12342 & 0x1ffffff)
  t1110 = (v12406 & 0x1ffffff)
  t1111 = extract<31:24>(v12478)
  t1112 = extract<23:16>(v12478)
  t1113 = extract<15:8>(v12478)
  t1114 = extract<31:0>(v12502)
  t1115 = extract<63:56>(v12702)
  t1116 = extract<55:48>(v12702)
  t1117 = extract<47:40>(v12702)
  t1118 = extract<39:32>(v12702)
  t1119 = extract<31:24>(v12702)
  t1120 = extract<23:16>(v12702)
  t1121 = extract<15:8>(v12702)
  t1122 = extract<63:56>(v12880)
  t1123 = extract<55:48>(v12880)
  t1124 = extract<47:40>(v12880)
  t1125 = extract<39:32>(v12880)
  t1126 = extract<31:24>(v12880)
  t1127 = extract<23:16>(v12880)
  t1128 = extract<15:8>(v12880)
  t1129 = (0x1ffffff & v12406)
  t1130 = (v12525 >> 0xd)
  t1131 = (v13083 & 0x1)
  t1132 = extract<63:56>(v13417)
  t1133 = extract<55:48>(v13417)
  t1134 = extract<47:40>(v13417)
  t1135 = extract<39:32>(v13417)
  t1136 = extract<31:24>(v13417)
  t1137 = extract<23:16>(v13417)
  t1138 = extract<15:8>(v13417)
  t1139 = extract<63:56>(v13430)
  t1140 = extract<55:48>(v13430)
  t1141 = extract<47:40>(v13430)
  t1142 = extract<39:32>(v13430)
  t1143 = extract<31:24>(v13430)
  t1144 = extract<23:16>(v13430)
  t1145 = extract<15:8>(v13430)
  t1146 = extract<63:56>(v13456)
  t1147 = extract<55:48>(v13456)
  t1148 = extract<47:40>(v13456)
  t1149 = extract<39:32>(v13456)
  t1150 = extract<31:24>(v13456)
  t1151 = extract<23:16>(v13456)
  t1152 = extract<15:8>(v13456)
  t1153 = extract<63:56>(v13482)
  t1154 = extract<55:48>(v13482)
  t1155 = extract<47:40>(v13482)
  t1156 = extract<39:32>(v13482)
  t1157 = extract<31:24>(v13482)
  t1158 = extract<23:16>(v13482)
  t1159 = extract<15:8>(v13482)
  t1160 = extract<63:56>(v13495)
  t1161 = extract<55:48>(v13495)
  t1162 = extract<47:40>(v13495)
  t1163 = extract<39:32>(v13495)
  t1164 = extract<31:24>(v13495)
  t1165 = extract<23:16>(v13495)
  t1166 = extract<15:8>(v13495)
  t1167 = extract<63:56>(v13508)
  t1168 = extract<55:48>(v13508)
  t1169 = extract<47:40>(v13508)
  t1170 = extract<39:32>(v13508)
  t1171 = extract<31:24>(v13508)
  t1172 = extract<23:16>(v13508)
  t1173 = extract<15:8>(v13508)
  t1174 = extract<63:56>(v13521)
  t1175 = extract<55:48>(v13521)
  t1176 = extract<47:40>(v13521)
  t1177 = extract<39:32>(v13521)
  t1178 = extract<31:24>(v13521)
  t1179 = extract<23:16>(v13521)
  t1180 = extract<15:8>(v13521)
  t1181 = extract<63:56>(v13534)
  t1182 = extract<55:48>(v13534)
  t1183 = extract<47:40>(v13534)
  t1184 = extract<39:32>(v13534)
  t1185 = extract<31:24>(v13534)
  t1186 = extract<23:16>(v13534)
  t1187 = extract<15:8>(v13534)
  t1188 = extract<63:56>(v13547)
  t1189 = extract<55:48>(v13547)
  t1190 = extract<47:40>(v13547)
  t1191 = extract<39:32>(v13547)
  t1192 = extract<31:24>(v13547)
  t1193 = extract<23:16>(v13547)
  t1194 = extract<15:8>(v13547)
  t1195 = extract<63:56>(v13560)
  t1196 = extract<55:48>(v13560)
  t1197 = extract<47:40>(v13560)
  t1198 = extract<39:32>(v13560)
  t1199 = extract<31:24>(v13560)
  t1200 = extract<23:16>(v13560)
  t1201 = extract<15:8>(v13560)
  t1202 = (((extract<7:0>(v11974) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091))))) & extract<7:0>(v11974)) ^ (((v13400 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v11974) ^ extract<7:0>(v13091)) & extract<7:0>(v11974)) ^ extract<7:0>(v13091)))))
  t1203 = zext<?>(v13605)
  t1204 = (v13606 & 0x1)
  t1205 = extract<63:56>(v14054)
  t1206 = extract<55:48>(v14054)
  t1207 = extract<47:40>(v14054)
  t1208 = extract<39:32>(v14054)
  t1209 = extract<31:24>(v14054)
  t1210 = extract<23:16>(v14054)
  t1211 = extract<15:8>(v14054)
  t1212 = extract<63:56>(v14058)
  t1213 = extract<55:48>(v14058)
  t1214 = extract<47:40>(v14058)
  t1215 = extract<39:32>(v14058)
  t1216 = extract<31:24>(v14058)
  t1217 = extract<23:16>(v14058)
  t1218 = extract<15:8>(v14058)
  t1219 = extract<63:56>(v14078)
  t1220 = extract<55:48>(v14078)
  t1221 = extract<47:40>(v14078)
  t1222 = extract<39:32>(v14078)
  t1223 = extract<31:24>(v14078)
  t1224 = extract<23:16>(v14078)
  t1225 = extract<15:8>(v14078)
  t1226 = extract<63:56>(v14068)
  t1227 = extract<55:48>(v14068)
  t1228 = extract<47:40>(v14068)
  t1229 = extract<39:32>(v14068)
  t1230 = extract<31:24>(v14068)
  t1231 = extract<23:16>(v14068)
  t1232 = extract<15:8>(v14068)
  t1233 = extract<63:56>(v14074)
  t1234 = extract<55:48>(v14074)
  t1235 = extract<47:40>(v14074)
  t1236 = extract<39:32>(v14074)
  t1237 = extract<31:24>(v14074)
  t1238 = extract<23:16>(v14074)
  t1239 = extract<15:8>(v14074)
  t1240 = extract<63:56>(v14032)
  t1241 = extract<55:48>(v14032)
  t1242 = extract<47:40>(v14032)
  t1243 = extract<39:32>(v14032)
  t1244 = extract<31:24>(v14032)
  t1245 = extract<23:16>(v14032)
  t1246 = extract<15:8>(v14032)
  t1247 = extract<63:56>(v14088)
  t1248 = extract<55:48>(v14088)
  t1249 = extract<47:40>(v14088)
  t1250 = extract<39:32>(v14088)
  t1251 = extract<31:24>(v14088)
  t1252 = extract<23:16>(v14088)
  t1253 = extract<15:8>(v14088)
  t1254 = extract<63:56>(v14066)
  t1255 = extract<55:48>(v14066)
  t1256 = extract<47:40>(v14066)
  t1257 = extract<39:32>(v14066)
  t1258 = extract<31:24>(v14066)
  t1259 = extract<23:16>(v14066)
  t1260 = extract<15:8>(v14066)
  t1261 = extract<63:56>(v14214)
  t1262 = extract<55:48>(v14214)
  t1263 = extract<47:40>(v14214)
  t1264 = extract<39:32>(v14214)
  t1265 = extract<31:24>(v14214)
  t1266 = extract<23:16>(v14214)
  t1267 = extract<15:8>(v14214)
  t1268 = extract<63:56>(v14216)
  t1269 = extract<55:48>(v14216)
  t1270 = extract<47:40>(v14216)
  t1271 = extract<39:32>(v14216)
  t1272 = extract<31:24>(v14216)
  t1273 = extract<23:16>(v14216)
  t1274 = extract<15:8>(v14216)
  t1275 = extract<31:0>(v14356)
  t1276 = -(v14403)
  t1277 = extract<63:56>(v14060)
  t1278 = extract<55:48>(v14060)
  t1279 = extract<47:40>(v14060)
  t1280 = extract<39:32>(v14060)
  t1281 = extract<31:24>(v14060)
  t1282 = extract<23:16>(v14060)
  t1283 = extract<15:8>(v14060)
  t1284 = extract<7:0>(v14484)
  t1285 = (0x2 * extract<7:0>(v14484))
  t1286 = (0x3 * extract<7:0>(v14484))
  t1287 = (0x4 * extract<7:0>(v14484))
  t1288 = (0x5 * extract<7:0>(v14484))
  t1289 = (0x6 * extract<7:0>(v14484))
  t1290 = (0x7 * extract<7:0>(v14484))
  t1291 = (0x8 * extract<7:0>(v14484))
  t1292 = (0x9 * extract<7:0>(v14484))
  t1293 = (0xa * extract<7:0>(v14484))
  t1294 = (0xb * extract<7:0>(v14484))
  t1295 = (0xc * extract<7:0>(v14484))
  t1296 = (0xd * extract<7:0>(v14484))
  t1297 = (0xe * extract<7:0>(v14484))
  t1298 = (0xf * extract<7:0>(v14484))
  t1299 = (0x10 * extract<7:0>(v14484))
  t1300 = (0x11 * extract<7:0>(v14484))
  t1301 = (0x12 * extract<7:0>(v14484))
  t1302 = (0x13 * extract<7:0>(v14484))
  t1303 = (0x14 * extract<7:0>(v14484))
  t1304 = (0x15 * extract<7:0>(v14484))
  t1305 = (0x16 * extract<7:0>(v14484))
  t1306 = (0x17 * extract<7:0>(v14484))
  t1307 = (0x18 * extract<7:0>(v14484))
  t1308 = (0x19 * extract<7:0>(v14484))
  t1309 = (0x1a * extract<7:0>(v14484))
  t1310 = (0x1b * extract<7:0>(v14484))
  t1311 = (0x1c * extract<7:0>(v14484))
  t1312 = (0x1d * extract<7:0>(v14484))
  t1313 = (0x1e * extract<7:0>(v14484))
  t1314 = (0x1f * extract<7:0>(v14484))
  t1315 = (0x20 * extract<7:0>(v14484))
  t1316 = (0x21 * extract<7:0>(v14484))
  t1317 = (0x22 * extract<7:0>(v14484))
  t1318 = (0x23 * extract<7:0>(v14484))
  t1319 = (0x24 * extract<7:0>(v14484))
  t1320 = (0x25 * extract<7:0>(v14484))
  t1321 = (0x26 * extract<7:0>(v14484))
  t1322 = (0x27 * extract<7:0>(v14484))
  t1323 = (0x28 * extract<7:0>(v14484))
  t1324 = (0x29 * extract<7:0>(v14484))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f30291: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18093fb01: mov rbp, rsp
    rbp = v2770;

    // 0x18093fb0b: mov r13, r12
    r13 = v2673;

    // 0x18093fb0e: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x18093fb16: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18093fb1e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18093fb44: mov rcx, rdx
    rcx = v2828;

    // 0x18093fb47: mov r9, rdx
    r9 = v2828;

    // 0x18093fb6c: mov r10, rdx
    r10 = v2869;

    // 0x18093fb92: mov r14, r10
    r14 = v2871;

    // 0x18093fb9c: imul rcx, rsi
    rcx = v2844;

    // 0x18093fbb4: mov rsi, r8
    rsi = v2796;

    // 0x18093fbc7: mov rdi, r11
    rdi = v2794;

    // 0x18093fbca: xor rdi, rax
    rdi = t1;

    // 0x18093fbcd: imul rdi, rax
    rdi = t2;

    // 0x18093fbd1: mov rcx, rdi
    rcx = v2980;

    // 0x18093fbd4: shr rcx, 0x3c
    rcx = t3;

    // 0x18093fbd8: mov r8, rdi
    r8 = v2980;

    // 0x18093fbdb: shr r8, 0x20
    r8 = t4;

    // 0x18093fbdf: shr r8, cl
    r8 = t5;

    // 0x18093fbef: mov r15, rcx
    r15 = v3011;

    // 0x18093fbf2: xor r8, rdi
    r8 = t6;

    // 0x18093fbf5: imul r8, rax
    r8 = t7;

    // 0x18093fc03: mov rdi, r11
    rdi = v2794;

    // 0x18093fc06: xor rdi, rsi
    rdi = t8;

    // 0x18093fc09: imul rdi, rsi
    rdi = t9;

    // 0x18093fc0d: mov rcx, rdi
    rcx = v3043;

    // 0x18093fc10: shr rcx, 0x3c
    rcx = t10;

    // 0x18093fc14: mov rax, rdi
    rax = v3043;

    // 0x18093fc17: shr rax, 0x20
    rax = t11;

    // 0x18093fc1b: shr rax, cl
    rax = t12;

    // 0x18093fc1e: xor rax, rdi
    rax = t13;

    // 0x18093fc21: imul rax, rsi
    rax = t14;

    // 0x18093fc25: xor r8, rax
    r8 = t15;

    // 0x18093fc32: mov r10, r11
    r10 = v2794;

    // 0x18093fc35: xor r10, r9
    r10 = t16;

    // 0x18093fc38: imul r10, r9
    r10 = t17;

    // 0x18093fc3c: mov rcx, r10
    rcx = v3101;

    // 0x18093fc3f: shr rcx, 0x3c
    rcx = t18;

    // 0x18093fc43: mov rdi, r10
    rdi = v3101;

    // 0x18093fc46: shr rdi, 0x20
    rdi = t19;

    // 0x18093fc4a: shr rdi, cl
    rdi = t20;

    // 0x18093fc57: add rsi, r8
    rsi = t21;

    // 0x18093fc5a: xor rdi, r10
    rdi = t22;

    // 0x18093fc5d: imul rdi, r9
    rdi = t23;

    // 0x18093fc61: xor rdi, rax
    rdi = t24;

    // 0x18093fc6e: mov r9, r11
    r9 = v2794;

    // 0x18093fc78: xor r9, r8
    r9 = t25;

    // 0x18093fc7b: imul r9, r8
    r9 = t26;

    // 0x18093fc7f: mov rcx, r9
    rcx = v3180;

    // 0x18093fc82: shr rcx, 0x3c
    rcx = t27;

    // 0x18093fc86: mov r10, r9
    r10 = v3180;

    // 0x18093fc89: shr r10, 0x20
    r10 = t28;

    // 0x18093fc8d: shr r10, cl
    r10 = t29;

    // 0x18093fc9a: xor rcx, rdi
    rcx = t30;

    // 0x18093fc9d: xor r10, r9
    r10 = t31;

    // 0x18093fca0: imul r10, r8
    r10 = t32;

    // 0x18093fca4: xor r10, rax
    r10 = t33;

    // 0x18093fcb1: xor r8, r10
    r8 = t34;

    // 0x18093fcb4: imul r15, r14
    r15 = v3019;

    // 0x18093fcc1: or r8, rcx
    r8 = t35;

    // 0x18093fcc4: sete dil
    rdi = t36;

    // 0x18093fcd2: mov r9, r11
    r9 = v2794;

    // 0x18093fcd5: xor r9, r8
    r9 = t37;

    // 0x18093fcd8: imul r9, r8
    r9 = t38;

    // 0x18093fcdc: mov rcx, r9
    rcx = v3287;

    // 0x18093fcdf: shr rcx, 0x3c
    rcx = t39;

    // 0x18093fce3: mov r10, r9
    r10 = v3287;

    // 0x18093fce6: shr r10, 0x20
    r10 = t40;

    // 0x18093fcea: shr r10, cl
    r10 = t41;

    // 0x18093fced: xor r10, r9
    r10 = t42;

    // 0x18093fcf0: imul r10, r8
    r10 = t43;

    // 0x18093fcf4: xor r10, rax
    r10 = t44;

    // 0x18093fd09: sete cl
    rcx = t45;

    // 0x18093fd0c: and ecx, edi
    rcx = t46;

    // 0x18093fd0e: imul rcx, rsi
    rcx = t47;

    // 0x18093fd16: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18093fd1a: add rax, rcx
    rax = t48;

    // 0x18093fd30: mov r14, rbx
    r14 = v2798;

    // 0x18093fd33: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18093fd48: mov r8, rcx
    r8 = v3411;

    // 0x18093fd4b: mov r10, rcx
    r10 = v3411;

    // 0x18093fd4e: xor r8, rdi
    r8 = v3415;

    // 0x18093fd55: mov rcx, r8
    rcx = v3428;

    // 0x18093fd5c: mov rsi, r8
    rsi = v3428;

    // 0x18093fd70: mov r11, r10
    r11 = v3419;

    // 0x18093fd73: mov rbx, r10
    rbx = v3419;

    // 0x18093fd76: xor r11, r9
    r11 = v3457;

    // 0x18093fd7d: mov rcx, r11
    rcx = v3470;

    // 0x18093fd84: mov r10, r11
    r10 = v3470;

    // 0x18093fdb6: mov r11, rbx
    r11 = v3461;

    // 0x18093fdbd: mov r8, rbx
    r8 = v3461;

    // 0x18093fdc0: xor r8, rsi
    r8 = v3537;

    // 0x18093fdc7: mov rcx, r8
    rcx = v3561;

    // 0x18093fdce: mov r9, r8
    r9 = v3561;

    // 0x18093fe08: mov rdi, r11
    rdi = v3539;

    // 0x18093fe0b: xor rdi, rsi
    rdi = v3646;

    // 0x18093fe12: mov rcx, rdi
    rcx = v3657;

    // 0x18093fe19: mov r8, rdi
    r8 = v3657;

    // 0x18093fe20: shr r8, cl
    r8 = v3672;

    // 0x18093fe4d: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18093fe5f: mov rdi, r12
    rdi = v3745;

    // 0x18093fe62: xor rdi, rsi
    rdi = t49;

    // 0x18093fe65: imul rdi, rsi
    rdi = t50;

    // 0x18093fe69: mov rcx, rdi
    rcx = v3758;

    // 0x18093fe6c: shr rcx, 0x3c
    rcx = t51;

    // 0x18093fe70: mov rax, rdi
    rax = v3758;

    // 0x18093fe73: shr rax, 0x20
    rax = t52;

    // 0x18093fe77: shr rax, cl
    rax = t53;

    // 0x18093fe7a: xor rax, rdi
    rax = t54;

    // 0x18093fe87: mov r8, r12
    r8 = v3745;

    // 0x18093fe8a: xor r8, rdi
    r8 = t55;

    // 0x18093fe8d: imul r8, rdi
    r8 = t56;

    // 0x18093fe91: mov rcx, r8
    rcx = v3805;

    // 0x18093fe94: shr rcx, 0x3c
    rcx = t57;

    // 0x18093fe98: mov r9, r8
    r9 = v3805;

    // 0x18093fe9b: shr r9, 0x20
    r9 = t58;

    // 0x18093fe9f: shr r9, cl
    r9 = t59;

    // 0x18093fea2: imul rax, rsi
    rax = t60;

    // 0x18093fea6: xor r9, r8
    r9 = t61;

    // 0x18093fea9: imul r9, rdi
    r9 = t62;

    // 0x18093fead: xor rax, r9
    rax = t63;

    // 0x18093feba: mov rdi, r12
    rdi = v3745;

    // 0x18093febd: xor rdi, rsi
    rdi = t64;

    // 0x18093fec0: imul rdi, rsi
    rdi = t65;

    // 0x18093fec4: mov rcx, rdi
    rcx = v3867;

    // 0x18093fec7: shr rcx, 0x3c
    rcx = t66;

    // 0x18093fecb: mov r8, rdi
    r8 = v3867;

    // 0x18093fece: shr r8, 0x20
    r8 = t67;

    // 0x18093fed2: shr r8, cl
    r8 = t68;

    // 0x18093fedf: xor rcx, rax
    rcx = t69;

    // 0x18093fee2: xor r8, rdi
    r8 = t70;

    // 0x18093fee5: imul r8, rsi
    r8 = t71;

    // 0x18093fee9: xor r8, r9
    r8 = t72;

    // 0x18093fef6: xor rsi, r8
    rsi = t73;

    // 0x18093ff06: or rsi, rcx
    rsi = t74;

    // 0x18093ff09: sete bl
    rbx = t75;

    // 0x18093ff16: mov rdi, r12
    rdi = v3745;

    // 0x18093ff19: xor rdi, rsi
    rdi = t76;

    // 0x18093ff1c: imul rdi, rsi
    rdi = t77;

    // 0x18093ff20: mov rcx, rdi
    rcx = v3972;

    // 0x18093ff23: shr rcx, 0x3c
    rcx = t78;

    // 0x18093ff27: mov r8, rdi
    r8 = v3972;

    // 0x18093ff2a: shr r8, 0x20
    r8 = t79;

    // 0x18093ff2e: shr r8, cl
    r8 = t80;

    // 0x18093ff31: xor r8, rdi
    r8 = t81;

    // 0x18093ff34: imul r8, rsi
    r8 = t82;

    // 0x18093ff38: and bl, dl
    rbx = t83;

    // 0x18093ff3a: xor r8, r9
    r8 = t84;

    // 0x18093ff4c: sete dl
    rdx = t85;

    // 0x18093ff4f: mov r8, rdx
    r8 = v4043;

    // 0x18093ff52: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x18093ff60: mov rdi, rax
    rdi = v4047;

    // 0x18093ff63: mov r15, rax
    r15 = v4047;

    // 0x18093ff66: xor rdi, rsi
    rdi = t86;

    // 0x18093ff69: imul rdi, rsi
    rdi = t87;

    // 0x18093ff6d: mov rcx, rdi
    rcx = v4062;

    // 0x18093ff70: shr rcx, 0x3c
    rcx = t88;

    // 0x18093ff74: mov rdx, rdi
    rdx = v4062;

    // 0x18093ff77: shr rdx, 0x20
    rdx = t89;

    // 0x18093ff7b: shr rdx, cl
    rdx = t90;

    // 0x18093ff7e: movzx ecx, bl
    rcx = t91;

    // 0x18093ff81: and r8d, ecx
    r8 = t92;

    // 0x18093ff84: mov rax, r8
    rax = v4096;

    // 0x18093ff8b: xor rdx, rdi
    rdx = t93;

    // 0x18093ff8e: imul rdx, rsi
    rdx = t94;

    // 0x18093ff9c: mov r8, r15
    r8 = v4053;

    // 0x18093ff9f: xor r8, rsi
    r8 = t95;

    // 0x18093ffa2: imul r8, rsi
    r8 = t96;

    // 0x18093ffa6: mov rcx, r8
    rcx = v4138;

    // 0x18093ffa9: shr rcx, 0x3c
    rcx = t97;

    // 0x18093ffad: mov rdi, r8
    rdi = v4138;

    // 0x18093ffb0: shr rdi, 0x20
    rdi = t98;

    // 0x18093ffb4: shr rdi, cl
    rdi = t99;

    // 0x18093ffb7: xor rdi, r8
    rdi = t100;

    // 0x18093ffba: imul rdi, rsi
    rdi = t101;

    // 0x18093ffbe: xor rdx, rdi
    rdx = t102;

    // 0x18093ffcb: mov r8, r15
    r8 = v4053;

    // 0x18093ffd2: xor r8, rsi
    r8 = t103;

    // 0x18093ffd5: imul r8, rsi
    r8 = t104;

    // 0x18093ffd9: mov rcx, r8
    rcx = v4207;

    // 0x18093ffdc: shr rcx, 0x3c
    rcx = t105;

    // 0x18093ffe0: mov rbx, r8
    rbx = v4207;

    // 0x18093ffe3: shr rbx, 0x20
    rbx = t106;

    // 0x18093ffe7: shr rbx, cl
    rbx = t107;

    // 0x18093fff4: xor rcx, rdx
    rcx = t108;

    // 0x18093fff7: xor rbx, r8
    rbx = t109;

    // 0x18093fffa: imul rbx, rsi
    rbx = t110;

    // 0x18093fffe: xor rbx, rdi
    rbx = t111;

    // 0x18094000b: xor rdx, rbx
    rdx = t112;

    // 0x18094000e: or rdx, rcx
    rdx = t113;

    // 0x18094001b: mov r8, r15
    r8 = v4053;

    // 0x18094001e: xor r8, rsi
    r8 = t114;

    // 0x180940021: imul r8, rsi
    r8 = t115;

    // 0x180940025: mov rcx, r8
    rcx = v4290;

    // 0x180940028: shr rcx, 0x3c
    rcx = t116;

    // 0x18094002c: mov rbx, r8
    rbx = v4290;

    // 0x18094002f: shr rbx, 0x20
    rbx = t117;

    // 0x180940033: shr rbx, cl
    rbx = t118;

    // 0x180940036: xor rbx, r8
    rbx = t119;

    // 0x180940039: imul rbx, rsi
    rbx = t120;

    // 0x18094003d: xor rbx, rdi
    rbx = t121;

    // 0x18094004a: xor rcx, rbx
    rcx = t122;

    // 0x180940050: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2871;

    // 0x180940057: or rcx, rdx
    rcx = t123;

    // 0x18094005f: sete cl
    rcx = t124;

    // 0x180940062: and ecx, esi
    rcx = t125;

    // 0x180940064: mov rdx, rcx
    rdx = v4369;

    // 0x180940073: or rax, rcx
    rax = t126;

    // 0x180940076: mov rcx, rax
    rcx = v4402;

    // 0x180940087: mov r15, qword ptr [rbp - 0x28]
    r15 = v3619;

    // 0x18094008b: mov rsi, r15
    rsi = v4435;

    // 0x180940091: mov r14, qword ptr [rbp - 0x20]
    r14 = v3727;

    // 0x180940095: or rsi, r14
    rsi = v4439;

    // 0x180940098: or rsi, rcx
    rsi = t127;

    // 0x18094009f: mov rax, rsi
    rax = v4455;

    // 0x1809400a2: or rax, rdx
    rax = t128;

    // 0x1809400af: imul rcx, rax
    rcx = t129;

    // 0x1809400bd: add rdx, rcx
    rdx = t130;

    // 0x1809400ca: imul rcx, rax
    rcx = t131;

    // 0x1809400d8: add rax, rcx
    rax = t132;

    // 0x1809400db: mov rcx, r13
    rcx = v2792;

    // 0x1809400e2: imul rdx, qword ptr [r13 + 0xc8]
    rdx = t133;

    // 0x1809400f1: imul rax, qword ptr [r13 + 0xf0]
    rax = t134;

    // 0x18094010a: imul rax, r15
    rax = v4557;

    // 0x18094010e: mov r13, r15
    r13 = v4435;

    // 0x18094011c: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x180940124: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x18094012c: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x18094013a: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x180940153: mov rax, qword ptr [rcx + 0x138]
    rax = v2053;

    // 0x180940161: mov eax, dword ptr [rcx + 0x178]
    rax = t135;

    // 0x180940178: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2923;

    // 0x180940187: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3245;

    // 0x18094018e: mov r8, qword ptr [rbp - 0x40]
    r8 = v4053;

    // 0x1809401a0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3461;

    // 0x1809401a4: xor rsi, rax
    rsi = v4699;

    // 0x1809401ab: mov rcx, rsi
    rcx = v4710;

    // 0x1809401b2: mov rdx, rsi
    rdx = v4710;

    // 0x1809401d0: mov r10, r15
    r10 = v4757;

    // 0x1809401d3: mov rax, qword ptr [rbp - 8]
    rax = v3356;

    // 0x1809401d7: sub r10, rax
    r10 = t136;

    // 0x1809401da: imul r10, r13
    r10 = v4763;

    // 0x1809401de: lea rsi, [rax + r10]
    rsi = t137;

    // 0x1809401e2: sub rdx, rsi
    rdx = t138;

    // 0x1809401ef: xor r12, r13
    r12 = t139;

    // 0x1809401f2: imul r12, r13
    r12 = t140;

    // 0x1809401f6: mov rcx, r12
    rcx = v4794;

    // 0x1809401f9: shr rcx, 0x3c
    rcx = t141;

    // 0x1809401fd: mov r11, r12
    r11 = v4794;

    // 0x180940200: shr r11, 0x20
    r11 = t142;

    // 0x180940204: shr r11, cl
    r11 = t143;

    // 0x180940211: add rax, rdx
    rax = t144;

    // 0x180940214: xor r11, r12
    r11 = t145;

    // 0x180940217: imul r11, r13
    r11 = t146;

    // 0x18094021b: xor r11, r9
    r11 = t147;

    // 0x180940222: add rsi, rax
    rsi = v4775;

    // 0x18094022f: sub rdx, rsi
    rdx = t148;

    // 0x180940232: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4865;

    // 0x180940237: sub r11, rsi
    r11 = t149;

    // 0x18094023a: sub r11, rdx
    r11 = t150;

    // 0x180940247: add r13, r11
    r13 = t151;

    // 0x18094024a: imul r13, qword ptr [rbp - 0x58]
    r13 = t152;

    // 0x18094024f: lea r9, [rdx + r13]
    r9 = t153;

    // 0x180940253: add rsi, r9
    rsi = t154;

    // 0x180940260: xor r8, r12
    r8 = t155;

    // 0x180940263: imul r8, r12
    r8 = t156;

    // 0x180940267: mov rcx, r8
    rcx = v4926;

    // 0x18094026a: shr rcx, 0x3c
    rcx = t157;

    // 0x18094026e: mov r14, r8
    r14 = v4926;

    // 0x180940271: shr r14, 0x20
    r14 = t158;

    // 0x180940275: shr r14, cl
    r14 = t159;

    // 0x180940282: sub rcx, rsi
    rcx = t160;

    // 0x180940285: xor r14, r8
    r14 = t161;

    // 0x180940288: imul r14, r12
    r14 = t162;

    // 0x18094028c: xor r14, rdi
    r14 = t163;

    // 0x18094028f: sub r14, qword ptr [rbp - 8]
    r14 = t164;

    // 0x180940293: add rax, r10
    rax = v4771;

    // 0x180940296: mov rsi, r14
    rsi = v4983;

    // 0x180940299: sub rsi, rax
    rsi = t165;

    // 0x18094029c: sub rsi, rdx
    rsi = t166;

    // 0x18094029f: sub rsi, r13
    rsi = t167;

    // 0x1809402a2: mov r11, qword ptr [rbp - 0x38]
    r11 = v4422;

    // 0x1809402a6: imul rcx, r11
    rcx = v4957;

    // 0x1809402aa: sub rsi, rcx
    rsi = t168;

    // 0x1809402b7: add rdx, rsi
    rdx = t169;

    // 0x1809402ba: add rax, qword ptr [rbp - 0x60]
    rax = t170;

    // 0x1809402be: add rax, r9
    rax = t171;

    // 0x1809402c1: add rax, rcx
    rax = t172;

    // 0x1809402ce: add rcx, rax
    rcx = t173;

    // 0x1809402d1: mov rax, qword ptr [rbp - 0x48]
    rax = v4369;

    // 0x1809402d5: imul rdx, rax
    rdx = t174;

    // 0x1809402d9: add rcx, rdx
    rcx = t175;

    // 0x1809402ea: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4584;

    // 0x1809402ee: imul rsi, rdi
    rsi = t176;

    // 0x1809402fc: imul rdx, rdi
    rdx = t177;

    // 0x180940300: mov r8, qword ptr [rbp - 0x20]
    r8 = v3727;

    // 0x180940304: or r8, qword ptr [rbp - 0x28]
    r8 = v3619;

    // 0x18094030c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2794;

    // 0x180940313: lea rdi, [r10 + rsi]
    rdi = t178;

    // 0x180940317: imul rdi, r8
    rdi = v5144;

    // 0x18094031b: sub rsi, rdi
    rsi = t179;

    // 0x18094031e: add rdx, rdi
    rdx = t180;

    // 0x180940321: add rbx, rsi
    rbx = v5150;

    // 0x180940324: mov r12, qword ptr [rbp - 0x88]
    r12 = v4402;

    // 0x18094032b: imul rbx, r12
    rbx = t181;

    // 0x180940339: mov r13, qword ptr [rbp - 0x50]
    r13 = v4623;

    // 0x18094033d: imul rdi, r13
    rdi = t182;

    // 0x180940341: add rdi, rsi
    rdi = t183;

    // 0x180940344: add rsi, r13
    rsi = t184;

    // 0x180940347: sub rsi, rbx
    rsi = t185;

    // 0x18094034a: sub rdi, rbx
    rdi = t186;

    // 0x18094034d: add rdx, rbx
    rdx = t187;

    // 0x180940350: imul rsi, r11
    rsi = v5204;

    // 0x180940354: sub rdi, rsi
    rdi = t188;

    // 0x180940357: add rdx, rsi
    rdx = t189;

    // 0x18094035a: imul rdi, rax
    rdi = t190;

    // 0x18094035e: mov rbx, rax
    rbx = v5083;

    // 0x180940361: add rdx, rdi
    rdx = t191;

    // 0x180940364: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x18094036f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3461;

    // 0x180940373: mov rax, qword ptr [rbp - 0x80]
    rax = v4597;

    // 0x180940377: sub rdx, rax
    rdx = t192;

    // 0x18094037a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5124;

    // 0x18094037e: imul rdx, rcx
    rdx = v5290;

    // 0x180940382: add rdx, rax
    rdx = t193;

    // 0x18094038f: mov r9, qword ptr [rbp - 0x98]
    r9 = v3409;

    // 0x1809403a6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2796;

    // 0x1809403ad: sub rsi, rdx
    rsi = t194;

    // 0x1809403b0: add rdi, rsi
    rdi = t195;

    // 0x1809403b3: imul rdi, r12
    rdi = t196;

    // 0x1809403b7: mov rsi, r10
    rsi = v5142;

    // 0x1809403ba: sub rsi, rdx
    rsi = t197;

    // 0x1809403bd: sub rsi, rdi
    rsi = t198;

    // 0x1809403c0: add rdi, rdx
    rdi = t199;

    // 0x1809403c3: mov rdx, rbx
    rdx = v5252;

    // 0x1809403c6: or rdx, r11
    rdx = t200;

    // 0x1809403c9: imul rsi, rdx
    rsi = t201;

    // 0x1809403cd: add rdi, rsi
    rdi = t202;

    // 0x1809403eb: mov rax, qword ptr [rbp - 0x90]
    rax = v4610;

    // 0x1809403f2: imul r9, rax
    r9 = t203;

    // 0x180940400: imul r10, rax
    r10 = t204;

    // 0x180940411: add rsi, r10
    rsi = t205;

    // 0x180940414: imul rsi, rcx
    rsi = v5446;

    // 0x180940418: sub r10, rsi
    r10 = t206;

    // 0x18094041b: lea rbx, [r10 + r13]
    rbx = t207;

    // 0x18094041f: imul rbx, r12
    rbx = t208;

    // 0x180940423: mov r13, r12
    r13 = v5174;

    // 0x180940426: mov rax, qword ptr [rbp - 0x40]
    rax = v4053;

    // 0x18094042a: mov edi, eax
    rdi = t209;

    // 0x18094042c: and edi, 0x3fff
    rdi = t210;

    // 0x180940432: add edi, edi
    rdi = t211;

    // 0x180940434: mov r11d, eax
    r11 = t212;

    // 0x180940437: and r11d, 0x7ffc000
    r11 = t213;

    // 0x18094043e: lea r11d, [rdi + r11*2]
    r11 = t214;

    // 0x180940442: shr eax, 0x1b
    rax = t215;

    // 0x180940445: and eax, 0xf
    rax = t216;

    // 0x18094044e: seta r12b
    r12 = t217;

    // 0x180940452: add r12d, eax
    r12 = t218;

    // 0x180940455: shl r12d, 0x1c
    r12 = t219;

    // 0x180940459: or r12d, r11d
    r12 = t220;

    // 0x180940466: imul rdi, r12
    rdi = t221;

    // 0x18094046a: lea r11, [r10 + r12]
    r11 = t222;

    // 0x18094046e: add rdi, r10
    rdi = t223;

    // 0x180940471: add rsi, r9
    rsi = t224;

    // 0x180940474: sub r11, rbx
    r11 = t225;

    // 0x180940477: sub rdi, rbx
    rdi = t226;

    // 0x18094047a: add rsi, rbx
    rsi = t227;

    // 0x18094047d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4422;

    // 0x180940481: imul r11, rbx
    r11 = v5592;

    // 0x180940485: sub rdi, r11
    rdi = t228;

    // 0x180940488: add rsi, r11
    rsi = t229;

    // 0x18094048b: mov r11, qword ptr [rbp - 0x48]
    r11 = v4369;

    // 0x18094048f: imul rdi, r11
    rdi = t230;

    // 0x180940493: add rsi, rdi
    rsi = t231;

    // 0x180940496: mov r12, r8
    r12 = v5262;

    // 0x1809404ae: mov r10, qword ptr [rbp - 0x30]
    r10 = v3461;

    // 0x1809404b6: mov r8, qword ptr [rbp - 0x68]
    r8 = v4455;

    // 0x1809404cc: mov rax, qword ptr [rbp - 0x50]
    rax = v4623;

    // 0x1809404d0: sub r10, rax
    r10 = t232;

    // 0x1809404d3: imul r10, rcx
    r10 = v5689;

    // 0x1809404d7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4663;

    // 0x1809404de: sub rcx, rax
    rcx = t233;

    // 0x1809404e1: sub rcx, r10
    rcx = t234;

    // 0x1809404e4: imul rcx, r13
    rcx = t235;

    // 0x1809404e8: add rcx, r10
    rcx = t236;

    // 0x1809404eb: add rax, rcx
    rax = t237;

    // 0x1809404ee: neg rcx
    rcx = t238;

    // 0x1809404f1: imul rcx, rdx
    rcx = t239;

    // 0x1809404f5: add rcx, rax
    rcx = t240;

    // 0x180940500: mov rax, qword ptr [rbp - 0xc0]
    rax = v4527;

    // 0x18094050f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4542;

    // 0x180940528: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4636;

    // 0x180940533: imul rax, r11
    rax = t241;

    // 0x180940537: add rax, rcx
    rax = t242;

    // 0x18094054c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4649;

    // 0x180940553: imul rax, rcx
    rax = t243;

    // 0x180940557: imul rax, r11
    rax = t244;

    // 0x18094055b: add rax, rcx
    rax = t245;

    // 0x180940570: mov rcx, r8
    rcx = v5677;

    // 0x180940577: add rax, rdi
    rax = v5671;

    // 0x18094057e: add rcx, r9
    rcx = v5683;

    // 0x180940585: add rcx, rax
    rcx = v5866;

    // 0x18094059a: add rax, r14
    rax = t246;

    // 0x1809405a7: add rdx, qword ptr [rbp - 0x60]
    rdx = t247;

    // 0x1809405ab: imul rax, r11
    rax = t248;

    // 0x1809405af: add rdx, rax
    rdx = t249;

    // 0x1809405c1: imul r15, qword ptr [rbp - 0x28]
    r15 = v5952;

    // 0x1809405d8: sub r15, rax
    r15 = v5960;

    // 0x1809405e8: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5988;

    // 0x1809405fd: imul rsi, qword ptr [rbp - 0x58]
    rsi = t250;

    // 0x180940602: sub r15, rsi
    r15 = t251;

    // 0x18094060f: add rdi, r15
    rdi = t252;

    // 0x180940612: imul rdi, rbx
    rdi = v6032;

    // 0x180940616: sub r15, rdi
    r15 = t253;

    // 0x180940623: add r8, r15
    r8 = t254;

    // 0x180940626: imul r8, r11
    r8 = t255;

    // 0x18094062a: add rax, qword ptr [rbp - 0xd0]
    rax = v4565;

    // 0x180940634: add rax, rsi
    rax = t256;

    // 0x180940637: add rax, rdi
    rax = t257;

    // 0x18094063a: add rax, r8
    rax = t258;

    // 0x180940647: add rdx, rax
    rdx = t259;

    // 0x18094064a: add rdx, qword ptr [rbp - 8]
    rdx = t260;

    // 0x180940655: pop rbp
    rbp = v2057;

    // 0x1803ed73c: mov rsp, r12
    rsp = v5652;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5254;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5394;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5644;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5751;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5770;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5783;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5808;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5839;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5890;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800153b8: mov rdi, rdx
    rdi = v6166;

    // 0x1800153bb: mov rsi, rcx
    rsi = v6164;

    // 0x1800153c8: mov rdx, r8
    rdx = v6156;

    // 0x1800153cb: imul rdx, rax
    rdx = t261;

    // 0x1800153cf: mov rbp, rdx
    rbp = v6340;

    // 0x1800153d2: shr rbp, 0x20
    rbp = t262;

    // 0x1800153d6: mov rcx, rdx
    rcx = v6340;

    // 0x1800153d9: shr rcx, 0x3c
    rcx = t263;

    // 0x1800153dd: shr rbp, cl
    rbp = t264;

    // 0x1800153e0: xor rbp, rdx
    rbp = t265;

    // 0x1800153e3: imul rbp, rax
    rbp = t266;

    // 0x1800153e7: xor rbp, r8
    rbp = t267;

    // 0x1800153f1: mov r12, rcx
    r12 = v6389;

    // 0x1800153f4: sub r12, rdx
    r12 = v6391;

    // 0x1800153f7: mov r15, rdi
    r15 = v6332;

    // 0x1800153fa: sub r15, r12
    r15 = v6401;

    // 0x180015535: pop rbx
    rbx = v6184;

    // 0x180015536: pop rbp
    rbp = v6206;

    // 0x180015537: pop rdi
    rdi = v6150;

    // 0x180015538: pop rsi
    rsi = v6192;

    // 0x180015539: pop r12
    r12 = v6186;

    // 0x18001553b: pop r13
    r13 = v6196;

    // 0x18001553d: pop r14
    r14 = v6176;

    // 0x18001553f: pop r15
    r15 = v6172;

    // 0x180390143: pop rax
    rax = v6336;

    // 0x18039025e: pop rbx
    rbx = v6421;

    // 0x18039025f: pop rax
    rax = v6510;

    // 0x1803901b4: pop rax
    rax = v6637;

    // 0x181724afb: mov rax, qword ptr [r12]
    rax = v7064;

    // 0x18084b972: mov rbp, rsp
    rbp = v7157;

    // 0x18084b97c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v6785;

    // 0x18084b984: mov r8, qword ptr [r12 + 0x198]
    r8 = v7118;

    // 0x18084b9f7: or r9, rcx
    r9 = v7299;

    // 0x18084ba04: mov rcx, rdx
    rcx = v7321;

    // 0x18084ba17: imul r11, r9
    r11 = v7341;

    // 0x18084ba1b: mov rcx, rsi
    rcx = v7179;

    // 0x18084ba2e: mov r11, rcx
    r11 = v7353;

    // 0x18084ba31: mov r15, rcx
    r15 = v7353;

    // 0x18084ba45: mov rsi, qword ptr [r12]
    rsi = v7097;

    // 0x18084ba50: mov rax, qword ptr [r12 + 8]
    rax = v6427;

    // 0x18084ba59: mov rax, qword ptr [r12 + 0x38]
    rax = v6156;

    // 0x18084ba62: mov rsi, qword ptr [r12 + 0x50]
    rsi = v6621;

    // 0x18084ba6e: mov rax, qword ptr [r12 + 0x78]
    rax = v6389;

    // 0x18084ba77: mov rax, qword ptr [r12 + 0x80]
    rax = v6387;

    // 0x18084ba86: mov rax, qword ptr [r12 + 0x88]
    rax = v6168;

    // 0x18084ba95: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v6178;

    // 0x18084baa4: mov rax, qword ptr [r12 + 0xf0]
    rax = v6634;

    // 0x18084bab0: mov rax, qword ptr [r12 + 0xf8]
    rax = v6433;

    // 0x18084babc: mov r14, qword ptr [r12 + 0x120]
    r14 = v6430;

    // 0x18084bac4: mov rsi, qword ptr [r12 + 0x138]
    rsi = v6436;

    // 0x18084bad3: mov rax, qword ptr [r12 + 0x170]
    rax = v6798;

    // 0x18084bae2: mov rsi, qword ptr [r12 + 0x190]
    rsi = v6210;

    // 0x18084baf1: mov rax, qword ptr [r12 + 0xb8]
    rax = v6439;

    // 0x18084bb1b: mov r11, rdx
    r11 = v7321;

    // 0x18084bb2e: imul rbx, r9
    rbx = v7600;

    // 0x18084bb5a: mov r11, rdx
    r11 = v7321;

    // 0x18084bb6d: imul rbx, r9
    rbx = v7664;

    // 0x18084bba6: mov rsi, r14
    rsi = v7521;

    // 0x18084bba9: mov rdi, r14
    rdi = v7521;

    // 0x18084bbb0: neg rsi
    rsi = t268;

    // 0x18084bbb7: mov r14, rsi
    r14 = v7740;

    // 0x18084bbba: sub r14, r9
    r14 = t269;

    // 0x18084bbc0: add r11, r14
    r11 = t270;

    // 0x18084bbcd: add rbx, r11
    rbx = t271;

    // 0x18084bbd0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7269;

    // 0x18084bbf7: mov r10, r15
    r10 = v7375;

    // 0x18084bbfa: add r11, r14
    r11 = t272;

    // 0x18084bbfd: add r11, rsi
    r11 = t273;

    // 0x18084bc00: sub r11, rbx
    r11 = v7837;

    // 0x18084bc0d: add r15, r11
    r15 = t274;

    // 0x18084bc10: add rax, r13
    rax = t275;

    // 0x18084bc38: mov rsi, rax
    rsi = v7914;

    // 0x18084bc42: add r14, rax
    r14 = t276;

    // 0x18084bc45: sub r14, rbx
    r14 = v7920;

    // 0x18084bc48: sub r14, r15
    r14 = v7928;

    // 0x18084bc55: add rax, r14
    rax = t277;

    // 0x18084bc58: add r9, rdi
    r9 = t278;

    // 0x18084bc5b: add r9, rbx
    r9 = v7954;

    // 0x18084bc5e: add r9, r15
    r9 = v7962;

    // 0x18084bc65: mov r11, rsi
    r11 = v7916;

    // 0x18084bc6f: add r9, rax
    r9 = v7970;

    // 0x18084bc8d: mov r9, rdx
    r9 = v7321;

    // 0x18084bcae: add rdi, rbx
    rdi = v8051;

    // 0x18084bcf4: mov r9, rcx
    r9 = v7795;

    // 0x18084bcfa: add rax, rbx
    rax = v8141;

    // 0x18084bd1e: mov r10, rax
    r10 = v8179;

    // 0x18084bd2e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7209;

    // 0x18084bd32: or rdx, r11
    rdx = v8198;

    // 0x18084bd43: mov r8, rbx
    r8 = v8191;

    // 0x18084bd4a: imul rax, rdx
    rax = v8217;

    // 0x18084bd5f: mov r14, rsi
    r14 = v8005;

    // 0x18084bd62: xor r14, rdx
    r14 = v8253;

    // 0x18084bd69: mov rcx, r14
    rcx = v8264;

    // 0x18084bd70: mov rbx, r14
    rbx = v8264;

    // 0x18084bd84: mov rax, rsi
    rax = v8005;

    // 0x18084bd87: xor rax, r15
    rax = v8293;

    // 0x18084bd8e: mov rcx, rax
    rcx = v8304;

    // 0x18084bd95: mov r12, rax
    r12 = v8304;

    // 0x18084bdc7: mov r14, rsi
    r14 = v8005;

    // 0x18084bdca: xor r14, rax
    r14 = v8372;

    // 0x18084bdd1: mov rcx, r14
    rcx = v8383;

    // 0x18084bdd8: mov r15, r14
    r15 = v8383;

    // 0x18084be03: mov r15, rsi
    r15 = v8005;

    // 0x18084be0a: xor r15, rax
    r15 = v8439;

    // 0x18084be11: mov rcx, r15
    rcx = v8461;

    // 0x18084be18: mov r12, r15
    r12 = v8461;

    // 0x18084be39: xor r10, qword ptr [rbp - 0x28]
    r10 = t279;

    // 0x18084be5c: mov r8, qword ptr [rbp - 0x20]
    r8 = v7181;

    // 0x18084be89: xor rsi, rax
    rsi = v8606;

    // 0x18084be90: mov rcx, rsi
    rcx = v8615;

    // 0x18084be97: mov r12, rsi
    r12 = v8615;

    // 0x18084be9e: shr r12, cl
    r12 = v8630;

    // 0x18084bec3: mov rsi, rax
    rsi = v8676;

    // 0x18084bed7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7566;

    // 0x18084bede: mov rax, rdx
    rax = v8698;

    // 0x18084bee1: xor rax, r15
    rax = v8696;

    // 0x18084bee8: mov rcx, rax
    rcx = v8709;

    // 0x18084beef: mov rbx, rax
    rbx = v8709;

    // 0x18084bf06: mov r12, rdx
    r12 = v8698;

    // 0x18084bf09: xor r12, rax
    r12 = v8745;

    // 0x18084bf10: mov rcx, r12
    rcx = v8756;

    // 0x18084bf17: mov r14, r12
    r14 = v8756;

    // 0x18084bf39: mov r15, rdx
    r15 = v8698;

    // 0x18084bf3c: mov r10, rdx
    r10 = v8698;

    // 0x18084bf3f: xor r15, rax
    r15 = v8807;

    // 0x18084bf46: mov rcx, r15
    rcx = v8820;

    // 0x18084bf4d: mov r12, r15
    r12 = v8820;

    // 0x18084bf8d: mov r13, r8
    r13 = v8564;

    // 0x18084bfa4: sub r15, r11
    r15 = v8933;

    // 0x18084bfab: mov rax, rcx
    rax = v8851;

    // 0x18084bfbe: mov rax, r10
    rax = v8811;

    // 0x18084bfc1: xor rax, rbx
    rax = v8958;

    // 0x18084bfc8: mov rcx, rax
    rcx = v8969;

    // 0x18084bfcf: mov r12, rax
    r12 = v8969;

    // 0x18084bfd6: shr r12, cl
    r12 = v8984;

    // 0x18084bfe3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8078;

    // 0x18084c01a: mov rdi, rcx
    rdi = v9064;

    // 0x18084c02b: mov rdx, r10
    rdx = v8811;

    // 0x18084c02e: xor rdx, rax
    rdx = v9084;

    // 0x18084c035: mov rcx, rdx
    rcx = v9095;

    // 0x18084c03c: mov r8, rdx
    r8 = v9095;

    // 0x18084c050: add r15, r11
    r15 = v8907;

    // 0x18084c053: sub r8, r15
    r8 = v9135;

    // 0x18084c071: mov r9, qword ptr [rbp - 0x28]
    r9 = v7508;

    // 0x18084c075: mov rdi, r9
    rdi = v9174;

    // 0x18084c078: xor rdi, rax
    rdi = t280;

    // 0x18084c07b: imul rdi, rax
    rdi = t281;

    // 0x18084c07f: mov rcx, rdi
    rcx = v9185;

    // 0x18084c082: shr rcx, 0x3c
    rcx = t282;

    // 0x18084c086: mov rdx, rdi
    rdx = v9185;

    // 0x18084c089: shr rdx, 0x20
    rdx = t283;

    // 0x18084c08d: shr rdx, cl
    rdx = t284;

    // 0x18084c090: add rsi, r15
    rsi = v9142;

    // 0x18084c093: xor rdx, rdi
    rdx = t285;

    // 0x18084c096: imul rdx, rax
    rdx = t286;

    // 0x18084c0a4: mov r8, r9
    r8 = v9174;

    // 0x18084c0a7: xor r8, rdi
    r8 = t287;

    // 0x18084c0aa: imul r8, rdi
    r8 = t288;

    // 0x18084c0ae: mov rcx, r8
    rcx = v9244;

    // 0x18084c0b1: shr rcx, 0x3c
    rcx = t289;

    // 0x18084c0b5: mov rax, r8
    rax = v9244;

    // 0x18084c0b8: shr rax, 0x20
    rax = t290;

    // 0x18084c0bc: shr rax, cl
    rax = t291;

    // 0x18084c0bf: xor rax, r8
    rax = t292;

    // 0x18084c0c2: imul rax, rdi
    rax = t293;

    // 0x18084c0c6: xor rdx, rax
    rdx = t294;

    // 0x18084c0d3: xor rcx, rdx
    rcx = t295;

    // 0x18084c0d6: mov rbx, rcx
    rbx = v9293;

    // 0x18084c0ea: mov rdi, r9
    rdi = v9174;

    // 0x18084c0ed: mov r11, r9
    r11 = v9174;

    // 0x18084c0f0: xor rdi, rdx
    rdi = t296;

    // 0x18084c0f3: imul rdi, rdx
    rdi = t297;

    // 0x18084c0f7: mov rcx, rdi
    rcx = v9326;

    // 0x18084c0fa: shr rcx, 0x3c
    rcx = t298;

    // 0x18084c0fe: mov r8, rdi
    r8 = v9326;

    // 0x18084c101: shr r8, 0x20
    r8 = t299;

    // 0x18084c105: shr r8, cl
    r8 = t300;

    // 0x18084c108: xor r8, rdi
    r8 = t301;

    // 0x18084c10b: imul r8, rdx
    r8 = t302;

    // 0x18084c10f: xor r8, rax
    r8 = t303;

    // 0x18084c11c: xor rdi, r8
    rdi = t304;

    // 0x18084c129: mov rdx, qword ptr [rbp - 8]
    rdx = v7239;

    // 0x18084c139: sub r10, rsi
    r10 = v9404;

    // 0x18084c147: mov rcx, rbx
    rcx = v9300;

    // 0x18084c14a: or rcx, rdi
    rcx = t305;

    // 0x18084c14d: sete r8b
    r8 = t306;

    // 0x18084c151: and r8b, dl
    r8 = t307;

    // 0x18084c15e: xor r9, rdi
    r9 = t308;

    // 0x18084c161: imul r9, rdi
    r9 = t309;

    // 0x18084c165: mov rcx, r9
    rcx = v9458;

    // 0x18084c168: shr rcx, 0x3c
    rcx = t310;

    // 0x18084c16c: mov r14, r9
    r14 = v9458;

    // 0x18084c16f: shr r14, 0x20
    r14 = t311;

    // 0x18084c173: shr r14, cl
    r14 = t312;

    // 0x18084c176: xor r14, r9
    r14 = t313;

    // 0x18084c179: imul r14, rdi
    r14 = t314;

    // 0x18084c17d: xor r14, rax
    r14 = t315;

    // 0x18084c18a: xor rcx, r14
    rcx = t316;

    // 0x18084c199: sete dl
    rdx = t317;

    // 0x18084c1a2: mov rdi, rdx
    rdi = v9531;

    // 0x18084c1b3: mov r9, r11
    r9 = v9317;

    // 0x18084c1b6: xor r9, r8
    r9 = t318;

    // 0x18084c1b9: imul r9, r8
    r9 = t319;

    // 0x18084c1bd: mov rcx, r9
    rcx = v9562;

    // 0x18084c1c0: shr rcx, 0x3c
    rcx = t320;

    // 0x18084c1c4: mov r14, r9
    r14 = v9562;

    // 0x18084c1c7: shr r14, 0x20
    r14 = t321;

    // 0x18084c1cb: shr r14, cl
    r14 = t322;

    // 0x18084c1ce: xor r14, r9
    r14 = t323;

    // 0x18084c1d1: imul r14, r8
    r14 = t324;

    // 0x18084c1d5: xor r14, rax
    r14 = t325;

    // 0x18084c1d8: sub r14, rsi
    r14 = v9602;

    // 0x18084c1db: sub r14, r10
    r14 = v9609;

    // 0x18084c1e8: add rdx, r14
    rdx = t326;

    // 0x18084c1f5: mov rax, qword ptr [rbp - 0xc0]
    rax = v7536;

    // 0x18084c1fc: mov r8, rax
    r8 = v9637;

    // 0x18084c206: mov rcx, r8
    rcx = v9648;

    // 0x18084c20d: mov r9, r8
    r9 = v9648;

    // 0x18084c224: mov r12, rax
    r12 = v9637;

    // 0x18084c227: mov rbx, rax
    rbx = v9637;

    // 0x18084c231: mov rcx, r12
    rcx = v9697;

    // 0x18084c238: mov r15, r12
    r15 = v9697;

    // 0x18084c25a: mov r14, rax
    r14 = v9637;

    // 0x18084c264: mov rcx, r14
    rcx = v9759;

    // 0x18084c26b: mov r12, r14
    r12 = v9759;

    // 0x18084c2a0: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7916;

    // 0x18084c2ae: add r14, rsi
    r14 = v9214;

    // 0x18084c2bb: sub r15, r14
    r15 = v9849;

    // 0x18084c2e1: mov rax, rbx
    rax = v9688;

    // 0x18084c2eb: mov rcx, rax
    rcx = v9903;

    // 0x18084c2f2: mov r12, rax
    r12 = v9903;

    // 0x18084c321: mov r12, rcx
    r12 = v9966;

    // 0x18084c32e: mov r8, rbx
    r8 = v9688;

    // 0x18084c338: mov rcx, r8
    rcx = v9986;

    // 0x18084c33f: mov r11, r8
    r11 = v9986;

    // 0x18084c353: sub r11, rsi
    r11 = v10026;

    // 0x18084c356: sub r11, r10
    r11 = v10033;

    // 0x18084c359: sub r11, rdx
    r11 = v10041;

    // 0x18084c35c: sub r11, r15
    r11 = v10049;

    // 0x18084c36c: add r14, qword ptr [rbp - 0x110]
    r14 = v7391;

    // 0x18084c373: add r14, r15
    r14 = v10075;

    // 0x18084c387: add rcx, rax
    rcx = v10093;

    // 0x18084c39e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7404;

    // 0x18084c3a2: sub rcx, rax
    rcx = t327;

    // 0x18084c3af: add rdx, rcx
    rdx = t328;

    // 0x18084c3cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7417;

    // 0x18084c3d1: imul rax, rcx
    rax = t329;

    // 0x18084c3df: imul rdx, rcx
    rdx = t330;

    // 0x18084c3e3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7521;

    // 0x18084c3e7: sub rcx, rbx
    rcx = t331;

    // 0x18084c3ea: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8676;

    // 0x18084c3f1: mov r9, rdi
    r9 = v10198;

    // 0x18084c3f8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7740;

    // 0x18084c3fc: sub rsi, r9
    rsi = v10206;

    // 0x18084c3ff: add rax, rsi
    rax = t332;

    // 0x18084c402: mov r8, rsi
    r8 = v10208;

    // 0x18084c405: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8915;

    // 0x18084c410: sub rcx, r9
    rcx = v10190;

    // 0x18084c413: sub rcx, rax
    rcx = v10232;

    // 0x18084c416: add rdx, r8
    rdx = t333;

    // 0x18084c419: mov rsi, rcx
    rsi = v10240;

    // 0x18084c41c: mov r14, qword ptr [rbp - 0x18]
    r14 = v9064;

    // 0x18084c424: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8545;

    // 0x18084c42b: sub r8, rbx
    r8 = t334;

    // 0x18084c42e: sub r8, rax
    r8 = v10266;

    // 0x18084c431: sub r8, r9
    r8 = v10274;

    // 0x18084c434: sub r8, rsi
    r8 = v10282;

    // 0x18084c437: mov r15, qword ptr [rbp - 0x38]
    r15 = v9414;

    // 0x18084c43f: sub rdx, rax
    rdx = v10248;

    // 0x18084c442: sub rdx, rsi
    rdx = v10304;

    // 0x18084c445: add rsi, r8
    rsi = v10300;

    // 0x18084c448: sub rdx, r8
    rdx = v10312;

    // 0x18084c44b: add r9, rbx
    r9 = v10188;

    // 0x18084c44e: add r9, rax
    r9 = v10336;

    // 0x18084c451: sub rcx, rsi
    rcx = v10240;

    // 0x18084c454: add r9, rsi
    r9 = v10344;

    // 0x18084c457: mov rax, rcx
    rax = v10352;

    // 0x18084c45a: mov r13, qword ptr [rbp - 8]
    r13 = v9531;

    // 0x18084c462: sub rdx, rax
    rdx = v10328;

    // 0x18084c465: sub rcx, rax
    rcx = v10352;

    // 0x18084c468: add r9, rax
    r9 = v10360;

    // 0x18084c46b: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v9859;

    // 0x18084c476: sub rcx, rdx
    rcx = v10384;

    // 0x18084c479: add r9, rdx
    r9 = v10392;

    // 0x18084c480: add r9, rcx
    r9 = v10414;

    // 0x18084c491: mov rax, qword ptr [rbp - 0x80]
    rax = v7443;

    // 0x18084c499: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8005;

    // 0x18084c49d: sub rax, rcx
    rax = v10447;

    // 0x18084c4a0: mov r8, r14
    r8 = v10258;

    // 0x18084c4a3: or r8, r10
    r8 = v10226;

    // 0x18084c4ad: or r8, rdi
    r8 = v10198;

    // 0x18084c4be: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7495;

    // 0x18084c4c2: imul r9, rsi
    r9 = t335;

    // 0x18084c4cd: mov r10d, r9d
    r10 = t336;

    // 0x18084c4d4: sub r10, r9
    r10 = v10514;

    // 0x18084c4db: add r8, r10
    r8 = v10526;

    // 0x18084c4de: sub rax, r8
    rax = v10455;

    // 0x18084c4e1: sub rdx, r9
    rdx = v10449;

    // 0x18084c4e4: sub rdx, r10
    rdx = v10546;

    // 0x18084c4e7: add r10, r9
    r10 = v10516;

    // 0x18084c4ea: mov r8, rax
    r8 = v10538;

    // 0x18084c4f1: mov rcx, r13
    rcx = v10370;

    // 0x18084c4f4: sub rdx, r8
    rdx = v10554;

    // 0x18084c4f7: sub rax, r8
    rax = v10538;

    // 0x18084c4fa: add r10, r8
    r10 = v10572;

    // 0x18084c4fd: mov r8, rbx
    r8 = v10400;

    // 0x18084c504: sub rax, rdx
    rax = v10586;

    // 0x18084c507: add r10, rdx
    r10 = v10604;

    // 0x18084c50a: mov r13, r12
    r13 = v9973;

    // 0x18084c511: add r10, rax
    r10 = v10626;

    // 0x18084c522: mov r10, qword ptr [rbp - 0x88]
    r10 = v7456;

    // 0x18084c53b: sub r10, rsi
    r10 = t337;

    // 0x18084c542: lea r12, [rsi + rdi]
    r12 = v10496;

    // 0x18084c546: sub r9, r12
    r9 = t338;

    // 0x18084c551: add rdi, r9
    rdi = v10685;

    // 0x18084c554: mov rbx, r9
    rbx = v10685;

    // 0x18084c557: sub r10, rdi
    r10 = v10663;

    // 0x18084c55a: mov rax, qword ptr [rbp - 0x20]
    rax = v7181;

    // 0x18084c566: mov rax, rdx
    rax = v10713;

    // 0x18084c569: or rax, qword ptr [rbp - 0x10]
    rax = v7209;

    // 0x18084c56d: mov r9, r13
    r9 = v10624;

    // 0x18084c577: or r9, r8
    r9 = v10602;

    // 0x18084c57a: mov rsi, r8
    rsi = v10602;

    // 0x18084c57d: mov r14, rax
    r14 = v10722;

    // 0x18084c580: or r14, rcx
    r14 = v10751;

    // 0x18084c583: or r14, r9
    r14 = v10753;

    // 0x18084c586: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10145;

    // 0x18084c58a: imul rdi, r14
    rdi = v10767;

    // 0x18084c58e: add rdi, r11
    rdi = t339;

    // 0x18084c595: mov r8, r10
    r8 = v10699;

    // 0x18084c59d: sub r11, r12
    r11 = t340;

    // 0x18084c5a0: sub r11, rbx
    r11 = v10798;

    // 0x18084c5a3: sub r11, r8
    r11 = v10806;

    // 0x18084c5a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9414;

    // 0x18084c5ae: sub r15, r12
    r15 = t338;

    // 0x18084c5b1: sub r15, rbx
    r15 = v10828;

    // 0x18084c5b4: sub r15, r8
    r15 = v10836;

    // 0x18084c5b7: add r8, r11
    r8 = v10824;

    // 0x18084c5ba: sub r15, r11
    r15 = v10844;

    // 0x18084c5bd: add rbx, r12
    rbx = v10675;

    // 0x18084c5c0: sub r10, r8
    r10 = v10699;

    // 0x18084c5c3: add rbx, r8
    rbx = v10868;

    // 0x18084c5c6: mov r8, r10
    r8 = v10876;

    // 0x18084c5c9: mov rdi, qword ptr [rbp - 8]
    rdi = v9531;

    // 0x18084c5d1: sub r15, r8
    r15 = v10860;

    // 0x18084c5d4: sub r10, r8
    r10 = v10876;

    // 0x18084c5d7: add rbx, r8
    rbx = v10884;

    // 0x18084c5de: sub r10, r15
    r10 = v10908;

    // 0x18084c5e1: add rbx, r15
    rbx = v10916;

    // 0x18084c5e8: add rbx, r10
    rbx = v10936;

    // 0x18084c5f2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v9040;

    // 0x18084c600: mov r10, qword ptr [rbp - 0xe0]
    r10 = v7469;

    // 0x18084c607: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7630;

    // 0x18084c60e: sub r10, r11
    r10 = v10976;

    // 0x18084c611: or rcx, rdi
    rcx = v10894;

    // 0x18084c614: or rcx, r9
    rcx = v10742;

    // 0x18084c617: mov r15, rcx
    r15 = v10995;

    // 0x18084c61a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7299;

    // 0x18084c621: or rdx, r8
    rdx = v11004;

    // 0x18084c628: setne bl
    rbx = t341;

    // 0x18084c636: or rcx, r15
    rcx = v11033;

    // 0x18084c640: mov rsi, r10
    rsi = v10980;

    // 0x18084c647: add rsi, r11
    rsi = v10978;

    // 0x18084c651: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7863;

    // 0x18084c658: sub rsi, qword ptr [rbp - 0x70]
    rsi = t342;

    // 0x18084c65c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9507;

    // 0x18084c663: or rdi, qword ptr [rbp - 0x138]
    rdi = t343;

    // 0x18084c66a: imul rsi, r14
    rsi = v11085;

    // 0x18084c66e: add rsi, qword ptr [rbp - 0xb8]
    rsi = t344;

    // 0x18084c67c: or rdi, qword ptr [rbp - 0x140]
    rdi = t345;

    // 0x18084c683: setne bl
    rbx = t346;

    // 0x18084c686: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7209;

    // 0x18084c68a: or dil, bl
    rdi = t347;

    // 0x18084c68d: movzx edi, dil
    rdi = t348;

    // 0x18084c691: and eax, edi
    rax = t349;

    // 0x18084c693: or rax, r9
    rax = v11148;

    // 0x18084c6ab: imul rcx, rax
    rcx = t350;

    // 0x18084c6af: add rcx, qword ptr [rbp - 0x50]
    rcx = t351;

    // 0x18084c6b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7521;

    // 0x18084c6bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v8005;

    // 0x18084c6bf: sub rcx, r8
    rcx = v11198;

    // 0x18084c6c2: imul rcx, r14
    rcx = v11202;

    // 0x18084c6c6: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7482;

    // 0x18084c6cd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8517;

    // 0x18084c6d4: sub r9, rsi
    r9 = t352;

    // 0x18084c6d7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8676;

    // 0x18084c6e2: add rcx, r8
    rcx = v11210;

    // 0x18084c6e9: sub r8, rsi
    r8 = t353;

    // 0x18084c6ec: sub r8, rdi
    r8 = v11251;

    // 0x18084c6f7: sub r9, rdi
    r9 = v11218;

    // 0x18084c6fa: add rsi, rdi
    rsi = v11216;

    // 0x18084c6fd: add rsi, r8
    rsi = v11279;

    // 0x18084c700: sub r9, r8
    r9 = v11271;

    // 0x18084c70b: add r9, rsi
    r9 = v11287;

    // 0x18084c71f: imul rcx, qword ptr [rbp - 0x48]
    rcx = t354;

    // 0x18084c724: imul rcx, rax
    rcx = t355;

    // 0x18084c728: add rcx, qword ptr [rbp - 0x128]
    rcx = t356;

    // 0x18084c733: or rdx, r15
    rdx = v11006;

    // 0x18084c736: or rdx, qword ptr [rbp - 0x18]
    rdx = v11366;

    // 0x18084c744: imul rax, rdx
    rax = v11380;

    // 0x18084c755: mov rsi, rcx
    rsi = v11388;

    // 0x18084c762: imul rax, rdx
    rax = v11398;

    // 0x18084c773: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v7523;

    // 0x18084c789: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7181;

    // 0x18084c79d: mov rax, qword ptr [rbp - 0x28]
    rax = v7508;

    // 0x18084c7a1: imul rsi, rax
    rsi = v11450;

    // 0x18084c7ac: imul rdx, rax
    rdx = t357;

    // 0x18084c7bc: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7536;

    // 0x18084c7c8: lea r11d, [rdx + rdi]
    r11 = t358;

    // 0x18084c7cc: and r11d, r15d
    r11 = t359;

    // 0x18084c7cf: mov rax, rdi
    rax = v11488;

    // 0x18084c7d2: mov r14, rdi
    r14 = v11488;

    // 0x18084c7de: mov r8, rdx
    r8 = v11467;

    // 0x18084c7e1: shr r8, 0x19
    r8 = t360;

    // 0x18084c7ea: seta dil
    rdi = t361;

    // 0x18084c7ee: add r8d, edi
    r8 = t362;

    // 0x18084c7f1: lea esi, [r8 + rax]
    rsi = t363;

    // 0x18084c7f5: mov r9d, esi
    r9 = t363;

    // 0x18084c7f8: shl rsi, 0x19
    rsi = t364;

    // 0x18084c7fc: or r11, rsi
    r11 = t365;

    // 0x18084c7ff: and r9d, r15d
    r9 = t366;

    // 0x18084c802: mov rsi, r14
    rsi = v11512;

    // 0x18084c809: shr rdx, 0x32
    rdx = t367;

    // 0x18084c80d: add edx, esi
    rdx = t368;

    // 0x18084c815: seta r10b
    r10 = t369;

    // 0x18084c823: sete r9b
    r9 = t370;

    // 0x18084c827: and r9d, edi
    r9 = t371;

    // 0x18084c82a: or r9d, r10d
    r9 = t372;

    // 0x18084c82d: add r9d, edx
    r9 = t373;

    // 0x18084c830: mov ebx, r9d
    rbx = t373;

    // 0x18084c833: shl r9, 0x32
    r9 = t374;

    // 0x18084c841: and r11, rdx
    r11 = t375;

    // 0x18084c844: or r11, r9
    r11 = t376;

    // 0x18084c847: sar r11, cl
    r11 = t377;

    // 0x18084c854: mov r8, r14
    r8 = v11512;

    // 0x18084c85e: mov rcx, r8
    rcx = v11718;

    // 0x18084c865: mov rdx, r8
    rdx = v11718;

    // 0x18084c87c: mov r10, r14
    r10 = v11512;

    // 0x18084c886: mov rcx, r10
    rcx = v11765;

    // 0x18084c88d: mov r8, r10
    r8 = v11765;

    // 0x18084c8af: mov r9, r14
    r9 = v11512;

    // 0x18084c8b9: mov rcx, r9
    rcx = v11827;

    // 0x18084c8c0: mov r10, r9
    r10 = v11827;

    // 0x18084c8fb: mov r9, r14
    r9 = v11512;

    // 0x18084c905: mov rcx, r9
    rcx = v11910;

    // 0x18084c90c: mov r10, r9
    r10 = v11910;

    // 0x18084c92d: shr ebx, 0xd
    rbx = t378;

    // 0x18084c930: and ebx, 1
    rbx = t379;

    // 0x18084c936: mov edi, r11d
    rdi = t380;

    // 0x18084c939: and edi, r15d
    rdi = t381;

    // 0x18084c997: mov rax, r14
    rax = v11512;

    // 0x18084c9b0: mov edx, r11d
    rdx = t382;

    // 0x18084c9b3: sub edx, eax
    rdx = t382;

    // 0x18084c9b7: mov esi, edx
    rsi = t382;

    // 0x18084c9be: and esi, ecx
    rsi = t383;

    // 0x18084c9cb: mov r8d, edx
    r8 = t382;

    // 0x18084c9ce: sub r8d, ebx
    r8 = t382;

    // 0x18084c9d1: and r8d, ecx
    r8 = t384;

    // 0x18084c9d4: mov r14, r8
    r14 = v12313;

    // 0x18084c9db: mov r15, r11
    r15 = v11700;

    // 0x18084c9de: shr r15, 0x19
    r15 = t385;

    // 0x18084c9e2: mov r13d, r15d
    r13 = t386;

    // 0x18084c9e5: and r13d, ecx
    r13 = t387;

    // 0x18084ca03: lea r8d, [r9 + r15]
    r8 = t388;

    // 0x18084ca07: mov r10d, r8d
    r10 = t388;

    // 0x18084ca0a: and r10d, ecx
    r10 = t389;

    // 0x18084ca26: mov edi, r8d
    rdi = t388;

    // 0x18084ca29: sub edi, esi
    rdi = t388;

    // 0x18084ca2d: mov ecx, edi
    rcx = t388;

    // 0x18084ca2f: and ecx, r12d
    rcx = t390;

    // 0x18084ca32: mov r12d, ecx
    r12 = t390;

    // 0x18084ca3b: shl rdi, 0x19
    rdi = t391;

    // 0x18084ca3f: shr r11, 0x32
    r11 = t392;

    // 0x18084ca4c: mov ecx, r11d
    rcx = t393;

    // 0x18084ca4f: sub ecx, r14d
    rcx = t393;

    // 0x18084ca6c: add r9d, ecx
    r9 = t393;

    // 0x18084ca72: sub r9d, r11d
    r9 = t393;

    // 0x18084ca8d: mov r12, qword ptr [rbp - 0x60]
    r12 = v12313;

    // 0x18084ca91: lea rsi, [r12 + rdi]
    rsi = t394;

    // 0x18084ca95: mov eax, r9d
    rax = t393;

    // 0x18084ca98: sub eax, ebx
    rax = t393;

    // 0x18084ca9a: shl rax, 0x32
    rax = t395;

    // 0x18084caa8: and rsi, rcx
    rsi = t396;

    // 0x18084caab: or rsi, rax
    rsi = t397;

    // 0x18084caae: mov r11, qword ptr [rbp - 0x108]
    r11 = v7566;

    // 0x18084cab5: mov rax, r11
    rax = v12698;

    // 0x18084cab8: sub rax, rsi
    rax = t398;

    // 0x18084cabf: mov rax, r11
    rax = v12698;

    // 0x18084caca: mov rcx, r11
    rcx = v12698;

    // 0x18084cb01: sub edx, r11d
    rdx = t382;

    // 0x18084cb04: sub edx, dword ptr [rbp - 0xa0]
    rdx = t382;

    // 0x18084cb0f: and edx, eax
    rdx = t399;

    // 0x18084cb23: mov r12, qword ptr [rbp - 0x160]
    r12 = v8149;

    // 0x18084cb2a: mov r13, qword ptr [rbp - 0x100]
    r13 = v8517;

    // 0x18084cb49: sub r8d, ecx
    r8 = t388;

    // 0x18084cb4f: add r8d, eax
    r8 = t388;

    // 0x18084cb52: sub r8d, r15d
    r8 = t388;

    // 0x18084cb55: sub r8d, dword ptr [rbp - 0x10]
    r8 = t388;

    // 0x18084cb5e: and ecx, r8d
    rcx = t400;

    // 0x18084cb6c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8238;

    // 0x18084cb7a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8545;

    // 0x18084cb8b: sub r9d, edi
    r9 = t393;

    // 0x18084cb8e: add r9d, eax
    r9 = t393;

    // 0x18084cb91: sub r9d, ebx
    r9 = t393;

    // 0x18084cb94: or r14d, dword ptr [rbp - 0x28]
    r14 = t379;

    // 0x18084cb98: shl r8, 0x19
    r8 = t401;

    // 0x18084cb9c: or rdx, r8
    rdx = t402;

    // 0x18084cba9: and rdx, rax
    rdx = t403;

    // 0x18084cbac: mov ebx, r9d
    rbx = t393;

    // 0x18084cbaf: shl r9, 0x32
    r9 = t404;

    // 0x18084cbb3: or rdx, r9
    rdx = t405;

    // 0x18084cbb6: shr ebx, 0xd
    rbx = t406;

    // 0x18084cbb9: and ebx, 1
    rbx = t407;

    // 0x18084cbc0: xor r11b, r14b
    r11 = t408;

    // 0x18084cbc3: mov eax, r14d
    rax = t379;

    // 0x18084cbc6: xor al, bl
    rax = t409;

    // 0x18084cbc8: and al, r11b
    rax = t410;

    // 0x18084cbcb: mov r15, r11
    r15 = v13106;

    // 0x18084cbd8: mov r9, rdx
    r9 = v13076;

    // 0x18084cbdb: xor r9, r8
    r9 = t411;

    // 0x18084cbde: imul r9, r8
    r9 = t412;

    // 0x18084cbe2: mov rcx, r9
    rcx = v13142;

    // 0x18084cbe5: shr rcx, 0x3c
    rcx = t413;

    // 0x18084cbe9: mov rdi, r9
    rdi = v13142;

    // 0x18084cbec: shr rdi, 0x20
    rdi = t414;

    // 0x18084cbf0: shr rdi, cl
    rdi = t415;

    // 0x18084cbf3: xor al, bl
    rax = t416;

    // 0x18084cbf5: xor rdi, r9
    rdi = t417;

    // 0x18084cbf8: imul rdi, r8
    rdi = t418;

    // 0x18084cc06: mov r9, rdx
    r9 = v13076;

    // 0x18084cc09: xor r9, r8
    r9 = t419;

    // 0x18084cc0c: imul r9, r8
    r9 = t420;

    // 0x18084cc10: mov rcx, r9
    rcx = v13200;

    // 0x18084cc13: shr rcx, 0x3c
    rcx = t421;

    // 0x18084cc17: mov r10, r9
    r10 = v13200;

    // 0x18084cc1a: shr r10, 0x20
    r10 = t422;

    // 0x18084cc1e: shr r10, cl
    r10 = t423;

    // 0x18084cc21: xor r10, r9
    r10 = t424;

    // 0x18084cc24: imul r10, r8
    r10 = t425;

    // 0x18084cc28: xor r10, rdi
    r10 = t426;

    // 0x18084cc35: xor r8, r10
    r8 = t427;

    // 0x18084cc42: mov r10, rdx
    r10 = v13076;

    // 0x18084cc45: xor r10, r9
    r10 = t428;

    // 0x18084cc48: imul r10, r9
    r10 = t429;

    // 0x18084cc4c: mov rcx, r10
    rcx = v13267;

    // 0x18084cc4f: shr rcx, 0x3c
    rcx = t430;

    // 0x18084cc53: mov r11, r10
    r11 = v13267;

    // 0x18084cc56: shr r11, 0x20
    r11 = t431;

    // 0x18084cc5a: shr r11, cl
    r11 = t432;

    // 0x18084cc5d: xor r11, r10
    r11 = t433;

    // 0x18084cc60: imul r11, r9
    r11 = t434;

    // 0x18084cc64: xor r11, rdi
    r11 = t435;

    // 0x18084cc71: xor r9, r11
    r9 = t436;

    // 0x18084cc7e: xor rdx, r10
    rdx = t437;

    // 0x18084cc81: imul rdx, r10
    rdx = t438;

    // 0x18084cc85: mov rcx, rdx
    rcx = v13332;

    // 0x18084cc88: shr rcx, 0x3c
    rcx = t439;

    // 0x18084cc8c: mov r11, rdx
    r11 = v13332;

    // 0x18084cc8f: shr r11, 0x20
    r11 = t440;

    // 0x18084cc93: shr r11, cl
    r11 = t441;

    // 0x18084cc96: or r9, r8
    r9 = t442;

    // 0x18084cc99: xor r11, rdx
    r11 = t443;

    // 0x18084cc9c: imul r11, r10
    r11 = t444;

    // 0x18084cca0: xor r11, rdi
    r11 = t445;

    // 0x18084ccad: xor rcx, r11
    rcx = t446;

    // 0x18084ccb0: or rcx, r9
    rcx = t447;

    // 0x18084ccb3: mov r12, qword ptr [rbp - 0x170]
    r12 = v7060;

    // 0x18084ccba: mov r11, qword ptr [rbp - 0x98]
    r11 = v10105;

    // 0x18084ccc5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10773;

    // 0x18084ccce: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10426;

    // 0x18084ccd7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10630;

    // 0x18084cce0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10948;

    // 0x18084ccef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11064;

    // 0x18084ccfe: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11106;

    // 0x18084cd0d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11179;

    // 0x18084cd19: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11318;

    // 0x18084cd28: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11347;

    // 0x18084cd34: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11452;

    // 0x18084cd43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11232;

    // 0x18084cd4f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11414;

    // 0x18084cd5b: not al
    rax = t448;

    // 0x18084cd5d: setne cl
    rcx = t449;

    // 0x18084cd60: and cl, al
    rcx = t450;

    // 0x18084cd62: xor r14b, cl
    r14 = t451;

    // 0x18084cd65: and r14b, r15b
    r14 = t452;

    // 0x18084cd68: xor r14b, cl
    r14 = t453;

    // 0x18084cd6b: movzx eax, r14b
    rax = t454;

    // 0x18084cd6f: and eax, 1
    rax = t455;

    // 0x18084cd72: imul rax, qword ptr [rbp - 0x20]
    rax = t456;

    // 0x18084cd77: lea rcx, [rax + rsi]
    rcx = t457;

    // 0x18084cd85: imul rdx, rcx
    rdx = t458;

    // 0x18084cd89: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7536;

    // 0x18084cd90: sub rsi, rcx
    rsi = t459;

    // 0x18084cd93: add rsi, rax
    rsi = t460;

    // 0x18084cd96: sub rdx, rcx
    rdx = t461;

    // 0x18084cd99: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8915;

    // 0x18084cda4: sub rsi, rdx
    rsi = v13639;

    // 0x18084cda7: mov r8, qword ptr [rbp - 0x18]
    r8 = v9064;

    // 0x18084cdaf: add rsi, rdx
    rsi = v13657;

    // 0x18084cdb2: add rcx, rsi
    rcx = v13629;

    // 0x18084cdbd: add rsi, rcx
    rsi = v13683;

    // 0x18084cdc8: mov rax, qword ptr [rbp - 0x180]
    rax = v7549;

    // 0x18084cdcf: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7694;

    // 0x18084cdd6: sub rax, rcx
    rax = v13722;

    // 0x18084cde1: add rax, rcx
    rax = v13724;

    // 0x18084ce07: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9859;

    // 0x18084ce12: add rax, rcx
    rax = v13759;

    // 0x18084ce27: mov rax, qword ptr [rbp - 0xd0]
    rax = v8676;

    // 0x18084ce32: add rcx, qword ptr [rbp - 0x188]
    rcx = v7430;

    // 0x18084ce51: add rax, rdx
    rax = v13816;

    // 0x18084ce58: sub rdx, rax
    rdx = v13812;

    // 0x18084ce65: add rsi, rdx
    rsi = v13838;

    // 0x18084ce6c: sub rdx, rsi
    rdx = v13830;

    // 0x18084ce79: add rdi, rdx
    rdi = v13860;

    // 0x18084ce81: sub rdx, rdi
    rdx = v13852;

    // 0x18084ce8e: add r8, rdx
    r8 = v13882;

    // 0x18084ce96: sub rdx, r8
    rdx = v13874;

    // 0x18084cea3: add r9, rdx
    r9 = v13904;

    // 0x18084ceaa: sub rdx, r9
    rdx = v13896;

    // 0x18084ceb7: add r10, rdx
    r10 = v13926;

    // 0x18084cec2: add rax, rcx
    rax = v13802;

    // 0x18084cec5: add rax, rsi
    rax = v13940;

    // 0x18084cec8: add rax, rdi
    rax = v13948;

    // 0x18084cecb: add rax, r8
    rax = v13956;

    // 0x18084cece: add rax, r9
    rax = v13964;

    // 0x18084ced1: add rax, r10
    rax = v13972;

    // 0x18084ceeb: pop rbp
    rbp = v6424;

    // 0x1803eb149: mov rsp, r12
    rsp = v13402;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13417;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13430;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13443;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13456;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13469;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6442;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13482;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13508;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13521;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13534;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13547;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13560;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13703;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6424;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13738;

    // 0x180019c50: mov r15, r8
    r15 = v14038;

    // 0x180019c53: mov rbp, rdx
    rbp = v14048;

    // 0x180019c56: mov rsi, rcx
    rsi = v14046;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v9000;

    // 0x180019c6b: mov rdi, r9
    rdi = v14060;

    // 0x180019c6e: imul rdi, rdx
    rdi = t462;

    // 0x180019c72: mov r8, rdi
    r8 = v14226;

    // 0x180019c75: shr r8, 0x20
    r8 = t463;

    // 0x180019c79: mov rcx, rdi
    rcx = v14226;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t464;

    // 0x180019c80: shr r8, cl
    r8 = t465;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v14265;

    // 0x180019c97: sub rcx, r12
    rcx = v14267;

    // 0x180019ca3: xor rdi, r8
    rdi = t466;

    // 0x180019ca6: imul rdi, rdx
    rdi = t467;

    // 0x180019caa: xor rdi, r9
    rdi = t468;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v14263;

    // 0x180019cb8: sub rcx, r13
    rcx = v14317;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v14220;

    // 0x180019cc4: sub rax, r13
    rax = v14265;

    // 0x180019cd1: imul rcx, rdi
    rcx = t469;

    // 0x180019cdf: xor r15, rcx
    r15 = t470;

    // 0x180019ce7: mov rbp, rax
    rbp = v14340;

    // 0x180019cea: mov ecx, r15d
    rcx = t471;

    // 0x180019cfa: imul rcx, rdi
    rcx = t472;

    // 0x180019d08: xor rdx, rcx
    rdx = t473;

    // 0x180019d0b: mov rcx, rdx
    rcx = v14394;

    // 0x180019d0e: xor rcx, rbp
    rcx = v14401;

    // 0x180019d11: add rbp, rax
    rbp = v14340;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v14338;

    // 0x180019d23: cmova rbp, rdx
    rbp = t474;

    // 0x180019d31: imul rax, rdi
    rax = t475;

    // 0x180019d44: xor rcx, r9
    rcx = t476;

    // 0x180019d47: xor rcx, rax
    rcx = t477;

    // 0x180019d54: imul rax, rdi
    rax = t478;

    // 0x180019d5f: sub r8, rax
    r8 = t479;

    // 0x180019d62: mov rdx, rbp
    rdx = v14447;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t501;
    *(uint8_t*)0x7fff001feebe = t502;
    *(uint8_t*)0x7fff001feebd = t503;
    *(uint8_t*)0x7fff001feebc = t504;
    *(uint8_t*)0x7fff001feebb = t505;
    *(uint8_t*)0x7fff001feeba = t506;
    *(uint8_t*)0x7fff001feeb9 = t507;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t508;
    *(uint8_t*)0x7fff001feec6 = t509;
    *(uint8_t*)0x7fff001feec5 = t510;
    *(uint8_t*)0x7fff001feec4 = t511;
    *(uint8_t*)0x7fff001feec3 = t512;
    *(uint8_t*)0x7fff001feec2 = t513;
    *(uint8_t*)0x7fff001feec1 = t514;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t515;
    *(uint8_t*)0x7fff001feee6 = t516;
    *(uint8_t*)0x7fff001feee5 = t517;
    *(uint8_t*)0x7fff001feee4 = t518;
    *(uint8_t*)0x7fff001feee3 = t519;
    *(uint8_t*)0x7fff001feee2 = t520;
    *(uint8_t*)0x7fff001feee1 = t521;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t522;
    *(uint8_t*)0x7fff001feefe = t523;
    *(uint8_t*)0x7fff001feefd = t524;
    *(uint8_t*)0x7fff001feefc = t525;
    *(uint8_t*)0x7fff001feefb = t526;
    *(uint8_t*)0x7fff001feefa = t527;
    *(uint8_t*)0x7fff001feef9 = t528;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t543;
    *(uint8_t*)0x7fff001fef66 = t544;
    *(uint8_t*)0x7fff001fef65 = t545;
    *(uint8_t*)0x7fff001fef64 = t546;
    *(uint8_t*)0x7fff001fef63 = t547;
    *(uint8_t*)0x7fff001fef62 = t548;
    *(uint8_t*)0x7fff001fef61 = t549;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t550;
    *(uint8_t*)0x7fff001fef7e = t551;
    *(uint8_t*)0x7fff001fef7d = t552;
    *(uint8_t*)0x7fff001fef7c = t553;
    *(uint8_t*)0x7fff001fef7b = t554;
    *(uint8_t*)0x7fff001fef7a = t555;
    *(uint8_t*)0x7fff001fef79 = t556;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t557;
    *(uint8_t*)0x7fff001fefbe = t558;
    *(uint8_t*)0x7fff001fefbd = t559;
    *(uint8_t*)0x7fff001fefbc = t560;
    *(uint8_t*)0x7fff001fefbb = t561;
    *(uint8_t*)0x7fff001fefba = t562;
    *(uint8_t*)0x7fff001fefb9 = t563;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e2d2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f302a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f302b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18093fb00: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18093fb36: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v2796;

    // 0x18093fb66: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x78e7c7b3960b7ce;

    // 0x18093fb79: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x181225751e3c6c62;

    // 0x18093fb89: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x181225751e3c6c61;

    // 0x18093fb95: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x18093fba3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x18093fc71: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t564;
    *(uint8_t*)0x7fff001fed5e = t565;
    *(uint8_t*)0x7fff001fed5d = t566;
    *(uint8_t*)0x7fff001fed5c = t567;
    *(uint8_t*)0x7fff001fed5b = t568;
    *(uint8_t*)0x7fff001fed5a = t569;
    *(uint8_t*)0x7fff001fed59 = t570;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x18093fcb8: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3245;

    // 0x18093fd01: cmp r10, rax
    *(bytes<0>*)<sym> = t571;

    // 0x18093fd0c: and ecx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x18093fd12: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t573;
    *(uint8_t*)0x7fff001fee2e = t574;
    *(uint8_t*)0x7fff001fee2d = t575;
    *(uint8_t*)0x7fff001fee2c = t576;
    *(uint8_t*)0x7fff001fee2b = t577;
    *(uint8_t*)0x7fff001fee2a = t578;
    *(uint8_t*)0x7fff001fee29 = t579;
    *(uint64_t*)0x7fff001fee28 = v3356;

    // 0x18093fd1d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v3373;

    // 0x18093fd2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5fa0551383800b14;

    // 0x18093fdb9: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3461;

    // 0x18093fdf4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3619;

    // 0x18093fe39: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x14df051055d9bb30;

    // 0x18093fe49: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3727;

    // 0x18093fefc: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3409;

    // 0x18093ff49: cmp r8, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x18093ff7e: movzx ecx, bl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x18093ff81: and r8d, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x18093ff87: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t591;
    *(uint8_t*)0x7fff001fedde = t592;
    *(uint8_t*)0x7fff001feddd = t593;
    *(uint8_t*)0x7fff001feddc = t594;
    *(uint8_t*)0x7fff001feddb = t595;
    *(uint8_t*)0x7fff001fedda = t596;
    *(uint8_t*)0x7fff001fedd9 = t597;
    *(uint64_t*)0x7fff001fedd8 = v4096;

    // 0x18093ffce: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t598;
    *(uint8_t*)0x7fff001fedf6 = t599;
    *(uint8_t*)0x7fff001fedf5 = t600;
    *(uint8_t*)0x7fff001fedf4 = t601;
    *(uint8_t*)0x7fff001fedf3 = t602;
    *(uint8_t*)0x7fff001fedf2 = t603;
    *(uint8_t*)0x7fff001fedf1 = t604;
    *(uint64_t*)0x7fff001fedf0 = v4053;

    // 0x180940062: and ecx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x180940067: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t606;
    *(uint8_t*)0x7fff001fedee = t607;
    *(uint8_t*)0x7fff001feded = t608;
    *(uint8_t*)0x7fff001fedec = t609;
    *(uint8_t*)0x7fff001fedeb = t610;
    *(uint8_t*)0x7fff001fedea = t611;
    *(uint8_t*)0x7fff001fede9 = t612;
    *(uint64_t*)0x7fff001fede8 = v4369;

    // 0x18094006f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4389;

    // 0x180940079: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t613;
    *(uint8_t*)0x7fff001fedae = t614;
    *(uint8_t*)0x7fff001fedad = t615;
    *(uint8_t*)0x7fff001fedac = t616;
    *(uint8_t*)0x7fff001fedab = t617;
    *(uint8_t*)0x7fff001fedaa = t618;
    *(uint8_t*)0x7fff001feda9 = t619;
    *(uint64_t*)0x7fff001feda8 = v4402;

    // 0x180940083: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4422;

    // 0x18094009b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t620;
    *(uint8_t*)0x7fff001fedce = t621;
    *(uint8_t*)0x7fff001fedcd = t622;
    *(uint8_t*)0x7fff001fedcc = t623;
    *(uint8_t*)0x7fff001fedcb = t624;
    *(uint8_t*)0x7fff001fedca = t625;
    *(uint8_t*)0x7fff001fedc9 = t626;
    *(uint64_t*)0x7fff001fedc8 = v4455;

    // 0x1809400de: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1809400ea: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t627;
    *(uint8_t*)0x7fff001fed76 = t628;
    *(uint8_t*)0x7fff001fed75 = t629;
    *(uint8_t*)0x7fff001fed74 = t630;
    *(uint8_t*)0x7fff001fed73 = t631;
    *(uint8_t*)0x7fff001fed72 = t632;
    *(uint8_t*)0x7fff001fed71 = t633;
    *(uint64_t*)0x7fff001fed70 = v4527;

    // 0x1809400f9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t634;
    *(uint8_t*)0x7fff001fed7e = t635;
    *(uint8_t*)0x7fff001fed7d = t636;
    *(uint8_t*)0x7fff001fed7c = t637;
    *(uint8_t*)0x7fff001fed7b = t638;
    *(uint8_t*)0x7fff001fed7a = t639;
    *(uint8_t*)0x7fff001fed79 = t640;
    *(uint64_t*)0x7fff001fed78 = v4542;

    // 0x180940115: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4565;

    // 0x180940120: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t641;
    *(uint8_t*)0x7fff001fedc6 = t642;
    *(uint8_t*)0x7fff001fedc5 = t643;
    *(uint8_t*)0x7fff001fedc4 = t644;
    *(uint8_t*)0x7fff001fedc3 = t645;
    *(uint8_t*)0x7fff001fedc2 = t646;
    *(uint8_t*)0x7fff001fedc1 = t647;
    *(uint64_t*)0x7fff001fedc0 = v4584;

    // 0x180940128: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t648;
    *(uint8_t*)0x7fff001fedb6 = t649;
    *(uint8_t*)0x7fff001fedb5 = t650;
    *(uint8_t*)0x7fff001fedb4 = t651;
    *(uint8_t*)0x7fff001fedb3 = t652;
    *(uint8_t*)0x7fff001fedb2 = t653;
    *(uint8_t*)0x7fff001fedb1 = t654;
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x180940133: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t655;
    *(uint8_t*)0x7fff001feda6 = t656;
    *(uint8_t*)0x7fff001feda5 = t657;
    *(uint8_t*)0x7fff001feda4 = t658;
    *(uint8_t*)0x7fff001feda3 = t659;
    *(uint8_t*)0x7fff001feda2 = t660;
    *(uint8_t*)0x7fff001feda1 = t661;
    *(uint64_t*)0x7fff001feda0 = v4610;

    // 0x180940141: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t662;
    *(uint8_t*)0x7fff001fede6 = t663;
    *(uint8_t*)0x7fff001fede5 = t664;
    *(uint8_t*)0x7fff001fede4 = t665;
    *(uint8_t*)0x7fff001fede3 = t666;
    *(uint8_t*)0x7fff001fede2 = t667;
    *(uint8_t*)0x7fff001fede1 = t668;
    *(uint64_t*)0x7fff001fede0 = v4623;

    // 0x18094014c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4636;

    // 0x18094015a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t669;
    *(uint8_t*)0x7fff001fed86 = t670;
    *(uint8_t*)0x7fff001fed85 = t671;
    *(uint8_t*)0x7fff001fed84 = t672;
    *(uint8_t*)0x7fff001fed83 = t673;
    *(uint8_t*)0x7fff001fed82 = t674;
    *(uint8_t*)0x7fff001fed81 = t675;
    *(uint64_t*)0x7fff001fed80 = v4649;

    // 0x180940161: mov eax, dword ptr [rcx + 0x178]
    *(bytes<0>*)<sym> = t676;

    // 0x180940167: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t677;
    *(uint8_t*)0x7fff001fed96 = t678;
    *(uint8_t*)0x7fff001fed95 = t679;
    *(uint8_t*)0x7fff001fed94 = t680;
    *(uint8_t*)0x7fff001fed93 = t561;
    *(uint8_t*)0x7fff001fed92 = t562;
    *(uint8_t*)0x7fff001fed91 = t563;
    *(uint64_t*)0x7fff001fed90 = v4663;

    // 0x180940192: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff107 = t681;
    *(uint8_t*)0x7fff001ff106 = t682;
    *(uint8_t*)0x7fff001ff105 = t683;
    *(uint8_t*)0x7fff001ff104 = t684;
    *(uint8_t*)0x7fff001ff103 = t685;
    *(uint8_t*)0x7fff001ff102 = t686;
    *(uint8_t*)0x7fff001ff101 = t687;
    *(uint64_t*)0x7fff001ff100 = v4686;

    // 0x1809402dc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t688;
    *(uint8_t*)0x7fff001fee2e = t689;
    *(uint8_t*)0x7fff001fee2d = t690;
    *(uint8_t*)0x7fff001fee2c = t691;
    *(uint8_t*)0x7fff001fee2b = t692;
    *(uint8_t*)0x7fff001fee2a = t693;
    *(uint8_t*)0x7fff001fee29 = t694;
    *(uint64_t*)0x7fff001fee28 = v5089;

    // 0x180940308: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5124;

    // 0x180940368: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v5089;

    // 0x18094036b: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t695;
    *(uint8_t*)0x7fff001fee7e = t696;
    *(uint8_t*)0x7fff001fee7d = t697;
    *(uint8_t*)0x7fff001fee7c = t698;
    *(uint8_t*)0x7fff001fee7b = t699;
    *(uint8_t*)0x7fff001fee7a = t700;
    *(uint8_t*)0x7fff001fee79 = t701;
    *(uint64_t*)0x7fff001fee78 = v5254;

    // 0x1809403d0: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t702;
    *(uint8_t*)0x7fff001feebe = t703;
    *(uint8_t*)0x7fff001feebd = t704;
    *(uint8_t*)0x7fff001feebc = t705;
    *(uint8_t*)0x7fff001feebb = t706;
    *(uint8_t*)0x7fff001feeba = t707;
    *(uint8_t*)0x7fff001feeb9 = t708;
    *(uint64_t*)0x7fff001feeb8 = v5394;

    // 0x18094042a: mov edi, eax
    *(bytes<0>*)<sym> = t709;

    // 0x18094042c: and edi, 0x3fff
    *(bytes<0>*)<sym> = t710;

    // 0x180940432: add edi, edi
    *(bytes<0>*)<sym> = t711;

    // 0x180940434: mov r11d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x180940437: and r11d, 0x7ffc000
    *(bytes<0>*)<sym> = t712;

    // 0x18094043e: lea r11d, [rdi + r11*2]
    *(bytes<0>*)<sym> = t713;

    // 0x180940442: shr eax, 0x1b
    *(bytes<0>*)<sym> = t714;

    // 0x180940445: and eax, 0xf
    *(bytes<0>*)<sym> = t715;

    // 0x18094044b: cmp edi, r11d
    *(bytes<0>*)<sym> = t716;

    // 0x180940452: add r12d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x180940455: shl r12d, 0x1c
    *(bytes<0>*)<sym> = t718;

    // 0x180940459: or r12d, r11d
    *(bytes<0>*)<sym> = t719;

    // 0x180940499: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t720;
    *(uint8_t*)0x7fff001feec6 = t721;
    *(uint8_t*)0x7fff001feec5 = t722;
    *(uint8_t*)0x7fff001feec4 = t723;
    *(uint8_t*)0x7fff001feec3 = t724;
    *(uint8_t*)0x7fff001feec2 = t725;
    *(uint8_t*)0x7fff001feec1 = t726;
    *(uint64_t*)0x7fff001feec0 = v5644;

    // 0x1809404f8: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t727;
    *(uint8_t*)0x7fff001feee6 = t728;
    *(uint8_t*)0x7fff001feee5 = t729;
    *(uint8_t*)0x7fff001feee4 = t730;
    *(uint8_t*)0x7fff001feee3 = t731;
    *(uint8_t*)0x7fff001feee2 = t732;
    *(uint8_t*)0x7fff001feee1 = t733;
    *(uint64_t*)0x7fff001feee0 = v5751;

    // 0x180940507: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t734;
    *(uint8_t*)0x7fff001fef0e = t735;
    *(uint8_t*)0x7fff001fef0d = t736;
    *(uint8_t*)0x7fff001fef0c = t737;
    *(uint8_t*)0x7fff001fef0b = t738;
    *(uint8_t*)0x7fff001fef0a = t739;
    *(uint8_t*)0x7fff001fef09 = t740;
    *(uint64_t*)0x7fff001fef08 = v5770;

    // 0x180940516: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t741;
    *(uint8_t*)0x7fff001fef36 = t742;
    *(uint8_t*)0x7fff001fef35 = t743;
    *(uint8_t*)0x7fff001fef34 = t744;
    *(uint8_t*)0x7fff001fef33 = t745;
    *(uint8_t*)0x7fff001fef32 = t746;
    *(uint8_t*)0x7fff001fef31 = t747;
    *(uint64_t*)0x7fff001fef30 = v5783;

    // 0x18094053a: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t748;
    *(uint8_t*)0x7fff001fef3e = t749;
    *(uint8_t*)0x7fff001fef3d = t750;
    *(uint8_t*)0x7fff001fef3c = t751;
    *(uint8_t*)0x7fff001fef3b = t752;
    *(uint8_t*)0x7fff001fef3a = t753;
    *(uint8_t*)0x7fff001fef39 = t754;
    *(uint64_t*)0x7fff001fef38 = v5808;

    // 0x18094055e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t755;
    *(uint8_t*)0x7fff001fef7e = t756;
    *(uint8_t*)0x7fff001fef7d = t757;
    *(uint8_t*)0x7fff001fef7c = t758;
    *(uint8_t*)0x7fff001fef7b = t759;
    *(uint8_t*)0x7fff001fef7a = t760;
    *(uint8_t*)0x7fff001fef79 = t761;
    *(uint64_t*)0x7fff001fef78 = v5839;

    // 0x180940588: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5890;

    // 0x1809405b2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t762;
    *(uint8_t*)0x7fff001fefde = t763;
    *(uint8_t*)0x7fff001fefdd = t764;
    *(uint8_t*)0x7fff001fefdc = t765;
    *(uint8_t*)0x7fff001fefdb = t766;
    *(uint8_t*)0x7fff001fefda = t767;
    *(uint8_t*)0x7fff001fefd9 = t768;
    *(uint64_t*)0x7fff001fefd8 = v5933;

    // 0x1800153a8: push r15
    *(uint8_t*)0x7fff001feff7 = t769;
    *(uint8_t*)0x7fff001feff6 = t770;
    *(uint8_t*)0x7fff001feff5 = t771;
    *(uint8_t*)0x7fff001feff4 = t772;
    *(uint8_t*)0x7fff001feff3 = t773;
    *(uint8_t*)0x7fff001feff2 = t774;
    *(uint8_t*)0x7fff001feff1 = t775;
    *(uint64_t*)0x7fff001feff0 = v6172;

    // 0x1800153aa: push r14
    *(uint8_t*)0x7fff001fefef = t776;
    *(uint8_t*)0x7fff001fefee = t777;
    *(uint8_t*)0x7fff001fefed = t778;
    *(uint8_t*)0x7fff001fefec = t779;
    *(uint8_t*)0x7fff001fefeb = t780;
    *(uint8_t*)0x7fff001fefea = t781;
    *(uint8_t*)0x7fff001fefe9 = t782;
    *(uint64_t*)0x7fff001fefe8 = v6176;

    // 0x1800153ac: push r13
    *(uint8_t*)0x7fff001fefe7 = t783;
    *(uint8_t*)0x7fff001fefe6 = t784;
    *(uint8_t*)0x7fff001fefe5 = t785;
    *(uint8_t*)0x7fff001fefe4 = t786;
    *(uint8_t*)0x7fff001fefe3 = t787;
    *(uint8_t*)0x7fff001fefe2 = t788;
    *(uint8_t*)0x7fff001fefe1 = t789;
    *(uint64_t*)0x7fff001fefe0 = v6196;

    // 0x1800153ae: push r12
    *(uint8_t*)0x7fff001fefdf = t790;
    *(uint8_t*)0x7fff001fefde = t791;
    *(uint8_t*)0x7fff001fefdd = t792;
    *(uint8_t*)0x7fff001fefdc = t793;
    *(uint8_t*)0x7fff001fefdb = t794;
    *(uint8_t*)0x7fff001fefda = t795;
    *(uint8_t*)0x7fff001fefd9 = t796;
    *(uint64_t*)0x7fff001fefd8 = v6186;

    // 0x1800153b0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t797;
    *(uint8_t*)0x7fff001fefd6 = t798;
    *(uint8_t*)0x7fff001fefd5 = t799;
    *(uint8_t*)0x7fff001fefd4 = t800;
    *(uint8_t*)0x7fff001fefd3 = t801;
    *(uint8_t*)0x7fff001fefd2 = t802;
    *(uint8_t*)0x7fff001fefd1 = t803;
    *(uint64_t*)0x7fff001fefd0 = v6192;

    // 0x1800153b1: push rdi
    *(uint8_t*)0x7fff001fefcf = t804;
    *(uint8_t*)0x7fff001fefce = t805;
    *(uint8_t*)0x7fff001fefcd = t806;
    *(uint8_t*)0x7fff001fefcc = t807;
    *(uint8_t*)0x7fff001fefcb = t808;
    *(uint8_t*)0x7fff001fefca = t809;
    *(uint8_t*)0x7fff001fefc9 = t810;
    *(uint64_t*)0x7fff001fefc8 = v6150;

    // 0x1800153b2: push rbp
    *(uint8_t*)0x7fff001fefc7 = t811;
    *(uint8_t*)0x7fff001fefc6 = t812;
    *(uint8_t*)0x7fff001fefc5 = t813;
    *(uint8_t*)0x7fff001fefc4 = t814;
    *(uint8_t*)0x7fff001fefc3 = t815;
    *(uint8_t*)0x7fff001fefc2 = t816;
    *(uint8_t*)0x7fff001fefc1 = t817;
    *(uint64_t*)0x7fff001fefc0 = v6206;

    // 0x1800153b3: push rbx
    *(uint8_t*)0x7fff001fefbf = t818;
    *(uint8_t*)0x7fff001fefbe = t819;
    *(uint8_t*)0x7fff001fefbd = t820;
    *(uint8_t*)0x7fff001fefbc = t821;
    *(uint8_t*)0x7fff001fefbb = t822;
    *(uint8_t*)0x7fff001fefba = t823;
    *(uint8_t*)0x7fff001fefb9 = t824;
    *(uint64_t*)0x7fff001fefb8 = v6184;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t825;
    *(uint8_t*)0x7fff001fee4e = t826;
    *(uint8_t*)0x7fff001fee4d = t827;
    *(uint8_t*)0x7fff001fee4c = t828;
    *(uint8_t*)0x7fff001fee4b = t829;
    *(uint8_t*)0x7fff001fee4a = t830;
    *(uint8_t*)0x7fff001fee49 = t831;
    *(uint64_t*)0x7fff001fee48 = v6427;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6336;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6496;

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
    *(uint8_t*)0x7fff001fee7f = t832;
    *(uint8_t*)0x7fff001fee7e = t833;
    *(uint8_t*)0x7fff001fee7d = t834;
    *(uint8_t*)0x7fff001fee7c = t835;
    *(uint8_t*)0x7fff001fee7b = t836;
    *(uint8_t*)0x7fff001fee7a = t837;
    *(uint8_t*)0x7fff001fee79 = t838;
    *(uint64_t*)0x7fff001fee78 = v6156;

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
    *(uint64_t*)0x7fff001fee28 = v6510;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t839;
    *(uint8_t*)0x7fff001fee26 = t840;
    *(uint8_t*)0x7fff001fee25 = t841;
    *(uint8_t*)0x7fff001fee24 = t842;
    *(uint8_t*)0x7fff001fee23 = t843;
    *(uint8_t*)0x7fff001fee22 = t844;
    *(uint8_t*)0x7fff001fee21 = t845;
    *(uint64_t*)0x7fff001fee20 = v6421;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6621;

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
    *(uint64_t*)0x7fff001feeb8 = v6389;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6387;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v6168;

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
    *(uint8_t*)0x7fff001feee7 = t846;
    *(uint8_t*)0x7fff001feee6 = t847;
    *(uint8_t*)0x7fff001feee5 = t848;
    *(uint8_t*)0x7fff001feee4 = t849;
    *(uint8_t*)0x7fff001feee3 = t850;
    *(uint8_t*)0x7fff001feee2 = t851;
    *(uint8_t*)0x7fff001feee1 = t852;
    *(uint64_t*)0x7fff001feee0 = v6442;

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
    *(uint8_t*)0x7fff001feeff = t853;
    *(uint8_t*)0x7fff001feefe = t854;
    *(uint8_t*)0x7fff001feefd = t855;
    *(uint8_t*)0x7fff001feefc = t856;
    *(uint8_t*)0x7fff001feefb = t857;
    *(uint8_t*)0x7fff001feefa = t858;
    *(uint8_t*)0x7fff001feef9 = t859;
    *(uint64_t*)0x7fff001feef8 = v6439;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6637;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v6785;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t860;
    *(uint8_t*)0x7fff001fef0e = t861;
    *(uint8_t*)0x7fff001fef0d = t862;
    *(uint8_t*)0x7fff001fef0c = t863;
    *(uint8_t*)0x7fff001fef0b = t864;
    *(uint8_t*)0x7fff001fef0a = t865;
    *(uint8_t*)0x7fff001fef09 = t866;
    *(uint64_t*)0x7fff001fef08 = v6178;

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
    *(uint8_t*)0x7fff001fef37 = t867;
    *(uint8_t*)0x7fff001fef36 = t868;
    *(uint8_t*)0x7fff001fef35 = t869;
    *(uint8_t*)0x7fff001fef34 = t870;
    *(uint8_t*)0x7fff001fef33 = t871;
    *(uint8_t*)0x7fff001fef32 = t872;
    *(uint8_t*)0x7fff001fef31 = t873;
    *(uint64_t*)0x7fff001fef30 = v6634;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t874;
    *(uint8_t*)0x7fff001fef3e = t875;
    *(uint8_t*)0x7fff001fef3d = t876;
    *(uint8_t*)0x7fff001fef3c = t877;
    *(uint8_t*)0x7fff001fef3b = t878;
    *(uint8_t*)0x7fff001fef3a = t879;
    *(uint8_t*)0x7fff001fef39 = t880;
    *(uint64_t*)0x7fff001fef38 = v6433;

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
    *(uint8_t*)0x7fff001fef67 = t881;
    *(uint8_t*)0x7fff001fef66 = t882;
    *(uint8_t*)0x7fff001fef65 = t883;
    *(uint8_t*)0x7fff001fef64 = t884;
    *(uint8_t*)0x7fff001fef63 = t885;
    *(uint8_t*)0x7fff001fef62 = t886;
    *(uint8_t*)0x7fff001fef61 = t887;
    *(uint64_t*)0x7fff001fef60 = v6430;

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
    *(uint8_t*)0x7fff001fef7f = t888;
    *(uint8_t*)0x7fff001fef7e = t889;
    *(uint8_t*)0x7fff001fef7d = t890;
    *(uint8_t*)0x7fff001fef7c = t891;
    *(uint8_t*)0x7fff001fef7b = t892;
    *(uint8_t*)0x7fff001fef7a = t893;
    *(uint8_t*)0x7fff001fef79 = t894;
    *(uint64_t*)0x7fff001fef78 = v6436;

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
    *(uint64_t*)0x7fff001fefb0 = v6798;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t895;
    *(uint8_t*)0x7fff001fefbe = t896;
    *(uint8_t*)0x7fff001fefbd = t897;
    *(uint8_t*)0x7fff001fefbc = t898;
    *(uint8_t*)0x7fff001fefbb = t899;
    *(uint8_t*)0x7fff001fefba = t900;
    *(uint8_t*)0x7fff001fefb9 = t901;
    *(uint64_t*)0x7fff001fefb8 = v6424;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6210;

    // 0x1803ed768: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7064;

    // 0x181724b0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7097;

    // 0x181724b1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7118;

    // 0x18084b971: push rbp
    *(uint8_t*)0x7fff001fee37 = t895;
    *(uint8_t*)0x7fff001fee36 = t896;
    *(uint8_t*)0x7fff001fee35 = t897;
    *(uint8_t*)0x7fff001fee34 = t898;
    *(uint8_t*)0x7fff001fee33 = t899;
    *(uint8_t*)0x7fff001fee32 = t900;
    *(uint8_t*)0x7fff001fee31 = t901;
    *(uint64_t*)0x7fff001fee30 = v6424;

    // 0x18084b9a5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb265277b77224aad;

    // 0x18084b9ab: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7209;

    // 0x18084b9bb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb265277b77224aae;

    // 0x18084b9c1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7239;

    // 0x18084b9d1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf6209fde06a9bd38;

    // 0x18084b9d8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7269;

    // 0x18084b9e9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf6209fde06a9bd37;

    // 0x18084b9f0: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7299;

    // 0x18084ba49: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x7a;
    *(uint8_t*)0x7fff001fed26 = 0x17;
    *(uint8_t*)0x7fff001fed25 = 0x24;
    *(uint8_t*)0x7fff001fed24 = 0x3d;
    *(uint8_t*)0x7fff001fed23 = 0x9e;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v7391;

    // 0x18084ba55: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t902;
    *(uint8_t*)0x7fff001fee06 = t903;
    *(uint8_t*)0x7fff001fee05 = t904;
    *(uint8_t*)0x7fff001fee04 = t905;
    *(uint8_t*)0x7fff001fee03 = t906;
    *(uint8_t*)0x7fff001fee02 = t907;
    *(uint8_t*)0x7fff001fee01 = t908;
    *(uint64_t*)0x7fff001fee00 = v7404;

    // 0x18084ba5e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t909;
    *(uint8_t*)0x7fff001fedbe = t910;
    *(uint8_t*)0x7fff001fedbd = t911;
    *(uint8_t*)0x7fff001fedbc = t912;
    *(uint8_t*)0x7fff001fedbb = t913;
    *(uint8_t*)0x7fff001fedba = t914;
    *(uint8_t*)0x7fff001fedb9 = t915;
    *(uint64_t*)0x7fff001fedb8 = v7417;

    // 0x18084ba67: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v7430;

    // 0x18084ba73: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7443;

    // 0x18084ba7f: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7456;

    // 0x18084ba8e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7469;

    // 0x18084ba9d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t916;
    *(uint8_t*)0x7fff001fed4e = t917;
    *(uint8_t*)0x7fff001fed4d = t918;
    *(uint8_t*)0x7fff001fed4c = t919;
    *(uint8_t*)0x7fff001fed4b = t920;
    *(uint8_t*)0x7fff001fed4a = t921;
    *(uint8_t*)0x7fff001fed49 = t922;
    *(uint64_t*)0x7fff001fed48 = v7482;

    // 0x18084baac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t923;
    *(uint8_t*)0x7fff001fedee = t924;
    *(uint8_t*)0x7fff001feded = t925;
    *(uint8_t*)0x7fff001fedec = t926;
    *(uint8_t*)0x7fff001fedeb = t927;
    *(uint8_t*)0x7fff001fedea = t928;
    *(uint8_t*)0x7fff001fede9 = t929;
    *(uint64_t*)0x7fff001fede8 = v7495;

    // 0x18084bab8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t930;
    *(uint8_t*)0x7fff001fee0e = t931;
    *(uint8_t*)0x7fff001fee0d = t932;
    *(uint8_t*)0x7fff001fee0c = t933;
    *(uint8_t*)0x7fff001fee0b = t934;
    *(uint8_t*)0x7fff001fee0a = t935;
    *(uint8_t*)0x7fff001fee09 = t936;
    *(uint64_t*)0x7fff001fee08 = v7508;

    // 0x18084bacc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t937;
    *(uint8_t*)0x7fff001fed86 = t938;
    *(uint8_t*)0x7fff001fed85 = t939;
    *(uint8_t*)0x7fff001fed84 = t940;
    *(uint8_t*)0x7fff001fed83 = t941;
    *(uint8_t*)0x7fff001fed82 = t942;
    *(uint8_t*)0x7fff001fed81 = t943;
    *(uint64_t*)0x7fff001fed80 = v7523;

    // 0x18084badb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x94;
    *(uint8_t*)0x7fff001fed76 = 0xd0;
    *(uint8_t*)0x7fff001fed75 = 0x49;
    *(uint8_t*)0x7fff001fed74 = 0xbb;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0x31;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v7536;

    // 0x18084baea: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7549;

    // 0x18084bb07: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7566;

    // 0x18084bb46: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7630;

    // 0x18084bb85: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7694;

    // 0x18084bbac: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t944;
    *(uint8_t*)0x7fff001fedde = t945;
    *(uint8_t*)0x7fff001feddd = t946;
    *(uint8_t*)0x7fff001feddc = t947;
    *(uint8_t*)0x7fff001feddb = t948;
    *(uint8_t*)0x7fff001fedda = t949;
    *(uint8_t*)0x7fff001fedd9 = t950;
    *(uint64_t*)0x7fff001fedd8 = v7521;

    // 0x18084bbb3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t951;
    *(uint8_t*)0x7fff001fedce = t952;
    *(uint8_t*)0x7fff001fedcd = t953;
    *(uint8_t*)0x7fff001fedcc = t954;
    *(uint8_t*)0x7fff001fedcb = t955;
    *(uint8_t*)0x7fff001fedca = t956;
    *(uint8_t*)0x7fff001fedc9 = t957;
    *(uint64_t*)0x7fff001fedc8 = v7740;

    // 0x18084bbf3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7812;

    // 0x18084bc13: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t958;
    *(uint8_t*)0x7fff001fed5e = t959;
    *(uint8_t*)0x7fff001fed5d = t960;
    *(uint8_t*)0x7fff001fed5c = t961;
    *(uint8_t*)0x7fff001fed5b = t962;
    *(uint8_t*)0x7fff001fed5a = t963;
    *(uint8_t*)0x7fff001fed59 = t964;
    *(uint64_t*)0x7fff001fed58 = v7863;

    // 0x18084bc1f: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v7060;

    // 0x18084bc32: cmp r8, r12
    *(bytes<0>*)<sym> = 0x4b96e5205e66eeb2;

    // 0x18084bc68: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7916;

    // 0x18084bca4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v7827;

    // 0x18084bccb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8078;

    // 0x18084bcdc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7181;

    // 0x18084bcfd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xf7;
    *(uint8_t*)0x7fff001fecd6 = 0xa;
    *(uint8_t*)0x7fff001fecd5 = 0xc4;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x92;
    *(uint8_t*)0x7fff001fecd2 = 0x6b;
    *(uint8_t*)0x7fff001fecd1 = 0x6d;
    *(uint64_t*)0x7fff001fecd0 = v8149;

    // 0x18084bd46: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v8191;

    // 0x18084bd4e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x18;
    *(uint8_t*)0x7fff001fecce = 0x1f;
    *(uint8_t*)0x7fff001feccd = 0x13;
    *(uint8_t*)0x7fff001feccc = 0x68;
    *(uint8_t*)0x7fff001feccb = 0xca;
    *(uint8_t*)0x7fff001fecca = 0xac;
    *(uint8_t*)0x7fff001fecc9 = 0x99;
    *(uint64_t*)0x7fff001fecc8 = v8238;

    // 0x18084be06: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8005;

    // 0x18084be3d: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t965;
    *(uint8_t*)0x7fff001fed36 = t966;
    *(uint8_t*)0x7fff001fed35 = t967;
    *(uint8_t*)0x7fff001fed34 = t968;
    *(uint8_t*)0x7fff001fed33 = t969;
    *(uint8_t*)0x7fff001fed32 = t970;
    *(uint8_t*)0x7fff001fed31 = t971;
    *(uint64_t*)0x7fff001fed30 = v8517;

    // 0x18084be55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0x6c;
    *(uint8_t*)0x7fff001fed7c = 0x96;
    *(uint8_t*)0x7fff001fed7b = 0x35;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x53;
    *(uint64_t*)0x7fff001fed78 = v8545;

    // 0x18084be6f: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0xa5;
    *(uint8_t*)0x7fff001fed46 = 0x98;
    *(uint8_t*)0x7fff001fed45 = 0xdb;
    *(uint8_t*)0x7fff001fed44 = 0x6;
    *(uint32_t*)0x7fff001fed44 = 0xa598db06;

    // 0x18084beb5: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd6931aa07ad96ed7;

    // 0x18084bec6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8676;

    // 0x18084bf64: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8851;

    // 0x18084bf7f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x5e;
    *(uint8_t*)0x7fff001fece6 = 0x78;
    *(uint8_t*)0x7fff001fece5 = 0x12;
    *(uint8_t*)0x7fff001fece4 = 0xc2;
    *(uint8_t*)0x7fff001fece3 = 0x80;
    *(uint8_t*)0x7fff001fece2 = 0x6f;
    *(uint8_t*)0x7fff001fece1 = 0xc3;
    *(uint64_t*)0x7fff001fece0 = v8889;

    // 0x18084bf93: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8915;

    // 0x18084bfe7: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9000;

    // 0x18084c005: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x78;
    *(uint8_t*)0x7fff001fecee = 0xb2;
    *(uint8_t*)0x7fff001feced = 0xbb;
    *(uint8_t*)0x7fff001fecec = 0x4c;
    *(uint8_t*)0x7fff001feceb = 0x1;
    *(uint8_t*)0x7fff001fecea = 0xaa;
    *(uint8_t*)0x7fff001fece9 = 0x52;
    *(uint64_t*)0x7fff001fece8 = v9040;

    // 0x18084c01d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9064;

    // 0x18084c0d9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t972;
    *(uint8_t*)0x7fff001fecfe = t973;
    *(uint8_t*)0x7fff001fecfd = t974;
    *(uint8_t*)0x7fff001fecfc = t975;
    *(uint8_t*)0x7fff001fecfb = t976;
    *(uint8_t*)0x7fff001fecfa = t977;
    *(uint8_t*)0x7fff001fecf9 = t978;
    *(uint64_t*)0x7fff001fecf8 = v9293;

    // 0x18084c11f: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t979;
    *(uint8_t*)0x7fff001fecf6 = t980;
    *(uint8_t*)0x7fff001fecf5 = t981;
    *(uint8_t*)0x7fff001fecf4 = t982;
    *(uint8_t*)0x7fff001fecf3 = t983;
    *(uint8_t*)0x7fff001fecf2 = t984;
    *(uint8_t*)0x7fff001fecf1 = t985;
    *(uint64_t*)0x7fff001fecf0 = v9375;

    // 0x18084c13f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9414;

    // 0x18084c18d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t986;
    *(uint8_t*)0x7fff001fed06 = t987;
    *(uint8_t*)0x7fff001fed05 = t988;
    *(uint8_t*)0x7fff001fed04 = t989;
    *(uint8_t*)0x7fff001fed03 = t990;
    *(uint8_t*)0x7fff001fed02 = t991;
    *(uint8_t*)0x7fff001fed01 = t992;
    *(uint64_t*)0x7fff001fed00 = v9507;

    // 0x18084c1a5: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9531;

    // 0x18084c2c2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9859;

    // 0x18084c310: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd05fd5bccc01f32c;

    // 0x18084c38a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x53;
    *(uint8_t*)0x7fff001fed9e = 0x4d;
    *(uint8_t*)0x7fff001fed9d = 0x51;
    *(uint8_t*)0x7fff001fed9c = 0xb4;
    *(uint8_t*)0x7fff001fed9b = 0x74;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0xe4;
    *(uint64_t*)0x7fff001fed98 = v10105;

    // 0x18084c3b2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t993;
    *(uint8_t*)0x7fff001fee06 = t994;
    *(uint8_t*)0x7fff001fee05 = t995;
    *(uint8_t*)0x7fff001fee04 = t996;
    *(uint8_t*)0x7fff001fee03 = t997;
    *(uint8_t*)0x7fff001fee02 = t998;
    *(uint8_t*)0x7fff001fee01 = t999;
    *(uint64_t*)0x7fff001fee00 = v10145;

    // 0x18084c483: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t1000;
    *(uint8_t*)0x7fff001fedbe = t1001;
    *(uint8_t*)0x7fff001fedbd = t1002;
    *(uint8_t*)0x7fff001fedbc = t1003;
    *(uint8_t*)0x7fff001fedbb = t1004;
    *(uint8_t*)0x7fff001fedba = t1005;
    *(uint8_t*)0x7fff001fedb9 = t1006;
    *(uint64_t*)0x7fff001fedb8 = v10426;

    // 0x18084c4a6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10465;

    // 0x18084c4c6: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t1007;
    *(uint8_t*)0x7fff001fed0e = t1008;
    *(uint8_t*)0x7fff001fed0d = t1009;
    *(uint8_t*)0x7fff001fed0c = t1010;
    *(uint8_t*)0x7fff001fed0b = t1011;
    *(uint8_t*)0x7fff001fed0a = t1012;
    *(uint8_t*)0x7fff001fed09 = t1013;
    *(uint64_t*)0x7fff001fed08 = v10498;

    // 0x18084c4cd: mov r10d, r9d
    *(bytes<0>*)<sym> = t1014;

    // 0x18084c514: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10630;

    // 0x18084c570: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10624;

    // 0x18084c591: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t1015;
    *(uint8_t*)0x7fff001fee06 = t1016;
    *(uint8_t*)0x7fff001fee05 = t1017;
    *(uint8_t*)0x7fff001fee04 = t1018;
    *(uint8_t*)0x7fff001fee03 = t1019;
    *(uint8_t*)0x7fff001fee02 = t1020;
    *(uint8_t*)0x7fff001fee01 = t1021;
    *(uint64_t*)0x7fff001fee00 = v10773;

    // 0x18084c5eb: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t1022;
    *(uint8_t*)0x7fff001fedae = t1023;
    *(uint8_t*)0x7fff001fedad = t1024;
    *(uint8_t*)0x7fff001fedac = t1025;
    *(uint8_t*)0x7fff001fedab = t1026;
    *(uint8_t*)0x7fff001fedaa = t1027;
    *(uint8_t*)0x7fff001feda9 = t1028;
    *(uint64_t*)0x7fff001feda8 = v10948;

    // 0x18084c639: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11040;

    // 0x18084c64a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11064;

    // 0x18084c675: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t1029;
    *(uint8_t*)0x7fff001fed5e = t1030;
    *(uint8_t*)0x7fff001fed5d = t1031;
    *(uint8_t*)0x7fff001fed5c = t1032;
    *(uint8_t*)0x7fff001fed5b = t1033;
    *(uint8_t*)0x7fff001fed5a = t1034;
    *(uint8_t*)0x7fff001fed59 = t1035;
    *(uint64_t*)0x7fff001fed58 = v11106;

    // 0x18084c68d: movzx edi, dil
    *(bytes<0>*)<sym> = t1036;
    *(bytes<0>*)<sym> = t1037;

    // 0x18084c691: and eax, edi
    *(bytes<0>*)<sym> = t1038;

    // 0x18084c6b3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1039;
    *(uint8_t*)0x7fff001fede6 = t1040;
    *(uint8_t*)0x7fff001fede5 = t1041;
    *(uint8_t*)0x7fff001fede4 = t1042;
    *(uint8_t*)0x7fff001fede3 = t1043;
    *(uint8_t*)0x7fff001fede2 = t1044;
    *(uint8_t*)0x7fff001fede1 = t1045;
    *(uint64_t*)0x7fff001fede0 = v11179;

    // 0x18084c6e5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1046;
    *(uint8_t*)0x7fff001fedde = t1047;
    *(uint8_t*)0x7fff001feddd = t1048;
    *(uint8_t*)0x7fff001feddc = t1049;
    *(uint8_t*)0x7fff001feddb = t1050;
    *(uint8_t*)0x7fff001fedda = t1051;
    *(uint8_t*)0x7fff001fedd9 = t1052;
    *(uint64_t*)0x7fff001fedd8 = v11232;

    // 0x18084c703: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11002;

    // 0x18084c70e: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t1053;
    *(uint8_t*)0x7fff001fed4e = t1054;
    *(uint8_t*)0x7fff001fed4d = t1055;
    *(uint8_t*)0x7fff001fed4c = t1056;
    *(uint8_t*)0x7fff001fed4b = t1057;
    *(uint8_t*)0x7fff001fed4a = t1058;
    *(uint8_t*)0x7fff001fed49 = t1059;
    *(uint64_t*)0x7fff001fed48 = v11318;

    // 0x18084c72f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1060;
    *(uint8_t*)0x7fff001fedee = t1061;
    *(uint8_t*)0x7fff001feded = t1062;
    *(uint8_t*)0x7fff001fedec = t1063;
    *(uint8_t*)0x7fff001fedeb = t1064;
    *(uint8_t*)0x7fff001fedea = t1065;
    *(uint8_t*)0x7fff001fede9 = t1066;
    *(uint64_t*)0x7fff001fede8 = v11347;

    // 0x18084c77b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1067;
    *(uint8_t*)0x7fff001fedf6 = t1068;
    *(uint8_t*)0x7fff001fedf5 = t1069;
    *(uint8_t*)0x7fff001fedf4 = t1070;
    *(uint8_t*)0x7fff001fedf3 = t1071;
    *(uint8_t*)0x7fff001fedf2 = t1072;
    *(uint8_t*)0x7fff001fedf1 = t1073;
    *(uint64_t*)0x7fff001fedf0 = v11414;

    // 0x18084c7a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t1074;
    *(uint8_t*)0x7fff001fed86 = t1075;
    *(uint8_t*)0x7fff001fed85 = t1076;
    *(uint8_t*)0x7fff001fed84 = t1077;
    *(uint8_t*)0x7fff001fed83 = t1078;
    *(uint8_t*)0x7fff001fed82 = t1079;
    *(uint8_t*)0x7fff001fed81 = t1080;
    *(uint64_t*)0x7fff001fed80 = v11452;

    // 0x18084c7c8: lea r11d, [rdx + rdi]
    *(bytes<0>*)<sym> = t1081;

    // 0x18084c7cc: and r11d, r15d
    *(bytes<0>*)<sym> = t1082;

    // 0x18084c7e7: cmp esi, r11d
    *(bytes<0>*)<sym> = t1083;

    // 0x18084c7ee: add r8d, edi
    *(bytes<0>*)<sym> = t1084;

    // 0x18084c7f1: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t1085;

    // 0x18084c7ff: and r9d, r15d
    *(bytes<0>*)<sym> = t1086;

    // 0x18084c80d: add edx, esi
    *(bytes<0>*)<sym> = t1087;

    // 0x18084c812: cmp ebx, r9d
    *(bytes<0>*)<sym> = t1088;

    // 0x18084c81c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t1089;

    // 0x18084c827: and r9d, edi
    *(bytes<0>*)<sym> = t1090;

    // 0x18084c82a: or r9d, r10d
    *(bytes<0>*)<sym> = t1091;

    // 0x18084c82d: add r9d, edx
    *(bytes<0>*)<sym> = t1092;

    // 0x18084c92d: shr ebx, 0xd
    *(bytes<0>*)<sym> = t1093;

    // 0x18084c930: and ebx, 1
    *(bytes<0>*)<sym> = t1094;

    // 0x18084c933: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t1095;
    *(uint8_t*)0x7fff001fee0a = t1096;
    *(uint8_t*)0x7fff001fee09 = t1097;
    *(uint32_t*)0x7fff001fee08 = v11974;

    // 0x18084c936: mov edi, r11d
    *(bytes<0>*)<sym> = t1098;

    // 0x18084c939: and edi, r15d
    *(bytes<0>*)<sym> = t1099;

    // 0x18084c958: test ecx, ecx
    *(bytes<0>*)<sym> = 0xceee15;

    // 0x18084c96a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18084c978: test r9d, r9d
    *(bytes<0>*)<sym> = 0x1db2276;

    // 0x18084c988: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084c9b0: mov edx, r11d
    *(bytes<0>*)<sym> = t1098;

    // 0x18084c9be: and esi, ecx
    *(bytes<0>*)<sym> = t1100;

    // 0x18084c9c5: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18084c9d1: and r8d, ecx
    *(bytes<0>*)<sym> = t1100;

    // 0x18084c9d7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1101;
    *(uint8_t*)0x7fff001fedd6 = t1102;
    *(uint8_t*)0x7fff001fedd5 = t1103;
    *(uint8_t*)0x7fff001fedd4 = t1104;
    *(uint8_t*)0x7fff001fedd3 = t1105;
    *(uint8_t*)0x7fff001fedd2 = t1106;
    *(uint8_t*)0x7fff001fedd1 = t1107;
    *(uint64_t*)0x7fff001fedd0 = v12313;

    // 0x18084c9e2: mov r13d, r15d
    *(bytes<0>*)<sym> = t1108;

    // 0x18084c9e5: and r13d, ecx
    *(bytes<0>*)<sym> = t1109;

    // 0x18084c9eb: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084c9f8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca03: lea r8d, [r9 + r15]
    *(bytes<0>*)<sym> = t1108;

    // 0x18084ca0a: and r10d, ecx
    *(bytes<0>*)<sym> = t1110;

    // 0x18084ca18: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca1e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12443;

    // 0x18084ca2f: and ecx, r12d
    *(bytes<0>*)<sym> = t1110;

    // 0x18084ca35: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t1111;
    *(uint8_t*)0x7fff001feda2 = t1112;
    *(uint8_t*)0x7fff001feda1 = t1113;
    *(uint32_t*)0x7fff001feda0 = v12478;

    // 0x18084ca46: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca4c: mov ecx, r11d
    *(bytes<0>*)<sym> = t1114;

    // 0x18084ca57: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca62: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca77: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084ca7f: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cabb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1115;
    *(uint8_t*)0x7fff001fee16 = t1116;
    *(uint8_t*)0x7fff001fee15 = t1117;
    *(uint8_t*)0x7fff001fee14 = t1118;
    *(uint8_t*)0x7fff001fee13 = t1119;
    *(uint8_t*)0x7fff001fee12 = t1120;
    *(uint8_t*)0x7fff001fee11 = t1121;
    *(uint64_t*)0x7fff001fee10 = v12702;

    // 0x18084cac6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12723;

    // 0x18084cad9: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084caee: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb0f: and edx, eax
    *(bytes<0>*)<sym> = t1100;

    // 0x18084cb13: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb31: mov qword ptr [r10 + r12], r13
    *(uint8_t*)0x7fff001ff0d7 = t1122;
    *(uint8_t*)0x7fff001ff0d6 = t1123;
    *(uint8_t*)0x7fff001ff0d5 = t1124;
    *(uint8_t*)0x7fff001ff0d4 = t1125;
    *(uint8_t*)0x7fff001ff0d3 = t1126;
    *(uint8_t*)0x7fff001ff0d2 = t1127;
    *(uint8_t*)0x7fff001ff0d1 = t1128;
    *(uint64_t*)0x7fff001ff0d0 = v12880;

    // 0x18084cb3e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb5e: and ecx, r8d
    *(bytes<0>*)<sym> = t1129;

    // 0x18084cb63: cmp dword ptr [rbp - 0x90], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18084cb81: mov dword ptr [rcx + r15], r10d
    *(uint8_t*)0x7fff001fed1b = 0xa5;
    *(uint8_t*)0x7fff001fed1a = 0x98;
    *(uint8_t*)0x7fff001fed19 = 0xdb;
    *(uint8_t*)0x7fff001fed18 = 0x6;
    *(uint32_t*)0x7fff001fed18 = 0xa598db06;

    // 0x18084cbb6: shr ebx, 0xd
    *(bytes<0>*)<sym> = t1130;

    // 0x18084cbb9: and ebx, 1
    *(bytes<0>*)<sym> = t1131;

    // 0x18084ccc1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0x4d;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v13404;

    // 0x18084ccc9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1132;
    *(uint8_t*)0x7fff001fee4e = t1133;
    *(uint8_t*)0x7fff001fee4d = t1134;
    *(uint8_t*)0x7fff001fee4c = t1135;
    *(uint8_t*)0x7fff001fee4b = t1136;
    *(uint8_t*)0x7fff001fee4a = t1137;
    *(uint8_t*)0x7fff001fee49 = t1138;
    *(uint64_t*)0x7fff001fee48 = v13417;

    // 0x18084ccd2: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1139;
    *(uint8_t*)0x7fff001fee7e = t1140;
    *(uint8_t*)0x7fff001fee7d = t1141;
    *(uint8_t*)0x7fff001fee7c = t1142;
    *(uint8_t*)0x7fff001fee7b = t1143;
    *(uint8_t*)0x7fff001fee7a = t1144;
    *(uint8_t*)0x7fff001fee79 = t1145;
    *(uint64_t*)0x7fff001fee78 = v13430;

    // 0x18084ccdb: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v13443;

    // 0x18084cce7: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1146;
    *(uint8_t*)0x7fff001feec6 = t1147;
    *(uint8_t*)0x7fff001feec5 = t1148;
    *(uint8_t*)0x7fff001feec4 = t1149;
    *(uint8_t*)0x7fff001feec3 = t1150;
    *(uint8_t*)0x7fff001feec2 = t1151;
    *(uint8_t*)0x7fff001feec1 = t1152;
    *(uint64_t*)0x7fff001feec0 = v13456;

    // 0x18084ccf6: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13469;

    // 0x18084cd05: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1153;
    *(uint8_t*)0x7fff001feefe = t1154;
    *(uint8_t*)0x7fff001feefd = t1155;
    *(uint8_t*)0x7fff001feefc = t1156;
    *(uint8_t*)0x7fff001feefb = t1157;
    *(uint8_t*)0x7fff001feefa = t1158;
    *(uint8_t*)0x7fff001feef9 = t1159;
    *(uint64_t*)0x7fff001feef8 = v13482;

    // 0x18084cd11: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t1160;
    *(uint8_t*)0x7fff001fef06 = t1161;
    *(uint8_t*)0x7fff001fef05 = t1162;
    *(uint8_t*)0x7fff001fef04 = t1163;
    *(uint8_t*)0x7fff001fef03 = t1164;
    *(uint8_t*)0x7fff001fef02 = t1165;
    *(uint8_t*)0x7fff001fef01 = t1166;
    *(uint64_t*)0x7fff001fef00 = v13495;

    // 0x18084cd20: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1167;
    *(uint8_t*)0x7fff001fef0e = t1168;
    *(uint8_t*)0x7fff001fef0d = t1169;
    *(uint8_t*)0x7fff001fef0c = t1170;
    *(uint8_t*)0x7fff001fef0b = t1171;
    *(uint8_t*)0x7fff001fef0a = t1172;
    *(uint8_t*)0x7fff001fef09 = t1173;
    *(uint64_t*)0x7fff001fef08 = v13508;

    // 0x18084cd2c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1174;
    *(uint8_t*)0x7fff001fef36 = t1175;
    *(uint8_t*)0x7fff001fef35 = t1176;
    *(uint8_t*)0x7fff001fef34 = t1177;
    *(uint8_t*)0x7fff001fef33 = t1178;
    *(uint8_t*)0x7fff001fef32 = t1179;
    *(uint8_t*)0x7fff001fef31 = t1180;
    *(uint64_t*)0x7fff001fef30 = v13521;

    // 0x18084cd3b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1181;
    *(uint8_t*)0x7fff001fef3e = t1182;
    *(uint8_t*)0x7fff001fef3d = t1183;
    *(uint8_t*)0x7fff001fef3c = t1184;
    *(uint8_t*)0x7fff001fef3b = t1185;
    *(uint8_t*)0x7fff001fef3a = t1186;
    *(uint8_t*)0x7fff001fef39 = t1187;
    *(uint64_t*)0x7fff001fef38 = v13534;

    // 0x18084cd47: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1188;
    *(uint8_t*)0x7fff001fef66 = t1189;
    *(uint8_t*)0x7fff001fef65 = t1190;
    *(uint8_t*)0x7fff001fef64 = t1191;
    *(uint8_t*)0x7fff001fef63 = t1192;
    *(uint8_t*)0x7fff001fef62 = t1193;
    *(uint8_t*)0x7fff001fef61 = t1194;
    *(uint64_t*)0x7fff001fef60 = v13547;

    // 0x18084cd53: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1195;
    *(uint8_t*)0x7fff001fef7e = t1196;
    *(uint8_t*)0x7fff001fef7d = t1197;
    *(uint8_t*)0x7fff001fef7c = t1198;
    *(uint8_t*)0x7fff001fef7b = t1199;
    *(uint8_t*)0x7fff001fef7a = t1200;
    *(uint8_t*)0x7fff001fef79 = t1201;
    *(uint64_t*)0x7fff001fef78 = v13560;

    // 0x18084cd6b: movzx eax, r14b
    *(bytes<0>*)<sym> = t1202;
    *(bytes<0>*)<sym> = t1203;

    // 0x18084cd6f: and eax, 1
    *(bytes<0>*)<sym> = t1204;

    // 0x18084cdc0: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v13703;

    // 0x18084cde4: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v13738;

    // 0x18084ce15: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13775;

    // 0x1803eb14c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb151;

    // 0x1803eb159: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb15e;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1205;
    *(uint8_t*)0x7fff001feff6 = t1206;
    *(uint8_t*)0x7fff001feff5 = t1207;
    *(uint8_t*)0x7fff001feff4 = t1208;
    *(uint8_t*)0x7fff001feff3 = t1209;
    *(uint8_t*)0x7fff001feff2 = t1210;
    *(uint8_t*)0x7fff001feff1 = t1211;
    *(uint64_t*)0x7fff001feff0 = v14054;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1212;
    *(uint8_t*)0x7fff001fefee = t1213;
    *(uint8_t*)0x7fff001fefed = t1214;
    *(uint8_t*)0x7fff001fefec = t1215;
    *(uint8_t*)0x7fff001fefeb = t1216;
    *(uint8_t*)0x7fff001fefea = t1217;
    *(uint8_t*)0x7fff001fefe9 = t1218;
    *(uint64_t*)0x7fff001fefe8 = v14058;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1219;
    *(uint8_t*)0x7fff001fefe6 = t1220;
    *(uint8_t*)0x7fff001fefe5 = t1221;
    *(uint8_t*)0x7fff001fefe4 = t1222;
    *(uint8_t*)0x7fff001fefe3 = t1223;
    *(uint8_t*)0x7fff001fefe2 = t1224;
    *(uint8_t*)0x7fff001fefe1 = t1225;
    *(uint64_t*)0x7fff001fefe0 = v14078;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t1226;
    *(uint8_t*)0x7fff001fefde = t1227;
    *(uint8_t*)0x7fff001fefdd = t1228;
    *(uint8_t*)0x7fff001fefdc = t1229;
    *(uint8_t*)0x7fff001fefdb = t1230;
    *(uint8_t*)0x7fff001fefda = t1231;
    *(uint8_t*)0x7fff001fefd9 = t1232;
    *(uint64_t*)0x7fff001fefd8 = v14068;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1233;
    *(uint8_t*)0x7fff001fefd6 = t1234;
    *(uint8_t*)0x7fff001fefd5 = t1235;
    *(uint8_t*)0x7fff001fefd4 = t1236;
    *(uint8_t*)0x7fff001fefd3 = t1237;
    *(uint8_t*)0x7fff001fefd2 = t1238;
    *(uint8_t*)0x7fff001fefd1 = t1239;
    *(uint64_t*)0x7fff001fefd0 = v14074;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1240;
    *(uint8_t*)0x7fff001fefce = t1241;
    *(uint8_t*)0x7fff001fefcd = t1242;
    *(uint8_t*)0x7fff001fefcc = t1243;
    *(uint8_t*)0x7fff001fefcb = t1244;
    *(uint8_t*)0x7fff001fefca = t1245;
    *(uint8_t*)0x7fff001fefc9 = t1246;
    *(uint64_t*)0x7fff001fefc8 = v14032;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1247;
    *(uint8_t*)0x7fff001fefc6 = t1248;
    *(uint8_t*)0x7fff001fefc5 = t1249;
    *(uint8_t*)0x7fff001fefc4 = t1250;
    *(uint8_t*)0x7fff001fefc3 = t1251;
    *(uint8_t*)0x7fff001fefc2 = t1252;
    *(uint8_t*)0x7fff001fefc1 = t1253;
    *(uint64_t*)0x7fff001fefc0 = v14088;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1254;
    *(uint8_t*)0x7fff001fefbe = t1255;
    *(uint8_t*)0x7fff001fefbd = t1256;
    *(uint8_t*)0x7fff001fefbc = t1257;
    *(uint8_t*)0x7fff001fefbb = t1258;
    *(uint8_t*)0x7fff001fefba = t1259;
    *(uint8_t*)0x7fff001fefb9 = t1260;
    *(uint64_t*)0x7fff001fefb8 = v14066;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14220;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v14220;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1261;
    *(uint8_t*)0x7fff001fefb6 = t1262;
    *(uint8_t*)0x7fff001fefb5 = t1263;
    *(uint8_t*)0x7fff001fefb4 = t1264;
    *(uint8_t*)0x7fff001fefb3 = t1265;
    *(uint8_t*)0x7fff001fefb2 = t1266;
    *(uint8_t*)0x7fff001fefb1 = t1267;
    *(uint64_t*)0x7fff001fefb0 = v14214;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14319;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1268;
    *(uint8_t*)0x7fff001fef86 = t1269;
    *(uint8_t*)0x7fff001fef85 = t1270;
    *(uint8_t*)0x7fff001fef84 = t1271;
    *(uint8_t*)0x7fff001fef83 = t1272;
    *(uint8_t*)0x7fff001fef82 = t1273;
    *(uint8_t*)0x7fff001fef81 = t1274;
    *(uint64_t*)0x7fff001fef80 = v14216;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1275;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14338;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1276;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1277;
    *(uint8_t*)0x7fff001fefa6 = t1278;
    *(uint8_t*)0x7fff001fefa5 = t1279;
    *(uint8_t*)0x7fff001fefa4 = t1280;
    *(uint8_t*)0x7fff001fefa3 = t1281;
    *(uint8_t*)0x7fff001fefa2 = t1282;
    *(uint8_t*)0x7fff001fefa1 = t1283;
    *(uint64_t*)0x7fff001fefa0 = v14060;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0x4fc99ef1a99dbbcb: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1284;
    *(uint8_t*)0x605fef6331ca4b10 = t1284;

    // 0x4fc99ef1a99dbbcd: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1285;
    *(uint8_t*)0x605fef6331ca4b10 = t1285;

    // 0x4fc99ef1a99dbbcf: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1286;
    *(uint8_t*)0x605fef6331ca4b10 = t1286;

    // 0x4fc99ef1a99dbbd1: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1287;
    *(uint8_t*)0x605fef6331ca4b10 = t1287;

    // 0x4fc99ef1a99dbbd3: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1288;
    *(uint8_t*)0x605fef6331ca4b10 = t1288;

    // 0x4fc99ef1a99dbbd5: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1289;
    *(uint8_t*)0x605fef6331ca4b10 = t1289;

    // 0x4fc99ef1a99dbbd7: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1290;
    *(uint8_t*)0x605fef6331ca4b10 = t1290;

    // 0x4fc99ef1a99dbbd9: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1291;
    *(uint8_t*)0x605fef6331ca4b10 = t1291;

    // 0x4fc99ef1a99dbbdb: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1292;
    *(uint8_t*)0x605fef6331ca4b10 = t1292;

    // 0x4fc99ef1a99dbbdd: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1293;
    *(uint8_t*)0x605fef6331ca4b10 = t1293;

    // 0x4fc99ef1a99dbbdf: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1294;
    *(uint8_t*)0x605fef6331ca4b10 = t1294;

    // 0x4fc99ef1a99dbbe1: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1295;
    *(uint8_t*)0x605fef6331ca4b10 = t1295;

    // 0x4fc99ef1a99dbbe3: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1296;
    *(uint8_t*)0x605fef6331ca4b10 = t1296;

    // 0x4fc99ef1a99dbbe5: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1297;
    *(uint8_t*)0x605fef6331ca4b10 = t1297;

    // 0x4fc99ef1a99dbbe7: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1298;
    *(uint8_t*)0x605fef6331ca4b10 = t1298;

    // 0x4fc99ef1a99dbbe9: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1299;
    *(uint8_t*)0x605fef6331ca4b10 = t1299;

    // 0x4fc99ef1a99dbbeb: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1300;
    *(uint8_t*)0x605fef6331ca4b10 = t1300;

    // 0x4fc99ef1a99dbbed: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1301;
    *(uint8_t*)0x605fef6331ca4b10 = t1301;

    // 0x4fc99ef1a99dbbef: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1302;
    *(uint8_t*)0x605fef6331ca4b10 = t1302;

    // 0x4fc99ef1a99dbbf1: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1303;
    *(uint8_t*)0x605fef6331ca4b10 = t1303;

    // 0x4fc99ef1a99dbbf3: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1304;
    *(uint8_t*)0x605fef6331ca4b10 = t1304;

    // 0x4fc99ef1a99dbbf5: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1305;
    *(uint8_t*)0x605fef6331ca4b10 = t1305;

    // 0x4fc99ef1a99dbbf7: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1306;
    *(uint8_t*)0x605fef6331ca4b10 = t1306;

    // 0x4fc99ef1a99dbbf9: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1307;
    *(uint8_t*)0x605fef6331ca4b10 = t1307;

    // 0x4fc99ef1a99dbbfb: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1308;
    *(uint8_t*)0x605fef6331ca4b10 = t1308;

    // 0x4fc99ef1a99dbbfd: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1309;
    *(uint8_t*)0x605fef6331ca4b10 = t1309;

    // 0x4fc99ef1a99dbbff: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1310;
    *(uint8_t*)0x605fef6331ca4b10 = t1310;

    // 0x4fc99ef1a99dbc01: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1311;
    *(uint8_t*)0x605fef6331ca4b10 = t1311;

    // 0x4fc99ef1a99dbc03: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1312;
    *(uint8_t*)0x605fef6331ca4b10 = t1312;

    // 0x4fc99ef1a99dbc05: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1313;
    *(uint8_t*)0x605fef6331ca4b10 = t1313;

    // 0x4fc99ef1a99dbc07: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1314;
    *(uint8_t*)0x605fef6331ca4b10 = t1314;

    // 0x4fc99ef1a99dbc09: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1315;
    *(uint8_t*)0x605fef6331ca4b10 = t1315;

    // 0x4fc99ef1a99dbc0b: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1316;
    *(uint8_t*)0x605fef6331ca4b10 = t1316;

    // 0x4fc99ef1a99dbc0d: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1317;
    *(uint8_t*)0x605fef6331ca4b10 = t1317;

    // 0x4fc99ef1a99dbc0f: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1318;
    *(uint8_t*)0x605fef6331ca4b10 = t1318;

    // 0x4fc99ef1a99dbc11: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1319;
    *(uint8_t*)0x605fef6331ca4b10 = t1319;

    // 0x4fc99ef1a99dbc13: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1320;
    *(uint8_t*)0x605fef6331ca4b10 = t1320;

    // 0x4fc99ef1a99dbc15: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1321;
    *(uint8_t*)0x605fef6331ca4b10 = t1321;

    // 0x4fc99ef1a99dbc17: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1322;
    *(uint8_t*)0x605fef6331ca4b10 = t1322;

    // 0x4fc99ef1a99dbc19: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1323;
    *(uint8_t*)0x605fef6331ca4b10 = t1323;

    // 0x4fc99ef1a99dbc1b: add byte ptr [rax], al
    *(uint8_t*)0x605fef6331ca4b10 = t1324;
    *(uint8_t*)0x605fef6331ca4b10 = t1324;
```

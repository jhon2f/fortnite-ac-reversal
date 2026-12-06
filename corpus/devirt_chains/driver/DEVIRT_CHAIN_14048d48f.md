# Devirtualized pseudocode — chain driver_14048d48f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d48f` |
| seed | `0x8b0eb3b47a94c870` |
| insns_emulated | `4000` |
| expected_insns | `6702` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14156e240` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3627 |
| raw mem_writes | 2385 |
| stmts after lifting | 6012 |
| constant-only writes before fold | 4019 |
| constant-only writes after fold  | 4019 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 2782 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xffff0000
   rcx = 0xffffffff
   rdx = 0x9aa9cd338eba7647
   r12 = 0xffffffffffff
   r13 = 0xffffffffffffffff
   rsp = 0x7fff001fead0
   rip = 0x14156e24a
```

## CSE common sub-expressions

```
    t1 = (v2833 ^ v2831)
    t2 = (v2835 * v2831)
    t3 = (v2846 >> 0x3c)
    t4 = (v2855 >> 0x20)
    t5 = (v2857 >> (zext<64>(extract<7:0>(v2848)) & 0x3f))
    t6 = (v2873 ^ v2871)
    t7 = (v2875 * v2871)
    t8 = (v2886 >> 0x3c)
    t9 = (v2895 >> 0x20)
   t10 = (v2897 >> (zext<64>(extract<7:0>(v2888)) & 0x3f))
   t11 = (v2864 ^ v2842)
   t12 = (v2911 * v2831)
   t13 = (v2904 ^ v2882)
   t14 = (v2922 * v2871)
   t15 = (v2929 ^ v2918)
   t16 = (v2940 + v2933)
   t17 = (v2952 ^ v2950)
   t18 = (v2954 * v2950)
   t19 = (v2965 >> 0x3c)
   t20 = (v2974 >> 0x20)
   t21 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
   t22 = (v2983 ^ v2961)
   t23 = (v2990 * v2950)
   t24 = (v2997 ^ v2918)
   t25 = (v3008 ^ v3001)
   t26 = (v3019 ^ v3017)
   t27 = (v3021 * v3017)
   t28 = (v3032 >> 0x3c)
   t29 = (v3041 >> 0x20)
   t30 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t31 = (v3050 ^ v3028)
   t32 = (v3057 * v3017)
   t33 = (v3064 ^ v2918)
   t34 = (v3075 ^ v3068)
   t35 = (v3077 | v3010)
   t36 = concat(0x0, ((v3096 == 1) ? 0x1 : 0x0))
   t37 = (v3102 ^ v3100)
   t38 = (v3104 * v3100)
   t39 = (v3115 >> 0x3c)
   t40 = (v3124 >> 0x20)
   t41 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t42 = (v3133 ^ v3111)
   t43 = (v3153 * v3100)
   t44 = (v3160 ^ v2918)
   t45 = concat(0x0, ((v3179 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3185)
   t47 = (v2942 * v3186)
   t48 = (v3258 - v3204)
   t49 = (v3270 ^ v3268)
   t50 = (v3272 * v3268)
   t51 = (v3283 >> 0x3c)
   t52 = (v3292 >> 0x20)
   t53 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t54 = (v3301 ^ v3279)
   t55 = (v3312 * v3268)
   t56 = (v3325 ^ v3323)
   t57 = (v3327 * v3323)
   t58 = (v3338 >> 0x3c)
   t59 = (v3347 >> 0x20)
   t60 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t61 = (v3356 ^ v3334)
   t62 = (v3363 * v3323)
   t63 = (v3319 ^ v3370)
   t64 = concat(0x0, ((v3389 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v3402)
   t66 = (v3412 ^ v3410)
   t67 = (v3414 * v3410)
   t68 = (v3425 >> 0x3c)
   t69 = (v3434 >> 0x20)
   t70 = (v3436 >> (zext<64>(extract<7:0>(v3427)) & 0x3f))
   t71 = (v3443 ^ v3421)
   t72 = (v3450 * v3410)
   t73 = (v3457 ^ v3370)
   t74 = concat(0x0, ((v3483 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3487)
   t76 = (v3499 ^ v3497)
   t77 = (v3501 * v3497)
   t78 = (v3512 >> 0x3c)
   t79 = (v3521 >> 0x20)
   t80 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t81 = (v3530 ^ v3508)
   t82 = (v3537 * v3497)
   t83 = (v3544 ^ v3370)
   t84 = concat(0x0, ((v3563 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3578)
   t86 = (v3590 ^ v3588)
   t87 = (v3592 * v3588)
   t88 = (v3603 >> 0x3c)
   t89 = (v3612 >> 0x20)
   t90 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t91 = zext<?>(v3628)
   t92 = (v3621 ^ v3599)
   t93 = (v3647 * v3588)
   t94 = (v3654 ^ v3370)
   t95 = (v3308 + v3204)
   t96 = (v3684 - v3676)
   t97 = (v3694 + v3686)
   t98 = (v3696 * v3629)
   t99 = (v3704 + v3676)
  t100 = (v3857 - v3771)
  t101 = (v4109 ^ v4107)
  t102 = (v4111 * v4107)
  t103 = (v4122 >> 0x3c)
  t104 = (v4131 >> 0x20)
  t105 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
  t106 = (v4149 ^ v4147)
  t107 = (v4151 * v4147)
  t108 = (v4162 >> 0x3c)
  t109 = (v4171 >> 0x20)
  t110 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
  t111 = (v4140 ^ v4118)
  t112 = (v4187 * v4107)
  t113 = (v4180 ^ v4158)
  t114 = (v4198 * v4147)
  t115 = (v4194 ^ v4205)
  t116 = (v4216 ^ v4209)
  t117 = (v4227 ^ v4225)
  t118 = (v4229 * v4225)
  t119 = (v4240 >> 0x3c)
  t120 = (v4249 >> 0x20)
  t121 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
  t122 = (v4258 ^ v4236)
  t123 = (v4265 * v4225)
  t124 = (v4272 ^ v4205)
  t125 = (v4283 ^ v4276)
  t126 = (v4285 | v4218)
  t127 = concat(0x0, ((v4313 == 1) ? 0x1 : 0x0))
  t128 = (v2829 ^ v4317)
  t129 = (v4319 * v4317)
  t130 = (v4330 >> 0x3c)
  t131 = (v4339 >> 0x20)
  t132 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
  t133 = (v4348 ^ v4326)
  t134 = (v4355 * v4317)
  t135 = (v4362 ^ v4205)
  t136 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v4392)
  t138 = (v4456 - v3771)
  t139 = (v4476 + v4468)
  t140 = (v4711 - v4703)
  t141 = (v4972 - v3771)
  t142 = (v5031 + v5023)
  t143 = (v4703 + v4979)
  t144 = (v5057 + v5049)
  t145 = concat(extract<63:8>(v5049), 0x1)
  t146 = concat(extract<63:8>(v5049), 0x1f)
  t147 = (v5118 - v5120)
  t148 = (v5146 + v5120)
  t149 = zext<?>(v5208)
  t150 = zext<?>(v5211)
  t151 = zext<?>(v5219)
  t152 = zext<?>(v5222)
  t153 = zext<?>(v5230)
  t154 = zext<?>(v5279)
  t155 = zext<?>(v5284)
  t156 = zext<?>(v5359)
  t157 = zext<?>(v5368)
  t158 = zext<?>(v5375)
  t159 = zext<?>(v5395)
  t160 = zext<?>(v5412)
  t161 = zext<?>(v5465)
  t162 = zext<?>(v5504)
  t163 = zext<?>(v5551)
  t164 = zext<?>(v5556)
  t165 = zext<?>(v5574)
  t166 = zext<?>(v5583)
  t167 = zext<?>(v5603)
  t168 = zext<?>(v5631)
  t169 = zext<?>(v5658)
  t170 = zext<?>(v5715)
  t171 = zext<?>(v5758)
  t172 = (v5778 + v3658)
  t173 = (v5786 * v5794)
  t174 = (v5642 + v2057)
  t175 = (v5800 - v5796)
  t176 = (v5816 + v5808)
  t177 = (v5836 - v5796)
  t178 = (v5854 + v5846)
  t179 = (v5872 + v5864)
  t180 = (v6099 * v6101)
  t181 = (v6107 * v6101)
  t182 = (v6113 + v6109)
  t183 = (v6109 - v6123)
  t184 = (v6135 + v6127)
  t185 = (v6137 * v5794)
  t186 = (v6127 - v6145)
  t187 = (v6157 + v6149)
  t188 = (v6171 + v6179)
  t189 = (v6195 + v6187)
  t190 = (v6209 + v6179)
  t191 = (v6103 + v5832)
  t192 = (v6229 + v6123)
  t193 = (v6237 + v6145)
  t194 = (v6285 + v6277)
  t195 = (v6287 + v5084)
  t196 = concat(v5768, v5769, v5770, v5771, v5514, v5515, v5516, v5517)
  t197 = (v6381 ^ v6379)
  t198 = concat(0x0, ((v6401 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v6431) & ~(v6435)) == 1) ? 0x1 : 0x0))
  t200 = (v6452 - v6377)
  t201 = (v6473 - v6383)
  t202 = (v6494 + v6377)
  t203 = (v6496 + v6383)
  t204 = (v6475 + v6454)
  t205 = (v6525 * v6450)
  t206 = (v6958 ^ v6379)
  t207 = (v6967 - v6377)
  t208 = (v6988 - v6960)
  t209 = (v6990 + v6998)
  t210 = (v7139 - v6960)
  t211 = (v7141 + v6998)
  t212 = (v7168 + v6377)
  t213 = (v7170 + v6960)
  t214 = (v7227 - v7223)
  t215 = (v7229 * v6531)
  t216 = (v7223 + v7189)
  t217 = (v7525 ^ v7527)
  t218 = (v7536 - v7529)
  t219 = (v7739 + v7538)
  t220 = (v7538 + v7137)
  t221 = (v7749 - v7775)
  t222 = (v7529 + v6377)
  t223 = (v7787 + v7775)
  t224 = (v7779 * v7241)
  t225 = (v7795 + v7803)
  t226 = zext<?>(v7964)
  t227 = concat(extract<63:8>(v7965), -(v5517))
  t228 = concat(extract<63:8>(v7965), (-(v5517) - 0x1))
  t229 = concat(extract<63:8>(v7965), ((-(v5517) - 0x1) + 0x5))
  t230 = concat(extract<63:8>(v7965), (((-(v5517) - 0x1) + 0x5) & 0x7))
  t231 = concat(extract<63:8>(v7965), ((v8008 == 1) ? 0x1 : 0x0))
  t232 = concat(extract<63:8>(v7965), (((v8008 == 1) ? 0x1 : 0x0) & 0x1))
  t233 = concat(0x0, -((((v8008 == 1) ? 0x1 : 0x0) & 0x1)))
  t234 = concat(0x0, (-((((v8008 == 1) ? 0x1 : 0x0) & 0x1)) << 0x6))
  t235 = concat(0x0, ((-((((v8008 == 1) ? 0x1 : 0x0) & 0x1)) << 0x6) | 0xe))
  t236 = (v9367 * v6531)
  t237 = concat(0x0, -(v5517))
  t238 = concat(0x0, (-(v5517) & 0x7))
  t239 = concat(0x0, ((v9756 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, v5517)
  t241 = concat(0x0, (v5517 & 0x7))
  t242 = concat(0x0, ((v9813 == 1) ? 0x1 : 0x0))
  t243 = (v10075 - v10077)
  t244 = (v10144 ^ v9725)
  t245 = (v10155 - v10077)
  t246 = (v10157 + v10146)
  t247 = (v10165 - v10140)
  t248 = (v10181 + v10173)
  t249 = (v10140 + v10077)
  t250 = (v10183 * v10199)
  t251 = (v10215 - v10211)
  t252 = (v10211 + v10073)
  t253 = (v10217 * v10199)
  t254 = (v10345 ^ v9725)
  t255 = (v10356 - v10358)
  t256 = (v10360 + v10347)
  t257 = (v10376 + v10368)
  t258 = (v10386 + v6475)
  t259 = (v10378 * v10199)
  t260 = zext<?>(v10417)
  t261 = zext<?>(v10422)
  t262 = zext<?>(v10430)
  t263 = zext<?>(v10433)
  t264 = (v10441 >> 0x1b)
  t265 = zext<?>(v10452)
  t266 = zext<?>(v10455)
  t267 = zext<?>(v10471)
  t268 = (v10472 << 0x1b)
  t269 = (v10434 | v10482)
  t270 = zext<?>(v10496)
  t271 = (v10443 >> 0x36)
  t272 = concat(extract<63:16>(v10504), (extract<15:0>(v10504) + zext<?>(v10513)))
  t273 = zext<?>(v10816)
  t274 = (v10817 << 0x36)
  t275 = (v10489 & v10866)
  t276 = (v10868 | v10819)
  t277 = (v10077 - v10875)
  t278 = zext<?>(v11790)
  t279 = concat(extract<63:8>(v11791), (v5517 ^ 0x44))
  t280 = concat(extract<63:8>(v11791), ((v5517 ^ 0x44) + 0x1e))
  t281 = concat(extract<63:16>(v11791), 0x0)
  t282 = zext<?>(v11862)
  t283 = concat(extract<63:8>(v11863), 0x0)
  t284 = concat(extract<63:8>(v11812), 0x0)
  t285 = concat(0x0, ((v5517 ^ 0x44) + 0x1e))
  t286 = zext<?>(v13367)
  t287 = concat(extract<63:16>(v13368), 0x0)
  t288 = zext<?>(v13438)
  t289 = concat(extract<63:8>(v13439), 0x0)
  t290 = concat(extract<63:8>(v13370), 0x0)
  t291 = zext<?>(v14259)
  t292 = concat(extract<63:16>(v14260), 0x0)
  t293 = zext<?>(v14284)
  t294 = concat(extract<63:8>(v14285), 0x0)
  t295 = concat(extract<63:8>(v14262), 0x0)
  t296 = zext<?>(v14520)
  t297 = concat(extract<63:16>(v14521), 0x0)
  t298 = zext<?>(v14531)
  t299 = concat(extract<63:8>(v14532), 0x0)
  t300 = concat(extract<63:8>(v14525), 0x0)
  t301 = zext<?>(v14655)
  t302 = concat(extract<63:16>(v14656), 0x0)
  t303 = zext<?>(v14708)
  t304 = concat(extract<63:8>(v14709), 0x0)
  t305 = concat(extract<63:8>(v14658), 0x0)
  t306 = zext<?>(v14805)
  t307 = zext<?>(v14808)
  t308 = concat(extract<63:16>(v14809), 0x0)
  t309 = concat(extract<63:8>(v14811), 0x0)
  t310 = concat(extract<63:16>(v14936), 0x0)
  t311 = concat(extract<63:8>(v14938), 0x0)
  t312 = concat(extract<63:16>(v15066), 0x0)
  t313 = concat(extract<63:8>(v15068), 0x0)
  t314 = concat(extract<63:16>(v15202), 0x0)
  t315 = zext<?>(v15250)
  t316 = concat(extract<63:8>(v15251), 0x0)
  t317 = concat(extract<63:8>(v15204), 0x0)
  t318 = (v15712 - v6377)
  t319 = (v15714 + v10875)
  t320 = (v15722 - v15730)
  t321 = (v15732 + v15708)
  t322 = (v15730 + v6504)
  t323 = (v15740 * v6531)
  t324 = zext<?>(v16879)
  t325 = zext<?>(v16882)
  t326 = zext<?>(v16890)
  t327 = zext<?>(v17000)
  t328 = zext<?>(v17005)
  t329 = (v17028 * v17006)
  t330 = (v17065 - v17051)
  t331 = (v17083 + v17073)
  t332 = concat(0x0, (0x1 & (((~(v6431) & ~(v6435)) == 1) ? 0x1 : 0x0)))
  t333 = zext<?>(v17215)
  t334 = zext<?>(v17218)
  t335 = (v17091 * v17219)
  t336 = (v17524 - v17051)
  t337 = (v17532 - v17237)
  t338 = (v17548 + v17540)
  t339 = (v17024 + v6338)
  t340 = (v17558 + v17051)
  t341 = (v17566 + v17237)
  t342 = (v17582 + v17574)
  t343 = (v17626 * v17628)
  t344 = (v17630 + v17640)
  t345 = (v17658 * v17628)
  t346 = (v17664 - v17654)
  t347 = (v17666 + v17660)
  t348 = (v17695 - v17701)
  t349 = (v17644 - v17701)
  t350 = (v17719 - v17701)
  t351 = (v17721 + v17640)
  t352 = (v17654 + v17741)
  t353 = (v17773 - v17789)
  t354 = (v17781 + v17789)
  t355 = (v17811 | v17006)
  t356 = (v17793 * v17831)
  t357 = (v17801 + v17849)
  t358 = concat(extract<63:8>(v17872), ~(v5517))
  t359 = zext<?>(v17877)
  t360 = zext<?>(v17880)
  t361 = (v17881 | v6407)
  t362 = (v17888 | v17907)
  t363 = (v17965 * v17899)
  t364 = (v18198 + v6598)
  t365 = (v18306 - v18324)
  t366 = (v18328 * v18344)
  t367 = (v18465 ^ v6379)
  t368 = (v18498 + v18490)
  t369 = -(v18532)
  t370 = (v18536 * v18344)
  t371 = (v18544 + v18552)
  t372 = (v18641 * v18634)
  t373 = (v18647 + v18643)
  t374 = concat(extract<63:8>(v18344), 0x0)
  t375 = zext<?>(v19264)
  t376 = concat(extract<63:8>(v19265), (extract<7:0>((0x3 + v19262)) & 0x7))
  t377 = concat(extract<63:8>(v19265), (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))
  t378 = concat(0xece549, (0x1 - v5517))
  t379 = concat(0xece549, ((0x1 - v5517) & 0x7))
  t380 = concat(0xece549, ((v19305 == 1) ? 0x1 : 0x0))
  t381 = concat(0xece549, (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))
  t382 = concat(0xece549, (0x4 - v5517))
  t383 = concat(0xece549, ((0x4 - v5517) & 0x7))
  t384 = concat(extract<63:8>(v19265), ((v19362 == 1) ? 0x1 : 0x0))
  t385 = concat(extract<63:8>(v19265), (((v19362 == 1) ? 0x1 : 0x0) & 0x1))
  t386 = zext<?>(v19388)
  t387 = concat(extract<63:8>(v19389), (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))
  t388 = concat(0xd9ca92, -(v5517))
  t389 = concat(0xd9ca92, (-(v5517) - 0x4))
  t390 = concat(0xd9ca92, ((-(v5517) - 0x4) & 0x7))
  t391 = concat(extract<63:8>(v19262), ((v19431 == 1) ? 0x1 : 0x0))
  t392 = concat(extract<63:8>(v19262), (((v19431 == 1) ? 0x1 : 0x0) & 0x1))
  t393 = concat(extract<63:8>(v19262), ((((v19431 == 1) ? 0x1 : 0x0) & 0x1) + (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0)))
  t394 = concat(0xece549, ((((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0) + (((v19362 == 1) ? 0x1 : 0x0) & 0x1)))
  t395 = concat(0xece549, (((((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0) + (((v19362 == 1) ? 0x1 : 0x0) & 0x1)) - ((((v19431 == 1) ? 0x1 : 0x0) & 0x1) + (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))))
  t396 = concat(0xece549, ((((((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0) + (((v19362 == 1) ? 0x1 : 0x0) & 0x1)) - ((((v19431 == 1) ? 0x1 : 0x0) & 0x1) + (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))) << 0x6))
  t397 = concat(0xd9ca92, (0xe | ((((((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0) + (((v19362 == 1) ? 0x1 : 0x0) & 0x1)) - ((((v19431 == 1) ? 0x1 : 0x0) & 0x1) + (((~(v19276) & ~(v19280)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t398 = (v19991 | v19961)
  t399 = (v20038 | v7833)
  t400 = (v20059 | v20013)
  t401 = (v20073 * v20066)
  t402 = (v20138 + v20075)
  t403 = (v20140 * v6650)
  t404 = extract<63:56>(v2048)
  t405 = extract<55:48>(v2048)
  t406 = extract<47:40>(v2048)
  t407 = extract<39:32>(v2048)
  t408 = extract<31:24>(v2048)
  t409 = extract<23:16>(v2048)
  t410 = extract<15:8>(v2048)
  t411 = extract<63:56>(v2050)
  t412 = extract<55:48>(v2050)
  t413 = extract<47:40>(v2050)
  t414 = extract<39:32>(v2050)
  t415 = extract<31:24>(v2050)
  t416 = extract<23:16>(v2050)
  t417 = extract<15:8>(v2050)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2056)
  t433 = extract<55:48>(v2056)
  t434 = extract<47:40>(v2056)
  t435 = extract<39:32>(v2056)
  t436 = extract<31:24>(v2056)
  t437 = extract<23:16>(v2056)
  t438 = extract<15:8>(v2056)
  t439 = extract<63:56>(v2051)
  t440 = extract<55:48>(v2051)
  t441 = extract<47:40>(v2051)
  t442 = extract<39:32>(v2051)
  t443 = extract<31:24>(v2051)
  t444 = extract<23:16>(v2051)
  t445 = extract<15:8>(v2051)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2055)
  t454 = extract<55:48>(v2055)
  t455 = extract<47:40>(v2055)
  t456 = extract<39:32>(v2055)
  t457 = extract<31:24>(v2055)
  t458 = extract<23:16>(v2055)
  t459 = extract<15:8>(v2055)
  t460 = extract<63:56>(v2057)
  t461 = extract<55:48>(v2057)
  t462 = extract<47:40>(v2057)
  t463 = extract<39:32>(v2057)
  t464 = extract<31:24>(v2057)
  t465 = extract<23:16>(v2057)
  t466 = extract<15:8>(v2057)
  t467 = extract<63:56>(v2403)
  t468 = extract<55:48>(v2403)
  t469 = extract<47:40>(v2403)
  t470 = extract<39:32>(v2403)
  t471 = extract<31:24>(v2403)
  t472 = extract<23:16>(v2403)
  t473 = extract<15:8>(v2403)
  t474 = extract<63:56>(v2059)
  t475 = extract<55:48>(v2059)
  t476 = extract<47:40>(v2059)
  t477 = extract<39:32>(v2059)
  t478 = extract<31:24>(v2059)
  t479 = extract<23:16>(v2059)
  t480 = extract<15:8>(v2059)
  t481 = extract<63:56>(v2049)
  t482 = extract<55:48>(v2049)
  t483 = extract<47:40>(v2049)
  t484 = extract<39:32>(v2049)
  t485 = extract<31:24>(v2049)
  t486 = extract<23:16>(v2049)
  t487 = extract<15:8>(v2049)
  t488 = (v3164 - v3171)
  t489 = (extract<31:0>(v3183) & extract<31:0>(v3098))
  t490 = extract<63:56>(v3186)
  t491 = extract<55:48>(v3186)
  t492 = extract<47:40>(v3186)
  t493 = extract<39:32>(v3186)
  t494 = extract<31:24>(v3185)
  t495 = extract<23:16>(v3185)
  t496 = extract<15:8>(v3185)
  t497 = (v3374 - v3381)
  t498 = ((v3389 == 1) ? 0x1 : 0x0)
  t499 = extract<31:0>(v3393)
  t500 = (extract<31:0>(v3393) & 0x1)
  t501 = (v3461 - v3468)
  t502 = extract<31:0>(v3485)
  t503 = ((v3483 == 1) ? 0x1 : 0x0)
  t504 = (v3548 - v3555)
  t505 = ((v3563 == 1) ? 0x1 : 0x0)
  t506 = extract<31:0>(v3567)
  t507 = (v3487 & extract<31:0>(v3567))
  t508 = (v3578 & v3402)
  t509 = extract<63:56>(v3629)
  t510 = extract<55:48>(v3629)
  t511 = extract<47:40>(v3629)
  t512 = extract<39:32>(v3629)
  t513 = extract<31:24>(v3628)
  t514 = extract<23:16>(v3628)
  t515 = extract<15:8>(v3628)
  t516 = extract<63:56>(v3658)
  t517 = extract<55:48>(v3658)
  t518 = extract<47:40>(v3658)
  t519 = extract<39:32>(v3658)
  t520 = extract<31:24>(v3658)
  t521 = extract<23:16>(v3658)
  t522 = extract<15:8>(v3658)
  t523 = (v4366 - v4373)
  t524 = (extract<31:0>(v4390) & extract<31:0>(v4315))
  t525 = extract<63:56>(v5084)
  t526 = extract<55:48>(v5084)
  t527 = extract<47:40>(v5084)
  t528 = extract<39:32>(v5084)
  t529 = extract<31:24>(v5084)
  t530 = extract<23:16>(v5084)
  t531 = extract<15:8>(v5084)
  t532 = extract<63:56>(v5150)
  t533 = extract<55:48>(v5150)
  t534 = extract<47:40>(v5150)
  t535 = extract<39:32>(v5150)
  t536 = extract<31:24>(v5150)
  t537 = extract<23:16>(v5150)
  t538 = extract<15:8>(v5150)
  t539 = (v5208 & 0x1)
  t540 = (v5219 & extract<31:0>(v3393))
  t541 = (v5222 & v5211)
  t542 = (0x37196de4 * v5230)
  t543 = (v5279 + 0xc69ddfbb)
  t544 = (0xd17a016 - v5284)
  t545 = extract<31:0>((v5171 + v5360))
  t546 = extract<31:0>((v5351 + v5360))
  t547 = (0x25d572c - v5284)
  t548 = (v5359 + 0x16c71b12)
  t549 = (v5395 + 0x2540222)
  t550 = (v5284 + 0xf2e85fea)
  t551 = extract<31:24>(v5504)
  t552 = extract<23:16>(v5504)
  t553 = extract<15:8>(v5504)
  t554 = (0xd0d2443b * v5230)
  t555 = (v5551 + 0x6296c5a0)
  t556 = (0xf07cbe31 - v5556)
  t557 = (0x46139652 + v5574)
  t558 = (0x9afca36b + v5574)
  t559 = (0x4a7ab8a7 + v5574)
  t560 = (0x22190673 - v5556)
  t561 = (v5658 + 0xc5f4eeda)
  t562 = (v5556 + 0xf8341cf)
  t563 = extract<31:24>(v5758)
  t564 = extract<23:16>(v5758)
  t565 = extract<15:8>(v5758)
  t566 = extract<7:0>(v5758)
  t567 = extract<63:56>(v5886)
  t568 = extract<55:48>(v5886)
  t569 = extract<47:40>(v5886)
  t570 = extract<39:32>(v5886)
  t571 = extract<31:24>(v5886)
  t572 = extract<23:16>(v5886)
  t573 = extract<15:8>(v5886)
  t574 = extract<63:56>(v6311)
  t575 = extract<55:48>(v6311)
  t576 = extract<47:40>(v6311)
  t577 = extract<39:32>(v6311)
  t578 = extract<31:24>(v6311)
  t579 = extract<23:16>(v6311)
  t580 = extract<15:8>(v6311)
  t581 = extract<63:56>(v6338)
  t582 = extract<55:48>(v6338)
  t583 = extract<47:40>(v6338)
  t584 = extract<39:32>(v6338)
  t585 = extract<31:24>(v6338)
  t586 = extract<23:16>(v6338)
  t587 = extract<15:8>(v6338)
  t588 = extract<63:56>(v6351)
  t589 = extract<55:48>(v6351)
  t590 = extract<47:40>(v6351)
  t591 = extract<39:32>(v6351)
  t592 = extract<31:24>(v6351)
  t593 = extract<23:16>(v6351)
  t594 = extract<15:8>(v6351)
  t595 = (v6379 - v6390)
  t596 = (v6379 - v6420)
  t597 = extract<63:56>(v6454)
  t598 = extract<55:48>(v6454)
  t599 = extract<47:40>(v6454)
  t600 = extract<39:32>(v6454)
  t601 = extract<31:24>(v6454)
  t602 = extract<23:16>(v6454)
  t603 = extract<15:8>(v6454)
  t604 = extract<63:56>(v6475)
  t605 = extract<55:48>(v6475)
  t606 = extract<47:40>(v6475)
  t607 = extract<39:32>(v6475)
  t608 = extract<31:24>(v6475)
  t609 = extract<23:16>(v6475)
  t610 = extract<15:8>(v6475)
  t611 = extract<63:56>(v6504)
  t612 = extract<55:48>(v6504)
  t613 = extract<47:40>(v6504)
  t614 = extract<39:32>(v6504)
  t615 = extract<31:24>(v6504)
  t616 = extract<23:16>(v6504)
  t617 = extract<15:8>(v6504)
  t618 = extract<63:56>(v6533)
  t619 = extract<55:48>(v6533)
  t620 = extract<47:40>(v6533)
  t621 = extract<39:32>(v6533)
  t622 = extract<31:24>(v6533)
  t623 = extract<23:16>(v6533)
  t624 = extract<15:8>(v6533)
  t625 = extract<63:56>(v6598)
  t626 = extract<55:48>(v6598)
  t627 = extract<47:40>(v6598)
  t628 = extract<39:32>(v6598)
  t629 = extract<31:24>(v6598)
  t630 = extract<23:16>(v6598)
  t631 = extract<15:8>(v6598)
  t632 = extract<63:56>(v6650)
  t633 = extract<55:48>(v6650)
  t634 = extract<47:40>(v6650)
  t635 = extract<39:32>(v6650)
  t636 = extract<31:24>(v6650)
  t637 = extract<23:16>(v6650)
  t638 = extract<15:8>(v6650)
  t639 = extract<63:56>(v6689)
  t640 = extract<55:48>(v6689)
  t641 = extract<47:40>(v6689)
  t642 = extract<39:32>(v6689)
  t643 = extract<31:24>(v6689)
  t644 = extract<23:16>(v6689)
  t645 = extract<15:8>(v6689)
  t646 = extract<63:56>(v6969)
  t647 = extract<55:48>(v6969)
  t648 = extract<47:40>(v6969)
  t649 = extract<39:32>(v6969)
  t650 = extract<31:24>(v6969)
  t651 = extract<23:16>(v6969)
  t652 = extract<15:8>(v6969)
  t653 = extract<63:56>(v7000)
  t654 = extract<55:48>(v7000)
  t655 = extract<47:40>(v7000)
  t656 = extract<39:32>(v7000)
  t657 = extract<31:24>(v7000)
  t658 = extract<23:16>(v7000)
  t659 = extract<15:8>(v7000)
  t660 = extract<63:56>(v7149)
  t661 = extract<55:48>(v7149)
  t662 = extract<47:40>(v7149)
  t663 = extract<39:32>(v7149)
  t664 = extract<31:24>(v7149)
  t665 = extract<23:16>(v7149)
  t666 = extract<15:8>(v7149)
  t667 = extract<63:56>(v6377)
  t668 = extract<55:48>(v6377)
  t669 = extract<47:40>(v6377)
  t670 = extract<39:32>(v6377)
  t671 = extract<31:24>(v6377)
  t672 = extract<23:16>(v6377)
  t673 = extract<15:8>(v6377)
  t674 = extract<63:56>(v7189)
  t675 = extract<55:48>(v7189)
  t676 = extract<47:40>(v7189)
  t677 = extract<39:32>(v7189)
  t678 = extract<31:24>(v7189)
  t679 = extract<23:16>(v7189)
  t680 = extract<15:8>(v7189)
  t681 = extract<63:56>(v7807)
  t682 = extract<55:48>(v7807)
  t683 = extract<47:40>(v7807)
  t684 = extract<39:32>(v7807)
  t685 = extract<31:24>(v7807)
  t686 = extract<23:16>(v7807)
  t687 = extract<15:8>(v7807)
  t688 = extract<31:0>(v7527)
  t689 = -(v5517)
  t690 = ((((-(v5517) - 0x1) + 0x5) & 0x7) - 0x3)
  t691 = extract<63:56>(v9375)
  t692 = extract<55:48>(v9375)
  t693 = extract<47:40>(v9375)
  t694 = extract<39:32>(v9375)
  t695 = extract<31:24>(v9375)
  t696 = extract<23:16>(v9375)
  t697 = extract<15:8>(v9375)
  t698 = ((-(v5517) & 0x7) - 0x3)
  t699 = ((v5517 & 0x7) - 0x5)
  t700 = extract<63:56>(v10396)
  t701 = extract<55:48>(v10396)
  t702 = extract<47:40>(v10396)
  t703 = extract<39:32>(v10396)
  t704 = extract<31:24>(v10396)
  t705 = extract<23:16>(v10396)
  t706 = extract<15:8>(v10396)
  t707 = extract<31:0>(v10415)
  t708 = (v10417 & 0x7ffffff)
  t709 = extract<31:0>((0x10 + v10415))
  t710 = (v10430 & 0x7ffffff)
  t711 = extract<31:0>(v10445)
  t712 = (v10452 & 0x7ffffff)
  t713 = (v10433 - v10422)
  t714 = (extract<31:0>(v10445) + zext<?>(v10465))
  t715 = (v10471 & 0x7ffffff)
  t716 = (v10496 - v10455)
  t717 = (extract<15:0>(v10504) + zext<?>(v10513))
  t718 = zext<?>(v10815)
  t719 = extract<63:56>(v10875)
  t720 = extract<55:48>(v10875)
  t721 = extract<47:40>(v10875)
  t722 = extract<39:32>(v10875)
  t723 = extract<31:24>(v10875)
  t724 = extract<23:16>(v10875)
  t725 = extract<15:8>(v10875)
  t726 = extract<63:56>(v10955)
  t727 = extract<55:48>(v10955)
  t728 = extract<47:40>(v10955)
  t729 = extract<39:32>(v10955)
  t730 = extract<31:24>(v10955)
  t731 = extract<23:16>(v10955)
  t732 = extract<15:8>(v10955)
  t733 = extract<31:0>(v10354)
  t734 = ((v5517 ^ 0x44) + 0x1e)
  t735 = extract<31:0>(v11812)
  t736 = extract<31:0>(v13365)
  t737 = extract<31:0>(v13370)
  t738 = extract<31:0>(v14262)
  t739 = extract<31:0>(v14525)
  t740 = extract<31:0>(v14568)
  t741 = extract<31:0>(v14658)
  t742 = extract<31:0>(v15204)
  t743 = extract<31:0>(v16877)
  t744 = (v16879 ^ 0x53)
  t745 = (v16882 + 0x5a3460b)
  t746 = (v17000 & extract<31:0>(v17003))
  t747 = extract<63:56>(v17006)
  t748 = extract<55:48>(v17006)
  t749 = extract<47:40>(v17006)
  t750 = extract<39:32>(v17006)
  t751 = extract<31:24>(v17005)
  t752 = extract<23:16>(v17005)
  t753 = extract<15:8>(v17005)
  t754 = (0x1 & (((~(v6431) & ~(v6435)) == 1) ? 0x1 : 0x0))
  t755 = zext<?>(v17214)
  t756 = (v17215 & 0x1)
  t757 = extract<63:56>(v17219)
  t758 = extract<55:48>(v17219)
  t759 = extract<47:40>(v17219)
  t760 = extract<39:32>(v17219)
  t761 = extract<31:24>(v17218)
  t762 = extract<23:16>(v17218)
  t763 = extract<15:8>(v17218)
  t764 = extract<63:56>(v17607)
  t765 = extract<55:48>(v17607)
  t766 = extract<47:40>(v17607)
  t767 = extract<39:32>(v17607)
  t768 = extract<31:24>(v17607)
  t769 = extract<23:16>(v17607)
  t770 = extract<15:8>(v17607)
  t771 = extract<63:56>(v17831)
  t772 = extract<55:48>(v17831)
  t773 = extract<47:40>(v17831)
  t774 = extract<39:32>(v17831)
  t775 = extract<31:24>(v17831)
  t776 = extract<23:16>(v17831)
  t777 = extract<15:8>(v17831)
  t778 = extract<63:56>(v17853)
  t779 = extract<55:48>(v17853)
  t780 = extract<47:40>(v17853)
  t781 = extract<39:32>(v17853)
  t782 = extract<31:24>(v17853)
  t783 = extract<23:16>(v17853)
  t784 = extract<15:8>(v17853)
  t785 = ~(v5517)
  t786 = zext<?>(v17876)
  t787 = (v17877 & 0x1)
  t788 = extract<63:56>(v17907)
  t789 = extract<55:48>(v17907)
  t790 = extract<47:40>(v17907)
  t791 = extract<39:32>(v17907)
  t792 = extract<63:56>(v18079)
  t793 = extract<55:48>(v18079)
  t794 = extract<47:40>(v18079)
  t795 = extract<39:32>(v18079)
  t796 = extract<31:24>(v18079)
  t797 = extract<23:16>(v18079)
  t798 = extract<15:8>(v18079)
  t799 = extract<63:56>(v18350)
  t800 = extract<55:48>(v18350)
  t801 = extract<47:40>(v18350)
  t802 = extract<39:32>(v18350)
  t803 = extract<31:24>(v18350)
  t804 = extract<23:16>(v18350)
  t805 = extract<15:8>(v18350)
  t806 = extract<63:56>(v18556)
  t807 = extract<55:48>(v18556)
  t808 = extract<47:40>(v18556)
  t809 = extract<39:32>(v18556)
  t810 = extract<31:24>(v18556)
  t811 = extract<23:16>(v18556)
  t812 = extract<15:8>(v18556)
  t813 = extract<31:0>((0x3 + v19262))
  t814 = ((extract<7:0>((0x3 + v19262)) & 0x7) - 0x1)
  t815 = (((0x1 - v5517) & 0x7) - 0x3)
  t816 = (((0x4 - v5517) & 0x7) - 0x3)
  t817 = extract<31:0>(v19366)
  t818 = (((-(v5517) - 0x4) & 0x7) - 0x3)
  t819 = extract<63:56>(v20148)
  t820 = extract<55:48>(v20148)
  t821 = extract<47:40>(v20148)
  t822 = extract<39:32>(v20148)
  t823 = extract<31:24>(v20148)
  t824 = extract<23:16>(v20148)
  t825 = extract<15:8>(v20148)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141365d51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14020ce99: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14020cea8: mov rdi, rdx
    rdi = v2829;

    // 0x14020ceab: xor rdi, rax
    rdi = t1;

    // 0x14020ceae: imul rdi, rax
    rdi = t2;

    // 0x14020ceb2: mov rcx, rdi
    rcx = v2842;

    // 0x14020ceb5: shr rcx, 0x3c
    rcx = t3;

    // 0x14020ceb9: mov rsi, rdi
    rsi = v2842;

    // 0x14020cebc: shr rsi, 0x20
    rsi = t4;

    // 0x14020cec0: shr rsi, cl
    rsi = t5;

    // 0x14020cecd: mov r9, rdx
    r9 = v2829;

    // 0x14020ced0: xor r9, r8
    r9 = t6;

    // 0x14020ced3: imul r9, r8
    r9 = t7;

    // 0x14020ced7: mov rcx, r9
    rcx = v2882;

    // 0x14020ceda: shr rcx, 0x3c
    rcx = t8;

    // 0x14020cede: mov r10, r9
    r10 = v2882;

    // 0x14020cee1: shr r10, 0x20
    r10 = t9;

    // 0x14020cee5: shr r10, cl
    r10 = t10;

    // 0x14020cee8: xor rsi, rdi
    rsi = t11;

    // 0x14020ceeb: imul rsi, rax
    rsi = t12;

    // 0x14020ceef: xor r10, r9
    r10 = t13;

    // 0x14020cef2: imul r10, r8
    r10 = t14;

    // 0x14020cef6: xor r10, rsi
    r10 = t15;

    // 0x14020cf03: add rax, r10
    rax = t16;

    // 0x14020cf10: mov r8, rdx
    r8 = v2829;

    // 0x14020cf13: xor r8, rdi
    r8 = t17;

    // 0x14020cf16: imul r8, rdi
    r8 = t18;

    // 0x14020cf1a: mov rcx, r8
    rcx = v2961;

    // 0x14020cf1d: shr rcx, 0x3c
    rcx = t19;

    // 0x14020cf21: mov r9, r8
    r9 = v2961;

    // 0x14020cf24: shr r9, 0x20
    r9 = t20;

    // 0x14020cf28: shr r9, cl
    r9 = t21;

    // 0x14020cf2b: xor r9, r8
    r9 = t22;

    // 0x14020cf2e: imul r9, rdi
    r9 = t23;

    // 0x14020cf32: xor r9, rsi
    r9 = t24;

    // 0x14020cf3f: xor r8, r9
    r8 = t25;

    // 0x14020cf4c: mov r9, rdx
    r9 = v2829;

    // 0x14020cf4f: xor r9, rdi
    r9 = t26;

    // 0x14020cf52: imul r9, rdi
    r9 = t27;

    // 0x14020cf56: mov rcx, r9
    rcx = v3028;

    // 0x14020cf59: shr rcx, 0x3c
    rcx = t28;

    // 0x14020cf5d: mov r10, r9
    r10 = v3028;

    // 0x14020cf60: shr r10, 0x20
    r10 = t29;

    // 0x14020cf64: shr r10, cl
    r10 = t30;

    // 0x14020cf67: xor r10, r9
    r10 = t31;

    // 0x14020cf6a: imul r10, rdi
    r10 = t32;

    // 0x14020cf6e: xor r10, rsi
    r10 = t33;

    // 0x14020cf7b: xor rcx, r10
    rcx = t34;

    // 0x14020cf80: or rcx, r8
    rcx = t35;

    // 0x14020cf83: sete dil
    rdi = t36;

    // 0x14020cf91: mov r9, rdx
    r9 = v2829;

    // 0x14020cf94: xor r9, r8
    r9 = t37;

    // 0x14020cf97: imul r9, r8
    r9 = t38;

    // 0x14020cf9b: mov rcx, r9
    rcx = v3111;

    // 0x14020cf9e: shr rcx, 0x3c
    rcx = t39;

    // 0x14020cfa2: mov r10, r9
    r10 = v3111;

    // 0x14020cfa5: shr r10, 0x20
    r10 = t40;

    // 0x14020cfa9: shr r10, cl
    r10 = t41;

    // 0x14020cfac: mov rbp, qword ptr [r12 + 0x1b0]
    rbp = v2770;

    // 0x14020cfb9: xor r10, r9
    r10 = t42;

    // 0x14020cfbc: imul r10, r8
    r10 = t43;

    // 0x14020cfc0: xor r10, rsi
    r10 = t44;

    // 0x14020cfd5: sete cl
    rcx = t45;

    // 0x14020cfd8: and ecx, edi
    rcx = t46;

    // 0x14020cfe2: imul rax, rcx
    rax = t47;

    // 0x14020d004: mov r10, rcx
    r10 = v3229;

    // 0x14020d019: sub rdi, rax
    rdi = t48;

    // 0x14020d026: mov r9, rdx
    r9 = v2829;

    // 0x14020d029: xor r9, rsi
    r9 = t49;

    // 0x14020d02c: imul r9, rsi
    r9 = t50;

    // 0x14020d030: mov rcx, r9
    rcx = v3279;

    // 0x14020d033: shr rcx, 0x3c
    rcx = t51;

    // 0x14020d037: mov r8, r9
    r8 = v3279;

    // 0x14020d03a: shr r8, 0x20
    r8 = t52;

    // 0x14020d03e: shr r8, cl
    r8 = t53;

    // 0x14020d041: imul rdi, r10
    rdi = v3260;

    // 0x14020d045: xor r8, r9
    r8 = t54;

    // 0x14020d048: imul r8, rsi
    r8 = t55;

    // 0x14020d056: mov r10, rdx
    r10 = v2829;

    // 0x14020d059: xor r10, r9
    r10 = t56;

    // 0x14020d05c: imul r10, r9
    r10 = t57;

    // 0x14020d060: mov rcx, r10
    rcx = v3334;

    // 0x14020d063: shr rcx, 0x3c
    rcx = t58;

    // 0x14020d067: mov rsi, r10
    rsi = v3334;

    // 0x14020d06a: shr rsi, 0x20
    rsi = t59;

    // 0x14020d06e: shr rsi, cl
    rsi = t60;

    // 0x14020d071: xor rsi, r10
    rsi = t61;

    // 0x14020d074: imul rsi, r9
    rsi = t62;

    // 0x14020d078: xor r8, rsi
    r8 = t63;

    // 0x14020d08d: sete bl
    rbx = t64;

    // 0x14020d094: and ebx, r11d
    rbx = t65;

    // 0x14020d0a1: mov r9, rdx
    r9 = v2829;

    // 0x14020d0a4: xor r9, r8
    r9 = t66;

    // 0x14020d0a7: imul r9, r8
    r9 = t67;

    // 0x14020d0ab: mov rcx, r9
    rcx = v3421;

    // 0x14020d0ae: shr rcx, 0x3c
    rcx = t68;

    // 0x14020d0b2: mov r10, r9
    r10 = v3421;

    // 0x14020d0b5: shr r10, 0x20
    r10 = t69;

    // 0x14020d0b9: shr r10, cl
    r10 = t70;

    // 0x14020d0bc: xor r10, r9
    r10 = t71;

    // 0x14020d0bf: imul r10, r8
    r10 = t72;

    // 0x14020d0c3: xor r10, rsi
    r10 = t73;

    // 0x14020d0d6: sete r8b
    r8 = t74;

    // 0x14020d0da: mov r11d, r8d
    r11 = t75;

    // 0x14020d0ec: mov r9, rdx
    r9 = v2829;

    // 0x14020d0ef: xor r9, r8
    r9 = t76;

    // 0x14020d0f2: imul r9, r8
    r9 = t77;

    // 0x14020d0f6: mov rcx, r9
    rcx = v3508;

    // 0x14020d0f9: shr rcx, 0x3c
    rcx = t78;

    // 0x14020d0fd: mov r10, r9
    r10 = v3508;

    // 0x14020d100: shr r10, 0x20
    r10 = t79;

    // 0x14020d104: shr r10, cl
    r10 = t80;

    // 0x14020d107: xor r10, r9
    r10 = t81;

    // 0x14020d10a: imul r10, r8
    r10 = t82;

    // 0x14020d10e: xor r10, rsi
    r10 = t83;

    // 0x14020d124: sete r8b
    r8 = t84;

    // 0x14020d12d: mov ecx, r11d
    rcx = t75;

    // 0x14020d130: and ecx, r8d
    rcx = t85;

    // 0x14020d133: mov r10, rcx
    r10 = v3579;

    // 0x14020d140: mov r9, rdx
    r9 = v2829;

    // 0x14020d143: xor r9, r8
    r9 = t86;

    // 0x14020d146: imul r9, r8
    r9 = t87;

    // 0x14020d14a: mov rcx, r9
    rcx = v3599;

    // 0x14020d14d: shr rcx, 0x3c
    rcx = t88;

    // 0x14020d151: mov r11, r9
    r11 = v3599;

    // 0x14020d154: shr r11, 0x20
    r11 = t89;

    // 0x14020d158: shr r11, cl
    r11 = t90;

    // 0x14020d15b: and r10d, ebx
    r10 = t91;

    // 0x14020d163: xor r11, r9
    r11 = t92;

    // 0x14020d166: imul r11, r8
    r11 = t93;

    // 0x14020d16a: xor r11, rsi
    r11 = t94;

    // 0x14020d172: add rdi, rax
    rdi = t95;

    // 0x14020d175: mov rax, r11
    rax = v3658;

    // 0x14020d178: sub rax, rdi
    rax = t96;

    // 0x14020d185: add r13, rax
    r13 = t97;

    // 0x14020d188: imul r13, r10
    r13 = t98;

    // 0x14020d19b: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x14020d1b3: mov r9, rsi
    r9 = v3725;

    // 0x14020d1bd: mov rcx, r9
    rcx = v3742;

    // 0x14020d1c4: mov rax, r9
    rax = v3742;

    // 0x14020d1ce: add r13, rdi
    r13 = t99;

    // 0x14020d1e2: mov r8, rsi
    r8 = v3725;

    // 0x14020d1ec: mov rcx, r8
    rcx = v3801;

    // 0x14020d1f3: mov r9, r8
    r9 = v3801;

    // 0x14020d218: sub rdi, r13
    rdi = t100;

    // 0x14020d253: mov r8, rsi
    r8 = v3725;

    // 0x14020d25d: mov rcx, r8
    rcx = v3941;

    // 0x14020d264: mov r9, r8
    r9 = v3941;

    // 0x14020d29b: mov r8, rsi
    r8 = v3725;

    // 0x14020d2a5: mov rcx, r8
    rcx = v4027;

    // 0x14020d2ac: mov r9, r8
    r9 = v4027;

    // 0x14020d2b3: shr r9, cl
    r9 = v4042;

    // 0x14020d2e6: mov r10, rdx
    r10 = v2829;

    // 0x14020d2e9: xor r10, r9
    r10 = t101;

    // 0x14020d2ec: imul r10, r9
    r10 = t102;

    // 0x14020d2f0: mov rcx, r10
    rcx = v4118;

    // 0x14020d2f3: shr rcx, 0x3c
    rcx = t103;

    // 0x14020d2f7: mov r8, r10
    r8 = v4118;

    // 0x14020d2fa: shr r8, 0x20
    r8 = t104;

    // 0x14020d2fe: shr r8, cl
    r8 = t105;

    // 0x14020d30b: mov r15, rdx
    r15 = v2829;

    // 0x14020d30e: xor r15, r11
    r15 = t106;

    // 0x14020d311: imul r15, r11
    r15 = t107;

    // 0x14020d315: mov rcx, r15
    rcx = v4158;

    // 0x14020d318: shr rcx, 0x3c
    rcx = t108;

    // 0x14020d31c: mov rdi, r15
    rdi = v4158;

    // 0x14020d31f: shr rdi, 0x20
    rdi = t109;

    // 0x14020d323: shr rdi, cl
    rdi = t110;

    // 0x14020d326: xor r8, r10
    r8 = t111;

    // 0x14020d329: imul r8, r9
    r8 = t112;

    // 0x14020d32d: xor rdi, r15
    rdi = t113;

    // 0x14020d330: imul rdi, r11
    rdi = t114;

    // 0x14020d334: xor r8, rdi
    r8 = t115;

    // 0x14020d341: xor r9, r8
    r9 = t116;

    // 0x14020d34e: mov r10, rdx
    r10 = v2829;

    // 0x14020d351: xor r10, r8
    r10 = t117;

    // 0x14020d354: imul r10, r8
    r10 = t118;

    // 0x14020d358: mov rcx, r10
    rcx = v4236;

    // 0x14020d35b: shr rcx, 0x3c
    rcx = t119;

    // 0x14020d35f: mov r11, r10
    r11 = v4236;

    // 0x14020d362: shr r11, 0x20
    r11 = t120;

    // 0x14020d366: shr r11, cl
    r11 = t121;

    // 0x14020d369: xor r11, r10
    r11 = t122;

    // 0x14020d36c: imul r11, r8
    r11 = t123;

    // 0x14020d370: xor r11, rdi
    r11 = t124;

    // 0x14020d37d: xor rcx, r11
    rcx = t125;

    // 0x14020d389: or rcx, r9
    rcx = t126;

    // 0x14020d38c: sete bl
    rbx = t127;

    // 0x14020d399: xor rdx, r8
    rdx = t128;

    // 0x14020d39c: imul rdx, r8
    rdx = t129;

    // 0x14020d3a0: mov rcx, rdx
    rcx = v4326;

    // 0x14020d3a3: shr rcx, 0x3c
    rcx = t130;

    // 0x14020d3a7: mov r9, rdx
    r9 = v4326;

    // 0x14020d3aa: shr r9, 0x20
    r9 = t131;

    // 0x14020d3ae: shr r9, cl
    r9 = t132;

    // 0x14020d3b1: xor r9, rdx
    r9 = t133;

    // 0x14020d3b4: imul r9, r8
    r9 = t134;

    // 0x14020d3b8: xor r9, rdi
    r9 = t135;

    // 0x14020d3cb: sete r15b
    r15 = t136;

    // 0x14020d3cf: and r15d, ebx
    r15 = t137;

    // 0x14020d3e3: mov rcx, rsi
    rcx = v4409;

    // 0x14020d3ea: mov rbx, rsi
    rbx = v4409;

    // 0x14020d3fe: mov rax, rbx
    rax = v4449;

    // 0x14020d401: sub rax, r13
    rax = t138;

    // 0x14020d404: mov rdi, qword ptr [rsp + 8]
    rdi = v3880;

    // 0x14020d409: sub rax, rdi
    rax = v4458;

    // 0x14020d416: add r14, rax
    r14 = t139;

    // 0x14020d419: or r10d, r15d
    r10 = t137;

    // 0x14020d451: mov r12, qword ptr [rsp + 0x50]
    r12 = v2673;

    // 0x14020d456: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2742;

    // 0x14020d468: mov r8, r9
    r8 = v4561;

    // 0x14020d472: mov rcx, r8
    rcx = v4574;

    // 0x14020d479: mov rax, r8
    rax = v4574;

    // 0x14020d494: mov r8, r9
    r8 = v4561;

    // 0x14020d49e: mov rcx, r8
    rcx = v4625;

    // 0x14020d4a5: mov r11, r8
    r11 = v4625;

    // 0x14020d4cc: add r8, r13
    r8 = v3771;

    // 0x14020d4d9: sub r10, r8
    r10 = t140;

    // 0x14020d500: mov rdi, r9
    rdi = v4561;

    // 0x14020d50a: mov rcx, rdi
    rcx = v4762;

    // 0x14020d511: mov rsi, rdi
    rsi = v4762;

    // 0x14020d543: mov r11, r9
    r11 = v4561;

    // 0x14020d54d: mov rcx, r11
    rcx = v4846;

    // 0x14020d554: mov rdi, r11
    rdi = v4846;

    // 0x14020d57f: mov rdi, rcx
    rdi = v4907;

    // 0x14020d593: mov rcx, r9
    rcx = v4925;

    // 0x14020d59a: mov rdx, r9
    rdx = v4925;

    // 0x14020d5a1: shr rdx, cl
    rdx = v4940;

    // 0x14020d5b0: mov rbp, qword ptr [r12]
    rbp = v2710;

    // 0x14020d5c4: sub rdx, r13
    rdx = t141;

    // 0x14020d5c7: sub rdx, qword ptr [rsp + 8]
    rdx = v4999;

    // 0x14020d5cc: sub rdx, r14
    rdx = v5007;

    // 0x14020d5cf: sub rdx, r10
    rdx = v5015;

    // 0x14020d5dc: add rsi, rdx
    rsi = t142;

    // 0x14020d5df: add r8, rbp
    r8 = t143;

    // 0x14020d5e2: add r8, r10
    r8 = v5041;

    // 0x14020d5ef: add rdx, r8
    rdx = t144;

    // 0x14020d5f2: mov rcx, rdi
    rcx = v4954;

    // 0x14020d5fe: add rdx, rsi
    rdx = v5059;

    // 0x14020d606: mov r11, qword ptr [rsp + 0x48]
    r11 = v3140;

    // 0x14020d611: mov r8b, byte ptr [rsp + 0x10]
    r8 = t145;

    // 0x14020d616: or r8b, sil
    r8 = t146;

    // 0x14020d619: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14020d61e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14020d626: sub rsi, rdi
    rsi = t147;

    // 0x14020d631: or r8, rcx
    r8 = v5132;

    // 0x14020d634: imul r8, rsi
    r8 = v5122;

    // 0x14020d638: add r8, rdi
    r8 = t148;

    // 0x14020d63b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14020d648: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x14020d667: mov r9d, dword ptr [rsp + 0x28]
    r9 = t149;

    // 0x14020d66c: and r9d, r8d
    r9 = t150;

    // 0x14020d66f: mov ecx, dword ptr [rsp + 0x2c]
    rcx = t151;

    // 0x14020d673: and ecx, dword ptr [rsp + 0x34]
    rcx = t152;

    // 0x14020d677: and ecx, r9d
    rcx = t153;

    // 0x14020d684: mov r9, rbp
    r9 = v4979;

    // 0x14020d6a5: imul ebp, ecx
    rbp = t154;

    // 0x14020d6a8: add ebp, r8d
    rbp = t155;

    // 0x14020d6bc: or edx, r15d
    rdx = t137;

    // 0x14020d6de: sub r13d, ebp
    r13 = t156;

    // 0x14020d6e1: lea r9d, [r10 + r13]
    r9 = t157;

    // 0x14020d6e9: lea ebx, [r8 + r13]
    rbx = t158;

    // 0x14020d6ed: sub ebx, r9d
    rbx = t158;

    // 0x14020d6fa: sub r15d, ebp
    r15 = t159;

    // 0x14020d6fd: sub r15d, r9d
    r15 = t159;

    // 0x14020d700: add r13d, eax
    r13 = t160;

    // 0x14020d703: sub r13d, r9d
    r13 = t160;

    // 0x14020d706: add r9d, ebp
    r9 = t155;

    // 0x14020d70c: sub r15d, ebx
    r15 = t159;

    // 0x14020d70f: sub r13d, ebx
    r13 = t160;

    // 0x14020d712: add r9d, ebx
    r9 = t155;

    // 0x14020d715: add r15d, 0x2540222
    r15 = t161;

    // 0x14020d71c: mov rbp, qword ptr [rsp + 0x58]
    rbp = v4683;

    // 0x14020d725: sub r13d, r15d
    r13 = t160;

    // 0x14020d728: add r9d, r15d
    r9 = t155;

    // 0x14020d72b: mov rsi, qword ptr [rsp + 0x38]
    rsi = v4954;

    // 0x14020d734: lea ebx, [r9 + r13]
    rbx = t155;

    // 0x14020d738: add ebx, 0xf2e85fea
    rbx = t162;

    // 0x14020d75f: imul edi, ecx
    rdi = t163;

    // 0x14020d762: add edi, r14d
    rdi = t164;

    // 0x14020d765: mov r9, r10
    r9 = v5171;

    // 0x14020d76c: sub r15d, edi
    r15 = t165;

    // 0x14020d76f: add r9d, r15d
    r9 = t166;

    // 0x14020d77c: add r8d, r15d
    r8 = t167;

    // 0x14020d77f: sub r8d, r9d
    r8 = t167;

    // 0x14020d78a: add eax, r15d
    rax = t168;

    // 0x14020d7a4: sub r14d, edi
    r14 = t169;

    // 0x14020d7a7: sub r14d, r9d
    r14 = t169;

    // 0x14020d7aa: sub eax, r9d
    rax = t168;

    // 0x14020d7ad: add r9d, edi
    r9 = t164;

    // 0x14020d7b0: sub r14d, r8d
    r14 = t169;

    // 0x14020d7b3: sub eax, r8d
    rax = t168;

    // 0x14020d7b6: add r9d, r8d
    r9 = t164;

    // 0x14020d7b9: add r14d, 0xc5f4eeda
    r14 = t170;

    // 0x14020d7c0: mov rdx, rbp
    rdx = v5474;

    // 0x14020d7c7: sub eax, r14d
    rax = t168;

    // 0x14020d7ca: add r9d, r14d
    r9 = t164;

    // 0x14020d7d0: add eax, r9d
    rax = t164;

    // 0x14020d7d3: add eax, 0xf8341cf
    rax = t171;

    // 0x14020d7ea: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4979;

    // 0x14020d7f2: add rdi, qword ptr [rsp + 0x78]
    rdi = t172;

    // 0x14020d7f7: mov r14, qword ptr [rsp + 0x70]
    r14 = v3629;

    // 0x14020d7fc: imul rdi, r14
    rdi = t173;

    // 0x14020d800: add rbx, qword ptr [r12 + 0x120]
    rbx = t174;

    // 0x14020d808: sub rbx, rdi
    rbx = t175;

    // 0x14020d815: add r8, rbx
    r8 = t176;

    // 0x14020d818: mov r15, qword ptr [rsp + 0x68]
    r15 = v3867;

    // 0x14020d821: mov r11, qword ptr [rsp + 0x10]
    r11 = v5158;

    // 0x14020d82a: mov r9, rax
    r9 = v5834;

    // 0x14020d82d: sub r9, rdi
    r9 = t177;

    // 0x14020d830: sub r9, r8
    r9 = v5838;

    // 0x14020d83d: add rbx, r9
    rbx = t178;

    // 0x14020d840: add r8, rdi
    r8 = v5796;

    // 0x14020d84d: add rdi, r8
    rdi = t179;

    // 0x14020d854: add rdi, rbx
    rdi = v5874;

    // 0x14020d869: mov r8, r10
    r8 = v5171;

    // 0x14020d875: mov rbx, r10
    rbx = v5171;

    // 0x14020d8cb: add r8, rdi
    r8 = v6047;

    // 0x14020d8f5: mov rdi, qword ptr [rsp + 0x88]
    rdi = v3186;

    // 0x14020d8fd: imul rax, rdi
    rax = t180;

    // 0x14020d90b: imul rcx, rdi
    rcx = t181;

    // 0x14020d919: add rdi, rcx
    rdi = t182;

    // 0x14020d91c: imul rdi, qword ptr [rsp + 0x80]
    rdi = v6115;

    // 0x14020d925: sub rcx, rdi
    rcx = t183;

    // 0x14020d932: add r8, rcx
    r8 = t184;

    // 0x14020d935: imul r8, r14
    r8 = t185;

    // 0x14020d939: sub rcx, r8
    rcx = t186;

    // 0x14020d946: add r9, rcx
    r9 = t187;

    // 0x14020d94d: sub rcx, r9
    rcx = v6149;

    // 0x14020d95a: lea rbx, [rcx + r10]
    rbx = t188;

    // 0x14020d964: sub rcx, rbx
    rcx = v6171;

    // 0x14020d971: add r14, rcx
    r14 = t189;

    // 0x14020d978: sub rcx, r14
    rcx = v6187;

    // 0x14020d97b: add rcx, r10
    rcx = t190;

    // 0x14020d982: add rax, r11
    rax = t191;

    // 0x14020d985: add rax, rdi
    rax = t192;

    // 0x14020d988: add rax, r8
    rax = t193;

    // 0x14020d98b: add rax, r9
    rax = v6245;

    // 0x14020d98e: add rax, rbx
    rax = v6253;

    // 0x14020d991: add rax, r14
    rax = v6261;

    // 0x14020d994: add rax, rcx
    rax = v6269;

    // 0x14020d9a1: add rcx, rax
    rcx = t194;

    // 0x14020d9a4: add rcx, qword ptr [rsp + 8]
    rcx = t195;

    // 0x14020d9b0: pop rbp
    rbp = v2057;

    // 0x14156afb4: mov rbp, rsp
    rbp = v6316;

    // 0x14156afb7: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x14156afbe: mov rax, qword ptr [r12]
    rax = v5084;

    // 0x14156afc9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14156afde: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x14156afe6: mov r14, qword ptr [r12 + 0x198]
    r14 = t196;

    // 0x14156aff8: xor rax, r14
    rax = t197;

    // 0x14156b00a: setb dl
    rdx = t198;

    // 0x14156b027: seta dl
    rdx = t199;

    // 0x14156b02a: mov r8, rdx
    r8 = v6448;

    // 0x14156b034: sub r10, r13
    r10 = t200;

    // 0x14156b045: sub rdx, rax
    rdx = t201;

    // 0x14156b056: add rcx, r13
    rcx = t202;

    // 0x14156b059: add rcx, rax
    rcx = t203;

    // 0x14156b05c: mov rsi, rcx
    rsi = v6504;

    // 0x14156b063: lea rax, [rdx + r10]
    rax = t204;

    // 0x14156b067: imul rax, r8
    rax = t205;

    // 0x14156b06b: mov rbx, r8
    rbx = v6450;

    // 0x14156b06e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14156b09e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14156b0ad: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14156b0bc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14156b0e9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14156b116: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14156b15d: mov rdx, rcx
    rdx = v6741;

    // 0x14156b160: mov r10, rcx
    r10 = v6741;

    // 0x14156b163: xor rdx, rax
    rdx = v6743;

    // 0x14156b16a: mov rcx, rdx
    rcx = v6756;

    // 0x14156b171: mov rsi, rdx
    rsi = v6756;

    // 0x14156b17e: mov r8, rsi
    r8 = v6785;

    // 0x14156b18b: mov rdi, r10
    rdi = v6747;

    // 0x14156b18e: xor rdi, rsi
    rdi = v6794;

    // 0x14156b195: mov rcx, rdi
    rcx = v6805;

    // 0x14156b19c: mov rdx, rdi
    rdx = v6805;

    // 0x14156b1be: mov rsi, r10
    rsi = v6747;

    // 0x14156b1c8: xor rsi, rax
    rsi = v6856;

    // 0x14156b1cf: mov rcx, rsi
    rcx = v6878;

    // 0x14156b1d6: mov rdi, rsi
    rdi = v6878;

    // 0x14156b1f7: mov r11, r8
    r11 = v6834;

    // 0x14156b20e: mov rdi, rax
    rdi = v6949;

    // 0x14156b21b: xor rax, r14
    rax = t206;

    // 0x14156b225: sub rdx, r13
    rdx = t207;

    // 0x14156b22c: mov rsi, rdx
    rsi = v6969;

    // 0x14156b22f: sub rsi, rax
    rsi = t208;

    // 0x14156b23c: add rsi, rdx
    rsi = t209;

    // 0x14156b23f: mov r15, rsi
    r15 = v7000;

    // 0x14156b248: or rdi, rcx
    rdi = v6909;

    // 0x14156b260: mov r8, r10
    r8 = v6747;

    // 0x14156b263: xor r8, rdi
    r8 = v7048;

    // 0x14156b26a: mov rcx, r8
    rcx = v7059;

    // 0x14156b271: mov r9, r8
    r9 = v7059;

    // 0x14156b2a3: mov r14, qword ptr [rbp - 0x20]
    r14 = v6454;

    // 0x14156b2a7: mov rsi, r14
    rsi = v7137;

    // 0x14156b2aa: sub rsi, rax
    rsi = t210;

    // 0x14156b2ad: add rsi, rdx
    rsi = t211;

    // 0x14156b2c1: add rdx, r13
    rdx = t212;

    // 0x14156b2cb: add rdx, rax
    rdx = t213;

    // 0x14156b2d2: mov rax, rcx
    rax = v7130;

    // 0x14156b2d5: mov r11, rcx
    r11 = v7130;

    // 0x14156b2dc: imul rax, r15
    rax = v7008;

    // 0x14156b2e0: mov rcx, rsi
    rcx = v7149;

    // 0x14156b2e3: sub rcx, rax
    rcx = t214;

    // 0x14156b2e6: imul rcx, rbx
    rcx = t215;

    // 0x14156b2ea: mov r15, rbx
    r15 = v6531;

    // 0x14156b2f1: add rax, rdx
    rax = t216;

    // 0x14156b301: mov rsi, rbx
    rsi = v7262;

    // 0x14156b304: xor rsi, rdx
    rsi = v7264;

    // 0x14156b30b: mov rcx, rsi
    rcx = v7275;

    // 0x14156b312: mov rax, rsi
    rax = v7275;

    // 0x14156b326: mov r8, rbx
    r8 = v7262;

    // 0x14156b329: xor r8, rdi
    r8 = v7304;

    // 0x14156b330: mov rcx, r8
    rcx = v7315;

    // 0x14156b337: mov r9, r8
    r9 = v7315;

    // 0x14156b369: mov rdi, rbx
    rdi = v7262;

    // 0x14156b36c: xor rdi, rsi
    rdi = v7382;

    // 0x14156b373: mov rcx, rdi
    rcx = v7393;

    // 0x14156b37a: mov r8, rdi
    r8 = v7393;

    // 0x14156b3a5: mov rdi, rbx
    rdi = v7262;

    // 0x14156b3a8: xor rdi, rsi
    rdi = v7449;

    // 0x14156b3af: mov rcx, rdi
    rcx = v7460;

    // 0x14156b3b6: mov r8, rdi
    r8 = v7460;

    // 0x14156b3db: mov r10, qword ptr [rbp - 0x40]
    r10 = v6379;

    // 0x14156b3df: xor rdi, r10
    rdi = t217;

    // 0x14156b3ec: sub rax, rdi
    rax = t218;

    // 0x14156b43f: mov r8, rdx
    r8 = v7648;

    // 0x14156b47a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6969;

    // 0x14156b47e: add rcx, rax
    rcx = t219;

    // 0x14156b481: add rax, r14
    rax = t220;

    // 0x14156b484: or rdx, r11
    rdx = v7210;

    // 0x14156b48b: imul rcx, rdx
    rcx = v7741;

    // 0x14156b48f: sub rax, rcx
    rax = t221;

    // 0x14156b492: add rdi, r13
    rdi = t222;

    // 0x14156b495: add rdi, rcx
    rdi = t223;

    // 0x14156b498: imul rax, r15
    rax = t224;

    // 0x14156b49c: add rdi, rax
    rdi = t225;

    // 0x14156b4cd: mov r9, rcx
    r9 = v7853;

    // 0x14156b4db: mov r8, rdx
    r8 = v7870;

    // 0x14156b50e: mov esi, r10d
    rsi = t226;

    // 0x14156b511: neg sil
    rsi = t227;

    // 0x14156b518: sub sil, bl
    rsi = t228;

    // 0x14156b51b: add sil, 5
    rsi = t229;

    // 0x14156b51f: and sil, 7
    rsi = t230;

    // 0x14156b527: sete sil
    rsi = t231;

    // 0x14156b52b: and sil, bl
    rsi = t232;

    // 0x14156b52e: or sil, cl
    rsi = t232;

    // 0x14156b531: sub cl, sil
    rcx = t233;

    // 0x14156b534: shl cl, 6
    rcx = t234;

    // 0x14156b537: or cl, dl
    rcx = t235;

    // 0x14156b7c5: mov rax, qword ptr [rbp - 0xc8]
    rax = v6747;

    // 0x14156b7cc: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7262;

    // 0x14156b7df: mov rcx, rax
    rcx = v9155;

    // 0x14156b7e2: mov r8, rax
    r8 = v9155;

    // 0x14156b7f4: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v7652;

    // 0x14156b805: or r12, rsi
    r12 = v9212;

    // 0x14156b80a: mov rsi, r8
    rsi = v9172;

    // 0x14156b83c: or r12, rdi
    r12 = v9297;

    // 0x14156b83f: mov rsi, r9
    rsi = v9157;

    // 0x14156b855: sub r15, r12
    r15 = v9343;

    // 0x14156b858: imul r15, qword ptr [rbp - 0x20]
    r15 = v9345;

    // 0x14156b864: sub rax, r12
    rax = v9357;

    // 0x14156b86a: imul rax, qword ptr [rbp - 0x58]
    rax = t236;

    // 0x14156b8ad: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7807;

    // 0x14156b8bb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6611;

    // 0x14156b8dc: mov rsi, rdx
    rsi = v9499;

    // 0x14156b8f5: mov r10, rsi
    r10 = v9546;

    // 0x14156b92a: mov r8, r10
    r8 = v9590;

    // 0x14156b93e: add r12, r15
    r12 = v9353;

    // 0x14156b941: mov r15, qword ptr [rbp - 0x40]
    r15 = v6379;

    // 0x14156b945: sub dil, r15b
    rdi = t237;

    // 0x14156b948: add dil, r9b
    rdi = t237;

    // 0x14156b94b: and dil, 7
    rdi = t238;

    // 0x14156b953: sete dil
    rdi = t239;

    // 0x14156b963: add sil, r15b
    rsi = t240;

    // 0x14156b966: add sil, r14b
    rsi = t240;

    // 0x14156b969: and sil, 7
    rsi = t241;

    // 0x14156b971: sete sil
    rsi = t242;

    // 0x14156b98f: mov rax, qword ptr [rbp - 0x38]
    rax = v9375;

    // 0x14156b9a1: mov r11, qword ptr [rbp - 0x88]
    r11 = v7807;

    // 0x14156b9ce: mov rdi, rcx
    rdi = v9922;

    // 0x14156ba15: mov r8, qword ptr [rbp - 0x78]
    r8 = v7189;

    // 0x14156ba19: mov rcx, r8
    rcx = v10073;

    // 0x14156ba23: sub rcx, rbx
    rcx = t243;

    // 0x14156ba26: mov rax, qword ptr [rbp - 0xf0]
    rax = v7833;

    // 0x14156ba3b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7562;

    // 0x14156ba4b: or rax, rsi
    rax = v10089;

    // 0x14156ba4e: imul rax, rcx
    rax = v10079;

    // 0x14156ba5c: xor rcx, r15
    rcx = t244;

    // 0x14156ba5f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6377;

    // 0x14156ba66: mov rdx, rsi
    rdx = v10153;

    // 0x14156ba69: sub rdx, rbx
    rdx = t245;

    // 0x14156ba6c: add rdx, rcx
    rdx = t246;

    // 0x14156ba6f: sub rdx, rax
    rdx = t247;

    // 0x14156ba7c: add rcx, rdx
    rcx = t248;

    // 0x14156ba7f: add rax, rbx
    rax = t249;

    // 0x14156ba82: mov r9, qword ptr [rbp - 0x58]
    r9 = v6531;

    // 0x14156ba86: imul rcx, r9
    rcx = t250;

    // 0x14156ba8d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7000;

    // 0x14156ba91: mov r11, qword ptr [rbp - 0x20]
    r11 = v7757;

    // 0x14156ba95: imul rcx, r11
    rcx = v10207;

    // 0x14156ba99: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7149;

    // 0x14156baa0: sub rdi, rcx
    rdi = t251;

    // 0x14156baa3: add rcx, r8
    rcx = t252;

    // 0x14156baa6: mov r8, rcx
    r8 = v10225;

    // 0x14156baa9: imul rdi, r9
    rdi = t253;

    // 0x14156baad: mov r10, rdi
    r10 = v10235;

    // 0x14156bab0: mov rcx, rax
    rcx = v10205;

    // 0x14156baf7: xor rax, r15
    rax = t254;

    // 0x14156bafa: mov r10, r15
    r10 = v9725;

    // 0x14156bafd: mov rcx, rsi
    rcx = v10153;

    // 0x14156bb07: sub rcx, r8
    rcx = t255;

    // 0x14156bb0a: add rcx, rax
    rcx = t256;

    // 0x14156bb17: add rax, rcx
    rax = t257;

    // 0x14156bb1a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6969;

    // 0x14156bb1e: add rcx, qword ptr [rbp - 0x80]
    rcx = t258;

    // 0x14156bb22: imul rcx, r11
    rcx = v10388;

    // 0x14156bb2a: imul rax, r9
    rax = t259;

    // 0x14156bb2e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6533;

    // 0x14156bb35: mov ecx, esi
    rcx = t260;

    // 0x14156bb3d: and ecx, r11d
    rcx = t261;

    // 0x14156bb40: lea edi, [rsi + 0x10]
    rdi = t262;

    // 0x14156bb43: and edi, r11d
    rdi = t263;

    // 0x14156bb46: mov rdx, rsi
    rdx = v10415;

    // 0x14156bb49: mov r9, rsi
    r9 = v10415;

    // 0x14156bb4c: shr rdx, 0x1b
    rdx = t264;

    // 0x14156bb50: mov esi, edx
    rsi = t265;

    // 0x14156bb52: and esi, r11d
    rsi = t266;

    // 0x14156bb57: adc edx, 0
    rdx = t267;

    // 0x14156bb5a: mov ecx, edx
    rcx = t267;

    // 0x14156bb5c: shl rdx, 0x1b
    rdx = t268;

    // 0x14156bb60: or rdi, rdx
    rdi = t269;

    // 0x14156bb63: and ecx, r11d
    rcx = t270;

    // 0x14156bb66: shr r9, 0x36
    r9 = t271;

    // 0x14156bb6c: adc r9w, 0
    r9 = t272;

    // 0x14156bb71: movdqu xmm0, xmmword ptr [rax + r8]
    zmm0 = 0x0;

    // 0x14156bb77: mov rax, qword ptr [rbp - 0xe8]
    rax = v6572;

    // 0x14156bb7e: mov rdx, rax
    rdx = v10529;

    // 0x14156bb8c: mov rcx, rax
    rcx = v10529;

    // 0x14156bb8f: mov rsi, rax
    rsi = v10529;

    // 0x14156bba9: mov r13, rsi
    r13 = v10553;

    // 0x14156bbbe: mov rax, rsi
    rax = v10553;

    // 0x14156bbda: mov rax, rsi
    rax = v10553;

    // 0x14156bbec: or r13, rax
    r13 = v10695;

    // 0x14156bbef: mov rax, rsi
    rax = v10553;

    // 0x14156bbf2: mov r15, rsi
    r15 = v10553;

    // 0x14156bc06: or r13, rax
    r13 = v10713;

    // 0x14156bc09: mov r8, qword ptr [rbp - 0x10]
    r8 = v6728;

    // 0x14156bc0d: mov rax, r8
    rax = v10736;

    // 0x14156bc2c: or r13, rax
    r13 = v10758;

    // 0x14156bc2f: mov rax, r8
    rax = v10736;

    // 0x14156bc36: mov r14, rax
    r14 = v10783;

    // 0x14156bc4a: or r13, rax
    r13 = v10792;

    // 0x14156bc4d: movzx eax, r9w
    rax = t273;

    // 0x14156bc51: shl rax, 0x36
    rax = t274;

    // 0x14156bc5f: mov rsi, r13
    rsi = v10808;

    // 0x14156bc62: xor rsi, rdx
    rsi = v10826;

    // 0x14156bc69: mov rcx, rsi
    rcx = v10837;

    // 0x14156bc70: mov r12, rsi
    r12 = v10837;

    // 0x14156bc84: and rdi, rcx
    rdi = t275;

    // 0x14156bc87: or rdi, rax
    rdi = t276;

    // 0x14156bca2: mov rdx, r13
    rdx = v10808;

    // 0x14156bca5: xor rdx, rax
    rdx = v10904;

    // 0x14156bcac: mov rcx, rdx
    rcx = v10915;

    // 0x14156bcb3: mov rsi, rdx
    rsi = v10915;

    // 0x14156bcc4: sub rbx, rdi
    rbx = t277;

    // 0x14156bcce: mov rax, r15
    rax = v10711;

    // 0x14156bcd5: mov r9, rax
    r9 = v10976;

    // 0x14156bd16: mov rdx, r13
    rdx = v10808;

    // 0x14156bd19: xor rdx, rax
    rdx = v11051;

    // 0x14156bd20: mov rcx, rdx
    rcx = v11062;

    // 0x14156bd27: mov rsi, rdx
    rsi = v11062;

    // 0x14156bd65: mov rdx, r13
    rdx = v10808;

    // 0x14156bd68: xor rdx, rax
    rdx = v11146;

    // 0x14156bd6f: mov rcx, rdx
    rcx = v11157;

    // 0x14156bd76: mov rsi, rdx
    rsi = v11157;

    // 0x14156bd9f: mov rdx, r15
    rdx = v10711;

    // 0x14156bdad: mov rax, r8
    rax = v10736;

    // 0x14156bde2: mov r15, r8
    r15 = v10736;

    // 0x14156bdfc: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x14156be01: mov rbx, qword ptr [rbp - 0x180]
    rbx = v6559;

    // 0x14156be08: mov rdx, rbx
    rdx = v11357;

    // 0x14156be14: mov rax, r8
    rax = v11368;

    // 0x14156be23: mov rdx, r9
    rdx = v11389;

    // 0x14156be2a: or r12, rdx
    r12 = v11393;

    // 0x14156be3d: mov rsi, rbx
    rsi = v11357;

    // 0x14156be44: mov rdi, r8
    rdi = v11368;

    // 0x14156be82: or r12, rax
    r12 = v11534;

    // 0x14156be85: mov r14, qword ptr [rbp - 0x28]
    r14 = v6546;

    // 0x14156be89: mov rcx, r14
    rcx = v11557;

    // 0x14156be95: mov rax, rsi
    rax = v11568;

    // 0x14156bea1: mov rcx, rdi
    rcx = v11587;

    // 0x14156bea4: mov r9, rdi
    r9 = v11587;

    // 0x14156beae: or r12, rcx
    r12 = v11593;

    // 0x14156beb1: mov rcx, r8
    rcx = v11368;

    // 0x14156bec3: mov rcx, r14
    rcx = v11557;

    // 0x14156beca: mov rdi, r8
    rdi = v11368;

    // 0x14156bed8: mov rdi, rsi
    rdi = v11568;

    // 0x14156bf13: or r12, rax
    r12 = v11758;

    // 0x14156bf1c: mov eax, r10d
    rax = t278;

    // 0x14156bf1f: xor al, 0x44
    rax = t279;

    // 0x14156bf21: add al, 0x1e
    rax = t280;

    // 0x14156bf26: mul cl
    rax = t281;

    // 0x14156bf28: mov r15, qword ptr [rbp - 0x48]
    r15 = v10205;

    // 0x14156bf4d: or r12, rcx
    r12 = v11839;

    // 0x14156bf50: mov ecx, eax
    rcx = t282;

    // 0x14156bf52: and cl, 0x1f
    rcx = t283;

    // 0x14156bf66: shr al, 5
    rax = t284;

    // 0x14156bf6c: adc al, dil
    rax = t284;

    // 0x14156bf8a: or r12, rax
    r12 = v11931;

    // 0x14156bf8d: mov rdi, r14
    rdi = v11557;

    // 0x14156bf98: mov rax, rcx
    rax = v11966;

    // 0x14156bf9b: mov r11, rcx
    r11 = v11966;

    // 0x14156bfaf: or r12, rax
    r12 = v11972;

    // 0x14156bfff: or r12, rax
    r12 = v12108;

    // 0x14156c00c: mov r9, r12
    r9 = v12124;

    // 0x14156c00f: xor r9, rdi
    r9 = v12131;

    // 0x14156c016: mov rcx, r9
    rcx = v12142;

    // 0x14156c01d: mov rax, r9
    rax = v12142;

    // 0x14156c034: mov r11, r12
    r11 = v12124;

    // 0x14156c037: xor r11, r9
    r11 = v12178;

    // 0x14156c03e: mov rcx, r11
    rcx = v12189;

    // 0x14156c045: mov r10, r11
    r10 = v12189;

    // 0x14156c05d: mov r11, r10
    r11 = v12229;

    // 0x14156c086: mov rdi, r12
    rdi = v12124;

    // 0x14156c089: xor rdi, rax
    rdi = v12270;

    // 0x14156c090: mov rcx, rdi
    rcx = v12281;

    // 0x14156c097: mov r9, rdi
    r9 = v12281;

    // 0x14156c0da: mov rdi, r12
    rdi = v12124;

    // 0x14156c0dd: xor rdi, rax
    rdi = v12374;

    // 0x14156c0e4: mov rcx, rdi
    rcx = v12385;

    // 0x14156c0eb: mov r9, rdi
    r9 = v12385;

    // 0x14156c13b: mov r14, rbx
    r14 = v11357;

    // 0x14156c15f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6728;

    // 0x14156c16d: mov r9, r15
    r9 = v11816;

    // 0x14156c1d2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6546;

    // 0x14156c207: mov rcx, rbx
    rcx = v12779;

    // 0x14156c20e: mov rdx, r8
    rdx = v11368;

    // 0x14156c21c: mov rdx, rsi
    rdx = v11568;

    // 0x14156c251: mov rcx, r14
    rcx = v12511;

    // 0x14156c258: mov rax, r8
    rax = v11368;

    // 0x14156c27f: mov rcx, r14
    rcx = v12511;

    // 0x14156c286: mov rdi, r8
    rdi = v11368;

    // 0x14156c2bd: mov rdx, rbx
    rdx = v12779;

    // 0x14156c2c4: mov rax, rsi
    rax = v11568;

    // 0x14156c2d2: mov rdx, rdi
    rdx = v13200;

    // 0x14156c2d5: mov r10, rdi
    r10 = v13200;

    // 0x14156c2dc: or r15, rdx
    r15 = v13206;

    // 0x14156c2e6: mov rdx, r14
    rdx = v12511;

    // 0x14156c2ee: mov rdi, rsi
    rdi = v11568;

    // 0x14156c32c: or r15, rax
    r15 = v13333;

    // 0x14156c32f: mov rcx, rbx
    rcx = v12779;

    // 0x14156c336: mov r10b, byte ptr [rbp - 0x64]
    r10 = t285;

    // 0x14156c33a: mov eax, r10d
    rax = t286;

    // 0x14156c33d: mul cl
    rax = t287;

    // 0x14156c33f: mov rdx, rsi
    rdx = v11568;

    // 0x14156c34b: mov rdi, rdx
    rdi = v13383;

    // 0x14156c35f: or r15, rcx
    r15 = v13395;

    // 0x14156c362: mov rcx, r8
    rcx = v11368;

    // 0x14156c370: mov ecx, eax
    rcx = t288;

    // 0x14156c372: and cl, 0x1f
    rcx = t289;

    // 0x14156c380: mov rdx, r8
    rdx = v11368;

    // 0x14156c38e: mov rdx, rsi
    rdx = v11568;

    // 0x14156c395: shr al, 5
    rax = t290;

    // 0x14156c39b: adc al, dl
    rax = t290;

    // 0x14156c3b8: or r15, rax
    r15 = v13531;

    // 0x14156c3cf: mov rcx, r11
    rcx = v13582;

    // 0x14156c3e3: or r15, rcx
    r15 = v13586;

    // 0x14156c42d: or r15, rax
    r15 = v13720;

    // 0x14156c430: mov rcx, rbx
    rcx = v12779;

    // 0x14156c437: mov rax, rsi
    rax = v11568;

    // 0x14156c446: mov rcx, r11
    rcx = v13771;

    // 0x14156c45a: or r15, rcx
    r15 = v13775;

    // 0x14156c464: mov rcx, rbx
    rcx = v12779;

    // 0x14156c46b: mov rdi, rsi
    rdi = v11568;

    // 0x14156c4a6: or r15, rax
    r15 = v13909;

    // 0x14156c4b3: mov rdi, r15
    rdi = v13925;

    // 0x14156c4b6: xor rdi, rdx
    rdi = v13932;

    // 0x14156c4bd: mov rcx, rdi
    rcx = v13943;

    // 0x14156c4c4: mov rax, rdi
    rax = v13943;

    // 0x14156c4db: mov r9, r15
    r9 = v13925;

    // 0x14156c4de: xor r9, rdi
    r9 = v13979;

    // 0x14156c4e5: mov rcx, r9
    rcx = v13990;

    // 0x14156c4ec: mov r11, r9
    r11 = v13990;

    // 0x14156c523: mov rdx, r15
    rdx = v13925;

    // 0x14156c526: xor rdx, rax
    rdx = v14067;

    // 0x14156c52d: mov rcx, rdx
    rcx = v14078;

    // 0x14156c534: mov rdi, rdx
    rdi = v14078;

    // 0x14156c56f: mov rdx, r15
    rdx = v13925;

    // 0x14156c572: xor rdx, rax
    rdx = v14166;

    // 0x14156c579: mov rcx, rdx
    rcx = v14177;

    // 0x14156c580: mov rdi, rdx
    rdi = v14177;

    // 0x14156c5ae: mov eax, r10d
    rax = t291;

    // 0x14156c5b1: mul cl
    rax = t292;

    // 0x14156c5be: mov edi, eax
    rdi = t293;

    // 0x14156c5c0: and dil, 0x1f
    rdi = t294;

    // 0x14156c5d4: shr al, 5
    rax = t295;

    // 0x14156c5da: adc al, r11b
    rax = t295;

    // 0x14156c5dd: shl al, 5
    rax = t295;

    // 0x14156c5e0: or al, dl
    rax = t295;

    // 0x14156c635: mov eax, r10d
    rax = t296;

    // 0x14156c638: mov r9, qword ptr [rbp - 0x10]
    r9 = v6728;

    // 0x14156c63c: mul r9b
    rax = t297;

    // 0x14156c63f: mov r8, qword ptr [rbp - 0x48]
    r8 = v10205;

    // 0x14156c643: lea r11d, [r8 + rax]
    r11 = t298;

    // 0x14156c65d: and r11b, 0x1f
    r11 = t299;

    // 0x14156c66e: shr al, 5
    rax = t300;

    // 0x14156c674: adc al, dil
    rax = t300;

    // 0x14156c68c: mov rcx, r9
    rcx = v14523;

    // 0x14156c692: mov eax, r10d
    rax = t301;

    // 0x14156c695: mul cl
    rax = t302;

    // 0x14156c697: mov r11, r8
    r11 = v14529;

    // 0x14156c6b6: mov ecx, eax
    rcx = t303;

    // 0x14156c6b8: and cl, 0x1f
    rcx = t304;

    // 0x14156c6cc: shr al, 5
    rax = t305;

    // 0x14156c6d2: adc al, dil
    rax = t305;

    // 0x14156c6ea: mov rcx, r14
    rcx = v12511;

    // 0x14156c6f1: mov ebx, r10d
    rbx = t306;

    // 0x14156c6f4: mov eax, r10d
    rax = t307;

    // 0x14156c6f7: mul cl
    rax = t308;

    // 0x14156c6f9: mov r10, qword ptr [rbp - 0x88]
    r10 = v13420;

    // 0x14156c70e: or rdx, rdi
    rdx = v14829;

    // 0x14156c71f: shr al, 5
    rax = t309;

    // 0x14156c725: adc al, byte ptr [rbp - 0x190]
    rax = t309;

    // 0x14156c746: or rdx, rax
    rdx = v14913;

    // 0x14156c74f: mov eax, ebx
    rax = t306;

    // 0x14156c751: mul cl
    rax = t310;

    // 0x14156c775: or rdx, rdi
    rdx = v14956;

    // 0x14156c786: shr al, 5
    rax = t311;

    // 0x14156c78c: adc al, byte ptr [rbp - 0x168]
    rax = t311;

    // 0x14156c7ad: or rdx, rax
    rdx = v15045;

    // 0x14156c7b4: mov eax, ebx
    rax = t306;

    // 0x14156c7b6: mul r14b
    rax = t312;

    // 0x14156c7b9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v11616;

    // 0x14156c7db: or rdx, rdi
    rdx = v15086;

    // 0x14156c7ec: shr al, 5
    rax = t313;

    // 0x14156c7f2: adc al, byte ptr [rbp - 0x90]
    rax = t313;

    // 0x14156c813: or rdx, rax
    rdx = v15179;

    // 0x14156c816: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6546;

    // 0x14156c81d: mov eax, ebx
    rax = t306;

    // 0x14156c81f: mul cl
    rax = t314;

    // 0x14156c83e: or rdx, rcx
    rdx = v15227;

    // 0x14156c841: mov ecx, eax
    rcx = t315;

    // 0x14156c843: and cl, 0x1f
    rcx = t316;

    // 0x14156c850: shr al, 5
    rax = t317;

    // 0x14156c856: adc al, sil
    rax = t317;

    // 0x14156c874: or rdx, rax
    rdx = v15326;

    // 0x14156c881: mov rdi, rdx
    rdi = v15333;

    // 0x14156c884: xor rdi, rsi
    rdi = v15340;

    // 0x14156c88b: mov rcx, rdi
    rcx = v15351;

    // 0x14156c892: mov rax, rdi
    rax = v15351;

    // 0x14156c8a9: mov r8, rdx
    r8 = v15333;

    // 0x14156c8ac: xor r8, rdi
    r8 = v15387;

    // 0x14156c8b3: mov rcx, r8
    rcx = v15398;

    // 0x14156c8ba: mov r9, r8
    r9 = v15398;

    // 0x14156c8f7: mov rsi, rdx
    rsi = v15333;

    // 0x14156c8fa: xor rsi, rax
    rsi = v15477;

    // 0x14156c901: mov rcx, rsi
    rcx = v15488;

    // 0x14156c908: mov rdi, rsi
    rdi = v15488;

    // 0x14156c945: mov rsi, rdx
    rsi = v15333;

    // 0x14156c948: xor rsi, rax
    rsi = v15574;

    // 0x14156c94f: mov rcx, rsi
    rcx = v15585;

    // 0x14156c956: mov rdi, rsi
    rdi = v15585;

    // 0x14156c9a9: imul rax, qword ptr [rbp - 0x188]
    rax = v10955;

    // 0x14156c9b1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6475;

    // 0x14156c9b5: sub rcx, qword ptr [rbp - 0x98]
    rcx = t318;

    // 0x14156c9bc: add rcx, qword ptr [rbp - 0x198]
    rcx = t319;

    // 0x14156c9c3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10396;

    // 0x14156c9c7: sub rcx, rsi
    rcx = t320;

    // 0x14156c9ca: add rcx, rax
    rcx = t321;

    // 0x14156c9cd: add rsi, qword ptr [rbp - 0x30]
    rsi = t322;

    // 0x14156c9d1: imul rcx, qword ptr [rbp - 0x58]
    rcx = t323;

    // 0x14156c9e4: mov rsi, rcx
    rsi = v15760;

    // 0x14156c9e7: mov r9, rcx
    r9 = v15760;

    // 0x14156c9ea: xor rsi, rax
    rsi = v15762;

    // 0x14156c9f1: mov rcx, rsi
    rcx = v15775;

    // 0x14156c9f8: mov rdi, rsi
    rdi = v15775;

    // 0x14156ca09: mov r10, rdi
    r10 = v15811;

    // 0x14156ca16: mov rsi, r9
    rsi = v15766;

    // 0x14156ca19: xor rsi, rax
    rsi = v15817;

    // 0x14156ca20: mov rcx, rsi
    rcx = v15828;

    // 0x14156ca27: mov r8, rsi
    r8 = v15828;

    // 0x14156ca3b: mov r14, r9
    r14 = v15766;

    // 0x14156ca3e: xor r14, rdi
    r14 = v15857;

    // 0x14156ca45: mov rcx, r14
    rcx = v15868;

    // 0x14156ca4c: mov rbx, r14
    rbx = v15868;

    // 0x14156caa4: mov rdi, r9
    rdi = v15766;

    // 0x14156caa7: xor rdi, rax
    rdi = v15979;

    // 0x14156caae: mov rcx, rdi
    rcx = v16001;

    // 0x14156cab5: mov rbx, rdi
    rbx = v16001;

    // 0x14156cae4: or rcx, rsi
    rcx = v15963;

    // 0x14156caf5: mov rbx, r9
    rbx = v15766;

    // 0x14156caf8: xor rbx, rsi
    rbx = v16089;

    // 0x14156caff: mov rcx, rbx
    rcx = v16100;

    // 0x14156cb06: mov rdi, rbx
    rdi = v16100;

    // 0x14156cb38: mov r10, rsi
    r10 = v16180;

    // 0x14156cb45: mov rax, qword ptr [rbp - 0xa0]
    rax = v7868;

    // 0x14156cb4c: mov r8, rax
    r8 = v16186;

    // 0x14156cb4f: xor r8, rdi
    r8 = v16184;

    // 0x14156cb56: mov rcx, r8
    rcx = v16197;

    // 0x14156cb5d: mov rsi, r8
    rsi = v16197;

    // 0x14156cb6a: mov r9, r10
    r9 = v16226;

    // 0x14156cb82: mov rdi, rax
    rdi = v16186;

    // 0x14156cb85: mov r11, rax
    r11 = v16186;

    // 0x14156cb88: xor rdi, r10
    rdi = v16257;

    // 0x14156cb8f: mov rcx, rdi
    rcx = v16270;

    // 0x14156cb96: mov r8, rdi
    r8 = v16270;

    // 0x14156cbc1: xor rax, r10
    rax = v16326;

    // 0x14156cbc8: mov rcx, rax
    rcx = v16335;

    // 0x14156cbcf: mov rsi, rax
    rsi = v16335;

    // 0x14156cbf0: imul r14, r9
    r14 = v15939;

    // 0x14156cc1b: mov rax, r11
    rax = v16261;

    // 0x14156cc1e: xor rax, rdi
    rax = v16425;

    // 0x14156cc25: mov rcx, rax
    rcx = v16436;

    // 0x14156cc2c: mov r10, rax
    r10 = v16436;

    // 0x14156cc5e: mov rdi, r11
    rdi = v16261;

    // 0x14156cc61: xor rdi, rax
    rdi = v16502;

    // 0x14156cc68: mov rcx, rdi
    rcx = v16513;

    // 0x14156cc6f: mov r10, rdi
    r10 = v16513;

    // 0x14156cc76: shr r10, cl
    r10 = v16528;

    // 0x14156cc8a: add rsi, r14
    rsi = v16391;

    // 0x14156cca7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6747;

    // 0x14156ccae: xor rdi, rax
    rdi = v16604;

    // 0x14156ccb5: mov rcx, rdi
    rcx = v16615;

    // 0x14156ccbc: mov r8, rdi
    r8 = v16615;

    // 0x14156ccdf: add r14, rsi
    r14 = v16578;

    // 0x14156cce2: mov rax, r8
    rax = v16655;

    // 0x14156ccff: xor r13, rax
    r13 = v16705;

    // 0x14156cd06: mov rcx, r13
    rcx = v16714;

    // 0x14156cd0d: mov rsi, r13
    rsi = v16714;

    // 0x14156cd1a: mov rdi, rsi
    rdi = v16743;

    // 0x14156cd27: xor r12, rsi
    r12 = v16752;

    // 0x14156cd2e: mov rcx, r12
    rcx = v16761;

    // 0x14156cd35: mov r13, r12
    r13 = v16761;

    // 0x14156cd43: mov r10, rdi
    r10 = v16790;

    // 0x14156cd50: xor r15, rax
    r15 = v16796;

    // 0x14156cd57: mov rcx, r15
    rcx = v16805;

    // 0x14156cd5e: mov rdi, r15
    rdi = v16805;

    // 0x14156cd87: mov r11, qword ptr [rbp - 0x40]
    r11 = v6379;

    // 0x14156cd8b: mov eax, r11d
    rax = t324;

    // 0x14156cd8e: xor eax, 0x53
    rax = t325;

    // 0x14156cd91: add eax, 0x5a3460b
    rax = t326;

    // 0x14156cd96: mov ecx, eax
    rcx = t326;

    // 0x14156cda9: xor rdx, rsi
    rdx = v16909;

    // 0x14156cdb0: mov rcx, rdx
    rcx = v16918;

    // 0x14156cdb7: mov r9, rdx
    r9 = v16918;

    // 0x14156cdcf: mov ecx, eax
    rcx = t326;

    // 0x14156cdde: mov r13, r8
    r13 = v16697;

    // 0x14156cde6: mov edi, r11d
    rdi = t327;

    // 0x14156cde9: mov r12, qword ptr [rbp - 0x58]
    r12 = v6531;

    // 0x14156cded: and edi, r12d
    rdi = t328;

    // 0x14156cdf4: lea rsi, [r14 + r13]
    rsi = v16677;

    // 0x14156ce0f: imul r8, rdi
    r8 = t329;

    // 0x14156ce13: mov rcx, r10
    rcx = v16834;

    // 0x14156ce19: sub rcx, r13
    rcx = v17057;

    // 0x14156ce1c: sub rcx, r8
    rcx = t330;

    // 0x14156ce2c: add rdx, rcx
    rdx = t331;

    // 0x14156ce39: mov rax, qword ptr [rbp - 0x30]
    rax = v15766;

    // 0x14156ce3d: mov r10, rax
    r10 = v17101;

    // 0x14156ce40: xor r10, r9
    r10 = v17099;

    // 0x14156ce47: mov rcx, r10
    rcx = v17112;

    // 0x14156ce4e: mov rdi, r10
    rdi = v17112;

    // 0x14156ce62: mov rbx, rax
    rbx = v17101;

    // 0x14156ce65: xor rbx, r11
    rbx = v17141;

    // 0x14156ce6c: mov rcx, rbx
    rcx = v17152;

    // 0x14156ce73: mov r15, rbx
    r15 = v17152;

    // 0x14156ce8b: mov rbx, r12
    rbx = v17003;

    // 0x14156ce94: and cl, bl
    rcx = t332;

    // 0x14156ce96: movzx ecx, cl
    rcx = t333;

    // 0x14156ce99: and ecx, dword ptr [rbp - 0x50]
    rcx = t334;

    // 0x14156cea3: imul rdx, rcx
    rdx = t335;

    // 0x14156cecc: mov r10, rax
    r10 = v17101;

    // 0x14156cecf: xor r10, r9
    r10 = v17264;

    // 0x14156ced6: mov rcx, r10
    rcx = v17275;

    // 0x14156cedd: mov r11, r10
    r11 = v17275;

    // 0x14156cf05: mov r12, r9
    r12 = v17339;

    // 0x14156cf16: mov r10, rax
    r10 = v17101;

    // 0x14156cf19: xor r10, r9
    r10 = v17354;

    // 0x14156cf20: mov rcx, r10
    rcx = v17365;

    // 0x14156cf27: mov r11, r10
    r11 = v17365;

    // 0x14156cf69: mov r11, rax
    r11 = v17101;

    // 0x14156cf6c: mov r12, rax
    r12 = v17101;

    // 0x14156cf6f: xor r11, r10
    r11 = v17456;

    // 0x14156cf76: mov rcx, r11
    rcx = v17469;

    // 0x14156cf7d: mov rbx, r11
    rbx = v17469;

    // 0x14156cf94: sub rbx, r13
    rbx = v17516;

    // 0x14156cf97: sub rbx, r8
    rbx = t336;

    // 0x14156cf9a: sub rbx, rdx
    rbx = t337;

    // 0x14156cfa7: add rcx, rbx
    rcx = t338;

    // 0x14156cfaa: add rsi, qword ptr [rbp - 0x228]
    rsi = t339;

    // 0x14156cfb1: add rsi, r8
    rsi = t340;

    // 0x14156cfb4: add rsi, rdx
    rsi = t341;

    // 0x14156cfc1: add rax, rsi
    rax = t342;

    // 0x14156cfcf: mov r9, rdx
    r9 = v17594;

    // 0x14156cfd2: add rax, rcx
    rax = v17584;

    // 0x14156cfe6: mov r11, qword ptr [rbp - 0x70]
    r11 = v6351;

    // 0x14156cfea: imul rax, r11
    rax = t343;

    // 0x14156cff8: mov r8, qword ptr [rbp - 0x38]
    r8 = v9894;

    // 0x14156cffc: mov rsi, r8
    rsi = v17636;

    // 0x14156d003: add rax, rsi
    rax = t344;

    // 0x14156d006: mov r10, qword ptr [rbp - 0x28]
    r10 = v16226;

    // 0x14156d00a: imul r10, rax
    r10 = v17644;

    // 0x14156d018: imul rdi, r11
    rdi = t345;

    // 0x14156d01c: mov rdx, rsi
    rdx = v17640;

    // 0x14156d01f: sub rdx, r10
    rdx = t346;

    // 0x14156d022: add rdx, rdi
    rdx = t347;

    // 0x14156d025: mov r14, qword ptr [rbp - 0xd0]
    r14 = v7721;

    // 0x14156d037: mov rbx, r8
    rbx = v17636;

    // 0x14156d03a: lea rdi, [r10 + rdx]
    rdi = v17654;

    // 0x14156d03e: sub rcx, rdi
    rcx = t348;

    // 0x14156d041: sub rax, rdi
    rax = t349;

    // 0x14156d044: mov r8, r11
    r8 = v17628;

    // 0x14156d047: sub r8, rdi
    r8 = t350;

    // 0x14156d04a: add r8, rsi
    r8 = t351;

    // 0x14156d04d: mov rdi, r8
    rdi = v17729;

    // 0x14156d05e: add r10, rsi
    r10 = t352;

    // 0x14156d061: add r10, rdx
    r10 = v17745;

    // 0x14156d069: sub rax, rcx
    rax = v17711;

    // 0x14156d06c: sub rdi, rcx
    rdi = v17737;

    // 0x14156d06f: add r10, rcx
    r10 = v17753;

    // 0x14156d072: imul rax, qword ptr [rbp - 0x60]
    rax = v17765;

    // 0x14156d077: sub rdi, rax
    rdi = t353;

    // 0x14156d07a: add r10, rax
    r10 = t354;

    // 0x14156d07d: mov r13, qword ptr [rbp - 0x98]
    r13 = v17219;

    // 0x14156d084: mov rax, r13
    rax = v17809;

    // 0x14156d087: or rax, qword ptr [rbp - 0x10]
    rax = t355;

    // 0x14156d092: or rax, r9
    rax = v17813;

    // 0x14156d099: imul rdi, rax
    rdi = t356;

    // 0x14156d09d: add r10, rdi
    r10 = t357;

    // 0x14156d0a7: mov rax, qword ptr [rbp - 0x40]
    rax = v6379;

    // 0x14156d0ab: not al
    rax = t358;

    // 0x14156d0ad: movzx edi, al
    rdi = t359;

    // 0x14156d0b0: and edi, 1
    rdi = t360;

    // 0x14156d0b3: or rdi, qword ptr [rbp - 0x110]
    rdi = t361;

    // 0x14156d0ba: mov r8, qword ptr [rbp - 0x158]
    r8 = v6364;

    // 0x14156d0c1: mov r15, r12
    r15 = v17460;

    // 0x14156d0c4: sub r8, r12
    r8 = v17895;

    // 0x14156d0c7: or r13, r9
    r13 = v17809;

    // 0x14156d0db: mov rdx, r12
    rdx = v17460;

    // 0x14156d0de: xor rdx, rax
    rdx = v17925;

    // 0x14156d0e5: mov rcx, rdx
    rcx = v17936;

    // 0x14156d0ec: mov rsi, rdx
    rsi = v17936;

    // 0x14156d0f6: or rdi, r13
    rdi = t362;

    // 0x14156d0f9: imul rdi, r8
    rdi = t363;

    // 0x14156d0fd: mov r8, rdi
    r8 = v17972;

    // 0x14156d111: mov rdx, r12
    rdx = v17460;

    // 0x14156d114: xor rdx, rax
    rdx = v17989;

    // 0x14156d11b: mov rcx, rdx
    rcx = v18000;

    // 0x14156d122: mov rdi, rdx
    rdi = v18000;

    // 0x14156d141: mov r12, qword ptr [rbp - 0x48]
    r12 = v10205;

    // 0x14156d156: add r8, r15
    r8 = v17976;

    // 0x14156d16a: mov r10, qword ptr [rbp - 0x238]
    r10 = v10320;

    // 0x14156d171: imul r9, r10
    r9 = v18098;

    // 0x14156d17f: mov rcx, r10
    rcx = v18100;

    // 0x14156d182: imul rcx, r8
    rcx = v18106;

    // 0x14156d1a0: mov rbx, rax
    rbx = v18152;

    // 0x14156d1b8: imul r8, r10
    r8 = v18167;

    // 0x14156d1c6: imul rbx, rdx
    rbx = v18178;

    // 0x14156d1cd: mov r11, qword ptr [rbp - 0x28]
    r11 = v16226;

    // 0x14156d1d1: imul rbx, r11
    rbx = v18184;

    // 0x14156d1d8: add rax, rcx
    rax = v18198;

    // 0x14156d1e2: sub r8, rax
    r8 = v18218;

    // 0x14156d1e5: mov r10, r12
    r10 = v18058;

    // 0x14156d1ec: add r10, rcx
    r10 = v18198;

    // 0x14156d1ef: mov rdx, r10
    rdx = v18240;

    // 0x14156d1f2: add rcx, qword ptr [rbp - 0x128]
    rcx = t364;

    // 0x14156d1fc: sub rdx, rax
    rdx = v18248;

    // 0x14156d1ff: sub rcx, rax
    rcx = v18250;

    // 0x14156d202: add rbx, rax
    rbx = v18258;

    // 0x14156d205: mov r12, qword ptr [rbp - 0x18]
    r12 = v16542;

    // 0x14156d20d: mov rax, rdx
    rax = v18266;

    // 0x14156d210: sub rax, r8
    rax = v18296;

    // 0x14156d213: sub rcx, r8
    rcx = v18274;

    // 0x14156d216: add rbx, r8
    rbx = v18282;

    // 0x14156d219: mov r9, qword ptr [rbp - 0x60]
    r9 = v7130;

    // 0x14156d21d: imul rax, r9
    rax = v18298;

    // 0x14156d221: sub rcx, rax
    rcx = t365;

    // 0x14156d227: mov r15, qword ptr [rbp - 0x70]
    r15 = v17831;

    // 0x14156d22b: imul rcx, r15
    rcx = t366;

    // 0x14156d22f: add rbx, rcx
    rbx = v18346;

    // 0x14156d254: mov rax, qword ptr [rbp - 0x30]
    rax = v15766;

    // 0x14156d258: sub rcx, rax
    rcx = v18387;

    // 0x14156d26c: add rax, r8
    rax = v18411;

    // 0x14156d26f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6611;

    // 0x14156d276: sub r10, rax
    r10 = v18423;

    // 0x14156d279: mov r11, rax
    r11 = v18415;

    // 0x14156d27c: mov rsi, r14
    rsi = v17682;

    // 0x14156d27f: mov rax, r14
    rax = v17682;

    // 0x14156d286: add r8, rax
    r8 = v18439;

    // 0x14156d28c: mov rdi, r12
    rdi = v18290;

    // 0x14156d29d: xor rcx, qword ptr [rbp - 0x40]
    rcx = t367;

    // 0x14156d2a1: sub rcx, r11
    rcx = v18467;

    // 0x14156d2a4: sub rcx, rax
    rcx = v18474;

    // 0x14156d2a7: sub rcx, r8
    rcx = v18482;

    // 0x14156d2b4: add rdx, rcx
    rdx = t368;

    // 0x14156d2b7: add r8, rax
    r8 = v18439;

    // 0x14156d2ba: sub r10, r8
    r10 = v18425;

    // 0x14156d2bd: add r8, r11
    r8 = v18433;

    // 0x14156d2c0: imul rdx, r9
    rdx = v18500;

    // 0x14156d2c4: sub r10, rdx
    r10 = t369;

    // 0x14156d2c7: add r8, rdx
    r8 = v18532;

    // 0x14156d2ca: imul r10, r15
    r10 = t370;

    // 0x14156d2ce: add r8, r10
    r8 = t371;

    // 0x14156d2da: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7108;

    // 0x14156d2e1: or rcx, qword ptr [rbp - 0x120]
    rcx = v7028;

    // 0x14156d307: or rax, r15
    rax = v18344;

    // 0x14156d314: imul rcx, rax
    rcx = t372;

    // 0x14156d322: add rax, rcx
    rax = t373;

    // 0x14156d334: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7868;

    // 0x14156d34a: mov rsi, qword ptr [rbp - 0x248]
    rsi = v8061;

    // 0x14156d35d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8109;

    // 0x14156d369: mov r9, rdx
    r9 = v18672;

    // 0x14156d36f: mov r8, rax
    r8 = v18725;

    // 0x14156d37b: mov r10, rsi
    r10 = v18692;

    // 0x14156d3b3: mov r9, r8
    r9 = v18834;

    // 0x14156d3ba: or r11, r9
    r11 = v18844;

    // 0x14156d3ea: mov rax, r11
    rax = v18851;

    // 0x14156d3fa: or rax, rdx
    rax = v18960;

    // 0x14156d3fd: mov r8, rax
    r8 = v18978;

    // 0x14156d413: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7870;

    // 0x14156d44e: mov rcx, r8
    rcx = v18985;

    // 0x14156d474: seta r15b
    r15 = t374;

    // 0x14156d4c3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6379;

    // 0x14156d4c7: lea eax, [rdx + 3]
    rax = t375;

    // 0x14156d4ca: and al, 7
    rax = t376;

    // 0x14156d4ce: seta al
    rax = t377;

    // 0x14156d4d1: sub r8b, dl
    r8 = t378;

    // 0x14156d4d4: and r8b, 7
    r8 = t379;

    // 0x14156d4dc: sete r8b
    r8 = t380;

    // 0x14156d4e3: or r8b, al
    r8 = t381;

    // 0x14156d4ef: sub r12b, dl
    r12 = t382;

    // 0x14156d4f2: and r12b, 7
    r12 = t383;

    // 0x14156d4fa: sete al
    rax = t384;

    // 0x14156d4fd: add r8b, r10b
    r8 = t381;

    // 0x14156d500: and al, r11b
    rax = t385;

    // 0x14156d503: or al, bl
    rax = t385;

    // 0x14156d505: mov ebx, r8d
    rbx = t386;

    // 0x14156d508: or bl, r13b
    rbx = t387;

    // 0x14156d512: mov dil, byte ptr [rbp - 1]
    rdi = t388;

    // 0x14156d516: sub dil, sil
    rdi = t389;

    // 0x14156d519: and dil, 7
    rdi = t390;

    // 0x14156d521: sete dl
    rdx = t391;

    // 0x14156d524: add r8b, r13b
    r8 = t381;

    // 0x14156d527: and dl, byte ptr [rbp - 0x108]
    rdx = t392;

    // 0x14156d52d: or dl, r9b
    rdx = t392;

    // 0x14156d530: add dl, bl
    rdx = t393;

    // 0x14156d532: add r8b, al
    r8 = t394;

    // 0x14156d535: sub r8b, dl
    r8 = t395;

    // 0x14156d538: shl r8b, 6
    r8 = t396;

    // 0x14156d53f: or cl, r8b
    rcx = t397;

    // 0x14156d542: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7868;

    // 0x14156d589: mov r9, qword ptr [rbp - 0x128]
    r9 = v18725;

    // 0x14156d59f: mov rdi, r10
    rdi = v19637;

    // 0x14156d5a6: or r8, rdi
    r8 = v19647;

    // 0x14156d5e7: or r8, rdi
    r8 = v19765;

    // 0x14156d603: mov rdx, qword ptr [rbp - 0x118]
    rdx = v19076;

    // 0x14156d60a: add r8, rdx
    r8 = v19805;

    // 0x14156d612: sub rdx, r8
    rdx = v19805;

    // 0x14156d615: mov rdi, qword ptr [rbp - 0x280]
    rdi = v6637;

    // 0x14156d620: mov r9, rdx
    r9 = v19819;

    // 0x14156d623: mov rdx, rcx
    rdx = v19829;

    // 0x14156d62e: mov r10, r8
    r10 = v19815;

    // 0x14156d631: sub r14, r8
    r14 = v19795;

    // 0x14156d634: sub r14, rdx
    r14 = v19841;

    // 0x14156d649: add rax, r9
    rax = v19831;

    // 0x14156d64c: add rsi, r9
    rsi = v19831;

    // 0x14156d64f: mov r8, qword ptr [rbp - 0x18]
    r8 = v16542;

    // 0x14156d657: sub rcx, rdx
    rcx = v19829;

    // 0x14156d65a: sub rcx, r14
    rcx = v19889;

    // 0x14156d65d: add r10, qword ptr [rbp - 0x30]
    r10 = v19057;

    // 0x14156d661: sub rax, rdx
    rax = v19867;

    // 0x14156d664: sub rsi, rdx
    rsi = v19875;

    // 0x14156d667: add r10, rdx
    r10 = v19835;

    // 0x14156d66a: sub rax, r14
    rax = v19913;

    // 0x14156d66d: sub rsi, r14
    rsi = v19921;

    // 0x14156d670: add r10, r14
    r10 = v19885;

    // 0x14156d673: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7130;

    // 0x14156d67b: sub rsi, rax
    rsi = v19945;

    // 0x14156d67e: sub rcx, rax
    rcx = v19897;

    // 0x14156d681: add r10, rax
    r10 = v19963;

    // 0x14156d684: mov rax, qword ptr [rbp - 0x10]
    rax = v17006;

    // 0x14156d68c: sub rcx, rsi
    rcx = v19975;

    // 0x14156d68f: add r10, rsi
    r10 = v19993;

    // 0x14156d692: mov rsi, qword ptr [rbp - 0x110]
    rsi = v17907;

    // 0x14156d69d: add r10, rcx
    r10 = v20015;

    // 0x14156d6a4: or rax, rdx
    rax = t398;

    // 0x14156d6a7: or rax, qword ptr [rbp - 0xf0]
    rax = t399;

    // 0x14156d6ae: or rax, qword ptr [rbp - 0xa8]
    rax = v20045;

    // 0x14156d6b5: or rax, r8
    rax = v20052;

    // 0x14156d6b8: or rax, rsi
    rax = t400;

    // 0x14156d6c5: imul rsi, rax
    rsi = t401;

    // 0x14156d6e5: mov r9, rax
    r9 = v20096;

    // 0x14156d6e8: xor r9, rdi
    r9 = v20098;

    // 0x14156d6ef: mov rcx, r9
    rcx = v20109;

    // 0x14156d6f6: mov rdx, r9
    rdx = v20109;

    // 0x14156d70a: add rcx, rsi
    rcx = t402;

    // 0x14156d70d: imul rcx, qword ptr [rbp - 0x2a0]
    rcx = t403;

    // 0x14156d72d: mov r9, rax
    r9 = v20096;

    // 0x14156d730: xor r9, rsi
    r9 = v20174;

    // 0x14156d737: mov rcx, r9
    rcx = v20185;

    // 0x14156d73e: mov rdi, r9
    rdi = v20185;

    // 0x14156d75c: mov r10, rax
    r10 = v20096;

    // 0x14156d75f: xor r10, r9
    r10 = v20232;

    // 0x14156d766: mov rcx, r10
    rcx = v20243;

    // 0x14156d76d: mov rsi, r10
    rsi = v20243;

    // 0x14156d798: xor rax, rdi
    rax = v20299;

    // 0x14156d79f: mov rcx, rax
    rcx = v20308;

    // 0x14156d7a6: mov r9, rax
    r9 = v20308;

    // 0x14156d7bd: or rcx, r11
    rcx = v20274;

    // 0x14156d7d7: or rax, rcx
    rax = v20346;

    // 0x14156d7f9: mov r10, rdx
    r10 = v20406;

    // 0x14156d7fc: xor r10, r9
    r10 = v20408;

    // 0x14156d803: mov rcx, r10
    rcx = v20419;

    // 0x14156d80a: mov rdi, r10
    rdi = v20419;

    // 0x14156d81e: mov rbx, rdx
    rbx = v20406;

    // 0x14156d821: xor rbx, r11
    rbx = v20448;

    // 0x14156d828: mov rcx, rbx
    rcx = v20459;

    // 0x14156d82f: mov rsi, rbx
    rsi = v20459;

    // 0x14156d861: mov r10, rdx
    r10 = v20406;

    // 0x14156d864: xor r10, rdi
    r10 = v20526;

    // 0x14156d86b: mov rcx, r10
    rcx = v20537;

    // 0x14156d872: mov r11, r10
    r11 = v20537;

    // 0x14156d893: or rdi, r9
    rdi = v20519;

    // 0x14156d8a0: xor rdx, r9
    rdx = v20600;

    // 0x14156d8a7: mov rcx, rdx
    rcx = v20609;

    // 0x14156d8ae: mov r10, rdx
    r10 = v20609;

    // 0x14156d8d3: or rcx, rdi
    rcx = v20593;

    // 0x14156d8e3: mov rax, qword ptr [rbp - 0x240]
    rax = v11918;

    // 0x14156d900: mov rdx, rax
    rdx = v20723;

    // 0x14156d903: xor rdx, r9
    rdx = v20725;

    // 0x14156d90a: mov rcx, rdx
    rcx = v20736;

    // 0x14156d911: mov rdi, rdx
    rdi = v20736;

    // 0x14156d928: mov r11, rax
    r11 = v20723;

    // 0x14156d92b: xor r11, r10
    r11 = v20772;

    // 0x14156d932: mov rcx, r11
    rcx = v20783;

    // 0x14156d939: mov rdx, r11
    rdx = v20783;

    // 0x14156d95b: mov r10, rax
    r10 = v20723;

    // 0x14156d95e: xor r10, r9
    r10 = v20834;

    // 0x14156d965: mov rcx, r10
    rcx = v20845;

    // 0x14156d96c: mov r11, r10
    r11 = v20845;

    // 0x14156d99a: or rdi, rcx
    rdi = v20876;

    // 0x14156d9a7: xor rax, r9
    rax = v20917;

    // 0x14156d9ae: mov rcx, rax
    rcx = v20926;

    // 0x14156d9b5: mov r10, rax
    r10 = v20926;

    // 0x14156d9d8: or rax, rdi
    rax = v20910;

    // 0x14156da06: mov r10, rax
    r10 = v21031;

    // 0x14156da09: xor r10, rdi
    r10 = v21033;

    // 0x14156da10: mov rcx, r10
    rcx = v21044;

    // 0x14156da17: mov r9, r10
    r9 = v21044;

    // 0x14156da35: mov r10, rax
    r10 = v21031;

    // 0x14156da38: xor r10, rdi
    r10 = v21092;

    // 0x14156da3f: mov rcx, r10
    rcx = v21103;

    // 0x14156da46: mov rdx, r10
    rdx = v21103;

    // 0x14156da71: mov r10, rax
    r10 = v21031;

    // 0x14156da74: xor r10, r9
    r10 = v21159;

    // 0x14156da7b: mov rcx, r10
    rcx = v21170;

    // 0x14156da82: mov r11, r10
    r11 = v21170;

    // 0x14156daad: xor rax, r10
    rax = v21226;

    // 0x14156dab4: mov rcx, rax
    rcx = v21235;

    // 0x14156dabb: mov r11, rax
    r11 = v21235;

    // 0x14156dac2: shr r11, cl
    r11 = v21250;

    // 0x14156dac5: or r9, rdi
    r9 = v21152;

    // 0x14156dae1: or rax, r9
    rax = v21264;

    // 0x14156dae7: mov ebx, 0xffffff
    rbx = 0xffffff;

    // 0x14156daff: mov r8, qword ptr [rbp - 0x250]
    r8 = v10998;

    // 0x14156db06: mov rdi, r8
    rdi = v21340;

    // 0x14156db09: xor rdi, rsi
    rdi = v21338;

    // 0x14156db10: mov rcx, rdi
    rcx = v21351;

    // 0x14156db17: mov rdx, rdi
    rdx = v21351;

    // 0x14156db1e: shr rdx, cl
    rdx = v21366;

    // 0x14156db2b: mov r10, r8
    r10 = v21340;

    // 0x14156db2e: xor r10, r9
    r10 = v21380;

    // 0x14156db35: mov rcx, r10
    rcx = v21391;

    // 0x14156db3c: mov rax, r10
    rax = v21391;

    // 0x14156db6e: mov r9, r8
    r9 = v21340;

    // 0x14156db71: xor r9, rdx
    r9 = v21458;

    // 0x14156db78: mov rcx, r9
    rcx = v21469;

    // 0x14156db7f: mov r10, r9
    r10 = v21469;

    // 0x14156dba0: or rdx, rdi
    rdx = v21451;

    // 0x14156dbad: mov rsi, r8
    rsi = v21340;

    // 0x14156dbb0: xor rsi, rdi
    rsi = v21532;

    // 0x14156dbb7: mov rcx, rsi
    rcx = v21543;

    // 0x14156dbbe: mov r9, rsi
    r9 = v21543;

    // 0x14156dbe1: or rax, rdx
    rax = v21525;

    // 0x14156dbf5: mov r8, qword ptr [rbp - 0x260]
    r8 = v10740;

    // 0x14156dc09: mov r9, r8
    r9 = v21641;

    // 0x14156dc0c: xor r9, rdi
    r9 = v21648;

    // 0x14156dc13: mov rcx, r9
    rcx = v21659;

    // 0x14156dc1a: mov rdx, r9
    rdx = v21659;

    // 0x14156dc21: shr rdx, cl
    rdx = v21674;

    // 0x14156dc2e: mov r11, r8
    r11 = v21641;

    // 0x14156dc31: xor r11, r10
    r11 = v21688;

    // 0x14156dc38: mov rcx, r11
    rcx = v21699;

    // 0x14156dc3f: mov rax, r11
    rax = v21699;

    // 0x14156dc71: mov rdi, r8
    rdi = v21641;

    // 0x14156dc74: xor rdi, rdx
    rdi = v21766;

    // 0x14156dc7b: mov rcx, rdi
    rcx = v21777;

    // 0x14156dc82: mov r10, rdi
    r10 = v21777;

    // 0x14156dca3: or rdi, r9
    rdi = v21759;

    // 0x14156dcb0: xor r8, rdx
    r8 = v21840;

    // 0x14156dcb7: mov rcx, r8
    rcx = v21849;

    // 0x14156dcbe: mov r9, r8
    r9 = v21849;

    // 0x14156dce1: or rax, rdi
    rax = v21833;

    // 0x14156dcf7: and r13, rax
    r13 = v21936;

    // 0x14156dcfa: mov r8, qword ptr [rbp - 0x258]
    r8 = v11242;

    // 0x14156dd0e: mov r9, r8
    r9 = v21947;

    // 0x14156dd11: xor r9, rdi
    r9 = v21954;

    // 0x14156dd18: mov rcx, r9
    rcx = v21965;

    // 0x14156dd1f: mov rax, r9
    rax = v21965;

    // 0x14156dd3d: mov rdi, r8
    rdi = v21947;

    // 0x14156dd40: xor rdi, rdx
    rdi = v22012;

    // 0x14156dd47: mov rcx, rdi
    rcx = v22023;

    // 0x14156dd4e: mov r9, rdi
    r9 = v22023;

    // 0x14156dd79: mov r9, r8
    r9 = v21947;

    // 0x14156dd7c: xor r9, rdi
    r9 = v22079;

    // 0x14156dd83: mov rcx, r9
    rcx = v22090;

    // 0x14156dd8a: mov r10, r9
    r10 = v22090;

    // 0x14156ddb5: xor r8, r9
    r8 = v22146;

    // 0x14156ddbc: mov rcx, r8
    rcx = v22155;

    // 0x14156ddc3: mov r10, r8
    r10 = v22155;

    // 0x14156ddcd: or rdi, rdx
    rdi = v22072;

    // 0x14156dde9: or rax, rdi
    rax = v22184;

    // 0x14156ddf5: mov r8, qword ptr [rbp - 0x268]
    r8 = v11310;

    // 0x14156de09: mov r9, r8
    r9 = v22251;

    // 0x14156de0c: xor r9, rdi
    r9 = v22258;

    // 0x14156de13: mov rcx, r9
    rcx = v22269;

    // 0x14156de1a: mov rax, r9
    rax = v22269;

    // 0x14156de24: movabs r12, 0xffffffffffff
    r12 = 0xffffffffffff;

    // 0x14156de2e: and r13, r12
    r13 = v22298;

    // 0x14156de45: mov r9, r8
    r9 = v22251;

    // 0x14156de48: xor r9, rdx
    r9 = v22325;

    // 0x14156de4f: mov rcx, r9
    rcx = v22336;

    // 0x14156de56: mov rdi, r9
    rdi = v22336;

    // 0x14156de74: mov r10, r8
    r10 = v22251;

    // 0x14156de77: xor r10, r9
    r10 = v22383;

    // 0x14156de7e: mov rcx, r10
    rcx = v22394;

    // 0x14156de85: mov rdx, r10
    rdx = v22394;

    // 0x14156deb0: xor r8, rdi
    r8 = v22450;

    // 0x14156deb7: mov rcx, r8
    rcx = v22459;

    // 0x14156debe: mov r9, r8
    r9 = v22459;

    // 0x14156ded5: or rcx, r11
    rcx = v22425;

    // 0x14156def1: or rax, rcx
    rax = v22497;

    // 0x14156df07: and r13, rax
    r13 = v22562;

    // 0x14156df0a: or r13, rdx
    r13 = 0xffffffffffffffff;

    // 0x14156df0d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6572;

    // 0x14156df21: mov rax, r11
    rax = v22580;

    // 0x14156df24: xor rax, rdi
    rax = v22587;

    // 0x14156df2b: mov rcx, rax
    rcx = v22598;

    // 0x14156df32: mov rdx, rax
    rdx = v22598;

    // 0x14156df49: mov r10, r11
    r10 = v22580;

    // 0x14156df4c: xor r10, r9
    r10 = v22634;

    // 0x14156df53: mov rcx, r10
    rcx = v22645;

    // 0x14156df5a: mov rax, r10
    rax = v22645;

    // 0x14156df7c: mov r9, r11
    r9 = v22580;

    // 0x14156df7f: xor r9, rdi
    r9 = v22696;

    // 0x14156df86: mov rcx, r9
    rcx = v22707;

    // 0x14156df8d: mov r10, r9
    r10 = v22707;

    // 0x14156dfbb: or rdx, rcx
    rdx = v22738;

    // 0x14156dfc8: mov r10, r11
    r10 = v22580;

    // 0x14156dfcb: xor r10, rdi
    r10 = v22779;

    // 0x14156dfd2: mov rcx, r10
    rcx = v22790;

    // 0x14156dfd9: mov r9, r10
    r9 = v22790;

    // 0x14156dfe0: shr r9, cl
    r9 = v22805;

    // 0x14156dffc: or rax, rdx
    rax = v22772;

    // 0x14156e002: mov r11, rcx
    r11 = v22860;

    // 0x14156e00c: mov r8, qword ptr [rbp - 0x278]
    r8 = v10600;

    // 0x14156e020: mov rdi, r8
    rdi = v22877;

    // 0x14156e023: xor rdi, rdx
    rdi = v22884;

    // 0x14156e02a: mov rcx, rdi
    rcx = v22895;

    // 0x14156e031: mov rax, rdi
    rax = v22895;

    // 0x14156e04c: mov rdi, r8
    rdi = v22877;

    // 0x14156e04f: xor rdi, rdx
    rdi = v22935;

    // 0x14156e056: mov rcx, rdi
    rcx = v22946;

    // 0x14156e05d: mov r9, rdi
    r9 = v22946;

    // 0x14156e088: mov r9, r8
    r9 = v22877;

    // 0x14156e08b: xor r9, rdi
    r9 = v23002;

    // 0x14156e092: mov rcx, r9
    rcx = v23013;

    // 0x14156e099: mov r10, r9
    r10 = v23013;

    // 0x14156e0c4: xor r8, r9
    r8 = v23069;

    // 0x14156e0cb: mov rcx, r8
    rcx = v23078;

    // 0x14156e0d2: mov r10, r8
    r10 = v23078;

    // 0x14156e0dc: or rdi, rdx
    rdi = v22995;

    // 0x14156e0f9: mov rcx, r11
    rcx = v23141;

    // 0x14156e103: or rax, rdi
    rax = v23107;

    // 0x14156e122: mov r8, qword ptr [rbp - 0x290]
    r8 = v10533;

    // 0x14156e12c: mov r15d, 0xff
    r15 = 0xff;

    // 0x14156e13c: mov r9, r8
    r9 = v23206;

    // 0x14156e13f: xor r9, rdi
    r9 = v23215;

    // 0x14156e146: mov rcx, r9
    rcx = v23226;

    // 0x14156e14d: mov rax, r9
    rax = v23226;

    // 0x14156e161: movabs rdx, 0x9aa9cd338eba7647
    rdx = 0x9aa9cd338eba7647;

    // 0x14156e16b: mov rdi, r8
    rdi = v23206;

    // 0x14156e16e: xor rdi, rdx
    rdi = v23273;

    // 0x14156e175: mov rcx, rdi
    rcx = v23284;

    // 0x14156e17c: mov r9, rdi
    r9 = v23284;

    // 0x14156e19a: xor rsi, r9
    rsi = 0x0;

    // 0x14156e1a7: mov r9, r8
    r9 = v23206;

    // 0x14156e1aa: xor r9, rdi
    r9 = v23340;

    // 0x14156e1b1: mov rcx, r9
    rcx = v23351;

    // 0x14156e1b8: mov r10, r9
    r10 = v23351;

    // 0x14156e1bf: shr r10, cl
    r10 = v23366;

    // 0x14156e1d9: movabs r9, 0xd16ada58caedbab3
    r9 = 0xd16ada58caedbab3;

    // 0x14156e1e3: xor r8, r9
    r8 = v23407;

    // 0x14156e1e6: imul r8, r9
    r8 = 0xe8813e75b3969929;

    // 0x14156e1ea: mov rcx, r8
    rcx = v23416;

    // 0x14156e1f1: mov r10, r8
    r10 = v23416;

    // 0x14156e1fb: or rdi, rsi
    rdi = v23333;

    // 0x14156e205: xor r10, rax
    r10 = 0xc7ab71f4255aea4e;

    // 0x14156e215: or rax, rdi
    rax = v23445;

    // 0x14156e228: shl eax, 0x10
    rax = 0xffff0000;

    // 0x14156e22b: mov rcx, r11
    rcx = v23255;

    // 0x14156e231: or ecx, eax
    rcx = 0xffffffff;

    // 0x14156e233: mov r14, rcx
    r14 = v23521;

    // 0x14156e236: mov r11, qword ptr [rbp - 0x138]
    r11 = v10634;

    // 0x14156e23d: and r11, r15
    r11 = 0x0;

    // 0x14156e240: movabs rdi, 0xad255a69773b8c97
    rdi = 0xad255a69773b8c97;

    // 0x14048d497: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14048d49c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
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
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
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
    *(uint8_t*)0x7fff001fee97 = t418;
    *(uint8_t*)0x7fff001fee96 = t419;
    *(uint8_t*)0x7fff001fee95 = t420;
    *(uint8_t*)0x7fff001fee94 = t421;
    *(uint8_t*)0x7fff001fee93 = t422;
    *(uint8_t*)0x7fff001fee92 = t423;
    *(uint8_t*)0x7fff001fee91 = t424;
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
    *(uint8_t*)0x7fff001feecf = t425;
    *(uint8_t*)0x7fff001feece = t426;
    *(uint8_t*)0x7fff001feecd = t427;
    *(uint8_t*)0x7fff001feecc = t428;
    *(uint8_t*)0x7fff001feecb = t429;
    *(uint8_t*)0x7fff001feeca = t430;
    *(uint8_t*)0x7fff001feec9 = t431;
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
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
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
    *(uint8_t*)0x7fff001fef2f = t439;
    *(uint8_t*)0x7fff001fef2e = t440;
    *(uint8_t*)0x7fff001fef2d = t441;
    *(uint8_t*)0x7fff001fef2c = t442;
    *(uint8_t*)0x7fff001fef2b = t443;
    *(uint8_t*)0x7fff001fef2a = t444;
    *(uint8_t*)0x7fff001fef29 = t445;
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
    *(uint8_t*)0x7fff001fef3f = t446;
    *(uint8_t*)0x7fff001fef3e = t447;
    *(uint8_t*)0x7fff001fef3d = t448;
    *(uint8_t*)0x7fff001fef3c = t449;
    *(uint8_t*)0x7fff001fef3b = t450;
    *(uint8_t*)0x7fff001fef3a = t451;
    *(uint8_t*)0x7fff001fef39 = t452;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t453;
    *(uint8_t*)0x7fff001fef46 = t454;
    *(uint8_t*)0x7fff001fef45 = t455;
    *(uint8_t*)0x7fff001fef44 = t456;
    *(uint8_t*)0x7fff001fef43 = t457;
    *(uint8_t*)0x7fff001fef42 = t458;
    *(uint8_t*)0x7fff001fef41 = t459;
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
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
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
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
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
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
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

    // 0x14048d4a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141365d62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141365d70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141365d82: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141365d94: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141365da9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14020ce91: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14020cfb4: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x14020cfcd: cmp r10, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x14020cfd8: and ecx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x14020cfda: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fee2f = t490;
    *(uint8_t*)0x7fff001fee2e = t491;
    *(uint8_t*)0x7fff001fee2d = t492;
    *(uint8_t*)0x7fff001fee2c = t493;
    *(uint8_t*)0x7fff001fee2b = t494;
    *(uint8_t*)0x7fff001fee2a = t495;
    *(uint8_t*)0x7fff001fee29 = t496;
    *(uint64_t*)0x7fff001fee28 = v3186;

    // 0x14020cff2: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x1e24cad96b501596;

    // 0x14020d000: mov dword ptr [rsp + 0x30], esi
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x14020d007: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fee20 = v3229;

    // 0x14020d085: cmp r8, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x14020d090: mov dword ptr [rsp + 0x34], ebx
    *(uint8_t*)0x7fff001fedd4 = t498;
    *(uint32_t*)0x7fff001fedd4 = t499;

    // 0x14020d094: and ebx, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x14020d0d3: cmp r10, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x14020d0da: mov r11d, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x14020d0dd: mov dword ptr [rsp + 0x28], r8d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t503;
    *(uint32_t*)0x7fff001fedc8 = t502;

    // 0x14020d11b: cmp r10, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x14020d128: mov dword ptr [rsp + 0x2c], r8d
    *(uint8_t*)0x7fff001fedcc = t505;
    *(uint32_t*)0x7fff001fedcc = t506;

    // 0x14020d130: and ecx, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x14020d15b: and r10d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x14020d15e: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fee17 = t509;
    *(uint8_t*)0x7fff001fee16 = t510;
    *(uint8_t*)0x7fff001fee15 = t511;
    *(uint8_t*)0x7fff001fee14 = t512;
    *(uint8_t*)0x7fff001fee13 = t513;
    *(uint8_t*)0x7fff001fee12 = t514;
    *(uint8_t*)0x7fff001fee11 = t515;
    *(uint64_t*)0x7fff001fee10 = v3629;

    // 0x14020d16d: mov qword ptr [rsp + 0x78], r11
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v3658;

    // 0x14020d198: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xfcbebd7ba23000a2;

    // 0x14020d21e: mov qword ptr [rsp + 0x68], rcx
    *(uint64_t*)0x7fff001fee08 = v3867;

    // 0x14020d227: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001feda8 = v3880;

    // 0x14020d23b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb685941d41c9d529;

    // 0x14020d245: mov dword ptr [rsp + 0x24], edi
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14020d284: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x19cc267fa35fa714;

    // 0x14020d28d: mov dword ptr [rsp + 0x20], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14020d2d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4d4599c5ff75df5f;

    // 0x14020d2d7: mov dword ptr [rsp + 0x1c], r14d
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x14020d3c8: cmp r9, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x14020d3cf: and r15d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x14020d41f: mov qword ptr [rsp + 0x60], r10
    *(uint64_t*)0x7fff001fee00 = v4493;

    // 0x14020d432: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xeae3d3048312f1db;

    // 0x14020d446: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xeae3d3048312f1dc;

    // 0x14020d449: mov qword ptr [rsp + 0x48], rbp
    *(uint64_t*)0x7fff001fede8 = v3140;

    // 0x14020d4c3: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fedf8 = v4683;

    // 0x14020d4ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9e663c6a485a5e19;

    // 0x14020d533: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6480f892bb33eb3f;

    // 0x14020d572: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7013439f57982905;

    // 0x14020d5f5: mov qword ptr [rsp + 0x38], rdi
    *(uint64_t*)0x7fff001fedd8 = v4954;

    // 0x14020d601: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v5084;

    // 0x14020d643: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fedb0 = v5158;

    // 0x14020d650: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v5084;

    // 0x14020d654: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v5150;

    // 0x14020d667: mov r9d, dword ptr [rsp + 0x28]
    *(bytes<0>*)<sym> = t502;

    // 0x14020d66c: and r9d, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x14020d66f: mov ecx, dword ptr [rsp + 0x2c]
    *(bytes<0>*)<sym> = t506;

    // 0x14020d673: and ecx, dword ptr [rsp + 0x34]
    *(bytes<0>*)<sym> = t540;

    // 0x14020d677: and ecx, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x14020d687: mov qword ptr [rsp + 0x40], rbp
    *(uint64_t*)0x7fff001fede0 = v4979;

    // 0x14020d6a5: imul ebp, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14020d6a8: add ebp, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x14020d6c7: mov dword ptr [rsp + 4], esi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x14020d6de: sub r13d, ebp
    *(bytes<0>*)<sym> = t544;

    // 0x14020d6e1: lea r9d, [r10 + r13]
    *(bytes<0>*)<sym> = t545;

    // 0x14020d6e9: lea ebx, [r8 + r13]
    *(bytes<0>*)<sym> = t546;

    // 0x14020d6fa: sub r15d, ebp
    *(bytes<0>*)<sym> = t547;

    // 0x14020d700: add r13d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14020d715: add r15d, 0x2540222
    *(bytes<0>*)<sym> = t549;

    // 0x14020d738: add ebx, 0xf2e85fea
    *(bytes<0>*)<sym> = t550;

    // 0x14020d73e: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint32_t*)0x7fff001fefd8 = v5504;

    // 0x14020d75f: imul edi, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x14020d762: add edi, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x14020d76c: sub r15d, edi
    *(bytes<0>*)<sym> = t556;

    // 0x14020d76f: add r9d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x14020d77c: add r8d, r15d
    *(bytes<0>*)<sym> = t558;

    // 0x14020d78a: add eax, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x14020d7a4: sub r14d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x14020d7b9: add r14d, 0xc5f4eeda
    *(bytes<0>*)<sym> = t561;

    // 0x14020d7d3: add eax, 0xf8341cf
    *(bytes<0>*)<sym> = t562;

    // 0x14020d7d8: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint32_t*)0x7fff001fefdc = v5758;

    // 0x14020d857: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v5886;

    // 0x14020d892: cmp r9, r8
    *(bytes<0>*)<sym> = 0x2000;

    // 0x14020d89c: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x2000;

    // 0x14020d8ce: mov qword ptr [r12 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x55;
    *(uint8_t*)0x7fff001fefee = 0x7f;
    *(uint8_t*)0x7fff001fefed = 0x79;
    *(uint8_t*)0x7fff001fefec = 0xe;
    *(uint8_t*)0x7fff001fefeb = 0xfc;
    *(uint8_t*)0x7fff001fefea = 0xe5;
    *(uint8_t*)0x7fff001fefe9 = 0xc4;
    *(uint64_t*)0x7fff001fefe8 = v6059;

    // 0x14020d8e3: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x44;
    *(uint8_t*)0x7fff001feff1 = 0xdc;
    *(uint64_t*)0x7fff001feff0 = v6080;

    // 0x14156afb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v6311;

    // 0x14156afc2: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t581;
    *(uint8_t*)0x7fff001fec0e = t582;
    *(uint8_t*)0x7fff001fec0d = t583;
    *(uint8_t*)0x7fff001fec0c = t584;
    *(uint8_t*)0x7fff001fec0b = t585;
    *(uint8_t*)0x7fff001fec0a = t586;
    *(uint8_t*)0x7fff001fec09 = t587;
    *(uint64_t*)0x7fff001fec08 = v6338;

    // 0x14156afce: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t588;
    *(uint8_t*)0x7fff001fedc6 = t589;
    *(uint8_t*)0x7fff001fedc5 = t590;
    *(uint8_t*)0x7fff001fedc4 = t591;
    *(uint8_t*)0x7fff001fedc3 = t592;
    *(uint8_t*)0x7fff001fedc2 = t593;
    *(uint8_t*)0x7fff001fedc1 = t594;
    *(uint64_t*)0x7fff001fedc0 = v6351;

    // 0x14156afd7: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v6364;

    // 0x14156b007: cmp r14, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x14156b00d: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v6407;

    // 0x14156b020: cmp r14, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x14156b023: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = v5768;
    *(uint8_t*)0x7fff001fedf6 = v5769;
    *(uint8_t*)0x7fff001fedf5 = v5770;
    *(uint8_t*)0x7fff001fedf4 = v5771;
    *(uint8_t*)0x7fff001fedf3 = v5514;
    *(uint8_t*)0x7fff001fedf2 = v5515;
    *(uint8_t*)0x7fff001fedf1 = v5516;
    *(uint64_t*)0x7fff001fedf0 = v6379;

    // 0x14156b037: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v6454;

    // 0x14156b048: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t604;
    *(uint8_t*)0x7fff001fedb6 = t605;
    *(uint8_t*)0x7fff001fedb5 = t606;
    *(uint8_t*)0x7fff001fedb4 = t607;
    *(uint8_t*)0x7fff001fedb3 = t608;
    *(uint8_t*)0x7fff001fedb2 = t609;
    *(uint8_t*)0x7fff001fedb1 = t610;
    *(uint64_t*)0x7fff001fedb0 = v6475;

    // 0x14156b05f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t611;
    *(uint8_t*)0x7fff001fee06 = t612;
    *(uint8_t*)0x7fff001fee05 = t613;
    *(uint8_t*)0x7fff001fee04 = t614;
    *(uint8_t*)0x7fff001fee03 = t615;
    *(uint8_t*)0x7fff001fee02 = t616;
    *(uint8_t*)0x7fff001fee01 = t617;
    *(uint64_t*)0x7fff001fee00 = v6504;

    // 0x14156b073: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t618;
    *(uint8_t*)0x7fff001fed76 = t619;
    *(uint8_t*)0x7fff001fed75 = t620;
    *(uint8_t*)0x7fff001fed74 = t621;
    *(uint8_t*)0x7fff001fed73 = t622;
    *(uint8_t*)0x7fff001fed72 = t623;
    *(uint8_t*)0x7fff001fed71 = t624;
    *(uint64_t*)0x7fff001fed70 = v6533;

    // 0x14156b07f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6546;

    // 0x14156b088: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v6559;

    // 0x14156b097: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6572;

    // 0x14156b0a6: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x40;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x3d;
    *(uint64_t*)0x7fff001feae0 = v6585;

    // 0x14156b0b5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t625;
    *(uint8_t*)0x7fff001fed0e = t626;
    *(uint8_t*)0x7fff001fed0d = t627;
    *(uint8_t*)0x7fff001fed0c = t628;
    *(uint8_t*)0x7fff001fed0b = t629;
    *(uint8_t*)0x7fff001fed0a = t630;
    *(uint8_t*)0x7fff001fed09 = t631;
    *(uint64_t*)0x7fff001fed08 = v6598;

    // 0x14156b0c4: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6611;

    // 0x14156b0d3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6624;

    // 0x14156b0e2: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v6637;

    // 0x14156b0f1: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t632;
    *(uint8_t*)0x7fff001feb96 = t633;
    *(uint8_t*)0x7fff001feb95 = t634;
    *(uint8_t*)0x7fff001feb94 = t635;
    *(uint8_t*)0x7fff001feb93 = t636;
    *(uint8_t*)0x7fff001feb92 = t637;
    *(uint8_t*)0x7fff001feb91 = t638;
    *(uint64_t*)0x7fff001feb90 = v6650;

    // 0x14156b100: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v6663;

    // 0x14156b10f: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6676;

    // 0x14156b11e: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = t639;
    *(uint8_t*)0x7fff001feb06 = t640;
    *(uint8_t*)0x7fff001feb05 = t641;
    *(uint8_t*)0x7fff001feb04 = t642;
    *(uint8_t*)0x7fff001feb03 = t643;
    *(uint8_t*)0x7fff001feb02 = t644;
    *(uint8_t*)0x7fff001feb01 = t645;
    *(uint64_t*)0x7fff001feb00 = v6689;

    // 0x14156b12d: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v6702;

    // 0x14156b13c: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v6715;

    // 0x14156b14b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6728;

    // 0x14156b1c1: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6747;

    // 0x14156b1fa: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v6834;

    // 0x14156b228: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t646;
    *(uint8_t*)0x7fff001fee1e = t647;
    *(uint8_t*)0x7fff001fee1d = t648;
    *(uint8_t*)0x7fff001fee1c = t649;
    *(uint8_t*)0x7fff001fee1b = t650;
    *(uint8_t*)0x7fff001fee1a = t651;
    *(uint8_t*)0x7fff001fee19 = t652;
    *(uint64_t*)0x7fff001fee18 = v6969;

    // 0x14156b242: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t653;
    *(uint8_t*)0x7fff001fede6 = t654;
    *(uint8_t*)0x7fff001fede5 = t655;
    *(uint8_t*)0x7fff001fede4 = t656;
    *(uint8_t*)0x7fff001fede3 = t657;
    *(uint8_t*)0x7fff001fede2 = t658;
    *(uint8_t*)0x7fff001fede1 = t659;
    *(uint64_t*)0x7fff001fede0 = v7000;

    // 0x14156b24b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7028;

    // 0x14156b292: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7108;

    // 0x14156b2b0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t660;
    *(uint8_t*)0x7fff001fed7e = t661;
    *(uint8_t*)0x7fff001fed7d = t662;
    *(uint8_t*)0x7fff001fed7c = t663;
    *(uint8_t*)0x7fff001fed7b = t664;
    *(uint8_t*)0x7fff001fed7a = t665;
    *(uint8_t*)0x7fff001fed79 = t666;
    *(uint64_t*)0x7fff001fed78 = v7149;

    // 0x14156b2c4: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t667;
    *(uint8_t*)0x7fff001fed9e = t668;
    *(uint8_t*)0x7fff001fed9d = t669;
    *(uint8_t*)0x7fff001fed9c = t670;
    *(uint8_t*)0x7fff001fed9b = t671;
    *(uint8_t*)0x7fff001fed9a = t672;
    *(uint8_t*)0x7fff001fed99 = t673;
    *(uint64_t*)0x7fff001fed98 = v6377;

    // 0x14156b2ce: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t674;
    *(uint8_t*)0x7fff001fedbe = t675;
    *(uint8_t*)0x7fff001fedbd = t676;
    *(uint8_t*)0x7fff001fedbc = t677;
    *(uint8_t*)0x7fff001fedbb = t678;
    *(uint8_t*)0x7fff001fedba = t679;
    *(uint8_t*)0x7fff001fedb9 = t680;
    *(uint64_t*)0x7fff001fedb8 = v7189;

    // 0x14156b2d8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7130;

    // 0x14156b2ed: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6531;

    // 0x14156b3c3: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7489;

    // 0x14156b401: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7562;

    // 0x14156b415: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v7262;

    // 0x14156b422: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14156b436: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xf8007fff;

    // 0x14156b446: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v7652;

    // 0x14156b456: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x14156b473: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7721;

    // 0x14156b487: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7757;

    // 0x14156b49f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t681;
    *(uint8_t*)0x7fff001fedae = t682;
    *(uint8_t*)0x7fff001fedad = t683;
    *(uint8_t*)0x7fff001fedac = t684;
    *(uint8_t*)0x7fff001fedab = t685;
    *(uint8_t*)0x7fff001fedaa = t686;
    *(uint8_t*)0x7fff001feda9 = t687;
    *(uint64_t*)0x7fff001feda8 = v7807;

    // 0x14156b4ac: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v7833;

    // 0x14156b4d9: cmp dl, cl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14156b4de: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7870;

    // 0x14156b4fc: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14156b508: cmp dil, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14156b50e: mov esi, r10d
    *(bytes<0>*)<sym> = t688;

    // 0x14156b514: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t689;
    *(uint8_t*)0x7fff001fee2f = t689;

    // 0x14156b523: cmp sil, 3
    *(bytes<0>*)<sym> = t690;

    // 0x14156b539: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7868;

    // 0x14156b546: mov qword ptr [rbp - 0x248], r10
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v8061;

    // 0x14156b55b: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14156b567: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v8109;

    // 0x14156b586: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b58c: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b5c1: mov qword ptr [rbp - 0x338], r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v4559;

    // 0x14156b607: mov dword ptr [rbp - 0x1a0], r11d
    *(uint32_t*)0x7fff001fec90 = 0x9e3b;

    // 0x14156b63b: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b64c: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b654: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x9e3b;

    // 0x14156b6d5: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xfff90c12;

    // 0x14156b6dc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffff8689;

    // 0x14156b712: cmp edi, edx
    *(bytes<0>*)<sym> = 0x718b2;

    // 0x14156b720: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x4;

    // 0x14156b79c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfcd90000;

    // 0x14156b7ad: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xff110000;

    // 0x14156b7b9: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xffff03cf;

    // 0x14156b7eb: cmp dword ptr [rbp - 0x38], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b813: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b81b: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b86f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t691;
    *(uint8_t*)0x7fff001fedfe = t692;
    *(uint8_t*)0x7fff001fedfd = t693;
    *(uint8_t*)0x7fff001fedfc = t694;
    *(uint8_t*)0x7fff001fedfb = t695;
    *(uint8_t*)0x7fff001fedfa = t696;
    *(uint8_t*)0x7fff001fedf9 = t697;
    *(uint64_t*)0x7fff001fedf8 = v9375;

    // 0x14156b883: cmp al, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14156b892: cmp bl, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x14156b8fd: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b908: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b937: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b94f: cmp dil, 3
    *(bytes<0>*)<sym> = t698;

    // 0x14156b95d: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b96d: cmp sil, 5
    *(bytes<0>*)<sym> = t699;

    // 0x14156b9ac: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x21;
    *(uint8_t*)0x7fff001fedfa = 0x21;
    *(uint8_t*)0x7fff001fedf9 = 0x21;
    *(uint64_t*)0x7fff001fedf8 = v9894;

    // 0x14156b9d1: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v9922;

    // 0x14156b9dc: mov dword ptr [rbp - 0x214], edx
    *(uint8_t*)0x7fff001fec1f = 0x21;
    *(uint8_t*)0x7fff001fec1e = 0x21;
    *(uint8_t*)0x7fff001fec1d = 0x21;
    *(uint8_t*)0x7fff001fec1c = 0x27;
    *(uint32_t*)0x7fff001fec1c = 0x21212127;

    // 0x14156b9ea: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156b9fa: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x21;
    *(uint8_t*)0x7fff001feb5a = 0x21;
    *(uint8_t*)0x7fff001feb59 = 0x21;
    *(uint64_t*)0x7fff001feb58 = v10008;

    // 0x14156ba06: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156ba33: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v7489;

    // 0x14156ba44: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v10115;

    // 0x14156bab3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10205;

    // 0x14156babe: mov dword ptr [rbp - 0x1cc], eax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x14156bac9: mov dword ptr [rbp - 0x1c8], edi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x14156bad4: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bae2: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10320;

    // 0x14156bae9: mov dword ptr [r10 + r8], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x1;
    *(uint32_t*)0x7fff001fead0 = 0x1;

    // 0x14156bb26: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t700;
    *(uint8_t*)0x7fff001fee1e = t701;
    *(uint8_t*)0x7fff001fee1d = t702;
    *(uint8_t*)0x7fff001fee1c = t703;
    *(uint8_t*)0x7fff001fee1b = t704;
    *(uint8_t*)0x7fff001fee1a = t705;
    *(uint8_t*)0x7fff001fee19 = t706;
    *(uint64_t*)0x7fff001fee18 = v10396;

    // 0x14156bb35: mov ecx, esi
    *(bytes<0>*)<sym> = t707;

    // 0x14156bb3d: and ecx, r11d
    *(bytes<0>*)<sym> = t708;

    // 0x14156bb40: lea edi, [rsi + 0x10]
    *(bytes<0>*)<sym> = t709;

    // 0x14156bb43: and edi, r11d
    *(bytes<0>*)<sym> = t710;

    // 0x14156bb50: mov esi, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14156bb52: and esi, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x14156bb55: cmp edi, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x14156bb57: adc edx, 0
    *(bytes<0>*)<sym> = t714;

    // 0x14156bb63: and ecx, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x14156bb6a: cmp ecx, esi
    *(bytes<0>*)<sym> = t716;

    // 0x14156bb85: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10533;

    // 0x14156bb96: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10555;

    // 0x14156bbb0: mov qword ptr [rbp - 0x278], r13
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10600;

    // 0x14156bbc5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10634;

    // 0x14156bbe1: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10677;

    // 0x14156bc14: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10740;

    // 0x14156bc4d: movzx eax, r9w
    *(bytes<0>*)<sym> = t717;
    *(bytes<0>*)<sym> = t718;

    // 0x14156bc8a: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t719;
    *(uint8_t*)0x7fff001fec9e = t720;
    *(uint8_t*)0x7fff001fec9d = t721;
    *(uint8_t*)0x7fff001fec9c = t722;
    *(uint8_t*)0x7fff001fec9b = t723;
    *(uint8_t*)0x7fff001fec9a = t724;
    *(uint8_t*)0x7fff001fec99 = t725;
    *(uint64_t*)0x7fff001fec98 = v10875;

    // 0x14156bcc7: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t726;
    *(uint8_t*)0x7fff001fecae = t727;
    *(uint8_t*)0x7fff001fecad = t728;
    *(uint8_t*)0x7fff001fecac = t729;
    *(uint8_t*)0x7fff001fecab = t730;
    *(uint8_t*)0x7fff001fecaa = t731;
    *(uint8_t*)0x7fff001feca9 = t732;
    *(uint64_t*)0x7fff001feca8 = v10955;

    // 0x14156bcd8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10976;

    // 0x14156bce7: mov qword ptr [rbp - 0x250], r14
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10998;

    // 0x14156bcfd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bd06: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x1;
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x14156bd3b: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v10900;

    // 0x14156bd4e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bd55: mov dword ptr [rbp - 0x1fc], edi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint32_t*)0x7fff001fec34 = 0x1;

    // 0x14156bd94: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bd9b: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14156bda6: mov qword ptr [rbp - 0x298], r15
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11222;

    // 0x14156bdb4: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v11242;

    // 0x14156bde5: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11310;

    // 0x14156be4f: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11463;

    // 0x14156be56: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156be5d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156be6a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11521;

    // 0x14156beb8: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v11616;

    // 0x14156bed1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v11660;

    // 0x14156bee3: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v11687;

    // 0x14156beea: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bef0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156befb: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11745;

    // 0x14156bf1c: mov eax, r10d
    *(bytes<0>*)<sym> = t733;

    // 0x14156bf23: mov byte ptr [rbp - 0x64], al
    *(uint8_t*)0x7fff001fedcc = t734;
    *(uint8_t*)0x7fff001fedcc = t734;

    // 0x14156bf50: mov ecx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x14156bf59: mov dword ptr [rbp - 0x1dc], r9d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14156bf69: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bf72: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11918;

    // 0x14156bfcb: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v12037;

    // 0x14156bfd2: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156bfd9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156bfe7: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v12095;

    // 0x14156c06c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c076: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x1;
    *(uint32_t*)0x7fff001fec38 = 0x1;

    // 0x14156c0ae: mov qword ptr [rbp - 0x170], r11
    *(uint64_t*)0x7fff001fecc0 = v12240;

    // 0x14156c0c1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c0ca: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint32_t*)0x7fff001fec3c = 0x1;

    // 0x14156c109: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c114: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x14156c14c: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c151: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c18e: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v12655;

    // 0x14156c1a7: mov dword ptr [rbp - 0x1d4], r10d
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14156c1ae: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c1b3: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c1be: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14156c215: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v12878;

    // 0x14156c227: mov dword ptr [rbp - 0x208], edi
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x14156c22d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c233: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c23d: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x14156c291: mov dword ptr [rbp - 0x21c], r10d
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x14156c298: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c29e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c2a9: mov dword ptr [rbp - 0x218], eax
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x14156c2f9: mov qword ptr [rbp - 0x2f0], r10
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v13260;

    // 0x14156c300: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c306: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c314: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v13320;

    // 0x14156c33a: mov eax, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c369: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v13420;

    // 0x14156c370: mov ecx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x14156c379: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v13448;

    // 0x14156c387: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v13468;

    // 0x14156c398: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c3a0: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v13518;

    // 0x14156c3fd: mov qword ptr [rbp - 0x318], r11
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v13649;

    // 0x14156c404: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c40a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c415: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v13707;

    // 0x14156c476: mov qword ptr [rbp - 0x2b0], r11
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13838;

    // 0x14156c47d: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c483: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c48e: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v13896;

    // 0x14156c510: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c516: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14156c548: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xe3;
    *(uint8_t*)0x7fff001fed36 = 0x66;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0x9;
    *(uint8_t*)0x7fff001fed33 = 0x62;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0x45;
    *(uint64_t*)0x7fff001fed30 = v14030;

    // 0x14156c55b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c561: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14153;

    // 0x14156c5a0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c5a6: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x14156c5ae: mov eax, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c5be: mov edi, eax
    *(bytes<0>*)<sym> = t738;

    // 0x14156c5d7: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c5fa: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14405;

    // 0x14156c60d: mov dword ptr [rbp - 0x210], edi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x14156c613: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c618: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14156c62a: mov dword ptr [rbp - 0x20c], eax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x14156c635: mov eax, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c643: lea r11d, [r8 + rax]
    *(bytes<0>*)<sym> = t739;

    // 0x14156c661: mov dword ptr [rbp - 0x1bc], r11d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = t740;

    // 0x14156c671: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c681: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14156c692: mov eax, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c6b6: mov ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x14156c6bf: mov dword ptr [rbp - 0x1c4], r8d
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x14156c6cf: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c6df: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14156c6f1: mov ebx, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c6f4: mov eax, r10d
    *(bytes<0>*)<sym> = t736;

    // 0x14156c718: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14850;

    // 0x14156c722: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c73b: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14900;

    // 0x14156c77f: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14156c789: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c7a2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15032;

    // 0x14156c7e5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15116;

    // 0x14156c7ef: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c808: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15166;

    // 0x14156c841: mov ecx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x14156c84a: mov dword ptr [rbp - 0x64], edi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14156c853: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c869: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15313;

    // 0x14156c8de: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c8e7: mov dword ptr [rbp - 0x1ec], esi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint32_t*)0x7fff001fec44 = 0x1;

    // 0x14156c91c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v15438;

    // 0x14156c92c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c935: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint32_t*)0x7fff001fec4c = 0x1;

    // 0x14156c974: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156c97f: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x1;
    *(uint32_t*)0x7fff001fec48 = 0x1;

    // 0x14156c9a0: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x14156ca67: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xae;
    *(uint8_t*)0x7fff001fec9e = 0xf8;
    *(uint8_t*)0x7fff001fec9d = 0x77;
    *(uint8_t*)0x7fff001fec9c = 0x24;
    *(uint8_t*)0x7fff001fec9b = 0xf5;
    *(uint8_t*)0x7fff001fec9a = 0xb7;
    *(uint8_t*)0x7fff001fec99 = 0x3e;
    *(uint64_t*)0x7fff001fec98 = v15919;

    // 0x14156ca90: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14156caa0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v15766;

    // 0x14156cadb: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14156cb28: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156cb2e: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x14156cb6d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16226;

    // 0x14156cc4d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc410c810d6e4a623;

    // 0x14156cc7c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16542;

    // 0x14156ccd4: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xf2;
    *(uint8_t*)0x7fff001fecae = 0x30;
    *(uint8_t*)0x7fff001fecad = 0x4c;
    *(uint8_t*)0x7fff001fecac = 0x17;
    *(uint8_t*)0x7fff001fecab = 0x76;
    *(uint8_t*)0x7fff001fecaa = 0x38;
    *(uint8_t*)0x7fff001feca9 = 0x3e;
    *(uint64_t*)0x7fff001feca8 = v16655;

    // 0x14156cd6f: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0xaf;
    *(uint8_t*)0x7fff001fecbe = 0x15;
    *(uint8_t*)0x7fff001fecbd = 0x31;
    *(uint8_t*)0x7fff001fecbc = 0xce;
    *(uint8_t*)0x7fff001fecbb = 0xab;
    *(uint8_t*)0x7fff001fecba = 0x34;
    *(uint8_t*)0x7fff001fecb9 = 0x42;
    *(uint64_t*)0x7fff001fecb8 = v16834;

    // 0x14156cd8b: mov eax, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x14156cd8e: xor eax, 0x53
    *(bytes<0>*)<sym> = t744;

    // 0x14156cd91: add eax, 0x5a3460b
    *(bytes<0>*)<sym> = t745;

    // 0x14156cde6: mov edi, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x14156cded: and edi, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x14156cdf0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v17006;

    // 0x14156ce08: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0xd9;
    *(uint8_t*)0x7fff001fecc6 = 0x80;
    *(uint8_t*)0x7fff001fecc5 = 0x25;
    *(uint8_t*)0x7fff001fecc4 = 0x6b;
    *(uint8_t*)0x7fff001fecc3 = 0x5e;
    *(uint8_t*)0x7fff001fecc2 = 0x1d;
    *(uint8_t*)0x7fff001fecc1 = 0x26;
    *(uint64_t*)0x7fff001fecc0 = v17036;

    // 0x14156ce96: movzx ecx, cl
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x14156ce99: and ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t756;

    // 0x14156ce9c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t757;
    *(uint8_t*)0x7fff001fed9e = t758;
    *(uint8_t*)0x7fff001fed9d = t759;
    *(uint8_t*)0x7fff001fed9c = t760;
    *(uint8_t*)0x7fff001fed9b = t761;
    *(uint8_t*)0x7fff001fed9a = t762;
    *(uint8_t*)0x7fff001fed99 = t763;
    *(uint64_t*)0x7fff001fed98 = v17219;

    // 0x14156ceb4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8874c4a186c3ad4a;

    // 0x14156cefe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe0973702b90e264a;

    // 0x14156cf08: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v17339;

    // 0x14156cf50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x402ea592e9276b86;

    // 0x14156cf59: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14156cfd5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t764;
    *(uint8_t*)0x7fff001fed3e = t765;
    *(uint8_t*)0x7fff001fed3d = t766;
    *(uint8_t*)0x7fff001fed3c = t767;
    *(uint8_t*)0x7fff001fed3b = t768;
    *(uint8_t*)0x7fff001fed3a = t769;
    *(uint8_t*)0x7fff001fed39 = t770;
    *(uint64_t*)0x7fff001fed38 = v17607;

    // 0x14156d08b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17605;

    // 0x14156d095: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t771;
    *(uint8_t*)0x7fff001fedc6 = t772;
    *(uint8_t*)0x7fff001fedc5 = t773;
    *(uint8_t*)0x7fff001fedc4 = t774;
    *(uint8_t*)0x7fff001fedc3 = t775;
    *(uint8_t*)0x7fff001fedc2 = t776;
    *(uint8_t*)0x7fff001fedc1 = t777;
    *(uint64_t*)0x7fff001fedc0 = v17831;

    // 0x14156d0a0: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t778;
    *(uint8_t*)0x7fff001fecd6 = t779;
    *(uint8_t*)0x7fff001fecd5 = t780;
    *(uint8_t*)0x7fff001fecd4 = t781;
    *(uint8_t*)0x7fff001fecd3 = t782;
    *(uint8_t*)0x7fff001fecd2 = t783;
    *(uint8_t*)0x7fff001fecd1 = t784;
    *(uint64_t*)0x7fff001fecd0 = v17853;

    // 0x14156d0ad: movzx edi, al
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x14156d0b0: and edi, 1
    *(bytes<0>*)<sym> = t787;

    // 0x14156d0ca: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t788;
    *(uint8_t*)0x7fff001fed26 = t789;
    *(uint8_t*)0x7fff001fed25 = t790;
    *(uint8_t*)0x7fff001fed24 = t791;
    *(uint8_t*)0x7fff001fed23 = t761;
    *(uint8_t*)0x7fff001fed22 = t762;
    *(uint8_t*)0x7fff001fed21 = t763;
    *(uint64_t*)0x7fff001fed20 = v17907;

    // 0x14156d159: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t792;
    *(uint8_t*)0x7fff001fecde = t793;
    *(uint8_t*)0x7fff001fecdd = t794;
    *(uint8_t*)0x7fff001fecdc = t795;
    *(uint8_t*)0x7fff001fecdb = t796;
    *(uint8_t*)0x7fff001fecda = t797;
    *(uint8_t*)0x7fff001fecd9 = t798;
    *(uint64_t*)0x7fff001fecd8 = v18079;

    // 0x14156d18e: cmp edx, dword ptr [rbp - 0x1cc]
    *(bytes<0>*)<sym> = 0x1;

    // 0x14156d232: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t799;
    *(uint8_t*)0x7fff001fedee = t800;
    *(uint8_t*)0x7fff001feded = t801;
    *(uint8_t*)0x7fff001fedec = t802;
    *(uint8_t*)0x7fff001fedeb = t803;
    *(uint8_t*)0x7fff001fedea = t804;
    *(uint8_t*)0x7fff001fede9 = t805;
    *(uint64_t*)0x7fff001fede8 = v18350;

    // 0x14156d2d1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t806;
    *(uint8_t*)0x7fff001fed56 = t807;
    *(uint8_t*)0x7fff001fed55 = t808;
    *(uint8_t*)0x7fff001fed54 = t809;
    *(uint8_t*)0x7fff001fed53 = t810;
    *(uint8_t*)0x7fff001fed52 = t811;
    *(uint8_t*)0x7fff001fed51 = t812;
    *(uint64_t*)0x7fff001fed50 = v18556;

    // 0x14156d32d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18657;

    // 0x14156d344: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14156d372: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18725;

    // 0x14156d383: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d38e: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14156d39d: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d3bf: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d3c6: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d3d1: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d3d9: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d435: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v18985;

    // 0x14156d440: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19057;

    // 0x14156d455: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19076;

    // 0x14156d471: cmp sil, dl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14156d478: cmp dl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x14156d49e: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x14156d4c7: lea eax, [rdx + 3]
    *(bytes<0>*)<sym> = t813;

    // 0x14156d4cc: cmp al, bl
    *(bytes<0>*)<sym> = t814;

    // 0x14156d4d8: cmp r8b, 3
    *(bytes<0>*)<sym> = t815;

    // 0x14156d4e6: cmp bl, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14156d4f6: cmp r12b, 3
    *(bytes<0>*)<sym> = t816;

    // 0x14156d505: mov ebx, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x14156d50b: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14156d51d: cmp dil, 3
    *(bytes<0>*)<sym> = t818;

    // 0x14156d577: cmp dword ptr [rbp - 0x130], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d583: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d5ac: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d5c2: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14156d6a0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20019;

    // 0x14156d715: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t819;
    *(uint8_t*)0x7fff001fed86 = t820;
    *(uint8_t*)0x7fff001fed85 = t821;
    *(uint8_t*)0x7fff001fed84 = t822;
    *(uint8_t*)0x7fff001fed83 = t823;
    *(uint8_t*)0x7fff001fed82 = t824;
    *(uint8_t*)0x7fff001fed81 = t825;
    *(uint64_t*)0x7fff001fed80 = v20148;

    // 0x14156e005: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22860;

    // 0x14156e0fc: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v23141;

    // 0x14156e10e: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x14156e220: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x1;
```

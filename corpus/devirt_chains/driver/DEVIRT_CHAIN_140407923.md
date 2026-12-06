# Devirtualized pseudocode — chain driver_140407923

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140407923` |
| seed | `0x2d7ed9076093e88e` |
| insns_emulated | `4000` |
| expected_insns | `2117` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd1fcbfe8e413d39` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1955 |
| raw mem_writes | 5617 |
| stmts after lifting | 4010 |
| constant-only writes before fold | 1235 |
| constant-only writes after fold  | 1235 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 760 |
| CSE duplicate RHS avoided | 196 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.54 |

## Final register state (meta.final_regs)

```
   rax = 0xcd1fcbfe8e412eff
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xcd1fcbfe8e413d3b
```

## CSE common sub-expressions

```
    t1 = (v2837 * v2792)
    t2 = (v2845 ^ v2843)
    t3 = (v2849 * v2843)
    t4 = (v2860 >> 0x3c)
    t5 = (v2869 >> 0x20)
    t6 = (v2871 >> (zext<64>(extract<7:0>(v2862)) & 0x3f))
    t7 = (v2878 ^ v2856)
    t8 = (v2900 * v2843)
    t9 = (v2913 ^ v2911)
   t10 = (v2915 * v2911)
   t11 = (v2926 >> 0x3c)
   t12 = (v2935 >> 0x20)
   t13 = (v2937 >> (zext<64>(extract<7:0>(v2928)) & 0x3f))
   t14 = (v2898 - v2885)
   t15 = (v2944 ^ v2922)
   t16 = (v2970 * v2911)
   t17 = (v2990 + v2951)
   t18 = (v3036 + v2885)
   t19 = (v3038 + v2809)
   t20 = (v2907 ^ v3009)
   t21 = (v3074 ^ v3065)
   t22 = concat(0x0, ((v3088 == 1) ? 0x1 : 0x0))
   t23 = (v3107 ^ v3105)
   t24 = (v3120 * v3105)
   t25 = (v3131 >> 0x3c)
   t26 = (v3140 >> 0x20)
   t27 = (v3142 >> (zext<64>(extract<7:0>(v3133)) & 0x3f))
   t28 = (v3149 ^ v3127)
   t29 = (v3156 * v3105)
   t30 = (v3163 ^ v3072)
   t31 = (v3187 ^ v3185)
   t32 = (v3189 * v3185)
   t33 = (v3200 >> 0x3c)
   t34 = (v3209 >> 0x20)
   t35 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t36 = (v3225 ^ v3167)
   t37 = (v3218 ^ v3196)
   t38 = (v3234 * v3185)
   t39 = (v3241 ^ v3072)
   t40 = (v3252 ^ v3245)
   t41 = (v3254 | v3227)
   t42 = concat(0x0, ((v3273 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3288)
   t44 = (v3313 ^ v3311)
   t45 = (v3317 * v3311)
   t46 = (v3328 >> 0x3c)
   t47 = (v3337 >> 0x20)
   t48 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t49 = (v3346 ^ v3324)
   t50 = (v3362 ^ v3360)
   t51 = (v3364 * v3360)
   t52 = (v3375 >> 0x3c)
   t53 = (v3384 >> 0x20)
   t54 = (v3386 >> (zext<64>(extract<7:0>(v3377)) & 0x3f))
   t55 = (v3353 * v3311)
   t56 = (v3393 ^ v3371)
   t57 = (v3404 * v3360)
   t58 = (v3400 ^ v3411)
   t59 = (v3422 ^ v3415)
   t60 = concat(0x0, ((v3436 == 0) ? 0x1 : 0x0))
   t61 = (v3453 ^ v3451)
   t62 = (v3466 * v3451)
   t63 = (v3477 >> 0x3c)
   t64 = (v3486 >> 0x20)
   t65 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t66 = (v3495 ^ v3473)
   t67 = (v3502 * v3451)
   t68 = (v3509 ^ v3411)
   t69 = (v3533 ^ v3513)
   t70 = concat(0x0, ((v3547 == 0) ? 0x1 : 0x0))
   t71 = (v3564 ^ v3562)
   t72 = (v3566 * v3562)
   t73 = (v3577 >> 0x3c)
   t74 = (v3586 >> 0x20)
   t75 = (v3588 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t76 = (v3595 ^ v3573)
   t77 = (v3602 * v3562)
   t78 = (v3609 ^ v3520)
   t79 = concat(0x0, ((v3642 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v3642 == 0) ? 0x1 : 0x0))
   t81 = (v3663 ^ v3661)
   t82 = (v3667 * v3661)
   t83 = (v3678 >> 0x3c)
   t84 = (v3687 >> 0x20)
   t85 = (v3689 >> (zext<64>(extract<7:0>(v3680)) & 0x3f))
   t86 = (v3696 ^ v3674)
   t87 = (v3703 * v3661)
   t88 = (v3716 ^ v3714)
   t89 = (v3718 * v3714)
   t90 = (v3729 >> 0x3c)
   t91 = (v3738 >> 0x20)
   t92 = (v3740 >> (zext<64>(extract<7:0>(v3731)) & 0x3f))
   t93 = (v3747 ^ v3725)
   t94 = (v3754 * v3714)
   t95 = (v3761 ^ v3710)
   t96 = (v3789 ^ v3774)
   t97 = (v3791 * v3774)
   t98 = (v3802 >> 0x3c)
   t99 = (v3811 >> 0x20)
  t100 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
  t101 = (v3827 ^ v3765)
  t102 = (v3820 ^ v3798)
  t103 = (v3836 * v3774)
  t104 = (v3843 ^ v3772)
  t105 = (v3865 ^ v3847)
  t106 = (v3867 | v3829)
  t107 = (v3883 ^ v3881)
  t108 = (v3885 * v3881)
  t109 = (v3896 >> 0x3c)
  t110 = (v3905 >> 0x20)
  t111 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
  t112 = (v3914 ^ v3892)
  t113 = (v3921 * v3881)
  t114 = (v3928 ^ v3772)
  t115 = (v3939 ^ v3932)
  t116 = (v3941 | v3874)
  t117 = concat(0x0, ((v3982 == 1) ? 0x1 : 0x0))
  t118 = (v3560 | v3449)
  t119 = (v3657 | v3986)
  t120 = zext<?>(v4000)
  t121 = (v4001 | v4019)
  t122 = (v3993 | v4032)
  t123 = (v4057 * v4050)
  t124 = (v4063 + v4059)
  t125 = (v4065 * v2403)
  t126 = (v4090 * v4088)
  t127 = (v4092 + v2390)
  t128 = (v4126 - v4128)
  t129 = (v4622 + v4151)
  t130 = (v4151 + v2951)
  t131 = (v4117 + v4128)
  t132 = (v4685 * v4672)
  t133 = zext<?>(v4702)
  t134 = zext<?>(v4705)
  t135 = concat(0x4d2844, (0x60 | extract<7:0>(v4705)))
  t136 = concat(0x4d2844, ((0x60 | extract<7:0>(v4705)) + 0x2e))
  t137 = zext<?>(v4759)
  t138 = zext<?>(v4762)
  t139 = (v4660 + v4668)
  t140 = zext<?>(v4791)
  t141 = zext<?>(v4799)
  t142 = zext<?>(v4808)
  t143 = zext<?>(v4813)
  t144 = zext<?>(v4822)
  t145 = zext<?>(v4827)
  t146 = zext<?>(v4844)
  t147 = zext<?>(v4852)
  t148 = zext<?>(v4862)
  t149 = zext<?>(v4865)
  t150 = zext<?>(v4884)
  t151 = zext<?>(v4892)
  t152 = zext<?>(v4895)
  t153 = zext<?>(v4910)
  t154 = zext<?>(v4918)
  t155 = zext<?>(v4926)
  t156 = concat(extract<63:16>(v4919), (extract<15:0>(v4918) + zext<?>(v4936)))
  t157 = concat(extract<63:16>(v4885), ((extract<15:0>(v4884) + extract<15:0>(v4865)) + zext<?>(v4952)))
  t158 = zext<?>(v4966)
  t159 = zext<?>(v4977)
  t160 = zext<?>(v4985)
  t161 = zext<?>(v4997)
  t162 = zext<?>(v5007)
  t163 = zext<?>(v5015)
  t164 = zext<?>(v5023)
  t165 = zext<?>(v5030)
  t166 = zext<?>(v5038)
  t167 = zext<?>(v5043)
  t168 = zext<?>(v5050)
  t169 = zext<?>(v5058)
  t170 = zext<?>(v5069)
  t171 = zext<?>(v5078)
  t172 = zext<?>(v5083)
  t173 = zext<?>(v5091)
  t174 = zext<?>(v5099)
  t175 = zext<?>(v5104)
  t176 = zext<?>(v5113)
  t177 = zext<?>(v5121)
  t178 = zext<?>(v5130)
  t179 = zext<?>(v5138)
  t180 = zext<?>(v5149)
  t181 = zext<?>(v5159)
  t182 = zext<?>(v5171)
  t183 = zext<?>(v5181)
  t184 = zext<?>(v5186)
  t185 = zext<?>(v5196)
  t186 = zext<?>(v5206)
  t187 = concat(0x0, (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5231)
  t189 = concat(0x0, (((~(v5249) & ~(v5253)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v5257)
  t191 = zext<?>(v5266)
  t192 = concat(extract<63:16>(v5207), (extract<15:0>(v5206) + zext<?>(v5276)))
  t193 = zext<?>(v5290)
  t194 = zext<?>(v5301)
  t195 = zext<?>(v5306)
  t196 = zext<?>(v5314)
  t197 = zext<?>(v5323)
  t198 = zext<?>(v5331)
  t199 = zext<?>(v5339)
  t200 = zext<?>(v5348)
  t201 = zext<?>(v5357)
  t202 = zext<?>(v5368)
  t203 = zext<?>(v5377)
  t204 = zext<?>(v5387)
  t205 = zext<?>(v5397)
  t206 = zext<?>(v5405)
  t207 = zext<?>(v5408)
  t208 = zext<?>(v5417)
  t209 = zext<?>(v5427)
  t210 = zext<?>(v5439)
  t211 = zext<?>(v5447)
  t212 = zext<?>(v5457)
  t213 = zext<?>(v5465)
  t214 = zext<?>(v5473)
  t215 = zext<?>(v5481)
  t216 = zext<?>(v5489)
  t217 = concat(extract<63:16>(v5418), (extract<15:0>(v5417) + zext<?>(v5499)))
  t218 = concat(extract<63:16>(v5482), ((extract<15:0>(v5481) + extract<15:0>(v5290)) + zext<?>(v5515)))
  t219 = zext<?>(v5529)
  t220 = zext<?>(v5538)
  t221 = zext<?>(v5546)
  t222 = zext<?>(v5555)
  t223 = zext<?>(v5558)
  t224 = zext<?>(v5566)
  t225 = zext<?>(v5577)
  t226 = zext<?>(v5586)
  t227 = zext<?>(v5594)
  t228 = zext<?>(v5604)
  t229 = zext<?>(v5612)
  t230 = zext<?>(v5621)
  t231 = zext<?>(v5632)
  t232 = zext<?>(v5641)
  t233 = concat(extract<63:16>(v5567), ((extract<15:0>(v5566) + 0xf0d) + zext<?>(v5651)))
  t234 = zext<?>(v5665)
  t235 = concat(extract<63:16>(v5567), (((extract<15:0>(v5566) + 0xf0d) + zext<?>(v5651)) - zext<?>(v5675)))
  t236 = zext<?>(v5689)
  t237 = zext<?>(v5692)
  t238 = zext<?>(v5700)
  t239 = zext<?>(v5712)
  t240 = zext<?>(v5722)
  t241 = zext<?>(v5730)
  t242 = zext<?>(v5738)
  t243 = zext<?>(v5745)
  t244 = zext<?>(v5753)
  t245 = zext<?>(v5758)
  t246 = zext<?>(v5765)
  t247 = zext<?>(v5773)
  t248 = zext<?>(v5784)
  t249 = zext<?>(v5793)
  t250 = zext<?>(v5801)
  t251 = zext<?>(v5809)
  t252 = zext<?>(v5814)
  t253 = zext<?>(v5819)
  t254 = zext<?>(v5828)
  t255 = zext<?>(v5836)
  t256 = zext<?>(v5845)
  t257 = zext<?>(v5853)
  t258 = zext<?>(v5864)
  t259 = zext<?>(v5874)
  t260 = zext<?>(v5884)
  t261 = zext<?>(v5895)
  t262 = concat(0x0, (((~(v5912) & ~(v5916)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v5920)
  t264 = concat(0x0, (((~(v5938) & ~(v5942)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v5946)
  t266 = zext<?>(v5955)
  t267 = zext<?>(v5963)
  t268 = concat(extract<63:16>(v5896), (extract<15:0>(v5895) + zext<?>(v5973)))
  t269 = zext<?>(v5987)
  t270 = (v5996 * v2792)
  t271 = (v6002 + v5998)
  t272 = (v6004 + v2782)
  t273 = (v6021 + 0xffffffffffffff48)
  t274 = (v6031 + 0xfffffffffffffe88)
  t275 = (v6023 - v6041)
  t276 = (v6043 - v6014)
  t277 = (v6033 - v6041)
  t278 = (v6059 - v6014)
  t279 = (v6077 + v6041)
  t280 = (v6110 + v2847)
  t281 = zext<?>(v6201)
  t282 = zext<?>(v6343)
  t283 = zext<?>(v6357)
  t284 = concat(extract<63:8>(v6120), 0x1)
  t285 = concat(extract<63:8>(v6458), (v6354 & 0x1f))
  t286 = concat(extract<63:8>(v6532), (extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354))
  t287 = zext<?>(v6541)
  t288 = zext<?>(v6561)
  t289 = concat(extract<63:8>(v6542), (extract<7:0>((v6525 + v6358)) - extract<7:0>((v6534 + v6534))))
  t290 = concat(extract<63:8>(v6559), (extract<7:0>((v6525 + v6358)) & 0x1f))
  t291 = concat(extract<63:8>(v6579), (v6354 >> 0x5))
  t292 = concat(extract<63:8>(v6544), (extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5))
  t293 = concat(extract<63:8>(v6532), ((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354) >> 0x4))
  t294 = concat(extract<63:8>(v6544), (((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5) + (v6354 >> 0x5)) + zext<?>(v6604)))
  t295 = concat(extract<63:8>(v6542), ((extract<7:0>((v6525 + v6358)) - extract<7:0>((v6534 + v6534))) & 0x1f))
  t296 = concat(extract<63:8>(v6544), ((((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5) + (v6354 >> 0x5)) + zext<?>(v6604)) - (((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354) >> 0x4) + zext<?>(v6627))))
  t297 = concat(extract<63:8>(v6544), (((((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5) + (v6354 >> 0x5)) + zext<?>(v6604)) - (((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354) >> 0x4) + zext<?>(v6627))) << 0x5))
  t298 = concat(extract<63:8>(v6544), ((((((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5) + (v6354 >> 0x5)) + zext<?>(v6604)) - (((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354) >> 0x4) + zext<?>(v6627))) << 0x5) | ((extract<7:0>((v6525 + v6358)) - extract<7:0>((v6534 + v6534))) & 0x1f)))
  t299 = zext<?>(v6663)
  t300 = zext<?>(v6690)
  t301 = zext<?>(v6698)
  t302 = zext<?>(v6707)
  t303 = zext<?>(v6719)
  t304 = zext<?>(v6745)
  t305 = zext<?>(v6755)
  t306 = zext<?>(v6767)
  t307 = concat(extract<63:16>(v6768), (extract<15:0>(v6767) + zext<?>(v6777)))
  t308 = zext<?>(v6793)
  t309 = concat(extract<63:16>(v6768), ((extract<15:0>(v6767) + zext<?>(v6777)) - zext<?>(v6803)))
  t310 = zext<?>(v6817)
  t311 = zext<?>(v6825)
  t312 = (v6853 + v6861)
  t313 = (v6853 + v2951)
  t314 = (v6844 + v6885)
  t315 = (v6895 + v6903)
  t316 = zext<?>(v6934)
  t317 = zext<?>(v6949)
  t318 = zext<?>(v6952)
  t319 = zext<?>(v6962)
  t320 = concat(extract<63:16>(v6963), (extract<15:0>(v6962) + zext<?>(v6979)))
  t321 = zext<?>(v6993)
  t322 = zext<?>(v7001)
  t323 = (v7020 + v2990)
  t324 = (v7030 | v3083)
  t325 = concat(extract<63:8>(v7032), ((v7037 == 0) ? 0x1 : 0x0))
  t326 = concat(0x0, ((v7037 == 0) ? 0x1 : 0x0))
  t327 = zext<?>(v7051)
  t328 = (v7052 * v7022)
  t329 = (v7067 - v7054)
  t330 = (v7083 + v7075)
  t331 = (v7054 + v3046)
  t332 = (v7118 * v7126)
  t333 = (v6885 - v7114)
  t334 = (v7147 + v7137)
  t335 = (v7154 - v7133)
  t336 = (v7172 + v7162)
  t337 = (v7184 + v6077)
  t338 = (v7186 * v7126)
  t339 = (v7228 - v7194)
  t340 = (v7244 + v7236)
  t341 = (v7170 + v7114)
  t342 = concat(extract<63:8>(v7771), 0x0)
  t343 = (v7907 ^ v7905)
  t344 = (v7909 * v7905)
  t345 = (v7920 >> 0x3c)
  t346 = (v7929 >> 0x20)
  t347 = (v7931 >> (zext<64>(extract<7:0>(v7922)) & 0x3f))
  t348 = (v7938 ^ v7916)
  t349 = (v7945 * v7905)
  t350 = (v7952 ^ v3072)
  t351 = (v8086 + v7963)
  t352 = (v8088 * v8107)
  t353 = zext<?>(v8313)
  t354 = zext<?>(v8361)
  t355 = (v8417 + v7963)
  t356 = (v8440 - v8109)
  t357 = (v8450 + v8442)
  t358 = (v8452 * v8362)
  t359 = (v8502 + v8109)
  t360 = (v8733 - v8506)
  t361 = (v8735 + 0x8daca)
  t362 = (v8842 - v8506)
  t363 = (v8860 + v8852)
  t364 = (v8894 + v8506)
  t365 = (v8921 | v3431)
  t366 = concat(0x0, ((v8928 == 1) ? 0x1 : 0x0))
  t367 = (v8934 ^ v8932)
  t368 = (v8936 * v8932)
  t369 = (v8947 >> 0x3c)
  t370 = (v8956 >> 0x20)
  t371 = (v8958 >> (zext<64>(extract<7:0>(v8949)) & 0x3f))
  t372 = zext<?>(v8974)
  t373 = (v8965 ^ v8943)
  t374 = (v8993 * v8932)
  t375 = (v9000 ^ v3411)
  t376 = (v9022 - v8506)
  t377 = (v9048 + v9040)
  t378 = (v9050 * v8975)
  t379 = (v9062 + v9058)
  t380 = (v9080 ^ v9078)
  t381 = (v9082 * v9078)
  t382 = (v9093 >> 0x3c)
  t383 = (v9102 >> 0x20)
  t384 = (v9104 >> (zext<64>(extract<7:0>(v9095)) & 0x3f))
  t385 = (v9118 - v9070)
  t386 = (v9111 ^ v9089)
  t387 = (v9128 * v9078)
  t388 = (v9135 ^ v3772)
  t389 = (v9157 - v8506)
  t390 = (v8906 + v9058)
  t391 = (v9175 - v9058)
  t392 = (v9183 + v9199)
  t393 = (v9191 - v9199)
  t394 = (v9219 + v9211)
  t395 = (v9221 * v4001)
  t396 = (v9229 + v9203)
  t397 = -(v9254)
  t398 = (v9256 * v9264)
  t399 = (v9266 + v9254)
  t400 = (v9291 - v9298)
  t401 = (v9308 + v9300)
  t402 = (v9322 ^ v9318)
  t403 = (v9324 * v9318)
  t404 = (v9335 >> 0x3c)
  t405 = (v9344 >> 0x20)
  t406 = (v9346 >> (zext<64>(extract<7:0>(v9337)) & 0x3f))
  t407 = (v9353 ^ v9331)
  t408 = (v9360 * v9318)
  t409 = (v9373 ^ v9371)
  t410 = (v9375 * v9371)
  t411 = (v9386 >> 0x3c)
  t412 = (v9395 >> 0x20)
  t413 = (v9397 >> (zext<64>(extract<7:0>(v9388)) & 0x3f))
  t414 = (v9404 ^ v9382)
  t415 = (v9411 * v9371)
  t416 = (v9433 ^ v9367)
  t417 = (v9453 ^ v9435)
  t418 = (v9462 * v9455)
  t419 = (v9468 + v9464)
  t420 = (v9478 * v9480)
  t421 = (v9486 * v9298)
  t422 = (v9492 - v9482)
  t423 = (v9470 + v9494)
  t424 = (v9502 * v9510)
  t425 = (v9482 + v9512)
  t426 = (v9310 - v9516)
  t427 = (v9530 - v9516)
  t428 = (v9548 * v9298)
  t429 = (v9550 - v9516)
  t430 = (v9488 + v9540)
  t431 = (v9592 + v9584)
  t432 = (v9482 + v9298)
  t433 = (v9602 + v9512)
  t434 = (v9594 * v9642)
  t435 = (v9626 - v9644)
  t436 = (v9634 + v9644)
  t437 = (v9664 + v9656)
  t438 = (v9648 * v9264)
  t439 = (v9666 + v9676)
  t440 = (v9859 * v9674)
  t441 = zext<?>(v9892)
  t442 = (v9900 * v9902)
  t443 = (v9908 * v9902)
  t444 = zext<?>(v9916)
  t445 = zext<?>(v9926)
  t446 = zext<?>(v9935)
  t447 = zext<?>(v9946)
  t448 = zext<?>(v9957)
  t449 = zext<?>(v9965)
  t450 = concat(extract<63:16>(v9966), ((extract<15:0>(v9965) + extract<15:0>(v6962)) + zext<?>(v9975)))
  t451 = zext<?>(v9989)
  t452 = zext<?>(v9997)
  t453 = (v10005 * v9998)
  t454 = (v10011 * v9998)
  t455 = (v10031 * v9902)
  t456 = (v10007 + v9910)
  t457 = (v10037 * v3289)
  t458 = (v9910 - v10045)
  t459 = (v10013 + v10049)
  t460 = (v10057 * v8362)
  t461 = (v10045 + v10065)
  t462 = (v9904 + v10069)
  t463 = (v10033 - v10069)
  t464 = (v10049 + v7860)
  t465 = (v10093 - v10065)
  t466 = (v10101 - v10065)
  t467 = (v10109 - v10065)
  t468 = (v10189 * v9642)
  t469 = (v10181 + v10205)
  t470 = (v10197 - v10205)
  t471 = (v10217 * v9674)
  t472 = (v10225 + v10209)
  t473 = zext<?>(v10254)
  t474 = zext<?>(v10262)
  t475 = zext<?>(v10271)
  t476 = zext<?>(v10276)
  t477 = zext<?>(v10289)
  t478 = zext<?>(v10297)
  t479 = zext<?>(v10305)
  t480 = zext<?>(v10313)
  t481 = zext<?>(v10331)
  t482 = zext<?>(v10350)
  t483 = (v10359 << 0x1f)
  t484 = (v10306 | v10361)
  t485 = concat(extract<63:8>(v10361), (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0))
  t486 = concat(extract<63:8>(v10361), ((((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0) - zext<?>(v10387)))
  t487 = zext<?>(v10402)
  t488 = (v10403 << 0x3e)
  t489 = (v10368 & v10412)
  t490 = (v10414 | v10405)
  t491 = zext<?>(v10430)
  t492 = zext<?>(v10433)
  t493 = zext<?>(v10441)
  t494 = zext<?>(v10454)
  t495 = concat(extract<63:8>(v10455), (extract<7:0>(v10428) ^ 0x9))
  t496 = concat(0x0, (extract<7:0>(v10428) ^ 0x9))
  t497 = zext<?>(v10475)
  t498 = concat(extract<63:8>(v10476), 0x0)
  t499 = (v10488 * v10421)
  t500 = (v10516 * v10421)
  t501 = zext<?>(v10533)
  t502 = concat(extract<63:8>(v10534), ((extract<7:0>(v10428) ^ 0x9) & 0x1f))
  t503 = concat(extract<63:8>(v10478), ((extract<7:0>(v10428) ^ 0x9) & 0x1f))
  t504 = zext<?>(v10552)
  t505 = concat(extract<63:8>(v10553), (extract<7:0>(v10552) ^ 0x4))
  t506 = concat(0x0, (extract<7:0>(v10552) ^ 0x4))
  t507 = concat(0x0, ((extract<7:0>(v10552) ^ 0x4) - ((extract<7:0>(v10552) ^ 0x4) + zext<?>(v10608))))
  t508 = concat(0x0, (((extract<7:0>(v10552) ^ 0x4) - ((extract<7:0>(v10552) ^ 0x4) + zext<?>(v10608))) << 0x5))
  t509 = (v10647 ^ v10457)
  t510 = (v10656 + v10649)
  t511 = (v10668 ^ v10457)
  t512 = (v10677 + v10670)
  t513 = zext<?>(v10687)
  t514 = concat(extract<63:8>(v10688), (extract<7:0>(v10457) ^ 0x1e))
  t515 = concat(extract<63:8>(v10688), ((extract<7:0>(v10457) ^ 0x1e) + 0x86))
  t516 = zext<?>(v10707)
  t517 = zext<?>(v10712)
  t518 = concat(extract<63:8>(v10708), (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9)))
  t519 = concat(extract<63:8>(v10713), (extract<7:0>((v10708 + v10459)) - (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9))))
  t520 = zext<?>(v10736)
  t521 = zext<?>(v10755)
  t522 = zext<?>(v10767)
  t523 = zext<?>(v10793)
  t524 = zext<?>(v10798)
  t525 = zext<?>(v10813)
  t526 = zext<?>(v10818)
  t527 = zext<?>(v10833)
  t528 = zext<?>(v10852)
  t529 = zext<?>(v10857)
  t530 = zext<?>(v10865)
  t531 = zext<?>(v10868)
  t532 = zext<?>(v10878)
  t533 = zext<?>(v10881)
  t534 = concat(extract<63:8>(v10710), (extract<7:0>((v10697 + v10705)) & 0x1f))
  t535 = concat(extract<63:8>(v10722), (extract<7:0>((v10708 + v10459)) & 0x1f))
  t536 = concat(extract<63:8>(v10688), (((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5))
  t537 = concat(extract<63:8>(v10688), ((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)))
  t538 = zext<?>(v10926)
  t539 = concat(extract<63:8>(v10927), (((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) | (extract<7:0>(v10552) ^ 0x4)))
  t540 = concat(extract<63:8>(v10688), ((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) + (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10938)))
  t541 = concat(extract<63:8>(v10713), ((extract<7:0>((v10708 + v10459)) - (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9))) & 0x1f))
  t542 = concat(extract<63:8>(v10688), (((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) + (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10938)) - ((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) | (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10961))))
  t543 = concat(extract<63:8>(v10688), ((((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) + (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10938)) - ((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) | (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10961))) << 0x5))
  t544 = concat(extract<63:8>(v10688), (((((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) + (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10938)) - ((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) | (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10961))) << 0x5) | ((extract<7:0>((v10708 + v10459)) - (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9))) & 0x1f)))
  t545 = zext<?>(v10991)
  t546 = zext<?>(v10994)
  t547 = zext<?>(v11004)
  t548 = zext<?>(v11012)
  t549 = zext<?>(v11021)
  t550 = zext<?>(v11026)
  t551 = zext<?>(v11037)
  t552 = zext<?>(v11045)
  t553 = zext<?>(v11055)
  t554 = zext<?>(v11063)
  t555 = zext<?>(v11071)
  t556 = concat(extract<63:16>(v11046), (extract<15:0>(v11045) + zext<?>(v11083)))
  t557 = concat(extract<63:16>(v11064), ((extract<15:0>(v11063) + extract<15:0>(v4865)) + zext<?>(v11099)))
  t558 = zext<?>(v11113)
  t559 = zext<?>(v11124)
  t560 = zext<?>(v11132)
  t561 = zext<?>(v11142)
  t562 = zext<?>(v11150)
  t563 = (v10679 >> 0x1e)
  t564 = zext<?>(v11165)
  t565 = zext<?>(v11172)
  t566 = zext<?>(v11177)
  t567 = zext<?>(v11185)
  t568 = zext<?>(v11193)
  t569 = zext<?>(v11198)
  t570 = zext<?>(v11203)
  t571 = zext<?>(v11210)
  t572 = zext<?>(v11220)
  t573 = zext<?>(v11228)
  t574 = zext<?>(v11239)
  t575 = zext<?>(v11248)
  t576 = zext<?>(v11256)
  t577 = zext<?>(v11264)
  t578 = zext<?>(v11269)
  t579 = zext<?>(v11278)
  t580 = zext<?>(v11287)
  t581 = zext<?>(v11295)
  t582 = zext<?>(v11304)
  t583 = zext<?>(v11312)
  t584 = zext<?>(v11334)
  t585 = concat(extract<63:8>(v11335), (extract<7:0>(v11332) ^ 0x6a))
  t586 = concat(extract<63:8>(v11335), ((extract<7:0>(v11332) ^ 0x6a) + 0xc5))
  t587 = zext<?>(v11354)
  t588 = zext<?>(v11364)
  t589 = zext<?>(v11373)
  t590 = zext<?>(v11384)
  t591 = zext<?>(v11394)
  t592 = concat(extract<63:8>(v11335), (((extract<7:0>(v11332) ^ 0x6a) + 0xc5) + 0x47))
  t593 = zext<?>(v11412)
  t594 = zext<?>(v11422)
  t595 = concat(0x0, (((~(v11439) & ~(v11443)) == 1) ? 0x1 : 0x0))
  t596 = zext<?>(v11447)
  t597 = concat(0x0, (((~(v11465) & ~(v11469)) == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v11473)
  t599 = zext<?>(v11482)
  t600 = concat(extract<63:16>(v11423), ((extract<15:0>(v11422) + extract<15:0>(v11412)) + zext<?>(v11499)))
  t601 = zext<?>(v11513)
  t602 = zext<?>(v11535)
  t603 = zext<?>(v11543)
  t604 = zext<?>(v11551)
  t605 = zext<?>(v11559)
  t606 = zext<?>(v11562)
  t607 = zext<?>(v11570)
  t608 = zext<?>(v11579)
  t609 = concat(extract<63:8>(v11580), (extract<7:0>(v11332) ^ 0xef))
  t610 = zext<?>(v11606)
  t611 = zext<?>(v11623)
  t612 = zext<?>(v11638)
  t613 = zext<?>(v11646)
  t614 = zext<?>(v11660)
  t615 = zext<?>(v11672)
  t616 = zext<?>(v11695)
  t617 = zext<?>(v11705)
  t618 = zext<?>(v11713)
  t619 = zext<?>(v11734)
  t620 = zext<?>(v11739)
  t621 = zext<?>(v11749)
  t622 = zext<?>(v11756)
  t623 = zext<?>(v11764)
  t624 = zext<?>(v11772)
  t625 = zext<?>(v11781)
  t626 = zext<?>(v11789)
  t627 = zext<?>(v11800)
  t628 = zext<?>(v11811)
  t629 = zext<?>(v11826)
  t630 = zext<?>(v11843)
  t631 = zext<?>(v11851)
  t632 = zext<?>(v11869)
  t633 = zext<?>(v11878)
  t634 = zext<?>(v11887)
  t635 = zext<?>(v11897)
  t636 = zext<?>(v11905)
  t637 = zext<?>(v11910)
  t638 = zext<?>(v11927)
  t639 = zext<?>(v11935)
  t640 = zext<?>(v11940)
  t641 = concat(0x0, (((~(v11957) & ~(v11961)) == 1) ? 0x1 : 0x0))
  t642 = zext<?>(v11976)
  t643 = zext<?>(v11986)
  t644 = zext<?>(v11991)
  t645 = zext<?>(v11999)
  t646 = zext<?>(v12009)
  t647 = zext<?>(v12017)
  t648 = concat(extract<63:16>(v12000), (extract<15:0>(v11999) + zext<?>(v12027)))
  t649 = concat(extract<63:16>(v12018), ((extract<15:0>(v12017) + extract<15:0>(v11513)) + zext<?>(v12043)))
  t650 = zext<?>(v12057)
  t651 = zext<?>(v12066)
  t652 = zext<?>(v12071)
  t653 = zext<?>(v12079)
  t654 = zext<?>(v12088)
  t655 = zext<?>(v12098)
  t656 = zext<?>(v12106)
  t657 = zext<?>(v12111)
  t658 = zext<?>(v12116)
  t659 = zext<?>(v12125)
  t660 = zext<?>(v12134)
  t661 = zext<?>(v12143)
  t662 = zext<?>(v12152)
  t663 = zext<?>(v12161)
  t664 = zext<?>(v12170)
  t665 = zext<?>(v12188)
  t666 = zext<?>(v12197)
  t667 = zext<?>(v12206)
  t668 = zext<?>(v12217)
  t669 = zext<?>(v12225)
  t670 = zext<?>(v12235)
  t671 = zext<?>(v12243)
  t672 = zext<?>(v12254)
  t673 = zext<?>(v12265)
  t674 = zext<?>(v12275)
  t675 = concat(extract<63:8>(v12283), (extract<7:0>(v12283) ^ 0xb0))
  t676 = concat(extract<63:8>(v12283), ((extract<7:0>(v12283) ^ 0xb0) + 0xf5))
  t677 = zext<?>(v12300)
  t678 = zext<?>(v12308)
  t679 = concat(extract<63:16>(v12236), (extract<15:0>(v12235) + zext<?>(v12320)))
  t680 = concat(extract<63:16>(v12301), ((extract<15:0>(v12300) + extract<15:0>(v12057)) + zext<?>(v12336)))
  t681 = zext<?>(v12350)
  t682 = zext<?>(v12361)
  t683 = zext<?>(v12369)
  t684 = zext<?>(v12377)
  t685 = zext<?>(v12385)
  t686 = zext<?>(v12388)
  t687 = zext<?>(v12396)
  t688 = zext<?>(v12407)
  t689 = zext<?>(v12418)
  t690 = zext<?>(v12426)
  t691 = zext<?>(v12431)
  t692 = zext<?>(v12439)
  t693 = zext<?>(v12447)
  t694 = zext<?>(v12455)
  t695 = zext<?>(v12463)
  t696 = concat(extract<63:16>(v12440), (extract<15:0>(v12439) + zext<?>(v12473)))
  t697 = concat(extract<63:16>(v12456), ((extract<15:0>(v12455) + extract<15:0>(v12350)) + zext<?>(v12489)))
  t698 = zext<?>(v12503)
  t699 = zext<?>(v12514)
  t700 = zext<?>(v12522)
  t701 = zext<?>(v12532)
  t702 = zext<?>(v12542)
  t703 = (v12550 >> 0x1e)
  t704 = zext<?>(v12559)
  t705 = zext<?>(v12570)
  t706 = zext<?>(v12575)
  t707 = zext<?>(v12585)
  t708 = zext<?>(v12593)
  t709 = zext<?>(v12598)
  t710 = zext<?>(v12603)
  t711 = zext<?>(v12610)
  t712 = zext<?>(v12620)
  t713 = zext<?>(v12628)
  t714 = zext<?>(v12639)
  t715 = zext<?>(v12650)
  t716 = zext<?>(v12658)
  t717 = zext<?>(v12670)
  t718 = zext<?>(v12679)
  t719 = zext<?>(v12688)
  t720 = zext<?>(v12696)
  t721 = zext<?>(v12704)
  t722 = zext<?>(v12712)
  t723 = zext<?>(v12719)
  t724 = zext<?>(v12729)
  t725 = zext<?>(v12737)
  t726 = zext<?>(v12745)
  t727 = concat(0x0, (((~(v12762) & ~(v12766)) == 1) ? 0x1 : 0x0))
  t728 = concat(0x0, (((~(v12779) & ~(v12783)) == 1) ? 0x1 : 0x0))
  t729 = zext<?>(v12787)
  t730 = zext<?>(v12796)
  t731 = zext<?>(v12805)
  t732 = zext<?>(v12814)
  t733 = zext<?>(v12823)
  t734 = zext<?>(v12832)
  t735 = zext<?>(v12841)
  t736 = concat(extract<63:16>(v12730), ((extract<15:0>(v12729) + extract<15:0>(v12719)) + zext<?>(v12851)))
  t737 = zext<?>(v12865)
  t738 = zext<?>(v12874)
  t739 = zext<?>(v12882)
  t740 = zext<?>(v12892)
  t741 = zext<?>(v12904)
  t742 = zext<?>(v12912)
  t743 = zext<?>(v12921)
  t744 = zext<?>(v12928)
  t745 = zext<?>(v12939)
  t746 = zext<?>(v12947)
  t747 = zext<?>(v12957)
  t748 = concat(0x0, (((~(v12974) & ~(v12978)) == 1) ? 0x1 : 0x0))
  t749 = zext<?>(v12982)
  t750 = zext<?>(v13001)
  t751 = (v13010 << 0x1f)
  t752 = (v12948 | v13012)
  t753 = concat(extract<63:8>(v13012), ((v13031 == 1) ? 0x1 : 0x0))
  t754 = concat(0x0, ((((~(v12974) & ~(v12978)) == 1) ? 0x1 : 0x0) & ((v13031 == 1) ? 0x1 : 0x0)))
  t755 = (v13050 + v13052)
  t756 = concat(0x0, (((((~(v12974) & ~(v12978)) == 1) ? 0x1 : 0x0) & ((v13031 == 1) ? 0x1 : 0x0)) - zext<?>(v13044)))
  t757 = zext<?>(v13065)
  t758 = (v13066 << 0x3e)
  t759 = (v13019 & v13075)
  t760 = (v13077 | v13068)
  t761 = (v13091 * v13084)
  t762 = (v13097 * v13084)
  t763 = (v13103 * v10421)
  t764 = (v13093 + v13109)
  t765 = (v13111 * v13119)
  t766 = (v13109 - v13121)
  t767 = (v13099 + v13125)
  t768 = (v13133 * v13141)
  t769 = (v13121 + v13143)
  t770 = (v13155 + v13147)
  t771 = (v13105 - v13147)
  t772 = (v13181 - v13143)
  t773 = (v13195 - v13143)
  t774 = (v13203 - v13143)
  t775 = (v13289 * v8975)
  t776 = (v13281 + v13305)
  t777 = (v13297 - v13305)
  t778 = (v13317 * v4032)
  t779 = (v13325 + v13309)
  t780 = zext<?>(v13341)
  t781 = zext<?>(v13351)
  t782 = zext<?>(v13361)
  t783 = zext<?>(v13369)
  t784 = zext<?>(v13389)
  t785 = zext<?>(v13408)
  t786 = (v13417 << 0x1f)
  t787 = (v13362 | v13419)
  t788 = concat(0x7fffff, (((~(v13437) & ~(v13441)) == 1) ? 0x1 : 0x0))
  t789 = concat(0x7fffff, ((((~(v13437) & ~(v13441)) == 1) ? 0x1 : 0x0) - zext<?>(v13462)))
  t790 = (v13433 & v13075)
  t791 = zext<?>(v13575)
  t792 = (v13576 << 0x3e)
  t793 = (v13567 | v13578)
  t794 = (v13592 * v13585)
  t795 = (v13598 * v13585)
  t796 = (v13604 * v13585)
  t797 = (v13585 * v13119)
  t798 = (v13614 * v13610)
  t799 = (v13616 + v13594)
  t800 = (v13628 * v13610)
  t801 = (v13634 * v4672)
  t802 = (v13600 + v13630)
  t803 = (v13648 + v13640)
  t804 = (v13658 * v13141)
  t805 = (v13636 + v13640)
  t806 = (v13666 - v13662)
  t807 = (v13620 + v13686)
  t808 = (v13650 - v13686)
  t809 = (v13630 - v13662)
  t810 = (v13704 + v13606)
  t811 = (v13720 - v13662)
  t812 = (v13766 * v13782)
  t813 = (v13758 + v13784)
  t814 = (v13774 - v13784)
  t815 = (v13796 * v4032)
  t816 = (v13804 + v13788)
  t817 = (v13827 + v7963)
  t818 = (v13829 * v13119)
  t819 = (v13841 - v13837)
  t820 = (v13851 + v13843)
  t821 = (v13853 * v13660)
  t822 = (v13837 + v13861)
  t823 = (v13867 - v13865)
  t824 = (v13881 - v13865)
  t825 = (v13901 + v13899)
  t826 = (v13865 + v13915)
  t827 = (v13935 - v13927)
  t828 = (v13945 - v13865)
  t829 = (v13937 * v13782)
  t830 = (v13967 - v13955)
  t831 = (v13983 + v13975)
  t832 = (v13837 + v13915)
  t833 = (v13993 + v13861)
  t834 = (v14017 + v13955)
  t835 = (v14033 + v14025)
  t836 = (v13985 * v14043)
  t837 = (v14035 + v14045)
  t838 = (v14083 + v9004)
  t839 = (v14110 * v13119)
  t840 = (v14112 + v14116)
  t841 = (v14118 * v13660)
  t842 = (v14112 - v14120)
  t843 = (v14132 + v14124)
  t844 = (v14116 + v14146)
  t845 = (v14176 + v14168)
  t846 = (v14178 * v13782)
  t847 = (v14168 - v14186)
  t848 = (v14198 + v14190)
  t849 = (v14190 - v14208)
  t850 = (v14222 + v14220)
  t851 = (v14224 * v14043)
  t852 = (v14120 + v4096)
  t853 = (v14252 + v14186)
  t854 = (v14260 + v14208)
  t855 = (v14268 + v14232)
  t856 = (v14284 + v14276)
  t857 = (v14286 + v9233)
  t858 = extract<63:56>(v2048)
  t859 = extract<55:48>(v2048)
  t860 = extract<47:40>(v2048)
  t861 = extract<39:32>(v2048)
  t862 = extract<31:24>(v2048)
  t863 = extract<23:16>(v2048)
  t864 = extract<15:8>(v2048)
  t865 = extract<63:56>(v2050)
  t866 = extract<55:48>(v2050)
  t867 = extract<47:40>(v2050)
  t868 = extract<39:32>(v2050)
  t869 = extract<31:24>(v2050)
  t870 = extract<23:16>(v2050)
  t871 = extract<15:8>(v2050)
  t872 = extract<63:56>(v2054)
  t873 = extract<55:48>(v2054)
  t874 = extract<47:40>(v2054)
  t875 = extract<39:32>(v2054)
  t876 = extract<31:24>(v2054)
  t877 = extract<23:16>(v2054)
  t878 = extract<15:8>(v2054)
  t879 = extract<63:56>(v2058)
  t880 = extract<55:48>(v2058)
  t881 = extract<47:40>(v2058)
  t882 = extract<39:32>(v2058)
  t883 = extract<31:24>(v2058)
  t884 = extract<23:16>(v2058)
  t885 = extract<15:8>(v2058)
  t886 = extract<63:56>(v2056)
  t887 = extract<55:48>(v2056)
  t888 = extract<47:40>(v2056)
  t889 = extract<39:32>(v2056)
  t890 = extract<31:24>(v2056)
  t891 = extract<23:16>(v2056)
  t892 = extract<15:8>(v2056)
  t893 = extract<63:56>(v2051)
  t894 = extract<55:48>(v2051)
  t895 = extract<47:40>(v2051)
  t896 = extract<39:32>(v2051)
  t897 = extract<31:24>(v2051)
  t898 = extract<23:16>(v2051)
  t899 = extract<15:8>(v2051)
  t900 = extract<63:56>(v2053)
  t901 = extract<55:48>(v2053)
  t902 = extract<47:40>(v2053)
  t903 = extract<39:32>(v2053)
  t904 = extract<31:24>(v2053)
  t905 = extract<23:16>(v2053)
  t906 = extract<15:8>(v2053)
  t907 = extract<63:56>(v2055)
  t908 = extract<55:48>(v2055)
  t909 = extract<47:40>(v2055)
  t910 = extract<39:32>(v2055)
  t911 = extract<31:24>(v2055)
  t912 = extract<23:16>(v2055)
  t913 = extract<15:8>(v2055)
  t914 = extract<63:56>(v2057)
  t915 = extract<55:48>(v2057)
  t916 = extract<47:40>(v2057)
  t917 = extract<39:32>(v2057)
  t918 = extract<31:24>(v2057)
  t919 = extract<23:16>(v2057)
  t920 = extract<15:8>(v2057)
  t921 = extract<63:56>(v2403)
  t922 = extract<55:48>(v2403)
  t923 = extract<47:40>(v2403)
  t924 = extract<39:32>(v2403)
  t925 = extract<31:24>(v2403)
  t926 = extract<23:16>(v2403)
  t927 = extract<15:8>(v2403)
  t928 = extract<63:56>(v2059)
  t929 = extract<55:48>(v2059)
  t930 = extract<47:40>(v2059)
  t931 = extract<39:32>(v2059)
  t932 = extract<31:24>(v2059)
  t933 = extract<23:16>(v2059)
  t934 = extract<15:8>(v2059)
  t935 = extract<63:56>(v2049)
  t936 = extract<55:48>(v2049)
  t937 = extract<47:40>(v2049)
  t938 = extract<39:32>(v2049)
  t939 = extract<31:24>(v2049)
  t940 = extract<23:16>(v2049)
  t941 = extract<15:8>(v2049)
  t942 = extract<63:56>(v2792)
  t943 = extract<55:48>(v2792)
  t944 = extract<47:40>(v2792)
  t945 = extract<39:32>(v2792)
  t946 = extract<31:24>(v2792)
  t947 = extract<23:16>(v2792)
  t948 = extract<15:8>(v2792)
  t949 = extract<63:56>(v2885)
  t950 = extract<55:48>(v2885)
  t951 = extract<47:40>(v2885)
  t952 = extract<39:32>(v2885)
  t953 = extract<31:24>(v2885)
  t954 = extract<23:16>(v2885)
  t955 = extract<15:8>(v2885)
  t956 = extract<63:56>(v2951)
  t957 = extract<55:48>(v2951)
  t958 = extract<47:40>(v2951)
  t959 = extract<39:32>(v2951)
  t960 = extract<31:24>(v2951)
  t961 = extract<23:16>(v2951)
  t962 = extract<15:8>(v2951)
  t963 = extract<63:56>(v3021)
  t964 = extract<55:48>(v3021)
  t965 = extract<47:40>(v3021)
  t966 = extract<39:32>(v3021)
  t967 = extract<31:24>(v3021)
  t968 = extract<23:16>(v3021)
  t969 = extract<15:8>(v3021)
  t970 = extract<63:56>(v3046)
  t971 = extract<55:48>(v3046)
  t972 = extract<47:40>(v3046)
  t973 = extract<39:32>(v3046)
  t974 = extract<31:24>(v3046)
  t975 = extract<23:16>(v3046)
  t976 = extract<15:8>(v3046)
  t977 = extract<63:56>(v3083)
  t978 = extract<55:48>(v3083)
  t979 = extract<47:40>(v3083)
  t980 = extract<39:32>(v3083)
  t981 = extract<31:24>(v3083)
  t982 = extract<23:16>(v3083)
  t983 = extract<15:8>(v3083)
  t984 = extract<63:56>(v2847)
  t985 = extract<55:48>(v2847)
  t986 = extract<47:40>(v2847)
  t987 = extract<39:32>(v2847)
  t988 = extract<31:24>(v2847)
  t989 = extract<23:16>(v2847)
  t990 = extract<15:8>(v2847)
  t991 = extract<63:56>(v3072)
  t992 = extract<55:48>(v3072)
  t993 = extract<47:40>(v3072)
  t994 = extract<39:32>(v3072)
  t995 = extract<31:24>(v3072)
  t996 = extract<23:16>(v3072)
  t997 = extract<15:8>(v3072)
  t998 = extract<63:56>(v3268)
  t999 = extract<55:48>(v3268)
  t1000 = extract<47:40>(v3268)
  t1001 = extract<39:32>(v3268)
  t1002 = extract<31:24>(v3268)
  t1003 = extract<23:16>(v3268)
  t1004 = extract<15:8>(v3268)
  t1005 = (extract<31:0>(v3103) & extract<31:0>(v3286))
  t1006 = extract<63:56>(v3289)
  t1007 = extract<55:48>(v3289)
  t1008 = extract<47:40>(v3289)
  t1009 = extract<39:32>(v3289)
  t1010 = extract<31:24>(v3288)
  t1011 = extract<23:16>(v3288)
  t1012 = extract<15:8>(v3288)
  t1013 = extract<63:56>(v3431)
  t1014 = extract<55:48>(v3431)
  t1015 = extract<47:40>(v3431)
  t1016 = extract<39:32>(v3431)
  t1017 = extract<31:24>(v3431)
  t1018 = extract<23:16>(v3431)
  t1019 = extract<15:8>(v3431)
  t1020 = extract<63:56>(v3315)
  t1021 = extract<55:48>(v3315)
  t1022 = extract<47:40>(v3315)
  t1023 = extract<39:32>(v3315)
  t1024 = extract<31:24>(v3315)
  t1025 = extract<23:16>(v3315)
  t1026 = extract<15:8>(v3315)
  t1027 = extract<63:56>(v3411)
  t1028 = extract<55:48>(v3411)
  t1029 = extract<47:40>(v3411)
  t1030 = extract<39:32>(v3411)
  t1031 = extract<31:24>(v3411)
  t1032 = extract<23:16>(v3411)
  t1033 = extract<15:8>(v3411)
  t1034 = extract<63:56>(v3542)
  t1035 = extract<55:48>(v3542)
  t1036 = extract<47:40>(v3542)
  t1037 = extract<39:32>(v3542)
  t1038 = extract<31:24>(v3542)
  t1039 = extract<23:16>(v3542)
  t1040 = extract<15:8>(v3542)
  t1041 = (v3613 - v3620)
  t1042 = extract<63:56>(v3665)
  t1043 = extract<55:48>(v3665)
  t1044 = extract<47:40>(v3665)
  t1045 = extract<39:32>(v3665)
  t1046 = extract<31:24>(v3665)
  t1047 = extract<23:16>(v3665)
  t1048 = extract<15:8>(v3665)
  t1049 = extract<63:56>(v3772)
  t1050 = extract<55:48>(v3772)
  t1051 = extract<47:40>(v3772)
  t1052 = extract<39:32>(v3772)
  t1053 = extract<31:24>(v3772)
  t1054 = extract<23:16>(v3772)
  t1055 = extract<15:8>(v3772)
  t1056 = (extract<31:0>(v3984) & 0x1)
  t1057 = extract<63:56>(v4001)
  t1058 = extract<55:48>(v4001)
  t1059 = extract<47:40>(v4001)
  t1060 = extract<39:32>(v4001)
  t1061 = extract<31:24>(v4000)
  t1062 = extract<23:16>(v4000)
  t1063 = extract<15:8>(v4000)
  t1064 = extract<63:56>(v4032)
  t1065 = extract<55:48>(v4032)
  t1066 = extract<47:40>(v4032)
  t1067 = extract<39:32>(v4032)
  t1068 = extract<31:24>(v4032)
  t1069 = extract<23:16>(v4032)
  t1070 = extract<15:8>(v4032)
  t1071 = extract<63:56>(v4073)
  t1072 = extract<55:48>(v4073)
  t1073 = extract<47:40>(v4073)
  t1074 = extract<39:32>(v4073)
  t1075 = extract<31:24>(v4073)
  t1076 = extract<23:16>(v4073)
  t1077 = extract<15:8>(v4073)
  t1078 = extract<63:56>(v4096)
  t1079 = extract<55:48>(v4096)
  t1080 = extract<47:40>(v4096)
  t1081 = extract<39:32>(v4096)
  t1082 = extract<31:24>(v4096)
  t1083 = extract<23:16>(v4096)
  t1084 = extract<15:8>(v4096)
  t1085 = extract<63:56>(v4130)
  t1086 = extract<55:48>(v4130)
  t1087 = extract<47:40>(v4130)
  t1088 = extract<39:32>(v4130)
  t1089 = extract<31:24>(v4130)
  t1090 = extract<23:16>(v4130)
  t1091 = extract<15:8>(v4130)
  t1092 = extract<63:56>(v4672)
  t1093 = extract<55:48>(v4672)
  t1094 = extract<47:40>(v4672)
  t1095 = extract<39:32>(v4672)
  t1096 = extract<31:24>(v4672)
  t1097 = extract<23:16>(v4672)
  t1098 = extract<15:8>(v4672)
  t1099 = extract<63:56>(v4687)
  t1100 = extract<55:48>(v4687)
  t1101 = extract<47:40>(v4687)
  t1102 = extract<39:32>(v4687)
  t1103 = extract<31:24>(v4687)
  t1104 = extract<23:16>(v4687)
  t1105 = extract<15:8>(v4687)
  t1106 = extract<31:0>(v4687)
  t1107 = (v4702 >> 0x1e)
  t1108 = extract<63:56>(v4706)
  t1109 = extract<55:48>(v4706)
  t1110 = extract<47:40>(v4706)
  t1111 = extract<39:32>(v4706)
  t1112 = extract<31:24>(v4705)
  t1113 = extract<23:16>(v4705)
  t1114 = extract<15:8>(v4705)
  t1115 = (v4759 >> (zext<32>(((0x60 | extract<7:0>(v4705)) + 0x2e)) & 0x1f))
  t1116 = extract<63:56>(v4770)
  t1117 = extract<55:48>(v4770)
  t1118 = extract<47:40>(v4770)
  t1119 = extract<39:32>(v4770)
  t1120 = extract<31:24>(v4770)
  t1121 = extract<23:16>(v4770)
  t1122 = extract<15:8>(v4770)
  t1123 = (v4762 & extract<31:0>(v4687))
  t1124 = (v4791 + v4791)
  t1125 = extract<31:0>((v4763 + v4687))
  t1126 = (v4808 - v4799)
  t1127 = (v4822 & 0x7ffff)
  t1128 = extract<31:24>(v4827)
  t1129 = extract<23:16>(v4827)
  t1130 = extract<15:8>(v4827)
  t1131 = (v4762 & 0x7ffff)
  t1132 = (v4808 & 0x7ffff)
  t1133 = (v4862 >> 0x13)
  t1134 = extract<31:24>(v4865)
  t1135 = extract<23:16>(v4865)
  t1136 = extract<15:8>(v4865)
  t1137 = extract<7:0>(v4865)
  t1138 = (v4762 >> 0x13)
  t1139 = (v4892 >> 0x12)
  t1140 = extract<31:24>(v4895)
  t1141 = extract<23:16>(v4895)
  t1142 = extract<15:8>(v4895)
  t1143 = extract<7:0>(v4895)
  t1144 = (v4762 >> 0x12)
  t1145 = (v4910 & v4895)
  t1146 = (v4813 & 0x7ffff)
  t1147 = (v4852 - v4926)
  t1148 = (v4852 - v4844)
  t1149 = (extract<31:0>(v4958) - extract<31:0>(v4942))
  t1150 = (v4966 << 0x13)
  t1151 = (v4977 | v4926)
  t1152 = (v4985 & 0x3fff8000)
  t1153 = (v4985 & 0x7fff)
  t1154 = (v4997 >> 0xf)
  t1155 = (v5015 * 0xf5d)
  t1156 = (v5023 << 0xf)
  t1157 = (v5007 * 0xf5d)
  t1158 = (v5007 * 0x76d8)
  t1159 = (v5043 << 0xf)
  t1160 = (v5050 + v5038)
  t1161 = (v5058 + v5030)
  t1162 = (v5015 * 0x76d8)
  t1163 = (v4966 >> 0xb)
  t1164 = (v5083 & 0x3)
  t1165 = (v5091 * 0xf5d)
  t1166 = (v5099 + v5078)
  t1167 = (v5043 >> 0xf)
  t1168 = (v5113 + v5104)
  t1169 = (v5023 >> 0xf)
  t1170 = (v5130 + v5121)
  t1171 = (v5058 & 0x3fffffff)
  t1172 = (v5069 & 0x3fffffff)
  t1173 = (v5069 & 0x7ffff)
  t1174 = extract<31:0>((v5070 + v5179))
  t1175 = (v5181 & 0x7ffff)
  t1176 = (v5186 >> 0xc)
  t1177 = (v5159 >> 0x13)
  t1178 = (v5038 - v5149)
  t1179 = (extract<31:0>(v5229) + v5138)
  t1180 = (v5149 - v5159)
  t1181 = (extract<31:0>(v5255) + v5231)
  t1182 = (v5257 << 0xb)
  t1183 = (v5186 - v5171)
  t1184 = (extract<31:0>(v5282) + v5266)
  t1185 = extract<31:0>((v5291 + v5299))
  t1186 = (v5301 << 0x7)
  t1187 = (v5069 + v5196)
  t1188 = (v5196 | v5306)
  t1189 = (v5323 & v5181)
  t1190 = (v5314 + 0x9e3b)
  t1191 = (v5339 + v5306)
  t1192 = (v5331 + v5331)
  t1193 = (v5348 - v5357)
  t1194 = (v5301 & 0x1fff)
  t1195 = (v5377 >> 0xb)
  t1196 = (v5186 >> 0x12)
  t1197 = extract<31:0>((v5398 + (v5291 * 0x2)))
  t1198 = (v5405 + 0x1e1a)
  t1199 = (v5408 & v5387)
  t1200 = (v5368 & 0x7ffff)
  t1201 = (v5368 & 0x1ff)
  t1202 = (v5439 << 0x7)
  t1203 = (v5368 << 0x7)
  t1204 = (v5457 & 0x10000)
  t1205 = (v5465 | v5447)
  t1206 = (v5377 >> 0xc)
  t1207 = (v5348 & 0x7ffff)
  t1208 = (v5489 - v5427)
  t1209 = (v5489 - v5186)
  t1210 = (extract<31:0>(v5521) - extract<31:0>(v5505))
  t1211 = (v5473 >> 0x1)
  t1212 = (v5538 + v5529)
  t1213 = extract<31:0>((0x1e1a + (v5530 * 0x2)))
  t1214 = (v5555 & v5447)
  t1215 = (v5546 - v5558)
  t1216 = (v5566 + 0xf0d)
  t1217 = (v5577 >> 0x8)
  t1218 = (v5586 & 0x1f)
  t1219 = (v5594 & v5368)
  t1220 = (v5604 + v5604)
  t1221 = (v5368 + v5594)
  t1222 = (v5621 - v5612)
  t1223 = (v5621 & 0x7ffff)
  t1224 = (v5641 - v5594)
  t1225 = (v5632 & 0x7ffff)
  t1226 = (v5641 - v5665)
  t1227 = extract<31:0>(v5681)
  t1228 = (v5689 << 0x13)
  t1229 = (v5692 | v5665)
  t1230 = (v5700 & 0x3fff8000)
  t1231 = (v5700 & 0x7fff)
  t1232 = (v5712 >> 0xf)
  t1233 = (v5730 * 0x47f)
  t1234 = (v5738 << 0xf)
  t1235 = (v5722 * 0x47f)
  t1236 = (v5722 * 0x46ae)
  t1237 = (v5758 << 0xf)
  t1238 = (v5765 + v5753)
  t1239 = (v5773 + v5745)
  t1240 = (extract<31:0>(v5681) >> 0xb)
  t1241 = (v5793 & 0x3)
  t1242 = (v5801 * 0x47f)
  t1243 = (v5730 * 0x46ae)
  t1244 = (v5814 + v5809)
  t1245 = (v5738 >> 0xf)
  t1246 = (v5828 + v5819)
  t1247 = (v5758 >> 0xf)
  t1248 = (v5845 + v5836)
  t1249 = (v5773 & 0x3fffffff)
  t1250 = (v5784 & 0x3fffffff)
  t1251 = (v5784 + 0x21d58)
  t1252 = (v5874 >> 0x13)
  t1253 = (v5753 - v5864)
  t1254 = (extract<31:0>(v5918) + v5853)
  t1255 = (v5864 - v5874)
  t1256 = (extract<31:0>(v5944) + v5920)
  t1257 = (v5946 << 0xb)
  t1258 = (v5884 & 0x7ffff)
  t1259 = (v5963 - 0x21d58)
  t1260 = (extract<31:0>(v5979) + v5955)
  t1261 = extract<63:56>(v6143)
  t1262 = extract<55:48>(v6143)
  t1263 = extract<47:40>(v6143)
  t1264 = extract<39:32>(v6143)
  t1265 = extract<31:24>(v6143)
  t1266 = extract<23:16>(v6143)
  t1267 = extract<15:8>(v6143)
  t1268 = (v5987 << 0x13)
  t1269 = extract<31:0>((0xffffffffb2780000 + (v6202 + v5964)))
  t1270 = extract<31:24>((0xffffffffb2780000 + (v6202 + v5964)))
  t1271 = extract<23:16>((0xffffffffb2780000 + (v6202 + v5964)))
  t1272 = extract<15:8>((0xffffffffb2780000 + (v6202 + v5964)))
  t1273 = extract<7:0>((0xffffffffb2780000 + (v6202 + v5964)))
  t1274 = zext<?>(v6354)
  t1275 = extract<31:0>((v6525 + v6358))
  t1276 = extract<63:56>(v6525)
  t1277 = extract<55:48>(v6525)
  t1278 = extract<47:40>(v6525)
  t1279 = extract<39:32>(v6525)
  t1280 = extract<31:0>((v6534 + v6534))
  t1281 = ((extract<7:0>((v6525 + v6358)) & 0x1f) - (v6354 & 0x1f))
  t1282 = ((extract<7:0>((v6525 + v6358)) & 0x1f) - ((extract<7:0>((v6525 + v6358)) - extract<7:0>((v6534 + v6534))) & 0x1f))
  t1283 = ((((((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) >> 0x5) + (v6354 >> 0x5)) + zext<?>(v6604)) - (((extract<7:0>((0xffffffffb2780000 + (v6202 + v5964))) & v6354) >> 0x4) + zext<?>(v6627))) << 0x5) | ((extract<7:0>((v6525 + v6358)) - extract<7:0>((v6534 + v6534))) & 0x1f))
  t1284 = concat(v6351, v6352, v6353, v6656)
  t1285 = extract<63:56>(v6664)
  t1286 = extract<55:48>(v6664)
  t1287 = extract<47:40>(v6664)
  t1288 = extract<39:32>(v6664)
  t1289 = extract<63:56>(v6557)
  t1290 = extract<55:48>(v6557)
  t1291 = extract<47:40>(v6557)
  t1292 = extract<39:32>(v6557)
  t1293 = extract<31:24>(v6357)
  t1294 = extract<23:16>(v6357)
  t1295 = extract<15:8>(v6357)
  t1296 = (v6663 & v6357)
  t1297 = (v6690 + v6690)
  t1298 = extract<31:0>((v6664 + v6557))
  t1299 = extract<31:24>((v6664 + v6557))
  t1300 = extract<23:16>((v6664 + v6557))
  t1301 = extract<15:8>((v6664 + v6557))
  t1302 = extract<7:0>((v6664 + v6557))
  t1303 = (v6707 - v6698)
  t1304 = extract<63:56>(v6720)
  t1305 = extract<55:48>(v6720)
  t1306 = extract<47:40>(v6720)
  t1307 = extract<39:32>(v6720)
  t1308 = extract<31:24>(v6719)
  t1309 = extract<23:16>(v6719)
  t1310 = extract<15:8>(v6719)
  t1311 = (v6663 & 0x7ffff)
  t1312 = (v6707 & 0x7ffff)
  t1313 = (v6663 >> 0x13)
  t1314 = (v6755 - v6745)
  t1315 = (v6719 & 0x7ffff)
  t1316 = (v6755 - v6793)
  t1317 = (extract<31:0>(v6809) << 0x13)
  t1318 = (v6817 | v6793)
  t1319 = extract<31:24>(v6825)
  t1320 = extract<23:16>(v6825)
  t1321 = extract<15:8>(v6825)
  t1322 = extract<7:0>(v6825)
  t1323 = extract<63:56>(v6917)
  t1324 = extract<55:48>(v6917)
  t1325 = extract<47:40>(v6917)
  t1326 = extract<39:32>(v6917)
  t1327 = (v6825 & 0x7ffff)
  t1328 = extract<31:24>(v6934)
  t1329 = extract<23:16>(v6934)
  t1330 = extract<15:8>(v6934)
  t1331 = extract<7:0>(v6934)
  t1332 = extract<31:0>((0x1 + v6917))
  t1333 = (v6949 & 0x7ffff)
  t1334 = (v6825 >> 0x13)
  t1335 = extract<31:24>(v6962)
  t1336 = extract<23:16>(v6962)
  t1337 = extract<15:8>(v6962)
  t1338 = extract<7:0>(v6962)
  t1339 = (v6952 - v6934)
  t1340 = (extract<31:0>(v6985) << 0x13)
  t1341 = (v6993 | v6952)
  t1342 = extract<63:56>(v7002)
  t1343 = extract<55:48>(v7002)
  t1344 = extract<47:40>(v7002)
  t1345 = extract<39:32>(v7002)
  t1346 = extract<31:24>(v7001)
  t1347 = extract<23:16>(v7001)
  t1348 = extract<15:8>(v7001)
  t1349 = ((v7037 == 0) ? 0x1 : 0x0)
  t1350 = zext<?>(v7050)
  t1351 = extract<63:56>(v7095)
  t1352 = extract<55:48>(v7095)
  t1353 = extract<47:40>(v7095)
  t1354 = extract<39:32>(v7095)
  t1355 = extract<31:24>(v7095)
  t1356 = extract<23:16>(v7095)
  t1357 = extract<15:8>(v7095)
  t1358 = extract<63:56>(v7194)
  t1359 = extract<55:48>(v7194)
  t1360 = extract<47:40>(v7194)
  t1361 = extract<39:32>(v7194)
  t1362 = extract<31:24>(v7194)
  t1363 = extract<23:16>(v7194)
  t1364 = extract<15:8>(v7194)
  t1365 = extract<63:56>(v7285)
  t1366 = extract<55:48>(v7285)
  t1367 = extract<47:40>(v7285)
  t1368 = extract<39:32>(v7285)
  t1369 = extract<31:24>(v7285)
  t1370 = extract<23:16>(v7285)
  t1371 = extract<15:8>(v7285)
  t1372 = extract<63:56>(v7300)
  t1373 = extract<55:48>(v7300)
  t1374 = extract<47:40>(v7300)
  t1375 = extract<39:32>(v7300)
  t1376 = extract<31:24>(v7300)
  t1377 = extract<23:16>(v7300)
  t1378 = extract<15:8>(v7300)
  t1379 = extract<63:56>(v7319)
  t1380 = extract<55:48>(v7319)
  t1381 = extract<47:40>(v7319)
  t1382 = extract<39:32>(v7319)
  t1383 = extract<31:24>(v7319)
  t1384 = extract<23:16>(v7319)
  t1385 = extract<15:8>(v7319)
  t1386 = extract<63:56>(v7334)
  t1387 = extract<55:48>(v7334)
  t1388 = extract<47:40>(v7334)
  t1389 = extract<39:32>(v7334)
  t1390 = extract<31:24>(v7334)
  t1391 = extract<23:16>(v7334)
  t1392 = extract<15:8>(v7334)
  t1393 = extract<7:0>(v7001)
  t1394 = extract<63:56>(v7963)
  t1395 = extract<55:48>(v7963)
  t1396 = extract<47:40>(v7963)
  t1397 = extract<39:32>(v7963)
  t1398 = extract<31:24>(v7963)
  t1399 = extract<23:16>(v7963)
  t1400 = extract<15:8>(v7963)
  t1401 = (0x1 & v3288)
  t1402 = (v8313 & 0x1)
  t1403 = extract<63:56>(v8362)
  t1404 = extract<55:48>(v8362)
  t1405 = extract<47:40>(v8362)
  t1406 = extract<39:32>(v8362)
  t1407 = extract<31:24>(v8361)
  t1408 = extract<23:16>(v8361)
  t1409 = extract<15:8>(v8361)
  t1410 = extract<63:56>(v8421)
  t1411 = extract<55:48>(v8421)
  t1412 = extract<47:40>(v8421)
  t1413 = extract<39:32>(v8421)
  t1414 = extract<31:24>(v8421)
  t1415 = extract<23:16>(v8421)
  t1416 = extract<15:8>(v8421)
  t1417 = (extract<31:0>(v8972) & extract<31:0>(v8930))
  t1418 = extract<63:56>(v8975)
  t1419 = extract<55:48>(v8975)
  t1420 = extract<47:40>(v8975)
  t1421 = extract<39:32>(v8975)
  t1422 = extract<31:24>(v8974)
  t1423 = extract<23:16>(v8974)
  t1424 = extract<15:8>(v8974)
  t1425 = extract<63:56>(v9004)
  t1426 = extract<55:48>(v9004)
  t1427 = extract<47:40>(v9004)
  t1428 = extract<39:32>(v9004)
  t1429 = extract<31:24>(v9004)
  t1430 = extract<23:16>(v9004)
  t1431 = extract<15:8>(v9004)
  t1432 = extract<63:56>(v9139)
  t1433 = extract<55:48>(v9139)
  t1434 = extract<47:40>(v9139)
  t1435 = extract<39:32>(v9139)
  t1436 = extract<31:24>(v9139)
  t1437 = extract<23:16>(v9139)
  t1438 = extract<15:8>(v9139)
  t1439 = extract<63:56>(v9233)
  t1440 = extract<55:48>(v9233)
  t1441 = extract<47:40>(v9233)
  t1442 = extract<39:32>(v9233)
  t1443 = extract<31:24>(v9233)
  t1444 = extract<23:16>(v9233)
  t1445 = extract<15:8>(v9233)
  t1446 = extract<63:56>(v9270)
  t1447 = extract<55:48>(v9270)
  t1448 = extract<47:40>(v9270)
  t1449 = extract<39:32>(v9270)
  t1450 = extract<31:24>(v9270)
  t1451 = extract<23:16>(v9270)
  t1452 = extract<15:8>(v9270)
  t1453 = extract<63:56>(v9418)
  t1454 = extract<55:48>(v9418)
  t1455 = extract<47:40>(v9418)
  t1456 = extract<39:32>(v9418)
  t1457 = extract<31:24>(v9418)
  t1458 = extract<23:16>(v9418)
  t1459 = extract<15:8>(v9418)
  t1460 = extract<63:56>(v9435)
  t1461 = extract<55:48>(v9435)
  t1462 = extract<47:40>(v9435)
  t1463 = extract<39:32>(v9435)
  t1464 = extract<31:24>(v9435)
  t1465 = extract<23:16>(v9435)
  t1466 = extract<15:8>(v9435)
  t1467 = extract<63:56>(v9680)
  t1468 = extract<55:48>(v9680)
  t1469 = extract<47:40>(v9680)
  t1470 = extract<39:32>(v9680)
  t1471 = extract<31:24>(v9680)
  t1472 = extract<23:16>(v9680)
  t1473 = extract<15:8>(v9680)
  t1474 = extract<63:56>(v9871)
  t1475 = extract<55:48>(v9871)
  t1476 = extract<47:40>(v9871)
  t1477 = extract<39:32>(v9871)
  t1478 = extract<31:24>(v9871)
  t1479 = extract<23:16>(v9871)
  t1480 = extract<15:8>(v9871)
  t1481 = (extract<31:0>(v9890) ^ extract<31:0>(v9367))
  t1482 = (v9892 ^ 0xa64ecf7c)
  t1483 = (v6825 + v9916)
  t1484 = (v9926 + 0x33fa8e17)
  t1485 = (v9916 + 0x33fa8e17)
  t1486 = (v9935 & 0x7ffff)
  t1487 = (v9946 >> 0x13)
  t1488 = (v9957 - v6934)
  t1489 = (extract<31:0>(v9981) << 0x13)
  t1490 = (v9989 | v9957)
  t1491 = extract<63:56>(v10229)
  t1492 = extract<55:48>(v10229)
  t1493 = extract<47:40>(v10229)
  t1494 = extract<39:32>(v10229)
  t1495 = extract<31:24>(v10229)
  t1496 = extract<23:16>(v10229)
  t1497 = extract<15:8>(v10229)
  t1498 = (v6343 & v6357)
  t1499 = (v10254 + v10254)
  t1500 = extract<31:0>((v10248 + v10252))
  t1501 = (v10271 - v10262)
  t1502 = (v6343 & 0x7fffffff)
  t1503 = (v10271 & 0x7fffffff)
  t1504 = (v10276 & 0x7fffffff)
  t1505 = (v6343 >> 0x1f)
  t1506 = (v10297 - v10289)
  t1507 = (v10313 + zext<?>(v10323))
  t1508 = (v10297 - v10305)
  t1509 = (v10331 - zext<?>(v10342))
  t1510 = (v10313 - v10331)
  t1511 = (v10331 - v10350)
  t1512 = ((((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0) - zext<?>(v10387))
  t1513 = zext<?>(v10401)
  t1514 = extract<31:0>(v10428)
  t1515 = (v10430 ^ 0x15fc515f)
  t1516 = (v10433 + 0x48103f)
  t1517 = extract<31:0>(v10459)
  t1518 = extract<63:56>(v10421)
  t1519 = extract<55:48>(v10421)
  t1520 = extract<47:40>(v10421)
  t1521 = extract<39:32>(v10421)
  t1522 = extract<31:24>(v10421)
  t1523 = extract<23:16>(v10421)
  t1524 = extract<15:8>(v10421)
  t1525 = extract<63:56>(v10501)
  t1526 = extract<55:48>(v10501)
  t1527 = extract<47:40>(v10501)
  t1528 = extract<39:32>(v10501)
  t1529 = extract<31:24>(v10501)
  t1530 = extract<23:16>(v10501)
  t1531 = extract<15:8>(v10501)
  t1532 = extract<63:56>(v10518)
  t1533 = extract<55:48>(v10518)
  t1534 = extract<47:40>(v10518)
  t1535 = extract<39:32>(v10518)
  t1536 = extract<31:24>(v10518)
  t1537 = extract<23:16>(v10518)
  t1538 = extract<15:8>(v10518)
  t1539 = (v9892 >> 0x5)
  t1540 = ((extract<7:0>(v10428) ^ 0x9) & 0x1f)
  t1541 = extract<31:0>(v10457)
  t1542 = extract<31:0>((v10697 + v10705))
  t1543 = extract<31:0>((v10708 + v10459))
  t1544 = (v9892 ^ 0xe9607b8e)
  t1545 = extract<63:56>(v10737)
  t1546 = extract<55:48>(v10737)
  t1547 = extract<47:40>(v10737)
  t1548 = extract<39:32>(v10737)
  t1549 = extract<31:24>(v10736)
  t1550 = extract<23:16>(v10736)
  t1551 = extract<15:8>(v10736)
  t1552 = extract<31:0>((0x2f4e5840 + v10737))
  t1553 = extract<31:24>((0x2f4e5840 + v10737))
  t1554 = extract<23:16>((0x2f4e5840 + v10737))
  t1555 = extract<15:8>((0x2f4e5840 + v10737))
  t1556 = (v10755 & 0x7ffff)
  t1557 = extract<31:24>(v10767)
  t1558 = extract<23:16>(v10767)
  t1559 = extract<15:8>(v10767)
  t1560 = extract<63:56>(v10666)
  t1561 = extract<55:48>(v10666)
  t1562 = extract<47:40>(v10666)
  t1563 = extract<39:32>(v10666)
  t1564 = extract<31:24>(v10666)
  t1565 = extract<23:16>(v10666)
  t1566 = extract<15:8>(v10666)
  t1567 = extract<31:0>(v10666)
  t1568 = (v10793 & 0x3fff8000)
  t1569 = extract<31:24>(v10798)
  t1570 = extract<23:16>(v10798)
  t1571 = extract<15:8>(v10798)
  t1572 = extract<7:0>(v10798)
  t1573 = (v10813 & 0x7fff)
  t1574 = extract<31:24>(v10818)
  t1575 = extract<23:16>(v10818)
  t1576 = extract<15:8>(v10818)
  t1577 = extract<7:0>(v10818)
  t1578 = (v9892 ^ 0x60c5cac1)
  t1579 = extract<63:56>(v10834)
  t1580 = extract<55:48>(v10834)
  t1581 = extract<47:40>(v10834)
  t1582 = extract<39:32>(v10834)
  t1583 = extract<31:24>(v10833)
  t1584 = extract<23:16>(v10833)
  t1585 = extract<15:8>(v10833)
  t1586 = extract<31:0>((0x6dda29e4 + v10834))
  t1587 = (v10852 & 0x7ffff)
  t1588 = extract<31:0>(v10679)
  t1589 = (v10865 & 0x3fff8000)
  t1590 = (v10878 & 0x7fff)
  t1591 = ((extract<7:0>((v10697 + v10705)) & 0x1f) - extract<7:0>(v4705))
  t1592 = extract<31:0>(v10918)
  t1593 = ((extract<7:0>((v10708 + v10459)) & 0x1f) - ((extract<7:0>(v10428) ^ 0x9) & 0x1f))
  t1594 = ((extract<7:0>((v10708 + v10459)) & 0x1f) - ((extract<7:0>((v10708 + v10459)) - (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9))) & 0x1f))
  t1595 = extract<31:0>(v10989)
  t1596 = (v10991 >> (zext<32>((((((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) + (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10938)) - ((((((extract<7:0>(v10457) ^ 0x1e) + 0x86) >> 0x5) + zext<?>(v10912)) | (extract<7:0>(v10552) ^ 0x4)) + zext<?>(v10961))) << 0x5) | ((extract<7:0>((v10708 + v10459)) - (extract<7:0>((v10697 + v10705)) | (extract<7:0>(v10428) ^ 0x9))) & 0x1f))) & 0x1f))
  t1597 = (v10994 & extract<31:0>(v10989))
  t1598 = (v11004 + v11004)
  t1599 = extract<31:0>((v10995 + v10989))
  t1600 = (v11021 - v11012)
  t1601 = (v10994 >> 0x12)
  t1602 = (v11037 & v4895)
  t1603 = (v11021 & 0x7ffff)
  t1604 = (v10994 >> 0x13)
  t1605 = (v11026 & 0x7ffff)
  t1606 = (v11055 - v11071)
  t1607 = (v11055 - v4827)
  t1608 = (extract<31:0>(v11105) - extract<31:0>(v11089))
  t1609 = (v11113 << 0x13)
  t1610 = (v11124 | v11071)
  t1611 = (v11132 & 0x3fff8000)
  t1612 = (v11132 & 0x7fff)
  t1613 = (extract<31:0>(v11158) * v11150)
  t1614 = (v11150 * v10881)
  t1615 = (v11142 >> 0xf)
  t1616 = (v10868 >> 0xf)
  t1617 = (v11150 * v11185)
  t1618 = (v11185 * v11177)
  t1619 = (v11177 * v10881)
  t1620 = (v11203 << 0xf)
  t1621 = (v11193 << 0xf)
  t1622 = (v11220 + v11172)
  t1623 = (v11228 + v11210)
  t1624 = (v11113 >> 0xb)
  t1625 = (v11248 & 0x3)
  t1626 = (v11256 * v10881)
  t1627 = (v11165 + v11264)
  t1628 = (v11198 + v11269)
  t1629 = (v11193 >> 0xf)
  t1630 = (v11287 + v11278)
  t1631 = (v11203 >> 0xf)
  t1632 = (v11304 + v11295)
  t1633 = extract<31:0>(v11332)
  t1634 = (v11228 & 0x3fffffff)
  t1635 = (v10833 + v11239)
  t1636 = (v11364 + 0x6dda29e4)
  t1637 = (v11239 & 0x3fffffff)
  t1638 = (v11373 & 0x7ffff)
  t1639 = (v10852 >> 0x13)
  t1640 = (v11384 >> 0x13)
  t1641 = (v11172 - v11354)
  t1642 = (extract<31:0>(v11445) + v11312)
  t1643 = (v11354 - v11384)
  t1644 = (extract<31:0>(v11471) + v11447)
  t1645 = (v11473 << 0xb)
  t1646 = extract<31:24>(v11394)
  t1647 = extract<23:16>(v11394)
  t1648 = extract<15:8>(v11394)
  t1649 = (v11394 - v10857)
  t1650 = (extract<31:0>(v11505) + v11482)
  t1651 = extract<63:56>(v11514)
  t1652 = extract<55:48>(v11514)
  t1653 = extract<47:40>(v11514)
  t1654 = extract<39:32>(v11514)
  t1655 = extract<31:24>(v11513)
  t1656 = extract<23:16>(v11513)
  t1657 = extract<15:8>(v11513)
  t1658 = (v11513 << 0x13)
  t1659 = (v11535 | v11394)
  t1660 = (v11543 >> (zext<32>((((extract<7:0>(v11332) ^ 0x6a) + 0xc5) + 0x47)) & 0x1f))
  t1661 = extract<31:0>((v11552 + v11374))
  t1662 = (v11373 & v11551)
  t1663 = (v11562 + v11562)
  t1664 = (0x66459bfd << (zext<32>((extract<7:0>(v11332) ^ 0xef)) & 0x1f))
  t1665 = extract<31:24>((v11552 + v11374))
  t1666 = extract<23:16>((v11552 + v11374))
  t1667 = extract<15:8>((v11552 + v11374))
  t1668 = (v11559 - v11570)
  t1669 = (v11623 & 0x3fe00)
  t1670 = (0x3fe00 & v11606)
  t1671 = (v11606 & 0x1ff)
  t1672 = (v11623 & 0x1ff)
  t1673 = extract<63:56>(v11656)
  t1674 = extract<55:48>(v11656)
  t1675 = extract<47:40>(v11656)
  t1676 = extract<39:32>(v11656)
  t1677 = extract<31:24>(v11606)
  t1678 = extract<23:16>(v11606)
  t1679 = extract<15:8>(v11606)
  t1680 = (v11606 >> 0x12)
  t1681 = (v11695 & 0x1ff)
  t1682 = (v11705 * v11672)
  t1683 = extract<31:24>(v11713)
  t1684 = extract<23:16>(v11713)
  t1685 = extract<15:8>(v11713)
  t1686 = extract<7:0>(v11713)
  t1687 = extract<31:24>(v11660)
  t1688 = extract<23:16>(v11660)
  t1689 = extract<15:8>(v11660)
  t1690 = (v11672 * v11660)
  t1691 = (v11638 >> 0x9)
  t1692 = (v11739 * v11660)
  t1693 = (v11749 << 0x9)
  t1694 = (v11646 >> 0x9)
  t1695 = (v11672 * v11764)
  t1696 = (v11772 << 0x9)
  t1697 = (v11781 + v11734)
  t1698 = (v11789 + v11756)
  t1699 = (v11789 & 0x3ffff)
  t1700 = extract<31:24>(v11811)
  t1701 = extract<23:16>(v11811)
  t1702 = extract<15:8>(v11811)
  t1703 = extract<7:0>(v11811)
  t1704 = (0x3ffff & v11800)
  t1705 = extract<31:24>(v11826)
  t1706 = extract<23:16>(v11826)
  t1707 = extract<15:8>(v11826)
  t1708 = (v11800 & v11623)
  t1709 = (v11843 + v11843)
  t1710 = extract<31:24>(v11623)
  t1711 = extract<23:16>(v11623)
  t1712 = extract<15:8>(v11623)
  t1713 = extract<7:0>(v11623)
  t1714 = (v11623 - v11851)
  t1715 = (v11695 * v11739)
  t1716 = (v11559 & 0x7ffff)
  t1717 = (v11623 & 0x7ffff)
  t1718 = (v11739 * v11764)
  t1719 = (v11772 >> 0x9)
  t1720 = extract<31:24>(v11910)
  t1721 = extract<23:16>(v11910)
  t1722 = extract<15:8>(v11910)
  t1723 = (v11606 >> 0x1b)
  t1724 = (v11927 * v11623)
  t1725 = (v11749 >> 0x9)
  t1726 = (v11734 - v11811)
  t1727 = extract<31:0>(v11963)
  t1728 = (v11394 >> 0x12)
  t1729 = extract<31:0>((v11977 + (v11984 * 0x2)))
  t1730 = (v11551 >> 0x12)
  t1731 = (v11991 & v11986)
  t1732 = (v11897 >> 0x12)
  t1733 = (v11551 >> 0x13)
  t1734 = (v11887 - v11897)
  t1735 = (v11887 - v11394)
  t1736 = (extract<31:0>(v12049) - extract<31:0>(v12033))
  t1737 = extract<31:0>((v12010 + (v12058 * 0x2)))
  t1738 = (0x1ff & v12066)
  t1739 = (v12071 * v11660)
  t1740 = (v12066 & 0x3fff)
  t1741 = (v12088 >> 0x9)
  t1742 = (v12098 * v11606)
  t1743 = (v12088 * v11764)
  t1744 = (v11878 + v11935)
  t1745 = (v12116 + v12111)
  t1746 = (v12125 + v12106)
  t1747 = (v11905 + v11713)
  t1748 = (v12143 + v11910)
  t1749 = (v12152 + v11940)
  t1750 = (v12134 << 0x9)
  t1751 = (v11826 - v11811)
  t1752 = ((v12161 + extract<31:0>(v11963)) + zext<?>(v12182))
  t1753 = (v12188 + v12079)
  t1754 = (v12197 + v12170)
  t1755 = (v12206 << 0x12)
  t1756 = (v12217 | v11826)
  t1757 = (v12206 & v12066)
  t1758 = (v11869 + v12225)
  t1759 = (v12225 + v11623)
  t1760 = (v12225 & 0x7ffff)
  t1761 = (v12243 & 0x7ffff)
  t1762 = (v12206 >> 0x1)
  t1763 = (v12254 & 0x7ffff)
  t1764 = (v12308 - v12275)
  t1765 = (v12308 - v12265)
  t1766 = (extract<31:0>(v12342) - extract<31:0>(v12326))
  t1767 = (v12350 << 0x13)
  t1768 = (v12361 | v12275)
  t1769 = (v12369 >> (zext<32>(((extract<7:0>(v12283) ^ 0xb0) + 0xf5)) & 0x1f))
  t1770 = extract<31:0>((v12378 + v12244))
  t1771 = (v12243 & v12377)
  t1772 = (v12388 + v12388)
  t1773 = (v12385 - v12396)
  t1774 = (v12275 >> 0x12)
  t1775 = extract<31:0>((v12419 + (v12351 * 0x2)))
  t1776 = (v12377 >> 0x12)
  t1777 = (v12431 & v12426)
  t1778 = (v12385 & 0x7ffff)
  t1779 = (v12377 >> 0x13)
  t1780 = (v12407 & 0x7ffff)
  t1781 = (v12447 - v12463)
  t1782 = (v12447 - v12275)
  t1783 = (extract<31:0>(v12495) - extract<31:0>(v12479))
  t1784 = (v12503 << 0x13)
  t1785 = (v12514 | v12463)
  t1786 = (0x3fff8000 & v12522)
  t1787 = (v12522 & 0x7fff)
  t1788 = (extract<31:0>(v12552) * v12542)
  t1789 = (v12542 * v10818)
  t1790 = (v12532 >> 0xf)
  t1791 = (v10798 >> 0xf)
  t1792 = (v12542 * v12585)
  t1793 = (v12585 * v12575)
  t1794 = (v12575 * v10818)
  t1795 = (v12603 << 0xf)
  t1796 = (v12593 << 0xf)
  t1797 = (v12620 + v12570)
  t1798 = (v12628 + v12610)
  t1799 = (v12628 & 0x3fffffff)
  t1800 = (0x3fffffff & v12639)
  t1801 = (v12639 + v10736)
  t1802 = (v12670 + 0x2f4e5840)
  t1803 = (v12679 & 0x7ffff)
  t1804 = (v12503 >> 0xb)
  t1805 = (v12696 & 0x3)
  t1806 = (v12704 * v10818)
  t1807 = (v10755 >> 0x13)
  t1808 = (v12658 >> 0x13)
  t1809 = (v12603 >> 0xf)
  t1810 = (v12593 >> 0xf)
  t1811 = (v12570 - v12650)
  t1812 = (v12650 - v12658)
  t1813 = (v12712 + v12559)
  t1814 = (v12787 + v12598)
  t1815 = (v12796 + v12737)
  t1816 = (v12805 + v12745)
  t1817 = (v12814 + extract<31:0>(v12768))
  t1818 = (v12823 + extract<31:0>(v12785))
  t1819 = (v12832 << 0xb)
  t1820 = (v12688 - v10767)
  t1821 = (extract<31:0>(v12857) + v12841)
  t1822 = (v12865 << 0x13)
  t1823 = (v12874 | v12688)
  t1824 = (v12882 >> (zext<32>((((extract<7:0>(v10552) ^ 0x4) - ((extract<7:0>(v10552) ^ 0x4) + zext<?>(v10608))) << 0x5)) & 0x1f))
  t1825 = (v12892 & v6357)
  t1826 = (v12904 + v12904)
  t1827 = extract<31:0>((v12893 + v12902))
  t1828 = (v12921 - v12912)
  t1829 = (v12921 & 0x7fffffff)
  t1830 = (v12928 & 0x7fffffff)
  t1831 = (v12892 >> 0x1f)
  t1832 = (v6357 - v12939)
  t1833 = (v12957 + extract<31:0>(v12980))
  t1834 = (v12939 - v12947)
  t1835 = (v12982 - zext<?>(v12993))
  t1836 = (v12982 - v13001)
  t1837 = (((((~(v12974) & ~(v12978)) == 1) ? 0x1 : 0x0) & ((v13031 == 1) ? 0x1 : 0x0)) - zext<?>(v13044))
  t1838 = zext<?>(v13064)
  t1839 = (v6663 & 0x7fffffff)
  t1840 = (v6707 & 0x7fffffff)
  t1841 = (v6719 & 0x7fffffff)
  t1842 = (v6663 >> 0x1f)
  t1843 = (v13351 - v13341)
  t1844 = (v13369 + zext<?>(v13379))
  t1845 = (v13351 - v13361)
  t1846 = (v13389 - zext<?>(v13400))
  t1847 = (v13369 - v13389)
  t1848 = (v13389 - v13408)
  t1849 = extract<63:56>(v13470)
  t1850 = extract<55:48>(v13470)
  t1851 = extract<47:40>(v13470)
  t1852 = extract<39:32>(v13470)
  t1853 = extract<31:24>(v13470)
  t1854 = extract<23:16>(v13470)
  t1855 = extract<15:8>(v13470)
  t1856 = extract<63:56>(v13483)
  t1857 = extract<55:48>(v13483)
  t1858 = extract<47:40>(v13483)
  t1859 = extract<39:32>(v13483)
  t1860 = extract<31:24>(v13483)
  t1861 = extract<23:16>(v13483)
  t1862 = extract<15:8>(v13483)
  t1863 = extract<63:56>(v13496)
  t1864 = extract<55:48>(v13496)
  t1865 = extract<47:40>(v13496)
  t1866 = extract<39:32>(v13496)
  t1867 = extract<31:24>(v13496)
  t1868 = extract<23:16>(v13496)
  t1869 = extract<15:8>(v13496)
  t1870 = extract<63:56>(v13509)
  t1871 = extract<55:48>(v13509)
  t1872 = extract<47:40>(v13509)
  t1873 = extract<39:32>(v13509)
  t1874 = extract<31:24>(v13509)
  t1875 = extract<23:16>(v13509)
  t1876 = extract<15:8>(v13509)
  t1877 = extract<63:56>(v13522)
  t1878 = extract<55:48>(v13522)
  t1879 = extract<47:40>(v13522)
  t1880 = extract<39:32>(v13522)
  t1881 = extract<31:24>(v13522)
  t1882 = extract<23:16>(v13522)
  t1883 = extract<15:8>(v13522)
  t1884 = extract<63:56>(v13329)
  t1885 = extract<55:48>(v13329)
  t1886 = extract<47:40>(v13329)
  t1887 = extract<39:32>(v13329)
  t1888 = extract<31:24>(v13329)
  t1889 = extract<23:16>(v13329)
  t1890 = extract<15:8>(v13329)
  t1891 = extract<63:56>(v13546)
  t1892 = extract<55:48>(v13546)
  t1893 = extract<47:40>(v13546)
  t1894 = extract<39:32>(v13546)
  t1895 = extract<31:24>(v13546)
  t1896 = extract<23:16>(v13546)
  t1897 = extract<15:8>(v13546)
  t1898 = ((((~(v13437) & ~(v13441)) == 1) ? 0x1 : 0x0) - zext<?>(v13462))
  t1899 = zext<?>(v13574)
  t1900 = extract<63:56>(v13808)
  t1901 = extract<55:48>(v13808)
  t1902 = extract<47:40>(v13808)
  t1903 = extract<39:32>(v13808)
  t1904 = extract<31:24>(v13808)
  t1905 = extract<23:16>(v13808)
  t1906 = extract<15:8>(v13808)
  t1907 = extract<63:56>(v14049)
  t1908 = extract<55:48>(v14049)
  t1909 = extract<47:40>(v14049)
  t1910 = extract<39:32>(v14049)
  t1911 = extract<31:24>(v14049)
  t1912 = extract<23:16>(v14049)
  t1913 = extract<15:8>(v14049)
  t1914 = extract<63:56>(v14091)
  t1915 = extract<55:48>(v14091)
  t1916 = extract<47:40>(v14091)
  t1917 = extract<39:32>(v14091)
  t1918 = extract<31:24>(v14091)
  t1919 = extract<23:16>(v14091)
  t1920 = extract<15:8>(v14091)
  t1921 = extract<7:0>(v14360)
  t1922 = (0x2 * extract<7:0>(v14360))
  t1923 = (0x3 * extract<7:0>(v14360))
  t1924 = (0x4 * extract<7:0>(v14360))
  t1925 = (0x5 * extract<7:0>(v14360))
  t1926 = (0x6 * extract<7:0>(v14360))
  t1927 = (0x7 * extract<7:0>(v14360))
  t1928 = (0x8 * extract<7:0>(v14360))
  t1929 = (0x9 * extract<7:0>(v14360))
  t1930 = (0xa * extract<7:0>(v14360))
  t1931 = (0xb * extract<7:0>(v14360))
  t1932 = (0xc * extract<7:0>(v14360))
  t1933 = (0xd * extract<7:0>(v14360))
  t1934 = (0xe * extract<7:0>(v14360))
  t1935 = (0xf * extract<7:0>(v14360))
  t1936 = (0x10 * extract<7:0>(v14360))
  t1937 = (0x11 * extract<7:0>(v14360))
  t1938 = (0x12 * extract<7:0>(v14360))
  t1939 = (0x13 * extract<7:0>(v14360))
  t1940 = (0x14 * extract<7:0>(v14360))
  t1941 = (0x15 * extract<7:0>(v14360))
  t1942 = (0x16 * extract<7:0>(v14360))
  t1943 = (0x17 * extract<7:0>(v14360))
  t1944 = (0x18 * extract<7:0>(v14360))
  t1945 = (0x19 * extract<7:0>(v14360))
  t1946 = (0x1a * extract<7:0>(v14360))
  t1947 = (0x1b * extract<7:0>(v14360))
  t1948 = (0x1c * extract<7:0>(v14360))
  t1949 = (0x1d * extract<7:0>(v14360))
  t1950 = (0x1e * extract<7:0>(v14360))
  t1951 = (0x1f * extract<7:0>(v14360))
  t1952 = (0x20 * extract<7:0>(v14360))
  t1953 = (0x21 * extract<7:0>(v14360))
  t1954 = (0x22 * extract<7:0>(v14360))
  t1955 = (0x23 * extract<7:0>(v14360))
  t1956 = (0x24 * extract<7:0>(v14360))
  t1957 = (0x25 * extract<7:0>(v14360))
  t1958 = (0x26 * extract<7:0>(v14360))
  t1959 = (0x27 * extract<7:0>(v14360))
  t1960 = (0x28 * extract<7:0>(v14360))
  t1961 = (0x29 * extract<7:0>(v14360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e97642: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140073989: mov rbp, rsp
    rbp = v2770;

    // 0x140073993: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14007399f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1400739c7: mov r13, rsi
    r13 = v2833;

    // 0x1400739d4: imul rax, rdx
    rax = t1;

    // 0x1400739e2: mov rsi, rax
    rsi = v2839;

    // 0x1400739e5: mov rdi, rax
    rdi = v2839;

    // 0x1400739e8: xor rsi, rdx
    rsi = t2;

    // 0x1400739eb: imul rsi, rdx
    rsi = t3;

    // 0x1400739ef: mov rcx, rsi
    rcx = v2856;

    // 0x1400739f2: shr rcx, 0x3c
    rcx = t4;

    // 0x1400739f6: mov rax, rsi
    rax = v2856;

    // 0x1400739f9: shr rax, 0x20
    rax = t5;

    // 0x1400739fd: shr rax, cl
    rax = t6;

    // 0x140073a00: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x140073a13: xor rax, rsi
    rax = t7;

    // 0x140073a16: imul rax, rdx
    rax = t8;

    // 0x140073a24: mov rsi, rdi
    rsi = v2847;

    // 0x140073a27: xor rsi, rdx
    rsi = t9;

    // 0x140073a2a: imul rsi, rdx
    rsi = t10;

    // 0x140073a2e: mov rcx, rsi
    rcx = v2922;

    // 0x140073a31: shr rcx, 0x3c
    rcx = t11;

    // 0x140073a35: mov r9, rsi
    r9 = v2922;

    // 0x140073a38: shr r9, 0x20
    r9 = t12;

    // 0x140073a3c: shr r9, cl
    r9 = t13;

    // 0x140073a3f: sub r11, rbx
    r11 = t14;

    // 0x140073a46: xor r9, rsi
    r9 = t15;

    // 0x140073a61: imul r9, rdx
    r9 = t16;

    // 0x140073a65: add rcx, r11
    rcx = t17;

    // 0x140073a68: imul rcx, r13
    rcx = v3013;

    // 0x140073a7d: add rcx, rbx
    rcx = t18;

    // 0x140073a80: add rcx, r10
    rcx = t19;

    // 0x140073a87: xor rax, r9
    rax = t20;

    // 0x140073a8a: mov r10, r9
    r10 = v3009;

    // 0x140073a99: xor rdx, rax
    rdx = t21;

    // 0x140073aa3: sete cl
    rcx = t22;

    // 0x140073aa6: mov r9, rcx
    r9 = v3101;

    // 0x140073ab3: mov rsi, rdi
    rsi = v2847;

    // 0x140073aba: xor rsi, rdx
    rsi = t23;

    // 0x140073abd: imul rsi, rdx
    rsi = t24;

    // 0x140073ac1: mov rcx, rsi
    rcx = v3127;

    // 0x140073ac4: shr rcx, 0x3c
    rcx = t25;

    // 0x140073ac8: mov rax, rsi
    rax = v3127;

    // 0x140073acb: shr rax, 0x20
    rax = t26;

    // 0x140073acf: shr rax, cl
    rax = t27;

    // 0x140073ad2: xor rax, rsi
    rax = t28;

    // 0x140073ad5: imul rax, rdx
    rax = t29;

    // 0x140073ad9: xor rax, r10
    rax = t30;

    // 0x140073aed: mov rsi, rdi
    rsi = v2847;

    // 0x140073af0: xor rsi, rdx
    rsi = t31;

    // 0x140073af3: imul rsi, rdx
    rsi = t32;

    // 0x140073af7: mov rcx, rsi
    rcx = v3196;

    // 0x140073afa: shr rcx, 0x3c
    rcx = t33;

    // 0x140073afe: mov rdi, rsi
    rdi = v3196;

    // 0x140073b01: shr rdi, 0x20
    rdi = t34;

    // 0x140073b05: shr rdi, cl
    rdi = t35;

    // 0x140073b12: xor rcx, rax
    rcx = t36;

    // 0x140073b15: xor rdi, rsi
    rdi = t37;

    // 0x140073b18: imul rdi, rdx
    rdi = t38;

    // 0x140073b1c: xor rdi, r10
    rdi = t39;

    // 0x140073b29: xor rdx, rdi
    rdx = t40;

    // 0x140073b2e: or rdx, rcx
    rdx = t41;

    // 0x140073b38: sete al
    rax = t42;

    // 0x140073b3b: and r9d, eax
    r9 = t43;

    // 0x140073b3e: mov r15, r9
    r15 = v3289;

    // 0x140073b45: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140073b57: mov rsi, rcx
    rsi = v3309;

    // 0x140073b5a: mov r9, rcx
    r9 = v3309;

    // 0x140073b5d: xor rsi, rax
    rsi = t44;

    // 0x140073b60: imul rsi, rax
    rsi = t45;

    // 0x140073b64: mov rcx, rsi
    rcx = v3324;

    // 0x140073b67: shr rcx, 0x3c
    rcx = t46;

    // 0x140073b6b: mov rdx, rsi
    rdx = v3324;

    // 0x140073b6e: shr rdx, 0x20
    rdx = t47;

    // 0x140073b72: shr rdx, cl
    rdx = t48;

    // 0x140073b75: xor rdx, rsi
    rdx = t49;

    // 0x140073b82: mov rdi, r9
    rdi = v3315;

    // 0x140073b85: xor rdi, rsi
    rdi = t50;

    // 0x140073b88: imul rdi, rsi
    rdi = t51;

    // 0x140073b8c: mov rcx, rdi
    rcx = v3371;

    // 0x140073b8f: shr rcx, 0x3c
    rcx = t52;

    // 0x140073b93: mov r10, rdi
    r10 = v3371;

    // 0x140073b96: shr r10, 0x20
    r10 = t53;

    // 0x140073b9a: shr r10, cl
    r10 = t54;

    // 0x140073b9d: imul rdx, rax
    rdx = t55;

    // 0x140073ba1: xor r10, rdi
    r10 = t56;

    // 0x140073ba4: imul r10, rsi
    r10 = t57;

    // 0x140073ba8: xor rdx, r10
    rdx = t58;

    // 0x140073bb7: xor rcx, rdx
    rcx = t59;

    // 0x140073bc1: setne al
    rax = t60;

    // 0x140073bce: mov rsi, r9
    rsi = v3315;

    // 0x140073bd8: xor rsi, rdx
    rsi = t61;

    // 0x140073bdb: imul rsi, rdx
    rsi = t62;

    // 0x140073bdf: mov rcx, rsi
    rcx = v3473;

    // 0x140073be2: shr rcx, 0x3c
    rcx = t63;

    // 0x140073be6: mov rdi, rsi
    rdi = v3473;

    // 0x140073be9: shr rdi, 0x20
    rdi = t64;

    // 0x140073bed: shr rdi, cl
    rdi = t65;

    // 0x140073bf0: xor rdi, rsi
    rdi = t66;

    // 0x140073bf3: imul rdi, rdx
    rdi = t67;

    // 0x140073bf7: xor rdi, r10
    rdi = t68;

    // 0x140073bfa: mov r11, r10
    r11 = v3411;

    // 0x140073c10: xor rcx, rdi
    rcx = t69;

    // 0x140073c1a: setne dl
    rdx = t70;

    // 0x140073c27: mov rdi, r9
    rdi = v3315;

    // 0x140073c2a: xor rdi, rsi
    rdi = t71;

    // 0x140073c2d: imul rdi, rsi
    rdi = t72;

    // 0x140073c31: mov rcx, rdi
    rcx = v3573;

    // 0x140073c34: shr rcx, 0x3c
    rcx = t73;

    // 0x140073c38: mov r10, rdi
    r10 = v3573;

    // 0x140073c3b: shr r10, 0x20
    r10 = t74;

    // 0x140073c3f: shr r10, cl
    r10 = t75;

    // 0x140073c42: xor r10, rdi
    r10 = t76;

    // 0x140073c45: imul r10, rsi
    r10 = t77;

    // 0x140073c49: xor r10, r11
    r10 = t78;

    // 0x140073c5d: sete dil
    rdi = t79;

    // 0x140073c65: setne sil
    rsi = t80;

    // 0x140073c69: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140073c7b: mov r10, rcx
    r10 = v3659;

    // 0x140073c7e: mov rbx, rcx
    rbx = v3659;

    // 0x140073c81: xor r10, rdi
    r10 = t81;

    // 0x140073c84: imul r10, rdi
    r10 = t82;

    // 0x140073c88: mov rcx, r10
    rcx = v3674;

    // 0x140073c8b: shr rcx, 0x3c
    rcx = t83;

    // 0x140073c8f: mov r9, r10
    r9 = v3674;

    // 0x140073c92: shr r9, 0x20
    r9 = t84;

    // 0x140073c96: shr r9, cl
    r9 = t85;

    // 0x140073c99: xor r9, r10
    r9 = t86;

    // 0x140073c9c: imul r9, rdi
    r9 = t87;

    // 0x140073caa: mov r11, rbx
    r11 = v3665;

    // 0x140073cad: xor r11, r10
    r11 = t88;

    // 0x140073cb0: imul r11, r10
    r11 = t89;

    // 0x140073cb4: mov rcx, r11
    rcx = v3725;

    // 0x140073cb7: shr rcx, 0x3c
    rcx = t90;

    // 0x140073cbb: mov rdi, r11
    rdi = v3725;

    // 0x140073cbe: shr rdi, 0x20
    rdi = t91;

    // 0x140073cc2: shr rdi, cl
    rdi = t92;

    // 0x140073cc5: xor rdi, r11
    rdi = t93;

    // 0x140073cc8: imul rdi, r10
    rdi = t94;

    // 0x140073ccc: xor rdi, r9
    rdi = t95;

    // 0x140073ccf: mov r14, r9
    r14 = v3710;

    // 0x140073cdc: mov r9, rbx
    r9 = v3665;

    // 0x140073ce6: mov r11, rbx
    r11 = v3665;

    // 0x140073ce9: xor r11, r10
    r11 = t96;

    // 0x140073cec: imul r11, r10
    r11 = t97;

    // 0x140073cf0: mov rcx, r11
    rcx = v3798;

    // 0x140073cf3: shr rcx, 0x3c
    rcx = t98;

    // 0x140073cf7: mov rbx, r11
    rbx = v3798;

    // 0x140073cfa: shr rbx, 0x20
    rbx = t99;

    // 0x140073cfe: shr rbx, cl
    rbx = t100;

    // 0x140073d0b: xor rcx, rdi
    rcx = t101;

    // 0x140073d0e: xor rbx, r11
    rbx = t102;

    // 0x140073d11: imul rbx, r10
    rbx = t103;

    // 0x140073d15: xor rbx, r14
    rbx = t104;

    // 0x140073d29: xor rdi, rbx
    rdi = t105;

    // 0x140073d2c: or rdi, rcx
    rdi = t106;

    // 0x140073d39: mov r11, r9
    r11 = v3776;

    // 0x140073d3c: xor r11, r10
    r11 = t107;

    // 0x140073d3f: imul r11, r10
    r11 = t108;

    // 0x140073d43: mov rcx, r11
    rcx = v3892;

    // 0x140073d46: shr rcx, 0x3c
    rcx = t109;

    // 0x140073d4a: mov rbx, r11
    rbx = v3892;

    // 0x140073d4d: shr rbx, 0x20
    rbx = t110;

    // 0x140073d51: shr rbx, cl
    rbx = t111;

    // 0x140073d54: xor rbx, r11
    rbx = t112;

    // 0x140073d57: imul rbx, r10
    rbx = t113;

    // 0x140073d5b: xor rbx, r14
    rbx = t114;

    // 0x140073d68: xor rcx, rbx
    rcx = t115;

    // 0x140073d72: mov r9, r8
    r9 = v2805;

    // 0x140073d7b: or rcx, rdi
    rcx = t116;

    // 0x140073d7e: sete r8b
    r8 = t117;

    // 0x140073d82: or rdx, rax
    rdx = t118;

    // 0x140073d85: or rsi, rdx
    rsi = t119;

    // 0x140073d88: and r8d, r13d
    r8 = t120;

    // 0x140073d9c: or r8, rax
    r8 = t121;

    // 0x140073da6: or rsi, r8
    rsi = t122;

    // 0x140073db3: imul rax, rsi
    rax = t123;

    // 0x140073dc1: add rcx, rax
    rcx = t124;

    // 0x140073dc4: imul rcx, qword ptr [r12 + 0x150]
    rcx = t125;

    // 0x140073dde: mov rax, r15
    rax = v3296;

    // 0x140073de1: imul rax, rcx
    rax = t126;

    // 0x140073de5: add rax, qword ptr [r12 + 0xc0]
    rax = t127;

    // 0x140073e01: mov r15, r9
    r15 = v3961;

    // 0x140073e0b: mov r9, qword ptr [rbp - 0x78]
    r9 = v2885;

    // 0x140073e0f: sub rax, r9
    rax = t128;

    // 0x140073e23: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140073e87: mov rdi, r12
    rdi = v2673;

    // 0x140073e91: mov r12, r10
    r12 = v4282;

    // 0x140073e94: xor r12, r14
    r12 = v4284;

    // 0x140073e9b: mov rcx, r12
    rcx = v4308;

    // 0x140073ea2: mov r11, r12
    r11 = v4308;

    // 0x140073ec0: mov r14, r10
    r14 = v4282;

    // 0x140073ec3: xor r14, rbx
    r14 = v4355;

    // 0x140073eca: mov rcx, r14
    rcx = v4366;

    // 0x140073ed1: mov r12, r14
    r12 = v4366;

    // 0x140073efc: mov r12, r10
    r12 = v4282;

    // 0x140073eff: xor r12, r14
    r12 = v4422;

    // 0x140073f06: mov rcx, r12
    rcx = v4433;

    // 0x140073f0d: mov r13, r12
    r13 = v4433;

    // 0x140073f38: xor r10, r12
    r10 = v4489;

    // 0x140073f3f: mov rcx, r10
    rcx = v4498;

    // 0x140073f46: mov r13, r10
    r13 = v4498;

    // 0x140073f8b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4130;

    // 0x140073f8f: add rcx, rax
    rcx = t129;

    // 0x140073f96: add rax, qword ptr [rbp - 0x20]
    rax = t130;

    // 0x140073f9a: sub rax, rcx
    rax = v4636;

    // 0x140073f9d: add r8, r9
    r8 = t131;

    // 0x140073fa0: add r8, rcx
    r8 = v4652;

    // 0x140073fa3: imul rax, qword ptr [rbp - 0x30]
    rax = v4644;

    // 0x140073fa8: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x140073fc0: imul rdx, rcx
    rdx = t132;

    // 0x140073fcb: mov esi, edx
    rsi = t133;

    // 0x140073fcd: shr esi, 0x1e
    rsi = t134;

    // 0x140073fe1: or cl, sil
    rcx = t135;

    // 0x140073fe4: add cl, 0x2e
    rcx = t136;

    // 0x140073fe7: mov esi, edx
    rsi = t137;

    // 0x140073fe9: shr esi, cl
    rsi = t138;

    // 0x140073feb: add r8, rax
    r8 = t139;

    // 0x140073ff5: mov ecx, esi
    rcx = t138;

    // 0x140073ff7: and ecx, edx
    rcx = t140;

    // 0x140073ff9: add ecx, ecx
    rcx = t141;

    // 0x140073ffb: lea eax, [rsi + rdx]
    rax = t142;

    // 0x140073ffe: mov ebx, eax
    rbx = t142;

    // 0x140074000: sub eax, ecx
    rax = t143;

    // 0x140074002: mov edi, edx
    rdi = t144;

    // 0x140074009: and edi, ecx
    rdi = t145;

    // 0x140074011: mov r10d, esi
    r10 = t138;

    // 0x140074014: and r10d, ecx
    r10 = t146;

    // 0x140074017: and ebx, ecx
    rbx = t147;

    // 0x14007401f: mov ecx, edx
    rcx = t148;

    // 0x140074021: shr ecx, 0x13
    rcx = t149;

    // 0x140074024: mov edi, ecx
    rdi = t149;

    // 0x140074029: mov ecx, esi
    rcx = t138;

    // 0x14007402b: shr ecx, 0x13
    rcx = t150;

    // 0x14007402e: mov r8d, edx
    r8 = t151;

    // 0x140074031: shr r8d, 0x12
    r8 = t152;

    // 0x140074039: shr esi, 0x12
    rsi = t153;

    // 0x14007403c: and esi, r8d
    rsi = t154;

    // 0x14007403f: and eax, r9d
    rax = t155;

    // 0x140074044: adc si, 0
    rsi = t156;

    // 0x14007404b: adc cx, di
    rcx = t157;

    // 0x14007404e: sub ecx, esi
    rcx = t158;

    // 0x140074050: mov esi, ecx
    rsi = t158;

    // 0x140074052: shl esi, 0x13
    rsi = t159;

    // 0x140074055: or esi, eax
    rsi = t160;

    // 0x14007405c: mov r14d, esi
    r14 = t160;

    // 0x14007405f: and r14d, eax
    r14 = t161;

    // 0x140074067: and esi, eax
    rsi = t162;

    // 0x140074069: shr r14d, 0xf
    r14 = t163;

    // 0x14007406d: imul r10d, r14d, 0xf5d
    r10 = t164;

    // 0x140074074: mov r12d, r10d
    r12 = t164;

    // 0x140074077: shl r12d, 0xf
    r12 = t165;

    // 0x14007407b: imul r8d, esi, 0xf5d
    r8 = t166;

    // 0x140074082: imul esi, esi, 0x76d8
    rsi = t167;

    // 0x140074088: mov edx, esi
    rdx = t167;

    // 0x14007408a: shl edx, 0xf
    rdx = t168;

    // 0x14007408d: add edx, r8d
    rdx = t169;

    // 0x140074090: mov r11d, edx
    r11 = t169;

    // 0x140074093: add edx, r12d
    rdx = t170;

    // 0x140074096: imul r14d, r14d, 0x76d8
    r14 = t171;

    // 0x14007409d: shr ecx, 0xb
    rcx = t172;

    // 0x1400740a0: and ecx, 3
    rcx = t173;

    // 0x1400740a3: imul ecx, ecx, 0xf5d
    rcx = t174;

    // 0x1400740a9: add ecx, r14d
    rcx = t175;

    // 0x1400740ac: shr esi, 0xf
    rsi = t176;

    // 0x1400740af: add esi, ecx
    rsi = t177;

    // 0x1400740b1: shr r10d, 0xf
    r10 = t178;

    // 0x1400740b5: add r10d, esi
    r10 = t179;

    // 0x1400740bd: and r11d, eax
    r11 = t180;

    // 0x1400740c0: mov ecx, edx
    rcx = t170;

    // 0x1400740c2: and ecx, eax
    rcx = t181;

    // 0x1400740c4: mov edi, edx
    rdi = t170;

    // 0x1400740cb: and edi, eax
    rdi = t182;

    // 0x1400740d3: lea r12d, [rdx + r13]
    r12 = t183;

    // 0x1400740d7: mov ebx, r12d
    rbx = t183;

    // 0x1400740da: and ebx, eax
    rbx = t184;

    // 0x1400740dc: mov r14d, ebx
    r14 = t184;

    // 0x1400740df: shr r14d, 0xc
    r14 = t185;

    // 0x1400740e3: mov esi, ecx
    rsi = t181;

    // 0x1400740e5: shr esi, 0x13
    rsi = t186;

    // 0x1400740ed: seta al
    rax = t187;

    // 0x1400740f0: add eax, r10d
    rax = t188;

    // 0x1400740f9: seta r8b
    r8 = t189;

    // 0x1400740fd: add r8d, eax
    r8 = t190;

    // 0x140074100: shl r8d, 0xb
    r8 = t191;

    // 0x140074106: adc si, 0
    rsi = t192;

    // 0x14007410a: add esi, r8d
    rsi = t193;

    // 0x140074112: lea ecx, [rsi + rax]
    rcx = t194;

    // 0x140074115: mov r11d, ecx
    r11 = t194;

    // 0x140074118: shl ecx, 7
    rcx = t195;

    // 0x14007411b: add edx, r14d
    rdx = t196;

    // 0x14007411e: or r14d, ecx
    r14 = t197;

    // 0x140074121: and r14d, r12d
    r14 = t198;

    // 0x140074124: add edx, r13d
    rdx = t199;

    // 0x140074127: add edx, ecx
    rdx = t200;

    // 0x140074129: add r14d, r14d
    r14 = t201;

    // 0x14007412c: mov r10d, edx
    r10 = t200;

    // 0x14007412f: sub r10d, r14d
    r10 = t202;

    // 0x140074132: and r11d, 0x1fff
    r11 = t203;

    // 0x140074139: mov r14d, r11d
    r14 = t203;

    // 0x14007413c: shr r11d, 0xb
    r11 = t204;

    // 0x140074140: mov ecx, ebx
    rcx = t184;

    // 0x140074142: shr ecx, 0x12
    rcx = t205;

    // 0x140074145: lea ecx, [rcx + rsi*2]
    rcx = t206;

    // 0x140074148: add ecx, 0x1e1a
    rcx = t207;

    // 0x14007414e: and ecx, r11d
    rcx = t208;

    // 0x140074151: mov edi, r10d
    rdi = t202;

    // 0x140074154: and edi, r9d
    rdi = t209;

    // 0x14007415d: mov r12d, r10d
    r12 = t202;

    // 0x140074160: and r12d, r8d
    r12 = t210;

    // 0x140074163: shl r12d, 7
    r12 = t211;

    // 0x140074167: mov r11d, r10d
    r11 = t202;

    // 0x14007416a: shl r11d, 7
    r11 = t212;

    // 0x14007416e: and r11d, 0x10000
    r11 = t213;

    // 0x140074175: or r11d, r12d
    r11 = t214;

    // 0x140074178: shr r14d, 0xc
    r14 = t215;

    // 0x14007417c: and edx, r9d
    rdx = t216;

    // 0x140074181: adc cx, 0
    rcx = t217;

    // 0x140074187: adc r14w, si
    r14 = t218;

    // 0x14007418b: sub r14d, ecx
    r14 = t219;

    // 0x14007418e: shr r11d, 1
    r11 = t220;

    // 0x140074191: add r11d, r14d
    r11 = t221;

    // 0x140074194: lea ecx, [r14*2 + 0x1e1a]
    rcx = t222;

    // 0x14007419c: and ecx, r12d
    rcx = t223;

    // 0x14007419f: sub r11d, ecx
    r11 = t224;

    // 0x1400741a2: mov ecx, r11d
    rcx = t224;

    // 0x1400741a5: add ecx, eax
    rcx = t225;

    // 0x1400741a7: shr ecx, 8
    rcx = t226;

    // 0x1400741aa: and ecx, 0x1f
    rcx = t227;

    // 0x1400741ad: mov eax, ecx
    rax = t227;

    // 0x1400741af: and eax, r10d
    rax = t228;

    // 0x1400741b2: add eax, eax
    rax = t229;

    // 0x1400741b4: add r10d, ecx
    r10 = t230;

    // 0x1400741b7: mov edx, r10d
    rdx = t230;

    // 0x1400741ba: sub r10d, eax
    r10 = t231;

    // 0x1400741bd: and edx, r9d
    rdx = t232;

    // 0x1400741c2: adc r11w, 0xf0d
    r11 = t233;

    // 0x1400741c8: and r10d, r9d
    r10 = t234;

    // 0x1400741ce: sbb r11w, 0
    r11 = t235;

    // 0x1400741d3: mov eax, r11d
    rax = t236;

    // 0x1400741d6: shl eax, 0x13
    rax = t237;

    // 0x1400741d9: or eax, r10d
    rax = t238;

    // 0x1400741dc: mov r14d, eax
    r14 = t238;

    // 0x1400741e4: and r14d, ecx
    r14 = t239;

    // 0x1400741ec: and eax, ecx
    rax = t240;

    // 0x1400741ee: shr r14d, 0xf
    r14 = t241;

    // 0x1400741f2: imul r10d, r14d, 0x47f
    r10 = t242;

    // 0x1400741f9: mov edx, r10d
    rdx = t242;

    // 0x1400741fc: shl edx, 0xf
    rdx = t243;

    // 0x1400741ff: imul ebx, eax, 0x47f
    rbx = t244;

    // 0x140074205: imul eax, eax, 0x46ae
    rax = t245;

    // 0x14007420b: mov ecx, eax
    rcx = t245;

    // 0x14007420d: shl ecx, 0xf
    rcx = t246;

    // 0x140074210: add ecx, ebx
    rcx = t247;

    // 0x140074212: mov esi, ecx
    rsi = t247;

    // 0x140074214: add ecx, edx
    rcx = t248;

    // 0x140074216: shr r11d, 0xb
    r11 = t249;

    // 0x14007421a: and r11d, 3
    r11 = t250;

    // 0x14007421e: imul edx, r11d, 0x47f
    rdx = t251;

    // 0x140074225: imul edi, r14d, 0x46ae
    rdi = t252;

    // 0x14007422c: add edi, edx
    rdi = t253;

    // 0x14007422e: shr r10d, 0xf
    r10 = t254;

    // 0x140074232: add r10d, edi
    r10 = t255;

    // 0x140074235: shr eax, 0xf
    rax = t256;

    // 0x140074238: add eax, r10d
    rax = t257;

    // 0x140074240: and esi, edi
    rsi = t258;

    // 0x140074242: mov edx, ecx
    rdx = t248;

    // 0x140074244: and edx, edi
    rdx = t259;

    // 0x14007424b: add ecx, edi
    rcx = t260;

    // 0x14007424d: mov r10d, edx
    r10 = t259;

    // 0x140074250: shr r10d, 0x13
    r10 = t261;

    // 0x140074259: seta r8b
    r8 = t262;

    // 0x14007425d: add r8d, eax
    r8 = t263;

    // 0x140074264: seta al
    rax = t264;

    // 0x140074267: add eax, r8d
    rax = t265;

    // 0x14007426a: shl eax, 0xb
    rax = t266;

    // 0x14007426d: and ecx, r9d
    rcx = t267;

    // 0x140074272: adc r10w, 0
    r10 = t268;

    // 0x140074277: add r10d, eax
    r10 = t269;

    // 0x140074284: imul rax, qword ptr [rbp - 0xa0]
    rax = t270;

    // 0x140074296: add rdx, rax
    rdx = t271;

    // 0x1400742a6: lea rdi, [rdx + rbp]
    rdi = t272;

    // 0x1400742aa: add rdi, -0xb8
    rdi = t273;

    // 0x1400742b1: lea r11, [rdx + rbp]
    r11 = t272;

    // 0x1400742b5: add r11, -0x178
    r11 = t274;

    // 0x1400742bc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2885;

    // 0x1400742c0: sub rdi, rsi
    rdi = t275;

    // 0x1400742c3: sub rdi, rax
    rdi = t276;

    // 0x1400742c6: sub r11, rsi
    r11 = t277;

    // 0x1400742c9: sub r11, rax
    r11 = t278;

    // 0x1400742e0: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4609;

    // 0x1400742eb: sub r11, rdi
    r11 = v6067;

    // 0x1400742ee: lea rbx, [rdx + rsi]
    rbx = t279;

    // 0x1400742f2: add rbx, qword ptr [rbp - 0x38]
    rbx = t280;

    // 0x1400742f6: add rbx, rdi
    rbx = v6112;

    // 0x1400742f9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2673;

    // 0x140074300: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14007430a: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x14007431d: mov rax, qword ptr [rdx + 0xa8]
    rax = v2315;

    // 0x140074336: mov rax, qword ptr [rbp - 0x28]
    rax = v3046;

    // 0x14007433a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3021;

    // 0x140074345: shl r10d, 0x13
    r10 = t281;

    // 0x140074349: mov r9, qword ptr [rbp - 0x30]
    r9 = v2835;

    // 0x14007434d: imul r11, r9
    r11 = v6102;

    // 0x14007435a: mov r12, qword ptr [rbp - 0x98]
    r12 = v4174;

    // 0x140074367: mov r13, rax
    r13 = v6199;

    // 0x140074391: or r13, rdi
    r13 = v6230;

    // 0x14007439b: mov rdi, rax
    rdi = v6199;

    // 0x1400743a5: lea eax, [r10 + rcx - 0x4d880000]
    rax = t282;

    // 0x1400743b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4770;

    // 0x1400743c1: movzx r10d, byte ptr [r11 + rbx]
    r10 = t283;

    // 0x1400743cb: sete bl
    rbx = t284;

    // 0x1400743ec: or r13, rcx
    r13 = v6395;

    // 0x1400743f6: sub rcx, r13
    rcx = v6418;

    // 0x140074404: sub r14, r13
    r14 = v6432;

    // 0x14007440b: sub r14, rcx
    r14 = v6434;

    // 0x14007440e: mov r13, r9
    r13 = v6209;

    // 0x140074411: imul r14, r9
    r14 = v6444;

    // 0x140074415: mov ebx, r10d
    rbx = t283;

    // 0x140074418: and bl, 0x1f
    rbx = t285;

    // 0x140074442: shr eax, cl
    rax = t282;

    // 0x140074444: mov ecx, eax
    rcx = t282;

    // 0x140074446: and cl, r10b
    rcx = t286;

    // 0x140074449: lea r8d, [rax + r10]
    r8 = t287;

    // 0x14007444d: mov r11, rax
    r11 = v6525;

    // 0x140074457: mov rax, r10
    rax = v6358;

    // 0x14007445a: mov r9d, r8d
    r9 = t287;

    // 0x14007445d: lea r10d, [rcx + rcx]
    r10 = t288;

    // 0x140074461: sub r8b, r10b
    r8 = t289;

    // 0x140074464: and r9b, 0x1f
    r9 = t290;

    // 0x140074468: mov r10d, eax
    r10 = t283;

    // 0x14007446b: shr r10b, 5
    r10 = t291;

    // 0x14007446f: shr r11b, 5
    r11 = t292;

    // 0x140074473: shr cl, 4
    rcx = t293;

    // 0x140074479: adc r11b, r10b
    r11 = t294;

    // 0x14007447c: and r8b, 0x1f
    r8 = t295;

    // 0x140074483: sbb r11b, cl
    r11 = t296;

    // 0x140074486: shl r11b, 5
    r11 = t297;

    // 0x14007448a: or r11b, r8b
    r11 = t298;

    // 0x140074491: mov r11, rdx
    r11 = v6348;

    // 0x14007449e: mov r8d, dword ptr [rdx + r11]
    r8 = t299;

    // 0x1400744a9: mov ecx, r8d
    rcx = t299;

    // 0x1400744b3: and ecx, eax
    rcx = t300;

    // 0x1400744b5: add ecx, ecx
    rcx = t301;

    // 0x1400744b7: lea r9d, [r8 + rax]
    r9 = t302;

    // 0x1400744c2: mov edi, r9d
    rdi = t302;

    // 0x1400744c5: sub edi, ecx
    rdi = t303;

    // 0x1400744c7: mov r10, rdi
    r10 = v6720;

    // 0x1400744d1: mov ecx, r8d
    rcx = t299;

    // 0x1400744d9: and ecx, ebx
    rcx = t304;

    // 0x1400744db: mov edi, r9d
    rdi = t302;

    // 0x1400744de: and edi, ebx
    rdi = t305;

    // 0x1400744e6: mov ebx, r8d
    rbx = t299;

    // 0x1400744e9: shr ebx, 0x13
    rbx = t306;

    // 0x1400744ee: adc bx, 0
    rbx = t307;

    // 0x1400744f2: mov ecx, r10d
    rcx = t303;

    // 0x1400744f5: and ecx, r9d
    rcx = t308;

    // 0x1400744fa: sbb bx, 0
    rbx = t309;

    // 0x1400744fe: shl ebx, 0x13
    rbx = t310;

    // 0x140074501: or ebx, ecx
    rbx = t311;

    // 0x140074511: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4124;

    // 0x140074525: mov r11, qword ptr [rbp - 0x18]
    r11 = v4130;

    // 0x140074529: lea rdx, [rcx + r11]
    rdx = t312;

    // 0x14007452d: add rcx, qword ptr [rbp - 0x20]
    rcx = t313;

    // 0x140074535: sub rcx, rdx
    rcx = v6865;

    // 0x140074538: mov rax, qword ptr [rbp - 0x78]
    rax = v2885;

    // 0x14007453c: add r9, rax
    r9 = t314;

    // 0x14007453f: add r9, rdx
    r9 = v6887;

    // 0x140074542: imul rcx, r13
    rcx = v6877;

    // 0x140074546: add r9, rcx
    r9 = t315;

    // 0x140074553: mov r8d, dword ptr [rcx + r9]
    r8 = t311;

    // 0x14007455e: mov ebx, r8d
    rbx = t311;

    // 0x140074566: and ebx, edx
    rbx = t316;

    // 0x14007456b: lea ecx, [r8 + 1]
    rcx = t317;

    // 0x14007456f: and ecx, edx
    rcx = t318;

    // 0x140074571: mov edx, r8d
    rdx = t311;

    // 0x140074574: shr edx, 0x13
    rdx = t319;

    // 0x14007457c: adc dx, 0
    rdx = t320;

    // 0x140074580: shl edx, 0x13
    rdx = t321;

    // 0x140074583: or edx, ecx
    rdx = t322;

    // 0x140074589: mov r8, r11
    r8 = v6861;

    // 0x14007458c: add r8, qword ptr [rbp - 0x58]
    r8 = t323;

    // 0x140074590: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3268;

    // 0x140074597: or rcx, qword ptr [rbp - 0x118]
    rcx = t324;

    // 0x14007459e: setne cl
    rcx = t325;

    // 0x1400745a4: or dl, cl
    rdx = t326;

    // 0x1400745a6: movzx edx, dl
    rdx = t327;

    // 0x1400745a9: imul rdx, r8
    rdx = t328;

    // 0x1400745c1: sub rcx, rdx
    rcx = t329;

    // 0x1400745ce: add rsi, rcx
    rsi = t330;

    // 0x1400745d1: mov r11, rsi
    r11 = v7085;

    // 0x1400745d4: add rdx, qword ptr [rbp - 0x28]
    rdx = t331;

    // 0x1400745e3: mov rsi, qword ptr [rbp - 8]
    rsi = v6156;

    // 0x1400745ea: or r15, qword ptr [rbp - 0x68]
    r15 = v3289;

    // 0x1400745ee: imul rsi, r15
    rsi = t332;

    // 0x1400745f2: sub rax, r8
    rax = t333;

    // 0x140074602: add rdx, rax
    rdx = t334;

    // 0x140074605: sub rdx, rsi
    rdx = t335;

    // 0x140074608: mov rbx, rsi
    rbx = v7133;

    // 0x140074615: add rsi, rdx
    rsi = t336;

    // 0x140074618: mov r14, rsi
    r14 = v7174;

    // 0x14007461b: mov rdx, rax
    rdx = v7137;

    // 0x14007461e: add rdx, qword ptr [rbp - 0xc0]
    rdx = t337;

    // 0x140074625: imul rdx, r15
    rdx = t338;

    // 0x14007463a: mov rax, qword ptr [rbp - 0x10]
    rax = v6169;

    // 0x140074644: sub rax, rdx
    rax = t339;

    // 0x140074651: add rcx, rax
    rcx = t340;

    // 0x140074654: mov rsi, rcx
    rsi = v7246;

    // 0x14007465c: mov r15, qword ptr [rbp - 0x88]
    r15 = v4159;

    // 0x140074663: mov rdx, r15
    rdx = v7258;

    // 0x140074669: mov rax, r15
    rax = v7258;

    // 0x140074673: imul r11, r13
    r11 = v7093;

    // 0x14007467b: add rbx, r8
    rbx = t341;

    // 0x140074682: imul r14, r13
    r14 = v7182;

    // 0x14007468a: imul rsi, r13
    rsi = v7254;

    // 0x1400746a3: mov r13, rcx
    r13 = v7353;

    // 0x1400746aa: add r13, r12
    r13 = v7349;

    // 0x1400746b4: mov rsi, r8
    rsi = v7374;

    // 0x1400746bb: add rsi, r13
    rsi = v7366;

    // 0x140074722: mov rax, rdi
    rax = v7404;

    // 0x140074733: mov r11, qword ptr [rbp - 0x50]
    r11 = v7002;

    // 0x140074782: mov r15, rdi
    r15 = v7676;

    // 0x1400747b4: mov rax, qword ptr [rbp - 0x28]
    rax = v7095;

    // 0x1400747b8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7285;

    // 0x1400747c0: mov rax, qword ptr [rbp - 8]
    rax = v7300;

    // 0x1400747c4: mov r9, qword ptr [rbp - 0x58]
    r9 = v7319;

    // 0x1400747cc: seta al
    rax = t342;

    // 0x140074806: mov rax, r15
    rax = v7860;

    // 0x140074809: sub rax, r11
    rax = v7878;

    // 0x140074810: imul rax, qword ptr [rbp - 0x30]
    rax = v7880;

    // 0x140074815: mov r14, rax
    r14 = v7899;

    // 0x140074822: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2847;

    // 0x140074826: xor rdx, rax
    rdx = t343;

    // 0x140074829: imul rdx, rax
    rdx = t344;

    // 0x14007482d: mov rcx, rdx
    rcx = v7916;

    // 0x140074830: shr rcx, 0x3c
    rcx = t345;

    // 0x140074834: mov rsi, rdx
    rsi = v7916;

    // 0x140074837: shr rsi, 0x20
    rsi = t346;

    // 0x14007483b: shr rsi, cl
    rsi = t347;

    // 0x14007483e: xor rsi, rdx
    rsi = t348;

    // 0x140074841: imul rsi, rax
    rsi = t349;

    // 0x140074845: xor rsi, qword ptr [rbp - 0x120]
    rsi = t350;

    // 0x14007484c: mov rbx, rsi
    rbx = v7956;

    // 0x140074859: mov rdx, rdi
    rdx = v7769;

    // 0x14007485c: xor rdx, rax
    rdx = v7965;

    // 0x140074863: mov rcx, rdx
    rcx = v7976;

    // 0x14007486a: mov rsi, rdx
    rsi = v7976;

    // 0x140074881: mov r8, rdi
    r8 = v7769;

    // 0x140074884: xor r8, rdx
    r8 = v8012;

    // 0x14007488b: mov rcx, r8
    rcx = v8023;

    // 0x140074892: mov r9, r8
    r9 = v8023;

    // 0x1400748a7: add r14, r11
    r14 = v7903;

    // 0x1400748bb: add r8, rbx
    r8 = t351;

    // 0x1400748c5: mov r10, qword ptr [rbp - 0x68]
    r10 = v3289;

    // 0x1400748c9: imul r8, r10
    r8 = t352;

    // 0x1400748e2: mov r14, rcx
    r14 = v8137;

    // 0x1400748ef: mov rdx, rdi
    rdx = v7769;

    // 0x1400748f2: xor rdx, rax
    rdx = v8141;

    // 0x1400748f9: mov rcx, rdx
    rcx = v8152;

    // 0x140074900: mov r9, rdx
    r9 = v8152;

    // 0x140074930: mov r9, rdi
    r9 = v7769;

    // 0x140074937: xor r9, rax
    r9 = v8218;

    // 0x14007493e: mov rcx, r9
    rcx = v8240;

    // 0x140074945: mov r11, r9
    r11 = v8240;

    // 0x14007496d: and r14d, r10d
    r14 = t353;

    // 0x14007497a: mov r9, rdi
    r9 = v7769;

    // 0x14007497d: xor r9, rdx
    r9 = v8321;

    // 0x140074984: mov rcx, r9
    rcx = v8332;

    // 0x14007498b: mov r11, r9
    r11 = v8332;

    // 0x140074995: and r14d, eax
    r14 = t354;

    // 0x1400749a6: mov r12, qword ptr [rbp - 0x60]
    r12 = v4124;

    // 0x1400749b9: add r11, rbx
    r11 = t355;

    // 0x1400749c3: mov rax, r11
    rax = v8421;

    // 0x1400749c6: sub rax, r8
    rax = t356;

    // 0x1400749d3: add rsi, rax
    rsi = t357;

    // 0x1400749e0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6199;

    // 0x1400749e4: mov r9, rdi
    r9 = v8462;

    // 0x1400749e7: xor r9, rdx
    r9 = v8460;

    // 0x1400749ee: mov rcx, r9
    rcx = v8473;

    // 0x1400749f5: mov rax, r9
    rax = v8473;

    // 0x1400749ff: imul rsi, r14
    rsi = t358;

    // 0x140074a03: add rsi, r8
    rsi = t359;

    // 0x140074a17: mov r8, rdi
    r8 = v8462;

    // 0x140074a1a: xor r8, rdx
    r8 = v8525;

    // 0x140074a21: mov rcx, r8
    rcx = v8536;

    // 0x140074a28: mov r9, r8
    r9 = v8536;

    // 0x140074a46: mov r8, rdi
    r8 = v8462;

    // 0x140074a49: xor r8, rdx
    r8 = v8583;

    // 0x140074a50: mov rcx, r8
    rcx = v8594;

    // 0x140074a57: mov r11, r8
    r11 = v8594;

    // 0x140074a85: or rdx, rcx
    rdx = v8625;

    // 0x140074a92: mov r9, rdi
    r9 = v8462;

    // 0x140074a95: xor r9, r8
    r9 = v8666;

    // 0x140074a9c: mov rcx, r9
    rcx = v8677;

    // 0x140074aa3: mov r11, r9
    r11 = v8677;

    // 0x140074ace: sub r8, rsi
    r8 = t360;

    // 0x140074ad1: add r8, 0x8daca
    r8 = t361;

    // 0x140074ad8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4609;

    // 0x140074ae5: or rcx, rdx
    rcx = v8659;

    // 0x140074af5: mov r9, rdi
    r9 = v8462;

    // 0x140074af8: xor r9, rdx
    r9 = v8773;

    // 0x140074aff: mov rcx, r9
    rcx = v8784;

    // 0x140074b06: mov rdi, r9
    rdi = v8784;

    // 0x140074b21: mov rax, rdi
    rax = v8824;

    // 0x140074b24: sub rax, rsi
    rax = t362;

    // 0x140074b27: sub rax, r8
    rax = v8844;

    // 0x140074b34: add r9, rax
    r9 = t363;

    // 0x140074b3e: mov r13, r11
    r13 = v8751;

    // 0x140074b45: mov rax, qword ptr [rbp - 0x160]
    rax = v6130;

    // 0x140074b4c: add rax, rsi
    rax = t364;

    // 0x140074b53: add rax, rbx
    rax = v8896;

    // 0x140074b58: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3542;

    // 0x140074b5f: or rcx, qword ptr [rbp - 0x108]
    rcx = t365;

    // 0x140074b66: sete dl
    rdx = t366;

    // 0x140074b73: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3315;

    // 0x140074b7a: xor r14, r11
    r14 = t367;

    // 0x140074b7d: imul r14, r11
    r14 = t368;

    // 0x140074b81: mov rcx, r14
    rcx = v8943;

    // 0x140074b84: shr rcx, 0x3c
    rcx = t369;

    // 0x140074b88: mov rdi, r14
    rdi = v8943;

    // 0x140074b8b: shr rdi, 0x20
    rdi = t370;

    // 0x140074b8f: shr rdi, cl
    rdi = t371;

    // 0x140074b92: mov r10, qword ptr [rbp - 0x70]
    r10 = v3644;

    // 0x140074b96: and r10d, edx
    r10 = t372;

    // 0x140074b9d: xor rdi, r14
    rdi = t373;

    // 0x140074ba0: imul rdi, r11
    rdi = t374;

    // 0x140074ba4: xor rdi, qword ptr [rbp - 0x100]
    rdi = t375;

    // 0x140074bb2: mov rcx, rdi
    rcx = v9004;

    // 0x140074bb5: sub rcx, rsi
    rcx = t376;

    // 0x140074bb8: sub rcx, r8
    rcx = v9024;

    // 0x140074bbb: sub rcx, r9
    rcx = v9032;

    // 0x140074bc8: add rdx, rcx
    rdx = t377;

    // 0x140074bcb: imul rdx, r10
    rdx = t378;

    // 0x140074bcf: add rbx, rsi
    rbx = v8506;

    // 0x140074bd2: add rbx, rdx
    rbx = t379;

    // 0x140074bdf: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3665;

    // 0x140074be6: xor rdi, r11
    rdi = t380;

    // 0x140074be9: imul rdi, r11
    rdi = t381;

    // 0x140074bed: mov rcx, rdi
    rcx = v9089;

    // 0x140074bf0: shr rcx, 0x3c
    rcx = t382;

    // 0x140074bf4: mov r10, rdi
    r10 = v9089;

    // 0x140074bf7: shr r10, 0x20
    r10 = t383;

    // 0x140074bfb: shr r10, cl
    r10 = t384;

    // 0x140074c08: sub rcx, rbx
    rcx = t385;

    // 0x140074c0b: xor r10, rdi
    r10 = t386;

    // 0x140074c0e: imul r10, r11
    r10 = t387;

    // 0x140074c12: xor r10, qword ptr [rbp - 0xe8]
    r10 = t388;

    // 0x140074c20: mov r11, r10
    r11 = v9139;

    // 0x140074c23: sub r11, rsi
    r11 = t389;

    // 0x140074c26: sub r11, r8
    r11 = v9159;

    // 0x140074c29: sub r11, r9
    r11 = v9167;

    // 0x140074c2c: add rax, rdx
    rax = t390;

    // 0x140074c2f: sub r11, rdx
    r11 = t391;

    // 0x140074c32: imul rcx, qword ptr [rbp - 0x170]
    rcx = v9120;

    // 0x140074c3a: add rax, rcx
    rax = t392;

    // 0x140074c3d: sub r11, rcx
    r11 = t393;

    // 0x140074c4a: add rcx, r11
    rcx = t394;

    // 0x140074c4d: imul rcx, qword ptr [rbp - 0x168]
    rcx = t395;

    // 0x140074c55: add rcx, rax
    rcx = t396;

    // 0x140074c5c: mov rax, qword ptr [rbp - 0x18]
    rax = v7769;

    // 0x140074c60: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6143;

    // 0x140074c67: sub rax, rcx
    rax = t397;

    // 0x140074c6a: mov r10, qword ptr [rbp - 0x140]
    r10 = v4032;

    // 0x140074c71: imul rax, r10
    rax = t398;

    // 0x140074c75: add rax, rcx
    rax = t399;

    // 0x140074c8c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2792;

    // 0x140074c93: sub rcx, r15
    rcx = t400;

    // 0x140074ca0: add rax, rcx
    rax = t401;

    // 0x140074cad: mov r9, qword ptr [rbp - 0x38]
    r9 = v2847;

    // 0x140074cb1: mov r8, r9
    r8 = v9320;

    // 0x140074cb4: xor r8, rdx
    r8 = t402;

    // 0x140074cb7: imul r8, rdx
    r8 = t403;

    // 0x140074cbb: mov rcx, r8
    rcx = v9331;

    // 0x140074cbe: shr rcx, 0x3c
    rcx = t404;

    // 0x140074cc2: mov rsi, r8
    rsi = v9331;

    // 0x140074cc5: shr rsi, 0x20
    rsi = t405;

    // 0x140074cc9: shr rsi, cl
    rsi = t406;

    // 0x140074ccc: xor rsi, r8
    rsi = t407;

    // 0x140074ccf: imul rsi, rdx
    rsi = t408;

    // 0x140074cdd: mov r8, r9
    r8 = v9320;

    // 0x140074ce0: xor r8, rdx
    r8 = t409;

    // 0x140074ce3: imul r8, rdx
    r8 = t410;

    // 0x140074ce7: mov rcx, r8
    rcx = v9382;

    // 0x140074cea: shr rcx, 0x3c
    rcx = t411;

    // 0x140074cee: mov rdi, r8
    rdi = v9382;

    // 0x140074cf1: shr rdi, 0x20
    rdi = t412;

    // 0x140074cf5: shr rdi, cl
    rdi = t413;

    // 0x140074cf8: xor rdi, r8
    rdi = t414;

    // 0x140074cfb: imul rdi, rdx
    rdi = t415;

    // 0x140074d03: mov rdx, rdi
    rdx = v9418;

    // 0x140074d06: xor rdx, rsi
    rdx = t416;

    // 0x140074d17: xor rcx, rdx
    rcx = t417;

    // 0x140074d24: imul r8, rcx
    r8 = t418;

    // 0x140074d32: add rdx, r8
    rdx = t419;

    // 0x140074d35: mov rcx, rax
    rcx = v9310;

    // 0x140074d38: mov r12, qword ptr [rbp - 0x68]
    r12 = v3289;

    // 0x140074d3c: imul rcx, r12
    rcx = t420;

    // 0x140074d4a: imul r8, r15
    r8 = t421;

    // 0x140074d4e: mov r9, r8
    r9 = v9488;

    // 0x140074d51: sub r9, rcx
    r9 = t422;

    // 0x140074d54: add rdx, r9
    rdx = t423;

    // 0x140074d57: mov r14, qword ptr [rbp - 0x30]
    r14 = v8362;

    // 0x140074d5b: imul rdx, r14
    rdx = t424;

    // 0x140074d5f: lea r11, [rcx + rdx]
    r11 = t425;

    // 0x140074d63: sub rax, r11
    rax = t426;

    // 0x140074d74: sub r9, r11
    r9 = t427;

    // 0x140074d77: sub r9, rax
    r9 = v9532;

    // 0x140074d84: imul rbx, r15
    rbx = t428;

    // 0x140074d88: sub rbx, r11
    rbx = t429;

    // 0x140074d8b: add r8, r9
    r8 = t430;

    // 0x140074d8e: mov r13, qword ptr [rbp - 0x20]
    r13 = v8870;

    // 0x140074d96: sub rbx, rax
    rbx = v9554;

    // 0x140074d99: sub rbx, r8
    rbx = v9576;

    // 0x140074da6: add r11, rbx
    r11 = t431;

    // 0x140074da9: add rcx, r15
    rcx = t432;

    // 0x140074dac: add rcx, rdx
    rcx = t433;

    // 0x140074daf: add rcx, rax
    rcx = v9610;

    // 0x140074db2: sub r9, r8
    r9 = v9540;

    // 0x140074db5: add rcx, r8
    rcx = v9618;

    // 0x140074db8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8975;

    // 0x140074dbc: imul r11, rbx
    r11 = t434;

    // 0x140074dc0: sub r9, r11
    r9 = t435;

    // 0x140074dc3: add rcx, r11
    rcx = t436;

    // 0x140074dd0: add rax, rcx
    rax = t437;

    // 0x140074dd3: mov r11, r10
    r11 = v9264;

    // 0x140074dd6: imul r9, r10
    r9 = t438;

    // 0x140074dda: add rax, r9
    rax = t439;

    // 0x140074df2: mov r10, qword ptr [rbp - 0x18]
    r10 = v7769;

    // 0x140074dfa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6199;

    // 0x140074dfe: sub r10, rdi
    r10 = v9703;

    // 0x140074e09: sub rdx, rax
    rdx = v9705;

    // 0x140074e10: add rax, rdx
    rax = v9733;

    // 0x140074e13: add rdx, r10
    rdx = v9719;

    // 0x140074e1a: sub rcx, rdx
    rcx = v9753;

    // 0x140074e1d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3315;

    // 0x140074e24: sub r10, rdx
    r10 = v9765;

    // 0x140074e2a: mov r8, rdx
    r8 = v9775;

    // 0x140074e2d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4609;

    // 0x140074e38: sub rcx, r8
    rcx = v9757;

    // 0x140074e43: add rax, r9
    rax = v9803;

    // 0x140074e46: sub rdx, r9
    rdx = v9775;

    // 0x140074e49: mov r9, r10
    r9 = v9767;

    // 0x140074e4c: sub r9, rdi
    r9 = v9821;

    // 0x140074e4f: sub r9, r8
    r9 = v9823;

    // 0x140074e52: sub r9, rcx
    r9 = v9831;

    // 0x140074e59: add rax, rdx
    rax = v9847;

    // 0x140074e5c: sub r9, rdx
    r9 = v9839;

    // 0x140074e5f: imul r9, r11
    r9 = t440;

    // 0x140074e63: add r9, rax
    r9 = v9867;

    // 0x140074e6d: mov r12, qword ptr [rbp - 8]
    r12 = v9418;

    // 0x140074e71: xor r12d, esi
    r12 = t441;

    // 0x140074e7e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7002;

    // 0x140074e82: imul rcx, rdi
    rcx = t442;

    // 0x140074e90: imul r10, rdi
    r10 = t443;

    // 0x140074e94: mov eax, r12d
    rax = t441;

    // 0x140074e97: xor eax, 0xa64ecf7c
    rax = t444;

    // 0x140074e9c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6917;

    // 0x140074ea3: add edx, eax
    rdx = t445;

    // 0x140074ea5: add edx, 0x33fa8e17
    rdx = t446;

    // 0x140074eab: mov r8d, eax
    r8 = t444;

    // 0x140074eae: add r8d, 0x33fa8e17
    r8 = t447;

    // 0x140074eba: and edx, eax
    rdx = t448;

    // 0x140074ebc: shr r8d, 0x13
    r8 = t449;

    // 0x140074ec3: adc r8w, word ptr [rbp - 0x40]
    r8 = t450;

    // 0x140074ec8: shl r8d, 0x13
    r8 = t451;

    // 0x140074ecc: or r8d, edx
    r8 = t452;

    // 0x140074ed9: imul rsi, r8
    rsi = t453;

    // 0x140074ee7: imul rax, r8
    rax = t454;

    // 0x140074ef5: mov r9, qword ptr [rbp - 0x88]
    r9 = v4159;

    // 0x140074f18: imul r9, rdi
    r9 = t455;

    // 0x140074f1c: add rsi, r10
    rsi = t456;

    // 0x140074f1f: imul rsi, qword ptr [rbp - 0x68]
    rsi = t457;

    // 0x140074f24: sub r10, rsi
    r10 = t458;

    // 0x140074f27: add rax, r10
    rax = t459;

    // 0x140074f2a: imul rax, qword ptr [rbp - 0x30]
    rax = t460;

    // 0x140074f2f: add rsi, rax
    rsi = t461;

    // 0x140074f32: add rcx, rsi
    rcx = t462;

    // 0x140074f35: sub r9, rsi
    r9 = t463;

    // 0x140074f38: add rdx, r10
    rdx = v10049;

    // 0x140074f3b: add r8, r10
    r8 = v10049;

    // 0x140074f3e: add r10, qword ptr [rbp - 0x10]
    r10 = t464;

    // 0x140074f42: sub rdx, rax
    rdx = t465;

    // 0x140074f45: sub r8, rax
    r8 = t466;

    // 0x140074f48: sub r10, rax
    r10 = t467;

    // 0x140074f4f: add rcx, rdx
    rcx = v10077;

    // 0x140074f52: sub r8, rdx
    r8 = v10125;

    // 0x140074f55: sub r9, rdx
    r9 = v10085;

    // 0x140074f58: sub r10, rdx
    r10 = v10133;

    // 0x140074f5f: add rcx, r8
    rcx = v10145;

    // 0x140074f62: sub r9, r8
    r9 = v10161;

    // 0x140074f65: sub r10, r8
    r10 = v10169;

    // 0x140074f68: imul r9, rbx
    r9 = t468;

    // 0x140074f6c: add rcx, r9
    rcx = t469;

    // 0x140074f6f: sub r10, r9
    r10 = t470;

    // 0x140074f72: imul r10, r11
    r10 = t471;

    // 0x140074f76: add r10, rcx
    r10 = t472;

    // 0x140074f7d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6525;

    // 0x140074f84: mov eax, esi
    rax = t282;

    // 0x140074f86: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6557;

    // 0x140074f8d: and eax, ecx
    rax = t473;

    // 0x140074f8f: add eax, eax
    rax = t474;

    // 0x140074f91: lea edi, [rsi + rcx]
    rdi = t475;

    // 0x140074f94: mov ecx, edi
    rcx = t475;

    // 0x140074f96: sub edi, eax
    rdi = t476;

    // 0x140074f98: mov eax, esi
    rax = t282;

    // 0x140074f9f: and eax, edx
    rax = t477;

    // 0x140074fa1: and ecx, edx
    rcx = t478;

    // 0x140074fa3: and edi, edx
    rdi = t479;

    // 0x140074fa5: shr esi, 0x1f
    rsi = t480;

    // 0x140074faa: mov eax, esi
    rax = t480;

    // 0x140074fac: adc eax, 0
    rax = t481;

    // 0x140074fb1: mov ecx, eax
    rcx = t481;

    // 0x140074fb3: sbb ecx, 0
    rcx = t482;

    // 0x140074fb6: mov rdx, rcx
    rdx = v10351;

    // 0x140074fb9: shl rdx, 0x1f
    rdx = t483;

    // 0x140074fbd: or rdi, rdx
    rdi = t484;

    // 0x140074fc2: seta dl
    rdx = t485;

    // 0x140074fc7: sbb dl, 0
    rdx = t486;

    // 0x140074fca: movzx eax, dl
    rax = t487;

    // 0x140074fcd: shl rax, 0x3e
    rax = t488;

    // 0x140074fdb: and rdi, rcx
    rdi = t489;

    // 0x140074fde: or rdi, rax
    rdi = t490;

    // 0x140074fe1: mov rax, qword ptr [rbp - 0x38]
    rax = v9435;

    // 0x140074fe5: mov esi, eax
    rsi = t491;

    // 0x140074fe7: xor esi, 0x15fc515f
    rsi = t492;

    // 0x140074fed: add esi, 0x48103f
    rsi = t493;

    // 0x140074ffa: mov edx, eax
    rdx = t494;

    // 0x140074ffc: mov r10, rax
    r10 = v10428;

    // 0x140074fff: xor dl, 9
    rdx = t495;

    // 0x140075004: or cl, dl
    rcx = t496;

    // 0x140075006: lea eax, [rsi + rdx]
    rax = t497;

    // 0x140075009: mov ebx, eax
    rbx = t497;

    // 0x14007500b: sub al, cl
    rax = t498;

    // 0x14007501b: imul rcx, rdi
    rcx = t499;

    // 0x140075030: imul rcx, rdi
    rcx = t500;

    // 0x14007503b: mov r8d, edx
    r8 = t501;

    // 0x14007503e: and r8b, 0x1f
    r8 = t502;

    // 0x140075042: and bl, 0x1f
    rbx = t503;

    // 0x140075045: mov r9d, r12d
    r9 = t441;

    // 0x140075048: shr r9d, 5
    r9 = t504;

    // 0x14007504c: xor r9b, 4
    r9 = t505;

    // 0x140075055: or cl, r9b
    rcx = t506;

    // 0x14007505b: adc sil, r9b
    rsi = t506;

    // 0x14007505e: and al, 0x1f
    rax = t498;

    // 0x140075062: sbb sil, cl
    rsi = t507;

    // 0x140075065: shl sil, 5
    rsi = t508;

    // 0x140075069: or sil, al
    rsi = t508;

    // 0x14007507a: xor rax, r10
    rax = t509;

    // 0x140075087: add rcx, rax
    rcx = t510;

    // 0x14007508a: mov rdi, rcx
    rdi = v10658;

    // 0x140075097: xor rcx, r10
    rcx = t511;

    // 0x1400750a4: add rax, rcx
    rax = t512;

    // 0x1400750a7: mov ecx, r10d
    rcx = t513;

    // 0x1400750aa: xor cl, 0x1e
    rcx = t514;

    // 0x1400750ad: add cl, 0x86
    rcx = t515;

    // 0x1400750b0: mov r13, qword ptr [rbp - 0x128]
    r13 = v4706;

    // 0x1400750b7: lea esi, [rcx + r13]
    rsi = t516;

    // 0x1400750bb: mov r11d, esi
    r11 = t516;

    // 0x1400750be: lea r10d, [rsi + rdx]
    r10 = t517;

    // 0x1400750c2: or sil, dl
    rsi = t518;

    // 0x1400750c5: mov r15d, r10d
    r15 = t517;

    // 0x1400750c8: sub r10b, sil
    r10 = t519;

    // 0x1400750cb: mov r14, r12
    r14 = v9893;

    // 0x1400750ce: mov edx, r14d
    rdx = t441;

    // 0x1400750d1: xor edx, 0xe9607b8e
    rdx = t520;

    // 0x1400750de: lea esi, [rdx + 0x2f4e5840]
    rsi = t521;

    // 0x1400750ef: and esi, edx
    rsi = t522;

    // 0x1400750fe: mov ebx, edi
    rbx = t523;

    // 0x140075105: and ebx, esi
    rbx = t524;

    // 0x14007510a: mov ebx, edi
    rbx = t525;

    // 0x140075112: and ebx, r12d
    rbx = t526;

    // 0x140075118: xor r14d, 0x60c5cac1
    r14 = t527;

    // 0x140075123: lea edi, [r14 + 0x6dda29e4]
    rdi = t528;

    // 0x14007512a: mov ebx, edi
    rbx = t528;

    // 0x14007512c: and ebx, edx
    rbx = t529;

    // 0x14007512e: mov edx, eax
    rdx = t530;

    // 0x140075130: and edx, esi
    rdx = t531;

    // 0x140075138: mov esi, eax
    rsi = t532;

    // 0x14007513a: and esi, r12d
    rsi = t533;

    // 0x14007513d: and r11b, 0x1f
    r11 = t534;

    // 0x140075141: and r15b, 0x1f
    r15 = t535;

    // 0x140075145: shr cl, 5
    rcx = t536;

    // 0x14007514b: adc cl, 0
    rcx = t537;

    // 0x14007514e: mov r11d, ecx
    r11 = t538;

    // 0x140075151: or r11b, r9b
    r11 = t539;

    // 0x140075157: adc cl, r9b
    rcx = t540;

    // 0x14007515a: and r10b, 0x1f
    r10 = t541;

    // 0x140075161: sbb cl, r11b
    rcx = t542;

    // 0x140075164: shl cl, 5
    rcx = t543;

    // 0x140075167: or cl, r10b
    rcx = t544;

    // 0x14007516a: mov r9, qword ptr [rbp - 0x150]
    r9 = v4687;

    // 0x140075171: mov r8d, r9d
    r8 = t545;

    // 0x140075174: shr r8d, cl
    r8 = t546;

    // 0x140075177: mov ecx, r8d
    rcx = t546;

    // 0x14007517a: and ecx, r9d
    rcx = t547;

    // 0x14007517d: add ecx, ecx
    rcx = t548;

    // 0x14007517f: lea r10d, [r8 + r9]
    r10 = t549;

    // 0x140075183: mov r9d, r10d
    r9 = t549;

    // 0x140075186: sub r10d, ecx
    r10 = t550;

    // 0x140075189: mov ecx, r8d
    rcx = t546;

    // 0x14007518c: shr r8d, 0x12
    r8 = t551;

    // 0x140075190: and r8d, dword ptr [rbp - 0x44]
    r8 = t552;

    // 0x14007519a: and r9d, r11d
    r9 = t553;

    // 0x14007519d: shr ecx, 0x13
    rcx = t554;

    // 0x1400751a0: and r10d, r11d
    r10 = t555;

    // 0x1400751ac: adc r8w, 0
    r8 = t556;

    // 0x1400751b8: adc cx, word ptr [rbp - 0x48]
    rcx = t557;

    // 0x1400751bc: sub ecx, r8d
    rcx = t558;

    // 0x1400751bf: mov r9d, ecx
    r9 = t558;

    // 0x1400751c2: shl r9d, 0x13
    r9 = t559;

    // 0x1400751c6: or r9d, r10d
    r9 = t560;

    // 0x1400751c9: mov r8d, r9d
    r8 = t560;

    // 0x1400751cc: and r8d, r14d
    r8 = t561;

    // 0x1400751cf: and r9d, r12d
    r9 = t562;

    // 0x1400751d2: shr rax, 0x1e
    rax = t563;

    // 0x1400751d6: imul eax, r9d
    rax = t564;

    // 0x1400751da: mov r11d, r9d
    r11 = t562;

    // 0x1400751dd: imul r9d, esi
    r9 = t565;

    // 0x1400751e1: shr r8d, 0xf
    r8 = t566;

    // 0x1400751e5: shr edx, 0xf
    rdx = t567;

    // 0x1400751e8: imul r11d, edx
    r11 = t568;

    // 0x1400751ec: imul edx, r8d
    rdx = t569;

    // 0x1400751f0: imul r8d, esi
    r8 = t570;

    // 0x1400751f4: mov r15d, r8d
    r15 = t570;

    // 0x1400751f7: shl r15d, 0xf
    r15 = t571;

    // 0x1400751fb: mov r12d, r11d
    r12 = t568;

    // 0x1400751fe: shl r12d, 0xf
    r12 = t572;

    // 0x140075202: add r12d, r9d
    r12 = t573;

    // 0x140075205: mov r10d, r12d
    r10 = t573;

    // 0x140075208: add r12d, r15d
    r12 = t574;

    // 0x14007520b: shr ecx, 0xb
    rcx = t575;

    // 0x14007520e: and ecx, 3
    rcx = t576;

    // 0x140075211: imul ecx, esi
    rcx = t577;

    // 0x140075214: add eax, ecx
    rax = t578;

    // 0x140075216: add edx, eax
    rdx = t579;

    // 0x140075218: shr r11d, 0xf
    r11 = t580;

    // 0x14007521c: add r11d, edx
    r11 = t581;

    // 0x14007521f: shr r8d, 0xf
    r8 = t582;

    // 0x140075223: add r8d, r11d
    r8 = t583;

    // 0x140075226: mov r11, qword ptr [rbp - 0x60]
    r11 = v4124;

    // 0x14007522f: mov r14, qword ptr [rbp - 0x38]
    r14 = v9435;

    // 0x140075233: mov ecx, r14d
    rcx = t584;

    // 0x140075236: xor cl, 0x6a
    rcx = t585;

    // 0x140075239: add cl, al
    rcx = t586;

    // 0x140075240: and r10d, esi
    r10 = t587;

    // 0x140075243: mov rax, qword ptr [rbp - 8]
    rax = v10834;

    // 0x140075247: add eax, r12d
    rax = t588;

    // 0x14007524a: add eax, 0x6dda29e4
    rax = t589;

    // 0x14007524f: mov edx, r12d
    rdx = t574;

    // 0x140075252: and edx, esi
    rdx = t590;

    // 0x140075254: mov esi, eax
    rsi = t589;

    // 0x140075256: and esi, r13d
    rsi = t591;

    // 0x140075259: mov r12d, esi
    r12 = t591;

    // 0x14007525c: add cl, 0x47
    rcx = t592;

    // 0x14007525f: shr edi, 0x13
    rdi = t593;

    // 0x140075262: mov r15d, edx
    r15 = t590;

    // 0x140075265: shr r15d, 0x13
    r15 = t594;

    // 0x14007526e: seta sil
    rsi = t595;

    // 0x140075272: add esi, r8d
    rsi = t596;

    // 0x14007527b: seta r8b
    r8 = t597;

    // 0x14007527f: add r8d, esi
    r8 = t598;

    // 0x140075282: shl r8d, 0xb
    r8 = t599;

    // 0x14007528d: adc r15w, di
    r15 = t600;

    // 0x140075291: add r15d, r8d
    r15 = t601;

    // 0x14007529b: mov edi, r15d
    rdi = t601;

    // 0x14007529e: shl edi, 0x13
    rdi = t602;

    // 0x1400752a1: or edi, r12d
    rdi = t603;

    // 0x1400752a4: shr edi, cl
    rdi = t604;

    // 0x1400752a6: lea esi, [rdi + rax]
    rsi = t605;

    // 0x1400752a9: and eax, edi
    rax = t606;

    // 0x1400752ab: add eax, eax
    rax = t607;

    // 0x1400752ad: mov ecx, r14d
    rcx = t608;

    // 0x1400752b0: xor cl, 0xef
    rcx = t609;

    // 0x1400752b3: mov rdx, r11
    rdx = v11321;

    // 0x1400752c2: shl edx, cl
    rdx = t610;

    // 0x1400752c4: mov ecx, esi
    rcx = t605;

    // 0x1400752c9: sub ecx, eax
    rcx = t611;

    // 0x1400752d1: mov eax, ecx
    rax = t611;

    // 0x1400752d3: mov r11d, ecx
    r11 = t611;

    // 0x1400752d6: and eax, r12d
    rax = t612;

    // 0x1400752d9: and r12d, edx
    r12 = t613;

    // 0x1400752dc: mov esi, edx
    rsi = t610;

    // 0x1400752de: mov r8, rdx
    r8 = v11607;

    // 0x1400752e6: and esi, ecx
    rsi = t614;

    // 0x1400752e8: mov r9d, esi
    r9 = t614;

    // 0x1400752eb: mov edx, r11d
    rdx = t611;

    // 0x1400752ee: and edx, ecx
    rdx = t615;

    // 0x1400752f5: mov ebx, r8d
    rbx = t610;

    // 0x1400752fc: shr ebx, 0x12
    rbx = t616;

    // 0x1400752ff: mov ecx, ebx
    rcx = t616;

    // 0x140075301: and ecx, esi
    rcx = t617;

    // 0x140075303: imul ecx, edx
    rcx = t618;

    // 0x140075309: mov ecx, edx
    rcx = t615;

    // 0x140075312: imul edx, r9d
    rdx = t619;

    // 0x140075316: shr eax, 9
    rax = t620;

    // 0x140075319: mov r13d, eax
    r13 = t620;

    // 0x14007531c: imul r13d, r9d
    r13 = t621;

    // 0x140075320: mov esi, r13d
    rsi = t621;

    // 0x140075323: shl esi, 9
    rsi = t622;

    // 0x140075326: shr r12d, 9
    r12 = t623;

    // 0x14007532a: imul ecx, r12d
    rcx = t624;

    // 0x14007532e: mov r14d, ecx
    r14 = t624;

    // 0x140075331: mov r10d, ecx
    r10 = t624;

    // 0x140075334: shl r14d, 9
    r14 = t625;

    // 0x140075338: add r14d, edx
    r14 = t626;

    // 0x14007533b: mov r9d, r14d
    r9 = t626;

    // 0x14007533e: add r14d, esi
    r14 = t627;

    // 0x140075346: and r9d, ecx
    r9 = t628;

    // 0x140075350: and ecx, r14d
    rcx = t629;

    // 0x140075359: mov ecx, r11d
    rcx = t611;

    // 0x14007535c: and r14d, r11d
    r14 = t630;

    // 0x14007535f: add r14d, r14d
    r14 = t631;

    // 0x140075362: mov r15d, r11d
    r15 = t611;

    // 0x140075369: sub r15d, r14d
    r15 = t632;

    // 0x14007536c: imul ebx, eax
    rbx = t633;

    // 0x140075374: mov r11d, dword ptr [rbp - 0x10]
    r11 = t605;

    // 0x140075378: and r11d, esi
    r11 = t634;

    // 0x14007537b: mov r14d, ecx
    r14 = t611;

    // 0x14007537e: and r14d, esi
    r14 = t635;

    // 0x140075381: imul eax, r12d
    rax = t636;

    // 0x140075385: shr r10d, 9
    r10 = t637;

    // 0x14007538d: mov esi, r8d
    rsi = t610;

    // 0x140075390: shr esi, 0x1b
    rsi = t638;

    // 0x140075393: imul esi, ecx
    rsi = t639;

    // 0x140075396: shr r13d, 9
    r13 = t640;

    // 0x14007539f: seta cl
    rcx = t641;

    // 0x1400753a8: mov r10d, dword ptr [rbp - 8]
    r10 = t591;

    // 0x1400753ac: mov edx, r10d
    rdx = t591;

    // 0x1400753af: shr edx, 0x12
    rdx = t642;

    // 0x1400753b2: mov r9, qword ptr [rbp - 0x130]
    r9 = v11514;

    // 0x1400753b9: lea ecx, [rdx + r9*2]
    rcx = t643;

    // 0x1400753bd: mov r8d, edi
    r8 = t604;

    // 0x1400753c0: shr edi, 0x12
    rdi = t644;

    // 0x1400753c3: and edi, ecx
    rdi = t645;

    // 0x1400753c5: mov edx, r14d
    rdx = t635;

    // 0x1400753c8: shr edx, 0x12
    rdx = t646;

    // 0x1400753cb: shr r8d, 0x13
    r8 = t647;

    // 0x1400753d2: adc di, 0
    rdi = t648;

    // 0x1400753d9: adc r8w, r9w
    r8 = t649;

    // 0x1400753dd: sub r8d, edi
    r8 = t650;

    // 0x1400753e0: lea ecx, [rdx + r8*2]
    rcx = t651;

    // 0x1400753e9: and edi, ecx
    rdi = t652;

    // 0x1400753eb: imul edi, dword ptr [rbp - 0xc8]
    rdi = t653;

    // 0x1400753f2: mov edx, edi
    rdx = t653;

    // 0x1400753f4: mov edi, ecx
    rdi = t651;

    // 0x1400753f6: and edi, 0x3fff
    rdi = t654;

    // 0x1400753fc: mov r14d, edi
    r14 = t654;

    // 0x1400753ff: shr r14d, 9
    r14 = t655;

    // 0x140075403: imul r14d, dword ptr [rbp - 0x60]
    r14 = t656;

    // 0x140075408: imul edi, r12d
    rdi = t657;

    // 0x14007540c: add ebx, esi
    rbx = t658;

    // 0x14007540e: add ebx, edi
    rbx = t659;

    // 0x140075410: add ebx, r14d
    rbx = t660;

    // 0x140075413: add eax, dword ptr [rbp - 0x48]
    rax = t661;

    // 0x140075416: add eax, dword ptr [rbp - 0x10]
    rax = t662;

    // 0x140075419: add eax, r13d
    rax = t663;

    // 0x14007541c: shl ebx, 9
    rbx = t664;

    // 0x14007541f: mov esi, dword ptr [rbp - 0x128]
    rsi = t629;

    // 0x14007542b: adc eax, dword ptr [rbp - 0xc0]
    rax = t665;

    // 0x140075431: add eax, edx
    rax = t666;

    // 0x140075433: add eax, ebx
    rax = t667;

    // 0x140075435: mov r10d, eax
    r10 = t667;

    // 0x140075438: shl r10d, 0x12
    r10 = t668;

    // 0x14007543c: or r10d, esi
    r10 = t669;

    // 0x14007543f: mov edi, eax
    rdi = t667;

    // 0x140075441: and eax, ecx
    rax = t670;

    // 0x140075443: add r15d, r10d
    r15 = t671;

    // 0x140075446: mov esi, r10d
    rsi = t669;

    // 0x140075449: add r10d, dword ptr [rbp - 0x44]
    r10 = t672;

    // 0x140075452: and esi, edx
    rsi = t673;

    // 0x140075454: mov ebx, r15d
    rbx = t671;

    // 0x140075457: and ebx, edx
    rbx = t674;

    // 0x140075459: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9435;

    // 0x14007545d: xor cl, 0xb0
    rcx = t675;

    // 0x140075460: add cl, 0xf5
    rcx = t676;

    // 0x140075463: shr edi, 1
    rdi = t677;

    // 0x140075465: and r10d, edx
    r10 = t678;

    // 0x140075471: adc ax, 0
    rax = t679;

    // 0x140075478: adc di, r8w
    rdi = t680;

    // 0x14007547c: sub edi, eax
    rdi = t681;

    // 0x14007547e: mov edx, edi
    rdx = t681;

    // 0x140075480: shl edx, 0x13
    rdx = t682;

    // 0x140075483: or edx, ebx
    rdx = t683;

    // 0x140075485: shr edx, cl
    rdx = t684;

    // 0x140075487: lea ecx, [rdx + r15]
    rcx = t685;

    // 0x14007548b: and r15d, edx
    r15 = t686;

    // 0x14007548e: add r15d, r15d
    r15 = t687;

    // 0x140075491: mov esi, ecx
    rsi = t685;

    // 0x140075493: sub ecx, r15d
    rcx = t688;

    // 0x140075496: mov eax, ebx
    rax = t674;

    // 0x140075498: shr eax, 0x12
    rax = t689;

    // 0x14007549b: lea r8d, [rax + rdi*2]
    r8 = t690;

    // 0x14007549f: mov eax, edx
    rax = t684;

    // 0x1400754a1: shr edx, 0x12
    rdx = t691;

    // 0x1400754a4: and edx, r8d
    rdx = t692;

    // 0x1400754a7: and esi, r12d
    rsi = t693;

    // 0x1400754aa: shr eax, 0x13
    rax = t694;

    // 0x1400754ad: and ecx, r12d
    rcx = t695;

    // 0x1400754b2: adc dx, 0
    rdx = t696;

    // 0x1400754b8: adc ax, di
    rax = t697;

    // 0x1400754bb: sub eax, edx
    rax = t698;

    // 0x1400754bd: mov edx, eax
    rdx = t698;

    // 0x1400754bf: shl edx, 0x13
    rdx = t699;

    // 0x1400754c2: or edx, ecx
    rdx = t700;

    // 0x1400754c9: and edi, edx
    rdi = t701;

    // 0x1400754d0: and edx, ecx
    rdx = t702;

    // 0x1400754d2: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10666;

    // 0x1400754d9: shr r11, 0x1e
    r11 = t703;

    // 0x1400754dd: imul r11d, edx
    r11 = t704;

    // 0x1400754e1: mov ecx, edx
    rcx = t702;

    // 0x1400754e3: mov ebx, edx
    rbx = t702;

    // 0x1400754e5: mov r14d, dword ptr [rbp - 0x3c]
    r14 = t526;

    // 0x1400754e9: imul ebx, r14d
    rbx = t705;

    // 0x1400754ed: shr edi, 0xf
    rdi = t706;

    // 0x1400754f0: mov r15d, dword ptr [rbp - 0x40]
    r15 = t524;

    // 0x1400754f4: shr r15d, 0xf
    r15 = t707;

    // 0x1400754f8: imul ecx, r15d
    rcx = t708;

    // 0x1400754fc: imul r15d, edi
    r15 = t709;

    // 0x140075500: imul edi, r14d
    rdi = t710;

    // 0x140075504: mov edx, edi
    rdx = t710;

    // 0x140075506: shl edx, 0xf
    rdx = t711;

    // 0x140075509: mov esi, ecx
    rsi = t708;

    // 0x14007550b: shl esi, 0xf
    rsi = t712;

    // 0x14007550e: add esi, ebx
    rsi = t713;

    // 0x140075510: mov r8d, esi
    r8 = t713;

    // 0x140075513: add esi, edx
    rsi = t714;

    // 0x14007551a: and r8d, edx
    r8 = t715;

    // 0x14007551d: and edx, esi
    rdx = t716;

    // 0x14007551f: mov r10d, edx
    r10 = t716;

    // 0x140075522: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10737;

    // 0x140075529: add esi, edx
    rsi = t717;

    // 0x14007552b: add esi, 0x2f4e5840
    rsi = t718;

    // 0x140075531: and esi, r12d
    rsi = t719;

    // 0x140075534: shr eax, 0xb
    rax = t720;

    // 0x140075537: and eax, 3
    rax = t721;

    // 0x14007553a: imul eax, r14d
    rax = t722;

    // 0x14007553e: mov r14d, dword ptr [rbp - 0xe0]
    r14 = t521;

    // 0x140075545: shr r14d, 0x13
    r14 = t723;

    // 0x140075549: mov edx, r10d
    rdx = t716;

    // 0x14007554c: shr edx, 0x13
    rdx = t724;

    // 0x14007554f: shr edi, 0xf
    rdi = t725;

    // 0x140075552: shr ecx, 0xf
    rcx = t726;

    // 0x14007555b: seta r9b
    r9 = t727;

    // 0x140075564: seta bl
    rbx = t728;

    // 0x140075567: add eax, r11d
    rax = t729;

    // 0x14007556a: add eax, r15d
    rax = t730;

    // 0x14007556d: add eax, edi
    rax = t731;

    // 0x14007556f: add eax, ecx
    rax = t732;

    // 0x140075571: add eax, r9d
    rax = t733;

    // 0x140075574: add eax, ebx
    rax = t734;

    // 0x140075576: shl eax, 0xb
    rax = t735;

    // 0x14007557f: adc dx, r14w
    rdx = t736;

    // 0x140075583: add edx, eax
    rdx = t737;

    // 0x140075585: shl edx, 0x13
    rdx = t738;

    // 0x140075588: or edx, esi
    rdx = t739;

    // 0x14007558a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10629;

    // 0x14007558e: shr edx, cl
    rdx = t740;

    // 0x140075590: mov eax, edx
    rax = t740;

    // 0x140075592: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6557;

    // 0x140075599: and eax, ecx
    rax = t741;

    // 0x14007559b: add eax, eax
    rax = t742;

    // 0x14007559d: lea esi, [rdx + rcx]
    rsi = t743;

    // 0x1400755a0: mov r8, rcx
    r8 = v12902;

    // 0x1400755a3: mov ecx, esi
    rcx = t743;

    // 0x1400755a5: sub esi, eax
    rsi = t744;

    // 0x1400755ac: and ecx, eax
    rcx = t745;

    // 0x1400755ae: and esi, eax
    rsi = t746;

    // 0x1400755b5: shr edx, 0x1f
    rdx = t747;

    // 0x1400755bd: seta dil
    rdi = t748;

    // 0x1400755c1: add edx, edi
    rdx = t749;

    // 0x1400755c5: mov eax, edx
    rax = t749;

    // 0x1400755c7: sbb eax, 0
    rax = t750;

    // 0x1400755ca: mov rcx, rax
    rcx = v13002;

    // 0x1400755cd: shl rcx, 0x1f
    rcx = t751;

    // 0x1400755d1: or rsi, rcx
    rsi = t752;

    // 0x1400755d6: sete cl
    rcx = t753;

    // 0x1400755d9: and dil, cl
    rdi = t754;

    // 0x1400755de: mov rax, qword ptr [rbp - 0x78]
    rax = v7194;

    // 0x1400755e9: lea rax, [rax + rcx]
    rax = t755;

    // 0x1400755ed: sbb dil, 0
    rdi = t756;

    // 0x1400755f1: movzx ecx, dil
    rcx = t757;

    // 0x1400755f5: shl rcx, 0x3e
    rcx = t758;

    // 0x140075603: and rsi, r8
    rsi = t759;

    // 0x140075606: or rsi, rcx
    rsi = t760;

    // 0x140075613: imul rdx, rsi
    rdx = t761;

    // 0x140075621: imul rcx, rsi
    rcx = t762;

    // 0x14007562f: imul rsi, qword ptr [rbp - 0x18]
    rsi = t763;

    // 0x140075634: mov r11, qword ptr [rbp - 0x88]
    r11 = v10518;

    // 0x14007563b: add rdx, r11
    rdx = t764;

    // 0x14007563e: mov r15, qword ptr [rbp - 0x68]
    r15 = v3289;

    // 0x140075642: imul rdx, r15
    rdx = t765;

    // 0x140075646: sub r11, rdx
    r11 = t766;

    // 0x140075649: add rcx, r11
    rcx = t767;

    // 0x14007564c: mov r10, qword ptr [rbp - 0x30]
    r10 = v8362;

    // 0x140075650: imul rcx, r10
    rcx = t768;

    // 0x140075654: add rdx, rcx
    rdx = t769;

    // 0x140075657: mov r14, qword ptr [rbp - 0x98]
    r14 = v10501;

    // 0x14007565e: add r14, rdx
    r14 = t770;

    // 0x140075661: sub rsi, rdx
    rsi = t771;

    // 0x14007566e: mov r9, qword ptr [rbp - 0x190]
    r9 = v6182;

    // 0x140075679: add rdx, r11
    rdx = v13125;

    // 0x14007568a: add rdi, r11
    rdi = v13125;

    // 0x14007568d: add r11, r9
    r11 = v13125;

    // 0x140075690: sub rdx, rcx
    rdx = t772;

    // 0x140075693: sub rdi, rcx
    rdi = t773;

    // 0x140075696: sub r11, rcx
    r11 = t774;

    // 0x140075699: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4609;

    // 0x1400756a4: mov rcx, r14
    rcx = v13157;

    // 0x1400756a7: add rcx, rdx
    rcx = v13241;

    // 0x1400756aa: sub rdi, rdx
    rdi = v13219;

    // 0x1400756ad: sub rsi, rdx
    rsi = v13165;

    // 0x1400756b0: sub r11, rdx
    r11 = v13227;

    // 0x1400756b3: mov r14, qword ptr [rbp - 0x20]
    r14 = v8870;

    // 0x1400756bb: add rcx, rdi
    rcx = v13243;

    // 0x1400756be: sub rsi, rdi
    rsi = v13259;

    // 0x1400756c1: sub r11, rdi
    r11 = v13267;

    // 0x1400756c4: imul rsi, qword ptr [rbp - 0x70]
    rsi = t775;

    // 0x1400756c9: add rcx, rsi
    rcx = t776;

    // 0x1400756cc: sub r11, rsi
    r11 = t777;

    // 0x1400756cf: imul r11, qword ptr [rbp - 0x140]
    r11 = t778;

    // 0x1400756d7: add r11, rcx
    r11 = t779;

    // 0x1400756da: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6664;

    // 0x1400756e1: mov ecx, edx
    rcx = t299;

    // 0x1400756e3: and ecx, ebx
    rcx = t780;

    // 0x1400756e5: mov esi, dword ptr [rbp - 0x148]
    rsi = t302;

    // 0x1400756eb: and esi, ebx
    rsi = t781;

    // 0x1400756ed: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6720;

    // 0x1400756f4: and edi, ebx
    rdi = t782;

    // 0x1400756f6: shr edx, 0x1f
    rdx = t783;

    // 0x1400756fb: mov ecx, edx
    rcx = t783;

    // 0x1400756fd: mov r9, rdx
    r9 = v13370;

    // 0x140075700: adc ecx, 0
    rcx = t784;

    // 0x140075705: mov edx, ecx
    rdx = t784;

    // 0x140075707: sbb edx, 0
    rdx = t785;

    // 0x14007570a: mov rsi, rdx
    rsi = v13409;

    // 0x14007570d: shl rsi, 0x1f
    rsi = t786;

    // 0x140075711: or rdi, rsi
    rdi = t787;

    // 0x140075714: mov rsi, rdi
    rsi = v13426;

    // 0x14007571a: seta bl
    rbx = t788;

    // 0x14007571d: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7334;

    // 0x140075724: mov r9, qword ptr [rbp - 0x110]
    r9 = v8067;

    // 0x140075731: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x140075738: mov rax, qword ptr [rbp - 0x28]
    rax = v9233;

    // 0x140075740: mov rax, qword ptr [rbp - 0xf0]
    rax = v9270;

    // 0x14007574c: mov rax, qword ptr [rbp - 0xa0]
    rax = v9680;

    // 0x140075758: mov rax, qword ptr [rbp - 0xb0]
    rax = v9871;

    // 0x140075767: mov rax, qword ptr [rbp - 0x50]
    rax = v10229;

    // 0x14007577b: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4073;

    // 0x14007578a: sbb bl, 0
    rbx = t789;

    // 0x14007578d: and rsi, r8
    rsi = t790;

    // 0x140075790: movzx eax, bl
    rax = t791;

    // 0x140075793: shl rax, 0x3e
    rax = t792;

    // 0x140075797: or rsi, rax
    rsi = t793;

    // 0x1400757a4: imul rdx, rsi
    rdx = t794;

    // 0x1400757b2: imul rax, rsi
    rax = t795;

    // 0x1400757c0: imul rdi, rsi
    rdi = t796;

    // 0x1400757c4: imul rsi, r15
    rsi = t797;

    // 0x1400757d2: imul rcx, rsi
    rcx = t798;

    // 0x1400757d6: add rcx, rdx
    rcx = t799;

    // 0x1400757e3: imul rdx, rsi
    rdx = t800;

    // 0x1400757f1: imul rsi, qword ptr [rbp - 0x198]
    rsi = t801;

    // 0x1400757f9: add rax, rdx
    rax = t802;

    // 0x1400757fc: mov r11, qword ptr [rbp - 0x150]
    r11 = v4687;

    // 0x140075803: add r11, rax
    r11 = t803;

    // 0x140075806: mov r8, r11
    r8 = v13650;

    // 0x140075809: mov rbx, r10
    rbx = v13141;

    // 0x14007580c: imul r8, r10
    r8 = t804;

    // 0x140075810: add rsi, rax
    rsi = t805;

    // 0x140075813: sub rsi, r8
    rsi = t806;

    // 0x14007581a: lea r9, [r8 + rsi]
    r9 = v13662;

    // 0x14007581e: add rcx, r9
    rcx = t807;

    // 0x140075821: sub r11, r9
    r11 = t808;

    // 0x140075824: sub rdx, r8
    rdx = t809;

    // 0x140075827: add rdx, rdi
    rdx = t810;

    // 0x14007582a: add rax, qword ptr [rbp - 0x58]
    rax = v13640;

    // 0x14007582e: sub rax, r8
    rax = t811;

    // 0x140075831: sub rdx, rsi
    rdx = v13712;

    // 0x140075834: sub rax, rsi
    rax = v13728;

    // 0x140075837: mov rsi, r11
    rsi = v13696;

    // 0x14007583e: add rcx, rsi
    rcx = v13688;

    // 0x140075841: sub rdx, rsi
    rdx = v13736;

    // 0x140075844: sub rax, rsi
    rax = v13744;

    // 0x140075847: mov r10, qword ptr [rbp - 0x70]
    r10 = v8975;

    // 0x14007584b: imul rdx, r10
    rdx = t812;

    // 0x14007584f: add rcx, rdx
    rcx = t813;

    // 0x140075852: sub rax, rdx
    rax = t814;

    // 0x140075855: imul rax, qword ptr [rbp - 0x140]
    rax = t815;

    // 0x14007585d: add rax, rcx
    rax = t816;

    // 0x140075872: add rax, qword ptr [rbp - 0x118]
    rax = t817;

    // 0x140075879: imul rax, r15
    rax = t818;

    // 0x14007587d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8421;

    // 0x140075884: sub rdx, rax
    rdx = t819;

    // 0x140075891: add rcx, rdx
    rcx = t820;

    // 0x140075894: imul rcx, rbx
    rcx = t821;

    // 0x140075898: lea rdi, [rax + rcx]
    rdi = t822;

    // 0x1400758a6: sub rdx, rdi
    rdx = t823;

    // 0x1400758ad: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8824;

    // 0x1400758b4: sub rsi, rdi
    rsi = t824;

    // 0x1400758b7: sub rsi, rdx
    rsi = v13883;

    // 0x1400758ba: mov r8, rsi
    r8 = v13891;

    // 0x1400758c7: add rsi, r8
    rsi = t825;

    // 0x1400758ce: mov r11, qword ptr [rbp - 0x160]
    r11 = v6130;

    // 0x1400758d5: lea r8, [rdi + r11]
    r8 = t826;

    // 0x1400758d9: add r8, rdx
    r8 = v13917;

    // 0x1400758dc: add r8, rsi
    r8 = v13919;

    // 0x1400758e9: sub r9, r8
    r9 = t827;

    // 0x1400758ec: mov r8, qword ptr [rbp - 0x100]
    r8 = v9139;

    // 0x1400758f3: sub r8, rdi
    r8 = t828;

    // 0x1400758f6: imul r9, r10
    r9 = t829;

    // 0x1400758fa: sub r8, rdx
    r8 = v13947;

    // 0x1400758fd: sub r8, rsi
    r8 = v13959;

    // 0x140075900: sub r8, r9
    r8 = t830;

    // 0x14007590d: add rdi, r8
    rdi = t831;

    // 0x140075910: add rax, r11
    rax = t832;

    // 0x140075913: add rax, rcx
    rax = t833;

    // 0x140075916: add rax, rdx
    rax = v14001;

    // 0x140075919: add rax, rsi
    rax = v14009;

    // 0x14007591c: add rax, r9
    rax = t834;

    // 0x140075929: add rcx, rax
    rcx = t835;

    // 0x14007592c: mov r8, qword ptr [rbp - 0x168]
    r8 = v4001;

    // 0x140075933: imul rdi, r8
    rdi = t836;

    // 0x140075937: add rcx, rdi
    rcx = t837;

    // 0x140075961: add rax, qword ptr [rbp - 0x108]
    rax = t838;

    // 0x14007597a: imul rdi, r15
    rdi = t839;

    // 0x140075988: lea rax, [rdi + rcx]
    rax = t840;

    // 0x14007598c: imul rax, rbx
    rax = t841;

    // 0x140075990: sub rdi, rax
    rdi = t842;

    // 0x14007599d: add rdx, rdi
    rdx = t843;

    // 0x1400759a4: sub rdi, rdx
    rdi = v14124;

    // 0x1400759a7: mov r9, rdx
    r9 = v14142;

    // 0x1400759aa: add rcx, rdi
    rcx = t844;

    // 0x1400759b1: sub rdi, rcx
    rdi = v14146;

    // 0x1400759be: add rdx, rdi
    rdx = t845;

    // 0x1400759c1: imul rdx, r10
    rdx = t846;

    // 0x1400759c5: sub rdi, rdx
    rdi = t847;

    // 0x1400759d2: add rsi, rdi
    rsi = t848;

    // 0x1400759d5: imul rsi, qword ptr [rbp - 0x170]
    rsi = v14200;

    // 0x1400759dd: sub rdi, rsi
    rdi = t849;

    // 0x1400759e0: mov r10, rdi
    r10 = v14212;

    // 0x1400759ed: add rdi, r10
    rdi = t850;

    // 0x1400759f0: imul rdi, r8
    rdi = t851;

    // 0x1400759f4: add rax, qword ptr [rbp - 0x1a8]
    rax = t852;

    // 0x1400759fb: add rax, r9
    rax = v14236;

    // 0x1400759fe: add rax, rcx
    rax = v14244;

    // 0x140075a01: add rax, rdx
    rax = t853;

    // 0x140075a04: add rax, rsi
    rax = t854;

    // 0x140075a07: add rax, rdi
    rax = t855;

    // 0x140075a14: add rcx, rax
    rcx = t856;

    // 0x140075a17: add rcx, qword ptr [rbp - 0x28]
    rcx = t857;

    // 0x140075a22: pop rbp
    rbp = v2057;

    // 0x1404269a3: mov rsp, r12
    rsp = v13468;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13483;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13496;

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
    r9 = v13509;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13522;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13329;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13546;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13808;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404269b3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t858;
    *(uint8_t*)0x7fff001fee4e = t859;
    *(uint8_t*)0x7fff001fee4d = t860;
    *(uint8_t*)0x7fff001fee4c = t861;
    *(uint8_t*)0x7fff001fee4b = t862;
    *(uint8_t*)0x7fff001fee4a = t863;
    *(uint8_t*)0x7fff001fee49 = t864;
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
    *(uint8_t*)0x7fff001fee77 = t865;
    *(uint8_t*)0x7fff001fee76 = t866;
    *(uint8_t*)0x7fff001fee75 = t867;
    *(uint8_t*)0x7fff001fee74 = t868;
    *(uint8_t*)0x7fff001fee73 = t869;
    *(uint8_t*)0x7fff001fee72 = t870;
    *(uint8_t*)0x7fff001fee71 = t871;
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
    *(uint8_t*)0x7fff001fee97 = t872;
    *(uint8_t*)0x7fff001fee96 = t873;
    *(uint8_t*)0x7fff001fee95 = t874;
    *(uint8_t*)0x7fff001fee94 = t875;
    *(uint8_t*)0x7fff001fee93 = t876;
    *(uint8_t*)0x7fff001fee92 = t877;
    *(uint8_t*)0x7fff001fee91 = t878;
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
    *(uint8_t*)0x7fff001feecf = t879;
    *(uint8_t*)0x7fff001feece = t880;
    *(uint8_t*)0x7fff001feecd = t881;
    *(uint8_t*)0x7fff001feecc = t882;
    *(uint8_t*)0x7fff001feecb = t883;
    *(uint8_t*)0x7fff001feeca = t884;
    *(uint8_t*)0x7fff001feec9 = t885;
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
    *(uint8_t*)0x7fff001fee27 = t886;
    *(uint8_t*)0x7fff001fee26 = t887;
    *(uint8_t*)0x7fff001fee25 = t888;
    *(uint8_t*)0x7fff001fee24 = t889;
    *(uint8_t*)0x7fff001fee23 = t890;
    *(uint8_t*)0x7fff001fee22 = t891;
    *(uint8_t*)0x7fff001fee21 = t892;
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
    *(uint8_t*)0x7fff001fef2f = t893;
    *(uint8_t*)0x7fff001fef2e = t894;
    *(uint8_t*)0x7fff001fef2d = t895;
    *(uint8_t*)0x7fff001fef2c = t896;
    *(uint8_t*)0x7fff001fef2b = t897;
    *(uint8_t*)0x7fff001fef2a = t898;
    *(uint8_t*)0x7fff001fef29 = t899;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t900;
    *(uint8_t*)0x7fff001fef3e = t901;
    *(uint8_t*)0x7fff001fef3d = t902;
    *(uint8_t*)0x7fff001fef3c = t903;
    *(uint8_t*)0x7fff001fef3b = t904;
    *(uint8_t*)0x7fff001fef3a = t905;
    *(uint8_t*)0x7fff001fef39 = t906;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t907;
    *(uint8_t*)0x7fff001fef46 = t908;
    *(uint8_t*)0x7fff001fef45 = t909;
    *(uint8_t*)0x7fff001fef44 = t910;
    *(uint8_t*)0x7fff001fef43 = t911;
    *(uint8_t*)0x7fff001fef42 = t912;
    *(uint8_t*)0x7fff001fef41 = t913;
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
    *(uint8_t*)0x7fff001fef67 = t914;
    *(uint8_t*)0x7fff001fef66 = t915;
    *(uint8_t*)0x7fff001fef65 = t916;
    *(uint8_t*)0x7fff001fef64 = t917;
    *(uint8_t*)0x7fff001fef63 = t918;
    *(uint8_t*)0x7fff001fef62 = t919;
    *(uint8_t*)0x7fff001fef61 = t920;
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
    *(uint8_t*)0x7fff001fef97 = t921;
    *(uint8_t*)0x7fff001fef96 = t922;
    *(uint8_t*)0x7fff001fef95 = t923;
    *(uint8_t*)0x7fff001fef94 = t924;
    *(uint8_t*)0x7fff001fef93 = t925;
    *(uint8_t*)0x7fff001fef92 = t926;
    *(uint8_t*)0x7fff001fef91 = t927;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t928;
    *(uint8_t*)0x7fff001fef9e = t929;
    *(uint8_t*)0x7fff001fef9d = t930;
    *(uint8_t*)0x7fff001fef9c = t931;
    *(uint8_t*)0x7fff001fef9b = t932;
    *(uint8_t*)0x7fff001fef9a = t933;
    *(uint8_t*)0x7fff001fef99 = t934;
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
    *(uint8_t*)0x7fff001fefb7 = t935;
    *(uint8_t*)0x7fff001fefb6 = t936;
    *(uint8_t*)0x7fff001fefb5 = t937;
    *(uint8_t*)0x7fff001fefb4 = t938;
    *(uint8_t*)0x7fff001fefb3 = t939;
    *(uint8_t*)0x7fff001fefb2 = t940;
    *(uint8_t*)0x7fff001fefb1 = t941;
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

    // 0x14040793a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e97653: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e97664: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140073988: push rbp
    *(uint8_t*)0x7fff001fee37 = t914;
    *(uint8_t*)0x7fff001fee36 = t915;
    *(uint8_t*)0x7fff001fee35 = t916;
    *(uint8_t*)0x7fff001fee34 = t917;
    *(uint8_t*)0x7fff001fee33 = t918;
    *(uint8_t*)0x7fff001fee32 = t919;
    *(uint8_t*)0x7fff001fee31 = t920;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140073998: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t942;
    *(uint8_t*)0x7fff001fed96 = t943;
    *(uint8_t*)0x7fff001fed95 = t944;
    *(uint8_t*)0x7fff001fed94 = t945;
    *(uint8_t*)0x7fff001fed93 = t946;
    *(uint8_t*)0x7fff001fed92 = t947;
    *(uint8_t*)0x7fff001fed91 = t948;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1400739c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3ad09818895ba4ce;

    // 0x140073a08: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t949;
    *(uint8_t*)0x7fff001fedbe = t950;
    *(uint8_t*)0x7fff001fedbd = t951;
    *(uint8_t*)0x7fff001fedbc = t952;
    *(uint8_t*)0x7fff001fedbb = t953;
    *(uint8_t*)0x7fff001fedba = t954;
    *(uint8_t*)0x7fff001fedb9 = t955;
    *(uint64_t*)0x7fff001fedb8 = v2885;

    // 0x140073a42: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t956;
    *(uint8_t*)0x7fff001fee16 = t957;
    *(uint8_t*)0x7fff001fee15 = t958;
    *(uint8_t*)0x7fff001fee14 = t959;
    *(uint8_t*)0x7fff001fee13 = t960;
    *(uint8_t*)0x7fff001fee12 = t961;
    *(uint8_t*)0x7fff001fee11 = t962;
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x140073a53: mov qword ptr [rbp - 0x138], r10
    *(uint64_t*)0x7fff001fecf8 = v2809;

    // 0x140073a5d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2990;

    // 0x140073a6c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t963;
    *(uint8_t*)0x7fff001feda6 = t964;
    *(uint8_t*)0x7fff001feda5 = t965;
    *(uint8_t*)0x7fff001feda4 = t966;
    *(uint8_t*)0x7fff001feda3 = t967;
    *(uint8_t*)0x7fff001feda2 = t968;
    *(uint8_t*)0x7fff001feda1 = t969;
    *(uint64_t*)0x7fff001feda0 = v3021;

    // 0x140073a83: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t970;
    *(uint8_t*)0x7fff001fee0e = t971;
    *(uint8_t*)0x7fff001fee0d = t972;
    *(uint8_t*)0x7fff001fee0c = t973;
    *(uint8_t*)0x7fff001fee0b = t974;
    *(uint8_t*)0x7fff001fee0a = t975;
    *(uint8_t*)0x7fff001fee09 = t976;
    *(uint64_t*)0x7fff001fee08 = v3046;

    // 0x140073a9c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t977;
    *(uint8_t*)0x7fff001fed1e = t978;
    *(uint8_t*)0x7fff001fed1d = t979;
    *(uint8_t*)0x7fff001fed1c = t980;
    *(uint8_t*)0x7fff001fed1b = t981;
    *(uint8_t*)0x7fff001fed1a = t982;
    *(uint8_t*)0x7fff001fed19 = t983;
    *(uint64_t*)0x7fff001fed18 = v3083;

    // 0x140073ab6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t984;
    *(uint8_t*)0x7fff001fedfe = t985;
    *(uint8_t*)0x7fff001fedfd = t986;
    *(uint8_t*)0x7fff001fedfc = t987;
    *(uint8_t*)0x7fff001fedfb = t988;
    *(uint8_t*)0x7fff001fedfa = t989;
    *(uint8_t*)0x7fff001fedf9 = t990;
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x140073adc: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t991;
    *(uint8_t*)0x7fff001fed16 = t992;
    *(uint8_t*)0x7fff001fed15 = t993;
    *(uint8_t*)0x7fff001fed14 = t994;
    *(uint8_t*)0x7fff001fed13 = t995;
    *(uint8_t*)0x7fff001fed12 = t996;
    *(uint8_t*)0x7fff001fed11 = t997;
    *(uint64_t*)0x7fff001fed10 = v3072;

    // 0x140073b31: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t998;
    *(uint8_t*)0x7fff001fed26 = t999;
    *(uint8_t*)0x7fff001fed25 = t1000;
    *(uint8_t*)0x7fff001fed24 = t1001;
    *(uint8_t*)0x7fff001fed23 = t1002;
    *(uint8_t*)0x7fff001fed22 = t1003;
    *(uint8_t*)0x7fff001fed21 = t1004;
    *(uint64_t*)0x7fff001fed20 = v3268;

    // 0x140073b3b: and r9d, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x140073b41: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t1006;
    *(uint8_t*)0x7fff001fedce = t1007;
    *(uint8_t*)0x7fff001fedcd = t1008;
    *(uint8_t*)0x7fff001fedcc = t1009;
    *(uint8_t*)0x7fff001fedcb = t1010;
    *(uint8_t*)0x7fff001fedca = t1011;
    *(uint8_t*)0x7fff001fedc9 = t1012;
    *(uint64_t*)0x7fff001fedc8 = v3289;

    // 0x140073bba: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t1013;
    *(uint8_t*)0x7fff001fed2e = t1014;
    *(uint8_t*)0x7fff001fed2d = t1015;
    *(uint8_t*)0x7fff001fed2c = t1016;
    *(uint8_t*)0x7fff001fed2b = t1017;
    *(uint8_t*)0x7fff001fed2a = t1018;
    *(uint8_t*)0x7fff001fed29 = t1019;
    *(uint64_t*)0x7fff001fed28 = v3431;

    // 0x140073bd1: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t1020;
    *(uint8_t*)0x7fff001fed86 = t1021;
    *(uint8_t*)0x7fff001fed85 = t1022;
    *(uint8_t*)0x7fff001fed84 = t1023;
    *(uint8_t*)0x7fff001fed83 = t1024;
    *(uint8_t*)0x7fff001fed82 = t1025;
    *(uint8_t*)0x7fff001fed81 = t1026;
    *(uint64_t*)0x7fff001fed80 = v3315;

    // 0x140073bfd: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t1027;
    *(uint8_t*)0x7fff001fed36 = t1028;
    *(uint8_t*)0x7fff001fed35 = t1029;
    *(uint8_t*)0x7fff001fed34 = t1030;
    *(uint8_t*)0x7fff001fed33 = t1031;
    *(uint8_t*)0x7fff001fed32 = t1032;
    *(uint8_t*)0x7fff001fed31 = t1033;
    *(uint64_t*)0x7fff001fed30 = v3411;

    // 0x140073c13: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1034;
    *(uint8_t*)0x7fff001fed46 = t1035;
    *(uint8_t*)0x7fff001fed45 = t1036;
    *(uint8_t*)0x7fff001fed44 = t1037;
    *(uint8_t*)0x7fff001fed43 = t1038;
    *(uint8_t*)0x7fff001fed42 = t1039;
    *(uint8_t*)0x7fff001fed41 = t1040;
    *(uint64_t*)0x7fff001fed40 = v3542;

    // 0x140073c5a: cmp r10, rcx
    *(bytes<0>*)<sym> = t1041;

    // 0x140073c61: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3644;

    // 0x140073cdf: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t1042;
    *(uint8_t*)0x7fff001fed56 = t1043;
    *(uint8_t*)0x7fff001fed55 = t1044;
    *(uint8_t*)0x7fff001fed54 = t1045;
    *(uint8_t*)0x7fff001fed53 = t1046;
    *(uint8_t*)0x7fff001fed52 = t1047;
    *(uint8_t*)0x7fff001fed51 = t1048;
    *(uint64_t*)0x7fff001fed50 = v3665;

    // 0x140073d18: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t1049;
    *(uint8_t*)0x7fff001fed4e = t1050;
    *(uint8_t*)0x7fff001fed4d = t1051;
    *(uint8_t*)0x7fff001fed4c = t1052;
    *(uint8_t*)0x7fff001fed4b = t1053;
    *(uint8_t*)0x7fff001fed4a = t1054;
    *(uint8_t*)0x7fff001fed49 = t1055;
    *(uint64_t*)0x7fff001fed48 = v3772;

    // 0x140073d6b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x140073d88: and r8d, r13d
    *(bytes<0>*)<sym> = t1056;

    // 0x140073d8b: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t1057;
    *(uint8_t*)0x7fff001fecce = t1058;
    *(uint8_t*)0x7fff001feccd = t1059;
    *(uint8_t*)0x7fff001feccc = t1060;
    *(uint8_t*)0x7fff001feccb = t1061;
    *(uint8_t*)0x7fff001fecca = t1062;
    *(uint8_t*)0x7fff001fecc9 = t1063;
    *(uint64_t*)0x7fff001fecc8 = v4001;

    // 0x140073d95: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4019;

    // 0x140073d9f: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t1064;
    *(uint8_t*)0x7fff001fecf6 = t1065;
    *(uint8_t*)0x7fff001fecf5 = t1066;
    *(uint8_t*)0x7fff001fecf4 = t1067;
    *(uint8_t*)0x7fff001fecf3 = t1068;
    *(uint8_t*)0x7fff001fecf2 = t1069;
    *(uint8_t*)0x7fff001fecf1 = t1070;
    *(uint64_t*)0x7fff001fecf0 = v4032;

    // 0x140073dcd: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t1071;
    *(uint8_t*)0x7fff001fec96 = t1072;
    *(uint8_t*)0x7fff001fec95 = t1073;
    *(uint8_t*)0x7fff001fec94 = t1074;
    *(uint8_t*)0x7fff001fec93 = t1075;
    *(uint8_t*)0x7fff001fec92 = t1076;
    *(uint8_t*)0x7fff001fec91 = t1077;
    *(uint64_t*)0x7fff001fec90 = v4073;

    // 0x140073ded: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t1078;
    *(uint8_t*)0x7fff001fec8e = t1079;
    *(uint8_t*)0x7fff001fec8d = t1080;
    *(uint8_t*)0x7fff001fec8c = t1081;
    *(uint8_t*)0x7fff001fec8b = t1082;
    *(uint8_t*)0x7fff001fec8a = t1083;
    *(uint8_t*)0x7fff001fec89 = t1084;
    *(uint64_t*)0x7fff001fec88 = v4096;

    // 0x140073e12: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1085;
    *(uint8_t*)0x7fff001fee1e = t1086;
    *(uint8_t*)0x7fff001fee1d = t1087;
    *(uint8_t*)0x7fff001fee1c = t1088;
    *(uint8_t*)0x7fff001fee1b = t1089;
    *(uint8_t*)0x7fff001fee1a = t1090;
    *(uint8_t*)0x7fff001fee19 = t1091;
    *(uint64_t*)0x7fff001fee18 = v4130;

    // 0x140073e2b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4159;

    // 0x140073e56: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x78001;

    // 0x140073e64: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4174;

    // 0x140073e8a: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x140073f76: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140073f84: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4609;

    // 0x140073faf: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t1092;
    *(uint8_t*)0x7fff001fec9e = t1093;
    *(uint8_t*)0x7fff001fec9d = t1094;
    *(uint8_t*)0x7fff001fec9c = t1095;
    *(uint8_t*)0x7fff001fec9b = t1096;
    *(uint8_t*)0x7fff001fec9a = t1097;
    *(uint8_t*)0x7fff001fec99 = t1098;
    *(uint64_t*)0x7fff001fec98 = v4672;

    // 0x140073fc4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t1099;
    *(uint8_t*)0x7fff001fece6 = t1100;
    *(uint8_t*)0x7fff001fece5 = t1101;
    *(uint8_t*)0x7fff001fece4 = t1102;
    *(uint8_t*)0x7fff001fece3 = t1103;
    *(uint8_t*)0x7fff001fece2 = t1104;
    *(uint8_t*)0x7fff001fece1 = t1105;
    *(uint64_t*)0x7fff001fece0 = v4687;

    // 0x140073fcb: mov esi, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x140073fcd: shr esi, 0x1e
    *(bytes<0>*)<sym> = t1107;

    // 0x140073fd0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t1108;
    *(uint8_t*)0x7fff001fed0e = t1109;
    *(uint8_t*)0x7fff001fed0d = t1110;
    *(uint8_t*)0x7fff001fed0c = t1111;
    *(uint8_t*)0x7fff001fed0b = t1112;
    *(uint8_t*)0x7fff001fed0a = t1113;
    *(uint8_t*)0x7fff001fed09 = t1114;
    *(uint64_t*)0x7fff001fed08 = v4706;

    // 0x140073fd7: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4124;

    // 0x140073fe7: mov esi, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x140073fe9: shr esi, cl
    *(bytes<0>*)<sym> = t1115;

    // 0x140073fee: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t1116;
    *(uint8_t*)0x7fff001fed3e = t1117;
    *(uint8_t*)0x7fff001fed3d = t1118;
    *(uint8_t*)0x7fff001fed3c = t1119;
    *(uint8_t*)0x7fff001fed3b = t1120;
    *(uint8_t*)0x7fff001fed3a = t1121;
    *(uint8_t*)0x7fff001fed39 = t1122;
    *(uint64_t*)0x7fff001fed38 = v4770;

    // 0x140073ff7: and ecx, edx
    *(bytes<0>*)<sym> = t1123;

    // 0x140073ff9: add ecx, ecx
    *(bytes<0>*)<sym> = t1124;

    // 0x140073ffb: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t1125;

    // 0x140074000: sub eax, ecx
    *(bytes<0>*)<sym> = t1126;

    // 0x140074002: mov edi, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x140074009: and edi, ecx
    *(bytes<0>*)<sym> = t1127;

    // 0x14007400b: mov dword ptr [rbp - 0x130], edi
    *(uint8_t*)0x7fff001fed03 = t1128;
    *(uint8_t*)0x7fff001fed02 = t1129;
    *(uint8_t*)0x7fff001fed01 = t1130;
    *(uint32_t*)0x7fff001fed00 = v4827;

    // 0x140074014: and r10d, ecx
    *(bytes<0>*)<sym> = t1131;

    // 0x140074017: and ebx, ecx
    *(bytes<0>*)<sym> = t1132;

    // 0x14007401f: mov ecx, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x140074021: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1133;

    // 0x140074026: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t1134;
    *(uint8_t*)0x7fff001fedea = t1135;
    *(uint8_t*)0x7fff001fede9 = t1136;
    *(uint8_t*)0x7fff001fede8 = t1137;
    *(uint32_t*)0x7fff001fede8 = v4865;

    // 0x14007402b: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1138;

    // 0x14007402e: mov r8d, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x140074031: shr r8d, 0x12
    *(bytes<0>*)<sym> = t1139;

    // 0x140074035: mov dword ptr [rbp - 0x44], r8d
    *(uint8_t*)0x7fff001fedef = t1140;
    *(uint8_t*)0x7fff001fedee = t1141;
    *(uint8_t*)0x7fff001feded = t1142;
    *(uint8_t*)0x7fff001fedec = t1143;
    *(uint32_t*)0x7fff001fedec = v4895;

    // 0x140074039: shr esi, 0x12
    *(bytes<0>*)<sym> = t1144;

    // 0x14007403c: and esi, r8d
    *(bytes<0>*)<sym> = t1145;

    // 0x14007403f: and eax, r9d
    *(bytes<0>*)<sym> = t1146;

    // 0x140074042: cmp ebx, eax
    *(bytes<0>*)<sym> = t1147;

    // 0x140074048: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1148;

    // 0x14007404e: sub ecx, esi
    *(bytes<0>*)<sym> = t1149;

    // 0x140074052: shl esi, 0x13
    *(bytes<0>*)<sym> = t1150;

    // 0x140074055: or esi, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x14007405f: and r14d, eax
    *(bytes<0>*)<sym> = t1152;

    // 0x140074067: and esi, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x140074069: shr r14d, 0xf
    *(bytes<0>*)<sym> = t1154;

    // 0x14007406d: imul r10d, r14d, 0xf5d
    *(bytes<0>*)<sym> = t1155;

    // 0x140074077: shl r12d, 0xf
    *(bytes<0>*)<sym> = t1156;

    // 0x14007407b: imul r8d, esi, 0xf5d
    *(bytes<0>*)<sym> = t1157;

    // 0x140074082: imul esi, esi, 0x76d8
    *(bytes<0>*)<sym> = t1158;

    // 0x14007408a: shl edx, 0xf
    *(bytes<0>*)<sym> = t1159;

    // 0x14007408d: add edx, r8d
    *(bytes<0>*)<sym> = t1160;

    // 0x140074093: add edx, r12d
    *(bytes<0>*)<sym> = t1161;

    // 0x140074096: imul r14d, r14d, 0x76d8
    *(bytes<0>*)<sym> = t1162;

    // 0x14007409d: shr ecx, 0xb
    *(bytes<0>*)<sym> = t1163;

    // 0x1400740a0: and ecx, 3
    *(bytes<0>*)<sym> = t1164;

    // 0x1400740a3: imul ecx, ecx, 0xf5d
    *(bytes<0>*)<sym> = t1165;

    // 0x1400740a9: add ecx, r14d
    *(bytes<0>*)<sym> = t1166;

    // 0x1400740ac: shr esi, 0xf
    *(bytes<0>*)<sym> = t1167;

    // 0x1400740af: add esi, ecx
    *(bytes<0>*)<sym> = t1168;

    // 0x1400740b1: shr r10d, 0xf
    *(bytes<0>*)<sym> = t1169;

    // 0x1400740b5: add r10d, esi
    *(bytes<0>*)<sym> = t1170;

    // 0x1400740bd: and r11d, eax
    *(bytes<0>*)<sym> = t1171;

    // 0x1400740c2: and ecx, eax
    *(bytes<0>*)<sym> = t1172;

    // 0x1400740cb: and edi, eax
    *(bytes<0>*)<sym> = t1173;

    // 0x1400740d3: lea r12d, [rdx + r13]
    *(bytes<0>*)<sym> = t1174;

    // 0x1400740da: and ebx, eax
    *(bytes<0>*)<sym> = t1175;

    // 0x1400740df: shr r14d, 0xc
    *(bytes<0>*)<sym> = t1176;

    // 0x1400740e5: shr esi, 0x13
    *(bytes<0>*)<sym> = t1177;

    // 0x1400740ea: cmp r8d, r11d
    *(bytes<0>*)<sym> = t1178;

    // 0x1400740f0: add eax, r10d
    *(bytes<0>*)<sym> = t1179;

    // 0x1400740f6: cmp r11d, ecx
    *(bytes<0>*)<sym> = t1180;

    // 0x1400740fd: add r8d, eax
    *(bytes<0>*)<sym> = t1181;

    // 0x140074100: shl r8d, 0xb
    *(bytes<0>*)<sym> = t1182;

    // 0x140074104: cmp ebx, edi
    *(bytes<0>*)<sym> = t1183;

    // 0x14007410a: add esi, r8d
    *(bytes<0>*)<sym> = t1184;

    // 0x140074112: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t1185;

    // 0x140074118: shl ecx, 7
    *(bytes<0>*)<sym> = t1186;

    // 0x14007411b: add edx, r14d
    *(bytes<0>*)<sym> = t1187;

    // 0x14007411e: or r14d, ecx
    *(bytes<0>*)<sym> = t1188;

    // 0x140074121: and r14d, r12d
    *(bytes<0>*)<sym> = t1189;

    // 0x140074124: add edx, r13d
    *(bytes<0>*)<sym> = t1190;

    // 0x140074127: add edx, ecx
    *(bytes<0>*)<sym> = t1191;

    // 0x140074129: add r14d, r14d
    *(bytes<0>*)<sym> = t1192;

    // 0x14007412f: sub r10d, r14d
    *(bytes<0>*)<sym> = t1193;

    // 0x140074132: and r11d, 0x1fff
    *(bytes<0>*)<sym> = t1194;

    // 0x14007413c: shr r11d, 0xb
    *(bytes<0>*)<sym> = t1195;

    // 0x140074142: shr ecx, 0x12
    *(bytes<0>*)<sym> = t1196;

    // 0x140074145: lea ecx, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t1197;

    // 0x140074148: add ecx, 0x1e1a
    *(bytes<0>*)<sym> = t1198;

    // 0x14007414e: and ecx, r11d
    *(bytes<0>*)<sym> = t1199;

    // 0x140074154: and edi, r9d
    *(bytes<0>*)<sym> = t1200;

    // 0x140074160: and r12d, r8d
    *(bytes<0>*)<sym> = t1201;

    // 0x140074163: shl r12d, 7
    *(bytes<0>*)<sym> = t1202;

    // 0x14007416a: shl r11d, 7
    *(bytes<0>*)<sym> = t1203;

    // 0x14007416e: and r11d, 0x10000
    *(bytes<0>*)<sym> = t1204;

    // 0x140074175: or r11d, r12d
    *(bytes<0>*)<sym> = t1205;

    // 0x140074178: shr r14d, 0xc
    *(bytes<0>*)<sym> = t1206;

    // 0x14007417c: and edx, r9d
    *(bytes<0>*)<sym> = t1207;

    // 0x14007417f: cmp edx, edi
    *(bytes<0>*)<sym> = t1208;

    // 0x140074185: cmp edx, ebx
    *(bytes<0>*)<sym> = t1209;

    // 0x14007418b: sub r14d, ecx
    *(bytes<0>*)<sym> = t1210;

    // 0x14007418e: shr r11d, 1
    *(bytes<0>*)<sym> = t1211;

    // 0x140074191: add r11d, r14d
    *(bytes<0>*)<sym> = t1212;

    // 0x140074194: lea ecx, [r14*2 + 0x1e1a]
    *(bytes<0>*)<sym> = t1213;

    // 0x14007419c: and ecx, r12d
    *(bytes<0>*)<sym> = t1214;

    // 0x14007419f: sub r11d, ecx
    *(bytes<0>*)<sym> = t1215;

    // 0x1400741a5: add ecx, eax
    *(bytes<0>*)<sym> = t1216;

    // 0x1400741a7: shr ecx, 8
    *(bytes<0>*)<sym> = t1217;

    // 0x1400741aa: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1218;

    // 0x1400741af: and eax, r10d
    *(bytes<0>*)<sym> = t1219;

    // 0x1400741b2: add eax, eax
    *(bytes<0>*)<sym> = t1220;

    // 0x1400741b4: add r10d, ecx
    *(bytes<0>*)<sym> = t1221;

    // 0x1400741ba: sub r10d, eax
    *(bytes<0>*)<sym> = t1222;

    // 0x1400741bd: and edx, r9d
    *(bytes<0>*)<sym> = t1223;

    // 0x1400741c0: cmp edx, ecx
    *(bytes<0>*)<sym> = t1224;

    // 0x1400741c8: and r10d, r9d
    *(bytes<0>*)<sym> = t1225;

    // 0x1400741cb: cmp edx, r10d
    *(bytes<0>*)<sym> = t1226;

    // 0x1400741d3: mov eax, r11d
    *(bytes<0>*)<sym> = t1227;

    // 0x1400741d6: shl eax, 0x13
    *(bytes<0>*)<sym> = t1228;

    // 0x1400741d9: or eax, r10d
    *(bytes<0>*)<sym> = t1229;

    // 0x1400741e4: and r14d, ecx
    *(bytes<0>*)<sym> = t1230;

    // 0x1400741ec: and eax, ecx
    *(bytes<0>*)<sym> = t1231;

    // 0x1400741ee: shr r14d, 0xf
    *(bytes<0>*)<sym> = t1232;

    // 0x1400741f2: imul r10d, r14d, 0x47f
    *(bytes<0>*)<sym> = t1233;

    // 0x1400741fc: shl edx, 0xf
    *(bytes<0>*)<sym> = t1234;

    // 0x1400741ff: imul ebx, eax, 0x47f
    *(bytes<0>*)<sym> = t1235;

    // 0x140074205: imul eax, eax, 0x46ae
    *(bytes<0>*)<sym> = t1236;

    // 0x14007420d: shl ecx, 0xf
    *(bytes<0>*)<sym> = t1237;

    // 0x140074210: add ecx, ebx
    *(bytes<0>*)<sym> = t1238;

    // 0x140074214: add ecx, edx
    *(bytes<0>*)<sym> = t1239;

    // 0x140074216: shr r11d, 0xb
    *(bytes<0>*)<sym> = t1240;

    // 0x14007421a: and r11d, 3
    *(bytes<0>*)<sym> = t1241;

    // 0x14007421e: imul edx, r11d, 0x47f
    *(bytes<0>*)<sym> = t1242;

    // 0x140074225: imul edi, r14d, 0x46ae
    *(bytes<0>*)<sym> = t1243;

    // 0x14007422c: add edi, edx
    *(bytes<0>*)<sym> = t1244;

    // 0x14007422e: shr r10d, 0xf
    *(bytes<0>*)<sym> = t1245;

    // 0x140074232: add r10d, edi
    *(bytes<0>*)<sym> = t1246;

    // 0x140074235: shr eax, 0xf
    *(bytes<0>*)<sym> = t1247;

    // 0x140074238: add eax, r10d
    *(bytes<0>*)<sym> = t1248;

    // 0x140074240: and esi, edi
    *(bytes<0>*)<sym> = t1249;

    // 0x140074244: and edx, edi
    *(bytes<0>*)<sym> = t1250;

    // 0x14007424b: add ecx, edi
    *(bytes<0>*)<sym> = t1251;

    // 0x140074250: shr r10d, 0x13
    *(bytes<0>*)<sym> = t1252;

    // 0x140074257: cmp ebx, esi
    *(bytes<0>*)<sym> = t1253;

    // 0x14007425d: add r8d, eax
    *(bytes<0>*)<sym> = t1254;

    // 0x140074262: cmp esi, edx
    *(bytes<0>*)<sym> = t1255;

    // 0x140074267: add eax, r8d
    *(bytes<0>*)<sym> = t1256;

    // 0x14007426a: shl eax, 0xb
    *(bytes<0>*)<sym> = t1257;

    // 0x14007426d: and ecx, r9d
    *(bytes<0>*)<sym> = t1258;

    // 0x140074270: cmp ecx, edi
    *(bytes<0>*)<sym> = t1259;

    // 0x140074277: add r10d, eax
    *(bytes<0>*)<sym> = t1260;

    // 0x1400742d9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x65;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0x6c;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint64_t*)0x7fff001fed70 = v6077;

    // 0x140074303: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xbf;
    *(uint8_t*)0x7fff001fecd6 = 0x46;
    *(uint8_t*)0x7fff001fecd5 = 0x5c;
    *(uint8_t*)0x7fff001fecd4 = 0x48;
    *(uint8_t*)0x7fff001fecd3 = 0x75;
    *(uint8_t*)0x7fff001fecd2 = 0xd6;
    *(uint8_t*)0x7fff001fecd1 = 0x20;
    *(uint64_t*)0x7fff001fecd0 = v6130;

    // 0x14007430e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1261;
    *(uint8_t*)0x7fff001fed6e = t1262;
    *(uint8_t*)0x7fff001fed6d = t1263;
    *(uint8_t*)0x7fff001fed6c = t1264;
    *(uint8_t*)0x7fff001fed6b = t1265;
    *(uint8_t*)0x7fff001fed6a = t1266;
    *(uint8_t*)0x7fff001fed69 = t1267;
    *(uint64_t*)0x7fff001fed68 = v6143;

    // 0x140074319: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6156;

    // 0x140074324: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6169;

    // 0x14007432f: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6182;

    // 0x140074345: shl r10d, 0x13
    *(bytes<0>*)<sym> = t1268;

    // 0x14007436a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6199;

    // 0x14007437b: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400743a2: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400743a5: lea eax, [r10 + rcx - 0x4d880000]
    *(bytes<0>*)<sym> = t1269;

    // 0x1400743be: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fecbb = t1270;
    *(uint8_t*)0x7fff001fecba = t1271;
    *(uint8_t*)0x7fff001fecb9 = t1272;
    *(uint8_t*)0x7fff001fecb8 = t1273;
    *(uint32_t*)0x7fff001fecb8 = v6343;

    // 0x1400743c1: movzx r10d, byte ptr [r11 + rbx]
    *(bytes<0>*)<sym> = t1274;

    // 0x1400743c9: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007442b: cmp r9b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140074436: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140074449: lea r8d, [rax + r10]
    *(bytes<0>*)<sym> = t1275;

    // 0x140074450: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1276;
    *(uint8_t*)0x7fff001fed5e = t1277;
    *(uint8_t*)0x7fff001fed5d = t1278;
    *(uint8_t*)0x7fff001fed5c = t1279;
    *(uint8_t*)0x7fff001fed5b = t1270;
    *(uint8_t*)0x7fff001fed5a = t1271;
    *(uint8_t*)0x7fff001fed59 = t1272;
    *(uint64_t*)0x7fff001fed58 = v6525;

    // 0x14007445d: lea r10d, [rcx + rcx]
    *(bytes<0>*)<sym> = t1280;

    // 0x140074476: cmp r9b, bl
    *(bytes<0>*)<sym> = t1281;

    // 0x140074480: cmp r9b, r8b
    *(bytes<0>*)<sym> = t1282;

    // 0x14007448d: mov byte ptr [r14 + rdi], r11b
    *(uint8_t*)0x7fff001fecb8 = t1283;
    *(uint8_t*)0x7fff001fecb8 = t1283;

    // 0x14007449e: mov r8d, dword ptr [rdx + r11]
    *(bytes<0>*)<sym> = t1284;

    // 0x1400744a2: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t1285;
    *(uint8_t*)0x7fff001fecae = t1286;
    *(uint8_t*)0x7fff001fecad = t1287;
    *(uint8_t*)0x7fff001fecac = t1288;
    *(uint8_t*)0x7fff001fecab = v6351;
    *(uint8_t*)0x7fff001fecaa = v6352;
    *(uint8_t*)0x7fff001feca9 = v6353;
    *(uint64_t*)0x7fff001feca8 = v6664;

    // 0x1400744ac: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1289;
    *(uint8_t*)0x7fff001feda6 = t1290;
    *(uint8_t*)0x7fff001feda5 = t1291;
    *(uint8_t*)0x7fff001feda4 = t1292;
    *(uint8_t*)0x7fff001feda3 = t1293;
    *(uint8_t*)0x7fff001feda2 = t1294;
    *(uint8_t*)0x7fff001feda1 = t1295;
    *(uint64_t*)0x7fff001feda0 = v6557;

    // 0x1400744b3: and ecx, eax
    *(bytes<0>*)<sym> = t1296;

    // 0x1400744b5: add ecx, ecx
    *(bytes<0>*)<sym> = t1297;

    // 0x1400744b7: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t1298;

    // 0x1400744bb: mov dword ptr [rbp - 0x148], r9d
    *(uint8_t*)0x7fff001feceb = t1299;
    *(uint8_t*)0x7fff001fecea = t1300;
    *(uint8_t*)0x7fff001fece9 = t1301;
    *(uint8_t*)0x7fff001fece8 = t1302;
    *(uint32_t*)0x7fff001fece8 = v6707;

    // 0x1400744c5: sub edi, ecx
    *(bytes<0>*)<sym> = t1303;

    // 0x1400744ca: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t1304;
    *(uint8_t*)0x7fff001fecb6 = t1305;
    *(uint8_t*)0x7fff001fecb5 = t1306;
    *(uint8_t*)0x7fff001fecb4 = t1307;
    *(uint8_t*)0x7fff001fecb3 = t1308;
    *(uint8_t*)0x7fff001fecb2 = t1309;
    *(uint8_t*)0x7fff001fecb1 = t1310;
    *(uint64_t*)0x7fff001fecb0 = v6720;

    // 0x1400744d9: and ecx, ebx
    *(bytes<0>*)<sym> = t1311;

    // 0x1400744de: and edi, ebx
    *(bytes<0>*)<sym> = t1312;

    // 0x1400744e9: shr ebx, 0x13
    *(bytes<0>*)<sym> = t1313;

    // 0x1400744ec: cmp edi, ecx
    *(bytes<0>*)<sym> = t1314;

    // 0x1400744f5: and ecx, r9d
    *(bytes<0>*)<sym> = t1315;

    // 0x1400744f8: cmp edi, ecx
    *(bytes<0>*)<sym> = t1316;

    // 0x1400744fe: shl ebx, 0x13
    *(bytes<0>*)<sym> = t1317;

    // 0x140074501: or ebx, ecx
    *(bytes<0>*)<sym> = t1318;

    // 0x140074503: mov dword ptr [rdx + r11], ebx
    *(uint8_t*)0x7fff001fecbb = t1319;
    *(uint8_t*)0x7fff001fecba = t1320;
    *(uint8_t*)0x7fff001fecb9 = t1321;
    *(uint8_t*)0x7fff001fecb8 = t1322;
    *(uint32_t*)0x7fff001fecb8 = v6825;

    // 0x140074557: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t1323;
    *(uint8_t*)0x7fff001fed66 = t1324;
    *(uint8_t*)0x7fff001fed65 = t1325;
    *(uint8_t*)0x7fff001fed64 = t1326;
    *(uint8_t*)0x7fff001fed63 = t1319;
    *(uint8_t*)0x7fff001fed62 = t1320;
    *(uint8_t*)0x7fff001fed61 = t1321;
    *(uint64_t*)0x7fff001fed60 = v6917;

    // 0x140074566: and ebx, edx
    *(bytes<0>*)<sym> = t1327;

    // 0x140074568: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = t1328;
    *(uint8_t*)0x7fff001fedf6 = t1329;
    *(uint8_t*)0x7fff001fedf5 = t1330;
    *(uint8_t*)0x7fff001fedf4 = t1331;
    *(uint32_t*)0x7fff001fedf4 = v6934;

    // 0x14007456b: lea ecx, [r8 + 1]
    *(bytes<0>*)<sym> = t1332;

    // 0x14007456f: and ecx, edx
    *(bytes<0>*)<sym> = t1333;

    // 0x140074574: shr edx, 0x13
    *(bytes<0>*)<sym> = t1334;

    // 0x140074577: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t1335;
    *(uint8_t*)0x7fff001fedf2 = t1336;
    *(uint8_t*)0x7fff001fedf1 = t1337;
    *(uint8_t*)0x7fff001fedf0 = t1338;
    *(uint32_t*)0x7fff001fedf0 = v6962;

    // 0x14007457a: cmp ecx, ebx
    *(bytes<0>*)<sym> = t1339;

    // 0x140074580: shl edx, 0x13
    *(bytes<0>*)<sym> = t1340;

    // 0x140074583: or edx, ecx
    *(bytes<0>*)<sym> = t1341;

    // 0x140074585: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t1342;
    *(uint8_t*)0x7fff001fede6 = t1343;
    *(uint8_t*)0x7fff001fede5 = t1344;
    *(uint8_t*)0x7fff001fede4 = t1345;
    *(uint8_t*)0x7fff001fede3 = t1346;
    *(uint8_t*)0x7fff001fede2 = t1347;
    *(uint8_t*)0x7fff001fede1 = t1348;
    *(uint64_t*)0x7fff001fede0 = v7002;

    // 0x1400745a6: movzx edx, dl
    *(bytes<0>*)<sym> = t1349;
    *(bytes<0>*)<sym> = t1350;

    // 0x1400745d8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1351;
    *(uint8_t*)0x7fff001fee0e = t1352;
    *(uint8_t*)0x7fff001fee0d = t1353;
    *(uint8_t*)0x7fff001fee0c = t1354;
    *(uint8_t*)0x7fff001fee0b = t1355;
    *(uint8_t*)0x7fff001fee0a = t1356;
    *(uint8_t*)0x7fff001fee09 = t1357;
    *(uint64_t*)0x7fff001fee08 = v7095;

    // 0x140074629: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t1358;
    *(uint8_t*)0x7fff001fedbe = t1359;
    *(uint8_t*)0x7fff001fedbd = t1360;
    *(uint8_t*)0x7fff001fedbc = t1361;
    *(uint8_t*)0x7fff001fedbb = t1362;
    *(uint8_t*)0x7fff001fedba = t1363;
    *(uint8_t*)0x7fff001fedb9 = t1364;
    *(uint64_t*)0x7fff001fedb8 = v7194;

    // 0x140074677: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t1365;
    *(uint8_t*)0x7fff001fee16 = t1366;
    *(uint8_t*)0x7fff001fee15 = t1367;
    *(uint8_t*)0x7fff001fee14 = t1368;
    *(uint8_t*)0x7fff001fee13 = t1369;
    *(uint8_t*)0x7fff001fee12 = t1370;
    *(uint8_t*)0x7fff001fee11 = t1371;
    *(uint64_t*)0x7fff001fee10 = v7285;

    // 0x14007467e: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t1372;
    *(uint8_t*)0x7fff001fee2e = t1373;
    *(uint8_t*)0x7fff001fee2d = t1374;
    *(uint8_t*)0x7fff001fee2c = t1375;
    *(uint8_t*)0x7fff001fee2b = t1376;
    *(uint8_t*)0x7fff001fee2a = t1377;
    *(uint8_t*)0x7fff001fee29 = t1378;
    *(uint64_t*)0x7fff001fee28 = v7300;

    // 0x140074686: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t1379;
    *(uint8_t*)0x7fff001fedde = t1380;
    *(uint8_t*)0x7fff001feddd = t1381;
    *(uint8_t*)0x7fff001feddc = t1382;
    *(uint8_t*)0x7fff001feddb = t1383;
    *(uint8_t*)0x7fff001fedda = t1384;
    *(uint8_t*)0x7fff001fedd9 = t1385;
    *(uint64_t*)0x7fff001fedd8 = v7319;

    // 0x14007468e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t1386;
    *(uint8_t*)0x7fff001fecfe = t1387;
    *(uint8_t*)0x7fff001fecfd = t1388;
    *(uint8_t*)0x7fff001fecfc = t1389;
    *(uint8_t*)0x7fff001fecfb = t1390;
    *(uint8_t*)0x7fff001fecfa = t1391;
    *(uint8_t*)0x7fff001fecf9 = t1392;
    *(uint64_t*)0x7fff001fecf8 = v7334;

    // 0x1400746fa: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007472c: cmp r12, r13
    *(bytes<0>*)<sym> = v7349;

    // 0x140074741: mov dword ptr [r14 + r9], r11d
    *(uint8_t*)0x7fff001fecbb = t1346;
    *(uint8_t*)0x7fff001fecba = t1347;
    *(uint8_t*)0x7fff001fecb9 = t1348;
    *(uint8_t*)0x7fff001fecb8 = t1393;
    *(uint32_t*)0x7fff001fecb8 = v7001;

    // 0x140074745: cmp rdi, r13
    *(bytes<0>*)<sym> = v7404;

    // 0x140074757: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007479d: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400747a4: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400747b1: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400747d3: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140074802: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0xcd;
    *(uint8_t*)0x7fff001fee26 = 0x1f;
    *(uint8_t*)0x7fff001fee25 = 0xcb;
    *(uint8_t*)0x7fff001fee24 = 0xfe;
    *(uint64_t*)0x7fff001fee20 = v7860;

    // 0x14007480c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7775;

    // 0x1400748aa: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xcd;
    *(uint8_t*)0x7fff001fed26 = 0x1f;
    *(uint8_t*)0x7fff001fed25 = 0xcb;
    *(uint8_t*)0x7fff001fed24 = 0xfe;
    *(uint8_t*)0x7fff001fed23 = 0x8e;
    *(uint8_t*)0x7fff001fed22 = 0x41;
    *(uint8_t*)0x7fff001fed21 = 0x2e;
    *(uint64_t*)0x7fff001fed20 = v8067;

    // 0x1400748be: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t1394;
    *(uint8_t*)0x7fff001fed1e = t1395;
    *(uint8_t*)0x7fff001fed1d = t1396;
    *(uint8_t*)0x7fff001fed1c = t1397;
    *(uint8_t*)0x7fff001fed1b = t1398;
    *(uint8_t*)0x7fff001fed1a = t1399;
    *(uint8_t*)0x7fff001fed19 = t1400;
    *(uint64_t*)0x7fff001fed18 = v7963;

    // 0x1400748dc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140074920: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140074933: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7769;

    // 0x140074965: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14007496d: and r14d, r10d
    *(bytes<0>*)<sym> = t1401;

    // 0x140074995: and r14d, eax
    *(bytes<0>*)<sym> = t1402;

    // 0x140074998: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t1403;
    *(uint8_t*)0x7fff001fee06 = t1404;
    *(uint8_t*)0x7fff001fee05 = t1405;
    *(uint8_t*)0x7fff001fee04 = t1406;
    *(uint8_t*)0x7fff001fee03 = t1407;
    *(uint8_t*)0x7fff001fee02 = t1408;
    *(uint8_t*)0x7fff001fee01 = t1409;
    *(uint64_t*)0x7fff001fee00 = v8362;

    // 0x1400749bc: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t1410;
    *(uint8_t*)0x7fff001fed16 = t1411;
    *(uint8_t*)0x7fff001fed15 = t1412;
    *(uint8_t*)0x7fff001fed14 = t1413;
    *(uint8_t*)0x7fff001fed13 = t1414;
    *(uint8_t*)0x7fff001fed12 = t1415;
    *(uint8_t*)0x7fff001fed11 = t1416;
    *(uint64_t*)0x7fff001fed10 = v8421;

    // 0x140074b1a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xc4;
    *(uint8_t*)0x7fff001fed3e = 0xa0;
    *(uint8_t*)0x7fff001fed3d = 0x15;
    *(uint8_t*)0x7fff001fed3c = 0xe2;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0xe;
    *(uint8_t*)0x7fff001fed39 = 0x5a;
    *(uint64_t*)0x7fff001fed38 = v8824;

    // 0x140074b3a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8870;

    // 0x140074b96: and r10d, edx
    *(bytes<0>*)<sym> = t1417;

    // 0x140074b99: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t1418;
    *(uint8_t*)0x7fff001fedc6 = t1419;
    *(uint8_t*)0x7fff001fedc5 = t1420;
    *(uint8_t*)0x7fff001fedc4 = t1421;
    *(uint8_t*)0x7fff001fedc3 = t1422;
    *(uint8_t*)0x7fff001fedc2 = t1423;
    *(uint8_t*)0x7fff001fedc1 = t1424;
    *(uint64_t*)0x7fff001fedc0 = v8975;

    // 0x140074bab: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t1425;
    *(uint8_t*)0x7fff001fed2e = t1426;
    *(uint8_t*)0x7fff001fed2d = t1427;
    *(uint8_t*)0x7fff001fed2c = t1428;
    *(uint8_t*)0x7fff001fed2b = t1429;
    *(uint8_t*)0x7fff001fed2a = t1430;
    *(uint8_t*)0x7fff001fed29 = t1431;
    *(uint64_t*)0x7fff001fed28 = v9004;

    // 0x140074c19: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t1432;
    *(uint8_t*)0x7fff001fed36 = t1433;
    *(uint8_t*)0x7fff001fed35 = t1434;
    *(uint8_t*)0x7fff001fed34 = t1435;
    *(uint8_t*)0x7fff001fed33 = t1436;
    *(uint8_t*)0x7fff001fed32 = t1437;
    *(uint8_t*)0x7fff001fed31 = t1438;
    *(uint64_t*)0x7fff001fed30 = v9139;

    // 0x140074c58: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1439;
    *(uint8_t*)0x7fff001fee0e = t1440;
    *(uint8_t*)0x7fff001fee0d = t1441;
    *(uint8_t*)0x7fff001fee0c = t1442;
    *(uint8_t*)0x7fff001fee0b = t1443;
    *(uint8_t*)0x7fff001fee0a = t1444;
    *(uint8_t*)0x7fff001fee09 = t1445;
    *(uint64_t*)0x7fff001fee08 = v9233;

    // 0x140074c78: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1446;
    *(uint8_t*)0x7fff001fed46 = t1447;
    *(uint8_t*)0x7fff001fed45 = t1448;
    *(uint8_t*)0x7fff001fed44 = t1449;
    *(uint8_t*)0x7fff001fed43 = t1450;
    *(uint8_t*)0x7fff001fed42 = t1451;
    *(uint8_t*)0x7fff001fed41 = t1452;
    *(uint64_t*)0x7fff001fed40 = v9270;

    // 0x140074cff: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t1453;
    *(uint8_t*)0x7fff001fee2e = t1454;
    *(uint8_t*)0x7fff001fee2d = t1455;
    *(uint8_t*)0x7fff001fee2c = t1456;
    *(uint8_t*)0x7fff001fee2b = t1457;
    *(uint8_t*)0x7fff001fee2a = t1458;
    *(uint8_t*)0x7fff001fee29 = t1459;
    *(uint64_t*)0x7fff001fee28 = v9418;

    // 0x140074d09: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t1460;
    *(uint8_t*)0x7fff001fedfe = t1461;
    *(uint8_t*)0x7fff001fedfd = t1462;
    *(uint8_t*)0x7fff001fedfc = t1463;
    *(uint8_t*)0x7fff001fedfb = t1464;
    *(uint8_t*)0x7fff001fedfa = t1465;
    *(uint8_t*)0x7fff001fedf9 = t1466;
    *(uint64_t*)0x7fff001fedf8 = v9435;

    // 0x140074ddd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1467;
    *(uint8_t*)0x7fff001fed96 = t1468;
    *(uint8_t*)0x7fff001fed95 = t1469;
    *(uint8_t*)0x7fff001fed94 = t1470;
    *(uint8_t*)0x7fff001fed93 = t1471;
    *(uint8_t*)0x7fff001fed92 = t1472;
    *(uint8_t*)0x7fff001fed91 = t1473;
    *(uint64_t*)0x7fff001fed90 = v9680;

    // 0x140074e66: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t1474;
    *(uint8_t*)0x7fff001fed86 = t1475;
    *(uint8_t*)0x7fff001fed85 = t1476;
    *(uint8_t*)0x7fff001fed84 = t1477;
    *(uint8_t*)0x7fff001fed83 = t1478;
    *(uint8_t*)0x7fff001fed82 = t1479;
    *(uint8_t*)0x7fff001fed81 = t1480;
    *(uint64_t*)0x7fff001fed80 = v9871;

    // 0x140074e71: xor r12d, esi
    *(bytes<0>*)<sym> = t1481;

    // 0x140074e97: xor eax, 0xa64ecf7c
    *(bytes<0>*)<sym> = t1482;

    // 0x140074ea3: add edx, eax
    *(bytes<0>*)<sym> = t1483;

    // 0x140074ea5: add edx, 0x33fa8e17
    *(bytes<0>*)<sym> = t1484;

    // 0x140074eae: add r8d, 0x33fa8e17
    *(bytes<0>*)<sym> = t1485;

    // 0x140074eba: and edx, eax
    *(bytes<0>*)<sym> = t1486;

    // 0x140074ebc: shr r8d, 0x13
    *(bytes<0>*)<sym> = t1487;

    // 0x140074ec0: cmp edx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t1488;

    // 0x140074ec8: shl r8d, 0x13
    *(bytes<0>*)<sym> = t1489;

    // 0x140074ecc: or r8d, edx
    *(bytes<0>*)<sym> = t1490;

    // 0x140074f79: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t1491;
    *(uint8_t*)0x7fff001fede6 = t1492;
    *(uint8_t*)0x7fff001fede5 = t1493;
    *(uint8_t*)0x7fff001fede4 = t1494;
    *(uint8_t*)0x7fff001fede3 = t1495;
    *(uint8_t*)0x7fff001fede2 = t1496;
    *(uint8_t*)0x7fff001fede1 = t1497;
    *(uint64_t*)0x7fff001fede0 = v10229;

    // 0x140074f8d: and eax, ecx
    *(bytes<0>*)<sym> = t1498;

    // 0x140074f8f: add eax, eax
    *(bytes<0>*)<sym> = t1499;

    // 0x140074f91: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t1500;

    // 0x140074f96: sub edi, eax
    *(bytes<0>*)<sym> = t1501;

    // 0x140074f9f: and eax, edx
    *(bytes<0>*)<sym> = t1502;

    // 0x140074fa1: and ecx, edx
    *(bytes<0>*)<sym> = t1503;

    // 0x140074fa3: and edi, edx
    *(bytes<0>*)<sym> = t1504;

    // 0x140074fa5: shr esi, 0x1f
    *(bytes<0>*)<sym> = t1505;

    // 0x140074fa8: cmp ecx, eax
    *(bytes<0>*)<sym> = t1506;

    // 0x140074fac: adc eax, 0
    *(bytes<0>*)<sym> = t1507;

    // 0x140074faf: cmp ecx, edi
    *(bytes<0>*)<sym> = t1508;

    // 0x140074fb3: sbb ecx, 0
    *(bytes<0>*)<sym> = t1509;

    // 0x140074fc0: cmp esi, eax
    *(bytes<0>*)<sym> = t1510;

    // 0x140074fc5: cmp eax, ecx
    *(bytes<0>*)<sym> = t1511;

    // 0x140074fca: movzx eax, dl
    *(bytes<0>*)<sym> = t1512;
    *(bytes<0>*)<sym> = t1513;

    // 0x140074fe5: mov esi, eax
    *(bytes<0>*)<sym> = t1514;

    // 0x140074fe7: xor esi, 0x15fc515f
    *(bytes<0>*)<sym> = t1515;

    // 0x140074fed: add esi, 0x48103f
    *(bytes<0>*)<sym> = t1516;

    // 0x140074ffa: mov edx, eax
    *(bytes<0>*)<sym> = t1514;

    // 0x140075006: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t1517;

    // 0x140075017: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t1518;
    *(uint8_t*)0x7fff001fee1e = t1519;
    *(uint8_t*)0x7fff001fee1d = t1520;
    *(uint8_t*)0x7fff001fee1c = t1521;
    *(uint8_t*)0x7fff001fee1b = t1522;
    *(uint8_t*)0x7fff001fee1a = t1523;
    *(uint8_t*)0x7fff001fee19 = t1524;
    *(uint64_t*)0x7fff001fee18 = v10421;

    // 0x14007501f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1525;
    *(uint8_t*)0x7fff001fed9e = t1526;
    *(uint8_t*)0x7fff001fed9d = t1527;
    *(uint8_t*)0x7fff001fed9c = t1528;
    *(uint8_t*)0x7fff001fed9b = t1529;
    *(uint8_t*)0x7fff001fed9a = t1530;
    *(uint8_t*)0x7fff001fed99 = t1531;
    *(uint64_t*)0x7fff001fed98 = v10501;

    // 0x140075034: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t1532;
    *(uint8_t*)0x7fff001fedae = t1533;
    *(uint8_t*)0x7fff001fedad = t1534;
    *(uint8_t*)0x7fff001fedac = t1535;
    *(uint8_t*)0x7fff001fedab = t1536;
    *(uint8_t*)0x7fff001fedaa = t1537;
    *(uint8_t*)0x7fff001feda9 = t1538;
    *(uint64_t*)0x7fff001feda8 = v10518;

    // 0x14007503b: mov r8d, edx
    *(bytes<0>*)<sym> = t1517;

    // 0x140075048: shr r9d, 5
    *(bytes<0>*)<sym> = t1539;

    // 0x140075058: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140075060: cmp bl, al
    *(bytes<0>*)<sym> = t1540;

    // 0x14007506c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10629;

    // 0x1400750a7: mov ecx, r10d
    *(bytes<0>*)<sym> = t1541;

    // 0x1400750b7: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t1542;

    // 0x1400750be: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t1543;

    // 0x1400750d1: xor edx, 0xe9607b8e
    *(bytes<0>*)<sym> = t1544;

    // 0x1400750d7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t1545;
    *(uint8_t*)0x7fff001fed5e = t1546;
    *(uint8_t*)0x7fff001fed5d = t1547;
    *(uint8_t*)0x7fff001fed5c = t1548;
    *(uint8_t*)0x7fff001fed5b = t1549;
    *(uint8_t*)0x7fff001fed5a = t1550;
    *(uint8_t*)0x7fff001fed59 = t1551;
    *(uint64_t*)0x7fff001fed58 = v10737;

    // 0x1400750de: lea esi, [rdx + 0x2f4e5840]
    *(bytes<0>*)<sym> = t1552;

    // 0x1400750e4: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = t1553;
    *(uint8_t*)0x7fff001fed52 = t1554;
    *(uint8_t*)0x7fff001fed51 = t1555;
    *(uint32_t*)0x7fff001fed50 = v10755;

    // 0x1400750ef: and esi, edx
    *(bytes<0>*)<sym> = t1556;

    // 0x1400750f1: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = t1557;
    *(uint8_t*)0x7fff001fed4a = t1558;
    *(uint8_t*)0x7fff001fed49 = t1559;
    *(uint32_t*)0x7fff001fed48 = v10767;

    // 0x1400750f7: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t1560;
    *(uint8_t*)0x7fff001fed66 = t1561;
    *(uint8_t*)0x7fff001fed65 = t1562;
    *(uint8_t*)0x7fff001fed64 = t1563;
    *(uint8_t*)0x7fff001fed63 = t1564;
    *(uint8_t*)0x7fff001fed62 = t1565;
    *(uint8_t*)0x7fff001fed61 = t1566;
    *(uint64_t*)0x7fff001fed60 = v10666;

    // 0x1400750fe: mov ebx, edi
    *(bytes<0>*)<sym> = t1567;

    // 0x140075105: and ebx, esi
    *(bytes<0>*)<sym> = t1568;

    // 0x140075107: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = t1569;
    *(uint8_t*)0x7fff001fedf2 = t1570;
    *(uint8_t*)0x7fff001fedf1 = t1571;
    *(uint8_t*)0x7fff001fedf0 = t1572;
    *(uint32_t*)0x7fff001fedf0 = v10798;

    // 0x14007510a: mov ebx, edi
    *(bytes<0>*)<sym> = t1567;

    // 0x140075112: and ebx, r12d
    *(bytes<0>*)<sym> = t1573;

    // 0x140075115: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = t1574;
    *(uint8_t*)0x7fff001fedf6 = t1575;
    *(uint8_t*)0x7fff001fedf5 = t1576;
    *(uint8_t*)0x7fff001fedf4 = t1577;
    *(uint32_t*)0x7fff001fedf4 = v10818;

    // 0x140075118: xor r14d, 0x60c5cac1
    *(bytes<0>*)<sym> = t1578;

    // 0x14007511f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t1579;
    *(uint8_t*)0x7fff001fee2e = t1580;
    *(uint8_t*)0x7fff001fee2d = t1581;
    *(uint8_t*)0x7fff001fee2c = t1582;
    *(uint8_t*)0x7fff001fee2b = t1583;
    *(uint8_t*)0x7fff001fee2a = t1584;
    *(uint8_t*)0x7fff001fee29 = t1585;
    *(uint64_t*)0x7fff001fee28 = v10834;

    // 0x140075123: lea edi, [r14 + 0x6dda29e4]
    *(bytes<0>*)<sym> = t1586;

    // 0x14007512c: and ebx, edx
    *(bytes<0>*)<sym> = t1587;

    // 0x14007512e: mov edx, eax
    *(bytes<0>*)<sym> = t1588;

    // 0x140075130: and edx, esi
    *(bytes<0>*)<sym> = t1589;

    // 0x140075138: mov esi, eax
    *(bytes<0>*)<sym> = t1588;

    // 0x14007513a: and esi, r12d
    *(bytes<0>*)<sym> = t1590;

    // 0x140075148: cmp r11b, r13b
    *(bytes<0>*)<sym> = t1591;

    // 0x14007514e: mov r11d, ecx
    *(bytes<0>*)<sym> = t1592;

    // 0x140075154: cmp r15b, r8b
    *(bytes<0>*)<sym> = t1593;

    // 0x14007515e: cmp r15b, r10b
    *(bytes<0>*)<sym> = t1594;

    // 0x140075171: mov r8d, r9d
    *(bytes<0>*)<sym> = t1595;

    // 0x140075174: shr r8d, cl
    *(bytes<0>*)<sym> = t1596;

    // 0x14007517a: and ecx, r9d
    *(bytes<0>*)<sym> = t1597;

    // 0x14007517d: add ecx, ecx
    *(bytes<0>*)<sym> = t1598;

    // 0x14007517f: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t1599;

    // 0x140075186: sub r10d, ecx
    *(bytes<0>*)<sym> = t1600;

    // 0x14007518c: shr r8d, 0x12
    *(bytes<0>*)<sym> = t1601;

    // 0x140075190: and r8d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t1602;

    // 0x14007519a: and r9d, r11d
    *(bytes<0>*)<sym> = t1603;

    // 0x14007519d: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1604;

    // 0x1400751a0: and r10d, r11d
    *(bytes<0>*)<sym> = t1605;

    // 0x1400751a9: cmp r9d, r10d
    *(bytes<0>*)<sym> = t1606;

    // 0x1400751b1: cmp r9d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1607;

    // 0x1400751bc: sub ecx, r8d
    *(bytes<0>*)<sym> = t1608;

    // 0x1400751c2: shl r9d, 0x13
    *(bytes<0>*)<sym> = t1609;

    // 0x1400751c6: or r9d, r10d
    *(bytes<0>*)<sym> = t1610;

    // 0x1400751cc: and r8d, r14d
    *(bytes<0>*)<sym> = t1611;

    // 0x1400751cf: and r9d, r12d
    *(bytes<0>*)<sym> = t1612;

    // 0x1400751d6: imul eax, r9d
    *(bytes<0>*)<sym> = t1613;

    // 0x1400751dd: imul r9d, esi
    *(bytes<0>*)<sym> = t1614;

    // 0x1400751e1: shr r8d, 0xf
    *(bytes<0>*)<sym> = t1615;

    // 0x1400751e5: shr edx, 0xf
    *(bytes<0>*)<sym> = t1616;

    // 0x1400751e8: imul r11d, edx
    *(bytes<0>*)<sym> = t1617;

    // 0x1400751ec: imul edx, r8d
    *(bytes<0>*)<sym> = t1618;

    // 0x1400751f0: imul r8d, esi
    *(bytes<0>*)<sym> = t1619;

    // 0x1400751f7: shl r15d, 0xf
    *(bytes<0>*)<sym> = t1620;

    // 0x1400751fe: shl r12d, 0xf
    *(bytes<0>*)<sym> = t1621;

    // 0x140075202: add r12d, r9d
    *(bytes<0>*)<sym> = t1622;

    // 0x140075208: add r12d, r15d
    *(bytes<0>*)<sym> = t1623;

    // 0x14007520b: shr ecx, 0xb
    *(bytes<0>*)<sym> = t1624;

    // 0x14007520e: and ecx, 3
    *(bytes<0>*)<sym> = t1625;

    // 0x140075211: imul ecx, esi
    *(bytes<0>*)<sym> = t1626;

    // 0x140075214: add eax, ecx
    *(bytes<0>*)<sym> = t1627;

    // 0x140075216: add edx, eax
    *(bytes<0>*)<sym> = t1628;

    // 0x140075218: shr r11d, 0xf
    *(bytes<0>*)<sym> = t1629;

    // 0x14007521c: add r11d, edx
    *(bytes<0>*)<sym> = t1630;

    // 0x14007521f: shr r8d, 0xf
    *(bytes<0>*)<sym> = t1631;

    // 0x140075223: add r8d, r11d
    *(bytes<0>*)<sym> = t1632;

    // 0x140075233: mov ecx, r14d
    *(bytes<0>*)<sym> = t1633;

    // 0x140075240: and r10d, esi
    *(bytes<0>*)<sym> = t1634;

    // 0x140075247: add eax, r12d
    *(bytes<0>*)<sym> = t1635;

    // 0x14007524a: add eax, 0x6dda29e4
    *(bytes<0>*)<sym> = t1636;

    // 0x140075252: and edx, esi
    *(bytes<0>*)<sym> = t1637;

    // 0x140075256: and esi, r13d
    *(bytes<0>*)<sym> = t1638;

    // 0x14007525f: shr edi, 0x13
    *(bytes<0>*)<sym> = t1639;

    // 0x140075265: shr r15d, 0x13
    *(bytes<0>*)<sym> = t1640;

    // 0x14007526b: cmp r9d, r10d
    *(bytes<0>*)<sym> = t1641;

    // 0x140075272: add esi, r8d
    *(bytes<0>*)<sym> = t1642;

    // 0x140075278: cmp r10d, edx
    *(bytes<0>*)<sym> = t1643;

    // 0x14007527f: add r8d, esi
    *(bytes<0>*)<sym> = t1644;

    // 0x140075282: shl r8d, 0xb
    *(bytes<0>*)<sym> = t1645;

    // 0x140075286: mov dword ptr [rbp - 8], r12d
    *(uint8_t*)0x7fff001fee2b = t1646;
    *(uint8_t*)0x7fff001fee2a = t1647;
    *(uint8_t*)0x7fff001fee29 = t1648;
    *(uint32_t*)0x7fff001fee28 = v11394;

    // 0x14007528a: cmp r12d, ebx
    *(bytes<0>*)<sym> = t1649;

    // 0x140075291: add r15d, r8d
    *(bytes<0>*)<sym> = t1650;

    // 0x140075294: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t1651;
    *(uint8_t*)0x7fff001fed06 = t1652;
    *(uint8_t*)0x7fff001fed05 = t1653;
    *(uint8_t*)0x7fff001fed04 = t1654;
    *(uint8_t*)0x7fff001fed03 = t1655;
    *(uint8_t*)0x7fff001fed02 = t1656;
    *(uint8_t*)0x7fff001fed01 = t1657;
    *(uint64_t*)0x7fff001fed00 = v11514;

    // 0x14007529e: shl edi, 0x13
    *(bytes<0>*)<sym> = t1658;

    // 0x1400752a1: or edi, r12d
    *(bytes<0>*)<sym> = t1659;

    // 0x1400752a4: shr edi, cl
    *(bytes<0>*)<sym> = t1660;

    // 0x1400752a6: lea esi, [rdi + rax]
    *(bytes<0>*)<sym> = t1661;

    // 0x1400752a9: and eax, edi
    *(bytes<0>*)<sym> = t1662;

    // 0x1400752ab: add eax, eax
    *(bytes<0>*)<sym> = t1663;

    // 0x1400752ad: mov ecx, r14d
    *(bytes<0>*)<sym> = t1633;

    // 0x1400752c2: shl edx, cl
    *(bytes<0>*)<sym> = t1664;

    // 0x1400752c6: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t1665;
    *(uint8_t*)0x7fff001fee22 = t1666;
    *(uint8_t*)0x7fff001fee21 = t1667;
    *(uint32_t*)0x7fff001fee20 = v11559;

    // 0x1400752c9: sub ecx, eax
    *(bytes<0>*)<sym> = t1668;

    // 0x1400752d6: and eax, r12d
    *(bytes<0>*)<sym> = t1669;

    // 0x1400752d9: and r12d, edx
    *(bytes<0>*)<sym> = t1670;

    // 0x1400752e6: and esi, ecx
    *(bytes<0>*)<sym> = t1671;

    // 0x1400752ee: and edx, ecx
    *(bytes<0>*)<sym> = t1672;

    // 0x1400752f8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1673;
    *(uint8_t*)0x7fff001fedd6 = t1674;
    *(uint8_t*)0x7fff001fedd5 = t1675;
    *(uint8_t*)0x7fff001fedd4 = t1676;
    *(uint8_t*)0x7fff001fedd3 = t1677;
    *(uint8_t*)0x7fff001fedd2 = t1678;
    *(uint8_t*)0x7fff001fedd1 = t1679;
    *(uint64_t*)0x7fff001fedd0 = v11656;

    // 0x1400752fc: shr ebx, 0x12
    *(bytes<0>*)<sym> = t1680;

    // 0x140075301: and ecx, esi
    *(bytes<0>*)<sym> = t1681;

    // 0x140075303: imul ecx, edx
    *(bytes<0>*)<sym> = t1682;

    // 0x140075306: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t1683;
    *(uint8_t*)0x7fff001fedea = t1684;
    *(uint8_t*)0x7fff001fede9 = t1685;
    *(uint8_t*)0x7fff001fede8 = t1686;
    *(uint32_t*)0x7fff001fede8 = v11713;

    // 0x14007530b: mov dword ptr [rbp - 0xc8], r9d
    *(uint8_t*)0x7fff001fed6b = t1687;
    *(uint8_t*)0x7fff001fed6a = t1688;
    *(uint8_t*)0x7fff001fed69 = t1689;
    *(uint32_t*)0x7fff001fed68 = v11660;

    // 0x140075312: imul edx, r9d
    *(bytes<0>*)<sym> = t1690;

    // 0x140075316: shr eax, 9
    *(bytes<0>*)<sym> = t1691;

    // 0x14007531c: imul r13d, r9d
    *(bytes<0>*)<sym> = t1692;

    // 0x140075323: shl esi, 9
    *(bytes<0>*)<sym> = t1693;

    // 0x140075326: shr r12d, 9
    *(bytes<0>*)<sym> = t1694;

    // 0x14007532a: imul ecx, r12d
    *(bytes<0>*)<sym> = t1695;

    // 0x140075334: shl r14d, 9
    *(bytes<0>*)<sym> = t1696;

    // 0x140075338: add r14d, edx
    *(bytes<0>*)<sym> = t1697;

    // 0x14007533e: add r14d, esi
    *(bytes<0>*)<sym> = t1698;

    // 0x140075346: and r9d, ecx
    *(bytes<0>*)<sym> = t1699;

    // 0x140075349: mov dword ptr [rbp - 0x144], r9d
    *(uint8_t*)0x7fff001fecef = t1700;
    *(uint8_t*)0x7fff001fecee = t1701;
    *(uint8_t*)0x7fff001feced = t1702;
    *(uint8_t*)0x7fff001fecec = t1703;
    *(uint32_t*)0x7fff001fecec = v11811;

    // 0x140075350: and ecx, r14d
    *(bytes<0>*)<sym> = t1704;

    // 0x140075353: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = t1705;
    *(uint8_t*)0x7fff001fed0a = t1706;
    *(uint8_t*)0x7fff001fed09 = t1707;
    *(uint32_t*)0x7fff001fed08 = v11826;

    // 0x14007535c: and r14d, r11d
    *(bytes<0>*)<sym> = t1708;

    // 0x14007535f: add r14d, r14d
    *(bytes<0>*)<sym> = t1709;

    // 0x140075365: mov dword ptr [rbp - 0x44], r11d
    *(uint8_t*)0x7fff001fedef = t1710;
    *(uint8_t*)0x7fff001fedee = t1711;
    *(uint8_t*)0x7fff001feded = t1712;
    *(uint8_t*)0x7fff001fedec = t1713;
    *(uint32_t*)0x7fff001fedec = v11623;

    // 0x140075369: sub r15d, r14d
    *(bytes<0>*)<sym> = t1714;

    // 0x14007536c: imul ebx, eax
    *(bytes<0>*)<sym> = t1715;

    // 0x140075378: and r11d, esi
    *(bytes<0>*)<sym> = t1716;

    // 0x14007537e: and r14d, esi
    *(bytes<0>*)<sym> = t1717;

    // 0x140075381: imul eax, r12d
    *(bytes<0>*)<sym> = t1718;

    // 0x140075385: shr r10d, 9
    *(bytes<0>*)<sym> = t1719;

    // 0x140075389: mov dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001fee23 = t1720;
    *(uint8_t*)0x7fff001fee22 = t1721;
    *(uint8_t*)0x7fff001fee21 = t1722;
    *(uint32_t*)0x7fff001fee20 = v11910;

    // 0x140075390: shr esi, 0x1b
    *(bytes<0>*)<sym> = t1723;

    // 0x140075393: imul esi, ecx
    *(bytes<0>*)<sym> = t1724;

    // 0x140075396: shr r13d, 9
    *(bytes<0>*)<sym> = t1725;

    // 0x14007539c: cmp edx, r9d
    *(bytes<0>*)<sym> = t1726;

    // 0x1400753a2: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t1727;

    // 0x1400753af: shr edx, 0x12
    *(bytes<0>*)<sym> = t1728;

    // 0x1400753b9: lea ecx, [rdx + r9*2]
    *(bytes<0>*)<sym> = t1729;

    // 0x1400753c0: shr edi, 0x12
    *(bytes<0>*)<sym> = t1730;

    // 0x1400753c3: and edi, ecx
    *(bytes<0>*)<sym> = t1731;

    // 0x1400753c8: shr edx, 0x12
    *(bytes<0>*)<sym> = t1732;

    // 0x1400753cb: shr r8d, 0x13
    *(bytes<0>*)<sym> = t1733;

    // 0x1400753cf: cmp r11d, r14d
    *(bytes<0>*)<sym> = t1734;

    // 0x1400753d6: cmp r11d, r10d
    *(bytes<0>*)<sym> = t1735;

    // 0x1400753dd: sub r8d, edi
    *(bytes<0>*)<sym> = t1736;

    // 0x1400753e0: lea ecx, [rdx + r8*2]
    *(bytes<0>*)<sym> = t1737;

    // 0x1400753e9: and edi, ecx
    *(bytes<0>*)<sym> = t1738;

    // 0x1400753eb: imul edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t1739;

    // 0x1400753f6: and edi, 0x3fff
    *(bytes<0>*)<sym> = t1740;

    // 0x1400753ff: shr r14d, 9
    *(bytes<0>*)<sym> = t1741;

    // 0x140075403: imul r14d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1742;

    // 0x140075408: imul edi, r12d
    *(bytes<0>*)<sym> = t1743;

    // 0x14007540c: add ebx, esi
    *(bytes<0>*)<sym> = t1744;

    // 0x14007540e: add ebx, edi
    *(bytes<0>*)<sym> = t1745;

    // 0x140075410: add ebx, r14d
    *(bytes<0>*)<sym> = t1746;

    // 0x140075413: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1747;

    // 0x140075416: add eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1748;

    // 0x140075419: add eax, r13d
    *(bytes<0>*)<sym> = t1749;

    // 0x14007541c: shl ebx, 9
    *(bytes<0>*)<sym> = t1750;

    // 0x140075425: cmp esi, dword ptr [rbp - 0x144]
    *(bytes<0>*)<sym> = t1751;

    // 0x14007542b: adc eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1752;

    // 0x140075431: add eax, edx
    *(bytes<0>*)<sym> = t1753;

    // 0x140075433: add eax, ebx
    *(bytes<0>*)<sym> = t1754;

    // 0x140075438: shl r10d, 0x12
    *(bytes<0>*)<sym> = t1755;

    // 0x14007543c: or r10d, esi
    *(bytes<0>*)<sym> = t1756;

    // 0x140075441: and eax, ecx
    *(bytes<0>*)<sym> = t1757;

    // 0x140075443: add r15d, r10d
    *(bytes<0>*)<sym> = t1758;

    // 0x140075449: add r10d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t1759;

    // 0x140075452: and esi, edx
    *(bytes<0>*)<sym> = t1760;

    // 0x140075457: and ebx, edx
    *(bytes<0>*)<sym> = t1761;

    // 0x140075463: shr edi, 1
    *(bytes<0>*)<sym> = t1762;

    // 0x140075465: and r10d, edx
    *(bytes<0>*)<sym> = t1763;

    // 0x14007546e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t1764;

    // 0x140075475: cmp r10d, esi
    *(bytes<0>*)<sym> = t1765;

    // 0x14007547c: sub edi, eax
    *(bytes<0>*)<sym> = t1766;

    // 0x140075480: shl edx, 0x13
    *(bytes<0>*)<sym> = t1767;

    // 0x140075483: or edx, ebx
    *(bytes<0>*)<sym> = t1768;

    // 0x140075485: shr edx, cl
    *(bytes<0>*)<sym> = t1769;

    // 0x140075487: lea ecx, [rdx + r15]
    *(bytes<0>*)<sym> = t1770;

    // 0x14007548b: and r15d, edx
    *(bytes<0>*)<sym> = t1771;

    // 0x14007548e: add r15d, r15d
    *(bytes<0>*)<sym> = t1772;

    // 0x140075493: sub ecx, r15d
    *(bytes<0>*)<sym> = t1773;

    // 0x140075498: shr eax, 0x12
    *(bytes<0>*)<sym> = t1774;

    // 0x14007549b: lea r8d, [rax + rdi*2]
    *(bytes<0>*)<sym> = t1775;

    // 0x1400754a1: shr edx, 0x12
    *(bytes<0>*)<sym> = t1776;

    // 0x1400754a4: and edx, r8d
    *(bytes<0>*)<sym> = t1777;

    // 0x1400754a7: and esi, r12d
    *(bytes<0>*)<sym> = t1778;

    // 0x1400754aa: shr eax, 0x13
    *(bytes<0>*)<sym> = t1779;

    // 0x1400754ad: and ecx, r12d
    *(bytes<0>*)<sym> = t1780;

    // 0x1400754b0: cmp esi, ecx
    *(bytes<0>*)<sym> = t1781;

    // 0x1400754b6: cmp esi, ebx
    *(bytes<0>*)<sym> = t1782;

    // 0x1400754bb: sub eax, edx
    *(bytes<0>*)<sym> = t1783;

    // 0x1400754bf: shl edx, 0x13
    *(bytes<0>*)<sym> = t1784;

    // 0x1400754c2: or edx, ecx
    *(bytes<0>*)<sym> = t1785;

    // 0x1400754c9: and edi, edx
    *(bytes<0>*)<sym> = t1786;

    // 0x1400754d0: and edx, ecx
    *(bytes<0>*)<sym> = t1787;

    // 0x1400754dd: imul r11d, edx
    *(bytes<0>*)<sym> = t1788;

    // 0x1400754e9: imul ebx, r14d
    *(bytes<0>*)<sym> = t1789;

    // 0x1400754ed: shr edi, 0xf
    *(bytes<0>*)<sym> = t1790;

    // 0x1400754f4: shr r15d, 0xf
    *(bytes<0>*)<sym> = t1791;

    // 0x1400754f8: imul ecx, r15d
    *(bytes<0>*)<sym> = t1792;

    // 0x1400754fc: imul r15d, edi
    *(bytes<0>*)<sym> = t1793;

    // 0x140075500: imul edi, r14d
    *(bytes<0>*)<sym> = t1794;

    // 0x140075506: shl edx, 0xf
    *(bytes<0>*)<sym> = t1795;

    // 0x14007550b: shl esi, 0xf
    *(bytes<0>*)<sym> = t1796;

    // 0x14007550e: add esi, ebx
    *(bytes<0>*)<sym> = t1797;

    // 0x140075513: add esi, edx
    *(bytes<0>*)<sym> = t1798;

    // 0x14007551a: and r8d, edx
    *(bytes<0>*)<sym> = t1799;

    // 0x14007551d: and edx, esi
    *(bytes<0>*)<sym> = t1800;

    // 0x140075529: add esi, edx
    *(bytes<0>*)<sym> = t1801;

    // 0x14007552b: add esi, 0x2f4e5840
    *(bytes<0>*)<sym> = t1802;

    // 0x140075531: and esi, r12d
    *(bytes<0>*)<sym> = t1803;

    // 0x140075534: shr eax, 0xb
    *(bytes<0>*)<sym> = t1804;

    // 0x140075537: and eax, 3
    *(bytes<0>*)<sym> = t1805;

    // 0x14007553a: imul eax, r14d
    *(bytes<0>*)<sym> = t1806;

    // 0x140075545: shr r14d, 0x13
    *(bytes<0>*)<sym> = t1807;

    // 0x14007554c: shr edx, 0x13
    *(bytes<0>*)<sym> = t1808;

    // 0x14007554f: shr edi, 0xf
    *(bytes<0>*)<sym> = t1809;

    // 0x140075552: shr ecx, 0xf
    *(bytes<0>*)<sym> = t1810;

    // 0x140075558: cmp ebx, r8d
    *(bytes<0>*)<sym> = t1811;

    // 0x140075561: cmp r8d, r10d
    *(bytes<0>*)<sym> = t1812;

    // 0x140075567: add eax, r11d
    *(bytes<0>*)<sym> = t1813;

    // 0x14007556a: add eax, r15d
    *(bytes<0>*)<sym> = t1814;

    // 0x14007556d: add eax, edi
    *(bytes<0>*)<sym> = t1815;

    // 0x14007556f: add eax, ecx
    *(bytes<0>*)<sym> = t1816;

    // 0x140075571: add eax, r9d
    *(bytes<0>*)<sym> = t1817;

    // 0x140075574: add eax, ebx
    *(bytes<0>*)<sym> = t1818;

    // 0x140075576: shl eax, 0xb
    *(bytes<0>*)<sym> = t1819;

    // 0x140075579: cmp esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1820;

    // 0x140075583: add edx, eax
    *(bytes<0>*)<sym> = t1821;

    // 0x140075585: shl edx, 0x13
    *(bytes<0>*)<sym> = t1822;

    // 0x140075588: or edx, esi
    *(bytes<0>*)<sym> = t1823;

    // 0x14007558e: shr edx, cl
    *(bytes<0>*)<sym> = t1824;

    // 0x140075599: and eax, ecx
    *(bytes<0>*)<sym> = t1825;

    // 0x14007559b: add eax, eax
    *(bytes<0>*)<sym> = t1826;

    // 0x14007559d: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t1827;

    // 0x1400755a5: sub esi, eax
    *(bytes<0>*)<sym> = t1828;

    // 0x1400755ac: and ecx, eax
    *(bytes<0>*)<sym> = t1829;

    // 0x1400755ae: and esi, eax
    *(bytes<0>*)<sym> = t1830;

    // 0x1400755b5: shr edx, 0x1f
    *(bytes<0>*)<sym> = t1831;

    // 0x1400755ba: cmp r8d, ecx
    *(bytes<0>*)<sym> = t1832;

    // 0x1400755c1: add edx, edi
    *(bytes<0>*)<sym> = t1833;

    // 0x1400755c3: cmp ecx, esi
    *(bytes<0>*)<sym> = t1834;

    // 0x1400755c7: sbb eax, 0
    *(bytes<0>*)<sym> = t1835;

    // 0x1400755d4: test edx, edx
    *(bytes<0>*)<sym> = v12982;

    // 0x1400755dc: cmp edx, eax
    *(bytes<0>*)<sym> = t1836;

    // 0x1400755f1: movzx ecx, dil
    *(bytes<0>*)<sym> = t1837;
    *(bytes<0>*)<sym> = t1838;

    // 0x1400756e3: and ecx, ebx
    *(bytes<0>*)<sym> = t1839;

    // 0x1400756eb: and esi, ebx
    *(bytes<0>*)<sym> = t1840;

    // 0x1400756f4: and edi, ebx
    *(bytes<0>*)<sym> = t1841;

    // 0x1400756f6: shr edx, 0x1f
    *(bytes<0>*)<sym> = t1842;

    // 0x1400756f9: cmp esi, ecx
    *(bytes<0>*)<sym> = t1843;

    // 0x140075700: adc ecx, 0
    *(bytes<0>*)<sym> = t1844;

    // 0x140075703: cmp esi, edi
    *(bytes<0>*)<sym> = t1845;

    // 0x140075707: sbb edx, 0
    *(bytes<0>*)<sym> = t1846;

    // 0x140075717: cmp r9d, ecx
    *(bytes<0>*)<sym> = t1847;

    // 0x14007572b: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0xcd;
    *(uint8_t*)0x7fff001ff00e = 0x1f;
    *(uint8_t*)0x7fff001ff00d = 0xcb;
    *(uint8_t*)0x7fff001ff00c = 0xfe;
    *(uint8_t*)0x7fff001ff00b = 0x8e;
    *(uint8_t*)0x7fff001ff00a = 0x41;
    *(uint8_t*)0x7fff001ff009 = 0x2e;
    *(uint64_t*)0x7fff001ff008 = v13447;

    // 0x14007572f: cmp ecx, edx
    *(bytes<0>*)<sym> = t1848;

    // 0x14007573c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1849;
    *(uint8_t*)0x7fff001fee46 = t1850;
    *(uint8_t*)0x7fff001fee45 = t1851;
    *(uint8_t*)0x7fff001fee44 = t1852;
    *(uint8_t*)0x7fff001fee43 = t1853;
    *(uint8_t*)0x7fff001fee42 = t1854;
    *(uint8_t*)0x7fff001fee41 = t1855;
    *(uint64_t*)0x7fff001fee40 = v13470;

    // 0x140075747: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1856;
    *(uint8_t*)0x7fff001fee4e = t1857;
    *(uint8_t*)0x7fff001fee4d = t1858;
    *(uint8_t*)0x7fff001fee4c = t1859;
    *(uint8_t*)0x7fff001fee4b = t1860;
    *(uint8_t*)0x7fff001fee4a = t1861;
    *(uint8_t*)0x7fff001fee49 = t1862;
    *(uint64_t*)0x7fff001fee48 = v13483;

    // 0x140075753: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1863;
    *(uint8_t*)0x7fff001fee76 = t1864;
    *(uint8_t*)0x7fff001fee75 = t1865;
    *(uint8_t*)0x7fff001fee74 = t1866;
    *(uint8_t*)0x7fff001fee73 = t1867;
    *(uint8_t*)0x7fff001fee72 = t1868;
    *(uint8_t*)0x7fff001fee71 = t1869;
    *(uint64_t*)0x7fff001fee70 = v13496;

    // 0x14007575f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1870;
    *(uint8_t*)0x7fff001fef2e = t1871;
    *(uint8_t*)0x7fff001fef2d = t1872;
    *(uint8_t*)0x7fff001fef2c = t1873;
    *(uint8_t*)0x7fff001fef2b = t1874;
    *(uint8_t*)0x7fff001fef2a = t1875;
    *(uint8_t*)0x7fff001fef29 = t1876;
    *(uint64_t*)0x7fff001fef28 = v13509;

    // 0x14007576b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1877;
    *(uint8_t*)0x7fff001fef36 = t1878;
    *(uint8_t*)0x7fff001fef35 = t1879;
    *(uint8_t*)0x7fff001fef34 = t1880;
    *(uint8_t*)0x7fff001fef33 = t1881;
    *(uint8_t*)0x7fff001fef32 = t1882;
    *(uint8_t*)0x7fff001fef31 = t1883;
    *(uint64_t*)0x7fff001fef30 = v13522;

    // 0x140075773: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = t1884;
    *(uint8_t*)0x7fff001fef6e = t1885;
    *(uint8_t*)0x7fff001fef6d = t1886;
    *(uint8_t*)0x7fff001fef6c = t1887;
    *(uint8_t*)0x7fff001fef6b = t1888;
    *(uint8_t*)0x7fff001fef6a = t1889;
    *(uint8_t*)0x7fff001fef69 = t1890;
    *(uint64_t*)0x7fff001fef68 = v13329;

    // 0x140075782: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1891;
    *(uint8_t*)0x7fff001fef96 = t1892;
    *(uint8_t*)0x7fff001fef95 = t1893;
    *(uint8_t*)0x7fff001fef94 = t1894;
    *(uint8_t*)0x7fff001fef93 = t1895;
    *(uint8_t*)0x7fff001fef92 = t1896;
    *(uint8_t*)0x7fff001fef91 = t1897;
    *(uint64_t*)0x7fff001fef90 = v13546;

    // 0x140075790: movzx eax, bl
    *(bytes<0>*)<sym> = t1898;
    *(bytes<0>*)<sym> = t1899;

    // 0x140075860: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1900;
    *(uint8_t*)0x7fff001fefb6 = t1901;
    *(uint8_t*)0x7fff001fefb5 = t1902;
    *(uint8_t*)0x7fff001fefb4 = t1903;
    *(uint8_t*)0x7fff001fefb3 = t1904;
    *(uint8_t*)0x7fff001fefb2 = t1905;
    *(uint8_t*)0x7fff001fefb1 = t1906;
    *(uint64_t*)0x7fff001fefb0 = v13808;

    // 0x14007593a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1907;
    *(uint8_t*)0x7fff001fefde = t1908;
    *(uint8_t*)0x7fff001fefdd = t1909;
    *(uint8_t*)0x7fff001fefdc = t1910;
    *(uint8_t*)0x7fff001fefdb = t1911;
    *(uint8_t*)0x7fff001fefda = t1912;
    *(uint8_t*)0x7fff001fefd9 = t1913;
    *(uint64_t*)0x7fff001fefd8 = v14049;

    // 0x14007594c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xef;
    *(uint8_t*)0x7fff001fefe5 = 0x55;
    *(uint8_t*)0x7fff001fefe4 = 0x48;
    *(uint8_t*)0x7fff001fefe3 = 0xfa;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0x81;
    *(uint64_t*)0x7fff001fefe0 = v14068;

    // 0x140075968: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1914;
    *(uint8_t*)0x7fff001fefee = t1915;
    *(uint8_t*)0x7fff001fefed = t1916;
    *(uint8_t*)0x7fff001fefec = t1917;
    *(uint8_t*)0x7fff001fefeb = t1918;
    *(uint8_t*)0x7fff001fefea = t1919;
    *(uint8_t*)0x7fff001fefe9 = t1920;
    *(uint64_t*)0x7fff001fefe8 = v14091;

    // 0x1404269a6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1404269ab;

    // 0x1404269b3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1404269b7;

    // 0xcd1fcbfe8e412eff: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1921;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1921;

    // 0xcd1fcbfe8e412f01: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1922;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1922;

    // 0xcd1fcbfe8e412f03: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1923;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1923;

    // 0xcd1fcbfe8e412f05: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1924;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1924;

    // 0xcd1fcbfe8e412f07: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1925;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1925;

    // 0xcd1fcbfe8e412f09: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1926;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1926;

    // 0xcd1fcbfe8e412f0b: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1927;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1927;

    // 0xcd1fcbfe8e412f0d: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1928;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1928;

    // 0xcd1fcbfe8e412f0f: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1929;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1929;

    // 0xcd1fcbfe8e412f11: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1930;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1930;

    // 0xcd1fcbfe8e412f13: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1931;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1931;

    // 0xcd1fcbfe8e412f15: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1932;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1932;

    // 0xcd1fcbfe8e412f17: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1933;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1933;

    // 0xcd1fcbfe8e412f19: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1934;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1934;

    // 0xcd1fcbfe8e412f1b: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1935;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1935;

    // 0xcd1fcbfe8e412f1d: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1936;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1936;

    // 0xcd1fcbfe8e412f1f: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1937;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1937;

    // 0xcd1fcbfe8e412f21: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1938;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1938;

    // 0xcd1fcbfe8e412f23: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1939;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1939;

    // 0xcd1fcbfe8e412f25: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1940;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1940;

    // 0xcd1fcbfe8e412f27: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1941;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1941;

    // 0xcd1fcbfe8e412f29: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1942;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1942;

    // 0xcd1fcbfe8e412f2b: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1943;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1943;

    // 0xcd1fcbfe8e412f2d: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1944;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1944;

    // 0xcd1fcbfe8e412f2f: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1945;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1945;

    // 0xcd1fcbfe8e412f31: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1946;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1946;

    // 0xcd1fcbfe8e412f33: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1947;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1947;

    // 0xcd1fcbfe8e412f35: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1948;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1948;

    // 0xcd1fcbfe8e412f37: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1949;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1949;

    // 0xcd1fcbfe8e412f39: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1950;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1950;

    // 0xcd1fcbfe8e412f3b: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1951;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1951;

    // 0xcd1fcbfe8e412f3d: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1952;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1952;

    // 0xcd1fcbfe8e412f3f: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1953;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1953;

    // 0xcd1fcbfe8e412f41: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1954;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1954;

    // 0xcd1fcbfe8e412f43: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1955;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1955;

    // 0xcd1fcbfe8e412f45: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1956;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1956;

    // 0xcd1fcbfe8e412f47: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1957;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1957;

    // 0xcd1fcbfe8e412f49: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1958;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1958;

    // 0xcd1fcbfe8e412f4b: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1959;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1959;

    // 0xcd1fcbfe8e412f4d: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1960;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1960;

    // 0xcd1fcbfe8e412f4f: add byte ptr [rax], al
    *(uint8_t*)0xcd1fcbfe8e412eff = t1961;
    *(uint8_t*)0xcd1fcbfe8e412eff = t1961;
```

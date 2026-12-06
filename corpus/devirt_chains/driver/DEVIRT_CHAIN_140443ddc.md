# Devirtualized pseudocode — chain driver_140443ddc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443ddc` |
| seed | `0x883897062442ad70` |
| insns_emulated | `4000` |
| expected_insns | `4421` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140c804a9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3473 |
| raw mem_writes | 3434 |
| stmts after lifting | 6907 |
| constant-only writes before fold | 4391 |
| constant-only writes after fold  | 4391 |
| byte-stores coalesced | 355 |
| stmts killed by DCE | 3219 |
| CSE duplicate RHS avoided | 143 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x72b4def92b7ecc37
   rcx = 0x7
   rdx = 0x90522cfd706b14eb
   r12 = 0x7fff001fee40
   r13 = 0xb7405a4a084fbbf9
   rsp = 0x7fff001fecf0
   rip = 0x140c804b3
```

## CSE common sub-expressions

```
    t1 = (v2880 * v2867)
    t2 = zext<?>(v2888)
    t3 = zext<?>(v2891)
    t4 = zext<?>(v2908)
    t5 = zext<?>(v2911)
    t6 = zext<?>(v2919)
    t7 = zext<?>(v2922)
    t8 = zext<?>(v2931)
    t9 = (v2961 >> 0x17)
   t10 = zext<?>(v2972)
   t11 = zext<?>(v2988)
   t12 = zext<?>(v3023)
   t13 = zext<?>(v3028)
   t14 = concat(0x0, (((~(v3045) & ~(v3049)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3053)
   t16 = zext<?>(v3056)
   t17 = (v3057 << 0x17)
   t18 = (v2932 | v3067)
   t19 = zext<?>(v3081)
   t20 = (v3098 >> 0x2e)
   t21 = concat(0x0, (((~(v3129) & ~(v3133)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3169)
   t23 = concat(0x0, (((~(v3179) & ~(v3183)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3187)
   t25 = zext<?>(v3207)
   t26 = concat(0x0, ((((~(v3045) & ~(v3049)) == 1) ? 0x1 : 0x0) | (((~(v3179) & ~(v3183)) == 1) ? 0x1 : 0x0)))
   t27 = zext<?>(v3224)
   t28 = zext<?>(v3227)
   t29 = zext<?>(v3236)
   t30 = (v3237 << 0x2e)
   t31 = (v3253 & v3251)
   t32 = (v3255 | v3244)
   t33 = (v3262 - v3280)
   t34 = zext<?>(v3298)
   t35 = zext<?>(v3307)
   t36 = (v3315 >> 0x17)
   t37 = concat(0x0, (((~(v3333) & ~(v3337)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3341)
   t39 = zext<?>(v3352)
   t40 = (v3353 << 0x17)
   t41 = (v3308 | v3363)
   t42 = zext<?>(v3377)
   t43 = (v3296 >> 0x2e)
   t44 = zext<?>(v3392)
   t45 = concat(0x0, (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3430 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3434)
   t48 = zext<?>(v3442)
   t49 = zext<?>(v3450)
   t50 = (v3451 << 0x2e)
   t51 = (v3466 & v3251)
   t52 = (v3468 - v3475)
   t53 = (v3485 + v3459)
   t54 = concat(extract<63:8>(v3693), 0x0)
   t55 = zext<?>(v3734)
   t56 = concat(extract<63:8>(v3735), 0x0)
   t57 = (v3748 * v3615)
   t58 = concat(0xe62d1d, (0xf2 & extract<7:0>(v3750)))
   t59 = concat(0xf00000, (0xf2 & extract<7:0>(v3750)))
   t60 = zext<?>(v5296)
   t61 = concat(extract<63:8>(v5304), 0x0)
   t62 = zext<?>(v5315)
   t63 = zext<?>(v5322)
   t64 = concat(extract<63:8>(v5316), (extract<7:0>((v5297 + v5306)) - extract<7:0>((v5308 + v5308))))
   t65 = concat(extract<63:8>(v5320), (extract<7:0>((v5297 + v5306)) & 0x1f))
   t66 = concat(extract<63:8>(v5297), (extract<7:0>(v5296) >> 0x5))
   t67 = concat(extract<63:8>(v5297), ((extract<7:0>(v5296) >> 0x5) + zext<?>(v5363)))
   t68 = concat(extract<63:8>(v5316), ((extract<7:0>((v5297 + v5306)) - extract<7:0>((v5308 + v5308))) & 0x1f))
   t69 = concat(extract<63:8>(v5297), (((extract<7:0>(v5296) >> 0x5) + zext<?>(v5363)) - zext<?>(v5386)))
   t70 = concat(extract<63:8>(v5297), ((((extract<7:0>(v5296) >> 0x5) + zext<?>(v5363)) - zext<?>(v5386)) << 0x5))
   t71 = concat(extract<63:8>(v5297), (((((extract<7:0>(v5296) >> 0x5) + zext<?>(v5363)) - zext<?>(v5386)) << 0x5) | ((extract<7:0>((v5297 + v5306)) - extract<7:0>((v5308 + v5308))) & 0x1f)))
   t72 = (v5490 + v3262)
   t73 = (v5807 - v5809)
   t74 = (v5821 + v5811)
   t75 = (v5930 - v5809)
   t76 = (v5821 + v5934)
   t77 = (v5942 - v5926)
   t78 = (v5800 + v5809)
   t79 = (v5958 + v5926)
   t80 = (v6012 + v5811)
   t81 = (v6012 + v5934)
   t82 = (v6026 - v6022)
   t83 = (v6003 + v5809)
   t84 = (v6042 + v6022)
   t85 = (v6096 + v5811)
   t86 = (v6096 + v5934)
   t87 = (v6110 - v6106)
   t88 = (v6087 + v5809)
   t89 = (v6126 + v6106)
   t90 = (v6169 + v5811)
   t91 = (v6169 + v5934)
   t92 = (v6183 - v6179)
   t93 = (v6160 + v5809)
   t94 = (v6199 + v6179)
   t95 = (v5811 + v6257)
   t96 = (v6257 + v5934)
   t97 = (v5934 - v6244)
   t98 = (v6244 + v5932)
   t99 = (v6248 + v5932)
  t100 = (v6273 - v6318)
  t101 = (v6310 + v6318)
  t102 = (v11167 * v3615)
  t103 = zext<?>(v11192)
  t104 = zext<?>(v11195)
  t105 = (v11223 >> 0x17)
  t106 = concat(0x0, (((~(v11241) & ~(v11245)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v11249)
  t108 = (v11258 << 0x17)
  t109 = (v11196 | v11268)
  t110 = (v11169 >> 0x2e)
  t111 = zext<?>(v11296)
  t112 = zext<?>(v11305)
  t113 = concat(0x0, (((~(v11322) & ~(v11326)) == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((v11342 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v11346)
  t116 = zext<?>(v11354)
  t117 = zext<?>(v11362)
  t118 = (v11363 << 0x2e)
  t119 = (v11275 & v11378)
  t120 = (v11380 | v11371)
  t121 = (v11396 ^ v11394)
  t122 = (v11398 * v11394)
  t123 = (v11409 >> 0x3c)
  t124 = (v11418 >> 0x20)
  t125 = (v11420 >> (zext<64>(extract<7:0>(v11411)) & 0x3f))
  t126 = (v11427 ^ v11405)
  t127 = (v11443 ^ v11441)
  t128 = (v11445 * v11441)
  t129 = (v11456 >> 0x3c)
  t130 = (v11465 >> 0x20)
  t131 = (v11467 >> (zext<64>(extract<7:0>(v11458)) & 0x3f))
  t132 = (v11434 * v11394)
  t133 = (v11474 ^ v11452)
  t134 = (v11485 * v11441)
  t135 = (v11481 ^ v11492)
  t136 = (v11503 ^ v11496)
  t137 = concat(0x0, ((v11517 == 0) ? 0x1 : 0x0))
  t138 = (v11534 ^ v11532)
  t139 = (v11536 * v11532)
  t140 = (v11547 >> 0x3c)
  t141 = (v11556 >> 0x20)
  t142 = (v11558 >> (zext<64>(extract<7:0>(v11549)) & 0x3f))
  t143 = (v11565 ^ v11543)
  t144 = (v11572 * v11532)
  t145 = (v11579 ^ v11492)
  t146 = (v11590 ^ v11583)
  t147 = concat(0x0, ((v11604 == 0) ? 0x1 : 0x0))
  t148 = (v11599 | v11512)
  t149 = concat(extract<63:8>(v11543), ((v11624 == 1) ? 0x1 : 0x0))
  t150 = (v11630 ^ v11628)
  t151 = (v11632 * v11628)
  t152 = (v11643 >> 0x3c)
  t153 = (v11652 >> 0x20)
  t154 = (v11654 >> (zext<64>(extract<7:0>(v11645)) & 0x3f))
  t155 = (v11661 ^ v11639)
  t156 = (v11668 * v11628)
  t157 = concat(extract<63:8>(v11543), 0x0)
  t158 = (v11675 ^ v11492)
  t159 = concat(0x0, ((v11708 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v11708 == 1) ? 0x1 : 0x0))
  t161 = (v11740 ^ v11738)
  t162 = (v11742 * v11738)
  t163 = (v11753 >> 0x3c)
  t164 = (v11762 >> 0x20)
  t165 = (v11764 >> (zext<64>(extract<7:0>(v11755)) & 0x3f))
  t166 = (v11771 ^ v11749)
  t167 = (v11778 * v11738)
  t168 = (v11785 ^ v11492)
  t169 = (v11807 - v10650)
  t170 = (v11885 + v11835)
  t171 = (v12367 * v12369)
  t172 = (v12400 * v12402)
  t173 = (v12472 * v12470)
  t174 = (v12474 + v12404)
  t175 = (v12466 * v12398)
  t176 = (v12490 * v12470)
  t177 = (v12498 ^ v12496)
  t178 = (v12500 * v12496)
  t179 = (v12511 >> 0x3c)
  t180 = (v12520 >> 0x20)
  t181 = (v12522 >> (zext<64>(extract<7:0>(v12513)) & 0x3f))
  t182 = (v12536 + v12492)
  t183 = (v12529 ^ v12507)
  t184 = (v12546 * v12496)
  t185 = (v11387 ^ v12570)
  t186 = (v12572 * v12570)
  t187 = (v12583 >> 0x3c)
  t188 = (v12592 >> 0x20)
  t189 = (v12594 >> (zext<64>(extract<7:0>(v12585)) & 0x3f))
  t190 = (v12601 ^ v12579)
  t191 = (v12608 * v12570)
  t192 = (v12615 ^ v12557)
  t193 = (v12648 ^ v12630)
  t194 = (v12657 + v12650)
  t195 = (v12538 + v12486)
  t196 = (v12687 * v12402)
  t197 = zext<?>(v12700)
  t198 = zext<?>(v12705)
  t199 = zext<?>(v12713)
  t200 = zext<?>(v12716)
  t201 = (v12724 >> 0x17)
  t202 = zext<?>(v12733)
  t203 = zext<?>(v12736)
  t204 = (v12746 >> 0x17)
  t205 = concat(0x0, (((~(v12764) & ~(v12768)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v12772)
  t207 = zext<?>(v12781)
  t208 = (v12782 << 0x17)
  t209 = (v12717 | v12792)
  t210 = (v12698 >> 0x2e)
  t211 = (v12659 >> 0x2e)
  t212 = zext<?>(v12820)
  t213 = zext<?>(v12829)
  t214 = concat(0x0, (((~(v12846) & ~(v12850)) == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((v12866 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v12870)
  t217 = zext<?>(v12878)
  t218 = zext<?>(v12886)
  t219 = (v12887 << 0x2e)
  t220 = (v12799 & v12902)
  t221 = (v12904 | v12895)
  t222 = (v12918 * v12911)
  t223 = (v12920 + v12694)
  t224 = (v12940 * v12402)
  t225 = (v12924 + v12932)
  t226 = (v12942 + v12932)
  t227 = (v13007 | v2824)
  t228 = (v13016 | v13009)
  t229 = (v13025 | v13018)
  t230 = (v13041 * v13034)
  t231 = (v13047 + v13043)
  t232 = (v13049 * v3654)
  t233 = zext<?>(v16957)
  t234 = (v16965 ^ v16967)
  t235 = (v16976 + v16969)
  t236 = (v16986 ^ v16967)
  t237 = (v16995 + v16988)
  t238 = concat(extract<63:8>(v17005), (extract<7:0>(v16957) ^ 0x3a))
  t239 = concat(extract<63:8>(v17005), ((extract<7:0>(v16957) ^ 0x3a) + 0xd4))
  t240 = concat(0x0, ((extract<7:0>(v16957) ^ 0x3a) + 0xd4))
  t241 = concat(extract<63:8>(v17032), (extract<7:0>(v16957) ^ 0xa5))
  t242 = concat(extract<63:8>(v17032), ((extract<7:0>(v16957) ^ 0xa5) + 0x6f))
  t243 = zext<?>(v17049)
  t244 = zext<?>(v17052)
  t245 = concat(0x0, (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) | ((extract<7:0>(v16957) ^ 0xa5) + 0x6f)))
  t246 = concat(extract<63:8>(v17053), (extract<7:0>((v17024 + v17041)) - (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) | ((extract<7:0>(v16957) ^ 0xa5) + 0x6f))))
  t247 = zext<?>(v17146)
  t248 = zext<?>(v17165)
  t249 = zext<?>(v17170)
  t250 = zext<?>(v17187)
  t251 = zext<?>(v17213)
  t252 = zext<?>(v17218)
  t253 = zext<?>(v17233)
  t254 = zext<?>(v17238)
  t255 = zext<?>(v17266)
  t256 = zext<?>(v17285)
  t257 = zext<?>(v17295)
  t258 = zext<?>(v17321)
  t259 = zext<?>(v17324)
  t260 = zext<?>(v17332)
  t261 = zext<?>(v17335)
  t262 = zext<?>(v17345)
  t263 = concat(extract<63:8>(v17346), (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) & 0x1f))
  t264 = concat(extract<63:8>(v17050), (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) & 0x1f))
  t265 = zext<?>(v17362)
  t266 = concat(extract<63:8>(v17363), (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) & 0x1f))
  t267 = concat(extract<63:8>(v17062), (extract<7:0>((v17024 + v17041)) & 0x1f))
  t268 = concat(extract<63:8>(v17005), (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5))
  t269 = concat(extract<63:8>(v17032), (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5))
  t270 = zext<?>(v17409)
  t271 = concat(extract<63:8>(v17410), ((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) | (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)))
  t272 = concat(extract<63:8>(v17005), (((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) + (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17421)))
  t273 = concat(extract<63:8>(v17053), ((extract<7:0>((v17024 + v17041)) - (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) | ((extract<7:0>(v16957) ^ 0xa5) + 0x6f))) & 0x1f))
  t274 = concat(extract<63:8>(v17005), ((((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) + (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17421)) - (((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) | (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17444))))
  t275 = concat(extract<63:8>(v17005), (((((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) + (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17421)) - (((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) | (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17444))) << 0x5))
  t276 = concat(extract<63:8>(v17005), ((((((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) + (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17421)) - (((((extract<7:0>(v16957) ^ 0x3a) + 0xd4) >> 0x5) | (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) >> 0x5)) + zext<?>(v17444))) << 0x5) | ((extract<7:0>((v17024 + v17041)) - (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) | ((extract<7:0>(v16957) ^ 0xa5) + 0x6f))) & 0x1f)))
  t277 = zext<?>(v17682)
  t278 = concat(extract<63:8>(v17719), (extract<7:0>(v16957) ^ 0x12))
  t279 = zext<?>(v17767)
  t280 = zext<?>(v17776)
  t281 = zext<?>(v17804)
  t282 = zext<?>(v17819)
  t283 = zext<?>(v17828)
  t284 = zext<?>(v17833)
  t285 = zext<?>(v17848)
  t286 = zext<?>(v17912)
  t287 = zext<?>(v17940)
  t288 = zext<?>(v17957)
  t289 = zext<?>(v17962)
  t290 = concat(extract<63:16>(v17963), (extract<15:0>(v17962) + extract<15:0>(v17957)))
  t291 = concat(0x0, ((v17979 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v17988)
  t293 = zext<?>(v17993)
  t294 = zext<?>(v17999)
  t295 = zext<?>(v18006)
  t296 = zext<?>(v18016)
  t297 = zext<?>(v18024)
  t298 = zext<?>(v18031)
  t299 = zext<?>(v18036)
  t300 = zext<?>(v18047)
  t301 = zext<?>(v18056)
  t302 = zext<?>(v18065)
  t303 = concat(extract<63:16>(v18066), (extract<15:0>(v18065) + (extract<15:0>(v17962) + extract<15:0>(v17957))))
  t304 = zext<?>(v18081)
  t305 = concat(extract<63:16>(v18057), ((extract<15:0>(v18056) + extract<15:0>(v17985)) + zext<?>(v18075)))
  t306 = zext<?>(v18099)
  t307 = zext<?>(v18106)
  t308 = zext<?>(v18114)
  t309 = zext<?>(v18125)
  t310 = (v18145 >> 0x16)
  t311 = zext<?>(v18188)
  t312 = zext<?>(v18196)
  t313 = zext<?>(v18205)
  t314 = zext<?>(v18215)
  t315 = concat(0x0, (extract<15:0>(v18215) + zext<?>(v18328)))
  t316 = zext<?>(v18342)
  t317 = zext<?>(v18351)
  t318 = zext<?>(v18358)
  t319 = zext<?>(v18366)
  t320 = zext<?>(v18375)
  t321 = zext<?>(v18383)
  t322 = zext<?>(v18391)
  t323 = zext<?>(v18396)
  t324 = zext<?>(v18407)
  t325 = zext<?>(v18412)
  t326 = zext<?>(v18421)
  t327 = zext<?>(v18430)
  t328 = zext<?>(v18439)
  t329 = zext<?>(v18447)
  t330 = zext<?>(v18457)
  t331 = zext<?>(v18462)
  t332 = zext<?>(v18470)
  t333 = zext<?>(v18480)
  t334 = zext<?>(v18490)
  t335 = zext<?>(v18499)
  t336 = zext<?>(v18508)
  t337 = zext<?>(v18520)
  t338 = concat(extract<63:8>(v18528), (extract<7:0>(v16957) ^ 0x72))
  t339 = zext<?>(v18537)
  t340 = zext<?>(v18545)
  t341 = concat(extract<63:16>(v18481), (extract<15:0>(v18480) + zext<?>(v18555)))
  t342 = concat(extract<63:16>(v18538), ((extract<15:0>(v18537) + (extract<15:0>(v18215) + zext<?>(v18328))) + zext<?>(v18578)))
  t343 = zext<?>(v18592)
  t344 = zext<?>(v18603)
  t345 = zext<?>(v18611)
  t346 = zext<?>(v18619)
  t347 = zext<?>(v18622)
  t348 = concat(extract<63:8>(v17719), ((extract<7:0>(v16957) ^ 0x12) + 0xa))
  t349 = zext<?>(v18642)
  t350 = zext<?>(v18652)
  t351 = zext<?>(v18655)
  t352 = zext<?>(v18663)
  t353 = zext<?>(v18674)
  t354 = zext<?>(v18687)
  t355 = zext<?>(v18696)
  t356 = zext<?>(v18706)
  t357 = zext<?>(v18721)
  t358 = zext<?>(v18728)
  t359 = zext<?>(v18745)
  t360 = zext<?>(v18757)
  t361 = zext<?>(v18767)
  t362 = zext<?>(v18772)
  t363 = concat(extract<63:16>(v18773), (extract<15:0>(v18772) + extract<15:0>(v18767)))
  t364 = concat(0x0, ((v18789 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v18812)
  t366 = zext<?>(v18822)
  t367 = zext<?>(v18830)
  t368 = zext<?>(v18836)
  t369 = zext<?>(v18846)
  t370 = zext<?>(v18852)
  t371 = zext<?>(v18861)
  t372 = zext<?>(v18866)
  t373 = zext<?>(v18875)
  t374 = zext<?>(v18884)
  t375 = zext<?>(v18893)
  t376 = concat(extract<63:16>(v18894), (extract<15:0>(v18893) + (extract<15:0>(v18772) + extract<15:0>(v18767))))
  t377 = concat(extract<63:16>(v18885), ((extract<15:0>(v18884) + extract<15:0>(v18795)) + zext<?>(v18903)))
  t378 = zext<?>(v18917)
  t379 = zext<?>(v18922)
  t380 = zext<?>(v18925)
  t381 = zext<?>(v18933)
  t382 = zext<?>(v18944)
  t383 = zext<?>(v18957)
  t384 = zext<?>(v18965)
  t385 = zext<?>(v18970)
  t386 = zext<?>(v18978)
  t387 = zext<?>(v18990)
  t388 = zext<?>(v18998)
  t389 = zext<?>(v19012)
  t390 = zext<?>(v19020)
  t391 = concat(extract<63:16>(v18979), (extract<15:0>(v18978) + zext<?>(v19032)))
  t392 = concat(extract<63:16>(v19021), ((extract<15:0>(v19020) + extract<15:0>(v18592)) + zext<?>(v19048)))
  t393 = zext<?>(v19062)
  t394 = zext<?>(v19071)
  t395 = zext<?>(v19076)
  t396 = zext<?>(v19084)
  t397 = zext<?>(v19175)
  t398 = zext<?>(v19183)
  t399 = zext<?>(v19191)
  t400 = zext<?>(v19196)
  t401 = zext<?>(v19207)
  t402 = zext<?>(v19212)
  t403 = zext<?>(v19221)
  t404 = zext<?>(v19230)
  t405 = zext<?>(v19239)
  t406 = zext<?>(v19247)
  t407 = zext<?>(v19257)
  t408 = zext<?>(v19262)
  t409 = zext<?>(v19270)
  t410 = zext<?>(v19278)
  t411 = zext<?>(v19287)
  t412 = zext<?>(v19298)
  t413 = zext<?>(v19306)
  t414 = zext<?>(v19318)
  t415 = zext<?>(v19326)
  t416 = zext<?>(v19334)
  t417 = concat(extract<63:16>(v19299), (extract<15:0>(v19298) + zext<?>(v19346)))
  t418 = concat(extract<63:16>(v19327), ((extract<15:0>(v19326) + extract<15:0>(v19062)) + zext<?>(v19362)))
  t419 = zext<?>(v19399)
  t420 = zext<?>(v19410)
  t421 = zext<?>(v19418)
  t422 = zext<?>(v19426)
  t423 = zext<?>(v19436)
  t424 = zext<?>(v19446)
  t425 = (v19454 >> 0x16)
  t426 = zext<?>(v19463)
  t427 = zext<?>(v19476)
  t428 = zext<?>(v19481)
  t429 = zext<?>(v19491)
  t430 = zext<?>(v19499)
  t431 = zext<?>(v19508)
  t432 = zext<?>(v19513)
  t433 = zext<?>(v19520)
  t434 = zext<?>(v19528)
  t435 = zext<?>(v19539)
  t436 = zext<?>(v19547)
  t437 = zext<?>(v19560)
  t438 = zext<?>(v19568)
  t439 = zext<?>(v19580)
  t440 = zext<?>(v19583)
  t441 = zext<?>(v19594)
  t442 = zext<?>(v19602)
  t443 = zext<?>(v19607)
  t444 = zext<?>(v19616)
  t445 = zext<?>(v19625)
  t446 = zext<?>(v19633)
  t447 = zext<?>(v19642)
  t448 = zext<?>(v19650)
  t449 = zext<?>(v19659)
  t450 = zext<?>(v19669)
  t451 = concat(0x0, (((~(v19686) & ~(v19690)) == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v19725)
  t453 = zext<?>(v19734)
  t454 = concat(extract<63:16>(v19670), ((extract<15:0>(v19669) + extract<15:0>(v17170)) + zext<?>(v19744)))
  t455 = zext<?>(v19758)
  t456 = zext<?>(v19769)
  t457 = zext<?>(v19779)
  t458 = zext<?>(v19789)
  t459 = zext<?>(v19797)
  t460 = zext<?>(v19805)
  t461 = zext<?>(v19815)
  t462 = zext<?>(v19823)
  t463 = zext<?>(v19833)
  t464 = zext<?>(v19843)
  t465 = zext<?>(v19851)
  t466 = zext<?>(v19859)
  t467 = zext<?>(v19869)
  t468 = zext<?>(v19877)
  t469 = zext<?>(v19880)
  t470 = zext<?>(v19891)
  t471 = zext<?>(v19913)
  t472 = zext<?>(v19921)
  t473 = zext<?>(v19929)
  t474 = zext<?>(v19934)
  t475 = zext<?>(v19946)
  t476 = zext<?>(v19954)
  t477 = zext<?>(v19962)
  t478 = zext<?>(v19980)
  t479 = zext<?>(v19999)
  t480 = (v20008 << 0x17)
  t481 = (v19963 | v20010)
  t482 = concat(0x0, (((~(v20033) & ~(v20037)) == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v20049)
  t484 = (v20050 << 0x2e)
  t485 = (v20017 & v20065)
  t486 = (v20067 | v20058)
  t487 = (v20081 * v20074)
  t488 = (v20083 + v17125)
  t489 = zext<?>(v20750)
  t490 = zext<?>(v20760)
  t491 = zext<?>(v20768)
  t492 = (v20776 * v20769)
  t493 = (v20778 - v20782)
  t494 = (v20796 * v20782)
  t495 = (v20832 + v20830)
  t496 = (v20832 - v20836)
  t497 = (v20848 + v20840)
  t498 = (v20858 ^ v12630)
  t499 = (v20867 + v20860)
  t500 = zext<?>(v20883)
  t501 = zext<?>(v20888)
  t502 = (v20896 >> 0x17)
  t503 = concat(0x0, (((~(v20914) & ~(v20918)) == 1) ? 0x1 : 0x0))
  t504 = zext<?>(v20922)
  t505 = zext<?>(v20933)
  t506 = zext<?>(v20942)
  t507 = (v20934 << 0x17)
  t508 = (v20889 | v20950)
  t509 = (v20869 >> 0x2e)
  t510 = zext<?>(v20971)
  t511 = concat(0x0, (((~(v20989) & ~(v20993)) == 1) ? 0x1 : 0x0))
  t512 = concat(0x0, ((v21128 == 1) ? 0x1 : 0x0))
  t513 = zext<?>(v21132)
  t514 = zext<?>(v21140)
  t515 = zext<?>(v21148)
  t516 = (v20957 & v21157)
  t517 = (v21149 << 0x2e)
  t518 = (v21159 | v21166)
  t519 = (v21180 * v21173)
  t520 = (v20830 - v21186)
  t521 = (v21182 + v21194)
  t522 = (v21194 + v20881)
  t523 = (v21240 + v21232)
  t524 = (v21359 - v21319)
  t525 = (v21387 + v21385)
  t526 = (v23165 ^ v23161)
  t527 = (v23167 * v23161)
  t528 = (v23178 >> 0x3c)
  t529 = (v23187 >> 0x20)
  t530 = (v23189 >> (zext<64>(extract<7:0>(v23180)) & 0x3f))
  t531 = (v23196 ^ v23174)
  t532 = (v23226 * v23161)
  t533 = (v23239 ^ v23237)
  t534 = (v23241 * v23237)
  t535 = (v23252 >> 0x3c)
  t536 = (v23261 >> 0x20)
  t537 = (v23263 >> (zext<64>(extract<7:0>(v23254)) & 0x3f))
  t538 = (v23270 ^ v23248)
  t539 = (v23277 * v23237)
  t540 = (v23284 ^ v23233)
  t541 = (v23297 ^ v23295)
  t542 = (v23299 * v23295)
  t543 = (v23310 >> 0x3c)
  t544 = (v23319 >> 0x20)
  t545 = (v23321 >> (zext<64>(extract<7:0>(v23312)) & 0x3f))
  t546 = (v23335 + v23288)
  t547 = (v23328 ^ v23306)
  t548 = (v23345 * v23295)
  t549 = (v23352 ^ v23233)
  t550 = (v23365 ^ v23363)
  t551 = (v23367 * v23363)
  t552 = (v23378 >> 0x3c)
  t553 = (v23387 >> 0x20)
  t554 = (v23389 >> (zext<64>(extract<7:0>(v23380)) & 0x3f))
  t555 = (v23403 ^ v23356)
  t556 = (v23396 ^ v23374)
  t557 = (v23412 * v23363)
  t558 = (v23419 ^ v23233)
  t559 = (v23430 ^ v23423)
  t560 = (v23432 | v23405)
  t561 = concat(0x0, ((v23489 == 1) ? 0x1 : 0x0))
  t562 = (v23495 ^ v23493)
  t563 = (v23497 * v23493)
  t564 = (v23508 >> 0x3c)
  t565 = (v23517 >> 0x20)
  t566 = (v23519 >> (zext<64>(extract<7:0>(v23510)) & 0x3f))
  t567 = (v23526 ^ v23504)
  t568 = (v23548 * v23493)
  t569 = (v23555 ^ v23233)
  t570 = concat(0x0, ((v23581 == 1) ? 0x1 : 0x0))
  t571 = (v23589 ^ v23587)
  t572 = (v23591 * v23587)
  t573 = (v23602 >> 0x3c)
  t574 = (v23611 >> 0x20)
  t575 = (v23613 >> (zext<64>(extract<7:0>(v23604)) & 0x3f))
  t576 = zext<?>(v23627)
  t577 = (v23620 ^ v23598)
  t578 = (v23646 * v23587)
  t579 = (v23659 ^ v23657)
  t580 = (v23663 * v23657)
  t581 = (v23674 >> 0x3c)
  t582 = (v23683 >> 0x20)
  t583 = (v23685 >> (zext<64>(extract<7:0>(v23676)) & 0x3f))
  t584 = (v23692 ^ v23670)
  t585 = (v23699 * v23657)
  t586 = (v23706 ^ v23653)
  t587 = (v23717 ^ v23710)
  t588 = (v23728 ^ v23726)
  t589 = (v23730 * v23726)
  t590 = (v23741 >> 0x3c)
  t591 = (v23750 >> 0x20)
  t592 = (v23752 >> (zext<64>(extract<7:0>(v23743)) & 0x3f))
  t593 = (v23759 ^ v23737)
  t594 = (v23766 * v23726)
  t595 = (v23773 ^ v23653)
  t596 = (v23786 ^ v23784)
  t597 = (v23790 * v23784)
  t598 = (v23801 >> 0x3c)
  t599 = (v23810 >> 0x20)
  t600 = (v23812 >> (zext<64>(extract<7:0>(v23803)) & 0x3f))
  t601 = (v23826 ^ v23777)
  t602 = (v23828 | v23719)
  t603 = (v23819 ^ v23797)
  t604 = (v23842 * v23784)
  t605 = (v23849 ^ v23653)
  t606 = (v23860 ^ v23853)
  t607 = (v23337 * v23628)
  t608 = (v23912 - v23869)
  t609 = (v23862 | v23835)
  t610 = concat(0x0, ((v23938 == 1) ? 0x1 : 0x0))
  t611 = (v23954 ^ v23952)
  t612 = (v23956 * v23952)
  t613 = (v23967 >> 0x3c)
  t614 = (v23976 >> 0x20)
  t615 = (v23978 >> (zext<64>(extract<7:0>(v23969)) & 0x3f))
  t616 = zext<?>(v24007)
  t617 = (v23985 ^ v23963)
  t618 = (v24026 * v23952)
  t619 = (v24033 ^ v23653)
  t620 = (v23922 + v23869)
  t621 = (v24063 - v24055)
  t622 = (v24073 + v24065)
  t623 = (v24075 * v24008)
  t624 = (v24131 + v24055)
  t625 = extract<63:56>(v2048)
  t626 = extract<55:48>(v2048)
  t627 = extract<47:40>(v2048)
  t628 = extract<39:32>(v2048)
  t629 = extract<31:24>(v2048)
  t630 = extract<23:16>(v2048)
  t631 = extract<15:8>(v2048)
  t632 = extract<63:56>(v2050)
  t633 = extract<55:48>(v2050)
  t634 = extract<47:40>(v2050)
  t635 = extract<39:32>(v2050)
  t636 = extract<31:24>(v2050)
  t637 = extract<23:16>(v2050)
  t638 = extract<15:8>(v2050)
  t639 = extract<63:56>(v2054)
  t640 = extract<55:48>(v2054)
  t641 = extract<47:40>(v2054)
  t642 = extract<39:32>(v2054)
  t643 = extract<31:24>(v2054)
  t644 = extract<23:16>(v2054)
  t645 = extract<15:8>(v2054)
  t646 = extract<63:56>(v2058)
  t647 = extract<55:48>(v2058)
  t648 = extract<47:40>(v2058)
  t649 = extract<39:32>(v2058)
  t650 = extract<31:24>(v2058)
  t651 = extract<23:16>(v2058)
  t652 = extract<15:8>(v2058)
  t653 = extract<63:56>(v2056)
  t654 = extract<55:48>(v2056)
  t655 = extract<47:40>(v2056)
  t656 = extract<39:32>(v2056)
  t657 = extract<31:24>(v2056)
  t658 = extract<23:16>(v2056)
  t659 = extract<15:8>(v2056)
  t660 = extract<63:56>(v2051)
  t661 = extract<55:48>(v2051)
  t662 = extract<47:40>(v2051)
  t663 = extract<39:32>(v2051)
  t664 = extract<31:24>(v2051)
  t665 = extract<23:16>(v2051)
  t666 = extract<15:8>(v2051)
  t667 = extract<63:56>(v2053)
  t668 = extract<55:48>(v2053)
  t669 = extract<47:40>(v2053)
  t670 = extract<39:32>(v2053)
  t671 = extract<31:24>(v2053)
  t672 = extract<23:16>(v2053)
  t673 = extract<15:8>(v2053)
  t674 = extract<63:56>(v2055)
  t675 = extract<55:48>(v2055)
  t676 = extract<47:40>(v2055)
  t677 = extract<39:32>(v2055)
  t678 = extract<31:24>(v2055)
  t679 = extract<23:16>(v2055)
  t680 = extract<15:8>(v2055)
  t681 = extract<63:56>(v2057)
  t682 = extract<55:48>(v2057)
  t683 = extract<47:40>(v2057)
  t684 = extract<39:32>(v2057)
  t685 = extract<31:24>(v2057)
  t686 = extract<23:16>(v2057)
  t687 = extract<15:8>(v2057)
  t688 = extract<63:56>(v2403)
  t689 = extract<55:48>(v2403)
  t690 = extract<47:40>(v2403)
  t691 = extract<39:32>(v2403)
  t692 = extract<31:24>(v2403)
  t693 = extract<23:16>(v2403)
  t694 = extract<15:8>(v2403)
  t695 = extract<63:56>(v2059)
  t696 = extract<55:48>(v2059)
  t697 = extract<47:40>(v2059)
  t698 = extract<39:32>(v2059)
  t699 = extract<31:24>(v2059)
  t700 = extract<23:16>(v2059)
  t701 = extract<15:8>(v2059)
  t702 = extract<63:56>(v2049)
  t703 = extract<55:48>(v2049)
  t704 = extract<47:40>(v2049)
  t705 = extract<39:32>(v2049)
  t706 = extract<31:24>(v2049)
  t707 = extract<23:16>(v2049)
  t708 = extract<15:8>(v2049)
  t709 = extract<63:56>(v2867)
  t710 = extract<55:48>(v2867)
  t711 = extract<47:40>(v2867)
  t712 = extract<39:32>(v2867)
  t713 = extract<31:24>(v2867)
  t714 = extract<23:16>(v2867)
  t715 = extract<15:8>(v2867)
  t716 = extract<31:0>(v2882)
  t717 = (v2888 & 0x7fffff)
  t718 = extract<31:24>(v2891)
  t719 = extract<23:16>(v2891)
  t720 = extract<15:8>(v2891)
  t721 = extract<7:0>(v2891)
  t722 = (v2908 & 0x7fffff)
  t723 = (v2919 + 0x7fffdc)
  t724 = (v2922 & 0x7fffff)
  t725 = extract<31:0>(v2965)
  t726 = extract<63:56>(v2965)
  t727 = extract<55:48>(v2965)
  t728 = extract<47:40>(v2965)
  t729 = extract<39:32>(v2965)
  t730 = extract<31:24>(v2965)
  t731 = extract<23:16>(v2965)
  t732 = extract<15:8>(v2965)
  t733 = (v2972 & 0x7fffff)
  t734 = extract<31:0>(v2975)
  t735 = (v3023 & 0x7fffff)
  t736 = (v2911 - v2931)
  t737 = extract<31:0>((v3051 + v2886))
  t738 = (v3053 + v3023)
  t739 = (v3056 & 0x7fffff)
  t740 = extract<63:56>(v2963)
  t741 = extract<55:48>(v2963)
  t742 = extract<47:40>(v2963)
  t743 = extract<39:32>(v2963)
  t744 = extract<31:24>(v2963)
  t745 = extract<23:16>(v2963)
  t746 = extract<15:8>(v2963)
  t747 = (v2988 - v3028)
  t748 = extract<31:24>(v2988)
  t749 = extract<23:16>(v2988)
  t750 = extract<15:8>(v2988)
  t751 = extract<7:0>(v2988)
  t752 = extract<31:0>(v3144)
  t753 = (v3028 - v3081)
  t754 = extract<31:0>(v3113)
  t755 = extract<63:56>(v3113)
  t756 = extract<55:48>(v3113)
  t757 = extract<47:40>(v3113)
  t758 = extract<39:32>(v3113)
  t759 = extract<31:24>(v3113)
  t760 = extract<23:16>(v3113)
  t761 = extract<15:8>(v3113)
  t762 = (v3187 + v3169)
  t763 = ((((~(v3045) & ~(v3049)) == 1) ? 0x1 : 0x0) | (((~(v3179) & ~(v3183)) == 1) ? 0x1 : 0x0))
  t764 = zext<?>(v3223)
  t765 = (v3224 + v3207)
  t766 = (v3227 - 0x1)
  t767 = extract<63:56>(v3262)
  t768 = extract<55:48>(v3262)
  t769 = extract<47:40>(v3262)
  t770 = extract<39:32>(v3262)
  t771 = extract<31:24>(v3262)
  t772 = extract<23:16>(v3262)
  t773 = extract<15:8>(v3262)
  t774 = (extract<31:0>(v3100) + extract<31:0>(v3296))
  t775 = (v3298 & 0x7fffff)
  t776 = (v2891 - v3307)
  t777 = (extract<31:0>(v3317) + extract<31:0>(v3339))
  t778 = (extract<31:0>(v3350) + v3341)
  t779 = (v3352 & 0x7fffff)
  t780 = (extract<31:0>(v3385) + extract<31:0>(v3113))
  t781 = (v2988 - v3377)
  t782 = (v3341 & 0x7fffff)
  t783 = (extract<31:0>(v3432) & extract<31:0>(v3339))
  t784 = (v3434 | extract<31:0>(v3416))
  t785 = (v3442 + v3392)
  t786 = extract<63:56>(v3602)
  t787 = extract<55:48>(v3602)
  t788 = extract<47:40>(v3602)
  t789 = extract<39:32>(v3602)
  t790 = extract<31:24>(v3602)
  t791 = extract<23:16>(v3602)
  t792 = extract<15:8>(v3602)
  t793 = extract<63:56>(v3615)
  t794 = extract<55:48>(v3615)
  t795 = extract<47:40>(v3615)
  t796 = extract<39:32>(v3615)
  t797 = extract<31:24>(v3615)
  t798 = extract<23:16>(v3615)
  t799 = extract<15:8>(v3615)
  t800 = extract<63:56>(v3654)
  t801 = extract<55:48>(v3654)
  t802 = extract<47:40>(v3654)
  t803 = extract<39:32>(v3654)
  t804 = extract<31:24>(v3654)
  t805 = extract<23:16>(v3654)
  t806 = extract<15:8>(v3654)
  t807 = extract<63:56>(v3680)
  t808 = extract<55:48>(v3680)
  t809 = extract<47:40>(v3680)
  t810 = extract<39:32>(v3680)
  t811 = extract<31:24>(v3680)
  t812 = extract<23:16>(v3680)
  t813 = extract<15:8>(v3680)
  t814 = extract<63:56>(v3693)
  t815 = extract<55:48>(v3693)
  t816 = extract<47:40>(v3693)
  t817 = extract<39:32>(v3693)
  t818 = extract<31:24>(v3693)
  t819 = extract<23:16>(v3693)
  t820 = extract<15:8>(v3693)
  t821 = extract<31:0>(v3706)
  t822 = extract<63:56>(v3750)
  t823 = extract<55:48>(v3750)
  t824 = extract<47:40>(v3750)
  t825 = extract<39:32>(v3750)
  t826 = extract<31:24>(v3750)
  t827 = extract<23:16>(v3750)
  t828 = extract<15:8>(v3750)
  t829 = (0xf0816b6c >> (zext<32>((0xf2 & extract<7:0>(v3750))) & 0x1f))
  t830 = extract<31:0>((v5297 + v5306))
  t831 = extract<31:0>((v5308 + v5308))
  t832 = (extract<7:0>((v5297 + v5306)) & 0x1f)
  t833 = ((extract<7:0>((v5297 + v5306)) & 0x1f) - ((extract<7:0>((v5297 + v5306)) - extract<7:0>((v5308 + v5308))) & 0x1f))
  t834 = extract<63:56>(v6219)
  t835 = extract<55:48>(v6219)
  t836 = extract<47:40>(v6219)
  t837 = extract<39:32>(v6219)
  t838 = extract<31:24>(v6219)
  t839 = extract<23:16>(v6219)
  t840 = extract<15:8>(v6219)
  t841 = extract<63:56>(v6291)
  t842 = extract<55:48>(v6291)
  t843 = extract<47:40>(v6291)
  t844 = extract<39:32>(v6291)
  t845 = extract<31:24>(v6291)
  t846 = extract<23:16>(v6291)
  t847 = extract<15:8>(v6291)
  t848 = extract<63:56>(v6342)
  t849 = extract<55:48>(v6342)
  t850 = extract<47:40>(v6342)
  t851 = extract<39:32>(v6342)
  t852 = extract<31:24>(v6342)
  t853 = extract<23:16>(v6342)
  t854 = extract<15:8>(v6342)
  t855 = extract<31:0>(v11169)
  t856 = (v11192 & 0x7fffff)
  t857 = -(v11195)
  t858 = (extract<31:0>(v11225) + extract<31:0>(v11247))
  t859 = extract<31:0>(v11282)
  t860 = (v11249 & 0x7fffff)
  t861 = -(v11305)
  t862 = (extract<31:0>(v11344) & extract<31:0>(v11247))
  t863 = (v11346 | extract<31:0>(v11328))
  t864 = (v11354 + v11296)
  t865 = (v11686 - v11693)
  t866 = extract<63:56>(v11789)
  t867 = extract<55:48>(v11789)
  t868 = extract<47:40>(v11789)
  t869 = extract<39:32>(v11789)
  t870 = extract<31:24>(v11789)
  t871 = extract<23:16>(v11789)
  t872 = extract<15:8>(v11789)
  t873 = extract<63:56>(v12379)
  t874 = extract<55:48>(v12379)
  t875 = extract<47:40>(v12379)
  t876 = extract<39:32>(v12379)
  t877 = extract<31:24>(v12379)
  t878 = extract<23:16>(v12379)
  t879 = extract<15:8>(v12379)
  t880 = extract<63:56>(v12553)
  t881 = extract<55:48>(v12553)
  t882 = extract<47:40>(v12553)
  t883 = extract<39:32>(v12553)
  t884 = extract<31:24>(v12553)
  t885 = extract<23:16>(v12553)
  t886 = extract<15:8>(v12553)
  t887 = extract<63:56>(v12615)
  t888 = extract<55:48>(v12615)
  t889 = extract<47:40>(v12615)
  t890 = extract<39:32>(v12615)
  t891 = extract<31:24>(v12615)
  t892 = extract<23:16>(v12615)
  t893 = extract<15:8>(v12615)
  t894 = extract<63:56>(v12630)
  t895 = extract<55:48>(v12630)
  t896 = extract<47:40>(v12630)
  t897 = extract<39:32>(v12630)
  t898 = extract<31:24>(v12630)
  t899 = extract<23:16>(v12630)
  t900 = extract<15:8>(v12630)
  t901 = extract<31:0>(v12698)
  t902 = (v12700 & 0x7fffff)
  t903 = extract<31:0>((v12659 + v12698))
  t904 = (v12713 & 0x7fffff)
  t905 = extract<31:0>(v12726)
  t906 = (v12733 & 0x7fffff)
  t907 = (v12705 - v12716)
  t908 = (extract<31:0>(v12748) + extract<31:0>(v12770))
  t909 = (extract<31:0>(v12726) + v12772)
  t910 = (extract<31:0>(v12813) + extract<31:0>(v12806))
  t911 = (v12781 & 0x7fffff)
  t912 = (v12736 - v12829)
  t913 = (v12772 & 0x7fffff)
  t914 = (extract<31:0>(v12868) & extract<31:0>(v12770))
  t915 = (v12870 | extract<31:0>(v12852))
  t916 = (v12878 + v12820)
  t917 = extract<63:56>(v12988)
  t918 = extract<55:48>(v12988)
  t919 = extract<47:40>(v12988)
  t920 = extract<39:32>(v12988)
  t921 = extract<31:24>(v12988)
  t922 = extract<23:16>(v12988)
  t923 = extract<15:8>(v12988)
  t924 = extract<63:56>(v13057)
  t925 = extract<55:48>(v13057)
  t926 = extract<47:40>(v13057)
  t927 = extract<39:32>(v13057)
  t928 = extract<31:24>(v13057)
  t929 = extract<23:16>(v13057)
  t930 = extract<15:8>(v13057)
  t931 = (extract<31:0>(v16955) ^ extract<31:0>(v12615))
  t932 = extract<31:0>(v17024)
  t933 = extract<31:0>((v17024 + v17041))
  t934 = (v16957 ^ 0x6579603e)
  t935 = extract<63:56>(v17147)
  t936 = extract<55:48>(v17147)
  t937 = extract<47:40>(v17147)
  t938 = extract<39:32>(v17147)
  t939 = extract<31:24>(v17146)
  t940 = extract<23:16>(v17146)
  t941 = extract<15:8>(v17146)
  t942 = extract<31:0>((0xffffffffa6f5095e + v17147))
  t943 = (v17165 >> 0x11)
  t944 = extract<31:24>(v17170)
  t945 = extract<23:16>(v17170)
  t946 = extract<15:8>(v17170)
  t947 = (v17165 & 0x1ffff)
  t948 = extract<31:24>(v17187)
  t949 = extract<23:16>(v17187)
  t950 = extract<15:8>(v17187)
  t951 = extract<63:56>(v16978)
  t952 = extract<55:48>(v16978)
  t953 = extract<47:40>(v16978)
  t954 = extract<39:32>(v16978)
  t955 = extract<31:24>(v16978)
  t956 = extract<23:16>(v16978)
  t957 = extract<15:8>(v16978)
  t958 = extract<31:0>(v16978)
  t959 = (v17213 & 0x3ff800)
  t960 = extract<31:24>(v17218)
  t961 = extract<23:16>(v17218)
  t962 = extract<15:8>(v17218)
  t963 = (v17233 & 0x7ff)
  t964 = extract<31:24>(v17238)
  t965 = extract<23:16>(v17238)
  t966 = extract<15:8>(v17238)
  t967 = extract<63:56>(v16958)
  t968 = extract<55:48>(v16958)
  t969 = extract<47:40>(v16958)
  t970 = extract<39:32>(v16958)
  t971 = extract<31:24>(v16957)
  t972 = extract<23:16>(v16957)
  t973 = extract<15:8>(v16957)
  t974 = (v16957 ^ 0x6821995)
  t975 = extract<63:56>(v17267)
  t976 = extract<55:48>(v17267)
  t977 = extract<47:40>(v17267)
  t978 = extract<39:32>(v17267)
  t979 = extract<31:24>(v17266)
  t980 = extract<23:16>(v17266)
  t981 = extract<15:8>(v17266)
  t982 = extract<31:0>((0xffffffffa499e8b7 + v17267))
  t983 = extract<31:24>((0xffffffffa499e8b7 + v17267))
  t984 = extract<23:16>((0xffffffffa499e8b7 + v17267))
  t985 = extract<15:8>((0xffffffffa499e8b7 + v17267))
  t986 = (v17285 & 0x1ffff)
  t987 = extract<31:24>(v17295)
  t988 = extract<23:16>(v17295)
  t989 = extract<15:8>(v17295)
  t990 = extract<63:56>(v16997)
  t991 = extract<55:48>(v16997)
  t992 = extract<47:40>(v16997)
  t993 = extract<39:32>(v16997)
  t994 = extract<31:24>(v16997)
  t995 = extract<23:16>(v16997)
  t996 = extract<15:8>(v16997)
  t997 = extract<31:0>(v16997)
  t998 = (v17321 & 0x3ff800)
  t999 = (v17332 & 0x7ff)
  t1000 = extract<31:0>(v17014)
  t1001 = extract<31:0>(v17041)
  t1002 = extract<31:0>(v17401)
  t1003 = ((extract<7:0>((v17024 + v17041)) & 0x1f) - (((extract<7:0>(v16957) ^ 0xa5) + 0x6f) & 0x1f))
  t1004 = ((extract<7:0>((v17024 + v17041)) & 0x1f) - ((extract<7:0>((v17024 + v17041)) - (((extract<7:0>(v16957) ^ 0x3a) + 0xd4) | ((extract<7:0>(v16957) ^ 0xa5) + 0x6f))) & 0x1f))
  t1005 = extract<31:24>(v17335)
  t1006 = extract<23:16>(v17335)
  t1007 = extract<15:8>(v17335)
  t1008 = (v17324 >> 0xb)
  t1009 = extract<31:24>(v17682)
  t1010 = extract<23:16>(v17682)
  t1011 = extract<15:8>(v17682)
  t1012 = extract<63:56>(v17719)
  t1013 = extract<55:48>(v17719)
  t1014 = extract<47:40>(v17719)
  t1015 = extract<39:32>(v17719)
  t1016 = (extract<31:0>(v17721) + 0x6)
  t1017 = (0x4db44327 << (zext<32>(extract<7:0>(v17767)) & 0x1f))
  t1018 = (v17266 + 0xa499e8b7)
  t1019 = (v17804 & 0xff)
  t1020 = extract<15:8>(v17776)
  t1021 = zext<?>(v17827)
  t1022 = (v17819 * v17828)
  t1023 = extract<31:24>(v17828)
  t1024 = extract<23:16>(v17828)
  t1025 = extract<15:8>(v17828)
  t1026 = extract<15:8>(v17833)
  t1027 = zext<?>(v17847)
  t1028 = extract<31:24>(v17848)
  t1029 = extract<23:16>(v17848)
  t1030 = extract<15:8>(v17848)
  t1031 = extract<31:24>(v17804)
  t1032 = extract<23:16>(v17804)
  t1033 = extract<15:8>(v17804)
  t1034 = (v17804 & 0x1ffff)
  t1035 = extract<31:24>(v17912)
  t1036 = extract<23:16>(v17912)
  t1037 = extract<15:8>(v17912)
  t1038 = extract<31:24>(v17776)
  t1039 = extract<23:16>(v17776)
  t1040 = (v17776 & 0xff)
  t1041 = extract<31:24>(v17940)
  t1042 = extract<23:16>(v17940)
  t1043 = extract<15:8>(v17940)
  t1044 = (v17819 * v17940)
  t1045 = (v17833 << 0x8)
  t1046 = zext<?>(v17987)
  t1047 = (v17988 * v17940)
  t1048 = extract<15:8>(v17993)
  t1049 = zext<?>(v17998)
  t1050 = (v17776 >> 0x10)
  t1051 = (v18006 & 0xff)
  t1052 = (v18016 * v17819)
  t1053 = (v17988 * v17828)
  t1054 = (v18024 + v18031)
  t1055 = (v17848 + v18036)
  t1056 = (v18047 + v17999)
  t1057 = (v17993 << 0x8)
  t1058 = extract<31:0>(v18073)
  t1059 = extract<31:24>(v18065)
  t1060 = extract<23:16>(v18065)
  t1061 = extract<15:8>((extract<15:0>(v18065) + (extract<15:0>(v17962) + extract<15:0>(v17957))))
  t1062 = (v18006 * v17988)
  t1063 = (v18081 & v17804)
  t1064 = (v18106 + v18106)
  t1065 = (v17804 - v18114)
  t1066 = extract<63:56>(v18126)
  t1067 = extract<55:48>(v18126)
  t1068 = extract<47:40>(v18126)
  t1069 = extract<39:32>(v18126)
  t1070 = extract<31:24>(v18125)
  t1071 = extract<23:16>(v18125)
  t1072 = extract<15:8>(v18125)
  t1073 = (v17776 >> 0x18)
  t1074 = (v18188 * v17804)
  t1075 = (v17912 >> 0x10)
  t1076 = (v17285 >> 0x11)
  t1077 = (v17912 - v17295)
  t1078 = extract<31:0>(v18334)
  t1079 = extract<31:0>((v18206 + (v18343 * 0x2)))
  t1080 = (v18351 & 0xff)
  t1081 = (v18358 * v17940)
  t1082 = (v18342 & 0xffff)
  t1083 = (v18375 >> 0x7)
  t1084 = (v18383 * v17776)
  t1085 = (v18099 + v18196)
  t1086 = (v17828 * v18351)
  t1087 = (v18396 + v18407)
  t1088 = (v18412 + v18391)
  t1089 = (extract<31:0>(v18091) + v18366)
  t1090 = (v18421 << 0x8)
  t1091 = (v18430 + v18439)
  t1092 = (extract<15:0>(v18065) + (extract<15:0>(v17962) + extract<15:0>(v17957)))
  t1093 = zext<?>(v18456)
  t1094 = (v18447 << 0x10)
  t1095 = (v18457 | v18462)
  t1096 = (v18447 & v18351)
  t1097 = (v18125 + v18470)
  t1098 = (v18470 + v17804)
  t1099 = (v18447 & 0xffff)
  t1100 = (v18490 & 0x1ffff)
  t1101 = (v18508 >> 0x1)
  t1102 = (v18499 & 0x1ffff)
  t1103 = (v18545 - v18520)
  t1104 = extract<31:24>(v18520)
  t1105 = extract<23:16>(v18520)
  t1106 = extract<15:8>(v18520)
  t1107 = (v18545 - v17912)
  t1108 = (extract<31:0>(v18584) - extract<31:0>(v18568))
  t1109 = (v18592 << 0x11)
  t1110 = (v18603 | v18520)
  t1111 = extract<31:0>(v18530)
  t1112 = (v18611 >> (zext<32>((extract<7:0>(v16957) ^ 0x72)) & 0x1f))
  t1113 = (0x4db44327 << (zext<32>(((extract<7:0>(v16957) ^ 0x12) + 0xa)) & 0x1f))
  t1114 = extract<31:0>((v18623 + v18491))
  t1115 = (v18490 & v18622)
  t1116 = (v18655 + v18655)
  t1117 = (v18652 - v18663)
  t1118 = (v18642 & 0xff)
  t1119 = extract<15:8>(v18674)
  t1120 = zext<?>(v18695)
  t1121 = extract<31:24>(v18696)
  t1122 = extract<23:16>(v18696)
  t1123 = extract<15:8>(v18696)
  t1124 = (v18696 * v18687)
  t1125 = extract<31:24>(v18687)
  t1126 = extract<23:16>(v18687)
  t1127 = extract<15:8>(v18687)
  t1128 = extract<15:8>(v18706)
  t1129 = zext<?>(v18720)
  t1130 = (v18652 & 0x1ffff)
  t1131 = extract<31:24>(v18728)
  t1132 = extract<23:16>(v18728)
  t1133 = extract<15:8>(v18728)
  t1134 = (v18674 & 0x1ffff)
  t1135 = (v18674 & 0xff)
  t1136 = (v18757 * v18687)
  t1137 = (v18706 << 0x8)
  t1138 = extract<63:56>(v18685)
  t1139 = extract<55:48>(v18685)
  t1140 = extract<47:40>(v18685)
  t1141 = extract<39:32>(v18685)
  t1142 = extract<31:24>(v18642)
  t1143 = extract<23:16>(v18642)
  t1144 = extract<15:8>(v18642)
  t1145 = (v18642 >> 0x10)
  t1146 = (v18812 & 0xff)
  t1147 = (v18822 * v18757)
  t1148 = zext<?>(v18835)
  t1149 = extract<31:24>(v18836)
  t1150 = extract<23:16>(v18836)
  t1151 = extract<15:8>(v18836)
  t1152 = (v18757 * v18836)
  t1153 = extract<15:8>(v18846)
  t1154 = zext<?>(v18851)
  t1155 = (v18696 * v18836)
  t1156 = (v18861 + v18830)
  t1157 = (v18721 + v18866)
  t1158 = (v18875 + v18852)
  t1159 = (v18846 << 0x8)
  t1160 = (v18812 * v18696)
  t1161 = extract<31:0>(v18901)
  t1162 = (v18922 & v18674)
  t1163 = (v18925 + v18925)
  t1164 = (v18674 - v18933)
  t1165 = (v18520 >> 0x10)
  t1166 = extract<31:0>((v18958 + (v18593 * 0x2)))
  t1167 = (v18622 >> 0x10)
  t1168 = (v18970 & v18965)
  t1169 = (v18642 >> 0x18)
  t1170 = (v18990 * v18674)
  t1171 = extract<31:24>(v18745)
  t1172 = extract<23:16>(v18745)
  t1173 = extract<15:8>(v18745)
  t1174 = (v18745 >> 0x10)
  t1175 = (v18622 >> 0x11)
  t1176 = (v18728 - v18745)
  t1177 = (v18728 - v18520)
  t1178 = (extract<31:0>(v19054) - extract<31:0>(v19038))
  t1179 = extract<31:0>((v19013 + (v19063 * 0x2)))
  t1180 = (0xff & v19071)
  t1181 = (v19076 * v18687)
  t1182 = (v19062 & 0xffff)
  t1183 = (v19175 >> 0x7)
  t1184 = (v19183 * v18642)
  t1185 = (v18998 + v18917)
  t1186 = (v18836 * v19071)
  t1187 = (v19196 + v19207)
  t1188 = (v19212 + v19191)
  t1189 = (extract<31:0>(v18909) + v19084)
  t1190 = (v19221 << 0x8)
  t1191 = (v19230 + v19239)
  t1192 = (extract<15:0>(v18893) + (extract<15:0>(v18772) + extract<15:0>(v18767)))
  t1193 = zext<?>(v19256)
  t1194 = (v19247 << 0x10)
  t1195 = (v19257 | v19262)
  t1196 = (v18944 + v19270)
  t1197 = (v19270 + v18674)
  t1198 = (v19247 & v19071)
  t1199 = (v19247 & 0xffff)
  t1200 = (v19278 & 0x1ffff)
  t1201 = (v19306 >> 0x1)
  t1202 = (v19287 & 0x1ffff)
  t1203 = (v19334 - v19318)
  t1204 = (v19334 - v18745)
  t1205 = (extract<31:0>(v19368) - extract<31:0>(v19352))
  t1206 = (0x7fe0 & v19399)
  t1207 = (v19399 << 0x11)
  t1208 = (v19418 | v19318)
  t1209 = (0x3ff800 & v19426)
  t1210 = (v19426 & 0x7ff)
  t1211 = (extract<31:0>(v19456) * v19446)
  t1212 = (v19446 * v17238)
  t1213 = (v19436 >> 0xb)
  t1214 = (v17218 >> 0xb)
  t1215 = (v19446 * v19491)
  t1216 = (v19491 * v19481)
  t1217 = (v19481 * v17238)
  t1218 = (v19513 << 0xb)
  t1219 = (v19520 + v19476)
  t1220 = (v19499 << 0xb)
  t1221 = (v19539 + v19528)
  t1222 = (v19528 & 0x3fffff)
  t1223 = (0x3fffff & v19547)
  t1224 = extract<31:0>((v19578 + v19548))
  t1225 = (v19580 + 0xa6f5095e)
  t1226 = (v19410 >> 0x5)
  t1227 = (v19594 * v17238)
  t1228 = (v19602 + v19463)
  t1229 = (v19508 + v19607)
  t1230 = (v19513 >> 0xb)
  t1231 = (v19625 + v19616)
  t1232 = (v19499 >> 0xb)
  t1233 = (v19642 + v19633)
  t1234 = (0x1ffff & v19583)
  t1235 = (v19568 >> 0x11)
  t1236 = (v19476 - v19560)
  t1237 = (v19568 - v19560)
  t1238 = ((extract<31:0>(v19692) + v19650) + zext<?>(v19719))
  t1239 = (v19725 << 0x5)
  t1240 = (v19659 - v17187)
  t1241 = (extract<31:0>(v19750) + v19734)
  t1242 = (v19583 >> 0x8)
  t1243 = (v19769 & 0x100)
  t1244 = (0x7f80 & v19758)
  t1245 = (v19789 >> 0x7)
  t1246 = (v19779 | v19797)
  t1247 = (v19758 << 0x9)
  t1248 = (v19815 | v19805)
  t1249 = (v19583 << 0x8)
  t1250 = (v19833 & 0x1ff0000)
  t1251 = (v19823 & 0xffff)
  t1252 = (v19851 | v19843)
  t1253 = (v19797 & 0xe6)
  t1254 = extract<31:0>((v19860 + v19867))
  t1255 = (v19869 + v19869)
  t1256 = (v19877 - v19880)
  t1257 = extract<63:56>(v19584)
  t1258 = extract<55:48>(v19584)
  t1259 = extract<47:40>(v19584)
  t1260 = extract<39:32>(v19584)
  t1261 = extract<31:24>(v19583)
  t1262 = extract<23:16>(v19583)
  t1263 = extract<15:8>(v19583)
  t1264 = (v19583 >> 0xf)
  t1265 = (v19913 & 0x1)
  t1266 = extract<31:0>((v19922 + (v19584 * 0x2)))
  t1267 = (v19929 & 0x1ff)
  t1268 = (v19859 & 0x7fffff)
  t1269 = (v19877 & 0x7fffff)
  t1270 = (v19891 & 0x7fffff)
  t1271 = (v19954 - v19946)
  t1272 = (v19934 + zext<?>(v19972))
  t1273 = (v19954 - v19962)
  t1274 = (v19980 - zext<?>(v19991))
  t1275 = (v19934 - v19980)
  t1276 = (v19980 - v19999)
  t1277 = (extract<31:0>(v20039) - zext<?>(v20043))
  t1278 = (v19859 & 0xffffff)
  t1279 = (v19583 << 0x18)
  t1280 = (v20750 | v20760)
  t1281 = extract<31:0>((v20869 + v20881))
  t1282 = (v20883 & 0x7fffff)
  t1283 = (v2891 - v20888)
  t1284 = (extract<31:0>(v20898) + extract<31:0>(v20920))
  t1285 = (extract<31:0>(v20931) + v20922)
  t1286 = (0x7fffff & v20933)
  t1287 = (extract<31:0>(v20964) + extract<31:0>(v3113))
  t1288 = (v2988 - v20942)
  t1289 = extract<63:56>(v21025)
  t1290 = extract<55:48>(v21025)
  t1291 = extract<47:40>(v21025)
  t1292 = extract<39:32>(v21025)
  t1293 = extract<31:24>(v21025)
  t1294 = extract<23:16>(v21025)
  t1295 = extract<15:8>(v21025)
  t1296 = extract<63:56>(v21038)
  t1297 = extract<55:48>(v21038)
  t1298 = extract<47:40>(v21038)
  t1299 = extract<39:32>(v21038)
  t1300 = extract<31:24>(v21038)
  t1301 = extract<23:16>(v21038)
  t1302 = extract<15:8>(v21038)
  t1303 = extract<63:56>(v21051)
  t1304 = extract<55:48>(v21051)
  t1305 = extract<47:40>(v21051)
  t1306 = extract<39:32>(v21051)
  t1307 = extract<31:24>(v21051)
  t1308 = extract<23:16>(v21051)
  t1309 = extract<15:8>(v21051)
  t1310 = extract<63:56>(v20822)
  t1311 = extract<55:48>(v20822)
  t1312 = extract<47:40>(v20822)
  t1313 = extract<39:32>(v20822)
  t1314 = extract<31:24>(v20822)
  t1315 = extract<23:16>(v20822)
  t1316 = extract<15:8>(v20822)
  t1317 = (v20922 & 0x7fffff)
  t1318 = (extract<31:0>(v21130) & extract<31:0>(v20920))
  t1319 = (v21132 | extract<31:0>(v21103))
  t1320 = (v21140 + v20971)
  t1321 = extract<63:56>(v21256)
  t1322 = extract<55:48>(v21256)
  t1323 = extract<47:40>(v21256)
  t1324 = extract<39:32>(v21256)
  t1325 = extract<31:24>(v21256)
  t1326 = extract<23:16>(v21256)
  t1327 = extract<15:8>(v21256)
  t1328 = extract<63:56>(v21775)
  t1329 = extract<55:48>(v21775)
  t1330 = extract<47:40>(v21775)
  t1331 = extract<39:32>(v21775)
  t1332 = extract<31:24>(v21775)
  t1333 = extract<23:16>(v21775)
  t1334 = extract<15:8>(v21775)
  t1335 = extract<63:56>(v21815)
  t1336 = extract<55:48>(v21815)
  t1337 = extract<47:40>(v21815)
  t1338 = extract<39:32>(v21815)
  t1339 = extract<31:24>(v21815)
  t1340 = extract<23:16>(v21815)
  t1341 = extract<15:8>(v21815)
  t1342 = extract<63:56>(v21828)
  t1343 = extract<55:48>(v21828)
  t1344 = extract<47:40>(v21828)
  t1345 = extract<39:32>(v21828)
  t1346 = extract<31:24>(v21828)
  t1347 = extract<23:16>(v21828)
  t1348 = extract<15:8>(v21828)
  t1349 = extract<63:56>(v21972)
  t1350 = extract<55:48>(v21972)
  t1351 = extract<47:40>(v21972)
  t1352 = extract<39:32>(v21972)
  t1353 = extract<31:24>(v21972)
  t1354 = extract<23:16>(v21972)
  t1355 = extract<15:8>(v21972)
  t1356 = extract<63:56>(v21998)
  t1357 = extract<55:48>(v21998)
  t1358 = extract<47:40>(v21998)
  t1359 = extract<39:32>(v21998)
  t1360 = extract<31:24>(v21998)
  t1361 = extract<23:16>(v21998)
  t1362 = extract<15:8>(v21998)
  t1363 = extract<63:56>(v22024)
  t1364 = extract<55:48>(v22024)
  t1365 = extract<47:40>(v22024)
  t1366 = extract<39:32>(v22024)
  t1367 = extract<31:24>(v22024)
  t1368 = extract<23:16>(v22024)
  t1369 = extract<15:8>(v22024)
  t1370 = extract<63:56>(v22037)
  t1371 = extract<55:48>(v22037)
  t1372 = extract<47:40>(v22037)
  t1373 = extract<39:32>(v22037)
  t1374 = extract<31:24>(v22037)
  t1375 = extract<23:16>(v22037)
  t1376 = extract<15:8>(v22037)
  t1377 = extract<63:56>(v22052)
  t1378 = extract<55:48>(v22052)
  t1379 = extract<47:40>(v22052)
  t1380 = extract<39:32>(v22052)
  t1381 = extract<31:24>(v22052)
  t1382 = extract<23:16>(v22052)
  t1383 = extract<15:8>(v22052)
  t1384 = extract<63:56>(v22067)
  t1385 = extract<55:48>(v22067)
  t1386 = extract<47:40>(v22067)
  t1387 = extract<39:32>(v22067)
  t1388 = extract<31:24>(v22067)
  t1389 = extract<23:16>(v22067)
  t1390 = extract<15:8>(v22067)
  t1391 = extract<63:56>(v21968)
  t1392 = extract<55:48>(v21968)
  t1393 = extract<47:40>(v21968)
  t1394 = extract<39:32>(v21968)
  t1395 = extract<31:24>(v21968)
  t1396 = extract<23:16>(v21968)
  t1397 = extract<15:8>(v21968)
  t1398 = extract<63:56>(v22065)
  t1399 = extract<55:48>(v22065)
  t1400 = extract<47:40>(v22065)
  t1401 = extract<39:32>(v22065)
  t1402 = extract<31:24>(v22065)
  t1403 = extract<23:16>(v22065)
  t1404 = extract<15:8>(v22065)
  t1405 = extract<63:56>(v22050)
  t1406 = extract<55:48>(v22050)
  t1407 = extract<47:40>(v22050)
  t1408 = extract<39:32>(v22050)
  t1409 = extract<31:24>(v22050)
  t1410 = extract<23:16>(v22050)
  t1411 = extract<15:8>(v22050)
  t1412 = extract<63:56>(v22555)
  t1413 = extract<55:48>(v22555)
  t1414 = extract<47:40>(v22555)
  t1415 = extract<39:32>(v22555)
  t1416 = extract<31:24>(v22555)
  t1417 = extract<23:16>(v22555)
  t1418 = extract<15:8>(v22555)
  t1419 = (v23559 - v23566)
  t1420 = (extract<31:0>(v23585) & extract<31:0>(v23491))
  t1421 = extract<63:56>(v23628)
  t1422 = extract<55:48>(v23628)
  t1423 = extract<47:40>(v23628)
  t1424 = extract<39:32>(v23628)
  t1425 = extract<31:24>(v23627)
  t1426 = extract<23:16>(v23627)
  t1427 = extract<15:8>(v23627)
  t1428 = (extract<31:0>(v23950) & 0x1)
  t1429 = extract<63:56>(v24008)
  t1430 = extract<55:48>(v24008)
  t1431 = extract<47:40>(v24008)
  t1432 = extract<39:32>(v24008)
  t1433 = extract<31:24>(v24007)
  t1434 = extract<23:16>(v24007)
  t1435 = extract<15:8>(v24007)
  t1436 = extract<63:56>(v24037)
  t1437 = extract<55:48>(v24037)
  t1438 = extract<47:40>(v24037)
  t1439 = extract<39:32>(v24037)
  t1440 = extract<31:24>(v24037)
  t1441 = extract<23:16>(v24037)
  t1442 = extract<15:8>(v24037)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e1278: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400e1155: mov rbp, rsp
    rbp = v2770;

    // 0x1400e1167: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1400e119f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1400e11b8: imul rcx, rax
    rcx = t1;

    // 0x1400e11c2: mov eax, ecx
    rax = t2;

    // 0x1400e11c4: and eax, r11d
    rax = t3;

    // 0x1400e11c7: mov esi, eax
    rsi = t3;

    // 0x1400e11cf: lea edi, [rdx + rcx]
    rdi = t4;

    // 0x1400e11d2: and edi, r11d
    rdi = t5;

    // 0x1400e11d5: lea r14d, [rcx + rdx]
    r14 = t6;

    // 0x1400e11d9: add r14d, 0x7fffdc
    r14 = t7;

    // 0x1400e11e0: and r14d, r11d
    r14 = t8;

    // 0x1400e11e3: mov rax, rdx
    rax = v2792;

    // 0x1400e11e6: mov r15, rdx
    r15 = v2792;

    // 0x1400e11f4: mov rdx, rcx
    rdx = v2882;

    // 0x1400e11f7: mov r8, rcx
    r8 = v2882;

    // 0x1400e11fa: shr rdx, 0x17
    rdx = t9;

    // 0x1400e11fe: mov ecx, edx
    rcx = t10;

    // 0x1400e1200: mov r10, rdx
    r10 = v2965;

    // 0x1400e120a: and ecx, r11d
    rcx = t11;

    // 0x1400e120d: mov r9d, ecx
    r9 = t11;

    // 0x1400e1219: lea ebx, [rax + r10]
    rbx = t12;

    // 0x1400e121d: mov esi, ebx
    rsi = t12;

    // 0x1400e121f: and esi, r11d
    rsi = t13;

    // 0x1400e1227: seta cl
    rcx = t14;

    // 0x1400e122a: lea edi, [rcx + r11]
    rdi = t15;

    // 0x1400e122e: add edi, ebx
    rdi = t16;

    // 0x1400e1230: mov ebx, edi
    rbx = t16;

    // 0x1400e1232: shl rdi, 0x17
    rdi = t17;

    // 0x1400e1236: or r14, rdi
    r14 = t18;

    // 0x1400e1239: and ebx, r11d
    rbx = t19;

    // 0x1400e123c: mov rdi, r15
    rdi = v2941;

    // 0x1400e1243: mov r15, r8
    r15 = v2963;

    // 0x1400e1246: mov r10, r8
    r10 = v2963;

    // 0x1400e1250: shr r15, 0x2e
    r15 = t20;

    // 0x1400e125a: mov r13d, r9d
    r13 = t11;

    // 0x1400e1264: seta r8b
    r8 = t21;

    // 0x1400e1277: or r9d, r8d
    r9 = t22;

    // 0x1400e127c: seta al
    rax = t23;

    // 0x1400e127f: add edi, r15d
    rdi = t24;

    // 0x1400e1289: add edi, r9d
    rdi = t25;

    // 0x1400e128c: or cl, al
    rcx = t26;

    // 0x1400e128e: movzx eax, cl
    rax = t27;

    // 0x1400e1291: add eax, edi
    rax = t28;

    // 0x1400e1293: dec eax
    rax = t29;

    // 0x1400e1295: shl rax, 0x2e
    rax = t30;

    // 0x1400e12a3: mov r9, r14
    r9 = v3074;

    // 0x1400e12a6: and r9, r8
    r9 = t31;

    // 0x1400e12a9: or r9, rax
    r9 = t32;

    // 0x1400e12ba: sub r9, rax
    r9 = t33;

    // 0x1400e12bd: mov r14, qword ptr [rbp - 8]
    r14 = v2854;

    // 0x1400e12c5: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1400e12cd: add r10d, eax
    r10 = t34;

    // 0x1400e12d0: and r10d, r11d
    r10 = t35;

    // 0x1400e12d3: mov rsi, rax
    rsi = v3296;

    // 0x1400e12d6: shr rsi, 0x17
    rsi = t36;

    // 0x1400e12e3: seta cl
    rcx = t37;

    // 0x1400e12e6: add esi, ecx
    rsi = t38;

    // 0x1400e12e8: mov rdx, qword ptr [rbp - 0x200]
    rdx = v2965;

    // 0x1400e12ef: add edx, esi
    rdx = t39;

    // 0x1400e12f1: mov edi, edx
    rdi = t39;

    // 0x1400e12f3: shl rdx, 0x17
    rdx = t40;

    // 0x1400e12f7: or r10, rdx
    r10 = t41;

    // 0x1400e12fa: and edi, r11d
    rdi = t42;

    // 0x1400e12fd: shr rax, 0x2e
    rax = t43;

    // 0x1400e1301: add eax, r15d
    rax = t44;

    // 0x1400e1309: seta bl
    rbx = t45;

    // 0x1400e1314: sete dl
    rdx = t46;

    // 0x1400e1317: and edx, ecx
    rdx = t47;

    // 0x1400e1319: or edx, ebx
    rdx = t48;

    // 0x1400e131b: add edx, eax
    rdx = t49;

    // 0x1400e131d: shl rdx, 0x2e
    rdx = t50;

    // 0x1400e1321: mov rax, r10
    rax = v3370;

    // 0x1400e1324: and rax, r8
    rax = t51;

    // 0x1400e132e: sub rax, r10
    rax = t52;

    // 0x1400e1331: mov rsi, rax
    rsi = v3477;

    // 0x1400e1334: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1400e1364: add rsi, rdx
    rsi = t53;

    // 0x1400e1367: mov r11, rsi
    r11 = v3537;

    // 0x1400e1387: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1400e1392: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1400e139e: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1400e13ad: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1400e13bc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e13cb: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1400e13e6: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e13f5: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1400e1404: mov sil, byte ptr [r9 + r10]
    rsi = t54;

    // 0x1400e1417: mov ebx, esi
    rbx = t55;

    // 0x1400e1419: and bl, 0x1f
    rbx = t56;

    // 0x1400e1429: imul rsi, r8
    rsi = t57;

    // 0x1400e1431: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1400e143e: and bl, sil
    rbx = t58;

    // 0x1400e155c: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1400e1780: mov r10, r8
    r10 = v5055;

    // 0x1400e17ef: mov rax, rsi
    rax = v5249;

    // 0x1400e1808: mov cl, byte ptr [rbp - 0x90]
    rcx = t59;

    // 0x1400e180e: shr eax, cl
    rax = t60;

    // 0x1400e1810: mov ecx, eax
    rcx = t60;

    // 0x1400e1812: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3706;

    // 0x1400e1816: and cl, sil
    rcx = t61;

    // 0x1400e1819: lea edx, [rax + rsi]
    rdx = t62;

    // 0x1400e181c: mov rdi, rsi
    rdi = v5306;

    // 0x1400e181f: mov ebx, edx
    rbx = t62;

    // 0x1400e1821: lea esi, [rcx + rcx]
    rsi = t63;

    // 0x1400e1824: sub dl, sil
    rdx = t64;

    // 0x1400e1827: and bl, 0x1f
    rbx = t65;

    // 0x1400e182a: shr dil, 5
    rdi = t54;

    // 0x1400e182e: shr al, 5
    rax = t66;

    // 0x1400e1831: shr cl, 4
    rcx = t61;

    // 0x1400e1837: adc al, dil
    rax = t67;

    // 0x1400e183a: and dl, 0x1f
    rdx = t68;

    // 0x1400e183f: sbb al, cl
    rax = t69;

    // 0x1400e1841: shl al, 5
    rax = t70;

    // 0x1400e1844: or al, dl
    rax = t71;

    // 0x1400e184d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3719;

    // 0x1400e1862: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x1400e18ad: sub rcx, rdx
    rcx = v5476;

    // 0x1400e18b0: add rcx, qword ptr [rbp - 0xa0]
    rcx = t72;

    // 0x1400e18b7: add rdx, rax
    rdx = v5466;

    // 0x1400e18bf: add rdx, rcx
    rdx = v5506;

    // 0x1400e18f8: mov rsi, rax
    rsi = v5578;

    // 0x1400e18fb: mov rdi, rax
    rdi = v5578;

    // 0x1400e1905: mov rcx, rsi
    rcx = v5598;

    // 0x1400e190c: mov rax, rsi
    rax = v5598;

    // 0x1400e1927: mov rsi, rdi
    rsi = v5589;

    // 0x1400e1931: mov rcx, rsi
    rcx = v5649;

    // 0x1400e1938: mov r8, rsi
    r8 = v5649;

    // 0x1400e1956: mov rsi, rdi
    rsi = v5589;

    // 0x1400e1959: mov r9, rdi
    r9 = v5589;

    // 0x1400e196a: mov rcx, rsi
    rcx = v5720;

    // 0x1400e1971: mov rdi, rsi
    rdi = v5720;

    // 0x1400e1992: mov r10, r8
    r10 = v5685;

    // 0x1400e19bd: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3693;

    // 0x1400e19c4: sub r14, r13
    r14 = t73;

    // 0x1400e19d6: or r8, rcx
    r8 = v5751;

    // 0x1400e19e7: mov r8, r9
    r8 = v5700;

    // 0x1400e19f1: mov rcx, r8
    rcx = v5856;

    // 0x1400e19f8: mov r9, r8
    r9 = v5856;

    // 0x1400e1a24: lea rcx, [rdx + r14]
    rcx = t74;

    // 0x1400e1a28: imul rcx, rdi
    rcx = v5924;

    // 0x1400e1a2c: mov rbx, r12
    rbx = v5414;

    // 0x1400e1a2f: mov rsi, r13
    rsi = v5809;

    // 0x1400e1a32: sub rbx, r13
    rbx = t75;

    // 0x1400e1a35: add rdx, rbx
    rdx = t76;

    // 0x1400e1a38: sub rdx, rcx
    rdx = t77;

    // 0x1400e1a3b: add rax, r13
    rax = t78;

    // 0x1400e1a3e: add rax, rcx
    rax = t79;

    // 0x1400e1a45: add rax, rdx
    rax = v5966;

    // 0x1400e1a73: lea rdx, [rcx + r14]
    rdx = t80;

    // 0x1400e1a77: imul rdx, rdi
    rdx = v6020;

    // 0x1400e1a7b: add rcx, rbx
    rcx = t81;

    // 0x1400e1a7e: sub rcx, rdx
    rcx = t82;

    // 0x1400e1a81: add rax, r13
    rax = t83;

    // 0x1400e1a84: add rax, rdx
    rax = t84;

    // 0x1400e1a8b: add rax, rcx
    rax = v6050;

    // 0x1400e1ab9: lea rdx, [rcx + r14]
    rdx = t85;

    // 0x1400e1abd: imul rdx, rdi
    rdx = v6104;

    // 0x1400e1ac1: add rcx, rbx
    rcx = t86;

    // 0x1400e1ac4: sub rcx, rdx
    rcx = t87;

    // 0x1400e1ac7: add rax, r13
    rax = t88;

    // 0x1400e1aca: add rax, rdx
    rax = t89;

    // 0x1400e1ad1: add rax, rcx
    rax = v6134;

    // 0x1400e1afc: lea rcx, [rax + r14]
    rcx = t90;

    // 0x1400e1b00: imul rcx, rdi
    rcx = v6177;

    // 0x1400e1b04: add rax, rbx
    rax = t91;

    // 0x1400e1b07: sub rax, rcx
    rax = t92;

    // 0x1400e1b0a: add rdx, r13
    rdx = t93;

    // 0x1400e1b0d: add rdx, rcx
    rdx = t94;

    // 0x1400e1b14: add rdx, rax
    rdx = v6207;

    // 0x1400e1b1b: mov rax, rdi
    rax = v5917;

    // 0x1400e1b1e: imul rax, r14
    rax = v5811;

    // 0x1400e1b22: mov rdx, rax
    rdx = v6240;

    // 0x1400e1b3f: add r14, rax
    r14 = t95;

    // 0x1400e1b42: add rax, rbx
    rax = t96;

    // 0x1400e1b45: sub rbx, rdx
    rbx = t97;

    // 0x1400e1b48: mov r13, rbx
    r13 = v6281;

    // 0x1400e1b4b: add rdx, rsi
    rdx = t98;

    // 0x1400e1b55: add rcx, rsi
    rcx = t99;

    // 0x1400e1b58: imul r14, rdi
    r14 = v6265;

    // 0x1400e1b5c: sub rax, r14
    rax = t100;

    // 0x1400e1b5f: add rcx, r14
    rcx = t101;

    // 0x1400e1b66: add rcx, rax
    rcx = v6330;

    // 0x1400e1b7a: mov r9, r15
    r9 = v5424;

    // 0x1400e1b97: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3628;

    // 0x1400e1bd6: mov r10, r12
    r10 = v5414;

    // 0x1400e1bdc: mov rbx, rdx
    rbx = v6384;

    // 0x1400e1bfd: imul rcx, rdi
    rcx = v6484;

    // 0x1400e1c11: add rdx, rax
    rdx = v6514;

    // 0x1400e1c40: imul rcx, rdi
    rcx = v6564;

    // 0x1400e1c4e: mov r12, r10
    r12 = v6455;

    // 0x1400e1c62: add rdx, rax
    rdx = v6629;

    // 0x1400e1c6c: mov rax, r8
    rax = v6156;

    // 0x1400e1c72: mov r10, qword ptr [rbp - 0x28]
    r10 = v6072;

    // 0x1400e1ca2: imul rax, rdi
    rax = v6737;

    // 0x1400e1cdd: mov r13, r8
    r13 = v6156;

    // 0x1400e1db9: mov rax, qword ptr [rbp - 0x28]
    rax = v6072;

    // 0x1400e1dcb: mov r10, qword ptr [rbp - 0x80]
    r10 = v6156;

    // 0x1400e1e37: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7184;

    // 0x1400e1e8d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6219;

    // 0x1400e1ec7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x1400e1edb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6445;

    // 0x1400e1ee5: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v7569;

    // 0x1400e1f03: add rdx, rax
    rdx = v7605;

    // 0x1400e1f27: mov rax, qword ptr [rbp - 0xe0]
    rax = v6394;

    // 0x1400e1f41: mov r8, rax
    r8 = v7666;

    // 0x1400e1f44: mov r11, rdi
    r11 = v7470;

    // 0x1400e1f99: mov r12, r8
    r12 = v7681;

    // 0x1400e201b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7470;

    // 0x1400e2028: mov rax, r12
    rax = v7815;

    // 0x1400e20e7: mov rax, qword ptr [rbp - 0xf8]
    rax = v6291;

    // 0x1400e20ee: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6722;

    // 0x1400e213b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6445;

    // 0x1400e2145: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v8435;

    // 0x1400e2163: add rdx, rax
    rdx = v8471;

    // 0x1400e216d: mov rax, rsi
    rax = v8354;

    // 0x1400e2170: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5988;

    // 0x1400e2179: mov r8, rax
    r8 = v8502;

    // 0x1400e218b: mov r13, rdi
    r13 = v8504;

    // 0x1400e2260: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5988;

    // 0x1400e226d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8502;

    // 0x1400e22d2: mov rax, qword ptr [rbp - 0x18]
    rax = v8888;

    // 0x1400e2329: mov rax, qword ptr [rbp - 0xb0]
    rax = v6342;

    // 0x1400e236a: mov r12, qword ptr [rbp - 0x38]
    r12 = v2794;

    // 0x1400e237e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6445;

    // 0x1400e2388: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v9273;

    // 0x1400e2390: mov r15, qword ptr [rbp - 0x68]
    r15 = v6455;

    // 0x1400e239a: mov r13, qword ptr [rbp - 0x98]
    r13 = v3628;

    // 0x1400e23ac: add rdx, rax
    rdx = v9313;

    // 0x1400e23bb: mov r8, rdi
    r8 = v9175;

    // 0x1400e23e5: mov r11, r8
    r11 = v9346;

    // 0x1400e2429: mov r14, r11
    r14 = v9418;

    // 0x1400e24ab: mov r8, r15
    r8 = v9285;

    // 0x1400e24ae: mov rax, r15
    rax = v9285;

    // 0x1400e24c1: mov r10, qword ptr [rbp - 8]
    r10 = v2854;

    // 0x1400e24d1: imul rcx, rax
    rcx = v9752;

    // 0x1400e24ef: mov r15, r12
    r15 = v9252;

    // 0x1400e24f2: mov rcx, r8
    rcx = v9738;

    // 0x1400e2505: imul rdx, rax
    rdx = v9827;

    // 0x1400e2530: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6445;

    // 0x1400e253a: mov rdx, r8
    rdx = v9738;

    // 0x1400e255d: imul rsi, rax
    rsi = v9924;

    // 0x1400e256e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5917;

    // 0x1400e2575: mov rsi, rbx
    rsi = v9887;

    // 0x1400e2578: imul rsi, r9
    rsi = v9965;

    // 0x1400e259f: mov r14, qword ptr [rbp - 0x70]
    r14 = v5464;

    // 0x1400e25a7: sub rcx, rdx
    rcx = v9897;

    // 0x1400e25b0: add rdi, rdx
    rdi = v10036;

    // 0x1400e25b7: mov r12, r10
    r12 = v9760;

    // 0x1400e25ba: add rdi, rcx
    rdi = v10044;

    // 0x1400e25de: mov r11, r15
    r11 = v9813;

    // 0x1400e2602: add rcx, rdx
    rcx = v10117;

    // 0x1400e2616: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5589;

    // 0x1400e2624: mov rcx, rdx
    rcx = v10159;

    // 0x1400e262b: mov rsi, rdx
    rsi = v10159;

    // 0x1400e2643: mov r10, rsi
    r10 = v10199;

    // 0x1400e2657: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6072;

    // 0x1400e265b: mov rsi, rbx
    rsi = v10221;

    // 0x1400e265e: xor rsi, rdx
    rsi = v10219;

    // 0x1400e2665: mov rcx, rsi
    rcx = v10232;

    // 0x1400e266c: mov rax, rsi
    rax = v10232;

    // 0x1400e2683: mov r8, rbx
    r8 = v10221;

    // 0x1400e2686: xor r8, rdi
    r8 = v10268;

    // 0x1400e268d: mov rcx, r8
    rcx = v10279;

    // 0x1400e2694: mov rsi, r8
    rsi = v10279;

    // 0x1400e26b6: mov rdi, rbx
    rdi = v10221;

    // 0x1400e26b9: xor rdi, rdx
    rdi = v10330;

    // 0x1400e26c0: mov rcx, rdi
    rcx = v10341;

    // 0x1400e26c7: mov r8, rdi
    r8 = v10341;

    // 0x1400e2717: imul rdx, r9
    rdx = v10432;

    // 0x1400e272e: mov r8, rbx
    r8 = v10221;

    // 0x1400e2731: xor r8, rdi
    r8 = v10460;

    // 0x1400e2738: mov rcx, r8
    rcx = v10471;

    // 0x1400e273f: mov r9, r8
    r9 = v10471;

    // 0x1400e2766: mov r9, rdi
    r9 = v10535;

    // 0x1400e2773: mov r8, rbx
    r8 = v10221;

    // 0x1400e2776: xor r8, rdi
    r8 = v10539;

    // 0x1400e277d: mov rcx, r8
    rcx = v10550;

    // 0x1400e2784: mov r10, r8
    r10 = v10550;

    // 0x1400e27a9: mov rax, r10
    rax = v10608;

    // 0x1400e27c0: add r10, rdx
    r10 = v10440;

    // 0x1400e27cd: mov r9, qword ptr [rbp - 0x148]
    r9 = v3487;

    // 0x1400e27d4: mov rax, r9
    rax = v10660;

    // 0x1400e27d7: xor rax, rsi
    rax = v10658;

    // 0x1400e27de: mov rcx, rax
    rcx = v10671;

    // 0x1400e27e5: mov rdx, rax
    rdx = v10671;

    // 0x1400e27fc: mov r8, r9
    r8 = v10660;

    // 0x1400e27ff: xor r8, rdi
    r8 = v10707;

    // 0x1400e2806: mov rcx, r8
    rcx = v10718;

    // 0x1400e280d: mov rax, r8
    rax = v10718;

    // 0x1400e282f: mov rdi, r9
    rdi = v10660;

    // 0x1400e2832: xor rdi, rsi
    rdi = v10769;

    // 0x1400e2839: mov rcx, rdi
    rcx = v10780;

    // 0x1400e2840: mov r8, rdi
    r8 = v10780;

    // 0x1400e286e: mov rdi, r14
    rdi = v10014;

    // 0x1400e2891: mov r14, r8
    r14 = v10879;

    // 0x1400e28a7: mov rdi, r9
    rdi = v10660;

    // 0x1400e28aa: xor rdi, rsi
    rdi = v10901;

    // 0x1400e28b1: mov rcx, rdi
    rcx = v10912;

    // 0x1400e28b8: mov r8, rdi
    r8 = v10912;

    // 0x1400e28e8: mov rdi, r9
    rdi = v10660;

    // 0x1400e28eb: xor rdi, rsi
    rdi = v10978;

    // 0x1400e28f2: mov rcx, rdi
    rcx = v10989;

    // 0x1400e28f9: mov r8, rdi
    r8 = v10989;

    // 0x1400e2923: sub r8, r14
    r8 = v11056;

    // 0x1400e2949: sub r8, rax
    r8 = v11110;

    // 0x1400e2952: mov rdx, r12
    rdx = v10056;

    // 0x1400e2976: imul rsi, qword ptr [rbp - 0x88]
    rsi = t102;

    // 0x1400e299f: lea edi, [rsi + rcx]
    rdi = t103;

    // 0x1400e29a2: and edi, eax
    rdi = t104;

    // 0x1400e29a4: mov r12, rcx
    r12 = v11177;

    // 0x1400e29b6: mov r9, rsi
    r9 = v11169;

    // 0x1400e29b9: shr r9, 0x17
    r9 = t105;

    // 0x1400e29c2: seta bl
    rbx = t106;

    // 0x1400e29c5: add r9d, ebx
    r9 = t107;

    // 0x1400e29c8: add r12d, r9d
    r12 = t107;

    // 0x1400e29cb: mov r14d, r12d
    r14 = t107;

    // 0x1400e29ce: shl r12, 0x17
    r12 = t108;

    // 0x1400e29d2: or rdi, r12
    rdi = t109;

    // 0x1400e29d5: shr rsi, 0x2e
    rsi = t110;

    // 0x1400e29dd: add ecx, esi
    rcx = t111;

    // 0x1400e29df: and r14d, eax
    r14 = t112;

    // 0x1400e29e7: seta sil
    rsi = t113;

    // 0x1400e29f5: sete r11b
    r11 = t114;

    // 0x1400e29f9: and r11d, ebx
    r11 = t115;

    // 0x1400e29fc: or r11d, esi
    r11 = t116;

    // 0x1400e29ff: add r11d, ecx
    r11 = t117;

    // 0x1400e2a02: shl r11, 0x2e
    r11 = t118;

    // 0x1400e2a10: and rdi, rax
    rdi = t119;

    // 0x1400e2a13: or rdi, r11
    rdi = t120;

    // 0x1400e2a20: mov r11, rdi
    r11 = v11387;

    // 0x1400e2a23: xor r11, rsi
    r11 = t121;

    // 0x1400e2a26: imul r11, rsi
    r11 = t122;

    // 0x1400e2a2a: mov rcx, r11
    rcx = v11405;

    // 0x1400e2a2d: shr rcx, 0x3c
    rcx = t123;

    // 0x1400e2a31: mov r9, r11
    r9 = v11405;

    // 0x1400e2a34: shr r9, 0x20
    r9 = t124;

    // 0x1400e2a38: shr r9, cl
    r9 = t125;

    // 0x1400e2a3b: xor r9, r11
    r9 = t126;

    // 0x1400e2a48: mov r14, rdi
    r14 = v11387;

    // 0x1400e2a4b: xor r14, rbx
    r14 = t127;

    // 0x1400e2a4e: imul r14, rbx
    r14 = t128;

    // 0x1400e2a52: mov rcx, r14
    rcx = v11452;

    // 0x1400e2a55: shr rcx, 0x3c
    rcx = t129;

    // 0x1400e2a59: mov r11, r14
    r11 = v11452;

    // 0x1400e2a5c: shr r11, 0x20
    r11 = t130;

    // 0x1400e2a60: shr r11, cl
    r11 = t131;

    // 0x1400e2a63: imul r9, rsi
    r9 = t132;

    // 0x1400e2a67: xor r11, r14
    r11 = t133;

    // 0x1400e2a6a: imul r11, rbx
    r11 = t134;

    // 0x1400e2a6e: xor r9, r11
    r9 = t135;

    // 0x1400e2a7d: xor rbx, r9
    rbx = t136;

    // 0x1400e2a80: setne al
    rax = t137;

    // 0x1400e2a91: mov r14, rdi
    r14 = v11387;

    // 0x1400e2a94: xor r14, r9
    r14 = t138;

    // 0x1400e2a97: imul r14, r9
    r14 = t139;

    // 0x1400e2a9b: mov rcx, r14
    rcx = v11543;

    // 0x1400e2a9e: shr rcx, 0x3c
    rcx = t140;

    // 0x1400e2aa2: mov r12, r14
    r12 = v11543;

    // 0x1400e2aa5: shr r12, 0x20
    r12 = t141;

    // 0x1400e2aa9: shr r12, cl
    r12 = t142;

    // 0x1400e2aac: xor r12, r14
    r12 = t143;

    // 0x1400e2aaf: imul r12, r9
    r12 = t144;

    // 0x1400e2ab3: xor r12, r11
    r12 = t145;

    // 0x1400e2ac2: xor rcx, r12
    rcx = t146;

    // 0x1400e2ac5: setne al
    rax = t147;

    // 0x1400e2acf: or rcx, rbx
    rcx = t148;

    // 0x1400e2ad2: sete r14b
    r14 = t149;

    // 0x1400e2ae0: mov r12, rdi
    r12 = v11387;

    // 0x1400e2ae3: xor r12, rbx
    r12 = t150;

    // 0x1400e2ae6: imul r12, rbx
    r12 = t151;

    // 0x1400e2aea: mov rcx, r12
    rcx = v11639;

    // 0x1400e2aed: shr rcx, 0x3c
    rcx = t152;

    // 0x1400e2af1: mov r13, r12
    r13 = v11639;

    // 0x1400e2af4: shr r13, 0x20
    r13 = t153;

    // 0x1400e2af8: shr r13, cl
    r13 = t154;

    // 0x1400e2afb: xor r13, r12
    r13 = t155;

    // 0x1400e2afe: imul r13, rbx
    r13 = t156;

    // 0x1400e2b02: and r14b, dl
    r14 = t157;

    // 0x1400e2b05: xor r13, r11
    r13 = t158;

    // 0x1400e2b17: setne al
    rax = t159;

    // 0x1400e2b26: sete al
    rax = t160;

    // 0x1400e2b2f: mov rsi, rax
    rsi = v11729;

    // 0x1400e2b3c: mov r12, rdi
    r12 = v11387;

    // 0x1400e2b3f: xor r12, r14
    r12 = t161;

    // 0x1400e2b42: imul r12, r14
    r12 = t162;

    // 0x1400e2b46: mov rcx, r12
    rcx = v11749;

    // 0x1400e2b49: shr rcx, 0x3c
    rcx = t163;

    // 0x1400e2b4d: mov rax, r12
    rax = v11749;

    // 0x1400e2b50: shr rax, 0x20
    rax = t164;

    // 0x1400e2b54: shr rax, cl
    rax = t165;

    // 0x1400e2b57: xor rax, r12
    rax = t166;

    // 0x1400e2b5a: imul rax, r14
    rax = t167;

    // 0x1400e2b5e: xor rax, r11
    rax = t168;

    // 0x1400e2b68: mov r14, rax
    r14 = v11789;

    // 0x1400e2b6b: sub r14, r10
    r14 = t169;

    // 0x1400e2b6e: mov rbx, qword ptr [rbp - 0x130]
    rbx = v10883;

    // 0x1400e2b75: sub r14, rbx
    r14 = v11809;

    // 0x1400e2b78: sub r14, r15
    r14 = v11819;

    // 0x1400e2b7b: sub r14, r8
    r14 = v11827;

    // 0x1400e2b88: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5528;

    // 0x1400e2b8f: mov rax, rdx
    rax = v11845;

    // 0x1400e2b99: mov rcx, rax
    rcx = v11856;

    // 0x1400e2ba0: mov r12, rax
    r12 = v11856;

    // 0x1400e2bb4: add r11, r14
    r11 = t170;

    // 0x1400e2bc8: mov r13, rdx
    r13 = v11845;

    // 0x1400e2bcb: mov r8, rdx
    r8 = v11845;

    // 0x1400e2bd5: mov rcx, r13
    rcx = v11919;

    // 0x1400e2bdc: mov r14, r13
    r14 = v11919;

    // 0x1400e2c07: mov rax, r8
    rax = v11910;

    // 0x1400e2c0a: mov r9, r8
    r9 = v11910;

    // 0x1400e2c14: mov rcx, rax
    rcx = v11988;

    // 0x1400e2c1b: mov r13, rax
    r13 = v11988;

    // 0x1400e2c40: mov r8, rsi
    r8 = v11736;

    // 0x1400e2c57: mov r12, r9
    r12 = v11979;

    // 0x1400e2c61: mov rcx, r12
    rcx = v12081;

    // 0x1400e2c68: mov r13, r12
    r13 = v12081;

    // 0x1400e2c99: mov rsi, rcx
    rsi = v12151;

    // 0x1400e2ca6: mov rdx, r9
    rdx = v11979;

    // 0x1400e2cb0: mov rcx, rdx
    rcx = v12171;

    // 0x1400e2cb7: mov r9, rdx
    r9 = v12171;

    // 0x1400e2cd2: mov rax, r9
    rax = v12211;

    // 0x1400e2cd8: sub rax, rbx
    rax = v12231;

    // 0x1400e2cdb: sub rax, r15
    rax = v12239;

    // 0x1400e2cde: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11152;

    // 0x1400e2ce5: sub rax, rdx
    rax = v12247;

    // 0x1400e2ce8: sub rax, r11
    rax = v12257;

    // 0x1400e2cff: add r10, qword ptr [rbp - 0x68]
    r10 = v12283;

    // 0x1400e2d03: add r10, rdx
    r10 = v12291;

    // 0x1400e2d06: add r10, r11
    r10 = v12299;

    // 0x1400e2d14: add r10, rcx
    r10 = v12307;

    // 0x1400e2d1e: or r8, rsi
    r8 = v12158;

    // 0x1400e2d32: mov rax, qword ptr [rbp - 0xe8]
    rax = v3602;

    // 0x1400e2d39: imul rcx, rax
    rcx = t171;

    // 0x1400e2d41: add rcx, rax
    rcx = v12369;

    // 0x1400e2d59: mov r9, qword ptr [rbp - 0x88]
    r9 = v3615;

    // 0x1400e2d60: imul r10, r9
    r10 = t172;

    // 0x1400e2d64: mov rax, qword ptr [rbp - 0x168]
    rax = v11020;

    // 0x1400e2d6b: or rax, qword ptr [rbp - 0xd8]
    rax = v10866;

    // 0x1400e2d76: or rax, qword ptr [rbp - 0x90]
    rax = v10579;

    // 0x1400e2d84: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5917;

    // 0x1400e2d8b: or rdx, rax
    rdx = v12446;

    // 0x1400e2d95: imul rdx, r9
    rdx = v12402;

    // 0x1400e2da3: mov rsi, rdx
    rsi = v12466;

    // 0x1400e2da6: imul rsi, r8
    rsi = t173;

    // 0x1400e2daa: add rsi, r10
    rsi = t174;

    // 0x1400e2dad: imul rdx, rcx
    rdx = t175;

    // 0x1400e2db1: mov r14, r9
    r14 = v12402;

    // 0x1400e2db4: imul r14, r8
    r14 = t176;

    // 0x1400e2dc2: mov r15, rdi
    r15 = v11387;

    // 0x1400e2dc5: xor r15, r10
    r15 = t177;

    // 0x1400e2dc8: imul r15, r10
    r15 = t178;

    // 0x1400e2dcc: mov rcx, r15
    rcx = v12507;

    // 0x1400e2dcf: shr rcx, 0x3c
    rcx = t179;

    // 0x1400e2dd3: mov rax, r15
    rax = v12507;

    // 0x1400e2dd6: shr rax, 0x20
    rax = t180;

    // 0x1400e2dda: shr rax, cl
    rax = t181;

    // 0x1400e2de7: add r11, r14
    r11 = t182;

    // 0x1400e2dea: xor rax, r15
    rax = t183;

    // 0x1400e2ded: imul rax, r10
    rax = t184;

    // 0x1400e2df1: mov r14, rax
    r14 = v12553;

    // 0x1400e2e05: xor rdi, r10
    rdi = t185;

    // 0x1400e2e08: imul rdi, r10
    rdi = t186;

    // 0x1400e2e0c: mov rcx, rdi
    rcx = v12579;

    // 0x1400e2e0f: shr rcx, 0x3c
    rcx = t187;

    // 0x1400e2e13: mov rax, rdi
    rax = v12579;

    // 0x1400e2e16: shr rax, 0x20
    rax = t188;

    // 0x1400e2e1a: shr rax, cl
    rax = t189;

    // 0x1400e2e1d: xor rax, rdi
    rax = t190;

    // 0x1400e2e20: imul rax, r10
    rax = t191;

    // 0x1400e2e2b: xor rax, r14
    rax = t192;

    // 0x1400e2e3f: xor rdi, rax
    rdi = t193;

    // 0x1400e2e4c: add rcx, rdi
    rcx = t194;

    // 0x1400e2e4f: add r11, rdx
    r11 = t195;

    // 0x1400e2e5a: add rsi, r11
    rsi = v12478;

    // 0x1400e2e60: imul r8, r9
    r8 = t196;

    // 0x1400e2e64: mov rax, qword ptr [rbp - 0x40]
    rax = v3750;

    // 0x1400e2e68: mov r10d, eax
    r10 = t197;

    // 0x1400e2e71: and r10d, r15d
    r10 = t198;

    // 0x1400e2e74: lea edi, [rcx + rax]
    rdi = t199;

    // 0x1400e2e77: and edi, r15d
    rdi = t200;

    // 0x1400e2e7a: mov r13, rax
    r13 = v12698;

    // 0x1400e2e7d: shr r13, 0x17
    r13 = t201;

    // 0x1400e2e81: mov r12d, r13d
    r12 = t202;

    // 0x1400e2e84: and r12d, r15d
    r12 = t203;

    // 0x1400e2e8c: mov r15, rcx
    r15 = v12659;

    // 0x1400e2e8f: shr r15, 0x17
    r15 = t204;

    // 0x1400e2e99: seta r14b
    r14 = t205;

    // 0x1400e2e9d: add r15d, r14d
    r15 = t206;

    // 0x1400e2ea0: add r13d, r15d
    r13 = t207;

    // 0x1400e2ea3: mov r10d, r13d
    r10 = t207;

    // 0x1400e2ea6: shl r13, 0x17
    r13 = t208;

    // 0x1400e2eaa: or rdi, r13
    rdi = t209;

    // 0x1400e2ead: shr rax, 0x2e
    rax = t210;

    // 0x1400e2eb1: shr rcx, 0x2e
    rcx = t211;

    // 0x1400e2eb5: add ecx, eax
    rcx = t212;

    // 0x1400e2eb7: and r10d, ebx
    r10 = t213;

    // 0x1400e2ec0: seta r13b
    r13 = t214;

    // 0x1400e2ece: sete r10b
    r10 = t215;

    // 0x1400e2ed2: and r10d, r14d
    r10 = t216;

    // 0x1400e2ed5: or r10d, r13d
    r10 = t217;

    // 0x1400e2ed8: add r10d, ecx
    r10 = t218;

    // 0x1400e2edb: shl r10, 0x2e
    r10 = t219;

    // 0x1400e2ee9: and rdi, rcx
    rdi = t220;

    // 0x1400e2eec: or rdi, r10
    rdi = t221;

    // 0x1400e2ef9: imul rcx, rdi
    rcx = t222;

    // 0x1400e2efd: add rcx, r8
    rcx = t223;

    // 0x1400e2f00: sub rdx, r11
    rdx = v12486;

    // 0x1400e2f0d: imul rdi, r9
    rdi = t224;

    // 0x1400e2f11: add rcx, rdx
    rcx = t225;

    // 0x1400e2f14: add rdi, rdx
    rdi = t226;

    // 0x1400e2f1c: add rsi, rcx
    rsi = v12679;

    // 0x1400e2f1f: sub rdi, rcx
    rdi = v12954;

    // 0x1400e2f22: mov rax, qword ptr [rbp - 0xf0]
    rax = v12158;

    // 0x1400e2f2d: add rdi, rsi
    rdi = v12966;

    // 0x1400e2f37: mov rcx, qword ptr [rbp - 0x188]
    rcx = v11606;

    // 0x1400e2f3e: or rcx, qword ptr [rbp - 0x50]
    rcx = t227;

    // 0x1400e2f42: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11710;

    // 0x1400e2f49: or rdx, rcx
    rdx = t228;

    // 0x1400e2f4c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11519;

    // 0x1400e2f50: or rcx, rdx
    rcx = t229;

    // 0x1400e2f53: or rcx, rax
    rcx = v13027;

    // 0x1400e2f60: imul rax, rcx
    rax = t230;

    // 0x1400e2f6e: add rcx, rax
    rcx = t231;

    // 0x1400e2f71: imul rcx, qword ptr [rbp - 0x48]
    rcx = t232;

    // 0x1400e2f7d: mov r15, qword ptr [rbp - 0x28]
    r15 = v6072;

    // 0x1400e2f81: mov r12, qword ptr [rbp - 0x58]
    r12 = v5988;

    // 0x1400e2f89: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7470;

    // 0x1400e2f8d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8502;

    // 0x1400e2f9a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9418;

    // 0x1400e2fa3: mov r13, r15
    r13 = v13072;

    // 0x1400e2ffd: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6156;

    // 0x1400e3018: mov rax, qword ptr [rbp - 0xd0]
    rax = v7815;

    // 0x1400e304d: mov r10, rdi
    r10 = v13427;

    // 0x1400e3064: mov rdx, qword ptr [rbp - 8]
    rdx = v13123;

    // 0x1400e3075: mov r11, qword ptr [rbp - 0x50]
    r11 = v13183;

    // 0x1400e308b: mov r13, qword ptr [rbp - 0x30]
    r13 = v13249;

    // 0x1400e30e3: mov rax, qword ptr [rbp - 0x10]
    rax = v8930;

    // 0x1400e30f3: mov r14, rdx
    r14 = v13466;

    // 0x1400e30fa: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7184;

    // 0x1400e310f: mov rdx, rax
    rdx = v13688;

    // 0x1400e3116: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8910;

    // 0x1400e311d: mov rax, qword ptr [rbp - 0x18]
    rax = v8888;

    // 0x1400e3123: mov r10, qword ptr [rbp - 0x158]
    r10 = v7206;

    // 0x1400e312a: mov r12, qword ptr [rbp - 0x20]
    r12 = v8046;

    // 0x1400e3145: mov r15, r14
    r15 = v13710;

    // 0x1400e314e: mov r14, rcx
    r14 = v13821;

    // 0x1400e3157: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13491;

    // 0x1400e3169: mov r11, r15
    r11 = v13866;

    // 0x1400e31b4: mov rdx, rbx
    rdx = v13843;

    // 0x1400e31bc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13527;

    // 0x1400e31eb: mov rax, rdx
    rax = v13969;

    // 0x1400e322f: mov rax, qword ptr [rbp - 0x78]
    rax = v13557;

    // 0x1400e3254: mov r9, qword ptr [rbp - 0x20]
    r9 = v8046;

    // 0x1400e325e: mov rax, qword ptr [rbp - 0x80]
    rax = v13853;

    // 0x1400e3268: mov r12, rcx
    r12 = v13971;

    // 0x1400e326e: mov r13, qword ptr [rbp - 0x28]
    r13 = v14016;

    // 0x1400e32a7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v13603;

    // 0x1400e32d9: mov r11, qword ptr [rbp - 0x78]
    r11 = v13557;

    // 0x1400e32e1: mov r9, qword ptr [rbp - 8]
    r9 = v13821;

    // 0x1400e32f0: mov rbx, rax
    rbx = v14226;

    // 0x1400e32f3: mov rdx, r12
    rdx = v14244;

    // 0x1400e330c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14093;

    // 0x1400e3318: mov r13, qword ptr [rbp - 0x48]
    r13 = v14188;

    // 0x1400e331c: mov rax, qword ptr [rbp - 0x60]
    rax = v14269;

    // 0x1400e3334: mov rax, qword ptr [rbp - 0x140]
    rax = v8079;

    // 0x1400e336a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14016;

    // 0x1400e337a: mov r12, r13
    r12 = v14499;

    // 0x1400e337d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14269;

    // 0x1400e33d4: mov r13, r9
    r13 = v14753;

    // 0x1400e3406: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v13603;

    // 0x1400e3457: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13649;

    // 0x1400e34a4: mov rax, qword ptr [rbp - 0x58]
    rax = v13684;

    // 0x1400e34a8: mov r15, qword ptr [rbp - 0x18]
    r15 = v8888;

    // 0x1400e34f3: mov rax, qword ptr [rbp - 8]
    rax = v13821;

    // 0x1400e3500: mov rax, qword ptr [rbp - 0x80]
    rax = v13853;

    // 0x1400e3504: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8046;

    // 0x1400e3532: mov rax, qword ptr [rbp - 0x128]
    rax = v14244;

    // 0x1400e3545: mov rbx, qword ptr [rbp - 0x138]
    rbx = v8910;

    // 0x1400e3582: mov rax, qword ptr [rbp - 0x28]
    rax = v14016;

    // 0x1400e35ba: mov rax, qword ptr [rbp - 0x48]
    rax = v14188;

    // 0x1400e35c3: mov r15, rax
    r15 = v15435;

    // 0x1400e35c6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v8079;

    // 0x1400e35ff: mov rdx, qword ptr [rbp - 0x170]
    rdx = v14753;

    // 0x1400e361d: mov rcx, rdx
    rcx = v15551;

    // 0x1400e3693: mov rdx, qword ptr [rbp - 0x88]
    rdx = v15011;

    // 0x1400e369d: or rdx, rax
    rdx = v15751;

    // 0x1400e36ce: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5589;

    // 0x1400e36d5: mov rdx, rdi
    rdx = v15801;

    // 0x1400e36df: mov rcx, rdx
    rcx = v15812;

    // 0x1400e36e6: mov rsi, rdx
    rsi = v15812;

    // 0x1400e3708: mov rcx, rdi
    rcx = v15861;

    // 0x1400e370f: mov rax, rdi
    rax = v15861;

    // 0x1400e373f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5528;

    // 0x1400e376f: mov rdi, rsi
    rdi = v15974;

    // 0x1400e3873: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15974;

    // 0x1400e391e: mov rdx, qword ptr [rbp - 8]
    rdx = v15784;

    // 0x1400e3925: imul rax, qword ptr [rbp - 0xa0]
    rax = v16674;

    // 0x1400e392d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15767;

    // 0x1400e3937: mov rax, qword ptr [rbp - 0x148]
    rax = v3487;

    // 0x1400e393e: add rax, rdx
    rax = v16696;

    // 0x1400e3949: add rcx, rax
    rcx = v16688;

    // 0x1400e394c: mov r8, rcx
    r8 = v16718;

    // 0x1400e394f: sub rdx, rax
    rdx = v16696;

    // 0x1400e3952: mov r9, rdx
    r9 = v16728;

    // 0x1400e3955: mov rdi, qword ptr [rbp - 0x2a0]
    rdi = v5249;

    // 0x1400e395e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5528;

    // 0x1400e3977: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v5065;

    // 0x1400e3984: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v5016;

    // 0x1400e39b4: mov rsi, rcx
    rsi = v16869;

    // 0x1400e39dc: or rdi, rsi
    rdi = v16935;

    // 0x1400e39ed: mov r13, qword ptr [rbp - 0xe8]
    r13 = v12553;

    // 0x1400e39f4: xor r13d, dword ptr [rbp - 0x220]
    r13 = t233;

    // 0x1400e3a05: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12630;

    // 0x1400e3a0c: xor rax, rcx
    rax = t234;

    // 0x1400e3a19: add r14, rax
    r14 = t235;

    // 0x1400e3a26: xor rax, rcx
    rax = t236;

    // 0x1400e3a33: add r15, rax
    r15 = t237;

    // 0x1400e3a36: mov ecx, r13d
    rcx = t233;

    // 0x1400e3a39: xor cl, 0x3a
    rcx = t238;

    // 0x1400e3a3c: add cl, 0xd4
    rcx = t239;

    // 0x1400e3a3f: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3508;

    // 0x1400e3a46: add sil, cl
    rsi = t240;

    // 0x1400e3a49: mov eax, r13d
    rax = t233;

    // 0x1400e3a4c: xor al, 0xa5
    rax = t241;

    // 0x1400e3a4e: add al, 0x6f
    rax = t242;

    // 0x1400e3a50: mov ebx, esi
    rbx = t243;

    // 0x1400e3a52: lea edx, [rsi + rax]
    rdx = t244;

    // 0x1400e3a55: or sil, al
    rsi = t245;

    // 0x1400e3a58: mov edi, edx
    rdi = t244;

    // 0x1400e3a5a: sub dl, sil
    rdx = t246;

    // 0x1400e3a70: add r8, r10
    r8 = v16726;

    // 0x1400e3a77: sub r9, r10
    r9 = v16736;

    // 0x1400e3a81: mov esi, r13d
    rsi = t233;

    // 0x1400e3a84: xor esi, 0x6579603e
    rsi = t247;

    // 0x1400e3a8e: lea r8d, [rsi - 0x590af6a2]
    r8 = t248;

    // 0x1400e3a95: mov esi, r8d
    rsi = t248;

    // 0x1400e3a98: shr esi, 0x11
    rsi = t249;

    // 0x1400e3aa7: and r8d, r10d
    r8 = t250;

    // 0x1400e3ab2: mov esi, r14d
    rsi = t251;

    // 0x1400e3abb: and esi, r8d
    rsi = t252;

    // 0x1400e3ac1: mov esi, r14d
    rsi = t253;

    // 0x1400e3aca: and esi, r9d
    rsi = t254;

    // 0x1400e3ad0: mov esi, r13d
    rsi = t233;

    // 0x1400e3ada: xor esi, 0x6821995
    rsi = t255;

    // 0x1400e3ae4: lea r12d, [rsi - 0x5b661749]
    r12 = t256;

    // 0x1400e3af2: and r12d, r10d
    r12 = t257;

    // 0x1400e3b00: mov r11d, r15d
    r11 = t258;

    // 0x1400e3b03: and r11d, r8d
    r11 = t259;

    // 0x1400e3b06: mov esi, r15d
    rsi = t260;

    // 0x1400e3b09: and esi, r9d
    rsi = t261;

    // 0x1400e3b12: mov r8d, ecx
    r8 = t262;

    // 0x1400e3b15: and r8b, 0x1f
    r8 = t263;

    // 0x1400e3b19: and bl, 0x1f
    rbx = t264;

    // 0x1400e3b1c: mov r9d, eax
    r9 = t265;

    // 0x1400e3b1f: and r9b, 0x1f
    r9 = t266;

    // 0x1400e3b23: and dil, 0x1f
    rdi = t267;

    // 0x1400e3b27: shr cl, 5
    rcx = t268;

    // 0x1400e3b2a: shr al, 5
    rax = t269;

    // 0x1400e3b30: adc cl, 0
    rcx = t268;

    // 0x1400e3b33: mov ebx, ecx
    rbx = t270;

    // 0x1400e3b35: or bl, al
    rbx = t271;

    // 0x1400e3b3a: adc cl, al
    rcx = t272;

    // 0x1400e3b3c: and dl, 0x1f
    rdx = t273;

    // 0x1400e3b42: sbb cl, bl
    rcx = t274;

    // 0x1400e3b44: shl cl, 5
    rcx = t275;

    // 0x1400e3b47: or cl, dl
    rcx = t276;

    // 0x1400e3b49: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3502;

    // 0x1400e3bda: shr r11d, 0xb
    r11 = t277;

    // 0x1400e3bf7: mov ecx, r13d
    rcx = t233;

    // 0x1400e3bfa: xor cl, 0x12
    rcx = t278;

    // 0x1400e3c04: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1400e3c16: add ecx, 6
    rcx = t279;

    // 0x1400e3c19: shl eax, cl
    rax = t280;

    // 0x1400e3c1b: mov ecx, eax
    rcx = t280;

    // 0x1400e3c20: mov rax, qword ptr [rbp - 0x18]
    rax = v17267;

    // 0x1400e3c24: add eax, edi
    rax = t255;

    // 0x1400e3c26: add eax, 0xa499e8b7
    rax = t281;

    // 0x1400e3c2b: mov r11d, eax
    r11 = t281;

    // 0x1400e3c2e: mov r14d, eax
    r14 = t281;

    // 0x1400e3c36: and r11d, eax
    r11 = t282;

    // 0x1400e3c39: movzx eax, ch
    rax = t283;

    // 0x1400e3c3c: mov ebx, r11d
    rbx = t282;

    // 0x1400e3c3f: imul ebx, eax
    rbx = t284;

    // 0x1400e3c42: mov r13d, eax
    r13 = t283;

    // 0x1400e3c48: movzx eax, bh
    rax = t285;

    // 0x1400e3c51: mov esi, ebx
    rsi = t284;

    // 0x1400e3c74: mov edx, r14d
    rdx = t281;

    // 0x1400e3c7b: mov eax, r14d
    rax = t281;

    // 0x1400e3c7e: and eax, r8d
    rax = t286;

    // 0x1400e3c87: mov r9d, ecx
    r9 = t280;

    // 0x1400e3c8d: mov eax, ecx
    rax = t280;

    // 0x1400e3c94: and eax, edi
    rax = t287;

    // 0x1400e3c99: mov ebx, r11d
    rbx = t282;

    // 0x1400e3c9c: imul ebx, eax
    rbx = t288;

    // 0x1400e3c9f: shl esi, 8
    rsi = t289;

    // 0x1400e3ca5: add si, bx
    rsi = t290;

    // 0x1400e3ca8: setb r8b
    r8 = t291;

    // 0x1400e3cac: movzx ecx, dh
    rcx = t292;

    // 0x1400e3caf: mov ebx, ecx
    rbx = t292;

    // 0x1400e3cb1: imul ebx, eax
    rbx = t293;

    // 0x1400e3cb4: movzx eax, bh
    rax = t294;

    // 0x1400e3cb7: mov r14d, ebx
    r14 = t293;

    // 0x1400e3cba: mov edx, r9d
    rdx = t280;

    // 0x1400e3cbd: shr edx, 0x10
    rdx = t295;

    // 0x1400e3cc0: mov ebx, edx
    rbx = t295;

    // 0x1400e3cc2: and ebx, edi
    rbx = t296;

    // 0x1400e3cc4: imul ebx, r11d
    rbx = t297;

    // 0x1400e3cc8: mov edi, ecx
    rdi = t292;

    // 0x1400e3cca: imul edi, r13d
    rdi = t298;

    // 0x1400e3cce: add ebx, edi
    rbx = t299;

    // 0x1400e3cd0: mov r9d, dword ptr [rbp - 0xc8]
    r9 = t285;

    // 0x1400e3cd7: add r9d, ebx
    r9 = t300;

    // 0x1400e3cda: add r9d, eax
    r9 = t301;

    // 0x1400e3cdd: shl r14d, 8
    r14 = t302;

    // 0x1400e3ce1: add r14w, si
    r14 = t303;

    // 0x1400e3ce5: mov edi, r14d
    rdi = t304;

    // 0x1400e3cef: adc r9w, r8w
    r9 = t305;

    // 0x1400e3cf3: imul edx, ecx
    rdx = t306;

    // 0x1400e3cf6: mov ebx, dword ptr [rbp - 0x18]
    rbx = t281;

    // 0x1400e3cf9: and edi, ebx
    rdi = t307;

    // 0x1400e3cfb: add edi, edi
    rdi = t308;

    // 0x1400e3cfd: mov ecx, ebx
    rcx = t281;

    // 0x1400e3cff: sub ecx, edi
    rcx = t309;

    // 0x1400e3d08: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16997;

    // 0x1400e3d0c: shr rcx, 0x16
    rcx = t310;

    // 0x1400e3d18: mov r11d, dword ptr [rbp - 0x198]
    r11 = t277;

    // 0x1400e3d2f: mov r14d, dword ptr [rbp - 0x10]
    r14 = t280;

    // 0x1400e3d33: shr r14d, 0x18
    r14 = t311;

    // 0x1400e3d37: imul r14d, ebx
    r14 = t312;

    // 0x1400e3d3b: mov r12d, dword ptr [rbp - 0x118]
    r12 = t286;

    // 0x1400e3d42: mov r13d, r12d
    r13 = t286;

    // 0x1400e3d45: shr r13d, 0x10
    r13 = t313;

    // 0x1400e3d49: mov r15d, dword ptr [rbp - 0x140]
    r15 = t256;

    // 0x1400e3d50: shr r15d, 0x11
    r15 = t314;

    // 0x1400e3da1: adc bx, r15w
    rbx = t315;

    // 0x1400e3da5: add ebx, r10d
    rbx = t316;

    // 0x1400e3da8: lea ecx, [r13 + rbx*2]
    rcx = t317;

    // 0x1400e3dad: mov edi, ecx
    rdi = t317;

    // 0x1400e3db5: and edi, r10d
    rdi = t318;

    // 0x1400e3db8: imul edi, dword ptr [rbp - 0x60]
    rdi = t319;

    // 0x1400e3dbc: mov r8d, ebx
    r8 = t316;

    // 0x1400e3dc5: and r8d, r15d
    r8 = t320;

    // 0x1400e3dc8: shr r8d, 7
    r8 = t321;

    // 0x1400e3dcc: imul r8d, dword ptr [rbp - 0x10]
    r8 = t322;

    // 0x1400e3dd1: add edx, r14d
    rdx = t323;

    // 0x1400e3dd4: mov eax, dword ptr [rbp - 0x78]
    rax = t283;

    // 0x1400e3dd7: imul eax, ecx
    rax = t324;

    // 0x1400e3dda: add edx, eax
    rdx = t325;

    // 0x1400e3ddc: add edx, r8d
    rdx = t326;

    // 0x1400e3ddf: add r9d, edi
    r9 = t327;

    // 0x1400e3de2: shl edx, 8
    rdx = t328;

    // 0x1400e3de5: add r9d, edx
    r9 = t329;

    // 0x1400e3de8: movzx edi, word ptr [rbp - 0xc0]
    rdi = t330;

    // 0x1400e3def: mov eax, r9d
    rax = t329;

    // 0x1400e3df2: shl eax, 0x10
    rax = t331;

    // 0x1400e3df5: or edi, eax
    rdi = t332;

    // 0x1400e3df7: mov r11d, r9d
    r11 = t329;

    // 0x1400e3dfa: and r9d, ecx
    r9 = t333;

    // 0x1400e3dfd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v18126;

    // 0x1400e3e04: add esi, edi
    rsi = t334;

    // 0x1400e3e06: add edi, dword ptr [rbp - 0x18]
    rdi = t335;

    // 0x1400e3e09: and r11d, r15d
    r11 = t336;

    // 0x1400e3e0c: mov r13d, esi
    r13 = t334;

    // 0x1400e3e14: and r13d, edx
    r13 = t337;

    // 0x1400e3e17: mov rax, qword ptr [rbp - 0xe8]
    rax = v16958;

    // 0x1400e3e1e: xor al, 0x72
    rax = t338;

    // 0x1400e3e20: shr r11d, 1
    r11 = t339;

    // 0x1400e3e23: and edi, edx
    rdi = t340;

    // 0x1400e3e2c: adc r9w, 0
    r9 = t341;

    // 0x1400e3e34: adc r11w, bx
    r11 = t342;

    // 0x1400e3e38: sub r11d, r9d
    r11 = t343;

    // 0x1400e3e3b: mov edi, r11d
    rdi = t343;

    // 0x1400e3e3e: shl edi, 0x11
    rdi = t344;

    // 0x1400e3e41: or edi, r13d
    rdi = t345;

    // 0x1400e3e44: mov ecx, eax
    rcx = t346;

    // 0x1400e3e46: shr edi, cl
    rdi = t347;

    // 0x1400e3e48: mov rcx, qword ptr [rbp - 0x148]
    rcx = v17721;

    // 0x1400e3e4f: add cl, 0xa
    rcx = t348;

    // 0x1400e3e52: mov rax, qword ptr [rbp - 0x38]
    rax = v17748;

    // 0x1400e3e56: shl eax, cl
    rax = t349;

    // 0x1400e3e58: mov rcx, rsi
    rcx = v18491;

    // 0x1400e3e5b: lea ebx, [rdi + rsi]
    rbx = t350;

    // 0x1400e3e5e: and ecx, edi
    rcx = t351;

    // 0x1400e3e60: add ecx, ecx
    rcx = t352;

    // 0x1400e3e62: mov esi, ebx
    rsi = t350;

    // 0x1400e3e64: sub ebx, ecx
    rbx = t353;

    // 0x1400e3e66: mov ecx, eax
    rcx = t349;

    // 0x1400e3e68: mov r8, rax
    r8 = v18643;

    // 0x1400e3e6b: and ecx, r10d
    rcx = t354;

    // 0x1400e3e6e: movzx edx, bh
    rdx = t355;

    // 0x1400e3e77: imul edx, ecx
    rdx = t356;

    // 0x1400e3e7a: mov r15d, ecx
    r15 = t354;

    // 0x1400e3e80: movzx ecx, dh
    rcx = t357;

    // 0x1400e3e83: mov r14d, edx
    r14 = t356;

    // 0x1400e3e8b: and esi, eax
    rsi = t358;

    // 0x1400e3e93: mov r9d, ebx
    r9 = t353;

    // 0x1400e3e96: and r9d, eax
    r9 = t359;

    // 0x1400e3e99: mov edx, ebx
    rdx = t353;

    // 0x1400e3ea0: and edx, esi
    rdx = t360;

    // 0x1400e3ea2: mov r10d, edx
    r10 = t360;

    // 0x1400e3ea5: imul r10d, r15d
    r10 = t361;

    // 0x1400e3ea9: shl r14d, 8
    r14 = t362;

    // 0x1400e3eb0: add r14w, r10w
    r14 = t363;

    // 0x1400e3eb4: setb r15b
    r15 = t364;

    // 0x1400e3eb8: mov rax, r8
    rax = v18685;

    // 0x1400e3ebf: mov r10d, eax
    r10 = t349;

    // 0x1400e3ec2: shr r10d, 0x10
    r10 = t365;

    // 0x1400e3ec6: mov r12d, r10d
    r12 = t365;

    // 0x1400e3ec9: and r12d, esi
    r12 = t366;

    // 0x1400e3ecc: imul r12d, edx
    r12 = t367;

    // 0x1400e3ed0: movzx esi, ah
    rsi = t368;

    // 0x1400e3ed6: imul edx, esi
    rdx = t369;

    // 0x1400e3ed9: movzx eax, dh
    rax = t370;

    // 0x1400e3edc: mov r13d, edx
    r13 = t369;

    // 0x1400e3edf: mov r8d, dword ptr [rbp - 0x150]
    r8 = t355;

    // 0x1400e3ee6: mov edx, r8d
    rdx = t355;

    // 0x1400e3ee9: imul edx, esi
    rdx = t371;

    // 0x1400e3eec: add edx, r12d
    rdx = t372;

    // 0x1400e3eef: add ecx, edx
    rcx = t373;

    // 0x1400e3ef1: add ecx, eax
    rcx = t374;

    // 0x1400e3ef3: shl r13d, 8
    r13 = t375;

    // 0x1400e3ef7: add r13w, r14w
    r13 = t376;

    // 0x1400e3efb: adc cx, r15w
    rcx = t377;

    // 0x1400e3eff: imul r10d, r8d
    r10 = t378;

    // 0x1400e3f03: mov eax, r13d
    rax = t379;

    // 0x1400e3f06: and eax, ebx
    rax = t380;

    // 0x1400e3f08: add eax, eax
    rax = t381;

    // 0x1400e3f0a: mov esi, ebx
    rsi = t353;

    // 0x1400e3f0c: sub esi, eax
    rsi = t382;

    // 0x1400e3f0e: mov edx, dword ptr [rbp - 0x20]
    rdx = t337;

    // 0x1400e3f11: mov eax, edx
    rax = t337;

    // 0x1400e3f13: shr eax, 0x10
    rax = t383;

    // 0x1400e3f16: lea eax, [rax + r11*2]
    rax = t384;

    // 0x1400e3f1a: mov r14d, edi
    r14 = t347;

    // 0x1400e3f1d: shr edi, 0x10
    rdi = t385;

    // 0x1400e3f20: and edi, eax
    rdi = t386;

    // 0x1400e3f22: mov r12, qword ptr [rbp - 0x38]
    r12 = v18685;

    // 0x1400e3f26: mov r15d, r12d
    r15 = t349;

    // 0x1400e3f29: shr r15d, 0x18
    r15 = t387;

    // 0x1400e3f2d: imul r15d, ebx
    r15 = t388;

    // 0x1400e3f38: mov eax, r9d
    rax = t359;

    // 0x1400e3f3b: shr eax, 0x10
    rax = t389;

    // 0x1400e3f3e: shr r14d, 0x11
    r14 = t390;

    // 0x1400e3f42: mov r8d, dword ptr [rbp - 0x148]
    r8 = t358;

    // 0x1400e3f4c: adc di, 0
    rdi = t391;

    // 0x1400e3f53: adc r14w, r11w
    r14 = t392;

    // 0x1400e3f57: sub r14d, edi
    r14 = t393;

    // 0x1400e3f5a: lea edi, [rax + r14*2]
    rdi = t394;

    // 0x1400e3f63: and edx, edi
    rdx = t395;

    // 0x1400e3f65: imul edx, dword ptr [rbp - 0x10]
    rdx = t396;

    // 0x1400e3f69: mov rax, qword ptr [rbp - 0x2e0]
    rax = v6424;

    // 0x1400e3f70: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v6759;

    // 0x1400e3f77: mov r9, qword ptr [rbp - 0x2c0]
    r9 = v6774;

    // 0x1400e3f8c: mov r8, qword ptr [rbp - 0x2d8]
    r8 = v6526;

    // 0x1400e3fa8: mov r8, qword ptr [rbp - 0x2d0]
    r8 = v6641;

    // 0x1400e3fc4: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v7617;

    // 0x1400e3fe0: mov r8, qword ptr [rbp - 0x290]
    r8 = v8483;

    // 0x1400e3ffc: mov r8, qword ptr [rbp - 0x260]
    r8 = v9325;

    // 0x1400e400e: mov eax, r14d
    rax = t393;

    // 0x1400e4017: and eax, r8d
    rax = t397;

    // 0x1400e401a: shr eax, 7
    rax = t398;

    // 0x1400e401d: imul eax, r12d
    rax = t399;

    // 0x1400e4021: add r15d, r10d
    r15 = t400;

    // 0x1400e4024: mov r9d, dword ptr [rbp - 0x18]
    r9 = t368;

    // 0x1400e4028: imul r9d, edi
    r9 = t401;

    // 0x1400e402c: add r15d, r9d
    r15 = t402;

    // 0x1400e402f: add r15d, eax
    r15 = t403;

    // 0x1400e4032: add ecx, edx
    rcx = t404;

    // 0x1400e4034: shl r15d, 8
    r15 = t405;

    // 0x1400e4038: add ecx, r15d
    rcx = t406;

    // 0x1400e403b: movzx edx, r13w
    rdx = t407;

    // 0x1400e403f: mov eax, ecx
    rax = t406;

    // 0x1400e4041: shl eax, 0x10
    rax = t408;

    // 0x1400e4044: or edx, eax
    rdx = t409;

    // 0x1400e4046: add esi, edx
    rsi = t410;

    // 0x1400e4048: add edx, ebx
    rdx = t411;

    // 0x1400e404a: mov eax, ecx
    rax = t406;

    // 0x1400e404c: and ecx, edi
    rcx = t412;

    // 0x1400e404e: and eax, r8d
    rax = t413;

    // 0x1400e405c: and esi, edi
    rsi = t414;

    // 0x1400e405e: shr eax, 1
    rax = t415;

    // 0x1400e4060: and edx, edi
    rdx = t416;

    // 0x1400e406a: adc cx, 0
    rcx = t417;

    // 0x1400e4074: adc ax, r14w
    rax = t418;

    // 0x1400e4082: mov rdi, qword ptr [rbp - 0x258]
    rdi = v9785;

    // 0x1400e408d: sub eax, ecx
    rax = t419;

    // 0x1400e4095: and r9d, eax
    r9 = t420;

    // 0x1400e4098: shl eax, 0x11
    rax = t421;

    // 0x1400e409b: or eax, esi
    rax = t422;

    // 0x1400e40a2: and edi, eax
    rdi = t423;

    // 0x1400e40a9: and eax, ecx
    rax = t424;

    // 0x1400e40ab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16978;

    // 0x1400e40af: shr rcx, 0x16
    rcx = t425;

    // 0x1400e40b3: imul ecx, eax
    rcx = t426;

    // 0x1400e40b6: mov r14, rcx
    r14 = v19464;

    // 0x1400e40b9: mov edx, eax
    rdx = t424;

    // 0x1400e40bb: mov esi, eax
    rsi = t424;

    // 0x1400e40bd: mov r15d, dword ptr [rbp - 0x48]
    r15 = t254;

    // 0x1400e40c1: imul esi, r15d
    rsi = t427;

    // 0x1400e40c5: shr edi, 0xb
    rdi = t428;

    // 0x1400e40c8: mov eax, dword ptr [rbp - 0x30]
    rax = t252;

    // 0x1400e40cb: shr eax, 0xb
    rax = t429;

    // 0x1400e40ce: imul edx, eax
    rdx = t430;

    // 0x1400e40d1: mov r11d, eax
    r11 = t429;

    // 0x1400e40d4: mov eax, edi
    rax = t428;

    // 0x1400e40d6: imul r11d, edi
    r11 = t431;

    // 0x1400e40da: imul eax, r15d
    rax = t432;

    // 0x1400e40de: mov ecx, eax
    rcx = t432;

    // 0x1400e40e0: shl ecx, 0xb
    rcx = t433;

    // 0x1400e40e3: add ecx, esi
    rcx = t434;

    // 0x1400e40e5: mov edi, edx
    rdi = t430;

    // 0x1400e40e7: shl edi, 0xb
    rdi = t435;

    // 0x1400e40ea: add edi, ecx
    rdi = t436;

    // 0x1400e40ec: mov ebx, ecx
    rbx = t434;

    // 0x1400e40f3: and ebx, ecx
    rbx = t437;

    // 0x1400e40f5: and ecx, edi
    rcx = t438;

    // 0x1400e40f7: mov r8d, ecx
    r8 = t438;

    // 0x1400e40fa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17147;

    // 0x1400e40fe: lea r12d, [rcx + rdi]
    r12 = t439;

    // 0x1400e4102: add r12d, 0xa6f5095e
    r12 = t440;

    // 0x1400e4109: mov edi, r9d
    rdi = t420;

    // 0x1400e410c: shr edi, 5
    rdi = t441;

    // 0x1400e410f: imul edi, r15d
    rdi = t442;

    // 0x1400e4113: add edi, r14d
    rdi = t443;

    // 0x1400e4116: add r11d, edi
    r11 = t444;

    // 0x1400e4119: shr eax, 0xb
    rax = t445;

    // 0x1400e411c: add eax, r11d
    rax = t446;

    // 0x1400e411f: shr edx, 0xb
    rdx = t447;

    // 0x1400e4122: add edx, eax
    rdx = t448;

    // 0x1400e4124: and r13d, r12d
    r13 = t449;

    // 0x1400e4127: mov eax, r8d
    rax = t438;

    // 0x1400e412a: shr eax, 0x11
    rax = t450;

    // 0x1400e4131: seta dil
    rdi = t451;

    // 0x1400e413f: mov rcx, qword ptr [rbp - 0x268]
    rcx = v9847;

    // 0x1400e414d: adc edi, edx
    rdi = t452;

    // 0x1400e414f: shl edi, 5
    rdi = t453;

    // 0x1400e4156: adc ax, word ptr [rbp - 0x88]
    rax = t454;

    // 0x1400e415d: add eax, edi
    rax = t455;

    // 0x1400e415f: mov edx, r12d
    rdx = t440;

    // 0x1400e4162: shr edx, 8
    rdx = t456;

    // 0x1400e416a: and edx, esi
    rdx = t457;

    // 0x1400e4171: and esi, eax
    rsi = t458;

    // 0x1400e4173: shr esi, 7
    rsi = t459;

    // 0x1400e4176: or edx, esi
    rdx = t460;

    // 0x1400e4178: mov edi, esi
    rdi = t459;

    // 0x1400e417a: shl eax, 9
    rax = t461;

    // 0x1400e417d: or eax, edx
    rax = t462;

    // 0x1400e417f: mov edx, r12d
    rdx = t440;

    // 0x1400e4182: shl edx, 8
    rdx = t463;

    // 0x1400e418a: and edx, esi
    rdx = t464;

    // 0x1400e418c: and eax, r10d
    rax = t465;

    // 0x1400e418f: or eax, edx
    rax = t466;

    // 0x1400e4191: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5528;

    // 0x1400e4198: and edi, ecx
    rdi = t467;

    // 0x1400e419a: lea edx, [rax + rcx]
    rdx = t468;

    // 0x1400e419d: add edi, edi
    rdi = t469;

    // 0x1400e419f: mov esi, edx
    rsi = t468;

    // 0x1400e41a1: sub edx, edi
    rdx = t470;

    // 0x1400e41aa: mov edi, r12d
    rdi = t440;

    // 0x1400e41ad: shr edi, 0xf
    rdi = t471;

    // 0x1400e41b0: and edi, 1
    rdi = t472;

    // 0x1400e41b3: lea edi, [rdi + r12*2]
    rdi = t473;

    // 0x1400e41bc: and edi, ecx
    rdi = t474;

    // 0x1400e41be: mov ebx, eax
    rbx = t466;

    // 0x1400e41c6: and ebx, r8d
    rbx = t475;

    // 0x1400e41c9: and esi, r8d
    rsi = t476;

    // 0x1400e41cc: and edx, r8d
    rdx = t477;

    // 0x1400e41d1: mov ebx, edi
    rbx = t474;

    // 0x1400e41d3: adc ebx, 0
    rbx = t478;

    // 0x1400e41d8: mov esi, ebx
    rsi = t478;

    // 0x1400e41da: sbb esi, 0
    rsi = t479;

    // 0x1400e41dd: mov r8, rsi
    r8 = v20000;

    // 0x1400e41e0: shl r8, 0x17
    r8 = t480;

    // 0x1400e41e4: or rdx, r8
    rdx = t481;

    // 0x1400e41ec: seta r8b
    r8 = t482;

    // 0x1400e41f2: sbb r8d, 0
    r8 = t483;

    // 0x1400e41f6: shl r8, 0x2e
    r8 = t484;

    // 0x1400e4204: and rdx, rsi
    rdx = t485;

    // 0x1400e4207: or rdx, r8
    rdx = t486;

    // 0x1400e4214: imul rsi, rdx
    rsi = t487;

    // 0x1400e4218: add rsi, qword ptr [rbp - 0xb0]
    rsi = t488;

    // 0x1400e421f: mov rcx, qword ptr [rbp - 8]
    rcx = v16736;

    // 0x1400e4223: add rcx, qword ptr [rbp - 0x1e8]
    rcx = v20095;

    // 0x1400e422a: sub rcx, qword ptr [rbp - 0x58]
    rcx = v20097;

    // 0x1400e4233: mov rdx, qword ptr [rbp - 0x28]
    rdx = v17106;

    // 0x1400e4237: add rdx, rsi
    rdx = v20117;

    // 0x1400e423a: sub rcx, rsi
    rcx = v20105;

    // 0x1400e4245: add rcx, rdx
    rcx = v20119;

    // 0x1400e424c: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3667;

    // 0x1400e4269: add rcx, rdx
    rcx = v20158;

    // 0x1400e4282: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v6692;

    // 0x1400e42c3: mov rcx, qword ptr [rbp - 0x278]
    rcx = v9944;

    // 0x1400e42d5: mov r12, qword ptr [rbp - 0x158]
    r12 = v7206;

    // 0x1400e42dc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7184;

    // 0x1400e4327: mov r15, qword ptr [rbp - 0x280]
    r15 = v10058;

    // 0x1400e432e: mov r13, qword ptr [rbp - 0x270]
    r13 = v10129;

    // 0x1400e43cf: or rdx, rsi
    rdx = v20631;

    // 0x1400e43ee: add rdi, qword ptr [rbp - 0x300]
    rdi = v20670;

    // 0x1400e43f5: mov r9, qword ptr [rbp - 0x98]
    r9 = v11139;

    // 0x1400e43fc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12410;

    // 0x1400e4400: or rcx, r9
    rcx = v20682;

    // 0x1400e4403: mov r13, qword ptr [rbp - 0xf0]
    r13 = v12158;

    // 0x1400e440a: or rcx, r13
    rcx = v20693;

    // 0x1400e440d: mov r8, qword ptr [rbp - 0x70]
    r8 = v11736;

    // 0x1400e4411: or rcx, r8
    rcx = v20702;

    // 0x1400e4414: or rcx, qword ptr [rbp - 0xa0]
    rcx = v5917;

    // 0x1400e441b: or rcx, qword ptr [rbp - 0x90]
    rcx = v20711;

    // 0x1400e4422: imul rcx, rdi
    rcx = v20674;

    // 0x1400e4432: and eax, edx
    rax = t489;

    // 0x1400e4434: mov rcx, qword ptr [rbp - 0x100]
    rcx = v19584;

    // 0x1400e443b: shl ecx, 0x18
    rcx = t490;

    // 0x1400e443e: or eax, ecx
    rax = t491;

    // 0x1400e444a: imul rcx, rax
    rcx = t492;

    // 0x1400e444e: mov rax, qword ptr [rbp - 0x2f0]
    rax = v3680;

    // 0x1400e4455: sub rcx, rax
    rcx = t493;

    // 0x1400e4466: imul r8, rax
    r8 = t494;

    // 0x1400e446a: add rax, rcx
    rax = v20782;

    // 0x1400e446d: sub r8, rcx
    r8 = v20798;

    // 0x1400e4474: add r8, rax
    r8 = v20802;

    // 0x1400e4481: mov rax, qword ptr [rbp - 0x318]
    rax = v2867;

    // 0x1400e4488: lea rdi, [rax + rdx]
    rdi = t495;

    // 0x1400e448c: imul rdi, qword ptr [rbp - 0x238]
    rdi = v20834;

    // 0x1400e4494: sub rax, rdi
    rax = t496;

    // 0x1400e44a1: add rsi, rax
    rsi = t497;

    // 0x1400e44ae: xor rax, qword ptr [rbp - 0x130]
    rax = t498;

    // 0x1400e44bf: add r10, rax
    r10 = t499;

    // 0x1400e44c6: mov r15, qword ptr [rbp - 0x310]
    r15 = v2963;

    // 0x1400e44cd: lea r9d, [r10 + r15]
    r9 = t500;

    // 0x1400e44d6: and r9d, ecx
    r9 = t501;

    // 0x1400e44d9: mov r11, r10
    r11 = v20869;

    // 0x1400e44dc: shr r11, 0x17
    r11 = t502;

    // 0x1400e44e9: seta bl
    rbx = t503;

    // 0x1400e44ec: add r11d, ebx
    r11 = t504;

    // 0x1400e44ef: mov rax, qword ptr [rbp - 0x200]
    rax = v2965;

    // 0x1400e44f6: add eax, r11d
    rax = t505;

    // 0x1400e44f9: and ecx, eax
    rcx = t506;

    // 0x1400e44fb: shl rax, 0x17
    rax = t507;

    // 0x1400e44ff: or r9, rax
    r9 = t508;

    // 0x1400e4502: shr r10, 0x2e
    r10 = t509;

    // 0x1400e4506: add r10d, dword ptr [rbp - 0x308]
    r10 = t510;

    // 0x1400e4520: mov rax, qword ptr [rbp - 0x190]
    rax = v12330;

    // 0x1400e4536: mov r12, qword ptr [rbp - 0x2f8]
    r12 = v2673;

    // 0x1400e4541: mov rax, qword ptr [rbp - 0x240]
    rax = v12379;

    // 0x1400e454d: mov rax, qword ptr [rbp - 0x230]
    rax = v12988;

    // 0x1400e455c: mov rax, qword ptr [rbp - 0x188]
    rax = v13057;

    // 0x1400e456b: mov rax, qword ptr [rbp - 8]
    rax = v20139;

    // 0x1400e4577: mov rax, qword ptr [rbp - 0x38]
    rax = v20170;

    // 0x1400e4583: mov rax, qword ptr [rbp - 0x68]
    rax = v20729;

    // 0x1400e458f: seta r14b
    r14 = t511;

    // 0x1400e45a5: sete r8b
    r8 = t512;

    // 0x1400e45a9: and r8d, ebx
    r8 = t513;

    // 0x1400e45ac: or r8d, r14d
    r8 = t514;

    // 0x1400e45af: add r8d, r10d
    r8 = t515;

    // 0x1400e45bc: and r9, r10
    r9 = t516;

    // 0x1400e45bf: shl r8, 0x2e
    r8 = t517;

    // 0x1400e45c3: or r9, r8
    r9 = t518;

    // 0x1400e45d0: imul r8, r9
    r8 = t519;

    // 0x1400e45d4: add rsi, rdi
    rsi = v20836;

    // 0x1400e45d7: sub rdx, rsi
    rdx = t520;

    // 0x1400e45da: add r8, rdx
    r8 = t521;

    // 0x1400e45dd: add rdx, r15
    rdx = t522;

    // 0x1400e45e0: mov rax, qword ptr [rbp - 0x70]
    rax = v11736;

    // 0x1400e45e8: sub rdx, r8
    rdx = v21210;

    // 0x1400e45eb: add r8, rsi
    r8 = v21186;

    // 0x1400e45f8: add rsi, r8
    rsi = t523;

    // 0x1400e45fb: mov r11, r13
    r11 = v20693;

    // 0x1400e4602: add rsi, rdx
    rsi = v21242;

    // 0x1400e4617: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3589;

    // 0x1400e4621: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5917;

    // 0x1400e4628: imul rdx, rbx
    rdx = v21279;

    // 0x1400e462c: mov rsi, qword ptr [rbp - 0x288]
    rsi = v10608;

    // 0x1400e4643: mov r13, qword ptr [rbp - 0x90]
    r13 = v10579;

    // 0x1400e464e: add rdi, rdx
    rdi = v21289;

    // 0x1400e465e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v10866;

    // 0x1400e4669: lea rdx, [rdi + r8]
    rdx = v21319;

    // 0x1400e4682: mov r9, qword ptr [rbp - 0x250]
    r9 = v11789;

    // 0x1400e4689: sub r9, rdi
    r9 = t524;

    // 0x1400e468c: sub r9, r8
    r9 = v21361;

    // 0x1400e468f: sub r9, rsi
    r9 = v21369;

    // 0x1400e4692: mov r15, r9
    r15 = v21377;

    // 0x1400e469f: add r9, r15
    r9 = t525;

    // 0x1400e46a2: mov r15, qword ptr [rbp - 0x248]
    r15 = v12211;

    // 0x1400e46ac: sub r15, r8
    r15 = v21399;

    // 0x1400e46b3: sub r15, rsi
    r15 = v21407;

    // 0x1400e46b6: sub r15, r9
    r15 = v21419;

    // 0x1400e46c9: add rdx, rsi
    rdx = v21445;

    // 0x1400e46cc: add rdx, r9
    rdx = v21453;

    // 0x1400e46dc: mov r15, r11
    r15 = v21250;

    // 0x1400e46e3: add rsi, rdi
    rsi = v21471;

    // 0x1400e4738: imul rdx, rbx
    rdx = v21559;

    // 0x1400e4746: imul rdi, rbx
    rdi = v21565;

    // 0x1400e475b: sub rdi, rsi
    rdi = v21567;

    // 0x1400e476f: sub rdi, r8
    rdi = v21585;

    // 0x1400e4787: sub rdi, r9
    rdi = v21607;

    // 0x1400e4795: sub rdi, rcx
    rdi = v21629;

    // 0x1400e47a9: sub rdi, r10
    rdi = v21649;

    // 0x1400e47c4: add rdx, rsi
    rdx = v21693;

    // 0x1400e47c7: add rdx, r8
    rdx = v21701;

    // 0x1400e47ca: add rdx, r9
    rdx = v21709;

    // 0x1400e47cd: add rdx, rcx
    rdx = v21717;

    // 0x1400e47d0: add rdx, r10
    rdx = v21725;

    // 0x1400e47d3: add rdx, r11
    rdx = v21733;

    // 0x1400e47f1: pop rbp
    rbp = v2057;

    // 0x140c7fc29: mov rbp, rsp
    rbp = v21780;

    // 0x140c7fc2c: sub rsp, 0x140
    rsp = 0x7fff001fecf0;

    // 0x140c7fc33: mov rax, qword ptr [r12]
    rax = v20999;

    // 0x140c7fc3b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c7fc47: mov rax, qword ptr [r12 + 0x30]
    rax = v21025;

    // 0x140c7fc50: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140c7fc58: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v21540;

    // 0x140c7fc95: mov r14, rcx
    r14 = v21901;

    // 0x140c7fca2: mov rdx, rcx
    rdx = v21907;

    // 0x140c7fcc1: imul rsi, r14
    rsi = v21927;

    // 0x140c7fccb: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140c7fcd0: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x140c7fcd9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v21038;

    // 0x140c7fce8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140c7fcf4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v21051;

    // 0x140c7fd03: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v21064;

    // 0x140c7fd12: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x140c7fd21: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140c7fd30: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140c7fd38: mov rdi, qword ptr [r12 + 0x150]
    rdi = v20822;

    // 0x140c7fd44: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140c7fd4c: mov r10, qword ptr [r12 + 0x170]
    r10 = v21256;

    // 0x140c7fd5b: mov r10, qword ptr [r12 + 0x198]
    r10 = v21485;

    // 0x140c7fd6a: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v21504;

    // 0x140c7fda0: mov r10, rcx
    r10 = v21907;

    // 0x140c7fdb3: imul r11, r14
    r11 = v22153;

    // 0x140c7fdd8: mov r9, rcx
    r9 = v21907;

    // 0x140c7fdeb: imul r10, r14
    r10 = v22215;

    // 0x140c7fe10: mov r9, rcx
    r9 = v21907;

    // 0x140c7fe23: imul r10, r14
    r10 = v22277;

    // 0x140c7fe48: mov r9, rcx
    r9 = v21907;

    // 0x140c7fe5b: imul r10, r14
    r10 = v22339;

    // 0x140c7fe80: mov r9, rcx
    r9 = v21907;

    // 0x140c7fe93: imul r10, r14
    r10 = v22401;

    // 0x140c7feb8: mov r8, rcx
    r8 = v21907;

    // 0x140c7fecb: imul r9, r14
    r9 = v22463;

    // 0x140c7fef0: mov rdi, rcx
    rdi = v21907;

    // 0x140c7ff03: imul r8, r14
    r8 = v22525;

    // 0x140c7ff17: mov rax, qword ptr [rbp - 0x10]
    rax = v22052;

    // 0x140c7ff2c: mov rsi, rcx
    rsi = v21907;

    // 0x140c7ff3f: imul rdi, r14
    rdi = v22589;

    // 0x140c7ff43: mov r9, r14
    r9 = v21903;

    // 0x140c7ff81: mov r8, qword ptr [rbp - 0x38]
    r8 = v21985;

    // 0x140c7ff9f: imul r14, r9
    r14 = v22690;

    // 0x140c7ffb3: mov rsi, rcx
    rsi = v21907;

    // 0x140c7ffb9: mov r11, rax
    r11 = v22712;

    // 0x140c7fff7: imul rsi, r9
    rsi = v22790;

    // 0x140c7fffb: mov r13, r9
    r13 = v22601;

    // 0x140c80052: mov r10, rsi
    r10 = v22913;

    // 0x140c80097: mov rcx, rax
    rcx = v22987;

    // 0x140c8009a: imul rcx, r13
    rcx = v22995;

    // 0x140c800c7: mov rbx, r10
    rbx = v22915;

    // 0x140c800ce: imul rdi, r10
    rdi = v23028;

    // 0x140c800dc: add r9, rax
    r9 = v23085;

    // 0x140c80119: mov rax, rcx
    rax = v23151;

    // 0x140c80126: mov r10, qword ptr [rbp - 0x78]
    r10 = v21828;

    // 0x140c8012a: mov r11, r10
    r11 = v23163;

    // 0x140c8012d: xor r11, r8
    r11 = t526;

    // 0x140c80130: imul r11, r8
    r11 = t527;

    // 0x140c80134: mov rcx, r11
    rcx = v23174;

    // 0x140c80137: shr rcx, 0x3c
    rcx = t528;

    // 0x140c8013b: mov rdx, r11
    rdx = v23174;

    // 0x140c8013e: shr rdx, 0x20
    rdx = t529;

    // 0x140c80142: shr rdx, cl
    rdx = t530;

    // 0x140c80145: imul rsi, rbx
    rsi = v23133;

    // 0x140c80150: xor rdx, r11
    rdx = t531;

    // 0x140c80153: imul rdx, r8
    rdx = t532;

    // 0x140c80161: mov r11, r10
    r11 = v23163;

    // 0x140c80164: xor r11, rsi
    r11 = t533;

    // 0x140c80167: imul r11, rsi
    r11 = t534;

    // 0x140c8016b: mov rcx, r11
    rcx = v23248;

    // 0x140c8016e: shr rcx, 0x3c
    rcx = t535;

    // 0x140c80172: mov r8, r11
    r8 = v23248;

    // 0x140c80175: shr r8, 0x20
    r8 = t536;

    // 0x140c80179: shr r8, cl
    r8 = t537;

    // 0x140c8017c: xor r8, r11
    r8 = t538;

    // 0x140c8017f: imul r8, rsi
    r8 = t539;

    // 0x140c80183: xor r8, rdx
    r8 = t540;

    // 0x140c80190: mov r13, r10
    r13 = v23163;

    // 0x140c80193: xor r13, r11
    r13 = t541;

    // 0x140c80196: imul r13, r11
    r13 = t542;

    // 0x140c8019a: mov rcx, r13
    rcx = v23306;

    // 0x140c8019d: shr rcx, 0x3c
    rcx = t543;

    // 0x140c801a1: mov rsi, r13
    rsi = v23306;

    // 0x140c801a4: shr rsi, 0x20
    rsi = t544;

    // 0x140c801a8: shr rsi, cl
    rsi = t545;

    // 0x140c801b5: add rbx, r8
    rbx = t546;

    // 0x140c801b8: xor rsi, r13
    rsi = t547;

    // 0x140c801bb: imul rsi, r11
    rsi = t548;

    // 0x140c801bf: xor rsi, rdx
    rsi = t549;

    // 0x140c801cc: mov r11, r10
    r11 = v23163;

    // 0x140c801cf: xor r11, r8
    r11 = t550;

    // 0x140c801d2: imul r11, r8
    r11 = t551;

    // 0x140c801d6: mov rcx, r11
    rcx = v23374;

    // 0x140c801d9: shr rcx, 0x3c
    rcx = t552;

    // 0x140c801dd: mov r13, r11
    r13 = v23374;

    // 0x140c801e0: shr r13, 0x20
    r13 = t553;

    // 0x140c801e4: shr r13, cl
    r13 = t554;

    // 0x140c801f1: xor rcx, rsi
    rcx = t555;

    // 0x140c801f4: xor r13, r11
    r13 = t556;

    // 0x140c801f7: imul r13, r8
    r13 = t557;

    // 0x140c801fb: xor r13, rdx
    r13 = t558;

    // 0x140c80208: xor r8, r13
    r8 = t559;

    // 0x140c8022e: or r8, rcx
    r8 = t560;

    // 0x140c80231: sete r11b
    r11 = t561;

    // 0x140c8023f: mov rax, r10
    rax = v23163;

    // 0x140c80242: xor rax, r8
    rax = t562;

    // 0x140c80245: imul rax, r8
    rax = t563;

    // 0x140c80249: mov rcx, rax
    rcx = v23504;

    // 0x140c8024c: shr rcx, 0x3c
    rcx = t564;

    // 0x140c80250: mov r13, rax
    r13 = v23504;

    // 0x140c80253: shr r13, 0x20
    r13 = t565;

    // 0x140c80257: shr r13, cl
    r13 = t566;

    // 0x140c80264: mov rdi, qword ptr [rbp - 0x98]
    rdi = v22817;

    // 0x140c8026f: xor r13, rax
    r13 = t567;

    // 0x140c80272: imul r13, r8
    r13 = t568;

    // 0x140c80276: xor r13, rdx
    r13 = t569;

    // 0x140c80288: sete cl
    rcx = t570;

    // 0x140c8028b: mov rdi, rcx
    rdi = v23583;

    // 0x140c80298: mov r8, r10
    r8 = v23163;

    // 0x140c8029b: xor r8, rdx
    r8 = t571;

    // 0x140c8029e: imul r8, rdx
    r8 = t572;

    // 0x140c802a2: mov rcx, r8
    rcx = v23598;

    // 0x140c802a5: shr rcx, 0x3c
    rcx = t573;

    // 0x140c802a9: mov rax, r8
    rax = v23598;

    // 0x140c802ac: shr rax, 0x20
    rax = t574;

    // 0x140c802b0: shr rax, cl
    rax = t575;

    // 0x140c802b3: and edi, r11d
    rdi = t576;

    // 0x140c802ba: xor rax, r8
    rax = t577;

    // 0x140c802bd: imul rax, rdx
    rax = t578;

    // 0x140c802cb: mov r8, r10
    r8 = v23163;

    // 0x140c802ce: mov r13, r10
    r13 = v23163;

    // 0x140c802d1: xor r8, rdx
    r8 = t579;

    // 0x140c802d4: imul r8, rdx
    r8 = t580;

    // 0x140c802d8: mov rcx, r8
    rcx = v23670;

    // 0x140c802db: shr rcx, 0x3c
    rcx = t581;

    // 0x140c802df: mov r10, r8
    r10 = v23670;

    // 0x140c802e2: shr r10, 0x20
    r10 = t582;

    // 0x140c802e6: shr r10, cl
    r10 = t583;

    // 0x140c802e9: xor r10, r8
    r10 = t584;

    // 0x140c802ec: imul r10, rdx
    r10 = t585;

    // 0x140c802f0: xor r10, rax
    r10 = t586;

    // 0x140c802fd: xor r8, r10
    r8 = t587;

    // 0x140c8030a: mov r11, r13
    r11 = v23661;

    // 0x140c8030d: xor r11, rdx
    r11 = t588;

    // 0x140c80310: imul r11, rdx
    r11 = t589;

    // 0x140c80314: mov rcx, r11
    rcx = v23737;

    // 0x140c80317: shr rcx, 0x3c
    rcx = t590;

    // 0x140c8031b: mov r10, r11
    r10 = v23737;

    // 0x140c8031e: shr r10, 0x20
    r10 = t591;

    // 0x140c80322: shr r10, cl
    r10 = t592;

    // 0x140c80325: xor r10, r11
    r10 = t593;

    // 0x140c80328: imul r10, rdx
    r10 = t594;

    // 0x140c8032c: xor r10, rax
    r10 = t595;

    // 0x140c80339: mov r11, r13
    r11 = v23661;

    // 0x140c8033c: mov r14, r13
    r14 = v23661;

    // 0x140c8033f: xor r11, rdx
    r11 = t596;

    // 0x140c80342: imul r11, rdx
    r11 = t597;

    // 0x140c80346: mov rcx, r11
    rcx = v23797;

    // 0x140c80349: shr rcx, 0x3c
    rcx = t598;

    // 0x140c8034d: mov r13, r11
    r13 = v23797;

    // 0x140c80350: shr r13, 0x20
    r13 = t599;

    // 0x140c80354: shr r13, cl
    r13 = t600;

    // 0x140c80361: xor rcx, r10
    rcx = t601;

    // 0x140c80364: or rcx, r8
    rcx = t602;

    // 0x140c80367: xor r13, r11
    r13 = t603;

    // 0x140c8036a: imul r13, rdx
    r13 = t604;

    // 0x140c8036e: xor r13, rax
    r13 = t605;

    // 0x140c8037b: xor rdx, r13
    rdx = t606;

    // 0x140c8037e: imul rbx, rdi
    rbx = t607;

    // 0x140c80382: mov r8, r15
    r8 = v21843;

    // 0x140c80393: mov r13, r15
    r13 = v21843;

    // 0x140c80396: mov r11, qword ptr [rbp - 0x28]
    r11 = v22601;

    // 0x140c803ab: sub r10, rbx
    r10 = t608;

    // 0x140c803ae: imul r10, rdi
    r10 = v23914;

    // 0x140c803b4: or rdx, rcx
    rdx = t609;

    // 0x140c803b7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v23441;

    // 0x140c803bb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v22953;

    // 0x140c803c3: sete dil
    rdi = t610;

    // 0x140c803c7: mov r8, rdi
    r8 = v23948;

    // 0x140c803d4: mov rsi, r14
    rsi = v23788;

    // 0x140c803d7: xor rsi, rdx
    rsi = t611;

    // 0x140c803da: imul rsi, rdx
    rsi = t612;

    // 0x140c803de: mov rcx, rsi
    rcx = v23963;

    // 0x140c803e1: shr rcx, 0x3c
    rcx = t613;

    // 0x140c803e5: mov rdi, rsi
    rdi = v23963;

    // 0x140c803e8: shr rdi, 0x20
    rdi = t614;

    // 0x140c803ec: shr rdi, cl
    rdi = t615;

    // 0x140c803f9: mov r14, qword ptr [rbp - 0x18]
    r14 = v23207;

    // 0x140c80401: and r8d, r11d
    r8 = t616;

    // 0x140c8040b: xor rdi, rsi
    rdi = t617;

    // 0x140c8040e: imul rdi, rdx
    rdi = t618;

    // 0x140c80412: xor rdi, rax
    rdi = t619;

    // 0x140c8041c: add r10, rbx
    r10 = t620;

    // 0x140c8041f: mov rax, rdi
    rax = v24037;

    // 0x140c80422: sub rax, r10
    rax = t621;

    // 0x140c8042f: add r15, rax
    r15 = t622;

    // 0x140c8044e: mov rsi, rcx
    rsi = v24085;

    // 0x140c80451: mov rdi, rcx
    rdi = v24085;

    // 0x140c8045b: mov rcx, rsi
    rcx = v24102;

    // 0x140c80462: mov rdx, rsi
    rdx = v24102;

    // 0x140c8046c: imul r15, r8
    r15 = t623;

    // 0x140c80470: add r15, r10
    r15 = t624;

    // 0x140c8047a: movabs rsi, 0xd234e96eb591d467
    rsi = 0xd234e96eb591d467;

    // 0x140c80484: mov r9, rdi
    r9 = v24093;

    // 0x140c8048e: mov rcx, rdi
    rcx = v24165;

    // 0x140c80491: shr rcx, 0x3c
    rcx = 0x7;

    // 0x140c80495: mov rax, rdi
    rax = v24165;

    // 0x140c804a2: imul rax, rsi
    rax = 0x72b4def92b7ecc37;

    // 0x140c804a6: xor rdx, rax
    rdx = 0x90522cfd706b14eb;

    // 0x140c804a9: movabs rdi, 0xb16dc74e939d15ad
    rdi = 0xb16dc74e939d15ad;

    // 0x140443de4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x140443de9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t625;
    *(uint8_t*)0x7fff001fee4e = t626;
    *(uint8_t*)0x7fff001fee4d = t627;
    *(uint8_t*)0x7fff001fee4c = t628;
    *(uint8_t*)0x7fff001fee4b = t629;
    *(uint8_t*)0x7fff001fee4a = t630;
    *(uint8_t*)0x7fff001fee49 = t631;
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
    *(uint8_t*)0x7fff001fee77 = t632;
    *(uint8_t*)0x7fff001fee76 = t633;
    *(uint8_t*)0x7fff001fee75 = t634;
    *(uint8_t*)0x7fff001fee74 = t635;
    *(uint8_t*)0x7fff001fee73 = t636;
    *(uint8_t*)0x7fff001fee72 = t637;
    *(uint8_t*)0x7fff001fee71 = t638;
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
    *(uint8_t*)0x7fff001fee97 = t639;
    *(uint8_t*)0x7fff001fee96 = t640;
    *(uint8_t*)0x7fff001fee95 = t641;
    *(uint8_t*)0x7fff001fee94 = t642;
    *(uint8_t*)0x7fff001fee93 = t643;
    *(uint8_t*)0x7fff001fee92 = t644;
    *(uint8_t*)0x7fff001fee91 = t645;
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
    *(uint8_t*)0x7fff001feecf = t646;
    *(uint8_t*)0x7fff001feece = t647;
    *(uint8_t*)0x7fff001feecd = t648;
    *(uint8_t*)0x7fff001feecc = t649;
    *(uint8_t*)0x7fff001feecb = t650;
    *(uint8_t*)0x7fff001feeca = t651;
    *(uint8_t*)0x7fff001feec9 = t652;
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
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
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
    *(uint8_t*)0x7fff001fef2f = t660;
    *(uint8_t*)0x7fff001fef2e = t661;
    *(uint8_t*)0x7fff001fef2d = t662;
    *(uint8_t*)0x7fff001fef2c = t663;
    *(uint8_t*)0x7fff001fef2b = t664;
    *(uint8_t*)0x7fff001fef2a = t665;
    *(uint8_t*)0x7fff001fef29 = t666;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t667;
    *(uint8_t*)0x7fff001fef3e = t668;
    *(uint8_t*)0x7fff001fef3d = t669;
    *(uint8_t*)0x7fff001fef3c = t670;
    *(uint8_t*)0x7fff001fef3b = t671;
    *(uint8_t*)0x7fff001fef3a = t672;
    *(uint8_t*)0x7fff001fef39 = t673;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t674;
    *(uint8_t*)0x7fff001fef46 = t675;
    *(uint8_t*)0x7fff001fef45 = t676;
    *(uint8_t*)0x7fff001fef44 = t677;
    *(uint8_t*)0x7fff001fef43 = t678;
    *(uint8_t*)0x7fff001fef42 = t679;
    *(uint8_t*)0x7fff001fef41 = t680;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t681;
    *(uint8_t*)0x7fff001fef66 = t682;
    *(uint8_t*)0x7fff001fef65 = t683;
    *(uint8_t*)0x7fff001fef64 = t684;
    *(uint8_t*)0x7fff001fef63 = t685;
    *(uint8_t*)0x7fff001fef62 = t686;
    *(uint8_t*)0x7fff001fef61 = t687;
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
    *(uint8_t*)0x7fff001fef97 = t688;
    *(uint8_t*)0x7fff001fef96 = t689;
    *(uint8_t*)0x7fff001fef95 = t690;
    *(uint8_t*)0x7fff001fef94 = t691;
    *(uint8_t*)0x7fff001fef93 = t692;
    *(uint8_t*)0x7fff001fef92 = t693;
    *(uint8_t*)0x7fff001fef91 = t694;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t695;
    *(uint8_t*)0x7fff001fef9e = t696;
    *(uint8_t*)0x7fff001fef9d = t697;
    *(uint8_t*)0x7fff001fef9c = t698;
    *(uint8_t*)0x7fff001fef9b = t699;
    *(uint8_t*)0x7fff001fef9a = t700;
    *(uint8_t*)0x7fff001fef99 = t701;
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
    *(uint8_t*)0x7fff001fefb7 = t702;
    *(uint8_t*)0x7fff001fefb6 = t703;
    *(uint8_t*)0x7fff001fefb5 = t704;
    *(uint8_t*)0x7fff001fefb4 = t705;
    *(uint8_t*)0x7fff001fefb3 = t706;
    *(uint8_t*)0x7fff001fefb2 = t707;
    *(uint8_t*)0x7fff001fefb1 = t708;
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

    // 0x140443df3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e1289: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e129a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400e1154: push rbp
    *(uint8_t*)0x7fff001fee37 = t681;
    *(uint8_t*)0x7fff001fee36 = t682;
    *(uint8_t*)0x7fff001fee35 = t683;
    *(uint8_t*)0x7fff001fee34 = t684;
    *(uint8_t*)0x7fff001fee33 = t685;
    *(uint8_t*)0x7fff001fee32 = t686;
    *(uint8_t*)0x7fff001fee31 = t687;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400e116f: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1400e117f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xca43726fee02621f;

    // 0x1400e1185: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2824;

    // 0x1400e1195: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xca43726fee026220;

    // 0x1400e119b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x1400e11a7: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t709;
    *(uint8_t*)0x7fff001feb1e = t710;
    *(uint8_t*)0x7fff001feb1d = t711;
    *(uint8_t*)0x7fff001feb1c = t712;
    *(uint8_t*)0x7fff001feb1b = t713;
    *(uint8_t*)0x7fff001feb1a = t714;
    *(uint8_t*)0x7fff001feb19 = t715;
    *(uint64_t*)0x7fff001feb18 = v2867;

    // 0x1400e11c2: mov eax, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x1400e11c4: and eax, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x1400e11c9: mov dword ptr [rbp - 0x15c], eax
    *(uint8_t*)0x7fff001fecd7 = t718;
    *(uint8_t*)0x7fff001fecd6 = t719;
    *(uint8_t*)0x7fff001fecd5 = t720;
    *(uint8_t*)0x7fff001fecd4 = t721;
    *(uint32_t*)0x7fff001fecd4 = v2891;

    // 0x1400e11cf: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x1400e11d2: and edi, r11d
    *(bytes<0>*)<sym> = t722;

    // 0x1400e11d5: lea r14d, [rcx + rdx]
    *(bytes<0>*)<sym> = t716;

    // 0x1400e11d9: add r14d, 0x7fffdc
    *(bytes<0>*)<sym> = t723;

    // 0x1400e11e0: and r14d, r11d
    *(bytes<0>*)<sym> = t724;

    // 0x1400e11e9: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v2792;

    // 0x1400e11fe: mov ecx, edx
    *(bytes<0>*)<sym> = t725;

    // 0x1400e1203: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t726;
    *(uint8_t*)0x7fff001fec36 = t727;
    *(uint8_t*)0x7fff001fec35 = t728;
    *(uint8_t*)0x7fff001fec34 = t729;
    *(uint8_t*)0x7fff001fec33 = t730;
    *(uint8_t*)0x7fff001fec32 = t731;
    *(uint8_t*)0x7fff001fec31 = t732;
    *(uint64_t*)0x7fff001fec30 = v2965;

    // 0x1400e120a: and ecx, r11d
    *(bytes<0>*)<sym> = t733;

    // 0x1400e1212: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1219: lea ebx, [rax + r10]
    *(bytes<0>*)<sym> = t734;

    // 0x1400e121f: and esi, r11d
    *(bytes<0>*)<sym> = t735;

    // 0x1400e1224: cmp edi, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x1400e122a: lea edi, [rcx + r11]
    *(bytes<0>*)<sym> = t737;

    // 0x1400e122e: add edi, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x1400e1239: and ebx, r11d
    *(bytes<0>*)<sym> = t739;

    // 0x1400e1249: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = t740;
    *(uint8_t*)0x7fff001feb26 = t741;
    *(uint8_t*)0x7fff001feb25 = t742;
    *(uint8_t*)0x7fff001feb24 = t743;
    *(uint8_t*)0x7fff001feb23 = t744;
    *(uint8_t*)0x7fff001feb22 = t745;
    *(uint8_t*)0x7fff001feb21 = t746;
    *(uint64_t*)0x7fff001feb20 = v2963;

    // 0x1400e1257: cmp r9d, esi
    *(bytes<0>*)<sym> = t747;

    // 0x1400e125d: mov dword ptr [rbp - 0x1dc], r9d
    *(uint8_t*)0x7fff001fec57 = t748;
    *(uint8_t*)0x7fff001fec56 = t749;
    *(uint8_t*)0x7fff001fec55 = t750;
    *(uint8_t*)0x7fff001fec54 = t751;
    *(uint32_t*)0x7fff001fec54 = v2988;

    // 0x1400e126b: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1277: or r9d, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x1400e127a: cmp esi, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x1400e127f: add edi, r15d
    *(bytes<0>*)<sym> = t754;

    // 0x1400e1282: mov qword ptr [rbp - 0x308], r15
    *(uint8_t*)0x7fff001feb2f = t755;
    *(uint8_t*)0x7fff001feb2e = t756;
    *(uint8_t*)0x7fff001feb2d = t757;
    *(uint8_t*)0x7fff001feb2c = t758;
    *(uint8_t*)0x7fff001feb2b = t759;
    *(uint8_t*)0x7fff001feb2a = t760;
    *(uint8_t*)0x7fff001feb29 = t761;
    *(uint64_t*)0x7fff001feb28 = v3113;

    // 0x1400e1289: add edi, r9d
    *(bytes<0>*)<sym> = t762;

    // 0x1400e128e: movzx eax, cl
    *(bytes<0>*)<sym> = t763;
    *(bytes<0>*)<sym> = t764;

    // 0x1400e1291: add eax, edi
    *(bytes<0>*)<sym> = t765;

    // 0x1400e1293: dec eax
    *(bytes<0>*)<sym> = t766;

    // 0x1400e12ac: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t767;
    *(uint8_t*)0x7fff001fed96 = t768;
    *(uint8_t*)0x7fff001fed95 = t769;
    *(uint8_t*)0x7fff001fed94 = t770;
    *(uint8_t*)0x7fff001fed93 = t771;
    *(uint8_t*)0x7fff001fed92 = t772;
    *(uint8_t*)0x7fff001fed91 = t773;
    *(uint64_t*)0x7fff001fed90 = v3262;

    // 0x1400e12cd: add r10d, eax
    *(bytes<0>*)<sym> = t774;

    // 0x1400e12d0: and r10d, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x1400e12dc: cmp dword ptr [rbp - 0x15c], r10d
    *(bytes<0>*)<sym> = t776;

    // 0x1400e12e6: add esi, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x1400e12ef: add edx, esi
    *(bytes<0>*)<sym> = t778;

    // 0x1400e12fa: and edi, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x1400e1301: add eax, r15d
    *(bytes<0>*)<sym> = t780;

    // 0x1400e1306: cmp r13d, edi
    *(bytes<0>*)<sym> = t781;

    // 0x1400e130e: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t782;

    // 0x1400e1317: and edx, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x1400e1319: or edx, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x1400e131b: add edx, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1400e133c: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3487;

    // 0x1400e1356: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3508;

    // 0x1400e1377: mov qword ptr [rbp - 0x2f8], r12
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x7f;
    *(uint8_t*)0x7fff001feb3c = 0xff;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x1f;
    *(uint8_t*)0x7fff001feb39 = 0xee;
    *(uint64_t*)0x7fff001feb38 = v2673;

    // 0x1400e138b: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0x3e;
    *(uint8_t*)0x7fff001fec3d = 0xf6;
    *(uint8_t*)0x7fff001fec3c = 0x40;
    *(uint8_t*)0x7fff001fec3b = 0xec;
    *(uint8_t*)0x7fff001fec3a = 0x6c;
    *(uint8_t*)0x7fff001fec39 = 0x45;
    *(uint64_t*)0x7fff001fec38 = v3589;

    // 0x1400e1397: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t786;
    *(uint8_t*)0x7fff001fed4e = t787;
    *(uint8_t*)0x7fff001fed4d = t788;
    *(uint8_t*)0x7fff001fed4c = t789;
    *(uint8_t*)0x7fff001fed4b = t790;
    *(uint8_t*)0x7fff001fed4a = t791;
    *(uint8_t*)0x7fff001fed49 = t792;
    *(uint64_t*)0x7fff001fed48 = v3602;

    // 0x1400e13a6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t793;
    *(uint8_t*)0x7fff001fedae = t794;
    *(uint8_t*)0x7fff001fedad = t795;
    *(uint8_t*)0x7fff001fedac = t796;
    *(uint8_t*)0x7fff001fedab = t797;
    *(uint8_t*)0x7fff001fedaa = t798;
    *(uint8_t*)0x7fff001feda9 = t799;
    *(uint64_t*)0x7fff001feda8 = v3615;

    // 0x1400e13b5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3628;

    // 0x1400e13c4: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x40;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x3d;
    *(uint64_t*)0x7fff001fec28 = v3641;

    // 0x1400e13d3: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t800;
    *(uint8_t*)0x7fff001fedee = t801;
    *(uint8_t*)0x7fff001feded = t802;
    *(uint8_t*)0x7fff001fedec = t803;
    *(uint8_t*)0x7fff001fedeb = t804;
    *(uint8_t*)0x7fff001fedea = t805;
    *(uint8_t*)0x7fff001fede9 = t806;
    *(uint64_t*)0x7fff001fede8 = v3654;

    // 0x1400e13df: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3667;

    // 0x1400e13ee: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = t807;
    *(uint8_t*)0x7fff001feb46 = t808;
    *(uint8_t*)0x7fff001feb45 = t809;
    *(uint8_t*)0x7fff001feb44 = t810;
    *(uint8_t*)0x7fff001feb43 = t811;
    *(uint8_t*)0x7fff001feb42 = t812;
    *(uint8_t*)0x7fff001feb41 = t813;
    *(uint64_t*)0x7fff001feb40 = v3680;

    // 0x1400e13fd: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t814;
    *(uint8_t*)0x7fff001fed7e = t815;
    *(uint8_t*)0x7fff001fed7d = t816;
    *(uint8_t*)0x7fff001fed7c = t817;
    *(uint8_t*)0x7fff001fed7b = t818;
    *(uint8_t*)0x7fff001fed7a = t819;
    *(uint8_t*)0x7fff001fed79 = t820;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x1400e1408: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t814;
    *(uint8_t*)0x7fff001fedc6 = t815;
    *(uint8_t*)0x7fff001fedc5 = t816;
    *(uint8_t*)0x7fff001fedc4 = t817;
    *(uint8_t*)0x7fff001fedc3 = t818;
    *(uint8_t*)0x7fff001fedc2 = t819;
    *(uint8_t*)0x7fff001fedc1 = t820;
    *(uint64_t*)0x7fff001fedc0 = v3706;

    // 0x1400e1410: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3719;

    // 0x1400e1417: mov ebx, esi
    *(bytes<0>*)<sym> = t821;

    // 0x1400e142d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t822;
    *(uint8_t*)0x7fff001fedf6 = t823;
    *(uint8_t*)0x7fff001fedf5 = t824;
    *(uint8_t*)0x7fff001fedf4 = t825;
    *(uint8_t*)0x7fff001fedf3 = t826;
    *(uint8_t*)0x7fff001fedf2 = t827;
    *(uint8_t*)0x7fff001fedf1 = t828;
    *(uint64_t*)0x7fff001fedf0 = v3750;

    // 0x1400e144c: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3502;

    // 0x1400e148a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1490: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1521: mov dword ptr [rbp - 0x158], edx
    *(uint32_t*)0x7fff001fecd8 = 0x7737;

    // 0x1400e154f: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1400e1556: mov dword ptr [rbp - 0xf0], edi
    *(uint32_t*)0x7fff001fed40 = 0x7737;

    // 0x1400e1571: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x9322;

    // 0x1400e15b1: cmp dword ptr [rbp - 0xe0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e15c4: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e15d3: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x7737;

    // 0x1400e163b: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xc000;

    // 0x1400e1642: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0xe000;

    // 0x1400e16c7: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xffff224c;

    // 0x1400e16ce: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffffb92e;

    // 0x1400e16f3: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x4cde;

    // 0x1400e1762: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0xf9;
    *(uint8_t*)0x7fff001feb7a = 0x1a;
    *(uint8_t*)0x7fff001feb79 = 0x81;
    *(uint64_t*)0x7fff001feb78 = v5016;

    // 0x1400e1790: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffd3a000;

    // 0x1400e1796: cmp edx, edi
    *(bytes<0>*)<sym> = 0xffeaf800;

    // 0x1400e179f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x8167;

    // 0x1400e17bc: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x6c;
    *(uint32_t*)0x7fff001fec64 = 0x6c;

    // 0x1400e17c2: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0xf9;
    *(uint8_t*)0x7fff001feb82 = 0x1b;
    *(uint8_t*)0x7fff001feb81 = 0x81;
    *(uint64_t*)0x7fff001feb80 = v5065;

    // 0x1400e17f2: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x1;
    *(uint8_t*)0x7fff001feb92 = 0x81;
    *(uint8_t*)0x7fff001feb91 = 0x6b;
    *(uint64_t*)0x7fff001feb90 = v5249;

    // 0x1400e180e: shr eax, cl
    *(bytes<0>*)<sym> = t829;

    // 0x1400e1819: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t830;

    // 0x1400e1821: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t831;

    // 0x1400e1834: cmp bl, byte ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t832;

    // 0x1400e183d: cmp bl, dl
    *(bytes<0>*)<sym> = t833;

    // 0x1400e1873: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe8a087b77518bae3;

    // 0x1400e188a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe8a087b77518bae4;

    // 0x1400e18d0: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5528;

    // 0x1400e195c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5589;

    // 0x1400e1995: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v5685;

    // 0x1400e1a16: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1a55: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5988;

    // 0x1400e1a9b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6072;

    // 0x1400e1b17: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t834;
    *(uint8_t*)0x7fff001fee16 = t835;
    *(uint8_t*)0x7fff001fee15 = t836;
    *(uint8_t*)0x7fff001fee14 = t837;
    *(uint8_t*)0x7fff001fee13 = t838;
    *(uint8_t*)0x7fff001fee12 = t839;
    *(uint8_t*)0x7fff001fee11 = t840;
    *(uint64_t*)0x7fff001fee10 = v6219;

    // 0x1400e1b4e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t841;
    *(uint8_t*)0x7fff001fed3e = t842;
    *(uint8_t*)0x7fff001fed3d = t843;
    *(uint8_t*)0x7fff001fed3c = t844;
    *(uint8_t*)0x7fff001fed3b = t845;
    *(uint8_t*)0x7fff001fed3a = t846;
    *(uint8_t*)0x7fff001fed39 = t847;
    *(uint64_t*)0x7fff001fed38 = v6291;

    // 0x1400e1b69: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t848;
    *(uint8_t*)0x7fff001fed86 = t849;
    *(uint8_t*)0x7fff001fed85 = t850;
    *(uint8_t*)0x7fff001fed84 = t851;
    *(uint8_t*)0x7fff001fed83 = t852;
    *(uint8_t*)0x7fff001fed82 = t853;
    *(uint8_t*)0x7fff001fed81 = t854;
    *(uint64_t*)0x7fff001fed80 = v6342;

    // 0x1400e1ba4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v6394;

    // 0x1400e1bc5: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x83;
    *(uint8_t*)0x7fff001feb56 = 0xf1;
    *(uint8_t*)0x7fff001feb55 = 0xe5;
    *(uint8_t*)0x7fff001feb54 = 0x50;
    *(uint8_t*)0x7fff001feb53 = 0xdc;
    *(uint8_t*)0x7fff001feb52 = 0x1a;
    *(uint8_t*)0x7fff001feb51 = 0xb9;
    *(uint64_t*)0x7fff001feb50 = v6424;

    // 0x1400e1c14: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0xdd;
    *(uint8_t*)0x7fff001feb5e = 0xe6;
    *(uint8_t*)0x7fff001feb5d = 0xe6;
    *(uint8_t*)0x7fff001feb5c = 0xe2;
    *(uint8_t*)0x7fff001feb5b = 0xbf;
    *(uint8_t*)0x7fff001feb5a = 0x29;
    *(uint8_t*)0x7fff001feb59 = 0x1b;
    *(uint64_t*)0x7fff001feb58 = v6526;

    // 0x1400e1c39: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v6445;

    // 0x1400e1c44: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5917;

    // 0x1400e1c51: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6455;

    // 0x1400e1c65: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x3e;
    *(uint8_t*)0x7fff001feb66 = 0xfa;
    *(uint8_t*)0x7fff001feb65 = 0x77;
    *(uint8_t*)0x7fff001feb64 = 0xce;
    *(uint8_t*)0x7fff001feb63 = 0xe5;
    *(uint8_t*)0x7fff001feb62 = 0x96;
    *(uint8_t*)0x7fff001feb61 = 0x34;
    *(uint64_t*)0x7fff001feb60 = v6641;

    // 0x1400e1c7f: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1400e1c8b: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6692;

    // 0x1400e1c92: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5464;

    // 0x1400e1c9a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6722;

    // 0x1400e1cb0: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6759;

    // 0x1400e1cbe: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x7f;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x1f;
    *(uint8_t*)0x7fff001feb71 = 0xeb;
    *(uint64_t*)0x7fff001feb70 = v6774;

    // 0x1400e1cd2: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x11;
    *(uint8_t*)0x7fff001fec62 = 0x85;
    *(uint8_t*)0x7fff001fec61 = 0x12;
    *(uint8_t*)0x7fff001fec60 = 0xb;
    *(uint32_t*)0x7fff001fec60 = 0x1185120b;

    // 0x1400e1ce0: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6156;

    // 0x1400e1d37: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1d40: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1d64: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1d6f: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v7061;

    // 0x1400e1d83: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1dc4: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7184;

    // 0x1400e1dd6: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7206;

    // 0x1400e1dfd: mov dword ptr [rbp - 0x1d4], ebx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1400e1e03: cmp word ptr [rbp - 0x10], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e0d: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e1c: cmp word ptr [rbp - 0x140], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e2d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e4d: test dword ptr [rbp - 0xd8], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e62: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1e7e: cmp word ptr [rbp - 0x30], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1eb7: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x4107153b;

    // 0x1400e1f06: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x4b;
    *(uint8_t*)0x7fff001feb8e = 0xa1;
    *(uint8_t*)0x7fff001feb8d = 0x6b;
    *(uint8_t*)0x7fff001feb8c = 0x62;
    *(uint8_t*)0x7fff001feb8b = 0x3c;
    *(uint8_t*)0x7fff001feb8a = 0xf1;
    *(uint8_t*)0x7fff001feb89 = 0x6e;
    *(uint64_t*)0x7fff001feb88 = v7617;

    // 0x1400e1f47: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7470;

    // 0x1400e1fb2: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1fc7: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e1fdb: cmp r9w, si
    *(bytes<0>*)<sym> = 0xc25;

    // 0x1400e1ff3: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0xefc0;

    // 0x1400e2024: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8046;

    // 0x1400e202b: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v7815;

    // 0x1400e2037: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v8079;

    // 0x1400e2050: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1e;
    *(uint64_t*)0x7fff001fecb0 = v8113;

    // 0x1400e2079: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2084: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e209d: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e20aa: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e20ca: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x16b0;

    // 0x1400e20d7: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x16b0;

    // 0x1400e20e3: cmp r15w, ax
    *(bytes<0>*)<sym> = 0xd4aa;

    // 0x1400e2119: mov dword ptr [rbp - 0xe0], r13d
    *(uint8_t*)0x7fff001fed53 = 0xea;
    *(uint8_t*)0x7fff001fed52 = 0x44;
    *(uint8_t*)0x7fff001fed51 = 0xd4;
    *(uint32_t*)0x7fff001fed50 = 0xea44d485;

    // 0x1400e2166: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0xe9;
    *(uint8_t*)0x7fff001feba6 = 0xab;
    *(uint8_t*)0x7fff001feba5 = 0x37;
    *(uint8_t*)0x7fff001feba4 = 0x44;
    *(uint8_t*)0x7fff001feba3 = 0x48;
    *(uint8_t*)0x7fff001feba2 = 0x1;
    *(uint8_t*)0x7fff001feba1 = 0x12;
    *(uint64_t*)0x7fff001feba0 = v8483;

    // 0x1400e217c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8502;

    // 0x1400e21e2: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e21f7: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e21ff: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e221d: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1400e2226: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e225a: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x2346;

    // 0x1400e2269: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8888;

    // 0x1400e227b: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v8910;

    // 0x1400e2287: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8930;

    // 0x1400e2299: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e22a4: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e22b4: cmp r8w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e22c0: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e22e8: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e22ed: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2315: cmp word ptr [rbp - 0x130], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2359: mov dword ptr [rbp - 0xf8], r14d
    *(uint32_t*)0x7fff001fed38 = 0x78d1b1f5;

    // 0x1400e23af: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0xc6;
    *(uint8_t*)0x7fff001febd6 = 0x9a;
    *(uint8_t*)0x7fff001febd5 = 0x58;
    *(uint8_t*)0x7fff001febd4 = 0xe5;
    *(uint8_t*)0x7fff001febd3 = 0x39;
    *(uint8_t*)0x7fff001febd2 = 0x4;
    *(uint8_t*)0x7fff001febd1 = 0xeb;
    *(uint64_t*)0x7fff001febd0 = v9325;

    // 0x1400e23f3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e23fa: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e242c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v9418;

    // 0x1400e244e: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2455: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2469: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2474: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e2497: mov dword ptr [rbp - 0x1c4], r10d
    *(uint8_t*)0x7fff001fec6f = 0xec;
    *(uint8_t*)0x7fff001fec6e = 0xfa;
    *(uint8_t*)0x7fff001fec6d = 0xf;
    *(uint8_t*)0x7fff001fec6c = 0xeb;
    *(uint32_t*)0x7fff001fec6c = 0xecfa0feb;

    // 0x1400e24db: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x78;
    *(uint8_t*)0x7fff001febde = 0xfb;
    *(uint8_t*)0x7fff001febdd = 0x2c;
    *(uint8_t*)0x7fff001febdc = 0xc1;
    *(uint8_t*)0x7fff001febdb = 0x66;
    *(uint8_t*)0x7fff001febda = 0xf5;
    *(uint8_t*)0x7fff001febd9 = 0xbc;
    *(uint64_t*)0x7fff001febd8 = v9785;

    // 0x1400e250f: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0xee;
    *(uint8_t*)0x7fff001febce = 0x46;
    *(uint8_t*)0x7fff001febcd = 0xd7;
    *(uint8_t*)0x7fff001febcc = 0x6a;
    *(uint8_t*)0x7fff001febcb = 0x9b;
    *(uint8_t*)0x7fff001febca = 0x1f;
    *(uint8_t*)0x7fff001febc9 = 0x89;
    *(uint64_t*)0x7fff001febc8 = v9847;

    // 0x1400e2567: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x97;
    *(uint8_t*)0x7fff001febbe = 0x34;
    *(uint8_t*)0x7fff001febbd = 0x85;
    *(uint8_t*)0x7fff001febbc = 0x41;
    *(uint8_t*)0x7fff001febbb = 0xdb;
    *(uint8_t*)0x7fff001febba = 0x5c;
    *(uint8_t*)0x7fff001febb9 = 0x8;
    *(uint64_t*)0x7fff001febb8 = v9944;

    // 0x1400e25bd: mov qword ptr [rbp - 0x280], rdi
    *(uint8_t*)0x7fff001febb7 = 0x69;
    *(uint8_t*)0x7fff001febb6 = 0x79;
    *(uint8_t*)0x7fff001febb5 = 0x32;
    *(uint8_t*)0x7fff001febb4 = 0x1b;
    *(uint8_t*)0x7fff001febb3 = 0x41;
    *(uint8_t*)0x7fff001febb2 = 0xfc;
    *(uint8_t*)0x7fff001febb1 = 0x74;
    *(uint64_t*)0x7fff001febb0 = v10058;

    // 0x1400e2605: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x27;
    *(uint8_t*)0x7fff001febc6 = 0x84;
    *(uint8_t*)0x7fff001febc5 = 0xec;
    *(uint8_t*)0x7fff001febc4 = 0x49;
    *(uint8_t*)0x7fff001febc3 = 0x61;
    *(uint8_t*)0x7fff001febc2 = 0x3c;
    *(uint8_t*)0x7fff001febc1 = 0x7b;
    *(uint64_t*)0x7fff001febc0 = v10129;

    // 0x1400e2646: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0xe9;
    *(uint8_t*)0x7fff001feb9e = 0x1b;
    *(uint8_t*)0x7fff001feb9d = 0x9a;
    *(uint8_t*)0x7fff001feb9c = 0x64;
    *(uint8_t*)0x7fff001feb9b = 0xf4;
    *(uint8_t*)0x7fff001feb9a = 0xf5;
    *(uint8_t*)0x7fff001feb99 = 0x68;
    *(uint64_t*)0x7fff001feb98 = v10199;

    // 0x1400e2704: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x19;
    *(uint8_t*)0x7fff001fec6a = 0xd2;
    *(uint8_t*)0x7fff001fec69 = 0xb9;
    *(uint8_t*)0x7fff001fec68 = 0x52;
    *(uint32_t*)0x7fff001fec68 = 0x19d2b952;

    // 0x1400e275f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc7085c63732df578;

    // 0x1400e2791: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v10579;

    // 0x1400e27a2: mov qword ptr [rbp - 0x288], r10
    *(uint8_t*)0x7fff001febaf = 0xab;
    *(uint8_t*)0x7fff001febae = 0x2c;
    *(uint8_t*)0x7fff001febad = 0x28;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0xf2;
    *(uint8_t*)0x7fff001febaa = 0x5f;
    *(uint8_t*)0x7fff001feba9 = 0x25;
    *(uint64_t*)0x7fff001feba8 = v10608;

    // 0x1400e2886: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10866;

    // 0x1400e28d8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1b676f3553bc7315;

    // 0x1400e2908: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11020;

    // 0x1400e291c: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v10883;

    // 0x1400e293b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11097;

    // 0x1400e295a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v11139;

    // 0x1400e2965: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v11152;

    // 0x1400e299f: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t855;

    // 0x1400e29a2: and edi, eax
    *(bytes<0>*)<sym> = t856;

    // 0x1400e29bf: cmp r14d, edi
    *(bytes<0>*)<sym> = t857;

    // 0x1400e29c5: add r9d, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x1400e29dd: add ecx, esi
    *(bytes<0>*)<sym> = t859;

    // 0x1400e29df: and r14d, eax
    *(bytes<0>*)<sym> = t860;

    // 0x1400e29e4: cmp r11d, r14d
    *(bytes<0>*)<sym> = t861;

    // 0x1400e29ee: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t860;

    // 0x1400e29f9: and r11d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x1400e29fc: or r11d, esi
    *(bytes<0>*)<sym> = t863;

    // 0x1400e29ff: add r11d, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x1400e2a83: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11519;

    // 0x1400e2ac8: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v11606;

    // 0x1400e2b14: cmp r13, rcx
    *(bytes<0>*)<sym> = t865;

    // 0x1400e2b1a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11710;

    // 0x1400e2b61: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t866;
    *(uint8_t*)0x7fff001febe6 = t867;
    *(uint8_t*)0x7fff001febe5 = t868;
    *(uint8_t*)0x7fff001febe4 = t869;
    *(uint8_t*)0x7fff001febe3 = t870;
    *(uint8_t*)0x7fff001febe2 = t871;
    *(uint8_t*)0x7fff001febe1 = t872;
    *(uint64_t*)0x7fff001febe0 = v11789;

    // 0x1400e2c43: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v11736;

    // 0x1400e2c89: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3bd06af0ea07b6ca;

    // 0x1400e2ccb: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x62;
    *(uint8_t*)0x7fff001febee = 0x65;
    *(uint8_t*)0x7fff001febed = 0xd2;
    *(uint8_t*)0x7fff001febec = 0x24;
    *(uint8_t*)0x7fff001febeb = 0x8;
    *(uint8_t*)0x7fff001febea = 0x93;
    *(uint8_t*)0x7fff001febe9 = 0x90;
    *(uint64_t*)0x7fff001febe8 = v12211;

    // 0x1400e2d09: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v12158;

    // 0x1400e2d17: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0xcd;
    *(uint8_t*)0x7fff001feca6 = 0x70;
    *(uint8_t*)0x7fff001feca5 = 0x12;
    *(uint8_t*)0x7fff001feca4 = 0x44;
    *(uint8_t*)0x7fff001feca3 = 0x46;
    *(uint8_t*)0x7fff001feca2 = 0xb0;
    *(uint8_t*)0x7fff001feca1 = 0x67;
    *(uint64_t*)0x7fff001feca0 = v12330;

    // 0x1400e2d21: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12349;

    // 0x1400e2d44: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t873;
    *(uint8_t*)0x7fff001febf6 = t874;
    *(uint8_t*)0x7fff001febf5 = t875;
    *(uint8_t*)0x7fff001febf4 = t876;
    *(uint8_t*)0x7fff001febf3 = t877;
    *(uint8_t*)0x7fff001febf2 = t878;
    *(uint8_t*)0x7fff001febf1 = t879;
    *(uint64_t*)0x7fff001febf0 = v12379;

    // 0x1400e2d72: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12410;

    // 0x1400e2d7d: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v12428;

    // 0x1400e2d8e: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v12448;

    // 0x1400e2df4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t880;
    *(uint8_t*)0x7fff001fed4e = t881;
    *(uint8_t*)0x7fff001fed4d = t882;
    *(uint8_t*)0x7fff001fed4c = t883;
    *(uint8_t*)0x7fff001fed4b = t884;
    *(uint8_t*)0x7fff001fed4a = t885;
    *(uint8_t*)0x7fff001fed49 = t886;
    *(uint64_t*)0x7fff001fed48 = v12553;

    // 0x1400e2e24: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t887;
    *(uint8_t*)0x7fff001fec16 = t888;
    *(uint8_t*)0x7fff001fec15 = t889;
    *(uint8_t*)0x7fff001fec14 = t890;
    *(uint8_t*)0x7fff001fec13 = t891;
    *(uint8_t*)0x7fff001fec12 = t892;
    *(uint8_t*)0x7fff001fec11 = t893;
    *(uint64_t*)0x7fff001fec10 = v12615;

    // 0x1400e2e2e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t894;
    *(uint8_t*)0x7fff001fed06 = t895;
    *(uint8_t*)0x7fff001fed05 = t896;
    *(uint8_t*)0x7fff001fed04 = t897;
    *(uint8_t*)0x7fff001fed03 = t898;
    *(uint8_t*)0x7fff001fed02 = t899;
    *(uint8_t*)0x7fff001fed01 = t900;
    *(uint64_t*)0x7fff001fed00 = v12630;

    // 0x1400e2e68: mov r10d, eax
    *(bytes<0>*)<sym> = t901;

    // 0x1400e2e71: and r10d, r15d
    *(bytes<0>*)<sym> = t902;

    // 0x1400e2e74: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t903;

    // 0x1400e2e77: and edi, r15d
    *(bytes<0>*)<sym> = t904;

    // 0x1400e2e81: mov r12d, r13d
    *(bytes<0>*)<sym> = t905;

    // 0x1400e2e84: and r12d, r15d
    *(bytes<0>*)<sym> = t906;

    // 0x1400e2e96: cmp r10d, edi
    *(bytes<0>*)<sym> = t907;

    // 0x1400e2e9d: add r15d, r14d
    *(bytes<0>*)<sym> = t908;

    // 0x1400e2ea0: add r13d, r15d
    *(bytes<0>*)<sym> = t909;

    // 0x1400e2eb5: add ecx, eax
    *(bytes<0>*)<sym> = t910;

    // 0x1400e2eb7: and r10d, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x1400e2ebd: cmp r12d, r10d
    *(bytes<0>*)<sym> = t912;

    // 0x1400e2ec7: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t913;

    // 0x1400e2ed2: and r10d, r14d
    *(bytes<0>*)<sym> = t914;

    // 0x1400e2ed5: or r10d, r13d
    *(bytes<0>*)<sym> = t915;

    // 0x1400e2ed8: add r10d, ecx
    *(bytes<0>*)<sym> = t916;

    // 0x1400e2f30: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = t917;
    *(uint8_t*)0x7fff001fec06 = t918;
    *(uint8_t*)0x7fff001fec05 = t919;
    *(uint8_t*)0x7fff001fec04 = t920;
    *(uint8_t*)0x7fff001fec03 = t921;
    *(uint8_t*)0x7fff001fec02 = t922;
    *(uint8_t*)0x7fff001fec01 = t923;
    *(uint64_t*)0x7fff001fec00 = v12988;

    // 0x1400e2f76: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t924;
    *(uint8_t*)0x7fff001fecae = t925;
    *(uint8_t*)0x7fff001fecad = t926;
    *(uint8_t*)0x7fff001fecac = t927;
    *(uint8_t*)0x7fff001fecab = t928;
    *(uint8_t*)0x7fff001fecaa = t929;
    *(uint8_t*)0x7fff001feca9 = t930;
    *(uint64_t*)0x7fff001feca8 = v13057;

    // 0x1400e2fb3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13123;

    // 0x1400e2fd3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v13183;

    // 0x1400e2fec: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13249;

    // 0x1400e305a: mov dword ptr [rbp - 0x178], edi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1400e307c: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v13491;

    // 0x1400e3092: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v13527;

    // 0x1400e309c: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v13557;

    // 0x1400e30ad: mov dword ptr [rbp - 0x19c], r14d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1400e30b7: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v13603;

    // 0x1400e30c0: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecc0 = 0xf6e58a0;

    // 0x1400e30c8: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0xf;
    *(uint8_t*)0x7fff001fec8a = 0xb7;
    *(uint8_t*)0x7fff001fec89 = 0x46;
    *(uint8_t*)0x7fff001fec88 = 0x99;
    *(uint32_t*)0x7fff001fec88 = 0xfb74699;

    // 0x1400e30d1: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v13649;

    // 0x1400e30dd: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e30f0: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3112: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13688;

    // 0x1400e3148: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3151: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13821;

    // 0x1400e315b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3161: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v13853;

    // 0x1400e3170: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v13684;

    // 0x1400e3178: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1400e3187: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13901;

    // 0x1400e318e: mov dword ptr [rbp - 0x1b4], r13d
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1400e31a9: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1400e31b1: cmp ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e31c4: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e31d2: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e31d8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14016;

    // 0x1400e31f5: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1400e320b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14093;

    // 0x1400e321c: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1400e3227: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1400e323a: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3246: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e324d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14188;

    // 0x1400e3276: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1400e3289: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14269;

    // 0x1400e3294: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1400e329f: mov dword ptr [rbp - 0x110], ecx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1400e32ae: cmp edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xf091a760;

    // 0x1400e32bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e32f6: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v14244;

    // 0x1400e3350: mov dword ptr [rbp - 0x10c], r15d
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1400e3394: mov dword ptr [rbp - 0x114], r9d
    *(uint32_t*)0x7fff001fed1c = 0xd;

    // 0x1400e33a2: cmp r15d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e33cd: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0xf6e58a0;

    // 0x1400e33d7: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14753;

    // 0x1400e345e: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xff6f6ec0;

    // 0x1400e347c: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v15011;

    // 0x1400e348d: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0xc;

    // 0x1400e349a: cmp dword ptr [rbp - 0xb8], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e34b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15085;

    // 0x1400e34c3: cmp dword ptr [rbp - 0x1c0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e34de: cmp dword ptr [rbp - 0x210], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e34e8: cmp dword ptr [rbp - 0x1b4], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e34fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15173;

    // 0x1400e351d: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3528: cmp dword ptr [rbp - 0x1b8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e353b: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3566: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3571: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3577: cmp dword ptr [rbp - 0x1ac], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e358b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15348;

    // 0x1400e35a2: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e35ac: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e35b2: cmp dword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e35dd: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfffffff3;

    // 0x1400e35e4: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e35eb: cmp dword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3609: test r14d, r14d
    *(bytes<0>*)<sym> = 0xe;

    // 0x1400e3610: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0xd;

    // 0x1400e3620: cmp dword ptr [rbp - 0xd0], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3648: cmp dword ptr [rbp - 0x180], r14d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x1400e36ae: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15767;

    // 0x1400e36c0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15784;

    // 0x1400e374e: mov dword ptr [rbp - 0x40], r11d
    *(uint32_t*)0x7fff001fedf0 = 0x17d;

    // 0x1400e379b: mov dword ptr [rbp - 0x58], r13d
    *(uint32_t*)0x7fff001fedd8 = 0x71;

    // 0x1400e37a8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v15974;

    // 0x1400e37d7: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x9;

    // 0x1400e37e1: mov dword ptr [rbp - 0x50], r14d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1400e3864: cmp eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = 0x97;

    // 0x1400e386d: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x10c;

    // 0x1400e3894: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e38a9: cmp dword ptr [rbp - 0x58], ebx
    *(bytes<0>*)<sym> = 0xffffe038;

    // 0x1400e38b5: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e38e5: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e38f7: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e39a6: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xe6;

    // 0x1400e39ad: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1400e39c0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e39c6: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e39f4: xor r13d, dword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = t931;

    // 0x1400e3a50: mov ebx, esi
    *(bytes<0>*)<sym> = t932;

    // 0x1400e3a52: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t933;

    // 0x1400e3a5d: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v16736;

    // 0x1400e3a6c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17091;

    // 0x1400e3a73: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v17106;

    // 0x1400e3a7a: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v17125;

    // 0x1400e3a84: xor esi, 0x6579603e
    *(bytes<0>*)<sym> = t934;

    // 0x1400e3a8a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t935;
    *(uint8_t*)0x7fff001fede6 = t936;
    *(uint8_t*)0x7fff001fede5 = t937;
    *(uint8_t*)0x7fff001fede4 = t938;
    *(uint8_t*)0x7fff001fede3 = t939;
    *(uint8_t*)0x7fff001fede2 = t940;
    *(uint8_t*)0x7fff001fede1 = t941;
    *(uint64_t*)0x7fff001fede0 = v17147;

    // 0x1400e3a8e: lea r8d, [rsi - 0x590af6a2]
    *(bytes<0>*)<sym> = t942;

    // 0x1400e3a98: shr esi, 0x11
    *(bytes<0>*)<sym> = t943;

    // 0x1400e3a9b: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t944;
    *(uint8_t*)0x7fff001fedaa = t945;
    *(uint8_t*)0x7fff001feda9 = t946;
    *(uint32_t*)0x7fff001feda8 = v17170;

    // 0x1400e3aa7: and r8d, r10d
    *(bytes<0>*)<sym> = t947;

    // 0x1400e3aaa: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = t948;
    *(uint8_t*)0x7fff001fedb2 = t949;
    *(uint8_t*)0x7fff001fedb1 = t950;
    *(uint32_t*)0x7fff001fedb0 = v17187;

    // 0x1400e3aae: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t951;
    *(uint8_t*)0x7fff001fedf6 = t952;
    *(uint8_t*)0x7fff001fedf5 = t953;
    *(uint8_t*)0x7fff001fedf4 = t954;
    *(uint8_t*)0x7fff001fedf3 = t955;
    *(uint8_t*)0x7fff001fedf2 = t956;
    *(uint8_t*)0x7fff001fedf1 = t957;
    *(uint64_t*)0x7fff001fedf0 = v16978;

    // 0x1400e3ab2: mov esi, r14d
    *(bytes<0>*)<sym> = t958;

    // 0x1400e3abb: and esi, r8d
    *(bytes<0>*)<sym> = t959;

    // 0x1400e3abe: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t960;
    *(uint8_t*)0x7fff001fee02 = t961;
    *(uint8_t*)0x7fff001fee01 = t962;
    *(uint32_t*)0x7fff001fee00 = v17218;

    // 0x1400e3ac1: mov esi, r14d
    *(bytes<0>*)<sym> = t958;

    // 0x1400e3aca: and esi, r9d
    *(bytes<0>*)<sym> = t963;

    // 0x1400e3acd: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = t964;
    *(uint8_t*)0x7fff001fedea = t965;
    *(uint8_t*)0x7fff001fede9 = t966;
    *(uint32_t*)0x7fff001fede8 = v17238;

    // 0x1400e3ad3: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t967;
    *(uint8_t*)0x7fff001fed4e = t968;
    *(uint8_t*)0x7fff001fed4d = t969;
    *(uint8_t*)0x7fff001fed4c = t970;
    *(uint8_t*)0x7fff001fed4b = t971;
    *(uint8_t*)0x7fff001fed4a = t972;
    *(uint8_t*)0x7fff001fed49 = t973;
    *(uint64_t*)0x7fff001fed48 = v16958;

    // 0x1400e3ada: xor esi, 0x6821995
    *(bytes<0>*)<sym> = t974;

    // 0x1400e3ae0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t975;
    *(uint8_t*)0x7fff001fee1e = t976;
    *(uint8_t*)0x7fff001fee1d = t977;
    *(uint8_t*)0x7fff001fee1c = t978;
    *(uint8_t*)0x7fff001fee1b = t979;
    *(uint8_t*)0x7fff001fee1a = t980;
    *(uint8_t*)0x7fff001fee19 = t981;
    *(uint64_t*)0x7fff001fee18 = v17267;

    // 0x1400e3ae4: lea r12d, [rsi - 0x5b661749]
    *(bytes<0>*)<sym> = t982;

    // 0x1400e3aeb: mov dword ptr [rbp - 0x140], r12d
    *(uint8_t*)0x7fff001fecf3 = t983;
    *(uint8_t*)0x7fff001fecf2 = t984;
    *(uint8_t*)0x7fff001fecf1 = t985;
    *(uint32_t*)0x7fff001fecf0 = v17285;

    // 0x1400e3af2: and r12d, r10d
    *(bytes<0>*)<sym> = t986;

    // 0x1400e3af5: mov dword ptr [rbp - 0x150], r12d
    *(uint8_t*)0x7fff001fece3 = t987;
    *(uint8_t*)0x7fff001fece2 = t988;
    *(uint8_t*)0x7fff001fece1 = t989;
    *(uint32_t*)0x7fff001fece0 = v17295;

    // 0x1400e3afc: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t990;
    *(uint8_t*)0x7fff001fee16 = t991;
    *(uint8_t*)0x7fff001fee15 = t992;
    *(uint8_t*)0x7fff001fee14 = t993;
    *(uint8_t*)0x7fff001fee13 = t994;
    *(uint8_t*)0x7fff001fee12 = t995;
    *(uint8_t*)0x7fff001fee11 = t996;
    *(uint64_t*)0x7fff001fee10 = v16997;

    // 0x1400e3b00: mov r11d, r15d
    *(bytes<0>*)<sym> = t997;

    // 0x1400e3b03: and r11d, r8d
    *(bytes<0>*)<sym> = t998;

    // 0x1400e3b06: mov esi, r15d
    *(bytes<0>*)<sym> = t997;

    // 0x1400e3b09: and esi, r9d
    *(bytes<0>*)<sym> = t999;

    // 0x1400e3b12: mov r8d, ecx
    *(bytes<0>*)<sym> = t1000;

    // 0x1400e3b1c: mov r9d, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x1400e3b2d: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3b33: mov ebx, ecx
    *(bytes<0>*)<sym> = t1002;

    // 0x1400e3b37: cmp dil, r9b
    *(bytes<0>*)<sym> = t1003;

    // 0x1400e3b3f: cmp dil, dl
    *(bytes<0>*)<sym> = t1004;

    // 0x1400e3b80: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3b86: cmp edi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3bb2: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = t1005;
    *(uint8_t*)0x7fff001fed62 = t1006;
    *(uint8_t*)0x7fff001fed61 = t1007;
    *(uint32_t*)0x7fff001fed60 = v17335;

    // 0x1400e3bbb: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1400e3bcc: mov dword ptr [rbp - 0x138], r9d
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1400e3bda: shr r11d, 0xb
    *(bytes<0>*)<sym> = t1008;

    // 0x1400e3bde: mov dword ptr [rbp - 0x198], r11d
    *(uint8_t*)0x7fff001fec9b = t1009;
    *(uint8_t*)0x7fff001fec9a = t1010;
    *(uint8_t*)0x7fff001fec99 = t1011;
    *(uint32_t*)0x7fff001fec98 = v17682;

    // 0x1400e3bec: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1400e3bfd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t1012;
    *(uint8_t*)0x7fff001fecee = t1013;
    *(uint8_t*)0x7fff001feced = t1014;
    *(uint8_t*)0x7fff001fecec = t1015;
    *(uint8_t*)0x7fff001feceb = t971;
    *(uint8_t*)0x7fff001fecea = t972;
    *(uint8_t*)0x7fff001fece9 = t973;
    *(uint64_t*)0x7fff001fece8 = v17721;

    // 0x1400e3c12: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17748;

    // 0x1400e3c16: add ecx, 6
    *(bytes<0>*)<sym> = t1016;

    // 0x1400e3c19: shl eax, cl
    *(bytes<0>*)<sym> = t1017;

    // 0x1400e3c26: add eax, 0xa499e8b7
    *(bytes<0>*)<sym> = t1018;

    // 0x1400e3c36: and r11d, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x1400e3c39: movzx eax, ch
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x1400e3c3f: imul ebx, eax
    *(bytes<0>*)<sym> = t1022;

    // 0x1400e3c45: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t1023;
    *(uint8_t*)0x7fff001fedba = t1024;
    *(uint8_t*)0x7fff001fedb9 = t1025;
    *(uint32_t*)0x7fff001fedb8 = v17828;

    // 0x1400e3c48: movzx eax, bh
    *(bytes<0>*)<sym> = t1026;
    *(bytes<0>*)<sym> = t1027;

    // 0x1400e3c4b: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t1028;
    *(uint8_t*)0x7fff001fed6a = t1029;
    *(uint8_t*)0x7fff001fed69 = t1030;
    *(uint32_t*)0x7fff001fed68 = v17848;

    // 0x1400e3c63: mov dword ptr [rbp - 0x120], r9d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1400e3c6e: mov dword ptr [rbp - 0x11c], edx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1400e3c77: mov dword ptr [rbp - 0x18], r14d
    *(uint8_t*)0x7fff001fee1b = t1031;
    *(uint8_t*)0x7fff001fee1a = t1032;
    *(uint8_t*)0x7fff001fee19 = t1033;
    *(uint32_t*)0x7fff001fee18 = v17804;

    // 0x1400e3c7e: and eax, r8d
    *(bytes<0>*)<sym> = t1034;

    // 0x1400e3c81: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = t1035;
    *(uint8_t*)0x7fff001fed1a = t1036;
    *(uint8_t*)0x7fff001fed19 = t1037;
    *(uint32_t*)0x7fff001fed18 = v17912;

    // 0x1400e3c8a: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t1038;
    *(uint8_t*)0x7fff001fee22 = t1039;
    *(uint8_t*)0x7fff001fee21 = t1020;
    *(uint32_t*)0x7fff001fee20 = v17776;

    // 0x1400e3c94: and eax, edi
    *(bytes<0>*)<sym> = t1040;

    // 0x1400e3c96: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t1041;
    *(uint8_t*)0x7fff001fedd2 = t1042;
    *(uint8_t*)0x7fff001fedd1 = t1043;
    *(uint32_t*)0x7fff001fedd0 = v17940;

    // 0x1400e3c9c: imul ebx, eax
    *(bytes<0>*)<sym> = t1044;

    // 0x1400e3c9f: shl esi, 8
    *(bytes<0>*)<sym> = t1045;

    // 0x1400e3cac: movzx ecx, dh
    *(bytes<0>*)<sym> = t1033;
    *(bytes<0>*)<sym> = t1046;

    // 0x1400e3cb1: imul ebx, eax
    *(bytes<0>*)<sym> = t1047;

    // 0x1400e3cb4: movzx eax, bh
    *(bytes<0>*)<sym> = t1048;
    *(bytes<0>*)<sym> = t1049;

    // 0x1400e3cbd: shr edx, 0x10
    *(bytes<0>*)<sym> = t1050;

    // 0x1400e3cc2: and ebx, edi
    *(bytes<0>*)<sym> = t1051;

    // 0x1400e3cc4: imul ebx, r11d
    *(bytes<0>*)<sym> = t1052;

    // 0x1400e3cca: imul edi, r13d
    *(bytes<0>*)<sym> = t1053;

    // 0x1400e3cce: add ebx, edi
    *(bytes<0>*)<sym> = t1054;

    // 0x1400e3cd7: add r9d, ebx
    *(bytes<0>*)<sym> = t1055;

    // 0x1400e3cda: add r9d, eax
    *(bytes<0>*)<sym> = t1056;

    // 0x1400e3cdd: shl r14d, 8
    *(bytes<0>*)<sym> = t1057;

    // 0x1400e3ce5: mov edi, r14d
    *(bytes<0>*)<sym> = t1058;

    // 0x1400e3ce8: mov dword ptr [rbp - 0xc0], r14d
    *(uint8_t*)0x7fff001fed73 = t1059;
    *(uint8_t*)0x7fff001fed72 = t1060;
    *(uint8_t*)0x7fff001fed71 = t1061;
    *(uint32_t*)0x7fff001fed70 = t1058;

    // 0x1400e3cf3: imul edx, ecx
    *(bytes<0>*)<sym> = t1062;

    // 0x1400e3cf9: and edi, ebx
    *(bytes<0>*)<sym> = t1063;

    // 0x1400e3cfb: add edi, edi
    *(bytes<0>*)<sym> = t1064;

    // 0x1400e3cff: sub ecx, edi
    *(bytes<0>*)<sym> = t1065;

    // 0x1400e3d01: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1066;
    *(uint8_t*)0x7fff001fed6e = t1067;
    *(uint8_t*)0x7fff001fed6d = t1068;
    *(uint8_t*)0x7fff001fed6c = t1069;
    *(uint8_t*)0x7fff001fed6b = t1070;
    *(uint8_t*)0x7fff001fed6a = t1071;
    *(uint8_t*)0x7fff001fed69 = t1072;
    *(uint64_t*)0x7fff001fed68 = v18126;

    // 0x1400e3d14: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18154;

    // 0x1400e3d33: shr r14d, 0x18
    *(bytes<0>*)<sym> = t1073;

    // 0x1400e3d37: imul r14d, ebx
    *(bytes<0>*)<sym> = t1074;

    // 0x1400e3d45: shr r13d, 0x10
    *(bytes<0>*)<sym> = t1075;

    // 0x1400e3d50: shr r15d, 0x11
    *(bytes<0>*)<sym> = t1076;

    // 0x1400e3d7a: cmp dword ptr [rbp - 0xa8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3d91: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e3d9a: cmp r12d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t1077;

    // 0x1400e3da5: add ebx, r10d
    *(bytes<0>*)<sym> = t1078;

    // 0x1400e3da8: lea ecx, [r13 + rbx*2]
    *(bytes<0>*)<sym> = t1079;

    // 0x1400e3db5: and edi, r10d
    *(bytes<0>*)<sym> = t1080;

    // 0x1400e3db8: imul edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1081;

    // 0x1400e3dc5: and r8d, r15d
    *(bytes<0>*)<sym> = t1082;

    // 0x1400e3dc8: shr r8d, 7
    *(bytes<0>*)<sym> = t1083;

    // 0x1400e3dcc: imul r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1084;

    // 0x1400e3dd1: add edx, r14d
    *(bytes<0>*)<sym> = t1085;

    // 0x1400e3dd7: imul eax, ecx
    *(bytes<0>*)<sym> = t1086;

    // 0x1400e3dda: add edx, eax
    *(bytes<0>*)<sym> = t1087;

    // 0x1400e3ddc: add edx, r8d
    *(bytes<0>*)<sym> = t1088;

    // 0x1400e3ddf: add r9d, edi
    *(bytes<0>*)<sym> = t1089;

    // 0x1400e3de2: shl edx, 8
    *(bytes<0>*)<sym> = t1090;

    // 0x1400e3de5: add r9d, edx
    *(bytes<0>*)<sym> = t1091;

    // 0x1400e3de8: movzx edi, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1092;
    *(bytes<0>*)<sym> = t1093;

    // 0x1400e3df2: shl eax, 0x10
    *(bytes<0>*)<sym> = t1094;

    // 0x1400e3df5: or edi, eax
    *(bytes<0>*)<sym> = t1095;

    // 0x1400e3dfa: and r9d, ecx
    *(bytes<0>*)<sym> = t1096;

    // 0x1400e3e04: add esi, edi
    *(bytes<0>*)<sym> = t1097;

    // 0x1400e3e06: add edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1098;

    // 0x1400e3e09: and r11d, r15d
    *(bytes<0>*)<sym> = t1099;

    // 0x1400e3e14: and r13d, edx
    *(bytes<0>*)<sym> = t1100;

    // 0x1400e3e20: shr r11d, 1
    *(bytes<0>*)<sym> = t1101;

    // 0x1400e3e23: and edi, edx
    *(bytes<0>*)<sym> = t1102;

    // 0x1400e3e25: cmp edi, r13d
    *(bytes<0>*)<sym> = t1103;

    // 0x1400e3e28: mov dword ptr [rbp - 0x20], r13d
    *(uint8_t*)0x7fff001fee13 = t1104;
    *(uint8_t*)0x7fff001fee12 = t1105;
    *(uint8_t*)0x7fff001fee11 = t1106;
    *(uint32_t*)0x7fff001fee10 = v18520;

    // 0x1400e3e31: cmp edi, r12d
    *(bytes<0>*)<sym> = t1107;

    // 0x1400e3e38: sub r11d, r9d
    *(bytes<0>*)<sym> = t1108;

    // 0x1400e3e3e: shl edi, 0x11
    *(bytes<0>*)<sym> = t1109;

    // 0x1400e3e41: or edi, r13d
    *(bytes<0>*)<sym> = t1110;

    // 0x1400e3e44: mov ecx, eax
    *(bytes<0>*)<sym> = t1111;

    // 0x1400e3e46: shr edi, cl
    *(bytes<0>*)<sym> = t1112;

    // 0x1400e3e56: shl eax, cl
    *(bytes<0>*)<sym> = t1113;

    // 0x1400e3e5b: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t1114;

    // 0x1400e3e5e: and ecx, edi
    *(bytes<0>*)<sym> = t1115;

    // 0x1400e3e60: add ecx, ecx
    *(bytes<0>*)<sym> = t1116;

    // 0x1400e3e64: sub ebx, ecx
    *(bytes<0>*)<sym> = t1117;

    // 0x1400e3e6b: and ecx, r10d
    *(bytes<0>*)<sym> = t1118;

    // 0x1400e3e6e: movzx edx, bh
    *(bytes<0>*)<sym> = t1119;
    *(bytes<0>*)<sym> = t1120;

    // 0x1400e3e71: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = t1121;
    *(uint8_t*)0x7fff001fece2 = t1122;
    *(uint8_t*)0x7fff001fece1 = t1123;
    *(uint32_t*)0x7fff001fece0 = v18696;

    // 0x1400e3e77: imul edx, ecx
    *(bytes<0>*)<sym> = t1124;

    // 0x1400e3e7d: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t1125;
    *(uint8_t*)0x7fff001fee22 = t1126;
    *(uint8_t*)0x7fff001fee21 = t1127;
    *(uint32_t*)0x7fff001fee20 = v18687;

    // 0x1400e3e80: movzx ecx, dh
    *(bytes<0>*)<sym> = t1128;
    *(bytes<0>*)<sym> = t1129;

    // 0x1400e3e8b: and esi, eax
    *(bytes<0>*)<sym> = t1130;

    // 0x1400e3e8d: mov dword ptr [rbp - 0x148], esi
    *(uint8_t*)0x7fff001feceb = t1131;
    *(uint8_t*)0x7fff001fecea = t1132;
    *(uint8_t*)0x7fff001fece9 = t1133;
    *(uint32_t*)0x7fff001fece8 = v18728;

    // 0x1400e3e96: and r9d, eax
    *(bytes<0>*)<sym> = t1134;

    // 0x1400e3ea0: and edx, esi
    *(bytes<0>*)<sym> = t1135;

    // 0x1400e3ea5: imul r10d, r15d
    *(bytes<0>*)<sym> = t1136;

    // 0x1400e3ea9: shl r14d, 8
    *(bytes<0>*)<sym> = t1137;

    // 0x1400e3ebb: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t1138;
    *(uint8_t*)0x7fff001fedfe = t1139;
    *(uint8_t*)0x7fff001fedfd = t1140;
    *(uint8_t*)0x7fff001fedfc = t1141;
    *(uint8_t*)0x7fff001fedfb = t1142;
    *(uint8_t*)0x7fff001fedfa = t1143;
    *(uint8_t*)0x7fff001fedf9 = t1144;
    *(uint64_t*)0x7fff001fedf8 = v18685;

    // 0x1400e3ec2: shr r10d, 0x10
    *(bytes<0>*)<sym> = t1145;

    // 0x1400e3ec9: and r12d, esi
    *(bytes<0>*)<sym> = t1146;

    // 0x1400e3ecc: imul r12d, edx
    *(bytes<0>*)<sym> = t1147;

    // 0x1400e3ed0: movzx esi, ah
    *(bytes<0>*)<sym> = t1144;
    *(bytes<0>*)<sym> = t1148;

    // 0x1400e3ed3: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t1149;
    *(uint8_t*)0x7fff001fee1a = t1150;
    *(uint8_t*)0x7fff001fee19 = t1151;
    *(uint32_t*)0x7fff001fee18 = v18836;

    // 0x1400e3ed6: imul edx, esi
    *(bytes<0>*)<sym> = t1152;

    // 0x1400e3ed9: movzx eax, dh
    *(bytes<0>*)<sym> = t1153;
    *(bytes<0>*)<sym> = t1154;

    // 0x1400e3ee9: imul edx, esi
    *(bytes<0>*)<sym> = t1155;

    // 0x1400e3eec: add edx, r12d
    *(bytes<0>*)<sym> = t1156;

    // 0x1400e3eef: add ecx, edx
    *(bytes<0>*)<sym> = t1157;

    // 0x1400e3ef1: add ecx, eax
    *(bytes<0>*)<sym> = t1158;

    // 0x1400e3ef3: shl r13d, 8
    *(bytes<0>*)<sym> = t1159;

    // 0x1400e3eff: imul r10d, r8d
    *(bytes<0>*)<sym> = t1160;

    // 0x1400e3f03: mov eax, r13d
    *(bytes<0>*)<sym> = t1161;

    // 0x1400e3f06: and eax, ebx
    *(bytes<0>*)<sym> = t1162;

    // 0x1400e3f08: add eax, eax
    *(bytes<0>*)<sym> = t1163;

    // 0x1400e3f0c: sub esi, eax
    *(bytes<0>*)<sym> = t1164;

    // 0x1400e3f13: shr eax, 0x10
    *(bytes<0>*)<sym> = t1165;

    // 0x1400e3f16: lea eax, [rax + r11*2]
    *(bytes<0>*)<sym> = t1166;

    // 0x1400e3f1d: shr edi, 0x10
    *(bytes<0>*)<sym> = t1167;

    // 0x1400e3f20: and edi, eax
    *(bytes<0>*)<sym> = t1168;

    // 0x1400e3f29: shr r15d, 0x18
    *(bytes<0>*)<sym> = t1169;

    // 0x1400e3f2d: imul r15d, ebx
    *(bytes<0>*)<sym> = t1170;

    // 0x1400e3f31: mov dword ptr [rbp - 0xe8], r9d
    *(uint8_t*)0x7fff001fed4b = t1171;
    *(uint8_t*)0x7fff001fed4a = t1172;
    *(uint8_t*)0x7fff001fed49 = t1173;
    *(uint32_t*)0x7fff001fed48 = v18745;

    // 0x1400e3f3b: shr eax, 0x10
    *(bytes<0>*)<sym> = t1174;

    // 0x1400e3f3e: shr r14d, 0x11
    *(bytes<0>*)<sym> = t1175;

    // 0x1400e3f49: cmp r8d, r9d
    *(bytes<0>*)<sym> = t1176;

    // 0x1400e3f50: cmp r8d, edx
    *(bytes<0>*)<sym> = t1177;

    // 0x1400e3f57: sub r14d, edi
    *(bytes<0>*)<sym> = t1178;

    // 0x1400e3f5a: lea edi, [rax + r14*2]
    *(bytes<0>*)<sym> = t1179;

    // 0x1400e3f63: and edx, edi
    *(bytes<0>*)<sym> = t1180;

    // 0x1400e3f65: imul edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1181;

    // 0x1400e3f7e: mov qword ptr [r8 + r9], rax
    *(uint64_t*)0x7fff001feb10 = v19089;

    // 0x1400e400a: mov dword ptr [rax + r8], r9d
    *(uint32_t*)0x7fff001feb10 = 0xecfa0feb;

    // 0x1400e4017: and eax, r8d
    *(bytes<0>*)<sym> = t1182;

    // 0x1400e401a: shr eax, 7
    *(bytes<0>*)<sym> = t1183;

    // 0x1400e401d: imul eax, r12d
    *(bytes<0>*)<sym> = t1184;

    // 0x1400e4021: add r15d, r10d
    *(bytes<0>*)<sym> = t1185;

    // 0x1400e4028: imul r9d, edi
    *(bytes<0>*)<sym> = t1186;

    // 0x1400e402c: add r15d, r9d
    *(bytes<0>*)<sym> = t1187;

    // 0x1400e402f: add r15d, eax
    *(bytes<0>*)<sym> = t1188;

    // 0x1400e4032: add ecx, edx
    *(bytes<0>*)<sym> = t1189;

    // 0x1400e4034: shl r15d, 8
    *(bytes<0>*)<sym> = t1190;

    // 0x1400e4038: add ecx, r15d
    *(bytes<0>*)<sym> = t1191;

    // 0x1400e403b: movzx edx, r13w
    *(bytes<0>*)<sym> = t1192;
    *(bytes<0>*)<sym> = t1193;

    // 0x1400e4041: shl eax, 0x10
    *(bytes<0>*)<sym> = t1194;

    // 0x1400e4044: or edx, eax
    *(bytes<0>*)<sym> = t1195;

    // 0x1400e4046: add esi, edx
    *(bytes<0>*)<sym> = t1196;

    // 0x1400e4048: add edx, ebx
    *(bytes<0>*)<sym> = t1197;

    // 0x1400e404c: and ecx, edi
    *(bytes<0>*)<sym> = t1198;

    // 0x1400e404e: and eax, r8d
    *(bytes<0>*)<sym> = t1199;

    // 0x1400e405c: and esi, edi
    *(bytes<0>*)<sym> = t1200;

    // 0x1400e405e: shr eax, 1
    *(bytes<0>*)<sym> = t1201;

    // 0x1400e4060: and edx, edi
    *(bytes<0>*)<sym> = t1202;

    // 0x1400e4068: cmp edx, esi
    *(bytes<0>*)<sym> = t1203;

    // 0x1400e406e: cmp edx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1204;

    // 0x1400e408d: sub eax, ecx
    *(bytes<0>*)<sym> = t1205;

    // 0x1400e4095: and r9d, eax
    *(bytes<0>*)<sym> = t1206;

    // 0x1400e4098: shl eax, 0x11
    *(bytes<0>*)<sym> = t1207;

    // 0x1400e409b: or eax, esi
    *(bytes<0>*)<sym> = t1208;

    // 0x1400e40a2: and edi, eax
    *(bytes<0>*)<sym> = t1209;

    // 0x1400e40a9: and eax, ecx
    *(bytes<0>*)<sym> = t1210;

    // 0x1400e40b3: imul ecx, eax
    *(bytes<0>*)<sym> = t1211;

    // 0x1400e40c1: imul esi, r15d
    *(bytes<0>*)<sym> = t1212;

    // 0x1400e40c5: shr edi, 0xb
    *(bytes<0>*)<sym> = t1213;

    // 0x1400e40cb: shr eax, 0xb
    *(bytes<0>*)<sym> = t1214;

    // 0x1400e40ce: imul edx, eax
    *(bytes<0>*)<sym> = t1215;

    // 0x1400e40d6: imul r11d, edi
    *(bytes<0>*)<sym> = t1216;

    // 0x1400e40da: imul eax, r15d
    *(bytes<0>*)<sym> = t1217;

    // 0x1400e40e0: shl ecx, 0xb
    *(bytes<0>*)<sym> = t1218;

    // 0x1400e40e3: add ecx, esi
    *(bytes<0>*)<sym> = t1219;

    // 0x1400e40e7: shl edi, 0xb
    *(bytes<0>*)<sym> = t1220;

    // 0x1400e40ea: add edi, ecx
    *(bytes<0>*)<sym> = t1221;

    // 0x1400e40f3: and ebx, ecx
    *(bytes<0>*)<sym> = t1222;

    // 0x1400e40f5: and ecx, edi
    *(bytes<0>*)<sym> = t1223;

    // 0x1400e40fe: lea r12d, [rcx + rdi]
    *(bytes<0>*)<sym> = t1224;

    // 0x1400e4102: add r12d, 0xa6f5095e
    *(bytes<0>*)<sym> = t1225;

    // 0x1400e410c: shr edi, 5
    *(bytes<0>*)<sym> = t1226;

    // 0x1400e410f: imul edi, r15d
    *(bytes<0>*)<sym> = t1227;

    // 0x1400e4113: add edi, r14d
    *(bytes<0>*)<sym> = t1228;

    // 0x1400e4116: add r11d, edi
    *(bytes<0>*)<sym> = t1229;

    // 0x1400e4119: shr eax, 0xb
    *(bytes<0>*)<sym> = t1230;

    // 0x1400e411c: add eax, r11d
    *(bytes<0>*)<sym> = t1231;

    // 0x1400e411f: shr edx, 0xb
    *(bytes<0>*)<sym> = t1232;

    // 0x1400e4122: add edx, eax
    *(bytes<0>*)<sym> = t1233;

    // 0x1400e4124: and r13d, r12d
    *(bytes<0>*)<sym> = t1234;

    // 0x1400e412a: shr eax, 0x11
    *(bytes<0>*)<sym> = t1235;

    // 0x1400e412f: cmp esi, ebx
    *(bytes<0>*)<sym> = t1236;

    // 0x1400e4146: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint128_t*)0x7fff001feb00 = 0x0;

    // 0x1400e414a: cmp r8d, ebx
    *(bytes<0>*)<sym> = t1237;

    // 0x1400e414d: adc edi, edx
    *(bytes<0>*)<sym> = t1238;

    // 0x1400e414f: shl edi, 5
    *(bytes<0>*)<sym> = t1239;

    // 0x1400e4152: cmp r13d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1240;

    // 0x1400e415d: add eax, edi
    *(bytes<0>*)<sym> = t1241;

    // 0x1400e4162: shr edx, 8
    *(bytes<0>*)<sym> = t1242;

    // 0x1400e416a: and edx, esi
    *(bytes<0>*)<sym> = t1243;

    // 0x1400e4171: and esi, eax
    *(bytes<0>*)<sym> = t1244;

    // 0x1400e4173: shr esi, 7
    *(bytes<0>*)<sym> = t1245;

    // 0x1400e4176: or edx, esi
    *(bytes<0>*)<sym> = t1246;

    // 0x1400e417a: shl eax, 9
    *(bytes<0>*)<sym> = t1247;

    // 0x1400e417d: or eax, edx
    *(bytes<0>*)<sym> = t1248;

    // 0x1400e4182: shl edx, 8
    *(bytes<0>*)<sym> = t1249;

    // 0x1400e418a: and edx, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x1400e418c: and eax, r10d
    *(bytes<0>*)<sym> = t1251;

    // 0x1400e418f: or eax, edx
    *(bytes<0>*)<sym> = t1252;

    // 0x1400e4198: and edi, ecx
    *(bytes<0>*)<sym> = t1253;

    // 0x1400e419a: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t1254;

    // 0x1400e419d: add edi, edi
    *(bytes<0>*)<sym> = t1255;

    // 0x1400e41a1: sub edx, edi
    *(bytes<0>*)<sym> = t1256;

    // 0x1400e41a3: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t1257;
    *(uint8_t*)0x7fff001fed36 = t1258;
    *(uint8_t*)0x7fff001fed35 = t1259;
    *(uint8_t*)0x7fff001fed34 = t1260;
    *(uint8_t*)0x7fff001fed33 = t1261;
    *(uint8_t*)0x7fff001fed32 = t1262;
    *(uint8_t*)0x7fff001fed31 = t1263;
    *(uint64_t*)0x7fff001fed30 = v19584;

    // 0x1400e41ad: shr edi, 0xf
    *(bytes<0>*)<sym> = t1264;

    // 0x1400e41b0: and edi, 1
    *(bytes<0>*)<sym> = t1265;

    // 0x1400e41b3: lea edi, [rdi + r12*2]
    *(bytes<0>*)<sym> = t1266;

    // 0x1400e41bc: and edi, ecx
    *(bytes<0>*)<sym> = t1267;

    // 0x1400e41c6: and ebx, r8d
    *(bytes<0>*)<sym> = t1268;

    // 0x1400e41c9: and esi, r8d
    *(bytes<0>*)<sym> = t1269;

    // 0x1400e41cc: and edx, r8d
    *(bytes<0>*)<sym> = t1270;

    // 0x1400e41cf: cmp esi, ebx
    *(bytes<0>*)<sym> = t1271;

    // 0x1400e41d3: adc ebx, 0
    *(bytes<0>*)<sym> = t1272;

    // 0x1400e41d6: cmp esi, edx
    *(bytes<0>*)<sym> = t1273;

    // 0x1400e41da: sbb esi, 0
    *(bytes<0>*)<sym> = t1274;

    // 0x1400e41ea: cmp edi, ebx
    *(bytes<0>*)<sym> = t1275;

    // 0x1400e41f0: cmp ebx, esi
    *(bytes<0>*)<sym> = t1276;

    // 0x1400e41f2: sbb r8d, 0
    *(bytes<0>*)<sym> = t1277;

    // 0x1400e4248: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0x8f;
    *(uint8_t*)0x7fff001fee2c = 0x23;
    *(uint8_t*)0x7fff001fee2b = 0x56;
    *(uint8_t*)0x7fff001fee2a = 0xb2;
    *(uint8_t*)0x7fff001fee29 = 0x44;
    *(uint64_t*)0x7fff001fee28 = v20139;

    // 0x1400e426c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20170;

    // 0x1400e42ac: cmp dword ptr [rbp - 0x178], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e42d0: mov word ptr [r8 + rcx], bx
    *(uint8_t*)0x7fff001feb01 = 0xb9;
    *(uint16_t*)0x7fff001feb00 = 0xb952;

    // 0x1400e42f8: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4301: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4316: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4335: mov qword ptr [r14 + r15], r13
    *(uint8_t*)0x7fff001feb17 = 0x27;
    *(uint8_t*)0x7fff001feb16 = 0x84;
    *(uint8_t*)0x7fff001feb15 = 0xec;
    *(uint8_t*)0x7fff001feb14 = 0x49;
    *(uint8_t*)0x7fff001feb13 = 0x61;
    *(uint8_t*)0x7fff001feb12 = 0x3c;
    *(uint8_t*)0x7fff001feb11 = 0x7b;
    *(uint64_t*)0x7fff001feb10 = v20406;

    // 0x1400e435d: cmp dword ptr [rbp - 0xb8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4378: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4382: cmp r14d, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e438d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e43a8: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4429: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v20729;

    // 0x1400e4432: and eax, edx
    *(bytes<0>*)<sym> = t1278;

    // 0x1400e443b: shl ecx, 0x18
    *(bytes<0>*)<sym> = t1279;

    // 0x1400e443e: or eax, ecx
    *(bytes<0>*)<sym> = t1280;

    // 0x1400e44cd: lea r9d, [r10 + r15]
    *(bytes<0>*)<sym> = t1281;

    // 0x1400e44d6: and r9d, ecx
    *(bytes<0>*)<sym> = t1282;

    // 0x1400e44e2: cmp dword ptr [rbp - 0x15c], r9d
    *(bytes<0>*)<sym> = t1283;

    // 0x1400e44ec: add r11d, ebx
    *(bytes<0>*)<sym> = t1284;

    // 0x1400e44f6: add eax, r11d
    *(bytes<0>*)<sym> = t1285;

    // 0x1400e44f9: and ecx, eax
    *(bytes<0>*)<sym> = t1286;

    // 0x1400e4506: add r10d, dword ptr [rbp - 0x308]
    *(bytes<0>*)<sym> = t1287;

    // 0x1400e4510: cmp dword ptr [rbp - 0x1dc], ecx
    *(bytes<0>*)<sym> = t1288;

    // 0x1400e452f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x4e;
    *(uint8_t*)0x7fff001fed7e = 0x1d;
    *(uint8_t*)0x7fff001fed7d = 0xfd;
    *(uint8_t*)0x7fff001fed7c = 0x2a;
    *(uint8_t*)0x7fff001fed7b = 0x2f;
    *(uint8_t*)0x7fff001fed7a = 0xcb;
    *(uint8_t*)0x7fff001fed79 = 0x56;
    *(uint64_t*)0x7fff001fed78 = v20999;

    // 0x1400e453d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0xfd;
    *(uint8_t*)0x7fff001fee44 = 0x2a;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xcb;
    *(uint8_t*)0x7fff001fee41 = 0x56;
    *(uint64_t*)0x7fff001fee40 = v20999;

    // 0x1400e4548: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1289;
    *(uint8_t*)0x7fff001fee76 = t1290;
    *(uint8_t*)0x7fff001fee75 = t1291;
    *(uint8_t*)0x7fff001fee74 = t1292;
    *(uint8_t*)0x7fff001fee73 = t1293;
    *(uint8_t*)0x7fff001fee72 = t1294;
    *(uint8_t*)0x7fff001fee71 = t1295;
    *(uint64_t*)0x7fff001fee70 = v21025;

    // 0x1400e4554: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1296;
    *(uint8_t*)0x7fff001feece = t1297;
    *(uint8_t*)0x7fff001feecd = t1298;
    *(uint8_t*)0x7fff001feecc = t1299;
    *(uint8_t*)0x7fff001feecb = t1300;
    *(uint8_t*)0x7fff001feeca = t1301;
    *(uint8_t*)0x7fff001feec9 = t1302;
    *(uint64_t*)0x7fff001feec8 = v21038;

    // 0x1400e4563: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1303;
    *(uint8_t*)0x7fff001fef2e = t1304;
    *(uint8_t*)0x7fff001fef2d = t1305;
    *(uint8_t*)0x7fff001fef2c = t1306;
    *(uint8_t*)0x7fff001fef2b = t1307;
    *(uint8_t*)0x7fff001fef2a = t1308;
    *(uint8_t*)0x7fff001fef29 = t1309;
    *(uint64_t*)0x7fff001fef28 = v21051;

    // 0x1400e456f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x1;
    *(uint8_t*)0x7fff001fef36 = 0xc9;
    *(uint8_t*)0x7fff001fef35 = 0x8f;
    *(uint8_t*)0x7fff001fef34 = 0x23;
    *(uint8_t*)0x7fff001fef33 = 0x56;
    *(uint8_t*)0x7fff001fef32 = 0xb2;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v21064;

    // 0x1400e457b: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v21077;

    // 0x1400e4587: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v21090;

    // 0x1400e4593: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t1310;
    *(uint8_t*)0x7fff001fef96 = t1311;
    *(uint8_t*)0x7fff001fef95 = t1312;
    *(uint8_t*)0x7fff001fef94 = t1313;
    *(uint8_t*)0x7fff001fef93 = t1314;
    *(uint8_t*)0x7fff001fef92 = t1315;
    *(uint8_t*)0x7fff001fef91 = t1316;
    *(uint64_t*)0x7fff001fef90 = v20822;

    // 0x1400e459e: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t1317;

    // 0x1400e45a9: and r8d, ebx
    *(bytes<0>*)<sym> = t1318;

    // 0x1400e45ac: or r8d, r14d
    *(bytes<0>*)<sym> = t1319;

    // 0x1400e45af: add r8d, r10d
    *(bytes<0>*)<sym> = t1320;

    // 0x1400e4605: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1321;
    *(uint8_t*)0x7fff001fefb6 = t1322;
    *(uint8_t*)0x7fff001fefb5 = t1323;
    *(uint8_t*)0x7fff001fefb4 = t1324;
    *(uint8_t*)0x7fff001fefb3 = t1325;
    *(uint8_t*)0x7fff001fefb2 = t1326;
    *(uint8_t*)0x7fff001fefb1 = t1327;
    *(uint64_t*)0x7fff001fefb0 = v21256;

    // 0x1400e46e6: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x35;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0x1b;
    *(uint8_t*)0x7fff001fefdc = 0xa6;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0x4c;
    *(uint8_t*)0x7fff001fefd9 = 0xab;
    *(uint64_t*)0x7fff001fefd8 = v21485;

    // 0x1400e46f8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf3;
    *(uint8_t*)0x7fff001fefe6 = 0x61;
    *(uint8_t*)0x7fff001fefe5 = 0xd0;
    *(uint8_t*)0x7fff001fefe4 = 0x5c;
    *(uint8_t*)0x7fff001fefe3 = 0xa6;
    *(uint8_t*)0x7fff001fefe2 = 0xb;
    *(uint8_t*)0x7fff001fefe1 = 0x33;
    *(uint64_t*)0x7fff001fefe0 = v21504;

    // 0x1400e470a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xba;
    *(uint8_t*)0x7fff001fefee = 0x26;
    *(uint8_t*)0x7fff001fefed = 0x52;
    *(uint8_t*)0x7fff001fefec = 0xc8;
    *(uint8_t*)0x7fff001fefeb = 0x51;
    *(uint8_t*)0x7fff001fefea = 0xbc;
    *(uint8_t*)0x7fff001fefe9 = 0xb5;
    *(uint64_t*)0x7fff001fefe8 = v21517;

    // 0x1400e4726: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xb7;
    *(uint8_t*)0x7fff001feff6 = 0x40;
    *(uint8_t*)0x7fff001feff5 = 0x5a;
    *(uint8_t*)0x7fff001feff4 = 0x4a;
    *(uint8_t*)0x7fff001feff3 = 0x8;
    *(uint8_t*)0x7fff001feff2 = 0x4f;
    *(uint8_t*)0x7fff001feff1 = 0xbb;
    *(uint64_t*)0x7fff001feff0 = v21540;

    // 0x140c7fc28: push rbp
    *(uint8_t*)0x7fff001fee37 = t1328;
    *(uint8_t*)0x7fff001fee36 = t1329;
    *(uint8_t*)0x7fff001fee35 = t1330;
    *(uint8_t*)0x7fff001fee34 = t1331;
    *(uint8_t*)0x7fff001fee33 = t1332;
    *(uint8_t*)0x7fff001fee32 = t1333;
    *(uint8_t*)0x7fff001fee31 = t1334;
    *(uint64_t*)0x7fff001fee30 = v21775;

    // 0x140c7fc37: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x4e;
    *(uint8_t*)0x7fff001fedf6 = 0x1d;
    *(uint8_t*)0x7fff001fedf5 = 0xfd;
    *(uint8_t*)0x7fff001fedf4 = 0x2a;
    *(uint8_t*)0x7fff001fedf3 = 0x2f;
    *(uint8_t*)0x7fff001fedf2 = 0xcb;
    *(uint8_t*)0x7fff001fedf1 = 0x56;
    *(uint64_t*)0x7fff001fedf0 = v21802;

    // 0x140c7fc40: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1335;
    *(uint8_t*)0x7fff001fed86 = t1336;
    *(uint8_t*)0x7fff001fed85 = t1337;
    *(uint8_t*)0x7fff001fed84 = t1338;
    *(uint8_t*)0x7fff001fed83 = t1339;
    *(uint8_t*)0x7fff001fed82 = t1340;
    *(uint8_t*)0x7fff001fed81 = t1341;
    *(uint64_t*)0x7fff001fed80 = v21815;

    // 0x140c7fc4c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1342;
    *(uint8_t*)0x7fff001fedbe = t1343;
    *(uint8_t*)0x7fff001fedbd = t1344;
    *(uint8_t*)0x7fff001fedbc = t1345;
    *(uint8_t*)0x7fff001fedbb = t1346;
    *(uint8_t*)0x7fff001fedba = t1347;
    *(uint8_t*)0x7fff001fedb9 = t1348;
    *(uint64_t*)0x7fff001fedb8 = v21828;

    // 0x140c7fc79: cmp r15, rax
    *(bytes<0>*)<sym> = 0x73ead0747938b249;

    // 0x140c7fc7f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21871;

    // 0x140c7fc8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x73ead0747938b24a;

    // 0x140c7fcba: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v21935;

    // 0x140c7fce1: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1349;
    *(uint8_t*)0x7fff001fedae = t1350;
    *(uint8_t*)0x7fff001fedad = t1351;
    *(uint8_t*)0x7fff001fedac = t1352;
    *(uint8_t*)0x7fff001fedab = t1353;
    *(uint8_t*)0x7fff001fedaa = t1354;
    *(uint8_t*)0x7fff001feda9 = t1355;
    *(uint64_t*)0x7fff001feda8 = v21972;

    // 0x140c7fcf0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v21985;

    // 0x140c7fcfc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t1356;
    *(uint8_t*)0x7fff001fed2e = t1357;
    *(uint8_t*)0x7fff001fed2d = t1358;
    *(uint8_t*)0x7fff001fed2c = t1359;
    *(uint8_t*)0x7fff001fed2b = t1360;
    *(uint8_t*)0x7fff001fed2a = t1361;
    *(uint8_t*)0x7fff001fed29 = t1362;
    *(uint64_t*)0x7fff001fed28 = v21998;

    // 0x140c7fd0b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x1;
    *(uint8_t*)0x7fff001fed8e = 0xc9;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0x23;
    *(uint8_t*)0x7fff001fed8b = 0x56;
    *(uint8_t*)0x7fff001fed8a = 0xb2;
    *(uint8_t*)0x7fff001fed89 = 0x44;
    *(uint64_t*)0x7fff001fed88 = v22011;

    // 0x140c7fd1a: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t1363;
    *(uint8_t*)0x7fff001fed1e = t1364;
    *(uint8_t*)0x7fff001fed1d = t1365;
    *(uint8_t*)0x7fff001fed1c = t1366;
    *(uint8_t*)0x7fff001fed1b = t1367;
    *(uint8_t*)0x7fff001fed1a = t1368;
    *(uint8_t*)0x7fff001fed19 = t1369;
    *(uint64_t*)0x7fff001fed18 = v22024;

    // 0x140c7fd29: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t1370;
    *(uint8_t*)0x7fff001fed16 = t1371;
    *(uint8_t*)0x7fff001fed15 = t1372;
    *(uint8_t*)0x7fff001fed14 = t1373;
    *(uint8_t*)0x7fff001fed13 = t1374;
    *(uint8_t*)0x7fff001fed12 = t1375;
    *(uint8_t*)0x7fff001fed11 = t1376;
    *(uint64_t*)0x7fff001fed10 = v22037;

    // 0x140c7fd40: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t1377;
    *(uint8_t*)0x7fff001fee26 = t1378;
    *(uint8_t*)0x7fff001fee25 = t1379;
    *(uint8_t*)0x7fff001fee24 = t1380;
    *(uint8_t*)0x7fff001fee23 = t1381;
    *(uint8_t*)0x7fff001fee22 = t1382;
    *(uint8_t*)0x7fff001fee21 = t1383;
    *(uint64_t*)0x7fff001fee20 = v22052;

    // 0x140c7fd54: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t1384;
    *(uint8_t*)0x7fff001fed06 = t1385;
    *(uint8_t*)0x7fff001fed05 = t1386;
    *(uint8_t*)0x7fff001fed04 = t1387;
    *(uint8_t*)0x7fff001fed03 = t1388;
    *(uint8_t*)0x7fff001fed02 = t1389;
    *(uint8_t*)0x7fff001fed01 = t1390;
    *(uint64_t*)0x7fff001fed00 = v22067;

    // 0x140c7fd63: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x35;
    *(uint8_t*)0x7fff001fed26 = 0x79;
    *(uint8_t*)0x7fff001fed25 = 0x1b;
    *(uint8_t*)0x7fff001fed24 = 0xa6;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0x4c;
    *(uint8_t*)0x7fff001fed21 = 0xab;
    *(uint64_t*)0x7fff001fed20 = v22080;

    // 0x140c7fd72: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xf3;
    *(uint8_t*)0x7fff001fed0e = 0x61;
    *(uint8_t*)0x7fff001fed0d = 0xd0;
    *(uint8_t*)0x7fff001fed0c = 0x5c;
    *(uint8_t*)0x7fff001fed0b = 0xa6;
    *(uint8_t*)0x7fff001fed0a = 0xb;
    *(uint8_t*)0x7fff001fed09 = 0x33;
    *(uint64_t*)0x7fff001fed08 = v22093;

    // 0x140c7fd81: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x51;
    *(uint8_t*)0x7fff001fede2 = 0xbc;
    *(uint8_t*)0x7fff001fede1 = 0xb5;
    *(uint64_t*)0x7fff001fede0 = v22106;

    // 0x140c7fd8f: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fecf7 = t1370;
    *(uint8_t*)0x7fff001fecf6 = t1371;
    *(uint8_t*)0x7fff001fecf5 = t1372;
    *(uint8_t*)0x7fff001fecf4 = t1373;
    *(uint8_t*)0x7fff001fecf3 = t1374;
    *(uint8_t*)0x7fff001fecf2 = t1375;
    *(uint8_t*)0x7fff001fecf1 = t1376;
    *(uint64_t*)0x7fff001fecf0 = v22037;

    // 0x140c7fdc7: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecf7 = t1391;
    *(uint8_t*)0x7fff001fecf6 = t1392;
    *(uint8_t*)0x7fff001fecf5 = t1393;
    *(uint8_t*)0x7fff001fecf4 = t1394;
    *(uint8_t*)0x7fff001fecf3 = t1395;
    *(uint8_t*)0x7fff001fecf2 = t1396;
    *(uint8_t*)0x7fff001fecf1 = t1397;
    *(uint64_t*)0x7fff001fecf0 = v21968;

    // 0x140c7fdff: mov qword ptr [r9 + r8], r13
    *(uint8_t*)0x7fff001fecf7 = t1363;
    *(uint8_t*)0x7fff001fecf6 = t1364;
    *(uint8_t*)0x7fff001fecf5 = t1365;
    *(uint8_t*)0x7fff001fecf4 = t1366;
    *(uint8_t*)0x7fff001fecf3 = t1367;
    *(uint8_t*)0x7fff001fecf2 = t1368;
    *(uint8_t*)0x7fff001fecf1 = t1369;
    *(uint64_t*)0x7fff001fecf0 = v22024;

    // 0x140c7fe37: mov qword ptr [r9 + r8], rax
    *(uint64_t*)0x7fff001fecf0 = v21935;

    // 0x140c7fe6f: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001fecf7 = t1349;
    *(uint8_t*)0x7fff001fecf6 = t1350;
    *(uint8_t*)0x7fff001fecf5 = t1351;
    *(uint8_t*)0x7fff001fecf4 = t1352;
    *(uint8_t*)0x7fff001fecf3 = t1353;
    *(uint8_t*)0x7fff001fecf2 = t1354;
    *(uint8_t*)0x7fff001fecf1 = t1355;
    *(uint64_t*)0x7fff001fecf0 = v21972;

    // 0x140c7fea7: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fecf7 = t1398;
    *(uint8_t*)0x7fff001fecf6 = t1399;
    *(uint8_t*)0x7fff001fecf5 = t1400;
    *(uint8_t*)0x7fff001fecf4 = t1401;
    *(uint8_t*)0x7fff001fecf3 = t1402;
    *(uint8_t*)0x7fff001fecf2 = t1403;
    *(uint8_t*)0x7fff001fecf1 = t1404;
    *(uint64_t*)0x7fff001fecf0 = v22065;

    // 0x140c7fedf: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fecf7 = t1405;
    *(uint8_t*)0x7fff001fecf6 = t1406;
    *(uint8_t*)0x7fff001fecf5 = t1407;
    *(uint8_t*)0x7fff001fecf4 = t1408;
    *(uint8_t*)0x7fff001fecf3 = t1409;
    *(uint8_t*)0x7fff001fecf2 = t1410;
    *(uint8_t*)0x7fff001fecf1 = t1411;
    *(uint64_t*)0x7fff001fecf0 = v22050;

    // 0x140c7ff1b: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t1412;
    *(uint8_t*)0x7fff001fecf6 = t1413;
    *(uint8_t*)0x7fff001fecf5 = t1414;
    *(uint8_t*)0x7fff001fecf4 = t1415;
    *(uint8_t*)0x7fff001fecf3 = t1416;
    *(uint8_t*)0x7fff001fecf2 = t1417;
    *(uint8_t*)0x7fff001fecf1 = t1418;
    *(uint64_t*)0x7fff001fecf0 = v22555;

    // 0x140c7ff56: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140c7ffe3: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x8a;
    *(uint8_t*)0x7fff001fed3e = 0xc7;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0xdd;
    *(uint8_t*)0x7fff001fed3b = 0xc;
    *(uint8_t*)0x7fff001fed3a = 0x2e;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v22752;

    // 0x140c7ffed: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xc2;
    *(uint8_t*)0x7fff001fed46 = 0xb1;
    *(uint8_t*)0x7fff001fed45 = 0xe6;
    *(uint8_t*)0x7fff001fed44 = 0x99;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xc5;
    *(uint8_t*)0x7fff001fed41 = 0x18;
    *(uint64_t*)0x7fff001fed40 = v22771;

    // 0x140c7fffe: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22601;

    // 0x140c8000f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0x38;
    *(uint8_t*)0x7fff001fed9d = 0xca;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint8_t*)0x7fff001fed9b = 0xf3;
    *(uint8_t*)0x7fff001fed9a = 0xf1;
    *(uint8_t*)0x7fff001fed99 = 0x53;
    *(uint64_t*)0x7fff001fed98 = v22817;

    // 0x140c80019: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0xc6;
    *(uint8_t*)0x7fff001feda5 = 0x99;
    *(uint8_t*)0x7fff001feda4 = 0x44;
    *(uint8_t*)0x7fff001feda3 = 0x62;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0x23;
    *(uint64_t*)0x7fff001feda0 = v22836;

    // 0x140c80020: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v21841;

    // 0x140c80034: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xe455dd4401a7bdc6;

    // 0x140c8003b: mov qword ptr [rsi + r9], rdx
    *(uint64_t*)0x7fff001fecf0 = v22651;

    // 0x140c8004b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x46685bac27749484;

    // 0x140c8005f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x46685bac27749483;

    // 0x140c80065: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140c8006b: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22883;

    // 0x140c80076: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22953;

    // 0x140c800ca: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22915;

    // 0x140c8014c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x18;
    *(uint8_t*)0x7fff001fee19 = 0x48;
    *(uint64_t*)0x7fff001fee18 = v23207;

    // 0x140c8021c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v23441;

    // 0x140c8026b: mov qword ptr [rcx + r14], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x75;
    *(uint8_t*)0x7fff001fecf6 = 0x38;
    *(uint8_t*)0x7fff001fecf5 = 0xca;
    *(uint8_t*)0x7fff001fecf4 = 0x21;
    *(uint8_t*)0x7fff001fecf3 = 0xf3;
    *(uint8_t*)0x7fff001fecf2 = 0xf1;
    *(uint8_t*)0x7fff001fecf1 = 0x53;
    *(uint64_t*)0x7fff001fecf0 = v23535;

    // 0x140c80285: cmp r13, rax
    *(bytes<0>*)<sym> = t1419;

    // 0x140c802b3: and edi, r11d
    *(bytes<0>*)<sym> = t1420;

    // 0x140c802b6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t1421;
    *(uint8_t*)0x7fff001fedce = t1422;
    *(uint8_t*)0x7fff001fedcd = t1423;
    *(uint8_t*)0x7fff001fedcc = t1424;
    *(uint8_t*)0x7fff001fedcb = t1425;
    *(uint8_t*)0x7fff001fedca = t1426;
    *(uint8_t*)0x7fff001fedc9 = t1427;
    *(uint64_t*)0x7fff001fedc8 = v23628;

    // 0x140c8038c: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0xf8;

    // 0x140c8039d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23894;

    // 0x140c803bf: mov byte ptr [rdx + rcx], sil
    *(uint8_t*)0x7fff001ff080 = 0x0;

    // 0x140c803fd: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0x48;
    *(uint64_t*)0x7fff001ff008 = v23994;

    // 0x140c80401: and r8d, r11d
    *(bytes<0>*)<sym> = t1428;

    // 0x140c80404: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t1429;
    *(uint8_t*)0x7fff001fed66 = t1430;
    *(uint8_t*)0x7fff001fed65 = t1431;
    *(uint8_t*)0x7fff001fed64 = t1432;
    *(uint8_t*)0x7fff001fed63 = t1433;
    *(uint8_t*)0x7fff001fed62 = t1434;
    *(uint8_t*)0x7fff001fed61 = t1435;
    *(uint64_t*)0x7fff001fed60 = v24008;

    // 0x140c80415: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t1436;
    *(uint8_t*)0x7fff001fed4e = t1437;
    *(uint8_t*)0x7fff001fed4d = t1438;
    *(uint8_t*)0x7fff001fed4c = t1439;
    *(uint8_t*)0x7fff001fed4b = t1440;
    *(uint8_t*)0x7fff001fed4a = t1441;
    *(uint8_t*)0x7fff001fed49 = t1442;
    *(uint64_t*)0x7fff001fed48 = v24037;
```

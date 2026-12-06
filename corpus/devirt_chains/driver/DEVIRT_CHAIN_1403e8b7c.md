# Devirtualized pseudocode — chain driver_1403e8b7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e8b7c` |
| seed | `0xc4059ef01120eee9` |
| insns_emulated | `4000` |
| expected_insns | `2831` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ee85c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2453 |
| raw mem_writes | 5008 |
| stmts after lifting | 5327 |
| constant-only writes before fold | 3558 |
| constant-only writes after fold  | 3558 |
| byte-stores coalesced | 292 |
| stmts killed by DCE | 2452 |
| CSE duplicate RHS avoided | 150 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.79 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ee85e
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2827)
    t2 = (v2827 ^ v3005)
    t3 = (v3009 * v3005)
    t4 = (v3020 >> 0x3c)
    t5 = (v3029 >> 0x20)
    t6 = (v3031 >> (zext<64>(extract<7:0>(v3022)) & 0x3f))
    t7 = (v3038 ^ v3016)
    t8 = (v3056 ^ v3054)
    t9 = (v3060 * v3054)
   t10 = (v3071 >> 0x3c)
   t11 = (v3080 >> 0x20)
   t12 = (v3082 >> (zext<64>(extract<7:0>(v3073)) & 0x3f))
   t13 = (v3052 * v3005)
   t14 = (v3089 ^ v3067)
   t15 = (v3100 * v3054)
   t16 = (v3107 ^ v3096)
   t17 = (v3118 ^ v3111)
   t18 = concat(0x0, ((v3132 == 0) ? 0x1 : 0x0))
   t19 = (v3149 ^ v3147)
   t20 = (v3162 * v3147)
   t21 = (v3173 >> 0x3c)
   t22 = (v3182 >> 0x20)
   t23 = (v3184 >> (zext<64>(extract<7:0>(v3175)) & 0x3f))
   t24 = (v3191 ^ v3169)
   t25 = (v3198 * v3147)
   t26 = (v3205 ^ v3096)
   t27 = (v3227 ^ v3209)
   t28 = concat(0x0, ((v3241 == 0) ? 0x1 : 0x0))
   t29 = (v3258 ^ v3256)
   t30 = (v3260 * v3256)
   t31 = (v3271 >> 0x3c)
   t32 = (v3280 >> 0x20)
   t33 = (v3282 >> (zext<64>(extract<7:0>(v3273)) & 0x3f))
   t34 = (v3289 ^ v3267)
   t35 = (v3296 * v3256)
   t36 = (v3303 ^ v3096)
   t37 = (v3314 ^ v3307)
   t38 = concat(0x0, ((v3328 == 0) ? 0x1 : 0x0))
   t39 = (v3341 | v3145)
   t40 = (v3254 | v3657)
   t41 = (v3736 * v3729)
   t42 = (v3782 + v3738)
   t43 = (v3792 * v2051)
   t44 = (v7096 >> 0x2)
   t45 = zext<?>(v7124)
   t46 = zext<?>(v7184)
   t47 = zext<?>(v7236)
   t48 = zext<?>(v7330)
   t49 = zext<?>(v7347)
   t50 = zext<?>(v7359)
   t51 = zext<?>(v7367)
   t52 = zext<?>(v7376)
   t53 = zext<?>(v7385)
   t54 = zext<?>(v7394)
   t55 = zext<?>(v7403)
   t56 = zext<?>(v7412)
   t57 = zext<?>(v7420)
   t58 = concat(extract<63:16>(v7262), extract<15:0>(v7184))
   t59 = zext<?>(v7462)
   t60 = zext<?>(v7465)
   t61 = zext<?>(v7473)
   t62 = concat(0x0, (((~(v7490) & ~(v7494)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v7519)
   t64 = concat(extract<63:16>(v7262), (extract<15:0>(v7184) + zext<?>(v7500)))
   t65 = zext<?>(v7530)
   t66 = zext<?>(v7539)
   t67 = zext<?>(v7547)
   t68 = zext<?>(v7550)
   t69 = (v7591 - v7286)
   t70 = (v7593 + v7584)
   t71 = (v7609 + v7601)
   t72 = concat(extract<63:8>(v7421), 0x1)
   t73 = concat(v4971, v4972, v4973, v4974, v8183, v8184, v8185, v8186)
   t74 = (v8634 - v8632)
   t75 = (v8636 + v8657)
   t76 = (v8606 - v8632)
   t77 = (v8657 + v8677)
   t78 = (v8696 - v8673)
   t79 = (v8625 + v8632)
   t80 = (v8712 + v8673)
   t81 = (v8720 + v8728)
   t82 = zext<?>(v9139)
   t83 = zext<?>(v9147)
   t84 = zext<?>(v9172)
   t85 = zext<?>(v9183)
   t86 = zext<?>(v9384)
   t87 = zext<?>(v9431)
   t88 = zext<?>(v9446)
   t89 = concat(extract<63:16>(v10393), extract<15:0>(v7184))
   t90 = zext<?>(v10421)
   t91 = concat(extract<63:16>(v10422), extract<15:0>(v7184))
   t92 = zext<?>(v10562)
   t93 = zext<?>(v10575)
   t94 = zext<?>(v10596)
   t95 = zext<?>(v10604)
   t96 = zext<?>(v10607)
   t97 = concat(extract<63:16>(v10608), (extract<15:0>(v10607) + zext<?>(v10619)))
   t98 = concat(extract<63:16>(v10563), (extract<15:0>(v7184) + zext<?>(v10635)))
   t99 = zext<?>(v10649)
  t100 = (v10679 + v10671)
  t101 = (v10671 + v8677)
  t102 = (v10689 - v10699)
  t103 = (v10662 + v4174)
  t104 = (v10717 + v10711)
  t105 = (v10767 + v10713)
  t106 = zext<?>(v10911)
  t107 = (v11649 | v3127)
  t108 = (v11651 | v3323)
  t109 = concat(0x0, ((v11721 == 1) ? 0x1 : 0x0))
  t110 = (v11731 ^ v11727)
  t111 = (v11733 * v11727)
  t112 = (v11744 >> 0x3c)
  t113 = (v11753 >> 0x20)
  t114 = (v11755 >> (zext<64>(extract<7:0>(v11746)) & 0x3f))
  t115 = zext<?>(v11769)
  t116 = (v11762 ^ v11740)
  t117 = (v11777 * v11727)
  t118 = (v11784 ^ v3096)
  t119 = (v11806 - v11641)
  t120 = (v11808 - v11705)
  t121 = (v11864 + v11816)
  t122 = (v11866 * v11770)
  t123 = (v11705 + v11903)
  t124 = (v11907 + v11641)
  t125 = (v11925 - v11903)
  t126 = (v11941 - v11909)
  t127 = (v11963 + v11955)
  t128 = (v11909 + v4096)
  t129 = (v11981 + v11993)
  t130 = (v12022 - v11729)
  t131 = (v12050 * v12024)
  t132 = (v11729 + v12068)
  t133 = zext<?>(v12082)
  t134 = zext<?>(v12085)
  t135 = zext<?>(v12093)
  t136 = zext<?>(v12104)
  t137 = zext<?>(v12109)
  t138 = zext<?>(v12117)
  t139 = zext<?>(v12126)
  t140 = zext<?>(v12135)
  t141 = zext<?>(v12144)
  t142 = (v12154 >> 0x1c)
  t143 = (v12163 >> 0x1b)
  t144 = zext<?>(v12172)
  t145 = concat(0x0, ((v12189 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v12214)
  t148 = zext<?>(v12225)
  t149 = zext<?>(v12230)
  t150 = zext<?>(v12238)
  t151 = zext<?>(v12247)
  t152 = zext<?>(v12256)
  t153 = (v12248 << 0x1c)
  t154 = (v12145 | v12264)
  t155 = (v12278 >> 0x38)
  t156 = (v12080 >> 0x37)
  t157 = concat(extract<63:8>(v12287), (extract<7:0>(v12287) & 0xbc))
  t158 = concat(extract<63:8>(v12215), ((v12306 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v12215), ((v12319 == 1) ? 0x1 : 0x0))
  t161 = concat(extract<63:8>(v12215), (((v12319 == 1) ? 0x1 : 0x0) | (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0))))
  t162 = zext<?>(v12334)
  t163 = zext<?>(v12343)
  t164 = concat(extract<63:8>(v12344), ((v12357 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v12344), (((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v12344), ((((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0))))
  t168 = concat(extract<63:8>(v12344), (((((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v12287) & 0xbc)))
  t169 = concat(extract<63:8>(v12215), ((((v12319 == 1) ? 0x1 : 0x0) | (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12280)))
  t170 = (v12400 & v12271)
  t171 = concat(extract<63:8>(v12215), (((((v12319 == 1) ? 0x1 : 0x0) | (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12280)) - (((((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v12287) & 0xbc))))
  t172 = concat(extract<63:8>(v12215), ((((((v12319 == 1) ? 0x1 : 0x0) | (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12280)) - (((((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v12287) & 0xbc))) + 0xde))
  t173 = zext<?>(v12426)
  t174 = (v12427 << 0x38)
  t175 = (v12402 - v12072)
  t176 = (v12438 + v12429)
  t177 = (v12454 - v12068)
  t178 = zext<?>(v12958)
  t179 = zext<?>(v12966)
  t180 = zext<?>(v12985)
  t181 = zext<?>(v12996)
  t182 = zext<?>(v13080)
  t183 = zext<?>(v13263)
  t184 = zext<?>(v13310)
  t185 = zext<?>(v13329)
  t186 = zext<?>(v13344)
  t187 = zext<?>(v13602)
  t188 = zext<?>(v14936)
  t189 = zext<?>(v15061)
  t190 = zext<?>(v15169)
  t191 = zext<?>(v15198)
  t192 = zext<?>(v15207)
  t193 = zext<?>(v15215)
  t194 = zext<?>(v15218)
  t195 = concat(0x0, (((~(v15246) & ~(v15250)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v15256)
  t197 = zext<?>(v15265)
  t198 = (v15266 << 0x1d)
  t199 = (v15242 | v15276)
  t200 = zext<?>(v15303)
  t201 = zext<?>(v15318)
  t202 = zext<?>(v15818)
  t203 = concat(extract<63:8>(v15816), 0x0)
  t204 = concat(extract<63:8>(v15819), 0x1)
  t205 = concat(extract<63:8>(v15819), (((~(v15864) & ~(v15868)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v15864) & ~(v15868)) == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((v16008 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((((~(v15246) & ~(v15250)) == 1) ? 0x1 : 0x0) & ((v16008 == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, (((~(v16023) & ~(v16027)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v16023) & ~(v16027)) == 1) ? 0x1 : 0x0) | ((((~(v15246) & ~(v15250)) == 1) ? 0x1 : 0x0) & ((v16008 == 1) ? 0x1 : 0x0))))
  t211 = concat(0x0, ((((~(v15864) & ~(v15868)) == 1) ? 0x1 : 0x0) + zext<?>(v16138)))
  t212 = concat(0x0, (((((~(v15864) & ~(v15868)) == 1) ? 0x1 : 0x0) + zext<?>(v16138)) - ((((~(v16023) & ~(v16027)) == 1) ? 0x1 : 0x0) | ((((~(v15246) & ~(v15250)) == 1) ? 0x1 : 0x0) & ((v16008 == 1) ? 0x1 : 0x0)))))
  t213 = zext<?>(v16161)
  t214 = (v16162 << 0x3a)
  t215 = (v16173 & v16171)
  t216 = (v16175 | v16164)
  t217 = (v16311 * v16309)
  t218 = (v16313 - v16317)
  t219 = (v16333 - v16317)
  t220 = (v16337 - v16329)
  t221 = (v16353 + v16345)
  t222 = (v16365 + v16329)
  t223 = (v16377 * v16317)
  t224 = (v16317 + v16369)
  t225 = (v16379 - v16369)
  t226 = -(v16399)
  t227 = (v16383 + v16413)
  t228 = (v16391 - v16413)
  t229 = (v16401 - v16413)
  t230 = (v16425 * v16441)
  t231 = (v16417 + v16443)
  t232 = (v16433 - v16443)
  t233 = (v16589 * v16441)
  t234 = (v16573 + v16597)
  t235 = (v16581 - v16597)
  t236 = (v17214 - v17216)
  t237 = (v17244 + v17216)
  t238 = (v17278 - v17276)
  t239 = (v17280 + v17269)
  t240 = (v17296 - v17276)
  t241 = (v17306 * v17298)
  t242 = (v17288 - v17308)
  t243 = (v17320 + v17312)
  t244 = (v17276 + v17308)
  t245 = (v17298 - v17308)
  t246 = zext<?>(v17491)
  t247 = zext<?>(v17496)
  t248 = zext<?>(v17575)
  t249 = zext<?>(v17580)
  t250 = zext<?>(v17637)
  t251 = zext<?>(v17642)
  t252 = zext<?>(v17692)
  t253 = zext<?>(v17697)
  t254 = (v17715 + v11788)
  t255 = zext<?>(v17752)
  t256 = zext<?>(v17755)
  t257 = zext<?>(v17764)
  t258 = zext<?>(v17773)
  t259 = zext<?>(v17778)
  t260 = zext<?>(v17787)
  t261 = (v17723 >> 0x20)
  t262 = zext<?>(v17842)
  t263 = zext<?>(v17851)
  t264 = zext<?>(v17860)
  t265 = zext<?>(v17865)
  t266 = zext<?>(v17874)
  t267 = (v18102 * v17158)
  t268 = (v18092 - v18110)
  t269 = (v18122 + v18114)
  t270 = (v18154 + v18110)
  t271 = (v18180 + v18178)
  t272 = (v18182 + v12003)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v3127)
  t358 = extract<55:48>(v3127)
  t359 = extract<47:40>(v3127)
  t360 = extract<39:32>(v3127)
  t361 = extract<31:24>(v3127)
  t362 = extract<23:16>(v3127)
  t363 = extract<15:8>(v3127)
  t364 = extract<63:56>(v3058)
  t365 = extract<55:48>(v3058)
  t366 = extract<47:40>(v3058)
  t367 = extract<39:32>(v3058)
  t368 = extract<31:24>(v3058)
  t369 = extract<23:16>(v3058)
  t370 = extract<15:8>(v3058)
  t371 = extract<63:56>(v3096)
  t372 = extract<55:48>(v3096)
  t373 = extract<47:40>(v3096)
  t374 = extract<39:32>(v3096)
  t375 = extract<31:24>(v3096)
  t376 = extract<23:16>(v3096)
  t377 = extract<15:8>(v3096)
  t378 = extract<63:56>(v3236)
  t379 = extract<55:48>(v3236)
  t380 = extract<47:40>(v3236)
  t381 = extract<39:32>(v3236)
  t382 = extract<31:24>(v3236)
  t383 = extract<23:16>(v3236)
  t384 = extract<15:8>(v3236)
  t385 = extract<63:56>(v3323)
  t386 = extract<55:48>(v3323)
  t387 = extract<47:40>(v3323)
  t388 = extract<39:32>(v3323)
  t389 = extract<31:24>(v3323)
  t390 = extract<23:16>(v3323)
  t391 = extract<15:8>(v3323)
  t392 = extract<63:56>(v3856)
  t393 = extract<55:48>(v3856)
  t394 = extract<47:40>(v3856)
  t395 = extract<39:32>(v3856)
  t396 = extract<31:24>(v3856)
  t397 = extract<23:16>(v3856)
  t398 = extract<15:8>(v3856)
  t399 = extract<63:56>(v4109)
  t400 = extract<55:48>(v4109)
  t401 = extract<47:40>(v4109)
  t402 = extract<39:32>(v4109)
  t403 = extract<31:24>(v4109)
  t404 = extract<23:16>(v4109)
  t405 = extract<15:8>(v4109)
  t406 = extract<63:56>(v4122)
  t407 = extract<55:48>(v4122)
  t408 = extract<47:40>(v4122)
  t409 = extract<39:32>(v4122)
  t410 = extract<31:24>(v4122)
  t411 = extract<23:16>(v4122)
  t412 = extract<15:8>(v4122)
  t413 = extract<63:56>(v4174)
  t414 = extract<55:48>(v4174)
  t415 = extract<47:40>(v4174)
  t416 = extract<39:32>(v4174)
  t417 = extract<31:24>(v4174)
  t418 = extract<23:16>(v4174)
  t419 = extract<15:8>(v4174)
  t420 = extract<63:56>(v4200)
  t421 = extract<55:48>(v4200)
  t422 = extract<47:40>(v4200)
  t423 = extract<39:32>(v4200)
  t424 = extract<31:24>(v4200)
  t425 = extract<23:16>(v4200)
  t426 = extract<15:8>(v4200)
  t427 = extract<63:56>(v4213)
  t428 = extract<55:48>(v4213)
  t429 = extract<47:40>(v4213)
  t430 = extract<39:32>(v4213)
  t431 = extract<31:24>(v4213)
  t432 = extract<23:16>(v4213)
  t433 = extract<15:8>(v4213)
  t434 = extract<63:56>(v4226)
  t435 = extract<55:48>(v4226)
  t436 = extract<47:40>(v4226)
  t437 = extract<39:32>(v4226)
  t438 = extract<31:24>(v4226)
  t439 = extract<23:16>(v4226)
  t440 = extract<15:8>(v4226)
  t441 = (extract<31:0>(v7098) * 0xd367107d)
  t442 = (v7124 >> 0x11)
  t443 = extract<63:56>(v7185)
  t444 = extract<55:48>(v7185)
  t445 = extract<47:40>(v7185)
  t446 = extract<39:32>(v7185)
  t447 = extract<31:24>(v7184)
  t448 = extract<23:16>(v7184)
  t449 = extract<15:8>(v7184)
  t450 = extract<63:56>(v7125)
  t451 = extract<55:48>(v7125)
  t452 = extract<47:40>(v7125)
  t453 = extract<39:32>(v7125)
  t454 = extract<31:24>(v7124)
  t455 = extract<23:16>(v7124)
  t456 = extract<15:8>(v7124)
  t457 = (v7124 >> 0x10)
  t458 = extract<31:24>(v7236)
  t459 = extract<23:16>(v7236)
  t460 = extract<15:8>(v7236)
  t461 = extract<7:0>(v7236)
  t462 = (v7124 & 0x1ffff)
  t463 = extract<31:24>(v7330)
  t464 = extract<23:16>(v7330)
  t465 = extract<15:8>(v7330)
  t466 = (v7124 & 0x3e3c)
  t467 = (v7359 + v7359)
  t468 = (0x3e3c + v7124)
  t469 = -(v7367)
  t470 = (v7385 + v7124)
  t471 = (v7394 + 0x3e3c)
  t472 = (v7376 & 0x1ffff)
  t473 = extract<31:0>(v7454)
  t474 = (v7462 & 0x3efc)
  t475 = (v7403 & 0x1ffff)
  t476 = (v7473 - v7420)
  t477 = (v7420 - v7412)
  t478 = extract<31:0>((v7496 + (v7466 * 0x2)))
  t479 = (extract<31:0>(v7522) - v7519)
  t480 = (v7530 << 0x11)
  t481 = extract<31:0>((v7540 + v7474))
  t482 = (v7547 + 0x7df80000)
  t483 = extract<31:24>(v7550)
  t484 = extract<23:16>(v7550)
  t485 = extract<15:8>(v7550)
  t486 = extract<63:56>(v8636)
  t487 = extract<55:48>(v8636)
  t488 = extract<47:40>(v8636)
  t489 = extract<39:32>(v8636)
  t490 = extract<31:24>(v8636)
  t491 = extract<23:16>(v8636)
  t492 = extract<15:8>(v8636)
  t493 = extract<63:56>(v8677)
  t494 = extract<55:48>(v8677)
  t495 = extract<47:40>(v8677)
  t496 = extract<39:32>(v8677)
  t497 = extract<31:24>(v8677)
  t498 = extract<23:16>(v8677)
  t499 = extract<15:8>(v8677)
  t500 = extract<63:56>(v8732)
  t501 = extract<55:48>(v8732)
  t502 = extract<47:40>(v8732)
  t503 = extract<39:32>(v8732)
  t504 = extract<31:24>(v8732)
  t505 = extract<23:16>(v8732)
  t506 = extract<15:8>(v8732)
  t507 = (v7124 & 0x7fffde26)
  t508 = (v9139 + v9139)
  t509 = (v7124 + 0x1de26)
  t510 = (v9172 - v9147)
  t511 = extract<63:56>(v9184)
  t512 = extract<55:48>(v9184)
  t513 = extract<47:40>(v9184)
  t514 = extract<39:32>(v9184)
  t515 = extract<31:24>(v9183)
  t516 = extract<23:16>(v9183)
  t517 = extract<15:8>(v9183)
  t518 = extract<31:24>(v9384)
  t519 = extract<23:16>(v9384)
  t520 = extract<15:8>(v9384)
  t521 = extract<31:24>(v9431)
  t522 = extract<23:16>(v9431)
  t523 = extract<15:8>(v9431)
  t524 = (v9172 & 0x1ffff)
  t525 = extract<31:24>(v9446)
  t526 = extract<23:16>(v9446)
  t527 = extract<15:8>(v9446)
  t528 = extract<31:0>(v10411)
  t529 = extract<31:0>(v10440)
  t530 = (v9183 & 0x1ffff)
  t531 = extract<63:56>(v10576)
  t532 = extract<55:48>(v10576)
  t533 = extract<47:40>(v10576)
  t534 = extract<39:32>(v10576)
  t535 = extract<31:24>(v10575)
  t536 = extract<23:16>(v10575)
  t537 = extract<15:8>(v10575)
  t538 = (v9431 >> 0x10)
  t539 = extract<31:0>((v10597 + (v10563 * 0x2)))
  t540 = (v10604 & 0x50bb)
  t541 = (v9446 - v10575)
  t542 = (v9446 - v9431)
  t543 = (extract<31:0>(v10641) - extract<31:0>(v10625))
  t544 = extract<63:56>(v10775)
  t545 = extract<55:48>(v10775)
  t546 = extract<47:40>(v10775)
  t547 = extract<39:32>(v10775)
  t548 = extract<31:24>(v10775)
  t549 = extract<23:16>(v10775)
  t550 = extract<15:8>(v10775)
  t551 = (v10649 << 0x11)
  t552 = extract<63:56>(v10912)
  t553 = extract<55:48>(v10912)
  t554 = extract<47:40>(v10912)
  t555 = extract<39:32>(v10912)
  t556 = extract<31:24>(v10911)
  t557 = extract<23:16>(v10911)
  t558 = extract<15:8>(v10911)
  t559 = (extract<31:0>(v11725) & 0x1)
  t560 = extract<63:56>(v11788)
  t561 = extract<55:48>(v11788)
  t562 = extract<47:40>(v11788)
  t563 = extract<39:32>(v11788)
  t564 = extract<31:24>(v11788)
  t565 = extract<23:16>(v11788)
  t566 = extract<15:8>(v11788)
  t567 = extract<63:56>(v11770)
  t568 = extract<55:48>(v11770)
  t569 = extract<47:40>(v11770)
  t570 = extract<39:32>(v11770)
  t571 = extract<31:24>(v11769)
  t572 = extract<23:16>(v11769)
  t573 = extract<15:8>(v11769)
  t574 = extract<63:56>(v12003)
  t575 = extract<55:48>(v12003)
  t576 = extract<47:40>(v12003)
  t577 = extract<39:32>(v12003)
  t578 = extract<31:24>(v12003)
  t579 = extract<23:16>(v12003)
  t580 = extract<15:8>(v12003)
  t581 = extract<63:56>(v12050)
  t582 = extract<55:48>(v12050)
  t583 = extract<47:40>(v12050)
  t584 = extract<39:32>(v12050)
  t585 = extract<31:0>(v12080)
  t586 = (v12082 & 0x7783800)
  t587 = (v12085 + v12085)
  t588 = extract<31:0>((v12080 + v12102))
  t589 = (v12104 & 0xfffffff)
  t590 = -(v12093)
  t591 = (v12117 + extract<31:0>(v12080))
  t592 = (v12126 + 0xf783800)
  t593 = (v12135 & 0xfffffff)
  t594 = (extract<31:0>(v12165) & 0x8515a9d)
  t595 = (v12109 - 0xf783800)
  t596 = (v12144 - v12109)
  t597 = (extract<31:0>(v12156) + extract<31:0>(v12195))
  t598 = extract<31:0>((v12215 + v12223))
  t599 = (v12225 & 0xfffffff)
  t600 = (v12225 - v12172)
  t601 = (v12238 - extract<31:0>(v12212))
  t602 = (0xfffffff & v12247)
  t603 = (v12214 & 0xfffffff)
  t604 = (v12230 - 0x428ad4e)
  t605 = (v12172 + extract<31:0>(v12212))
  t606 = -(v12334)
  t607 = (v12343 & 0xfffffff)
  t608 = (v12256 - v12230)
  t609 = ((((((v12319 == 1) ? 0x1 : 0x0) | (((v12189 == 1) ? 0x1 : 0x0) & ((v12306 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12280)) - (((((~(v12370) & ~(v12374)) == 1) ? 0x1 : 0x0) | ((((~(v12206) & ~(v12210)) == 1) ? 0x1 : 0x0) & ((v12357 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v12287) & 0xbc))) + 0xde)
  t610 = zext<?>(v12425)
  t611 = extract<63:56>(v12488)
  t612 = extract<55:48>(v12488)
  t613 = extract<47:40>(v12488)
  t614 = extract<39:32>(v12488)
  t615 = extract<31:24>(v12488)
  t616 = extract<23:16>(v12488)
  t617 = extract<15:8>(v12488)
  t618 = (v7124 & 0xbbde26)
  t619 = (v12958 + v12958)
  t620 = (v7124 + 0x10bbde26)
  t621 = (v12985 - v12966)
  t622 = (v7124 & 0x1fffffff)
  t623 = extract<31:24>(v13080)
  t624 = extract<23:16>(v13080)
  t625 = extract<15:8>(v13080)
  t626 = extract<31:24>(v13263)
  t627 = extract<23:16>(v13263)
  t628 = extract<15:8>(v13263)
  t629 = extract<63:56>(v13311)
  t630 = extract<55:48>(v13311)
  t631 = extract<47:40>(v13311)
  t632 = extract<39:32>(v13311)
  t633 = extract<31:24>(v13310)
  t634 = extract<23:16>(v13310)
  t635 = extract<15:8>(v13310)
  t636 = (v12985 & 0x1fffffff)
  t637 = extract<31:24>(v13329)
  t638 = extract<23:16>(v13329)
  t639 = extract<15:8>(v13329)
  t640 = (v12996 & 0x1fffffff)
  t641 = extract<63:56>(v13345)
  t642 = extract<55:48>(v13345)
  t643 = extract<47:40>(v13345)
  t644 = extract<39:32>(v13345)
  t645 = extract<31:24>(v13344)
  t646 = extract<23:16>(v13344)
  t647 = extract<15:8>(v13344)
  t648 = (v7124 >> 0x1d)
  t649 = extract<63:56>(v13603)
  t650 = extract<55:48>(v13603)
  t651 = extract<47:40>(v13603)
  t652 = extract<39:32>(v13603)
  t653 = extract<31:24>(v13602)
  t654 = extract<23:16>(v13602)
  t655 = extract<15:8>(v13602)
  t656 = (v13602 & 0x1fffffff)
  t657 = extract<31:24>(v14936)
  t658 = extract<23:16>(v14936)
  t659 = extract<15:8>(v14936)
  t660 = extract<7:0>(v14936)
  t661 = (v7124 >> 0x1c)
  t662 = extract<31:24>(v15169)
  t663 = extract<23:16>(v15169)
  t664 = extract<15:8>(v15169)
  t665 = (v13329 - v13310)
  t666 = ((v13602 + 0x2) + zext<?>(v15190))
  t667 = (v13310 >> 0x1c)
  t668 = extract<31:0>((v15208 + (v15159 * 0x2)))
  t669 = (v15215 & 0x5)
  t670 = extract<31:24>(v15218)
  t671 = extract<23:16>(v15218)
  t672 = extract<15:8>(v15218)
  t673 = (v13344 - v13329)
  t674 = (v15198 - extract<31:0>(v15252))
  t675 = (v15256 - v15218)
  t676 = extract<63:56>(v15283)
  t677 = extract<55:48>(v15283)
  t678 = extract<47:40>(v15283)
  t679 = extract<39:32>(v15283)
  t680 = extract<31:24>(v15283)
  t681 = extract<23:16>(v15283)
  t682 = extract<15:8>(v15283)
  t683 = (v15198 & 0x1fffffff)
  t684 = extract<31:24>(v15303)
  t685 = extract<23:16>(v15303)
  t686 = extract<15:8>(v15303)
  t687 = (v15265 & 0x1fffffff)
  t688 = extract<31:24>(v15318)
  t689 = extract<23:16>(v15318)
  t690 = extract<15:8>(v15318)
  t691 = extract<31:0>((0x50ba0000 + (v15816 + v15814)))
  t692 = extract<31:24>((0x50ba0000 + (v15816 + v15814)))
  t693 = extract<23:16>((0x50ba0000 + (v15816 + v15814)))
  t694 = extract<15:8>((0x50ba0000 + (v15816 + v15814)))
  t695 = (v13602 - v14936)
  t696 = extract<31:24>((v15218 + extract<31:0>(v15252)))
  t697 = extract<23:16>((v15218 + extract<31:0>(v15252)))
  t698 = extract<15:8>((v15218 + extract<31:0>(v15252)))
  t699 = (v15218 + extract<31:0>(v15252))
  t700 = (v15318 - v15303)
  t701 = (v15303 - v15169)
  t702 = (((((~(v15864) & ~(v15868)) == 1) ? 0x1 : 0x0) + zext<?>(v16138)) - ((((~(v16023) & ~(v16027)) == 1) ? 0x1 : 0x0) | ((((~(v15246) & ~(v15250)) == 1) ? 0x1 : 0x0) & ((v16008 == 1) ? 0x1 : 0x0))))
  t703 = zext<?>(v16160)
  t704 = extract<63:56>(v16954)
  t705 = extract<55:48>(v16954)
  t706 = extract<47:40>(v16954)
  t707 = extract<39:32>(v16954)
  t708 = extract<31:24>(v16954)
  t709 = extract<23:16>(v16954)
  t710 = extract<15:8>(v16954)
  t711 = extract<63:56>(v16967)
  t712 = extract<55:48>(v16967)
  t713 = extract<47:40>(v16967)
  t714 = extract<39:32>(v16967)
  t715 = extract<31:24>(v16967)
  t716 = extract<23:16>(v16967)
  t717 = extract<15:8>(v16967)
  t718 = extract<63:56>(v16469)
  t719 = extract<55:48>(v16469)
  t720 = extract<47:40>(v16469)
  t721 = extract<39:32>(v16469)
  t722 = extract<31:24>(v16469)
  t723 = extract<23:16>(v16469)
  t724 = extract<15:8>(v16469)
  t725 = extract<63:56>(v16991)
  t726 = extract<55:48>(v16991)
  t727 = extract<47:40>(v16991)
  t728 = extract<39:32>(v16991)
  t729 = extract<31:24>(v16991)
  t730 = extract<23:16>(v16991)
  t731 = extract<15:8>(v16991)
  t732 = extract<63:56>(v16621)
  t733 = extract<55:48>(v16621)
  t734 = extract<47:40>(v16621)
  t735 = extract<39:32>(v16621)
  t736 = extract<31:24>(v16621)
  t737 = extract<23:16>(v16621)
  t738 = extract<15:8>(v16621)
  t739 = extract<63:56>(v17248)
  t740 = extract<55:48>(v17248)
  t741 = extract<47:40>(v17248)
  t742 = extract<39:32>(v17248)
  t743 = extract<31:24>(v17248)
  t744 = extract<23:16>(v17248)
  t745 = extract<15:8>(v17248)
  t746 = extract<63:56>(v17370)
  t747 = extract<55:48>(v17370)
  t748 = extract<47:40>(v17370)
  t749 = extract<39:32>(v17370)
  t750 = extract<31:24>(v17370)
  t751 = extract<23:16>(v17370)
  t752 = extract<15:8>(v17370)
  t753 = (0xcb9acd46 * v11769)
  t754 = (v17491 + 0xd8c36414)
  t755 = extract<31:24>(v17496)
  t756 = extract<23:16>(v17496)
  t757 = extract<15:8>(v17496)
  t758 = extract<7:0>(v17496)
  t759 = (0x869822eb * v11769)
  t760 = (v17575 + 0x5d6a7272)
  t761 = extract<31:24>(v17580)
  t762 = extract<23:16>(v17580)
  t763 = extract<15:8>(v17580)
  t764 = (0x1222aebd * v11769)
  t765 = (v17637 + 0xbf2e1542)
  t766 = extract<31:24>(v17642)
  t767 = extract<23:16>(v17642)
  t768 = extract<15:8>(v17642)
  t769 = extract<7:0>(v17642)
  t770 = (0x4e530772 * v11769)
  t771 = (v17692 + 0xc149b739)
  t772 = extract<31:24>(v17697)
  t773 = extract<23:16>(v17697)
  t774 = extract<15:8>(v17697)
  t775 = extract<31:0>(v17723)
  t776 = (v17752 - 0x8574c3fd)
  t777 = (v17755 - 0xbd8534e0)
  t778 = (v17764 * v11769)
  t779 = (v17773 + 0xbd8534e0)
  t780 = (v17778 + 0x8574c3fd)
  t781 = extract<31:24>(v17787)
  t782 = extract<23:16>(v17787)
  t783 = extract<15:8>(v17787)
  t784 = extract<7:0>(v17787)
  t785 = (extract<31:0>(v17835) - 0x7ef4d9a3)
  t786 = (v17842 - 0x7917ed01)
  t787 = (v17851 * v11769)
  t788 = (v17860 + 0x7917ed01)
  t789 = (v17865 + 0x7ef4d9a3)
  t790 = extract<31:24>(v17874)
  t791 = extract<23:16>(v17874)
  t792 = extract<15:8>(v17874)
  t793 = extract<7:0>(v18256)
  t794 = (0x2 * extract<7:0>(v18256))
  t795 = (0x3 * extract<7:0>(v18256))
  t796 = (0x4 * extract<7:0>(v18256))
  t797 = (0x5 * extract<7:0>(v18256))
  t798 = (0x6 * extract<7:0>(v18256))
  t799 = (0x7 * extract<7:0>(v18256))
  t800 = (0x8 * extract<7:0>(v18256))
  t801 = (0x9 * extract<7:0>(v18256))
  t802 = (0xa * extract<7:0>(v18256))
  t803 = (0xb * extract<7:0>(v18256))
  t804 = (0xc * extract<7:0>(v18256))
  t805 = (0xd * extract<7:0>(v18256))
  t806 = (0xe * extract<7:0>(v18256))
  t807 = (0xf * extract<7:0>(v18256))
  t808 = (0x10 * extract<7:0>(v18256))
  t809 = (0x11 * extract<7:0>(v18256))
  t810 = (0x12 * extract<7:0>(v18256))
  t811 = (0x13 * extract<7:0>(v18256))
  t812 = (0x14 * extract<7:0>(v18256))
  t813 = (0x15 * extract<7:0>(v18256))
  t814 = (0x16 * extract<7:0>(v18256))
  t815 = (0x17 * extract<7:0>(v18256))
  t816 = (0x18 * extract<7:0>(v18256))
  t817 = (0x19 * extract<7:0>(v18256))
  t818 = (0x1a * extract<7:0>(v18256))
  t819 = (0x1b * extract<7:0>(v18256))
  t820 = (0x1c * extract<7:0>(v18256))
  t821 = (0x1d * extract<7:0>(v18256))
  t822 = (0x1e * extract<7:0>(v18256))
  t823 = (0x1f * extract<7:0>(v18256))
  t824 = (0x20 * extract<7:0>(v18256))
  t825 = (0x21 * extract<7:0>(v18256))
  t826 = (0x22 * extract<7:0>(v18256))
  t827 = (0x23 * extract<7:0>(v18256))
  t828 = (0x24 * extract<7:0>(v18256))
  t829 = (0x25 * extract<7:0>(v18256))
  t830 = (0x26 * extract<7:0>(v18256))
  t831 = (0x27 * extract<7:0>(v18256))
  t832 = (0x28 * extract<7:0>(v18256))
  t833 = (0x29 * extract<7:0>(v18256))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14227a76c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d91513: mov rbp, rsp
    rbp = v2803;

    // 0x140d9151d: mov r15, r12
    r15 = v2673;

    // 0x140d91520: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d91528: mov r8, qword ptr [r12 + 0x1ac]
    r8 = v2764;

    // 0x140d91537: sub rax, rsi
    rax = t1;

    // 0x140d9154c: mov rbx, rdx
    rbx = v2858;

    // 0x140d91568: mov rdi, rdx
    rdi = v2890;

    // 0x140d915aa: imul rax, rcx
    rax = v2833;

    // 0x140d915c0: mov r12, rdx
    r12 = v3001;

    // 0x140d915cd: mov r8, rsi
    r8 = v2827;

    // 0x140d915d0: xor rsi, rdx
    rsi = t2;

    // 0x140d915d3: imul rsi, rdx
    rsi = t3;

    // 0x140d915d7: mov rcx, rsi
    rcx = v3016;

    // 0x140d915da: shr rcx, 0x3c
    rcx = t4;

    // 0x140d915de: mov rdi, rsi
    rdi = v3016;

    // 0x140d915e1: shr rdi, 0x20
    rdi = t5;

    // 0x140d915e5: shr rdi, cl
    rdi = t6;

    // 0x140d915e8: xor rdi, rsi
    rdi = t7;

    // 0x140d915eb: mov r10, rdi
    r10 = v3045;

    // 0x140d915f8: mov rdi, r8
    rdi = v3007;

    // 0x140d915fb: mov r9, r8
    r9 = v3007;

    // 0x140d915fe: xor rdi, rsi
    rdi = t8;

    // 0x140d91601: imul rdi, rsi
    rdi = t9;

    // 0x140d91605: mov rcx, rdi
    rcx = v3067;

    // 0x140d91608: shr rcx, 0x3c
    rcx = t10;

    // 0x140d9160c: mov r8, rdi
    r8 = v3067;

    // 0x140d9160f: shr r8, 0x20
    r8 = t11;

    // 0x140d91613: shr r8, cl
    r8 = t12;

    // 0x140d91616: imul r10, rdx
    r10 = t13;

    // 0x140d9161a: xor r8, rdi
    r8 = t14;

    // 0x140d9161d: imul r8, rsi
    r8 = t15;

    // 0x140d91621: xor r8, r10
    r8 = t16;

    // 0x140d91630: xor rcx, r8
    rcx = t17;

    // 0x140d9163a: setne dl
    rdx = t18;

    // 0x140d91647: mov rdi, r9
    rdi = v3058;

    // 0x140d9164e: xor rdi, rsi
    rdi = t19;

    // 0x140d91651: imul rdi, rsi
    rdi = t20;

    // 0x140d91655: mov rcx, rdi
    rcx = v3169;

    // 0x140d91658: shr rcx, 0x3c
    rcx = t21;

    // 0x140d9165c: mov r8, rdi
    r8 = v3169;

    // 0x140d9165f: shr r8, 0x20
    r8 = t22;

    // 0x140d91663: shr r8, cl
    r8 = t23;

    // 0x140d91666: xor r8, rdi
    r8 = t24;

    // 0x140d91669: imul r8, rsi
    r8 = t25;

    // 0x140d9166d: xor r8, r10
    r8 = t26;

    // 0x140d91683: xor rcx, r8
    rcx = t27;

    // 0x140d9168d: setne sil
    rsi = t28;

    // 0x140d9169b: mov r8, r9
    r8 = v3058;

    // 0x140d9169e: xor r8, rdi
    r8 = t29;

    // 0x140d916a1: imul r8, rdi
    r8 = t30;

    // 0x140d916a5: mov rcx, r8
    rcx = v3267;

    // 0x140d916a8: shr rcx, 0x3c
    rcx = t31;

    // 0x140d916ac: mov r9, r8
    r9 = v3267;

    // 0x140d916af: shr r9, 0x20
    r9 = t32;

    // 0x140d916b3: shr r9, cl
    r9 = t33;

    // 0x140d916b6: xor r9, r8
    r9 = t34;

    // 0x140d916b9: imul r9, rdi
    r9 = t35;

    // 0x140d916bd: xor r9, r10
    r9 = t36;

    // 0x140d916cc: xor rcx, r9
    rcx = t37;

    // 0x140d916d6: setne dil
    rdi = t38;

    // 0x140d916da: mov r14, qword ptr [r15 + 0xf0]
    r14 = v2406;

    // 0x140d916eb: mov r9, r14
    r9 = v3343;

    // 0x140d916ee: xor r9, r8
    r9 = v3345;

    // 0x140d916f5: mov rcx, r9
    rcx = v3356;

    // 0x140d916fc: mov r10, r9
    r10 = v3356;

    // 0x140d9170d: mov r11, r10
    r11 = v3392;

    // 0x140d9171a: mov r10, r14
    r10 = v3343;

    // 0x140d9171d: xor r10, r9
    r10 = v3398;

    // 0x140d91724: mov rcx, r10
    rcx = v3409;

    // 0x140d9172b: mov r8, r10
    r8 = v3409;

    // 0x140d9173f: mov r13, r11
    r13 = v3396;

    // 0x140d9174c: mov r10, r14
    r10 = v3343;

    // 0x140d9174f: xor r10, r9
    r10 = v3458;

    // 0x140d91756: mov rcx, r10
    rcx = v3469;

    // 0x140d9175d: mov r11, r10
    r11 = v3469;

    // 0x140d9179f: mov r10, r14
    r10 = v3343;

    // 0x140d917a2: xor r10, r9
    r10 = v3552;

    // 0x140d917a9: mov rcx, r10
    rcx = v3563;

    // 0x140d917b0: mov r11, r10
    r11 = v3563;

    // 0x140d917d8: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v2829;

    // 0x140d917ec: or rdi, rdx
    rdi = t39;

    // 0x140d917ef: or rsi, rdi
    rsi = t40;

    // 0x140d91806: mov rcx, r10
    rcx = v3671;

    // 0x140d91809: or rcx, rdx
    rcx = v3689;

    // 0x140d91813: or rsi, rbx
    rsi = v3664;

    // 0x140d91816: or rsi, rcx
    rsi = v3722;

    // 0x140d91823: imul rdx, rsi
    rdx = t41;

    // 0x140d91831: mov r8, r14
    r8 = v3343;

    // 0x140d91834: xor r8, rsi
    r8 = v3742;

    // 0x140d9183b: mov rcx, r8
    rcx = v3753;

    // 0x140d91842: mov rdi, r8
    rdi = v3753;

    // 0x140d91856: add rcx, rdx
    rcx = t42;

    // 0x140d91859: mov r9, rcx
    r9 = v3784;

    // 0x140d9186d: mov rsi, r14
    rsi = v3343;

    // 0x140d91870: xor rsi, rdx
    rsi = v3805;

    // 0x140d91877: mov rcx, rsi
    rcx = v3816;

    // 0x140d9187e: mov r8, rsi
    r8 = v3816;

    // 0x140d9188f: imul r9, qword ptr [r15 + 0xe8]
    r9 = t43;

    // 0x140d918ab: mov r12, r11
    r12 = v3632;

    // 0x140d918be: mov r10, r8
    r10 = v3852;

    // 0x140d918df: mov r8, r14
    r8 = v3343;

    // 0x140d918e2: xor r8, rdi
    r8 = v3920;

    // 0x140d918e9: mov rcx, r8
    rcx = v3931;

    // 0x140d918f0: mov r9, r8
    r9 = v3931;

    // 0x140d918f7: shr r9, cl
    r9 = v3946;

    // 0x140d91904: mov rbx, r10
    rbx = v3899;

    // 0x140d9192b: mov r9, r14
    r9 = v3343;

    // 0x140d9192e: xor r9, r8
    r9 = v4010;

    // 0x140d91935: mov rcx, r9
    rcx = v4021;

    // 0x140d9193c: mov r10, r9
    r10 = v4021;

    // 0x140d91966: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x140d91970: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x140d9197b: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140d91991: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x140d9199c: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2390;

    // 0x140d919aa: mov rcx, qword ptr [r15 + 0x120]
    rcx = v2057;

    // 0x140d919c6: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x140d919d4: mov rcx, qword ptr [r15 + 0x158]
    rcx = v2059;

    // 0x140d919e2: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140d919fd: mov rcx, qword ptr [r15 + 0x19c]
    rcx = v2736;

    // 0x140d91a0b: mov rcx, qword ptr [r15 + 0x1a4]
    rcx = v2749;

    // 0x140d91a19: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3058;

    // 0x140d91a24: mov r8, r11
    r8 = v3918;

    // 0x140d91a38: imul rax, r8
    rax = v4307;

    // 0x140d91a4c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2967;

    // 0x140d91a50: imul rdx, r13
    rdx = v4323;

    // 0x140d91a89: imul rdx, r8
    rdx = v4387;

    // 0x140d91a96: imul rcx, r13
    rcx = v4401;

    // 0x140d91acf: imul rdx, r8
    rdx = v4463;

    // 0x140d91adc: imul rcx, r13
    rcx = v4477;

    // 0x140d91b12: imul rdx, r8
    rdx = v4539;

    // 0x140d91b1f: imul rcx, r13
    rcx = v4553;

    // 0x140d91b58: imul rdx, r8
    rdx = v4615;

    // 0x140d91b65: imul rcx, r13
    rcx = v4629;

    // 0x140d91b9e: imul rdx, r8
    rdx = v4691;

    // 0x140d91bab: imul rcx, r13
    rcx = v4705;

    // 0x140d91bdd: mov rdx, r10
    rdx = v4305;

    // 0x140d91be0: sub rdx, r14
    rdx = v4767;

    // 0x140d91be3: imul rdx, r8
    rdx = v4769;

    // 0x140d91be7: mov rsi, r9
    rsi = v4313;

    // 0x140d91bea: sub rsi, r14
    rsi = v4781;

    // 0x140d91bf0: add rdx, r14
    rdx = v4777;

    // 0x140d91bf3: imul rsi, r13
    rsi = v4791;

    // 0x140d91c0e: mov r10, r14
    r10 = v3343;

    // 0x140d91c3c: or r11, rdi
    r11 = v4831;

    // 0x140d91c42: mov rdi, r14
    rdi = v3343;

    // 0x140d91c55: mov r9, rdi
    r9 = v4932;

    // 0x140d91c77: or r11, rcx
    r11 = v4992;

    // 0x140d91c84: imul rax, r8
    rax = v5008;

    // 0x140d91c8f: mov rcx, r8
    rcx = v4298;

    // 0x140d91ca6: mov rax, r13
    rax = v4339;

    // 0x140d91ca9: imul r15, r13
    r15 = v5054;

    // 0x140d91cd8: mov r8, rdi
    r8 = v5120;

    // 0x140d91cdf: or r12, r8
    r12 = v5096;

    // 0x140d91cfa: or r12, rdx
    r12 = v5171;

    // 0x140d91cfd: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4431;

    // 0x140d91d07: mov r13, qword ptr [rbp - 0x160]
    r13 = v4355;

    // 0x140d91d2d: imul rdx, rcx
    rdx = v5227;

    // 0x140d91d45: imul rcx, rax
    rcx = v5260;

    // 0x140d91d60: mov rax, r13
    rax = v5189;

    // 0x140d91e0a: mov rax, qword ptr [rbp - 0x88]
    rax = v5016;

    // 0x140d91e26: mov r8, qword ptr [rbp - 0x158]
    r8 = v3343;

    // 0x140d91e40: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4840;

    // 0x140d91e49: mov rsi, rcx
    rsi = v5641;

    // 0x140d91e50: or rdi, rsi
    rdi = v5615;

    // 0x140d91e75: or rdi, rax
    rdi = v5700;

    // 0x140d91e78: mov r14, rdi
    r14 = v5707;

    // 0x140d91e7b: mov rsi, r8
    rsi = v5609;

    // 0x140d91ebe: mov r9, rdi
    r9 = v5802;

    // 0x140d91ec1: mov r13, qword ptr [rbp - 0x70]
    r13 = v4507;

    // 0x140d91ee5: imul rbx, qword ptr [rbp - 0xb8]
    rbx = v5862;

    // 0x140d91f01: imul r11, qword ptr [rbp - 0x10]
    r11 = v5895;

    // 0x140d91f7e: mov r9, qword ptr [rbp - 0x98]
    r9 = v5235;

    // 0x140d91f96: mov rax, qword ptr [rbp - 0x78]
    rax = v5531;

    // 0x140d91fbd: mov r9, qword ptr [rbp - 0x158]
    r9 = v3343;

    // 0x140d91fc4: mov rsi, r9
    rsi = v6163;

    // 0x140d92044: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6009;

    // 0x140d92059: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5268;

    // 0x140d9205d: mov rdx, qword ptr [rbp - 0x228]
    rdx = v6084;

    // 0x140d92086: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4840;

    // 0x140d92099: or rdx, rax
    rdx = v6457;

    // 0x140d920a1: mov rax, qword ptr [rbp - 8]
    rax = v4932;

    // 0x140d920bb: or rdx, rax
    rdx = v6536;

    // 0x140d920be: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4659;

    // 0x140d920c7: mov rax, qword ptr [rbp - 0xb0]
    rax = v4583;

    // 0x140d920d5: mov r8, rdi
    r8 = v6550;

    // 0x140d920d8: mov rdi, rax
    rdi = v6554;

    // 0x140d920e5: mov r9, rcx
    r9 = v6589;

    // 0x140d920f4: mov r14, rcx
    r14 = v6611;

    // 0x140d920fe: mov rbx, r8
    rbx = v6573;

    // 0x140d9210d: mov r10, rdi
    r10 = v6575;

    // 0x140d92136: imul r8, qword ptr [rbp - 0xb8]
    r8 = v6695;

    // 0x140d9214b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6717;

    // 0x140d9219f: mov r9, qword ptr [rbp - 0x148]
    r9 = v5714;

    // 0x140d921a6: mov r14, qword ptr [rbp - 0x238]
    r14 = v5870;

    // 0x140d921b7: mov rax, qword ptr [rbp - 0x30]
    rax = v6377;

    // 0x140d921da: mov r11, qword ptr [rbp - 0x38]
    r11 = v5903;

    // 0x140d92201: mov rax, qword ptr [rbp - 0x158]
    rax = v3343;

    // 0x140d9221e: mov rsi, rdx
    rsi = v7029;

    // 0x140d92225: or rax, rsi
    rax = v7005;

    // 0x140d9224a: or rax, rcx
    rax = v7082;

    // 0x140d9224d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3058;

    // 0x140d92251: shr rdi, 2
    rdi = t44;

    // 0x140d92255: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2829;

    // 0x140d9226b: imul edi, ecx
    rdi = t45;

    // 0x140d9226e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4735;

    // 0x140d92278: lea esi, [rcx + rdi]
    rsi = t45;

    // 0x140d9227b: mov r11d, esi
    r11 = t45;

    // 0x140d9227e: sub esi, edx
    rsi = t45;

    // 0x140d92285: mov r10, rdx
    r10 = v7162;

    // 0x140d9228f: mov edx, edi
    rdx = t45;

    // 0x140d92291: shr edx, 0x11
    rdx = t46;

    // 0x140d92294: mov r9, rdx
    r9 = v7185;

    // 0x140d922a9: mov edx, edi
    rdx = t45;

    // 0x140d922ab: mov r8, rdi
    r8 = v7125;

    // 0x140d922b2: shr edx, 0x10
    rdx = t47;

    // 0x140d922bf: lea edx, [r10 + r9]
    rdx = t46;

    // 0x140d922c3: sub edx, edi
    rdx = t46;

    // 0x140d922cf: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4298;

    // 0x140d922d6: imul rdi, r10
    rdi = v7272;

    // 0x140d922e1: mov r13, r15
    r13 = v7286;

    // 0x140d922ea: imul r13, qword ptr [rbp - 0x10]
    r13 = v7298;

    // 0x140d922fe: mov ebx, r8d
    rbx = t45;

    // 0x140d92301: and ebx, ecx
    rbx = t48;

    // 0x140d92303: mov r9d, ebx
    r9 = t48;

    // 0x140d9230c: and r11d, ecx
    r11 = t49;

    // 0x140d92314: mov r8d, esi
    r8 = t45;

    // 0x140d92317: and r8d, ebx
    r8 = t50;

    // 0x140d9231a: add r8d, r8d
    r8 = t51;

    // 0x140d9231d: add ebx, esi
    rbx = t52;

    // 0x140d9231f: neg r8d
    r8 = t53;

    // 0x140d92322: add r8d, esi
    r8 = t54;

    // 0x140d92325: add r8d, 0x3e3c
    r8 = t55;

    // 0x140d9232c: and esi, ecx
    rsi = t56;

    // 0x140d9232e: and ebx, ecx
    rbx = t57;

    // 0x140d92339: adc dx, 0
    rdx = t58;

    // 0x140d92340: sbb dx, 0
    rdx = t58;

    // 0x140d92344: mov ecx, edx
    rcx = t59;

    // 0x140d92346: and ecx, 0x3efc
    rcx = t60;

    // 0x140d9234c: and r8d, r14d
    r8 = t61;

    // 0x140d92355: seta r9b
    r9 = t62;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    rax = t63;

    // 0x140d92367: adc dx, 0
    rdx = t64;

    // 0x140d9236b: sub edx, eax
    rdx = t65;

    // 0x140d9236d: shl edx, 0x11
    rdx = t66;

    // 0x140d92370: lea eax, [rdx + r8]
    rax = t67;

    // 0x140d92374: add eax, 0x7df80000
    rax = t68;

    // 0x140d92389: mov rcx, r12
    rcx = v7105;

    // 0x140d923a3: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4174;

    // 0x140d923aa: sub rsi, r15
    rsi = t69;

    // 0x140d923ad: add rsi, rax
    rsi = t70;

    // 0x140d923ba: add rax, rsi
    rax = t71;

    // 0x140d923bd: mov r12, qword ptr [rbp - 0x28]
    r12 = v3003;

    // 0x140d923c9: mov r11, qword ptr [rbp - 0x158]
    r11 = v3343;

    // 0x140d923e3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4840;

    // 0x140d923ed: mov rdi, r9
    rdi = v7668;

    // 0x140d923f4: or rsi, rdi
    rsi = v7642;

    // 0x140d923fe: sete bl
    rbx = t72;

    // 0x140d9241a: or rsi, rax
    rsi = v7727;

    // 0x140d9242a: imul rdi, r10
    rdi = v7743;

    // 0x140d92431: imul rdi, qword ptr [rbp - 0x258]
    rdi = v7763;

    // 0x140d92439: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4148;

    // 0x140d9244a: mov rdx, rcx
    rdx = v7568;

    // 0x140d92453: mov r8, rsi
    r8 = v7777;

    // 0x140d9247d: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7816;

    // 0x140d9249c: mov r10, rcx
    r10 = v7884;

    // 0x140d924a4: mov r8, r11
    r8 = v7636;

    // 0x140d924aa: mov r15, r11
    r15 = v7636;

    // 0x140d924bb: mov rax, rsi
    rax = v7921;

    // 0x140d924c9: mov r14, rdi
    r14 = v7934;

    // 0x140d924d7: add r14, rbx
    r14 = v7947;

    // 0x140d924da: mov r9, r14
    r9 = v7951;

    // 0x140d924dd: add r14, rax
    r14 = v7927;

    // 0x140d924fc: mov rax, r11
    rax = v7636;

    // 0x140d92563: mov r12, r8
    r12 = v8069;

    // 0x140d92574: mov r11, qword ptr [rbp - 0x18]
    r11 = v7506;

    // 0x140d92578: mov edx, dword ptr [rbp - 0x148]
    rdx = t68;

    // 0x140d92649: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8508;

    // 0x140d92658: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v2829;

    // 0x140d92691: add rax, rsi
    rax = v8579;

    // 0x140d926a2: mov rax, qword ptr [rbp - 0x38]
    rax = v7621;

    // 0x140d926a6: mov rax, qword ptr [rax + rsi]
    rax = t73;

    // 0x140d926be: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4174;

    // 0x140d926cc: sub rcx, rdx
    rcx = t74;

    // 0x140d926e3: add rcx, rax
    rcx = t75;

    // 0x140d926e6: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8665;

    // 0x140d926ee: sub rsi, rdx
    rsi = t76;

    // 0x140d926f8: add rax, rsi
    rax = t77;

    // 0x140d926fb: sub rax, rcx
    rax = t78;

    // 0x140d926fe: add rdi, rdx
    rdi = t79;

    // 0x140d92701: add rdi, rcx
    rdi = t80;

    // 0x140d92704: imul rax, qword ptr [rbp - 0x10]
    rax = v8704;

    // 0x140d92709: add rdi, rax
    rdi = t81;

    // 0x140d92713: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4507;

    // 0x140d92719: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4355;

    // 0x140d92724: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4659;

    // 0x140d9272b: mov r10, qword ptr [rbp - 0x80]
    r10 = v4735;

    // 0x140d92737: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4583;

    // 0x140d92773: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4431;

    // 0x140d927c2: mov r14, qword ptr [rbp - 0x150]
    r14 = v5810;

    // 0x140d927db: mov r14, qword ptr [rbp - 0x30]
    r14 = v7125;

    // 0x140d927df: lea ecx, [rbx + r14]
    rcx = t45;

    // 0x140d927e3: sub ecx, r9d
    rcx = t45;

    // 0x140d927f3: mov r9d, ecx
    r9 = t45;

    // 0x140d927f6: sub r9d, ebx
    r9 = t45;

    // 0x140d927f9: mov r15d, r9d
    r15 = t45;

    // 0x140d927fc: and r9d, 0x7fffde26
    r9 = t82;

    // 0x140d92803: add r9d, r9d
    r9 = t83;

    // 0x140d92808: add ebx, ecx
    rbx = t45;

    // 0x140d9280a: add ebx, 0x1de26
    rbx = t84;

    // 0x140d92810: mov r12d, ebx
    r12 = t84;

    // 0x140d92813: sub ebx, r9d
    rbx = t85;

    // 0x140d92825: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6048;

    // 0x140d92833: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5386;

    // 0x140d9284f: mov r8, qword ptr [rbp - 0x178]
    r8 = v8844;

    // 0x140d92866: mov r11, qword ptr [rbp - 0x28]
    r11 = v8946;

    // 0x140d92874: mov r11, qword ptr [rbp - 0x48]
    r11 = v8997;

    // 0x140d92882: mov r11, qword ptr [rbp - 8]
    r11 = v9060;

    // 0x140d9288d: and ecx, ebx
    rcx = t86;

    // 0x140d928a5: and r15d, ebx
    r15 = t87;

    // 0x140d928af: and r12d, ebx
    r12 = t88;

    // 0x140d928bf: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v7162;

    // 0x140d928eb: mov r12, rax
    r12 = v9526;

    // 0x140d928f7: mov rdi, r8
    rdi = v9270;

    // 0x140d92912: mov rdx, r13
    rdx = v9284;

    // 0x140d9291f: mov r13, qword ptr [rbp - 0x60]
    r13 = v9214;

    // 0x140d92954: mov rcx, rax
    rcx = v9677;

    // 0x140d92960: mov r9, qword ptr [rbp - 0x28]
    r9 = v9302;

    // 0x140d929a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9334;

    // 0x140d929b4: mov rax, qword ptr [rbp - 0x20]
    rax = v6611;

    // 0x140d92a11: mov rax, r13
    rax = v9736;

    // 0x140d92a5e: mov r13, qword ptr [rbp - 0x198]
    r13 = v7185;

    // 0x140d92a65: add r13d, dword ptr [rbp - 0x98]
    r13 = t46;

    // 0x140d92a6c: add r13d, r14d
    r13 = t46;

    // 0x140d92a78: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9473;

    // 0x140d92a7f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9526;

    // 0x140d92a8c: mov rcx, qword ptr [rbp - 8]
    rcx = v9366;

    // 0x140d92aa3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9677;

    // 0x140d92ae2: add r13d, r8d
    r13 = t46;

    // 0x140d92ae5: sub r13d, ebx
    r13 = t46;

    // 0x140d92ae8: add r13d, r11d
    r13 = t46;

    // 0x140d92aeb: add r13d, r9d
    r13 = t46;

    // 0x140d92aee: sub r13d, dword ptr [rbp - 0x118]
    r13 = t46;

    // 0x140d92af5: sub r13d, dword ptr [rbp - 0x54]
    r13 = t46;

    // 0x140d92af9: add r13d, esi
    r13 = t46;

    // 0x140d92afc: sub r13d, edx
    r13 = t46;

    // 0x140d92aff: sub r13d, r15d
    r13 = t46;

    // 0x140d92b02: add r13d, edi
    r13 = t46;

    // 0x140d92b0b: sub r13d, r8d
    r13 = t46;

    // 0x140d92b11: sub r13d, ebx
    r13 = t46;

    // 0x140d92b17: add r13d, edi
    r13 = t46;

    // 0x140d92b1a: sub r13d, r10d
    r13 = t46;

    // 0x140d92b1d: sub r13d, r12d
    r13 = t46;

    // 0x140d92b20: mov ecx, dword ptr [rbp - 0x170]
    rcx = t86;

    // 0x140d92b2c: adc r13w, 0
    r13 = t89;

    // 0x140d92b35: sub r13d, r11d
    r13 = t90;

    // 0x140d92b38: mov edx, dword ptr [rbp - 0x178]
    rdx = t87;

    // 0x140d92b40: sbb r13w, ax
    r13 = t91;

    // 0x140d92b71: mov rax, qword ptr [rbp - 0x40]
    rax = v9413;

    // 0x140d92b82: sub r13d, eax
    r13 = t92;

    // 0x140d92b85: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9184;

    // 0x140d92b91: and ecx, eax
    rcx = t93;

    // 0x140d92b9a: mov eax, edx
    rax = t87;

    // 0x140d92b9c: shr eax, 0x10
    rax = t94;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    rax = t95;

    // 0x140d92ba3: and eax, 0x50bb
    rax = t96;

    // 0x140d92ba8: mov esi, dword ptr [rbp - 0x180]
    rsi = t88;

    // 0x140d92bb0: adc ax, 0
    rax = t97;

    // 0x140d92bb6: adc r13w, 0
    r13 = t98;

    // 0x140d92bbb: sub r13d, eax
    r13 = t99;

    // 0x140d92bc8: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v2829;

    // 0x140d92bdf: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v8636;

    // 0x140d92be6: add rcx, rax
    rcx = t100;

    // 0x140d92be9: add rax, qword ptr [rbp - 0x1e8]
    rax = t101;

    // 0x140d92bf0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4298;

    // 0x140d92bf7: imul rcx, r14
    rcx = v10681;

    // 0x140d92bfb: sub rax, rcx
    rax = t102;

    // 0x140d92bfe: mov r9, rcx
    r9 = v10699;

    // 0x140d92c01: imul rax, qword ptr [rbp - 0x10]
    rax = v10703;

    // 0x140d92c06: add r10, qword ptr [rbp - 0x1b8]
    r10 = t103;

    // 0x140d92c17: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3343;

    // 0x140d92c1e: mov rsi, rdi
    rsi = v10727;

    // 0x140d92c21: xor rsi, rdx
    rsi = v10725;

    // 0x140d92c28: mov rcx, rsi
    rcx = v10738;

    // 0x140d92c2f: mov r8, rsi
    r8 = v10738;

    // 0x140d92c39: add r10, r9
    r10 = t104;

    // 0x140d92c3c: add r10, rax
    r10 = t105;

    // 0x140d92c4d: mov r10, r8
    r10 = v10801;

    // 0x140d92c5a: mov rsi, rdi
    rsi = v10727;

    // 0x140d92c5d: mov r11, rdi
    r11 = v10727;

    // 0x140d92c60: xor rsi, rax
    rsi = v10807;

    // 0x140d92c67: mov rcx, rsi
    rcx = v10820;

    // 0x140d92c6e: mov rdx, rsi
    rdx = v10820;

    // 0x140d92c82: mov r8, r11
    r8 = v10811;

    // 0x140d92c85: xor r8, rdi
    r8 = v10849;

    // 0x140d92c8c: mov rcx, r8
    rcx = v10860;

    // 0x140d92c93: mov r9, r8
    r9 = v10860;

    // 0x140d92cab: shl r13d, 0x11
    r13 = t106;

    // 0x140d92cfd: mov r8, r11
    r8 = v10811;

    // 0x140d92d00: xor r8, rdi
    r8 = v11008;

    // 0x140d92d07: mov rcx, r8
    rcx = v11019;

    // 0x140d92d0e: mov r9, r8
    r9 = v11019;

    // 0x140d92d3f: mov r9, r11
    r9 = v10811;

    // 0x140d92d42: xor r9, r8
    r9 = v11085;

    // 0x140d92d49: mov rcx, r9
    rcx = v11096;

    // 0x140d92d50: mov r10, r9
    r10 = v11096;

    // 0x140d92d78: mov r10, rdx
    r10 = v11167;

    // 0x140d92d85: mov r9, qword ptr [rbp - 0x90]
    r9 = v4135;

    // 0x140d92d8c: mov r8, r9
    r8 = v11173;

    // 0x140d92d96: mov rcx, r8
    rcx = v11184;

    // 0x140d92d9d: mov rdx, r8
    rdx = v11184;

    // 0x140d92dc2: mov rdi, r9
    rdi = v11173;

    // 0x140d92dcc: mov rcx, rdi
    rcx = v11253;

    // 0x140d92dd3: mov r8, rdi
    r8 = v11253;

    // 0x140d92e0b: mov rdi, r9
    rdi = v11173;

    // 0x140d92e15: mov rcx, rdi
    rcx = v11331;

    // 0x140d92e1c: mov r8, rdi
    r8 = v11331;

    // 0x140d92e52: mov r8, r9
    r8 = v11173;

    // 0x140d92e5c: mov rcx, r8
    rcx = v11405;

    // 0x140d92e63: mov rdi, r8
    rdi = v11405;

    // 0x140d92e9c: mov rdi, r11
    rdi = v10811;

    // 0x140d92e9f: xor rdi, rsi
    rdi = v11477;

    // 0x140d92ea6: mov rcx, rdi
    rcx = v11488;

    // 0x140d92ead: mov r8, rdi
    r8 = v11488;

    // 0x140d92ece: mov rsi, qword ptr [rbp - 0x258]
    rsi = v2922;

    // 0x140d92ee2: sub rcx, rax
    rcx = v11562;

    // 0x140d92eec: imul rcx, rdx
    rcx = v11564;

    // 0x140d92ef0: add rcx, rax
    rcx = v11585;

    // 0x140d92ef3: mov rdx, r8
    rdx = v11528;

    // 0x140d92f06: mov rdx, r14
    rdx = v10697;

    // 0x140d92f16: add rax, rcx
    rax = v11589;

    // 0x140d92f19: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3236;

    // 0x140d92f20: or rsi, qword ptr [rbp - 0x1b0]
    rsi = t107;

    // 0x140d92f27: mov rcx, r15
    rcx = v10660;

    // 0x140d92f37: mov r8, qword ptr [rbp - 0x50]
    r8 = v2890;

    // 0x140d92f52: imul rdx, rcx
    rdx = v11697;

    // 0x140d92f58: or rsi, qword ptr [rbp - 0xd8]
    rsi = t108;

    // 0x140d92f5f: sete cl
    rcx = t109;

    // 0x140d92f62: mov r10, rcx
    r10 = v11723;

    // 0x140d92f6f: mov r12, qword ptr [rbp - 0x68]
    r12 = v3058;

    // 0x140d92f73: mov rdi, r12
    rdi = v11729;

    // 0x140d92f76: xor rdi, rsi
    rdi = t110;

    // 0x140d92f79: imul rdi, rsi
    rdi = t111;

    // 0x140d92f7d: mov rcx, rdi
    rcx = v11740;

    // 0x140d92f80: shr rcx, 0x3c
    rcx = t112;

    // 0x140d92f84: mov r9, rdi
    r9 = v11740;

    // 0x140d92f87: shr r9, 0x20
    r9 = t113;

    // 0x140d92f8b: shr r9, cl
    r9 = t114;

    // 0x140d92f8e: and r10d, r8d
    r10 = t115;

    // 0x140d92f91: xor r9, rdi
    r9 = t116;

    // 0x140d92f94: imul r9, rsi
    r9 = t117;

    // 0x140d92f98: xor r9, qword ptr [rbp - 0x140]
    r9 = t118;

    // 0x140d92fa6: mov rsi, r9
    rsi = v11788;

    // 0x140d92fa9: sub rsi, rax
    rsi = t119;

    // 0x140d92fac: sub rsi, rdx
    rsi = t120;

    // 0x140d92fb9: mov r9, r11
    r9 = v10811;

    // 0x140d92fbc: xor r9, r8
    r9 = v11824;

    // 0x140d92fc3: mov rcx, r9
    rcx = v11835;

    // 0x140d92fca: mov rdi, r9
    rdi = v11835;

    // 0x140d92fde: add rcx, rsi
    rcx = t121;

    // 0x140d92ff6: imul rcx, r10
    rcx = t122;

    // 0x140d92ffa: lea rsi, [rdx + rcx]
    rsi = t123;

    // 0x140d92ffe: add rsi, rax
    rsi = t124;

    // 0x140d93007: sub rdi, rcx
    rdi = t125;

    // 0x140d93014: sub rax, rsi
    rax = t126;

    // 0x140d9301f: sub rdi, rax
    rdi = v11933;

    // 0x140d9302c: add rcx, rdi
    rcx = t127;

    // 0x140d9302f: add rsi, qword ptr [rbp - 0x280]
    rsi = t128;

    // 0x140d93036: add rsi, rax
    rsi = v11973;

    // 0x140d9304b: add rsi, rax
    rsi = t129;

    // 0x140d9304e: add rsi, rcx
    rsi = v11995;

    // 0x140d93055: mov r13, qword ptr [rbp - 0x240]
    r13 = v4109;

    // 0x140d9305c: sub r13, r12
    r13 = t130;

    // 0x140d9305f: mov rax, qword ptr [rbp - 0xc8]
    rax = v2858;

    // 0x140d93070: or r14, r10
    r14 = v11770;

    // 0x140d9307a: imul r14, r13
    r14 = t131;

    // 0x140d9307e: add r12, r14
    r12 = t132;

    // 0x140d93081: mov r11, qword ptr [rbp - 0x148]
    r11 = v8610;

    // 0x140d93088: mov ecx, r11d
    rcx = t133;

    // 0x140d9308b: and ecx, 0x7783800
    rcx = t134;

    // 0x140d93091: add ecx, ecx
    rcx = t135;

    // 0x140d93098: lea ebx, [r11 + rsi]
    rbx = t136;

    // 0x140d930a1: and ebx, eax
    rbx = t137;

    // 0x140d930a3: neg ecx
    rcx = t138;

    // 0x140d930a5: add ecx, r11d
    rcx = t139;

    // 0x140d930a8: add ecx, 0xf783800
    rcx = t140;

    // 0x140d930ae: and ecx, eax
    rcx = t141;

    // 0x140d930b6: mov r8, r11
    r8 = v12080;

    // 0x140d930b9: shr r8, 0x1c
    r8 = t142;

    // 0x140d930bd: mov rdx, r11
    rdx = v12080;

    // 0x140d930c0: shr rdx, 0x1b
    rdx = t143;

    // 0x140d930c4: and edx, 0x8515a9d
    rdx = t144;

    // 0x140d930ce: setb dil
    rdi = t145;

    // 0x140d930d6: seta sil
    rsi = t146;

    // 0x140d930da: add r8d, edi
    r8 = t147;

    // 0x140d930e3: lea r9d, [r8 + r15]
    r9 = t148;

    // 0x140d930e7: mov ebx, r9d
    rbx = t148;

    // 0x140d930ea: and ebx, r10d
    rbx = t149;

    // 0x140d930ed: sub r9d, edx
    r9 = t150;

    // 0x140d930f0: sub r9d, esi
    r9 = t151;

    // 0x140d930f3: and r10d, r9d
    r10 = t152;

    // 0x140d930f6: shl r9, 0x1c
    r9 = t153;

    // 0x140d930fa: or rcx, r9
    rcx = t154;

    // 0x140d930fd: mov rax, r11
    rax = v12080;

    // 0x140d93100: shr rax, 0x38
    rax = t155;

    // 0x140d93104: shr r11, 0x37
    r11 = t156;

    // 0x140d93108: and r11b, 0xbc
    r11 = t157;

    // 0x140d93113: sete r8b
    r8 = t158;

    // 0x140d93117: and dil, r8b
    rdi = t159;

    // 0x140d9311d: setb r8b
    r8 = t160;

    // 0x140d93121: or r8b, dil
    r8 = t161;

    // 0x140d93124: add edx, esi
    rdx = t162;

    // 0x140d93126: neg edx
    rdx = t163;

    // 0x140d9312e: sete dl
    rdx = t164;

    // 0x140d93131: and sil, dl
    rsi = t165;

    // 0x140d93137: seta dl
    rdx = t166;

    // 0x140d9313a: or dl, sil
    rdx = t167;

    // 0x140d9313d: or dl, r11b
    rdx = t168;

    // 0x140d93140: add r8b, al
    r8 = t169;

    // 0x140d9314d: and rsi, rcx
    rsi = t170;

    // 0x140d93150: sub r8b, dl
    r8 = t171;

    // 0x140d93153: add r8b, 0xde
    r8 = t172;

    // 0x140d93157: movzx ecx, r8b
    rcx = t173;

    // 0x140d9315b: shl rcx, 0x38
    rcx = t174;

    // 0x140d9315f: mov rdx, r12
    rdx = v12072;

    // 0x140d93162: sub rsi, r12
    rsi = t175;

    // 0x140d93165: add rsi, rcx
    rsi = t176;

    // 0x140d93168: mov rcx, r13
    rcx = v12024;

    // 0x140d9316b: sub rcx, r14
    rcx = t177;

    // 0x140d93176: add rdx, rsi
    rdx = v12436;

    // 0x140d93179: sub rcx, rsi
    rcx = v12456;

    // 0x140d93184: add rcx, rdx
    rcx = v12468;

    // 0x140d9318e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4659;

    // 0x140d93198: mov rax, qword ptr [rbp - 0x160]
    rax = v4355;

    // 0x140d931a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4507;

    // 0x140d931e6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4583;

    // 0x140d931f1: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4431;

    // 0x140d931f8: mov r12, qword ptr [rbp - 0x80]
    r12 = v4735;

    // 0x140d9322d: mov r14, r15
    r14 = v12617;

    // 0x140d93269: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7125;

    // 0x140d9326d: mov r15d, ecx
    r15 = t45;

    // 0x140d93270: sub r15d, r13d
    r15 = t45;

    // 0x140d93273: add r15d, ebx
    r15 = t45;

    // 0x140d93276: sub r15d, r8d
    r15 = t45;

    // 0x140d93279: sub r15d, edx
    r15 = t45;

    // 0x140d9327c: sub r15d, r9d
    r15 = t45;

    // 0x140d9328a: sub r15d, eax
    r15 = t45;

    // 0x140d93299: mov eax, r15d
    rax = t45;

    // 0x140d9329c: sub eax, esi
    rax = t45;

    // 0x140d9329e: mov r9d, eax
    r9 = t45;

    // 0x140d932a1: and eax, 0xbbde26
    rax = t178;

    // 0x140d932a6: add eax, eax
    rax = t179;

    // 0x140d932aa: lea edx, [r15 + rsi]
    rdx = t45;

    // 0x140d932ae: add edx, 0x10bbde26
    rdx = t180;

    // 0x140d932b4: mov esi, edx
    rsi = t180;

    // 0x140d932b6: sub edx, eax
    rdx = t181;

    // 0x140d932db: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4735;

    // 0x140d932e6: mov ebx, ecx
    rbx = t45;

    // 0x140d932e8: and ebx, eax
    rbx = t182;

    // 0x140d932f0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12572;

    // 0x140d93300: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12661;

    // 0x140d9331b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12704;

    // 0x140d9332b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12757;

    // 0x140d9333f: mov rcx, qword ptr [rbp - 8]
    rcx = v12821;

    // 0x140d93349: mov ecx, r15d
    rcx = t45;

    // 0x140d9334c: and ecx, eax
    rcx = t183;

    // 0x140d93368: and r9d, eax
    r9 = t184;

    // 0x140d93372: and esi, eax
    rsi = t185;

    // 0x140d9337a: and edx, eax
    rdx = t186;

    // 0x140d93380: mov rax, qword ptr [rbp - 0x70]
    rax = v4507;

    // 0x140d93396: mov r15, rax
    r15 = v13387;

    // 0x140d933a0: mov rax, qword ptr [rbp - 0x160]
    rax = v4355;

    // 0x140d933ac: mov r8, rcx
    r8 = v13411;

    // 0x140d933bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4583;

    // 0x140d933c9: mov rbx, rcx
    rbx = v13453;

    // 0x140d933d3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4431;

    // 0x140d93406: mov r9, r11
    r9 = v13537;

    // 0x140d93427: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7125;

    // 0x140d9342b: shr ecx, 0x1d
    rcx = t187;

    // 0x140d93437: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13097;

    // 0x140d93451: mov r14, rdx
    r14 = v13628;

    // 0x140d93457: mov rdx, rcx
    rdx = v13666;

    // 0x140d93477: mov r10, qword ptr [rbp - 0x18]
    r10 = v13129;

    // 0x140d93485: mov r11, qword ptr [rbp - 0x70]
    r11 = v4507;

    // 0x140d934a1: mov rdi, rbx
    rdi = v13778;

    // 0x140d934f4: mov r11, qword ptr [rbp - 0x40]
    r11 = v13177;

    // 0x140d934fe: mov rdi, rcx
    rdi = v13911;

    // 0x140d9351d: mov r12, qword ptr [rbp - 0x80]
    r12 = v4735;

    // 0x140d9352c: mov r8, qword ptr [rbp - 0x50]
    r8 = v13728;

    // 0x140d9354f: mov r12, rdx
    r12 = v14013;

    // 0x140d9356c: mov r15, qword ptr [rbp - 0x20]
    r15 = v13209;

    // 0x140d9359e: mov r8, qword ptr [rbp - 0x150]
    r8 = v13571;

    // 0x140d935ab: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4583;

    // 0x140d935b5: mov r14, r11
    r14 = v13901;

    // 0x140d935bc: mov r11, qword ptr [rbp - 0xa0]
    r11 = v13666;

    // 0x140d935c6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13698;

    // 0x140d935f5: mov r14, rbx
    r14 = v14242;

    // 0x140d93631: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4431;

    // 0x140d93646: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13475;

    // 0x140d9365c: mov r13, r11
    r13 = v14168;

    // 0x140d93667: mov r10, qword ptr [rbp - 0x10]
    r10 = v13881;

    // 0x140d93682: mov r12, qword ptr [rbp - 0xd8]
    r12 = v14101;

    // 0x140d936aa: mov r15, rdx
    r15 = v14519;

    // 0x140d936af: mov ecx, dword ptr [rbp - 0x1e0]
    rcx = t182;

    // 0x140d936de: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v14366;

    // 0x140d936f2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14073;

    // 0x140d936ff: mov rax, qword ptr [rbp - 8]
    rax = v13243;

    // 0x140d9370c: mov r14, r15
    r14 = v14526;

    // 0x140d93716: mov r8, qword ptr [rbp - 0x80]
    r8 = v14324;

    // 0x140d9373b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v13603;

    // 0x140d93742: mov r10, qword ptr [rbp - 0xd0]
    r10 = v13846;

    // 0x140d93749: add eax, r10d
    rax = t187;

    // 0x140d9374c: add eax, edx
    rax = t187;

    // 0x140d9374e: sub eax, r13d
    rax = t187;

    // 0x140d93751: add eax, r11d
    rax = t187;

    // 0x140d93754: add eax, esi
    rax = t187;

    // 0x140d93756: sub eax, dword ptr [rbp - 0x1d8]
    rax = t187;

    // 0x140d9377f: sub eax, dword ptr [rbp - 0x50]
    rax = t187;

    // 0x140d93782: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13881;

    // 0x140d93786: add eax, edx
    rax = t187;

    // 0x140d93788: mov r15, qword ptr [rbp - 0x70]
    r15 = v13913;

    // 0x140d9378c: sub eax, r15d
    rax = t187;

    // 0x140d9378f: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v14020;

    // 0x140d93796: sub eax, r11d
    rax = t187;

    // 0x140d93799: add eax, r9d
    rax = t187;

    // 0x140d9379c: sub eax, r12d
    rax = t187;

    // 0x140d9379f: sub eax, dword ptr [rbp - 0x90]
    rax = t187;

    // 0x140d937a8: add eax, ebx
    rax = t187;

    // 0x140d937aa: mov r9, qword ptr [rbp - 0x80]
    r9 = v14324;

    // 0x140d937ae: sub eax, r9d
    rax = t187;

    // 0x140d937b1: sub eax, r14d
    rax = t187;

    // 0x140d937b4: add eax, dword ptr [rbp - 0xb0]
    rax = t187;

    // 0x140d937bd: sub eax, esi
    rax = t187;

    // 0x140d937bf: sub eax, edi
    rax = t187;

    // 0x140d937c1: mov r8d, eax
    r8 = t187;

    // 0x140d937c4: and r8d, r13d
    r8 = t188;

    // 0x140d937d1: mov r14, qword ptr [rbp - 0x168]
    r14 = v13311;

    // 0x140d937f5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v14073;

    // 0x140d93813: mov r11, qword ptr [rbp - 0x30]
    r11 = v7125;

    // 0x140d93817: shr r11d, 0x1c
    r11 = t189;

    // 0x140d9381b: mov rbx, qword ptr [rbp - 0x138]
    rbx = v13292;

    // 0x140d9383a: sub eax, r8d
    rax = t187;

    // 0x140d93854: sub eax, edx
    rax = t187;

    // 0x140d93856: mov edx, eax
    rdx = t187;

    // 0x140d93858: and edx, ebx
    rdx = t190;

    // 0x140d93860: mov r11, r14
    r11 = v14958;

    // 0x140d93863: mov r14d, dword ptr [rbp - 0xc0]
    r14 = t185;

    // 0x140d9386d: mov r13d, eax
    r13 = t187;

    // 0x140d93870: adc r13d, 2
    r13 = t191;

    // 0x140d93874: shr r11d, 0x1c
    r11 = t192;

    // 0x140d93878: lea eax, [r11 + rax*2]
    rax = t193;

    // 0x140d9387c: and eax, 5
    rax = t194;

    // 0x140d9387f: mov esi, eax
    rsi = t194;

    // 0x140d93889: mov rax, qword ptr [rbp - 0x48]
    rax = v13345;

    // 0x140d93890: seta bl
    rbx = t195;

    // 0x140d93893: mov edx, r13d
    rdx = t191;

    // 0x140d93896: sub r13d, ebx
    r13 = t196;

    // 0x140d93899: sub r13d, esi
    r13 = t197;

    // 0x140d9389c: mov esi, r13d
    rsi = t197;

    // 0x140d9389f: shl r13, 0x1d
    r13 = t198;

    // 0x140d938a3: or rax, r13
    rax = t199;

    // 0x140d938af: and edx, eax
    rdx = t200;

    // 0x140d938b7: and esi, eax
    rsi = t201;

    // 0x140d938bf: mov r12, qword ptr [rbp - 0x170]
    r12 = v13757;

    // 0x140d938fb: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v13367;

    // 0x140d9392b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13666;

    // 0x140d93948: mov r13, qword ptr [rbp - 0x228]
    r13 = v7855;

    // 0x140d9394f: mov r14, qword ptr [rbp - 0x2a8]
    r14 = v8036;

    // 0x140d93956: mov r12, qword ptr [rbp - 0x298]
    r12 = v8587;

    // 0x140d93969: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13728;

    // 0x140d93981: mov r8, qword ptr [rbp - 0x68]
    r8 = v13698;

    // 0x140d93985: mov rdi, qword ptr [rbp - 0x290]
    rdi = v13985;

    // 0x140d939b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v13881;

    // 0x140d939b6: mov r8, qword ptr [rbp - 0x150]
    r8 = v14221;

    // 0x140d939e9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13913;

    // 0x140d93a2d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v14101;

    // 0x140d93a4e: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v14697;

    // 0x140d93a6f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v10576;

    // 0x140d93a76: mov r8, qword ptr [rbp - 0x198]
    r8 = v10912;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    rsi = t202;

    // 0x140d93a85: seta r8b
    r8 = t203;

    // 0x140d93a93: mov r14, qword ptr [rbp - 0x2a0]
    r14 = v8732;

    // 0x140d93aa2: sete sil
    rsi = t204;

    // 0x140d93aa6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14324;

    // 0x140d93ab0: mov r8d, dword ptr [rbp - 0x10c]
    r8 = t188;

    // 0x140d93abe: seta sil
    rsi = t205;

    // 0x140d93ad8: or r14b, sil
    r14 = t206;

    // 0x140d93ae8: sete sil
    rsi = t204;

    // 0x140d93af6: mov eax, dword ptr [rbp - 0x90]
    rax = t190;

    // 0x140d93b0c: mov r8, qword ptr [rbp - 0x208]
    r8 = v10775;

    // 0x140d93b39: sete cl
    rcx = t207;

    // 0x140d93b3c: and bl, cl
    rbx = t208;

    // 0x140d93b3e: mov r10d, dword ptr [rbp - 0xc0]
    r10 = t200;

    // 0x140d93b4c: seta cl
    rcx = t209;

    // 0x140d93b4f: or cl, bl
    rcx = t210;

    // 0x140d93b7e: add dl, cl
    rdx = t210;

    // 0x140d93b83: adc sil, r14b
    rsi = t211;

    // 0x140d93b86: sub sil, dl
    rsi = t212;

    // 0x140d93b89: movzx eax, sil
    rax = t213;

    // 0x140d93b8d: shl rax, 0x3a
    rax = t214;

    // 0x140d93b9b: mov r11, qword ptr [rbp - 0x48]
    r11 = v15283;

    // 0x140d93b9f: and r11, rcx
    r11 = t215;

    // 0x140d93ba2: or r11, rax
    r11 = t216;

    // 0x140d93baf: mov r10, qword ptr [rbp - 0x158]
    r10 = v3343;

    // 0x140d93bb6: mov rsi, r10
    rsi = v16191;

    // 0x140d93bb9: xor rsi, rax
    rsi = v16189;

    // 0x140d93bc0: mov rcx, rsi
    rcx = v16202;

    // 0x140d93bc7: mov rdx, rsi
    rdx = v16202;

    // 0x140d93bdb: mov r8, r10
    r8 = v16191;

    // 0x140d93bde: xor r8, rdi
    r8 = v16231;

    // 0x140d93be5: mov rcx, r8
    rcx = v16242;

    // 0x140d93bec: mov r9, r8
    r9 = v16242;

    // 0x140d93c1e: mov rsi, r11
    rsi = v16182;

    // 0x140d93c21: imul rsi, rax
    rsi = t217;

    // 0x140d93c25: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v4122;

    // 0x140d93c2c: sub rsi, rdi
    rsi = t218;

    // 0x140d93c2f: mov r8, qword ptr [rbp - 0x60]
    r8 = v11572;

    // 0x140d93c33: imul rsi, r8
    rsi = v16319;

    // 0x140d93c3b: sub rax, rdi
    rax = t219;

    // 0x140d93c3e: sub rax, rsi
    rax = t220;

    // 0x140d93c4b: add rdx, rax
    rdx = t221;

    // 0x140d93c4e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v11619;

    // 0x140d93c55: imul rdx, r11
    rdx = v16355;

    // 0x140d93c59: add rdx, rsi
    rdx = t222;

    // 0x140d93c66: imul rsi, rdi
    rsi = t223;

    // 0x140d93c6a: add rdi, rdx
    rdi = t224;

    // 0x140d93c6d: sub rsi, rdx
    rsi = t225;

    // 0x140d93c70: mov rax, rdx
    rax = v16369;

    // 0x140d93c73: neg rax
    rax = t226;

    // 0x140d93c76: mov rdx, rax
    rdx = v16401;

    // 0x140d93c79: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11677;

    // 0x140d93c80: imul rdx, r9
    rdx = v16409;

    // 0x140d93c84: add rdi, rdx
    rdi = t227;

    // 0x140d93c87: sub rsi, rdx
    rsi = t228;

    // 0x140d93c8a: sub rax, rdx
    rax = t229;

    // 0x140d93c8d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v11770;

    // 0x140d93c94: imul rsi, rbx
    rsi = t230;

    // 0x140d93c98: add rdi, rsi
    rdi = t231;

    // 0x140d93c9b: sub rax, rsi
    rax = t232;

    // 0x140d93c9e: mov r14, qword ptr [rbp - 0x278]
    r14 = v3704;

    // 0x140d93ca9: add rax, rdi
    rax = v16447;

    // 0x140d93cc4: sub rdi, r10
    rdi = v16483;

    // 0x140d93cc7: imul rdi, r8
    rdi = v16485;

    // 0x140d93ccb: lea rdx, [rdi + r10]
    rdx = v16493;

    // 0x140d93cdf: imul rcx, r11
    rcx = v16509;

    // 0x140d93cec: mov rsi, rcx
    rsi = v16537;

    // 0x140d93cef: sub rsi, r10
    rsi = v16545;

    // 0x140d93cf2: add rsi, qword ptr [rbp - 0x230]
    rsi = v8480;

    // 0x140d93d07: imul rsi, r9
    rsi = v16555;

    // 0x140d93d0b: add rdx, rsi
    rdx = v16569;

    // 0x140d93d11: add rdi, rcx
    rdi = v16581;

    // 0x140d93d14: imul rdi, rbx
    rdi = t233;

    // 0x140d93d18: add rdx, rdi
    rdx = t234;

    // 0x140d93d1b: sub rcx, rdi
    rcx = t235;

    // 0x140d93d22: add rcx, rdx
    rcx = v16601;

    // 0x140d93d2a: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v5217;

    // 0x140d93d38: mov r9, rdi
    r9 = v16631;

    // 0x140d93d7e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v14339;

    // 0x140d93d8c: mov r13, qword ptr [rbp - 0x78]
    r13 = v13411;

    // 0x140d93d93: mov r14, qword ptr [rbp - 0x28]
    r14 = v13475;

    // 0x140d93dcd: or rdx, r8
    rdx = v16709;

    // 0x140d93e02: mov r12, qword ptr [rbp - 0x2b0]
    r12 = v2825;

    // 0x140d93e09: mov r8, qword ptr [rbp - 0x38]
    r8 = v12003;

    // 0x140d93e11: mov r8, qword ptr [rbp - 0x240]
    r8 = v12488;

    // 0x140d93e22: mov rax, qword ptr [rbp - 0x2d0]
    rax = v3856;

    // 0x140d93e51: or rdx, rax
    rdx = v17025;

    // 0x140d93e66: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v4187;

    // 0x140d93e6d: sub rcx, rdx
    rcx = v17052;

    // 0x140d93e70: imul rcx, qword ptr [rbp - 0x60]
    rcx = v17058;

    // 0x140d93e7c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v11619;

    // 0x140d93e83: imul rax, r14
    rax = v17074;

    // 0x140d93e98: add rdx, rax
    rdx = v17088;

    // 0x140d93e9b: sub rcx, rax
    rcx = v17098;

    // 0x140d93ea1: mov rsi, rax
    rsi = v17118;

    // 0x140d93ea4: mov r15, qword ptr [rbp - 0xe8]
    r15 = v11677;

    // 0x140d93eaf: add rdx, rsi
    rdx = v17130;

    // 0x140d93eb2: sub rcx, rsi
    rcx = v17110;

    // 0x140d93eb5: sub rax, rsi
    rax = v17118;

    // 0x140d93eb8: mov r11, qword ptr [rbp - 0xe0]
    r11 = v11770;

    // 0x140d93ec3: add rdx, rcx
    rdx = v17160;

    // 0x140d93ec6: sub rax, rcx
    rax = v17150;

    // 0x140d93ec9: mov r13, qword ptr [rbp - 0x278]
    r13 = v3704;

    // 0x140d93ed4: add rax, rdx
    rax = v17164;

    // 0x140d93eeb: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v4200;

    // 0x140d93ef2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8610;

    // 0x140d93ef9: sub rcx, rsi
    rcx = t236;

    // 0x140d93f02: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3671;

    // 0x140d93f09: or rax, rdx
    rax = v17228;

    // 0x140d93f0c: imul rax, rcx
    rax = v17218;

    // 0x140d93f10: add rax, rsi
    rax = t237;

    // 0x140d93f2c: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v4213;

    // 0x140d93f33: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v4174;

    // 0x140d93f3a: sub rdi, rcx
    rdi = t238;

    // 0x140d93f3d: add rdi, rax
    rdi = t239;

    // 0x140d93f40: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v4226;

    // 0x140d93f47: sub rsi, rcx
    rsi = t240;

    // 0x140d93f4a: mov r8, qword ptr [rbp - 0x188]
    r8 = v12050;

    // 0x140d93f51: imul r8, rsi
    r8 = t241;

    // 0x140d93f55: sub rdi, r8
    rdi = t242;

    // 0x140d93f62: add rax, rdi
    rax = t243;

    // 0x140d93f6d: add rcx, r8
    rcx = t244;

    // 0x140d93f70: sub rsi, r8
    rsi = t245;

    // 0x140d93f73: add rcx, rax
    rcx = v17334;

    // 0x140d93f76: sub rsi, rax
    rsi = v17342;

    // 0x140d93f7d: add rsi, rcx
    rsi = v17350;

    // 0x140d93faa: mov r8, qword ptr [rbp - 0x280]
    r8 = v4096;

    // 0x140d93fbc: mov r10, qword ptr [rbp - 0x218]
    r10 = v11213;

    // 0x140d93fe4: imul edi, r11d
    rdi = t246;

    // 0x140d93fe8: add edi, esi
    rdi = t247;

    // 0x140d93ff6: mov rdi, qword ptr [rbp - 0x2f0]
    rdi = v4248;

    // 0x140d9401a: imul esi, r11d
    rsi = t248;

    // 0x140d9401e: add esi, edx
    rsi = t249;

    // 0x140d94028: mov rsi, rdi
    rsi = v17519;

    // 0x140d94042: imul esi, r11d
    rsi = t250;

    // 0x140d94046: add esi, edx
    rsi = t251;

    // 0x140d94055: mov r9, qword ptr [rbp - 0x2f8]
    r9 = v4261;

    // 0x140d9406c: imul esi, r11d
    rsi = t252;

    // 0x140d94070: add esi, edx
    rsi = t253;

    // 0x140d94087: add rsi, qword ptr [rbp - 0x210]
    rsi = t254;

    // 0x140d9409d: mov edi, esi
    rdi = t255;

    // 0x140d9409f: sub edi, r9d
    rdi = t256;

    // 0x140d940a2: sub edi, edx
    rdi = t257;

    // 0x140d940a4: imul edi, r11d
    rdi = t258;

    // 0x140d940a8: add edi, edx
    rdi = t259;

    // 0x140d940aa: add edi, r9d
    rdi = t260;

    // 0x140d940d3: shr rsi, 0x20
    rsi = t261;

    // 0x140d940d7: sub esi, edx
    rsi = t262;

    // 0x140d940d9: sub esi, edi
    rsi = t263;

    // 0x140d940db: imul esi, r11d
    rsi = t264;

    // 0x140d940df: add esi, edi
    rsi = t265;

    // 0x140d940e1: add esi, edx
    rsi = t266;

    // 0x140d94168: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11572;

    // 0x140d9416c: or rdx, r14
    rdx = v18045;

    // 0x140d94179: add rcx, rax
    rcx = v18054;

    // 0x140d9417c: imul rdx, rcx
    rdx = v18056;

    // 0x140d94183: mov rdi, rdx
    rdi = v18064;

    // 0x140d94193: imul rcx, r15
    rcx = v18080;

    // 0x140d941a7: imul rdx, r11
    rdx = t267;

    // 0x140d941ab: sub rax, rdx
    rax = t268;

    // 0x140d941b8: add rsi, rax
    rsi = t269;

    // 0x140d941bf: mov rax, r8
    rax = v18035;

    // 0x140d941c2: add rax, qword ptr [rbp - 0x288]
    rax = v4161;

    // 0x140d941cf: add rax, rdx
    rax = t270;

    // 0x140d941d2: add rax, rsi
    rax = v18162;

    // 0x140d941d5: mov rcx, rax
    rcx = v18170;

    // 0x140d941e2: add rax, rcx
    rax = t271;

    // 0x140d941e5: add rax, qword ptr [rbp - 0x38]
    rax = t272;

    // 0x140d941f0: pop rbp
    rbp = v2057;

    // 0x1403fc06b: mov rsp, r12
    rsp = v16952;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16967;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16469;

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
    r9 = v16991;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16621;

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
    r10 = v17186;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17248;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17370;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fc07b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x1403e8b93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14227a77d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14227a797: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x14227a7a9: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x14227a7be: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x140d91512: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d91546: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x20417c3602b6892f;

    // 0x140d9154f: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2858;

    // 0x140d91562: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x20417c3602b68930;

    // 0x140d9156b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2890;

    // 0x140d9157b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4f5529ced9c66f24;

    // 0x140d91581: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v2922;

    // 0x140d91592: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4f5529ced9c66f23;

    // 0x140d91595: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xb1;
    *(uint8_t*)0x7fff001fec96 = 0xd2;
    *(uint8_t*)0x7fff001fec95 = 0xc1;
    *(uint8_t*)0x7fff001fec94 = 0xa8;
    *(uint8_t*)0x7fff001fec93 = 0x7b;
    *(uint8_t*)0x7fff001fec92 = 0x2;
    *(uint8_t*)0x7fff001fec91 = 0xb7;
    *(uint64_t*)0x7fff001fec90 = v2829;

    // 0x140d915a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x140d915ba: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe461ccce3b5947e6;

    // 0x140d91633: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t357;
    *(uint8_t*)0x7fff001fec86 = t358;
    *(uint8_t*)0x7fff001fec85 = t359;
    *(uint8_t*)0x7fff001fec84 = t360;
    *(uint8_t*)0x7fff001fec83 = t361;
    *(uint8_t*)0x7fff001fec82 = t362;
    *(uint8_t*)0x7fff001fec81 = t363;
    *(uint64_t*)0x7fff001fec80 = v3127;

    // 0x140d9164a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t364;
    *(uint8_t*)0x7fff001fedce = t365;
    *(uint8_t*)0x7fff001fedcd = t366;
    *(uint8_t*)0x7fff001fedcc = t367;
    *(uint8_t*)0x7fff001fedcb = t368;
    *(uint8_t*)0x7fff001fedca = t369;
    *(uint8_t*)0x7fff001fedc9 = t370;
    *(uint64_t*)0x7fff001fedc8 = v3058;

    // 0x140d91670: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t371;
    *(uint8_t*)0x7fff001fecf6 = t372;
    *(uint8_t*)0x7fff001fecf5 = t373;
    *(uint8_t*)0x7fff001fecf4 = t374;
    *(uint8_t*)0x7fff001fecf3 = t375;
    *(uint8_t*)0x7fff001fecf2 = t376;
    *(uint8_t*)0x7fff001fecf1 = t377;
    *(uint64_t*)0x7fff001fecf0 = v3096;

    // 0x140d91686: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t378;
    *(uint8_t*)0x7fff001fecfe = t379;
    *(uint8_t*)0x7fff001fecfd = t380;
    *(uint8_t*)0x7fff001fecfc = t381;
    *(uint8_t*)0x7fff001fecfb = t382;
    *(uint8_t*)0x7fff001fecfa = t383;
    *(uint8_t*)0x7fff001fecf9 = t384;
    *(uint64_t*)0x7fff001fecf8 = v3236;

    // 0x140d916cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t385;
    *(uint8_t*)0x7fff001fed5e = t386;
    *(uint8_t*)0x7fff001fed5d = t387;
    *(uint8_t*)0x7fff001fed5c = t388;
    *(uint8_t*)0x7fff001fed5b = t389;
    *(uint8_t*)0x7fff001fed5a = t390;
    *(uint8_t*)0x7fff001fed59 = t391;
    *(uint64_t*)0x7fff001fed58 = v3323;

    // 0x140d9177e: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3456;

    // 0x140d917d1: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3003;

    // 0x140d917f5: mov qword ptr [rbp - 0x250], r10
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3671;

    // 0x140d917ff: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3689;

    // 0x140d9180c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3704;

    // 0x140d91897: mov qword ptr [rbp - 0x2d0], r9
    *(uint8_t*)0x7fff001feb67 = t392;
    *(uint8_t*)0x7fff001feb66 = t393;
    *(uint8_t*)0x7fff001feb65 = t394;
    *(uint8_t*)0x7fff001feb64 = t395;
    *(uint8_t*)0x7fff001feb63 = t396;
    *(uint8_t*)0x7fff001feb62 = t397;
    *(uint8_t*)0x7fff001feb61 = t398;
    *(uint64_t*)0x7fff001feb60 = v3856;

    // 0x140d918ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91907: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0xf3;
    *(uint8_t*)0x7fff001fec8e = 0xcd;
    *(uint8_t*)0x7fff001fec8d = 0x88;
    *(uint8_t*)0x7fff001fec8c = 0xcc;
    *(uint64_t*)0x7fff001fec88 = v3899;

    // 0x140d9191a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9195f: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xee;
    *(uint64_t*)0x7fff001feb80 = v2825;

    // 0x140d91969: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0xcc;
    *(uint8_t*)0x7fff001febb6 = 0x94;
    *(uint8_t*)0x7fff001febb5 = 0x12;
    *(uint8_t*)0x7fff001febb4 = 0x77;
    *(uint8_t*)0x7fff001febb3 = 0x20;
    *(uint8_t*)0x7fff001febb2 = 0x6;
    *(uint8_t*)0x7fff001febb1 = 0x97;
    *(uint64_t*)0x7fff001febb0 = v4096;

    // 0x140d91974: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t399;
    *(uint8_t*)0x7fff001febf6 = t400;
    *(uint8_t*)0x7fff001febf5 = t401;
    *(uint8_t*)0x7fff001febf4 = t402;
    *(uint8_t*)0x7fff001febf3 = t403;
    *(uint8_t*)0x7fff001febf2 = t404;
    *(uint8_t*)0x7fff001febf1 = t405;
    *(uint64_t*)0x7fff001febf0 = v4109;

    // 0x140d9197f: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t406;
    *(uint8_t*)0x7fff001feb76 = t407;
    *(uint8_t*)0x7fff001feb75 = t408;
    *(uint8_t*)0x7fff001feb74 = t409;
    *(uint8_t*)0x7fff001feb73 = t410;
    *(uint8_t*)0x7fff001feb72 = t411;
    *(uint8_t*)0x7fff001feb71 = t412;
    *(uint64_t*)0x7fff001feb70 = v4122;

    // 0x140d9198a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4135;

    // 0x140d91998: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4148;

    // 0x140d919a3: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint8_t*)0x7fff001febab = 0x40;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x3d;
    *(uint64_t*)0x7fff001feba8 = v4161;

    // 0x140d919b1: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t413;
    *(uint8_t*)0x7fff001fec7e = t414;
    *(uint8_t*)0x7fff001fec7d = t415;
    *(uint8_t*)0x7fff001fec7c = t416;
    *(uint8_t*)0x7fff001fec7b = t417;
    *(uint8_t*)0x7fff001fec7a = t418;
    *(uint8_t*)0x7fff001fec79 = t419;
    *(uint64_t*)0x7fff001fec78 = v4174;

    // 0x140d919bf: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v4187;

    // 0x140d919cd: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t420;
    *(uint8_t*)0x7fff001feb5e = t421;
    *(uint8_t*)0x7fff001feb5d = t422;
    *(uint8_t*)0x7fff001feb5c = t423;
    *(uint8_t*)0x7fff001feb5b = t424;
    *(uint8_t*)0x7fff001feb5a = t425;
    *(uint8_t*)0x7fff001feb59 = t426;
    *(uint64_t*)0x7fff001feb58 = v4200;

    // 0x140d919db: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t427;
    *(uint8_t*)0x7fff001feb56 = t428;
    *(uint8_t*)0x7fff001feb55 = t429;
    *(uint8_t*)0x7fff001feb54 = t430;
    *(uint8_t*)0x7fff001feb53 = t431;
    *(uint8_t*)0x7fff001feb52 = t432;
    *(uint8_t*)0x7fff001feb51 = t433;
    *(uint64_t*)0x7fff001feb50 = v4213;

    // 0x140d919e9: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t434;
    *(uint8_t*)0x7fff001feb4e = t435;
    *(uint8_t*)0x7fff001feb4d = t436;
    *(uint8_t*)0x7fff001feb4c = t437;
    *(uint8_t*)0x7fff001feb4b = t438;
    *(uint8_t*)0x7fff001feb4a = t439;
    *(uint8_t*)0x7fff001feb49 = t440;
    *(uint64_t*)0x7fff001feb48 = v4226;

    // 0x140d919f7: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0xb4;
    *(uint8_t*)0x7fff001febc2 = 0x7e;
    *(uint8_t*)0x7fff001febc1 = 0x4f;
    *(uint8_t*)0x7fff001febc0 = 0xb7;
    *(uint32_t*)0x7fff001febc0 = 0xb47e4fb7;

    // 0x140d91a04: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x64;
    *(uint8_t*)0x7fff001feb46 = 0x7;
    *(uint8_t*)0x7fff001feb45 = 0x79;
    *(uint8_t*)0x7fff001feb44 = 0x55;
    *(uint8_t*)0x7fff001feb43 = 0x2e;
    *(uint8_t*)0x7fff001feb42 = 0x28;
    *(uint8_t*)0x7fff001feb41 = 0xb4;
    *(uint64_t*)0x7fff001feb40 = v4248;

    // 0x140d91a12: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x85;
    *(uint8_t*)0x7fff001feb3e = 0x74;
    *(uint8_t*)0x7fff001feb3d = 0xc3;
    *(uint8_t*)0x7fff001feb3c = 0xfd;
    *(uint8_t*)0x7fff001feb3b = 0x95;
    *(uint8_t*)0x7fff001feb3a = 0x40;
    *(uint8_t*)0x7fff001feb39 = 0x14;
    *(uint64_t*)0x7fff001feb38 = v4261;

    // 0x140d91a1d: mov qword ptr [rax + rcx], r14
    *(uint64_t*)0x7fff001fed28 = v3343;

    // 0x140d91a64: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4355;

    // 0x140d91aaa: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4431;

    // 0x140d91af0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4507;

    // 0x140d91b33: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4583;

    // 0x140d91b79: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4659;

    // 0x140d91bbf: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4735;

    // 0x140d91c01: mov dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140d91c26: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x140d91c2c: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4840;

    // 0x140d91c45: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3343;

    // 0x140d91c50: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91c58: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4932;

    // 0x140d91c5f: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed2f = 0xcb;
    *(uint8_t*)0x7fff001fed2e = 0x73;
    *(uint8_t*)0x7fff001fed2d = 0xaf;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint64_t*)0x7fff001fed28 = v4759;

    // 0x140d91c88: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v5016;

    // 0x140d91c92: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4298;

    // 0x140d91ccd: cmp r12d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ce2: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91d1a: mov dword ptr [rbp - 0x26c], edi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x140d91d31: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5235;

    // 0x140d91d49: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5268;

    // 0x140d91d8b: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v5217;

    // 0x140d91d9d: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5386;

    // 0x140d91da9: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x140d91db6: mov dword ptr [rbp - 0x220], r14d
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x140d91dc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dd0: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91dfd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5531;

    // 0x140d91e01: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e08: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x16d07;

    // 0x140d91e3a: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91e53: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91eb1: mov dword ptr [rbp - 0x230], ebx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140d91edb: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v5714;

    // 0x140d91eed: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xed;
    *(uint64_t*)0x7fff001febf8 = v5870;

    // 0x140d91f06: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5903;

    // 0x140d91f13: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v5810;

    // 0x140d91f32: mov dword ptr [rbp - 0x12c], ebx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140d91f55: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6009;

    // 0x140d91f72: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6048;

    // 0x140d91f76: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91f88: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v6084;

    // 0x140d91f8f: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91fe0: cmp dword ptr [rbp - 0x230], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d91ff9: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92018: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140d92031: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6276;

    // 0x140d9204f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6377;

    // 0x140d92053: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92068: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1f966;

    // 0x140d92080: cmp edx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140d9209e: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d920e8: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v6589;

    // 0x140d920f7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6611;

    // 0x140d92104: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140d92124: mov dword ptr [rbp - 0x210], ecx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140d9215c: mov dword ptr [rbp - 0x120], r9d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140d92198: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921b1: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921d3: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d921e2: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x2f87;

    // 0x140d92214: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92228: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9226b: imul edi, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x140d92288: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v7162;

    // 0x140d92291: shr edx, 0x11
    *(bytes<0>*)<sym> = t442;

    // 0x140d92297: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t443;
    *(uint8_t*)0x7fff001fec9e = t444;
    *(uint8_t*)0x7fff001fec9d = t445;
    *(uint8_t*)0x7fff001fec9c = t446;
    *(uint8_t*)0x7fff001fec9b = t447;
    *(uint8_t*)0x7fff001fec9a = t448;
    *(uint8_t*)0x7fff001fec99 = t449;
    *(uint64_t*)0x7fff001fec98 = v7185;

    // 0x140d922a3: mov dword ptr [rbp - 0x200], ebx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x140d922ae: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v7125;

    // 0x140d922b2: shr edx, 0x10
    *(bytes<0>*)<sym> = t457;

    // 0x140d922b5: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = t458;
    *(uint8_t*)0x7fff001fed0a = t459;
    *(uint8_t*)0x7fff001fed09 = t460;
    *(uint8_t*)0x7fff001fed08 = t461;
    *(uint32_t*)0x7fff001fed08 = v7236;

    // 0x140d92301: and ebx, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140d92306: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = t463;
    *(uint8_t*)0x7fff001fec2a = t464;
    *(uint8_t*)0x7fff001fec29 = t465;
    *(uint32_t*)0x7fff001fec28 = v7330;

    // 0x140d9230c: and r11d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140d92317: and r8d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x140d9231a: add r8d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x140d9231d: add ebx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x140d9231f: neg r8d
    *(bytes<0>*)<sym> = t469;

    // 0x140d92322: add r8d, esi
    *(bytes<0>*)<sym> = t470;

    // 0x140d92325: add r8d, 0x3e3c
    *(bytes<0>*)<sym> = t471;

    // 0x140d9232c: and esi, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140d9232e: and ebx, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x140d92336: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9233d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92344: mov ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x140d92346: and ecx, 0x3efc
    *(bytes<0>*)<sym> = t474;

    // 0x140d9234c: and r8d, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x140d92352: cmp r8d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x140d92359: cmp ebx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x140d9235f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7506;

    // 0x140d92363: lea eax, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t478;

    // 0x140d9236b: sub edx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x140d9236d: shl edx, 0x11
    *(bytes<0>*)<sym> = t480;

    // 0x140d92370: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t481;

    // 0x140d92374: add eax, 0x7df80000
    *(bytes<0>*)<sym> = t482;

    // 0x140d92379: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t483;
    *(uint8_t*)0x7fff001fecea = t484;
    *(uint8_t*)0x7fff001fece9 = t485;
    *(uint32_t*)0x7fff001fece8 = v7550;

    // 0x140d9238c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe461ccce3b5947e5;

    // 0x140d923c5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7621;

    // 0x140d923dd: cmp esi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d923f7: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92485: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xf0;
    *(uint64_t*)0x7fff001fec08 = v7855;

    // 0x140d92511: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8036;

    // 0x140d9256d: cmp rbx, r9
    *(bytes<0>*)<sym> = v7947;

    // 0x140d9257e: mov dword ptr [r13 + r11], edx
    *(uint8_t*)0x7fff001fed2b = t483;
    *(uint8_t*)0x7fff001fed2a = t484;
    *(uint8_t*)0x7fff001fed29 = t485;
    *(uint32_t*)0x7fff001fed28 = v7550;

    // 0x140d92583: cmp r8, r9
    *(bytes<0>*)<sym> = v8069;

    // 0x140d92598: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140d925a4: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925e9: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d925f9: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9260d: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1b2e182;

    // 0x140d92632: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x45;
    *(uint8_t*)0x7fff001fec06 = 0x8b;
    *(uint8_t*)0x7fff001fec05 = 0x65;
    *(uint8_t*)0x7fff001fec04 = 0xc3;
    *(uint8_t*)0x7fff001fec03 = 0x4;
    *(uint8_t*)0x7fff001fec02 = 0x6e;
    *(uint8_t*)0x7fff001fec01 = 0xdf;
    *(uint64_t*)0x7fff001fec00 = v8480;

    // 0x140d92694: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x45;
    *(uint8_t*)0x7fff001feb9e = 0x8b;
    *(uint8_t*)0x7fff001feb9d = 0x65;
    *(uint8_t*)0x7fff001feb9c = 0xc3;
    *(uint8_t*)0x7fff001feb9b = 0x4;
    *(uint8_t*)0x7fff001feb9a = 0x6e;
    *(uint8_t*)0x7fff001feb99 = 0xdf;
    *(uint64_t*)0x7fff001feb98 = v8587;

    // 0x140d926aa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = v4971;
    *(uint8_t*)0x7fff001fecee = v4972;
    *(uint8_t*)0x7fff001feced = v4973;
    *(uint8_t*)0x7fff001fecec = v4974;
    *(uint8_t*)0x7fff001feceb = v8183;
    *(uint8_t*)0x7fff001fecea = v8184;
    *(uint8_t*)0x7fff001fece9 = v8185;
    *(uint64_t*)0x7fff001fece8 = v8610;

    // 0x140d926cf: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t486;
    *(uint8_t*)0x7fff001fec46 = t487;
    *(uint8_t*)0x7fff001fec45 = t488;
    *(uint8_t*)0x7fff001fec44 = t489;
    *(uint8_t*)0x7fff001fec43 = t490;
    *(uint8_t*)0x7fff001fec42 = t491;
    *(uint8_t*)0x7fff001fec41 = t492;
    *(uint64_t*)0x7fff001fec40 = v8636;

    // 0x140d926f1: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t493;
    *(uint8_t*)0x7fff001fec4e = t494;
    *(uint8_t*)0x7fff001fec4d = t495;
    *(uint8_t*)0x7fff001fec4c = t496;
    *(uint8_t*)0x7fff001fec4b = t497;
    *(uint8_t*)0x7fff001fec4a = t498;
    *(uint8_t*)0x7fff001fec49 = t499;
    *(uint64_t*)0x7fff001fec48 = v8677;

    // 0x140d9270c: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = t500;
    *(uint8_t*)0x7fff001feb96 = t501;
    *(uint8_t*)0x7fff001feb95 = t502;
    *(uint8_t*)0x7fff001feb94 = t503;
    *(uint8_t*)0x7fff001feb93 = t504;
    *(uint8_t*)0x7fff001feb92 = t505;
    *(uint8_t*)0x7fff001feb91 = t506;
    *(uint64_t*)0x7fff001feb90 = v8732;

    // 0x140d9275d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8844;

    // 0x140d9279e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8946;

    // 0x140d927b0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8997;

    // 0x140d927d1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9060;

    // 0x140d927fc: and r9d, 0x7fffde26
    *(bytes<0>*)<sym> = t507;

    // 0x140d92803: add r9d, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x140d9280a: add ebx, 0x1de26
    *(bytes<0>*)<sym> = t509;

    // 0x140d92813: sub ebx, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x140d92816: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t511;
    *(uint8_t*)0x7fff001fed46 = t512;
    *(uint8_t*)0x7fff001fed45 = t513;
    *(uint8_t*)0x7fff001fed44 = t514;
    *(uint8_t*)0x7fff001fed43 = t515;
    *(uint8_t*)0x7fff001fed42 = t516;
    *(uint8_t*)0x7fff001fed41 = t517;
    *(uint64_t*)0x7fff001fed40 = v9184;

    // 0x140d9282f: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9214;

    // 0x140d9286d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v9302;

    // 0x140d9287b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v9334;

    // 0x140d92889: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v9366;

    // 0x140d9288d: and ecx, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x140d9288f: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint32_t*)0x7fff001fecc0 = v9384;

    // 0x140d928a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9413;

    // 0x140d928a5: and r15d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x140d928a8: mov dword ptr [rbp - 0x178], r15d
    *(uint8_t*)0x7fff001fecbb = t521;
    *(uint8_t*)0x7fff001fecba = t522;
    *(uint8_t*)0x7fff001fecb9 = t523;
    *(uint32_t*)0x7fff001fecb8 = v9431;

    // 0x140d928af: and r12d, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x140d928b2: mov dword ptr [rbp - 0x180], r12d
    *(uint8_t*)0x7fff001fecb3 = t525;
    *(uint8_t*)0x7fff001fecb2 = t526;
    *(uint8_t*)0x7fff001fecb1 = t527;
    *(uint32_t*)0x7fff001fecb0 = v9446;

    // 0x140d928c9: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v9473;

    // 0x140d928d3: cmp dword ptr [rbp - 0xe8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928e2: cmp dword ptr [rbp - 0xc0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d928ee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9526;

    // 0x140d928fa: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92901: cmp dword ptr [rbp - 0x54], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9290a: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140d92915: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9294a: cmp dword ptr [rbp - 0x120], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92957: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v9677;

    // 0x140d92964: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92993: cmp dword ptr [rbp - 0x190], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9299c: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140d929a8: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d929cf: mov dword ptr [rbp - 0x78], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140d929d9: mov dword ptr [rbp - 0x188], r12d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140d929ed: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140d929f9: cmp dword ptr [rbp - 0x12c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a03: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140d92a08: cmp dword ptr [rbp - 8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a40: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140d92a54: cmp dword ptr [rbp - 0x40], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92a5b: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140d92b26: cmp ecx, dword ptr [rbp - 0x208]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b35: sub r13d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x140d92b3e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d92b82: sub r13d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x140d92b91: and ecx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x140d92b93: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t531;
    *(uint8_t*)0x7fff001fed46 = t532;
    *(uint8_t*)0x7fff001fed45 = t533;
    *(uint8_t*)0x7fff001fed44 = t534;
    *(uint8_t*)0x7fff001fed43 = t535;
    *(uint8_t*)0x7fff001fed42 = t536;
    *(uint8_t*)0x7fff001fed41 = t537;
    *(uint64_t*)0x7fff001fed40 = v10576;

    // 0x140d92b9c: shr eax, 0x10
    *(bytes<0>*)<sym> = t538;

    // 0x140d92b9f: lea eax, [rax + r13*2]
    *(bytes<0>*)<sym> = t539;

    // 0x140d92ba3: and eax, 0x50bb
    *(bytes<0>*)<sym> = t540;

    // 0x140d92bae: cmp esi, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x140d92bb4: cmp esi, edx
    *(bytes<0>*)<sym> = t542;

    // 0x140d92bbb: sub r13d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x140d92c3f: mov qword ptr [rbp - 0x208], r10
    *(uint8_t*)0x7fff001fec2f = t544;
    *(uint8_t*)0x7fff001fec2e = t545;
    *(uint8_t*)0x7fff001fec2d = t546;
    *(uint8_t*)0x7fff001fec2c = t547;
    *(uint8_t*)0x7fff001fec2b = t548;
    *(uint8_t*)0x7fff001fec2a = t549;
    *(uint8_t*)0x7fff001fec29 = t550;
    *(uint64_t*)0x7fff001fec28 = v10775;

    // 0x140d92cab: shl r13d, 0x11
    *(bytes<0>*)<sym> = t551;

    // 0x140d92caf: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t552;
    *(uint8_t*)0x7fff001fec9e = t553;
    *(uint8_t*)0x7fff001fec9d = t554;
    *(uint8_t*)0x7fff001fec9c = t555;
    *(uint8_t*)0x7fff001fec9b = t556;
    *(uint8_t*)0x7fff001fec9a = t557;
    *(uint8_t*)0x7fff001fec99 = t558;
    *(uint64_t*)0x7fff001fec98 = v10912;

    // 0x140d92cc3: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0xa2;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0xcf;
    *(uint8_t*)0x7fff001feddc = 0xf4;
    *(uint32_t*)0x7fff001feddc = 0xa200cff4;

    // 0x140d92cc9: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0xf;
    *(uint8_t*)0x7fff001fec16 = 0xa0;
    *(uint8_t*)0x7fff001fec15 = 0x41;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0xbb;
    *(uint8_t*)0x7fff001fec12 = 0xa0;
    *(uint8_t*)0x7fff001fec11 = 0x50;
    *(uint64_t*)0x7fff001fec10 = v10954;

    // 0x140d92cec: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x609d0f037c51d2e7;

    // 0x140d92d2e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3d4466f01942f788;

    // 0x140d92d72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3f2299ba1667181c;

    // 0x140d92daa: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11213;

    // 0x140d92df5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc3a0a6fe51cd0db6;

    // 0x140d92dfb: mov byte ptr [rbp - 0x128], bl
    *(uint8_t*)0x7fff001fed08 = 0x1;

    // 0x140d92e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x35d2f42fdfc06d11;

    // 0x140d92e41: mov byte ptr [rbp - 0x12c], r10b
    *(uint8_t*)0x7fff001fed04 = 0x1;

    // 0x140d92e86: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe3c4be7f6324d758;

    // 0x140d92e8c: mov byte ptr [rbp - 0x124], bl
    *(uint8_t*)0x7fff001fed0c = 0x1;

    // 0x140d92ec5: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x38;
    *(uint8_t*)0x7fff001feca6 = 0x61;
    *(uint8_t*)0x7fff001feca5 = 0xbe;
    *(uint8_t*)0x7fff001feca4 = 0xcd;
    *(uint8_t*)0x7fff001feca3 = 0x8b;
    *(uint8_t*)0x7fff001feca2 = 0xce;
    *(uint8_t*)0x7fff001feca1 = 0x4d;
    *(uint64_t*)0x7fff001feca0 = v11528;

    // 0x140d92ee8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11572;

    // 0x140d92f0b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11619;

    // 0x140d92f31: mov byte ptr [rbp - 0x120], dl
    *(uint8_t*)0x7fff001fed10 = 0x40;

    // 0x140d92f3e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11677;

    // 0x140d92f8e: and r10d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x140d92f9f: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t560;
    *(uint8_t*)0x7fff001fec26 = t561;
    *(uint8_t*)0x7fff001fec25 = t562;
    *(uint8_t*)0x7fff001fec24 = t563;
    *(uint8_t*)0x7fff001fec23 = t564;
    *(uint8_t*)0x7fff001fec22 = t565;
    *(uint8_t*)0x7fff001fec21 = t566;
    *(uint64_t*)0x7fff001fec20 = v11788;

    // 0x140d92fef: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v11770;

    // 0x140d93051: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v12003;

    // 0x140d93073: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = t581;
    *(uint8_t*)0x7fff001fecae = t582;
    *(uint8_t*)0x7fff001fecad = t583;
    *(uint8_t*)0x7fff001fecac = t584;
    *(uint8_t*)0x7fff001fecab = t571;
    *(uint8_t*)0x7fff001fecaa = t572;
    *(uint8_t*)0x7fff001feca9 = t573;
    *(uint64_t*)0x7fff001feca8 = v12050;

    // 0x140d93088: mov ecx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x140d9308b: and ecx, 0x7783800
    *(bytes<0>*)<sym> = t586;

    // 0x140d93091: add ecx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140d93098: lea ebx, [r11 + rsi]
    *(bytes<0>*)<sym> = t588;

    // 0x140d930a1: and ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140d930a3: neg ecx
    *(bytes<0>*)<sym> = t590;

    // 0x140d930a5: add ecx, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x140d930a8: add ecx, 0xf783800
    *(bytes<0>*)<sym> = t592;

    // 0x140d930ae: and ecx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x140d930c4: and edx, 0x8515a9d
    *(bytes<0>*)<sym> = t594;

    // 0x140d930cc: cmp ebx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x140d930d4: cmp ecx, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x140d930da: add r8d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x140d930e3: lea r9d, [r8 + r15]
    *(bytes<0>*)<sym> = t598;

    // 0x140d930ea: and ebx, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x140d930ed: sub r9d, edx
    *(bytes<0>*)<sym> = t600;

    // 0x140d930f0: sub r9d, esi
    *(bytes<0>*)<sym> = t601;

    // 0x140d930f3: and r10d, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x140d9310c: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t603;

    // 0x140d9311a: cmp ebx, r15d
    *(bytes<0>*)<sym> = t604;

    // 0x140d93124: add edx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x140d93126: neg edx
    *(bytes<0>*)<sym> = t606;

    // 0x140d93128: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t607;

    // 0x140d93134: cmp r10d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x140d93157: movzx ecx, r8b
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x140d93187: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t611;
    *(uint8_t*)0x7fff001febf6 = t612;
    *(uint8_t*)0x7fff001febf5 = t613;
    *(uint8_t*)0x7fff001febf4 = t614;
    *(uint8_t*)0x7fff001febf3 = t615;
    *(uint8_t*)0x7fff001febf2 = t616;
    *(uint8_t*)0x7fff001febf1 = t617;
    *(uint64_t*)0x7fff001febf0 = v12488;

    // 0x140d931d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12572;

    // 0x140d93211: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12661;

    // 0x140d93226: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12704;

    // 0x140d93242: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12757;

    // 0x140d9325f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v12821;

    // 0x140d932a1: and eax, 0xbbde26
    *(bytes<0>*)<sym> = t618;

    // 0x140d932a6: add eax, eax
    *(bytes<0>*)<sym> = t619;

    // 0x140d932ae: add edx, 0x10bbde26
    *(bytes<0>*)<sym> = t620;

    // 0x140d932b6: sub edx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x140d932ce: and dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140d932d5: mov dword ptr [rbp - 0x130], ebx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140d932e3: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140d932e8: and ebx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140d932ea: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = t623;
    *(uint8_t*)0x7fff001fec52 = t624;
    *(uint8_t*)0x7fff001fec51 = t625;
    *(uint32_t*)0x7fff001fec50 = v13080;

    // 0x140d932f6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13097;

    // 0x140d932fa: and dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140d93306: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13129;

    // 0x140d93315: and dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140d93321: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13177;

    // 0x140d93325: and dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140d93331: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13209;

    // 0x140d93345: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13243;

    // 0x140d9334c: and ecx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140d9334e: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t626;
    *(uint8_t*)0x7fff001fecf2 = t627;
    *(uint8_t*)0x7fff001fecf1 = t628;
    *(uint32_t*)0x7fff001fecf0 = v13263;

    // 0x140d93361: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v13292;

    // 0x140d93368: and r9d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x140d9336b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t629;
    *(uint8_t*)0x7fff001fecce = t630;
    *(uint8_t*)0x7fff001feccd = t631;
    *(uint8_t*)0x7fff001feccc = t632;
    *(uint8_t*)0x7fff001feccb = t633;
    *(uint8_t*)0x7fff001fecca = t634;
    *(uint8_t*)0x7fff001fecc9 = t635;
    *(uint64_t*)0x7fff001fecc8 = v13311;

    // 0x140d93372: and esi, eax
    *(bytes<0>*)<sym> = t636;

    // 0x140d93374: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = t637;
    *(uint8_t*)0x7fff001fed72 = t638;
    *(uint8_t*)0x7fff001fed71 = t639;
    *(uint32_t*)0x7fff001fed70 = v13329;

    // 0x140d9337a: and edx, eax
    *(bytes<0>*)<sym> = t640;

    // 0x140d9337c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t641;
    *(uint8_t*)0x7fff001fedee = t642;
    *(uint8_t*)0x7fff001feded = t643;
    *(uint8_t*)0x7fff001fedec = t644;
    *(uint8_t*)0x7fff001fedeb = t645;
    *(uint8_t*)0x7fff001fedea = t646;
    *(uint8_t*)0x7fff001fede9 = t647;
    *(uint64_t*)0x7fff001fede8 = v13345;

    // 0x140d93389: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13367;

    // 0x140d93399: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13387;

    // 0x140d933af: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13411;

    // 0x140d933b8: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v13433;

    // 0x140d933cc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13453;

    // 0x140d933dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13475;

    // 0x140d933e8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d933f6: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13519;

    // 0x140d93409: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13537;

    // 0x140d9341c: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v13571;

    // 0x140d9342b: shr ecx, 0x1d
    *(bytes<0>*)<sym> = t648;

    // 0x140d9342e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t649;
    *(uint8_t*)0x7fff001fec86 = t650;
    *(uint8_t*)0x7fff001fec85 = t651;
    *(uint8_t*)0x7fff001fec84 = t652;
    *(uint8_t*)0x7fff001fec83 = t653;
    *(uint8_t*)0x7fff001fec82 = t654;
    *(uint8_t*)0x7fff001fec81 = t655;
    *(uint64_t*)0x7fff001fec80 = v13603;

    // 0x140d93441: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93446: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x140d9344e: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9345a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v13666;

    // 0x140d9346a: cmp dword ptr [rbp - 0x68], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93471: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v13698;

    // 0x140d9347b: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93481: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13728;

    // 0x140d93494: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13757;

    // 0x140d934a6: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v13782;

    // 0x140d934af: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x140d934c5: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140d934d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13846;

    // 0x140d934e5: cmp dword ptr [rbp - 0x90], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d934ee: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13881;

    // 0x140d934f8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93534: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13812;

    // 0x140d9353e: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v13985;

    // 0x140d93545: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140d93559: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x140d93564: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140d93577: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9357d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14073;

    // 0x140d93586: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9358c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14101;

    // 0x140d935d0: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v14020;

    // 0x140d935db: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140d935e1: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v13913;

    // 0x140d935e8: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14221;

    // 0x140d935ff: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x140d9360a: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x140d93618: cmp dword ptr [rbp - 0x114], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93621: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140d93626: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9362d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14324;

    // 0x140d9363b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14339;

    // 0x140d9364c: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v14366;

    // 0x140d9367c: mov dword ptr [rbp - 0x25c], edx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x140d93689: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14249;

    // 0x140d93694: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x140d936a2: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140d936b5: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936be: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140d936c6: cmp dword ptr [rbp - 0x138], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d936cf: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140d9370f: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14526;

    // 0x140d9371e: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140d9372e: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14697;

    // 0x140d93764: mov dword ptr [rbp - 0x1d8], r8d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x140d93770: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140d937c4: and r8d, r13d
    *(bytes<0>*)<sym> = t656;

    // 0x140d937c7: mov dword ptr [rbp - 0x10c], r8d
    *(uint8_t*)0x7fff001fed27 = t657;
    *(uint8_t*)0x7fff001fed26 = t658;
    *(uint8_t*)0x7fff001fed25 = t659;
    *(uint8_t*)0x7fff001fed24 = t660;
    *(uint32_t*)0x7fff001fed24 = v14936;

    // 0x140d937d8: cmp r14d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d937e3: mov dword ptr [rbp - 0x140], r8d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140d93817: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t661;

    // 0x140d93827: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140d93844: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140d9384e: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x140d93858: and edx, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x140d9385a: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = t662;
    *(uint8_t*)0x7fff001feda2 = t663;
    *(uint8_t*)0x7fff001feda1 = t664;
    *(uint32_t*)0x7fff001feda0 = v15169;

    // 0x140d9386a: cmp r14d, r11d
    *(bytes<0>*)<sym> = t665;

    // 0x140d93870: adc r13d, 2
    *(bytes<0>*)<sym> = t666;

    // 0x140d93874: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t667;

    // 0x140d93878: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t668;

    // 0x140d9387c: and eax, 5
    *(bytes<0>*)<sym> = t669;

    // 0x140d93881: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = t670;
    *(uint8_t*)0x7fff001fecca = t671;
    *(uint8_t*)0x7fff001fecc9 = t672;
    *(uint32_t*)0x7fff001fecc8 = v15218;

    // 0x140d9388d: cmp eax, r14d
    *(bytes<0>*)<sym> = t673;

    // 0x140d93896: sub r13d, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x140d93899: sub r13d, esi
    *(bytes<0>*)<sym> = t675;

    // 0x140d938a6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t676;
    *(uint8_t*)0x7fff001fedee = t677;
    *(uint8_t*)0x7fff001feded = t678;
    *(uint8_t*)0x7fff001fedec = t679;
    *(uint8_t*)0x7fff001fedeb = t680;
    *(uint8_t*)0x7fff001fedea = t681;
    *(uint8_t*)0x7fff001fede9 = t682;
    *(uint64_t*)0x7fff001fede8 = v15283;

    // 0x140d938af: and edx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x140d938b1: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = t684;
    *(uint8_t*)0x7fff001fed72 = t685;
    *(uint8_t*)0x7fff001fed71 = t686;
    *(uint32_t*)0x7fff001fed70 = v15303;

    // 0x140d938b7: and esi, eax
    *(bytes<0>*)<sym> = t687;

    // 0x140d938b9: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = t688;
    *(uint8_t*)0x7fff001fec6a = t689;
    *(uint8_t*)0x7fff001fec69 = t690;
    *(uint32_t*)0x7fff001fec68 = v15318;

    // 0x140d938c6: cmp dword ptr [rbp - 0x1f0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d938e6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140d938f2: cmp dword ptr [rbp - 0x178], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93916: cmp dword ptr [rbp - 0x1e8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93920: cmp dword ptr [rbp - 0x11c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93938: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15449;

    // 0x140d9393f: cmp dword ptr [rbp - 0x118], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9395d: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v15481;

    // 0x140d93961: cmp dword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93978: cmp dword ptr [rbp - 0x200], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9398f: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d9399f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15560;

    // 0x140d939a9: cmp dword ptr [rbp - 0x180], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939c0: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939d1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15618;

    // 0x140d939d5: cmp dword ptr [rbp - 0x268], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939de: cmp dword ptr [rbp - 0xa8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d939f3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15665;

    // 0x140d93a11: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a1b: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a22: cmp dword ptr [rbp - 0x114], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a40: cmp dword ptr [rbp - 0xd0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a58: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a68: cmp dword ptr [rbp - 0x88], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93a7d: lea esi, [r8 + rsi + 0x50ba0000]
    *(bytes<0>*)<sym> = t691;

    // 0x140d93a9a: mov dword ptr [r15 + r14], esi
    *(uint8_t*)0x7fff001fed2b = t692;
    *(uint8_t*)0x7fff001fed2a = t693;
    *(uint8_t*)0x7fff001fed29 = t694;
    *(uint32_t*)0x7fff001fed28 = v15818;

    // 0x140d93a9e: cmp dword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ab7: cmp dword ptr [rbp - 0x1b0], r8d
    *(bytes<0>*)<sym> = t695;

    // 0x140d93acc: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93adb: cmp dword ptr [rbp - 0x1d0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93ae4: cmp dword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93afc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93b17: mov dword ptr [rsi + r8], r10d
    *(uint8_t*)0x7fff001fed2b = 0xa2;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0xcf;
    *(uint32_t*)0x7fff001fed28 = 0xa200cff4;

    // 0x140d93b22: add dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140d93b33: add dword ptr [rbp - 0x168], ebx
    *(uint8_t*)0x7fff001feccb = t696;
    *(uint8_t*)0x7fff001fecca = t697;
    *(uint8_t*)0x7fff001fecc9 = t698;
    *(uint32_t*)0x7fff001fecc8 = t699;

    // 0x140d93b45: cmp dword ptr [rbp - 0x1c8], r10d
    *(bytes<0>*)<sym> = t700;

    // 0x140d93b80: cmp r10d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x140d93b89: movzx eax, sil
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x140d93d71: cmp dword ptr [rbp - 0x130], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93da3: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dac: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x3556d07;

    // 0x140d93dbc: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd0: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dd7: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93de4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93df8: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93dff: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d93e0d: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v16954;

    // 0x140d93e18: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v16967;

    // 0x140d93e1d: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v16469;

    // 0x140d93e29: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t725;
    *(uint8_t*)0x7fff001fef2e = t726;
    *(uint8_t*)0x7fff001fef2d = t727;
    *(uint8_t*)0x7fff001fef2c = t728;
    *(uint8_t*)0x7fff001fef2b = t729;
    *(uint8_t*)0x7fff001fef2a = t730;
    *(uint8_t*)0x7fff001fef29 = t731;
    *(uint64_t*)0x7fff001fef28 = v16991;

    // 0x140d93e31: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t732;
    *(uint8_t*)0x7fff001fef36 = t733;
    *(uint8_t*)0x7fff001fef35 = t734;
    *(uint8_t*)0x7fff001fef34 = t735;
    *(uint8_t*)0x7fff001fef33 = t736;
    *(uint8_t*)0x7fff001fef32 = t737;
    *(uint8_t*)0x7fff001fef31 = t738;
    *(uint64_t*)0x7fff001fef30 = v16621;

    // 0x140d93ed7: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v17186;

    // 0x140d93f13: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t739;
    *(uint8_t*)0x7fff001fef96 = t740;
    *(uint8_t*)0x7fff001fef95 = t741;
    *(uint8_t*)0x7fff001fef94 = t742;
    *(uint8_t*)0x7fff001fef93 = t743;
    *(uint8_t*)0x7fff001fef92 = t744;
    *(uint8_t*)0x7fff001fef91 = t745;
    *(uint64_t*)0x7fff001fef90 = v17248;

    // 0x140d93f80: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t746;
    *(uint8_t*)0x7fff001fefb6 = t747;
    *(uint8_t*)0x7fff001fefb5 = t748;
    *(uint8_t*)0x7fff001fefb4 = t749;
    *(uint8_t*)0x7fff001fefb3 = t750;
    *(uint8_t*)0x7fff001fefb2 = t751;
    *(uint8_t*)0x7fff001fefb1 = t752;
    *(uint64_t*)0x7fff001fefb0 = v17370;

    // 0x140d93fe4: imul edi, r11d
    *(bytes<0>*)<sym> = t753;

    // 0x140d93fe8: add edi, esi
    *(bytes<0>*)<sym> = t754;

    // 0x140d93fea: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint8_t*)0x7fff001fefd8 = t758;
    *(uint32_t*)0x7fff001fefd8 = v17496;

    // 0x140d9401a: imul esi, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x140d9401e: add esi, edx
    *(bytes<0>*)<sym> = t760;

    // 0x140d94020: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t761;
    *(uint8_t*)0x7fff001fefde = t762;
    *(uint8_t*)0x7fff001fefdd = t763;
    *(uint32_t*)0x7fff001fefdc = v17580;

    // 0x140d94042: imul esi, r11d
    *(bytes<0>*)<sym> = t764;

    // 0x140d94046: add esi, edx
    *(bytes<0>*)<sym> = t765;

    // 0x140d94048: mov dword ptr [r12 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = t766;
    *(uint8_t*)0x7fff001fefe2 = t767;
    *(uint8_t*)0x7fff001fefe1 = t768;
    *(uint8_t*)0x7fff001fefe0 = t769;
    *(uint32_t*)0x7fff001fefe0 = v17642;

    // 0x140d9406c: imul esi, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x140d94070: add esi, edx
    *(bytes<0>*)<sym> = t771;

    // 0x140d94072: mov dword ptr [r12 + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint32_t*)0x7fff001fefe4 = v17697;

    // 0x140d9409d: mov edi, esi
    *(bytes<0>*)<sym> = t775;

    // 0x140d9409f: sub edi, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x140d940a2: sub edi, edx
    *(bytes<0>*)<sym> = t777;

    // 0x140d940a4: imul edi, r11d
    *(bytes<0>*)<sym> = t778;

    // 0x140d940a8: add edi, edx
    *(bytes<0>*)<sym> = t779;

    // 0x140d940aa: add edi, r9d
    *(bytes<0>*)<sym> = t780;

    // 0x140d940ad: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = t781;
    *(uint8_t*)0x7fff001fefea = t782;
    *(uint8_t*)0x7fff001fefe9 = t783;
    *(uint8_t*)0x7fff001fefe8 = t784;
    *(uint32_t*)0x7fff001fefe8 = v17787;

    // 0x140d940d7: sub esi, edx
    *(bytes<0>*)<sym> = t785;

    // 0x140d940d9: sub esi, edi
    *(bytes<0>*)<sym> = t786;

    // 0x140d940db: imul esi, r11d
    *(bytes<0>*)<sym> = t787;

    // 0x140d940df: add esi, edi
    *(bytes<0>*)<sym> = t788;

    // 0x140d940e1: add esi, edx
    *(bytes<0>*)<sym> = t789;

    // 0x140d940e3: mov dword ptr [r12 + 0x1ac], esi
    *(uint8_t*)0x7fff001fefef = t790;
    *(uint8_t*)0x7fff001fefee = t791;
    *(uint8_t*)0x7fff001fefed = t792;
    *(uint32_t*)0x7fff001fefec = v17874;

    // 0x140d94125: mov dword ptr [r12 + 0x1b0], edi
    *(uint8_t*)0x7fff001feff3 = 0x89;
    *(uint8_t*)0x7fff001feff2 = 0xb9;
    *(uint8_t*)0x7fff001feff1 = 0xb7;
    *(uint8_t*)0x7fff001feff0 = 0xc9;
    *(uint32_t*)0x7fff001feff0 = 0x89b9b7c9;

    // 0x140d9413d: mov dword ptr [r12 + 0x1b4], eax
    *(uint8_t*)0x7fff001feff7 = 0x32;
    *(uint8_t*)0x7fff001feff6 = 0x45;
    *(uint8_t*)0x7fff001feff5 = 0x4d;
    *(uint8_t*)0x7fff001feff4 = 0x71;
    *(uint32_t*)0x7fff001feff4 = 0x32454d71;

    // 0x1403fc06e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x1403fc073;

    // 0x1403fc07b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x1403fc07f;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t793;
    *(uint8_t*)0x458b65c3046edfb6 = t793;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t794;
    *(uint8_t*)0x458b65c3046edfb6 = t794;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t795;
    *(uint8_t*)0x458b65c3046edfb6 = t795;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t796;
    *(uint8_t*)0x458b65c3046edfb6 = t796;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t797;
    *(uint8_t*)0x458b65c3046edfb6 = t797;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t798;
    *(uint8_t*)0x458b65c3046edfb6 = t798;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t799;
    *(uint8_t*)0x458b65c3046edfb6 = t799;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t800;
    *(uint8_t*)0x458b65c3046edfb6 = t800;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t801;
    *(uint8_t*)0x458b65c3046edfb6 = t801;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t802;
    *(uint8_t*)0x458b65c3046edfb6 = t802;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t803;
    *(uint8_t*)0x458b65c3046edfb6 = t803;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t804;
    *(uint8_t*)0x458b65c3046edfb6 = t804;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t805;
    *(uint8_t*)0x458b65c3046edfb6 = t805;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t806;
    *(uint8_t*)0x458b65c3046edfb6 = t806;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t807;
    *(uint8_t*)0x458b65c3046edfb6 = t807;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t808;
    *(uint8_t*)0x458b65c3046edfb6 = t808;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t809;
    *(uint8_t*)0x458b65c3046edfb6 = t809;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t810;
    *(uint8_t*)0x458b65c3046edfb6 = t810;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t811;
    *(uint8_t*)0x458b65c3046edfb6 = t811;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t812;
    *(uint8_t*)0x458b65c3046edfb6 = t812;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t813;
    *(uint8_t*)0x458b65c3046edfb6 = t813;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t814;
    *(uint8_t*)0x458b65c3046edfb6 = t814;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t815;
    *(uint8_t*)0x458b65c3046edfb6 = t815;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t816;
    *(uint8_t*)0x458b65c3046edfb6 = t816;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t817;
    *(uint8_t*)0x458b65c3046edfb6 = t817;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t818;
    *(uint8_t*)0x458b65c3046edfb6 = t818;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t819;
    *(uint8_t*)0x458b65c3046edfb6 = t819;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t820;
    *(uint8_t*)0x458b65c3046edfb6 = t820;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t821;
    *(uint8_t*)0x458b65c3046edfb6 = t821;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t822;
    *(uint8_t*)0x458b65c3046edfb6 = t822;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t823;
    *(uint8_t*)0x458b65c3046edfb6 = t823;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t824;
    *(uint8_t*)0x458b65c3046edfb6 = t824;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t825;
    *(uint8_t*)0x458b65c3046edfb6 = t825;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t826;
    *(uint8_t*)0x458b65c3046edfb6 = t826;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t827;
    *(uint8_t*)0x458b65c3046edfb6 = t827;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t828;
    *(uint8_t*)0x458b65c3046edfb6 = t828;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t829;
    *(uint8_t*)0x458b65c3046edfb6 = t829;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t830;
    *(uint8_t*)0x458b65c3046edfb6 = t830;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t831;
    *(uint8_t*)0x458b65c3046edfb6 = t831;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t832;
    *(uint8_t*)0x458b65c3046edfb6 = t832;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t833;
    *(uint8_t*)0x458b65c3046edfb6 = t833;
```
